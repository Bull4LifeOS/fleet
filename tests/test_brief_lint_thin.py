from pathlib import Path

from superleader import brief_lint


def _full_intent():
    return "build the thing now because users need a working brief lint module today"


def _full_done():
    return "DONE WHEN:\n- tests pass in tests/test_brief_lint.py\n- review finds nothing wrong\n"


def test_done_when_thin_red():
    text = (
        "INTENT: " + _full_intent() + "\n"
        "OPEN: SL-KIT-1 is in progress\n"
        "DONE WHEN: tests ok\n"
        "FILES: superleader/brief_lint.py\n"
    )
    assert "done when is thin" in brief_lint.lint(text)


def test_done_when_thin_absent_on_full():
    text = (
        "INTENT: " + _full_intent() + "\n"
        "OPEN: SL-KIT-1 is in progress\n"
        + _full_done()
        + "FILES: superleader/brief_lint.py\n"
    )
    assert "done when is thin" not in brief_lint.lint(text)


def test_intent_thin_red():
    text = (
        "INTENT: this intent is still too short for lint\n"
        "OPEN: SL-KIT-1 is in progress\n"
        + _full_done()
        + "FILES: superleader/brief_lint.py\n"
    )
    assert "intent is thin" in brief_lint.lint(text)


def test_intent_thin_absent_on_full():
    text = (
        "INTENT: " + _full_intent() + "\n"
        "OPEN: SL-KIT-1 is in progress\n"
        + _full_done()
        + "FILES: superleader/brief_lint.py\n"
    )
    assert "intent is thin" not in brief_lint.lint(text)


def test_repo_root_files_new_exists(tmp_path):
    (tmp_path / "superleader").mkdir()
    (tmp_path / "superleader" / "foo.py").write_text("x")
    text = (
        "INTENT: " + _full_intent() + "\n"
        "OPEN: SL-KIT-1 is in progress\n"
        + _full_done()
        + "FILES: superleader/foo.py (new)\n"
    )
    assert "claims new but exists: superleader/foo.py" in brief_lint.lint(text, repo_root=tmp_path)


def test_repo_root_no_module_exists(tmp_path):
    (tmp_path / "superleader").mkdir()
    (tmp_path / "superleader" / "foo.py").write_text("x")
    text = (
        "INTENT: no foo module exists and we need " + _full_intent() + "\n"
        "OPEN: SL-KIT-1 is in progress\n"
        + _full_done()
        + "FILES: superleader/brief_lint.py\n"
    )
    assert "claims new but exists: superleader/foo.py" in brief_lint.lint(text, repo_root=tmp_path)


def test_lint_without_repo_root_does_not_touch_disk(monkeypatch):
    def boom(self):
        raise AssertionError("disk read")
    monkeypatch.setattr(brief_lint.Path, "exists", boom)
    text = (
        "INTENT: " + _full_intent() + "\n"
        "OPEN: SL-KIT-1 is in progress\n"
        + _full_done()
        + "FILES: superleader/brief_lint.py\n"
    )
    brief_lint.lint(text)


def test_repo_root_open_line_no_module_exists(tmp_path):
    (tmp_path / "superleader").mkdir()
    (tmp_path / "superleader" / "bar.py").write_text("x")
    text = (
        "INTENT: " + _full_intent() + "\n"
        "OPEN: no bar module exists yet\n"
        + _full_done()
        + "FILES: superleader/brief_lint.py\n"
    )
    assert "claims new but exists: superleader/bar.py" in brief_lint.lint(text, repo_root=tmp_path)
