"""Practice-session planning, pacing and feedback helpers."""
from dataclasses import dataclass

@dataclass(frozen=True)
class PracticePlan:
    duration_seconds: int
    target_wpm: int
    target_accuracy: float
    focus: str

def build_plan(current_wpm: float, accuracy: float, duration: int=60) -> PracticePlan:
    speed=max(0,min(300,float(current_wpm))); precision=max(0,min(100,float(accuracy)))
    focus="accuracy" if precision<92 else "consistency" if speed<40 else "speed_control"
    return PracticePlan(max(15,min(600,int(duration))),max(10,round(speed+5)),min(99.5,max(90,precision+1)),focus)

def pace_targets(target_wpm: int, seconds: int=60) -> list[dict]:
    speed=max(1,min(300,int(target_wpm))); duration=max(15,min(600,int(seconds)))
    points=[]
    for elapsed in range(5,duration+1,5):
        points.append({"seconds":elapsed,"expected_characters":round(speed*5*elapsed/60)})
    return points

def classify_session(wpm: float, accuracy: float, errors: int) -> str:
    if accuracy>=98 and wpm>=60: return "excellent"
    if accuracy>=94: return "steady"
    if errors>10: return "careful_typing"
    return "accuracy_focus"

def feedback_for_result(wpm: float, accuracy: float, previous_best: float=0) -> list[str]:
    notes=[]
    if wpm>previous_best: notes.append("New personal speed record")
    if accuracy<90: notes.append("Slow down slightly and prioritize correct characters")
    elif accuracy>=98: notes.append("Excellent accuracy; keep this consistency")
    if wpm<30: notes.append("Short daily practice sessions can build rhythm")
    elif wpm>=80: notes.append("Strong speed; maintain control on punctuation")
    return notes or ["Good session. Keep building a consistent practice habit."]
