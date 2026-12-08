"""Edge-case tests for superleader.fleet_html.

Messy real input (empty boards, wrong types, unicode, huge numbers,
failing helpers) must never crash the renderer: a lead agent running
the kit on a new repository should always get a report back.
"""

import html as _html

import superleader.meter
from superleader import fleet_html

HEADINGS = (
    "Who works on what",
    "What waits on the lead",
    "Idle minutes",
    "Rows landed per hour",
)


def _assert_report(out):
    """Assert ``out`` is a full report string with all four sections."""
    assert isinstance(out, str)
    for heading in HEADINGS:
        assert heading in out


class _BadStr:
    """A value whose ``__str__`` raises, like a broken third-party object."""

    def __str__(self):
        raise RuntimeError("unprintable value")

    def __repr__(self):
        return "_BadStr()"


class _RaisingToDictProperty:
    """A report object whose ``to_dict`` descriptor raises on access."""

    def __init__(self):
        self.rows = [{"id": "r1", "assignee": "agent-x", "title": "t"}]

    @property
    def to_dict(self):
        raise RuntimeError("no dict today")


class _BadDictAttr:
    """A report object whose ``__dict__`` descriptor raises on access."""

    @property
    def __dict__(self):
        raise RuntimeError("no dict attribute")


class _BadItems(dict):
    """A mapping that raises when iterated, like a broken lazy mapping."""

    def items(self):
        raise RuntimeError("items unavailable")


def test_empty_and_missing_input():
    """Empty, missing and scalar reports render all sections as empty."""
    for report in (None, {}, [], (), "", 0, b"", {"rows": []}, {"rows": None}):
        _assert_report(fleet_html.render(report))


def test_wrong_type_sections_do_not_crash():
    """Sections given the wrong type render what they can, or stay empty."""
    report = {
        "assignments": "not-a-mapping",
        "lead_waits": 42,
        "idle_minutes": [("agent-a", 3)],
        "rows_landed_per_hour": {"agent-a": "soon"},
        "rows": [None, 42, "plain", [], {"id": "r1"}],
    }
    out = fleet_html.render(report)
    _assert_report(out)
    assert "<li>42</li>" in out
    assert "agent-a: 3 minutes" in out
    assert "agent-a: soon" in out
    # A present agent with no work still gets the placeholder text.
    out = fleet_html.render({"assignments": {"agent-a": None}})
    assert "<strong>agent-a</strong>: work" in out
    # Sets used to render as one blob such as "{'a', 'b'}"; each entry
    # now renders on its own. (Bug found: sets were treated as scalars.)
    out = fleet_html.render({
        "assignments": {"agent-a": {"work-y", "work-x"}},
        "lead_waits": {"wait-b", "wait-a"},
        "idle_minutes": {("agent-b", 3)},
    })
    _assert_report(out)
    assert "<li>wait-a</li>" in out
    assert "<li>wait-b</li>" in out
    assert "work-x" in out
    assert "work-y" in out
    assert "agent-b: 3 minutes" in out


def test_non_string_title():
    """Non-string titles are coerced instead of crashing the renderer.

    Bug found: ``title=123`` (or a list) raised AttributeError on
    ``.strip()``, and ``title=b"Hi"`` rendered literally as ``b'Hi'``.
    """
    out = fleet_html.render({}, title=123)
    assert "<title>123</title>" in out
    assert "<h1>123</h1>" in out
    out = fleet_html.render({}, title=0)
    assert "<title>0</title>" in out
    out = fleet_html.render({}, title=b"Bytes title")
    assert "<title>Bytes title</title>" in out
    out = fleet_html.render({}, title=["x"])
    _assert_report(out)
    assert _html.escape("['x']", quote=True) in out
    # An unprintable title, and empty or blank titles, use the default.
    for title in (_BadStr(), None, "", "   "):
        out = fleet_html.render({}, title=title)
        assert "<title>Fleet report</title>" in out
    # Aliases forward the same tolerant handling.
    assert fleet_html.render_html(None, title=123) == fleet_html.render(None, title=123)


def test_bytes_values_are_decoded():
    """Bytes values decode as UTF-8 instead of rendering as ``b'...'``.

    Bug found: a bytes assignee rendered as ``b'agent'`` in the report.
    """
    report = {"rows": [{"id": b"r1", "assignee": b"agent", "title": b"T"}]}
    out = fleet_html.render(report)
    assert "<strong>agent</strong>: r1 (T)" in out
    assert "b&#x27;agent" not in out
    out = fleet_html.render({"idle_minutes": {b"agent-a": 3}})
    assert "agent-a: 3 minutes" in out
    # Undecodable bytes are replaced, not raised on.
    out = fleet_html.render({"lead_waits": [b"\xff\xfe"]})
    _assert_report(out)
    assert chr(0xFFFD) in out  # replacement characters


