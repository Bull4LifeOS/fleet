import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_markdown


def _heading_lines(md):
    return [line for line in md.splitlines() if line.startswith("## ")]


def _section(md, heading):
    """Return the text between ``heading`` and the next heading."""
    rest = md.split(heading, 1)[1]
    return rest.split("## ", 1)[0]


def test_empty_and_missing_input_never_crashes():
    """Empty, missing, and scalar reports still render the four sections."""
    for report in (None, {}, [], "", 0, 123, object()):
        md = fleet_markdown.render(report)
        assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)
        assert "none" in md
    # An empty title simply omits the top-level heading line.
    md = fleet_markdown.render({}, title="")
    assert md.startswith("## Who works on what")
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)


def test_cyclic_report_does_not_crash():
    """Bug found: a self-referencing report or work list recursed forever."""
    cyclic = {}
    cyclic["self"] = cyclic
    md = fleet_markdown.render(cyclic)
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)

    loop = []
    loop.append(loop)
    md = fleet_markdown.render({"assignments": {"agent-a": loop}})
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)
    assert "- agent-a: work" in md


def test_deeply_nested_input_does_not_crash():
    """Bug found: nesting past the recursion limit raised RecursionError."""
    deep = {}
    cur = deep
    for _ in range(2000):
        cur["nested"] = {}
        cur = cur["nested"]
    md = fleet_markdown.render({"nested": deep})
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)

    deep_list = []
    cur = deep_list
    for _ in range(2000):
        nxt = []
        cur.append(nxt)
        cur = nxt
    md = fleet_markdown.render({"assignments": {"agent-a": deep_list}})
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)
    assert "- agent-a: work" in md


def test_wrong_types_do_not_crash():
    """Wrong-typed sections and non-string dict keys render headings.

    Bug found: blank wait entries rendered empty bullets instead of the
    section reading "none".
    """
    md = fleet_markdown.render({
        "assignments": 42,
        "lead_waits": ["", "   ", None],
        "idle_minutes": "soon",
        "rows_landed_per_hour": {"agent-a": [1, 2]},
        "rows": "notalist",
        123: "int key",
        None: "none key",
        ("tuple", 1): "tuple key",
    })
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)
    assert _section(md, "## What waits on the lead").strip() == "none"

    md = fleet_markdown.render({
        "assignments": None,
        "lead_waits": None,
        "idle_minutes": None,
        "rows_landed_per_hour": None,
    })
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)


def test_unicode_and_very_long_strings():
    """Unicode titles/agents and very long strings render verbatim."""
    agent = "agent-😀-\u30a8\u30fc\u30b8\u30a7\u30f3\u30c8"
    long_work = "row-\u00e9" * 20000
    md = fleet_markdown.render({
        "assignments": {agent: long_work},
        "lead_waits": [{"id": "row-9", "title": "combining e\u0301 \u05e9\u05dc\u05d5\u05dd"}],
    })
    assert agent in md
    assert long_work in md
    assert "combining e\u0301" in md
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)


def test_windows_style_paths_render_verbatim(tmp_path):
    """Windows-style paths (and a real temp-dir path) survive rendering."""
    win_path = r"D:\work\repo\board.md"
    md = fleet_markdown.render({
        "assignments": {"agent-a": win_path},
        "lead_waits": [r"D:\work/repo\sub\board.md"],
    })
    assert win_path in md
    assert r"D:\work/repo\sub\board.md" in md

    posix_path = str(tmp_path / "board.md")
    md = fleet_markdown.render({"assignments": {"agent-a": posix_path}})
    assert posix_path in md


def test_newlines_do_not_inject_fake_headings():
    """Bug found: embedded newlines created fake headings and bullets."""
    md = fleet_markdown.render(
        {
            "assignments": {"agent-a\n## Injected agent": "row-1\n## Injected heading\n- injected bullet"},
            "lead_waits": ["row-9\n## Injected wait"],
            "idle_minutes": {"agent-b\n## Injected idle": 3},
        },
        title="Fleet report\n## Injected title",
    )
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)
    assert md.startswith("# Fleet report ## Injected title")
    assert "row-1 ## Injected heading" in md
    assert not any(line.startswith("- injected bullet")
                   for line in md.splitlines())


def test_injected_failures_do_not_crash(monkeypatch):
    """Bug found: failures from helpers/objects escaped render().

    The idle-from-events fallback must survive the meter raising, and a
    report whose ``to_dict`` raises (including as a property) must fall
    back to its instance attributes.
    """
    from superleader import meter

    def _boom(events, now):
        raise OSError("injected failure")

    monkeypatch.setattr(meter, "idle_minutes", _boom)
    md = fleet_markdown.render({
        "events": [{"t": 0, "kind": "idle", "agent": "agent-a"}],
        "now": 600,
    })
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)

    class RaisingToDict:
        def __init__(self):
            self.rows = [{"id": "row-1", "assignee": "agent-a"}]

        def to_dict(self):
            raise RuntimeError("injected failure")

    md = fleet_markdown.render(RaisingToDict())
    assert "agent-a" in md
    assert "row-1" in md

    class RaisingProperty:
        def __init__(self):
            self.rows = [{"id": "row-2", "assignee": "agent-b"}]

        @property
        def to_dict(self):
            raise RuntimeError("injected failure")

    md = fleet_markdown.render(RaisingProperty())
    assert "agent-b" in md
    assert "row-2" in md

    class NonDictToDict:
        def __init__(self):
            self.rows = [{"id": "row-3", "assignee": "agent-c"}]

        def to_dict(self):
            return ["not", "a", "mapping"]

    md = fleet_markdown.render(NonDictToDict())
    assert "agent-c" in md
    assert "row-3" in md


