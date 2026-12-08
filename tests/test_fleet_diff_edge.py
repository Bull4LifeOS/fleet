"""Edge-case tests for ``superleader.fleet_diff`` on messy real-world input.

These pin how the public ``diff`` / ``render`` functions treat empty and
missing reports, wrong types, unicode and very long strings, Windows-style
path ids, boundary values, and injected I/O failures (the module is pure:
no file, subprocess or network call exists to fail, which one test pins by
patching those entry points to raise). Tests that found a bug in the
original module say so in their docstring; the rest pin behaviour that
already worked so a refactor cannot silently change it.
"""

import os
import subprocess  # noqa: F401  (patched below; ensures the name exists)
import sys
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_diff


def _empty():
    return {
        "new_rows": [],
        "gone_rows": [],
        "new_lead_waits": [],
        "cleared_lead_waits": [],
        "newly_landed": [],
        "idle_delta": {},
    }


class _BadFloat:
    """A numeric-looking value whose ``float()`` conversion always fails."""

    def __float__(self):
        raise RuntimeError("injected float failure")

    def __str__(self):
        return "bad-float"


class _BadStr:
    """A value that cannot be stringified at all."""

    def __str__(self):
        raise RuntimeError("injected str failure")

    __repr__ = __str__


class _BadIter:
    """An iterable whose iteration always fails."""

    def __iter__(self):
        raise RuntimeError("injected iteration failure")


def test_empty_and_missing_input_gives_empty_diff():
    """Empty, None and all-missing-field reports diff to nothing."""
    assert fleet_diff.diff(None, None) == _empty()
    assert fleet_diff.diff({}, {}) == _empty()
    assert fleet_diff.diff([], []) == _empty()
    missing = {"rows": None, "idle_minutes": None, "lead_wait_ids": None,
               "lead_waits": None, "ready_waiting": None}
    assert fleet_diff.diff(missing, {}) == _empty()
    assert fleet_diff.diff({}, missing) == _empty()
    for bad in (None, "", [], {}, 0, {"new_rows": None, "idle_delta": None}):
        assert fleet_diff.render(bad) == "- No changes"


def test_wrong_type_top_level_reports_do_not_crash():
    """Scalar/text top-level reports are treated as empty, rows still diff."""
    for bad in ("r1", 123, 4.5, True):
        assert fleet_diff.diff(bad, bad) == _empty()
    result = fleet_diff.diff(None, {"rows": [{"id": "r1"}]})
    assert result["new_rows"] == ["r1"]
    result = fleet_diff.diff({"rows": [{"id": "r1"}]}, 123)
    assert result["gone_rows"] == ["r1"]
    assert fleet_diff.render("r1") == "- No changes"
    assert fleet_diff.render(123) == "- No changes"


def test_wrong_type_row_elements_are_tolerated():
    """Rows without a usable id are skipped; scalar/str ids are kept."""
    after = {"rows": [
        None,
        42,
        "r1",
        {"status": "open"},              # no id key at all
        {"id": None},                    # id present but None
        {"id": ["unhashable"]},          # unhashable id
        ["nested", "list"],              # a list as a row
        {"id": "r2", "status": "done"},
    ]}
    result = fleet_diff.diff({}, after)
    # Mixed int/str ids fall back to a deterministic type-then-text sort.
    assert result["new_rows"] == [42, "r1", "r2"]
    assert result["newly_landed"] == ["r2"]
    assert result["gone_rows"] == []


def test_scalar_and_single_row_shapes_for_rows():
    """A bare string/int/dict in ``rows`` is one row, not a crash or a scan."""
    assert fleet_diff.diff({}, {"rows": "r1"})["new_rows"] == ["r1"]
    single = fleet_diff.diff({}, {"rows": {"id": "r1", "status": "done"}})
    assert single["new_rows"] == ["r1"]
    assert single["newly_landed"] == ["r1"]
    assert fleet_diff.diff({}, {"rows": 123})["new_rows"] == [123]
    assert fleet_diff.diff({}, {"rows": None}) == _empty()
    assert fleet_diff.diff({}, {"rows": [["unhashable"]]}) == _empty()


