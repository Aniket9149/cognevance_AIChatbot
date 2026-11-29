# AI Chatbot using Natural Language Processing (NLP)

> **Cognevance Technologies** - Artificial Intelligence & Machine Learning Project (Level 2: Intermediate)

## Project Overview

An intelligent conversational agent built using Natural Language Processing (NLP) techniques, a statistical intent classification pipeline, and a modern 3D procedural mathematical interface.

The system is fully self-contained: evaluators can run the complete application on their own machine with a single click using the provided `run.bat` (Windows) or `run.sh` (Linux/macOS) launcher.

---

## Key Highlights

1. **Modular NLP Architecture:** Tokenization, text normalization, TF-IDF vectorization, and multinomial intent classification with real-time confidence scores.
2. **Procedural 3D Visual Interface:** Built from scratch using Three.js with pure mathematical coordinate formulas (Fibonacci lattice, trigonometric orbital rings, and dynamic kinetic waveforms). Zero external 3D files needed.
3. **1-Click Auto Setup:** No manual virtual environment creation or package commands required. The launcher configures everything automatically.
4. **REST API Backend:** Lightweight Flask server with live telemetry metrics (intent, confidence, inference latency).

---

## Repository Structure

```
cognevance_AIChatbot/
├── data/
│   └── intents.json             # Conversational intent dataset
├── models/
│   ├── chatbot_model.pkl        # Serialized trained NLP model
│   └── metadata.json            # Training metrics and telemetry
├── templates/
│   └── index.html               # 3D cinematic dashboard (single-file)
├── reports/
│   └── PROJECT_REPORT.md        # Detailed technical project report
├── app.py                       # Flask REST API server
├── nlp_engine.py                # Preprocessing and prediction engine
├── train.py                     # Model training and validation
├── run.bat                      # 1-Click Auto Setup (Windows)
├── run.sh                       # 1-Click Auto Setup (Linux/macOS)
├── requirements.txt             # Dependencies
├── .gitignore                   # Git ignore file
└── README.md                    # Project documentation
```

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.8+ | Core programming language |
| Flask | Lightweight REST API and web application server |
| Scikit-learn | TF-IDF vectorization and Logistic Regression classification |
| NLTK | Natural Language Toolkit for linguistic processing |
| Three.js | Point-by-point procedural 3D WebGL graphics |
| HTML5 / CSS3 | Glassmorphism UI and responsive HUD layout |

---

## How to Run (1-Click Automated Setup)

### Option A: Windows (Recommended)
Simply double-click:
```bat
run.bat
```
The script will automatically:
1. Verify Python installation.
2. Create an isolated virtual environment (`venv`).
3. Install all required dependencies.
4. Verify or train the NLP model.
5. Launch the local server and pop open your default web browser to `http://127.0.0.1:5000`.

### Option B: Linux / macOS
Open a terminal in the project folder and run:
```bash
chmod +x run.sh
./run.sh
```

### Option C: Manual Execution
If you prefer running commands manually:
```bash
pip install -r requirements.txt
python train.py
python app.py
```
Then navigate to `http://127.0.0.1:5000` in your web browser.

---

## NLP Processing Pipeline

```
User Query Input
      |
      v
Text Normalization (Lowercasing, Punctuation Stripping, Tokenization)
      |
      v
TF-IDF N-Gram Vectorization (Unigrams + Bigrams)
      |
      v
Multinomial Classifier Probability Calculation
      |
      +---> Confidence >= 28%: Map to Best Response Candidate
      |
      +---> Confidence < 28%: Trigger Intelligent Clarification Fallback
```

---

## Author & Acknowledgments

- **Author:** Aniket (Cognevance Technologies AI & ML Internship Program)
- **Technical Reviewer:** Mr. Panda (Architecture QA and mathematical design review)

## Contact

For queries or evaluation support: support@cognevance.online
