# Landing settings in config.py

## INTENT
Add landing settings to `superleader/config.py` (queue path, main branch and test timeout) with file keys and environment overrides so a lead configures the landing pass once in the config file instead of repeating paths and timeouts at every call site, mirroring how board backend settings already load in `config.load`. New Settings fields: `landing_queue_path` (file keys `landing_queue_path` and `landing_queue`, env `SUPERLEADER_LANDING_QUEUE`, default None), `main_branch` (file key `main_branch`, env `SUPERLEADER_MAIN_BRANCH`, default `main`) and `test_timeout` (file key `test_timeout`, env `SUPERLEADER_TEST_TIMEOUT`, default 300.0 seconds parsed as float). Environment values override file values, as elsewhere in `load`.

## OPEN ROWS
Extends `superleader/config.py` only; hosted, sqlite and github backend loading must behave exactly as before. Sibling brief C-cli-land.md adds the `land` command and is written to read these settings defensively, so either builder order works; landing callers today pass queue path, main branch and timeout as plain arguments.

## DONE WHEN
- A config file with the three new keys loads them into Settings, and each environment variable overrides the file value in tests/test_config_landing.py.
- A non-numeric `SUPERLEADER_TEST_TIMEOUT` raises `ConfigError` naming the variable; absent settings default to None, `main` and 300.0.
- Existing config and board tests still pass and `python3 -m pytest -q` passes in full.

## FILES
- superleader/config.py
- tests/test_config_landing.py (new)

## CHECK
`python3 -m pytest -q tests/test_config_landing.py` then `python3 -m pytest -q`
