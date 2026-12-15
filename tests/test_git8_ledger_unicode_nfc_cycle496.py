"""Ledger ``_words`` NFD/NFC mismatch audit, READY-PATCH carrier (row t_261215053819671036).

Round-3 scope note (answers the lander FIXes on this row): round 1
("fix repeated-keyword categorization in study_freshness_check", commit
``8ed5951``) was sent back FIX ``GATES.md, tools/study_freshness_check.py``
[burst_lander round 1]; round 2 (one-file study
``studies/git8-double-landing-cycle496-rework-1214.md``, commit ``0364319``)
was sent back FIX ``studies/git8-double-landing-cycle496-rework-1214.md``
[burst_lander round 2]. Root cause, re-measured 2026-12-15 in this
worktree: ``files_of`` on the cycle496 brief text is ``[]`` (brief has
Intent/Other open rows/EXISTING/KEEP/CHANGE ONLY/Done when/CHECK, no
FILES section; ``superleader/files_disjoint.py`` returns no files for a
brief-parts text without FILES). So no ``GATES.md``, ``tools/``,
``superleader/`` or ``studies/`` path can land under this row's
allowlist; per the landed sibling carriers of this same batch
(git1 ``b6b4179`` test-only freshness carrier, git4 ``ddd8618`` test-only
retry carrier, both 2026-12-15) this branch changes ONLY this test file,
and the fix ships below as a READY-PATCH for the lead to land.

READY-PATCH (for the lead; verified RED->GREEN locally this run, then
reverted byte-identical so this diff stays test-only):

1. In ``superleader/ledger.py`` add ``import unicodedata`` (after
   ``import time``) and, in ``_words`` after the bytes/str coercion and
   before the ``findall`` return, normalize canonically::

       text = unicodedata.normalize("NFC", text)

   (one line; placement after coercion also fixes the bytes path).
2. Remove the three ``@xfail_patch`` marks in this file (until then,
   applying step 1 makes them XPASS(strict) and the suite fails --
   that is the signal the patch landed intact).
3. Re-run this file, ``tests/test_ledger.py``,
   ``tests/test_ledger_edge.py`` and the full suite.

STUDY note (FIRST-GO, written before the first code edit on this row):

- ASKS: one fleet-repo tool/module audited to a failing test and a fix
  (``CHANGE ONLY`` of the brief), 15-60 min; done when the row note
  carries evidence (commit sha or dated sources + ranked recipe) and
  the brief CHECK result. This round adds only the lander's FIX answer.
- BEST: reuse-after-audit, not a new tool (exam class 2): sharpen the
  existing tokeniser ``_words`` (``superleader/ledger.py:20-26``) with
  the house canonicalization already used for name matching at
  ``superleader/model_match.py:85`` (``unicodedata.normalize("NFC", ...)``).
  Gaps this file fills that siblings did not: NFD/NFC equivalence inside
  the ledger's overlap words. Sibling cycle496 seats covered freshness
  closest-keyword (git1/git7), retry huge-int (git4/git10), effort_scale
  (git9/git17/git20), handoff_gate none-sentinel (git16) and dm_rules
  topic boundary (git19) -- none touched ``ledger._words``.
- DATA (measured 2026-12-15 in this worktree, unmodified HEAD ``4b50ac6``):
  ``_words("cafe\\u0301 re\\u0301sume\\u0301 strategy")`` (NFD) returns
  ``{'cafe', 'sume', 'strategy'}`` -- the combining acute U+0301 splits
  "résumé" into ``re`` (dropped, <3 letters) and ``sume`` -- while
  ``_words("caf\\u00e9 r\\u00e9sum\\u00e9")`` (NFC) returns
  ``{'café', 'résumé'}``; overlap 0, so ``do_not_repeat`` returns ``[]``
  where canonical equivalence gives 2/3 >= 0.5 and the refuted entry
  must be returned. After ``unicodedata.normalize("NFC", ...)`` the NFD
  side tokenises to ``{'café', 'résumé', 'strategy'}`` (measured).
  Existing unicode tests use precomposed codepoints on both sides only
  (``tests/test_ledger_edge.py:135-152``); no NFD case exists (grep
  2026-12-15: no ``\\u0301``/normalize in ledger tests). ``findall``
  pattern ``[^\\W\\d_]+`` (``ledger.py:26``) treats the combining mark
  as a separator, contradicting the ``do_not_repeat`` contract at
  ``ledger.py:116-120`` ("words of 3+ letters, lowercased" -- same
  visible word, same word).
- PLAN: (1) this carrier, tests-first: two both-directions NFD/NFC
  subprocess-free tests + one bytes-path test marked
  ``xfail(strict=True)`` (red now), plus NFC/NFC and ASCII guards
  (green before and after); (2) apply the READY-PATCH hunk locally,
  watch the xfail tests pass under ``--runxfail``, revert
  ``superleader/ledger.py`` byte-identical; (3) checker sub-agent
  re-runs carrier + ledger suites + full ``python3 -m pytest -q``;
  (4) commit only this file by explicit path.
- DONE-10/10: carrier is the only committed path; NFD tests red for the
  expected reason now and green under the patch; guards green in both
  states; ranked recipe with named winner below; CHECK numbers on the
  row/result line; stdlib only, no network, no keys.

Ranked recipe (the fix this audit prescribes):

1. (chosen, READY-PATCH above) ``unicodedata.normalize("NFC", text)``
   inside ``_words`` after coercion: one shared place where both the
   stored approach and the query text pass, so either side may arrive
   NFD or NFC; matches the house precedent at ``model_match.py:85``;
   ASCII and precomposed-NFC tokens are unchanged by NFC.
2. (rejected) Strip combining marks: conflates distinct words
   (e.g. a word and its unaccented form) and changes the NFC-side
   tokens that existing tests pin (``test_ledger_edge.py:150``).
3. (rejected) Add combining marks to the ``findall`` character class:
   keeps NFD tokens as ``cafe\\u0301`` strings, which still compare
   unequal to NFC ``café`` -- fixes fragmentation, not equivalence.
4. (rejected) Normalize only in ``add()``: stored side fixed, but an
   NFD query against an NFC entry still misses (test 2 below).

RESULTS (filled from measured runs 2026-12-15, this branch; see the
row note for the checker re-run):

- RED (unmodified ``ledger.py``): the 3 ``xfail_patch`` tests fail under
  ``--runxfail`` (``do_not_repeat`` returns ``[]`` both directions and
  for the NFD bytes query); the 2 guard tests pass.
- GREEN (READY-PATCH applied temporarily, then ``git checkout``-
  reverted): ``--runxfail`` 5 passed in this file; existing ledger
  suites ``tests/test_ledger.py tests/test_ledger_edge.py`` 27 passed
  with the patch applied; final committed state (patch reverted,
  ``git status`` shows only this file) is 2 passed + 3 xfailed here.
- CHECK: see row note / RESULT line for the checker sub-agent's
  carrier, ledger-suite and full-suite counts on the final file.
"""

