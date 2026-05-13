from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import auth, matches, tips, leaderboard

Base.metadata.create_all(bind=engine)

app = FastAPI(title="VM 2026 Tips", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(matches.router)
app.include_router(tips.router)
app.include_router(leaderboard.router)


@app.get("/")
def root():
    return {"status": "ok", "app": "VM 2026 Tips"}
