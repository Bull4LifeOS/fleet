"""OPEN-NONE (engine 12-20, row t_2612201930483e5e08): "none" is a whole answer for a brief's OPEN part.

12-20 the feeder dropped 19 planned rows for 'brief_lint: empty: OPEN' whose OPEN ROWS read "none"; the feeder checks the FILES overlap
with open rows itself, so "none" is a checked answer. Other parts keep the 20-character floor, and an empty OPEN or "n/a" stays empty.
"""
from superleader import brief_lint


def _brief(open_text):
    return (
        "INTENT\nRetire one unused kit module so the kit has fewer copies of the same job and the planners see a smaller table.\n"
        "OPEN ROWS\n" + open_text + "\n"
        "DONE WHEN\n- the module and its test are deleted\n- the full test suite passes\n"
        "FILES\nsuperleader/board_backend.py, tests/test_board_backend.py\n"
    )


def test_none_passes_open():
    for text in ("none", "None", "NONE.", "none - no open row touches these files", "None: checked 12-20"):
        assert "empty: OPEN" not in brief_lint.lint(_brief(text)), text


def test_empty_or_vague_open_stays_empty():
    for text in ("", "n/a", "tbd", "nothing"):
        assert "empty: OPEN" in brief_lint.lint(_brief(text)), text


def test_none_does_not_pass_other_parts():
    text = "INTENT\nnone\nOPEN ROWS\nnone\nDONE WHEN\n- a check that passes\n- another check that passes\nFILES\nnone\n"
    problems = brief_lint.lint(text)
    assert "empty: INTENT" in problems and "empty: FILES" in problems and "empty: OPEN" not in problems, problems
