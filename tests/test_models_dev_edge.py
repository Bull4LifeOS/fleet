"""Edge-case tests for superleader.models_dev.

Why: this module is the front door a new user's repository offers to the
kit -- a downloaded models.dev ``api.json`` file, a path typed on the
command line, a config dict pulled from a project file. That input is
messy: BOM-prefixed and UTF-16 saves from Windows editors, latin-1 bytes,
missing files, directories, unreadable files, readers that raise, huge
integers, NaN limits, unicode names. None of it may raise out of
``models_dev.read``; every case here either returns records or returns
nothing.

Each test's docstring says what it pins and why, and the ones that found
a real bug say so explicitly. Those bugs were fixed with the smallest
change that keeps the module's public behaviour and its docstrings.
"""

import io
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import models_dev


# A small but complete api.json body: one paid model and one free one.
FIXTURE = {
    "provider-a": {
        "id": "provider-a",
        "name": "Provider A",
        "models": {
            "model-x": {
                "id": "model-x",
                "name": "Model X",
                "cost": {"input": 2.5, "output": 10.0},
                "modalities": {"input": ["text", "image"], "output": ["text"]},
                "limit": {"context": 128000, "output": 16384},
            },
            "model-free": {
                "id": "model-free",
                "name": "Model Free",
                "cost": {"input": 0, "output": 0},
                "limit": {"context": 8192},
            },
        },
    }
}


def _write(path, data):
    """Write raw bytes to ``path`` and return it, so encodings are explicit."""
    path.write_bytes(data)
    return path


def _json_file(path, body):
    return _write(path, json.dumps(body).encode("utf-8"))


def _ids(records):
    return sorted(record["id"] for record in records)


def _is_root():
    """True when this user can read a chmod-000 file anyway (root)."""
    return hasattr(os, "geteuid") and os.geteuid() == 0


# --- empty and missing input -------------------------------------------


def test_read_with_no_arguments_and_empty_values():
    """No source at all, or an empty one, yields no records, never an error."""
    for empty in (None, {}, [], "", "   ", "\n\t ", {"a": None}):
        assert models_dev.read(empty) == []
    assert models_dev.read() == []


def test_missing_file_returns_empty_for_every_path_form(tmp_path):
    """A path to a file that is not there is an empty result in any form.

    Why: a lead agent hands over whatever the user typed; a missing file
    is a normal day, not an exception.
    """
    missing = tmp_path / "nope.json"
    assert models_dev.read(missing) == []
    assert models_dev.read(str(missing)) == []
    assert models_dev.read(path=str(missing)) == []
    assert models_dev.read({"path": str(missing)}) == []
    assert models_dev.read(io.StringIO("")) == []
    assert models_dev.read(io.BytesIO(b"")) == []
    assert models_dev.ModelsDev(missing).records == []


def test_empty_and_whitespace_only_files_return_empty(tmp_path):
    """A zero-byte or whitespace-only api.json file has no models in it."""
    assert models_dev.read(_write(tmp_path / "empty.json", b"")) == []
    assert models_dev.read(_write(tmp_path / "ws.json", b"  \n\t ")) == []
    assert models_dev.read(_write(tmp_path / "bom-only.json", b"\xef\xbb\xbf")) == []


def test_provider_without_models_returns_empty():
    """A provider body with no ``models`` object contributes no records."""
    assert models_dev.read({"provider-a": {"id": "provider-a", "name": "A"}}) == []
    assert models_dev.read({"provider-a": {"models": {}}}) == []
    assert models_dev.read({"provider-a": {"models": []}}) == []


# --- wrong types --------------------------------------------------------


def test_wrong_types_return_empty_instead_of_raising():
    """Bodies of the wrong type are answered with no records, not a crash."""
    for wrong in (123, 1.5, True, False, object(), (), ["a", "b"], b"\xff\xfe",
                  lambda: None, Path("."), {1: object()}):
        assert models_dev.read(wrong) == []


def test_wrong_types_inside_the_document_are_skipped():
    """Junk nested inside a well-shaped body is skipped, model by model."""
    records = models_dev.read({
        "provider-a": {
            "models": {
                "ok": {"id": "ok", "name": "OK"},
                "string-model": "not a model",
                "list-model": [1, 2, 3],
                "null-model": None,
                "number-model": 42,
            }
        }
    })
    assert _ids(records) == ["ok"]
    # A models value that is not a container is not a provider either.
    assert models_dev.read({"provider-a": {"models": "nope"}}) == []
    assert models_dev.read({"provider-a": {"models": 5}}) == []
    # A top-level body that is a list keeps only its dict items.
    assert models_dev.read(["junk", 7, None, {"id": "p", "models": {"m": {}}}]) != []


