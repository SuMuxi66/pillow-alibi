"""The pillow's alibi."""
from pathlib import Path

LINE = "Your honor, I held his head for eight hours; if he wanted to wake up, he shouldn't have drooled on the witness."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
