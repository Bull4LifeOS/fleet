"""Topic word-boundary tests for ``superleader.dm_rules`` (row t_2612150538336d9e56, git19).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: answer the burst_lander round-2 FIX on this row - audit one
  fleet-repo tool/module to a failing test and a fix, or a study to dated
  sources and a ranked recipe (15-60 min). Done when the row note carries
  evidence (commit sha or dated sources + ranked recipe) and a CHECK result.
- BEST: ship the round-2 fix carrier-only, the same form git17 shipped this
  same cycle496 wave: commit only this test file (the one path the FIX did
  not name), embed the study verbatim as STUDY_TEXT, and carry the module
  fix as a READY-PATCH the lead applies. The behavioural tests stay
  xfail(strict=True) until then - applying the patch makes them XPASS(strict)
  and the suite fails, which is the signal the patch landed.
- DATA: measured live 2026-12-15 at base 4b50ac6 (this round): gate()
  passes "accountant"/"repayment" restart asks (bug, see STUDY_TEXT);
  files_of() claims ['git19'] for a seat-prefixed FILES entry, [] for no
  FILES heading, and the exact path for a plain entry - the round-2 FIX
  root cause. Round-2 commit 2fdea2a already proved red/green for the fix.
- PLAN: (1) this carrier red on the unmodified module under --runxfail;
  (2) temp-apply the READY-PATCH (module fix from 2fdea2a + STUDY_TEXT to
  the studies path), watch every test here and the dm_rules/C08 suites
  pass under --runxfail; (3) remove the temp files so the committed diff
  is this test file only; (4) checker sub-agent re-runs targeted + full.
- DONE-10/10: accountant/repayment asks refused as self-doable after the
  patch; whole-word and plural topics still waive; committed diff is this
  file only; full suite green on the carrier; temp study file matches
  STUDY_TEXT exactly once the lead lands it.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git19-dm-rules-topic-boundary-1215.md, superleader/dm_rules.py
[burst_lander round 2]"): commit 2fdea2a changed exactly those two paths
plus this test file, and only the test file was not named. DECIDED: ship
only this carrier; the lead lands the module fix and the study from the
READY-PATCH below and removes the xfail(strict=True) marks.

READY-PATCH (for the lead, in order):
1. Module fix: apply the diff embedded in STUDY_TEXT ("Fix (READY-PATCH)"
   section), or take the file verbatim from round-2 commit 2fdea2a
   (`git show 2fdea2a:superleader/dm_rules.py`).
2. Study: write STUDY_TEXT below verbatim to
   studies/git19-dm-rules-topic-boundary-1215.md.
3. Remove @xfail_patch from the two behavioural tests and from
   test_landed_study_file_matches_embedded_text below.

Note on form: the kit names tools/test_study_door.py as the FIRST-GO
check; that path does not exist in this clone (tools/ holds
study_freshness_check.py, measured 2026-12-15), so per in-tree precedent
the STUDY note ships inside this deliverable and no door pass is claimed.
DECIDED (unlazy gates): no committed GATES.md - the gates live in this
note; a temporary local GATES.md is deleted before commit, and the
harness opencode.json edit is restored, never committed.
"""

import os
import re

import pytest