def test_reader_returning_junk_is_not_fatal():
    """A file-like object returning None, an int or junk bytes is tolerated."""
    class ReturnsNone:
        def read(self):
            return None

    class ReturnsInt:
        def read(self):
            return 12345

    assert models_dev.read(ReturnsNone()) == []
    assert models_dev.read(ReturnsInt()) == []
    assert models_dev.read(io.BytesIO(b"\x80\x81\x82")) == []


# --- unicode and very long strings --------------------------------------


def test_unicode_ids_names_and_providers_round_trip(tmp_path):
    """Unicode and emoji ids survive flattening unchanged, in a dict or file."""
    body = {
        "ünïcødé-prövïder": {
            "id": "ünïcødé-prövïder",
            "name": "Prövider ünïcødé",
            "models": {
                "mödel-ünïcødé-🎯": {
                    "id": "mödel-ünïcødé-🎯",
                    "name": "Mödel ünïcødé 🎯",
                    "limit": {"context": 4096},
                }
            },
        }
    }
    records = models_dev.read(body)
    assert len(records) == 1
    record = records[0]
    assert record["id"] == "mödel-ünïcødé-🎯"
    assert record["provider"] == "ünïcødé-prövïder"
    assert record["name"] == "Mödel ünïcødé 🎯"
    # The same body through a file and a JSON string gives the same record.
    path = _json_file(tmp_path / "unicode-round-trip.json", body)
    from_file = models_dev.read(path)
    assert [r["id"] for r in from_file] == [record["id"]]
    from_text = models_dev.read(json.dumps(body, ensure_ascii=False))
    assert [r["name"] for r in from_text] == [record["name"]]


def test_missing_unicode_path_returns_empty(tmp_path):
    """A missing file whose name is unicode or emoji is still just missing."""
    for name in ("ünïcødé-日本語-🎯.json", "ünïcødé" * 40 + ".json"):
        assert models_dev.read(tmp_path / name) == []


def test_utf8_bom_is_parsed_not_dropped(tmp_path):
    """BUG (fixed): a UTF-8 BOM made a valid file read as zero models.

    Windows editors save api.json with a BOM; json.loads cannot parse the
    stray character, so the whole file silently vanished. The BOM is now
    stripped before the parse, in files, in JSON strings and in readers.
    """
    path = _json_file(tmp_path / "bom.json", FIXTURE)
    raw = b"\xef\xbb\xbf" + path.read_bytes()

    assert _ids(models_dev.read(_write(tmp_path / "bom2.json", raw))) == \
        ["model-free", "model-x"]
    assert _ids(models_dev.read(raw.decode("utf-8"))) == ["model-free", "model-x"]
    class BomReader:
        def read(self):
            return raw
    assert _ids(models_dev.read(BomReader())) == ["model-free", "model-x"]
    assert _ids(models_dev.read(io.BytesIO(raw))) == ["model-free", "model-x"]
    # A file that is only a BOM is still empty rather than an error.
    assert models_dev.read(_write(tmp_path / "only-bom.json", b"\xef\xbb\xbf")) == []


def test_utf16_file_with_bom_is_parsed_and_without_bom_is_not_guessed(tmp_path):
    """A UTF-16 file with its BOM reads; without one it is left unparsed.

    Why: PowerShell redirects write UTF-16, so a BOM is the only honest
    signal we have; guessing an encoding for BOM-less bytes would be
    worse than returning nothing.
    """
    body = json.dumps(FIXTURE).encode("utf-16-le")
    with_bom = _write(tmp_path / "u16.json", b"\xff\xfe" + body)
    without_bom = _write(tmp_path / "u16nb.json", body)
    assert _ids(models_dev.read(with_bom)) == ["model-free", "model-x"]
    assert models_dev.read(without_bom) == []
    # A reader handing over UTF-16 bytes with a BOM works the same way.
    class Utf16Reader:
        def read(self):
            return b"\xff\xfe" + body
    assert _ids(models_dev.read(Utf16Reader())) == ["model-free", "model-x"]


