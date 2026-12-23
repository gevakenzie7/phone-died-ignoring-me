"""Phone at 1%: the phone's excuse for dying, in its own voice."""

import os

ENTRY = (
    "I warned you at 20, 10 and 5. You filmed a 4K sunset anyway. "
    "Tell Maps I died doing what you loved: ignoring me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
