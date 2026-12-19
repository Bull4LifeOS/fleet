# B-github-board-cluster-retire.md: retire the GitHub issues board backend nothing runs

## INTENT
superleader/github_board.py stores each board row as a GitHub issue and superleader/github_paged_board.py subclasses it to walk every page of issues. Nothing needs either live: the live harness uses its own Hub in burst/supervisor.py (Hub.rows at supervisor.py:91) and study/worker.py never touches a board, and the kit's board CLI is not run by any workflow (superleader_burst.yml runs burst/supervisor.py, study_workers.yml runs study/worker.py). Their only importer is superleader/board_factory.py (dynamic _try_import at board_factory.py:270 and :279), which is itself unused by the live harness, so the whole cluster is dead. Retiring both removes the GitHub backend option and its paging fix; the hosted and SQLite backends remain.

## OPEN ROWS
none among filed rows for the files this row names. The fed B-harness-profile-retire brief (round 72) names model_pipeline.py, disjoint from this row's FILES.

## DONE WHEN
- superleader/github_board.py and superleader/github_paged_board.py are deleted.
- superleader/board_factory.py no longer imports or offers the github/github_paged backends (its _try_import blocks for both are removed) and the full suite stays green.
- docs/howto/boards.md no longer documents the GitHub issues backend (Option 2 and its example are removed; the SQLite and hosted options remain).
- tests/test_docs_howto_boards.py no longer requires github_board in its REQUIRED_MODULES.
- The module's own tests are deleted, and every other test that imported either module is edited to drop that import so `python -m pytest -q tests/` passes whole.

## FILES
- superleader/github_board.py (deleted)
- superleader/github_paged_board.py (deleted)
- superleader/board_factory.py (edited)
- docs/howto/boards.md (edited)
- tests/test_docs_howto_boards.py (edited)
- tests/test_github_board.py (deleted)
- tests/test_github_board_edge.py (deleted)
- tests/test_github_board_closed.py (deleted)
- tests/test_github_create_shapes.py (deleted)
- tests/test_github_paged_board.py (deleted)
- tests/test_github_paged_board_edge.py (deleted)
- tests/test_github_paged_board_page_size.py (deleted)
- tests/test_board_factory_github_paged.py (deleted)
- tests/test_board_contract.py (edited)
- tests/test_board_factory_edge.py (edited)
- tests/test_board_transfer.py (edited)
- tests/test_config_backend.py (edited)
- tests/test_git28_board_factory_parse_github_cycle495.py (deleted)

## CHECK
python -m pytest -q tests/