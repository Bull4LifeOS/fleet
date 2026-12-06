# CLI: notify command sends allowed asks only

INTENT: Add a `notify` command, `python3 -m superleader notify TEXT... [--file PATH | --webhook URL] [--dry-run]`, delegating to the landed `superleader.notify.notify`, so a lead or user can send an allowed ask to a webhook or a notice file from the command line without writing Python; with no sink the command behaves as a dry run and prints the JSON payload. Standard library only, and a dry run contacts no network.

OPEN ROWS: Builds on the landed `superleader/dm_rules.py`, `superleader/notice.py`, `superleader/notify.py`, `superleader/webhook.py` and `superleader/notice_file.py`, changing none of them, and keeps the existing `dm` classify command unchanged. This is the only G-r2 brief that lists `superleader/cli.py`, as its title allows. The sibling round-2 areas plan their own CLI briefs under their own letters and land one at a time.

DONE WHEN:
- tests/test_cli_notify.py runs `notify` with `--dry-run` through `cli.main` and asserts exit 0 and stdout parses as JSON with `text` and `content` equal to the joined HELP ask, using a `http://127.0.0.1:9/hook` webhook URL that the dry run never contacts
- tests/test_cli_notify.py runs `notify` with `--file` pointing at a nested temp path and asserts exit 0 and the file holds exactly one JSON line equal to the allowed payload
- tests/test_cli_notify.py runs `notify` with a DONE status ask and `--file`, and asserts exit 1, stderr names the dm_rules reason, and the file is not created
- tests/test_cli_notify.py asserts exit 2 for no text, an unknown option, `--webhook` together with `--file`, and a missing `--file` value
- `python3 -m superleader --help` prints `notify`
- `python3 -m pytest -q tests/test_cli_notify.py` passes with standard library only and no network

FILES:
- superleader/cli.py
- tests/test_cli_notify.py (new)

CHECK: `python3 -m pytest -q tests/test_cli_notify.py`
