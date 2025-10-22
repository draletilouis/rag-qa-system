@echo off
echo ========================================
echo   RAG Q&A System - Development Server
echo ========================================
echo.

REM Activate virtual environment
call venv\Scripts\activate

REM Check if activation worked
if errorlevel 1 (
    echo  Failed to activate virtual environment
    echo Please run: python -m venv venv
    pause
    exit /b 1
)

echo ✓ Virtual environment activated
echo.

REM Start the server
echo Starting FastAPI server...
echo Press CTRL+C to stop
echo.

python -m uvicorn api.main:app --reload --host 127.0.0.1 --port 8000

pause