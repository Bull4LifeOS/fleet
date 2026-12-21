# G-line-exhausted-r155: no G module is left to plan this round (round 155)

## INTENT
Plan line G for round 155 (kit row t_26122105353756a576) and record that no WIRE or RETIRE brief is left to file: seven of its ten modules are already off main, each retired by a landed SL-G row (table below), and the three that remain on main are live (sqlite_board, called by burst/supervisor.py through config and board_factory), kept because exam cases c04 and c12 are the only executable checks of rules 4 and 12 (verify_gate), or blocked by a held importer (wake, whose only importer superleader/loop.py is held by the open SL-D row). So every WIRE or RETIRE brief written now would either plan a file that does not exist, overlap a held path, or delete an admin rule's only check.

| module | on main now | disposition |
|---|---|---|
| scope_lease.py | no | no row: retired on main by db7cb659 (SL-G G-scope-lease-retire.md, row t_261219172649c409ff); not recorded in tests/retired_modules.txt |
| setup_check.py | no | no row: retired on main by 466fc517 (SL-G G-setup-check-retire.md, row t_2612191726522694bb); recorded in tests/retired_modules.txt:6 |
| shards.py | no | no row: retired on main by d54b191e (SL-G shards RETIRE, row t_261220034819924e33); recorded in tests/retired_modules.txt:18 |
| shell_adapter.py | no | no row: retired on main by 829f4b1d (RETIRE shell_adapter, row t_261220043015fbb0fc); recorded in tests/retired_modules.txt:23 |
| stall.py | no | no row: retired on main by b9ed6bbb (SL-G G-stall-retire.md, row t_261220113111ae8bdb); recorded in tests/retired_modules.txt:30 |
| state_admission.py | no | no row: retired on main by 550325c9 (RETIRE state_admission cluster, row t_261220022123cce505); recorded in tests/retired_modules.txt:43 |
| takeover.py | no | no row: retired on main by 4a79631c (SL-G CHECK, row t_261219125656ac3287); not recorded in tests/retired_modules.txt |
| sqlite_board.py | yes | no row: already live - burst/supervisor.py reaches it through superleader/config.py and superleader/board_factory.py (board_factory.py:196,198), so it is a live board backend, not a runner-harness gap closer; docs/howto/boards.md and docs/howto/board-transfer.md also pin it |
| verify_gate.py | yes | no row: KEPT - evals/cases/c04-installed-app-evidence.json and evals/cases/c12-done-no-evidence.json are the only executable checks of rules 4 and 12 and import verify_gate by name; retiring it deletes those checks |
| wake.py | yes | no row: retire blocked - its only importer superleader/loop.py is held by the open SL-D row t_2612210022322a79a3 (SL-D CLI D-loop-meter-cluster-retire), which changes superleader/cli.py and superleader/loop.py; removing the import overlaps that row |

Evidence at origin/main: superleader/ holds none of scope_lease.py, setup_check.py, shards.py, shell_adapter.py, stall.py, state_admission.py or takeover.py; the bare-word census `git grep -n -w <name> -- burst study .github superleader examples docs evals tests` finds no import of any of the seven. Every hit is bookkeeping (tests/retired_modules.txt where recorded) or carrier prose. sqlite_board.py, verify_gate.py and wake.py remain on main. sqlite_board is reached by the live harness through config and board_factory; verify_gate is pinned only by the two exam cases named above; wake is imported only by the held loop.py. superleader/cli.py dispatches the wake command by string name, and that path is held. evals/ pins only verify_gate (c04, c12); no kit-exam case pins the other nine. docs/howto/queue.md pins wake; docs/howto/boards.md and docs/howto/board-transfer.md pin sqlite_board.

## OPEN ROWS
- none: no open row touches docs/next_rows/G-line-exhausted-r155.md.
- held, so never planned here: t_2612210022322a79a3 (SL-D CLI: D-loop-meter-cluster-retire) changes superleader/cli.py and superleader/loop.py, which import wake (and status). No held row touches superleader/board_factory.py or superleader/config.py on the HELD NOW list dated 2026-12-21T06:06:26Z, so sqlite_board's importer is free; the module stays unplanned because it is already live.
- HELD NOW (2026-12-21T06:06:26Z) lists superleader/cli.py and superleader/loop.py among other paths; superleader/board_factory.py and superleader/config.py are not on it.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/G-line-exhausted-r155.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every G module in the table above has one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason.

## FILES
- docs/next_rows/G-line-exhausted-r155.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python -m pytest -q tests/test_docs.py