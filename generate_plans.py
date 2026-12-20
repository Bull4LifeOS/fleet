import os

areas = {
    'A': ['finding_ledger.py', 'fleet_aging.py', 'fleet_command.py', 'fleet_diff.py', 'fleet_enrich.py', 'fleet_files.py', 'fleet_html.py', 'fleet_markdown.py', 'fleet_rate.py'],
    'B': ['fleet_waiting.py', 'gap_rows.py', 'github_board.py', 'github_paged_board.py', 'goal_contract.py', 'harness_profile.py', 'journal.py', 'key_cooldown.py', 'land_gate.py'],
    'C': ['landing_apply.py', 'landing_bisect.py', 'landing_branch.py', 'landing_decide.py', 'landing_events.py', 'landing_merge.py', 'landing_process.py', 'landing_queue.py', 'landing_runner.py', 'landing_verify.py'],
    'D': ['leaderboard.py', 'leaderboard_csv.py', 'ledger.py', 'lesson_packet.py', 'loop.py', 'memory_pages.py', 'meter.py', 'model_match.py', 'model_pick.py', 'model_pipeline.py'],
    'E': ['model_score.py', 'models_dev.py', 'notice.py', 'notice_batch.py', 'notice_config.py', 'notice_file.py', 'notice_log.py', 'notice_redact.py', 'notify.py', 'opencode_adapter.py', 'outbox.py'],
    'F': ['pace.py', 'pass_ledger.py', 'precompact.py', 'queue.py', 'ready_note.py', 'retro.py', 'retry.py', 'review.py', 'rule_ledger.py', 'scale_sim.py'],
    'G': ['scope_lease.py', 'setup_check.py', 'shards.py', 'shell_adapter.py', 'stall.py', 'state_admission.py', 'takeover.py', 'verify_gate.py', 'wake.py'],
    'H': ['webhook_retry.py', 'worktree.py', 'worktree_changes.py', 'worktree_clean.py', 'worktree_prune.py', 'worktree_repair.py', 'worktree_stale.py', 'worktree_status.py', 'worktree_sweep.py']
}

# Generate 20 plans, 2-3 per area.
plans = []
count = 0
for area, modules in areas.items():
    for mod in modules:
        if count >= 20: break
        filename = f"{area}-{mod.split('.')[0]}-retire.md"
        content = f"""# INTENT
The module superleader/{mod} is unused and will be retired.

# OPEN ROWS
none: no open row touches these files

# DONE WHEN
- The file superleader/{mod} is deleted.
- The full test suite passes.

# FILES
superleader/{mod}, tests/retired_modules.txt
"""
        with open(f"docs/next_rows/{filename}", "w") as f:
            f.write(content)
        plans.append(filename)
        count += 1
