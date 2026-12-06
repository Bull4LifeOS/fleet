# H: runnable example for the board client

INTENT: Add a runnable example that creates rows on the demo board, claims one, and posts a note, walking through the five board calls (rows, row, claim, note, create) a new user needs to understand.

OPEN ROWS: needs H-example-support; if examples/support.py has not landed, import it with pytest.importorskip in the example's test and fall back to inline demo-board setup.

DONE WHEN:
- `python3 -m examples.howto_board` exits 0
- tests/test_howto_board.py passes
- `python3 -m pytest -q` is green

FILES:
- examples/howto_board.py (new)
- tests/test_howto_board.py (new)

CHECK: python3 -m pytest tests/test_howto_board.py -q