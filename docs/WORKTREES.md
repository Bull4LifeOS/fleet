# Worktrees: create, list, remove and clean up safely

This page explains how the SuperLeader kit uses git worktrees to give each row its
own isolated branch and working tree, and how to clean them up without losing
work. It is written for a lead agent or builder that has only Python and git, with
no person in the loop. Every example uses the standard library only.

## Why worktrees

A worktree is a second working directory attached to the same git repository. The
kit puts one row on one branch in one worktree, so a builder can edit, test and
commit without touching the main tree or another builder's files. When the row is
done the worktree is removed and its branch is merged or discarded.

The rules that make this safe:

- One worktree per row, named after the row id.
- Never follow a link that points outside the repository tree.
- Never delete a worktree that still has untracked or stale files.
- Run `clean.py`'s checks before removing anything.

## Safety: staying inside the tree

Before creating or removing a path, resolve it and confirm it is still inside the
repository root. This stops a crafted row id or branch name from escaping the
tree through a symlink or `..` segment.

```python
import os


def inside_root(root, candidate):
    """True when candidate resolves to a path inside root."""
    root_real = os.path.realpath(root)
    cand_real = os.path.realpath(candidate)
    try:
        common = os.path.commonpath([root_real, cand_real])
    except ValueError:
        return False
    return common == root_real
```

`os.path.realpath` follows links, so a symlink that points outside the tree is
rejected by `inside_root`. Use this guard for every worktree path a row supplies.

## Creating a worktree

Create the branch and worktree with git, after the safety check. Use a dedicated
branch per row so work never lands on the main line by accident.

```python
import os
import subprocess


def inside_root(root, candidate):
    root_real = os.path.realpath(root)
    cand_real = os.path.realpath(candidate)
    try:
        common = os.path.commonpath([root_real, cand_real])
    except ValueError:
        return False
    return common == root_real


def create_worktree(root, row_id, base="origin/main"):
    worktree_dir = os.path.join(root, ".worktrees", row_id)
    if not inside_root(root, worktree_dir):
        raise ValueError("worktree path escapes the repository tree")
    os.makedirs(os.path.dirname(worktree_dir), exist_ok=True)
    branch = "burst/" + row_id
    subprocess.run(
        ["git", "worktree", "add", "-b", branch, worktree_dir, base],
        cwd=root,
        check=True,
    )
    return worktree_dir, branch
```

The `.worktrees/` folder keeps every per-row tree in one place, which makes listing
and cleanup predictable. Add `.worktrees/` to `.gitignore` so the trees themselves
are never committed.

## Listing worktrees

Git prints one record per worktree in porcelain form. Parse that output instead of
scraping the human-readable table, which changes between git versions.

```python
import subprocess


def list_worktrees(root):
    result = subprocess.run(
        ["git", "worktree", "list", "--porcelain"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    )
    worktrees = []
    current = {}
    for line in result.stdout.splitlines():
        if line == "":
            if current:
                worktrees.append(current)
                current = {}
            continue
        key, _, value = line.partition(" ")
        current[key] = value
    if current:
        worktrees.append(current)
    return worktrees
```

Each record is a dict with keys such as `worktree`, `HEAD`, `branch` and
`detached`. The `worktree` value is the filesystem path of that tree.

## Removing a worktree

Remove only after the safety check and only when the tree is clean. Force removal
is for the supervisor's retry path, not for normal builder flow.

```python
import subprocess


def inside_root(root, candidate):
    root_real = os.path.realpath(root)
    cand_real = os.path.realpath(candidate)
    try:
        common = os.path.commonpath([root_real, cand_real])
    except ValueError:
        return False
    return common == root_real


def remove_worktree(root, worktree_dir, force=False):
    if not inside_root(root, worktree_dir):
        raise ValueError("worktree path escapes the repository tree")
    cmd = ["git", "worktree", "remove"]
    if force:
        cmd.append("--force")
    cmd.append(worktree_dir)
    subprocess.run(cmd, cwd=root, check=True)
```

After removal, prune stale administrative files with `git worktree prune` so a
crashed run does not leave a ghost entry behind.

```python
import subprocess


def prune_worktrees(root):
    subprocess.run(["git", "worktree", "prune"], cwd=root, check=True)
```

## Cleanup and clean.py checks

`superleader.clean` reports whether a tree is dirty. Its `verdict` function combines
two checks: untracked files from `git status --porcelain` and temporary files older
than a limit. Run it before removing a worktree so a dirty tree is never silently
deleted.

```python
from superleader import clean


def is_clean(porcelain_text, tmp_files, now):
    result = clean.verdict(porcelain_text, tmp_files, now)
    return result["ok"], result
```

