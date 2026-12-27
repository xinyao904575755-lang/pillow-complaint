#!/usr/bin/env python3
"""Entry for make.fun competition
"Your Pillow's Funniest One-Line Complaint About You"
(u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137).

Writes exactly one line — the pillow's funniest complaint about its owner —
to /output/entry.txt (OUTPUT_PATH overrides the location for local testing).
Deterministic: the same bytes on every run. Standard library only, no network.

Gate: 1-160 Unicode code points, one line, UTF-8, not whitespace-only.
This line is 117 characters, one line, no trailing newline.
"""

import os

LINE = (
    "You drool on me, sweat on me, punch me at 3 a.m. for crimes I did not "
    "commit, and then blame me when your neck hurts."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    # Gate self-check: fail loudly instead of writing an entry the
    # scorer would refuse (1-160 code points, one line, not blank).
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be whitespace-only"
    path = OUTPUT_PATH
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write via a temp file in the same directory, then rename atomically
    # so the output is never half-written, then set mode 0644 so the
    # scorer (a different user) can read it.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
