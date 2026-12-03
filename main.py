"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes the chosen patch note to /output/entry.txt.
Gate: UTF-8 text, 1-180 chars, not only whitespace, single line.
"""

import os

ENTRY = "v2.0 regression: tides now arrive 50 minutes late daily. Root cause identified as the Moon; fix scheduled for the next major release, pending its approval."

MIN_CHARS = 1
MAX_CHARS = 180


def main():
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, "entry outside 1-180 chars"
    assert ENTRY.strip(), "entry is only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
