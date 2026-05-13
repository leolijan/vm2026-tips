from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base


class Tip(Base):
    __tablename__ = "tips"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)
    home_goals = Column(Integer, nullable=False)
    away_goals = Column(Integer, nullable=False)

    user = relationship("User", back_populates="tips")
    match = relationship("Match", back_populates="tips")

    __table_args__ = (UniqueConstraint("user_id", "match_id", name="uq_user_match"),)

    @property
    def points(self) -> int:
        match = self.match
        if match.home_goals is None or match.away_goals is None:
            return 0
        if self.home_goals == match.home_goals and self.away_goals == match.away_goals:
            return 3
        tip_outcome = _outcome(self.home_goals, self.away_goals)
        real_outcome = _outcome(match.home_goals, match.away_goals)
        return 1 if tip_outcome == real_outcome else 0


def _outcome(home: int, away: int) -> str:
    if home > away:
        return "H"
    if away > home:
        return "A"
    return "D"
