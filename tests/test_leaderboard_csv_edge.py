"""Edge-case tests for superleader.leaderboard_csv.

These pin how the CSV reader behaves on the messy input a new user is
likely to feed it: empty or missing files, wrong types, unicode and
very long fields, odd line endings and paths, failing I/O, and
boundary scores.  Tests that found a bug say so in their docstring;
the fix landed in superleader/leaderboard_csv.py.
"""

import io
import os
from pathlib import Path

from superleader import leaderboard_csv


def test_empty_and_missing_input_returns_empty_mapping(tmp_path):
    """Empty or missing input reads as an empty board, never an error.

    A lead agent may start from a file that does not exist yet, so every
    flavour of nothing - no argument, blank text, an empty file, a
    header with no rows, a missing path - must come back as ``{}``.
    """
    missing = tmp_path / "missing.csv"

    assert leaderboard_csv.parse() == {}
    assert leaderboard_csv.parse(None) == {}
    assert leaderboard_csv.parse("") == {}
    assert leaderboard_csv.parse("  \n\t\r\n") == {}
    assert leaderboard_csv.parse(b"") == {}
    assert leaderboard_csv.parse(bytearray()) == {}
    assert leaderboard_csv.parse([]) == {}
    assert leaderboard_csv.parse("model,coding\n") == {}
    assert leaderboard_csv.parse("model,coding") == {}
    assert leaderboard_csv.parse(missing) == {}
    assert leaderboard_csv.parse(str(missing)) == {}
    assert leaderboard_csv.parse(path=missing) == {}


def test_directory_path_returns_empty_mapping(tmp_path):
    """A directory given where a file was expected reads as empty.

    Reading a directory raises an ``OSError`` subclass; the reader
    treats that like any other unreadable file instead of crashing.
    """
    assert leaderboard_csv.parse(tmp_path) == {}
    assert leaderboard_csv.parse(str(tmp_path)) == {}


def test_wrong_types_return_empty_mapping():
    """Unsupported source types read as empty instead of raising.

    Numbers, booleans, mappings and arbitrary objects are not CSV
    sources; falling back to their text form yields a header-only
    parse, which is ``{}``, and a stream whose ``read`` attribute is
    not even callable must not crash either.
    """

    class BadStream:
        read = 5

    class NoneStream:
        def read(self):
            return None

    assert leaderboard_csv.parse(123) == {}
    assert leaderboard_csv.parse(12.5) == {}
    assert leaderboard_csv.parse(True) == {}
    assert leaderboard_csv.parse(object()) == {}
    assert leaderboard_csv.parse({"model": "alpha"}) == {}
    assert leaderboard_csv.parse([1, 2, 3]) == {}
    assert leaderboard_csv.parse(BadStream()) == {}
    assert leaderboard_csv.parse(NoneStream()) == {}


def test_exploding_objects_return_empty_mapping():
    """Bug found: objects whose ``__str__``/``__fspath__`` raise escaped.

    The fallback ``str(source)`` and the path conversion propagated a
    ``RuntimeError`` from a hostile or broken object, crashing the
    caller.  A bad object now reads as empty, like a bad stream, and
    a stream handing back such an object is handled the same way.
    """

    class ExplodingStr:
        def __str__(self):
            raise RuntimeError("boom")

    class ExplodingPath(os.PathLike):
        def __fspath__(self):
            raise RuntimeError("boom")

    class ExplodingRead:
        def read(self):
            return ExplodingStr()

    assert leaderboard_csv.parse(ExplodingStr()) == {}
    assert leaderboard_csv.parse(ExplodingPath()) == {}
    assert leaderboard_csv.parse(ExplodingRead()) == {}


