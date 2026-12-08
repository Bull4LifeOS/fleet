import json
from types import SimpleNamespace

import pytest

from superleader import pass_ledger


def _write(path, data):
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


# --------------------------------------------------------------------------- #
# mark: changes only the passes field of that feature
# --------------------------------------------------------------------------- #
def test_mark_changes_only_passes_in_a_list_ledger(tmp_path):
    path = _write(tmp_path / "features.json", [
        {"feature": "login", "passes": False, "attempts": 2, "note": "keep me"},
        {"feature": "search", "passes": True, "attempts": 1},
    ])
    record = pass_ledger.mark(path, "login", True)
    assert record == {"feature": "login", "passes": True,
                      "attempts": 2, "note": "keep me"}
    assert _read(path) == [
        {"feature": "login", "passes": True, "attempts": 2, "note": "keep me"},
        {"feature": "search", "passes": True, "attempts": 1},
    ]


def test_mark_can_clear_a_pass_and_preserves_other_fields(tmp_path):
    path = _write(tmp_path / "features.json", [
        {"name": "login", "passes": True, "owner_note": "untouched"},
    ])
    pass_ledger.mark(path, "login", False)
    assert _read(path) == [
        {"name": "login", "passes": False, "owner_note": "untouched"},
    ]


def test_mark_identifies_records_by_id(tmp_path):
    path = _write(tmp_path / "features.json", [
        {"id": 7, "passes": False, "label": "report"},
    ])
    pass_ledger.mark(path, 7, True)
    assert _read(path) == [{"id": 7, "passes": True, "label": "report"}]


def test_mark_in_a_name_keyed_mapping_of_records(tmp_path):
    path = _write(tmp_path / "features.json", {
        "login": {"passes": False, "note": "n1"},
        "search": {"passes": False, "note": "n2"},
    })
    record = pass_ledger.mark(path, "search", True)
    assert record == {"passes": True, "note": "n2"}
    assert _read(path) == {
        "login": {"passes": False, "note": "n1"},
        "search": {"passes": True, "note": "n2"},
    }


def test_mark_in_a_mapping_of_bare_pass_flags(tmp_path):
    path = _write(tmp_path / "features.json", {"login": False, "search": True})
    record = pass_ledger.mark(path, "login", True)
    assert record == {"feature": "login", "passes": True}
    assert _read(path) == {"login": True, "search": True}


def test_mark_in_a_wrapper_object_keeps_top_level_keys(tmp_path):
    path = _write(tmp_path / "features.json", {
        "version": 3,
        "features": [{"feature": "login", "passes": False, "note": "n"}],
        "source": "hand kept",
    })
    pass_ledger.mark(path, "login", True)
    assert _read(path) == {
        "version": 3,
        "features": [{"feature": "login", "passes": True, "note": "n"}],
        "source": "hand kept",
    }


def test_mark_in_a_wrapper_whose_features_are_a_mapping(tmp_path):
    path = _write(tmp_path / "features.json", {
        "version": 1,
        "features": {"login": {"passes": False, "note": "n"}},
    })
    pass_ledger.mark(path, "login", True)
    assert _read(path) == {
        "version": 1,
        "features": {"login": {"passes": True, "note": "n"}},
    }
    assert pass_ledger.features(path) == [
        {"passes": True, "note": "n", "feature": "login"}]


def test_mark_accepts_a_string_path(tmp_path):
    path = _write(tmp_path / "features.json",
                  [{"feature": "login", "passes": False}])
    pass_ledger.mark(str(path), "login", True)
    assert _read(path) == [{"feature": "login", "passes": True}]


def test_mark_reads_json_lines_stored_under_a_json_name(tmp_path):
    path = tmp_path / "features.json"
    path.write_text(
        '{"feature": "login", "passes": false, "note": "n"}\n'
        '{"feature": "search", "passes": true, "note": "m"}\n',
        encoding="utf-8")
    pass_ledger.mark(path, "login", True)
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    assert [json.loads(line) for line in lines] == [
        {"feature": "login", "passes": True, "note": "n"},
        {"feature": "search", "passes": True, "note": "m"},
    ]


