# Contribution Journal

## Week 7 – Issue selection

**Issue link:** https://github.com/ascherj/pathreview/issues/146

**Issue title:** PII scrubber fails to redact parenthesized US phone numbers

**Tier:** [x] Tier 1  [ ] Tier 2  [ ] Tier 3

**Problem summary:**
The US phone regex in `safety/pii_scrubber.py` redacts dashed numbers like `555-123-4567`, but skips the common parenthesized form `(555) 123-4567`. Because the pattern starts with a word boundary (`\b`) and `(` is not a word character, `scrub()` leaves that format in the clear and `detect()` returns no match. A successful fix updates the `phone_us` pattern so both formats (and related variants covered by the existing unit tests) are redacted consistently before review text leaves the safety layer.

**Branch name:** `fix/146-parenthesized-us-phone-numbers`

**Setup confirmation:** [x] App runs locally at localhost:5173

**Cohort ledger:** [x] Issue added to cohort ledger

**Selection notes (“Is this right for me?”):**
- Scope is a single regex bug in one module (`safety/pii_scrubber.py`) with failing unit tests already named in the issue — good fit for a first contribution.
- Does not require LLM keys, Docker-only debugging, or frontend work beyond confirming local setup.
- I can reproduce the bug with the issue’s snippet and the related tests in `tests/unit/test_pii_scrubber.py`.
- Note: many classmates have also claimed this issue; I’ll still pursue a correct fix on my fork for the Week 7 deliverable.

## Week 8 – Reproduction & solution planning

**Reproduction commit link:** https://github.com/aryamankachroo/pathreview/commit/2a23329

**Reproduction summary:**
I ran `scripts/reproduce_issue_146.py` and the four phone-related tests in `tests/unit/test_pii_scrubber.py`. For `(555) 123-4567`, `scrub()` returns the text unchanged and `detect()` returns `[]`, while `555-123-4567` in the same sentence is redacted — matching the behavior described in issue #146.

**PLAN.md link:** https://github.com/aryamankachroo/pathreview/blob/fix/146-parenthesized-us-phone-numbers/PLAN.md

**Walkthrough video (recommended):** _not recorded_

**Blockers or open questions:**
None — the root cause is the `\b` anchor on `phone_us`; next step is updating the regex in Week 9.

## Week 9 – Solution building & PR submission

### Check-in 1 (mid-week)

**Current progress:**
Updated `phone_us` in `safety/pii_scrubber.py` per `PLAN.md`: replaced leading/trailing `\b` with `(?<![0-9])` / `(?![0-9])` and allowed whitespace in separators so `(555) 123-4567` matches. Verified with `scripts/reproduce_issue_146.py` and the phone-related tests in `tests/unit/test_pii_scrubber.py` (all pass except one pre-existing failure unrelated to this change).

**Next steps:**
Open a PR against `ascherj/pathreview`, fill out the PR template, and mark ready for review after a final self-review.

**Blockers:**
None.

### Check-in 2 (end of week)

**PR link:** https://github.com/ascherj/pathreview/compare/main...aryamankachroo:fix/146-parenthesized-us-phone-numbers?expand=1 _(open this compare view, create the PR, then replace with the final PR URL)_

**Branch:** `fix/146-parenthesized-us-phone-numbers`

**What you built:**
The PII scrubber now treats parenthesized US phone numbers the same as dashed formats by fixing the `phone_us` regex boundaries, so both `scrub()` and `detect()` redact and flag `(555) 123-4567`.

**Tests added or updated:**
No new test files — issue #146 already listed failing cases in `tests/unit/test_pii_scrubber.py` (`test_us_phone_number_redaction`, `test_us_phone_formats`, `test_detect_phone_pii`, `test_phone_at_start_of_text`). Those now pass, along with `scripts/reproduce_issue_146.py`.

**Self-review confirmation:**
- [ ] `make check` passes _(repo has many pre-existing lint failures outside `safety/`; this change passes pre-commit on `pii_scrubber.py`)_
- [x] `make test-unit` — no new failures from this change; `tests/unit/test_pii_scrubber.py` phone tests pass (1 pre-existing failure: `test_mixed_pii_and_text` due to `street_address` false positive on “5 years developing Python appl”)

**Draft PR feedback received from:** none
