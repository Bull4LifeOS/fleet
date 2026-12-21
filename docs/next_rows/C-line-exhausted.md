# C-line-exhausted: no new row is left to file for line C this round

## INTENT
Plan line C for round 149 (t_26122102503172f5b5) and record that it has no row left to file: of the line's nine plannable landing modules, none exists on main any more — six fell with the apply-cluster retire (2a44e3c3) and one each with the recover (b47f37c9), verify (b467c862) and bisect (ce4d0d01) retires of 12-19 — so a brief written for any of them plans a file that does not exist and is dropped by the feeder; the two landing modules that survive, superleader/landing_queue.py and superleader/landing_runner.py, are each held by open row t_261221005018e6778c, so this round may name neither. Line C is exhausted; this file is the report.

| module | on main now | disposition |
| --- | --- | --- |
| landing_apply.py | no | no row: off main, retired by 2a44e3c3 (SL-C C-landing-apply-cluster-retire, row t_261220002711e379cc); recorded at tests/retired_modules.txt:8; no import left (census below) |
| landing_bisect.py | no | no row: off main, retired by ce4d0d01 (SL-C C-landing-bisect-retire, row t_2612190856258bb342); its 12-19 retire edited tests/test_validate_next_rows.py before the union file f7f39b78 existed, so no line in tests/retired_modules.txt |
| landing_branch.py | no | no row: off main, retired by 2a44e3c3 (row t_261220002711e379cc); recorded at tests/retired_modules.txt:9 |
| landing_decide.py | no | no row: off main, retired by 2a44e3c3 (row t_261220002711e379cc); recorded at tests/retired_modules.txt:10 |
| landing_events.py | no | no row: off main, retired by 2a44e3c3 (row t_261220002711e379cc); recorded at tests/retired_modules.txt:11; docs/howto/landing-events.md still names it (leftover 2 below) |
| landing_merge.py | no | no row: off main, retired by 2a44e3c3 (row t_261220002711e379cc); recorded at tests/retired_modules.txt:12 |
| landing_process.py | no | no row: off main, retired by 2a44e3c3 (row t_261220002711e379cc); recorded at tests/retired_modules.txt:13 |
| landing_recover.py | no | no row: off main, retired by b47f37c9 (SL-C C-landing-recover-retire, row t_261219151146c3d9b6); recorded at tests/retired_modules.txt:7 |
| landing_verify.py | no | no row: off main, retired by b467c862 (SL-C C-landing-verify-retire, row t_2612191241312d2d1f); its 12-19 retire edited tests/test_validate_next_rows.py before the union file f7f39b78 existed, so no line in tests/retired_modules.txt |
| landing_queue.py | yes | no row: held now by open row t_261221005018e6778c (C-landing-queue-retire), whose brief deletes the module, tests/test_landing_queue.py, tests/test_landing_queue_edge.py and the optional queue import in landing_runner |
| landing_runner.py | yes | no row: held by the same open row, which removes landing_runner's optional queue import, and already live - evals/run_evals.py:50 imports it and evals/run_evals.py:351 calls run_tests, so the exam harness is its caller |

Evidence at HEAD fb692488, measured 2026-12-21: the bare-word census `git grep -n -w -e <name> -- burst study .github superleader examples docs evals tests` for each of the nine names finds no import of any retired module: every hit is bookkeeping (tests/retired_modules.txt:7-13), stale r6-era manifest prose (tests/test_validate_next_rows.py SL-11..SL-17 name landing_bisect, landing_branch, landing_decide, landing_events, landing_recover and landing_verify), study prose (docs/research/sl-q1, sl-q4, sl-q8, sl-q14, sl-q16, sl-q18, sl-q21), wave-test prose (tests/test_git*, tests/test_*_1210), or doc prose. burst/, study/, .github/ and examples/ hold no hit for any of the nine; superleader/cli.py holds none (no landing dispatch); no evals/cases/*.json names any of the nine (the only "landing" hit is prose in evals/cases/README.md:34). docs/next_rows on main holds only README.md, so no filed row file names any of the nine, and no open SL- row names a plannable C module either.

Leftovers no C row can carry this round, for their owners: (1) docs/howto/landing.md still teaches superleader/landing_queue.py at :8,18,21,27 while open row t_261221005018e6778c deletes that module and edits only its pin test tests/test_docs_landing.py - after it lands, tests/test_docs_landing.py::test_named_modules_exist (scans the page, asserts every module named there still exists) goes red unless the page's queue step is swept with the module, and that page is outside the open row's FILES today. (2) docs/howto/landing-events.md still teaches retired landing_events and landing_recover, pinned green only by RETIRED_BUT_STILL_NAMED (tests/test_docs_landing_events.py:65); the page is held by open row t_2612210022322a79a3. (3) tests/test_validate_next_rows.py keeps six stale r6-era landing manifest briefs (SL-11..SL-17) naming retired modules; a retire never edits that test (union rule, tests/retired_modules.txt:1-3).

## OPEN ROWS
- none: no open row touches these files. HELD NOW (2026-12-21T03:05:22Z) holds superleader/landing_queue.py and superleader/landing_runner.py by t_261221005018e6778c (C-landing-queue-retire) and docs/howto/landing-events.md by t_2612210022322a79a3 (SL-D CLI: D-loop-meter-cluster-retire), so none of the line's eleven modules is plannable this round.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/C-line-exhausted.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every C module in the table above has one disposition that matches the commit message: WIRE, RETIRE, or "no row: <one-line reason>".

## FILES
- docs/next_rows/C-line-exhausted.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python -m pytest -q tests/test_docs.py tests/test_validate_next_rows.py
