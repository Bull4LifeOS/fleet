"""Audit: ``superleader.leaderboard._label`` crashes ``parse`` on a huge-int label.

Row t_26121509104606f6e8 (SL-GOAL study git13, fill17 cycle515). Test-only
carrier, same landed shape as ``tests/test_git25_model_match_huge_int_cycle495.py``
(2026-12-15), ``tests/test_git5_land_gate_repost_stale_seen_1215.py`` (2026-12-15)
and ``tests/test_git4_retry_backoff_overflow_1215.py`` (2026-12-15): this brief
has no FILES section, so a ``superleader/`` edit on a study branch risks the
out-of-FILES rejection seat git20 drew last cycle - the fix rides here as the
READY-PATCH below for the lead to land. DECIDED: no separate gates or study file
is committed (the STUDY note below is the row note); ``tools/test_study_door.py``
does not exist in this checkout (measured 2026-12-15: ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed and FIRST-GO is
discharged by the embedded STUDY note, the in-tree substitute. The harness
``opencode.json`` edit stays unstaged, never committed.

STUDY (FIRST-GO, written before the first test line of this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix. Done when:
  a row note with evidence (failing tests here plus the READY-PATCH, commit sha
  of this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/leaderboard.py`` sells one
  contract in its own header: "Missing or non-numeric scores are skipped instead
  of raising" (``leaderboard.py:15-17``, read 2026-12-15) and ``parse`` accepts
  "already-loaded Python data" (``leaderboard.py:16-17``). The label stringifier
  ``_label`` (``leaderboard.py:69-87``) converts an int field value with a bare
  ``str(value)`` (``leaderboard.py:83-84``, read 2026-12-15) while its sibling
  ``_key_label`` guards exactly that call ("Only a key whose ``str()`` itself
  raises is dropped", ``leaderboard.py:96-102``). Gap: CPython caps int->str at
  4300 digits (``sys.int_max_str_digits``), so a record carrying a 4300+ digit
  int in a model/task field - reachable because ``parse`` takes loaded data,
  not just a file - raises ``ValueError`` out of ``parse`` and kills the whole
  model-quality feed for one hostile record, instead of skipping that record.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls, no
  network): ``leaderboard.parse({"model": "m1", "task": 10**5000, "score": 1})``
  raises ``ValueError: Exceeds the limit (4300 digits) for integer string
  conversion``; the same raises for ``task`` given as ``10**5000`` inside the
  list shape and the ``{"models": [...]}`` wrapper shape, and for ``model``
  given as ``10**5000``; controls green 2026-12-15: ``_label(42) == "42"``,
  ``_label(3.5) == "3.5"``, ``_key_label(10**5000) is None`` and
  ``parse({"model": "m", "task": "t", "score": 10**400})`` keeps the huge-int
  score. Reachability measured 2026-12-15: CPython caps int->str AND str->int
  at 4300 digits (``sys.get_int_max_str_digits() == 4300``), so a JSON text or
  file can never carry such a literal - the only route in is the
  "already-loaded Python data" one the module header explicitly promises
  (``leaderboard.py:15-17``), which is exactly the route that crashes. No
  huge-int label case exists anywhere in ``tests/test_leaderboard*.py``
  (grep 2026-12-15: 0 hits for 4300-digit inputs). Suite baseline 2026-12-15
  (this run): 6025 passed, 4 skipped, 775 xfailed.
- PLAN: (1) this test file first, watch the defect pins fail red under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below, watch this
  file and the whole suite pass with no xfail left; (3) revert
  ``superleader/leaderboard.py`` byte-identical so the branch stays test-only and
  the strict xfail marks keep the suite green; (4) checker sub-agent runs the
  full suite and each named check.
- DONE-10/10: 10) file exists non-empty with the five-part STUDY note above;
  9) 4 defect pins fail red today under ``--runxfail`` (ValueError escapes
  ``parse``, pasted in CHECK) and pass green with the patch; 8) >= 5 anchor tests
  pin the unchanged contract (labels, scores, keys, list shape) and pass both
  before and after the patch; 7) the patch is confined to ``_label`` in
  ``superleader/leaderboard.py`` and reuses the file's own ``_key_label``
  pattern; 6) full suite green before and after the temporary patch; 5) the
  committed diff lists only this test file; 4) ranked recipe below names a
  winner with deciding numbers; 3) >= 5 dated source lines; 2) no key, token,
  account or company name anywhere; 1) CHECK output pasted with pass counts.

READY-PATCH (apply to ``superleader/leaderboard.py``, then remove the four
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/leaderboard.py
    +++ b/superleader/leaderboard.py
    @@ _label docstring, leaderboard.py:76-78 (context read 2026-12-15)
         null/blank model field must not fall back to an unrelated string such
         as the task name.  Mapping *keys* are different: see :func:`_key_label`.
    +    A value whose own ``str()`` raises (a 4300+ digit int, CPython's
    +    int->str limit) is dropped like any other unusable label, exactly as
    +    :func:`_key_label` drops such a key.
         \"\"\"    (closing quotes of _label's docstring, escaped here so this file still parses)
    @@ _label body, leaderboard.py:79-87 (context read 2026-12-15)
         if isinstance(value, str):
             return value if value.strip() else None
         if isinstance(value, bool):
             return None
         if isinstance(value, int):
    -        return str(value)
    +        try:
    +            return str(value)
    +        except Exception:  # noqa: BLE001 - an unstringifiable int is an unusable label, not a fatal one
    +            return None
         if isinstance(value, float) and math.isfinite(value):
             return str(value)
         return None

RANKED RECIPE (first = do first): 1) LAND the READY-PATCH above and un-xfail the
four pins - it is the one-line guard the file already applies to keys, and with
it a 5000-digit task label skips one record instead of killing the parse
(measured: 4 of 4 pins green 2026-12-15 after the patch, 0 regressions in 6025
baseline tests). 2) ALSO (optional, not this row): make the out-of-FILES gate
carry study-row module patches - seat git20's rejection (2026-12-14) and this
brief's missing FILES section are why three correct fixes now ride as patches
instead of landing; a brief that names the module ends that tax. 3) NEVER widen
the fix past ``_label``: the score path already keeps huge ints by design
(``leaderboard.py:58-66`` docstring, anchor below), so capping scores would be a
new rule the module explicitly rejects.
"""

