# Carry the notice sinks in kit settings

## INTENT
Let a user point the kit at where outbound notices go the same way they point it at their board: `config.load` reads the webhook URL and the notice file path (from a few key spellings, plus the `SUPERLEADER_WEBHOOK_URL` and `SUPERLEADER_NOTICE_FILE` environment variables), exposes them on `Settings` as `webhook_url` and `notice_file`, and validates a configured value through `notice_config.problems`, raising `ConfigError` naming the field when a sink is unusable. Today `notice_config.problems` reads those two variables but has no caller in the package, settings cannot carry either sink, and a typo is found only from a failed send.

## OPEN ROWS
`config.load` keeps its behaviour for every existing key, and the two notice environment variables keep the names `notice_config` already reads. Both new fields are optional and stay None when unset, so the both-sinks-missing problems `notice_config.problems` reports for a bare check must not make a hosted load fail; only a configured but unusable value raises. The notice dry-run, redaction and webhook-validation briefs in this set wire sink behaviour in their own modules and land in any order. No new module is added.

## DONE WHEN
- a config file holding `webhook_url` or `notice_file` (spelling variants `webhookUrl`, `noticeFile` and `file_path` included) loads into `Settings` fields of the same names, and an absent or blank value leaves the field None
- the `SUPERLEADER_WEBHOOK_URL` and `SUPERLEADER_NOTICE_FILE` environment variables override the file values the way `SUPERLEADER_BOARD_URL` already does, and a blank environment value clears the field to None
- a configured webhook URL that `notice_config.problems` reports as unusable (a non-http scheme, a missing host or a bad port) raises `ConfigError` naming `webhook_url`, and the message never echoes the URL value
- a configured notice file path that is a directory, or sits under an existing file, raises `ConfigError` naming `notice_file`
- loading a hosted board with no notice settings still succeeds, so both fields stay optional and existing config tests are unchanged
- tests/test_config_notice.py covers the file keys, the environment overrides, the validation failures and the optional case, and passes with `python3 -m pytest -q tests/test_config_notice.py tests/test_config.py` with no network use

## FILES
- superleader/config.py (changed)
- tests/test_config_notice.py (new)

## CHECK
`python3 -m pytest -q tests/test_config_notice.py tests/test_config.py`