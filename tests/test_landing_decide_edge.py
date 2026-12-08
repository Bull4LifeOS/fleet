"""Edge-case tests for superleader.landing_decide.

Messy real input (empty boards, wrong types, unicode, Windows paths,
failing dependencies) must never crash the lander, never hang it, and
never land unchecked work. Every test here fakes the board, the queue
and the runner, so nothing spawns a real subprocess or touches the
network or the filesystem queue.
"""

import pytest

from superleader import landing_decide


@pytest.fixture(autouse=True)
def _isolate(monkeypatch):
    """Neutralise runner, queue and board so decide() is pure and fast."""
    monkeypatch.setattr(landing_decide, "landing_runner", None)
    monkeypatch.setattr(landing_decide, "_landing_runner_mod", None)
    monkeypatch.setattr(landing_decide, "landing_queue", None)
    monkeypatch.setattr(landing_decide, "_landing_queue_mod", None)
    monkeypatch.setattr(landing_decide, "board", None)
    yield


GOOD_NOTES = [{"note": "SEEN: checked"}, {"note": "READY b sha1"}]


def _notes_ready(sha):
    return [{"note": "SEEN: checked"}, {"note": "READY b %s" % sha}]


class _Board:
    def __init__(self):
        self.calls = []

    def note(self, row_id, text):
        self.calls.append((row_id, text))
        return {"ok": True}


class _BadStr:
    """An object whose __str__ raises, like a broken client payload."""

    def __str__(self):
        raise RuntimeError("boom str")


def test_empty_and_missing_input_never_lands():
    """Empty/missing notes and results fail safe instead of landing."""
    assert landing_decide.decide() == "send_back"
    assert landing_decide.decide(None) == "send_back"
    assert landing_decide.decide(None, None) == "send_back"
    assert landing_decide.decide([], None) == "send_back"
    # With an explicit pass but no READY evidence the gate holds.
    assert landing_decide.decide([], True) == "hold"
    assert landing_decide.decide(None, True) == "hold"


def test_no_test_result_is_not_a_pass():
    """Bug found: decide(notes) with no result at all landed unchecked work.

    A missing test result is not a passing test run: only checked work may
    land, so the decision is send_back and a FIX note is posted.
    """
    board = _Board()
    res = landing_decide.decide(GOOD_NOTES, board=board, row={"id": 7})
    assert res == "send_back"
    assert board.calls and board.calls[0][0] == 7
    assert board.calls[0][1].startswith("FIX")
    res = landing_decide.decide(GOOD_NOTES, test_result=None)
    assert res == "send_back"


def test_wrong_type_notes_hold_instead_of_landing():
    """Bug found: notes=12345 crashed the gate, whose error then landed.

    Wrong-typed notes (int, bytes, exploding note text) must hold, and a
    bare-string notes= is one note, not an iterable of characters.
    """
    assert landing_decide.decide([], True, notes=12345) == "hold"
    assert landing_decide.decide([{"note": _BadStr()}], True) == "hold"
    assert landing_decide.decide(12345, True) == "hold"
    assert landing_decide.decide(b"READY b sha1", True) == "hold"
    assert landing_decide.decide([None, 123, {"note": None}], True) == "hold"
    res = landing_decide.decide([], True, notes="READY b sha1")
    assert res == "hold"
    assert "no SEEN" in res.reason


def test_wrong_type_test_results_and_string_flags():
    """Bug found: {"passed": "no"} read as a pass via bool("no").

    String flags are read by token, unknown result objects are not a
    pass, and a result object whose .passed attribute explodes is not a
    pass either.
    """
    assert landing_decide.decide(GOOD_NOTES, {"passed": "no"}) == "send_back"
    assert landing_decide.decide(GOOD_NOTES, {"passed": "false"}) == "send_back"
    assert landing_decide.decide(GOOD_NOTES, {"passed": "yes"}) == "land"
    assert landing_decide.decide(GOOD_NOTES, {"passed": 0}) == "send_back"
    assert landing_decide.decide(GOOD_NOTES, "failed") == "send_back"
    assert landing_decide.decide(GOOD_NOTES, "passed") == "land"
    assert landing_decide.decide(GOOD_NOTES, "error") == "send_back"
    assert landing_decide.decide(GOOD_NOTES, object()) == "send_back"

    class Result:
        def __init__(self, passed):
            self.passed = passed

    # Result objects travel via the test_result= keyword (the documented
    # shape); _passed then reads their .passed attribute.
    assert landing_decide.decide(
        GOOD_NOTES, test_result=Result(False)) == "send_back"
    assert landing_decide.decide(
        GOOD_NOTES, test_result=Result(True)) == "land"

    class ExplodingPassed:
        @property
        def passed(self):
            raise RuntimeError("boom passed")

    assert landing_decide.decide(
        GOOD_NOTES, test_result=ExplodingPassed()) == "send_back"


