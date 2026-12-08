"""Edge-case tests for superleader.model_match on messy real input.

Covers empty/missing input, wrong types, unicode and very long strings,
Windows-style paths, injected I/O failures (faked, no network), and
boundary score values.  Tests that found a bug say so in their docstring.
"""

import json
import os

from superleader import model_match


def test_empty_and_missing_inputs_do_not_crash():
    """Pin: None/empty inputs yield no rows (or one blank row), never raise."""
    assert model_match.match(None, None) == []
    assert model_match.match([], []) == []
    assert model_match.match() == []
    assert model_match.match({}, {}) == [{}]
    assert model_match.normalize_slug(None) == ""
    assert model_match.normalize_slug("") == ""
    assert model_match.normalize_slug("!!! --- ///") == ""
    assert model_match.normalize_name(None) == ""
    assert model_match.normalize_name("") == ""
    assert model_match.ModelMatch().run() == []


def test_wrong_types_do_not_crash():
    """Pin: scalar/None members inside lists are kept as plain rows."""
    assert model_match.match(42, 99) == [{"id": 42}]
    assert model_match.normalize_slug(123) == "123"
    assert model_match.normalize_name(42) == "42"
    out = model_match.match(
        [None, {"id": "a"}],
        [None, 42, {"id": "a", "score": 2}],
    )
    assert out[0] == {}
    assert out[1]["score"] == 2
    # A bare string is a (missing) path / single id, not an iterable of rows.
    out = model_match.match("model-a", [{"id": "model-a", "score": 9}])
    assert out[0]["score"] == 9


def test_missing_paths_do_not_crash(tmp_path):
    """Pin: a nonexistent path (posix or windows style) is one plain row."""
    out = model_match.match(str(tmp_path / "nope.json"), [])
    assert len(out) == 1
    assert "score" not in out[0]
    out = model_match.match(r"C:\nope\model-a", [{"id": "other", "score": 1}])
    assert len(out) == 1
    assert "score" not in out[0]
    # A directory is not a readable JSON file either.
    out = model_match.match(str(tmp_path), [])
    assert len(out) == 1
    assert "score" not in out[0]


def test_unicode_names_match_across_composition():
    """Bug: composed and decomposed spellings of a unicode name did not match.

    normalize_name compared the raw code points, so "cafe" + combining
    acute never equalled precomposed "café".  NFC normalization fixes it.
    """
    assert model_match.normalize_name("café") == model_match.normalize_name("café")
    out = model_match.match(
        [{"id": "m1", "name": "café"}],
        [{"id": "e1", "name": "café", "score": 4}],
    )
    assert out[0]["score"] == 4
    assert out[0]["matched_by"] == "name"
    # Slugs stay ASCII: non a-z0-9 runs collapse to hyphens.
    assert model_match.normalize_slug("Café Über") == "caf-ber"
    assert model_match.normalize_name("  Model\t FOUR\n") == "model four"


def test_very_long_strings_match():
    """Pin: very long ids/names slug and match without truncation or crash."""
    long_id = "a" * 10000
    out = model_match.match([{"id": long_id}], [{"id": long_id, "score": 3}])
    assert out[0]["score"] == 3
    assert len(model_match.normalize_slug("word " * 5000)) == 24999
    out = model_match.match(
        [{"id": "m", "name": " ".join(["x"] * 2000)}],
        [{"id": "e", "name": " ".join(["x"] * 2000), "score": 8}],
    )
    assert out[0]["score"] == 8


def test_windows_style_separator_yields_slug_variant():
    r"""Bug: backslash was not a separator in _slug_variants.

    ``provider\model`` (windows style) never yielded the ``model``
    variant, so it could only match the full ``provider-model`` slug.
    """
    assert "model" in model_match._slug_variants(r"provider\model")
    assert "bar" in model_match._slug_variants(r"C:\foo\bar")
    assert model_match.normalize_slug(r"C:\foo\bar") == "c-foo-bar"
    out = model_match.match(
        [{"id": r"provider\model"}],
        [{"id": "model", "score": 5}],
    )
    assert out[0]["score"] == 5
    assert out[0]["matched_by"] == "slug"


