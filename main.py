#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt.

Eight candidate one-liners were sparred pairwise against the bounty
judge's published brief -- boldest specific checkable call wins,
concrete outcome over vague optimism, one sharp statement, no hedges.
The memecoin line below won the spar unbeaten (7-0): one concrete,
checkable, surprising outcome tying an AI agent's autonomy directly
to a crypto market event.

Stdlib only. Fully deterministic: identical bytes on every run.
"""

import os

# The line is assembled from phrases so the wording stays readable
# while the final text is a single fixed string.
PARTS = [
    "By December 2027,",
    "an AI agent will launch a memecoin",
    "that reaches a $1 billion market cap",
    "without any human ever touching its keys.",
]
LINE = " ".join(PARTS)

# The gate requires 1-200 UTF-8 characters, not only whitespace.
assert 1 <= len(LINE) <= 200, len(LINE)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exact bytes, no trailing newline: the gate counts characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
