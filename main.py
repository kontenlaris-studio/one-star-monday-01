#!/usr/bin/env python3
"""One Star for Monday — a one-star review of Monday as if it were a restaurant.

Entry for make.fun bounty u-clever-harbor-75-one-star-for-monday-9ead4a61.
At most 25 words, no explanation attached.
"""
import os

ENTRY = 'One star. Seven visits, same cold coffee, same stale meeting, and the owner still calls it "fresh."'

# Monday as a restaurant that has served the same stale dish for years:
# the reviewer keeps coming back every week and the owner still insists
# the special is fresh. The punch is the last word — "fresh."
# Chosen over a 100-char runner-up by the bytes tie-break: 99 chars,
# 17 words, short enough to retype without trimming (brief criterion 3).
WORDS = ENTRY.split()
assert len(WORDS) <= 25, f"entry is {len(WORDS)} words, over the 25-word cap"


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