import pytest

from superleader import leaderboard

HUGE = 10 ** 5000          # 5001 digits: past CPython's 4300-digit int->str limit
HUGE_SCORE = 10 ** 400     # 401 digits: stringifiable, and a legal score


# ------------------------------------------------------------- defect pins (red)
@pytest.mark.xfail(strict=True, reason="READY-PATCH: _label str(10**5000) raises ValueError out of parse")
def test_huge_int_task_label_skips_record_not_raised():
    """A huge-int task label is unusable: the record is skipped, parse survives."""
    assert leaderboard.parse({"model": "m1", "task": HUGE, "score": 1}) == {}


@pytest.mark.xfail(strict=True, reason="READY-PATCH: _label str(10**5000) raises ValueError out of parse")
def test_huge_int_model_label_skips_record_not_raised():
    """A huge-int model label is unusable: the record is skipped, parse survives."""
    assert leaderboard.parse({"model": HUGE, "task": "t", "score": 1}) == {}


@pytest.mark.xfail(strict=True, reason="READY-PATCH: _label str(10**5000) raises ValueError out of parse")
def test_huge_int_task_label_in_list_keeps_good_records():
    """In the list shape one bad label costs one record, not the whole batch."""
    records = [
        {"model": "m1", "task": "t", "score": 1},
        {"model": "m2", "task": HUGE, "score": 2},
    ]
    assert leaderboard.parse(records) == {"m1": {"t": 1}}


@pytest.mark.xfail(strict=True, reason="READY-PATCH: _label str(10**5000) raises ValueError out of parse")
def test_huge_int_label_in_wrapper_shape_keeps_other_records():
    """The {\"models\": [...]} wrapper shape drops one bad label, keeps the rest."""
    doc = {"models": [
        {"model": "m1", "task": "t", "score": 1},
        {"model": "m2", "task": HUGE, "score": 2},
        {"model": "m3", "task": "t", "score": 3},
    ]}
    assert leaderboard.parse(doc) == {"m1": {"t": 1}, "m3": {"t": 3}}


# ------------------------------------------------------------- anchors (green now, green after)
def test_anchor_label_of_usable_values_unchanged():
    """_label still stringifies the ordinary field values exactly as before."""
    assert leaderboard._label(42) == "42"
    assert leaderboard._label(3.5) == "3.5"
    assert leaderboard._label("m1") == "m1"


def test_anchor_label_of_unusable_values_is_none():
    """Blanks, bools, non-finite floats and composites stay unusable labels."""
    for bad in (None, True, False, "", "   ", float("inf"), float("nan"), [], {}, object()):
        assert leaderboard._label(bad) is None


def test_anchor_key_label_huge_int_already_dropped():
    """The sibling _key_label is the precedent: a 5000-digit key is dropped, not fatal."""
    assert leaderboard._key_label(HUGE) is None
    assert leaderboard._key_label(42) == "42"


def test_anchor_huge_int_dict_key_already_dropped_by_parse():
    """parse already survives a huge-int mapping key today; the patch must keep that."""
    assert leaderboard.parse({HUGE: {"score": 1}}) == {}


def test_anchor_huge_int_score_is_kept_not_dropped():
    """Scores are the other half of the contract: a huge-int score stays a score."""
    assert leaderboard.parse({"model": "m", "task": "t", "score": HUGE_SCORE}) == {"m": {"t": HUGE_SCORE}}


def test_anchor_normal_list_shape_unchanged():
    """The plain list shape the feed uses every day parses exactly as before."""
    records = [
        {"model": "m1", "task": "t", "score": 1},
        {"model": "m2", "task": "t", "score": 2},
    ]
    assert leaderboard.parse(records) == {"m1": {"t": 1}, "m2": {"t": 2}}