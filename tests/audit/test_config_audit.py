"""SL-GOAL audit tests for superleader.config (row t_261210113013caf4d1, git28).

Module audited: ``superleader/config.py`` (417 lines, confirmed in this clone).

STUDY note (written before the first code edit, per FIRST-GO):
- ASKS: audit ``superleader/config.py`` end to end; prove each defect with
  a test that is RED on the unmodified module; fix minimally where the
  brief allows; full suite green after. Files per brief: this new audit
  file + bug fixes in ``superleader/config.py`` only.
- BEST: probe hypotheses by execution against the module's own contract
  (every documented failure is a ``ConfigError`` naming the setting,
  never a crash or a silent bad credential) before calling anything a
  defect; pin spec'd behavior with guard tests.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed. Existing coverage in
  ``tests/test_config.py`` + ``test_config_backend.py`` +
  ``test_config_landing.py`` + ``test_config_edge.py`` (25 tests) +
  ``tests/test_paths.py``; ``load``/``token``/``board_from`` over JSON
  files and (fake) environs, stdlib only, no network.
- PLAN: probe bad-input classes by execution -> write these tests ->
  watch defect tests go red on the unmodified module -> minimal fixes
  -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix names
  its test; full suite green after; probed classes listed (including
  honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/config.py``, burst_lander round 1): the brief has no
``FILES:`` heading the house parser can read, so the lander allowed
only this test file (the same disposition as the sibling audit rows
for ``meter``, ``verify_gate`` and ``opencode_adapter``). Per that FIX
this branch changes this file only and leaves ``superleader/config.py``
byte-identical; the fixes are a READY-PATCH for the lead to apply to
``superleader/config.py``, each tied to its named xfail(strict) test
below. Round 1 proved defects 1-6 red-first and green with this patch
(commit fccfef3 on the round 1 branch); round 2 re-probed them plus
defects 7-9 by execution on the unmodified module.

READY-PATCH for ``superleader/config.py`` (each hunk names its tests):
- non-positive timeout (``test_zero_and_negative_test_timeout_*``):
  in ``_parse_test_timeout`` reject ``result <= 0`` in both the numeric
  and the string branch, by setting/env name, beside the finite check.
- empty main_branch (``test_empty_main_branch_*``): in ``load`` change
  ``if main_branch is None`` to ``if not main_branch`` after stripping,
  so ``""``/whitespace default to ``"main"`` like ``None`` already did.
- token values (``test_token_whitespace_only_*``,
  ``test_token_non_string_*``, ``test_token_bytes_*``): in ``token``,
  after the missing check, decode bytes/bytearray/memoryview as UTF-8
  (invalid -> ConfigError), reject non-str values by variable name
  (never the value), and reject whitespace-only strings as empty.
- empty file aliases (``test_empty_first_file_alias_*``,
  ``test_empty_backend_alias_*``): in ``_pick`` skip empty/whitespace
  string values like ``None`` falls through, so a later alias key wins.
- one-argument ``get()`` environs
  (``test_one_arg_get_environ_*``): in ``_env_get`` map a 1-arg ``get``
  returning ``None`` to ``_MISSING`` (missing, not a present override).
- broken ``__fspath__`` (``test_broken_fspath_pathlike_*``): in
  ``_path_value`` wrap ``os.fsdecode`` and in ``_read_file`` wrap the
  ``open`` block so a failing path-like raises ``ConfigError`` by name.
- broken ``__float__`` (``test_broken_float_timeout_*``): in
  ``_parse_test_timeout`` catch ``Exception`` (not only Type/Value/
  Overflow) around ``float(value)`` so a failing numeric subclass is a
  ``ConfigError`` naming the setting.
- failing ``str.strip`` (``test_failing_str_values_*``): route the
  scalar strips in ``load`` (via a small ``_stripped`` helper), the
  backend strip, the timeout string strip and the token-name strip
  through ``ConfigError`` naming the setting instead of propagating
  the subclass's exception.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH
lands it XPASSes and fails the suite until the marker is removed,
so the defects stay visible rather than silently skipped. RESULTS
round 2 (this branch, module unmodified): baseline re-verified
3650 passed, 6 skipped, 100 xfailed; this file 6 passed, 13 xfailed
(``--runxfail``: 13 failed, 6 passed - every defect body red on the
unmodified module); applying the READY-PATCH temporarily made all
13 defect-test bodies pass (13 XPASS(strict) failures, guards still
green) and the full suite stayed otherwise green (3656 passed,
6 skipped, 100 xfailed, only the 13 XPASS failures), then the module
was restored untouched (``git status`` clean apart from this file).

Defects proven RED on the unmodified module (READY-PATCH), each probed
by execution first:
1. ``test_timeout`` 0/negative accepted (env and file).
2. ``main_branch`` ``""``/whitespace stayed ``""`` instead of ``main``.
3. ``token()`` returned a whitespace-only token as a credential.
4. ``token()`` returned non-string values (int/bool/list/memoryview)
   verbatim; bytes values not decoded to text.
5. Empty/whitespace first JSON alias key blocked later alias keys.
6. One-argument ``get()`` environ reported missing keys as ``None``,
   clobbering valid file values as a present override.
7. Path-like values whose ``__fspath__`` raises crashed ``load`` with
   the raw exception instead of ``ConfigError`` (events path, config
   file path, ``SUPERLEADER_CONFIG``).
8. Numeric timeout values whose ``__float__`` raises crashed ``load``.
9. String values whose ``strip`` raises crashed ``load``/``token``.

Classes probed with NO defect found (honest negatives, pinned by the
guard tests below): fractional positive timeouts; huge-int JSON
timeout rejected by name; bytes and PathLike config paths (direct and
via ``SUPERLEADER_CONFIG``); bytes ``events_path`` decoded; a padded
token value returned verbatim (only whitespace-only is empty); the
documented present-but-empty env override still overriding the file.
Also probed by execution with no defect claimed (deliberate strictness
or by-design containers, left unpinned here): ``Decimal``/``Fraction``
timeouts rejected by type name (real inputs are JSON/env int/float/
str); hostile ``str`` subclass ``__bool__``/``__eq__`` beyond ``strip``
(an unbounded regress, not claimed); direct ``Settings(...)``
construction not validating (plain container, validated at the
``load()``/``token()`` use points); ``board_url`` syntax and
branch-name characters not validated (this module's documented scope).
"""

