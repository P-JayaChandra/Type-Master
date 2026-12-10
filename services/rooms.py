"""Private room-code creation and membership validation."""
import secrets
import string

ALPHABET=string.ascii_uppercase+"23456789"

def create_room_code(length: int=6) -> str:
    size=max(4,min(10,int(length)))
    return "".join(secrets.choice(ALPHABET) for _ in range(size))

def normalize_room_code(value: str) -> str:
    code="".join(str(value or "").upper().split())
    if not 4<=len(code)<=10 or any(char not in ALPHABET for char in code): raise ValueError("Invalid room code")
    return code

def can_join(room: dict,player_id: str) -> tuple[bool,str]:
    if room.get("status")!="waiting": return False,"room_not_waiting"
    members=set(room.get("members",[]))
    if str(player_id) in members: return True,"already_joined"
    if len(members)>=max(2,min(8,int(room.get("capacity",4)))): return False,"room_full"
    return True,"available"

def add_member(room: dict,player_id: str) -> dict:
    allowed,reason=can_join(room,player_id)
    if not allowed: raise ValueError(reason)
    updated=dict(room); updated["members"]=list(dict.fromkeys([*room.get("members",[]),str(player_id)]))
    return updated
