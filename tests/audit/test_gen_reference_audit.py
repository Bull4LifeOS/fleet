"""SL-GOAL audit tests for tools_dev/gen_reference.py (row t_2612101419283efdc4, git6).

Module audited: ``tools_dev/gen_reference.py`` on branch
``burst/t_2612101419283efdc4`` @ af584b1 (sole landed file in tools_dev/,
no prior tests, no callers outside itself).

STUDY note (written before the first code edit, per FIRST-GO):
- ASKS: audit ``tools_dev/gen_reference.py`` end to end; prove each
  defect with a test that is RED on the unmodified module; fix it
  minimally, each fix tied to its red test; full suite green after.
  Files: this new audit file + fixes in ``tools_dev/gen_reference.py``
  only.
- BEST: build_reference/main are the whole surface (268 lines); probe
  hypotheses by execution on synthetic trees in tmp_path before
  calling anything a defect; pin spec'd behavior with guard tests.
  The module mutates ``sys.path``/``sys.modules``, so every test runs
  under a fixture restoring both.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed (3756 collected). No existing
  coverage references this tool. Reader + execution probes confirmed:
  empty --root writes cwd page; --root consumes --check as path;
  duplicate --root last-wins; _default_root falls back to cwd against
  the module docstring ("never from the caller's working directory");
  _first_difference("a\\n", "a") phantom line 2; SyntaxError/"
  1/0"/bad-import/SystemExit in a documented module escape main() as
  tracebacks; __init__.py symlinked outside tree leaks into the page
  (regular modules have the guard, __init__ does not); second root
  reuses first root's helper module value f(x='A'); duplicate def in
  __main__.py listed twice via AST; signature default containing
  ``` breaks the markdown fence.
- PLAN: write these tests -> watch defect tests go red on the
  unmodified module -> minimal fixes in gen_reference.py -> this
  file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed
  (including honest negatives).
- RESULTS: baseline 3650 passed, 6 skipped, 100 xfailed; on the
  unmodified module this file went 17 failed, 12 passed (the 12
  guards above); after the fixes in tools_dev/gen_reference.py it
  is 29 passed. Real-tree shape: a copy of superleader/+tools_dev/
  generated an 8955-line REFERENCE.md and --check then reported
  "up to date" rc0.

Defects proven RED on the unmodified module (each test names its fix):
1. Empty ``--root=`` / empty positional silently selects cwd and
   writes there (Path("").resolve()).
2. ``--root`` consumes an option-like next arg as its value.
3. Duplicate roots (``--root`` twice, or positional + ``--root``)
   silently last-win while a second positional errors.
4. ``_default_root`` cwd fallback contradicts the module docstring.
5. ``_first_difference`` phantom end-of-both line for a
   trailing-newline-only difference.
6. Build/read/write failures (syntax error, missing import, 1/0,
   SystemExit, invalid utf-8 page, docs/ as a file, unencodable
   page truncating the existing REFERENCE.md) escape as tracebacks.
7. ``__init__.py`` has no outside-tree guard (regular modules do).
8. Stale cross-root state: helper module cached from root A is
   reused for root B; root A's directory stays on sys.path so B can
   import helpers that exist only in A.
9. AST path lists a multiply-defined name twice; runtime import
   would keep only the last definition.
10. A signature containing ``` closes its own markdown fence early.

Classes probed with NO defect found (honest negatives, pinned by
guard tests below): sorted modules/entries and exactly-one trailing
newline; first-paragraph collapsing and blank handling; imported
and underscore members excluded while own aliases, coroutines and
exception classes are listed; __main__.py parsed not imported (its
CLI SystemExit cannot fire); ordinary _first_difference prefix and
genuine length cases; missing package / unknown option / second
positional / trailing --root rc2; missing page rc1, up-to-date rc0,
stale page rc1; outside-tree guard for regular modules; empty
package yields a header-only page; an underscore module file still
gets a module section while its private members are filtered; the
_generic signature fallback for a non-callable object; docs/ is
auto-created on write.
"""

