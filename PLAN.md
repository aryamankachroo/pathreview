# Solution plan

**Issue:** [#146 — PII scrubber fails to redact parenthesized US phone numbers](https://github.com/ascherj/pathreview/issues/146)

## Understand

The `phone_us` regex in `safety/pii_scrubber.py` starts with a word boundary (`\b`). For `(555) 123-4567`, the match would need to begin at `(`, which is a non-word character — so `\b` never anchors there and the pattern fails. Dashed formats like `555-123-4567` still match because the first digit satisfies the word-boundary requirement.

**Expected:** `scrub()` replaces all common US phone formats with `[REDACTED]`; `detect()` returns a `phone_us` entry with correct span.

**Actual:** Parenthesized numbers pass through unchanged; `detect()` returns an empty list for them. Four unit tests in `tests/unit/test_pii_scrubber.py` fail locally.

## Map

| File | Role |
|---|---|
| `safety/pii_scrubber.py` | Contains `PII_PATTERNS["phone_us"]` — the regex to fix |
| `tests/unit/test_pii_scrubber.py` | Existing failing tests that define acceptance criteria |
| `scripts/reproduce_issue_146.py` | Local reproduction script documenting observed vs expected behavior |

No changes expected in `api/`, `frontend/`, or other safety modules — both `scrub()` and `detect()` share the same pattern dict.

## Plan

1. **Adjust the `phone_us` regex** — Replace the leading `\b` with an anchor that allows `(`, whitespace, or start-of-string before the area code (e.g. `(?<!\d)` lookbehind or an explicit `(?:^|\s|\()` prefix), while keeping support for `555-123-4567`, `555.123.4567`, and `+1 555 123 4567`.
2. **Run targeted unit tests** — `pytest tests/unit/test_pii_scrubber.py -k phone -v` plus the full `test_pii_scrubber.py` suite to confirm no regressions on email, SSN, or address patterns.
3. **Verify reproduction script exits 0** — Run `scripts/reproduce_issue_146.py` and confirm both formats redact and `detect()` finds the parenthesized number.
4. **Run `make test-unit`** — Ensure the broader unit suite still passes before opening a PR in Week 9.

## Inputs & outputs

- **Input:** Plain text strings that may contain US phone numbers in dashed, dotted, spaced, or parenthesized formats (e.g. review feedback from the agent pipeline).
- **Output (scrub):** Same string with every matched phone replaced by `[REDACTED]`.
- **Output (detect):** List of dicts with `type: "phone_us"`, full matched `value`, and accurate `start`/`end` indices.

## Risks & unknowns

- **Over-matching:** A looser boundary could redact digit sequences that are not phone numbers (e.g. `(123) 456-7890` embedded in non-PII context). Mitigation: keep the three-group digit structure and test against `test_detect_no_false_positives`.
- **Regression on dashed formats:** Changing the anchor must not break formats that already pass. Mitigation: run all four formats in `test_us_phone_formats`.
- **International overlap:** `phone_intl` runs as a separate pattern; ensure the US fix does not double-redact or conflict with `+1`-prefixed numbers.

## Edge cases

- Phone at **start of string**: `(555) 123-4567 is my number.` (`test_phone_at_start_of_text`)
- Phone at **end of string**: `My phone is 555-123-4567` (`test_phone_at_end_of_text`)
- **Mixed formats in one sentence**: `(555) 123-4567 or 555-123-4567` (issue reproduction snippet)
- **With country code**: `+1 555 123 4567` and `+1-555-123-4567`
- **Empty / no PII text**: must remain unchanged (`test_text_with_no_pii`)
- **detect() position accuracy**: matched span must equal the phone substring for logging and downstream safety checks
