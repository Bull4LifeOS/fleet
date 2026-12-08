"""Edge-case tests for superleader.ledger with messy real-world input.

Pins the module's treatment of empty/missing files, wrong types, unicode
and very long strings, Windows-style paths, boundary thresholds, and
injected I/O failures (the module makes no network or subprocess calls,
so file I/O is the only external call to fake). Tests whose docstring
says "Bug found" pin behaviour that used to crash or misbehave; the
rest pin behaviour that already worked so a refactor cannot drift.
"""

import json

import pytest

from superleader import ledger


def test_missing_empty_and_whitespace_only_files_read_as_empty(tmp_path):
    """Pin: a missing file, an empty file and a whitespace-only file all
    read as no entries, and do_not_repeat on a missing file finds none."""
    missing = ledger.Ledger(tmp_path / "missing.jsonl")
    assert missing.entries() == []
    assert missing.do_not_repeat("retry with backoff") == []

    empty = tmp_path / "empty.jsonl"
    empty.write_text("")
    assert ledger.Ledger(empty).entries() == []

    whitespace = tmp_path / "whitespace.jsonl"
    whitespace.write_text("\n   \n\t\r\n")
    assert ledger.Ledger(whitespace).entries() == []


def test_broken_non_dict_and_invalid_utf8_lines_are_skipped(tmp_path):
    """Pin: broken JSON, JSON scalars/arrays, a binary garbage line and
    CRLF line endings are skipped; the valid entries around them survive
    in file order."""
    path = tmp_path / "messy.jsonl"
    path.write_bytes(
        b'{"subject": "first", "approach": "retry backoff", "verdict": "refuted"}\r\n'
        b"this is not json\n"
        b"123\n\"just a string\"\nnull\n[1, 2]\n"
        b"\xff\xfe binary garbage\n"
        b'{"subject": "second", "approach": "use cache layer", "verdict": "kept"}\r\n'
    )
    entries = ledger.Ledger(path).entries()
    assert [e["subject"] for e in entries] == ["first", "second"]


def test_bom_prefixed_first_entry_is_kept(tmp_path):
    """Bug found: a ledger saved by a Windows editor starts with a UTF-8
    BOM, so the very first entry failed to parse and was silently lost.
    Reading with utf-8-sig keeps it."""
    path = tmp_path / "bom.jsonl"
    path.write_bytes(
        b"\xef\xbb\xbf"
        b'{"subject": "first", "approach": "retry backoff", "verdict": "refuted"}\n'
        b'{"subject": "second", "approach": "use cache", "verdict": "kept"}\n'
    )
    entries = ledger.Ledger(path).entries()
    assert [e["subject"] for e in entries] == ["first", "second"]


def test_entries_with_empty_or_wrong_type_path_returns_empty(tmp_path):
    """Bug found: entries() crashed with FileNotFoundError for an empty
    path and TypeError for None/int/bytes/list paths. Reading history
    must not crash the lead, so all of these read as no entries; a path
    containing a null byte used to raise ValueError from open()."""
    for bad_path in ("", None, 123, b"ledger.jsonl", ["ledger.jsonl"], "bad\x00name.jsonl"):
        assert ledger.Ledger(bad_path).entries() == []
        assert ledger.Ledger(bad_path).do_not_repeat("retry backoff") == []


def test_add_with_empty_or_wrong_type_path_raises_clear_error(tmp_path):
    """Bug found: add() with an empty path died with a bare
    FileNotFoundError from open(''). A bad path is a caller error and
    must fail loudly (the entry cannot be stored), naming the path:
    ValueError for empty, TypeError for a wrong type."""
    with pytest.raises(ValueError, match="path"):
        ledger.Ledger("").add("s", "retry backoff words", "refuted", "why")
    for bad_path in (None, 123, b"ledger.jsonl", ["ledger.jsonl"]):
        with pytest.raises(TypeError, match="path"):
            ledger.Ledger(bad_path).add("s", "retry backoff words", "refuted", "why")


def test_directory_as_path_reads_empty_and_add_raises_oserror(tmp_path):
    """Bug found: entries() on a directory crashed with
    IsADirectoryError. It now reads as empty, while add() still raises
    OSError because an entry genuinely cannot be written there."""
    led = ledger.Ledger(tmp_path)
    assert led.entries() == []
    with pytest.raises(OSError):
        led.add("s", "retry backoff words", "refuted", "why")