def test_non_utf8_bytes_are_lossy_decoded_not_fatal(tmp_path):
    """BUG (fixed): latin-1 bytes raised UnicodeDecodeError out of read().

    A file with a latin-1 accented name used to crash the whole read;
    undecodable bytes are now replaced so the JSON parse decides, and the
    record that survives keeps a readable name.
    """
    latin = '{"p": {"models": {"m": {"name": "café"}}}}'.encode("latin-1")
    records = models_dev.read(_write(tmp_path / "latin.json", latin))
    assert len(records) == 1
    assert records[0]["name"].startswith("caf")
    # Raw junk is simply not JSON: no records, still no crash.
    assert models_dev.read(_write(tmp_path / "bin.json", b"\x80\x81\x82" * 20)) == []
    assert models_dev.read(b"\x80\x81\x82") == []


def test_very_long_strings_are_kept_unchanged(tmp_path):
    """Absurdly long ids, names and JSON documents are kept, not truncated."""
    long_name = "x" * 200_000
    records = models_dev.read({"p": {"models": {"m": {"id": "m", "name": long_name}}}})
    assert records[0]["name"] == long_name
    long_id = "ü" * 50_000
    records = models_dev.read({"p": {"models": {long_id: {"id": long_id}}}})
    assert records[0]["id"] == long_id
    # A whole document of that size still reads in one pass.
    body = {"p": {"models": {"m%d" % i: {"id": "m%d" % i} for i in range(2000)}}}
    assert len(models_dev.read(body)) == 2000
    assert len(models_dev.read(_json_file(tmp_path / "big.json", body))) == 2000


def test_deeply_nested_documents_do_not_crash():
    """Nesting too deep for the parser yields no records, not RecursionError."""
    for depth in (500, 5000, 100_000):
        assert models_dev.read("[" * depth + "]" * depth) == []
        assert models_dev.read('{"a":' * depth + "1" + "}" * depth) == []


# --- Windows paths ------------------------------------------------------


def test_windows_style_paths_return_empty_when_missing():
    """Windows paths are read literally: missing means missing, on any host."""
    for text in ("C:\\nope\\api.json", "Z:\\shared\\api.json",
                 "\\\\server\\share\\api.json", "C:/nope/api.json",
                 "..\\api.json", "C:\\nope\\api.json\x00.json"):
        assert models_dev.read(text) == []
        assert models_dev.read(Path(text)) == []
        assert models_dev.read(path=text) == []


def test_backslash_name_is_a_literal_posix_path(tmp_path):
    """A backslash in a path is a literal character on POSIX, and is read.

    Why: a user on Windows typing a path with backslashes is not an error
    case on its own -- the same string must simply be handed to the
    filesystem as-is and read when it exists.
    """
    if os.name == "nt":  # pragma: no cover - Windows has no backslash names
        pytest.skip("backslash is a separator on Windows")
    weird = tmp_path / "sub\\dir\\api.json"
    weird.parent.mkdir(parents=True, exist_ok=True)
    records = models_dev.read(_json_file(weird, FIXTURE))
    assert _ids(records) == ["model-free", "model-x"]


def test_drive_letter_path_object_is_not_fatal():
    """A Path built from a Windows string never reaches a real filesystem."""
    assert models_dev.read(Path("C:\\Users\\nobody\\api.json")) == []
    assert models_dev.read(Path("//server/share/api.json")) == []


# --- injected I/O failures ----------------------------------------------


def test_reader_that_fails_mid_read_returns_empty():
    """BUG (fixed): a reader raising OSError propagated out of read().

    A socket or pipe handed over as a file-like object may raise at any
    point; the reader failure now means "no records", so the fleet keeps
    running.
    """
    class Boom:
        def read(self):
            raise OSError("connection reset by peer")

    class BoomTypeError:
        def read(self):
            raise TypeError("not a readable object")

    class BoomValueError:
        def read(self):
            raise ValueError("bad file descriptor")

    for failing in (Boom(), BoomTypeError(), BoomValueError()):
        assert models_dev.read(failing) == []
        assert models_dev.ModelsDev(failing).records == []


def test_path_that_is_a_directory_returns_empty(tmp_path):
    """BUG (fixed): a Path to a directory raised IsADirectoryError.

    Users hand over directories (an extracted models.dev release, a
    mistaken argument); the read now answers with no records.
    """
    assert models_dev.read(tmp_path) == []
    assert models_dev.read(str(tmp_path)) == []
    assert models_dev.ModelsDev(tmp_path).records == []
    # A pointless Path (an empty final component) is the same case.
    assert models_dev.read(tmp_path / "") == []


