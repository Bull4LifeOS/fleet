# H-precompact: Build the pre-compaction handoff writer so the lead's state is on disk before the context is cut.

## INTENT

Build the pre-compaction handoff writer so the lead's state is on disk before the context is cut. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: The handoff renderer exists but nothing calls it before a compaction.

## DONE WHEN

- `superleader.precompact.write(path, rows, claims, decisions, next_step)` writes a file.
- The written file passes the existing brief lint parts that apply.
- Calling it twice keeps one file with the newest content.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/precompact.py (new)
- tests/test_precompact.py (new)

## CHECK

`python -m pytest -q tests/test_precompact.py`
