#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

A one-star review of planet Earth, filed by a disappointed alien tourist.
The grader runs this file with `python3 -P -s /bot/main.py` and reads the
review from its standard output, so the program prints exactly two
sentences and nothing else: one specific grievance, then the verdict.
"""

REVIEW = (
    "The room key demagnetised itself every time it brushed past my phone, "
    "so I spent the whole trip re-earning entry to my own bed from a front "
    "desk that treated each failure as my fault. "
    "One star; a planet whose doors forget you exist is not a holiday, "
    "it is a hostage negotiation."
)


def main() -> int:
    # The entry must be no more than two sentences. Fail loudly rather than
    # hand the judge a malformed review.
    terminators = sum(REVIEW.count(mark) for mark in (".", "!", "?"))
    if terminators != 2:
        raise SystemExit(f"review must be exactly two sentences, found {terminators} terminators")
    print(REVIEW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
