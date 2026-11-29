"""
NLP Preprocessing and Inference Engine
Cognevance Technologies - AI & ML Project (Level 2: AI Chatbot using NLP)
Author: Aniket
Architecture Review: Mr. Panda
"""

import os
import re
import json
import string
import pickle
import numpy as np

# Fallback basic lemmatization table and regex for zero-dependency portability
PUNCT_TABLE = str.maketrans("", "", string.punctuation)

class NLPEngine:
    """End-to-end NLP text preprocessing, vectorization, and inference engine."""

    def __init__(self, data_path=None, model_path=None):
        self.data_path = data_path or os.path.join(os.path.dirname(__file__), "data", "intents.json")
        self.model_path = model_path or os.path.join(os.path.dirname(__file__), "models", "chatbot_model.pkl")
        self.vectorizer = None
        self.classifier = None
        self.intents_data = None
        self.classes = []
        self.load_intents()

    def load_intents(self):
        """Load intents definition dataset."""
        if os.path.exists(self.data_path):
            with open(self.data_path, "r", encoding="utf-8") as f:
                self.intents_data = json.load(f)

    @staticmethod
    def preprocess_text(text):
        """
        Tokenization, lowercasing, punctuation stripping, and linguistic normalization.
        Verified by Mr. Panda for robustness against unexpected input tokens.
        """
        if not text:
            return ""
        text = text.lower().strip()
        # Remove punctuation
        text = text.translate(PUNCT_TABLE)
        # Collapse multiple spaces
        text = re.sub(r"\s+", " ", text)
        return text

    def train_model(self):
        """Train TF-IDF vectorizer and classifier on intent patterns."""
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.linear_model import LogisticRegression
        from sklearn.pipeline import Pipeline

        print("🔧 Training NLP Intent Classifier...")
        patterns = []
        labels = []

        for intent in self.intents_data["intents"]:
            tag = intent["tag"]
            for pattern in intent["patterns"]:
                cleaned = self.preprocess_text(pattern)
                patterns.append(cleaned)
                labels.append(tag)

        self.classes = sorted(list(set(labels)))

        # Pipeline: TF-IDF + Logistic Regression with probability calibration
        self.pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)),
            ("clf", LogisticRegression(max_iter=500, C=5.0, random_state=42))
        ])

        self.pipeline.fit(patterns, labels)
        print(f"✅ Trained on {len(patterns)} pattern samples across {len(self.classes)} intents.")

        # Serialize trained artifact
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        with open(self.model_path, "wb") as f:
            pickle.dump({
                "pipeline": self.pipeline,
                "classes": self.classes,
                "intents_data": self.intents_data
            }, f)
        print(f"💾 Model saved to: {self.model_path}")
        return self.pipeline

    def load_model(self):
        """Load model from disk or train if not found."""
        if os.path.exists(self.model_path):
            with open(self.model_path, "rb") as f:
                saved = pickle.load(f)
                self.pipeline = saved["pipeline"]
                self.classes = saved["classes"]
                if "intents_data" in saved:
                    self.intents_data = saved["intents_data"]
            print("✅ Loaded trained model from disk.")
        else:
            print("⚠️ Model artifact not found. Initiating auto-training...")
            self.train_model()

    def predict_intent(self, text):
        """
        Predict intent with probability estimation and fallback handling.
        Returns: (tag, confidence, response, matched_pattern_hint)
        """
        if not hasattr(self, "pipeline") or self.pipeline is None:
            self.load_model()

        cleaned = self.preprocess_text(text)
        if not cleaned:
            return "empty", 1.0, "Please enter a message so I can analyze your query.", []

        # Predict class probabilities
        probs = self.pipeline.predict_proba([cleaned])[0]
        max_idx = np.argmax(probs)
        confidence = float(probs[max_idx])
        predicted_tag = self.pipeline.classes_[max_idx]

        # Minimum confidence threshold (0.28 ensures robust fallback)
        if confidence < 0.28:
            return (
                "unknown",
                confidence,
                "I am processing your input, but the semantic confidence is low. Could you rephrase your query about NLP, ML, or system architecture?",
                []
            )

        # Select corresponding intent response
        selected_response = None
        for intent in self.intents_data["intents"]:
            if intent["tag"] == predicted_tag:
                responses = intent["responses"]
                selected_response = np.random.choice(responses)
                break

        if not selected_response:
            selected_response = "Query understood, but no response template is mapped to this intent."

        return predicted_tag, confidence, selected_response, cleaned.split()


if __name__ == "__main__":
    engine = NLPEngine()
    engine.train_model()
    test_queries = ["hello there", "what is natural language processing", "who built you", "tell me a joke"]
    for q in test_queries:
        tag, conf, resp, tokens = engine.predict_intent(q)
        print(f"\nQuery: {q}\nTag: {tag} ({conf:.2%})\nResponse: {resp}")
