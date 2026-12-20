# INTENT: Plan line I kit modules (agent_adapter, agent_preflight, agent_prompt, agent_registry, agent_run, aider_adapter, board_backend, board_backup, board_config_check, board_doctor, board_factory, board_transfer, branch_prune, brief, claude_adapter, clean, codex_adapter, config, dm_rules, effort_scale, events) to either wire them into burst/supervisor.py / study/worker.py or retire them, closing measured gaps in runner goodput and agent execution.

## OPEN ROWS
none

## DONE WHEN
1. agent_adapter.py: no row (already live and tested in agent_run.py and agent_registry.py).
2. agent_preflight.py: RETIRE (retired module, superseded by burst/supervisor.py preflight logic; removed superleader/agent_preflight.py).
3. agent_prompt.py: no row (already called by agent_run.py).
4. agent_registry.py: no row (already called by agent_run.py).
5. agent_run.py: no row (already called by burst/supervisor.py run_row).
6. aider_adapter.py: no row (referenced by agent_registry.py and tests).
7. board_backend.py: no row (base class for board backends, imported by sqlite_board and board).
8. board_backup.py: no row (called by cli.py and tests).
9. board_config_check.py: no row (called by cli.py and tests).
10. board_doctor.py: no row (called by cli.py and tests).
11. board_factory.py: no row (called by board and tests).
12. board_transfer.py: no row (called by cli.py and tests).
13. branch_prune.py: RETIRE (local branch prune handled by worktree_prune and landing flow; retired module listed in retired_modules.txt).
14. brief.py: no row (called by supervisor and tests).
15. claude_adapter.py: no row (called by agent_registry.py).
16. clean.py: no row (called by worktree and tests).
17. codex_adapter.py: no row (called by agent_registry.py).
18. config.py: no row (called by board and tests).
19. dm_rules.py: no row (called by review/gate modules and tests).
20. effort_scale.py: RETIRE (effort scaling not used by live runner; burst runner uses fixed 1-turn timeout and schedule).
21. events.py: no row (append-only event log used by loop.py and meter.py).

## FILES
- docs/next_rows/I-line-plan.md