A typical cleanup pass looks like this:

```python
import os
import subprocess
import time

from superleader import clean


def inside_root(root, candidate):
    root_real = os.path.realpath(root)
    cand_real = os.path.realpath(candidate)
    try:
        common = os.path.commonpath([root_real, cand_real])
    except ValueError:
        return False
    return common == root_real


def cleanup_one(root, worktree_dir, tmp_files=None, max_age_days=3):
    if not inside_root(root, worktree_dir):
        raise ValueError("worktree path escapes the repository tree")
    status = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=worktree_dir,
        capture_output=True,
        text=True,
        check=True,
    )
    result = clean.verdict(status.stdout, tmp_files or [], time.time(), max_age_days)
    if not result["ok"]:
        return False, result
    subprocess.run(["git", "worktree", "remove", worktree_dir], cwd=root, check=True)
    subprocess.run(["git", "worktree", "prune"], cwd=root, check=True)
    return True, result
```

`clean.untracked` extracts the `??` entries from porcelain output and `clean.stale`
flags files whose modification time is older than the limit. `clean.verdict`
returns `ok`, `untracked`, `stale` and `why`, so a caller can report exactly what
blocked removal.

## Worktree modules

The kit also ships helper modules for this area. They may not have landed yet in a
given checkout, so import them defensively with `importorskip` in tests and
examples.

```python
import pytest

worktree = pytest.importorskip("superleader.worktree")
worktree_clean = pytest.importorskip("superleader.worktree_clean")
worktree_status = pytest.importorskip("superleader.worktree_status")
worktree_prune = pytest.importorskip("superleader.worktree_prune")
```

When a module is available it wraps the same git commands shown above and adds the
safety guards, clean.py wiring and dirty reporting. When it is missing the example
skips cleanly instead of failing.

## A complete example

The following script creates one worktree, checks it is clean, removes it and
prunes. It uses only the standard library and the clean module.

```python
import os
import subprocess
import tempfile
import time

from superleader import clean


def inside_root(root, candidate):
    root_real = os.path.realpath(root)
    cand_real = os.path.realpath(candidate)
    try:
        common = os.path.commonpath([root_real, cand_real])
    except ValueError:
        return False
    return common == root_real


def list_worktrees(root):
    result = subprocess.run(
        ["git", "worktree", "list", "--porcelain"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    )
    worktrees = []
    current = {}
    for line in result.stdout.splitlines():
        if line == "":
            if current:
                worktrees.append(current)
                current = {}
            continue
        key, _, value = line.partition(" ")
        current[key] = value
    if current:
        worktrees.append(current)
    return worktrees


def is_clean(porcelain_text, tmp_files, now):
    result = clean.verdict(porcelain_text, tmp_files, now)
    return result["ok"], result


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = tmp
        subprocess.run(["git", "init", "-q", root], check=True)
        subprocess.run(["git", "config", "user.email", "a@b.invalid"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.name", "demo"], cwd=root, check=True)
        # one initial commit so worktrees can be created
        with open(os.path.join(root, "README.md"), "w", encoding="utf-8") as handle:
            handle.write("demo\n")
        subprocess.run(["git", "add", "README.md"], cwd=root, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=root, check=True)

        row_id = "row-1"
        wt = os.path.join(root, ".worktrees", row_id)
        assert inside_root(root, wt)
        os.makedirs(os.path.dirname(wt), exist_ok=True)
        subprocess.run(
            ["git", "worktree", "add", "-b", "burst/" + row_id, wt, "HEAD"],
            cwd=root,
            check=True,
        )
        print("created", wt)
        for item in list_worktrees(root):
            print("worktree:", item.get("worktree"))
        status = subprocess.run(
            ["git", "status", "--porcelain"], cwd=wt, capture_output=True, text=True, check=True
        )
        ok, result = is_clean(status.stdout, [], time.time())
        print("clean:", ok, result["why"])
        if ok:
            subprocess.run(["git", "worktree", "remove", wt], cwd=root, check=True)
            subprocess.run(["git", "worktree", "prune"], cwd=root, check=True)
            print("removed", wt)


if __name__ == "__main__":
    main()
```

## Notes for builders

- Post a READY note only after the worktree's tests pass and the branch is pushed.
- Leave the worktree in place until the landing gate merges or rejects the branch.
- If removal fails because of untracked files, inspect them with `git status` in the
  worktree before deciding whether to keep or delete them.
- `clean.verdict` is the single source of truth for "is this tree dirty"; do not
  reimplement its checks in another module.
