INTENT: add landing settings to config so a lead can point the kit at a landing queue, worktree root and test command through the same config file as the board
OPEN: config.py supports backend, db and repo settings but no landing-related keys; landing modules take queue path and repo as arguments
DONE WHEN:
- tests/test_config_landing.py passes
- config.load accepts landing_queue, worktree_root and test_command settings
FILES: superleader/config.py, tests/test_config_landing.py (new)
CHECK: python3 -m pytest tests/test_config_landing.py -q
