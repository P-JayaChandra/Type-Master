"""Leaderboard ranking, tie-breaking and presentation helpers."""
from collections import defaultdict

def personal_bests(results: list[dict]) -> list[dict]:
    players=defaultdict(list)
    for row in results: players[str(row.get("player_name","Player"))].append(row)
    board=[]
    for name,rows in players.items():
        best=max(rows,key=lambda r:(int(r.get("wpm",0)),float(r.get("accuracy",0))))
        board.append({"player_name":name,"best_wpm":int(best.get("wpm",0)),"accuracy":float(best.get("accuracy",0)),"races":len(rows),"wins":sum(int(x.get("place",4))==1 for x in rows)})
    return sorted(board,key=lambda x:(-x["best_wpm"],-x["accuracy"],x["player_name"].casefold()))

def top_players(results: list[dict], limit: int=10) -> list[dict]:
    return personal_bests(results)[:max(1,min(100,int(limit)))]

def rank_for_player(board: list[dict], name: str) -> int|None:
    target=name.casefold()
    for index,row in enumerate(board,1):
        if row["player_name"].casefold()==target: return index
    return None

def leaderboard_delta(current: list[dict], previous: list[dict]) -> dict:
    old={row["player_name"]:i for i,row in enumerate(previous,1)}
    changes=[]
    for index,row in enumerate(current,1):
        before=old.get(row["player_name"])
        changes.append({"player_name":row["player_name"],"rank":index,"previous_rank":before,"movement":None if before is None else before-index})
    return {"changes":changes,"new_entries":[x["player_name"] for x in changes if x["previous_rank"] is None]}
