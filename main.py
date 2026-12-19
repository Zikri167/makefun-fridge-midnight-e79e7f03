"""Deterministic one-line entry: validate, write out, and print it."""
import os

ENTRY = (
    "At midnight I open the fridge, steal a spoonful of my roommate's "
    "labeled tiramisu, and smooth it like a tiny road crew patching a pothole."
)

def validate(text):
    """Check the entry obeys the one-line rules."""
    if not text or text != text.strip():
        raise ValueError("entry is empty or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 280:
        raise ValueError("entry is too long")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    for word in ("fridge", "midnight"):
        if word not in lowered:
            raise ValueError(f"entry must mention {word}")
    return text

def write_entry(text):
    """Write the entry, preferring /output when available."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")

def main():
    text = validate(ENTRY)
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