def test_unicode_and_very_long_strings():
    """Unicode failing-test names survive into the FIX note verbatim."""
    board = _Board()
    name = "test_café_☕_ünïcode"
    res = landing_decide.decide(
        GOOD_NOTES, {"passed": False, "failing_test": name},
        board=board, row={"id": "r-☕"})
    assert res == "send_back"
    assert name in board.calls[0][1]

    long_name = "test_" + "x" * 100_000
    board2 = _Board()
    res = landing_decide.decide(
        [{"note": "SEEN: " + "y" * 100_000}, {"note": "READY b sha1"}],
        {"passed": False, "failing_test": long_name},
        board=board2, row={"id": 1})
    assert res == "send_back"
    assert board2.calls[0][1].endswith(long_name)

    res = landing_decide.decide(
        [{"note": "SEEN: café ☕"}, {"note": "READY b sha1"}], True)
    assert res == "land"


class _FakeGate:
    def __init__(self, verdict=None, exc=None):
        self.verdict = verdict
        self.exc = exc

    def decide(self, notes, head_sha=None):
        if self.exc is not None:
            raise self.exc
        return self.verdict


@pytest.mark.parametrize("verdict", [None, 0, 42, [], {}, object(),
                                     ("weird", "why")])
def test_gate_unknown_verdicts_hold(monkeypatch, verdict):
    """Bug found: an unrecognisable gate verdict (None, {}, 42...) landed."""
    monkeypatch.setattr(landing_decide, "land_gate", _FakeGate(verdict))
    assert landing_decide.decide(GOOD_NOTES, True) == "hold"


def test_gate_errors_hold_not_land(monkeypatch):
    """Bug found: a gate raising (or lacking decide) produced a land.

    Only a gate that actually says land may land work; an erroring gate
    holds it. Object verdicts are read via their status/decision attrs,
    and a one-argument gate (no head_sha) still works.
    """
    for exc in (RuntimeError("gate boom"), OSError("gate io down")):
        monkeypatch.setattr(landing_decide, "land_gate", _FakeGate(exc=exc))
        res = landing_decide.decide(GOOD_NOTES, True)
        assert res == "hold"
        assert "gate error" in res.reason

    monkeypatch.setattr(landing_decide, "land_gate", object())
    assert landing_decide.decide(GOOD_NOTES, True) == "hold"

    class Verdict:
        pass

    hold = Verdict()
    hold.status = "hold"
    hold.reason = "why-hold"
    monkeypatch.setattr(landing_decide, "land_gate", _FakeGate(hold))
    res = landing_decide.decide(GOOD_NOTES, True)
    assert res == "hold"
    assert res.reason == "why-hold"

    land = Verdict()
    land.decision = "land"
    monkeypatch.setattr(landing_decide, "land_gate", _FakeGate(land))
    assert landing_decide.decide(GOOD_NOTES, True) == "land"

    class ExplodingVerdict:
        @property
        def verdict(self):
            raise RuntimeError("boom verdict")

    monkeypatch.setattr(
        landing_decide, "land_gate", _FakeGate(ExplodingVerdict()))
    assert landing_decide.decide(GOOD_NOTES, True) == "hold"

    class OneArgGate:
        def decide(self, notes):
            return ("hold", "one-arg hold")

    monkeypatch.setattr(landing_decide, "land_gate", OneArgGate())
    res = landing_decide.decide(GOOD_NOTES, True)
    assert res == "hold"
    assert res.reason == "one-arg hold"


