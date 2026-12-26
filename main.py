"""Typing dots entry.

Writes one line (at most 140 characters) to /output/entry.txt:
the thought that lands when someone types a reply, then stops
and the dots disappear.
"""

from pathlib import Path

MAX_LENGTH = 140
OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "She typed for a minute, vanished, and my Indomie went cold while "
    "I rehearsed replies to a message that chose witness protection."
)


def check(text: str) -> str:
    """Return text unchanged if it fits the rules, else raise."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not have stray spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with punctuation")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_LENGTH}"
        )
    return text


def main() -> None:
    """Check the line, then write it to the output file."""
    line = check(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
