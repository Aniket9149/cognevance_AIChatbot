#!/bin/bash
# Cognevance Technologies - AI & ML Project Level 2
# 1-Click Auto Setup & Launcher for Linux and macOS

echo "============================================================"
echo "  COGNEVANCE TECHNOLOGIES - AI & ML PROJECT LEVEL 2"
echo "  Intelligent AI Chatbot using Natural Language Processing"
echo "  Candidate: Aniket"
echo "============================================================"
echo ""

# 1. Check Python
echo "[1/5] Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] python3 could not be found. Please install Python 3.8+."
    exit 1
fi
python3 --version

# 2. Virtual Environment
echo ""
echo "[2/5] Setting up virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

# 3. Activate and Install
echo ""
echo "[3/5] Installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt --quiet

# 4. Check/Train Model
echo ""
echo "[4/5] Checking NLP model..."
if [ ! -f "models/chatbot_model.pkl" ]; then
    python train.py
fi

# 5. Launch
echo ""
echo "[5/5] Starting server at http://127.0.0.1:5000..."
if which xdg-open > /dev/null; then
    xdg-open http://127.0.0.1:5000 &
elif which open > /dev/null; then
    open http://127.0.0.1:5000 &
fi

python app.py
