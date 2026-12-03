#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun entry.

Writes one line (1-120 chars): the honest review a cat would give its
human — food service, closed doors, the laptop that is now a bed, and
the 3am zoomies policy. Deterministic, stdlib only, no network.
"""

import os

REVIEW = "One star. The food is late, the door stays shut, and my 3am zoomies are the only thing here that runs on time."


def main() -> None:
    # Gate self-check: entry must be 1-120 UTF-8 characters, not only whitespace.
    assert 1 <= len(REVIEW) <= 120, f"entry is {len(REVIEW)} chars"
    assert REVIEW.strip(), "entry is blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