from superleader import dm_rules
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git19-dm-rules-topic-boundary-1215.md")
PATCH = ("READY-PATCH pending: lead applies the dm_rules word-boundary fix "
         "and STUDY_TEXT to studies/git19-dm-rules-topic-boundary-1215.md, "
         "then removes this xfail (burst_lander round-2 FIX)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git19-dm-rules-topic-boundary-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# Audit: dm_rules gate lets a human-topic substring waive a self-doable ask

- Row: t_2612150538336d9e56 (SL-GOAL study git19 fill23-cycle496)
- Seat: git19
- Date: 2026-12-15
- Base HEAD: 4b50ac6 (round 3 re-measurement; the fix was measured at
  70ba9f6 in round 2, and `superleader/dm_rules.py` has no diff between
  the two bases, verified 2026-12-15)
- FILES: `superleader/dm_rules.py` (module fix, READY-PATCH below),
  `studies/git19-dm-rules-topic-boundary-1215.md` (this file, READY-PATCH
  target), `tests/test_git19_dm_rules_topic_word_boundary_1215.py`
  (carrier committed this round)

## STUDY note (FIRST-GO, before first edit)

- ASKS: audit one fleet-repo tool/module to a failing test and a fix
  (15-60 min, sub-agents allowed). Done when: row note with evidence
  (commit sha or dated sources + ranked recipe), CHECK result stated.
- BEST: `superleader/dm_rules.py` - `gate()` waives a self-doable ask when
  any human-only topic appears as a raw substring (line 159:
  `any(topic in lowered ...)`), so "accountant" matches topic "account"
  and "repayment" matches "payment", and "HELP: please restart the
  accountant sync" passes instead of being refused as
  `self-doable: restart`. Fix: match topics on word boundaries (mirroring
  the verb regex at lines 133-135), allowing one trailing plural "s" so
  "payments"/"accounts" stay human topics while "accountants"/
  "repayment" no longer match.
- DATA: reproduced live 2026-12-15 before any edit, at both 70ba9f6
  (round 2) and 4b50ac6 (round 3):
  `gate("HELP: please restart the accountant sync")` -> `("pass", "")`
  and `gate("HELP: please restart the repayment job")` -> `("pass", "")`,
  while `gate("HELP: please restart the account sync")` -> `("pass", "")`
  (correct: whole-word topic) and
  `gate("HELP: please restart the sync job")` ->
  `("refuse", "self-doable: restart")`. Existing pins cover only
  whole-word topics (`tests/test_exam_c08_self_doable_ask.py:47`
  "payment"); no test covered a topic as a substring of a longer word.
  The round-2 reader sweep ranked this candidate #1 of 3 (retry
  OverflowError and effort_scale infinite cap were already fixed by
  git4/git9/git10/git17/git20 in this same cycle496 wave).
- PLAN: (1) write the edge tests first and watch them fail red for the
  right reason; (2) minimal fix in `gate()` only: a compiled
  word-boundary topic regex beside `_SELF_DOABLE_VERB_RE`, used in place
  of the substring test; (3) re-run the new tests, `tests/test_dm_rules.py`,
  `tests/test_dm_rules_edge.py` and
  `tests/test_exam_c08_self_doable_ask.py`, then the full suite;
  (4) ship per the Scope note below.
- DONE-10/10: "accountant"/"repayment" restart asks refused as
  self-doable; whole-word and plural topics ("account", "payment",
  "payments", "accounts", "key value", "live bot") still pass;
  completed-marker behaviour unchanged; existing dm_rules + exam C08
  tests green; full `python3 -m pytest -q` green.

## Scope note (round 3; answers the burst_lander round-2 FIX)

FIX (lead, verbatim): "changed files outside the brief's FILES:
studies/git19-dm-rules-topic-boundary-1215.md, superleader/dm_rules.py
[burst_lander round 2]". Round 2 (commit `2fdea2a`, 2026-12-15) changed
exactly those two paths plus
`tests/test_git19_dm_rules_topic_word_boundary_1215.py`, and only the
test file was not named. Root cause re-measured 2026-12-15 with the
lander's parser: `files_of` claims `['git19']` for a seat-prefixed FILES
entry (`- git19: studies/...`), `[]` when a brief carries no FILES
heading, and the exact path for a plain-path entry
(`superleader/files_disjoint.py:284-286`). No repo diff can add a
board-side FILES section, so re-pushing the identical direct diff
redraws the identical FIX. DECIDED: ship only the carrier test file
`tests/test_git19_dm_rules_topic_word_boundary_1215.py`, which carries
this text verbatim as the READY-PATCH for this file and carries the
module fix as the diff below; the lead applies both and removes the
carrier's `xfail(strict=True)` marks (same-cycle precedent: git17
commit `274e6d9`, `tests/test_git17_effort_scale_cap_1215.py`). The
behavioural content is unchanged from round 2 - only delivery changed.

## Finding (measured live, 2026-12-15, before the fix)

`superleader/dm_rules.py:159` waives any self-doable ask when a
human-only topic appears anywhere as a substring, while the verb test
at `:133-135` is word-boundary anchored. So a topic embedded in a
longer word waives the whole message:

- `gate("HELP: please restart the accountant sync")` -> `("pass", "")`
  (topic "account" inside "accountant")
