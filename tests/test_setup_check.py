"""Tests for superleader.setup_check.

The meter is integration-tested through :func:`run` on small fixture folders:
each setup writes instructions and settings files, ``run`` reads them, and the
result is compared with the expected seven booleans. The tests never touch the
network and never need a real agent host.
"""

import json
import socket
import urllib.request

import pytest

from superleader.setup_check import run

KEYS = ["S1", "S2", "S3", "S4", "S5", "S6", "S7"]


def _hook(command, timeout=None, **extra):
    """Build one hook group the way agent-host settings nest it."""
    node = {"type": "command", "command": command}
    if timeout is not None:
        node["timeout"] = timeout
    node.update(extra)
    return {"hooks": [node]}


def _default_settings():
    """Return a settings object that passes all seven checks."""
    return {
        "model": "lead-model",
        "effort": "high",
        "session": {"compactions": 0, "transcript_mb": 1},
        "hooks": {
            "SessionStart": [_hook("print playbook")],
            "PreToolUse": [_hook("show tagged lessons")],
            "PreCompact": [_hook("write handoff")],
            "UserPromptSubmit": [_hook("print state time open rows reds")],
            "Stop": [_hook("check turn", timeout=10)],
        },
    }


def _write_setup(root, instructions="import shared/rules.md\n", **overrides):
    """Write a lead setup under ``root`` and return its settings path.

    ``overrides`` replaces top-level settings keys; a ``hooks`` override
    replaces only the named hook events so every other event stays green.
    This keeps each test focused on the one check it breaks.
    """
    root.mkdir(parents=True, exist_ok=True)
    (root / "CLAUDE.md").write_text(instructions, encoding="utf-8")
    shared = root / "shared"
    shared.mkdir(exist_ok=True)
    (shared / "rules.md").write_text("shared rules\n", encoding="utf-8")

    data = _default_settings()
    for key, value in overrides.items():
        if key == "hooks":
            data["hooks"].update(value)
        else:
            data[key] = value

    settings = root / ".claude"
    settings.mkdir(exist_ok=True)
    path = settings / "settings.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def _assert_only(result, failed):
    """Assert ``result`` is seven booleans with exactly ``failed`` false."""
    assert set(result) == set(KEYS)
    for key in KEYS:
        assert type(result[key]) is bool, "%s is not a plain bool" % key
        assert result[key] == (key != failed), "%s had the wrong value" % key


def test_all_green_returns_seven_true(tmp_path):
    """A complete setup reads as seven true booleans."""
    root = tmp_path / "lead"
    _write_setup(root)
    assert run(root) == {"S1": True, "S2": True, "S3": True,
                         "S4": True, "S5": True, "S6": True, "S7": True}


def test_run_accepts_a_string_root(tmp_path):
    """The public root may be a path string, as callers commonly pass."""
    root = tmp_path / "lead"
    _write_setup(root)
    assert run(str(root)) == run(root)


def test_missing_rules_import_fails_s1_only(tmp_path):
    """A lead whose instructions do not import the shared rules fails S1."""
    root = tmp_path / "lead"
    _write_setup(root, instructions="Read the shared rules when unsure.\n")
    _assert_only(run(root), "S1")


@pytest.mark.parametrize("line", [
    "import shared/rules.md",
    "include ./shared/rules.md",
    "@" "shared/rules.md",
    "- [Rules](shared/rules.md)",
])
def test_import_line_forms_pass_s1(tmp_path, line):
    """Each accepted import spelling is read as a live rules import."""
    root = tmp_path / "lead"
    _write_setup(root, instructions=line + "\n")
    assert run(root)["S1"] is True


@pytest.mark.parametrize("text", [
    '"@" "shared/rules.md"\n',
    "`@" "shared/rules.md`\n",
    "> import shared/rules.md\n",
    "```\n@" "shared/rules.md\n```\n",
    "The shared/rules.md file is worth reading.\n",
    'Add `@' "shared/rules.md` to the instructions.\n",
    'Add "@' "shared/rules.md\" to the instructions.\n",
])
def test_quoted_fenced_or_mentioned_rules_do_not_pass_s1(tmp_path, text):
    """A copied or merely mentioned path is not a live rules import."""
    root = tmp_path / "lead"
    _write_setup(root, instructions=text)
    assert run(root)["S1"] is False


def test_missing_playbook_hook_fails_s2_only(tmp_path):
    """S2 needs a session-start hook that prints the playbook."""
    root = tmp_path / "lead"
    _write_setup(root, hooks={"SessionStart": [_hook("echo hello")]})
    _assert_only(run(root), "S2")


def test_missing_door_hook_fails_s2_only(tmp_path):
    """S2 also needs a door hook that shows the tagged lessons."""
    root = tmp_path / "lead"
    _write_setup(root, hooks={"PreToolUse": [_hook("echo hello")]})
    _assert_only(run(root), "S2")


def test_missing_handoff_hook_fails_s3_only(tmp_path):
    """S3 needs a pre-compaction hook that writes the handoff."""
    root = tmp_path / "lead"
    _write_setup(root, hooks={"PreCompact": [_hook("echo hello")]})
    _assert_only(run(root), "S3")


def test_missing_state_hook_fails_s4_only(tmp_path):
    """S4 needs a per-prompt hook that prints the live state line."""
    root = tmp_path / "lead"
    _write_setup(root, hooks={"UserPromptSubmit": [_hook("echo hello")]})
    _assert_only(run(root), "S4")


