# I-agent-registry-cluster-retire.md: retire the orphaned agent-run and adapter-registry pair

## INTENT
Retire superleader/agent_registry.py (names the three command-line adapters in one registry and passes build_command and run through to the selected adapter) and superleader/agent_run.py (claims a row, builds the shared prompt, runs the named adapter with an explicit timeout, and posts the result back on the row). The live harness already runs the seats itself: burst/supervisor.py builds its own prompt (prompt_for) and its own agent command line, so neither module closes a measured gap (47% of seat time left a commit, 41% went to doors that ended with no change, a good turn's first write came after a median 1560 s). Both are dead: agent_registry's only importer inside superleader/ is agent_run, and agent_run's only importer anywhere is examples/howto_run_row.py; each imports only modules that the open I-agent-prompt-cluster-retire row (round 106, fed e8248b04) deletes (agent_prompt, aider_adapter, claude_adapter, codex_adapter). That row's own plan leaves these two modules on disk and says a later I-line round deletes them once the rows that own them land; the two owning rows, B-journal-retire on agent_run and G-shell-adapter-retire on agent_registry (both round 83), have landed (superleader/journal.py and superleader/shell_adapter.py are gone and are listed in tests/retired_modules.txt), so this round is that later round.

## OPEN ROWS
- I-agent-prompt-cluster-retire (round 106, fed e8248b04, open): deletes agent_prompt, aider_adapter, claude_adapter and codex_adapter together with the tests and docs/howto pages that pin this pair (test_agent_run.py, test_agent_registry.py, test_git6_agent_registry_bytes_name_1215.py, test_example_run_row.py, docs/howto/run-row.md, docs/howto/agent-registry.md). This row names NONE of those files; it builds only after that row lands, because until then test_agent_run.py and test_agent_registry.py still import the two modules this row deletes.
- The fed adapter, fleet, landing, worktree, ledger and notice rows name no file this row lists.

## DONE WHEN
- superleader/agent_registry.py and superleader/agent_run.py are deleted; `git grep -nE "^\s*(from|import)\b.*(agent_registry|agent_run)" -- superleader` prints nothing (the only residual mention is a comment in superleader/agent_adapter.py, which is not an import).
- examples/howto_run_row.py, the only importer of both modules and of the already-retiring agent_prompt, is deleted.
- No test this row does not list imports agent_registry or agent_run: the tests that do are deleted by I-agent-prompt-cluster-retire, so `python3 -m pytest -q tests/` passes whole once that row has landed.
- tests/retired_modules.txt gains two lines (superleader/agent_registry.py, superleader/agent_run.py), union-merged.

## FILES
- superleader/agent_registry.py (deleted)
- superleader/agent_run.py (deleted)
- examples/howto_run_row.py (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
