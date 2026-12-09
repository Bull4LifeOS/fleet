# Gates: t_26120909460247538d CLI: board list rows from the configured board

Scope: add a `board list` subcommand to superleader/cli.py that builds the board the
settings name and prints one line per row, with tests in tests/test_cli_board_list.py,
after undoing the round-3 change to superleader/cli.py that landed under a title not
starting with "CLI:".

- [x] G1: the round-3 change is undone: superleader/cli.py in this worktree is
  byte-identical to origin/main before new work starts (checked by hand, no CHECK:
  the check runs once, before the implementation, so it cannot be re-run later)
  EVIDENCE: `git diff --stat origin/main -- superleader/cli.py` printed nothing;
  `git rev-parse HEAD:superleader/cli.py origin/main:superleader/cli.py` both
  37b7a9d98aaceb61cb66710153ebd1ca92e1542c; `git merge-base --is-ancestor 9758647 HEAD`
  -> NOT ancestor. The round-3 commit (9758647) is not in this branch's history.

- [x] G2: tests/test_cli_board_list.py passes
  CHECK: python3 -m pytest tests/test_cli_board_list.py -q
  EXPECT: passed

- [x] G3: `superleader board list` against a sqlite backend prints one line per row
  CHECK: bash -c 'set -e; d=$(mktemp -d); cd "$d"; PYTHONPATH=/home/runner/work/fleet/burst_work/t_26120909460247538d python3 -m superleader board init --backend sqlite --agent agent-a >/dev/null; PYTHONPATH=/home/runner/work/fleet/burst_work/t_26120909460247538d python3 -c "from superleader.sqlite_board import SqliteBoard; b=SqliteBoard(\".superleader/board.db\", agent=\"agent-a\"); b.create(title=\"first\"); b.create(title=\"second\"); b.close()"; out=$(PYTHONPATH=/home/runner/work/fleet/burst_work/t_26120909460247538d python3 -m superleader board list); n=$(echo "$out" | grep -c .); echo "board list printed $n lines: $out"'
  EXPECT: board list printed 2 lines

- [x] G4: the whole suite passes (python3 -m pytest -q)
  CHECK: python3 -m pytest -q
  EXPECT: passed

- [ ] G5: the cli.py change is committed under a title that starts with "CLI:"
  (the lander's round-3 scope rule) and carries the row id
  CHECK: git log -1 --pretty=%s
  EXPECT: CLI: board list

- [x] G6: no commit on this branch contains a key, a token or a password
  CHECK: git diff origin/main..HEAD | grep -iE "token|secret|password|api[_-]?key" | wc -l
  EXPECT: 0

<!--
Rules (full spec in references/gates.md):
- One box per outcome. Boxes are flipped by gate-check.mjs when CHECK output
  matches EXPECT, or by hand for manual gates.
- A checked box with EVIDENCE still reading "pending" counts as UNMET.
- Evidence is the deciding lines only, never a full log.
- If a gate becomes impossible, do not delete it. Add a line:
    ABANDON: G<n> <reason>
  and report it. Visible surrender is honest; silent scope-narrowing is not.
-->