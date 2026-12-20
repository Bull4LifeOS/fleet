# STUDY: Retire landing_queue
## ASKS:
- Delete `superleader/landing_queue.py`, `tests/test_landing_queue.py`, `tests/test_landing_queue_edge.py`.
- Update `superleader/landing_runner.py`: remove guarded import and `__all__` entry.
- Update `tests/test_landing_runner.py`: remove importorskip guard.
- Update `tests/test_docs_landing.py`: remove references.
- Update `tests/retired_modules.txt`: record deleted file.
- Update `docs/howto/landing.md`: remove queue section.

## BEST:
- Ensure all tests still pass (the repo is large, so tests might be slow/time out; need to isolate).
- Verify the `tests/test_landing_runner.py` tests actually run.

## DATA:
- `superleader/landing_queue.py` is not used in the live harness.
- Existing references are mostly inert or config strings.

## PLAN:
1. Create a branch if necessary, or just edit files as per git worktree instructions.
2. Edit `superleader/landing_runner.py` to remove `landing_queue` imports/references.
3. Edit `tests/test_landing_runner.py` to remove `importorskip`.
4. Edit `tests/test_docs_landing.py` to remove `landing_queue` references.
5. Edit `docs/howto/landing.md` to remove the queue section.
6. Record in `tests/retired_modules.txt`.
7. Delete the files.
8. Validate.

## DONE-10/10:
- All DONE WHEN met.
