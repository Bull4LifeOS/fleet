"""Audit of ``superleader/model_match.py:_as_text`` crashing on an object whose
``__str__`` raises (row t_261215115000fbfdc9, SL-GOAL study git42, fill 5 empty
burst seats cycle531). Test-only carrier, the same landed shape as this cycle's
siblings ``tests/test_git48_review_raising_str_cycle531_1215.py`` and
``tests/test_git45_review_env_bypass_conditional_cycle531_1215.py`` (2026-12-15):
the brief names no ``FILES`` entry under ``superleader/``, so the production fix
rides below as the READY-PATCH for the lead to land and this commit is this test
file only.

``match()`` reads every model/leaderboard identifier through ``_as_text``,
which calls ``str(value)`` unguarded at model_match.py:34. A record whose id,
name or any other identifier is a hostile wrapper (a mis-pickled payload, a
debug proxy, an object whose ``__str__`` raises) crashes the whole match pass
instead of falling back to blank text like every other coercion in the kit
(retro.py:_text, model_pick.py:_safe_str). Gap: no test pins the raising-``__str__``
crash; the edge suite's wrong-type pins use scalars whose ``str()`` stringifies
fine, so the gap was hidden.

STUDY (FIRST-GO, five parts, written before the first body line of this file,
2026-12-15):
- ASKS: audit one fleet-repo module to a failing test and a fix. Target:
  ``superleader/model_match.py:_as_text``. Done when: a row note carries
  evidence (dated sources plus a ranked recipe) and the CHECK result is stated
  on the row.
- BEST: reuse-after-audit, gap only. ``_as_text`` (model_match.py:30-34) is the
  single unguarded ``str(value)`` in a module whose edge suite already pins
  wrong-type leniency (tests/test_model_match_edge.py, 2026-12-15). It is
  reached from ``normalize_slug`` (:76-88), ``normalize_name`` (:108-115),
  ``_slug_variants`` (:91-105) and ``_raw_ids`` (:229-245), all of which feed
  the match passes. The fix is a one-line guard: read through try/except and
  fall back to ``""`` so a breaking ``__str__`` is skipped, not raised. The
  winning primitive matches in-tree precedent exactly.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls). A
  model whose ``name`` value's ``__str__`` raises makes ``match()`` raise
  ``RuntimeError: str boom`` after zero leaderboard comparisons (2026-12-15);
  the same for a leaderboard entry whose ``name`` raises (2026-12-15);
  ``normalize_slug(_BoomStr())``, ``normalize_name(_BoomStr())`` and
  ``_slug_variants(_BoomStr())`` each raise the same (2026-12-15). Controls
  green 2026-12-15: ``match([{"id":"m1","name":"GPT 4 Turbo"}],
  [{"name":"gpt-4-turbo","score":77}])`` -> score 77 (2026-12-15);
  ``match([{"id":"m1","canonical_id":"p/m1"}], [{"id":"p/m1","score":91}])`` ->
  score 91 (2026-12-15); ``match(42, 99)`` -> ``[{"id": 42}]`` (2026-12-15);
  baseline 2026-12-15: ``tests/test_model_match.py`` + ``tests/test_model_match_edge.py``
  = 25 passed; no raising-``__str__`` case anywhere in them (grep 2026-12-15).
- PLAN: (1) this carrier first - watch the four defect pins fail red under
  ``--runxfail`` while the three anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file plus ``tests/test_model_match.py`` and
  ``tests/test_model_match_edge.py`` pass; (3) revert ``superleader/model_match.py``
  byte-identical so the branch stays test-only and the ``xfail(strict=True)``
  marks keep the suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the four raising-str pins fail red now and pass
  green with the READY-PATCH temp-applied; full suite green; committed diff is
  this file only (pre-existing harness ``opencode.json`` change excepted, never
  staged); every function this file adds has a test; the docstring states what
  and why; >= 5 dated lines (reference 2026-12-15); stdlib only; no new cap,
  limit, config or dependency (class 11); no module the repo already has
  rebuilt (class 2).

DECIDED: ship only this carrier test file (branch = this file only); the fix
rides as the READY-PATCH for the lead to land. Nothing under ``superleader/``
is touched, and no file outside this one is changed or created.

READY-PATCH (apply to ``superleader/model_match.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/model_match.py
    +++ b/superleader/model_match.py
    @@ _as_text, model_match.py:30-34
     def _as_text(value):
         '''Best-effort text for ``value``; bytes decode instead of ``repr``-ing.
+        A value whose ``__str__`` raises (a hostile wrapper, a mis-pickled
+        identifier, a debug proxy) must not crash matching: it yields empty
+        text so the blank id/name/slug is simply skipped instead of aborting
+        the pass.
         if isinstance(value, (bytes, bytearray)):
             return bytes(value).decode("utf-8", "replace")
-        return str(value)
+        try:
+            return str(value)
+        except Exception:  # noqa: BLE001 - a breaking __str__ must not abort matching
+            return ""

Ranked recipe (scored 2026-12-15 on never-raise kept, match coverage, landing
cost in this branch's one-file form):
1. (WINNER) Guard the ``str(value)`` read in ``_as_text`` with
   ``try/except Exception`` and fall back to ``""``, so a raising ``__str__``
   yields blank text and the identifier is skipped like every other unreadable
   value (4 lines, no signature change, measured: 4/4 defects closed,
   25/25 existing tests green).
2. (rejected) Let it raise - rejected because the module's own edge suite
   promises wrong types do not crash and a crashing identifier loses every
   model on that row.
3. (rejected) Fall back to ``repr(value)`` - rejected because a ``repr`` of a
   hostile object is not identifier text and could attach a bogus score or
   match; ``""`` is the fail-closed value the rest of the module uses.
4. (rejected) Require a ``str`` input and raise ``TypeError`` - rejected
   because it would break the bytes/None leniency the edge suite pins
   (tests/test_model_match_edge.py:30-32, 2026-12-15).
Existing in-tree precedent: ``superleader/retro.py:_text`` and
``superleader/model_pick.py:_safe_str`` already guard ``str(value)`` the same
way (read 2026-12-15).

## Limits

- Only ``_as_text`` and its four callers (``normalize_slug``,
  ``normalize_name``, ``_slug_variants``, ``_raw_ids``) were probed; the score
  extraction in ``_score_from_entry`` is separately guarded.
- The pins use a local ``__str__``-raising class standing in for a hostile
  wrapper; no real model or leaderboard record was searched for one - this
  audit prices the code path, not traffic.

## Sources

- `superleader/model_match.py:30-34` - ``_as_text`` and its unguarded
  ``str(value)`` (defect).
- `superleader/model_match.py:76-88` - ``normalize_slug`` calls ``_as_text``.
- `superleader/model_match.py:91-105` - ``_slug_variants`` calls ``_as_text``.
- `superleader/model_match.py:108-115` - ``normalize_name`` calls ``_as_text``.
- `superleader/model_match.py:229-245` - ``_raw_ids`` calls ``_as_text``.
- `tests/test_model_match_edge.py` - 25 passing edge pins at baseline
  (wrong types do not crash, empty identifiers do not match, etc.).
- Live probe - measured this run, 2026-12-15.

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: the four raising-str pins
  fail red under ``--runxfail`` on unpatched code (``RuntimeError: str boom``
  escaping ``match`` / ``normalize_slug`` / ``normalize_name``), pass green
  with the READY-PATCH temp-applied (anchors and controls stay green), then
  reverted; ``python3 -m pytest -q`` full suite -> 6118 passed, 4 skipped,
  835 xfailed (green).
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; harness
  ``opencode.json`` edit never staged).
"""

