"""Edge cases for superleader.brief_lint with messy, real-world input.

Every test here is small and fast by design: inputs are at most about
20k characters, main() is always called with an explicit argv, and no
test uses a subprocess, the network, or a sleep, so the whole suite
finishes in seconds instead of being one slow input away from a hang.
Tests that found a bug in brief_lint say so in their docstring.
"""

from superleader import brief_lint


def _good():
    return (
        "INTENT: build the thing now because users need a working brief lint module today\n"
        "OPEN: an open row is in progress\n"
        "DONE WHEN:\n"
        "- tests pass in tests/test_brief_lint.py\n"
        "- review finds nothing wrong\n"
        "FILES: superleader/brief_lint.py\n"
    )


_MISSING_ALL = ["missing: INTENT", "missing: OPEN", "missing: DONE WHEN", "missing: FILES"]


def test_empty_and_whitespace_only_text():
    """Empty and blank input reports every part missing, in order."""
    assert brief_lint.lint("") == _MISSING_ALL
    assert brief_lint.lint("  \n\n\t\n") == _MISSING_ALL


def test_wrong_type_text_does_not_crash():
    """Non-string scalars and containers lint as missing parts, not a crash."""
    assert brief_lint.lint(123) == _MISSING_ALL
    assert "missing: INTENT" in brief_lint.lint(["INTENT: hello world hello world"])
    assert "missing: INTENT" in brief_lint.lint({"INTENT": "hello world hello world"})


def test_unstringifiable_object_does_not_crash():
    """Bug found: an object whose __str__ raises crashed lint outright."""

    class BadStr:
        def __str__(self):
            raise RuntimeError("boom")

    assert brief_lint.lint(BadStr()) == _MISSING_ALL


def test_bytes_and_bytearray_brief_lints_clean():
    """Bug found: bytes were str()-ified to "b'INTENT...'" so a good brief
    read as binary reported every part missing."""
    raw = _good().encode("utf-8")
    assert brief_lint.lint(raw) == []
    assert brief_lint.lint(bytearray(raw)) == []


def test_unicode_content_lints_clean():
    """Unicode words and symbols in a brief count and lint normally."""
    text = _good().replace(
        "working brief lint module today",
        "café ☕ 東京 brief lint module today",
    )
    assert brief_lint.lint(text) == []


def test_very_long_input_is_flagged_not_a_crash():
    """A very long brief is flagged too-long; a long word alone is missing parts."""
    assert "too long: split the row" in brief_lint.lint(_good() + "x" * 20000)
    assert brief_lint.lint("a" * 20000)[0] == "missing: INTENT"


def test_length_boundary_6000():
    """Exactly 6000 characters is allowed; 6001 is too long."""
    base = _good()
    text = base + "x" * (6000 - len(base))
    assert len(text) == 6000
    assert brief_lint.lint(text) == []
    assert "too long: split the row" in brief_lint.lint(text + "x")


def test_part_body_boundary_20_chars():
    """A part body of exactly 20 characters passes; 19 is empty."""
    thin = _good().replace("OPEN: an open row is in progress", "OPEN: " + "o" * 19)
    assert "empty: OPEN" in brief_lint.lint(thin)
    exact = _good().replace("OPEN: an open row is in progress", "OPEN: " + "o" * 20)
    assert brief_lint.lint(exact) == []


def test_intent_word_boundary_12():
    """An INTENT of exactly 12 words passes; 11 words is thin."""
    eleven = "one two three four five six seven eight nine ten eleven"
    thin = _good().replace(
        "build the thing now because users need a working brief lint module today",
        eleven,
    )
    assert "intent is thin" in brief_lint.lint(thin)
    exact = _good().replace(
        "build the thing now because users need a working brief lint module today",
        eleven + " twelve",
    )
    assert brief_lint.lint(exact) == []


def test_quoted_block_boundary_300():
    """A quoted block of exactly 300 characters passes; 301 is a pasted quote."""
    ok = _good().replace("\nOPEN:", "\n> " + "q" * 298 + "\nOPEN:")
    assert brief_lint.lint(ok) == []
    over = _good().replace("\nOPEN:", "\n> " + "q" * 299 + "\nOPEN:")
    assert "a pasted quote: say the intent in current terms" in brief_lint.lint(over)


def test_label_word_boundary_intention_is_not_intent():
    """'INTENTION' must not be read as the INTENT part."""
    text = _good().replace("INTENT:", "INTENTION:")
    assert "missing: INTENT" in brief_lint.lint(text)


def test_backslash_files_entry_flagged_once(tmp_path):
    """Bug found: a backslash-separated FILES entry named a different,
    missing file on this platform, so a "(new)" claim for an existing
    file was missed. Backslash and slash spellings now dedupe to one."""
    (tmp_path / "superleader").mkdir()
    (tmp_path / "superleader" / "foo.py").write_text("x")
    text = _good().replace(
        "FILES: superleader/brief_lint.py\n",
        "FILES: superleader\\foo.py (new)\nsuperleader/foo.py (new)\n",
    )
    problems = brief_lint.lint(text, repo_root=tmp_path)
    assert problems.count("claims new but exists: superleader/foo.py") == 1