def test_unicode_names_and_tasks_parse():
    """Unicode model and task names survive untouched.

    Accented, CJK and emoji names, combining characters and even a
    lone surrogate (which can appear when text was decoded loosely)
    are ordinary characters to the parser and must round-trip, so a
    board titled in another language still matches its models.
    """
    text = (
        "model,café,模型\n"
        "módél-😀,90,80\n"
        "alpha,85,82\n"
    )
    assert leaderboard_csv.parse(text) == {
        "módél-😀": {"café": 90, "模型": 80},
        "alpha": {"café": 85, "模型": 82},
    }
    assert leaderboard_csv.parse("model,coding\néalpha,90\n") == {
        "éalpha": {"coding": 90}
    }
    assert leaderboard_csv.parse("model,coding\n\udcffalpha,90\n") == {
        "\udcffalpha": {"coding": 90}
    }


def test_invalid_utf8_bytes_are_replaced_and_parsing_continues():
    """Invalid utf-8 in bytes input is replaced, not fatal.

    Decoding uses replacement characters so one bad byte in a model
    name cannot lose the whole board; later rows still parse.
    """
    expected = {"\ufffdalpha": {"coding": 90}, "beta": {"coding": 80}}
    raw = b"model,coding\n\xffalpha,90\nbeta,80\n"

    assert leaderboard_csv.parse(raw) == expected
    assert leaderboard_csv.parse(io.BytesIO(raw)) == expected


def test_very_long_fields_parse_instead_of_raising():
    """Bug found: fields past the csv module's default size cap raised.

    ``csv.reader`` refuses fields over 131072 characters by default,
    so a very long model or task title crashed the parse with
    ``csv.Error``.  The cap is now raised before reading (the text is
    already in memory), long names parse in full, and a very long
    digit string used as a score is simply skipped.
    """
    long_model = "a" * 200_000
    long_task = "t" * 200_000

    text = "model,coding\n" + long_model + ",90\nbeta,80\n"
    assert leaderboard_csv.parse(text) == {
        long_model: {"coding": 90},
        "beta": {"coding": 80},
    }
    assert leaderboard_csv.parse("model," + long_task + "\nalpha,90\n") == {
        "alpha": {long_task: 90}
    }
    assert leaderboard_csv.parse(
        "model,coding\nalpha," + "9" * 200_000 + "\n"
    ) == {}


def test_cr_only_line_endings_parse():
    """Bug found: CR-only line endings raised ``csv.Error``.

    The reader was built on a text stream whose default newline
    handling rejects a bare carriage return ("new-line character seen
    in unquoted field").  Passing ``newline=""`` lets the csv parser
    handle CR, LF and CRLF itself, while a CR or LF inside a quoted
    field is still preserved as data.
    """
    expected = {"alpha": {"coding": 90}, "beta": {"coding": 80}}

    assert leaderboard_csv.parse("model,coding\ralpha,90\rbeta,80\r") == expected
    assert leaderboard_csv.parse(
        "model,coding\r\nalpha,90\r\nbeta,80\r\n"
    ) == expected
    assert leaderboard_csv.parse('model,coding\n"alpha\rbeta",90\n') == {
        "alpha\rbeta": {"coding": 90}
    }
    assert leaderboard_csv.parse('model,coding\n"alpha\nbeta",90\n') == {
        "alpha\nbeta": {"coding": 90}
    }


def test_control_and_malformed_rows_do_not_crash():
    """Control bytes and malformed rows are tolerated row by row.

    A NUL in a name, an unclosed quote, an all-commas row and blank
    lines must not lose unrelated rows or raise; each bad row is
    simply skipped (or, for the unclosed quote, yields no score).
    """
    assert leaderboard_csv.parse("model,coding\nbeta,80\nal\x00pha,90\n") == {
        "beta": {"coding": 80},
        "al\x00pha": {"coding": 90},
    }
    assert leaderboard_csv.parse('model,coding\n"alpha,90\n') == {}
    assert leaderboard_csv.parse("model,coding\n,,,\nalpha,90\n") == {
        "alpha": {"coding": 90}
    }
    assert leaderboard_csv.parse("model,coding\n\n  \nalpha,90\n\n") == {
        "alpha": {"coding": 90}
    }