def test_tilde_path_is_expanded_consistently_for_add_and_entries(tmp_path, monkeypatch):
    """Bug found: add() created the parent folder with expanduser() but
    then opened the raw '~/...' path (FileNotFoundError), and entries()
    looked for the raw path too, so a '~/ledger.jsonl' ledger could
    neither be written nor read back."""
    home = tmp_path / "home"
    elsewhere = tmp_path / "elsewhere"
    home.mkdir()
    elsewhere.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.chdir(elsewhere)

    led = ledger.Ledger("~/ledger.jsonl")
    led.add("s", "retry backoff words", "refuted", "why")

    assert (home / "ledger.jsonl").is_file()
    assert not (elsewhere / "~").exists()
    assert [e["subject"] for e in led.entries()] == ["s"]


def test_windows_style_separators_are_treated_as_directories(tmp_path, monkeypatch):
    """Bug found: on a POSIX host a path like 'sub\\deep\\ledger.jsonl'
    created one flat file literally named with backslashes instead of
    nested folders. Backslashes are now treated as separators, so the
    Windows-written path resolves to real directories and round-trips;
    the same ledger is reachable via the native separator spelling."""
    monkeypatch.chdir(tmp_path)

    led = ledger.Ledger(r"sub\deep\ledger.jsonl")
    led.add("s", "retry backoff words", "refuted", "why")

    expected = tmp_path / "sub" / "deep" / "ledger.jsonl"
    assert expected.is_file()
    assert [e["subject"] for e in led.entries()] == ["s"]
    native = ledger.Ledger(str(expected))
    assert [e["subject"] for e in native.entries()] == ["s"]


def test_unicode_and_very_long_fields_round_trip(tmp_path):
    """Pin: unicode content in a unicode directory path, and fields far
    longer than any realistic entry, are stored and read back intact,
    and unicode words still match in do_not_repeat."""
    folder = tmp_path / "üñí dir ☕"
    path = folder / "café ledger.jsonl"
    led = ledger.Ledger(path)
    long_subject = "café sujet ☕ " + "é" * 50000
    long_approach = "réessayer avec bénéfice " * 2000
    long_why = "échec répété " * 2000
    led.add(long_subject, long_approach, "refuted", long_why)

    entries = led.entries()
    assert len(entries) == 1
    assert entries[0]["subject"] == long_subject
    assert entries[0]["approach"] == long_approach
    assert entries[0]["why"] == long_why
    assert [e["subject"] for e in led.do_not_repeat("réessayer bénéfice")] == [long_subject]


def test_add_rejects_wrong_types_for_every_field_without_writing(tmp_path):
    """Pin: non-string or blank subject/approach/why and any verdict
    other than exactly 'refuted'/'kept' raise ValueError naming the
    field, and no failed call creates or appends to the file."""
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)

    for bad in (None, 123, ["x"], b"bytes", "", "   "):
        with pytest.raises(ValueError, match="subject"):
            led.add(bad, "approach words", "refuted", "why")
        with pytest.raises(ValueError, match="approach"):
            led.add("subject", bad, "refuted", "why")
        with pytest.raises(ValueError, match="why"):
            led.add("subject", "approach words", "refuted", bad)

    for bad_verdict in (None, 1, ["refuted"], b"refuted", "REFUTED", " refuted ", "maybe"):
        with pytest.raises(ValueError, match="verdict"):
            led.add("subject", "approach words", bad_verdict, "why")

    assert not path.exists()


def test_do_not_repeat_rejects_bad_min_overlap_and_pins_boundaries(tmp_path):
    """Bug found: min_overlap=None/a string/a list crashed with TypeError
    from the >= comparison, NaN silently matched nothing, a negative
    value matched every refuted entry, and a value over 1 silently
    matched nothing. It is a ratio, so anything that is not a finite
    number in [0, 1] (bools included) now raises ValueError naming it.
    The boundaries 0 and 1 remain valid."""
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("perfect", "retry backoff", "refuted", "failed")
    led.add("partial", "retry backoff strategy", "refuted", "failed")

    for bad in (None, "0.5", [], object(), True, False,
                float("nan"), float("inf"), float("-inf"), -0.1, 1.1, 2):
        with pytest.raises(ValueError, match="min_overlap"):
            led.do_not_repeat("retry backoff", min_overlap=bad)

    # Boundary 1: only a perfect word overlap qualifies.
    assert [e["subject"] for e in led.do_not_repeat("retry backoff", min_overlap=1)] == ["perfect"]
    assert [e["subject"] for e in led.do_not_repeat("retry backoff", min_overlap=1.0)] == ["perfect"]
    # Boundary 0: every refuted entry with approach words qualifies.
    assert [e["subject"] for e in led.do_not_repeat("retry backoff", min_overlap=0)] == [
        "perfect", "partial"]