def test_mark_in_a_single_record_file(tmp_path):
    path = _write(tmp_path / "feature.json",
                  {"feature": "login", "passes": False, "note": "n"})
    pass_ledger.mark(path, "login", True)
    assert _read(path) == {"feature": "login", "passes": True, "note": "n"}


def test_mark_in_a_jsonl_ledger(tmp_path):
    path = tmp_path / "features.jsonl"
    path.write_text(
        '{"feature": "login", "passes": false, "note": "n1"}\n'
        '{"feature": "search", "passes": true, "note": "n2"}\n',
        encoding="utf-8",
    )
    pass_ledger.mark(path, "login", True)
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    assert [json.loads(line) for line in lines] == [
        {"feature": "login", "passes": True, "note": "n1"},
        {"feature": "search", "passes": True, "note": "n2"},
    ]


def test_mark_adds_passes_when_the_record_has_none_yet(tmp_path):
    path = _write(tmp_path / "features.json", [{"feature": "login", "note": "n"}])
    pass_ledger.mark(path, "login", True)
    assert _read(path) == [{"feature": "login", "note": "n", "passes": True}]


def test_mark_unknown_feature_raises_and_leaves_the_file_alone(tmp_path):
    path = _write(tmp_path / "features.json",
                  [{"feature": "login", "passes": False}])
    before = path.read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="unknown feature"):
        pass_ledger.mark(path, "nope", True)
    assert path.read_text(encoding="utf-8") == before


def test_mark_duplicated_feature_raises_and_leaves_the_file_alone(tmp_path):
    path = _write(tmp_path / "features.json", [
        {"feature": "login", "passes": False},
        {"feature": "login", "passes": True},
    ])
    before = path.read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="more than once"):
        pass_ledger.mark(path, "login", True)
    assert path.read_text(encoding="utf-8") == before


def test_mark_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        pass_ledger.mark(tmp_path / "absent.json", "login", True)


@pytest.mark.parametrize("bad_passes", ["maybe", 2, None, ["yes"]])
def test_mark_rejects_a_non_boolean_verdict(tmp_path, bad_passes):
    path = _write(tmp_path / "features.json",
                  [{"feature": "login", "passes": False}])
    before = path.read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="passes must be True or False"):
        pass_ledger.mark(path, "login", bad_passes)
    assert path.read_text(encoding="utf-8") == before


def test_mark_accepts_plain_spellings_and_stores_a_bool(tmp_path):
    path = _write(tmp_path / "features.json",
                  [{"feature": "login", "passes": False}])
    pass_ledger.mark(path, "login", 1)
    stored = _read(path)
    assert stored == [{"feature": "login", "passes": True}]
    assert stored[0]["passes"] is True


@pytest.mark.parametrize("bad_feature", ["", "   ", None, ["login"], True])
def test_mark_rejects_an_empty_or_wrong_feature_name(tmp_path, bad_feature):
    path = _write(tmp_path / "features.json",
                  [{"feature": "login", "passes": False}])
    with pytest.raises(ValueError, match="feature must be a non-empty name"):
        pass_ledger.mark(path, bad_feature, True)


def test_mark_malformed_ledger_raises_value_error(tmp_path):
    path = tmp_path / "features.json"
    path.write_text("this is not json\n", encoding="utf-8")
    with pytest.raises(ValueError):
        pass_ledger.mark(path, "login", True)


def test_mark_rejects_any_other_field_as_a_keyword_argument(tmp_path):
    path = _write(tmp_path / "features.json",
                  [{"feature": "login", "passes": False, "note": "n"}])
    before = path.read_text(encoding="utf-8")
    with pytest.raises(TypeError):
        pass_ledger.mark(path, "login", True, note="changed")
    assert path.read_text(encoding="utf-8") == before


