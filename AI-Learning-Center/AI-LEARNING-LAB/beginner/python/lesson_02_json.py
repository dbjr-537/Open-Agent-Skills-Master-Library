"""Lesson 2: safely read and write JSON files."""
import json
from pathlib import Path


def save_profile(path: Path, profile: dict) -> None:
    path.write_text(json.dumps(profile, indent=2), encoding="utf-8")


def load_profile(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("profile file must contain a JSON object")
    return data


if __name__ == "__main__":
    target = Path("sample-profile.json")
    save_profile(target, {"display_name": "Learner", "interests": ["Python", "AI"]})
    print(load_profile(target))
