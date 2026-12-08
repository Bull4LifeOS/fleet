"""Edge-case tests for superleader.retro, which ranks a retro's repeated faults.

A retro's records are collected by hand or exported by a user as JSON, so this
file pins what the ranker does with the input that never reaches the clean
path: no records at all, records that are not records, junk types in every
field, unicode and very long rule names, Windows paths, minutes that are not
finite numbers, bad limits for top(), a records feed that fails part-way, and
faked failures of the open, socket and subprocess calls the module never makes
(it makes no I/O, subprocess or network call, and the I/O that feeds it belongs
to its caller). A test whose docstring names a bug is a test that found one.
"""

import builtins
import types

from superleader import cli
from superleader import retro


def _records():
    """four clean records, one per rule, minutes 4 3 2 1."""
    return [
        {"rule": "a", "minutes_lost": 4, "ignored": False, "check": ""},
        {"rule": "b", "minutes_lost": 3, "ignored": False, "check": ""},
        {"rule": "c", "minutes_lost": 2, "ignored": False, "check": ""},
        {"rule": "d", "minutes_lost": 1, "ignored": False, "check": ""},
    ]


def test_candidate_shape_is_exactly_the_four_public_keys():
    c = retro.candidates([{"rule": "a", "minutes_lost": 1}])
    assert len(c) == 1
    assert set(c[0]) == {"rule", "minutes", "count", "action"}
    assert c[0] == {"rule": "a", "minutes": 1.0, "count": 1, "action": "check"}


def test_empty_and_missing_records_rank_to_nothing():
    """BUG: a records feed of a bare number, a string or junk raised TypeError."""
    for empty in (None, [], (), {}, "", "  ", b"", 0, 5, 5.5, True, object(),
                  complex(1, 2), set()):
        assert retro.candidates(empty) == []
        assert retro.top(empty) == []
        assert retro.top(empty, None) == []


def test_a_string_feed_is_not_a_list_of_records():
    """BUG: "not records" produced one unruled group per character."""
    assert retro.candidates("not records") == []
    assert retro.top("not records") == []
    assert retro.candidates(b"\x00\x01") == []


def test_a_single_record_dict_is_ranked_as_one_record():
    """BUG: a dict holding one record was iterated by key, so its rule and
    minutes were lost and an unruled zero-minute group came back."""
    record = {"rule": "a", "minutes_lost": 3, "ignored": False, "check": "lint"}
    c = retro.candidates(record)
    assert c == [{"rule": "a", "minutes": 3.0, "count": 1, "action": "pointer"}]


def test_rows_that_are_not_records_collapse_into_one_unruled_group():
    # Existing behaviour: junk rows are not records, but they still count once
    # as unruled records rather than vanishing.
    records = [None, 5, "x", [], (), {"rule": None}]
    c = retro.candidates(records)
    assert c == [{"rule": None, "minutes": 0.0, "count": 6, "action": "check"}]


def test_unhashable_rule_values_group_by_value_instead_of_crashing():
    """BUG: a rule that came from JSON as a list or an object is unhashable, so
    grouping raised TypeError and the ranker died on a plausible input."""
    records = [
        {"rule": ["a"], "minutes_lost": 2, "ignored": False, "check": ""},
        {"rule": ["a"], "minutes_lost": 3, "ignored": False, "check": ""},
        {"rule": {"k": 1}, "minutes_lost": 7, "ignored": True, "check": ""},
    ]
    c = retro.candidates(records)
    assert len(c) == 2
    assert c[0]["rule"] == {"k": 1} and c[0]["minutes"] == 7.0
    assert c[0]["count"] == 1 and c[0]["action"] == "hook"
    assert c[1]["rule"] == ["a"] and c[1]["minutes"] == 5.0
    assert c[1]["count"] == 2 and c[1]["action"] == "check"


def test_read_only_mapping_rows_are_records_too():
    """BUG: a Mapping that is not a dict (a read-only row) was dropped, so its
    rule, minutes and count vanished."""
    row = types.MappingProxyType(
        {"rule": "a", "minutes_lost": 3, "ignored": False, "check": "lint"})
    assert retro.candidates([row]) == [
        {"rule": "a", "minutes": 3.0, "count": 1, "action": "pointer"}]


