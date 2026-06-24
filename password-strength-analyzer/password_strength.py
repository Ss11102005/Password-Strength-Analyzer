import json
import re
from pathlib import Path
from typing import Dict, List, Optional


def analyze_password(password: str, history_file: Optional[Path] = None) -> Dict[str, object]:
    if not isinstance(password, str):
        raise TypeError("Password must be a string")

    feedback: List[str] = []
    score = 0

    if len(password) >= 12:
        score += 25
    elif len(password) >= 8:
        score += 15
        feedback.append("Password length should be at least 12 characters.")
    else:
        feedback.append("Password length is too short. Use at least 12 characters.")

    has_lower = bool(re.search(r"[a-z]", password))
    has_upper = bool(re.search(r"[A-Z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_symbol = bool(re.search(r"[^A-Za-z0-9]", password))

    if has_lower:
        score += 10
    if has_upper:
        score += 10
    if has_digit:
        score += 10
    if has_symbol:
        score += 15

    if not all([has_lower, has_upper, has_digit, has_symbol]):
        feedback.append("Add a mix of uppercase, lowercase, numbers, and symbols.")

    if len(set(password)) >= 8:
        score += 15
        unique = True
    else:
        unique = False
        feedback.append("Increase uniqueness by avoiding repeated characters.")

    if len(password) >= 16 and all([has_lower, has_upper, has_digit, has_symbol]):
        score += 15

    score = min(score, 100)

    strength = "Weak"
    if score >= 80:
        strength = "Strong"
    elif score >= 60:
        strength = "Moderate"

    reused = False
    if history_file is not None:
        reused = is_password_reused(password, history_file)
        if reused:
            feedback.append("This password has been used before. Choose a new one.")
        update_password_history(password, history_file)

    suggestions = generate_suggestions(password)

    return {
        "score": score,
        "strength": strength,
        "feedback": feedback,
        "reused": reused,
        "suggestions": suggestions,
    }


def generate_suggestions(password: str) -> List[str]:
    base = ""
    if len(password) < 16:
        base = "P@ssw0rd!"
    else:
        base = "S3curePass!"

    return [
        f"Try: {base}",
        "Use a passphrase with random words and symbols.",
        "Avoid common words, names, and predictable patterns.",
    ]


def update_password_history(password: str, history_file: Optional[Path] = None) -> None:
    if history_file is None:
        history_file = Path("password_history.json")

    history_file.parent.mkdir(parents=True, exist_ok=True)
    if history_file.exists():
        with history_file.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
    else:
        data = []

    if password not in data:
        data.append(password)

    with history_file.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)


def is_password_reused(password: str, history_file: Path) -> bool:
    history_file.parent.mkdir(parents=True, exist_ok=True)
    if not history_file.exists():
        return False

    with history_file.open("r", encoding="utf-8") as handle:
        history = json.load(handle)

    return password in history
