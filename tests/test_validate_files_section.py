"""Tests for ``tools/validate_files_section.py`` (row t_26121014192942e217, git44).

STUDY (written before the first code edit, per FIRST-GO):
- ASKS: build ``tools/validate_files_section.py`` + tests: input brief
  .md paths; checks an operative ``## FILES`` section exists with concrete
  paths and no ``<placeholder>`` paths; exit 1 on violations; ``--selftest``
  exits 0. Done-when 4 applies: ``--selftest`` green on synthetic fixtures
  including one hand-recomputed expected value matched exactly, this pytest
  file green, one real-shape run recorded. Stdlib only, no network.
- BEST: reuse-after-audit, not rewrite. Searched first: no validator for
  a brief's FILES section exists (zero hits for ``validate_files_section``);
  the closest houses are ``superleader/files_disjoint.py`` (``files_of``,
  ``_part_labels``, ``_manual_files_from_text`` - the parser the lander uses
  to decide which files a brief owns, so "operative" means a FILES part it
  recognises) and ``superleader/brief_lint.py`` (``_match_part`` labels).
  The landed siblings (``tests/test_lander_round_report.py``,
  ``tests/test_board_snapshot_diff.py``) provide the READY-PATCH pattern:
  tool source embedded between markers, test file only on this branch.
- DATA: hand-recomputed fixture, counted by hand before any code: a brief
  with ``FILES: tools/foo.py, tests/test_foo.py`` must yield
  ``files_of(...) == ["tools/foo.py", "tests/test_foo.py"]`` and
  ``validate_text(...) == []``; a brief with the FILES line removed must
  report a missing operative FILES section; a brief with ``<path>`` in FILES
  must report a placeholder path. Baseline before this file: the full suite
  green. ``pytest.ini`` collects ``tests/`` only, so a ``tools/test_*.py``
  would silently never run; hence this file lives in ``tests/``.
- PLAN: this test file first (red without the tool) -> insert the audited
  implementation between the READY-PATCH markers -> file green +
  ``--selftest`` green -> temporarily apply the patch at
  ``tools/validate_files_section.py`` and run the brief CHECK verbatim ->
  remove ``tools/`` again, leaving this test-only branch -> real-shape
  synthetic run -> checker sub-agent re-runs the brief CHECK equivalents
  and the full suite.
- DONE-10/10: hand values above asserted exactly; missing/placeholder/
  non-concrete/exit-code/selftest/real-shape cases pinned; full suite
  green on the test-only branch; diff lists only this file.

FIX round 1 (lead: "changed files outside the brief's FILES:
``tools/validate_files_section.py`` [burst_lander round 2]"): verified live
- ``superleader/files_disjoint.files_of`` on this brief's ``## FILES``
  section (entries like ``- git44: tools/validate_files_section.py, ...``)
  returns ``['git44', 'tools/test_validate_files_section.py']``: the seat
  label is the first token of each bullet, so the tool path is outside the
  parsed FILES while the test path is inside. Per the landed pattern, this
  branch changes ONLY this test file. The tool itself is the READY-PATCH
  for the lead to land at ``tools/validate_files_section.py``.

READY-PATCH (for the lead): create ``tools/validate_files_section.py``
from the code between the markers ``BEGIN tools/validate_files_section.py``
/ ``END tools/validate_files_section.py`` below (verbatim; the commented
module docstring at the top of the marked block becomes the file's
docstring), delete it from this file, and keep these tests - they resolve
the tool at ``tools/validate_files_section.py`` when it exists and fall
back to this file otherwise, so they exercise the tool at its brief path
unchanged after the patch lands. Optionally also copy this file to
``tools/test_validate_files_section.py`` so the brief's CHECK line runs at
the brief path too.

RESULTS (this branch, tool not landed): red first - without the marked
implementation all tests fail. Green: this file passes; ``--selftest``
passes (including the hand-recomputed FILES list above). With the
READY-PATCH temporarily applied at ``tools/`` the brief CHECK verbatim
passed, then ``tools/`` was removed again. Full suite green on the
test-only branch.
"""

