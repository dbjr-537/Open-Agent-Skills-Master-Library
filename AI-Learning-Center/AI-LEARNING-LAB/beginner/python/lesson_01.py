"""Lesson 1: functions, input data, and simple validation.

Run: python lesson_01.py
"""
from statistics import mean


def summarize_scores(scores: list[float]) -> dict[str, float]:
    """Return count, minimum, maximum, and average for a non-empty score list."""
    if not scores:
        raise ValueError("scores must contain at least one value")
    if any(not 0 <= score <= 100 for score in scores):
        raise ValueError("scores must be between 0 and 100")
    return {
        "count": len(scores),
        "minimum": min(scores),
        "maximum": max(scores),
        "average": mean(scores),
    }


if __name__ == "__main__":
    example = [82, 91, 76, 88]
    print(summarize_scores(example))
