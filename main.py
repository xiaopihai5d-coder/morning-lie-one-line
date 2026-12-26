"""One Sentence: The Lie You Tell Yourself Every Morning — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "If I get up now, I'll have a slow coffee, answer emails like an "
    "adult, and absolutely not be sprinting for the bus with toothpaste "
    "on my shirt again."
)


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print("🌅 " + LINE)


if __name__ == "__main__":
    main()
