# G-line-exhausted: no G module is left to plan this round (round 137)

## INTENT
Plan line G for round 137 and record that it has no row left: seven of its
eleven modules are already off main, each retired by a landed SL-G row (table
below), and the four that remain on main are blocked (their only importers are
held by open rows) or kept (an exam case is the only executable check of an
admin rule), so every WIRE or RETIRE brief written now would either plan a
file that does not exist or overlap a held path, and this file records each
disposition instead of filing a duplicate row.

| module | on main now | disposition |
|---|---|---|
| scope_lease.py | no | no row: retired on main by db7cb659 (SL-G G-scope-lease-retire.md, row t_261219172649c409ff); file gone; not recorded in tests/retired_modules.txt |
| setup_check.py | no | no row: retired on main by 466fc517 (SL-G G-setup-check-retire.md, row t_2612191726522694bb); recorded in tests/retired_modules.txt:6 |
| shards.py | no | no row: retired on main by d54b191e (SL-G shards RETIRE, row t_261220034819924e33); recorded in tests/retired_modules.txt:18 |
| shell_adapter.py | no | no row: retired on main by 829f4b1d (RETIRE shell_adapter, row t_261220043015fbb0fc); recorded in tests/retired_modules.txt:23 |
| stall.py | no | no row: retired on main by b9ed6bbb (SL-G G-stall-retire.md, row t_261220113111ae8bdb); recorded in tests/retired_modules.txt:27 |
| state_admission.py | no | no row: retired on main by 550325c9 (RETIRE state_admission cluster, row t_261220022123cce505); recorded in tests/retired_modules.txt:40 |
| takeover.py | no | no row: retired on main by 4a79631c (SL-G CHECK, row t_261219125656ac3287); file gone; not recorded in tests/retired_modules.txt |
| sqlite_board.py | yes | no row: retire blocked - its importers superleader/board_factory.py and superleader/config.py are held by open row t_2612202007091f1460 (SL-I I-board_factory-retire), so removing the import would overlap that row; it is a local board backend, not a runner-harness gap closer |
| status.py | yes | no row: retire blocked - its importer superleader/cli.py is held by open row t_2612210022322a79a3 (SL-D CLI D-loop-meter-cluster-retire), so removing the status command overlaps that row; it is a lead CLI report, not a runner-harness module |
| verify_gate.py | yes | no row: KEPT - evals/cases/c04-installed-app-evidence.json and c12-done-no-evidence.json are the only executable checks of rules 4 and 12 and import verify_gate by name; retiring it would delete those checks (KEEP). No WIRE either: it is a pure note gate, not a runner-harness call site |
| wake.py | yes | no row: retire blocked - its importer superleader/loop.py is held by open row t_2612210022322a79a3 (SL-D CLI D-loop-meter-cluster-retire), so removing the import overlaps that row |

Evidence at origin/main: superleader/ holds none of scope_lease.py, setup_check.py, shards.py, shell_adapter.py, stall.py, state_admission.py or takeover.py; the bare-word census `git grep -n -w <name> -- burst study .github superleader examples docs evals tests` finds no import of any of the seven. Every hit is bookkeeping (tests/retired_modules.txt where recorded) or carrier prose. sqlite_board.py, status.py, verify_gate.py and wake.py remain on main; their importers are the held modules named above (board_factory.py imports sqlite_board, config.py builds the sqlite backend, cli.py imports status, loop.py imports wake) or the exam cases (evals/cases/c04, c12), so no row is filed for them this round. evals/ pins only verify_gate (c04, c12); no kit-exam case pins the other ten. superleader/cli.py dispatches the status and wake commands by string name, and both of those paths are held.

## OPEN ROWS
- none: no open row touches docs/next_rows/G-line-exhausted.md.
- held, so never planned here: t_2612202007091f1460 (SL-I I-board_factory-retire) changes superleader/board_factory.py and superleader/config.py, which import sqlite_board; t_2612210022322a79a3 (SL-D CLI: D-loop-meter-cluster-retire) changes superleader/cli.py and superleader/loop.py, which import status and wake.
- HELD NOW (2026-12-21T04:21:32Z) touches only those importers; the four on-main G modules named above stay in place until those rows land.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/G-line-exhausted.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every G module in the table above has one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason.

## FILES
- docs/next_rows/G-line-exhausted.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python -m pytest -q tests/test_docs.py