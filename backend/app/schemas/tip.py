from __future__ import annotations
from pydantic import BaseModel


class TipIn(BaseModel):
    home_goals: int
    away_goals: int


class TipOut(BaseModel):
    id: int
    match_id: int
    home_goals: int
    away_goals: int
    points: int

    model_config = {"from_attributes": True}
