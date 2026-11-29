"""
Flask REST API and Web Application Server
Cognevance Technologies - Level 2 AI Chatbot
Author: Aniket
"""

import os
import time
from flask import Flask, render_template, request, jsonify
from nlp_engine import NLPEngine

app = Flask(__name__)

# Initialize NLP Engine
nlp_engine = NLPEngine()
nlp_engine.load_model()

@app.route("/")
def index():
    """Serve the single-file master 3D cinematic dashboard."""
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    """
    Inference endpoint:
    Accepts: { "message": "user text" }
    Returns: response, intent, confidence, processing_time_ms, tokens
    """
    start_time = time.time()
    data = request.get_json(force=True, silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({
            "response": "Please enter a message to begin the conversation.",
            "intent": "empty",
            "confidence": 1.0,
            "latency_ms": 1.0,
            "tokens": []
        })

    tag, confidence, response, tokens = nlp_engine.predict_intent(message)
    latency_ms = round((time.time() - start_time) * 1000, 2)

    return jsonify({
        "response": response,
        "intent": tag,
        "confidence": round(confidence * 100, 1),
        "latency_ms": latency_ms,
        "tokens": tokens,
        "status": "success"
    })

@app.route("/api/stats", methods=["GET"])
def stats():
    """System and NLP telemetry metadata."""
    return jsonify({
        "intents_count": len(nlp_engine.classes),
        "classes": nlp_engine.classes,
        "architecture": "NLTK + TF-IDF + Logistic Classifier",
        "graphics_engine": "Three.js Point-by-Point BufferGeometry Synthesis"
    })

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 LAUNCHING COGNEVANCE AI CHATBOT SERVER")
    print("   Local Address: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(host="127.0.0.1", port=5000, debug=False)
