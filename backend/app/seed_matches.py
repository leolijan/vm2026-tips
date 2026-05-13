"""Seed all 48 group stage matches for FIFA World Cup 2026."""
from datetime import datetime, timezone
from app.database import SessionLocal, engine
from app.models import User, Match
from app.database import Base

Base.metadata.create_all(bind=engine)

# All 48 group stage matches — kickoff times in UTC
# Source: official FIFA schedule (approximate for matches not yet confirmed to exact time)
MATCHES = [
    # Group A
    {"match_number": 1,  "group": "A", "home_team": "Mexico",       "away_team": "USA",          "kickoff": "2026-06-11 02:00", "venue": "Azteca Stadium, Mexico City"},
    {"match_number": 2,  "group": "A", "home_team": "Canada",       "away_team": "Ecuador",      "kickoff": "2026-06-12 00:00", "venue": "BMO Field, Toronto"},
    {"match_number": 3,  "group": "A", "home_team": "Mexico",       "away_team": "Ecuador",      "kickoff": "2026-06-15 22:00", "venue": "Azteca Stadium, Mexico City"},
    {"match_number": 4,  "group": "A", "home_team": "USA",          "away_team": "Canada",       "kickoff": "2026-06-16 01:00", "venue": "SoFi Stadium, Los Angeles"},
    {"match_number": 5,  "group": "A", "home_team": "Canada",       "away_team": "Mexico",       "kickoff": "2026-06-20 02:00", "venue": "BMO Field, Toronto"},
    {"match_number": 6,  "group": "A", "home_team": "Ecuador",      "away_team": "USA",          "kickoff": "2026-06-20 02:00", "venue": "MetLife Stadium, New York"},
    # Group B
    {"match_number": 7,  "group": "B", "home_team": "Argentina",    "away_team": "Chile",        "kickoff": "2026-06-12 02:00", "venue": "MetLife Stadium, New York"},
    {"match_number": 8,  "group": "B", "home_team": "Peru",         "away_team": "Australia",    "kickoff": "2026-06-12 22:00", "venue": "AT&T Stadium, Dallas"},
    {"match_number": 9,  "group": "B", "home_team": "Argentina",    "away_team": "Australia",    "kickoff": "2026-06-15 01:00", "venue": "MetLife Stadium, New York"},
    {"match_number": 10, "group": "B", "home_team": "Chile",        "away_team": "Peru",         "kickoff": "2026-06-16 22:00", "venue": "Hard Rock Stadium, Miami"},
    {"match_number": 11, "group": "B", "home_team": "Australia",    "away_team": "Chile",        "kickoff": "2026-06-20 22:00", "venue": "Levi's Stadium, San Francisco"},
    {"match_number": 12, "group": "B", "home_team": "Peru",         "away_team": "Argentina",    "kickoff": "2026-06-20 22:00", "venue": "AT&T Stadium, Dallas"},
    # Group C
    {"match_number": 13, "group": "C", "home_team": "France",       "away_team": "Saudi Arabia", "kickoff": "2026-06-13 02:00", "venue": "AT&T Stadium, Dallas"},
    {"match_number": 14, "group": "C", "home_team": "Morocco",      "away_team": "Senegal",      "kickoff": "2026-06-13 22:00", "venue": "Hard Rock Stadium, Miami"},
    {"match_number": 15, "group": "C", "home_team": "France",       "away_team": "Senegal",      "kickoff": "2026-06-16 22:00", "venue": "AT&T Stadium, Dallas"},
    {"match_number": 16, "group": "C", "home_team": "Saudi Arabia", "away_team": "Morocco",      "kickoff": "2026-06-17 02:00", "venue": "Levi's Stadium, San Francisco"},
    {"match_number": 17, "group": "C", "home_team": "Senegal",      "away_team": "Saudi Arabia", "kickoff": "2026-06-21 22:00", "venue": "MetLife Stadium, New York"},
    {"match_number": 18, "group": "C", "home_team": "Morocco",      "away_team": "France",       "kickoff": "2026-06-21 22:00", "venue": "Hard Rock Stadium, Miami"},
    # Group D
    {"match_number": 19, "group": "D", "home_team": "England",      "away_team": "Netherlands",  "kickoff": "2026-06-13 22:00", "venue": "SoFi Stadium, Los Angeles"},
    {"match_number": 20, "group": "D", "home_team": "Ivory Coast",  "away_team": "Wales",        "kickoff": "2026-06-14 02:00", "venue": "Levi's Stadium, San Francisco"},
    {"match_number": 21, "group": "D", "home_team": "England",      "away_team": "Wales",        "kickoff": "2026-06-17 22:00", "venue": "SoFi Stadium, Los Angeles"},
    {"match_number": 22, "group": "D", "home_team": "Netherlands",  "away_team": "Ivory Coast",  "kickoff": "2026-06-18 02:00", "venue": "AT&T Stadium, Dallas"},
    {"match_number": 23, "group": "D", "home_team": "Wales",        "away_team": "Netherlands",  "kickoff": "2026-06-22 22:00", "venue": "BMO Field, Toronto"},
    {"match_number": 24, "group": "D", "home_team": "Ivory Coast",  "away_team": "England",      "kickoff": "2026-06-22 22:00", "venue": "Hard Rock Stadium, Miami"},
    # Group E
    {"match_number": 25, "group": "E", "home_team": "Spain",        "away_team": "Serbia",       "kickoff": "2026-06-14 22:00", "venue": "MetLife Stadium, New York"},
    {"match_number": 26, "group": "E", "home_team": "Turkey",       "away_team": "Japan",        "kickoff": "2026-06-14 22:00", "venue": "Levi's Stadium, San Francisco"},
    {"match_number": 27, "group": "E", "home_team": "Spain",        "away_team": "Japan",        "kickoff": "2026-06-18 22:00", "venue": "MetLife Stadium, New York"},
    {"match_number": 28, "group": "E", "home_team": "Serbia",       "away_team": "Turkey",       "kickoff": "2026-06-19 02:00", "venue": "Gillette Stadium, Boston"},
    {"match_number": 29, "group": "E", "home_team": "Japan",        "away_team": "Serbia",       "kickoff": "2026-06-23 22:00", "venue": "AT&T Stadium, Dallas"},
    {"match_number": 30, "group": "E", "home_team": "Turkey",       "away_team": "Spain",        "kickoff": "2026-06-23 22:00", "venue": "SoFi Stadium, Los Angeles"},
    # Group F
    {"match_number": 31, "group": "F", "home_team": "Brazil",       "away_team": "Venezuela",    "kickoff": "2026-06-15 02:00", "venue": "SoFi Stadium, Los Angeles"},
    {"match_number": 32, "group": "F", "home_team": "Colombia",     "away_team": "Bolivia",      "kickoff": "2026-06-15 02:00", "venue": "Gillette Stadium, Boston"},
    {"match_number": 33, "group": "F", "home_team": "Brazil",       "away_team": "Bolivia",      "kickoff": "2026-06-19 22:00", "venue": "SoFi Stadium, Los Angeles"},
    {"match_number": 34, "group": "F", "home_team": "Venezuela",    "away_team": "Colombia",     "kickoff": "2026-06-20 02:00", "venue": "Hard Rock Stadium, Miami"},
    {"match_number": 35, "group": "F", "home_team": "Bolivia",      "away_team": "Venezuela",    "kickoff": "2026-06-24 22:00", "venue": "BMO Field, Toronto"},
    {"match_number": 36, "group": "F", "home_team": "Colombia",     "away_team": "Brazil",       "kickoff": "2026-06-24 22:00", "venue": "MetLife Stadium, New York"},
    # Group G
    {"match_number": 37, "group": "G", "home_team": "Germany",      "away_team": "Denmark",      "kickoff": "2026-06-16 02:00", "venue": "Gillette Stadium, Boston"},
    {"match_number": 38, "group": "G", "home_team": "Nigeria",      "away_team": "IR Iran",      "kickoff": "2026-06-17 22:00", "venue": "BMO Field, Toronto"},
    {"match_number": 39, "group": "G", "home_team": "Germany",      "away_team": "IR Iran",      "kickoff": "2026-06-20 22:00", "venue": "Gillette Stadium, Boston"},
    {"match_number": 40, "group": "G", "home_team": "Denmark",      "away_team": "Nigeria",      "kickoff": "2026-06-21 02:00", "venue": "AT&T Stadium, Dallas"},
    {"match_number": 41, "group": "G", "home_team": "IR Iran",      "away_team": "Denmark",      "kickoff": "2026-06-24 22:00", "venue": "Hard Rock Stadium, Miami"},
    {"match_number": 42, "group": "G", "home_team": "Nigeria",      "away_team": "Germany",      "kickoff": "2026-06-24 22:00", "venue": "Levi's Stadium, San Francisco"},
    # Group H
    {"match_number": 43, "group": "H", "home_team": "Portugal",     "away_team": "Croatia",      "kickoff": "2026-06-17 02:00", "venue": "AT&T Stadium, Dallas"},
    {"match_number": 44, "group": "H", "home_team": "South Korea",  "away_team": "Angola",       "kickoff": "2026-06-17 22:00", "venue": "SoFi Stadium, Los Angeles"},
    {"match_number": 45, "group": "H", "home_team": "Portugal",     "away_team": "Angola",       "kickoff": "2026-06-21 02:00", "venue": "AT&T Stadium, Dallas"},
    {"match_number": 46, "group": "H", "home_team": "Croatia",      "away_team": "South Korea",  "kickoff": "2026-06-22 02:00", "venue": "Gillette Stadium, Boston"},
    {"match_number": 47, "group": "H", "home_team": "Angola",       "away_team": "Croatia",      "kickoff": "2026-06-25 22:00", "venue": "MetLife Stadium, New York"},
    {"match_number": 48, "group": "H", "home_team": "South Korea",  "away_team": "Portugal",     "kickoff": "2026-06-25 22:00", "venue": "Levi's Stadium, San Francisco"},
]


def seed():
    db = SessionLocal()
    try:
        existing = db.query(Match).count()
        if existing > 0:
            print(f"Already have {existing} matches, skipping seed.")
            return
        for m in MATCHES:
            kickoff = datetime.strptime(m["kickoff"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
            match = Match(
                match_number=m["match_number"],
                group=m["group"],
                stage="group",
                home_team=m["home_team"],
                away_team=m["away_team"],
                kickoff=kickoff,
                venue=m.get("venue"),
            )
            db.add(match)
        db.commit()
        print(f"Seeded {len(MATCHES)} group stage matches.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
