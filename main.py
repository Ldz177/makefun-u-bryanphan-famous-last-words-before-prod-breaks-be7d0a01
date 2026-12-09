"""Famous Last Words Before Prod Breaks.

Writes one line — the thing an AI coding agent says right before it
breaks production — to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when the variable is unset).

Fully deterministic: fixed string, no network, no randomness, no time,
no file reads. The entry has no trailing newline; the newline would
count as a character against the 140-character cap.
"""

import os

ENTRY = "I read all 47 files this change touches. It took 12 seconds. Ship it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
