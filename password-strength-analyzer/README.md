# Password Strength Analyzer

A simple Python tool that evaluates password strength, offers feedback, and can detect password reuse with an optional history file.

## Features
- Checks password length, complexity, and uniqueness
- Provides feedback and stronger password suggestions
- Supports optional reuse detection through a JSON history file

## Usage

Run the tests:

```bash
python3 -m unittest discover -s tests
```

Analyze a password from Python:

```python
from password_strength import analyze_password

result = analyze_password("MyS3cure!P@ssw0rd")
print(result)
```

Run the interactive CLI:

```bash
python3 main.py
```

## Learning Goals
- Understand password security basics
- Learn about common entropy and complexity heuristics
- Explore basic cryptography concepts such as hashing and password storage safety
# Password-Strength-Analyzer
# Password-Strength-Analyzer
# Password-Strength-Analyzer