def test_lead_wait_wrong_types_string_dict_unhashable_and_none_fallback():
    """Bare-string/dict waits are single ids; unhashable entries are dropped."""
    before = {"lead_wait_ids": "r1"}
    after = {"lead_wait_ids": ["r2", "r2", ["unhashable"], {"id": "r3"}, None,
                               {"status": "open"}]}
    result = fleet_diff.diff(before, after)
    assert result["new_lead_waits"] == ["r2", "r3"]
    assert result["cleared_lead_waits"] == ["r1"]

    # A single wait row dict works too.
    result = fleet_diff.diff({"lead_waits": {"id": "r1"}},
                              {"lead_waits": {"id": "r2"}})
    assert result["new_lead_waits"] == ["r2"]
    assert result["cleared_lead_waits"] == ["r1"]

    # lead_wait_ids=None falls back to lead_waits, but an empty list wins.
    result = fleet_diff.diff(
        {"lead_wait_ids": None, "lead_waits": [{"id": "r1"}]},
        {"lead_wait_ids": None, "lead_waits": [{"id": "r2"}]},
    )
    assert result["new_lead_waits"] == ["r2"]
    assert result["cleared_lead_waits"] == ["r1"]
    result = fleet_diff.diff(
        {"lead_wait_ids": [], "lead_waits": [{"id": "r9"}]},
        {"lead_waits": [{"id": "r9"}]},
    )
    assert result["new_lead_waits"] == ["r9"]
    assert result["cleared_lead_waits"] == []


def test_idle_wrong_types_coerce_to_zero_and_string_numbers_parse():
    """Unusable idle values count as 0 minutes; numeric strings count fully."""
    before = {"idle_minutes": {
        "a": "10", "b": "bad", "c": None, "d": True, "e": [], "f": {},
        "g": float("nan"), "h": float("inf"), "i": 10 ** 400, "j": 1 + 2j,
    }}
    after = {"idle_minutes": {
        "a": "15.5", "b": 5, "c": 5, "d": 5, "e": 5, "f": 5,
        "g": 5, "h": 5, "i": 5, "j": 5,
    }}
    result = fleet_diff.diff(before, after)
    assert result["idle_delta"] == {
        "a": 5.5, "b": 5, "c": 5, "d": 5, "e": 5,
        "f": 5, "g": 5, "h": 5, "i": 5, "j": 5,
    }
    assert list(result["idle_delta"]) == list("abcdefghij")


def test_idle_boundary_values_zero_fractional_and_negative():
    """Zero/negative-zero moves are omitted; fractions and drops are exact."""
    before = {"idle_minutes": {"a": 0, "b": -5, "c": 2.5, "d": -0.0}}
    after = {"idle_minutes": {"a": 0, "b": 5, "c": 2.5, "d": 0.0, "e": 0}}
    assert fleet_diff.diff(before, after)["idle_delta"] == {"b": 10}
    assert fleet_diff.diff({"idle_minutes": {"a": 1.25}},
                            {"idle_minutes": {"a": 1.75}})["idle_delta"] == {"a": 0.5}
    assert fleet_diff.diff({"idle_minutes": {"a": 10}},
                            {"idle_minutes": {"a": 4}})["idle_delta"] == {"a": -6}


def test_idle_overflow_delta_stays_finite():
    """Bug found by this test: 1e308 minus -1e308 overflowed to ``inf``.

    The module already coerces every idle input to a finite float, so the
    delta must stay finite too; it is clamped to the largest finite float,
    keeping its sign instead of leaking ``inf`` into reports and rendering.
    """
    import math

    result = fleet_diff.diff(
        {"idle_minutes": {"a": -1e308, "b": 1e308}},
        {"idle_minutes": {"a": 1e308, "b": -1e308}},
    )
    delta = result["idle_delta"]
    assert math.isfinite(float(delta["a"]))
    assert math.isfinite(float(delta["b"]))
    assert delta["a"] == int(sys.float_info.max)
    assert delta["b"] == -int(sys.float_info.max)
    text = fleet_diff.render(result)
    assert "inf" not in text
    assert "minutes" in text