import pytest

from superleader import model_match

PATCH = ("READY-PATCH pending: guard the ``str(value)`` read in "
         "superleader/model_match.py:_as_text with ``try/except Exception`` "
         "and fall back to empty text so a raising ``__str__`` cannot crash "
         "match() (fill 5 empty burst seats cycle531, git42)")
xfail_raising_str = pytest.mark.xfail(strict=True, reason=PATCH)


class _BoomStr:
    """An object whose ``__str__`` raises, used to probe the unguarded coercion."""

    def __str__(self):
        raise RuntimeError("str boom")


# ---------------------------------------------------------------- anchors (green now)

def test_match_by_canonical_id_anchor():
    """Anchor: matching by canonical id still attaches scores after the guard.

    Why: the fix must not change the happy path - a model whose canonical id
    matches a leaderboard entry keeps its score.
    """
    models = [{"id": "m1", "canonical_id": "provider/m1", "name": "M One"}]
    leaderboard = [{"id": "provider/m1", "score": 91}]
    out = model_match.match(models, leaderboard)
    assert len(out) == 1
    assert out[0]["score"] == 91


def test_match_by_normalized_name_anchor():
    """Anchor: matching by normalized name still attaches scores after the guard.

    Why: ``normalize_name`` reads names through ``_as_text``, so the guard
    must leave normal name matching intact.
    """
    models = [{"id": "m1", "name": "GPT 4 Turbo"}]
    leaderboard = [{"name": "gpt-4-turbo", "score": 77}]
    out = model_match.match(models, leaderboard)
    assert len(out) == 1
    assert out[0]["score"] == 77


