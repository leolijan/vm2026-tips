from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.tip import Tip
from app.auth import get_current_user

router = APIRouter(prefix="/leaderboard", tags=["leaderboard"])


@router.get("/")
def leaderboard(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    users = db.query(User).all()
    result = []
    for user in users:
        tips = db.query(Tip).filter(Tip.user_id == user.id).all()
        total = sum(t.points for t in tips)
        correct_score = sum(1 for t in tips if t.points == 3)
        correct_outcome = sum(1 for t in tips if t.points == 1)
        tipped = len(tips)
        result.append(
            {
                "user_id": user.id,
                "username": user.username,
                "points": total,
                "correct_score": correct_score,
                "correct_outcome": correct_outcome,
                "tipped": tipped,
            }
        )
    result.sort(key=lambda x: (-x["points"], -x["correct_score"], x["username"]))
    for i, entry in enumerate(result):
        entry["rank"] = i + 1
    return result
