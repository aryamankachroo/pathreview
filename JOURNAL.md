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