# --------------------------------------------------------------------------- #
# edit: any other field edit raises an error
# --------------------------------------------------------------------------- #
def test_edit_sets_passes(tmp_path):
    path = _write(tmp_path / "features.json", [
        {"feature": "login", "passes": False, "note": "n"},
    ])
    record = pass_ledger.edit(path, "login", passes=True)
    assert record["passes"] is True
    assert _read(path) == [{"feature": "login", "passes": True, "note": "n"}]


def test_edit_of_any_other_field_raises_and_leaves_the_file_alone(tmp_path):
    path = _write(tmp_path / "features.json", [
        {"feature": "login", "passes": False, "note": "n"},
    ])
    before = path.read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="note"):
        pass_ledger.edit(path, "login", passes=True, note="changed")
    assert path.read_text(encoding="utf-8") == before


def test_edit_without_a_passes_change_raises(tmp_path):
    path = _write(tmp_path / "features.json",
                  [{"feature": "login", "passes": False}])
    with pytest.raises(ValueError, match="passes"):
        pass_ledger.edit(path, "login")


# --------------------------------------------------------------------------- #
# validate_pass_only
# --------------------------------------------------------------------------- #
def test_validate_pass_only_accepts_a_passes_only_change():
    before = [{"feature": "a", "passes": False, "note": "n"}]
    after = [{"feature": "a", "passes": True, "note": "n"}]
    assert pass_ledger.validate_pass_only(before, after) is True


def test_validate_pass_only_accepts_passes_appearing():
    before = {"feature": "a", "note": "n"}
    after = {"feature": "a", "note": "n", "passes": True}
    assert pass_ledger.validate_pass_only(before, after) is True


def test_validate_pass_only_names_a_changed_field():
    before = {"feature": "a", "passes": False, "note": "n"}
    after = {"feature": "a", "passes": True, "note": "changed"}
    with pytest.raises(ValueError, match="note"):
        pass_ledger.validate_pass_only(before, after)


def test_validate_pass_only_names_an_added_or_removed_field():
    before = {"feature": "a", "passes": False, "note": "n"}
    with pytest.raises(ValueError, match="note"):
        pass_ledger.validate_pass_only(before, {"feature": "a", "passes": True})
    with pytest.raises(ValueError, match="extra"):
        pass_ledger.validate_pass_only(
            before, {"feature": "a", "passes": True, "note": "n", "extra": 1})


def test_validate_pass_only_rejects_a_feature_added_or_removed():
    before = [{"feature": "a", "passes": False}]
    with pytest.raises(ValueError, match="features"):
        pass_ledger.validate_pass_only(
            before, before + [{"feature": "b", "passes": True}])
    with pytest.raises(ValueError, match="features"):
        pass_ledger.validate_pass_only(before, [])


def test_validate_pass_only_on_a_mapping():
    before = {"a": {"passes": False, "note": "n"}, "b": True}
    after = {"a": {"passes": True, "note": "n"}, "b": False}
    assert pass_ledger.validate_pass_only(before, after) is True
    with pytest.raises(ValueError, match="note"):
        pass_ledger.validate_pass_only(
            before, {"a": {"passes": True, "note": "x"}, "b": False})


# --------------------------------------------------------------------------- #
# load / features
# --------------------------------------------------------------------------- #
def test_load_returns_the_stored_snapshot(tmp_path):
    data = [{"feature": "a", "passes": False, "note": "n"}]
    path = _write(tmp_path / "features.json", data)
    assert pass_ledger.load(path) == data


def test_load_of_a_malformed_file_raises_value_error(tmp_path):
    path = tmp_path / "features.json"
    path.write_text("{broken", encoding="utf-8")
    with pytest.raises(ValueError):
        pass_ledger.load(path)


