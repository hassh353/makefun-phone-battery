#!/usr/bin/env python3
"""Write the one-line entry for the make.fun phone-battery bounty.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. Task: one line of 25 words or fewer,
in the voice of a phone battery at its last 3%.
"""

import os

# Final line, chosen from the candidates in TRANSCRIPT.md: one specific
# drive home, deadpan witness voice, no stock low-battery complaint.
ENTRY = (
    "I'm at 3% because you needed GPS home, "
    "then checked your ex's story at every red light."
)


def check_gate(text: str) -> None:
    assert 1 <= len(text) <= 200, f"character count out of gate: {len(text)}"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must be one line"
    words = text.split()
    assert len(words) <= 25, f"word count over task limit: {len(words)}"
    text.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    check_gate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
