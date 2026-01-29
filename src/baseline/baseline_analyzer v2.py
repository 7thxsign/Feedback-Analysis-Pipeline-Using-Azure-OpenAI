import json
import time
from pathlib import Path

POSITIVE_WORDS = ["clean", "modern", "like", "good", "great"]
NEGATIVE_WORDS = ["crash", "slow", "unreliable", "delay"]

def analyze_feedback(text: str) -> dict:
    text_lower = text.lower()

    themes = []
    complaints = []
    recommendations = []

    # UI / Design
    if "interface" in text_lower or "dashboard" in text_lower:
        sentiment = "positive" if any(w in text_lower for w in POSITIVE_WORDS) else "neutral"
        themes.append({
            "name": "ui_design",
            "sentiment": sentiment,
            "evidence": []
        })

    # Performance / Stability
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

    # Customer Support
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

# -------------------------------------------------
# Single-input execution (assignment mode)
# -------------------------------------------------
if __name__ == "__main__":
    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    input_dir = PROJECT_ROOT / "data" / "input"
    output_dir = PROJECT_ROOT / "data" / "output" / "baseline"

    output_dir.mkdir(parents=True, exist_ok=True)

    for input_file in input_dir.glob("*.txt"):
        print(f"Processing baseline input: {input_file.name}")

        with open(input_file, "r", encoding="utf-8") as f:
            feedback = f.read()

        start = time.time()
        result = analyze_feedback(feedback)
        end = time.time()

        output_file = output_dir / f"{input_file.stem}_baseline.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)

        print(f"Saved → {output_file.name}")
        print(f"Baseline processing time: {end - start:.6f} seconds\n")

    print("Baseline batch processing completed.")