import pytest

from superleader import ledger

xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: NFC-normalize inside ledger._words "
           "(superleader/ledger.py:26); remove this mark when the "
           "lead lands the patch -- XPASS(strict) is the signal",
)

NFD_APPROACH = "cafe\u0301 re\u0301sume\u0301 strategy"
NFC_QUERY = "caf\u00e9 r\u00e9sum\u00e9"
NFC_APPROACH = "caf\u00e9 r\u00e9sum\u00e9 strategy"
NFD_QUERY = "cafe\u0301 re\u0301sume\u0301"


def _ledger_with(tmp_path, approach):
    """One refuted entry whose approach is ``approach``."""
    led = ledger.Ledger(tmp_path / "ledger.jsonl")
    led.add("s", approach, "refuted", "why")
    return led


@xfail_patch
def test_nfd_approach_matches_nfc_query(tmp_path):
    """Stored NFD approach vs precomposed query: overlap is 2/3 >= 0.5.

    Unpatched: ``_words`` fragments both accented NFD words, overlap 0,
    and the refuted entry the caller must not repeat is missed."""
    led = _ledger_with(tmp_path, NFD_APPROACH)
    assert [e["subject"] for e in led.do_not_repeat(NFC_QUERY)] == ["s"]


@xfail_patch
def test_nfc_approach_matches_nfd_query(tmp_path):
    """Mirror direction: precomposed entry vs NFD query text."""
    led = _ledger_with(tmp_path, NFC_APPROACH)
    assert [e["subject"] for e in led.do_not_repeat(NFD_QUERY)] == ["s"]


@xfail_patch
def test_nfd_bytes_query_matches_nfc_approach(tmp_path):
    """Bytes input takes the decode branch of ``_words``; the normalize
    step must sit after coercion so this path is fixed too."""
    led = _ledger_with(tmp_path, NFC_APPROACH)
    assert [e["subject"] for e in led.do_not_repeat(
        NFD_QUERY.encode("utf-8"))] == ["s"]


def test_nfc_approach_matches_nfc_query_guard(tmp_path):
    """Guard (green before and after the patch): the precomposed-vs-
    precomposed path pinned by ``test_ledger_edge.py:150`` is unchanged."""
    led = _ledger_with(tmp_path, NFC_APPROACH)
    assert [e["subject"] for e in led.do_not_repeat(NFC_QUERY)] == ["s"]


def test_ascii_and_unrelated_query_guard(tmp_path):
    """Guard: plain ASCII matching and a no-overlap query are unchanged
    by canonicalization (NFC is the identity on ASCII)."""
    led = _ledger_with(tmp_path, "retry with backoff strategy")
    assert [e["subject"] for e in led.do_not_repeat("backoff retry")] == ["s"]
    assert led.do_not_repeat("completely unrelated words") == []
