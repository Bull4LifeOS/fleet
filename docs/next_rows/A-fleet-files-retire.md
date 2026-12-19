## INTENT

superleader/fleet_files.py renders a collected fleet report through
fleet_markdown and fleet_html (guarded imports, with fallback renderers of its
own) and atomically writes both views as fleet.md and fleet.html in a
directory. Retire it because nothing needs it: no module under superleader/,
burst/, study/, .github/, examples/ or tools/ imports it, superleader/cli.py's
dispatch never names it, and the publish surface it offers (a report folder on
disk) is not a live-harness surface — burst/supervisor.py publishes board state
through the hub API and runner results through the workflow artifacts. The
remaining mentions are prose (docs/howto/fleet.md, docs/howto/landing-events.md,
historical studies) and one live test anchor: tests/test_git50_precompact_
torn_write_cycle516_1215.py imports _atomic_write from it (line 117) to prove
the reuse recipe existed, and this row removes that anchor test with the
module. It is the last fleet-family module nothing else reaches: its own
importers (fleet_markdown, fleet_html, fleet_data) are guarded, so deleting it
breaks nothing that stays.

## OPEN ROWS

The open round-70 retire rows (A-fleet-diff-retire.md, A-fleet-enrich-retire.md)
name sibling fleet modules but no file this row names;
examples/howto_fleet.py imports fleet_data, fleet_markdown and fleet_html but
not fleet_files. One brief on main (71869873, merged into this branch by
93d191e5, not yet fed) touches this row's test edit:
docs/next_rows/F-precompact-retire.md deletes precompact.py and
tests/test_precompact.py and keeps tests/test_git50_precompact_torn_write_
cycle516_1215.py, which this row edits (it removes only the _atomic_write
anchor test, leaving every precompact, handoff and brief_lint test in place).
Note for the lead: that brief's reason that test_git50 "imports handoff,
brief_lint and _atomic_write, not precompact" is contradicted by the file —
its tests at lines 130, 145 and 220 call precompact.write, precompact.render
and read precompact.__file__ — so if precompact.py is deleted first,
tests/test_git50 breaks at import before this row's edit can help.

## DONE WHEN

- superleader/fleet_files.py, tests/test_fleet_files.py and
  tests/test_fleet_files_edge.py are deleted.
- No import of fleet_files remains under superleader/ or tests/:
  `git grep -nE "from .{0,30}fleet_files import|import fleet_files" -- superleader tests`
  prints nothing (prose mentions in other files' STUDY notes and patch
  strings are not imports and stay).
- tests/test_git50_precompact_torn_write_cycle516_1215.py loses only the
  anchor whose subject is the retired primitive: the test
  test_repo_atomic_primitive_is_live_and_cleans_up and its
  `from superleader.fleet_files import _atomic_write` (lines 110-124) are
  removed, and `python -m pytest -q tests/test_git50_precompact_torn_write_
  cycle516_1215.py` still passes the remaining tests unchanged.
- The full suite stays green: `python -m pytest -q tests/` passes with no file
  outside FILES changed.

## FILES

- superleader/fleet_files.py
- tests/test_fleet_files.py
- tests/test_fleet_files_edge.py
- tests/test_git50_precompact_torn_write_cycle516_1215.py (edited: the anchor
  test above is removed)

## CHECK

`python -m pytest -q tests/` (the whole suite, per a RETIRE row) and
`git grep -nE "from .{0,30}fleet_files import|import fleet_files" -- superleader tests`
printing nothing.
