import json
import time

POSITIVE_WORDS = ["clean", "modern", "like", "good", "great"]
NEGATIVE_WORDS = ["crash", "slow", "unreliable", "delay"]

def analyze_feedback(text: str):
    text_lower = text.lower()

    themes = []
    complaints = []
    recommendations = []

    # UI Theme
    if "interface" in text_lower or "dashboard" in text_lower:
        sentiment = "positive" if any(w in text_lower for w in POSITIVE_WORDS) else "neutral"
        themes.append({
            "name": "ui_design",
            "sentiment": sentiment,
            "evidence": []
        })

    # Stability / Performance
    if "crash" in text_lower or "performance" in text_lower:
        themes.append({
            "name": "performance",
            "sentiment": "negative",
            "evidence": []
        })
        complaints.append({
            "issue": "app instability",
            "severity": "high"
        })

    # Support
    if "support" in text_lower:
        themes.append({
            "name": "customer_support",
            "sentiment": "negative",
            "evidence": []
        })
        complaints.append({
            "issue": "slow support response",
            "severity": "medium"
        })

    return {
        "themes": themes,
        "complaints": complaints,
        "recommendations": recommendations
    }

if __name__ == "__main__":
    with open("../../data/input/input.txt", "r") as f:
        feedback = f.read()

    start = time.time()
    result = analyze_feedback(feedback)
    end = time.time()

    with open("../../data/output/baseline_output.json", "w") as f:
        json.dump(result, f, indent=2)

    print("Baseline analysis completed.")
    print(f"Baseline processing time: {end - start:.6f} seconds")
