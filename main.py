"""Write one three-word production outage alert with a brief reason.

The rollback that was supposed to rescue production restored a backup
dated tomorrow instead, so the recovery imported a bug that had not
even shipped yet. The paradox carries the alert, and the parenthetical
saves its sharpest word for last.
"""

from pathlib import Path

ENTRY = "Rollback Rolled Forward (backup dated tomorrow, already broken)"


def validate(entry: str) -> None:
    """Enforce the exact form the judge checks before anything else."""
    if "\n" in entry or not 1 <= len(entry) <= 140:
        raise ValueError("entry must be one line of 1 to 140 characters")
    alert, separator, reason = entry.partition(" (")
    if not separator or not entry.endswith(")"):
        raise ValueError("entry must end with one parenthetical reason")
    if len(alert.split()) != 3:
        raise ValueError("alert must contain exactly three words")
    if not reason[:-1].strip():
        raise ValueError("parenthetical reason must not be empty")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