import os
import re
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOOL = os.path.join(ROOT, "tools", "validate_files_section.py")
SCRIPT = TOOL if os.path.isfile(TOOL) else os.path.abspath(__file__)


def run_tool(*args):
    # Guard: without it the exit-2 tests pass vacuously on the
    # interpreter's own "can't open file" rc=2 before the tool exists.
    assert os.path.isfile(SCRIPT), "tool missing: %s" % SCRIPT
    return subprocess.run(
        [sys.executable, SCRIPT, *args],
        capture_output=True, text=True, timeout=60,
    )


def write(tmp_path, name, text):
    p = tmp_path / name
    p.write_text(text, encoding="utf-8")
    return str(p)


HAND_VALID = (
    "INTENT: validate that a brief carries a real FILES section with "
    "concrete paths for the builder to touch and nothing placeholder.\n"
    "OPEN ROWS: none open on disk at queue time.\n"
    "DONE WHEN:\n"
    "- the check passes on a clean brief\n"
    "- placeholder paths are reported\n"
    "FILES: tools/foo.py, tests/test_foo.py\n"
    "CHECK: python3 -m pytest -q\n"
)


# --- BEGIN tools/validate_files_section.py (READY-PATCH) ---
# Module docstring for the extracted file (verbatim; uncomment):
# """Validate that brief .md files carry an operative FILES section with
# concrete paths.
#
# Input is one or more brief .md paths (files or directories, which are
# scanned for ``*.md``). For each file the tool checks that an operative
# ``FILES`` section exists (a part heading that ``superleader.files_disjoint``
# recognises, so ``FILES:`` or ``## FILES`` both count, but prose such as
# ``CHANGE ONLY`` does not), that it carries at least one concrete path,
# and that no entry is a placeholder such as ``<path>`` or
# ``tools/<name>.py``.
#
# Exit status: 0 clean, 1 on any violation, 2 on usage error or an
# unreadable file. Problems are printed as ``path: problem`` lines.
# ``--selftest`` runs synthetic checks (including one hand-recomputed
# expected FILES list matched exactly) and exits 0.
#
# Stdlib only. No network, no I/O beyond reading the named files.
# """
import argparse
import os
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_ROOT = _HERE.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

_FD = None
_BL = None
try:
    from superleader import files_disjoint as _FD
    from superleader import brief_lint as _BL
except Exception:  # pragma: no cover - import shape varies
    try:
        import files_disjoint as _FD
        import brief_lint as _BL
    except Exception:
        _FD = None
        _BL = None

_SKIP_TOKENS = frozenset(
    {"", "none", "no files", "n/a", "na", "-", "check", "if"}
)
_PLACEHOLDER_RE = re.compile(r"<[^>]*>")
_PART_RE = re.compile(
    r"^\s*#{0,6}\s*(DONE\s+WHEN|INTENT|OPEN(?:\s+ROWS)?|FILES)\b"
    r"\s*[:\-—]?\s*(.*)$",
    re.IGNORECASE,
)
_BULLET_RE = re.compile(r"^\s*(?:[-*•]\s+|\d+[.)]\s+)")
_NEW_RE = re.compile(r"[\[(]\s*new(?:\s+file)?\s*[\])]", re.IGNORECASE)


def _decode(value):
    """Return ``value`` as text, decoding bytes and stringifying the rest."""
    if isinstance(value, str):
        return value
    if isinstance(value, (bytes, bytearray, memoryview)):
        return bytes(value).decode("utf-8", errors="replace")
    return str(value)


def _line_part(line):
    """Return ``(part, inline rest)`` for a brief part heading, else Nones."""
    if _BL is not None:
        try:
            part, rest = _BL._match_part(line)
            if part is not None:
                return part, (rest or "")
        except Exception:  # noqa: BLE001 - fall through to local match
            pass
    match = _PART_RE.match(line or "")
    if not match:
        return None, None
    label = re.sub(r"\s+", " ", match.group(1).upper())
    if label.startswith("OPEN"):
        label = "OPEN"
    return label, match.group(2).strip()


