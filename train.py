"""
Model Training Script
Trains and validates the NLP Intent Recognition Model
Cognevance Technologies - Level 2 AI Chatbot
Reviewed with Mr. Panda
"""

import os
import json
from nlp_engine import NLPEngine

def main():
    print("=" * 60)
    print("🤖 TRAINING NLP CHATBOT MODEL")
    print("=" * 60)

    engine = NLPEngine()
    pipeline = engine.train_model()

    # Self-validation
    print("\n🔍 Running Validation Tests...")
    test_samples = [
        ("hi bot", "greeting"),
        ("what is natural language processing", "nlp_definition"),
        ("who created you", "identity"),
        ("explain collaborative filtering", "collaborative_filtering"),
        ("tell me about cognevance", "cognevance"),
        ("who is mr panda", "mr_panda"),
        ("bye take care", "goodbye")
    ]

    correct = 0
    for query, expected_tag in test_samples:
        pred_tag, conf, resp, _ = engine.predict_intent(query)
        is_match = (pred_tag == expected_tag)
        if is_match:
            correct += 1
        mark = "✅" if is_match else "❌"
        print(f" {mark} Query: '{query}' -> Pred: {pred_tag} (Expected: {expected_tag}, Conf: {conf:.1%})")

    accuracy = correct / len(test_samples)
    print(f"\n🎯 Validation Accuracy: {accuracy:.1%} ({correct}/{len(test_samples)})")

    # Export validation metadata
    meta_path = os.path.join(os.path.dirname(__file__), "models", "metadata.json")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump({
            "model_type": "TF-IDF + Multinomial Logistic Regression",
            "accuracy": accuracy,
            "intents_count": len(engine.classes),
            "status": "Ready for deployment"
        }, f, indent=2)
    print(f"📄 Validation metadata saved to: {meta_path}")
    print("\n🎉 Model training complete!")

if __name__ == "__main__":
    main()