def test_unprintable_values_do_not_crash():
    """Values whose ``__str__`` raises render as empty, never crash.

    Bug found: such a value in any section (work, idle, waits, landed,
    an agent, or a report key) propagated its RuntimeError out of render.
    """
    reports = (
        {"assignments": {"agent-a": _BadStr()}},
        {"assignments": {_BadStr(): ["r1"]}},
        {"lead_waits": [_BadStr()]},
        {"idle_minutes": {"agent-a": _BadStr()}},
        {"rows_landed_per_hour": {"agent-a": _BadStr()}},
        {_BadStr(): "x", "rows": []},
    )
    for report in reports:
        _assert_report(fleet_html.render(report))


def test_raising_to_dict_falls_back_to_attributes():
    """A failing ``to_dict`` falls back to attribute scraping.

    Bug found: a ``to_dict`` property that raised on access propagated,
    because only the call was inside the try block. A ``to_dict()`` that
    raises (injected here as an OSError, no real I/O) was already caught.
    """
    out = fleet_html.render(_RaisingToDictProperty())
    _assert_report(out)
    assert "agent-x" in out
    assert "r1" in out

    class RaisingCall:
        def __init__(self):
            self.rows = [{"id": "r2", "assignee": "agent-y"}]

        def to_dict(self):
            raise OSError("source unavailable")

    out = fleet_html.render(RaisingCall())
    _assert_report(out)
    assert "agent-y" in out


def test_object_with_raising_dict_attribute():
    """An object whose ``__dict__`` raises renders as an empty report.

    Bug found: accessing ``__dict__`` sat outside any try block, so a
    failing descriptor crashed the render.
    """
    _assert_report(fleet_html.render(_BadDictAttr()))


def test_one_bad_section_does_not_blank_the_report():
    """A section built from a broken mapping empties only that section.

    Bug found: a nested dict whose ``items()`` raises crashed the whole
    render, losing the sections that were fine.
    """
    report = {
        "assignments": {"agent-a": ["r1"]},
        "idle_minutes": _BadItems({"agent-a": 1}),
    }
    out = fleet_html.render(report)
    _assert_report(out)
    assert "<strong>agent-a</strong>: r1" in out
    _assert_report(fleet_html.render({"nested": _BadItems({"a": 1})}))


def test_cyclic_and_deeply_nested_input():
    """Cyclic and very deep structures render instead of RecursionError.

    Bug found: a self-referencing dict or list, or nesting past the
    interpreter recursion limit, crashed via ``_find``/``_work_text``.
    """
    cyclic = {}
    cyclic["self"] = cyclic
    _assert_report(fleet_html.render(cyclic))

    loop = []
    loop.append(loop)
    out = fleet_html.render({"assignments": {"agent-a": loop}})
    _assert_report(out)
    assert "<strong>agent-a</strong>: work" in out

    deep = {}
    current = deep
    for _ in range(1500):
        nxt = {}
        current["n"] = nxt
        current = nxt
    current["idle_minutes"] = {"agent-a": 5}
    _assert_report(fleet_html.render(deep))


def test_boundary_numeric_values():
    """Zero, negative, boolean, infinite and equal-timestamp values render."""
    out = fleet_html.render({"idle_minutes": {"agent-a": 0, "agent-b": -5}})
    assert "agent-a: 0 minutes" in out
    assert "agent-b: -5 minutes" in out
    out = fleet_html.render({"rows_landed_per_hour": 0})
    assert "<p>0</p>" in out
    out = fleet_html.render({"idle_minutes": {"agent-a": True}})
    assert "agent-a: True minutes" in out
    out = fleet_html.render({"idle_minutes": {"agent-a": ""}})
    assert "agent-a:  minutes" in out
    # All events at one timestamp: the span falls back to one hour.
    events = [{"t": 10, "kind": "row_done"}, {"t": 10, "kind": "row_done"}]
    out = fleet_html.render({"events": events})
    assert "<p>2</p>" in out
    out = fleet_html.render({"events": [{"t": 10, "kind": "row_done"}]})
    assert "<p>1</p>" in out
    # Infinity and NaN format plainly instead of crashing.
    out = fleet_html.render({
        "idle_minutes": {"agent-a": float("inf"), "agent-b": float("nan")},
        "rows_landed_per_hour": float("inf"),
    })
    assert "agent-a: inf minutes" in out
    assert "agent-b: nan minutes" in out
    assert "<p>inf</p>" in out