def test_non_finite_minutes_count_as_zero_not_as_a_poisoned_total():
    """BUG: 'nan' and 'inf' coerced to nan and inf, so a group total stopped
    being a number and the ranking order stopped meaning anything."""
    minutes = ["nan", "inf", "-inf", float("nan"), float("inf"), "-1e400", 1e400]
    c = retro.candidates([{"rule": "a", "minutes_lost": m} for m in minutes])
    assert len(c) == 1
    assert c[0]["minutes"] == 0.0 and c[0]["count"] == len(minutes)


def test_one_non_finite_row_does_not_poison_its_group_total():
    """BUG: a single nan row turned its whole group's total into nan."""
    records = [
        {"rule": "a", "minutes_lost": 4, "ignored": False, "check": ""},
        {"rule": "a", "minutes_lost": "nan", "ignored": False, "check": ""},
        {"rule": "b", "minutes_lost": 3, "ignored": False, "check": ""},
    ]
    assert [g["rule"] for g in retro.candidates(records)] == ["a", "b"]
    assert retro.candidates(records)[0]["minutes"] == 4.0


def test_minutes_values_are_coerced_from_strings_and_objects():
    records = [
        {"rule": "a", "minutes_lost": "  7  "},
        {"rule": "a", "minutes_lost": "1e1"},
        {"rule": "a", "minutes_lost": 2},
        {"rule": "a", "minutes_lost": None},
        {"rule": "a", "minutes_lost": "0"},
        {"rule": "a"},
    ]
    c = retro.candidates(records)
    assert c[0]["minutes"] == 19.0 and c[0]["count"] == 6


def test_minutes_that_cannot_be_coerced_count_as_zero():
    """BUG: a minutes value of nan or inf coerced to a float instead of
    counting as zero lost minutes."""
    text_minutes = {"": 0.0, "   ": 0.0, "abc": 0.0, "5min": 0.0, "1,5": 0.0,
                    "None": 0.0, "0x10": 0.0, "nan": 0.0, "inf": 0.0}
    for text, want in text_minutes.items():
        c = retro.candidates([{"rule": "a", "minutes_lost": text}])
        assert c[0]["minutes"] == want, text
    for junk in ([], {}, (), object(), 0, False):
        c = retro.candidates([{"rule": "a", "minutes_lost": junk}])
        assert c[0]["minutes"] == 0.0, junk
    # A bool is its number, and a byte string of a number still coerces.
    assert retro.candidates([{"rule": "a", "minutes_lost": True}])[0][
        "minutes"] == 1.0
    assert retro.candidates([{"rule": "a", "minutes_lost": b"5"}])[0][
        "minutes"] == 5.0


def test_negative_and_zero_minutes_are_ranked_last():
    # Zero and negative minutes still group and count; they sort after losses.
    records = [
        {"rule": "a", "minutes_lost": 0},
        {"rule": "b", "minutes_lost": -5},
        {"rule": "c", "minutes_lost": 0.0},
        {"rule": "d", "minutes_lost": -0.0},
    ]
    assert [g["rule"] for g in retro.candidates(records)] == ["a", "c", "d", "b"]


def test_very_long_rule_names_rank_without_breaking():
    long_rule = "ré" * 40000
    records = [
        {"rule": long_rule, "minutes_lost": 1, "ignored": True, "check": ""},
        {"rule": "short", "minutes_lost": 2, "ignored": False, "check": ""},
    ]
    c = retro.candidates(records)
    assert [g["rule"] for g in c] == ["short", long_rule]
    assert c[1]["count"] == 1 and c[1]["action"] == "hook"


def test_many_records_sum_and_count_without_dropping_any():
    records = [{"rule": "r%d" % (i % 3), "minutes_lost": i} for i in range(2000)]
    c = retro.candidates(records)
    # r1 and r0 both count 667 records; r1 lost more minutes, so it ranks first.
    assert [g["rule"] for g in c] == ["r1", "r0", "r2"]
    assert [g["count"] for g in c] == [667, 667, 666]
    assert [g["minutes"] for g in c] == [667000.0, 666333.0, 665667.0]


