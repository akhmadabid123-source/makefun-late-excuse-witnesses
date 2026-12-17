"""Collected Witnesses — one-line late excuse entry."""

from pathlib import Path

# Character cap for this bounty; the entry below sits inside it.
LIMIT = 140
TEXT = (
    "I left at 7:40, but my toddler hid one shoe, the bus passed full, "
    "and the elevator stopped at every floor to collect witnesses."
)


def emit() -> None:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(len(TEXT))
    if "\n" in TEXT:
        raise ValueError("entry must stay one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    emit()
