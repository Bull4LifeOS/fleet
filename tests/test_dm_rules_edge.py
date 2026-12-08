"""Edge cases for superleader.dm_rules.classify.

These tests pin the gate's behaviour on messy input: empty and
missing text, wrong types, unicode, very long strings, Windows-style
paths, faked failures, and length boundaries. Tests that found a bug
say so in their docstring; the fix is in superleader/dm_rules.py.
"""

import socket
import subprocess

from superleader import dm_rules


def test_empty_and_whitespace_only_are_refused():
    """Empty, whitespace-only and unicode-space text refuses, no kind."""
    for text in ("", "   ", "\n\t\r\n", "\u00a0\u2003", " \u200b "):
        r = dm_rules.classify(text)
        assert r["ok"] is False
        assert r["kind"] is None
        assert r["why"] == "no ask word"


def test_missing_input_and_prefix_only_are_refused():
    """None input and a bare agent prefix have no first word to allow."""
    assert dm_rules.classify(None) == {
        "ok": False, "kind": None, "why": "no ask word"}

    for text in ("lead -> worker:", "lead -> worker:   ", "lead->worker:"):
        r = dm_rules.classify(text)
        assert r["ok"] is False
        assert r["kind"] is None


def test_wrong_types_are_refused_without_crashing():
    """Numbers, booleans, lists and dicts fail closed instead of raising."""
    for value in (0, 123, 4.5, True, False, ["HELP need"], {"ask": "HELP"}):
        r = dm_rules.classify(value)
        assert r["ok"] is False
        assert r["why"] == "no ask word"


def test_bytes_input_is_decoded():
    """Bug found: str(b'HELP ...') wrapped the ask in b'...', hiding it.

    Byte input (the usual shape off a wire or a file) is decoded as
    UTF-8 with replacement, so a real ask still classifies as an ask
    and undecodable bytes fail closed instead of raising.
    """
    r = dm_rules.classify(b"HELP need a hand")
    assert r == {"ok": True, "kind": "HELP", "why": ""}

    r = dm_rules.classify(bytearray(b"FIX the bug please"))
    assert r["ok"] is True
    assert r["kind"] == "FIX"

    r = dm_rules.classify(memoryview(b"STOP and advise"))
    assert r["ok"] is True
    assert r["kind"] == "STOP"

    r = dm_rules.classify(b"\xff\xfeHELP need")
    assert r["ok"] is False


def test_object_whose_str_raises_does_not_crash():
    """Bug found: converting a non-string with a broken __str__ raised.

    The gate must fail closed on hostile objects, not propagate the
    conversion error to the caller.
    """

    class BrokenText:
        def __str__(self):
            raise RuntimeError("injected failure")

    r = dm_rules.classify(BrokenText())
    assert r == {"ok": False, "kind": None, "why": "no ask word"}


def test_str_subclass_input_is_treated_as_text():
    """A str subclass with a broken strip still classifies by its text."""

    class BrokenStrip(str):
        def strip(self, *args, **kwargs):
            raise RuntimeError("injected failure")

    r = dm_rules.classify(BrokenStrip("HELP need a hand"))
    assert r["ok"] is True
    assert r["kind"] == "HELP"


def test_no_io_subprocess_or_network_call_is_made(monkeypatch):
    """Injected failures prove classify needs no file, process or wire.

    The module makes no I/O, subprocess or network calls of its own;
    faking each of those entry points to raise must not affect it.
    """

    def boom(*args, **kwargs):
        raise AssertionError("classify must not call this")

    monkeypatch.setattr("builtins.open", boom)
    monkeypatch.setattr(socket, "socket", boom)
    monkeypatch.setattr(subprocess, "Popen", boom)
    monkeypatch.setattr(subprocess, "run", boom)

    r = dm_rules.classify("HELP need a hand")
    assert r == {"ok": True, "kind": "HELP", "why": ""}