import json
import os
from pathlib import Path

import pytest

from superleader import config

BASE_ENV = {
    "SUPERLEADER_BOARD_URL": "http://example.com",
    "SUPERLEADER_AGENT": "agent-a",
}

READY = "READY-PATCH: "  # prefix for xfail reasons below


def _write(tmp_path, data, name="cfg.json"):
    path = tmp_path / name
    if isinstance(data, bytes):
        path.write_bytes(data)
    elif isinstance(data, str):
        path.write_text(data, encoding="utf-8")
    else:
        path.write_text(json.dumps(data), encoding="utf-8")
    return path


# --- defect 1: non-positive test_timeout ------------------------------------


@pytest.mark.xfail(strict=True, reason=READY + "timeout 0/-5 accepted from env")
def test_zero_and_negative_test_timeout_from_env_rejected():
    """Bug: timeout "0"/"-5" loaded fine, so every timed test would
    expire instantly instead of the bad setting being named."""
    for bad in ("0", "-5", 0, -1.5):
        env = dict(BASE_ENV, SUPERLEADER_TEST_TIMEOUT=bad)
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ=env)
        assert "SUPERLEADER_TEST_TIMEOUT" in str(exc_info.value)


@pytest.mark.xfail(strict=True, reason=READY + "timeout 0/-5 accepted from file")
def test_zero_and_negative_test_timeout_from_file_rejected(tmp_path):
    for index, bad in enumerate((0, -5, "0", "-2.5")):
        path = _write(
            tmp_path,
            {"board_url": "http://example.com", "agent": "a", "test_timeout": bad},
            "t%d.json" % index,
        )
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ={}, path=str(path))
        assert "test_timeout" in str(exc_info.value)


def test_positive_fractional_test_timeout_accepted():
    """Guard: a positive fractional timeout is valid and kept."""
    settings = config.load(environ=dict(BASE_ENV, SUPERLEADER_TEST_TIMEOUT="0.5"))
    assert settings.test_timeout == 0.5


def test_huge_int_test_timeout_in_file_rejected_by_name(tmp_path):
    """Already correct: a 5000-digit JSON int cannot become a float."""
    raw = (
        '{"board_url": "http://example.com", "agent": "a", '
        '"test_timeout": ' + "9" * 5000 + "}"
    )
    path = _write(tmp_path, raw)
    with pytest.raises(config.ConfigError):
        config.load(environ={}, path=str(path))


# --- defect 2: empty main_branch ---------------------------------------------


@pytest.mark.xfail(strict=True, reason=READY + 'main_branch "" from env stays ""')
def test_empty_main_branch_falls_back_to_main_from_env():
    """Bug: main_branch="" stayed "" (only None defaulted), handing an
    invalid branch name to downstream validators."""
    for bad in ("", "   ", "\t\n"):
        settings = config.load(environ=dict(BASE_ENV, SUPERLEADER_MAIN_BRANCH=bad))
        assert settings.main_branch == "main"


