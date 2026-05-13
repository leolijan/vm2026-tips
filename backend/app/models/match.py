from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.orm import relationship
from app.database import Base


class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    match_number = Column(Integer, unique=True, nullable=False)
    group = Column(String, nullable=False)  # "A", "B", ... or "R16", "QF", "SF", "F"
    stage = Column(String, default="group")  # "group" or "knockout"
    home_team = Column(String, nullable=False)
    away_team = Column(String, nullable=False)
    kickoff = Column(DateTime, nullable=False)
    venue = Column(String, nullable=True)

    # Results (null until played)
    home_goals = Column(Integer, nullable=True)
    away_goals = Column(Integer, nullable=True)
    result_locked = Column(Boolean, default=False)  # True when admin has set result

    tips = relationship("Tip", back_populates="match")