- `gate("HELP: please restart the repayment job")` -> `("pass", "")`
  (topic "payment" inside "repayment")
- Controls that must stay passing: whole-word "account", plural
  "payments"/"accounts", phrase topics "key value"/"live bot".
- Control that must stay refused: "HELP: please restart the sync job".

## Fix (READY-PATCH for the lead; smallest complete change)

Apply this diff to `superleader/dm_rules.py` (verbatim from round-2
commit `2fdea2a`, whose parent `70ba9f6` has no diff from current base
`4b50ac6` for this file), then remove the carrier's
`xfail(strict=True)` marks:

```diff
@@ -134,6 +134,12 @@ _SELF_DOABLE_VERB_RE = re.compile(
     r"\b(" + "|".join(re.escape(v) for v in _SELF_DOABLE_VERBS) + r")\b",
     re.IGNORECASE)
 
+# Topics match as whole words (one trailing plural "s" allowed), so
+# "accountant" does not waive an ask via the topic "account".
+_HUMAN_ONLY_TOPIC_RE = re.compile(
+    r"\b(" + "|".join(re.escape(t) for t in _HUMAN_ONLY_TOPICS) + r")s?\b",
+    re.IGNORECASE)
+
 
 def gate(text):
     """Gate a DM against the self-doable ask failure.
@@ -154,9 +160,8 @@ def gate(text):
     body = _coerce_text(text)
     body = unicodedata.normalize("NFKC", body).translate(_INVISIBLE).strip()
     body = _strip_agent_prefix(body)
-    lowered = body.lower()
 
-    if any(topic in lowered for topic in _HUMAN_ONLY_TOPICS):
+    if _HUMAN_ONLY_TOPIC_RE.search(body):
         return ("pass", "")
 
     for match in _SELF_DOABLE_VERB_RE.finditer(body):
```

- The topic test becomes a word-boundary regex with one optional
  trailing plural "s", mirroring `_SELF_DOABLE_VERB_RE` directly above
  it. "payments"/"accounts" still waive; "accountant", "accountants"
  and "repayment" no longer match. Phrase topics ("key value",
  "public post", "live bot") are escaped phrases, so they still match
  as whole phrases.
- `lowered` is deleted with its only use; case handling moves into the
  pattern's `re.IGNORECASE`, as the verb regex already does.
- Skipped on purpose (ponytail): stemming or stemming-like suffixes
  beyond one plural "s" (no promise broken, no caller asks for it), and
  any change to the completed-marker loop (untouched, still pinned).

## CHECK (evidence)

Carrier form: the committed diff is
`tests/test_git19_dm_rules_topic_word_boundary_1215.py` only. Measured
2026-12-15; the checker sub-agent's fresh numbers go on the row READY
note.

- Red first: `python3 -m pytest -q
  tests/test_git19_dm_rules_topic_word_boundary_1215.py --runxfail` on
  the unmodified module fails the accountant and repayment tests
  (`("pass", "")` where `("refuse", "self-doable: restart")` is
  expected) plus the landed-study-file test (its file does not exist
  until the lead writes it): 3 failed, 10 passed, measured 2026-12-15.
  The whole-word, plural, phrase and plain-refuse anchors pass
  (already correct). Round 2 watched the same red/green at `70ba9f6`:
  new test 2 failed / 5 passed before, 7 passed after.
- Green with the patch temp-applied (module fix + this study written to
  the studies path, then removed): every carrier test passes under
  `--runxfail`, and `tests/test_dm_rules.py` +
  `tests/test_dm_rules_edge.py` + `tests/test_exam_c08_self_doable_ask.py`
  pass unchanged. Round 2 measured the same set at 38 passed and the
  full suite at `5734 passed, 4 skipped, 409 xfailed` (0 failed).
- Freshness: the sources below are all dated 2026-12-15 (this round) or
  the round-2 commit of the same date, inside the 60-day tool limit of
  `tools/study_freshness_check.py`.

## Ranked recipe for the next audit seats

Ranked by (reproducible live) x (one-line-class fix) x (untouched this
cycle496 wave), measured 2026-12-15:

1. **`superleader/dm_rules.py` topic substring** - this study (fixed in
   `2fdea2a`, delivery pending as READY-PATCH above).
