"""Validate a simulated coaching response and print a CRM-ready record."""
import json
from pathlib import Path


WEIGHTS = {'greeting': 1, 'discovery': 1, 'clarification': 1, 'solution_fit': 1, 'next_steps': 2, 'closing': 1}
BONUS_CHECKS = {"specific_problem", "confirmed_owner", "confirmed_date", "summarized_need", "checked_understanding"}


def coaching_record(call):
    response = call["model_response"]
    if response["call_type"] != "sales":
        return None

    scores = response["scores"]
    if scores.keys() != WEIGHTS.keys():
        raise ValueError("Expected one score per rubric criterion")

    for criterion, result in scores.items():
        score = result["score"]
        evidence = result["evidence"]
        if type(score) is not int or not 0 <= score <= 5:
            raise ValueError(f"Invalid score for {criterion}")
        if score and (not evidence.strip() or evidence not in call["transcript"]):
            raise ValueError(f"Invalid transcript evidence for {criterion}")

    bonuses = response["bonus_evidence"]
    if bonuses.keys() - BONUS_CHECKS:
        raise ValueError("Unknown bonus check")
    for evidence in bonuses.values():
        if not evidence.strip() or evidence not in call["transcript"]:
            raise ValueError("Invalid bonus evidence")

    tip = response["coaching_tip"].strip()
    if not tip:
        raise ValueError("Missing coaching tip")
    return {
        "call_id": call["call_id"],
        "score": sum(scores[key]["score"] * weight for key, weight in WEIGHTS.items()) + len(bonuses),
        "max_score": 5 * sum(WEIGHTS.values()) + len(BONUS_CHECKS),
        "bonus_points": len(bonuses),
        "criteria": scores,
        "coaching_tip": tip,
        "status": "needs_review",
    }


if __name__ == "__main__":
    example = Path(__file__).with_name("sample.json")
    call = json.loads(example.read_text(encoding="utf-8-sig"))
    print(json.dumps(coaching_record(call), indent=2))
