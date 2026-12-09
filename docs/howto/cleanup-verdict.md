# How the cleanup verdict decides dirty

`superleader/clean.py` holds the single verdict on whether a tree is dirty.
Four worktree callers ask that one question before anything is removed, and
they all share this one rule instead of reimplementing it: a tree is dirty
when it has untracked files of its own or stale temporary files. Nothing else
counts.

This page lists the dirty conditions and the callers that rely on the verdict.
For the surrounding flow -- create, list, prune, sweep -- see
`docs/howto/worktrees.md`.

- `superleader/clean.py` - the single verdict on whether a tree is dirty.
- `superleader/worktree_status.py` - clean or dirty status for one or all trees.
- `superleader/worktree_changes.py` - tracked changes by state, not just untracked files.
- `superleader/worktree_prune.py` - remove worktrees whose branch merged into main.
- `superleader/worktree_clean.py` - remove worktrees only after the verdict says clean.

## 1. Ask the verdict

```python
from superleader import clean

result = clean.verdict(porcelain_text, tmp_files, now)
result["ok"]         # True only when both lists are empty
result["untracked"]  # sorted untracked paths
result["stale"]      # sorted stale temporary paths
result["why"]        # "clean", or "2 untracked, 1 stale"
```

`porcelain_text` is the output of `git status --porcelain` -- a string, bytes,
or a list of lines all work. `tmp_files` is a list of `(path, epoch)` pairs
(dicts with `path`/`mtime` keys are accepted too) and `now` is the current
epoch. `ok` is true only when both lists are empty, so `why` is the only
reason string a caller needs to report.

## 2. The dirty conditions

**Untracked files.** The `?? ` entries of the porcelain output, sorted. Git
quotes paths that contain unusual characters and the verdict unquotes them,
so `"caf\303\251.txt"` reads back as `café.txt`. Output that is
NUL-separated (`--porcelain -z`) parses the same way, because a path can
never contain a NUL.

**Stale temporary files.** Entries whose age `now - mtime` is strictly greater
than the limit, which is `max_age_days` (default 3) days. A file exactly at
the limit is not stale. Unusable values for the limit -- `None`, garbage, NaN
-- fall back to 3 days, and a negative limit clamps to 0: older than now is
stale, a future file is not. A `now` that is not a number yields no stale
entries at all rather than a crash.

## 3. What is not dirty

Tracked changes are outside the verdict. Staged, unstaged, deleted, renamed
and conflicted edits to tracked files leave the verdict unchanged, so a tree
with tracked modifications is clean by this rule; use
`worktree_changes.changes` for that fuller picture. Ignored files (`!!`)
never count as untracked either.

An unreadable status is not a verdict. The callers fail closed: when
`git status` fails, or the path is unsafe, the tree counts as dirty and is
kept, never removed on a guess.

## 4. The callers that rely on the verdict

- `worktree_status.status` runs `git status --porcelain` per tree and feeds it
  through `clean.verdict`, then adds the `clean`/`dirty` aliases, the
  untracked aliases and the path guard that rejects a worktree outside the
  repository root.
- `worktree_changes.changes` reuses `clean.untracked` for its untracked list,
  so both answers agree exactly; its own `dirty` flag is deliberately wider,
  because staged and unstaged edits count there too.
- `worktree_prune.prune` consults the verdict -- through `worktree_clean`'s
  dry-run guard, never a deletion -- before removing a merged tree, and keeps
  a merged tree whose verdict is not ok.
- `worktree_clean.cleanup` asks the verdict per tree before any removal and
  records it on each result (`verdict`, `verdict_ok`, `why`); a tree that is
  not ok is aborted as dirty and kept, and only an ok tree is ever removed.

## 5. One rule, shared

Never reimplement the check in another module: `docs/WORKTREES.md` says the
same. To change what counts as dirty, change `superleader/clean.py` and let
the callers inherit it. When `clean.py` cannot be imported, each caller keeps
its own porcelain read, so the verdict is the authority whenever it is
available.

## Checklist

- The tree's porcelain output and its temporary-file list went into
  `clean.verdict`, not into a hand-rolled check.
- A not-ok verdict stopped the removal and read `why` before anything was
  deleted.
- Tracked edits were read with `worktree_changes.changes`, since the verdict
  stays silent about them.
- A failed status run was treated as dirty, not as clean.