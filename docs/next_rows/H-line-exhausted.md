# H-line-exhausted: no H module is left to plan this round

## INTENT
Plan line H for round 145 and record that it has no row left: ten of its eleven modules are already off main (each retired by a landed SL-H row) and the one that remains, zombie.py, is live in burst/supervisor.py and held by an open retire row, so no WIRE or RETIRE brief can be written now; this file reports each disposition instead of filing a duplicate row.

| module | on main now | disposition |
| --- | --- | --- |
| webhook.py | no | no row: retired on main by c18bbb80 (SL-H webhook RETIRE); recorded in tests/retired_modules.txt:31 |
| webhook_retry.py | no | no row: retired on main by aff7c066 (SL-H CHECK); recorded in tests/retired_modules.txt:32 |
| worktree.py | no | no row: retired on main by 8bcdc926 (H-worktree-cluster-retire); recorded in tests/retired_modules.txt:41 |
| worktree_changes.py | no | no row: retired on main by 90067492 (worktree_sweep RETIRE cluster); recorded in tests/retired_modules.txt:34 |
| worktree_clean.py | no | no row: retired on main by 90067492 (worktree_sweep RETIRE cluster); recorded in tests/retired_modules.txt:35 |
| worktree_prune.py | no | no row: retired on main by 90067492 (worktree_sweep RETIRE cluster); recorded in tests/retired_modules.txt:36 |
| worktree_repair.py | no | no row: retired on main by 90067492 (worktree_sweep RETIRE cluster); recorded in tests/retired_modules.txt:37 |
| worktree_stale.py | no | no row: retired on main by 90067492 (worktree_sweep RETIRE cluster); recorded in tests/retired_modules.txt:38 |
| worktree_status.py | no | no row: retired on main by 90067492 (worktree_sweep RETIRE cluster); recorded in tests/retired_modules.txt:39 |
| worktree_sweep.py | no | no row: retired on main by 90067492 (worktree_sweep RETIRE cluster); recorded in tests/retired_modules.txt:33 |
| zombie.py | yes | no row: live in burst/supervisor.py at 1633 and 1685 (zombie.gate) and pinned by evals/cases/c07-idle-open-rows.json; held by open row t_261220234200d93487 (SL-H H-zombie-retire) |

Evidence at HEAD 8cbbfb31: `git ls-files superleader/` holds only superleader/zombie.py of these eleven paths; a bare-word `git grep -n -w` over burst study .github superleader evals examples tests docs/howto finds no import of the retired ones except historical prose and the docs/WORKTREES.md importorskip lines; superleader/cli.py dispatches none of their names. The only live H module, zombie.py, is read by burst/supervisor.py at 1685 and is the module named by evals/cases/c07-idle-open-rows.json.

## OPEN ROWS
- none: no open row touches docs/next_rows/H-line-exhausted.md.
- held, so never planned here: t_261220234200d93487 (SL-H H-zombie-retire) changes superleader/zombie.py; t_2612201332524ad277 (H-worktree-cluster-retire) and 90067492 (worktree_sweep RETIRE) already landed and removed the other nine.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/H-line-exhausted.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every H module in the table above has one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason.

## FILES
- docs/next_rows/H-line-exhausted.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python -m pytest -q tests/test_docs.py