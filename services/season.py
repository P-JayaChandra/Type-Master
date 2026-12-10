"""Season timeline, reward track and end-of-season placement helpers."""
from datetime import date,datetime

def season_progress(start: date,end: date,today: date|None=None) -> dict:
    current=today or date.today()
    total=max(1,(end-start).days); elapsed=max(0,min(total,(current-start).days))
    return {"starts":start.isoformat(),"ends":end.isoformat(),"days_total":total,"days_elapsed":elapsed,"days_remaining":max(0,(end-current).days),"progress":round(elapsed/total*100,1),"active":start<=current<=end}

def reward_tier(total_xp: int,tiers: list[dict]) -> dict|None:
    eligible=[tier for tier in tiers if int(tier.get("xp",0))<=max(0,int(total_xp))]
    return max(eligible,key=lambda item:int(item.get("xp",0))) if eligible else None

def season_rank(points: int) -> str:
    value=max(0,int(points))
    if value<100: return "Bronze"
    if value<300: return "Silver"
    if value<600: return "Gold"
    if value<1000: return "Platinum"
    return "Champion"

def reset_season_record(record: dict,new_season_id: str) -> dict:
    return {"player_id":record.get("player_id"),"season_id":str(new_season_id),"points":0,"wins":0,"races":0,"previous_points":max(0,int(record.get("points",0)))}
