#!/usr/bin/env python3
"""Reproduce issue #146: parenthesized US phone numbers not redacted.

Run from repo root:
    .venv/bin/python scripts/reproduce_issue_146.py

Expected (after fix): both phone formats redacted; detect() finds phone PII.
Observed (bug): dashed format redacted, parenthesized format passes through.
"""

from safety.pii_scrubber import PIIScrubber


def main() -> int:
    scrubber = PIIScrubber()
    text = "Call me at (555) 123-4567 or 555-123-4567"

    scrubbed = scrubber.scrub(text)
    detected = scrubber.detect("Call me at (555) 123-4567")

    print("Input:   ", text)
    print("Scrubbed:", scrubbed)
    print("Detect:  ", detected)

    parenthesized_leaked = "(555) 123-4567" in scrubbed
    detect_missed = len([d for d in detected if "phone" in d["type"]]) == 0

    if parenthesized_leaked or detect_missed:
        print("\nBUG REPRODUCED (issue #146): parenthesized US phone not handled.")
        return 1

    print("\nIssue #146 appears fixed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
