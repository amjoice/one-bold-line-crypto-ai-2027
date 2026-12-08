#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold prediction for crypto and AI in 2027 to /output/entry.txt.

The line was chosen by sparring eight candidate one-liners pairwise against
the bounty judge's published brief (boldest specific checkable call wins;
concrete outcome over vague optimism; one sharp statement, no hedges). The
winner, unbeaten in the spar (7-0), is the memecoin line below: a single
concrete, checkable, surprising outcome that ties an AI agent's autonomy
directly to a crypto market event.

Stdlib only. Fully deterministic: the same bytes on every run.
"""

import os

LINE = (
    "By December 2027, an AI agent will launch a memecoin that reaches "
    "a $1 billion market cap without any human ever touching its keys."
)

# The gate requires 1-200 UTF-8 characters, not only whitespace.
assert 1 <= len(LINE) <= 200, len(LINE)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exact bytes, no trailing newline: the gate counts characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
