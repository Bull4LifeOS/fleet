"""Audit of ``superleader/review.py:review`` crashing on an object whose
``__str__`` raises (row t_261215115003661a77, SL-GOAL study git48, fill 5
empty burst seats cycle531). Test-only carrier, same landed shape as
``tests/test_git48_pass_ledger_huge_int_cycle495.py`` (2026-12-15): the fix
rides here as the READY-PATCH below for the lead to land; nothing under
``superleader/`` is committed.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/review.py:review``
  (read 2026-12-15) reviews a diff handed to it as text, bytes or nothing,
  and its edge suite pins "wrong types do not crash"
  (tests/test_review_edge.py:49-53, 2026-12-15). It coerces anything else
  with ``str(diff_text)`` at review.py:111-112 with no guard, so an object
  whose ``__str__`` raises (a broken wrapper, a mis-pickled payload, a debug
  proxy) makes ``review()`` raise ``RuntimeError`` instead of returning
  findings, and ``ok()`` (review.py:161-163, which delegates to ``review``)
  crashes with it. Gap: no test pins the raising-``__str__`` crash; the
  existing pin uses ``object()`` whose ``str()`` stringifies fine, so the
  gap was hidden.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``review(RaisingStr())`` raises ``RuntimeError: str boom`` (2026-12-15);
  ``ok(RaisingStr())`` raises the same (2026-12-15). Controls green 2026-12-15:
  ``review(None)`` == ``[]``; ``review("")`` == ``[]``; ``review(b"x")`` ==
  ``[]``; ``review(object())`` == ``[]``;
  ``review("--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\\n+print(token)\\n")`` ==
  ``[{"file": "x.py", "line": 1, "rule": "print-token",
  "text": "print(token)"}]`` (2026-12-15); ``ok`` of a clean diff is True;
  ``ok`` of a faulted diff is False (2026-12-15). Baseline 2026-12-15:
  ``tests/test_review_edge.py`` passes with no raising-``__str__`` case
  anywhere in it (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail red under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_review_edge.py`` pass;
  (3) revert ``superleader/review.py`` byte-identical so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the two raising-str pins fail red now and
  pass green with the patch; full suite green; committed diff is this file
  only (pre-existing harness ``opencode.json`` change excepted, never
  staged); every function this file adds has a test; the docstring states
  what and why; >= 5 dated lines (reference 2026-12-15).

READY-PATCH (apply to ``superleader/review.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/review.py
    +++ b/superleader/review.py
    @@ review, review.py:110-112 (non-string coercion)
     elif not isinstance(diff_text, str):
-        diff_text = str(diff_text)
+        try:
+            diff_text = str(diff_text)
+        except Exception:
+            diff_text = ""

Ranked recipe (2026-12-15): winner = guard the ``str(diff_text)`` coercion
in ``review`` with ``try/except Exception`` and fall back to empty text, so an
object whose ``__str__`` raises reviews as an empty diff instead of crashing
the review loop. Rejected alternatives: (1) let it raise - rejected because
the module's own edge suite promises wrong types do not crash; (2) fall back
to ``repr(diff_text)`` - rejected because a ``repr`` of a weird object is not
diff text and could seed false findings; (3) require a ``str`` input and
raise ``TypeError`` - rejected because it would break the bytes/None leniency
the edge suite pins. Date source: Python 3 stdlib - ``str()`` of an object
whose ``__str__`` raises propagates that exception and no builtin guards it.
Existing in-tree precedent: ``superleader/retro.py:_text`` (read 2026-12-15)
already guards ``str(value)`` with ``try/except Exception`` and falls back to
"" for the same reason.

## Limits

- Only ``review``'s ``str(diff_text)`` coercion was probed; ``ok`` delegates
  to ``review`` so it is covered by the same pin.
- The pin uses a local ``__str__``-raising object; no real diff payload was
  searched for one - this audit prices the code path, not traffic.

## Sources

- `superleader/review.py:92-158` - `review` and its `str(diff_text)` coercion.
- `superleader/review.py:161-163` - `ok`, which delegates to `review`.
- `tests/test_review_edge.py:49-53` - `test_wrong_types_do_not_crash` pins
  wrong types do not crash but uses `object()` (stringifies fine).
- `superleader/retro.py:36-42` - `_text` already guards `str(value)` the same
  way (in-tree precedent).
- Live probe - measured this run, 2026-12-15.

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: the two raising-str pins
  fail red under ``--runxfail`` on unpatched code, pass green with the
  READY-PATCH temp-applied (anchors and controls stay green), then reverted;
  ``python3 -m pytest -q`` full suite - numbers on the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; harness
  ``opencode.json`` edit never staged).
"""

import pytest

from superleader import review


class _RaisingStr:
    """An object whose ``__str__`` raises, used to probe the unguarded coercion."""

    def __str__(self):
        raise RuntimeError("str boom")


PATCH = ("READY-PATCH pending: guard the ``str(diff_text)`` coercion in "
         "superleader/review.py:review with ``try/except Exception`` and fall "
         "back to empty text (fill 5 empty burst seats cycle531, git48)")
xfail_raising_str = pytest.mark.xfail(strict=True, reason=PATCH)


# ---------------------------------------------------------------- anchors (green now)
def test_anchor_review_none():
    """``None`` is treated as an empty diff - no crash, no findings."""
    assert review.review(None) == []


def test_anchor_review_empty_string():
    """An empty diff string yields no findings."""
    assert review.review("") == []


def test_anchor_review_bytes():
    """A bytes diff is decoded as UTF-8 and yields no findings here."""
    assert review.review(b"x") == []


def test_anchor_review_plain_object_stringifies():
    """A plain object stringifies fine and reviews as an empty diff."""
    assert review.review(object()) == []


def test_anchor_review_finds_a_fault():
    """A real fault on an added line is reported with file, line and rule."""
    diff = "--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+print(token)\n"
    assert review.review(diff) == [
        {"file": "x.py", "line": 1, "rule": "print-token",
         "text": "print(token)"},
    ]


def test_anchor_ok_clean_and_faulted():
    """``ok`` is True for a clean diff and False for a faulted one."""
    assert review.ok("--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+kept\n") is True
    assert review.ok("--- a/x.py\n+++ b/x.py\n@@ -0,0 +1 @@\n+print(token)\n") is False


# ---------------------------------------------------------------- defect pins (xfail until READY-PATCH lands)
@xfail_raising_str
def test_pin_review_raising_str_does_not_crash():
    """An object whose ``__str__`` raises must review as empty, not crash.

    Why: ``review`` coerces any non-str/non-bytes input with
    ``str(diff_text)`` (review.py:111-112) with no guard, so a ``__str__``
    that raises propagates out of ``review()`` and kills the review loop.
    """
    assert review.review(_RaisingStr()) == []


@xfail_raising_str
def test_pin_ok_raising_str_does_not_crash():
    """``ok`` delegates to ``review`` so it must not crash either."""
    assert review.ok(_RaisingStr()) is True
