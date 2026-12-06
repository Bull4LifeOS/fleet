# How-to page for landing a row branch

INTENT: Document the whole landing flow for a new user in one page: queue a row, create its branch in its own worktree, merge the newest main, run its tests, let the landing gate decide, merge into main or send the row back with a FIX note naming the failing test, and recover a stuck merge. Area C has the modules but no page a user can follow without reading five source files, so this closes that gap in the style of docs/howto/briefs.md and names only files and commands that exist in the repository when it is written.

OPEN ROWS: Builds on landing_queue, landing_branch, landing_merge, landing_runner, landing_decide and land_gate. Mention later C-r2 pieces such as landing_apply, landing_process and the land command only if they have landed by the time this page is written.

DONE WHEN:
- tests/test_docs_landing.py asserts the page exists, names each existing landing module, and every superleader module path named in the page exists in the repo, following the pattern of tests/test_docs_howto_briefs.py
- the page runs between 400 and 1200 words and `python3 -m pytest -q tests/test_docs_landing.py` passes

FILES: docs/howto/landing.md (new), tests/test_docs_landing.py (new)

CHECK: python3 -m pytest -q tests/test_docs_landing.py
