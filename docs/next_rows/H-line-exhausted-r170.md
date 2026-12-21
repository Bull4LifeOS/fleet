# H-line-exhausted-r170: line H is retired - nothing left to file

## INTENT
Plan line H for round 170 (webhook.py, webhook_retry.py, worktree.py, worktree_changes.py, worktree_clean.py, worktree_prune.py, worktree_repair.py, worktree_stale.py, worktree_status.py, worktree_sweep.py, zombie.py). None of the 11 is on main: webhook and zombie were retired by landed SL-H rows (zombie by row t_261220234200d93487) and the eight worktree modules by landed SL-H cluster rows; every path is recorded in tests/retired_modules.txt on origin/main. A module no longer on main is skipped (brief r7), so no WIRE or RETIRE row can be filed for any of them; this note records one disposition per module instead (no row: not on main, already retired). A bare-word census (git grep -n -w <name> -- burst study .github superleader examples docs evals tests) finds no live importer in burst/, study/ or .github/: the only code reference is burst/supervisor.py:1705 importing superleader.zombie inside try/except that degrades to gate_open = 'pass', so the live harness already tolerates its absence (H-ZOMBIE-WIRE, row t_261220054207f7046b), and tests/test_exam_c07_idle_open_rows.py pins that retirement; the worktree jobs the live harness still needs (create/remove per row) it does itself with git subprocess calls at burst/supervisor.py:1334,1336.

## OPEN ROWS
- none: no open row touches these files. docs/next_rows on origin/main holds no H file (only the README.md keeper), HELD NOW (2026-12-21T11:36:28Z) holds no superleader/ line-H path, and the open rows named in the brief (SL-G sqlite_board, SL-D loop-meter cluster, the SL-X I-* retires, SL-A fleet_html, SL-B handoff cluster and journal, SL-F rule_ledger, STATUS-PREFLIGHT, RUNNER-HOUR-CUT) name no line-H module; the bare-word census finds no live importer anywhere in burst/, study/ or .github/ - only the guarded zombie import in burst/supervisor.py and docs/test prose about retired code.

## DONE WHEN
- `git ls-tree origin/main superleader/` lists none of superleader/webhook.py, superleader/webhook_retry.py, superleader/worktree.py, superleader/worktree_changes.py, superleader/worktree_clean.py, superleader/worktree_prune.py, superleader/worktree_repair.py, superleader/worktree_stale.py, superleader/worktree_status.py, superleader/worktree_sweep.py, superleader/zombie.py.
- tests/retired_modules.txt on origin/main records all 11 line-H paths (webhook.py, webhook_retry.py, worktree.py, worktree_changes.py, worktree_clean.py, worktree_prune.py, worktree_repair.py, worktree_stale.py, worktree_status.py, worktree_sweep.py, zombie.py).
- The lint CHECK prints an empty problem list for every file under docs/next_rows/, this note included.
- `python3 -m pytest -q` passes: this note adds no code, so the green suite stays green.

## FILES
- docs/next_rows/H-line-exhausted-r170.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q