def test_huge_int_boundaries():
    """Ints past float range and past the int-to-string digit cap render.

    Bug found: ``format(10**5000, "g")`` raised OverflowError and
    ``str(10**5000)`` raised ValueError, crashing idle, landed and
    waits rendering. The exact decimal text is used instead.
    """
    huge = 10 ** 5000
    digits = "1" + "0" * 5000
    out = fleet_html.render({"idle_minutes": {"agent-a": huge}})
    assert digits in out
    out = fleet_html.render({"idle_minutes": {"agent-a": -huge}})
    assert "-" + digits in out
    out = fleet_html.render({"rows_landed_per_hour": huge})
    assert digits in out
    out = fleet_html.render({"lead_waits": [huge]})
    assert digits in out


def test_meter_failure_is_tolerated(monkeypatch):
    """An injected meter failure (fake OSError, no real I/O) is tolerated.

    The idle-from-events path imports the meter helper per render; its
    failure must leave a renderable report, not an exception.
    """

    def boom(events, now):
        raise OSError("meter unavailable")

    monkeypatch.setattr(superleader.meter, "idle_minutes", boom)
    report = {
        "events": [
            {"t": 0, "agent": "agent-a", "kind": "idle"},
            {"t": 120, "agent": "agent-a", "kind": "start"},
        ],
        "now": 200,
    }
    _assert_report(fleet_html.render(report))


def test_meter_bad_return_is_tolerated(monkeypatch):
    """A meter helper returning junk (unprintable keys, a non-mapping,
    or None) still leaves a renderable report."""
    events = [{"t": 0, "agent": "agent-a", "kind": "idle"}]
    monkeypatch.setattr(
        superleader.meter, "idle_minutes",
        lambda ev, now: {_BadStr(): _BadStr()},
    )
    _assert_report(fleet_html.render({"events": events, "now": 200}))
    monkeypatch.setattr(
        superleader.meter, "idle_minutes", lambda ev, now: 42,
    )
    _assert_report(fleet_html.render({"events": events, "now": 200}))
    monkeypatch.setattr(
        superleader.meter, "idle_minutes", lambda ev, now: None,
    )
    _assert_report(fleet_html.render({"events": events, "now": 200}))


def test_unicode_and_long_strings():
    """Unicode (including a lone surrogate) and very long strings survive."""
    report = {
        "assignments": {"agent-\U0001f600": ["\u4e2d\u6587 title"]},
        "lead_waits": ["\u00e9t\u00e9 \U0001f600"],
        "idle_minutes": {"\U0001f600": 1},
    }
    out = fleet_html.render(report)
    _assert_report(out)
    assert "agent-\U0001f600" in out
    assert "\u4e2d\u6587 title" in out
    assert "\u00e9t\u00e9 \U0001f600" in out
    assert "\U0001f600: 1 minutes" in out
    # A lone surrogate cannot be encoded, but the string itself is kept.
    out = fleet_html.render({"lead_waits": [chr(0xD800) + "x"]})
    _assert_report(out)
    assert chr(0xD800) + "x" in out
    long_text = "x" * 200000
    out = fleet_html.render({"lead_waits": [long_text]})
    assert long_text in out
    long_title = "t" * 10000
    out = fleet_html.render({}, title=long_title)
    assert "<title>" + long_title + "</title>" in out
    out = fleet_html.render({"lead_waits": ["\u00e9" * 5000]})
    assert "\u00e9" * 5000 in out


def test_windows_style_paths_are_preserved():
    """Windows-style relative paths keep their backslashes verbatim."""
    waits = [
        r"src\app\main.py",
        r"folder\sub\file.txt",
        "folder/sub/file.txt",
        "folder\\sub\\",
    ]
    report = {
        "assignments": {r"src\build.py": [r"tests\test_example.py"]},
        "lead_waits": waits,
    }
    out = fleet_html.render(report, title=r"folder\report.html")
    _assert_report(out)
    for path in waits:
        assert _html.escape(path, quote=True) in out
    assert r"src\build.py" in out
    assert r"tests\test_example.py" in out
    assert "<title>folder\\report.html</title>" in out
