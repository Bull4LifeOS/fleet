# CLI: land command for the superleader cli

## INTENT
Add a `superleader land` command that runs one landing pass over the local queue so a lead can land finished row branches from the shell without writing Python, closing the gap where landing_process exists but no entry point calls it. Options: `--queue PATH` (default `<repo>/.superleader/landing_queue.json`), `--repo PATH` (default cwd), `--config PATH`, `--timeout SECONDS` and `--main BRANCH`. The board comes from `config.board_from(settings)` and each board row's notes become `notes_by_row` for the pass; the command delegates to `landing_process.process_queue` and lists `land` in the cli help and usage text. Board or config failures print one token-free error line and exit 2, following the wake command's pattern.

## OPEN ROWS
Builds on `superleader/landing_process.py` (`process_queue`) and `superleader/config.py` (`load`, `board_from`); cli.py today has rank, lint, retro, dm, status, meter, wake and board only. Sibling brief C-config-landing.md may add landing settings to config.py; this command reads any such settings defensively with getattr so either builder order works.

## DONE WHEN
- `python3 -m superleader land --repo REPO --queue PATH` on an empty or missing queue prints a zero-count summary and exits 0.
- One line per queued result prints row id, outcome status and reason, then one summary line with landed, send_back, conflict, hold and error counts; error outcomes exit 1 and usage errors exit 2.
- Unknown options and missing option values exit 2 with a usage line on stderr, matching the other cli commands.
- `python3 -m pytest -q` passes, including the new tests in tests/test_cli_land.py.

## FILES
- superleader/cli.py
- tests/test_cli_land.py (new)

## CHECK
`python3 -m pytest -q tests/test_cli_land.py` then `python3 -m pytest -q`
