# CLI: run one agent on a board row

INTENT: Add an `agent run` command to superleader/cli.py, `python3 -m superleader agent run ROW_ID [--adapter NAME] [--timeout SECONDS] [--cwd PATH] [--config PATH] [--executable PATH] [--dry-run]`, that loads settings with config.load, reads the row through config.board_from, unwraps a wrapped task mapping when present, builds the prompt with agent_prompt.build_prompt, selects the adapter through agent_registry by name (default opencode) and prints exactly one stdout line with the row id, the status and the runner duration in seconds, while a dry run prints only the built command and starts nothing, so a lead runs one agent on one row from the command line without writing Python.

OPEN ROWS: Needs the B-r2 agent registry, agent prompt and agent runner briefs; it imports those modules lazily inside the new command so the rest of the CLI and the existing --help list keep working before they land, and its tests skip cleanly with pytest.importorskip for agent_registry, agent_prompt and agent_adapter. Exit codes are 0 for done and for a dry run, 1 for blocked or failed, and 2 for usage, config, board, unknown adapter or missing row failures, each with one token-free stderr line and no traceback. This is the only B-r2 brief that lists superleader/cli.py, as its title allows.

DONE WHEN:
- `python3 -m pytest -q tests/test_cli_agent.py tests/test_cli.py tests/test_end_to_end.py` passes covering a seeded local sqlite row run through a fake executable under tmp_path printing RESULT: done with exit 0 and one stdout line containing the row id and done, a RESULT: blocked run with exit 1, a dry run whose fake executable marker file is never created and whose stdout contains the executable path, a missing row id exiting 2, an unknown adapter exiting 2 naming the bad name and the known names, and a non-positive timeout exiting 2
- tests/test_cli_agent.py seeds its board only on a temp sqlite file with an absolute db_path in a written config, uses cli.main in process, and touches no real agent and no network
- `python3 -m superleader agent` exits 2 with a usage line on stderr
- `python3 -m pytest -q` stays green with standard library only

FILES:
- superleader/cli.py (changed)
- tests/test_cli_agent.py (new)

CHECK: `python3 -m pytest -q tests/test_cli_agent.py tests/test_cli.py tests/test_end_to_end.py`
