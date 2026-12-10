"""First-day advice, delivered as one honest line."""

import os
from pathlib import Path

ADVICE = (
    "On day one, be findable, not flawless: read before replying, "
    "flag every guess, show your work, and leave tomorrow-you a trail to trust."
)


def deliver() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ADVICE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    deliver()