def test_unicode_rule_names_round_trip_exactly():
    rule = "règle — café \U0001f389 Δelta"
    check = "lint --config ⚙.toml"
    c = retro.candidates(
        [{"rule": rule, "minutes_lost": 2, "ignored": False, "check": check}])
    assert c[0]["rule"] == rule and c[0]["action"] == "pointer"


def test_a_rule_with_a_lone_surrogate_from_json_does_not_crash():
    # json.loads accepts "\ud800", which decodes to a lone surrogate.
    rule = 'bad\ud800name'
    c = retro.candidates([{"rule": rule, "minutes_lost": 2, "ignored": True}])
    assert c[0]["rule"] == rule and c[0]["action"] == "hook"


def test_windows_paths_as_rules_and_checks_are_not_mangled():
    # A guard, not a found bug: the ranker must never fold case, rewrite
    # separators or strip backslashes, because a Windows path is just a rule.
    win = "C:\\Users\\user\\proj\\src"
    other = "D:\\共享\\proj"
    records = [
        {"rule": win, "minutes_lost": 5, "ignored": False,
         "check": "subdir\\tests\\test_paths.py"},
        {"rule": other, "minutes_lost": 5, "ignored": True, "check": ""},
        {"rule": win + " ", "minutes_lost": 5, "ignored": False, "check": ""},
    ]
    c = retro.candidates(records)
    # Equal minutes and counts, so the order is by rule text: C: before C:
    # with a trailing space, and both before D:.
    assert [g["rule"] for g in c] == [win, win + " ", other]
    assert [g["action"] for g in c] == ["pointer", "check", "hook"]


def test_forward_slash_paths_rank_like_any_other_string():
    records = [
        {"rule": "src/one.py", "minutes_lost": 1, "check": "tests/test_one.py"},
        {"rule": "src/two.py", "minutes_lost": 1, "check": ""},
    ]
    c = retro.candidates(records)
    assert [g["rule"] for g in c] == ["src/one.py", "src/two.py"]
    assert [g["action"] for g in c] == ["pointer", "check"]


def test_mixed_rule_types_rank_deterministically_with_none_last():
    records = [
        {"rule": None, "minutes_lost": 1},
        {"rule": "b", "minutes_lost": 1},
        {"rule": 3, "minutes_lost": 1},
        {"rule": "B", "minutes_lost": 1},
        {"rule": 1.5, "minutes_lost": 1},
        {"rule": b"z", "minutes_lost": 1},
        {"rule": True, "minutes_lost": 1},
    ]
    c = retro.candidates(records)
    # Equal minutes and counts, so the order is by rule text; an unruled group
    # sorts last whatever its text, and bytes stringify with their repr.
    assert [str(g["rule"]) for g in c] == ["1.5", "3", "B", "True", "b",
                                          "b'z'", "None"]


def test_a_bool_and_the_int_it_equals_share_one_group():
    # Python dict semantics: True and 1 are the same key, so the first wins.
    records = [{"rule": 1, "minutes_lost": 2}, {"rule": True, "minutes_lost": 3}]
    c = retro.candidates(records)
    assert len(c) == 1 and c[0]["rule"] == 1 and c[0]["minutes"] == 5.0


def test_top_limit_boundaries_of_zero_one_all_and_more_than_all():
    records = _records()
    assert retro.top(records, 0) == []
    assert [g["rule"] for g in retro.top(records, 1)] == ["a"]
    assert retro.top(records) == retro.top(records, 3)
    assert len(retro.top(records, 4)) == 4
    assert len(retro.top(records, 99)) == 4


def test_top_ignores_and_return_nothing_for_a_negative_limit():
    """BUG: a negative limit sliced off the end, so top(records, -1) dropped
    the costliest fault instead of returning nothing."""
    records = _records()
    assert retro.top(records, -1) == []
    assert retro.top(records, -100) == []


def test_top_coerces_a_limit_that_is_not_an_int():
    """BUG: a float, a numeric string or junk raised TypeError on the slice."""
    records = _records()
    assert len(retro.top(records, 2.0)) == 2
    assert len(retro.top(records, 2.9)) == 2
    assert len(retro.top(records, "2")) == 2
    assert len(retro.top(records, " 2 ")) == 2
    assert retro.top(records, "many") == []
    assert retro.top(records, object()) == []
    assert retro.top(records, float("nan")) == []
    assert len(retro.top(records, True)) == 1
    assert retro.top(records, False) == []