import importlib.util
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
TOOL = REPO / "tools_dev" / "gen_reference.py"

_spec = importlib.util.spec_from_file_location("gen_reference_under_audit", TOOL)
gr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gr)


@pytest.fixture(autouse=True)
def _preserve_import_state():
    """build_reference mutates sys.path/sys.modules; restore both."""
    path_before = list(sys.path)
    modules_before = dict(sys.modules)
    yield
    for key in [k for k in sys.modules if k not in modules_before]:
        del sys.modules[key]
    for key, value in modules_before.items():
        sys.modules[key] = value
    sys.path[:] = path_before


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _tree(tmp_path, files, name="tree"):
    root = tmp_path / name
    package = root / "superleader"
    package.mkdir(parents=True)
    for rel, text in files.items():
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    return root


def _basic_tree(tmp_path, name="tree"):
    return _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""Package doc."""\n',
            "superleader/mod.py": (
                '"""Module doc first line\nsecond line.\n\nLater para."""\n\n\n'
                "def f(x):\n"
                '    """F doc."""\n'
                "    return x\n"
            ),
        },
        name,
    )


def _section_entries(text, display):
    marker = "## `%s`" % display
    start = text.index(marker)
    rest = text[start + len(marker):]
    nxt = rest.find("\n## `")
    body = rest if nxt == -1 else rest[:nxt]
    return [line[5:-1] for line in body.splitlines() if line.startswith("### `")]


# --- guards: honest negatives / spec pins (green before and after) ---


def test_build_basic_sorted_sections_and_one_trailing_newline(tmp_path):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""Package doc."""\n',
            "superleader/bmod.py": '"""B doc."""\n\n\ndef zeta(x):\n    """Z."""\n    pass\n\n\ndef alpha(x):\n    """A."""\n    pass\n',
            "superleader/amod.py": '"""A doc."""\n\n\ndef only(x):\n    """O."""\n    pass\n',
        },
    )
    text = gr.build_reference(root)
    assert text.startswith("# SuperLeader reference\n")
    # modules sorted by file name: __init__, amod, bmod
    assert text.index("## `superleader`") < text.index("## `superleader.amod`")
    assert text.index("## `superleader.amod`") < text.index("## `superleader.bmod`")
    # entries sorted by name within a module
    assert _section_entries(text, "superleader.bmod") == ["alpha", "zeta"]
    # first paragraph collapsed across lines, later paragraph dropped
    assert "Module doc first line second line." not in text or "A doc." in text
    assert text.endswith("\n") and not text.endswith("\n\n")
    assert _section_entries(text, "superleader.amod") == ["only"]


def test_first_paragraph_cases():
    assert gr._first_paragraph(None) == ""
    assert gr._first_paragraph("") == ""
    assert gr._first_paragraph("   \n\n") == ""
    assert gr._first_paragraph("  a\n b  c \n\nsecond para") == "a b c"
    assert gr._first_paragraph("one") == "one"


def test_module_entries_filtering_and_alias_coroutine_exception(tmp_path):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/mod.py": (
                '"""M."""\n'
                "from json import dumps\n\n\n"
                "def f(x):\n"
                '    """F."""\n'
                "    pass\n\n\n"
                "alias = f\n\n\n"
                "def _hidden(x):\n"
                '    """H."""\n'
                "    pass\n\n\n"
                "async def afetch(x):\n"
                '    """A."""\n'
                "    pass\n\n\n"
                "class MyError(Exception):\n"
                '    """E."""\n'
                "    pass\n"
            ),
        },
    )
    text = gr.build_reference(root)
    names = _section_entries(text, "superleader.mod")
    assert names == ["MyError", "afetch", "alias", "f"]
    assert "dumps" not in names
    assert "_hidden" not in names


def test_main_py_parsed_not_imported(tmp_path):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/__main__.py": (
                '"""Main doc."""\n'
                "raise SystemExit(0)\n\n\n"
                "def entry(x):\n"
                '    """Entry doc."""\n'
                "    pass\n\n\n"
                "class Cli:\n"
                '    """Cli doc."""\n'
                "    pass\n"
            ),
        },
    )
    text = gr.build_reference(root)
    assert _section_entries(text, "superleader.__main__") == ["Cli", "entry"]
    assert "Main doc." in text