def test_unicode_text_and_emoji_do_not_crash():
    """Accents, CJK, emoji, combining marks and surrogates are safe."""
    assert dm_rules.classify("HELP " + "é" * 100)["ok"] is True
    assert dm_rules.classify("HELP 需要帮助 please advise")["ok"] is True
    assert dm_rules.classify("HELP 🤝 need a hand")["ok"] is True
    assert dm_rules.classify("HELP café please advise")["ok"] is True

    r = dm_rules.classify("\ud800HELP need a hand")
    assert r["ok"] is False

    r = dm_rules.classify("HELP need a hand\x00")
    assert r["ok"] is True
    assert r["kind"] == "HELP"


def test_unicode_normalization_sees_fullwidth_text():
    """Bug found: fullwidth letters hid both an ask word and a key.

    NFKC normalization folds fullwidth forms, so a fullwidth HELP is
    an ask and a fullwidth key-shaped value is still refused.
    """
    r = dm_rules.classify("\uff28\uff25\uff2c\uff30 need a hand")
    assert r == {"ok": True, "kind": "HELP", "why": ""}

    r = dm_rules.classify("HELP \uff53\uff4b\uff0d" + "a" * 25)
    assert r["ok"] is False
    assert r["why"] == "looks like a key: never send one"


def test_bom_and_zero_width_characters_do_not_hide_text():
    """Bug found: a leading BOM or zero-width char hid the ask word.

    The same invisible characters could split a key-shaped value to
    hide it from the key check, so they are removed before checking.
    """
    for prefix in ("\ufeff", "\u200b", "\u2060"):
        r = dm_rules.classify(prefix + "HELP need a hand")
        assert r["ok"] is True
        assert r["kind"] == "HELP"

    r = dm_rules.classify("HE\u200bLP need a hand")
    assert r["ok"] is True
    assert r["kind"] == "HELP"

    r = dm_rules.classify("HELP s\u200bk-" + "a" * 25)
    assert r["ok"] is False
    assert r["why"] == "looks like a key: never send one"


def test_lowercase_ask_and_status_words_stay_refused():
    """Preserved protocol: ask and status words are the uppercase forms.

    Lowercase variants fail closed (refused, never allowed), while an
    unrecognized lowercase first word keeps its original spelling.
    """
    for text in ("help need a hand", "Help need a hand"):
        assert dm_rules.classify(text)["ok"] is False

    for text in ("done the work", "ready the work"):
        assert dm_rules.classify(text)["ok"] is False

    r = dm_rules.classify("hello there")
    assert r["kind"] == "hello"
    assert r["ok"] is False


def test_trailing_punctuation_on_first_word():
    """Bug found: 'HELP:' and 'DONE.' were refused as unknown words.

    Sentence punctuation clinging to the first word is not part of
    the word, so it must not change how the word is classified.
    """
    r = dm_rules.classify("HELP: need a hand")
    assert r == {"ok": True, "kind": "HELP", "why": ""}

    r = dm_rules.classify("FIX, the bug please")
    assert r["ok"] is True
    assert r["kind"] == "FIX"

    r = dm_rules.classify("HELP! need a hand")
    assert r["ok"] is True
    assert r["kind"] == "HELP"

    r = dm_rules.classify("DONE. the work is finished")
    assert r["ok"] is False
    assert r["why"] == "status goes on the row"
    assert r["kind"] == "DONE"

    r = dm_rules.classify("... HELP need a hand")
    assert r["ok"] is False


def test_bare_ack_with_punctuation_is_still_an_ack():
    """Bug found: 'HELP thanks!' slipped past the acknowledgement gate.

    Trailing punctuation (and the existing case folding) must not let
    a bare acknowledgement masquerade as an ask.
    """
    for text in ("HELP thanks", "HELP thanks!", "HELP thanks.",
                 "HELP thanks,", "HELP THANKS"):
        r = dm_rules.classify(text)
        assert r["ok"] is False
        assert r["why"] == "an ack goes on the row, not in a DM"


