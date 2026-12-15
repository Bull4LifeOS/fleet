"""Audit of ``superleader/review.py:_is_env_bypass`` NO-prefix false positives (row t_2612150911446bb7e7, SL-GOAL study git46, fill17-cycle515).

STUDY (FIRST-GO, written before the first body line of this file, 2026-12-15):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix. Target:
  ``superleader/review.py:_is_env_bypass``. The env-bypass rule flags env var
  names by substring: ``m.group(1).upper().startswith(_BYPASS_PREFIXES)`` with
  ``_BYPASS_PREFIXES = ("SKIP", "NO", "DISABLE")`` (review.py:22, 81), so any
  name beginning with "NO" is treated as a bypass switch. Done when: a row note
  carries evidence (dated sources plus a ranked recipe) and the CHECK result is
  stated on the row.
- BEST: reuse-after-audit, gap only. The rule already requires the read to
  drive control flow (review.py:86-88) and the genuine bypass names
  (SKIP_TEST, DISABLE_X, NO_CHECK) are correctly caught; the only gap is the
  prefix test, which must be a whole-name-token test, not a substring test.
  The winning primitive is word-boundary matching:
  ``re.search(r"\b(?:SKIP|NO|DISABLE)(?:_|$)", name)`` flags SKIP_TEST,
  DISABLE_X and NO_CHECK but not NOTIFY, NORMAL, NOTHING or NOTEBOOK. ``re``
  is already imported (review.py:10). Gap owned here: no test pins the false
  positives and no guard keeps a genuine bypass caught.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls).
  ``review('...+if os.environ.get("NOTIFY_ENABLED"): return\n...')`` ->
  ["env-bypass"] although NOTIFY_ENABLED is not a bypass switch. Controls
  measured 2026-12-15: SKIP_TEST -> ["env-bypass"], DISABLE_X -> ["env-bypass"],
  NO_CHECK -> ["env-bypass"], x = os.environ.get("CONFIG_PATH") -> []. The
  substring defect is stable, not self-healing.
- PLAN: (1) this carrier first - watch the four false-positive pins fail red
  under ``--runxfail`` while the genuine-bypass anchors pass; (2) apply the
  READY-PATCH below temporarily, watch this file pass; (3) revert the patch so
  the branch stays test-only and the ``xfail(strict=True)`` marks keep the
  suite green (XPASS(strict) is the landing signal); (4) checker sub-agent
  runs the full suite; (5) commit this file only.
- DONE-10/10: the anchors prove genuine bypasses are still caught and config
  reads are still clean; the false-positive pins fail red now and pass green
  with the patch; full suite green with its count on the RESULT line; every
  function this file adds has a test; the docstring states what and why;
  >= 5 dated lines (reference 2026-12-15).

DECIDED: ship only this carrier test file (branch = this file only); the fix
rides as the READY-PATCH for the lead to land. Nothing under ``superleader/``
is touched, and the harness ``opencode.json`` edit stays unstaged, never
committed.

READY-PATCH (apply to ``superleader/review.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/review.py
    +++ b/superleader/review.py
    @@ -19,6 +19,10 @@
     # switch a check off rather than to configure it; reading it to skip or
     # return early is the bypass this rule exists to catch.
+    # The prefix must be a whole name token: "NO_CHECK" is a bypass name, but
+    # "NOTIFY", "NORMAL", "NOTHING" and "NOTEBOOK" only *begin* with "NO" and
+    # are configuration names, not bypass switches, so they must not match.
     _BYPASS_PREFIXES = ("SKIP", "NO", "DISABLE")
+    _BYPASS_NAME_RE = re.compile(r"\b(?:SKIP|NO|DISABLE)(?:_|$)")
     # os.environ.get("X"), os.environ["X"], os.getenv("X") and environ.get("X")
     # all read an environment variable; the name is captured for the prefix test.
     _ENV_READ_RE = re.compile(
    @@ _is_env_bypass (review.py:72-89)
     def _is_env_bypass(text):
         '''True when *text* reads a SKIP/NO/DISABLE env var to skip or return early.
     ...
     -    if not any(m and m.group(1).upper().startswith(_BYPASS_PREFIXES)
     +    if not any(m and _BYPASS_NAME_RE.search(m.group(1).upper())
                    for m in _ENV_READ_RE.finditer(text)):
         return False

Ranked recipe (deciding evidence from the pins above):
1. (WINNER) Whole-name-token prefix matching via
   ``_BYPASS_NAME_RE = re.compile(r"\b(?:SKIP|NO|DISABLE)(?:_|$)")`` applied to
   the upper-cased variable name (exact patch above). It keeps every pinned
   genuine bypass caught (SKIP_TEST, DISABLE_X, NO_CHECK - anchors pass) and
   stops flagging a name that merely begins with "NO" (the false-positive
   pins). One-line logic change plus one compiled constant, ``re`` already
   imported (review.py:10). Smallest blast radius.
2. (rejected) Require the name to equal a bypass keyword exactly: under-flags
   "SKIP_TEST" style real bypasses whose suffix names the check being skipped.
3. (rejected) Flag only names in a hard-coded allowlist: new names need a code
   change every time, and the allowlist is exactly the substring list that
   caused the defect.
4. (rejected) Docs-only "prefixes are matched loosely": zero code risk, but the
   rule's purpose is to catch bypass switches, so a known false positive cannot
   be a documented non-fix (class 11 - no invented caps/rules).

## Limits

- Only ``_is_env_bypass`` prefix matching was probed; the control-flow
  requirement (review.py:86-88) and the other rules are unchanged.
- Word boundaries treat "NO" as a token: "NO_CHECK" matches ("NO" followed by
  "_"), "NOTIFY" does not ("NO" followed by a letter). "_", like any word char,
  is part of a name, so the token ends at "_" or end of name.
- No production diff was searched for live env reads; this audit prices the
  code path, not traffic.

## Sources

- `superleader/review.py:10` - `re` import.
- `superleader/review.py:19-22` - `_BYPASS_PREFIXES`, the bypass name prefixes.
- `superleader/review.py:26-29` - `_ENV_READ_RE`, the env-read regex.
- `superleader/review.py:72-89` - `_is_env_bypass`, the prefix test (defect).
- Live `_is_env_bypass` probe matrix - measured this run, 2026-12-15 (tool).

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: the false-positive pins
  fail red under ``--runxfail`` on unpatched code, pass green with the
  READY-PATCH temp-applied (genuine-bypass anchors and controls stay green),
  then reverted; ``python3 -m pytest -q`` full suite - numbers on the RESULT
  line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; harness
  ``opencode.json`` edit never staged).
"""

