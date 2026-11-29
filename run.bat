@echo off
setlocal enabledelayedexpansion

title Cognevance Technologies - AI Chatbot System
cls

echo ============================================================
echo   COGNEVANCE TECHNOLOGIES - AI ^& ML PROJECT LEVEL 2
echo   Intelligent AI Chatbot using Natural Language Processing
echo   Candidate: Aniket
echo ============================================================
echo.

:: 1. Check Python
echo [1/4] Checking Python environment...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not detected in your PATH.
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
python --version

:: 2. Check if required packages are already available
echo.
echo [2/4] Verifying NLP and web dependencies...
python -c "import flask, sklearn, nltk, numpy" >nul 2>&1
if errorlevel 1 (
    echo Dependencies not found. Installing requirements (first run only, please wait)...
    pip install -r requirements.txt --disable-pip-version-check
) else (
    echo All required packages are verified and ready.
)

:: 3. Check / Train NLP Model
echo.
echo [3/4] Checking NLP intent classification model...
if not exist "models\chatbot_model.pkl" (
    echo Model artifact missing. Training model from data\intents.json...
    python train.py
) else (
    echo Trained model artifact verified.
)

:: 4. Launch Browser & Server
echo.
echo [4/4] Launching 3D Neural Interface...
echo Local Address: http://127.0.0.1:5000
echo.
echo ============================================================
echo   Server is running! Default browser opening now.
echo   Press CTRL+C in this terminal window to stop the server.
echo ============================================================
echo.

:: Open default browser
start "" http://127.0.0.1:5000

:: Run Flask server directly
python app.py

pause