def test_top_reads_the_records_once_and_never_mutates_them():
    import copy
    records = _records()
    before = copy.deepcopy(records)
    first = retro.top(records)
    second = retro.top(records)
    assert records == before
    assert first == second
    assert first is not records
    assert first[0] is not records[0]


def test_top_from_a_generator_and_a_tuple_feed():
    rows = ({"rule": r, "minutes_lost": m} for r, m in (("a", 3), ("b", 2)))
    assert [g["rule"] for g in retro.top(rows)] == ["a", "b"]
    assert len(retro.top(({"rule": "a", "minutes_lost": 1},))) == 1


def test_a_feed_that_fails_part_way_keeps_the_rows_it_read():
    """BUG: a records feed whose iteration failed part-way (a faked failure of
    the read behind it, standing in for a network read) raised out of the ranker
    and lost the whole retro. The rows read before the failure are kept."""
    def failing():
        yield {"rule": "a", "minutes_lost": 5}
        raise OSError("simulated read failure")

    assert retro.candidates(failing()) == [
        {"rule": "a", "minutes": 5.0, "count": 1, "action": "check"}]

    def empty_failing():
        if False:
            yield
        raise RuntimeError("simulated failure")

    assert retro.candidates(empty_failing()) == []

    class BadIterable:
        def __iter__(self):
            raise OSError("simulated read failure")

    assert retro.candidates(BadIterable()) == []
    # A plain one-shot iterator of good records is still read exactly once.
    assert retro.candidates(iter([{"rule": "a", "minutes_lost": 1}])) == [
        {"rule": "a", "minutes": 1.0, "count": 1, "action": "check"}]


def test_huge_finite_minutes_are_clamped_not_left_as_an_infinity():
    """BUG: minutes that are each finite but add up past the largest float gave
    a group total of inf, which sorts and serialises as a non-number."""
    biggest = 1e308
    records = [
        {"rule": "a", "minutes_lost": biggest},
        {"rule": "a", "minutes_lost": biggest},
        {"rule": "b", "minutes_lost": 4},
    ]
    c = retro.candidates(records)
    assert c[0]["rule"] == "a"
    assert c[0]["minutes"] > 0 and c[0]["minutes"] < float("inf")
    assert c[1]["minutes"] == 4.0


def test_a_nan_rule_does_not_split_into_one_group_per_record():
    """BUG: nan never equals itself, so each record carrying a nan rule was
    grouped as its own fault instead of as one repeated fault."""
    records = [
        {"rule": float("nan"), "minutes_lost": 3},
        {"rule": float("nan"), "minutes_lost": 4},
        {"rule": "other", "minutes_lost": 4},
    ]
    c = retro.candidates(records)
    assert len(c) == 2
    assert c[0]["count"] == 2 and c[0]["minutes"] == 7.0
    assert c[1]["rule"] == "other" and c[1]["count"] == 1


def test_injected_failure_of_the_coercions_the_module_makes():
    """BUG: a value whose float() and str() both raise took the whole ranker
    down instead of counting as zero lost minutes."""
    class BrokenFloat:
        def __float__(self):
            raise RuntimeError("no float for you")

        def __str__(self):
            raise RuntimeError("no str for you")

    class BrokenText:
        def __str__(self):
            raise RuntimeError("no str for you")

    c = retro.candidates(
        [{"rule": "a", "minutes_lost": BrokenFloat(), "check": ""}])
    assert c == [{"rule": "a", "minutes": 0.0, "count": 1, "action": "check"}]
    c = retro.candidates([{"rule": BrokenText(), "minutes_lost": 2}])
    assert len(c) == 1 and c[0]["minutes"] == 2.0


