#!/bin/bash
set -e

ROOT="$(cd "$(dirname "$0")" && pwd)"

echo "=== VM 2026 Tips – Startar ==="

# Backend
cd "$ROOT/backend"
if [ ! -d ".venv" ]; then
  echo "Skapar Python virtual environment..."
  python3 -m venv .venv
  .venv/bin/pip install -q -r requirements.txt
fi
source .venv/bin/activate
echo "Seedar matcher..."
python -m app.seed_matches
echo "Startar backend på http://localhost:8000 ..."
uvicorn app.main:app --reload --port 8001 &
BACKEND_PID=$!

# Frontend
cd "$ROOT/frontend"
echo "Startar frontend på http://localhost:5173 ..."
npm run dev &
FRONTEND_PID=$!

echo ""
echo "Backend:  http://localhost:8001"
echo "Frontend: http://localhost:5173"
echo "API docs: http://localhost:8001/docs"
echo ""
echo "Tryck Ctrl+C för att stänga av"

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null" EXIT
wait
