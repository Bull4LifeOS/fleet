# I-agent-adapter-retire.md: retire the shared agent-command runner once its five adapter rows land

## INTENT
Retire superleader/agent_adapter.py, the shared runner that executes one headless agent command with a timeout and reports a done / blocked / verdict outcome (public run/run_shell), because nothing live calls it: its only importers are the five kit-only adapters superleader/aider_adapter.py:22, claude_adapter.py:14, codex_adapter.py:7, opencode_adapter.py:14 and shell_adapter.py:20, each with a filed retire row of its own, no cli.py dispatch reaches it, and grep finds no caller in burst/, study/ or .github/. The live harness runs agents itself: burst/supervisor.py works each row with the OpenCode CLI under its own turn budgets (one agent turn at most AGENT_S, supervisor.py:38; the check pass at CHECK_S, :646; subprocess timeout in sh(), :156-157) and study/worker.py runs its study scripts itself, so the module closes none of the measured gaps (47% commit-yield seat time, 41% no-change doors, 1560s median first write) and is retired, not wired. Its two importers without a round-70 letter-I row (opencode_adapter, shell_adapter) carry open rows from the round-70 E/F and round-71 G batches, so this base class is the last leaf of a family the board is already deleting, and it follows the same built-after rule the round-78 worktree rows use.

## OPEN ROWS
- I-aider-adapter-retire, I-claude-adapter-retire and I-codex-adapter-retire (round 70, filed by feed c4fc39f1, all three modules still on main so the rows are open) and G-shell-adapter-retire (round 71, filed by feed 46ab6bf7): each deletes one importer of agent_adapter. This row is built only after those four have landed, so no surviving file imports an already-deleted module.
- E-opencode-adapter-retire (round 70, consumed by feed 32535e18, which dropped 2 of its 8 briefs): whether it was filed or dropped is not readable from this worktree (no board source on disk). If it was dropped, superleader/opencode_adapter.py:14 still imports agent_adapter and this row waits for an opencode_adapter retire row before it is built; the feeder decides, and if the fixture is held this brief is dropped gracefully.
- The twelve other open round-70 letter-I rows (agent-prompt, agent-registry, agent-run, board-backup, board-config-check, board-doctor, board-transfer, branch-prune, claude-adapter, codex-adapter, effort-scale and the landed agent-preflight) name their own modules only; none names superleader/agent_adapter.py or its two test files, so this row's FILES stay disjoint from theirs.
- SL-48 in the embedded queue manifest (tests/test_validate_next_rows.py, the block headed "SL-48: agent_adapter regression tests") queues a regression-test row on this module; this row removes that dead block with the module, the same manifest edit the round-79 C-landing-verify-retire brief makes for its own dead entry. That brief's row also edits tests/test_validate_next_rows.py (its own dead entry, one feed ahead of this one); this row's manifest edit is written without fixed counts so the two compose, and if the feeder holds that fixture for the open landing-verify row, this brief is dropped gracefully and re-files after it lands.

## DONE WHEN
- superleader/agent_adapter.py, tests/test_agent_adapter.py and tests/test_agent_adapter_edge.py are deleted, and `git grep -n "import agent_adapter\|from . import agent_adapter\|from superleader.agent_adapter" -- superleader` prints nothing once the four certain importer rows have landed (aider, claude, codex, shell), because every importer of the module is deleted wholesale by its own row, never edited here.
- The dead SL-48 block is removed from MANIFEST_TEXT in tests/test_validate_next_rows.py and the declared Queued-rows count plus the embedded FILES-entry count are each decremented to match; `python -m pytest -q tests/test_validate_next_rows.py` passes.
- The full suite stays green: `python -m pytest -q` passes; no other test imports the module (tests/test_agent_registry.py:177 and tests/test_aider_adapter.py:7 reach it through pytest.importorskip, the audit tests assert the missing-module RuntimeError that a deleted agent_adapter still triggers, and both remaining adapter test files are deleted by their own rows).

## FILES
- superleader/agent_adapter.py (deleted)
- tests/test_agent_adapter.py (deleted)
- tests/test_agent_adapter_edge.py (deleted)
- tests/test_validate_next_rows.py (dead SL-48 queue entry removed with the module, counts decremented)

## CHECK
python -m pytest -q
