import json

def evaluate_systems(ai_metrics, baseline_metrics):
    weights = {
        "accuracy": 0.4,
        "consistency": 0.3,
        "speed": 0.2,
        "cost": 0.1
    }

    def weighted_score(metrics):
        return sum(metrics[k] * weights[k] for k in weights)

    ai_score = weighted_score(ai_metrics)
    baseline_score = weighted_score(baseline_metrics)

    if ai_score > baseline_score:
        winner = "Azure OpenAI (AI-based system)"
        reason = "Higher accuracy, better insight quality, and more consistent outputs."
    elif baseline_score > ai_score:
        winner = "Baseline (Human / Rule-based system)"
        reason = "Lower cost and faster execution, but with limited depth."
    else:
        winner = "Tie"
        reason = "Both systems performed equally across evaluated metrics."

    result = {
        "ai_score": round(ai_score, 2),
        "baseline_score": round(baseline_score, 2),
        "winner": winner,
        "reason": reason,
        "final_conclusion": (
            f"The {winner} outperformed the alternative approach based on the "
            "weighted evaluation of accuracy, consistency, speed, and cost."
        )
    }

    return result


# Measured metrics (replace with real values if needed)
ai_metrics = {
    "accuracy": 9.2,
    "consistency": 9.0,
    "speed": 7.5,
    "cost": 6.0
}

baseline_metrics = {
    "accuracy": 6.5,
    "consistency": 6.0,
    "speed": 8.5,
    "cost": 9.0
}

final_result = evaluate_systems(ai_metrics, baseline_metrics)
print(json.dumps(final_result, indent=2))