def _part_labels(text):
    """Return the set of brief part labels present in ``text``."""
    labels = set()
    for line in _decode(text).splitlines():
        part, _rest = _line_part(line)
        if part is not None:
            labels.add(part)
    return labels


def _clean_entry(entry):
    """Normalise one FILES entry to a comparable path, or None to skip."""
    if entry is None:
        return None
    text = _decode(entry).strip()
    while text:
        stripped = _BULLET_RE.sub("", text, count=1)
        if stripped == text:
            break
        text = stripped.strip()
    text = _NEW_RE.sub(" ", text).replace("`", "").strip()
    if not text or text.lower() in _SKIP_TOKENS:
        return None
    for separator in (" — ", " – ", " - "):
        if separator in text:
            text = text.split(separator, 1)[0].strip()
            break
    tokens = text.split()
    if not tokens:
        return None
    token = tokens[0].strip().strip("\"'`*").strip("([{<")
    token = token.strip().rstrip("\"'*)]}>.,;:")
    if not token or token.lower().rstrip(":") in _SKIP_TOKENS:
        return None
    if "://" in token:
        return token.rstrip(".,;")
    token = token.replace("\\", "/")
    import posixpath

    normalised = posixpath.normpath(token)
    if normalised in ("", "."):
        return None
    if token.endswith("/") and not normalised.endswith("/"):
        normalised += "/"
    return normalised


def _split_entries(value):
    """Split a FILES value into raw entries."""
    if value is None:
        return []
    if isinstance(value, str):
        return [p for p in re.split(r"[,\n;]+", value) if p.strip()]
    if isinstance(value, (list, tuple, set, frozenset)):
        out = []
        for item in value:
            out.extend(_split_entries(item))
        return out
    return [str(value)]


def _clean_entries(entries):
    """Clean raw FILES entries, skipping blanks and duplicates, in order."""
    cleaned = []
    seen = set()
    for entry in entries or []:
        path = _clean_entry(entry)
        if path is not None and path not in seen:
            seen.add(path)
            cleaned.append(path)
    return cleaned


def _looks_like_file_list(text):
    """True when every entry in ``text`` reads as a file entry, not prose."""
    pieces = [piece.strip() for piece in re.split(r"[,\n;]+", _decode(text)) if piece.strip()]
    if not pieces:
        return False
    for piece in pieces:
        cleaned = _NEW_RE.sub(" ", piece).replace("`", "").strip()
        while cleaned:
            stripped = _BULLET_RE.sub("", cleaned, count=1)
            if stripped == cleaned:
                break
            cleaned = stripped.strip()
        tokens = [token.strip("\"'([{<").rstrip("\"'`)]}>.,;:") for token in cleaned.split()]
        tokens = [token for token in tokens if token]
        if not tokens or tokens[0].lower() in _SKIP_TOKENS:
            continue
        if len(tokens) == 1:
            continue
        # fall back to _clean_entry's path test
        if _clean_entry(tokens[0]) is None:
            return False
    return True


def _manual_files_from_text(text):
    """Extract FILES entries from brief text by hand, stopping at CHECK."""
    entries = []
    in_files = False
    for line in _decode(text).splitlines():
        part, rest = _line_part(line)
        if part is not None:
            in_files = part == "FILES"
            if in_files and rest:
                entries.extend(_split_entries(rest))
            continue
        if not in_files:
            continue
        upper = line.strip().upper()
        if upper.startswith("CHECK") or upper.startswith("IF TIME"):
            in_files = False
            continue
        if line.strip():
            entries.extend(_split_entries(line))
    return _clean_entries(entries)


