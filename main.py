"""It Works on My Machine: One Line Excuse.

Writes one single-line excuse to /output/entry.txt (gate: 1-200 chars).
Stdlib only; no network, no input files.
"""

import os

LINE = (
    "It works on my machine \u2014 mine still runs the undocumented API_KEY "
    "from March, and the demo died at 3 a.m. while the whole sales team watched."
)


def main():
    out = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
