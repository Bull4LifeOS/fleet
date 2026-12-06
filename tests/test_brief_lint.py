from superleader import brief_lint


def _good():
    return (
        "INTENT: build the thing now because users need a working brief lint module today\n"
        "OPEN: SL-KIT-1 is in progress\n"
        "DONE WHEN:\n"
        "- tests pass in tests/test_brief_lint.py\n"
        "- review finds nothing wrong\n"
        "FILES: superleader/brief_lint.py\n"
    )


def test_all_parts_present_is_ok():
    assert brief_lint.lint(_good()) == []


def test_missing_part():
    text = (
        "INTENT: build the thing now because users need it\n"
        "DONE WHEN: tests pass in tests/test_brief_lint.py\n"
        "FILES: superleader/brief_lint.py\n"
    )
    assert "missing: OPEN" in brief_lint.lint(text)


def test_empty_part():
    text = (
        "INTENT: x\n"
        "OPEN: other open rows touch this module\n"
        "DONE WHEN: tests pass in tests/test_brief_lint.py\n"
        "FILES: superleader/brief_lint.py\n"
    )
    assert "empty: INTENT" in brief_lint.lint(text)


def test_too_long():
    text = _good() + ("a" * 6000)
    assert "too long: split the row" in brief_lint.lint(text)


def test_pasted_quote():
    text = _good().replace(
        "INTENT: build the thing now because users need a working brief lint module today",
        "INTENT: see below\n" + "> " + ("quoted " * 60),
    )
    assert "a pasted quote: say the intent in current terms" in brief_lint.lint(text)


def test_case_insensitive_and_headings():
    text = (
        "# intent: build the thing now because users need a working brief lint module today\n"
        "## open: SL-KIT-1 is in progress\n"
        "done when: `python3 -m pytest -q` passes cleanly\n"
        "files: superleader/brief_lint.py\n"
    )
    assert brief_lint.lint(text) == []


def test_cli_exit_codes(tmp_path, capsys):
    p = tmp_path / "brief.txt"
    p.write_text(_good())
    import subprocess, sys
    r = subprocess.run([sys.executable, "-m", "superleader.brief_lint", str(p)])
    assert r.returncode == 0
    bad = tmp_path / "bad.txt"
    bad.write_text("INTENT: x\n")
    r2 = subprocess.run([sys.executable, "-m", "superleader.brief_lint", str(bad)])
    assert r2.returncode == 1
