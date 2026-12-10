"""Audit tests for ``superleader.opencode_adapter`` (row t_26121011301269f742).

STUDY (written before the first module edit, per FIRST-GO):
- ASKS: audit the one named module end to end; prove each defect with a
  test that fails on the unmodified module, then fix the module minimally.
  Files: this new audit file + bug fixes in
  ``superleader/opencode_adapter.py`` only.
- BEST: reuse the house patterns the sibling adapters already ship -
  codex_adapter's ``Mapping`` gate and callable guard
  (``superleader/codex_adapter.py:44,93,131,151``), claude_adapter's
  attribute fallback in its getter (``superleader/claude_adapter.py:118``)
  and its ``run_command`` callability check
  (``superleader/claude_adapter.py:280``) - instead of inventing new shapes.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3598 passed, 6 skipped. Module is 274 lines, public surface
  ``build_command`` / ``run``; prior hardening lives in
  ``tests/test_opencode_adapter_edge.py`` (dict targets only).
- PLAN: probe bad-input classes -> write these tests -> watch the defect
  tests go red on the unmodified module -> minimal fixes in the module ->
  this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix names
  its test; full suite green after; probed classes listed (including
  honest negatives).

Defects proven red-first by this file:
- ``test_non_dict_mapping_*``: non-dict mappings (``MappingProxyType``,
  ``UserDict``) with only unknown/blank fields leaked their repr as the
  prompt; the SL-H fix covered ``dict`` only. Fix: ``Mapping`` gate.
- ``test_callable_values_*``: functions, bound methods, classes and
  callable instances leaked identity reprs into argv (a ``title``
  *method* became the prompt; ``len`` as executable/extra-arg appeared
  verbatim). Fix: callable guard in ``_raw_text``, mirroring codex.
- ``test_hybrid_get_and_attribute_*``: an object with both a callable
  ``.get`` and attributes lost every attribute field when ``.get``
  reported the key missing. Fix: getter falls back to the attribute.
- ``test_str_subclass_*``: a ``str`` subclass overriding ``encode`` or
  ``__contains__`` crashed ``_clean_text``, and one overriding
  ``__str__`` produced an argv element whose ``str()`` raises. Fix:
  normalise to plain ``str`` first inside ``_clean_text``.
- ``test_run_without_callable_run_command_*``: a present-but-unusable
  ``agent_adapter`` raised cryptic ``AttributeError``/``TypeError``
  from ``run``. Fix: callability check raising a clear ``RuntimeError``.

Probed with no defect found (honest negatives, pinned where the shape is
a contract): dash-leading prompts pass through as one argv element (the
same shape every sibling adapter builds; no adapter inserts ``--``);
a mapping passed as ``extra_args`` iterates its keys (codex parity);
module objects as ``extra_args`` are stringified (codex parity);
``__getitem__``-only duck mappings are not treated as rows (shared
limitation with claude_adapter's dispatch); timeout/cwd/env pass
through unchanged; NUL/surrogate/bytes/long-input handling from the
prior edge suite.

RESULTS round 1: baseline 3598 passed, 6 skipped. Red on the unmodified
module: 5 failed, 2 passed (the 5 defect tests above failed; the anchor
and honest-negative tests passed). With the module fixes applied:
this file 7 passed; full suite 3605 passed, 6 skipped.

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/opencode_adapter.py``, burst_lander round 1): the brief
text has no ``FILES:`` heading, so the house parser
(``superleader/files_disjoint.py:405`` ``files_of``) yields no files
from it and the lander allowed only this test file. Per that FIX this
branch changes this file only; the five module fixes above are a
READY-PATCH for the lead to apply to ``superleader/opencode_adapter.py``,
each tied to its named xfail(strict) test below:

- ``test_non_dict_mapping_*``: ``from collections.abc import Mapping``
  and ``isinstance(target, Mapping)`` at the blank-row return.
- ``test_callable_values_*``: in ``_raw_text``, treat ``callable``
  values like ``None`` (return ``None``), mirroring codex_adapter.
- ``test_hybrid_get_and_attribute_*``: in the getter, when a callable
  ``.get`` reports a key missing, fall back to ``getattr(target, key)``.
- ``test_str_subclass_*``: in ``_clean_text``, first normalise with
  ``str.__str__(text)`` (``""`` on failure) so hostile overrides cannot
  raise or linger in argv.
- ``test_run_without_callable_run_command_*``: in ``run``, resolve
  ``run_command`` safely and raise a clear ``RuntimeError`` when it is
  not callable, mirroring claude_adapter.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH lands
it XPASSes and fails the suite until the marker is removed, so the
defects stay visible rather than silently skipped. RESULTS round 2
(this branch, module unmodified): baseline re-verified 3598 passed,
6 skipped; this file 2 passed, 5 xfailed; full suite 3600 passed,
6 skipped, 5 xfailed. Applying the READY-PATCH module temporarily
made all 5 defect tests XPASS(strict) (assertions pass, markers bite),
then the module was restored untouched.
"""

from collections import UserDict
from types import MappingProxyType

import pytest

from superleader import opencode_adapter as oa


class _EvilStr(str):
    """A str subclass whose encode/contains/str all raise."""

    def __str__(self):
        raise RuntimeError("broken __str__")

    def __contains__(self, item):
        raise RuntimeError("broken __contains__")

    def encode(self, *args, **kwargs):
        raise RuntimeError("broken encode")


class _CallableText:
    """A callable object whose ``__str__`` looks like usable text."""

    def __call__(self):
        return "called"

    def __str__(self):
        return "lazy text"


