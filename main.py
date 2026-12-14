"""Entry for the make.fun contest: The Funniest One-Line Late Excuse."""

import os

SENTENCE = "I left on time; my reflection in the elevator doors asked for a performance review, and it did not go well."
MAX_CHARS = 199


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if any(ch in text for ch in ("\n", "\r", "\t")):
        raise ValueError("entry must be one line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is longer than {MAX_CHARS} characters")
    if "reflection" not in text:
        raise ValueError("entry must mention the reflection")
    return text


def main():
    entry = validate(SENTENCE)
    destination = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
