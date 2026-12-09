INTENT: add landing settings to config so a lead can point landing modules at its queue file and main branch without hardcoding paths in every wake
OPEN ROWS: config.py loads backend settings; landing_queue.py and landing_process.py currently take a queue path argument; no landing queue path exists in Settings; no landing_config module exists
DONE WHEN:
- tests/test_landing_config.py passes
- config.load returns landing queue path from file or environment
FILES: superleader/config.py, superleader/landing_config.py (new), tests/test_landing_config.py (new)
CHECK: `python3 -m pytest tests/test_landing_config.py -q`