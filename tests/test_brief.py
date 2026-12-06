from superleader import brief, brief_lint

LONG = ("word " * 11 + "`cmd`").strip()


def test_round_trip():
    text = brief.build(
        "Title",
        "intent " + LONG,
        ["open one " + LONG, "open two " + LONG],
        ["done one " + LONG, "done two " + LONG],
        "files " + LONG,
        "check " + LONG,
        if_time="time " + LONG,
    )
    d = brief.parse(text)
    assert d == {
        "title": "Title",
        "intent": "intent " + LONG,
        "open_rows": ["open one " + LONG, "open two " + LONG],
        "done": ["done one " + LONG, "done two " + LONG],
        "files": "files " + LONG,
        "check": "check " + LONG,
        "if_time": "time " + LONG,
    }


def test_part_order():
    text = brief.build(
        "Title",
        "intent " + LONG,
        ["open " + LONG],
        ["done one " + LONG, "done two " + LONG],
        "files " + LONG,
        "check " + LONG,
    )
    assert text.index("INTENT") < text.index("OPEN ROWS")
    assert text.index("OPEN ROWS") < text.index("DONE WHEN")
    assert text.index("DONE WHEN") < text.index("FILES")
    assert text.index("FILES") < text.index("CHECK")


def test_if_time_present_and_absent():
    present = brief.build(
        "Title",
        "intent " + LONG,
        "open " + LONG,
        ["done one " + LONG, "done two " + LONG],
        "files " + LONG,
        "check " + LONG,
        if_time="time " + LONG,
    )
    absent = brief.build(
        "Title",
        "intent " + LONG,
        "open " + LONG,
        ["done one " + LONG, "done two " + LONG],
        "files " + LONG,
        "check " + LONG,
    )
    assert "IF TIME:" in present
    assert "IF TIME" not in absent


def test_missing_parts_refused():
    for field in ("intent", "done", "files", "check"):
        kwargs = {
            "title": "Title",
            "intent": "intent " + LONG,
            "open_rows": "open " + LONG,
            "done": ["done one " + LONG, "done two " + LONG],
            "files": "files " + LONG,
            "check": "check " + LONG,
        }
        if field == "intent":
            kwargs["intent"] = ""
        elif field == "done":
            kwargs["done"] = []
        elif field == "files":
            kwargs["files"] = ""
        elif field == "check":
            kwargs["check"] = ""
        with __import__("pytest").raises(ValueError) as exc:
            brief.build(
                kwargs["title"],
                kwargs["intent"],
                kwargs["open_rows"],
                kwargs["done"],
                kwargs["files"],
                kwargs["check"],
            )
        assert field in str(exc.value).lower()


def test_lint_clean():
    text = brief.build(
        "Title",
        "intent " + LONG,
        ["open " + LONG],
        ["done one " + LONG, "done two " + LONG],
        "files " + LONG,
        "check " + LONG,
    )
    assert brief_lint.lint(text) == []


def test_parse_handwritten_extra_blanks_and_trailing_note():
    text = (
        "# Title\n"
        "\n"
        "INTENT: " + LONG + "\n"
        "\n"
        "OPEN ROWS:\n"
        "\n"
        "- open one " + LONG + "\n"
        "\n"
        "- open two " + LONG + "\n"
        "\n"
        "DONE WHEN:\n"
        "\n"
        "- done one " + LONG + "\n"
        "- done two " + LONG + "\n"
        "\n"
        "FILES: foo.py\n"
        "CHECK: pytest -q\n"
        "\n"
        "trailing note here\n"
    )
    d = brief.parse(text)
    assert d["title"] == "Title"
    assert d["done"] == ["done one " + LONG, "done two " + LONG]
    assert d["files"] == "foo.py"
    assert d["check"] == "pytest -q"
    assert d["if_time"] is None


def test_empty_list_round_trip():
    text = brief.build("Title", "intent " + LONG, [], ["done one " + LONG, "done two " + LONG], "files " + LONG, "check " + LONG)
    d = brief.parse(text)
    assert d["open_rows"] == []
