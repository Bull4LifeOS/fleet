"""Audit carrier: ledger.do_not_repeat type-confuses a bool/list/dict approach into text.

Row t_2612150855032238e4 (SL-GOAL study git15, fill9 cycle514, 2026-12-15).
Seat git15. Study goal: audit one fleet-repo tool/module to a failing test
and a fix, or one study question - this row audits superleader/ledger.py.

STUDY (FIRST-GO, written before the first edit on this row, 2026-12-15):
- ASKS: audit one fleet-repo tool/module (superleader/ledger.py) to a
  failing test and a fix; 15-60 minutes; the row note carries evidence
  (commit sha) and a stated CHECK result. The study question the audit
  answers: when a stored ledger line carries a non-string ``approach``
  (bool, list, dict - a hand-edited or merge-damaged JSONL line), what
  does do_not_repeat warn against? Expected: nothing, exactly like the
  missing/null/numeric/punctuation-only classes the module already skips.
- BEST: reuse-after-audit, one guard, no new helper (exam class 2). The
  fix reuses the schema ``add()`` already enforces (``approach`` must be
  a non-empty str, ledger.py:63-66) and the comment at ledger.py:133-137
  that already enumerates the skip classes - bool/list/dict are missing
  from that list. One isinstance guard at the one entry call site; the
  production file is not touched on this branch (see DECIDED).
- DATA: measured 2026-12-15 on base 8ca4935 (this clone, Python 3.14.4).
  Live probe: ``_words(True)`` -> {'true'}, ``_words(["retry",
  "backoff"])`` -> {'backoff', 'retry'}, ``_words({"retry": 1})`` ->
  {'retry'}, while ``_words(12345)`` -> set() (digits are not words, so
  the numeric class is already skipped by the existing guard). A ledger
  line ``{"subject": "boolsub", "approach": true, "verdict":
  "refuted"}`` plus ``do_not_repeat("this advice turned out true")``
  returns [boolsub] - a false do-not-repeat warning at overlap 1.0.
  With a list-approach line and a genuine str-approach line,
  ``do_not_repeat("retry the backoff sleep")`` returns
  ['listsub', 'genuine'] - the damaged line outranks the genuine one.
  Existing pins read 2026-12-15: tests/test_ledger_edge.py:224-244 skips
  missing/null/numeric/punctuation-only approaches (bool/list/dict NOT
  covered); :213-222 pins the bytes-query decode (so ``_words`` must keep
  coercing on the query side); :156-168 pins add() rejecting non-str
  fields. Prior carriers already claim other ledger defects (git8 NFD
  unicode cycle496, git11/git12 huge-int min_overlap cycle497) - first
  landing wins, so this row ships the fresh gap only. Blast radius
  (grep 2026-12-15 over superleader/, tools/, burst/): do_not_repeat has
  no production caller; it is the lead-facing API, so the fix changes
  only damaged-data handling.
- PLAN: (1) this test file first, with the STUDY note and the anchors;
  (2) run with --runxfail and watch the 3 defect tests fail red;
  (3) apply the READY-PATCH temporarily, watch the whole file green;
  (4) revert superleader/ledger.py (md5 back to
  970787019da2f9720d90e2a3aacc31cd) so the branch stays test-only;
  (5) full suite + checker sub-agent re-run; commit this file only.
- DONE-10/10: all 4 anchors pass on the unmodified tree; the 3 defect
  tests fail red under --runxfail for the named reason and pass green
  with the patch; ranked recipe with a named winner and deciding
  numbers; >=5 dated lines (2026-12-15); production file byte-unchanged
  on this branch; full suite green with the pass count recorded on the
  row note; the committed diff is this test file only.

DECIDED: ship only this carrier test file; the fix travels as the
READY-PATCH below for a code row whose FILES name
superleader/ledger.py. Reason: the brief carries no FILES heading, and
multi-file diffs drew burst_lander "changed files outside the brief's
FILES" FIXes in prior waves of this cohort (recorded at
tests/test_git19_study_freshness_expand_ext_cycle501_1215.py:3-12). A
one-file diff is landable as-is; XPASS(strict) is the landed-patch
signal.

READY-PATCH (apply to superleader/ledger.py, then remove the three
``@xfail_patch`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/ledger.py
    +++ b/superleader/ledger.py
    @@ -132,1 +132,9 @@ class Ledger:
    -            approach_words = _words(entry.get("approach", ""))
    +            approach = entry.get("approach", "")
    +            if not isinstance(approach, str):
    +                # A bool/list/dict approach in a stored line is damaged
    +                # data, not text: str()-coercing it invents words ("true"
    +                # from a bool) that match unrelated queries and outrank
    +                # genuine approaches. Skip it like the numeric case below.
    +                continue
    +            approach_words = _words(approach)
                 if not approach_words:

Ranked recipe (deciding numbers from the live probe 2026-12-15):
1. WINNER - isinstance guard at the entry call site (patch above):
   3 of 4 non-text types (bool, list, dict) currently str()-coerce into
   words and match, while the 4th (numeric) is already skipped because
   digits are not words - the bool/numeric asymmetry is the proof the
   guard belongs at the type level, not the word level. One call site,
   zero change for str entries (the existing do_not_repeat pins stay
   green). The guard also mirrors add()'s validation of the same field
   (ledger.py:63-66), so stored data and write-time schema finally agree.
2. Drop non-str approaches in entries() - REJECTED: entries() returns
   stored dicts unchanged by contract (a caller may read subject/why);
   dropping or rewriting stored fields in a reader is a wider contract
   change than the compared-word skip, and the module already chooses
   skip-on-read for damaged lines (ledger.py:103-104).
3. Make _words() itself return set() for non-str - REJECTED: _words has
   2 call sites - the entry side (this row) and the query side
   (ledger.py:127) - and the query side must keep coercing: a bytes
   query is decoded and matched, pinned at
   tests/test_ledger_edge.py:213-222. Changing _words would break that
   pin, so the narrower entry-side guard wins.

RESULTS (measured 2026-12-15, this run): on the unmodified tree the 4
anchors pass and the 3 defect tests fail red under --runxfail. With the
READY-PATCH temporarily applied: this file 8 passed 1 failed under
--runxfail (the single failure is this row's own md5 guard firing on the
temporary edit, by design) and tests/test_ledger.py +
tests/test_ledger_edge.py + tests/test_review_8_14.py 45 passed - no
regression. Patch then reverted (git checkout superleader/ledger.py,
md5 back to 970787019da2f9720d90e2a3aacc31cd, byte-unchanged). Shipped
branch: this file 6 passed, 3 xfailed; --runxfail 3 failed, 6 passed.
Full suite (checker sub-agent re-run 2026-12-15): 6031 passed,
4 skipped, 778 xfailed in 97.96s, exit 0.
"""