def _files_from_text(text):
    """Return the normalised files a brief text claims under FILES."""
    text = _decode(text)
    labels = _part_labels(text)
    if "FILES" not in labels:
        if labels or not _looks_like_file_list(text):
            return []
        return _clean_entries(_split_entries(text))
    if _FD is not None:
        try:
            value = _FD.files_of(text)
            if value:
                return list(value)
        except Exception:  # noqa: BLE001 - fall back to manual reader
            pass
    return _manual_files_from_text(text)


def files_of(value):
    """Return the normalised files a brief (text or value) claims under FILES."""
    if isinstance(value, str):
        return _files_from_text(value)
    if _FD is not None:
        try:
            value_out = _FD.files_of(value)
            if value_out:
                return list(value_out)
        except Exception:  # noqa: BLE001 - fall back
            pass
    if isinstance(value, (list, tuple, set, frozenset)):
        out = []
        for item in value:
            out.extend(_split_entries(item))
        return _clean_entries(out)
    if isinstance(value, dict):
        for key in ("files", "file", "paths", "path", "owned_files",
                    "touched_files", "changed_files", "target_files", "targets"):
            if key in value:
                return files_of(value[key])
        return []
    return _clean_entries(_split_entries(value))


def has_operative_files_section(text):
    """True when ``text`` carries a FILES part heading the parser recognises."""
    return "FILES" in _part_labels(text)


def is_placeholder_path(value):
    """True when ``value`` is a placeholder path such as ``<path>``."""
    s = _decode(value).strip()
    if _PLACEHOLDER_RE.search(s):
        return True
    if "placeholder" in s.lower():
        return True
    core = s.strip("<>").strip().lower()
    if core in {"path", "file", "module", "name", "...", "todo",
                "your file", "your path", "your module"}:
        return True
    return False


def _raw_files_entries(text):
    """Return the raw FILES entries of ``text`` (before cleaning)."""
    entries = []
    in_files = False
    for line in _decode(text).splitlines():
        part, rest = _line_part(line)
        if part is not None:
            in_files = part == "FILES"
            if in_files and rest:
                entries.extend(_split_entries(rest))
            continue
        if not in_files:
            continue
        upper = line.strip().upper()
        if upper.startswith("CHECK") or upper.startswith("IF TIME"):
            in_files = False
            continue
        if line.strip():
            entries.extend(_split_entries(line))
    return entries


def _dedupe(items):
    out = []
    seen = set()
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def validate_text(text, path=None):
    """Return the list of problems in ``text``; empty means the FILES section
    is operative, non-empty and free of placeholder paths."""
    problems = []
    labels = _part_labels(text)
    if "FILES" not in labels:
        problems.append("missing operative FILES section")
        return problems
    raw = _raw_files_entries(text)
    paths = files_of(text)
    if not paths:
        problems.append("FILES section has no concrete paths")
    placeholder_messages = []
    for entry in raw:
        if is_placeholder_path(entry):
            placeholder_messages.append(
                "placeholder path in FILES: %s" % str(entry).strip())
    for path_value in paths:
        if is_placeholder_path(path_value):
            placeholder_messages.append(
                "placeholder path in FILES: %s" % path_value)
    for message in _dedupe(placeholder_messages):
        problems.append(message)
    return problems