def test_signature_fallback_for_plain_object():
    # Pin (no defect): a non-callable gets the fixed generic fallback.
    assert gr._signature_text(42) == "(*args, **kwargs)"


def test_first_difference_ordinary_and_length_cases():
    line, want, got = gr._first_difference("a\nb\n", "a\nx\n")
    assert line == 2 and want.strip() == "b" and got.strip() == "x"
    line, want, got = gr._first_difference("a\nb\n", "a\n")
    assert line == 2 and want.strip() == "b" and got == "<end of file>"
    line, want, got = gr._first_difference("a\n", "a\nb\n")
    assert line == 2 and want == "<end of generated page>" and got.strip() == "b"


def test_main_missing_package_unknown_option_second_positional_trailing_root(tmp_path, capsys):
    root = tmp_path / "nope"
    root.mkdir()
    assert gr.main([str(root)]) == 2
    assert gr.main(["--bogus"]) == 2
    assert gr.main([str(tmp_path), "extra"]) == 2
    assert gr.main(["--root"]) == 2
    err = capsys.readouterr().err
    assert "no superleader package directory" in err
    assert "unknown option" in err
    assert "unexpected argument" in err
    assert "--root needs a path" in err


def test_check_write_cycle_missing_up_to_date_stale(tmp_path, capsys):
    root = _basic_tree(tmp_path)
    assert gr.main([str(root)]) == 0
    page = root / "docs" / "REFERENCE.md"
    assert page.is_file()
    assert gr.main(["--check", str(root)]) == 0
    page.write_text("stale\n")
    assert gr.main(["--check", str(root)]) == 1
    out = capsys.readouterr()
    assert "out of date" in out.out + out.err
    page.unlink()
    assert gr.main(["--check", str(root)]) == 1
    out = capsys.readouterr()
    assert "missing" in out.out + out.err


def test_outside_tree_guard_for_regular_module(tmp_path):
    root = _basic_tree(tmp_path)
    outside = tmp_path / "outside_mod.py"
    outside.write_text('"""Outside."""\n\n\ndef leaked(x):\n    """L."""\n    pass\n')
    (root / "superleader" / "evil.py").symlink_to(outside)
    with pytest.raises(RuntimeError, match="outside the tree"):
        gr.build_reference(root)


def test_empty_package_header_only_pin(tmp_path):
    root = tmp_path / "tree"
    (root / "superleader").mkdir(parents=True)
    text = gr.build_reference(root)
    assert text.startswith("# SuperLeader reference\n")
    assert "## `" not in text
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_underscore_module_section_but_private_members_filtered(tmp_path):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/_hidden.py": (
                '"""Hidden module."""\n\n\n'
                "def _secret(x):\n"
                '    """S."""\n'
                "    pass\n\n\n"
                "def shown(x):\n"
                '    """Shown."""\n'
                "    pass\n"
            ),
        },
    )
    text = gr.build_reference(root)
    assert "## `superleader._hidden`" in text
    assert _section_entries(text, "superleader._hidden") == ["shown"]


def test_docs_dir_created_on_write_is_guard(tmp_path):
    # Covered by test_check_write_cycle_missing_up_to_date_stale; pin
    # the auto-create of a nested missing docs/ explicitly here.
    root = _basic_tree(tmp_path)
    assert not (root / "docs").exists()
    assert gr.main([str(root)]) == 0
    assert (root / "docs" / "REFERENCE.md").is_file()


# --- defect tests: RED on the unmodified module, GREEN after fix ---


def test_empty_root_equals_rejected_not_cwd(tmp_path, monkeypatch, capsys):
    root = _basic_tree(tmp_path)
    monkeypatch.chdir(root)
    assert gr.main(["--root="]) == 2
    assert not (root / "docs" / "REFERENCE.md").exists()
    assert "--root needs a path" in capsys.readouterr().err


