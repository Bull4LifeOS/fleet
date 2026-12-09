# G-notice-file-redaction: scrub secrets in file sink

## INTENT
Wire superleader.notice_redact.redact_text and redact_payload into superleader.notice_file so a labelled secret such as token=secret is replaced with [redacted] before an outbound notice reaches the file sink, while the rest of the payload and the file format stay unchanged. Standard library only, no network.

## OPEN ROWS
superleader/notice_redact.py and superleader/notice_file.py both exist with their own tests; notice_file currently writes the raw payload text and never calls the redact functions. This row changes only notice_file and adds one test file.

## DONE WHEN
- tests/test_notice_file_redaction.py writes a notice carrying token=secret and asserts the file holds [redacted] instead of the secret
- tests/test_notice_file_redaction.py asserts a notice without a secret is unchanged
- `python3 -m pytest -q tests/test_notice_file_redaction.py` passes

## FILES
- superleader/notice_file.py
- tests/test_notice_file_redaction.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_file_redaction.py`