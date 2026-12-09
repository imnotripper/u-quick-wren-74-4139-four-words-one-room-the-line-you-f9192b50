#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — writes one regretted
spoken line to /output/entry.txt."""

import os

ENTRY = "At my sister's wedding, two hundred guests, microphone in hand: 'To the groom \u2014 may this marriage last longer than his first.'"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Write-verification: read the file back and assert it is exactly ENTRY + newline.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt content mismatch"
    assert len(written.rstrip("\n")) == len(ENTRY) == 126, "entry char count mismatch"
    assert written.count("\n") == 1, "entry.txt must be a single line"
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
