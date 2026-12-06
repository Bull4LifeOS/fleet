# Check board backend settings before use

INTENT: Add superleader.board_config_check.problems(settings, environ=None), returning plain-string problems with superleader.config.Settings: an unknown backend name, a github selection missing its owner, repo or token variable, a hosted selection missing board_url or agent, or a sqlite db path that is a directory or sits under a file, so a user runs one offline check after board init instead of learning about a typo from a silent hosted fallback or a failed first wake; problem strings name settings and variables but never contain a token value.

OPEN ROWS: Builds on the landed config.Settings fields and the backend names already accepted by config.load and board_factory. It writes no files and changes no existing module; a later CLI doctor row could call it. The sibling round-2 area A briefs list different files.

DONE WHEN:
- tests/test_board_config_check.py asserts valid sqlite, github and hosted Settings each return an empty problems list, using a fake environ dict for the github token lookup and no network
- The same test file asserts an unknown backend, a github selection missing its repo, a hosted selection missing board_url and agent, and a sqlite db_path that is an existing directory each produce at least one problem naming the offending setting
- The same test file asserts a github repo given in owner/repo form counts as both owner and repo, and that a sentinel token present in the fake environ appears in no problem string
- `python3 -m pytest -q tests/test_board_config_check.py` passes with standard library only and no network

FILES:
- superleader/board_config_check.py (new)
- tests/test_board_config_check.py (new)

CHECK: `python3 -m pytest -q tests/test_board_config_check.py`
