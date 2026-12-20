"""Audit of the ``superleader/precompact.py`` write path (row t_261215092300f08d25,
SL-GOAL study git50, fill16 cycle516).

RETIREMENT NOTE (2026-12-19, row t_26121906591744d0e2, F-precompact-retire):
``superleader/precompact.py`` is retired - a live census on this checkout found
no production caller (``grep -rn "precompact" burst/ study/ .github/`` = zero
matches; the only ``superleader/`` hits are ``setup_check.py``'s name-matching
strings, which the filed G-setup-check-retire row deletes). The four
precompact-dependent tests, the two ``xfail`` pins and the READY-PATCH below
are void: they patched a module that no longer exists, and the brief's claim
that this file did not import precompact was false (its old line 98 was
``# _atomic_write retired with fleet_files (SL-A); patch obsolete``). This file stays with one
test - the ``_atomic_write`` anchor - because it is the suite's only direct
coverage of the live ``superleader.fleet_files._atomic_write`` primitive
(``grep -rln "_atomic_write" tests/`` on 2026-12-19: this file only). The
original audit text below is kept as dated history, not as a pending
instruction. Disposition of the round-1 lander FIX (assert-removed at
:138/:139/:140/:151 and the rest of the removed tests): TEST-CHANGE-OK,
see the row's commit message - every removed assert belonged to the four
precompact-bound tests and the two xfail pins; the anchor test is
unchanged and nothing else in this file was weakened. The READY-PATCH
below is void with the module.

RETIREMENT NOTE 2 (2026-12-19, row t_261219075701203825, SL-A CHECK fleet_files
retire): ``superleader/fleet_files.py`` is retired - no module under superleader/,
burst/, study/, .github/, examples/ or tools/ imports it and ``superleader/cli.py``'s
dispatch never names it; the publish surface it offered (a report folder on disk) is
not a live-harness surface. The ``_atomic_write`` anchor test - the note above's one
surviving test - is removed together with the module and the line that imported that
primitive, because its subject no longer exists. With the precompact tests already
removed by fdb3ef33 (the note above), this file keeps its audit text as dated history
and collects no tests: a single-file ``pytest -q`` run reports "no tests ran" (exit
5). The row's replacement coverage is its CHECK - the full suite green plus the
import grep for the retired primitive printing nothing under superleader/ and tests/.
The READY-PATCH import lines above are marked obsolete because the primitive they
name is retired with the module.

STUDY (FIRST-GO, written before the first body line of this file, 2026-12-15):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix. Target:
  ``superleader.precompact.write`` - the pre-compaction handoff writer, the
  one file that carries the lead's state across a context cut (the H09
  handoff). Done when: the row note carries evidence (this file's commit sha
  once the branch lands) and the CHECK result (pass/fail numbers) is stated
  on the row.
- BEST: reuse-after-audit, not a rewrite (exam class 2). The winning
  primitive already exists in this repo: ``superleader/fleet_files.py:305
  _atomic_write`` (read 2026-12-15; landed by commit c6297ee 2026-12-08,
  hardened by 0d6389c) - a staged temp file in the destination's own
  directory, best-effort fsync, ``os.replace``, temp removed on any failure.
  The day-one study ``tests/test_git17_atomic_write_study_cycle504_1215.py``
  (2026-12-15) ranked exactly that recipe the winner and listed precompact
  among the writers still on the unsafe direct write. Gap owned here: nobody
  applied it to precompact (grep 2026-12-15: no temp, ``os.replace`` or fsync
  anywhere in ``superleader/precompact.py``).
- DATA: measured 2026-12-15 in this checkout. ``superleader/precompact.py:388``
  is ``dest.write_text(text, encoding="utf-8")`` - one truncating write, no
  staging. Fault injection (a ``Path.write_text`` that truncates the target
  and then raises, the torn write a full disk or a killed process produces):
  a previously written handoff is destroyed; the file reads back empty and
  the newest handoff never lands. Anchors measured green 2026-12-15:
  ``precompact.render()`` is 898 characters and lint-clean;
  ``tests/test_precompact.py`` = 23 tests (18 functions, 1 parametrized x5),
  all passing, none covers a torn write; full suite baseline = 5967 passed,
  4 skipped, 668 xfailed (2026-12-15).
- PLAN: (1) this test file first - watch the fault-injection pin fail red
  under ``--runxfail`` while the anchors pass; (2) apply the READY-PATCH
  below temporarily, watch this file and all of ``tests/test_precompact.py``
  pass; (3) revert the patch so the branch stays test-only (the landed
  precedent for a brief with no FILES section; see DECIDED) and the
  ``xfail(strict=True)`` marks keep the suite green; (4) checker sub-agent
  runs the full suite; (5) commit this file only.
- DONE-10/10: the anchors prove the reuse candidate is live in-repo and the
  handoff contract still holds; the fault-injection pin fails red now and
  passes green with the patch (XPASS(strict) is the landing signal); full
  suite green; every function this file adds has a test; the docstring states
  what and why; >= 5 dated lines.

DECIDED: ship only this carrier test file (branch = this file only); the fix
rides as the READY-PATCH for the lead to land. This brief has no FILES
section, and the landed precedent for that shape
(``tests/test_git17_atomic_write_study_cycle504_1215.py``,
``tests/test_git21_tests_red_escape_1214.py``,
``tests/test_git42_tests_red_fix_escape_1214.py``) keeps ``superleader/``
untouched so the branch cannot draw the out-of-FILES FIX. No GATES.md or
local study file is committed (the gates live outside the repo for this run
only, same reason as those waves).

READY-PATCH (for the lead; apply to ``superleader/precompact.py``, then
remove the two ``xfail(strict=True)`` marks below - XPASS(strict) is the
signal it landed):

    --- a/superleader/precompact.py
    +++ b/superleader/precompact.py
    @@ imports (precompact.py:14-17)
     try:
         from . import handoff as _handoff
    +    # _atomic_write retired with fleet_files (SL-A); patch obsolete
     except ImportError:  # pragma: no cover
         import handoff as _handoff
    +    # _atomic_write retired with fleet_files (SL-A); patch obsolete

    @@ write (precompact.py:388)
    -    dest.write_text(text, encoding="utf-8")
    +    _atomic_write(dest, text)
         return dest

MEASURED (this run, 2026-12-15): unmodified tree - 3 anchors pass, both pins
fail red (``--runxfail``: 2 failed, 3 passed). With the READY-PATCH applied
temporarily - this file and ``tests/test_precompact.py`` together: 28 passed
(``--runxfail``); the patch was then reverted so the branch stays test-only.
Full suite on the unmodified tree: 5967 passed, 4 skipped, 668 xfailed; on
the final test-only tree (this file landed, patch reverted): 5970 passed,
4 skipped, 670 xfailed (2026-12-15, this run; the checker sub-agent re-ran
the suite on the final tree and reported the same numbers). The two new pins
report as xfailed until the READY-PATCH lands.

ROW NOTE (evidence for this row, written 2026-12-15): carrier commit
8a13f94 (this file, 211 insertions, no ``superleader/`` change).
CHECK results on that tree, re-run by the checker sub-agent 2026-12-15:
full suite ``python3 -m pytest -q`` = 5970 passed, 4 skipped, 670 xfailed
(90.70s); carrier in suite mode = 3 passed, 2 xfailed; carrier with
``--runxfail`` = 2 failed, 3 passed (the two pins, red for the right
reasons). Sources are dated above (git17 study 2026-12-15; fleet_files
primitive landed 2026-12-08); the ranked recipe is the READY-PATCH: reuse
``_atomic_write`` (winner), direct ``write_text`` rejected (torn file).
"""