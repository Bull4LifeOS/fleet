INTENT: document the worktree lifecycle for a new user with examples for create list status and remove using only shipped modules and standard library
OPEN ROWS: docs/WORKTREES.md exists but no docs/howto/worktrees.md page; agents.md and boards.md howto pages already exist; no docs_howto_worktrees test exists
DONE WHEN:
- tests/test_docs_howto_worktrees.py passes
- documented module paths all exist
FILES: docs/howto/worktrees.md (new), tests/test_docs_howto_worktrees.py (new)
CHECK: `python3 -m pytest tests/test_docs_howto_worktrees.py -q`