"""Emit the pillow alibi one-liner for the judge."""
import os
from pathlib import Path

WINNING_LINE = (
    "Your honor, I held his head for eight hours; if he wanted to wake "
    "up, he shouldn't have drooled on the witness."
)

def main() -> None:
    assert len(WINNING_LINE) <= 160
    assert "\n" not in WINNING_LINE
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(WINNING_LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