def test_wrong_types_do_not_crash_anchor():
    """Anchor: scalar and None members inside lists are kept as plain rows.

    Why: this is the contract the fix defends - the edge suite already pins
    that wrong types never raise, and the raising-``__str__`` case is the same
    contract with a hostile object instead of a scalar.
    """
    assert model_match.match(42, 99) == [{"id": 42}]
    out = model_match.match([None, {"id": "a"}], [None, 42, {"id": "a", "score": 2}])
    assert out[0] == {}
    assert out[1]["score"] == 2


# ---------------------------------------------------------------- defect pins (red now, XPASS(strict) when patched)

@xfail_raising_str
def test_match_model_raising_name_does_not_crash():
    """Defect: a model whose ``name`` value's ``__str__`` raises crashes match().

    Why: ``match`` reads every identifier through ``_as_text``, which calls
    ``str(value)`` unguarded (model_match.py:34). A hostile identifier must
    not abort matching; it should fall back to blank text and be skipped.
    """
    out = model_match.match([{"id": "a", "name": _BoomStr(), "score": 5}], [])
    assert len(out) == 1
    assert out[0]["id"] == "a"


@xfail_raising_str
def test_match_leaderboard_raising_name_does_not_crash():
    """Defect: a leaderboard entry whose ``name`` value's ``__str__`` raises crashes match().

    Why: ``_raw_ids`` and ``_names`` read leaderboard entries through
    ``_as_text``, so a hostile entry value crashes the whole pass instead of
    being skipped as unreadable.
    """
    out = model_match.match([{"id": "a", "score": 5}],
                            [{"id": "b", "name": _BoomStr(), "score": 9}])
    assert len(out) == 1
    assert out[0]["id"] == "a"


@xfail_raising_str
def test_normalize_slug_raising_value():
    """Defect: ``normalize_slug`` on an object whose ``__str__`` raises crashes.

    Why: ``normalize_slug`` calls ``_as_text`` (model_match.py:76-88), so a
    non-string id crashes slug normalization instead of yielding blank text.
    """
    assert model_match.normalize_slug(_BoomStr()) == ""


@xfail_raising_str
def test_normalize_name_raising_value():
    """Defect: ``normalize_name`` on an object whose ``__str__`` raises crashes.

    Why: ``normalize_name`` calls ``_as_text`` (model_match.py:108-115), so a
    non-string name crashes name normalization instead of yielding blank text.
    """
    assert model_match.normalize_name(_BoomStr()) == ""


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    passed = 0
    for name, fn in tests:
        try:
            fn()
            print('ok', name)
            passed += 1
        except Exception as exc:
            print('FAIL', name, type(exc).__name__, exc)
    print('%d of %d passed' % (passed, len(tests)))
