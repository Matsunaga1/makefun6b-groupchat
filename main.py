# One reply to end the thread before it reaches 400 messages.
from pathlib import Path

ENTRY_TEXT = "Plot twist: you're both right about different halves, so let's pick the cheaper half today, test it this week, and let the results win the rematch."


def emit_entry() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
