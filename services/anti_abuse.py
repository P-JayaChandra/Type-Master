"""Basic result-integrity checks for locally submitted race results."""
from dataclasses import dataclass

@dataclass(frozen=True)
class IntegrityReport:
    accepted: bool
    risk_score: int
    reasons: tuple[str,...]

def inspect_result(wpm: float, accuracy: float, duration: float, typed_chars: int|None=None) -> IntegrityReport:
    risks=[]; score=0
    speed=float(wpm); precision=float(accuracy); elapsed=float(duration)
    if speed<0 or speed>300: risks.append("wpm_out_of_range"); score+=60
    if precision<0 or precision>100: risks.append("accuracy_out_of_range"); score+=60
    if elapsed<0 or elapsed>3600: risks.append("duration_out_of_range"); score+=50
    if speed>180 and precision<40: risks.append("implausible_speed_accuracy_pair"); score+=35
    if typed_chars is not None and elapsed>0:
        observed=float(typed_chars)/(elapsed/60)
        if observed>speed*5+25: risks.append("character_rate_mismatch"); score+=30
    return IntegrityReport(score<50,score,tuple(risks))

def sanitize_client_metadata(value: dict) -> dict:
    if not isinstance(value,dict): return {}
    allowed={"client_version","platform","viewport","input_method"}
    clean={}
    for key in allowed:
        item=value.get(key)
        if isinstance(item,(str,int,float)) and len(str(item))<=80: clean[key]=item
    return clean

def result_consistency(result: dict) -> list[str]:
    issues=[]
    if int(result.get("place",4)) not in range(1,5): issues.append("invalid_placement")
    if float(result.get("duration",0))<=0: issues.append("non_positive_duration")
    if int(result.get("wpm",0))==0 and float(result.get("accuracy",0))>0: issues.append("zero_speed_with_accuracy")
    return issues