def test_short_job_words_do_not_match_inside_other_words(tmp_path):
    """A command with ``row`` or ``red`` inside another word is not state."""
    root = tmp_path / "lead"
    _write_setup(root, hooks={"UserPromptSubmit": [_hook("throw a hundred")]})
    _assert_only(run(root), "S4")


def test_door_word_does_not_match_inside_another_word(tmp_path):
    """A command with ``tag`` inside ``stage`` is not a door hook."""
    root = tmp_path / "lead"
    _write_setup(root, hooks={"PreToolUse": [_hook("stage the build")]})
    _assert_only(run(root), "S2")


def test_camel_case_hook_command_still_names_its_job(tmp_path):
    """A camel-case command such as ``printStateLine`` names a state line."""
    root = tmp_path / "lead"
    _write_setup(root, hooks={"UserPromptSubmit": [_hook("printStateLine")]})
    assert run(root)["S4"] is True


def test_model_without_effort_fails_s5_only(tmp_path):
    """A pinned model with no pinned effort still fails S5."""
    root = tmp_path / "lead"
    _write_setup(root, effort=None)
    _assert_only(run(root), "S5")


def test_effort_without_model_fails_s5_only(tmp_path):
    """A pinned effort with no pinned model still fails S5."""
    root = tmp_path / "lead"
    _write_setup(root, model=None)
    _assert_only(run(root), "S5")


def test_more_than_three_synchronous_stop_hooks_fails_s7(tmp_path):
    """Four synchronous Stop hooks are one too many, so S7 is false."""
    root = tmp_path / "lead"
    stops = [_hook("check turn", timeout=10) for _ in range(4)]
    _write_setup(root, hooks={"Stop": stops})
    _assert_only(run(root), "S7")


def test_long_synchronous_stop_hook_fails_s7(tmp_path):
    """One synchronous Stop hook over 20 seconds fails S7."""
    root = tmp_path / "lead"
    _write_setup(root, hooks={"Stop": [_hook("check turn", timeout=21)]})
    _assert_only(run(root), "S7")


def test_three_twenty_second_stop_hooks_pass_s7(tmp_path):
    """Three synchronous hooks of exactly 20 seconds sit at the limit."""
    root = tmp_path / "lead"
    stops = [_hook("check turn", timeout=20) for _ in range(3)]
    _write_setup(root, hooks={"Stop": stops})
    assert run(root)["S7"] is True


def test_async_long_stop_hooks_do_not_count_for_s7(tmp_path):
    """Async Stop hooks do not hold the turn open, so S7 ignores them."""
    root = tmp_path / "lead"
    stops = [
        _hook("slow check", timeout=60, **{"async": True}),
        _hook("other slow check", timeout=60, **{"async": True}),
    ]
    _write_setup(root, hooks={"Stop": stops})
    assert run(root)["S7"] is True


def test_flat_stop_hook_list_is_counted(tmp_path):
    """A flat Stop list is read as hooks, not skipped as an unknown shape."""
    root = tmp_path / "lead"
    stops = [{"command": "check turn", "timeout": 30}]
    _write_setup(root, hooks={"Stop": stops})
    _assert_only(run(root), "S7")


def test_too_many_compactions_fails_s6_only(tmp_path):
    """A session past three compactions must restart, so S6 is false."""
    root = tmp_path / "lead"
    _write_setup(root, session={"compactions": 4, "transcript_mb": 1})
    _assert_only(run(root), "S6")


def test_too_large_transcript_fails_s6_only(tmp_path):
    """A transcript past 300 MB must restart, so S6 is false."""
    root = tmp_path / "lead"
    _write_setup(root, session=None)
    transcript = root / "transcript.jsonl"
    with open(transcript, "wb") as handle:
        handle.truncate(301 * 1024 * 1024)
    _assert_only(run(root), "S6")


def test_missing_root_still_answers_each_check(tmp_path):
    """A missing folder yields false presence checks instead of raising."""
    result = run(tmp_path / "absent")
    assert set(result) == set(KEYS)
    for key in ("S1", "S2", "S3", "S4", "S5", "S6"):
        assert result[key] is False
    assert result["S7"] is True  # no Stop hooks is still a few and short setup


def test_damaged_settings_file_still_answers_each_check(tmp_path):
    """A broken settings file leaves a readable meter rather than an error."""
    root = tmp_path / "lead"
    path = _write_setup(root)
    path.write_text("{not json", encoding="utf-8")
    result = run(root)
    assert set(result) == set(KEYS)
    assert all(type(value) is bool for value in result.values())
    assert result["S1"] is True


def test_run_makes_no_network_call(tmp_path, monkeypatch):
    """Every check is file-only: a guarded socket never fires."""
    root = tmp_path / "lead"
    _write_setup(root)
    calls = []

    def _refuse(*args, **kwargs):
        calls.append(args)
        raise AssertionError("network access is not allowed")

    monkeypatch.setattr(socket, "socket", _refuse)
    monkeypatch.setattr(socket, "create_connection", _refuse)
    monkeypatch.setattr(urllib.request, "urlopen", _refuse)
    assert run(root) == {"S1": True, "S2": True, "S3": True,
                         "S4": True, "S5": True, "S6": True, "S7": True}
    assert calls == []
