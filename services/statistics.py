"""Race analytics aggregations with defensive handling of empty histories."""
from collections import defaultdict
from statistics import mean,median

def summarize(results: list[dict]) -> dict:
    if not results: return {"races":0,"average_wpm":0,"best_wpm":0,"average_accuracy":0,"wins":0,"win_rate":0}
    speeds=[max(0,float(r.get("wpm",0))) for r in results]
    accuracy=[max(0,min(100,float(r.get("accuracy",0)))) for r in results]
    wins=sum(int(r.get("place",4))==1 for r in results)
    return {"races":len(results),"average_wpm":round(mean(speeds),1),"best_wpm":round(max(speeds),1),"median_wpm":round(median(speeds),1),"average_accuracy":round(mean(accuracy),1),"wins":wins,"win_rate":round(wins/len(results)*100,1)}

def group_by_difficulty(results: list[dict]) -> dict:
    groups=defaultdict(list)
    for row in results: groups[str(row.get("difficulty","unknown"))].append(row)
    return {key:summarize(value) for key,value in sorted(groups.items())}

def recent_trend(results: list[dict], window: int=5) -> dict:
    rows=results[-max(1,min(30,int(window))):]
    if len(rows)<2: return {"direction":"steady","change":0.0,"samples":len(rows)}
    first=float(rows[0].get("wpm",0)); last=float(rows[-1].get("wpm",0))
    change=round(last-first,1)
    return {"direction":"up" if change>0 else "down" if change<0 else "steady","change":change,"samples":len(rows)}

def percentile(values: list[float], fraction: float) -> float:
    if not values: return 0.0
    ordered=sorted(float(v) for v in values)
    rank=max(0,min(len(ordered)-1,round((len(ordered)-1)*fraction)))
    return ordered[rank]
