# I-board-backend-cluster-retire.md: retire the dead board-backend cluster

## INTENT
Retire the three dead board-backend modules as one cluster (r7): superleader/board_backend.py (the shared five-call base), superleader/github_board.py (the GitHub Issues backend) and superleader/github_paged_board.py (its page-walking subclass). Nothing in the live harness calls any of them: burst/supervisor.py:91 reads its board through its own Hub and study/worker.py never touches a board. The kit CLI's board command goes through config.board_from (config.py:406) to board_factory, which already falls back to the hosted backend when these modules are absent (board_factory.py:270-274), and their superleader importers are only each other plus guarded fallbacks (github_board.py:14-20, sqlite_board.py:48-52, board_factory.py:270-281). None of the measured gaps (47% commit yield, 41% no-change doors, 1560s median first write) is a missing GitHub Issues backend. The round-83 B brief that named two of the three was dropped at feed 2253eecd, and the round-84 and round-98 versions were dropped for editing files owned by open rows; this brief names only unowned files and composes with those rows.

## OPEN ROWS
- I-board-transfer-retire (round 70, feed c4fc39f1, open: board_transfer.py and tests/test_board_transfer.py on main). tests/test_board_transfer.py:12 hard-imports github_board, so this row builds only after that row lands (it deletes that test file). This row names none of those files.
- G-sqlite-board-retire (round 83, feed 26caff80, open: sqlite_board.py on main). Owns superleader/board_factory.py, docs/howto/boards.md, docs/howto/board-transfer.md and tests/test_docs_howto_boards.py. Those files stay out of this row's FILES: boards.md keeps naming the deleted modules until the G row rewrites its github section, and tests/test_docs_howto_boards.py::test_named_modules_exist keeps passing because boards.md still names them (the G row removes them together). This row builds only after the G row lands.
- I-agent-adapter-retire (round 80, feed 16431613, open: agent_adapter.py on main). Owns tests/test_validate_next_rows.py, whose MANIFEST_TEXT keeps dead SL-02 and SL-08 blocks as strings; this row edits neither, and that test stays green (no module import).
- I-board-config-check-retire, I-board-doctor-retire, I-board-backup-retire (round 70, feed c4fc39f1, open): own their own modules and tests; this row names none of them.
- The fed adapter, fleet, landing, worktree, ledger and notice rows name no file this row lists.

## DONE WHEN
- superleader/board_backend.py, superleader/github_board.py and superleader/github_paged_board.py are deleted; `git grep -nE "github_board|github_paged_board|board_backend" -- superleader` prints nothing except board_factory.py's guarded `_try_import("...")` string literals (which fall back to the hosted backend) and config.py's backend-name settings keys.
- board_factory still builds a hosted board for a github setting: `python3 -c "from superleader.board_factory import build; from superleader.config import Settings; print(type(build(Settings(backend='github'))).__name__)"` prints the hosted class and exits 0.
- Deleted test files: tests/test_board_backend.py, tests/test_board_backend_edge.py, tests/test_board_contract.py, tests/test_github_board.py, tests/test_github_board_closed.py, tests/test_github_board_edge.py, tests/test_github_create_shapes.py, tests/test_github_paged_board.py, tests/test_github_paged_board_edge.py, tests/test_github_paged_board_page_size.py, tests/test_board_factory_github_paged.py, tests/test_git28_board_factory_parse_github_cycle495.py.
- tests/test_board_factory_edge.py keeps its sqlite and hosted tests and drops only its github parts (the github_board import at :23, backend_name github cases at :97 and :105, _parse_github tests from :174, GithubBoard build test at :406); `python3 -m pytest -q tests/test_board_factory_edge.py` passes.
- tests/test_config_backend.py stays unchanged; its github case is skipped via pytest.importorskip once github_board is gone: `python3 -m pytest -q tests/test_config_backend.py` passes.
- tests/retired_modules.txt gains three lines (superleader/board_backend.py, superleader/github_board.py, superleader/github_paged_board.py), union-merged.
- `python3 -m pytest -q tests/` passes whole, with only the intended deletions and edits.
- The build commit carries `TEST-CHANGE-OK: retires board_backend` because tests/test_board_factory_edge.py is edited (github parts removed) rather than deleted.

## FILES
- superleader/board_backend.py, superleader/github_board.py, superleader/github_paged_board.py (deleted)
- tests/test_board_backend.py, tests/test_board_backend_edge.py, tests/test_board_contract.py, tests/test_github_board.py, tests/test_github_board_closed.py, tests/test_github_board_edge.py, tests/test_github_create_shapes.py, tests/test_github_paged_board.py, tests/test_github_paged_board_edge.py, tests/test_github_paged_board_page_size.py, tests/test_board_factory_github_paged.py, tests/test_git28_board_factory_parse_github_cycle495.py (deleted)
- tests/test_board_factory_edge.py (edited), tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
