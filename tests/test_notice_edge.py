"""Edge-case hardening tests for superleader.notice.

``notice`` makes no I/O, subprocess, or network calls of its own; its
only external call is ``dm_rules.classify``. Injected-failure tests
therefore fake that classifier (raising, missing, or returning
garbage) instead of touching a real network or filesystem. Tests
whose docstring starts with "Bug found:" pin a crash or wrong result
that the pre-hardening module actually exhibited.
"""

import copy
import json
from pathlib import Path, PureWindowsPath

from superleader import dm_rules, notice


def _raiser(text):
    raise OSError("fake classifier failure")


class _RaisingStr:
    """Object whose __str__ always raises."""

    def __str__(self):
        raise RuntimeError("boom from __str__")


class _NonStrStr:
    """Object whose __str__ illegally returns a non-string."""

    def __str__(self):
        return 123  # type: ignore[return-value]


class _CustomText:
    """Object whose __str__ provides ordinary allowed text."""

    def __str__(self):
        return "HELP custom fix"


class _EvilStr(str):
    """String subclass whose strip raises, like a hostile wrapper."""

    def strip(self, *args, **kwargs):
        raise RuntimeError("boom from strip")


class _EvilContainsDict(dict):
    def __contains__(self, key):
        raise RuntimeError("boom from __contains__")


class _EvilValuesDict(dict):
    def values(self):
        raise RuntimeError("boom from values")


class _EvilGetDict(dict):
    def get(self, key, default=None):
        raise RuntimeError("boom from get")


def test_empty_and_missing_input_is_disallowed_not_an_error():
    assert notice.build() is None
    assert notice.build(None) is None
    assert notice.build("") is None
    assert notice.build("   \n\t\r\n  ") is None
    assert notice.build({}) is None
    assert notice.build({"text": None}) is None
    assert notice.build({"text": ""}) is None
    assert notice.build([]) is None
    assert notice.is_allowed(None) is False
    assert notice.is_allowed("") is False
    assert notice.is_allowed("   ") is False
    assert notice.is_allowed({}) is False
    verdict = notice.classify(None)
    assert verdict["ok"] is False
    assert verdict["kind"] is None
    assert notice.classify("")["ok"] is False
    assert notice.classify({})["ok"] is False


def test_missing_argument_defaults_match_build():
    """Bug found: is_allowed()/classify() raised TypeError, while build() defaulted."""
    assert notice.build() is None
    assert notice.is_allowed() is False
    verdict = notice.classify()
    assert verdict["ok"] is False
    assert verdict["kind"] is None


def test_wrong_scalar_types_do_not_raise_and_are_disallowed():
    for value in (123, 0, 1.5, True, False, object(), ["HELP fix bug"], ("HELP fix bug",), {"HELP"}):
        assert notice.build(value) is None
        assert notice.is_allowed(value) is False
        assert notice.classify(value)["ok"] is False
    # A well-behaved custom object is still coerced through __str__.
    assert notice.build(_CustomText()) == {"text": "HELP custom fix", "content": "HELP custom fix"}


def test_unstringifiable_objects_fail_closed():
    """Bug found: an object whose __str__ raised crashed build/is_allowed/classify."""
    for value in (_RaisingStr(), _NonStrStr()):
        assert notice.build(value) is None
        assert notice.is_allowed(value) is False
        assert notice.classify(value)["ok"] is False
        assert notice.build(text=value) is None
        assert notice.build("", value) is None
        assert notice.build({"text": value}) is None


def test_hostile_str_and_dict_subclasses_do_not_crash():
    """Bug found: EvilStr strip crashed the args loop; evil dicts crashed extraction."""
    # Normalised to a plain str before any .strip() call, so it works.
    assert notice.build(_EvilStr("HELP fix bug")) == {"text": "HELP fix bug", "content": "HELP fix bug"}
    assert notice.build("", _EvilStr("HELP fix bug")) == {"text": "HELP fix bug", "content": "HELP fix bug"}
    assert notice.is_allowed(_EvilStr("HELP fix bug")) is True
    assert notice.classify(_EvilStr("HELP fix bug"))["ok"] is True
    # Unreadable dicts fail closed instead of raising.
    assert notice.build(_EvilContainsDict(text="HELP fix bug")) is None
    assert notice.is_allowed(_EvilContainsDict(text="HELP fix bug")) is False
    assert notice.build(_EvilValuesDict(foo=123)) is None
    assert notice.classify(_EvilValuesDict(foo=123))["ok"] is False


