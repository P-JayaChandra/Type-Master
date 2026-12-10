"""Deterministic race-state engine shared by API handlers and simulations."""
from dataclasses import dataclass, field
from time import monotonic
from typing import Iterable

@dataclass
class RacerState:
    racer_id: str
    progress: float = 0.0
    speed: float = 0.0
    finished: bool = False
    finish_time: float | None = None

@dataclass
class RaceSnapshot:
    race_id: str
    elapsed: float
    racers: list[dict]
    leader: str | None
    complete: bool

class RaceEngine:
    """Maintain race progress with bounded updates and stable placements."""
    def __init__(self, race_id: str, racer_ids: Iterable[str], track_length: float = 1.0):
        ids=list(dict.fromkeys(str(x) for x in racer_ids))
        if not ids or len(ids)>8: raise ValueError("A race needs between one and eight unique racers")
        if track_length<=0: raise ValueError("track_length must be positive")
        self.race_id=race_id; self.track_length=float(track_length)
        self.started=monotonic(); self.last_update=self.started
        self.racers={key:RacerState(key) for key in ids}
        self.events=[]; self.paused=False; self.pause_started=None; self.paused_total=0.0

    def update(self, progress: dict[str,float], now: float|None=None) -> RaceSnapshot:
        stamp=monotonic() if now is None else float(now)
        if stamp<self.last_update: raise ValueError("Race clock cannot move backwards")
        delta=stamp-self.last_update; self.last_update=stamp
        if self.paused: return self.snapshot(stamp)
        for key,value in progress.items():
            if key not in self.racers: continue
            racer=self.racers[key]
            if racer.finished: continue
            target=max(0.0,min(1.0,float(value)))
            racer.speed=(target-racer.progress)/delta if delta>0 else racer.speed
            racer.progress=max(racer.progress,target)
            if racer.progress>=1.0:
                racer.finished=True; racer.finish_time=self.elapsed(stamp)
                self.events.append({"type":"finish","racer":key,"time":racer.finish_time})
        return self.snapshot(stamp)

    def pause(self, now: float|None=None) -> bool:
        if self.paused: return False
        self.paused=True; self.pause_started=monotonic() if now is None else float(now)
        self.events.append({"type":"pause","time":self.elapsed(self.pause_started)})
        return True

    def resume(self, now: float|None=None) -> bool:
        if not self.paused: return False
        stamp=monotonic() if now is None else float(now)
        if self.pause_started is not None: self.paused_total+=max(0,stamp-self.pause_started)
        self.paused=False; self.pause_started=None; self.last_update=stamp
        self.events.append({"type":"resume","time":self.elapsed(stamp)})
        return True

    def elapsed(self, now: float|None=None) -> float:
        stamp=monotonic() if now is None else float(now)
        active_pause=max(0,stamp-self.pause_started) if self.paused and self.pause_started else 0
        return max(0,stamp-self.started-self.paused_total-active_pause)

    def standings(self) -> list[dict]:
        ordered=sorted(self.racers.values(),key=lambda r:(not r.finished,-r.progress,r.finish_time or float("inf")))
        return [{"position":i,"racer_id":r.racer_id,"progress":round(r.progress,5),"speed":round(r.speed,5),"finished":r.finished,"finish_time":r.finish_time} for i,r in enumerate(ordered,1)]

    def snapshot(self, now: float|None=None) -> RaceSnapshot:
        board=self.standings()
        return RaceSnapshot(self.race_id,self.elapsed(now),board,board[0]["racer_id"] if board else None,all(x.finished for x in self.racers.values()))

    def event_log(self) -> list[dict]:
        return [dict(item) for item in self.events]