def test_status_none_or_empty_falls_through_to_state_alias():
    """Bug found by this test: a None/blank ``status`` masked a landed ``state``.

    ``_row_id`` already falls through when an id key is None; status did
    not, so ``{"status": None, "state": "done"}`` was silently not landed.
    """
    before = {"rows": [{"id": "r1", "status": "open"},
                       {"id": "r2", "status": "open"},
                       {"id": "r3", "status": "open"}]}
    after = {"rows": [
        {"id": "r1", "status": None, "state": "done"},
        {"id": "r2", "status": "", "state": "merged"},
        {"id": "r3", "status": "   ", "state": "closed"},
        {"id": "r4", "status": None},
        {"id": "r5", "status": "", "state": "open"},
    ]}
    result = fleet_diff.diff(before, after)
    assert result["newly_landed"] == ["r1", "r2", "r3"]


def test_status_bytes_decode_and_weird_status_values_do_not_crash():
    """Bug found by this test: bytes statuses were read as ``\"b'done'\"``.

    ``b\"done\"`` now decodes like text. Non-text statuses (list, int, a
    self-referential dict) simply are not landed and must not crash.
    """
    cyclic = {"id": "r6"}
    cyclic["status"] = cyclic
    after = {"rows": [
        {"id": "r1", "status": b"done"},
        {"id": "r2", "status": b" Done "},
        {"id": "r3", "status": ["done"]},
        {"id": "r4", "status": 123},
        {"id": "r5", "status": {"state": "done"}},
        cyclic,
    ]}
    result = fleet_diff.diff({}, after)
    assert result["new_rows"] == ["r1", "r2", "r3", "r4", "r5", "r6"]
    assert result["newly_landed"] == ["r1", "r2"]


def test_unprintable_and_bad_float_values_do_not_crash():
    """Bug found by this test: values whose str()/float() raise crashed diff.

    A value that cannot be converted or printed must degrade to the same
    "unusable" treatment as any other bad type, never abort a wake loop.
    """
    bad_float = _BadFloat()
    bad_str = _BadStr()

    result = fleet_diff.diff({"idle_minutes": {"a": bad_float}},
                              {"idle_minutes": {"a": 5}})
    assert result["idle_delta"] == {"a": 5}

    result = fleet_diff.diff(
        {"rows": [{"id": "r1", "status": "open"}]},
        {"rows": [{"id": "r1", "status": bad_str, "state": "done"}]},
    )
    assert result["newly_landed"] == ["r1"]

    assert fleet_diff.render({"new_rows": [bad_str]}) == "- New rows: <unprintable>"
    mixed = fleet_diff.render({"new_rows": [bad_str, "r1"]})
    assert mixed.startswith("- New rows:")
    assert "<unprintable>" in mixed and "r1" in mixed
    assert fleet_diff.render({"idle_delta": {"a": bad_float}}) == \
        "- Idle delta: a bad-float minutes"
    assert fleet_diff.render({"idle_delta": {bad_str: 5}}) == \
        "- Idle delta: <unprintable> +5 minutes"

    out = fleet_diff.diff({}, {"rows": [{"id": bad_str}]})
    assert len(out["new_rows"]) == 1
    assert out["new_rows"][0] is bad_str
    assert fleet_diff.render(out) == "- New rows: <unprintable>"


