from superleader import brief_lint, handoff

import pytest

LONG = ("word " * 11 + "`cmd`").strip()


def test_build_lints_clean_for_non_empty_fields():
    text = handoff.build(
        "intent " + LONG,
        "open " + LONG,
        "done " + LONG,
        "files " + LONG,
        "check " + LONG,
    )
    assert brief_lint.lint(text) == []


def test_build_renders_lists_and_empty_list_none():
    text = handoff.build(
        "intent " + LONG,
        ["row one " + LONG, "row two " + LONG],
        ["done a " + LONG, "done b " + LONG],
        "files " + LONG,
        "check " + LONG,
    )
    assert "- row one " + LONG in text
    assert "- row two " + LONG in text
    text2 = handoff.build("intent " + LONG, [], "done " + LONG, "files " + LONG, "check " + LONG)
    assert "none" in text2


def test_build_raises_valueerror_naming_field():
    for field in ("intent", "done_when", "files", "check"):
        kwargs = {
            "intent": "intent " + LONG,
            "open_rows": "open " + LONG,
            "done_when": "done " + LONG,
            "files": "files " + LONG,
            "check": "check " + LONG,
        }
        if field == "intent":
            kwargs["intent"] = ""
        elif field == "done_when":
            kwargs["done_when"] = ""
        elif field == "files":
            kwargs["files"] = ""
        elif field == "check":
            kwargs["check"] = ""
        with pytest.raises(ValueError) as exc:
            handoff.build(**kwargs)
        assert field in str(exc.value)


def test_parse_roundtrips_build_output():
    text = handoff.build(
        "intent " + LONG,
        ["row one " + LONG, "row two " + LONG],
        "done " + LONG,
        "files " + LONG,
        "check " + LONG,
        title="A title",
    )
    d = handoff.parse(text)
    assert d["intent"] == "intent " + LONG
    assert d["open_rows"] == ["row one " + LONG, "row two " + LONG]
    assert d["done_when"] == "done " + LONG
    assert d["files"] == "files " + LONG
    assert d["check"] == "check " + LONG


def test_parse_empty_list_roundtrip():
    text = handoff.build("intent " + LONG, [], "done " + LONG, "files " + LONG, "check " + LONG)
    d = handoff.parse(text)
    assert d["open_rows"] == []


def test_title_rendered():
    text = handoff.build("intent " + LONG, "open " + LONG, "done " + LONG, "files " + LONG, "check " + LONG, title="T")
    assert text.startswith("# T")
