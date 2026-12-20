# INTENT
This row retires a cluster of SuperLeader modules that are either unused or already covered by the live harness. The module cluster `scope_lease.py`, `setup_check.py`, `shards.py`, `shell_adapter.py`, `sqlite_board.py`, `stall.py`, `state_admission.py`, `status.py`, `takeover.py`, `verify_gate.py`, and `wake.py` are part of the kit, but `wake.py`, `status.py`, `stall.py`, `verify_gate.py`, `sqlite_board.py`, and `state_admission.py` are already live/referenced. As per the brief, modules that are already live (have callers in burst/, study/, or .github/) or are necessary for the live harness are kept.

My census of modules in the G line:
- scope_lease.py: no callers, unused.
- setup_check.py: no callers, unused.
- shards.py: Used by .github workflows for study shards. KEEP.
- shell_adapter.py: no callers, unused.
- sqlite_board.py: Used by `board_factory.py`, which is part of the core board infrastructure. KEEP.
- stall.py: Used by `loop.py` and `wake.py`. KEEP.
- state_admission.py: Used by `routing.py`. KEEP.
- status.py: Used by `cli.py` and `fleet_data.py`. KEEP.
- takeover.py: Handled via handoff mechanism, but as a module `superleader/takeover.py` itself has no direct callers in grep. RETIRE.
- verify_gate.py: Used by `landing_queue.py` and `landing_runner.py`. KEEP.
- wake.py: Core module, used by `loop.py`, `cli.py`. KEEP.

Clusters for retirement (unused): `scope_lease.py`, `setup_check.py`, `shell_adapter.py`, `takeover.py`.

# OPEN ROWS
none

# DONE WHEN
1. Deleted `superleader/scope_lease.py`, `superleader/setup_check.py`, `superleader/shell_adapter.py`, `superleader/takeover.py` and their tests (if any).
2. Cleaned imports of these modules from `superleader/`.
3. Added these modules to `tests/retired_modules.txt`.
4. Suite passes: `python3 -m pytest -q`.

# FILES
- superleader/scope_lease.py
- superleader/setup_check.py
- superleader/shell_adapter.py
- superleader/takeover.py
- tests/retired_modules.txt

