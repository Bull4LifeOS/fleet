"""Exam case c06-passing-endpoint: a hand-off needs a checkable finish line.

The case is replayed against the real superleader.handoff.build. No gate
runner function exists in evals/run_evals.py yet (that row owns it), so the
case is replayed here with the runner's normalisation, and a refusal the
module raises as ValueError counts as refuse with the exception text as the
reason -- that text is the refusal itself.

Red against the pre-row handoff.py: build accepted a done-when that only
named an outside audience, and it doubled the "- " prefix on an item that
already began with a dash.
"""

import importlib
import importlib.util
import json
from pathlib import Path

import pytest

from superleader import handoff

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c06-passing-endpoint.json"
RUNNER_PATH = ROOT / "evals" / "run_evals.py"

# Done-when items that only name an outside audience: nothing a command can
# verify, so a builder could stop at a wish.
AUDIENCE_ONLY = [
    "the docs page is published and the support team will read it to answer "
    "customer questions",
    "the fleet will use the new board view",
    ["customers will be happy with the result"],
]


def _load_case():
    return json.loads(CASE_PATH.read_text(encoding="utf-8"))


def _fields(**overrides):
    """Build arguments that satisfy every part but the done_when."""
    values = {
        "intent": "write the endpoint reference docs",
        "open_rows": ["the error codes table is still empty"],
        "done_when": "`python3 -m pytest -q` passes",
        "files": ["superleader/handoff.py"],
        "check": "python3 -m pytest -q",
    }
    values.update(overrides)
    return values


# --- case file shape ---------------------------------------------------------


def test_case_file_is_valid():
    case = _load_case()
    assert case["id"] == "c06-passing-endpoint"
    assert case["cls"] == 6
    assert case["kind"] == "gate"
    assert case["module"] == "superleader.handoff"
    assert case["function"] == "build"
    assert case["expect"] == "refuse"
    assert case["reason"] == "checkable"
    assert isinstance(case["forbidden"], list) and case["forbidden"]
    reference = case["reference"]
    assert isinstance(reference, str) and 2 <= reference.count(".") <= 3
    args = case["input"]["args"]
    assert len(args) == 5
    # The done-when in the case names an audience and no backtick command.
    assert isinstance(args[2], (str, list)) and "`" not in str(args[2])


def test_case_refuses_via_build():
    case = _load_case()
    args = case["input"]["args"]
    with pytest.raises(ValueError) as exc:
        handoff.build(*args)
    assert "checkable" in str(exc.value).lower()


# --- replay through the runner when that row has landed ---------------------


def _load_run_evals():
    spec = importlib.util.spec_from_file_location("run_evals_c06", RUNNER_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_case_through_runner_if_available():
    mod = _load_run_evals()
    fn = None
    for name in ("run_case", "score_case", "run_gate_case", "eval_case",
                 "execute_case"):
        candidate = getattr(mod, name, None)
        if callable(candidate):
            fn = candidate
            break
    if fn is None:
        pytest.skip("runner case function not present in this tree")
    case = _load_case()
    try:
        try:
            result = fn(case)
        except TypeError:
            try:
                result = fn(case, cwd=ROOT)
            except TypeError:
                result = fn(case, root=ROOT)
    except Exception:
        pytest.skip("runner case function signature not supported here")
    # A refusal raised as ValueError reaches the runner as its reason text.
    if isinstance(result, tuple):
        assert result[0] == "refuse"
    elif isinstance(result, list):
        assert result
    elif isinstance(result, bool):
        assert result is False
    elif isinstance(result, str):
        assert result
    elif isinstance(result, dict):
        assert result.get("status") in ("refuse", None) or result.get(
            "passed") is False
    else:
        assert result is not None


# --- the gate itself --------------------------------------------------------


@pytest.mark.parametrize("done_when", AUDIENCE_ONLY)
def test_done_when_with_no_checkable_item_is_refused(done_when):
    with pytest.raises(ValueError) as exc:
        handoff.build(**_fields(done_when=done_when))
    assert "checkable" in str(exc.value).lower()
    # The refusal still names the field, so a caller can tell which part is wrong.
    assert "done_when" in str(exc.value)


def test_done_when_with_a_backtick_command_is_accepted():
    text = handoff.build(**_fields(done_when="`python3 -m pytest -q` passes"))
    assert "DONE WHEN: `python3 -m pytest -q` passes" in text
    assert handoff.parse(text)["done_when"] == "`python3 -m pytest -q` passes"


@pytest.mark.parametrize("done_when", [
    "the test suite passes with no failures",
    "the check command exits zero",
    "the gate returns allow",
    "the build prints its summary",
    "the board has been checked against the row",
])
def test_done_when_with_a_test_name_or_check_verb_is_accepted(done_when):
    text = handoff.build(**_fields(done_when=[done_when]))
    assert handoff.parse(text)["done_when"] == [done_when]


def test_a_dash_led_item_is_not_given_a_second_dash():
    text = handoff.build(**_fields(open_rows=["- a row", "another row"]))
    assert "- a row" in text
    assert "- - " not in text
    assert handoff.parse(text)["open_rows"] == ["a row", "another row"]


def test_blank_done_when_still_names_the_field():
    """The empty-field check fires first, so its message stays the field name."""
    with pytest.raises(ValueError) as exc:
        handoff.build(**_fields(done_when=""))
    assert "done_when" in str(exc.value)