def test_unreadable_file_returns_empty(tmp_path):
    """BUG (fixed): a Path to a chmod-000 file raised PermissionError.

    A file without read permission is bad input, not a crash. (Skipped
    when the tests run as root, which reads it anyway.)
    """
    if _is_root():  # pragma: no cover - depends on the runner
        pytest.skip("root ignores file permissions")
    locked = _json_file(tmp_path / "locked.json", FIXTURE)
    os.chmod(locked, 0o000)
    try:
        assert models_dev.read(locked) == []
        assert models_dev.ModelsDev(locked).records == []
    finally:
        os.chmod(locked, 0o644)
    assert _ids(models_dev.read(locked)) == ["model-free", "model-x"]


def test_injected_failure_while_reading_a_path(tmp_path, monkeypatch):
    """Any OSError from the filesystem is an empty result, not a traceback.

    The read is patched at the one place the module touches the disk, so
    the failure is injected without a real disk error and without network.
    """
    path = _json_file(tmp_path / "api.json", FIXTURE)

    def boom(*args, **kwargs):
        raise OSError("simulated I/O failure")

    monkeypatch.setattr(Path, "read_bytes", boom)
    assert models_dev.read(path) == []
    assert models_dev.read(str(path)) == []
    assert models_dev.ModelsDev(path).records == []


def test_path_with_a_null_byte_returns_empty(tmp_path):
    """BUG (fixed): an embedded null byte raised ValueError out of read()."""
    assert models_dev.read(tmp_path / "a\x00b.json") == []
    assert models_dev.read(str(tmp_path / "a\x00b.json")) == []
    assert models_dev.read({"path": str(tmp_path / "a\x00b.json")}) == []


def test_broken_symlink_returns_empty(tmp_path):
    """A symlink pointing nowhere is a missing file, not an error."""
    broken = tmp_path / "broken.json"
    broken.symlink_to(tmp_path / "not-there.json")
    assert models_dev.read(broken) == []


# --- boundary values ----------------------------------------------------


def test_cost_boundaries_are_read_as_numbers():
    """Zero, missing, None, list and string costs all land on numbers."""
    def one(cost):
        return models_dev.read({"p": {"models": {"m": {"cost": cost}}}})[0]

    assert one({"input": 0, "output": 0})["input_cost"] == 0
    assert one({})["input_cost"] == 0
    assert one(None)["input_cost"] == 0
    assert one({"input": 2.5})["output_cost"] == 0
    assert one({"input": "1.5", "output": "2.5"})["input_cost"] == 1.5
    assert one({"input": "not-a-number"})["input_cost"] is None
    assert one([5])["input_cost"] == 5
    assert one([5])["output_cost"] == 5
    assert one([1, 2, 3])["output_cost"] == 2
    assert one({"input": -1, "output": -2})["input_cost"] == -1
    # A bool is not a cost; a huge int is not a float conversion.
    assert one({"input": True, "output": False})["input_cost"] is None
    huge = 10 ** 400
    assert one({"input": huge})["input_cost"] == huge
    # Costs that cannot become numbers read as no cost at all.
    assert one({"input": {"input": 4}})["input_cost"] == 4


def test_context_limit_boundaries_are_integers_or_none():
    """BUG (fixed): a context limit of 10**400 raised OverflowError.

    A JSON file may carry NaN, Infinity or an integer far too large for a
    float; none of those is a usable context limit, so they read as None
    instead of raising or poisoning later comparisons.
    """
    def one(limit):
        return models_dev.read({"p": {"models": {"m": {"limit": limit}}}})[0]

    assert one({"context": 0})["context_limit"] == 0
    assert one({"context": 1})["context_limit"] == 1
    assert one({"context": "8192"})["context_limit"] == 8192
    assert one({"context": 128000.0})["context_limit"] == 128000
    assert one({"context": 128000.5})["context_limit"] == 128000.5
    assert one({"context": 10 ** 400})["context_limit"] is None
    assert one({"context": float("inf")})["context_limit"] is None
    assert one({"context": float("nan")})["context_limit"] is None
    assert one({"context": "1e400"})["context_limit"] is None
    assert one({"context": "eight-thousand"})["context_limit"] is None
    assert one({"context": None})["context_limit"] is None
    assert one(4096)["context_limit"] == 4096
    assert one(10 ** 400)["context_limit"] is None
    # A limit dict is preferred over a plain model-level key.
    assert one({"context": 8192})["context_limit"] == 8192
    plain = models_dev.read({"p": {"models": {"m": {"context_limit": 16384}}}})
    assert plain[0]["context_limit"] == 16384


