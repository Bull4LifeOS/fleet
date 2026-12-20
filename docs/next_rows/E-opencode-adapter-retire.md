# E-opencode-adapter-retire.md: retire the headless opencode adapter the harness builds around

## INTENT
Retire superleader/opencode_adapter.py (turns a row and a prompt into an `opencode run <prompt>` argv list and runs
it headless through the shared runner) because the live harness already does that job its own way: burst/supervisor.py
builds the opencode command itself for every runner turn (the `opencode run -m` command builds at
burst/supervisor.py:834 and :1255, with the seat's own config, doors and chain handling around them),
study/worker.py never spawns opencode, and no file in burst/, study/ or .github/ imports the adapter. Its only kit
importer is superleader/agent_registry.py (the import at :19 and the registry entries at :30 and :43); its test
importers are tests/test_agent_registry.py (import at :21, usage at :27 and :71) and tests/test_docs_run_row.py
(:21, which this row edits), beside its own three test files; none of the measured gaps (47 % of seat-hours left a
commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing
adapter. This re-files the round-70
E-opencode-adapter-retire row (fed to the board 12-19 by feed 32535e18), whose runner row was voided for claiming
"nothing imported it before" while superleader/agent_registry.py imported it and docs/howto/agents.md pinned it: this
row names every importer, builds after the registry row lands, and carries the two doc pins with the module.

## OPEN ROWS
- I-agent-registry-retire (round 70, fed 12-18 by feed c4fc39f1, open: superleader/agent_registry.py is on main) owns
  superleader/agent_registry.py, tests/test_agent_registry.py, tests/test_agent_registry_shell.py,
  tests/test_docs_agent_registry.py and tests/test_git6_agent_registry_bytes_name_1215.py. This row deletes no file
  that row names and edits none of them; it builds only after that row lands, so no surviving file imports an
  already-deleted adapter (the built-after rule the open I-agent-adapter-retire row uses for its five importers).
  Note for that row's composition: superleader/agent_run.py:13 imports agent_registry and uses it at :138 and :148,
  so its "import of agent_registry removed" edit must land together with I-agent-run-retire (which deletes
  agent_run.py wholesale) or rework those uses; neither file is in this row's FILES.
- I-agent-run-retire (round 70, fed c4fc39f1, open) owns superleader/agent_run.py and tests/test_agent_run.py only;
  it names neither docs/howto/run-row.md nor tests/test_docs_run_row.py, which this row edits, so the FILES stay
  disjoint. When that row later deletes agent_run.py it must rework or delete docs/howto/run-row.md and its doc test
  itself: this row's edit keeps both working while agent_run.py survives.
- None: no other open row names superleader/opencode_adapter.py, docs/howto/agents.md, tests/test_docs_agents.py,
  docs/howto/run-row.md or tests/test_docs_run_row.py (the only briefs that ever named the agents.md pin are the
  dead B-r2 rows of 12-11, consumed at feed e0fbc284).

## DONE WHEN
- superleader/opencode_adapter.py is deleted; `grep -rln --include=*.py --include=*.md "opencode_adapter" superleader/ burst/ study/ .github/ docs/howto/` prints nothing (the registry row deleted the only kit importer and this row's agents.md edit removed the page mentions), and `grep -rn --include=*.py "import opencode_adapter" tests/` prints nothing (the registry row deleted tests/test_agent_registry.py and this row's test_docs_run_row.py edit removed the last test import).
- tests/test_opencode_adapter.py, tests/test_opencode_adapter_edge.py and tests/audit/test_opencode_adapter_audit.py are deleted with it.
- docs/howto/agents.md drops the opencode bullet from "Pick an adapter" (line 13), and its "Build, check, then run" snippet (lines 32-37) and "Worked example" (lines 50-76) use `superleader.claude_adapter` with `shutil.which("claude")` and `claude_adapter.build_command(row, executable=...)` instead of opencode_adapter; the page keeps build_command, shutil.which, timeout, the three statuses done/blocked/failed, the fake-executable example shape (tempfile, write_text, chmod, timeout=30, `RESULT: done`), stays inside its 300-900-word budget (611 words today), and `grep -n opencode_adapter docs/howto/agents.md` prints nothing.
- tests/test_docs_agents.py drops "superleader/opencode_adapter.py" from REQUIRED_MODULES (lines 9-14), keeping claude, codex and aider; `python3 -m pytest -q tests/test_docs_agents.py` passes.
- tests/test_docs_run_row.py imports claude_adapter instead of opencode_adapter (line 21) and `_use_the_shared_runner` patches `claude_adapter._aa` (lines 177-179), the same shared-runner attribute the opencode adapter carried; docs/howto/run-row.md's worked example passes the agent name "claude" instead of "opencode" (line 86) and stays inside its 250-700-word budget (581 words today); `python3 -m pytest -q tests/test_docs_run_row.py` passes.
- tests/retired_modules.txt gains the one line `superleader/opencode_adapter.py`; `python3 -m pytest -q tests/test_validate_next_rows.py` passes with the file never edited (the module is not an embedded-manifest entry).
- The retire branch's commit message carries the line `TEST-CHANGE-OK: retires opencode_adapter` (two doc tests are edited, not deleted).
- `python3 -m pytest -q` passes whole.

## FILES
- superleader/opencode_adapter.py (deleted)
- tests/test_opencode_adapter.py, tests/test_opencode_adapter_edge.py, tests/audit/test_opencode_adapter_audit.py (deleted)
- docs/howto/agents.md (edited: opencode bullet dropped, snippet and worked example moved to claude_adapter)
- tests/test_docs_agents.py (edited: REQUIRED_MODULES drops opencode_adapter)
- docs/howto/run-row.md (edited: example agent name opencode -> claude)
- tests/test_docs_run_row.py (edited: import and _aa patch moved to claude_adapter)
- tests/retired_modules.txt (one line added)

## CHECK
python -m pytest -q tests/
