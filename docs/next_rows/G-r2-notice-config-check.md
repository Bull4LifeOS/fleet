# Check notice settings before first send

INTENT: Add `superleader/notice_config.py` with `problems(environ=None, webhook_url=None, file_path=None)` returning plain-string problems, so a user can check outbound-notice settings before the first send instead of learning about a typo from a failed wake; explicit arguments win, otherwise the `SUPERLEADER_WEBHOOK_URL` and `SUPERLEADER_NOTICE_FILE` environment variables are read, an empty string counts as missing, and problem strings name settings and variables but never echo a webhook URL value, which may carry a secret in its path.

OPEN ROWS: Follows the variable-naming pattern of `superleader/config.py` (settings name the variable, never its value) without changing that module, which has no notice fields. A later CLI doctor row could call this; the G-r2 CLI notify brief does not import it and shares no files. The sibling G-r2 briefs list different files.

DONE WHEN:
- tests/test_notice_config.py asserts a valid loopback webhook URL from a fake environ dict, and a valid file path under tmp_path passed explicitly, each return an empty problems list
- tests/test_notice_config.py asserts both settings missing returns at least one problem naming SUPERLEADER_WEBHOOK_URL and SUPERLEADER_NOTICE_FILE
- tests/test_notice_config.py asserts a webhook URL with no scheme, an ftp scheme, or no host each produce a problem naming webhook_url, and that a sentinel secret placed in the URL path appears in no problem string
- tests/test_notice_config.py asserts a file_path that is an existing directory, and one whose parent is an existing file, each produce a problem, while both sinks valid together return an empty list
- `python3 -m pytest -q tests/test_notice_config.py` passes with standard library only and no network

FILES:
- superleader/notice_config.py (new)
- tests/test_notice_config.py (new)

CHECK: `python3 -m pytest -q tests/test_notice_config.py`