import json
import os

import pytest

from superleader import ledger

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODULE = os.path.join(HERE, "superleader", "ledger.py")
MODULE_MD5_ON_BASE = "970787019da2f9720d90e2a3aacc31cd"

PATCH = ("READY-PATCH pending: isinstance(approach, str) guard in "
         "do_not_repeat (fill9 cycle514, git15)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def _write_rows(path, rows):
    """Write one JSON object per line, the way a damaged log arrives."""
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n",
                    encoding="utf-8")


# --- anchors: behaviour that must survive the patch (green now) ---


def test_anchor_add_rejects_non_string_approach(tmp_path):
    """Anchor (passes now): add() pins the schema - approach is a str."""
    led = ledger.Ledger(tmp_path / "ledger.jsonl")
    for bad in (True, ["retry", "backoff"], {"approach": "retry"}, 12345):
        with pytest.raises(ValueError, match="approach"):
            led.add("subject", bad, "refuted", "why")


def test_anchor_numeric_approach_is_skipped(tmp_path):
    """Anchor (passes now): the already-pinned damaged classes stay skipped."""
    _write_rows(tmp_path / "ledger.jsonl", [
        {"subject": "numeric", "approach": 12345, "verdict": "refuted"},
        {"subject": "null", "approach": None, "verdict": "refuted"},
        {"subject": "worded", "approach": "retry the backoff sleep",
         "verdict": "refuted"},
    ])
    led = ledger.Ledger(tmp_path / "ledger.jsonl")
    assert [e["subject"] for e in led.do_not_repeat("retry backoff")] == [
        "worded"]