def test_features_normalises_each_shape(tmp_path):
    mapping = _write(tmp_path / "m.json", {
        "a": False,
        "b": {"passes": True, "note": "n"},
        "c": {"name": "cee", "passes": False},
    })
    assert pass_ledger.features(mapping) == [
        {"feature": "a", "passes": False},
        {"passes": True, "note": "n", "feature": "b"},
        {"name": "cee", "passes": False},
    ]

    wrapped = _write(tmp_path / "w.json", {
        "version": 1,
        "features": [{"feature": "a", "passes": True}],
    })
    assert pass_ledger.features(wrapped) == [{"feature": "a", "passes": True}]


def test_features_returns_copies_not_the_stored_records(tmp_path):
    path = _write(tmp_path / "features.json",
                  [{"feature": "a", "passes": False, "tags": ["x"]}])
    records = pass_ledger.features(path)
    records[0]["tags"].append("y")
    records[0]["passes"] = True
    assert pass_ledger.features(path) == [
        {"feature": "a", "passes": False, "tags": ["x"]}]


# --------------------------------------------------------------------------- #
# decide: keep when the meter improved, revert otherwise
# --------------------------------------------------------------------------- #
def test_decide_bare_numbers_are_a_waste_meter():
    assert pass_ledger.decide(10, 8) == "keep"
    assert pass_ledger.decide(8, 10) == "revert"
    assert pass_ledger.decide(8, 8) == "revert"
    assert pass_ledger.decide(2.5, 2.4) == "keep"


def test_decide_higher_is_better_flips_bare_numbers():
    assert pass_ledger.decide(8, 10, higher_is_better=True) == "keep"
    assert pass_ledger.decide(10, 8, higher_is_better=True) == "revert"
    assert pass_ledger.decide(8, 8, higher_is_better=True) == "revert"


def test_decide_named_waste_readings_must_fall():
    assert pass_ledger.decide({"idle_minutes": 30}, {"idle_minutes": 12}) == "keep"
    assert pass_ledger.decide({"idle_minutes": 12}, {"idle_minutes": 30}) == "revert"
    assert pass_ledger.decide({"cost": 5}, {"cost": 5}) == "revert"


def test_decide_named_score_readings_must_rise():
    assert pass_ledger.decide({"score": 5}, {"score": 9}) == "keep"
    assert pass_ledger.decide({"score": 9}, {"score": 5}) == "revert"
    assert pass_ledger.decide({"rows_done": 1}, {"rows_done": 3}) == "keep"


def test_decide_generic_meter_key_follows_the_waste_convention():
    assert pass_ledger.decide({"meter": 10}, {"meter": 4}) == "keep"
    assert pass_ledger.decide({"meter": 4}, {"meter": 10}) == "revert"


def test_decide_per_agent_idle_dicts():
    assert pass_ledger.decide({"a": 10.0, "b": 3.0}, {"a": 4.0, "b": 3.0}) == "keep"
    assert pass_ledger.decide({"a": 10.0, "b": 3.0}, {"a": 4.0, "b": 9.0}) == "revert"


def test_decide_mixed_readings_keep_only_without_a_worsening():
    before = {"idle_minutes": 30, "score": 5}
    assert pass_ledger.decide(before, {"idle_minutes": 10, "score": 5}) == "keep"
    assert pass_ledger.decide(before, {"idle_minutes": 10, "score": 4}) == "revert"


def test_decide_boolean_pass_flags():
    assert pass_ledger.decide(False, True) == "keep"
    assert pass_ledger.decide(True, False) == "revert"
    assert pass_ledger.decide(True, True) == "revert"


def test_decide_feature_snapshots_by_passing_features():
    before = [
        {"feature": "a", "passes": False},
        {"feature": "b", "passes": True},
    ]
    gained = [
        {"feature": "a", "passes": True},
        {"feature": "b", "passes": True},
    ]
    swapped = [
        {"feature": "a", "passes": True},
        {"feature": "b", "passes": False},
    ]
    assert pass_ledger.decide(before, gained) == "keep"
    assert pass_ledger.decide(before, before) == "revert"
    # Same pass count, but a feature that passed before now fails: revert.
    assert pass_ledger.decide(before, swapped) == "revert"


