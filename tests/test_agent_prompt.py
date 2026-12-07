"""Tests for superleader.agent_prompt.build_prompt.

The prompt builder is the shared path every headless adapter can use to turn
one board row (plus its brief) into the single prompt an agent receives, so
these tests pin the field order, the brief's CHECK line, and the single final
RESULT instruction.
"""

import copy
from types import SimpleNamespace

import pytest

from superleader.agent_prompt import build_prompt

CHECK_CMD = "python3 -m pytest -q tests/test_agent_prompt.py"
BRIEF = (
    "INTENT: Build the shared prompt builder for headless agents.\n"
    "CHECK: `" + CHECK_CMD + "`"
)


def _result_lines(prompt):
    """Return the lines of ``prompt`` that contain a RESULT marker."""
    return [line for line in prompt.splitlines() if "RESULT:" in line]


def test_mapping_row_id_title_body_then_brief():
    row = {
        "id": "t_261207090117e4a27f",
        "title": "Agent prompt from a row",
        "body": "Build one shared prompt from a row and its brief.",
    }

    prompt = build_prompt(row, BRIEF)

    assert "t_261207090117e4a27f" in prompt
    assert prompt.index("t_261207090117e4a27f") < prompt.index(row["title"])
    assert prompt.index(row["title"]) < prompt.index(row["body"])
    assert prompt.index(row["body"]) < prompt.index(BRIEF)
    assert prompt.index(row["body"]) < prompt.index(CHECK_CMD)


def test_brief_is_included_verbatim_with_check_command():
    row = {"id": "r1", "title": "Title", "body": "Body"}

    prompt = build_prompt(row, BRIEF)

    assert BRIEF in prompt
    assert CHECK_CMD in prompt


@pytest.mark.parametrize("alias", ["prompt", "message", "text"])
def test_prompt_alias_field_becomes_body_when_no_body(alias):
    row = {"id": "r2", "title": "Alias title", alias: "alias body text"}

    prompt = build_prompt(row)

    assert "alias body text" in prompt
    assert prompt.index("Alias title") < prompt.index("alias body text")


def test_body_wins_over_prompt_alias_when_both_present():
    row = {
        "id": "r3",
        "title": "Title",
        "body": "real body text",
        "prompt": "alias should not appear",
    }

    prompt = build_prompt(row)

    assert "real body text" in prompt
    assert "alias should not appear" not in prompt


def test_attribute_row():
    row = SimpleNamespace(id="r4", title="Attr title", body="Attr body")
    before = dict(vars(row))

    prompt = build_prompt(row, BRIEF)

    assert "r4" in prompt
    assert prompt.index("Attr title") < prompt.index("Attr body")
    assert CHECK_CMD in prompt
    assert vars(row) == before


def test_exactly_one_result_line_as_final_instruction():
    row = {"id": "r5", "title": "Title", "body": "Body"}

    prompt = build_prompt(row, BRIEF)

    lines = _result_lines(prompt)
    assert len(lines) == 1
    assert prompt.splitlines()[-1] == lines[0]
    assert "done" in lines[0]
    assert "blocked" in lines[0]
    assert "failed" in lines[0]


def test_final_instruction_present_without_brief():
    prompt = build_prompt({"id": "r6", "title": "Only title"})

    lines = _result_lines(prompt)
    assert len(lines) == 1
    assert prompt.splitlines()[-1] == lines[0]
    assert "CHECK" not in prompt


def test_input_row_is_not_mutated():
    row = {"id": "r7", "title": "Title", "body": "Body", "prompt": "unused"}
    before = copy.deepcopy(row)

    build_prompt(row, BRIEF)

    assert row == before


def test_empty_mapping_raises_value_error():
    with pytest.raises(ValueError):
        build_prompt({})


def test_none_row_raises_value_error():
    with pytest.raises(ValueError):
        build_prompt(None)


def test_row_with_only_whitespace_fields_raises_value_error():
    with pytest.raises(ValueError):
        build_prompt({"id": "  ", "title": "", "body": None, "prompt": " "})


def test_id_only_row_still_builds_a_prompt():
    prompt = build_prompt({"id": "r8"})

    assert "r8" in prompt
    assert len(_result_lines(prompt)) == 1
