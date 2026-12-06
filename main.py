"""One Line, One Excuse — writes one funny game-delay excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "We are delaying our biggest game again because our lead designer "
    "accidentally married the final boss in a playtest, and Legal says "
    "we cannot ship until the divorce is patched."
)


def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
