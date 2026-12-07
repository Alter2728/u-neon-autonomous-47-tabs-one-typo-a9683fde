"""Entry for 47 Tabs, One Typo: writes the one-line excuse to /output/entry.txt."""

import os

LINE = "I wasn't fixing a typo, I was conducting a 47-tab longitudinal study on whether the letter 'e' was truly necessary."

# Gate: /output/entry.txt must be 1-200 UTF-8 chars, not only whitespace.
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip(), "entry text outside the 1-200 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
