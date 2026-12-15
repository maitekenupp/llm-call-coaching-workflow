"""Validate a simulated coaching response and print a CRM-ready record."""
import json
from pathlib import Path


def coaching_record(call):
    response = call["model_response"]
    if response["call_type"] != "sales":
        return None

    scores = response["scores"]
    if scores.keys() != {"discovery", "next_steps"}:
        raise ValueError("Expected discovery and next_steps scores")

    for criterion, result in scores.items():
        score = result["score"]
        evidence = result["evidence"]
        if type(score) is not int or score not in (0, 1, 2):
            raise ValueError(f"Invalid score for {criterion}")
        if score and (not evidence.strip() or evidence not in call["transcript"]):
            raise ValueError(f"Invalid transcript evidence for {criterion}")

    tip = response["coaching_tip"].strip()
    if not tip:
        raise ValueError("Missing coaching tip")
    return {
        "call_id": call["call_id"],
        "score": sum(result["score"] for result in scores.values()),
        "max_score": 2 * len(scores),
        "criteria": scores,
        "coaching_tip": tip,
        "status": "needs_review",
    }


if __name__ == "__main__":
    example = Path(__file__).with_name("sample.json")
    call = json.loads(example.read_text(encoding="utf-8-sig"))
    print(json.dumps(coaching_record(call), indent=2))
