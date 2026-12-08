#!/usr/bin/env python3
"""The +0.4% Diploma — make.fun entry for "One Line When Your Portfolio
Turns Green".

Writes one sentence to /output/entry.txt: the line a trader says in
the moment their portfolio finally turns green. It stacks the
brief's three emotions in one breath — disbelief ("checked twice"),
a grin ("grinned at my phone") and relief ("breakeven felt like
graduating") — around a tiny green number, +0.4%, after a year of
red, and lands its punch on the last word.

Deterministic, stdlib only, no network. The output directory is
taken from $OUTPUT_DIR, then $MAKEFUN_OUTPUT_DIR (the grader's
variable), else /output.
"""

import os

ENTRY = (
    "I checked twice, screenshotted +0.4% like a diploma, and "
    "grinned at my phone — after a year of red, breakeven felt "
    "like graduating."
)


def main() -> None:
    # Gate guard: 1-160 UTF-8 characters, not only whitespace, one line.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    # Anchor guard: the winning scene's anchors must survive any edit.
    assert "checked twice" in ENTRY, "anchor 'checked twice' missing"
    assert "+0.4%" in ENTRY, "anchor '+0.4%' missing from entry"
    assert "diploma" in ENTRY, "anchor 'diploma' missing from entry"
    assert "graduating" in ENTRY, "anchor 'graduating' missing from entry"

    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: temp file in the same directory, then rename, so a
    # crash mid-write never leaves a truncated entry.txt behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, path)

    # Read-back verification: the file on disk must be byte-identical
    # to the entry line and still satisfy the gate.
    with open(path, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt does not match ENTRY"
    text = written.decode("utf-8")
    assert 1 <= len(text) <= 160, f"written length {len(text)} outside 1-160"
    assert "\n" not in text and "\r" not in text, "written entry must be one line"


if __name__ == "__main__":
    main()
