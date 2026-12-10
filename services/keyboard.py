"""Keyboard-layout analysis and per-key practice recommendations."""
from collections import Counter

HOME_ROW=set("asdfjkl;")
LEFT_HAND=set("qwertasdfgzxcvb")
RIGHT_HAND=set("yuiophjklnm")

def key_frequency(text: str) -> dict:
    counts=Counter(ch.lower() for ch in str(text) if ch.isalpha())
    total=sum(counts.values())
    return {key:{"count":value,"share":round(value/total,4) if total else 0} for key,value in sorted(counts.items())}

def hand_balance(text: str) -> dict:
    letters=[ch.lower() for ch in str(text) if ch.isalpha()]
    left=sum(ch in LEFT_HAND for ch in letters); right=sum(ch in RIGHT_HAND for ch in letters)
    total=left+right
    return {"left":left,"right":right,"left_share":round(left/total,3) if total else .5,"right_share":round(right/total,3) if total else .5}

def home_row_share(text: str) -> float:
    letters=[ch.lower() for ch in str(text) if ch.isalpha()]
    return sum(ch in HOME_ROW for ch in letters)/len(letters) if letters else 0.0

def weakest_keys(errors: dict[str,int], limit: int=5) -> list[dict]:
    ranked=sorted(((str(key).lower(),max(0,int(value))) for key,value in errors.items()),key=lambda pair:(-pair[1],pair[0]))
    return [{"key":key,"errors":count} for key,count in ranked[:max(1,min(20,int(limit)))]]

def practice_words_for_keys(keys: list[str], vocabulary: list[str], limit: int=12) -> list[str]:
    targets={str(key).lower() for key in keys}; matches=[]
    for word in vocabulary:
        normalized=str(word).lower()
        if normalized and any(key in normalized for key in targets): matches.append(str(word))
        if len(matches)>=max(1,min(50,int(limit))): break
    return matches
