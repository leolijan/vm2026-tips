from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.match import Match
from app.models.tip import Tip
from app.models.user import User
from app.schemas.tip import TipIn, TipOut
from app.auth import get_current_user

router = APIRouter(prefix="/tips", tags=["tips"])


@router.put("/{match_id}", response_model=TipOut)
def upsert_tip(
    match_id: int,
    body: TipIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    match = db.get(Match, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    kickoff = match.kickoff.replace(tzinfo=timezone.utc) if match.kickoff.tzinfo is None else match.kickoff
    if kickoff <= datetime.now(timezone.utc) or match.result_locked:
        raise HTTPException(status_code=400, detail="Tipping is closed for this match")

    tip = db.query(Tip).filter(Tip.user_id == current_user.id, Tip.match_id == match_id).first()
    if tip:
        tip.home_goals = body.home_goals
        tip.away_goals = body.away_goals
    else:
        tip = Tip(user_id=current_user.id, match_id=match_id, **body.model_dump())
        db.add(tip)
    db.commit()
    db.refresh(tip)
    return tip


@router.get("/my", response_model=list[TipOut])
def my_tips(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Tip).filter(Tip.user_id == current_user.id).all()


@router.get("/{match_id}", response_model=list[dict])
def tips_for_match(
    match_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    match = db.get(Match, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    tips = db.query(Tip).filter(Tip.match_id == match_id).all()
    return [
        {
            "username": t.user.username,
            "home_goals": t.home_goals,
            "away_goals": t.away_goals,
            "points": t.points if match.result_locked else None,
        }
        for t in tips
    ]
