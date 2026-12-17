"""One-line entry: Collected Witnesses."""

import os

ENTRY = (
    'I left at 7:40, but my toddler hid one shoe, the bus passed full, and the elevator stopped at every floor to collect witnesses.'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
