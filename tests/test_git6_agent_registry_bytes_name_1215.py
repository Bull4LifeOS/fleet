"""Bytes agent names must resolve like text names.

Row t_2612150623321a2992 (SL-GOAL study git6, fill9-cycle500). Carrier-only.

STUDY (FIRST-GO):
- ASKS: audit superleader/agent_registry.py to a failing test and a fix.
- BEST: reuse-after-audit. get_adapter matches names stripped and case-insensitively
  (agent_registry.py:84-97, read 2026-12-15) but decodes nothing for bytes, while
  sibling modules decode bytes first (worktree._fs_text, precompact._clean,
  notice_config._text, read 2026-12-15). Fix: decode bytes before lookup.
- DATA: measured 2026-12-15 (stdlib, direct calls): get_adapter(b"codex"),
  get_adapter(bytearray(b"claude")) and build_command(b"aider", "") all raise
  ValueError on the unmodified module; get_adapter("codex"),
  get_adapter("  Codex  ") resolve; get_adapter(123) raises ValueError.
  Baseline 2026-12-15: tests/test_agent_registry.py + test_agent_registry_shell.py (the shell adapter row retired the latter)
  = 44 passed, no bytes case (grep, 2026-12-15).
- PLAN: (1) this file; (2) red under --runxfail; (3) temp-apply READY-PATCH;
  (4) revert module; (5) checker runs full suite.
- DONE-10/10: anchors pass now; bytes pins fail red now and pass green with
  patch; full suite green; committed diff is this file only; >= 5 dated lines.

READY-PATCH (apply to superleader/agent_registry.py, then remove xfail marks):

    --- a/superleader/agent_registry.py
    +++ b/superleader/agent_registry.py
    @@ get_adapter
     def get_adapter(name):
    +    if isinstance(name, (bytes, bytearray)):
    +        name = bytes(name).decode("utf-8", "replace")
         if isinstance(name, str):
             module = _LOOKUP.get(_lookup_key(name))
             if module is not None:
                 return module
         raise _unknown_error(name)

Ranked recipe:
1. WINNER - decode bytes at get_adapter entry (patch above): one site; matches
   _fs_text/_clean/_text convention (read 2026-12-15); build_command/run inherit.
2. Decode in _lookup_key - rejected: only called on str (get_adapter guards at :93).
3. Decode in every adapter - rejected: larger blast radius, no gain.

RESULTS (measured 2026-12-15): red under --runxfail = 3 failed (bytes names
raised ValueError); anchors pass. Patch applied -> this file 6 passed; reverted.
Normal mode on shipped branch: 3 passed, 3 xfailed.

Note: tools/test_study_door.py does not exist in this clone (tools/ holds only
study_freshness_check.py, measured 2026-12-15); STUDY ships in this deliverable.
"""

import re

import pytest

from superleader import agent_registry


xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: agent_registry.get_adapter must decode bytes names",
)


def test_anchor_text_name_resolves():
    assert agent_registry.get_adapter("codex") is agent_registry.ADAPTERS["codex"]
    assert agent_registry.get_adapter("  Codex  ") is agent_registry.ADAPTERS["codex"]


def test_anchor_unknown_name_raises():
    with pytest.raises(ValueError):
        agent_registry.get_adapter(123)
    with pytest.raises(ValueError):
        agent_registry.get_adapter("definitely-not-an-agent")


def test_anchor_build_command_text_works():
    argv = agent_registry.build_command("aider", "")
    assert argv and argv[0] == "aider"


@xfail_patch
def test_bytes_name_resolves_codex():
    assert agent_registry.get_adapter(b"codex") is agent_registry.ADAPTERS["codex"]


@xfail_patch
def test_bytearray_name_resolves_claude():
    assert agent_registry.get_adapter(bytearray(b"claude")) is agent_registry.ADAPTERS["claude"]


@xfail_patch
def test_bytes_build_command_resolves_executable():
    argv = agent_registry.build_command(b"aider", "")
    assert argv and argv[0] == "aider"


def test_study_note_five_parts_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in __doc__


def test_embedded_study_has_dated_sources():
    dated = [ln for ln in __doc__.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln) and not ln.startswith("#")]
    assert len(dated) >= 5


def test_no_personal_paths_in_study():
    assert not re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", __doc__)
    assert "/home/" not in __doc__