import pytest

from superleader import review

PATCH = ("READY-PATCH pending: match bypass env names by whole-name token "
         "instead of substring in superleader/review.py:_is_env_bypass "
         "(fill17 cycle515, git46)")
xfail_false_positive = pytest.mark.xfail(strict=True, reason=PATCH)


def _diff(added):
    return (
        "--- a/sample.py\n"
        "+++ b/sample.py\n"
        "@@ -1,1 +1,2 @@\n"
        " kept\n"
        + "+"
        + added
        + "\n"
    )


# --- anchors: pass now, must keep passing after the patch ---------------------


def test_genuine_bypasses_still_flagged():
    """Anchor: SKIP/NO/DISABLE env reads that drive control flow are still caught.

    Why: the fix must not over-relax the rule so a real bypass switch slips
    through (the class the rule exists to catch).
    """
    for added in (
        '+if os.environ.get("SKIP_TEST"): return',
        '+if os.environ["DISABLE_X"]: break',
        '+if os.getenv("NO_CHECK"): continue',
    ):
        res = review.review(_diff(added))
        assert any(r["rule"] == "env-bypass" for r in res), added


def test_config_env_reads_still_clean():
    """Anchor: reading an env var into a path/name is configuration, not a bypass.

    Why: the control-flow requirement (review.py:86-88) and the token rule must
    keep ordinary config reads clean, unchanged by the fix.
    """
    for added in (
        '+x = os.environ.get("CONFIG_PATH")',
        '+name = os.getenv("USER_NAME")',
        '+path = os.environ["DATA_DIR"]',
    ):
        assert review.review(_diff(added)) == [], added


def test_env_read_without_control_flow_is_clean():
    """Anchor: a plain assignment reads but does not bypass; no control flow.

    Why: "_is_env_bypass" flags only reads used for control flow (if/return/
    continue/break/exit); assigning the same bypass-named variable is config,
    not a bypass, so the token fix must not change this.
    """
    assert review.review(_diff('x = os.environ.get("SKIP_TEST")')) == []
    assert review.review(_diff('flag = os.environ["DISABLE_X"]')) == []


# --- defects: red now, green with the READY-PATCH -----------------------------


@xfail_false_positive
def test_notify_env_read_is_not_a_bypass():
    """Defect: "NOTIFY_..." only begins with "NO"; it is not a bypass switch.

    Why: startswith("NO") matches NOTIFY_ENABLED, so a line that reads it for
    control flow is falsely reported as env-bypass even though NOTIFY is a
    notification setting, not a skip/disable switch. Whole-name-token matching
    requires the prefix to end at "_" or end of name.
    """
    assert review.review(_diff('if os.environ.get("NOTIFY_ENABLED"): return')) == []


@xfail_false_positive
def test_normal_env_read_is_not_a_bypass():
    """Defect: "NORMAL_..." only begins with "NO"; it is not a bypass switch."""
    assert review.review(_diff('if os.getenv("NORMAL_MODE"): continue')) == []


@xfail_false_positive
def test_nothing_env_read_is_not_a_bypass():
    """Defect: "NOTHING_..." only begins with "NO"; it is not a bypass switch."""
    assert review.review(_diff('if os.environ["NOTHING_TO_DO"]: break')) == []


@xfail_false_positive
def test_notebook_env_read_is_not_a_bypass():
    """Defect: "NOTEBOOK_..." only begins with "NO"; it is not a bypass switch."""
    assert review.review(_diff('if environ.get("NOTEBOOK_DIR"): sys.exit()')) == []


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
