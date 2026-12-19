# C-landing-bisect-retire.md: retire the dead batch-bisect leaf nothing calls

## INTENT
Retire superleader/landing_bisect.py: it isolates the single bad branch in a failed
landing batch by repeatedly testing one half of the still-suspect branches through a
caller-supplied check (public find_bad). Nothing needs it. No caller exists anywhere in
burst/, study/, .github/ or superleader/cli.py's dispatch (git grep on main 2f2dc473);
it imports no other kit module and no kit module imports it, so it serves only itself.
The live harness never bisects a landing batch: burst/supervisor.py's run_row works one
row per turn (check pass at burst/supervisor.py:1150-1178, push at :1181, READY note at
:1192) and the merge-to-main happens outside this repo via the engine's burst_lander
(named in .github/workflows/superleader_tests.yml:3-8). Its only remaining references
are its own two test files and one dead FILES entry in the historical queue manifest
embedded in tests/test_validate_next_rows.py.

## OPEN ROWS
none among planned rows for these files. landing_branch, landing_recover and
landing_verify are also dead leaves, but each is pinned by its own dead FILES entry in
the same embedded manifest in tests/test_validate_next_rows.py (SL-12, SL-16, SL-17),
and two open rows may not share that one fixture file in a round (docs/MASTER_GOAL.md
"How a planner writes rows" rule 2: FILES disjoint). This row takes the round's single
manifest edit; the three siblings wait for it and retire in later rounds. RUNNER-HOUR-CUT
(open, a lead seat on burst/supervisor.py) names neither run_row nor run_agent here -
this row deletes a leaf module and its tests only.

## DONE WHEN
- superleader/landing_bisect.py, tests/test_landing_bisect.py and
  tests/test_landing_bisect_edge.py are deleted, and `git grep -n landing_bisect --
  superleader burst study .github` prints nothing.
- In tests/test_validate_next_rows.py the dead manifest line
  "- superleader/landing_bisect.py" is removed from MANIFEST_TEXT and the entry-count
  assertion in test_embedded_manifest_files_are_fleet_disjoint_and_real is updated from
  100 to 99; the "- tests/test_landing_bisect_edge2.py (new)" entry stays, because that
  file does not exist so its not-exists assertion still passes.
- `python -m pytest -q` passes whole: the manifest test sees 99 real, disjoint entries,
  the two deleted test files are gone, and no other test imports landing_bisect (its
  only importers were its own two test files).

## FILES
- superleader/landing_bisect.py (deleted)
- tests/test_landing_bisect.py (deleted)
- tests/test_landing_bisect_edge.py (deleted)
- tests/test_validate_next_rows.py (dead manifest entry removed; entry count 100 -> 99)

## CHECK
python -m pytest -q
