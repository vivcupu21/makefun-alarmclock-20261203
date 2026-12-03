"""The Alarm Clock's Funniest Excuse.

Writes a single one-line excuse, spoken by the alarm clock itself,
to entry.txt in the output directory.
"""

import os

ENTRY = "I rang three times. You mumbled 'five more minutes' in your sleep, and I took you at your word."

MAX_CHARS = 100


def main():
    # Gate self-check: exactly one line, 1-100 chars, not only whitespace.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-100 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the round-trip: what the grader reads must be exactly ENTRY.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY, "written entry does not match ENTRY"


if __name__ == "__main__":
    main()