@pytest.mark.xfail(strict=True, reason=READY + 'main_branch "" from file stays ""')
def test_empty_main_branch_falls_back_to_main_from_file(tmp_path):
    for index, bad in enumerate(("", "  ")):
        path = _write(
            tmp_path,
            {"board_url": "http://example.com", "agent": "a", "main_branch": bad},
            "m%d.json" % index,
        )
        settings = config.load(environ={}, path=str(path))
        assert settings.main_branch == "main"


# --- defects 3 and 4: token() value handling ----------------------------------


@pytest.mark.xfail(strict=True, reason=READY + "token() returns whitespace-only token")
def test_token_whitespace_only_value_raises_naming_variable():
    """Bug: a token of only whitespace was returned as a credential
    instead of the documented missing/empty ConfigError."""
    settings = config.Settings(token_env="TOK")
    for bad in ("   ", "\t \n"):
        with pytest.raises(config.ConfigError) as exc_info:
            config.token(settings, environ={"TOK": bad})
        assert "TOK" in str(exc_info.value)


@pytest.mark.xfail(strict=True, reason=READY + "token() returns non-string values verbatim")
def test_token_non_string_value_raises_by_name_without_leaking_value():
    """Bug: token() returned int/bool/list values verbatim, so a wrong-
    typed environ value became a garbage credential downstream."""
    settings = config.Settings(token_env="TOK")
    for bad, marker in ((987654321, "987654321"), (["audit-marker"], "audit-marker")):
        with pytest.raises(config.ConfigError) as exc_info:
            config.token(settings, environ={"TOK": bad})
        assert "TOK" in str(exc_info.value)
        assert marker not in str(exc_info.value)
    with pytest.raises(config.ConfigError):
        config.token(settings, environ={"TOK": True})


@pytest.mark.xfail(strict=True, reason=READY + "token() does not decode bytes token values")
def test_token_bytes_value_is_decoded_to_text():
    settings = config.Settings(token_env="TOK")
    assert config.token(settings, environ={"TOK": b"tok-value"}) == "tok-value"
    assert config.token(settings, environ={"TOK": bytearray(b"tok-value")}) == "tok-value"
    assert config.token(settings, environ={"TOK": memoryview(b"tok-value")}) == "tok-value"
    with pytest.raises(config.ConfigError):
        config.token(settings, environ={"TOK": b"   "})


def test_token_padded_value_returned_verbatim():
    """Guard: padding around a real token is the caller's; only a
    whitespace-only value counts as empty (see defect 3)."""
    settings = config.Settings(token_env="TOK")
    assert config.token(settings, environ={"TOK": "  tok-value  "}) == "  tok-value  "


# --- defect 5: empty first file alias blocks later aliases --------------------


@pytest.mark.xfail(strict=True, reason=READY + "empty first file alias blocks later keys")
def test_empty_first_file_alias_falls_through(tmp_path):
    """Bug: {"board_url": "", "url": ...} reported board_url missing
    although a valid alias key was present (None first key already fell
    through to the alias)."""
    cases = [
        (
            {"board_url": "", "url": "http://alias.example", "agent": "a"},
            "board_url",
            "http://alias.example",
        ),
        (
            {"board_url": "  ", "url": "http://alias.example", "agent": "a"},
            "board_url",
            "http://alias.example",
        ),
        (
            {"board_url": "http://example.com", "agent": "a",
             "token_env": "", "tokenEnv": "ALIAS_TOK"},
            "token_env",
            "ALIAS_TOK",
        ),
        (
            {"board_url": "http://example.com", "agent": "a",
             "db_path": "", "path": "data/board.db"},
            "db_path",
            "data/board.db",
        ),
    ]
    for index, (data, field, expected) in enumerate(cases):
        path = _write(tmp_path, data, "a%d.json" % index)
        settings = config.load(environ={}, path=str(path))
        assert getattr(settings, field) == expected


@pytest.mark.xfail(strict=True, reason=READY + "empty backend alias blocks sqlite alias")
def test_empty_backend_alias_falls_through_to_sqlite(tmp_path):
    path = _write(tmp_path, {"backend": "", "board": "sqlite"})
    settings = config.load(environ={}, path=str(path))
    assert settings.backend == "sqlite"


# --- defect 6: one-argument get() environ --------------------------------------


class _OneArgGet:
    """Mapping whose get() accepts no default (missing key -> None)."""

    def __init__(self, values):
        self._values = values

    def get(self, key):
        return self._values.get(key)


@pytest.mark.xfail(
    strict=True,
    reason=READY + "1-arg get() missing key clobbers file value as None override",
)
def test_one_arg_get_environ_missing_key_does_not_clobber_file(tmp_path):
    """Bug: SUPERLEADER_BOARD_URL absent from a 1-arg-get environ came
    back as None and overrode the valid file value with a missing error."""
    path = _write(
        tmp_path, {"board_url": "http://file.example", "agent": "file-agent"}
    )
    env = _OneArgGet({"SUPERLEADER_AGENT": "env-agent"})
    settings = config.load(environ=env, path=str(path))
    assert settings.board_url == "http://file.example"
    assert settings.agent == "env-agent"