def test_board_and_queue_injected_failures_do_not_crash(monkeypatch):
    """Bug found: an exploding board .note property crashed decide().

    Board/queue I/O failures (including attribute access that raises a
    non-AttributeError) are swallowed: the decision still stands.
    """
    class BoomBoard:
        def note(self, row_id, text):
            raise OSError("network down")

    res = landing_decide.decide(GOOD_NOTES, False, board=BoomBoard(),
                                row={"id": 3})
    assert res == "send_back"

    class ExplodingBoard:
        @property
        def note(self):
            raise RuntimeError("boom note attr")

    res = landing_decide.decide(GOOD_NOTES, False, board=ExplodingBoard(),
                                row={"id": 3})
    assert res == "send_back"
    res = landing_decide.decide(GOOD_NOTES, False, ExplodingBoard())
    assert res == "send_back"

    class BoomQueue:
        def update_status(self, *args, **kwargs):
            raise RuntimeError("queue boom")

    monkeypatch.setattr(landing_decide, "landing_queue", BoomQueue())
    assert landing_decide.decide(GOOD_NOTES, True) == "land"
    assert landing_decide.decide(GOOD_NOTES, False, row={"id": 1}) == "send_back"


def test_queue_receives_a_copy_of_the_row(monkeypatch):
    """Bug found: queue callables could mutate the caller's row dict.

    Queue APIs may pop keys (e.g. a "path" key) from the mapping they are
    given; decide() hands over a copy so the caller's row keeps its fields.
    Attribute access on the queue that raises must also be tolerated.
    """
    seen = []

    class MutatingQueue:
        def __init__(self):
            def update_status(item, status=None):
                seen.append((dict(item), status))
                item.pop("path", None)
                item.pop("worktree", None)
            self.update_status = update_status

        def __getattr__(self, name):
            raise RuntimeError("no such attr: %s" % name)

    monkeypatch.setattr(landing_decide, "landing_queue", MutatingQueue())
    row = {"id": 7, "path": r"C:\work\repo", "worktree": r"C:\work\repo"}
    res = landing_decide.decide(GOOD_NOTES, True, row=row)
    assert res == "land"
    assert row == {"id": 7, "path": r"C:\work\repo",
                   "worktree": r"C:\work\repo"}
    assert seen and seen[0][0].get("path") == r"C:\work\repo"


def test_runner_public_handle_used_once_despite_aliases(monkeypatch, tmp_path):
    """Bug found: _try_run_runner ignored the landing_runner handle and
    re-ran the same callable under every alias name.

    Tests (and callers) monkeypatch ``landing_decide.landing_runner``;
    that fake must be the one called, exactly once, and its failure must
    fail safe (send_back) rather than land unchecked work.
    """
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    calls = []

    def boom(path, *args, **kwargs):
        calls.append(path)
        raise OSError("subprocess boom")

    class FakeRunner:
        # staticmethod: every alias is the same function object, as with
        # landing_runner's module-level aliases.
        run = staticmethod(boom)
        run_tests = staticmethod(boom)
        test = staticmethod(boom)
        execute = staticmethod(boom)
        check = staticmethod(boom)

    monkeypatch.setattr(landing_decide, "landing_runner", FakeRunner())
    # _landing_runner_mod stays None (fixture): only the public handle set.
    res = landing_decide.decide(GOOD_NOTES, row={"id": 1,
                                                 "worktree": str(tmp_path)})
    assert res == "send_back"
    assert calls == [str(tmp_path)]

    class NoneRunner:
        def run(self, path, *args, **kwargs):
            calls.append(path)
            return None

    calls.clear()
    monkeypatch.setattr(landing_decide, "landing_runner", NoneRunner())
    res = landing_decide.decide(GOOD_NOTES, row={"id": 1,
                                                 "worktree": str(tmp_path)})
    assert res == "send_back"
    assert calls == [str(tmp_path)]


def test_runner_not_spawned_from_inside_pytest(monkeypatch):
    """Bug found: decide() inside pytest spawned a nested pytest run.

    The runner's default command is pytest itself, so auto-running it
    from a test recursed until the whole suite timed out (600s). Inside
    pytest the runner is skipped and the missing result fails safe;
    callers there must supply a test_result explicitly.
    """
    monkeypatch.setenv("PYTEST_CURRENT_TEST", "tests/x.py::test_y (call)")
    calls = []

    class RecordingRunner:
        def run(self, path, *args, **kwargs):
            calls.append(path)
            return {"passed": True}

    monkeypatch.setattr(landing_decide, "landing_runner", RecordingRunner())
    res = landing_decide.decide(GOOD_NOTES, row={"id": 1, "worktree": "."})
    assert res == "send_back"
    assert calls == []


