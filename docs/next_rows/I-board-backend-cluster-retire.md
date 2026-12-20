# I-board-backend-cluster-retire.md: retire the dead board-backend cluster - base, GitHub issues backend and its pager

## INTENT
Retire the three board-backend modules nothing runs as one dead cluster (r7): superleader/board_backend.py (the shared five-call base, 97 lines), superleader/github_board.py (the GitHub Issues backend) and superleader/github_paged_board.py (its page-walking subclass). No live file calls any of them: the census grep over burst/, study/ and .github/ names none; the harness reads its board through its own Hub (burst/supervisor.py:77, five calls at :91-115) and study/worker.py never touches a board. Their only kit importers are each other (github_board.py:13-19) and two guarded spots that already treat a missing base or backend as removable: sqlite_board.py:16-19 (BoardBackend = object fallback) and board_factory.py:269-395 _build_github, whose _try_import already falls back to the hosted board (:270-274). The kit CLI keeps working: config.board_from (config.py:415-417) still builds the hosted and SQLite backends. None of the measured seat-time gaps (47 % of seat-hours left a commit, 41 % of doors ended with no change, first write after a median 1560 s) is a missing GitHub issues backend, so the cluster is retired, not wired. The round-83 B- and round-84 I-board-backend-cluster-retire briefs died at the feed (2253eecd; 131db4e6 measured 6056 chars, over brief_lint's 6000), so the cluster is unowned; this row re-files it under the limit.

## OPEN ROWS
- I-board-transfer-retire (round 70, filed at feed c4fc39f1, open: board_transfer.py is on main) owns tests/test_board_transfer.py, which imports github_board at :12 and builds a GithubBoard at :129; this row names none of that row's files and builds after it lands.
- tests/test_docs_board_transfer.py:81 asserts docs/howto/board-transfer.md names board_backend.py and :61-67 requires every named module to exist, so this row rewords that page's :19-22 sentence and drops the one assertion. I-board-transfer-retire lists that test file too and deletes it wholesale; the edits compose either way.
- I-agent-adapter-retire (round 80, filed at feed 16431613, open) edits tests/test_validate_next_rows.py (its dead SL-48 block and two counts). This row adds two names to the retired set at :1352 and changes no count, so the edits are line-disjoint; if the feeder holds that fixture, this brief drops.
- G-sqlite-board-retire (round 83, filed or dropped at feed 26caff80 - unreadable from this worktree: no board source on disk, gh unauthenticated) would own sqlite_board.py, board_factory.py, docs/howto/boards.md and tests/test_docs_howto_boards.py; if it is open the feeder drops this brief on those FILES and the next planner re-files.
- None: no other open row names these files.

## DONE WHEN
- The three modules are deleted and `git grep -nE "(import|from).*(board_backend|github_board|github_paged_board)" -- superleader burst study .github` prints no import; the only surviving mentions are the settings-key strings at board_config_check.py:73, board_factory.py:84 and config.py:245.
- board_factory.py drops _GITHUB_ALIASES (:96), _parse_github (:112-154), _build_github (:269-395) and its dispatch branch (:407-408), so backend='github' takes the hosted path: `python3 -c "import superleader.board_factory as f, superleader.config as c; print(type(f.build(c.Settings(backend='github'))).__name__)"` prints Board.
- sqlite_board.py drops its guarded import (:16-19) and still takes BoardError from superleader.board (:26): `python3 -m pytest -q tests/test_sqlite_board.py tests/test_sqlite_board_edge.py` passes.
- The twelve test files marked deleted are gone, and tests/test_board_factory_edge.py keeps its hosted, sqlite, alias and wrong-type tests and drops only the github_board import (:23) and its github sections (:174-218, :392-511): `python3 -m pytest -q tests/test_board_factory_edge.py` passes.
- tests/test_config_backend.py:39-51 turns its importorskip github case into the new behaviour, backend='github' now building the hosted board (`assert isinstance(b, board.Board)`).
- tests/test_docs_howto_boards.py:9-15 drops the two retired paths from REQUIRED_MODULES; docs/howto/boards.md loses :10, the word github at :31, Option 2 (:64-91) and the close's issue-tracker sentence (:111-112), staying inside the 300-900 words its test pins (464 once Option 2 goes); docs/howto/board-transfer.md:19-22 keeps rows, create and note without naming the base and tests/test_docs_board_transfer.py drops only its board_backend assertion: both doc tests pass.
- tests/test_validate_next_rows.py:1352 adds the two retired modules to the retired set, the manifest snapshot still listing both (:139, :247), so the 97-entry count at :1355 is unchanged.
- `python3 -m pytest -q tests/` passes whole, with only the deletions and edits named above.

## FILES
- superleader/board_backend.py (deleted)
- superleader/github_board.py (deleted)
- superleader/github_paged_board.py (deleted)
- superleader/board_factory.py (edited)
- superleader/sqlite_board.py (edited)
- tests/test_board_backend.py (deleted)
- tests/test_board_backend_edge.py (deleted)
- tests/test_board_contract.py (deleted)
- tests/test_github_board.py (deleted)
- tests/test_github_board_closed.py (deleted)
- tests/test_github_board_edge.py (deleted)
- tests/test_github_create_shapes.py (deleted)
- tests/test_github_paged_board.py (deleted)
- tests/test_github_paged_board_edge.py (deleted)
- tests/test_github_paged_board_page_size.py (deleted)
- tests/test_board_factory_github_paged.py (deleted)
- tests/test_git28_board_factory_parse_github_cycle495.py (deleted)
- tests/test_board_factory_edge.py (edited)
- tests/test_config_backend.py (edited)
- tests/test_docs_howto_boards.py (edited)
- tests/test_docs_board_transfer.py (edited)
- tests/test_validate_next_rows.py (edited)
- docs/howto/boards.md (edited)
- docs/howto/board-transfer.md (edited)

## CHECK
python -m pytest -q tests/