@echo off
setlocal enabledelayedexpansion

title Cognevance Technologies - AI Chatbot System
cls

echo ============================================================
echo   COGNEVANCE TECHNOLOGIES - AI & ML PROJECT LEVEL 2
echo   Intelligent AI Chatbot using Natural Language Processing
echo   Candidate: Aniket
echo ============================================================
echo.

:: 1. Check Python availability
echo [1/5] Checking Python environment...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not detected in your PATH.
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)
python --version

:: 2. Setup Virtual Environment
echo.
echo [2/5] Setting up local virtual environment...
if not exist "venv" (
    echo Creating isolated virtual environment in .\venv...
    python -m venv venv
) else (
    echo Virtual environment already exists.
)

:: 3. Activate Virtual Environment & Install Requirements
echo.
echo [3/5] Activating environment and verifying dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt --quiet --disable-pip-version-check

:: 4. Verify / Train NLP Model
echo.
echo [4/5] Checking NLP intent classification model...
if not exist "models\chatbot_model.pkl" (
    echo Model artifact missing. Training NLP pipeline from data\intents.json...
    python train.py
) else (
    echo Trained model artifact verified.
)

:: 5. Launch Browser & Server
echo.
echo [5/5] Launching 3D Neural Interface...
echo Local Address: http://127.0.0.1:5000
echo.
echo ============================================================
echo   Press CTRL+C in this terminal window to stop the server
echo ============================================================
echo.

:: Wait 1.5 seconds then pop open browser
start "" http://127.0.0.1:5000

:: Run Flask App
python app.py

pause
