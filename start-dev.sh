#!/bin/bash

echo "========================================"
echo "Starting User Submission App (Development)"
echo "========================================"
echo ""

# Start backend in a new terminal
echo "Starting Backend (Flask)..."
osascript -e 'tell app "Terminal" to do script "cd '"$(pwd)"'/backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python app.py"' 2>/dev/null || gnome-terminal -- bash -c "cd $(pwd)/backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python app.py; exec bash" 2>/dev/null || xterm -e "cd $(pwd)/backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python app.py" 2>/dev/null &

sleep 3

# Start frontend in a new terminal
echo "Starting Frontend (React + Vite)..."
osascript -e 'tell app "Terminal" to do script "cd '"$(pwd)"'/frontend && pnpm install && pnpm dev"' 2>/dev/null || gnome-terminal -- bash -c "cd $(pwd)/frontend && pnpm install && pnpm dev; exec bash" 2>/dev/null || xterm -e "cd $(pwd)/frontend && pnpm install && pnpm dev" 2>/dev/null &

echo ""
echo "========================================"
echo "Both servers are starting..."
echo "Backend: http://localhost:5000"
echo "Frontend: http://localhost:5173"
echo "========================================"