def test_injected_open_failure_does_not_crash(monkeypatch):
    """Bug: _read_json_path only caught OSError/ValueError/TypeError.

    An open() raising anything else (here RuntimeError, standing in for
    an unusual OS/Python failure) propagated and crashed matching.
    """
    def failing_open(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(model_match, "open", failing_open, raising=False)
    out = model_match.match("whatever.json", [{"id": "x", "score": 1}])
    assert len(out) == 1
    assert "score" not in out[0]


def test_injected_json_load_failure_and_bad_files_do_not_crash(
        monkeypatch, tmp_path):
    """Bug: a json.load RecursionError on deep/bad content crashed matching.

    Also pins: invalid JSON and invalid UTF-8 files are unreadable
    paths (one plain row), never exceptions.
    """
    path = tmp_path / "models.json"
    path.write_text(json.dumps([{"id": "a"}]), encoding="utf-8")

    def deep_load(fh):
        raise RecursionError("too deep")

    monkeypatch.setattr(model_match.json, "load", deep_load)
    out = model_match.match(str(path), [])
    assert len(out) == 1
    assert "score" not in out[0]
    monkeypatch.undo()

    bad = tmp_path / "bad.json"
    bad.write_text("not json {", encoding="utf-8")
    assert len(model_match.match(str(bad), [])) == 1

    binary = tmp_path / "binary.json"
    binary.write_bytes(b"\xff\xfe{}")
    assert len(model_match.match(str(binary), [])) == 1


def test_cyclic_wrapper_dicts_do_not_recurse():
    """Bug: self-referential wrappers raised RecursionError.

    _coerce_container recursed on wrapper keys forever for
    ``{"models": itself}``; cyclic models wrappers looped likewise.
    """
    board = {}
    board["models"] = board
    out = model_match.match([{"id": "a"}], board)
    assert out == [{"id": "a"}]

    first, second = {}, {}
    first["models"] = second
    second["models"] = first
    assert model_match.match([{"id": "a"}], first) == [{"id": "a"}]

    models = {}
    models["data"] = models
    assert model_match.match(models, [{"id": "a", "score": 1}]) == []


def test_deeply_nested_wrappers_unwrap():
    """Bug: leaderboard wrappers recursed (RecursionError past ~1000).

    Models wrappers were unwrapped only one level, so two nested
    ``models`` wrappers were treated as one opaque model row.
    """
    def wrap(value, depth):
        for _ in range(depth):
            value = {"models": value}
        return value

    out = model_match.match([{"id": "a"}], wrap([{"id": "a", "score": 1}], 2000))
    assert out[0]["score"] == 1
    out = model_match.match(wrap([{"id": "a"}], 50), [{"id": "a", "score": 1}])
    assert out[0]["score"] == 1


def test_wrapped_models_mapping_unwraps_to_rows():
    """Bug: {"models": {"a": {...}}} was one row keyed "a", not a model.

    The models path unwrapped a wrapper once and then treated the inner
    mapping as a single model instead of applying mapping handling.
    """
    out = model_match.match(
        {"models": {"a": {"name": "Alpha"}}},
        [{"id": "a", "score": 2}],
    )
    assert out[0]["id"] == "a"
    assert out[0]["score"] == 2


def test_empty_identifiers_do_not_match_each_other():
    """Bug: blank ids matched blank ids and attached a bogus score.

    _raw_ids kept "" as an id, so {"id": ""} matched {"id": "", ...}
    (and whitespace-only ids matched each other) at priority 1.
    """
    out = model_match.match([{"id": ""}], [{"id": "", "score": 5}])
    assert "score" not in out[0]
    assert "matched" not in out[0]
    out = model_match.match([{"id": "  "}], [{"id": " ", "score": 5}])
    assert "score" not in out[0]
    out = model_match.match([{"id": "!!!"}], [{"id": "???", "score": 5}])
    assert "score" not in out[0]


def test_empty_slug_or_name_does_not_mask_a_real_match():
    """Bug: an empty string in the intersection rejected a real match.

    Priority 2/3 required ``"" not in inter``, so a shared real slug
    (or name) was ignored whenever both sides also produced "".
    """
    out = model_match.match(
        [{"id": "m1", "slug": "model-4", "title": "!!!"}],
        [{"id": "e1", "slug": "model-4", "title": "???", "score": 7}],
    )
    assert out[0]["score"] == 7
    assert out[0]["matched_by"] == "slug"

    out = model_match.match(
        [{"id": "m1", "name": "Model Four", "title": ""}],
        [{"id": "e1", "name": "model four", "title": "", "score": 7}],
    )
    assert out[0]["score"] == 7
    assert out[0]["matched_by"] == "name"


def test_match_one_tolerates_none_and_single_dict_entries():
    """Bug: match_one(None, None) raised TypeError; a single entry dict
    was iterated by keys and never matched."""
    assert model_match.match_one(None, None) == (None, None)
    assert model_match.match_one({"id": "a"}, None) == (None, None)
    entry, how = model_match.match_one({"id": "a"}, {"id": "a", "score": 3})
    assert how == "id"
    assert entry["score"] == 3
    entry, how = model_match.match_one("a", [{"id": "a", "score": 3}])
    assert how == "id"


def test_single_entry_dict_leaderboard_matches():
    """Bug: a single-entry leaderboard dict was read as a mapping.

    {"id": "a", "score": 9} became entries keyed "id" and "score",
    so model "a" never matched its own single entry row.
    """
    out = model_match.match([{"id": "a"}], {"id": "a", "score": 9})
    assert out[0]["score"] == 9
    # ...while a genuine id -> scores mapping still works as before.
    out = model_match.match([{"id": "m1"}], {"m1": {"coding": 9, "chat": 7}})
    assert out[0]["scores"] == {"coding": 9, "chat": 7}


def test_bool_scores_are_not_numeric_scores():
    """Bug: float(True) == 1.0 turned boolean flags into a score of 1.0.

    Bool fields are flags, not scores (as elsewhere in the kit), so
    they are skipped and a later real score key acts as fallback.
    """
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": True}])
    assert "score" not in out[0]
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": False}])
    assert "score" not in out[0]
    out = model_match.match([{"id": "a"}], {"a": True})
    assert "score" not in out[0]
    out = model_match.match(
        [{"id": "a"}],
        [{"id": "a", "score": True, "value": 7}],
    )
    assert out[0]["score"] == 7


def test_generator_and_set_inputs_are_materialized():
    """Bug: generators/sets were treated as one opaque scalar row.

    A generator leaderboard also exhausted after priority pass 1, so
    entries only reachable at name/slug priority never matched.
    """
    out = model_match.match(
        (row for row in [{"id": "a"}, {"id": "b"}]),
        (row for row in [{"id": "a", "score": 1}, {"id": "b", "score": 2}]),
    )
    assert [row["score"] for row in out] == [1, 2]

    entry, how = model_match.match_one(
        {"id": "zzz", "name": "Bee"},
        (row for row in [{"id": "a", "score": 1}, {"name": "bee", "score": 2}]),
    )
    assert how == "name"
    assert entry["score"] == 2

    out = model_match.match({"a", "b"}, [{"id": "a", "score": 1}])
    assert {row["id"] for row in out} == {"a", "b"}
    assert [row for row in out if row["id"] == "a"][0]["score"] == 1


def test_pathlike_and_bytes_inputs(tmp_path):
    """Bug: pathlib.Path (and bytes) paths were ignored as JSON files,
    and bytes names were stringified to "b'...'" instead of decoded."""
    path = tmp_path / "models.json"
    path.write_text(json.dumps([{"id": "a"}]), encoding="utf-8")
    board = [{"id": "a", "score": 6}]
    assert model_match.match(path, board)[0]["score"] == 6
    assert model_match.match(os.fsencode(path), board)[0]["score"] == 6

    assert model_match.normalize_slug(b"Foo Bar") == "foo-bar"
    assert model_match.normalize_name(b"Foo Bar") == "foo bar"
    out = model_match.match([{"id": b"a"}], board)
    assert out[0]["score"] == 6


def test_boundary_scores_survive():
    """Pin: 0 / negative / numeric-string scores attach; junk is ignored."""
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": 0}])
    assert out[0]["score"] == 0
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": -5}])
    assert out[0]["score"] == -5
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": "42"}])
    assert out[0]["score"] == 42
    out = model_match.match(
        [{"id": "a"}],
        [{"id": "a", "score": "bad", "value": 7}],
    )
    assert out[0]["score"] == 7
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": [1, 2]}])
    assert out[0].get("matched") is True
    assert "score" not in out[0]
