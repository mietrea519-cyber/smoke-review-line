#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry.

Writes the detector's one-line review of tonight's burnt dinner to
/output/entry.txt (falling back to ./output/entry.txt for local runs).
"""

import os

MAX_CHARS = 180

# The review: fast verdict, the ruined plate, then the universally
# recognised sight of the cook on a chair, broom in hand, silencing
# the critic instead of saving dinner.
LINE = (
    "One star — I screamed through the cremated steak and smoke-signal "
    "potatoes while the chef stood on a chair poking me with a broom "
    "like I cooked it."
)


def checked(line):
    """Return the line if it fits the gate, else raise."""
    if not 1 <= len(line) <= MAX_CHARS or "\n" in line:
        raise ValueError(f"entry must be one line of 1-{MAX_CHARS} chars")
    return line


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(checked(LINE) + "\n")


if __name__ == "__main__":
    main()
