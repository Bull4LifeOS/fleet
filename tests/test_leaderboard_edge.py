import io
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import leaderboard


def test_empty_and_blank_sources(tmp_path):
    """Every empty source shape yields an empty mapping instead of raising."""
    empty_file = tmp_path / "empty.json"
    empty_file.write_text("", encoding="utf-8")
    blank_file = tmp_path / "blank.json"
    blank_file.write_text(" \n\t\r\n", encoding="utf-8")

    sources = (
        None, "", "  \n\t", b"", bytearray(), {}, [], (),
        io.StringIO(""), io.BytesIO(b""),
        empty_file, str(empty_file), blank_file, str(blank_file),
    )
    for source in sources:
        assert leaderboard.parse(source) == {}

    assert leaderboard.load(None) == {}
    assert leaderboard.read_json("") == {}
    assert leaderboard.normalize([]) == {}


def test_missing_invalid_and_directory_paths(tmp_path):
    """Missing files, invalid JSON files and directories all parse to {}."""
    missing = tmp_path / "missing.json"
    invalid = tmp_path / "invalid.json"
    invalid.write_text("{this is not json", encoding="utf-8")
    directory = tmp_path / "a-directory"
    directory.mkdir()

    for source in (
        missing, str(missing), invalid, str(invalid),
        directory, str(directory),
    ):
        assert leaderboard.parse(source) == {}


def test_wrong_top_level_types_are_ignored():
    """Scalars and unsupported containers are ignored rather than raising."""
    sources = (
        42,
        3.14,
        True,
        False,
        object(),
        (item for item in (1, 2)),
        {1, 2, 3},
        b"\xff\xfe",
        {"m": object()},
        [1, "x", None, object()],
    )
    for source in sources:
        assert leaderboard.parse(source) == {}


def test_unicode_and_very_long_labels_are_preserved():
    """Unicode titles and long names survive unchanged as mapping keys."""
    model = "模型-α🚀"
    task = "数学/推理"
    assert leaderboard.parse({model: {task: 9.5}}) == {model: {task: 9.5}}

    long_model = "m" * 10000
    long_task = "t" * 10000
    result = leaderboard.parse([
        {"model": long_model, "task": long_task, "score": 1},
    ])
    assert result == {long_model: {long_task: 1}}


def test_windows_style_paths_do_not_crash(tmp_path):
    """Windows and UNC style paths are treated as missing files, not errors."""
    for source in (
        r"C:\Users\someone\leaderboard.json",
        "C:/Users/someone/leaderboard.json",
        r"\\server\share\board.json",
    ):
        assert leaderboard.parse(source) == {}

    # On POSIX a backslash is a valid filename character; it must still read.
    backslash_file = tmp_path / r"C:\temp\board.json"
    backslash_file.write_text(json.dumps({"m": {"t": 1}}), encoding="utf-8")
    assert leaderboard.parse(str(backslash_file)) == {"m": {"t": 1}}


def test_io_failures_return_empty_mapping(tmp_path, monkeypatch):
    """An injected read failure is swallowed and yields an empty mapping."""
    path = tmp_path / "board.json"
    path.write_text('{"m": {"t": 1}}', encoding="utf-8")

    def failing_read(*args, **kwargs):
        raise OSError("injected read failure")

    monkeypatch.setattr(leaderboard.Path, "read_text", failing_read)
    assert leaderboard.parse(path) == {}
    assert leaderboard.parse(str(path)) == {}

    class BrokenReader:
        def read(self):
            raise OSError("injected read failure")

    assert leaderboard.parse(BrokenReader()) == {}

    def failing_exists(*args, **kwargs):
        raise OSError("injected stat failure")

    monkeypatch.setattr(leaderboard.Path, "exists", failing_exists)
    assert leaderboard.parse(path) == {}
    assert leaderboard.parse(str(path)) == {}


def test_utf8_bom_json_is_accepted(tmp_path):
    """Found bug: valid JSON with a UTF-8 BOM was silently parsed as {}."""
    payload = {"模型": {"数学": 1}}
    text = json.dumps(payload, ensure_ascii=False)
    encoded = ("\ufeff" + text).encode("utf-8")

    bom_file = tmp_path / "bom.json"
    bom_file.write_bytes(encoded)

    assert leaderboard.parse(bom_file) == payload
    assert leaderboard.parse(str(bom_file)) == payload
    assert leaderboard.parse(encoded) == payload
    assert leaderboard.parse("\ufeff" + text) == payload
    assert leaderboard.parse(io.StringIO("\ufeff" + text)) == payload