# --- defect 7: path-like whose __fspath__ raises -------------------------------


class _BrokenFspath(os.PathLike):
    """A PathLike (an accepted type here) whose __fspath__ always raises."""

    def __fspath__(self):
        raise RuntimeError("fspath boom")


@pytest.mark.xfail(strict=True, reason=READY + "broken __fspath__ crashes load()/_read_file")
def test_broken_fspath_pathlike_raises_config_error():
    """Bug: a failing __fspath__ escaped _path_value/_read_file as a raw
    RuntimeError, although every documented failure is a ConfigError."""
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ=dict(BASE_ENV, SUPERLEADER_EVENTS=_BrokenFspath()))
    assert "events_path" in str(exc_info.value)
    with pytest.raises(config.ConfigError):
        config.load(environ={}, path=_BrokenFspath())
    with pytest.raises(config.ConfigError):
        config.load(environ={"SUPERLEADER_CONFIG": _BrokenFspath()})


# --- defect 8: numeric whose __float__ raises -----------------------------------


class _BrokenFloat(float):
    """A float whose __float__ always raises."""

    def __float__(self):
        raise RuntimeError("float boom")


class _BrokenInt(int):
    """An int whose __float__ always raises."""

    def __float__(self):
        raise RuntimeError("float boom")


@pytest.mark.xfail(strict=True, reason=READY + "broken __float__ crashes _parse_test_timeout")
def test_broken_float_timeout_raises_config_error():
    """Bug: float()/int subclasses with a failing __float__ escaped
    _parse_test_timeout as a raw RuntimeError (only Type/Value/Overflow
    were caught), although it promises ConfigError for bad numbers."""
    for bad in (_BrokenFloat(5), _BrokenInt(5)):
        env = dict(BASE_ENV, SUPERLEADER_TEST_TIMEOUT=bad)
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ=env)
        assert "SUPERLEADER_TEST_TIMEOUT" in str(exc_info.value)


# --- defect 9: string whose strip() raises --------------------------------------


class _BrokenStripStr(str):
    """A str whose strip() always raises (a failing accepted value)."""

    def strip(self, *args, **kwargs):
        raise RuntimeError("strip boom")


@pytest.mark.xfail(strict=True, reason=READY + "failing str.strip crashes load()/token()")
def test_failing_str_values_raise_config_error_not_crash():
    """Bug: str values whose strip() raises crashed load() (scalar and
    backend paths, timeout parsing) and token() (token_env name),
    although the module's contract is ConfigError naming the setting,
    never a crash on a failing value."""
    env = dict(BASE_ENV, SUPERLEADER_BOARD_URL=_BrokenStripStr("http://x.example"))
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ=env)
    assert "board_url" in str(exc_info.value)

    env = dict(BASE_ENV, SUPERLEADER_TEST_TIMEOUT=_BrokenStripStr("5"))
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ=env)
    assert "SUPERLEADER_TEST_TIMEOUT" in str(exc_info.value)

    settings = config.Settings(token_env=_BrokenStripStr("TOK"))
    with pytest.raises(config.ConfigError) as exc_info:
        config.token(settings, environ={"TOK": "tok-value"})
    assert "token_env" in str(exc_info.value)

    settings = config.Settings(token_env="TOK")
    with pytest.raises(config.ConfigError) as exc_info:
        config.token(settings, environ={"TOK": _BrokenStripStr("tok-value")})
    assert "TOK" in str(exc_info.value)


# --- probed-correct gaps (green before and after) ------------------------------


def test_bytes_and_pathlike_config_paths_load(tmp_path):
    path = _write(tmp_path, {"board_url": "http://example.com", "agent": "a"})
    assert config.load(environ={}, path=os.fsencode(str(path))).agent == "a"
    assert config.load(environ={"SUPERLEADER_CONFIG": Path(path)}).agent == "a"


def test_bytes_events_path_from_env_is_decoded():
    settings = config.load(
        environ=dict(BASE_ENV, SUPERLEADER_EVENTS=b"data/events.json")
    )
    assert settings.events_path == "data/events.json"


def test_present_empty_env_override_still_overrides_file(tmp_path):
    """Guard for the documented rule (load docstring/_env_get): a
    present-but-empty env value overrides the file, here to missing."""
    path = _write(
        tmp_path, {"board_url": "http://file.example", "agent": "file-agent"}
    )
    env = {"SUPERLEADER_BOARD_URL": "", "SUPERLEADER_AGENT": "env-agent"}
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ=env, path=str(path))
    assert "board_url" in str(exc_info.value)
