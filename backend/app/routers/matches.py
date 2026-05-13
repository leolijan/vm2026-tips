from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.match import Match
from app.models.user import User
from app.schemas.match import MatchOut, MatchResultIn
from app.auth import get_current_user, require_admin

router = APIRouter(prefix="/matches", tags=["matches"])


@router.get("/", response_model=list[MatchOut])
def list_matches(stage: str | None = None, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    q = db.query(Match)
    if stage:
        q = q.filter(Match.stage == stage)
    return q.order_by(Match.kickoff).all()


@router.post("/{match_id}/result", response_model=MatchOut)
def set_result(
    match_id: int,
    body: MatchResultIn,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    match = db.get(Match, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    match.home_goals = body.home_goals
    match.away_goals = body.away_goals
    match.result_locked = True
    db.commit()
    db.refresh(match)
    return match
