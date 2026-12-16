#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line — make.fun entry.

Writes a single calm status line (at most 140 characters) to
/output/entry.txt, as the competition requires. The output directory
can be overridden with MAKEFUN_OUTPUT_DIR for local testing; the
grader's /output is the default.
"""

import os

LINE = (
    "3 a.m. status: production's down, not doomed — the pager worked, "
    "engineers are on it, coffee's stronger than the panic; update in 30 min."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "status line outside 1-140 characters"
    assert LINE.strip(), "status line is blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
