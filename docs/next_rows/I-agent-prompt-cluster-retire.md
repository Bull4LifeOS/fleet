# I-agent-prompt-cluster-retire.md: retire the dead agent-prompt and adapter stack

## INTENT
Retire superleader/agent_prompt.py (builds the seat prompt from a row id, title and brief), superleader/aider_adapter.py, superleader/claude_adapter.py and superleader/codex_adapter.py (three command-line adapters). Nothing in the live harness calls any of them: burst/supervisor.py:463 builds its own prompt (prompt_for) and names its own agent "git%d" (supervisor.py:1500), building commands at :1255-1261, and study/worker.py never touches the kit's agent stack; the kit's only callers are superleader/agent_run.py and superleader/agent_registry.py, which are themselves dead (no burst/, study/ or .github/ importer). The measured gaps (47% of seat time left a commit, 41% went to no-change doors, a good turn's first write after a median 1560 s) are not a missing agent runner. The cluster's two remaining members, agent_run.py and agent_registry.py, are edited by the open B-journal-retire (round 83) and G-shell-adapter-retire (round 83) rows respectively, so this row deletes what it owns and leaves those two files to those rows; a later I-line round deletes them once those rows land (their imports of this row's four modules die with the files, and nothing imports agent_registry once this row's tests are gone). The docs/howto pages that pin only these modules (run-row.md, agent-registry.md, agents.md) and the example test are deleted with them.

## OPEN ROWS
- I-agent-adapter-retire (round 80, feed 16431613, open): owns agent_adapter.py and its tests; disjoint from this row.
- G-shell-adapter-retire (round 83, feed 26caff80, open): owns superleader/agent_registry.py (edited), tests/test_agent_registry_shell.py, tests/test_example_shell_agent.py, docs/howto/shell-agent.md and tests/test_docs_shell_agent.py. This row names none of those files; it deletes the registry's other adapter tests and removes the agent-registry and run-row doc pages. Builds after this row lands, since this row deletes three adapters the registry imports.
- B-journal-retire (round 83, feed 26caff80, open): owns superleader/agent_run.py (edited) and tests/test_sl_kit_k1_fenced_journal.py. This row names none of those files; agent_prompt.py is imported by agent_run.py, so this row builds only after B-journal-retire lands, otherwise agent_run.py imports a deleted module.
- E-opencode-adapter-retire (round 70, feed 71869873, open): owns superleader/opencode_adapter.py and its three tests, including tests/audit/test_opencode_adapter_audit.py, which imports claude_adapter and codex_adapter. This row builds only after that row lands, otherwise that audit test imports two deleted modules.
- I-board-backend-cluster-retire (round 104, fed dc5caee9): no shared files.
- The fed adapter, fleet, landing, worktree, ledger and notice rows name no file this row lists.

## DONE WHEN
- superleader/agent_prompt.py, superleader/aider_adapter.py, superleader/claude_adapter.py and superleader/codex_adapter.py are deleted; `git grep -nE "from superleader import (agent_prompt|aider_adapter|claude_adapter|codex_adapter)\\b|from \\. import (agent_prompt|aider_adapter|claude_adapter|codex_adapter)\\b" -- superleader` prints nothing.
- Deleted module tests: tests/test_agent_prompt.py, tests/test_agent_prompt_edge.py, tests/test_agent_prompt_safe_text.py, tests/test_aider_adapter.py, tests/test_aider_adapter_edge.py, tests/test_claude_adapter.py, tests/test_claude_adapter_edge.py, tests/test_codex_adapter.py, tests/test_codex_adapter_edge.py, tests/test_agent_run.py, tests/test_agent_registry.py, tests/test_git6_agent_registry_bytes_name_1215.py, tests/test_example_run_row.py.
- Deleted doc pages and their tests: docs/howto/run-row.md, tests/test_docs_run_row.py, docs/howto/agent-registry.md, tests/test_docs_agent_registry.py, docs/howto/agents.md, tests/test_docs_agents.py.
- superleader/agent_registry.py and superleader/agent_run.py stay on disk (owned by the open G-shell-adapter-retire and B-journal-retire rows) and are removed in a later I-line round; nothing imports them after this row (their unit tests are deleted here) so the suite stays green once the three composing rows above have landed.
- tests/retired_modules.txt gains four lines (superleader/agent_prompt.py, superleader/aider_adapter.py, superleader/claude_adapter.py, superleader/codex_adapter.py), union-merged.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/agent_prompt.py (deleted)
- superleader/aider_adapter.py (deleted)
- superleader/claude_adapter.py (deleted)
- superleader/codex_adapter.py (deleted)
- tests/test_agent_prompt.py (deleted)
- tests/test_agent_prompt_edge.py (deleted)
- tests/test_agent_prompt_safe_text.py (deleted)
- tests/test_aider_adapter.py (deleted)
- tests/test_aider_adapter_edge.py (deleted)
- tests/test_claude_adapter.py (deleted)
- tests/test_claude_adapter_edge.py (deleted)
- tests/test_codex_adapter.py (deleted)
- tests/test_codex_adapter_edge.py (deleted)
- tests/test_agent_run.py (deleted)
- tests/test_agent_registry.py (deleted)
- tests/test_git6_agent_registry_bytes_name_1215.py (deleted)
- tests/test_example_run_row.py (deleted)
- tests/test_docs_run_row.py (deleted)
- tests/test_docs_agent_registry.py (deleted)
- tests/test_docs_agents.py (deleted)
- docs/howto/run-row.md (deleted)
- docs/howto/agent-registry.md (deleted)
- docs/howto/agents.md (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