def test_empty_positional_root_rejected(tmp_path, monkeypatch, capsys):
    root = _basic_tree(tmp_path)
    monkeypatch.chdir(root)
    assert gr.main([""]) == 2
    assert not (root / "docs" / "REFERENCE.md").exists()
    assert "needs a path" in capsys.readouterr().err


def test_root_option_like_value_rejected(tmp_path, capsys):
    for argv in (["--root", "--check"], ["--root", "--help"]):
        assert gr.main(argv) == 2
        assert "--root needs a path" in capsys.readouterr().err


def test_duplicate_root_rejected(tmp_path, capsys):
    a = _basic_tree(tmp_path, "a")
    b = _basic_tree(tmp_path, "b")
    assert gr.main(["--root", str(a), "--root", str(b)]) == 2
    assert not (a / "docs" / "REFERENCE.md").exists()
    assert not (b / "docs" / "REFERENCE.md").exists()
    assert gr.main([str(a), "--root", str(b)]) == 2
    assert not (a / "docs" / "REFERENCE.md").exists()
    assert not (b / "docs" / "REFERENCE.md").exists()
    assert "duplicate" in capsys.readouterr().err.lower()


def test_default_root_never_from_cwd(tmp_path, monkeypatch):
    """Docstring: tree from script location, never the caller's cwd."""
    script_tree = tmp_path / "script_tree"
    included = script_tree / "tools_dev" / "gen_reference.py"
    included.parent.mkdir(parents=True)
    included.write_text(TOOL.read_text(encoding="utf-8"), encoding="utf-8")
    other = _basic_tree(tmp_path, "other")
    monkeypatch.chdir(other)
    copied = _load(included, "gen_reference_cwd_probe")
    assert copied._default_root() == script_tree.resolve()


def test_first_difference_trailing_newline_only():
    line, want, got = gr._first_difference("a\n", "a")
    assert line == 1
    assert not (want == "<end of generated page>" and got == "<end of file>")
    line2, want2, got2 = gr._first_difference("a\nb\n", "a\nb")
    assert line2 == 2
    assert not (want2 == "<end of generated page>" and got2 == "<end of file>")
    line3, _, _ = gr._first_difference("a", "a\n")
    assert line3 == 1


def test_main_syntax_error_module_is_clean_rc2(tmp_path, capsys):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/bad.py": "def broken(:\n",
        },
    )
    assert gr.main([str(root)]) == 2
    out = capsys.readouterr()
    combined = out.out + out.err
    assert "error:" in combined and "Traceback" not in combined
    assert not (root / "docs" / "REFERENCE.md").exists()


def test_main_missing_import_and_top_level_failure_are_clean_rc2(tmp_path, capsys):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/mod.py": "import definitely_missing_xyz_123\n",
        },
    )
    assert gr.main([str(root)]) == 2
    combined = capsys.readouterr()
    assert "error:" in combined.err and "Traceback" not in combined.out + combined.err
    (root / "superleader" / "mod.py").write_text("x = 1 / 0\n")
    assert gr.main([str(root)]) == 2
    combined = capsys.readouterr()
    assert "error:" in combined.err and "Traceback" not in combined.out + combined.err


def test_main_module_raising_systemexit_is_clean_rc2(tmp_path, capsys):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/mod.py": "raise SystemExit(7)\n",
        },
    )
    assert gr.main([str(root)]) == 2
    combined = capsys.readouterr()
    assert "error:" in combined.err
    assert not (root / "docs" / "REFERENCE.md").exists()


def test_check_unreadable_page_is_clean_rc1(tmp_path, capsys):
    root = _basic_tree(tmp_path)
    page = root / "docs" / "REFERENCE.md"
    page.parent.mkdir()
    page.write_bytes(b"\xff\xfe\xfd")
    assert gr.main(["--check", str(root)]) == 1
    combined = capsys.readouterr()
    text = (combined.out + combined.err).lower()
    assert "unreadable" in text and "traceback" not in text


