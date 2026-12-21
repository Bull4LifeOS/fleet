# I-line-exhausted-r164: line I planned or kept - nothing left to file

## INTENT
SL-PLAN round 164 (areas I), re-measured live on HEAD 8f089835: line I names 14 modules - agent_adapter, agent_preflight, agent_registry, agent_run, aider_adapter, board_config_check, board_doctor, board_factory, board_transfer, branch_prune, brief, claude_adapter, codex_adapter, config - of which 11 are absent from main (agent_adapter, agent_preflight, agent_registry, agent_run, aider_adapter, board_config_check, board_doctor, board_transfer, branch_prune, claude_adapter, codex_adapter), retired in earlier rounds and recorded one path per line in tests/retired_modules.txt, so they are skipped, not replanned. Of the three that remain on main: brief is already live - superleader/files_disjoint.py imports brief.parse and burst/supervisor.py:852-853 calls files_disjoint.files_of on every landed brief, so the brief's own docstring's kept-retire decision stands; board_factory is not called by burst/supervisor.py, study/worker.py or .github/workflows - only config.py (held by open rows), examples/howto_own_board.py and docs/howto/boards.md name it - so it is neither already live nor a dead cluster, and no WIRE row fits because its job, building a board backend from settings, touches none of the three measured gaps (47 % commit share, door waste ending with no change, first-write latency) while RUNNER-HOUR-CUT and STATUS-PREFLIGHT keep the supervisor's run_row/run_agent WIRE points blocked this round; config.py is held by open rows and is never planned. No WIRE or RETIRE row is filed for line I.

## OPEN ROWS
none: no open row touches these files

## DISPOSITIONS (re-measured live on HEAD 8f089835)
| module | on main | disposition |
| agent_adapter.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:58 |
| agent_preflight.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:52 |
| agent_registry.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:45 |
| agent_run.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:46 |
| aider_adapter.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:24 |
| board_config_check.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:70 |
| board_doctor.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:55 |
| board_factory.py | yes | no row: not called by burst/supervisor.py, study/worker.py or .github/workflows (only config.py - held by open rows - examples/howto_own_board.py and docs/howto/boards.md name it), so neither live nor a dead cluster; no WIRE fit (board-backend building touches none of the measured gaps; run_row/run_agent WIREs blocked by RUNNER-HOUR-CUT and STATUS-PREFLIGHT); RETIRE not filed because held config.py imports board_factory.build |
| board_transfer.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:49 |
| branch_prune.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:28 |
| brief.py | yes | no row: already live - superleader/files_disjoint.py imports brief.parse and burst/supervisor.py:852-853 calls files_disjoint.files_of on briefs; the module's own docstring records the retire-considered-and-kept decision (SL-X I-brief-retire) |
| claude_adapter.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:25 |
| codex_adapter.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt:26 |
| config.py | yes | no row: held by open rows, never plan |

## DONE WHEN
- The lint CHECK below prints an empty problem list for every file under docs/next_rows/, README.md included.
- The commit message lists every line-I module as WIRE <file>, RETIRE <file>, or "no row: <one-line reason>" matching this file's DISPOSITIONS table.
- `python3 -m pytest -q tests/` passes with no change to superleader/ or tests/ (this row adds only the docs file).
- `git ls-tree HEAD superleader/` shows line I as exactly board_factory.py, brief.py and config.py - no module added or removed by this row.

## FILES
- docs/next_rows/I-line-exhausted-r164.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