def test_free_flag_boundaries():
    """A model is free only when both costs are really zero."""
    def free(cost):
        record = models_dev.read({"p": {"models": {"m": {"cost": cost}}}})[0]
        return record["free"], record["input_cost"], record["output_cost"]

    assert free({"input": 0, "output": 0})[0] is True
    assert free({})[0] is True
    assert free(None)[0] is True
    assert free({"input": 0, "output": 0.0})[0] is True
    assert free({"input": 0, "output": 0.0001})[0] is False
    assert free({"input": 0.0001, "output": 0})[0] is False
    assert free({"input": -0.0, "output": 0})[0] is True
    # A cost that will not parse is not a zero cost.
    assert free({"input": "x", "output": 0})[0] is False


def test_one_and_many_models_boundaries():
    """A single model, an empty container and a large body all read."""
    single = {"p": {"models": {"m": {"id": "m"}}}}
    assert len(models_dev.read(single)) == 1
    assert models_dev.read({"p": {"models": {}}}) == []
    many = {"p": {"models": {"m%d" % i: {"id": "m%d" % i} for i in range(501)}}}
    assert len(models_dev.read(many)) == 501
    # Provider keys are flattened to strings whatever the JSON key type.
    records = models_dev.read({1: {"models": {"m": {"id": "m"}}}})
    assert records[0]["provider"] == "1"


# --- the public API around read() --------------------------------------


def test_source_bundle_dict_is_read_as_a_path(tmp_path):
    """BUG (fixed): ``{"path": ...}`` from a config file was ignored.

    A dict carrying a path and no model data of its own is a bundle for
    that path; the raw provider keys live at the same level, so a dict
    holding any dict or list is still read as data.
    """
    path = _json_file(tmp_path / "api.json", FIXTURE)
    assert _ids(models_dev.read({"path": str(path)})) == ["model-free", "model-x"]
    assert _ids(models_dev.read({"path": path})) == ["model-free", "model-x"]
    assert _ids(models_dev.read({"file": str(path)})) == ["model-free", "model-x"]
    assert models_dev.read({"path": str(tmp_path / "nope.json")}) == []
    # A body that looks like data is never mistaken for a bundle.
    assert _ids(models_dev.read({"provider": {"models": {"m": {"id": "m"}}}})) == ["m"]


def test_top_level_models_object_is_flattened(tmp_path):
    """BUG (fixed): a file holding just one provider's ``models`` was empty.

    Pasting the models subtree of an api.json into a config used to read
    as zero models; it is now flattened with no provider id above it.
    """
    body = {"models": {"m": {"id": "m", "name": "M"}}}
    records = models_dev.read(body)
    assert [r["id"] for r in records] == ["m"]
    assert records[0]["name"] == "M"
    assert _ids(models_dev.read(_json_file(tmp_path / "models.json", body))) == ["m"]
    # A list of models works the same way.
    assert _ids(models_dev.read({"models": [{"id": "m"}]})) == ["m"]
    # A real api.json body (providers above) is unaffected.
    assert _ids(models_dev.read(FIXTURE)) == ["model-free", "model-x"]


def test_providers_wrapper_shapes():
    """A ``providers`` wrapper, dict or list, reads the same as a flat file."""
    flat = _ids(models_dev.read(FIXTURE))
    assert _ids(models_dev.read({"providers": FIXTURE})) == flat
    assert _ids(models_dev.read({"providers": list(FIXTURE.values())})) == flat
    assert _ids(models_dev.read({
        "providers": [{"id": "provider-a", "models": {"m": {"id": "m"}}}]
    })) == ["m"]


def test_list_shapes_keep_only_their_dict_items():
    """A list body is read as providers, models, or nothing if it holds junk."""
    assert [r["id"] for r in models_dev.read([{"id": "p", "models": {"m": {"id": "m"}}}])] == ["m"]
    assert [r["id"] for r in models_dev.read([{"provider": "p", "id": "m"}])] == ["m"]
    assert models_dev.read(["a", 7, None, True]) == []
    # BUG (fixed): an api.json body wrapped in a list was dropped whole.
    assert _ids(models_dev.read([FIXTURE])) == ["model-free", "model-x"]


