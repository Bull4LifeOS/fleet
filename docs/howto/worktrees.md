# How to use per-row worktrees

A worktree is a second working directory attached to the same git repository.
The kit puts one row on one branch in one worktree, so a builder edits, tests
and commits without touching the shared checkout or another builder's files.
This page ties the shipped worktree modules into one flow: create and list,
check, repair, prune, find stale trees, and sweep. The steps name only modules
in this repository:

- `superleader/worktree.py` - create, list and remove per-row worktrees safely.
- `superleader/worktree_status.py` - clean or dirty status for one or all trees.
- `superleader/worktree_changes.py` - tracked changes by state, not just untracked files.
- `superleader/worktree_repair.py` - forget registrations whose directory vanished.
- `superleader/worktree_prune.py` - remove worktrees whose branch merged into main.
- `superleader/worktree_stale.py` - report idle worktrees old enough to consider.
- `superleader/worktree_clean.py` - remove worktrees only after clean checks pass.
- `superleader/clean.py` - the single verdict on whether a tree is dirty.

## 1. Create and list the trees

```python
from pathlib import Path

from superleader import worktree

created = worktree.create_worktree(Path.cwd(), "row-1")
created.path     # <repo>/.worktrees/row-1
created.branch   # burst/row-1

trees = worktree.list_worktrees(Path.cwd())
for tree in trees:
    print(tree["worktree"], tree["branch"], tree["HEAD"])
```

`create_worktree` defaults the branch to `burst/<row>` and the directory to
`<root>/.worktrees/<row>`. `worktree.create(root, path, branch="...")` takes an
explicit path instead. Both refuse a path that resolves outside the repository
tree before git runs, and both return a result that unpacks as `(path, branch)`.
`list_worktrees` parses `git worktree list --porcelain`, so each record has
`worktree`, `branch`, `HEAD`, and flags such as `detached`, `locked` and
`prunable`.

## 2. Check a tree: status, then changes

```python
from superleader import worktree_changes, worktree_status

status = worktree_status.status(Path.cwd(), created.path)
status["ok"]          # True when the tree is clean
status["untracked"]   # untracked files that block removal
status["why"]         # plain reason when it is not clean

diff = worktree_changes.changes(Path.cwd(), created.path)
diff["staged"], diff["unstaged"], diff["untracked"]
diff["deleted"], diff["renamed"], diff["conflicted"]
diff["dirty"]         # True when any of those lists is non-empty
```

`worktree_status.status` runs `git status --porcelain` and applies
`clean.verdict`, so it answers the removal question: are there untracked or
stale files? That also means tracked edits still report clean. Use
`worktree_changes.changes` for the fuller picture of staged, unstaged,
untracked, deleted, renamed and conflicted paths. Both refuse a worktree
outside the repository root.

## 3. Repair ghost registrations

A crash or a hand `rm -rf` can leave a registration in `.git/worktrees/` for a
directory that no longer exists. `git worktree list` still shows the ghost and
confuses every later step. Repair forgets only those vanished registrations:

```python
from superleader import worktree_repair

dry = worktree_repair.repair(Path.cwd())          # dry_run=True is the default
dry.missing       # vanished registrations that are safe to forget
dry.would_prune   # the same list, since nothing was changed

applied = worktree_repair.repair(Path.cwd(), dry_run=False)
applied.pruned    # candidates git no longer lists afterwards
applied.kept, applied.skipped, applied.errors
```

Repair never deletes a directory itself. Its only mutating command is
`git worktree prune --expire now`, and it runs only with `dry_run=False` and at
least one safe candidate. The main tree, bare entries, linked paths and locked
entries are kept or skipped, never treated as ghosts.

## 4. Prune merged trees

`worktree_prune.prune` removes worktrees whose branch is already an ancestor of
the main branch, but only when the tree is clean, unlocked, not detached, and
inside a trusted root:

```python
from superleader import worktree_prune

preview = worktree_prune.prune(Path.cwd(), main_branch="main", dry_run=True)
preview.removed   # merged trees a real run would remove
preview.kept      # dirty, unmerged, locked or main-branch trees
preview.skipped   # paths that failed the link or inside-root guard

result = worktree_prune.prune(Path.cwd(), main_branch="main")
result.removed, result.errors
```

Unlike repair, `prune` applies by default, so pass `dry_run=True` first and read
the preview. For a tree that is clean but whose branch is not merged,
`worktree_clean.cleanup(root, [path], dry_run=True)` gives the same kind of
preview, and `clean.verdict` is the authority on what counts as dirty.

## 5. Find stale trees

```python
from superleader import worktree_stale

idle = worktree_stale.candidates(Path.cwd(), max_age_days=7)
for entry in idle:
    print(entry["path"], entry["branch"], entry["age_days"])
```

`candidates` returns only linked worktrees whose last commit is older than the
limit and that are clean and unlocked; `worktree_stale.report` returns every
linked tree with its age so you can choose a different limit. Both only report:
they delete nothing. Hand the returned paths to the cleanup modules once you
have decided.

## 6. Sweep: one dry-run pass over all of them

A sweep is the whole flow in one safe pass: repair preview, stale report, prune
preview. Run it in that order and change nothing until you have read the output:

```python
from superleader import worktree_prune, worktree_repair, worktree_stale

ghosts = worktree_repair.repair(root, dry_run=True)
idle = worktree_stale.candidates(root, max_age_days=7)
merged = worktree_prune.prune(root, main_branch="main", dry_run=True)

print(ghosts.would_prune, idle, merged.removed, merged.errors)
```

When a single sweep helper has landed, it runs this same pass with `dry_run=True`
by default; until then, the three calls above are the sweep. Only after reading
the report do you opt in, with `dry_run=False` on repair and a call to prune or
`worktree_clean.cleanup` without the dry-run flag.

## Safety and defaults

Removal never follows a link out of the tree: every removal checks that the path
resolves strictly inside the repository and refuses a path that is, or passes
through, a symbolic link. Dirty trees are kept, not forced, and a failed status
check counts as dirty. For `worktree_repair.repair`, `dry_run=True` is the
default, so a first run deletes nothing until the lead opts in with
`dry_run=False`; `worktree_prune.prune` and `worktree_clean.cleanup` apply by
default, so always pass `dry_run=True` for their first pass.

## Checklist

- The row has one worktree on its own branch, listed by `worktree.list_worktrees`.
- `worktree_status.status` is clean, and `worktree_changes.changes` shows only
  the work you meant to keep.
- Ghost registrations were previewed with `worktree_repair.repair` before
  applying.
- Merged trees were previewed with `worktree_prune.prune(..., dry_run=True)`
  before any removal.
- Idle trees came from `worktree_stale.candidates`, not from guessing.
- Every removal path stayed inside the tree and no link was followed out.