def test_absolute_and_traversal_files_entries_not_probed(tmp_path):
    """Bug found: absolute and '..' FILES entries escaped repo_root and
    probed arbitrary paths outside it. They are now skipped."""
    (tmp_path / "superleader").mkdir()
    (tmp_path / "superleader" / "foo.py").write_text("x")
    (tmp_path / "sub").mkdir()
    text = _good().replace(
        "FILES: superleader/brief_lint.py\n",
        "FILES: {}/superleader/foo.py (new)\n"
        "../superleader/foo.py (new)\n"
        "C:/missing/superleader/foo.py (new)\n".format(tmp_path),
    )
    problems = brief_lint.lint(text, repo_root=tmp_path / "sub")
    assert not any(p.startswith("claims new but exists") for p in problems)


def test_repo_root_wrong_types_do_not_crash():
    """Bug found: repo_root=123 (or True, or a plain object) raised
    TypeError from Path(). Such a root now skips the filesystem checks."""
    assert brief_lint.lint(_good(), repo_root=123) == []
    assert brief_lint.lint(_good(), repo_root=True) == []
    assert brief_lint.lint(_good(), repo_root=object()) == []


def test_repo_root_bytes_path(tmp_path):
    """A bytes repo_root is decoded and used for the (new) checks."""
    (tmp_path / "superleader").mkdir()
    (tmp_path / "superleader" / "foo.py").write_text("x")
    text = _good().replace(
        "FILES: superleader/brief_lint.py\n",
        "FILES: superleader/foo.py (new)\n",
    )
    problems = brief_lint.lint(text, repo_root=str(tmp_path).encode("utf-8"))
    assert "claims new but exists: superleader/foo.py" in problems


def test_repo_root_missing_or_a_file_does_not_crash(tmp_path):
    """A repo_root that does not exist, or is a file, finds nothing."""
    assert brief_lint.lint(_good(), repo_root=tmp_path / "missing") == []
    a_file = tmp_path / "file.txt"
    a_file.write_text("x")
    assert brief_lint.lint(_good(), repo_root=a_file) == []


def test_backslash_repo_root_string_does_not_crash():
    """A backslash-style repo_root string is simply a missing path here."""
    assert brief_lint.lint(_good(), repo_root="C:\\missing\\repo") == []


def test_nul_in_files_entry_does_not_crash(tmp_path):
    """A NUL byte in a FILES entry probes as missing instead of raising."""
    text = _good().replace(
        "FILES: superleader/brief_lint.py\n",
        "FILES: superleader/foo\x00.py (new) with padding text\n",
    )
    assert brief_lint.lint(text, repo_root=tmp_path) == []


def test_exists_failure_injected_is_tolerated(tmp_path, monkeypatch):
    """Bug found: an OSError from Path.exists (injected here) crashed
    lint. It now degrades to "does not exist" for both filesystem checks."""

    def boom(self):
        raise OSError("injected failure")

    monkeypatch.setattr(brief_lint.Path, "exists", boom)
    text = _good().replace(
        "OPEN: an open row is in progress",
        "OPEN: no foo module exists yet and other rows are open now",
    ).replace(
        "FILES: superleader/brief_lint.py\n",
        "FILES: superleader/foo.py (new)\n",
    )
    assert brief_lint.lint(text, repo_root=tmp_path) == []


def test_main_missing_file_returns_2(tmp_path, capsys):
    """Bug found: a missing file raised FileNotFoundError with a traceback."""
    assert brief_lint.main([str(tmp_path / "missing.txt")]) == 2
    assert "cannot read" in capsys.readouterr().err


def test_main_directory_and_nul_path_return_2(tmp_path, capsys):
    """Bug found: a directory raised IsADirectoryError and a NUL path
    raised ValueError; both are now a clean "cannot read" exit 2."""
    assert brief_lint.main([str(tmp_path)]) == 2
    assert brief_lint.main([str(tmp_path / "a\x00b")]) == 2
    assert capsys.readouterr().err.count("cannot read") == 2


def test_main_non_utf8_file_lints(tmp_path, capsys):
    """Bug found: a non-UTF-8 brief file raised UnicodeDecodeError.
    Bad bytes are now replaced so the brief itself still lints."""
    raw = _good().replace("thing", "caf\xe9").encode("latin-1")
    path = tmp_path / "brief.txt"
    path.write_bytes(raw)
    assert brief_lint.main([str(path)]) == 0
    assert capsys.readouterr().out == ""


def test_main_empty_file_returns_1(tmp_path, capsys):
    """An empty brief file lists its problems and exits 1."""
    path = tmp_path / "empty.txt"
    path.write_text("")
    assert brief_lint.main([str(path)]) == 1
    assert "missing: INTENT" in capsys.readouterr().out


def test_main_wrong_argv_types_return_2(capsys):
    """Bug found: main(123) raised TypeError, main([123]) opened a raw
    file descriptor, and main([None]) raised TypeError."""
    assert brief_lint.main(123) == 2
    assert brief_lint.main([123]) == 2
    assert brief_lint.main([None]) == 2
    assert brief_lint.main([]) == 2
    capsys.readouterr()


def test_main_single_string_path_and_extra_args(tmp_path, capsys):
    """Bug found: main("path") opened only its first character. A plain
    string is one path, and extra arguments are ignored as before."""
    path = tmp_path / "brief.txt"
    path.write_text(_good())
    assert brief_lint.main(str(path)) == 0
    assert brief_lint.main([str(path), "extra"]) == 0
    assert capsys.readouterr().out == ""


def test_main_open_failure_injected_returns_2(monkeypatch, capsys):
    """Bug found: an OSError from open (injected here) crashed main."""

    def boom(*args, **kwargs):
        raise OSError("injected failure")

    monkeypatch.setattr(brief_lint, "open", boom, raising=False)
    assert brief_lint.main(["whatever.txt"]) == 2
    assert "cannot read" in capsys.readouterr().err
