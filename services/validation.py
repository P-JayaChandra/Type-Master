"""Input validation and normalization for public race endpoints."""
import math
import re
from typing import Any

NAME_PATTERN=re.compile(r"^[\w .'-]{1,18}$",re.UNICODE)
DIFFICULTIES={"easy","medium","hard"}

def clean_player_name(value: Any) -> str:
    name=" ".join(str(value or "Player").split())[:18]
    if not NAME_PATTERN.fullmatch(name): raise ValueError("Player name contains unsupported characters")
    return name or "Player"

def bounded_number(value: Any, field: str, lower: float, upper: float) -> float:
    try: number=float(value)
    except (TypeError,ValueError) as exc: raise ValueError(f"{field} must be numeric") from exc
    if not math.isfinite(number): raise ValueError(f"{field} must be finite")
    if number<lower or number>upper: raise ValueError(f"{field} must be between {lower} and {upper}")
    return number

def validate_race_payload(payload: Any) -> dict:
    if not isinstance(payload,dict): raise ValueError("Request body must be an object")
    difficulty=str(payload.get("difficulty","medium")).lower()
    if difficulty not in DIFFICULTIES: raise ValueError("Unknown difficulty")
    wpm=int(bounded_number(payload.get("wpm",0),"wpm",0,300))
    accuracy=bounded_number(payload.get("accuracy",0),"accuracy",0,100)
    place=int(bounded_number(payload.get("place",4),"place",1,4))
    duration=bounded_number(payload.get("duration",0),"duration",0,3600)
    return {"name":clean_player_name(payload.get("name")),"wpm":wpm,"accuracy":round(accuracy,2),"place":place,"duration":round(duration,3),"difficulty":difficulty}

def validate_page(value: Any, default: int=1, maximum: int=10000) -> int:
    try: page=int(value)
    except (TypeError,ValueError): return default
    return min(maximum,max(1,page))

def validate_limit(value: Any, default: int=20, maximum: int=100) -> int:
    try: limit=int(value)
    except (TypeError,ValueError): return default
    return min(maximum,max(1,limit))

def validate_identifier(value: Any, field: str="id") -> str:
    text=str(value or "").strip()
    if not text or len(text)>64 or not re.fullmatch(r"[A-Za-z0-9_-]+",text):
        raise ValueError(f"Invalid {field}")
    return text

def normalize_search(value: Any, maximum: int=40) -> str:
    text=" ".join(str(value or "").split())
    return text[:maximum]
