@echo off

echo ========================================
echo   FEDERATED MULTI-AGENT AI SYSTEM
echo ========================================

echo.
echo Starting Backend...
start cmd /k "cd /d C:\Users\Priyam\Desktop\federated-agent-system && call venv\Scripts\activate && uvicorn backend.main:app --reload"

timeout /t 3 /nobreak >nul

echo Starting Frontend...
start cmd /k "cd /d C:\Users\Priyam\Desktop\federated-agent-system\frontend && npm run dev"

echo.
echo ========================================
echo   Backend + Frontend Started
echo ========================================
echo.
pause