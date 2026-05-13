from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel


class MatchOut(BaseModel):
    id: int
    match_number: int
    group: str
    stage: str
    home_team: str
    away_team: str
    kickoff: datetime
    venue: str | None
    home_goals: int | None
    away_goals: int | None
    result_locked: bool

    model_config = {"from_attributes": True}


class MatchResultIn(BaseModel):
    home_goals: int
    away_goals: int
