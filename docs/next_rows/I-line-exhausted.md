# I-line-exhausted: no new row is left to file for line I this round

## INTENT
Plan line I for round 146 (t_261221002256372368) and record that it has no
row left to file: of the line's six plannable modules, five are already off main, each retired by a landed SL-I row and
recorded in tests/retired_modules.txt, so a brief written for any of them
plans a file that does not exist and is dropped by the feeder; the sixth,
superleader/brief.py, is live — superleader/files_disjoint.py imports it and
calls its parse on the landing path burst/supervisor.py's study_file uses —
so its disposition is no row, already decided by landed row
t_261220200720ed89a5 and recorded in the module docstring. The line's
fifteen other modules are each held by an open row (listed under OPEN
ROWS), so this round may name none of them either.

| module | on main now | disposition |
| --- | --- | --- |
| agent_adapter.py | no | no row: off main, retired by b5e3a58f (SL-X I-agent_adapter-retire, row t_261220200629728875); recorded at tests/retired_modules.txt:52; the only importers left are the three CLI adapters (superleader/aider_adapter.py:22, claude_adapter.py:14, codex_adapter.py:7), whose own retire row t_2612210022413a6b25 is open and whose tests importorskip (tests/test_aider_adapter.py:7) |
| agent_preflight.py | no | no row: off main, retired by 69ca7d7c (SL-X CHECK, row t_261219004757ae44e5); recorded at tests/retired_modules.txt:47; no caller left, and the manifest row that pinned it was retargeted to agent_adapter (tests/test_validate_next_rows.py:955), itself retired |
| board_doctor.py | no | no row: off main, retired by 841d22cc (SL-X I-board_doctor-retire, row t_2612202007034053e0); recorded at tests/retired_modules.txt:50; only embedded manifest prose remains (tests/test_validate_next_rows.py:164) |
| board_transfer.py | no | no row: off main, retired by 8eba9009 (SL-X I-board_transfer-retire, row t_261220200717c8cb9f); recorded at tests/retired_modules.txt:44; only carrier and doc prose remains (tests/test_board_export_fidelity_1210.py:91, docs/howto/board-transfer.md, which no doc test pins) |
| branch_prune.py | no | no row: off main, retired by 9f3318ca (row t_261220045703cba0e4); recorded at tests/retired_modules.txt:25; the duplicate verify row t_261220210418db297e changed no code (tests/retired_modules.txt:3) |
| brief.py | yes | no row: already live — superleader/files_disjoint.py:27 imports it and files_disjoint.py:290 calls brief.parse on the landing path that burst/supervisor.py:844 (study_file) uses; landed row t_261220200720ed89a5 (commit 06c40c6a) decided exactly this and recorded it in the module docstring (superleader/brief.py:9-13); a retire would have to edit never-plan files_disjoint.py, and a WIRE closes no measured gap: the runner gaps (doors without change, the check pass, first-write lag) never touch brief building, and build/parse are also exercised by tests/test_brief.py, tests/audit/test_brief_audit.py:187 and tests/test_files_disjoint.py:15 |

Evidence at HEAD 5a859fee, measured 2026-12-21: the bare-word census
`git grep -n -w -e <name> -- burst study .github superleader examples docs
evals tests` for each of the six names finds no import of any retired
module; every hit is bookkeeping (tests/retired_modules.txt), embedded
manifest prose (tests/test_validate_next_rows.py), importorskip-guarded
adapter tests, carrier prose (tests/audit/test_brief_audit.py:35,
tests/test_example_own_board.py:105), or doc prose
(docs/howto/board-transfer.md). No evals/cases/*.json names any of the six:
the only case whose text contains the word "brief" (c02-reuse-lookup.json)
pins superleader.brief_lint, a never-plan module. cli.py dispatches none of
the six names (superleader/cli.py:17 imports brief_lint only). docs/
next_rows on main holds only README.md, so no filed row file names any of
the six, and no open SL- row names a plannable I module either. One
leftover for a later owner, not a row this line can carry because examples/
is outside the feeder's admitted dirs: examples/howto_own_board.py:30 still
imports four retired or held modules (skipped for exactly that reason by
tests/test_example_own_board.py:31-36), and
docs/howto/board-transfer.md still teaches board_transfer usage.

## OPEN ROWS
- none: no open row touches these files. HELD NOW (2026-12-21T02:05:43Z)
  holds the fifteen other I modules, each with its own open row, so none of
  them is plannable this round: superleader/agent_prompt.py by
  t_261220200633346b61; superleader/agent_registry.py,
  superleader/agent_run.py and examples/howto_run_row.py by
  t_2612201214274f846d; superleader/aider_adapter.py,
  superleader/claude_adapter.py, superleader/codex_adapter.py and
  docs/howto/agents.md by t_2612210022413a6b25;
  superleader/board_backend.py by t_26122020064921eb27;
  superleader/board_backup.py by t_261220145511b697d9;
  superleader/board_config_check.py by t_261220200659ed85bd;
  superleader/board_factory.py and superleader/config.py by
  t_2612202007091f1460; superleader/clean.py by t_26122020072426ccb9;
  superleader/dm_rules.py by t_261220200739dc471b;
  superleader/effort_scale.py by t_26122020074704962d; and
  superleader/events.py by t_261220200755485474.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/I-line-exhausted.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every I module in the table above has one disposition that matches the commit message: WIRE, RETIRE, or "no row: <one-line reason>".

## FILES
- docs/next_rows/I-line-exhausted.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python -m pytest -q tests/test_docs.py tests/test_validate_next_rows.py