def test_zero_ids_and_zero_values_are_preserved():
    """Bug found: ``or`` chains dropped a legitimate ``0`` id/agent."""
    md = fleet_markdown.render({
        "assignments": [{"agent": 0, "id": 0, "title": "zero row"}],
    })
    assert "- 0: 0" in md

    md = fleet_markdown.render({
        "rows": [{"id": 0, "title": "zero title", "assignee": 0}],
    })
    assert "- 0: 0 (zero title)" in md

    md = fleet_markdown.render({
        "idle_minutes": {"agent-a": 0},
        "rows_landed_per_hour": 0,
    })
    assert "- agent-a: 0 minutes" in md
    assert _section(md, "## Rows landed per hour").strip() == "0"


def test_nan_inf_and_bool_timestamps_do_not_poison_rate():
    """Bug found: NaN/inf/bool timestamps made the landed rate render nan."""
    md = fleet_markdown.render({
        "events": [
            {"kind": "row_done", "t": 0},
            {"kind": "row_done", "t": 3600},
            {"kind": "row_done", "t": float("nan")},
            {"kind": "row_done", "t": float("inf")},
            {"kind": "row_done", "t": True},
            {"kind": "row_done", "t": "soon"},
        ],
    })
    assert "nan" not in md
    # Six row_done events over the one valid hour span (0..3600).
    assert _section(md, "## Rows landed per hour").strip() == "6"

    md = fleet_markdown.render({
        "events": [{"t": 0, "kind": "idle", "agent": "agent-a"}],
        "now": float("nan"),
    })
    assert "nan" not in md
    assert "- agent-a: 0 minutes" in md


def test_bytes_and_control_characters_render_cleanly():
    """Bug found: bytes showed their repr and control chars leaked through."""
    md = fleet_markdown.render({
        "assignments": {"agent-a": b"row-9"},
        "lead_waits": [b"row-8\x00bad"],
        "idle_minutes": {"agent-a": b"5"},
    })
    assert "row-9" in md
    assert "b'row-9'" not in md
    assert "\x00" not in md
    assert "row-8 bad" in md
    assert "- agent-a: 5 minutes" in md


def test_unprintable_values_do_not_crash():
    """Bug found: a value whose __str__ raises crashed render()."""

    class Unprintable:
        def __str__(self):
            raise RuntimeError("cannot print this")

    md = fleet_markdown.render({
        Unprintable(): 1,
        "assignments": {Unprintable(): "row-1"},
        "idle_minutes": {"agent-a": Unprintable()},
        "rows_landed_per_hour": Unprintable(),
    }, title=Unprintable())
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)
    assert "<unprintable>" in md


def test_set_values_render_sorted():
    """Bug found: sets rendered as one unsorted set-repr line."""
    md = fleet_markdown.render({"lead_waits": {"b-row", "a-row", "c-row"}})
    assert "- a-row" in md
    assert md.index("- a-row") < md.index("- b-row") < md.index("- c-row")
    assert "{" not in md

    md = fleet_markdown.render({"rows_landed_per_hour": {"b", "a"}})
    assert md.index("- a") < md.index("- b")


def test_none_value_does_not_shadow_nested_value():
    """Bug found: a top-level None hid a real value nested one level down."""
    md = fleet_markdown.render({
        "assignments": None,
        "inner": {"assignments": {"agent-a": "row-1"}},
    })
    assert "- agent-a: row-1" in md

    md = fleet_markdown.render({
        "idle_minutes": None,
        "inner": {"idle_minutes": {"agent-a": 7}},
    })
    assert "- agent-a: 7 minutes" in md


def test_boundary_numbers_render():
    """Boundary numbers (negative, huge, fractional) format without error."""
    md = fleet_markdown.render({
        "idle_minutes": {
            "agent-a": -5,
            "agent-b": 10 ** 30,
            "agent-c": 2.5,
            "agent-d": -0.0,
        },
    })
    assert "- agent-a: -5 minutes" in md
    assert "- agent-b: 1e+30 minutes" in md
    assert "- agent-c: 2.5 minutes" in md
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)


def test_aliases_and_title_edge_values():
    """Aliases match render(), and odd title values follow the old rules."""
    report = {"assignments": {"agent-a": "row-1"}}
    expected = fleet_markdown.render(report)
    assert fleet_markdown.render_markdown(report) == expected
    assert fleet_markdown.markdown(report) == expected
    assert fleet_markdown.to_markdown(report) == expected
    assert fleet_markdown.render_report(report) == expected
    assert fleet_markdown.render_md(report) == expected
    assert fleet_markdown.to_md(report) == expected
    assert fleet_markdown.md(report) == expected

    assert fleet_markdown.render(report, "Custom title").startswith("# Custom title")
    assert fleet_markdown.render(report, title=None).startswith("## Who works on what")
    assert fleet_markdown.render(report, title=123).startswith("# 123")
