# INTENT
The landing cluster modules (landing_apply.py, landing_bisect.py, landing_branch.py, landing_decide.py, landing_events.py, landing_merge.py, landing_process.py, landing_queue.py, landing_recover.py, landing_runner.py, landing_verify.py) are called only by each other or other unused kit modules, and nothing in burst/supervisor.py, study/worker.py or .github/ calls any of them. The live harness handles git operations, branch management, and merging directly within burst/supervisor.py, making these 11 kit modules dead and unused.

# OPEN ROWS
none

# DONE WHEN
1. Files superleader/landing_apply.py, superleader/landing_bisect.py, superleader/landing_branch.py, superleader/landing_decide.py, superleader/landing_events.py, superleader/landing_merge.py, superleader/landing_process.py, superleader/landing_queue.py, superleader/landing_recover.py, superleader/landing_runner.py, superleader/landing_verify.py, and their tests tests/test_landing_apply.py, tests/test_landing_bisect.py, tests/test_landing_branch.py, tests/test_landing_decide.py, tests/test_landing_events.py, tests/test_landing_merge.py, tests/test_landing_process.py, tests/test_landing_queue.py, tests/test_landing_recover.py, tests/test_landing_runner.py, tests/test_landing_verify.py are deleted.
2. All imports of these modules inside superleader/ (including cli.py dispatch) are removed so that no dead references remain.
3. Running python3 -m pytest -q tests/ confirms that the full test suite remains entirely green and passing after the retirement of this dead module cluster.

# FILES
- superleader/landing_apply.py
- superleader/landing_bisect.py
- superleader/landing_branch.py
- superleader/landing_decide.py
- superleader/landing_events.py
- superleader/landing_merge.py
- superleader/landing_process.py
- superleader/landing_queue.py
- superleader/landing_recover.py
- superleader/landing_runner.py
- superleader/landing_verify.py
- tests/test_landing_apply.py
- tests/test_landing_bisect.py
- tests/test_landing_branch.py
- tests/test_landing_decide.py
- tests/test_landing_events.py
- tests/test_landing_merge.py
- tests/test_landing_process.py
- tests/test_landing_queue.py
- tests/test_landing_recover.py
- tests/test_landing_runner.py
- tests/test_landing_verify.py
- superleader/cli.py

# CHECK
python3 -m pytest -q tests/