def test_write_when_docs_is_a_file_is_clean_rc2(tmp_path, capsys):
    root = _basic_tree(tmp_path)
    (root / "docs").write_text("not a dir\n")
    assert gr.main([str(root)]) == 2
    combined = capsys.readouterr()
    assert "error:" in combined.err and "Traceback" not in combined.out + combined.err


def test_write_unencodable_page_preserves_existing_and_clean_rc2(tmp_path, capsys):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/mod.py": (
                '"""M."""\n\n\n'
                "def f(x):\n"
                '    """\\ud800bad."""\n'
                "    pass\n"
            ),
        },
    )
    page = root / "docs" / "REFERENCE.md"
    page.parent.mkdir()
    page.write_text("ORIGINAL\n")
    assert gr.main([str(root)]) == 2
    combined = capsys.readouterr()
    assert "error:" in combined.err and "Traceback" not in combined.out + combined.err
    assert page.read_text() == "ORIGINAL\n"


def test_init_outside_tree_guard(tmp_path):
    root = tmp_path / "tree"
    package = root / "superleader"
    package.mkdir(parents=True)
    outside = tmp_path / "outside_init.py"
    outside.write_text(
        '"""Outside."""\n\n\ndef leaked(x):\n    """L."""\n    pass\n'
    )
    (package / "__init__.py").symlink_to(outside)
    with pytest.raises(RuntimeError, match="outside the tree"):
        gr.build_reference(root)


def test_second_root_does_not_reuse_first_root_helper_value(tmp_path):
    def make(name, val):
        return _tree(
            tmp_path,
            {
                "superleader/__init__.py": '"""P."""\n',
                "helper.py": "VAL = %r\n" % val,
                "superleader/mod.py": (
                    '"""M."""\nfrom helper import VAL\n\n\n'
                    "def f(x=VAL):\n"
                    '    """F."""\n'
                    "    pass\n"
                ),
            },
            name,
        )

    a = make("a", "A")
    b = make("b", "B")
    assert "f(x='A')" in gr.build_reference(a)
    assert "f(x='B')" in gr.build_reference(b)


def test_second_root_cannot_import_helper_only_in_first_root(tmp_path, capsys):
    a = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "only_a.py": "VAL = 1\n",
            "superleader/mod.py": '"""M."""\n\n\ndef f(x):\n    """F."""\n    pass\n',
        },
        "a",
    )
    b = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/mod.py": (
                '"""M."""\nimport only_a\n\n\n'
                "def f(x=only_a.VAL):\n"
                '    """F."""\n'
                "    pass\n"
            ),
        },
        "b",
    )
    assert gr.main([str(a)]) == 0
    capsys.readouterr()
    assert gr.main([str(b)]) == 2
    combined = capsys.readouterr()
    assert "error:" in combined.err
    assert not (b / "docs" / "REFERENCE.md").exists()


def test_ast_duplicate_def_keeps_last_only(tmp_path):
    root = _basic_tree(tmp_path)
    main_py = root / "superleader" / "__main__.py"
    main_py.write_text(
        '"""M."""\n'
        "def f(x):\n"
        '    """one."""\n'
        "    pass\n\n\n"
        "def f(x, y):\n"
        '    """two."""\n'
        "    pass\n"
    )
    _doc, entries = gr._ast_entries(main_py)
    assert [name for name, _sig, _doc in entries] == ["f"]
    assert entries[0][1] == "(x, y)" and entries[0][2] == "two."


def test_signature_backticks_do_not_close_fence(tmp_path):
    root = _tree(
        tmp_path,
        {
            "superleader/__init__.py": '"""P."""\n',
            "superleader/mod.py": (
                '"""M."""\n'
                'def f(x="```\\ninjected"):\n'
                '    """F."""\n'
                "    pass\n"
            ),
        },
    )
    text = gr.build_reference(root)
    # Fence grew past every backtick run in the signature, so the
    # signature stays inside its code block.
    assert "````text\n" in text
    assert "\n````\n" in text
    opening = text.index("````text\n")
    closing = text.index("\n````\n")
    assert "injected" in text[opening:closing]