def test_decide_pass_mapping_snapshots():
    assert pass_ledger.decide({"a": False, "b": True},
                              {"a": True, "b": True}) == "keep"
    assert pass_ledger.decide({"a": True, "b": True},
                              {"a": True, "b": False}) == "revert"


@pytest.mark.parametrize("before,after,expected", [
    (["a: idle 10m, rows 1"], ["a: idle 4m, rows 1"], "keep"),
    (["a: idle 4m, rows 1"], ["a: idle 10m, rows 1"], "revert"),
    (["a: idle 4m, rows 1"], ["a: idle 4m, rows 3"], "keep"),
    (["a: idle 4m, rows 1"], ["a: idle 4m, rows 1"], "revert"),
])
def test_decide_meter_summary_lines(before, after, expected):
    assert pass_ledger.decide(before, after) == expected


@pytest.mark.parametrize("before,after", [
    (None, None),
    ({}, {}),
    ({}, {"score": 1}),
    ("no reading", "still none"),
])
def test_decide_reverts_when_no_improvement_can_be_read(before, after):
    assert pass_ledger.decide(before, after) == "revert"


def test_decide_reads_meter_attributes_of_an_object():
    before = SimpleNamespace(idle_minutes=30, score=5)
    improved = SimpleNamespace(idle_minutes=10, score=5)
    worsened = SimpleNamespace(idle_minutes=40, score=5)
    assert pass_ledger.decide(before, improved) == "keep"
    assert pass_ledger.decide(before, worsened) == "revert"


def test_decide_result_is_a_plain_string():
    result = pass_ledger.decide(10, 8)
    assert result == "keep"
    assert isinstance(result, str)


# --------------------------------------------------------------------------- #
# record_decision / append_record, and the mark + decide round trip
# --------------------------------------------------------------------------- #
def test_record_decision_carries_decision_readings_and_reason():
    record = pass_ledger.record_decision({"idle_minutes": 30}, {"idle_minutes": 9})
    assert record == {
        "decision": "keep",
        "before": {"idle_minutes": 30},
        "after": {"idle_minutes": 9},
        "reason": "meter 'idle_minutes' improved",
    }
    record = pass_ledger.record_decision(9, 9)
    assert record["decision"] == "revert"
    assert "did not improve" in record["reason"]


def test_append_record_writes_one_json_line_per_record(tmp_path):
    path = tmp_path / "nested" / "decisions.jsonl"
    first = pass_ledger.append_record(path, 10, 8)
    second = pass_ledger.append_record(path, 8, 10)
    assert first["decision"] == "keep"
    assert second["decision"] == "revert"
    assert first["before"] == 10 and first["after"] == 8
    assert "t" in first and "reason" in first
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == 2
    assert json.loads(lines[0])["decision"] == "keep"
    assert json.loads(lines[1])["decision"] == "revert"


def test_append_record_refuses_an_unserialisable_reading(tmp_path):
    path = tmp_path / "decisions.jsonl"
    with pytest.raises(TypeError):
        pass_ledger.append_record(path, {"meter": object()}, {"meter": object()})
    assert not path.exists()


def test_mark_then_decide_round_trip(tmp_path):
    path = _write(tmp_path / "features.json", [
        {"feature": "login", "passes": False, "note": "a"},
        {"feature": "search", "passes": True, "note": "b"},
    ])
    before = pass_ledger.load(path)
    pass_ledger.mark(path, "login", True)
    after = pass_ledger.load(path)
    assert pass_ledger.validate_pass_only(before, after) is True
    assert pass_ledger.decide(before, after) == "keep"

    pass_ledger.mark(path, "login", False)
    assert pass_ledger.decide(after, pass_ledger.load(path)) == "revert"
