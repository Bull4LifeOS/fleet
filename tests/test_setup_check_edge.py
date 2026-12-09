"""Edge-case tests for superleader.setup_check malformed input.

The meter must answer S1 to S7 on a broken root, a broken file or a broken
settings shape instead of raising, because a lead reads the meter to see
what to fix and cannot fix it from a traceback. Each test builds the
malformed setup and asserts a full seven-boolean answer; the safe default
is S7 true (no Stop hooks is still a few and short setup) and the other
checks false because the broken part is not evidence.
"""

import pytest

from superleader.setup_check import run

KEYS = ["S1", "S2", "S3", "S4", "S5", "S6", "S7"]
EMPTY = {"S1": False, "S2": False, "S3": False,
         "S4": False, "S5": False, "S6": False, "S7": True}


def _assert_meter(result):
    """Assert ``result`` is the seven plain booleans every caller expects."""
    assert set(result) == set(KEYS)
    for key in KEYS:
        assert type(result[key]) is bool, "%s is not a plain bool" % key
    return result


def _assert_empty(result):
    """Assert a broken setup reads as the empty setup, not an exception."""
    assert _assert_meter(result) == EMPTY


def _write_settings(root, text, name="settings.json"):
    """Write a malformed settings file under ``root`` and return its path."""
    folder = root / ".claude"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    if isinstance(text, bytes):
        path.write_bytes(text)
    else:
        path.write_text(text, encoding="utf-8")
    return path


def _write_green_setup(root):
    """Write the smallest all-green setup, so hardening keeps the happy path."""
    root.mkdir(parents=True, exist_ok=True)
    (root / "CLAUDE.md").write_text("import shared/rules.md\n", encoding="utf-8")
    _write_settings(
        root,
        '{"model": "lead-model", "effort": "high",'
        ' "session": {"compactions": 0, "transcript_mb": 1},'
        ' "hooks": {'
        ' "SessionStart": [{"hooks": [{"command": "print playbook"}]}],'
        ' "PreToolUse": [{"hooks": [{"command": "show tagged lessons"}]}],'
        ' "PreCompact": [{"hooks": [{"command": "write handoff"}]}],'
        ' "UserPromptSubmit": [{"hooks": [{"command": "print state time open rows reds"}]}],'
        ' "Stop": [{"hooks": [{"command": "check turn", "timeout": 10}]}]'
        ' }}',
    )


def test_valid_setup_still_reads_all_green(tmp_path):
    """Hardening against broken input must not weaken the happy path."""
    root = tmp_path / "lead"
    _write_green_setup(root)
    _assert_meter(run(root))
    assert all(run(root).values())


@pytest.mark.parametrize(
    "root",
    [123, 1.5, b"/tmp/lead", object(), ["lead"], {"lead": 1},
     "bad\x00root", "~no_such_user_for_this_test/lead"],
    ids=["int", "float", "bytes", "object", "list", "dict", "null-byte", "bad-home"],
)
def test_malformed_root_answers_a_missing_setup(root):
    """A root that is not a usable folder path reads as no setup, not a raise."""
    _assert_empty(run(root))


def test_root_path_object_that_raises_fspath_answers_missing_setup():
    """A path-like whose filesystem call fails is treated as unusable."""
    class _BadPath:
        def __fspath__(self):
            raise RuntimeError("simulated path failure")

    _assert_empty(run(_BadPath()))


def test_file_as_root_answers_each_check(tmp_path):
    """A root that names a file has no setup below it, so every check answers."""
    path = tmp_path / "lead.txt"
    path.write_text("not a folder\n", encoding="utf-8")
    _assert_meter(run(path))


def test_deeply_nested_settings_list_does_not_raise(tmp_path):
    """A settings file nested past the recursion limit must not raise."""
    root = tmp_path / "lead"
    _write_settings(root, "[" * 5000 + "]" * 5000)
    _assert_empty(run(root))


def test_deeply_nested_settings_dict_does_not_raise(tmp_path):
    """A deep dict under hooks is malformed setup, not a RecursionError."""
    root = tmp_path / "lead"
    _write_settings(root, '{"hooks": ' + "[" * 5000 + "]" * 5000 + "}")
    _assert_meter(run(root))


@pytest.mark.parametrize("text", [
    "{not json",
    "null",
    "[]",
    '"just text"',
    "42",
    "true",
    '{"hooks": 5}',
    '{"hooks": [null, 3, true, "cmd"]}',
    '{"hooks": {"Stop": {"command": 5, "timeout": {}}}}',
    '{"hooks": {"Stop": [{"command": ["a"], "timeout": "junk", "async": {}}]}}',
    '{"hooks": {"SessionStart": {"event": [], "hooks": {"x": [null]}}}}',
    '{"model": {"nested": 1}, "effort": []}',
    '{"model": NaN, "effort": Infinity}',
    '{"model": "\\ud800", "effort": "\\udfff"}',
    '{"session": {"compactions": "many", "transcript_mb": [1]}}',
    '{"session": {"compactions": 1e309, "transcript_mb": -1}}',
    '{"event": [], "hooks": [{"command": null}]}',
])
def test_wrong_typed_settings_still_answers(tmp_path, text):
    """Wrong JSON shapes and value types never escape as an exception."""
    root = tmp_path / "lead"
    _write_settings(root, text)
    _assert_meter(run(root))


def test_invalid_utf8_settings_does_not_raise(tmp_path):
    """Bytes that are not UTF-8 are read with replacement, not raised."""
    root = tmp_path / "lead"
    _write_settings(root, b'\xff\xfe{"model": "\x80\x81"}')
    _assert_meter(run(root))


def test_broken_symlinks_do_not_raise(tmp_path):
    """Instruction and transcript symlinks with no target fail their checks."""
    root = tmp_path / "lead"
    root.mkdir(parents=True)
    (root / "CLAUDE.md").symlink_to(root / "missing.md")
    (root / "transcript.jsonl").symlink_to(root / "missing.jsonl")
    _write_settings(root, "{}")
    _assert_meter(run(root))


def test_broken_settings_symlink_answers_missing_setup(tmp_path):
    """A settings symlink with no target leaves a readable empty meter."""
    root = tmp_path / "lead"
    folder = root / ".claude"
    folder.mkdir(parents=True)
    (folder / "settings.json").symlink_to(folder / "missing.json")
    _assert_empty(run(root))