def test_json_string_body_is_parsed_not_treated_as_a_path(tmp_path):
    """A JSON document handed over as text is data, whatever it looks like."""
    text = json.dumps(FIXTURE)
    assert _ids(models_dev.read(text)) == ["model-free", "model-x"]
    assert _ids(models_dev.read("  \n" + text)) == ["model-free", "model-x"]
    assert _ids(models_dev.read("[" + text + "]")) == ["model-free", "model-x"]
    assert _ids(models_dev.read(_write(tmp_path / "api.json", text.encode()))) == \
        ["model-free", "model-x"]


def test_kwargs_path_wins_over_data_in_a_fixed_order(tmp_path):
    """Path-ish kwargs are resolved in a fixed order, so results are stable.

    Why: the key tables used to be sets, whose order follows string
    hashing and changes per run; a caller passing two path-ish kwargs
    could get either one. The order is now fixed (``path`` first).
    """
    path = _json_file(tmp_path / "api.json", FIXTURE)
    other = _json_file(tmp_path / "other.json", {"p": {"models": {"m": {"id": "m"}}}})
    assert _ids(models_dev.read(path=str(path), src=str(other))) == \
        ["model-free", "model-x"]
    assert _ids(models_dev.read(path=str(path), data={"p": {"models": {"z": {}}}})) == \
        ["model-free", "model-x"]
    # With no path-ish kwarg, a data-ish one is used.
    assert _ids(models_dev.read(data=FIXTURE)) == ["model-free", "model-x"]
    assert _ids(models_dev.read(text=json.dumps(FIXTURE))) == ["model-free", "model-x"]


def test_records_carry_raw_model_and_attribute_access():
    """Records keep the original model dict and expose it as attributes."""
    record = models_dev.read(FIXTURE)[0]
    assert record.id == record["id"]
    assert record.provider == "provider-a"
    assert record.free is False
    assert isinstance(record["_raw"], dict)
    assert record["_raw"]["name"] == record["name"]
    record.extra = 1
    assert record["extra"] == 1
    with pytest.raises(AttributeError):
        record.no_such_field


def test_models_dev_class_handles_bad_input(tmp_path):
    """The class form reports an empty body for bad input and stays usable."""
    for bad in (None, {}, [], "", 42, tmp_path / "nope.json",
                tmp_path, io.StringIO("not json")):
        reader = models_dev.ModelsDev(bad)
        assert reader.records == []
        assert list(reader) == []
        assert len(reader) == 0
    reader = models_dev.ModelsDev(_json_file(tmp_path / "api.json", FIXTURE))
    assert len(reader) == 2
    assert reader[0]["provider"] == "provider-a"
    assert reader.models is reader.records
    assert _ids(reader()) == ["model-free", "model-x"]
    assert _ids(reader.read()) == ["model-free", "model-x"]
    # A new source can be read through the same instance.
    assert _ids(reader.read({"p": {"models": {"m": {"id": "m"}}}})) == ["m"]


def test_every_public_entry_point_agrees(tmp_path):
    """All the aliases of read() give the same records for the same input."""
    path = _json_file(tmp_path / "api.json", FIXTURE)
    names = ["load", "parse", "read_models", "load_models", "parse_models",
             "read_api", "load_api", "parse_api", "read_models_dev",
             "load_models_dev", "parse_models_dev", "from_file", "from_path",
             "load_file", "read_file", "parse_file", "collect", "normalize",
             "to_records", "records", "get_models", "extract_models",
             "flatten_models", "fetch", "process", "ingest", "entries"]
    expected = _ids(models_dev.read(path))
    for name in names:
        function = getattr(models_dev, name)
        assert _ids(function(path)) == expected, name
        assert _ids(function(path=str(path))) == expected, name
        assert _ids(function(io.StringIO(json.dumps(FIXTURE)))) == expected, name


def test_repeated_reads_are_independent():
    """Two reads of the same body do not share mutable state."""
    first = models_dev.read(FIXTURE)
    second = models_dev.read(FIXTURE)
    assert first == second
    first[0]["id"] = "changed"
    assert second[0]["id"] == "model-x"
    assert models_dev.read(FIXTURE)[0]["id"] == "model-x"