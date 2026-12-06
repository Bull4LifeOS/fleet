# Redact labelled secrets from notices

INTENT: Add `superleader/notice_redact.py` with `redact_text(text)` and `redact_payload(payload)`, replacing the value after a labelled secret (token, password, secret, api_key, apikey, authorization), any Bearer or Basic credential, any sk- token, any run of 32 or more hex or base64 characters, and any whole URL whose path contains a hooks segment, with `[redacted]`, so a short labelled secret inside an otherwise allowed ask is scrubbed before it reaches a file sink instead of being stored verbatim.

OPEN ROWS: Complements `superleader/dm_rules.py`, which rejects key-like DMs wholesale but says nothing about short labelled values, and changes no dm_rules verdict. This module imports only the standard library `re` module; wiring it into `superleader/notify.py` or `superleader/notice_file.py` is a later row. The sibling G-r2 briefs list different files and do not import it.

DONE WHEN:
- tests/test_notice_redact.py asserts redact_text removes the sentinel values from `token=...`, `password: ...`, `api_key = ...`, a Bearer credential and an sk- token in one HELP sentence, while the key names and the rest of the sentence survive
- tests/test_notice_redact.py asserts a URL with a hooks path segment and a sentinel in it is replaced whole, an ordinary loopback URL without a hooks segment is unchanged, and a 32-character hex run is replaced
- tests/test_notice_redact.py asserts redact_payload returns a new dict with every top-level string value redacted, leaves non-string values unchanged, and does not mutate the input dict
- tests/test_notice_redact.py asserts redact_text(None) returns an empty string, a non-string input is coerced and redacted, and redacting twice gives the same result as redacting once
- `python3 -m pytest -q tests/test_notice_redact.py` passes with standard library only and no network

FILES:
- superleader/notice_redact.py (new)
- tests/test_notice_redact.py (new)

CHECK: `python3 -m pytest -q tests/test_notice_redact.py`
