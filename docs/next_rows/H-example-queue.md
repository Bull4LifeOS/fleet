# H: runnable example for queue ranking

INTENT: Add a runnable example that ranks a small set of rows by gain per cost using superleader.queue and shows why gain per cost beats sorting by score alone, so a new user sees the kit's core idea in one command.

OPEN ROWS: needs H-example-support; if examples/support.py has not landed, import it with pytest.importorskip in the example's test and fall back to inline demo-board setup.

DONE WHEN:
- `python3 -m examples.howto_queue` exits 0 and prints ranked rows
- tests/test_howto_queue.py passes
- `python3 -m pytest -q` is green

FILES:
- examples/howto_queue.py (new)
- tests/test_howto_queue.py (new)

CHECK: python3 -m pytest tests/test_howto_queue.py -q