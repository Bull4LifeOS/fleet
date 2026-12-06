# CLI: board init command

INTENT: Add a `superleader board init` command that creates the .superleader/ folder and a starter config pointing at the chosen backend, so a new user can set up an owned board in one step and then run the rest of the kit against it.

OPEN ROWS: Needs A-config-backend-switch.md for backend settings; if that row has not landed, init writes a hosted config only.

DONE WHEN:
- tests/test_cli_board_init.py runs `python3 -m superleader board init --backend sqlite` in a temp cwd and checks .superleader/config.json is created.
- `python3 -m pytest -q tests/test_cli_board_init.py` passes.

FILES:
- superleader/cli.py (changed)
- tests/test_cli_board_init.py (new)

CHECK: `python3 -m pytest -q tests/test_cli_board_init.py`
