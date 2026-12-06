# Land a passing branch or send it back

INTENT: Decide whether to merge a tested branch into main or send it back, using the test result and the landing gate, posting a FIX note naming the failing test on failure, so only checked passing work lands and failures are actionable. Uses the standard library only.

OPEN ROWS: needs C-landing-queue (first C brief) and C-landing-runner; tests skip with pytest.importorskip if either module is absent.

DONE WHEN:
- tests/test_landing_decide.py covers land on pass, send back on fail with FIX note, and gate hold
- missing landing_queue or landing_runner is skipped cleanly via pytest.importorskip

FILES: superleader/landing_decide.py (new), tests/test_landing_decide.py (new)

CHECK: python3 -m pytest -q tests/test_landing_decide.py