def test_windows_and_nonpath_worktrees_with_fake_runner(monkeypatch, tmp_path):
    """Bug found: an int/bytes "worktree" fell back to running tests in cwd.

    Windows-style paths reach the runner unchanged; only str/PathLike
    worktree values may drive a run, anything else is no evidence.
    """
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    calls = []

    class RecordingRunner:
        def run(self, path, *args, **kwargs):
            calls.append(path)
            return {"passed": True}

    monkeypatch.setattr(landing_decide, "landing_runner", RecordingRunner())
    for win in (r"C:\Users\dev\repo", r"\\server\share\repo",
                "C:/Users/dev/repo"):
        calls.clear()
        res = landing_decide.decide(GOOD_NOTES, row={"id": 1, "worktree": win})
        assert res == "land"
        assert calls == [win]

    calls.clear()
    res = landing_decide.decide(GOOD_NOTES, row={"id": 1, "worktree": tmp_path})
    assert res == "land"
    assert calls == [tmp_path]

    for bad in (12345, b"C:\\x", None, ""):
        calls.clear()
        res = landing_decide.decide(GOOD_NOTES, row={"id": 1, "worktree": bad})
        assert res == "send_back"
        assert calls == []


def test_bad_str_objects_do_not_crash_decide():
    """Bug found: str() on a value whose __str__ raises crashed decide()."""
    res = landing_decide.decide(GOOD_NOTES, False, row={"id": 1},
                                failing_test=_BadStr())
    assert res == "send_back"
    assert res.reason.startswith("FIX")

    res = landing_decide.decide(GOOD_NOTES, True, head_sha=_BadStr())
    assert res == "hold"

    decision = landing_decide.Decision(_BadStr(), "x")
    assert isinstance(str(decision), str)
    assert isinstance(repr(decision), str)


def test_deeply_nested_results_do_not_recurse():
    """Bug found: deeply nested test results hit RecursionError in
    _passed/_failing. Nesting is unwrapped iteratively instead."""
    nested_false = {"passed": False, "failing_test": "test_deep"}
    for _ in range(3000):
        nested_false = [nested_false]
    res = landing_decide.decide(GOOD_NOTES, test_result=nested_false)
    assert res == "send_back"
    assert "test_deep" in res.reason

    nested_true = True
    for _ in range(3000):
        nested_true = [nested_true]
    res = landing_decide.decide(GOOD_NOTES, test_result=nested_true)
    assert res == "land"


def test_decision_and_boundary_values():
    """Boundary spellings, mapping access, and sha prefix lengths."""
    assert landing_decide.Decision(" LAND ", "ok") == "land"
    assert landing_decide.Decision("send-back", "x") == "send_back"
    assert landing_decide.Decision(True) == "land"
    decision = landing_decide.Decision("land", "ok")
    assert decision == ("land", "ok")
    assert decision != ("land", "other")
    assert decision == {"status": "land"}
    assert decision[0] == "land"
    assert decision["status"] == "land"
    assert decision.get("bogus", "DEF") == "DEF"
    assert "status" in decision
    assert "bogus" not in decision
    # Wrong-typed / empty statuses must not crash formatting.
    for status in (None, 123, b"land", ["land"], ""):
        text = str(landing_decide.Decision(status, None))
        assert isinstance(text, str)

    notes = _notes_ready("abcdef1")
    assert landing_decide.decide(notes, True, head_sha="abcdef123") == "land"
    assert landing_decide.decide(notes, True, head_sha="abcdef") == "hold"
    assert landing_decide.decide(notes, True, head_sha="") == "hold"
    assert landing_decide.decide(notes, True, head_sha="abcdef2") == "hold"
    # Bug found: a wrong-typed head_sha raised TypeError inside the gate,
    # the retry without the sha then landed the work anyway.
    assert landing_decide.decide(GOOD_NOTES, True, head_sha=1234567) == "hold"
    assert landing_decide.decide(GOOD_NOTES, True,
                                 head_sha=b"sha1abcdef") == "hold"


def test_exploding_result_attributes_fail_safe():
    """Bug found: a .passed/.ok attribute raising fell through to a pass."""
    class ExplodingOk:
        @property
        def ok(self):
            raise RuntimeError("boom ok")

    res = landing_decide.decide(GOOD_NOTES, test_result=ExplodingOk())
    assert res == "send_back"


def test_no_runner_and_no_queue_still_decides_from_result():
    """With every optional dependency absent, an explicit result decides.

    The autouse fixture already nulls runner/queue/board; a supplied
    passing result plus gate evidence lands, a failing one sends back.
    """
    assert landing_decide.decide(GOOD_NOTES, True) == "land"
    assert landing_decide.decide(GOOD_NOTES, False, row={"id": 1}) == "send_back"
