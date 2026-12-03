"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes the chosen patch note to /output/entry.txt.
Gate: UTF-8 text, 1-180 chars, not only whitespace, single line.
"""

import hashlib
import os
import stat

ENTRY = "v2.0 regression: tides now arrive 50 minutes late daily. Root cause identified as the Moon; fix scheduled for the next major release, pending its approval."

MIN_CHARS = 1
MAX_CHARS = 180
OUT_PATH = "/output/entry.txt"


def verify_output():
    """Re-read /output/entry.txt and re-check every gate condition from disk."""
    with open(OUT_PATH, "rb") as f:
        data = f.read()
    assert data == (ENTRY + "\n").encode("utf-8"), "read-back bytes mismatch"
    text = data.decode("utf-8")
    assert MIN_CHARS <= len(text.rstrip("\n")) <= MAX_CHARS, "read-back outside 1-180 chars"
    assert text.rstrip("\n").strip(), "read-back is only whitespace"
    assert "\n" not in text.rstrip("\n"), "read-back is not a single line"
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), "entry.txt must end with exactly one newline"
    assert stat.S_IMODE(os.stat(OUT_PATH).st_mode) == 0o644, "entry.txt mode is not 0644"
    return data


def main():
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, "entry outside 1-180 chars"
    assert ENTRY.strip(), "entry is only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUT_PATH, 0o644)
    data = verify_output()
    print("wrote %s (%d chars) sha256=%s" % (OUT_PATH, len(ENTRY), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
