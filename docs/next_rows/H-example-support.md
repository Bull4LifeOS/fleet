# H: shared helpers for runnable examples

INTENT: Provide one small support module that runnable example scripts import so each example stays short and demonstrates the kit the same way; it spins the in-memory demo board, seeds rows, and prints sections, reducing duplicated setup across examples.

OPEN ROWS: none depend on it yet; later H example rows import it and skip cleanly if it has not landed.

DONE WHEN:
- tests/test_example_support.py passes
- `python3 -m pytest -q` is green
- example support starts and stops a demo board on 127.0.0.1 without leaking threads

FILES:
- examples/support.py (new)
- tests/test_example_support.py (new)

CHECK: python3 -m pytest tests/test_example_support.py -q