def test_null_blank_and_non_scalar_labels_are_skipped():
    """Found bug: a null model *field* fell back to the task name and a null
    task *field* became the literal key "None"; blank and composite field
    labels leaked through as well.  Only record fields are strict here --
    mapping keys keep their historical string form (next test)."""
    data = [
        {"model": None, "task": "a", "score": 1},
        {"model": "", "task": "b", "score": 2},
        {"model": "   ", "task": "c", "score": 3},
        {"model": "m", "task": None, "score": 4},
        {"model": "m", "task": "", "score": 5},
        {"model": "m", "task": "   ", "score": 6},
        {"model": "m", "task": "keep", "score": 7},
        {"model": ["m"], "task": {"t": 1}, "score": 8},
    ]
    assert leaderboard.parse(data) == {"m": {"keep": 7}}

    # The same malformed record shapes at object level.
    assert leaderboard.parse({"model": None, "task": "x", "score": 1}) == {}
    assert leaderboard.parse({"model": "m", "task": None, "score": 1}) == {}
    assert leaderboard.parse([{"model": ["m"], "task": {}, "score": 1}]) == {}


def test_mapping_keys_are_stringified_as_before():
    """Dict keys keep the parser's historical string form.

    ``model_pipeline`` pins this: it reads the task kinds a board publishes
    from the parsed mapping, so ``42`` must become ``"42"`` and ``None``
    ``"None"`` -- dropping them here would silently drop those task kinds
    downstream (the two runner failures this test guards against).
    """
    assert leaderboard.parse({"m": {42: 5, None: 6}}) == {
        "m": {"42": 5, "None": 6},
    }
    assert leaderboard.parse({"m": {"": 1, "ok": 3}}) == {
        "m": {"": 1, "ok": 3},
    }
    assert leaderboard.parse({42: {"coding": 5}}) == {"42": {"coding": 5}}


def test_self_referential_input_does_not_raise():
    """Found bug: a self-referential board recursed until RecursionError
    escaped ``parse``; it now fails closed with what was parsed so far."""
    board = {}
    board["self"] = board
    assert leaderboard.parse(board) == {}

    scores = {}
    scores["x"] = scores
    assert leaderboard.parse({"m": {"scores": scores}}) == {}


def test_boundary_and_non_finite_scores():
    """Boundary scores survive; bools do not count as scores.

    Non-finite scores stay published too: ``model_pipeline`` derives its
    task-kind slots from this mapping and turns an inf/nan score into an
    unassigned (``None``) slot, so filtering them here would silently drop
    the task kind -- one of the two runner failures this guards against.
    The JSON-safe guarantee belongs to that public result, which holds ids,
    not raw scores.
    """
    data = {
        "m": {
            "zero": 0,
            "negative": -7,
            "huge": 10 ** 30,
            "tiny": 5e-324,
            "flag": True,
        },
    }
    assert leaderboard.parse(data) == {
        "m": {
            "zero": 0,
            "negative": -7,
            "huge": 10 ** 30,
            "tiny": 5e-324,
        },
    }

    result = leaderboard.parse({
        "m": {
            "nan": float("nan"),
            "posinf": float("inf"),
            "neginf": float("-inf"),
            "ok": 2,
        },
    })
    assert set(result) == {"m"}
    assert set(result["m"]) == {"nan", "posinf", "neginf", "ok"}
    assert math.isnan(result["m"]["nan"])
    assert result["m"]["posinf"] == float("inf")
    assert result["m"]["neginf"] == float("-inf")
    assert result["m"]["ok"] == 2

    # Python's JSON decoder accepts the non-standard NaN token; the task
    # kind stays published alongside the usable score.
    parsed = leaderboard.parse('{"m": {"nan": NaN, "ok": 2}}')
    assert set(parsed["m"]) == {"nan", "ok"}
    assert math.isnan(parsed["m"]["nan"])
    assert parsed["m"]["ok"] == 2


def test_pathological_long_strings_do_not_raise():
    """Very long non-path text and path-like strings fail closed."""
    assert leaderboard.parse("x" * 200000) == {}
    assert leaderboard.parse("C:" + (r"\a" * 100000)) == {}

    model = "m" * 50000
    assert leaderboard.parse({model: {"t": 1}}) == {model: {"t": 1}}


def test_leaderboard_class_and_aliases_on_bad_input(tmp_path):
    """The dict wrapper and module aliases handle empty/bad sources."""
    missing = tmp_path / "missing.json"

    empty = leaderboard.Leaderboard()
    assert empty == {}
    assert empty.to_dict() == {}

    for source in (None, 17, missing, str(missing), "{", "", []):
        board = leaderboard.Leaderboard(source)
        assert board == {}
        assert board.data == {}
        assert board.scores == {}
        assert board.models == {}
        assert board.to_dict() == {}

    assert leaderboard.parse_file(missing) == {}
    assert leaderboard.from_path("") == {}
    assert leaderboard.load_leaderboard("{") == {}
    assert leaderboard.normalize(42) == {}
