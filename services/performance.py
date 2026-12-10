"""Performance summaries and consistency scoring for typing sessions."""
import math

def consistency_score(samples: list[float]) -> float:
    values=[max(0,float(x)) for x in samples]
    if len(values)<2: return 100.0 if values else 0.0
    average=sum(values)/len(values)
    if average==0: return 0.0
    variance=sum((value-average)**2 for value in values)/len(values)
    deviation=math.sqrt(variance)
    return round(max(0,min(100,100*(1-deviation/average))),1)

def speed_bands(samples: list[dict]) -> dict:
    values=[float(row.get("wpm",0)) for row in samples]
    if not values: return {"slow":0,"steady":0,"fast":0}
    return {"slow":sum(x<30 for x in values),"steady":sum(30<=x<60 for x in values),"fast":sum(x>=60 for x in values)}

def improvement_rate(first: float,last: float) -> float:
    start=float(first); finish=float(last)
    if start<=0: return 0.0 if finish<=0 else 100.0
    return round((finish-start)/start*100,1)

def session_grade(wpm: float,accuracy: float) -> str:
    speed=max(0,float(wpm)); precision=max(0,min(100,float(accuracy)))
    score=min(100,speed*0.7)+precision*0.3
    if score>=85: return "A"
    if score>=70: return "B"
    if score>=55: return "C"
    if score>=40: return "D"
    return "E"