def test_bytes_and_bytearray_are_decoded_not_mangled():
    """Bug found: str(b'HELP ...') put a b'' prefix first, so bytes were always rejected."""
    expected = {"text": "HELP fix bug", "content": "HELP fix bug"}
    assert notice.build(b"HELP fix bug") == expected
    assert notice.build(bytearray(b"HELP fix bug")) == expected
    assert notice.build({"text": b"HELP fix bug"}) == expected
    assert notice.is_allowed(b"HELP fix bug") is True
    assert notice.classify(b"HELP fix bug")["ok"] is True
    # Invalid UTF-8 is replaced, not fatal, and does not lose the ask.
    payload = notice.build(b"HELP fix \xff\xfe bug")
    assert payload is not None
    assert payload["text"].startswith("HELP fix ")
    assert "\ufffd" in payload["text"]


def test_unicode_windows_paths_and_control_chars_are_preserved():
    text = "HELP inspect C:\\Users\\dev\\board\\row.txt and \\\\server\\share\\file.txt"
    assert notice.build(text) == {"text": text, "content": text}
    fancy = "HELP café déploiement échoué 🚨 تعطل"
    assert notice.build(fancy) == {"text": fancy, "content": fancy}
    messy = "HELP fix\x00bug\nnow\ttab"
    assert notice.build(messy) == {"text": messy, "content": messy}
    # Path-like objects are stringified, never crashed on, and a bare
    # Windows path has no ask word so it is disallowed.
    assert notice.build(PureWindowsPath(r"C:\board\HELP fix.txt")) is None
    assert notice.build(Path(r"C:\board\HELP fix.txt")) is None
    assert notice.build({"text": r"FIX C:\a\b\c.txt broken"})["text"] == r"FIX C:\a\b\c.txt broken"
    # The payload stays JSON round-trippable for ordinary unicode.
    payload = notice.build(fancy)
    assert json.loads(json.dumps(payload, ensure_ascii=False)) == payload


def test_lone_surrogates_do_not_break_utf8_encoding():
    """Bug found: lone surrogates passed through and could not be UTF-8 encoded."""
    payload = notice.build("HELP bad \ud800\udfff bug")
    assert payload is not None
    assert "\ud800" not in payload["text"]
    assert "\ufffd" in payload["text"]
    # The whole point: a webhook body can be encoded without raising.
    json.dumps(payload, ensure_ascii=False).encode("utf-8")
    assert notice.is_allowed("HELP bad \ud800 bug") is True


def test_classifier_raising_fails_closed_everywhere():
    """Bug found: notice.classify propagated a classifier exception (build did not)."""
    original = dm_rules.classify
    dm_rules.classify = _raiser
    try:
        assert notice.build("HELP fix bug") is None
        assert notice.is_allowed("HELP fix bug") is False
        verdict = notice.classify("HELP fix bug")
    finally:
        dm_rules.classify = original
    assert set(verdict) == {"ok", "kind", "why"}
    assert verdict["ok"] is False
    assert verdict["kind"] is None
    assert isinstance(verdict["why"], str) and verdict["why"]


def test_broken_classifier_shapes_fail_closed_everywhere():
    """Bug found: classify() returned non-dict verdicts verbatim; build crashed on an evil .get."""
    original = dm_rules.classify
    try:
        for broken in (None, "yes", ["ok"], 42, _EvilGetDict(ok=True)):
            dm_rules.classify = lambda text, v=broken: v
            assert notice.build("HELP fix bug") is None, broken
            assert notice.is_allowed("HELP fix bug") is False, broken
            verdict = notice.classify("HELP fix bug")
            assert verdict["ok"] is False, broken
            assert verdict["kind"] is None, broken
        # A missing dm_rules module, or one without a callable classify.
        for broken_module in (None, object(), type("M", (), {"classify": "nope"})()):
            notice.dm_rules = broken_module
            try:
                assert notice.build("HELP fix bug") is None
                assert notice.is_allowed("HELP fix bug") is False
                assert notice.classify("HELP fix bug")["ok"] is False
            finally:
                notice.dm_rules = dm_rules
    finally:
        dm_rules.classify = original


def test_kwargs_none_values_are_skipped_like_dict_values():
    """Bug found: build(None, text=None, content='HELP ...') ignored content."""
    expected = {"text": "HELP fix bug", "content": "HELP fix bug"}
    assert notice.build(None, text=None, content="HELP fix bug") == expected
    assert notice.build(None, text=None, content=None, message="HELP fix bug") == expected
    assert notice.is_allowed(None, content="HELP fix bug") is True
    assert notice.classify(None, dm="HELP fix bug")["ok"] is True
    # Dict input already skipped None and keeps doing so.
    assert notice.build({"text": None, "content": "HELP fix bug"}) == expected


def test_blank_primary_falls_back_to_kwargs():
    """Bug found: build('', content='HELP ...') ignored kwargs; only None fell back."""
    expected = {"text": "HELP fix bug", "content": "HELP fix bug"}
    assert notice.build("", content="HELP fix bug") == expected
    assert notice.build("   ", content="HELP fix bug") == expected
    assert notice.build({}, text="HELP fix bug") == expected
    assert notice.build({"text": ""}, content="HELP fix bug") == expected
    assert notice.is_allowed("", content="HELP fix bug") is True