def test_truthy_and_falsy_ignored_and_check_fields():
    # Existing behaviour: any truthy 'ignored' means a hook; any truthy
    # non-empty 'check' means a pointer.
    for ignored in (True, 1, "yes", "false", [0], {"a": 1}):
        c = retro.candidates([{"rule": "a", "ignored": ignored, "check": "c"}])
        assert c[0]["action"] == "hook", ignored
    for ignored in (False, 0, "", None, [], {}):
        c = retro.candidates(
            [{"rule": "a", "ignored": ignored, "check": "c"}])
        assert c[0]["action"] == "pointer", ignored
    for check in (None, "", "   ", 0, [], {}, False):
        c = retro.candidates(
            [{"rule": "a", "ignored": False, "check": check}])
        assert c[0]["action"] == "check", check
    for check in (["lint"], 1, "lint", {"name": "lint"}, True):
        c = retro.candidates(
            [{"rule": "a", "ignored": False, "check": check}])
        assert c[0]["action"] == "pointer", check


def test_injected_failure_of_the_io_the_caller_does_on_the_records(tmp_path,
                                                                   capsys,
                                                                   monkeypatch):
    # retro.py opens nothing, so the I/O that feeds it is faked here: a read
    # that fails must be reported as an error, never raised out of the CLI.
    path = tmp_path / "retro.json"
    path.write_text('[{"rule": "a", "minutes_lost": 3}]', encoding="utf-8")

    def broken_read(_path):
        raise OSError(5, "Input/output error")

    monkeypatch.setattr(cli, "_read_json", broken_read)
    rc = cli.main(["retro", str(path)])
    out = capsys.readouterr()
    assert rc == 2 and "cannot read" in out.err
    assert "Traceback" not in out.err

    def missing_read(_path):
        raise FileNotFoundError(2, "No such file or directory")

    monkeypatch.setattr(cli, "_read_json", missing_read)
    assert cli.main(["retro", str(path)]) == 2
    assert "file not found" in capsys.readouterr().err

    # Invalid JSON is the same kind of failure from the ranker's point of view.
    monkeypatch.undo()

    def bad_json(_path):
        raise ValueError("Expecting value")

    monkeypatch.setattr(cli, "_read_json", bad_json)
    assert cli.main(["retro", str(path)]) == 2
    assert "cannot read" in capsys.readouterr().err


def test_injected_failure_of_the_rank_call_is_reported(tmp_path, capsys,
                                                       monkeypatch):
    path = tmp_path / "retro.json"
    path.write_text('[{"rule": "a", "minutes_lost": 3}]', encoding="utf-8")

    def broken_rank(_records):
        raise TypeError("ranking exploded")

    monkeypatch.setattr(retro, "candidates", broken_rank)
    rc = cli.main(["retro", str(path)])
    out = capsys.readouterr()
    assert rc == 2 and "cannot read" in out.err
    assert "Traceback" not in out.err


def test_the_module_makes_no_io_subprocess_or_network_call():
    # Nothing here can hang, dial out or shell out, so there is no network call
    # to fake: this pins that a future change cannot quietly add one.
    import pathlib
    source = pathlib.Path(retro.__file__).read_text(encoding="utf-8")
    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith(("import ", "from ")):
            for banned in ("subprocess", "socket", "urllib", "http",
                           "requests", "asyncio"):
                assert banned not in stripped, stripped
    assert "open(" not in source
    assert "system(" not in source


def test_injected_failure_of_open_socket_and_subprocess_never_reaches_it(monkeypatch):
    """No bug found: an injected failure of open, socket and subprocess (faked,
    with no real network or child process) leaves the ranker untouched, because
    it calls none of them."""
    import socket
    import subprocess

    def explode(*args, **kwargs):
        raise OSError("simulated I/O failure")

    monkeypatch.setattr(builtins, "open", explode)
    monkeypatch.setattr(socket, "socket", explode)
    monkeypatch.setattr(socket, "create_connection", explode)
    monkeypatch.setattr(subprocess, "run", explode)
    monkeypatch.setattr(subprocess, "Popen", explode)
    records = [
        {"rule": "a", "minutes_lost": 3, "ignored": True, "check": ""},
        {"rule": "b", "minutes_lost": 2, "ignored": False, "check": "lint"},
    ]
    assert retro.candidates(records) == [
        {"rule": "a", "minutes": 3.0, "count": 1, "action": "hook"},
        {"rule": "b", "minutes": 2.0, "count": 1, "action": "pointer"},
    ]
    assert retro.top(records, 1) == [
        {"rule": "a", "minutes": 3.0, "count": 1, "action": "hook"}]