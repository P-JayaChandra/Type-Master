"""Competitive rating updates and division assignment."""
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class RatingChange:
    before: int
    after: int
    delta: int
    expected_score: float
    actual_score: float

def expected_score(player_rating: float, opponent_rating: float) -> float:
    difference=max(-1200,min(1200,float(opponent_rating)-float(player_rating)))
    return 1.0/(1.0+10.0**(difference/400.0))

def update_rating(player_rating: int, opponent_rating: int, actual_score: float, k_factor: int=32) -> RatingChange:
    before=max(100,min(4000,int(player_rating)))
    score=max(0.0,min(1.0,float(actual_score)))
    expected=expected_score(before,opponent_rating)
    after=max(100,min(4000,round(before+max(8,min(64,int(k_factor)))*(score-expected))))
    return RatingChange(before,after,after-before,expected,score)

def division_for_rating(rating: int) -> str:
    value=max(0,int(rating))
    if value<800: return "Rookie"
    if value<1100: return "Bronze"
    if value<1450: return "Silver"
    if value<1800: return "Gold"
    if value<2200: return "Platinum"
    if value<2700: return "Diamond"
    return "Master"

def rating_history(values: list[int]) -> dict:
    clean=[max(0,int(x)) for x in values]
    if not clean: return {"current":0,"peak":0,"change":0,"samples":0}
    return {"current":clean[-1],"peak":max(clean),"change":clean[-1]-clean[0],"samples":len(clean)}

def placement_score(position: int, field_size: int) -> float:
    size=max(1,int(field_size)); place=max(1,min(size,int(position)))
    return (size-place)/max(1,size-1)