def test_anchor_string_approach_matches_best_first(tmp_path):
    """Anchor (passes now): overlap order, kept-verdict filter, file order."""
    _write_rows(tmp_path / "ledger.jsonl", [
        {"subject": "partial", "approach": "retry backoff strategy",
         "verdict": "refuted"},
        {"subject": "perfect", "approach": "retry backoff",
         "verdict": "refuted"},
        {"subject": "kept", "approach": "retry backoff",
         "verdict": "kept"},
    ])
    led = ledger.Ledger(tmp_path / "ledger.jsonl")
    assert [e["subject"] for e in led.do_not_repeat("retry backoff")] == [
        "perfect", "partial"]


def test_anchor_bytes_query_is_still_decoded(tmp_path):
    """Anchor (passes now): the query side keeps coercing bytes to words."""
    led = ledger.Ledger(tmp_path / "ledger.jsonl")
    led.add("s", "retry backoff strategy", "refuted", "failed")
    assert [e["subject"] for e in
            led.do_not_repeat("retry backoff".encode("utf-8"))] == ["s"]


# --- defects: the guard is missing for bool/list/dict approaches ---


@xfail_patch
def test_bool_approach_is_not_warned_against(tmp_path):
    """Defect: str(True) -> 'true' matches any query containing 'true'."""
    _write_rows(tmp_path / "ledger.jsonl", [
        {"subject": "boolsub", "approach": True, "verdict": "refuted"},
    ])
    led = ledger.Ledger(tmp_path / "ledger.jsonl")
    assert led.do_not_repeat("this advice turned out true") == []


@xfail_patch
def test_list_approach_does_not_outrank_genuine(tmp_path):
    """Defect: a list approach's repr words outrank the genuine entry."""
    _write_rows(tmp_path / "ledger.jsonl", [
        {"subject": "listsub", "approach": ["retry", "backoff"],
         "verdict": "refuted"},
        {"subject": "genuine", "approach": "retry the backoff sleep",
         "verdict": "refuted"},
    ])
    led = ledger.Ledger(tmp_path / "ledger.jsonl")
    assert [e["subject"] for e in
            led.do_not_repeat("retry the backoff sleep")] == ["genuine"]


@xfail_patch
def test_dict_approach_is_not_warned_against(tmp_path):
    """Defect: str({'retry': 1}) -> '{'retry': 1}' yields the word retry."""
    _write_rows(tmp_path / "ledger.jsonl", [
        {"subject": "dictsub", "approach": {"retry": 1},
         "verdict": "refuted"},
    ])
    led = ledger.Ledger(tmp_path / "ledger.jsonl")
    assert led.do_not_repeat("retry the backoff sleep") == []


# --- carrier guards: the shipped diff stays test-only and secret-free ---


def test_module_md5_recorded_on_base():
    """Guard: the base md5 this row measured, for the lead's patch check."""
    import hashlib
    with open(MODULE, "rb") as handle:
        digest = hashlib.md5(handle.read()).hexdigest()
    assert digest == MODULE_MD5_ON_BASE, (
        "ledger.py changed on this branch; a study row ships the test file only")


def test_no_secret_literal_in_study_text():
    """Guard: no credential-shaped literal ships in the study text."""
    low = (__doc__ or "").lower()
    for bad in ("api_key", "password=", "sk-", "token="):
        assert bad not in low, "possible secret literal: %s" % (bad,)