# board_factory retire 1220: unused module, live build logic moved into config

ASKS: retire `superleader/board_factory.py` — it is named as the tool for "build the board from settings" but nothing in `burst/`, `study/` or `.github/` calls it; its only superleader-internal caller is `superleader/config.py::board_from` (which `superleader/cli.py` uses for `status` and `wake`).

BEST: reuse-after-retire. The build logic (backend-name resolution, hosted/SQLite aliases, the GitHub-is-retired hosted fallback, unknown-backend hosted fallback) moves into `superleader/config.py` next to `board_from`, the one live caller, so the behaviour stays pinned by the existing `test_config*.py` tests. Deleting the module and its tests is the honest retire; rewriting the kit's build path is not.

DATA (measured 2026-12-20 in this checkout):
- `grep -rn "board_factory" .` (excluding `.git`): only `superleader/board_config_check.py` (a sync comment, no code), `superleader/config.py:409,415,417` (the one delegation), `docs/howto/boards.md`, `examples/howto_own_board.py`, four `studies/*.md` (historical), `tests/audit/test_board_config_check_audit.py` (docstring only), `tests/test_sqlite_board_edge.py` (docstring only), 4 test files (`test_board_factory_edge.py`, `test_git28_..._parse_github_cycle495.py`, `test_example_own_board.py`, `test_docs_howto_boards.py`) and the frozen `tests/test_validate_next_rows.py` MANIFEST_TEXT (SL-05 row).
- `config.load` already carries the same alias spellings (`_hosted_aliases`/`_sqlite_aliases`/`_github_aliases`); `config.board_from` is pinned by `test_config.py::test_board_from_builds_board`, `test_config_backend.py` (hosted/sqlite/unknown/github→hosted), `test_config_edge.py::test_board_from_wrong_environ_and_fake_transport`.
- Precedent from sibling retires (e.g. `webhook`, `branch_prune`): delete the module, delete its tests, one line in `tests/retired_modules.txt`, never edit the frozen MANIFEST test.

PLAN: (1) delete `board_factory.py` and its two test files; (2) hoist the alias spellings to module level in `config.py`, port the build logic as private helpers, keep `board_from`'s signature/semantics (hosted default, sqlite, retired-github→hosted, unknown→hosted, construction errors propagate); (3) point the example and the docs page at `config.board_from`; (4) add the line to `tests/retired_modules.txt`; (5) full suite green.

DONE-10/10: module deleted; no live imports anywhere; `config.board_from` byte-for-byte behavioural parity with the factory (hosted/sqlite/github-hosted/unknown-hosted, token via `config.token`, `transport` passthrough); example and docs page name `config.board_from`, not the factory; `retired_modules.txt` lists the path; `python3 -m pytest -q` passes.
