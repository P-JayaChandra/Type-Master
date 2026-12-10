"""Skill-aware local matchmaking helpers for future multiplayer rooms."""
from dataclasses import dataclass, field
from time import time

@dataclass
class QueueEntry:
    player_id: str
    rating: int
    region: str="global"
    queued_at: float=field(default_factory=time)
    preferred_mode: str="classic"

def rating_gap(a: QueueEntry,b: QueueEntry) -> int:
    return abs(int(a.rating)-int(b.rating))

def compatible(a: QueueEntry,b: QueueEntry,elapsed: float=0) -> bool:
    if a.player_id==b.player_id: return False
    if a.region!=b.region and "global" not in {a.region,b.region}: return False
    if a.preferred_mode!=b.preferred_mode: return False
    tolerance=100+max(0,int(elapsed))*8
    return rating_gap(a,b)<=tolerance

def pair_queue(entries: list[QueueEntry], now: float|None=None) -> tuple[list[tuple[str,str]],list[QueueEntry]]:
    stamp=time() if now is None else now
    waiting=sorted(entries,key=lambda x:(x.queued_at,x.rating))
    pairs=[]; remaining=[]
    while waiting:
        first=waiting.pop(0)
        match_index=None
        for index,candidate in enumerate(waiting):
            waited=max(0,stamp-first.queued_at)
            if compatible(first,candidate,waited): match_index=index; break
        if match_index is None: remaining.append(first)
        else: pairs.append((first.player_id,waiting.pop(match_index).player_id))
    return pairs,remaining

def room_capacity(players: int, maximum: int=4) -> int:
    return max(0,int(maximum)-max(0,int(players)))

def room_is_ready(players: list[str], minimum: int=2, maximum: int=4) -> bool:
    unique=set(players)
    return minimum<=len(unique)<=maximum