def test_generators_and_other_iterables_are_materialised():
    """Bug found by this test: generator/range rows leaked as opaque objects.

    ``rows`` (and waits, and render groups) may be any iterable; generators
    are consumed once into a list instead of appearing in the output with a
    memory-address repr. An iterator that raises is treated as empty.
    """
    result = fleet_diff.diff({}, {"rows": (r for r in [{"id": "r2"},
                                                       {"id": "r1"}])})
    assert result["new_rows"] == ["r1", "r2"]
    assert fleet_diff.diff({}, {"rows": range(2)})["new_rows"] == [0, 1]
    result = fleet_diff.diff({"lead_wait_ids": (x for x in ["r1"])},
                              {"lead_wait_ids": iter(["r2"])})
    assert result["new_lead_waits"] == ["r2"]
    assert result["cleared_lead_waits"] == ["r1"]
    result = fleet_diff.diff((r for r in [{"id": "r1"}]), [])
    assert result["gone_rows"] == ["r1"]
    assert fleet_diff.render({"new_rows": (x for x in ["r2", "r1"])}) == \
        "- New rows: r1, r2"

    assert fleet_diff.diff({}, {"rows": _BadIter()}) == _empty()
    assert fleet_diff.diff({"lead_wait_ids": _BadIter()}, {}) == _empty()
    assert fleet_diff.render({"new_rows": _BadIter()}) == "- No changes"


def test_render_wrong_types_and_non_dict_input():
    """Hand-made diff dicts with wrong-typed groups render tolerantly."""
    for bad in (None, "text", 123, [], 4.5, True):
        assert fleet_diff.render(bad) == "- No changes"
    assert fleet_diff.render({"new_rows": "r1"}) == "- New rows: r1"
    assert fleet_diff.render({"new_rows": 123}) == "- New rows: 123"
    assert fleet_diff.render({"new_rows": None}) == "- No changes"
    assert fleet_diff.render({"new_rows": {"id": "r1"}}) == "- New rows: r1"
    assert fleet_diff.render({"new_rows": [b"r1"]}) == "- New rows: b'r1'"
    assert fleet_diff.render({"idle_delta": "nope"}) == "- No changes"
    assert fleet_diff.render({"idle_delta": {"a": "bad"}}) == \
        "- Idle delta: a bad minutes"
    assert fleet_diff.render(
        {"idle_delta": {"a": float("inf"), "b": float("nan")}}) == \
        "- Idle delta: a inf minutes, b nan minutes"
    assert fleet_diff.render({"idle_delta": {"a": 0}}) == \
        "- Idle delta: a +0 minutes"


def test_render_control_characters_stay_on_one_line():
    """Bug found by this test: newlines in ids forged extra markdown bullets.

    Rendering promises one bullet per group. Control characters (newline,
    CR, tab, NUL, DEL) in ids/agents become spaces, so a hostile or messy
    id can never split a bullet or inject a fake one. Ids are returned
    verbatim by ``diff``; only the display sanitises them.
    """
    text = fleet_diff.render({
        "new_rows": ["r1\n- Pwned: x", "r2\r\nr3", "r\x00x", "ok\tid", "a\x7fb"],
        "idle_delta": {"a\nb": 5},
    })
    lines = text.splitlines()
    assert lines and all(line.startswith("- ") for line in lines)
    assert "\n- Pwned" not in text
    assert "\x00" not in text
    assert "\x7f" not in text
    assert "\t" not in text
    assert text == ("- New rows: a b, ok id, r x, r1 - Pwned: x, r2  r3\n"
                    "- Idle delta: a b +5 minutes")


def test_unicode_and_very_long_strings_are_preserved():
    """Unicode ids/agents (incl. combining marks) and long ids survive intact."""
    long_id = "r-" + "é" * 5000 + "-😀-end"
    after = {
        "rows": [
            {"id": "café-😀", "status": "open"},
            {"id": "é", "status": "open"},       # e + combining acute
            {"id": "é", "status": "open"},        # precomposed e-acute: distinct
            {"id": long_id, "status": " \u2003DONE\u00a0"},
        ],
        "idle_minutes": {"agenté": 30},
    }
    result = fleet_diff.diff({"idle_minutes": {"agenté": 10}}, after)
    assert set(result["new_rows"]) == {"café-😀", "é", "é", long_id}
    assert len(result["new_rows"]) == 4
    assert result["newly_landed"] == [long_id]
    assert result["idle_delta"] == {"agenté": 20}
    text = fleet_diff.render(result)
    assert long_id in text
    assert "café-😀" in text
    assert "agenté +20 minutes" in text