def test_nested_dicts_unwrap_iteratively_without_mutation():
    """Bug found: {'text': {'text': 'HELP ...'}} was str()-mangled and rejected."""
    expected = {"text": "HELP fix bug", "content": "HELP fix bug"}
    assert notice.build({"text": {"text": "HELP fix bug"}}) == expected
    assert notice.build({"text": {"content": {"message": "HELP fix bug"}}}) == expected
    assert notice.build({"outer": {"text": "HELP fix bug"}}) == expected
    deep = {"text": "HELP deep bug"}
    for _ in range(600):
        deep = {"text": deep}
    assert notice.build(deep) == {"text": "HELP deep bug", "content": "HELP deep bug"}
    # Self-referential dicts terminate as disallowed, not a hang/recursion.
    selfish = {}
    selfish["text"] = selfish
    assert notice.build(selfish) is None
    loopy = {}
    loopy["outer"] = loopy
    assert notice.build(loopy) is None
    assert notice.classify(selfish)["ok"] is False
    # Extraction never mutates the caller's dict.
    original = {"text": {"text": "HELP fix bug"}, "other": [1, 2]}
    snapshot = copy.deepcopy(original)
    notice.build(original)
    assert original == snapshot


def test_args_fallback_is_consistent_across_public_functions():
    """Bug found: is_allowed/classify ignored *args that build used as a fallback."""
    expected = {"text": "HELP fix bug", "content": "HELP fix bug"}
    assert notice.build("", "HELP fix bug") == expected
    # Bug found: a whitespace-only primary blocked the args fallback.
    assert notice.build("   ", "HELP fix bug") == expected
    assert notice.is_allowed("", "HELP fix bug") is True
    assert notice.is_allowed(None, {"text": "HELP fix bug"}) is True
    assert notice.classify("", "HELP fix bug")["ok"] is True
    assert notice.classify(None, "HELP fix bug")["kind"] == "HELP"
    # Non-string args are skipped until a usable one, bytes included.
    # Bug found: a bytes arg was silently skipped by build.
    assert notice.build("", 123, None, b"HELP fix bug") == expected
    assert notice.build("", _RaisingStr(), "HELP fix bug") == expected


def test_nonblank_primary_wins_over_fallbacks():
    # Only blank/missing primaries fall back; meaningful text (even
    # "0"/"False", and even disallowed text) is never overridden.
    assert notice.build(0, "HELP fix bug") is None
    assert notice.build("nope nope", "HELP fix bug") is None
    assert notice.build("DONE the work", "HELP fix bug") is None
    assert notice.is_allowed("DONE the work", "HELP fix bug") is False
    assert notice.build("HELP real ask", "FIX other thing") == {"text": "HELP real ask", "content": "HELP real ask"}


def test_very_long_strings_do_not_crash():
    long_allowed = "HELP " + "fix the thing " * 5000
    assert notice.build(long_allowed) == {"text": long_allowed, "content": long_allowed}
    long_unicode = "HELP " + "é🚨" * 10000
    assert notice.build(long_unicode) == {"text": long_unicode, "content": long_unicode}
    assert notice.build("HELP " + "a" * 100000) is None
    assert notice.build("x" * 100000) is None
    assert notice.is_allowed("x" * 100000) is False


def test_boundary_values_for_ask_and_key_like_runs():
    # A bare ask word is allowed; an ask + bare ack is not (existing rules).
    assert notice.build("HELP") == {"text": "HELP", "content": "HELP"}
    assert notice.build("HELP thanks") is None
    # Key-like boundary from dm_rules: 32+ char runs are refused, 31 are not.
    assert notice.build("HELP " + "a" * 31) == {"text": "HELP " + "a" * 31, "content": "HELP " + "a" * 31}
    assert notice.build("HELP " + "a" * 32) is None
    assert notice.build("HELP")["text"] == "HELP"


def test_public_aliases_and_module_getattr_behave_as_before():
    for name in ("build", "payload", "render", "make", "build_payload", "notice", "to_payload", "render_notice"):
        fn = getattr(notice, name)
        assert fn("HELP x") == {"text": "HELP x", "content": "HELP x"}
        assert fn("nope") is None
    assert notice.allowed("HELP x") is True
    assert notice.allowed_dm("nope") is False
    # The module-level __getattr__ fallback builder is intentional and
    # still there, while dunder lookups correctly raise AttributeError.
    assert notice.some_future_builder("HELP x") == {"text": "HELP x", "content": "HELP x"}
    try:
        getattr(notice, "__definitely_missing__")
    except AttributeError:
        pass
    else:
        raise AssertionError("dunder lookup should raise AttributeError")
    # Each call returns a fresh payload dict.
    first = notice.build("HELP x")
    first["text"] = "mutated"
    assert notice.build("HELP x") == {"text": "HELP x", "content": "HELP x"}
