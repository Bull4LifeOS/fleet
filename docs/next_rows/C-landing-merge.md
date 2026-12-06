# Merge newest main into a row branch

INTENT: Merge the current main branch into a row's landing branch before testing, reporting conflicts with the conflicting files, so a row is always tested against the newest code and stale branches are caught early. Uses subprocess git and the standard library only.

OPEN ROWS: needs C-landing-queue (first C brief) for branch records; tests skip with pytest.importorskip if that module is absent.

DONE WHEN:
- tests/test_landing_merge.py covers clean merge, conflict reporting and already-up-to-date in temp git repos
- missing landing_queue is skipped cleanly via pytest.importorskip

FILES: superleader/landing_merge.py (new), tests/test_landing_merge.py (new)

CHECK: python3 -m pytest -q tests/test_landing_merge.py
