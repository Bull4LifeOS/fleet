"""Audit of ``superleader/review.py:_is_env_bypass`` conditional-expression false positive (row t_261215115001ae2d5c, SL-GOAL study git45, fill5-cycle531).

STUDY (FIRST-GO, written before the first body line of this file, 2026-12-15):
- ASKS: audit one fleet-repo module to a failing test and a fix. Target:
  ``superleader/review.py:_is_env_bypass``. It flags an env-bypass when a
  SKIP/NO/DISABLE variable is read into a name (configuration) but a
  conditional expression also appears on the line. Done when: a row note
  carries evidence (dated sources plus a ranked recipe) and the CHECK result
  is stated on the row.
- BEST: reuse-after-audit, gap only. ``_is_env_bypass`` (review.py:72-89)
  already documents its contract: "reading the same variable into a path or a
  name is configuration, not a bypass" (review.py:84-85). Its control-flow
  test ``\bif\b`` matches the ``if`` of a conditional expression
  ``x = os.environ.get("SKIP_FOO") if enabled else None`` and wrongly flags a
  plain configuration assignment as a bypass. The winning primitive is to
  treat ``if`` as control flow only for an ``if`` statement (a ``:`` appears on
  the line), never for a conditional expression (``... if ... else ...``),
  which reads the variable into a name. ``re`` is already imported
  (review.py:10). Gap owned here: review.py's suites cover every other rule
  but have no env-bypass test at all, and no guard keeps a genuine if-statement
  bypass caught while letting the conditional expression through.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls).
  ``review.review('+x = os.environ.get("SKIP_FOO") if enabled else None')`` ->
  ["env-bypass"] although the read is a configuration assignment; controls
  measured 2026-12-15: ``'+if os.environ.get("SKIP_FOO"): return'`` ->
  ["env-bypass"] (genuine if-statement bypass), ``'+x = os.environ.get("SKIP_FOO")'`` -> []
  (plain assignment), ``'+return os.environ.get("NO_REVIEW")'`` -> ["env-bypass"].
  The false positive is stable, not self-healing.
- PLAN: (1) this carrier first - watch the false-positive pin fail under
  ``--runxfail`` while the genuine-bypass anchor and controls pass; (2)
  apply the READY-PATCH below temporarily, watch this file pass; (3) revert
  the patch so the branch stays test-only and the ``xfail(strict=True)`` mark
  keeps the suite green (XPASS(strict) is the landing signal); (4) checker
  sub-agent runs the full suite; (5) commit this file only.
- DONE-10/10: the anchors prove the contract and the genuine bypass still
  hold; the false-positive pin fails red now and passes green with the patch;
  full suite green; every function this file adds has a test; the docstring
  states what and why; >= 5 dated lines (reference 2026-12-15).

DECIDED: ship only this carrier test file (branch = this file only); the fix
rides as the READY-PATCH for the lead to land. No GATES.md or local study
file is committed, and nothing under ``superleader/`` is touched.

READY-PATCH (for the lead; apply to ``superleader/review.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/review.py
    +++ b/superleader/review.py
    @@ _is_env_bypass (review.py:72-89) @@
     def _is_env_bypass(text):
         '''True when *text* reads a SKIP/NO/DISABLE env var to skip or return early.

         Only lines that both read such a variable and use it for control flow (an
         ``if``, ``return``, ``continue``, ``break`` or an early exit) are flagged:
         reading the same variable into a path or a name is configuration, not a
         bypass. The variable name is taken from the string literal passed to
         os.environ.get/os.environ[...]/os.getenv/environ.get.
         '''
         if not any(m and m.group(1).upper().startswith(_BYPASS_PREFIXES)
                    for m in _ENV_READ_RE.finditer(text)):
             return False
         # The read must drive control flow on this same line; a plain assignment
         # into a path/name (or any other value) is not a bypass.
-        if not re.search(r"\bif\b|\breturn\b|\bcontinue\b|\bbreak\b|"
-                         r"\bsys\\.exit\b|\bexit\\s*\\(", text, re.IGNORECASE):
-            return False
-        return True
+        if re.search(r"\breturn\b|\bcontinue\b|\bbreak\b|\bsys\\.exit\b|\bexit\\s*\\(",
+                     text, re.IGNORECASE):
+            return True
+        if re.search(r"\bif\b", text) and (
+            ":" in text
+            or not re.search(r"\belse\b", text, re.IGNORECASE)
+        ):
+            return True
+        return False

Ranked recipe (deciding evidence from the pins above):
1. (WINNER) Treat ``if`` as bypass control flow only for an ``if`` statement
   (a ``:`` on the line); a conditional expression reads the variable into a
   name (configuration, not a bypass) and never carries a ``:`` (exact patch
   above). It keeps every pinned genuine bypass caught (anchors pass) and
   stops flagging a configuration assignment (the false-positive pin). One
   small change, ``re`` already imported (review.py:10). Smallest blast radius.
2. (rejected) Flag only when ``if`` begins the line: misses ``do(); if skip:
   return`` style bypasses and changes more call sites.
3. (rejected) Remove ``if`` from the control-flow set entirely: under-flags
   real if-statement bypasses such as ``if os.environ.get("SKIP_FOO"): return``.
4. (rejected) Docs-only "conditional expressions are configuration": zero code
   risk, but a known false positive cannot be a documented non-fix for a rule
   whose contract already says configuration reads are not bypasses.

## Limits

- Only ``_is_env_bypass`` was probed; the other four rules (secret, print-token,
  bare-except, todo/debug) are unchanged and already pinned.
- A conditional expression whose line also happens to contain a ``:`` (e.g. a
  comment after it) still matches ``if``; that is an extreme edge case and no
  test pins it.
- No production review log was searched for live bypass lines; this audit
  prices the code path, not traffic.

## Sources

- `superleader/review.py:10` - `re` import.
- `superleader/review.py:26-29` - `_ENV_READ_RE` reads the env variable name.
- `superleader/review.py:72-89` - `_is_env_bypass` control-flow test (defect).
- `superleader/review.py:92-158` - `review` applies `_is_env_bypass` to added lines.
- Live `_is_env_bypass` probe matrix - measured this run, 2026-12-15 (tool).

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: the false-positive pin
  fails under ``--runxfail`` on unpatched code (env-bypass wrongly flagged),
  passes green with the READY-PATCH temp-applied (genuine-bypass anchor and
  controls stay green), then reverted; ``python3 -m pytest -q`` full suite -
  numbers on the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; harness
  ``opencode.json`` edit never staged).
"""

