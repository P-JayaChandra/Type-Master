"""Difficulty-aware AI opponent pacing and adaptive challenge selection."""
import random

BOT_PROFILES={"beginner":{"base":22,"variance":5,"adaptation":.05},"balanced":{"base":38,"variance":8,"adaptation":.12},"expert":{"base":62,"variance":10,"adaptation":.2}}

def profile(name: str) -> dict:
    return dict(BOT_PROFILES.get(str(name).lower(),BOT_PROFILES["balanced"]))

def target_speed(name: str, player_wpm: float=0, seed: int|None=None) -> float:
    config=profile(name); rng=random.Random(seed)
    baseline=config["base"]+rng.uniform(-config["variance"],config["variance"])
    if player_wpm>0: baseline+=(min(120,player_wpm)-config["base"])*config["adaptation"]
    return round(max(10,min(180,baseline)),1)

def progress_curve(speed_wpm: float, elapsed_seconds: float, course_chars: int) -> float:
    speed=max(0,min(200,float(speed_wpm))); elapsed=max(0,float(elapsed_seconds))
    distance=max(1,int(course_chars))
    typed=speed*5*elapsed/60
    return max(0,min(1,typed/distance))

def choose_mistake_rate(difficulty: str) -> float:
    return {"easy":.015,"medium":.035,"hard":.06}.get(str(difficulty).lower(),.035)

def simulate_opponent(name: str, elapsed: float, player_wpm: float=0, course_chars: int=100, seed: int|None=None) -> dict:
    speed=target_speed(name,player_wpm,seed)
    progress=progress_curve(speed,elapsed,course_chars)
    return {"profile":name,"wpm":speed,"progress":round(progress,4),"finished":progress>=1}

def calibrate_difficulty(player_history: list[dict]) -> str:
    if not player_history: return "beginner"
    recent=player_history[-10:]
    average=sum(float(x.get("wpm",0)) for x in recent)/len(recent)
    accuracy=sum(float(x.get("accuracy",0)) for x in recent)/len(recent)
    if average>=65 and accuracy>=94: return "expert"
    if average<30 or accuracy<85: return "beginner"
    return "balanced"
