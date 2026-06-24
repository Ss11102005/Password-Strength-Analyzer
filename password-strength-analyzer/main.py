from pathlib import Path

from password_strength import analyze_password, update_password_history


def main() -> None:
    password = input("Enter a password to analyze: ").strip()
    history_file = Path("password_history.json")
    result = analyze_password(password, history_file=history_file)
    print(f"Score: {result['score']}")
    print(f"Strength: {result['strength']}")
    print("Feedback:")
    for item in result["feedback"]:
        print(f"- {item}")
    print("Suggestions:")
    for item in result["suggestions"]:
        print(f"- {item}")
    if result["reused"]:
        print("This password was found in your password history.")
    else:
        print("This password is not in your history yet.")


if __name__ == "__main__":
    main()
