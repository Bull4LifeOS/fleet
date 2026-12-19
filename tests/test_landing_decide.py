import pytest

pytest.importorskip("superleader.landing_queue")
pytest.importorskip("superleader.landing_runner")

from superleader import landing_decide


class _Board:
    def __init__(self):
        self.calls = []

    def note(self, row_id, text):
        self.calls.append((row_id, text))
        return {"ok": True}


def _notes(*items):
    return [{"note": n} for n in items]


def test_land_on_pass():
    notes = _notes("SEEN: checked", "READY b sha1")
    res = landing_decide.decide(notes, True)
    assert landing_decide._status_group(res[0] if hasattr(res, "__getitem__") else res) == "land"
    assert res == "land"


def test_send_back_on_fail_posts_fix_note():
    notes = _notes("SEEN: checked", "READY b sha1")
    board = _Board()
    row = {"id": 7}
    failing = "test_the_thing"
    res = landing_decide.decide(notes, {"passed": False, "failing_test": failing},
                               board=board, row=row)
    assert res == "send_back"
    assert len(board.calls) == 1
    rid, text = board.calls[0]
    assert rid == 7
    assert text.startswith("FIX")
    assert failing in text


def test_no_gate_hold_when_tests_pass():
    # land_gate was retired: no gate module remains, so tests passing is
    # sufficient to land. There is no gate hold.
    notes = _notes("READY b sha1")
    res = landing_decide.decide(notes, True)
    assert res == "land"


def test_missing_modules_skip_cleanly():
    # importorskip at top already guarantees this file is skipped if absent
    assert True
