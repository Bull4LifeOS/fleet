# The notice file sink honours a dry run

## INTENT
Make the file sink keep the kit's dry-run promise: the writer in `notice_file` and `FileSink.write` accept `dry_run=True`, return the exact line that would have been written, create no directories and open no file. Today the keyword is accepted and ignored, the file is written anyway, and the call returns None, so a lead who rehearses the day's notices with a dry run leaves a real notices file behind.

## OPEN ROWS
Changes only the notice file sink module and adds its tests; the write aliases that funnel through the same core inherit the behaviour. The notice config, redaction and webhook-validation briefs in this set touch their own modules and land in any order. A real write, a missing `dry_run` keyword and `dry_run=False` keep today's exact behaviour and return value, so existing tests and callers, including the notifier that already passes `dry_run=False`, are unaffected.

## DONE WHEN
- `notice_file.write(path, payload, dry_run=True)` returns the same text a real write would append (without the trailing newline a real write adds), writes nothing, and creates no parent directory, with the test asserting the nested tmp_path directory is still absent
- `FileSink(path).write(payload, dry_run=True)` behaves the same way, and a real write after a dry run still works and round-trips through `read_notices`
- `dry_run=False` and a missing `dry_run` keyword keep today's behaviour and return value, so existing tests and callers are unaffected
- a plain string payload and a dict payload both dry-run correctly in the json and the text record modes, with the mode chosen exactly as a real write chooses it
- tests/test_notice_file_dry_run.py covers both entry points, both modes, the return value and the absent-file assertion, and passes with `python3 -m pytest -q tests/test_notice_file_dry_run.py tests/test_notice_file.py`

## FILES
- superleader/notice_file.py (changed)
- tests/test_notice_file_dry_run.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_file_dry_run.py tests/test_notice_file.py`