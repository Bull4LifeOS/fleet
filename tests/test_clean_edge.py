"""Edge cases for superleader.clean: messy, empty and hostile input.

The checks must never raise on lead or builder input; they return a clear
verdict instead. Tests that found a gap in the old code say so.
"""

from pathlib import Path

from superleader import clean

DAY = 24 * 60 * 60


def test_untracked_none_empty_and_non_text_is_empty():
    """Missing, empty and wrong-typed porcelain is a clean empty result."""
    assert clean.untracked(None) == []
    assert clean.untracked("") == []
    assert clean.untracked(b"") == []
    assert clean.untracked(bytearray()) == []
    assert clean.untracked([]) == []
    assert clean.untracked(()) == []
    assert clean.untracked(0) == []
    assert clean.untracked(object()) == []
    assert clean.untracked({"x": "?? not a line"}) == []


def test_untracked_accepts_line_lists_and_tuples():
    """A list or tuple of lines is joined, not stringified as one blob."""
    assert clean.untracked(["?? a.txt", "M  b.txt", "?? c.txt"]) == ["a.txt", "c.txt"]
    assert clean.untracked((b"?? d.txt", None, 7)) == ["d.txt"]


def test_untracked_malformed_porcelain_does_not_crash():
    """Truncated quotes/escapes, empty entries, NUL records and a huge line."""
    text = (
        "??\n"
        "?? \n"
        "???\n"
        "M  tracked.txt\n"
        "??\x00?? nul.txt\x00"
        '?? "unterminated\n'
        '?? "trailing\\\n'
        '?? "trunc\\303"\n'
        '?? "\\777"\n'
        "?? " + "x" * 10000 + "\n"
    )
    result = clean.untracked(text)
    assert "nul.txt" in result
    assert result == sorted(result)


def test_untracked_unicode_quoted_raw_and_bytes():
    """Octal-escaped, raw and byte unicode names all decode to the same path."""
    assert clean.untracked('?? "caf\\303\\251.txt"\n') == ["caf\u00e9.txt"]
    assert clean.untracked("?? caf\u00e9.txt\n") == ["caf\u00e9.txt"]
    assert clean.untracked(b"?? caf\xc3\xa9.txt\n") == ["caf\u00e9.txt"]
    assert clean.untracked('?? "\\360\\237\\230\\200.txt"\n') == ["\U0001f600.txt"]
    # Invalid UTF-8 is replaced, never raised.
    assert clean.untracked(b"?? bad\xffname\n") == ["bad\ufffdname"]


def test_untracked_str_and_list_subclasses_do_not_raise():
    """Bug found: overridden splitlines/__iter__ on a subclass crashed the check."""
    class BadStr(str):
        def splitlines(self, *args, **kwargs):
            raise RuntimeError("no split")

    class BadList(list):
        def __iter__(self):
            raise RuntimeError("no iter")

    assert clean.untracked(BadStr("?? a.txt\n")) == ["a.txt"]
    assert clean.untracked(BadList(["?? b.txt"])) == ["b.txt"]


def test_stale_none_empty_and_bad_now_is_empty():
    """No files, or an unusable ``now``, yields no stale paths rather than an error."""
    now = 1000 * DAY
    assert clean.stale(None, now) == []
    assert clean.stale([], now) == []
    assert clean.stale([("old.txt", 0)], None) == []
    assert clean.stale([("old.txt", 0)], "not a number") == []
    assert clean.stale([("old.txt", 0)], float("nan")) == []
    assert clean.stale(123, now) == []
    assert clean.stale(object(), now) == []


def test_stale_wrong_typed_paths_are_skipped_not_fatal():
    """Numbers, bare objects, empty bytes and junk containers never reach sorting."""
    now = 1000 * DAY
    files = [
        123,
        4.5,
        None,
        object(),
        b"",
        bytearray(),
        {},
        {"path": None},
        ("", 0),
        (None, 0),
        ([], 0),
        (0, 0),
        ("fresh.txt", now),
    ]
    assert clean.stale(files, now) == []


def test_stale_bytes_and_pathlike_paths_are_decoded():
    """Bytes decode and path-like objects become their string path."""
    now = 1000 * DAY
    assert clean.stale([(b"b.txt", now - 5 * DAY)], now) == ["b.txt"]
    assert clean.stale([(Path("p.txt"), now - 5 * DAY)], now) == ["p.txt"]


