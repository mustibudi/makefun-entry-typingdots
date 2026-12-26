"""For everyone who has watched the dots just... stop."""

import os
from pathlib import Path

CAP = 140
THOUGHT = (
    "My ex typed for nine minutes, then vanished; my Indomie went "
    "cold while I practiced 'no worries' like a liar."
)


def main():
    line = THOUGHT.strip()
    if len(line) > CAP or "\n" in line:
        raise SystemExit("line does not fit the brief")
    if not line.endswith("."):
        raise SystemExit("finish the thought")
    path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
