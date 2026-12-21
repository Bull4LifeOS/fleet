# H-line-exhausted-r160: line H is retired - nothing left to file

## INTENT
Plan line H (webhook.py, webhook_retry.py, worktree.py, worktree_changes.py,
worktree_clean.py, worktree_prune.py, worktree_repair.py, worktree_stale.py,
worktree_status.py, worktree_sweep.py, zombie.py) for round 160. None of the 11
is on main: webhook and zombie were retired by landed SL-H rows and the eight
worktree_* modules by landed SL-H cluster rows; every path is recorded in
tests/retired_modules.txt on origin/main. A module no longer on main is
skipped, so no WIRE or RETIRE row can be filed for any of them; this note
records one disposition per module instead (no row: not on main, already
retired). A bare-word census (git grep -n -w <name> -- burst study .github
superleader examples docs evals tests) finds no live importer: supervisor.py
imports superleader.zombie only inside try/except that degrades to gate_open =
'pass', so the live harness already tolerates its absence.

## OPEN ROWS
- none: no open row touches these files. docs/next_rows on main holds no H
  file, HELD NOW (2026-12-21T10:21:40Z) holds no superleader/H path, and a
  bare-word census finds no live importer in burst/, study/ or .github/: only
  comments in burst/supervisor.py about git worktrees and about
  superleader.zombie's gate, plus docs prose. supervisor.py imports
  superleader.zombie inside try/except that degrades to gate_open = 'pass', so
  the live harness already tolerates its absence (H-ZOMBIE-WIRE).

## DONE WHEN
- `git ls-tree origin/main superloader/` lists none of
  superleader/webhook.py, superleader/webhook_retry.py,
  superleader/worktree*.py or superleader/zombie.py.
- tests/retired_modules.txt on origin/main records all 11 line-H paths
  (webhook.py, webhook_retry.py, worktree.py, worktree_changes.py,
  worktree_clean.py, worktree_prune.py, worktree_repair.py, worktree_stale.py,
  worktree_status.py, worktree_sweep.py, zombie.py).
- The lint CHECK prints an empty problem list for every file under
  docs/next_rows/, this note included.
- `python3 -m pytest -q` passes: this note adds no code, so the green suite
  stays green.

## FILES
- docs/next_rows/H-line-exhausted-r160.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q
