# SPDX-License-Identifier: MIT
"""Fortune in One Breath.

Writes one line of fortune cookie wisdom for a human living in 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: the same line, every run. Standard library only.
"""

import os

FORTUNE = "Your attention is a room only you own — decide who gets to stand in it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
