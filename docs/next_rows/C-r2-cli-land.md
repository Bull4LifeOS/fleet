# CLI: land command for the landing queue

INTENT: Add a `superleader land` command so a lead can land queued work headlessly at a wake: it runs one landing_process pass over a named queue file against a named repository, takes optional row notes from a JSON file for the landing gate, and prints one line per row with its outcome and reason. A dry-run mode lists the pending rows without touching git or the queue. Exit code 0 means every processed row landed or nothing was pending, 1 means some row was sent back, held or in conflict, and 2 means a usage error such as a missing queue file. Standard library only; tests build temp git repos and never use the network.

OPEN ROWS: Needs landing_process (C-r2-landing-process); tests skip cleanly with pytest.importorskip if it is missing. This is the only brief in this round that changes superleader/cli.py.

DONE WHEN:
- tests/test_cli_land.py covers dry-run listing pending rows while the queue file and git head stay unchanged, a passing row with seen notes landing with exit 0, a failing test printing send_back with the test named and exit 1, and a missing queue file exiting 2, using temp git repos in tmp_path
- `python3 -m pytest -q tests/test_cli_land.py tests/test_cli.py` passes

FILES: superleader/cli.py, tests/test_cli_land.py (new)

CHECK: python3 -m pytest -q tests/test_cli_land.py tests/test_cli.py