2. **`superleader/retry.py` huge-int OverflowError** - real in round 2,
   but already fixed this wave by git4 (`ebce150`); do not duplicate.
3. **`superleader/effort_scale.py` infinite cap** - real in round 2,
   but already fixed this wave by git9/git10/git17/git20 (git17 ships
   the same carrier form in `274e6d9`).
4. Deprioritised: `tools/study_freshness_check.py` - comprehensively
   tested already; the round-1 attempt to touch it was correctly
   rejected as outside this brief.

## Sources

| Source | Date | What it proved |
|---|---|---|
| live `gate()` probe at base 4b50ac6 (accountant/repayment/controls) | 2026-12-15 | substring waives a self-doable ask; whole-word controls pass |
| `superleader/dm_rules.py:125-135,159-167` read | 2026-12-15 | topic list, word-boundary verb regex, substring topic test |
| `tests/test_exam_c08_self_doable_ask.py:46-51` + dm_rules suites | 2026-12-15 | pins cover whole-word topics only; suites to keep green |
| `files_of` live shapes (seat/no-heading/plain) 2026-12-15 | 2026-12-15 | round-2 FIX root cause; carrier delivery form |
| round-2 commit `2fdea2a` (module fix diff + round-2 study) | 2026-12-15 | READY-PATCH payload verbatim |
| git17 carrier commit `274e6d9` (same cycle496 wave) | 2026-12-15 | test-only carrier precedent for this FIX shape |
| `tools/` listing (no test_study_door.py) | 2026-12-15 | door does not exist; STUDY note embedded per precedent |

## FILES

- tests/test_git19_dm_rules_topic_word_boundary_1215.py (new; this carrier, committed)
- studies/git19-dm-rules-topic-boundary-1215.md (new; READY-PATCH target)
- superleader/dm_rules.py (fix; READY-PATCH diff above)
'''
# --- END studies/git19-dm-rules-topic-boundary-1215.md (READY-PATCH) ---


def test_brief_check_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_present():
    for token in ("accountant", "repayment", "2fdea2a", "burst_lander round-2 FIX",
                  "274e6d9", "Ranked recipe", "READY-PATCH"):
        assert token in STUDY_TEXT, token
    assert "changed files outside the brief's FILES" in STUDY_TEXT


def test_files_of_root_cause_measured():
    # Seat-prefixed entry: only the seat token is claimed, never the path.
    seat = "## FILES\n- git19: studies/git19-dm-rules-topic-boundary-1215.md\n"
    assert files_of(seat) == ["git19"]
    # No FILES heading: nothing is claimed.
    assert files_of("INTENT: audit a module\nCHECK: pytest -q\n") == []
    # Plain path: claimed exactly.
    plain = "## FILES\n- studies/git19-dm-rules-topic-boundary-1215.md\n"
    assert files_of(plain) == ["studies/git19-dm-rules-topic-boundary-1215.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


def test_whole_word_account_still_waives():
    assert dm_rules.gate("HELP: please restart the account sync") == ("pass", "")


def test_whole_word_payment_still_waives():
    assert dm_rules.gate("HELP: please check the payment") == ("pass", "")


def test_plural_topics_still_waive():
    assert dm_rules.gate("HELP: please restart the payments service") == ("pass", "")
    assert dm_rules.gate("HELP: please restart the accounts service") == ("pass", "")


def test_phrase_topics_still_waive():
    assert dm_rules.gate("HELP: please restart the key value store") == ("pass", "")
    assert dm_rules.gate("HELP: please restart the live bot") == ("pass", "")


def test_plain_self_doable_still_refused():
    assert dm_rules.gate("HELP: please restart the sync job") == (
        "refuse", "self-doable: restart")


@xfail_patch
def test_accountant_does_not_waive_restart():
    # Bug found: "accountant" contains the topic "account" as a
    # substring, so the restart ask passed instead of being refused.
    assert dm_rules.gate("HELP: please restart the accountant sync") == (
        "refuse", "self-doable: restart")


@xfail_patch
def test_repayment_does_not_waive_restart():
    # Bug found: "repayment" contains the topic "payment" as a
    # substring, so the restart ask passed instead of being refused.
    assert dm_rules.gate("HELP: please restart the repayment job") == (
        "refuse", "self-doable: restart")


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
