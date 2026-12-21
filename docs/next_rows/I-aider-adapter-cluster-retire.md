# I-aider-adapter-cluster-retire.md: retire the three headless CLI adapters after the registry goes

## INTENT
Retire superleader/aider_adapter.py, superleader/claude_adapter.py and superleader/codex_adapter.py (three headless command builders and runners for the Aider, Claude Code and Codex CLIs) as one dead cluster. Nothing in the live harness calls them: burst/supervisor.py builds its own prompt (prompt_for, :481-490) and its own OpenCode command line (check_cmd, :877-883) and runs it with run_agent (:343-414), and study/worker.py runs its study script directly (:300). Their only superleader importer is agent_registry.py, itself dead (no burst/, study/ or .github/ caller): open row t_2612201214274f846d retires that registry-and-run pair, and this row builds after it and retires the adapters it imported plus the tests and doc page it leaves behind. The measured gaps (47% of seat time left a commit, 41% went to no-change doors, a good turn's first write after a median 1560 s) are not a missing CLI adapter.

## OPEN ROWS
none: no open row touches these files. t_2612201214274f846d owns the registry-and-run pair and examples/howto_run_row.py, and this row builds only after it lands; t_261220203355e7e9ac owns docs/howto/run-row.md; t_261220200629728875 owns the shared runner. This row lists none of their files in FILES: it deletes only the tests those modules leave behind.

## DONE WHEN
- This row builds only after t_2612201214274f846d has landed: `test ! -e superleader/agent_registry.py && test ! -e superleader/agent_run.py`, so tests/test_packaging.py::test_all_modules_import imports no module that pulls in this cluster.
- superleader/aider_adapter.py, superleader/claude_adapter.py and superleader/codex_adapter.py are deleted, and `git grep -nE "^\s*(from|import)\b.*(aider_adapter|claude_adapter|codex_adapter)" -- .` prints nothing.
- tests/test_aider_adapter.py, tests/test_aider_adapter_edge.py, tests/test_claude_adapter.py, tests/test_claude_adapter_edge.py, tests/test_codex_adapter.py and tests/test_codex_adapter_edge.py are deleted.
- docs/howto/agents.md and its pin tests/test_docs_agents.py are deleted.
- The tests left behind by the registry retire are deleted: tests/test_agent_registry.py, tests/test_agent_run.py, tests/test_example_run_row.py, tests/test_docs_run_row.py and tests/test_git6_agent_registry_bytes_name_1215.py.
- tests/retired_modules.txt gains one line each for superleader/aider_adapter.py, superleader/claude_adapter.py and superleader/codex_adapter.py (union-merged).
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/aider_adapter.py (deleted)
- superleader/claude_adapter.py (deleted)
- superleader/codex_adapter.py (deleted)
- docs/howto/agents.md (deleted)
- tests/test_aider_adapter.py (deleted)
- tests/test_aider_adapter_edge.py (deleted)
- tests/test_claude_adapter.py (deleted)
- tests/test_claude_adapter_edge.py (deleted)
- tests/test_codex_adapter.py (deleted)
- tests/test_codex_adapter_edge.py (deleted)
- tests/test_agent_registry.py (deleted)
- tests/test_agent_run.py (deleted)
- tests/test_example_run_row.py (deleted)
- tests/test_docs_run_row.py (deleted)
- tests/test_docs_agents.py (deleted)
- tests/test_git6_agent_registry_bytes_name_1215.py (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