def test_do_not_repeat_none_empty_and_numeric_text_match_nothing(tmp_path):
    """Pin: None, empty and numeric search text produce no word overlap,
    so nothing is reported at the default threshold."""
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("s", "retry backoff strategy", "refuted", "failed")
    for text in (None, "", "   ", 123, 1.5):
        assert led.do_not_repeat(text) == []


def test_do_not_repeat_bytes_text_is_decoded_as_utf8(tmp_path):
    """Bug found: bytes text was str()-ified, so the repr's escapes
    mangled non-ASCII words ('café' became 'caf') and a UTF-8 bytes
    query could never match. Bytes are now decoded as UTF-8."""
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("s", "café résumé strategy", "refuted", "failed")

    assert [e["subject"] for e in led.do_not_repeat("café résumé".encode("utf-8"))] == ["s"]
    assert [e["subject"] for e in led.do_not_repeat(bytearray("café résumé".encode("utf-8")))] == ["s"]


def test_do_not_repeat_skips_entries_without_approach_words_at_zero_threshold(tmp_path):
    """Bug found: a hand-edited refuted entry with a missing, null,
    numeric or punctuation-only approach has no words to overlap, yet
    at min_overlap=0 its vacuous 0.0 overlap matched any text. Such
    entries are now skipped; worded unrelated entries still match at 0."""
    path = tmp_path / "ledger.jsonl"
    rows = [
        {"subject": "missing", "verdict": "refuted"},
        {"subject": "null", "approach": None, "verdict": "refuted"},
        {"subject": "numeric", "approach": 12345, "verdict": "refuted"},
        {"subject": "punctuation", "approach": "!!! 42", "verdict": "refuted"},
        {"subject": "worded", "approach": "retry backoff", "verdict": "refuted"},
        {"subject": "unrelated", "approach": "completely different words", "verdict": "refuted"},
        {"subject": "kept", "approach": "retry backoff", "verdict": "kept"},
    ]
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n")

    led = ledger.Ledger(path)
    assert [e["subject"] for e in led.do_not_repeat("retry backoff", min_overlap=0)] == [
        "worded", "unrelated"]
    assert [e["subject"] for e in led.do_not_repeat("retry backoff")] == ["worded"]


def test_entries_survives_injected_open_failure(tmp_path, monkeypatch):
    """Bug found: an PermissionError from open() (unreadable ledger,
    deleted between the exists check and the read, ...) crashed
    entries(). The read now returns no entries instead of aborting."""
    path = tmp_path / "ledger.jsonl"
    path.write_text('{"subject": "s", "approach": "retry backoff", "verdict": "refuted"}\n')

    def denied(*args, **kwargs):
        raise PermissionError("denied by test")

    monkeypatch.setattr(ledger, "open", denied, raising=False)
    assert ledger.Ledger(path).entries() == []


def test_entries_returns_entries_read_before_injected_mid_read_failure(tmp_path, monkeypatch):
    """Bug found: an OSError halfway through reading aborted the whole
    read. Entries already read are now kept and the rest are dropped."""
    path = tmp_path / "ledger.jsonl"
    path.write_text('{"subject": "never opened", "verdict": "kept"}\n')
    good_line = '{"subject": "first", "approach": "retry backoff", "verdict": "refuted"}\n'

    class FlakyHandle:
        """Yields one good line, then fails like a dying filesystem."""

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

        def __iter__(self):
            yield good_line
            raise OSError("simulated read failure")

    monkeypatch.setattr(ledger, "open", lambda *a, **k: FlakyHandle(), raising=False)
    entries = ledger.Ledger(path).entries()
    assert [e["subject"] for e in entries] == ["first"]


def test_add_propagates_injected_open_failure(tmp_path, monkeypatch):
    """Pin: add() must not swallow a write failure and pretend the entry
    was stored; the OSError propagates and no file is created."""
    path = tmp_path / "ledger.jsonl"

    def denied(*args, **kwargs):
        raise PermissionError("denied by test")

    monkeypatch.setattr(ledger, "open", denied, raising=False)
    with pytest.raises(OSError, match="denied by test"):
        ledger.Ledger(path).add("s", "retry backoff words", "refuted", "why")
    monkeypatch.undo()
    assert not path.exists()


def test_add_with_file_as_parent_dir_raises_oserror_and_entries_empty(tmp_path):
    """Pin: when a path component is a regular file the ledger cannot be
    created there: add() raises OSError (mkdir/open failure) while
    entries() reads the unopenable path as empty."""
    blocker = tmp_path / "blocker"
    blocker.write_text("not a directory")
    led = ledger.Ledger(blocker / "ledger.jsonl")
    assert led.entries() == []
    with pytest.raises(OSError):
        led.add("s", "retry backoff words", "refuted", "why")
