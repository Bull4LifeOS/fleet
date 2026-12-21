# I-line-exhausted-r155: no area-I module is left to plan this round

## INTENT
Plan line I for round 155 (kit row t_2612210535365868e0) and record that no WIRE or RETIRE brief is left to file: ten of the line's thirteen modules are absent from main, each retired by an earlier SL-I row and recorded in tests/retired_modules.txt, and the three that remain are live -- board_factory and config are imported by docs/howto/boards.md and examples/howto_own_board.py, and brief is imported by superleader.files_disjoint, which burst/supervisor.py calls at burst/supervisor.py:845. Every WIRE or RETIRE brief for the line would therefore plan a dead path, overlap a held path, or delete a module the harness still runs, so this file records the dispositions instead of filing rows the feeder would drop.

| module | on main now | disposition |
|---|---|---|
| agent_adapter.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:57 |
| agent_preflight.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:52 |
| agent_registry.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:45 |
| agent_run.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:46 |
| aider_adapter.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:24 |
| board_doctor.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:55 |
| board_factory.py | yes | no row: already live -- docs/howto/boards.md:73 imports it, examples/howto_own_board.py:78 and :122 call board_factory.build, and config.board_from delegates to it (config.py:415) |
| board_transfer.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:49 |
| branch_prune.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:28 |
| brief.py | yes | no row: already live -- superleader.files_disjoint imports superleader.brief (files_disjoint.py:27) and burst/supervisor.py calls files_disjoint.files_of (burst/supervisor.py:845); the module header records the earlier keep decision (SL-X I-brief-retire rejected) |
| claude_adapter.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:25 |
| codex_adapter.py | no | no row: off main, retired earlier; recorded tests/retired_modules.txt:26 |
| config.py | yes | no row: already live -- docs/howto/boards.md:73 imports it, examples/howto_own_board.py:30 imports it, and superleader/cli.py:18 imports it as _config |

## OPEN ROWS
- none: no open row touches docs/next_rows/I-line-exhausted-r155.md or names a plannable line-I module.
- HELD NOW (2026-12-21T06:35:29Z) covers docs/howto/board-check.md, examples/howto_own_board.py and superleader/board_config_check.py (open row t_261221053528e1b718, SL-X I-board_config_check-retire) plus agent_prompt.py, board_backend.py, board_backup.py, clean.py, dm_rules.py, effort_scale.py and events.py (open SL-X rows); none of the thirteen line-I modules is held, and this file names no held path.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/I-line-exhausted-r155.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- `git ls-tree HEAD superleader/` lists exactly board_factory.py, brief.py and config.py among the thirteen line-I modules, and tests/retired_modules.txt records the other ten at the lines cited above.
- The commit message lists every line-I module with WIRE <row file>, RETIRE <row file>, or "no row: <one-line reason>" matching the table above.
- `python3 -m pytest -q` passes for the whole suite (this row adds a docs file only).

## FILES
- docs/next_rows/I-line-exhausted-r155.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q
