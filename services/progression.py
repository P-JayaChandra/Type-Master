"""Player XP, levels, streaks and reward calculations."""
from dataclasses import dataclass
from datetime import date, timedelta

@dataclass(frozen=True)
class LevelInfo:
    level: int
    current_xp: int
    next_level_xp: int
    progress: float

def xp_for_level(level: int) -> int:
    level=max(1,int(level))
    return 100*(level-1)*level//2

def level_from_xp(total_xp: int) -> LevelInfo:
    xp=max(0,int(total_xp)); level=1
    while xp>=xp_for_level(level+1): level+=1
    floor=xp_for_level(level); ceiling=xp_for_level(level+1)
    return LevelInfo(level,xp-floor,ceiling-floor,(xp-floor)/(ceiling-floor))

def award_race_xp(wpm: float, accuracy: float, place: int, duration: float) -> int:
    speed=max(0,min(300,float(wpm))); precision=max(0,min(100,float(accuracy)))
    rank=max(1,min(4,int(place))); minutes=max(0,min(60,float(duration)/60))
    placement={1:50,2:35,3:25,4:15}[rank]
    return round(placement+speed*.35+precision*.2+minutes*2)

def update_streak(previous: date|None, today: date) -> int:
    if previous is None: return 1
    if previous==today: return 1
    return 2 if previous==today-timedelta(days=1) else 1

def reward_for_streak(days: int) -> dict:
    value=max(0,int(days))
    return {"days":value,"bonus_xp":min(500,value*10),"milestone":value in {3,7,14,30,60,100}}

def progress_summary(total_xp: int, races: int, wins: int) -> dict:
    level=level_from_xp(total_xp)
    count=max(0,int(races)); victories=max(0,min(count,int(wins)))
    return {"level":level.level,"xp_into_level":level.current_xp,"xp_to_next":level.next_level_xp,"level_progress":round(level.progress*100,1),"races":count,"wins":victories,"win_rate":round(victories/count*100,1) if count else 0.0}
