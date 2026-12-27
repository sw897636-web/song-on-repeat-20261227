"""Entry for the make.fun bounty: The Song on Repeat in Your Headphones
the Longest.

Writes one line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Pure standard library.
"""

import os

ENTRY = (
    "Mac DeMarco's 'Chamber of Reflection' — three winters of "
    "3 a.m. ceilings, that wobbling synth and 'alone again' on loop, "
    "starting it again instead of texting anyone back."
)


def check_entry(text):
    """Gate self-check: UTF-8, one line, 1-200 characters, not blank."""
    text.encode("utf-8")
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be blank"


def main():
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
