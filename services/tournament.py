"""Single-elimination bracket construction and match advancement."""
import math

def bracket_size(players: int) -> int:
    count=max(2,int(players)); return 1 << (count-1).bit_length()

def seed_players(players: list[dict]) -> list[dict]:
    ordered=sorted(players,key=lambda p:(-int(p.get("rating",0)),str(p.get("name","" )).casefold()))
    return [{**player,"seed":index} for index,player in enumerate(ordered,1)]

def build_round_one(players: list[dict]) -> list[dict]:
    seeded=seed_players(players); size=bracket_size(len(seeded)); seeded += [{"name":"BYE","bye":True,"seed":None}]*(size-len(seeded))
    matches=[]
    for index in range(size//2):
        left=seeded[index]; right=seeded[size-1-index]
        winner=left if right.get("bye") else right if left.get("bye") else None
        matches.append({"match":index+1,"player_a":left,"player_b":right,"winner":winner})
    return matches

def advance_winner(match: dict, winner_name: str) -> dict:
    names={match.get("player_a",{}).get("name"),match.get("player_b",{}).get("name")}
    if winner_name not in names: raise ValueError("Winner must belong to the match")
    return {"match":match.get("match"),"winner":winner_name,"completed":True}

def rounds_required(players: int) -> int:
    return int(math.ceil(math.log2(max(2,int(players)))))
