@echo off
echo ========================================
echo Starting User Submission App (Development)
echo ========================================
echo.

echo Starting Backend (Flask)...
start cmd /k "cd backend && python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && python app.py"

timeout /t 3 /nobreak > nul

echo Starting Frontend (React + Vite)...
start cmd /k "cd frontend && pnpm install && pnpm dev"

echo.
echo ========================================
echo Both servers are starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:5173
echo ========================================