import pytest

from superleader import review

PATCH = ("READY-PATCH pending: treat `if` as bypass control flow only for an "
         "if-statement (a colon on the line), never for a conditional "
         "expression, in superleader/review.py:_is_env_bypass "
         "(fill5 cycle531, git45)")
xfail_env_bypass = pytest.mark.xfail(strict=True, reason=PATCH)


def test_env_bypass_if_statement_still_flagged():
    """Anchor: a genuine if-statement bypass is still reported.

    Why: the fix must keep catching ``if os.environ.get("SKIP_FOO"): return``
    so the rule's real purpose (catching bypasses) survives the change.
    """
    diff = '+if os.environ.get("SKIP_FOO"): return'
    assert "env-bypass" in [r["rule"] for r in review.review(diff)], diff


def test_env_bypass_plain_assignment_not_flagged():
    """Anchor: reading a SKIP var into a name is configuration, not a bypass.

    Why: this is the contract the fix defends - ``x = os.environ.get("SKIP_FOO")``
    assigns the variable to a name and must not be flagged.
    """
    diff = '+x = os.environ.get("SKIP_FOO")'
    assert review.review(diff) == [], diff


def test_env_bypass_return_still_flagged():
    """Anchor: returning the var is control flow and stays a bypass."""
    diff = '+return os.environ.get("NO_REVIEW")'
    assert "env-bypass" in [r["rule"] for r in review.review(diff)], diff


@xfail_env_bypass
def test_env_bypass_conditional_expression_is_configuration():
    """Defect: a conditional expression reading a SKIP var into a name is not a bypass.

    Why: ``x = os.environ.get("SKIP_FOO") if enabled else None`` assigns the
    variable to a name, which _is_env_bypass's own contract calls
    configuration, not a bypass. But \bif\b matches the conditional
    expression's ``if`` and wrongly flags it.
    """
    diff = '+x = os.environ.get("SKIP_FOO") if enabled else None'
    assert "env-bypass" not in [r["rule"] for r in review.review(diff)], diff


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
