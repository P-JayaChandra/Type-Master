"""Compact replay event validation and playback timeline utilities."""
from dataclasses import dataclass

ALLOWED_EVENTS={"race_start","progress","mistake","checkpoint","pause","resume","race_finish"}
@dataclass(frozen=True)
class ReplayEvent:
    at_ms: int
    event: str
    progress: float=0.0
    wpm: int=0

def normalize_event(raw: dict) -> ReplayEvent:
    if not isinstance(raw,dict): raise ValueError("Replay event must be an object")
    event=str(raw.get("event",""))
    if event not in ALLOWED_EVENTS: raise ValueError("Unsupported replay event")
    at=max(0,min(3_600_000,int(raw.get("at_ms",0))))
    progress=max(0.0,min(1.0,float(raw.get("progress",0))))
    wpm=max(0,min(300,int(raw.get("wpm",0))))
    return ReplayEvent(at,event,progress,wpm)

def validate_replay(events: list[dict], maximum: int=5000) -> list[ReplayEvent]:
    if len(events)>maximum: raise ValueError("Replay contains too many events")
    normalized=[normalize_event(item) for item in events]
    if any(b.at_ms<a.at_ms for a,b in zip(normalized,normalized[1:])):
        raise ValueError("Replay timestamps must be ordered")
    return normalized

def sample_at(events: list[ReplayEvent], timestamp_ms: int) -> dict:
    chosen=None
    for event in events:
        if event.at_ms>timestamp_ms: break
        chosen=event
    if chosen is None: return {"progress":0.0,"wpm":0,"event":None}
    return {"progress":chosen.progress,"wpm":chosen.wpm,"event":chosen.event}

def replay_summary(events: list[ReplayEvent]) -> dict:
    if not events: return {"duration_ms":0,"peak_wpm":0,"mistakes":0,"checkpoints":0}
    return {"duration_ms":events[-1].at_ms,"peak_wpm":max(e.wpm for e in events),"mistakes":sum(e.event=="mistake" for e in events),"checkpoints":sum(e.event=="checkpoint" for e in events)}
