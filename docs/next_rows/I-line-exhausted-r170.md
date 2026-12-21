# I-line-exhausted-r170: line I planned or kept - nothing left to file

## INTENT
SL-PLAN round 170 (areas I), re-measured live on HEAD: line I names 13 modules - agent_adapter, agent_preflight, agent_registry, agent_run, aider_adapter, board_config_check, board_doctor, board_transfer, branch_prune, brief, claude_adapter, codex_adapter, config - of which 11 are absent from main (agent_adapter, agent_preflight, agent_registry, agent_run, aider_adapter, board_config_check, board_doctor, board_transfer, branch_prune, claude_adapter, codex_adapter), retired in earlier rounds and recorded one path per line in tests/retired_modules.txt, so they are skipped, not replanned. Of the two that remain on main: brief is already live - superleader/files_disjoint.py imports brief.parse and burst/supervisor.py:852 calls files_disjoint.files_of on every landed brief, so brief is kept (its docstring records the retire-considered-and-kept decision, SL-X I-brief-retire); config is still imported by superleader/cli.py, examples/howto_own_board.py, docs/howto/boards.md and tests/test_config.py, has no caller in burst/, study/ or .github/workflows, is not a dead cluster, and retiring it now would touch board_factory.py which is held by open row SL-G G-sqlite_board-retire, so no WIRE or RETIRE row fits either. No WIRE or RETIRE row is filed for line I.

## OPEN ROWS
none: no open row touches these files

## DISPOSITIONS (re-measured live on HEAD)
| module | on main | disposition |
| agent_adapter.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| agent_preflight.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| agent_registry.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| agent_run.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| aider_adapter.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| board_config_check.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| board_doctor.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| board_transfer.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| branch_prune.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| brief.py | yes | no row: already live - superleader/files_disjoint.py imports brief.parse and burst/supervisor.py:852 calls files_disjoint.files_of on briefs; the module's own docstring records the retire-considered-and-kept decision (SL-X I-brief-retire) |
| claude_adapter.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| codex_adapter.py | no | no row: no longer on main; retired in an earlier round, recorded tests/retired_modules.txt |
| config.py | yes | no row: still imported by superleader/cli.py, examples/howto_own_board.py, docs/howto/boards.md and tests/test_config.py; not a dead cluster and no burst/study/.github caller, so not live-harness code; retiring it now would touch board_factory.py, held by open row SL-G G-sqlite_board-retire; left for a later round |

## DONE WHEN
- The lint CHECK below prints an empty problem list for every file under docs/next_rows/, README.md included.
- The commit message lists every line-I module as WIRE <file>, RETIRE <file>, or "no row: <one-line reason>" matching this file's DISPOSITIONS table.
- `python3 -m pytest -q tests/` passes with no change to superleader/ or tests/ (this row adds only the docs file).
- `git ls-tree HEAD superleader/` shows line I as exactly brief.py and config.py - no module added or removed by this row.

## FILES
- docs/next_rows/I-line-exhausted-r170.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
