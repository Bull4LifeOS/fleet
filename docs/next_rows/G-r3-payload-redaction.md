# Redact secrets in a notice before any sink sees it

## INTENT
Scrub labelled secrets from notice text inside `notice._build`, after the `dm_rules` gate passes and before the payload is built, by calling `notice_redact.redact_text`. The gate only refuses secret-looking runs of 32 or more characters, so a short labelled secret such as an api key assignment passes the gate today and reaches the file sink or the webhook verbatim. The redaction module exists but has no caller in the package, and the notifier renders through this builder, so one call there covers the file and webhook paths at once.

## OPEN ROWS
Changes only the payload builder and adds its tests; the notice config, dry-run and webhook-validation briefs in this set touch their own modules and land in any order. Payloads with no secret stay byte for byte identical, so existing notice tests are unaffected, and test secret values are short fakes used only in memory.

## DONE WHEN
- an allowed ask whose text carries a short labelled secret, a scheme credential or a key-shaped token produces a payload whose `text` and `content` hold the redaction marker in place of the value, keep the label, and hold no trace of the fake value
- a notice whose text carries no secret is unchanged, and building the same notice twice stays unchanged, so redaction is idempotent
- a disallowed text still returns None, with the gate deciding before any redaction runs
- tests/test_notice_redact_wire.py covers the payload path, the unchanged path, the idempotence and the gate path, and passes with `python3 -m pytest -q tests/test_notice_redact_wire.py tests/test_notice.py tests/test_notice_redact.py tests/test_notify.py`
- no test prints a fake secret value or writes one outside tmp_path, and no network is used

## FILES
- superleader/notice.py (changed)
- tests/test_notice_redact_wire.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_redact_wire.py tests/test_notice.py tests/test_notice_redact.py tests/test_notify.py`