"""Achievement definitions and deterministic unlock evaluation."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Achievement:
    key: str
    title: str
    description: str
    metric: str
    threshold: float
    reward_xp: int

CATALOG=(
 Achievement("first_race","First Lap","Complete your first race","races",1,25),
 Achievement("five_races","Getting Started","Complete five races","races",5,50),
 Achievement("ten_wins","Podium Regular","Win ten races","wins",10,100),
 Achievement("speed_40","Quick Fingers","Reach 40 WPM","best_wpm",40,60),
 Achievement("speed_80","Speed Demon","Reach 80 WPM","best_wpm",80,120),
 Achievement("perfect","Clean Run","Finish with 100 percent accuracy","perfect_races",1,75),
 Achievement("marathon","Long Haul","Complete a 120 second race","longest_race",120,80),
 Achievement("streak_7","Weekly Driver","Practice seven days in a row","streak",7,150),
)

def evaluate(metrics: dict, unlocked: set[str]|None=None) -> list[dict]:
    owned=set(unlocked or ())
    earned=[]
    for item in CATALOG:
        current=float(metrics.get(item.metric,0) or 0)
        if item.key not in owned and current>=item.threshold:
            earned.append({"key":item.key,"title":item.title,"description":item.description,"reward_xp":item.reward_xp})
    return earned

def achievement_progress(metrics: dict) -> list[dict]:
    rows=[]
    for item in CATALOG:
        value=max(0,float(metrics.get(item.metric,0) or 0))
        rows.append({"key":item.key,"title":item.title,"value":min(value,item.threshold),"target":item.threshold,"complete":value>=item.threshold})
    return rows

def total_reward(unlocked: set[str]) -> int:
    return sum(item.reward_xp for item in CATALOG if item.key in unlocked)