def test_windows_style_path_ids_are_preserved_verbatim():
    """Backslash/UNC path ids pass through diff and render unmangled."""
    p1 = r"C:\repo\boards\t_1"
    p2 = "D:\\boards\\café\\row-2"
    p3 = r"\\server\share\row-3"
    after = {"rows": [{"id": p3}, {"id": p1}, {"id": p2}]}
    result = fleet_diff.diff({}, after)
    assert result["new_rows"] == [p1, p2, p3]
    text = fleet_diff.render(result)
    for path in (p1, p2, p3):
        assert path in text
    result = fleet_diff.diff({"lead_wait_ids": [p1]},
                              {"lead_wait_ids": [p2]})
    assert result["new_lead_waits"] == [p2]
    assert result["cleared_lead_waits"] == [p1]


def test_no_io_subprocess_or_network_calls_are_made():
    """Injected failures of every I/O entry point cannot affect diff/render.

    The module is pure functions over plain dicts: it makes no file,
    subprocess or network call, so patching ``open``, sockets, urlopen and
    subprocess entry points to raise must leave both public functions
    working exactly as normal.
    """
    def boom(*args, **kwargs):
        raise OSError("injected failure")

    before = {"rows": [{"id": "r1", "status": "open"}],
              "idle_minutes": {"a": 10}}
    after = {"rows": [{"id": "r2", "status": "done"}],
             "idle_minutes": {"a": 15}}
    with patch("builtins.open", boom), \
            patch("socket.socket", boom), \
            patch("urllib.request.urlopen", boom), \
            patch("subprocess.run", boom), \
            patch("subprocess.Popen", boom), \
            patch("os.system", boom):
        rendered = fleet_diff.render(fleet_diff.diff(before, after))
    assert rendered == (
        "- New rows: r2\n"
        "- Gone rows: r1\n"
        "- Newly landed: r2\n"
        "- Idle delta: a +5 minutes"
    )


def test_duplicate_rows_later_wins_and_boundary_ids():
    """A repeated id's later row supersedes; ids 0 and '' are real ids."""
    result = fleet_diff.diff(
        {"rows": [{"id": "r1", "status": "open"}]},
        {"rows": [{"id": "r1", "status": "done"},
                  {"id": "r1", "status": "open"}]},
    )
    assert result["newly_landed"] == []
    result = fleet_diff.diff(
        {"rows": [{"id": "r1", "status": "open"}]},
        {"rows": [{"id": "r1", "status": "open"},
                  {"id": "r1", "status": "done"}]},
    )
    assert result["newly_landed"] == ["r1"]

    assert fleet_diff.diff([], [{"id": 0}, {"id": ""}])["new_rows"] == [0, ""]
    result = fleet_diff.diff([{"id": 0}], [{"id": ""}])
    assert result["new_rows"] == [""]
    assert result["gone_rows"] == [0]


def test_mixed_type_ids_sort_deterministically_regardless_of_order():
    """Mixed int/float/str ids sort by (type name, text) from any input order."""
    ids = [2, "a", 1.5, 10, "b", 1]
    expected = [1.5, 1, 10, 2, "a", "b"]  # float < int < str; ints by text
    forward = fleet_diff.diff({}, {"rows": [{"id": i} for i in ids]})
    backward = fleet_diff.diff({}, {"rows": [{"id": i} for i in reversed(ids)]})
    assert forward["new_rows"] == expected
    assert backward["new_rows"] == expected
    assert fleet_diff.render(forward) == fleet_diff.render(backward)