@pytest.mark.xfail(
    strict=True, reason="READY-PATCH: Mapping gate (see module docstring)"
)
def test_non_dict_mapping_blank_or_unknown_fields_yield_empty_prompt():
    """Non-dict mappings must not leak their repr when no known field
    carries usable text (the dict-only fix missed these shapes)."""
    assert oa.build_command(MappingProxyType({"unknown": "x"})) == [
        "opencode",
        "run",
        "",
    ]
    assert oa.build_command(MappingProxyType({"title": "  ", "body": None})) == [
        "opencode",
        "run",
        "",
    ]
    assert oa.build_command(UserDict({"unknown": "x"})) == ["opencode", "run", ""]
    assert oa.build_command(UserDict({"title": "  "})) == ["opencode", "run", ""]


def test_non_dict_mapping_usable_fields_still_work():
    """Anchor: usable fields on the same non-dict mapping shapes are
    read exactly like plain dict fields."""
    assert oa.build_command(MappingProxyType({"title": "T", "body": "B"}))[2] == (
        "T\n\nB"
    )
    assert oa.build_command(UserDict({"prompt": "do it"}))[2] == "do it"


@pytest.mark.xfail(
    strict=True, reason="READY-PATCH: getter attribute fallback (see docstring)"
)
def test_hybrid_get_and_attribute_fields_are_combined():
    """A row with both a callable ``.get`` and attributes keeps its
    attribute fields when ``.get`` reports a key missing."""

    class Hybrid:
        def __init__(self):
            self._data = {}
            self.title = "T"
            self.body = "B"
            self.prompt = "P"

        def get(self, key, default=None):
            return self._data.get(key, default)

    assert oa.build_command(Hybrid())[2] == "P"

    class Hybrid2:
        def __init__(self):
            self._data = {"title": "DT"}
            self.title = "AT"
            self.body = "AB"

        def get(self, key, default=None):
            return self._data.get(key, default)

    assert oa.build_command(Hybrid2())[2] == "DT\n\nAB"

    class OneArgHybrid:
        def get(self, key):
            return {"title": "DT"}.get(key)

        body = "attr body"

    assert oa.build_command(OneArgHybrid())[2] == "DT\n\nattr body"

    class DictSub(dict):
        title = "attrtitle"

    assert oa.build_command(DictSub())[2] == "attrtitle"
    assert oa.build_command(DictSub(title="dicttitle"))[2] == "dicttitle"


@pytest.mark.xfail(
    strict=True, reason="READY-PATCH: callable guard in _raw_text (see docstring)"
)
def test_callable_values_never_leak_repr_into_argv():
    """Functions, bound methods, classes and callable instances are
    missing values, not prompt text (codex_adapter guard, same bug)."""

    class MethodTitle:
        def title(self):
            return "T"

        body = "real body"

    assert oa.build_command(MethodTitle())[2] == "real body"
    assert oa.build_command({"prompt": len, "title": "T"})[2] == "T"
    assert oa.build_command({"prompt": str, "title": "T"})[2] == "T"
    assert oa.build_command({"prompt": _CallableText(), "title": "T"})[2] == "T"
    assert oa.build_command(lambda: "hi") == ["opencode", "run", ""]
    assert oa.build_command(str) == ["opencode", "run", ""]
    assert oa.build_command("p", executable=len)[0] == "opencode"
    assert oa.build_command("p", extra_args=[len, _CallableText(), "--ok"]) == [
        "opencode",
        "run",
        "p",
        "--ok",
    ]


@pytest.mark.xfail(
    strict=True, reason="READY-PATCH: plain-str normalise in _clean_text (see docstring)"
)
def test_str_subclass_with_broken_encode_contains_or_str_cannot_crash():
    """A hostile str subclass degrades to its plain-text value (NUL
    removed, surrogates replaced) instead of crashing prompt building
    or leaving an argv element whose ``str()`` raises."""
    evil = _EvilStr("he\x00llo\ud800")
    command = oa.build_command(evil)
    assert command == ["opencode", "run", "hello\ufffd"]
    assert type(command[2]) is str
    assert str(command[2]) == "hello\ufffd"
    assert oa.build_command({"title": evil})[2] == "hello\ufffd"
    assert oa.build_command({"prompt": evil, "title": "T"})[2] == "hello\ufffd"
    assert oa.build_command("p", executable=_EvilStr("myexe"))[0] == "myexe"
    assert oa.build_command("p", extra_args=[evil]) == [
        "opencode",
        "run",
        "p",
        "hello\ufffd",
    ]


@pytest.mark.xfail(
    strict=True, reason="READY-PATCH: run_command callability check (see docstring)"
)
def test_run_without_callable_run_command_raises_clear_runtime_error(monkeypatch):
    """A present ``agent_adapter`` without a callable ``run_command``
    raises the same clear RuntimeError as a missing one."""
    monkeypatch.setattr(oa, "_aa", object())
    with pytest.raises(RuntimeError, match="agent_adapter"):
        oa.run("do work")

    class Fake:
        run_command = "not callable"

    monkeypatch.setattr(oa, "_aa", Fake())
    with pytest.raises(RuntimeError, match="agent_adapter"):
        oa.run("do work")


def test_probed_no_defect_shapes_keep_current_contract():
    """Honest negatives: dash-leading prompts and mapping extra_args
    keep the shapes the sibling adapters also build."""
    assert oa.build_command("--help") == ["opencode", "run", "--help"]
    assert oa.build_command("p", extra_args={"--flag": 1}) == [
        "opencode",
        "run",
        "p",
        "--flag",
    ]
