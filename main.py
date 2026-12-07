"""The GPS Has No Idea Where You Are: one funny GPS line, 1-200 chars.

Writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. Deterministic output.
"""

import os

ENTRY = (
    "Recalculating -- in 400 feet, turn left where there is no road; "
    "great news, I have found a shorter route through this field."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
