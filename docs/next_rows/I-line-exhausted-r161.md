# SL-PLAN round 161 (areas I): line I disposition

INTENT
Line I of the kit modules (agent_adapter, agent_preflight, agent_registry, agent_run,
aider_adapter, board_config_check, board_doctor, board_factory, board_transfer, brief,
claude_adapter, codex_adapter, config): ten are already removed from main (retired in
earlier rounds), and board_factory, brief and config remain on main but each is called
only by kept engine tooling or docs/examples (board_factory via config.py plus
docs/howto/boards.md and examples/howto_own_board.py; brief via files_disjoint.py;
config via cli.py and board_factory.py), none by burst/supervisor.py, study/worker.py
or .github/workflows, so none is already live and none is a dead cluster. No WIRE or
RETIRE row is filed for line I.

OPEN ROWS
none: no open row touches these files

DONE WHEN
- every line-I module is listed in the commit message with WIRE <file>, RETIRE <file>, or no row: <reason>
- docs/next_rows carries no wire or retire file for line I because no module qualifies
- python -m pytest -q passes with no change to superleader/ or tests/

FILES
none: no WIRE or RETIRE row file is created for line I

CHECK
python -m pytest -q tests/
