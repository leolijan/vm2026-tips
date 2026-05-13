"""Run: python make_admin.py <username>"""
import sys
from app.database import SessionLocal
from app.models.user import User

if len(sys.argv) != 2:
    print("Usage: python make_admin.py <username>")
    sys.exit(1)

username = sys.argv[1]
db = SessionLocal()
user = db.query(User).filter(User.username == username).first()
if not user:
    print(f"User '{username}' not found")
    sys.exit(1)
user.is_admin = True
db.commit()
print(f"'{username}' is now admin.")
