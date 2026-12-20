INTENT: The SuperLeader kit contains an unused agent adapter cluster (agent_adapter, agent_registry, agent_run, aider_adapter, claude_adapter, codex_adapter). These modules are not called by the live harness (burst/supervisor.py, study/worker.py) and do not support the current runner goodput. Retiring them reduces maintenance burden and clarifies the harness structure.

OPEN ROWS: None of the currently open rows touch the agent adapter cluster modules.

DONE WHEN: 
- The modules superleader/agent_adapter.py, superleader/agent_registry.py, superleader/agent_run.py, superleader/aider_adapter.py, superleader/claude_adapter.py, and superleader/codex_adapter.py are deleted.
- All associated test files and imports of these modules in superleader/cli.py are removed.
- The entire test suite in tests/ passes, and the retired modules are recorded in tests/retired_modules.txt.

FILES: superleader/agent_adapter.py, superleader/agent_registry.py, superleader/agent_run.py, superleader/aider_adapter.py, superleader/claude_adapter.py, superleader/codex_adapter.py, tests/retired_modules.txt, superleader/cli.py

CHECK: python3 -m pytest -q tests/