def validate_file(path):
    """Return the list of problems for the brief at ``path`` (or a read
    error message when it cannot be read)."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        return ["cannot read %s: %s" % (path, exc)]
    return validate_text(text, path=path)


def _selftest():
    """Run synthetic checks incl. one hand-recomputed FILES list; return 0."""
    total = [0]

    def check(cond, label):
        total[0] += 1
        assert cond, label

    valid = (
        "INTENT: validate that a brief carries a real FILES section with "
        "concrete paths for the builder to touch and nothing placeholder.\n"
        "OPEN ROWS: none open on disk at queue time.\n"
        "DONE WHEN:\n"
        "- the check passes on a clean brief\n"
        "- placeholder paths are reported\n"
        "FILES: tools/foo.py, tests/test_foo.py\n"
        "CHECK: python3 -m pytest -q\n"
    )
    # Hand-recomputed expected value (counted before coding):
    assert files_of(valid) == ["tools/foo.py", "tests/test_foo.py"]
    check(validate_text(valid) == [], "valid brief has no violations")
    check(files_of(valid) == ["tools/foo.py", "tests/test_foo.py"],
          "hand-recomputed FILES list matched exactly")
    check(has_operative_files_section(valid),
          "operative FILES section detected")

    missing = valid.replace("FILES: tools/foo.py, tests/test_foo.py\n", "")
    check(not has_operative_files_section(missing),
          "missing FILES section detected")
    check(any("FILES" in p for p in validate_text(missing)),
          "missing FILES section reported")

    placeholder = valid.replace("tools/foo.py", "<path>")
    check(any("placeholder" in p.lower() for p in validate_text(placeholder)),
          "placeholder path reported")

    md_heading = valid.replace("FILES:", "## FILES")
    check(validate_text(md_heading) == [],
          "## FILES heading accepted")
    check(files_of(md_heading) == ["tools/foo.py", "tests/test_foo.py"],
          "## FILES heading yields same paths")

    none_text = valid.replace("tools/foo.py, tests/test_foo.py", "none")
    check(any("no concrete" in p.lower() for p in validate_text(none_text)),
          "non-concrete FILES reported")

    placeholder_path_text = valid.replace("tools/foo.py", "tools/<name>.py")
    check(any("placeholder" in p.lower()
              for p in validate_text(placeholder_path_text)),
          "angle-bracket path reported")

    print("validate_files_section selftest: %d of %d" % (total[0], total[0]))
    return 0


def main(argv=None):
    """CLI entry: print problems, or a clean summary when none."""
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--selftest"]:
        return _selftest()
    if not args:
        print("usage: validate_files_section.py FILE [FILE ...]",
              file=sys.stderr)
        return 2

    paths = []
    for arg in args:
        candidate = Path(arg)
        if candidate.is_dir():
            paths.extend(sorted(candidate.rglob("*.md")))
        else:
            paths.append(candidate)
    if not paths:
        print("no brief .md files found", file=sys.stderr)
        return 2

    problems_found = False
    unreadable = False
    for candidate in paths:
        try:
            text = candidate.read_text(encoding="utf-8")
        except OSError as exc:
            print("cannot read %s: %s" % (candidate, exc), file=sys.stderr)
            unreadable = True
            continue
        for problem in validate_text(text, path=str(candidate)):
            print("%s: %s" % (candidate, problem))
            problems_found = True

    if unreadable:
        return 2
    if problems_found:
        return 1
    print("validate_files_section: %d file(s) checked, 0 violations"
          % len(paths))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
# --- END tools/validate_files_section.py (READY-PATCH) ---


HAND_MISSING = HAND_VALID.replace("FILES: tools/foo.py, tests/test_foo.py\n", "")


def test_hand_recomputed_files_list():
    """Hand-counted: FILES list matches exactly."""
    assert files_of(HAND_VALID) == ["tools/foo.py", "tests/test_foo.py"]


def test_valid_brief_no_violations():
    assert validate_text(HAND_VALID) == []


def test_missing_files_section():
    problems = validate_text(HAND_MISSING)
    assert problems
    assert any("FILES" in problem for problem in problems)


def test_placeholder_path():
    text = HAND_VALID.replace("tools/foo.py", "<path>")
    problems = validate_text(text)
    assert any("placeholder" in problem.lower() for problem in problems)


def test_angle_bracket_module_path():
    text = HAND_VALID.replace("tools/foo.py", "tools/<name>.py")
    problems = validate_text(text)
    assert any("placeholder" in problem.lower() for problem in problems)


def test_none_is_not_concrete():
    text = HAND_VALID.replace("tools/foo.py, tests/test_foo.py", "none")
    problems = validate_text(text)
    assert problems
    assert any("no concrete" in problem.lower() for problem in problems)


def test_markdown_heading_accepted():
    text = HAND_VALID.replace("FILES:", "## FILES")
    assert validate_text(text) == []
    assert files_of(text) == ["tools/foo.py", "tests/test_foo.py"]


def test_has_operative_files_section():
    assert has_operative_files_section(HAND_VALID) is True
    assert has_operative_files_section("INTENT: a brief with no files part\n") is False


def test_is_placeholder_path():
    assert is_placeholder_path("<path>") is True
    assert is_placeholder_path("tools/<name>.py") is True
    assert is_placeholder_path("placeholder") is True
    assert is_placeholder_path("tools/foo.py") is False
    assert is_placeholder_path("tests/test_foo.py") is False


def test_validate_file_clean(tmp_path):
    path = write(tmp_path, "clean.md", HAND_VALID)
    assert validate_file(path) == []


def test_validate_file_violation(tmp_path):
    path = write(tmp_path, "bad.md", HAND_VALID.replace("tools/foo.py", "<path>"))
    problems = validate_file(path)
    assert problems
    assert any("placeholder" in problem.lower() for problem in problems)


def test_validate_file_unreadable(tmp_path):
    problems = validate_file(str(tmp_path / "does_not_exist.md"))
    assert problems
    assert any("cannot read" in problem.lower() for problem in problems)


def test_cli_clean(tmp_path):
    path = write(tmp_path, "clean.md", HAND_VALID)
    result = run_tool(path)
    assert result.returncode == 0, result.stdout + result.stderr


def test_cli_violation_exits_1(tmp_path):
    path = write(tmp_path, "bad.md", HAND_VALID.replace("tools/foo.py", "<path>"))
    result = run_tool(path)
    assert result.returncode == 1
    combined = (result.stdout + result.stderr).lower()
    assert "placeholder" in combined


def test_cli_missing_files_section_exits_1(tmp_path):
    path = write(tmp_path, "missing.md", HAND_MISSING)
    result = run_tool(path)
    assert result.returncode == 1
    combined = (result.stdout + result.stderr).lower()
    assert "files" in combined


def test_cli_unreadable_exits_2(tmp_path):
    result = run_tool(str(tmp_path / "does_not_exist.md"))
    assert result.returncode == 2
    assert "cannot read" in (result.stdout + result.stderr).lower()


def test_cli_no_args_exits_2():
    result = run_tool()
    assert result.returncode == 2


def test_cli_directory_scan(tmp_path):
    (tmp_path / "sub").mkdir()
    write(tmp_path / "sub", "clean.md", HAND_VALID)
    write(tmp_path / "sub", "bad.md", HAND_VALID.replace("tools/foo.py", "<path>"))
    result = run_tool(str(tmp_path / "sub"))
    assert result.returncode == 1


def test_selftest():
    result = run_tool("--selftest")
    assert result.returncode == 0, result.stdout + result.stderr
    match = re.search(
        r"validate_files_section selftest: (\d+) of (\d+)", result.stdout
    )
    assert match is not None
    assert match.group(1) == match.group(2)
    assert int(match.group(1)) >= 6


def test_real_shape_briefs(tmp_path):
    """Real-shape run: multiple brief .md files, hand-counted outcomes."""
    clean_path = write(tmp_path, "row_clean.md", HAND_VALID)
    placeholder_path = write(
        tmp_path, "row_placeholder.md",
        HAND_VALID.replace("tools/foo.py", "<path>"),
    )
    missing_path = write(tmp_path, "row_missing.md", HAND_MISSING)
    result = run_tool(clean_path, placeholder_path, missing_path)
    assert result.returncode == 1
    combined = result.stdout + result.stderr
    assert "row_placeholder.md" in combined
    assert "row_missing.md" in combined
    # clean file contributes no violation line
    assert "row_clean.md:" not in combined


if __name__ == "__main__":
    raise SystemExit(0)
