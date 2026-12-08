"""Tests for superleader.files_disjoint - two open briefs, one file.

Briefs name the files they own under FILES, but nothing compared those
lists across open rows, so two builders could be handed the same file.
These tests pin the comparison: shared files (including a file marked
``(new)`` on both sides) report the colliding pair, disjoint briefs
report nothing, and a file named only in a CHECK line is not a claim.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import brief as brief_mod
from superleader import files_disjoint as fd


def _text(title, files, check="python3 -m pytest -q"):
    """Build a well-formed brief text with the given title and FILES."""
    return brief_mod.build(
        title,
        "intent for the row with enough words to state what is wanted",
        "open rows noted with enough words to state what else is open",
        ["first checkable outcome stated in words for the row",
         "second checkable outcome stated in words for the row"],
        files,
        check,
    )


def _pairs(found):
    """Return found overlaps as plain reference pairs."""
    return [tuple(pair) for pair in found]


# --- the headline behaviour: shared files collide, disjoint files do not -----


def test_shared_file_reports_the_pair():
    briefs = [
        {"id": "row-a", "files": ["superleader/alpha.py", "tests/test_alpha.py"]},
        {"id": "row-b", "files": ["superleader/beta.py", "tests/test_alpha.py"]},
    ]
    found = fd.overlaps(briefs)
    assert _pairs(found) == [("row-a", "row-b")]
    assert found[0].files == ["tests/test_alpha.py"]


def test_disjoint_briefs_return_an_empty_list():
    briefs = [
        {"id": "row-a", "files": ["superleader/alpha.py (new)", "tests/test_alpha.py (new)"]},
        {"id": "row-b", "files": ["superleader/beta.py (new)", "tests/test_beta.py (new)"]},
        {"id": "row-c", "files": ["docs/alpha.md"]},
    ]
    assert fd.overlaps(briefs) == []
    assert fd.is_disjoint(briefs) is True


def test_new_marker_in_two_briefs_counts_as_an_overlap():
    briefs = [
        {"id": "row-a", "files": ["superleader/alpha.py (new)"]},
        {"id": "row-b", "files": ["superleader/alpha.py (new)"]},
    ]
    found = fd.overlaps(briefs)
    assert _pairs(found) == [("row-a", "row-b")]
    assert fd.is_disjoint(briefs) is False


def test_new_marker_against_plain_entry_counts_as_an_overlap():
    briefs = [
        {"id": "row-a", "files": ["superleader/alpha.py (new)"]},
        {"id": "row-b", "files": ["superleader/alpha.py"]},
    ]
    assert _pairs(fd.overlaps(briefs)) == [("row-a", "row-b")]


def test_every_colliding_pair_is_reported_in_input_order():
    briefs = [
        {"id": "row-a", "files": ["one.py", "two.py", "solo_a.py"]},
        {"id": "row-b", "files": ["two.py", "three.py"]},
        {"id": "row-c", "files": ["three.py", "one.py"]},
    ]
    found = fd.overlaps(briefs)
    assert _pairs(found) == [("row-a", "row-b"), ("row-a", "row-c"), ("row-b", "row-c")]
    assert found[0].files == ["two.py"]
    assert found[1].files == ["one.py"]
    assert found[2].files == ["three.py"]


def test_multiple_shared_files_keep_first_brief_order():
    briefs = [
        {"id": "row-a", "files": ["zeta.py", "alpha.py", "mid.py"]},
        {"id": "row-b", "files": ["mid.py", "zeta.py"]},
    ]
    found = fd.overlaps(briefs)
    assert found[0].files == ["zeta.py", "mid.py"]


def test_a_brief_never_overlaps_itself():
    # Repeating a file inside one brief is sloppy, not a collision.
    assert fd.overlaps([{"id": "row-a", "files": ["a.py", "a.py (new)"]}]) == []
    assert fd.overlaps([["a.py", "a.py"]]) == []


def test_empty_single_and_fileless_inputs_overlap_nothing():
    assert fd.overlaps([]) == []
    assert fd.overlaps(None) == []
    assert fd.overlaps([{"id": "row-a", "files": ["a.py"]}]) == []
    assert fd.overlaps("FILES: a.py\n") == []
    assert fd.overlaps([{"id": "row-a", "files": []}, {"id": "row-b", "files": "none"}]) == []
    assert fd.is_disjoint([]) is True


def test_same_directory_is_not_a_shared_file():
    briefs = [
        {"id": "row-a", "files": ["superleader/alpha.py"]},
        {"id": "row-b", "files": ["superleader/beta.py"]},
    ]
    assert fd.overlaps(briefs) == []


# --- brief texts: the FILES section (and only it) is the claim ----------------


def test_brief_texts_from_build_collide_on_files():
    first = _text("Row A", ["superleader/alpha.py (new)", "tests/test_alpha.py (new)"])
    second = _text("Row B", ["superleader/alpha.py (new)"])
    found = fd.overlaps([first, second])
    assert _pairs(found) == [("Row A", "Row B")]
    assert found[0].files == ["superleader/alpha.py"]


def test_parsed_brief_dicts_collide_on_files():
    briefs = [
        brief_mod.parse(_text("Row A", ["superleader/alpha.py (new)"])),
        brief_mod.parse(_text("Row B", ["superleader/alpha.py (new)", "docs/beta.md"])),
    ]
    assert _pairs(fd.overlaps(briefs)) == [("Row A", "Row B")]


def test_file_named_only_in_check_line_is_not_a_claim():
    first = _text("Row A", ["superleader/alpha.py"], check="python3 -m pytest tests/test_alpha.py -q")
    second = _text("Row B", ["superleader/beta.py"], check="python3 -m pytest tests/test_alpha.py -q")
    assert fd.overlaps([first, second]) == []


def test_handwritten_brief_text_bullet_files():
    first = "INTENT: enough words here to state the intent of this row clearly\nFILES:\n- a.py (new)\n- b.py (new)\nCHECK: pytest -q\n"
    second = "INTENT: enough words here to state the intent of this row clearly\nFILES: b.py (new), c.py\nCHECK: pytest -q\n"
    found = fd.overlaps([first, second])
    assert len(found) == 1
    assert found[0].files == ["b.py"]
    assert found[0] == (0, 1)


def test_prose_string_brief_claims_no_files():
    # A bare sentence is not a file list, however similar its first word.
    assert fd.files_of("just some prose words here") == []
    assert fd.overlaps(["just some prose words", "just some other words"]) == []
    assert fd._looks_like_file_list("a.py, b.py (new)") is True
    assert fd._looks_like_file_list("- a.py\n- b.py") is True
    assert fd._looks_like_file_list("just some prose words") is False


def test_brief_text_without_files_section_claims_nothing():
    with_parts = "INTENT: enough words here to state the intent of this row clearly\nDONE WHEN: the thing is done and checked\n"
    assert fd.files_of(with_parts) == []
    assert fd.overlaps([with_parts, "FILES: a.py\n"]) == []


# --- input shapes: dicts, tuples, file lists, mappings, objects --------------


def test_plain_file_lists_use_index_references():
    found = fd.overlaps([["a.py", "b.py"], ["b.py", "c.py"], ["d.py"]])
    assert _pairs(found) == [(0, 1)]
    assert found[0].files == ["b.py"]


def test_tuple_briefs_carry_their_reference():
    briefs = [("row-a", ["a.py", "b.py"]), ("row-b", "b.py (new)")]
    found = fd.overlaps(briefs)
    assert _pairs(found) == [("row-a", "row-b")]
    assert found[0].files == ["b.py"]


def test_mapping_of_reference_to_brief():
    briefs = {
        "row-a": ["a.py (new)"],
        "row-b": {"files": ["a.py (new)", "b.py"]},
        "row-c": ["c.py"],
    }
    found = fd.overlaps(briefs)
    assert _pairs(found) == [("row-a", "row-b")]


def test_wrapper_dict_of_briefs():
    briefs = {"briefs": [{"id": "row-a", "files": ["a.py"]}, {"id": "row-b", "files": ["a.py"]}]}
    assert _pairs(fd.overlaps(briefs)) == [("row-a", "row-b")]


def test_object_briefs_with_files_attribute():
    class Row:
        """A minimal stand-in for an object-shaped brief."""

        def __init__(self, row_id, files):
            """Store the row reference and its file list."""
            self.id = row_id
            self.files = files

    found = fd.overlaps([Row("row-a", ["a.py"]), Row("row-b", ["a.py (new)"])])
    assert _pairs(found) == [("row-a", "row-b")]


def test_dict_brief_with_text_entry_and_title_reference():
    briefs = [
        {"title": "First row", "text": "FILES: a.py (new)\nCHECK: pytest -q\n"},
        {"title": "Second row", "files": ["a.py"]},
    ]
    assert _pairs(fd.overlaps(briefs)) == [("First row", "Second row")]


def test_briefs_passed_as_separate_arguments():
    first = {"id": "row-a", "files": ["a.py"]}
    second = {"id": "row-b", "files": ["a.py"]}
    assert _pairs(fd.overlaps(first, second)) == [("row-a", "row-b")]
    assert _pairs(fd.overlaps(["a.py"], ["a.py"])) == [(0, 1)]


def test_generator_of_briefs():
    briefs = (item for item in [{"files": ["a.py"]}, {"files": ["a.py"]}])
    assert _pairs(fd.overlaps(briefs)) == [(0, 1)]


# --- path normalisation --------------------------------------------------------


def test_path_spellings_of_the_same_file_collide():
    briefs = [
        {"id": "row-a", "files": ["./superleader/alpha.py", "superleader//beta.py"]},
        {"id": "row-b", "files": ["superleader\\alpha.py", "superleader/beta.py (new)"]},
    ]
    found = fd.overlaps(briefs)
    assert len(found) == 1
    assert found[0].files == ["superleader/alpha.py", "superleader/beta.py"]


def test_clean_entry_helper():
    clean = fd._clean_entry
    assert clean("superleader/alpha.py (new)") == "superleader/alpha.py"
    assert clean("(new) superleader/alpha.py") == "superleader/alpha.py"
    assert clean("- `superleader/alpha.py`") == "superleader/alpha.py"
    assert clean("**superleader/alpha.py**") == "superleader/alpha.py"
    assert clean("./superleader/alpha.py") == "superleader/alpha.py"
    assert clean("superleader/alpha.py - the alpha module") == "superleader/alpha.py"
    assert clean("superleader/alpha.py (new) — the alpha module") == "superleader/alpha.py"
    assert clean("none") is None
    assert clean("") is None
    assert clean(None) is None
    assert clean("CHECK: pytest -q") is None


def test_split_entries_helper():
    assert fd._split_entries("a.py, b.py\nc.py;d.py") == ["a.py", "b.py", "c.py", "d.py"]
    assert fd._split_entries(["a.py, b.py", ["c.py"]]) == ["a.py", "b.py", "c.py"]
    assert fd._split_entries("a.py b.py") == ["a.py", "b.py"]
    assert fd._split_entries("a.py (new) b.py (new)") == ["a.py (new)", "b.py (new)"]
    # A prose aside after the path is not split into more entries.
    assert fd._split_entries("a.py the alpha module") == ["a.py the alpha module"]
    assert fd._split_entries(None) == []
    assert fd._split_entries("") == []
    assert fd.files_of({"files": "a.py b.py"}) == ["a.py", "b.py"]
    assert fd.files_of("FILES: a.py b.py\nCHECK: pytest -q\n") == ["a.py", "b.py"]


def test_files_of_helper_reads_every_shape():
    assert fd.files_of("FILES: a.py (new), b.py\nCHECK: pytest b.py\n") == ["a.py", "b.py"]
    assert fd.files_of({"files": ["- a.py (new)", "b.py"]}) == ["a.py", "b.py"]
    assert fd.files_of({"files": "a.py, b.py"}) == ["a.py", "b.py"]
    assert fd.files_of(("row-a", ["a.py"])) == ["a.py"]
    assert fd.files_of(["a.py", "a.py (new)", "./a.py"]) == ["a.py"]
    assert fd.files_of(_text("Row A", ["- a.py (new)"])) == ["a.py"]


def test_reference_helper_prefers_id_then_title_then_index():
    assert fd._reference({"id": "row-a", "title": "Title A"}, 3)[0] == "row-a"
    assert fd._reference({"title": "Title A"}, 3)[0] == "Title A"
    assert fd._reference({"files": ["a.py"]}, 3)[0] == 3
    assert fd._reference("# Heading Title\nFILES: a.py\n", 2)[0] == "Heading Title"
    assert fd._reference(("row-a", ["a.py"]), 2)[0] == "row-a"
    assert fd._reference(["a.py"], 2, override="row-x")[0] == "row-x"


def test_manual_files_reader_stops_at_check():
    text = "FILES:\n- a.py (new)\n- b.py\nCHECK: pytest tests/test_a.py\n- not-a-file.py\n"
    assert fd._manual_files_from_text(text) == ["a.py", "b.py"]


# --- the Overlap pair itself ----------------------------------------------------


def _one_overlap():
    """Return a single overlap between row-a and row-b over a.py."""
    briefs = [
        {"id": "row-a", "files": ["a.py (new)", "only_a.py"]},
        {"id": "row-b", "files": ["a.py (new)"]},
    ]
    return fd.overlaps(briefs)[0]


def test_overlap_is_a_two_pair_carrying_shared_files():
    pair = _one_overlap()
    assert isinstance(pair, tuple)
    assert len(pair) == 2
    assert tuple(pair) == ("row-a", "row-b")
    assert pair[0] == "row-a" and pair[1] == "row-b"
    assert pair.first == "row-a" and pair.second == "row-b"
    assert pair.files == ["a.py"]
    assert pair.shared_files == ["a.py"]
    assert pair[2] == ["a.py"]


def test_overlap_supports_mapping_access():
    pair = _one_overlap()
    assert pair["first"] == "row-a"
    assert pair["a"] == "row-a"
    assert pair["brief_b"] == "row-b"
    assert pair["files"] == ["a.py"]
    assert pair["shared_files"] == ["a.py"]
    assert pair.get("second") == "row-b"
    assert pair.get("missing", "fallback") == "fallback"
    assert pair.keys() == ["first", "second", "files"]
    assert dict(pair.items()) == {"first": "row-a", "second": "row-b", "files": ["a.py"]}
    assert "a.py" in pair
    assert "files" in pair


def test_overlap_compares_equal_to_the_shapes_callers_use():
    briefs = [
        {"id": "row-a", "files": ["a.py"]},
        {"id": "row-b", "files": ["a.py"]},
    ]
    found = fd.overlaps(briefs)
    assert found == [("row-a", "row-b")]
    assert found == [(briefs[0], briefs[1])]
    assert found == [(0, 1)]
    assert found == [("row-a", "row-b", ["a.py"])]
    assert found == [{"first": "row-a", "second": "row-b", "files": ["a.py"]}]
    assert found == [{"a": "row-a", "b": "row-b", "shared": ["a.py"]}]
    assert ("row-a", "row-b") in found
    assert hash(found[0]) == hash(("row-a", "row-b"))


def test_overlap_does_not_compare_equal_to_other_pairs():
    pair = _one_overlap()
    assert pair != ("row-a", "row-c")
    assert pair != ("row-a", "row-b", ["other.py"])
    assert pair != {"first": "row-a", "second": "row-b", "files": ["other.py"]}
    assert pair != "row-a"
    assert pair != 42


def test_overlap_repr_names_the_pair_and_files():
    text = repr(_one_overlap())
    assert "row-a" in text and "row-b" in text and "a.py" in text


def test_helpers_for_matching():
    assert fd._shared_matches(["./a.py (new)"], ["a.py"]) is True
    assert fd._shared_matches("a.py", ["a.py"]) is True
    assert fd._shared_matches(["a.py"], ["b.py"]) is False
    assert fd._shared_matches(None, []) is True
    assert fd._value_matches("row-a", ("row-a", 0)) is True
    assert fd._value_matches("1", (0, 1)) is True
    assert fd._value_matches("row-z", ("row-a", 0)) is False


def test_overlapping_pairs_alias_matches_overlaps():
    briefs = [{"files": ["a.py"]}, {"files": ["a.py"]}]
    assert fd.overlapping_pairs(briefs) == fd.overlaps(briefs)
    assert _pairs(fd.overlapping_pairs(briefs)) == [(0, 1)]