def test_windows_style_paths(tmp_path):
    """Windows-style paths do not crash, and backslash names still read.

    A backslash-separated path (built below from a separator
    character, with no literal path written out) names no file here,
    so it reads as a missing file (``{}``) in both string and path
    form.  A real file whose name contains a backslash is found
    through its path string and path object alike.
    """
    sep = chr(92)
    missing = "data" + sep + "missing" + sep + "scores.csv"
    assert leaderboard_csv.parse(missing) == {}
    assert leaderboard_csv.parse(Path(missing)) == {}

    path = tmp_path / ("win" + sep + "style.csv")
    path.write_text("model,coding\nalpha,90\n", encoding="utf-8")
    expected = {"alpha": {"coding": 90}}
    assert leaderboard_csv.parse(str(path)) == expected
    assert leaderboard_csv.parse(path) == expected


def test_injected_path_read_failures_return_empty(tmp_path, monkeypatch):
    """Bug found: a non-``OSError`` failure reading a path propagated.

    File I/O is faked here (no real failure needed): an ``OSError``
    already read as empty, but a ``RuntimeError`` from the read -
    the kind a wrapping library can raise - escaped the narrow
    ``except`` and crashed the caller, for path objects and for
    existing-file path strings alike.  Both now read as empty.
    """
    path = tmp_path / "scores.csv"
    path.write_text("model,coding\nalpha,90\n", encoding="utf-8")

    def fail_oserror(self, *args, **kwargs):
        raise OSError("boom")

    def fail_runtime(self, *args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(Path, "read_text", fail_oserror)
    assert leaderboard_csv.parse(path) == {}
    assert leaderboard_csv.parse(str(path)) == {}

    monkeypatch.setattr(Path, "read_text", fail_runtime)
    assert leaderboard_csv.parse(path) == {}
    assert leaderboard_csv.parse(str(path)) == {}


def test_injected_stream_failures_return_empty():
    """A stream whose read fails reads as empty, whatever it raises.

    The module makes no network or subprocess calls, so a file-like
    source is the input boundary to fake: whether ``read`` raises an
    ``OSError`` or something else entirely, the board is empty and
    the caller is not crashed.
    """

    class OsStream:
        def read(self):
            raise OSError("boom")

    class RuntimeStream:
        def read(self):
            raise RuntimeError("boom")

    assert leaderboard_csv.parse(OsStream()) == {}
    assert leaderboard_csv.parse(RuntimeStream()) == {}


def test_csv_error_mid_stream_returns_rows_already_read(monkeypatch):
    """Bug found: a ``csv.Error`` mid-stream discarded rows already read.

    Rows before the failure are good data and keep counting; only the
    parse stops there.  The reader is faked to raise ``csv.Error``
    after two rows, the same failure class the CR-only and
    over-long-field bugs produced.
    """

    def fake_reader(_stream):
        def rows():
            yield ["model", "coding"]
            yield ["alpha", "90"]
            raise leaderboard_csv.csv.Error("boom")

        return rows()

    monkeypatch.setattr(leaderboard_csv.csv, "reader", fake_reader)
    assert leaderboard_csv.parse("model,coding\nalpha,90\n") == {
        "alpha": {"coding": 90}
    }


def test_bytes_like_sources_parse():
    """Bytes-like sources parse, including ``memoryview``.

    Bug found: a ``memoryview`` fell through to the ``str(source)``
    fallback and silently returned ``{}``.  Bytes, bytearray and
    memoryview are all accepted now, as are lists of lines in those
    forms.
    """
    expected = {"alpha": {"coding": 90}}
    raw = b"model,coding\nalpha,90\n"

    assert leaderboard_csv.parse(raw) == expected
    assert leaderboard_csv.parse(bytearray(raw)) == expected
    assert leaderboard_csv.parse(memoryview(raw)) == expected
    assert leaderboard_csv.parse(["model,coding", "alpha,90"]) == expected
    assert leaderboard_csv.parse([b"model,coding", b"alpha,90"]) == expected
    assert leaderboard_csv.parse(
        [memoryview(b"model,coding"), memoryview(b"alpha,90")]
    ) == expected


def test_long_form_shuffled_columns_ragged_rows_and_duplicates():
    """Long form works in any column order and tolerates ragged rows.

    Columns are found by header name, not position.  Rows with a
    blank score, a blank task kind or a missing model cell are
    skipped, and when the same (model, task) appears twice the last
    row wins.
    """
    text = (
        "score,task_kind,model\n"
        "90,coding,alpha\n"
        "80,math,alpha\n"
        "85,coding,beta\n"
        ",chat,beta\n"
        "70,,gamma\n"
        "60,chat\n"
        "91,coding,alpha\n"
    )
    assert leaderboard_csv.parse(text) == {
        "alpha": {"coding": 91, "math": 80},
        "beta": {"coding": 85},
    }


def test_wide_ragged_rows_and_blank_models():
    """Wide form tolerates short rows, extra cells and blank models.

    A short row simply has no score for the missing columns, extra
    cells past the header are ignored, a row with no model is
    skipped, and a model needs at least one numeric score to appear.
    """
    text = (
        "model,coding,math\n"
        "alpha,90\n"
        "beta,85,82,999\n"
        ",70,70\n"
        "gamma\n"
        "delta,,82\n"
    )
    assert leaderboard_csv.parse(text) == {
        "alpha": {"coding": 90},
        "beta": {"coding": 85, "math": 82},
        "delta": {"math": 82},
    }


def test_score_boundary_values():
    """Boundary scores parse to their obvious numeric values.

    Zero is a real score (not missing), ``-0`` is zero, and plain,
    signed, spaced, fractional and scientific spellings of the same
    value all land on the number a JSON numbers file would give.
    """
    text = (
        "model,coding\n"
        "zero,0\n"
        "negzero,-0\n"
        "negative,-5\n"
        "half,.5\n"
        "plus,+.5\n"
        "spaced, 90 \n"
        "sci,1e3\n"
        "decimal,90.0\n"
    )
    result = leaderboard_csv.parse(text)

    assert result == {
        "zero": {"coding": 0},
        "negzero": {"coding": 0},
        "negative": {"coding": -5},
        "half": {"coding": 0.5},
        "plus": {"coding": 0.5},
        "spaced": {"coding": 90},
        "sci": {"coding": 1000},
        "decimal": {"coding": 90},
    }
    assert type(result["zero"]["coding"]) is int


def test_non_finite_and_overflow_scores_are_skipped():
    """Non-finite and absurd scores are missing data, not errors.

    ``nan``/``inf`` spellings, an overflowing exponent, a digit
    string past the integer-conversion limit and a percent sign all
    skip their cell; the one ordinary score in the file still reads.
    """
    text = (
        "model,coding\n"
        "nanmodel,NaN\n"
        "infmodel,inf\n"
        "neginfmodel,-Infinity\n"
        "hugeexp,1e999\n"
        "hugedigits," + "9" * 5000 + "\n"
        "percent,90%\n"
        "good,42\n"
    )
    assert leaderboard_csv.parse(text) == {"good": {"coding": 42}}


def test_large_numbers_keep_their_precision():
    """Bug found: large numbers lost precision through ``float``.

    Converting every cell with ``float`` first rounded
    ``9007199254740993`` down to ``9007199254740992`` and turned an
    integral ``1e308`` into a giant int.  Digit strings now convert
    with ``int`` first so every digit survives, and a large integral
    float stays a float, matching what a JSON parser returns.
    """
    text = "model,big\nalpha,9007199254740993\nbeta," + "9" * 100 + "\n"
    assert leaderboard_csv.parse(text) == {
        "alpha": {"big": 9007199254740993},
        "beta": {"big": int("9" * 100)},
    }

    result = leaderboard_csv.parse("model,coding\nalpha,1e308\n")
    assert type(result["alpha"]["coding"]) is float
    assert result["alpha"]["coding"] == 1e308