def test_stale_dict_prefers_a_usable_key():
    """Bug found: a None ``path`` hid a valid ``name``; a None ``mtime`` hid ``epoch``."""
    now = 1000 * DAY
    item = {"path": None, "name": "real.txt", "mtime": None, "epoch": now - 5 * DAY}
    assert clean.stale([item], now) == ["real.txt"]
    item = {"file": "via-file.txt", "modified": now - 5 * DAY}
    assert clean.stale([item], now) == ["via-file.txt"]


def test_stale_dict_skips_unusable_keys_not_only_missing_ones():
    """Bug found: a present-but-unusable ``path``/``mtime`` hid a valid later key.

    The earlier fix only moved past ``None`` and "". A number cannot be a path
    and "junk" cannot be an epoch, so both must fall through to the next key
    instead of dropping the entry.
    """
    now = 1000 * DAY
    item = {"path": 0, "name": "real.txt", "mtime": "junk", "epoch": now - 5 * DAY}
    assert clean.stale([item], now) == ["real.txt"]
    item = {"path": object(), "file": "via-file.txt", "mtime": None, "modified": now - 5 * DAY}
    assert clean.stale([item], now) == ["via-file.txt"]
    # NaN parses as a float but can never compare, so it must not win either.
    item = {"path": "nan.txt", "mtime": float("nan"), "epoch": now - 5 * DAY}
    assert clean.stale([item], now) == ["nan.txt"]


def test_verdict_forwards_max_age_days():
    """The verdict is the single source of truth, so it honours the same age limit as ``stale``."""
    now = 1000 * DAY
    files = [("old.txt", now - 5 * DAY)]
    assert clean.verdict("", files, now)["stale"] == ["old.txt"]
    assert clean.verdict("", files, now, max_age_days=10) == {
        "ok": True,
        "untracked": [],
        "stale": [],
        "why": "clean",
    }
    assert clean.verdict("", files, now, max_age_days=1)["stale"] == ["old.txt"]


def test_stale_huge_numbers_do_not_overflow():
    """Huge ints become signed infinities instead of raising OverflowError."""
    now = 1000 * DAY
    assert clean.stale([("a.txt", now - 5 * DAY)], 10**10000) == ["a.txt"]
    assert clean.stale([("a.txt", now)], now, max_age_days=10**10000) == []
    assert clean.stale([("a.txt", 10**10000)], now) == []


def test_stale_unusable_epoch_is_not_stale():
    """NaN, garbage and objects with a raising float conversion are skipped."""
    now = 1000 * DAY
    assert clean.stale([("a.txt", float("nan"))], now) == []
    assert clean.stale([("a.txt", "junk")], now) == []
    assert clean.stale([("a.txt", object())], now) == []


def test_stale_generator_failing_midway_keeps_earlier_results():
    """An injected failure while reading keeps what was already collected."""
    now = 1000 * DAY

    def broken():
        yield ("old.txt", now - 5 * DAY)
        raise RuntimeError("disk gone")

    assert clean.stale(broken(), now) == ["old.txt"]


def test_stale_raising_iterator_is_empty():
    """A container whose __iter__ raises is empty, not a crash."""
    class BadIter:
        def __iter__(self):
            raise RuntimeError("no iter")

    assert clean.stale(BadIter(), 1000 * DAY) == []


def test_stale_bad_limit_is_safe():
    """Negative limits clamp to zero; NaN uses the documented three-day default."""
    now = 1000 * DAY
    assert clean.stale(
        [("old.txt", now - 1), ("future.txt", now + 100)], now, max_age_days=-5
    ) == ["old.txt"]
    assert clean.stale(
        [("old.txt", now - 4 * DAY), ("fresh.txt", now - DAY)],
        now,
        max_age_days=float("nan"),
    ) == ["old.txt"]


def test_verdict_bad_input_is_a_clear_verdict():
    """None/empty/wrong-typed arguments produce the normal verdict dict."""
    assert clean.verdict(None, None, None) == {
        "ok": True,
        "untracked": [],
        "stale": [],
        "why": "clean",
    }
    result = clean.verdict(12345, object(), "junk")
    assert set(result) == {"ok", "untracked", "stale", "why"}
    assert result["ok"] is True
    assert result["why"] == "clean"


def test_verdict_handles_malformed_unicode_and_nul_records():
    """NUL-separated records and malformed quoted unicode still yield a verdict."""
    text = '?? "caf\\303\\251.txt"\n?? "broken\n??\x00?? y.txt\x00'
    result = clean.verdict(text, [{"name": "tmp.txt", "epoch": 0}], 10 * DAY)
    assert result["ok"] is False
    assert result["untracked"] == ['"broken', "caf\u00e9.txt", "y.txt"]
    assert result["stale"] == ["tmp.txt"]
    assert result["why"] == "3 untracked, 1 stale"