def test_windows_style_paths_do_not_crash():
    """Backslash paths classify by the ask word, like any other text."""
    r = dm_rules.classify(r"HELP check C:\work\project\file.txt please")
    assert r["ok"] is True
    assert r["kind"] == "HELP"

    r = dm_rules.classify(r"HELP check \\server\share\file.txt please")
    assert r["ok"] is True

    # A very long unbroken path segment is indistinguishable from a
    # key-shaped run, so the gate fails closed on it, without crashing.
    r = dm_rules.classify("HELP check C:\\" + "a" * 40 + "\\file.txt please")
    assert r["ok"] is False
    assert r["why"] == "looks like a key: never send one"


def test_very_long_strings_do_not_crash_or_stall():
    """Long asks pass, and a long arrow chain is not a prefix: Bug found.

    The old prefix pattern backtracked quadratically on a long run of
    'a->' repetitions (seconds for tens of thousands of characters),
    so a crafted long message could stall the gate.
    """
    r = dm_rules.classify("HELP " + "please advise " * 2000)
    assert r["ok"] is True
    assert r["kind"] == "HELP"

    chain = "a->" * 20000
    r = dm_rules.classify(chain + " HELP need a hand")
    assert r["ok"] is False
    assert r["why"] == "no ask word"
    assert r["kind"].startswith("a->")


def test_key_length_boundaries():
    """31 key-shaped chars pass and 32 refuse; sk- turns at 20 chars."""
    assert dm_rules.classify("HELP " + "a" * 31)["ok"] is True
    assert dm_rules.classify("HELP " + "a" * 32)["ok"] is False

    hex31 = "0123456789abcdef" + "0123456789abcde"
    assert len(hex31) == 31
    assert dm_rules.classify("HELP " + hex31)["ok"] is True
    assert dm_rules.classify("HELP " + hex31 + "f")["ok"] is False

    assert dm_rules.classify("HELP sk-" + "a" * 19)["ok"] is True
    r = dm_rules.classify("HELP sk-" + "a" * 20)
    assert r["ok"] is False
    assert r["why"] == "looks like a key: never send one"


def test_uppercase_sk_key_is_still_a_key():
    """Bug found: 'SK-...' and 'Sk-...' slipped past the lowercase check.

    The key prefix is matched case-insensitively, as key schemes are
    not spelled in one case only.
    """
    for prefix in ("SK-", "Sk-", "sK-"):
        r = dm_rules.classify("HELP " + prefix + "A" * 20)
        assert r["ok"] is False
        assert r["why"] == "looks like a key: never send one"


def test_ack_word_count_boundaries_are_preserved():
    """Bare HELP passes; 7 total ack words refuse and 8 total pass."""
    assert dm_rules.classify("HELP")["ok"] is True
    assert dm_rules.classify("STOP")["ok"] is True

    seven = "HELP thanks ok noted done landed ready"
    r = dm_rules.classify(seven)
    assert r["ok"] is False
    assert r["why"] == "an ack goes on the row, not in a DM"

    eight = "HELP thanks ok noted done landed ready thanks"
    assert dm_rules.classify(eight)["ok"] is True


def test_agent_prefix_variants_still_work():
    """Spaced and compact '<agent> -> <agent>:' prefixes are skipped."""
    for text in ("lead -> worker: FIX the bug",
                 "lead->worker:FIX the bug",
                 "lead -> worker:FIX the bug",
                 "lead-> worker: FIX the bug"):
        r = dm_rules.classify(text)
        assert r["ok"] is True
        assert r["kind"] == "FIX"

    r = dm_rules.classify("a" * 50 + " -> worker: HELP need a hand")
    assert r["ok"] is True
    assert r["kind"] == "HELP"

    for text in ("lead worker: HELP need a hand",
                 "-> worker: HELP need a hand"):
        assert dm_rules.classify(text)["ok"] is False
