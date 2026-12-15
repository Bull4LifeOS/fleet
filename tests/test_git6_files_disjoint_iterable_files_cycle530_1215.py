"""SL-GOAL audit tests for ``superleader.files_disjoint`` (row t_261215114202198438, git6, fill2 cycle530).

STUDY note (FIRST-GO, written before this row's first code edit, 2026-12-15):

- ASKS: audit ``superleader/files_disjoint.py`` end to end against its own
  contract - "a dict or object carrying a ``files`` entry" is one of the
  brief shapes the module docstring promises (``superleader/files_disjoint.py:12-14``,
  read 2026-12-15) - and prove every defect RED on the unmodified module,
  with the minimal fix written where the lead can apply it. Gap-only: the
  behaviour grid of ``tests/test_files_disjoint.py`` (40 tests, read
  2026-12-15) and the two landed carriers on this module are cited, not
  re-derived.
- BEST: reuse-after-audit, nothing rebuilt. Pinned elsewhere, not claimed
  here: the first-token parse of a prose FILES entry (git34 carrier
  ``tests/test_git34_files_disjoint_first_token_parse_1215.py``, row
  t_2612150533154bb861, 2026-12-15) and the FILES-less brief classification
  (git2 carrier ``tests/test_git2_files_disjoint_files_of_cycle500_1215.py``,
  row t_26121506232582dc87, 2026-12-15). In the grid itself,
  ``test_generator_of_briefs`` (``tests/test_files_disjoint.py:231``) covers
  a generator OF briefs and ``test_split_entries_helper`` (:264-274) pins
  only string and list values - no test reads an iterable as a brief's
  ``files`` value. The referee for the fix is the module's own top-level
  path: an arbitrary iterable handed in AS the brief is read through
  ``list(brief)`` (``superleader/files_disjoint.py:399-400``), so a ``files``
  value that is an iterable must read the same way. No new rule is invented:
  the patch makes the nested path agree with the path that already works.
- DATA: measured 2026-12-15 in this clone on the checked-out HEAD (c3a2031,
  committer 2026-12-15T14:41:21-05:00) by execution before any assertion was
  written; every reading below is verbatim probe output:
  * ``files_of({"files": (p for p in ["a.py", "sub/b.py"])}) == ["generator"]``
    - both real paths are lost and a phantom file named after the iterator
    type is claimed (``_split_entries`` falls through to
    ``return [str(value)]``, ``superleader/files_disjoint.py:195``);
    ``map`` -> ``["map"]``, ``filter`` -> ``["filter"]``, ``dict_keys`` ->
    ``["dict_keys(['a.py"]``.
  * The same content handed in AS the brief reads correctly:
    ``files_of(<generator over the same two paths>) == ["a.py", "sub/b.py"]``
    (``_files_of_brief`` consumes any iterable at :399-400). One brief
    content, two shapes, two answers.
  * False positive: ``overlaps([{"files": gen(["a.py"])}, {"files":
    gen(["b.py"])}]) == [Overlap(0, 1, files=['generator'])]`` - two briefs
    that own nothing in common read as colliding, so a lead serialises two
    rows for nothing.
  * Wrong shared file: ``overlaps`` over two briefs that really share
    ``a.py`` behind generator values reports ``files=['generator']``, never
    ``['a.py']``.
  * Scalars claim their own repr: ``files_of({"files": 5}) == ["5"]``,
    ``True`` -> ``["True"]``, ``3.5`` -> ``["3.5"]``, ``object()`` ->
    ``["object"]``, while the same values AS the brief claim nothing
    (``files_of(5) == []``, ``files_of(3.5) == []``, ``files_of(True) == []``).
  * A hostile ``__iter__`` value claims ``["__main__.HostileIter"]``
    instead of nothing.
  * Honest negatives (no defect claimed; each pinned by a guard test
    below): list, tuple, set, string (comma / space / newline), nested-list,
    dict and ``None`` ``files`` values read exactly as before; a file named
    only in a CHECK line is still not a claim (``files_of`` of a brief
    naming ``tools/sl_measures.py`` only under CHECK -> ``["studies/note.md"]``);
    ``(new)`` markers, path normalisation and reference preference stay the
    grid ``tests/test_files_disjoint.py`` already pins.
  Baseline before this file: ``python3 -m pytest -q`` -> 6138 passed,
  4 skipped, 862 xfailed, 2 warnings in 99.85s.
- PLAN: this test file only. (1) One red test per misreading, each marked
  ``xfail(strict=True)`` so the suite stays green with the defect recorded.
  (2) Guard tests pinning every shape the patch must not change. (3)
  ``test_ready_patch_turns_the_red_tests_green`` applies the READY-PATCH
  below to a scratch copy of the package and re-runs every assertion, so
  red-to-green is proven here, not asserted. The lead applies the patch,
  then removes the six ``xfail(strict=True)`` marks (an XPASS(strict) is the
  signal it landed).
- DONE-10/10: baseline recorded above; one red test per misreading, each
  failing on the unmodified module for the stated reason and green against
  the patched copy; behaviour the fix must not change is pinned; no file
  outside this test file is touched (the round-1 paths
  ``studies/git6-sweep-exit-rounds-wave3-1214.md``,
  ``superleader/agent_registry.py`` and ``superleader/setup_check.py`` are
  byte-identical to HEAD on this branch, and ``git diff --name-only HEAD``
  shows only this file); full suite green with its count on the row's
  result line.

FIX round 1 answered (burst_lander, lead: "changed files outside the brief's
FILES: studies/git6-sweep-exit-rounds-wave3-1214.md, superleader/agent_registry.py,
superleader/setup_check.py [burst_lander round 1]"): this branch changes
``tests/test_git6_files_disjoint_iterable_files_cycle530_1215.py`` and nothing
else. Measured 2026-12-15: ``files_of`` on this row's brief text returns
``[]`` (its parts carry no FILES heading holding a path - the same shape the
git2 carrier measured, row t_26121506232582dc87); the round-1 push (3ba886f)
is not an ancestor of this branch (HEAD is main, c3a2031, 2026-12-15); and
the three files the lander named are byte-identical to HEAD here. A study
row whose brief names no concrete FILES path can only land its own test
file, so the module fix rides as the READY-PATCH below, exactly as the
landed sibling audits do (``tests/audit/test_fleet_rate_audit.py`` round 1,
``tests/audit/test_meter_audit.py`` round 2, ``tests/audit/test_land_gate_audit.py``
round 3). The round-1 findings are not dropped: both defects it found are
still unfixed at HEAD and still pinned red by their own carriers
(``tests/test_git6_agent_registry_bytes_name_1215.py:57,80,85,90`` and
``tests/test_git6_setup_check_number_overflow_cycle518.py``, marks read
2026-12-15); this row adds its own findings in the only legal shape instead
of editing modules.

READY-PATCH (for the lead): apply the one ``PATCH`` replacement below to
``superleader/files_disjoint.py`` (its anchor is asserted to occur exactly
once, so a moved line fails this audit loudly instead of the patch
half-applying), then remove the ``xfail(strict=True)`` marks on
``test_generator_files_value_is_read_as_its_paths``,
``test_map_filter_and_dict_keys_files_values_are_read``,
``test_disjoint_iterable_files_values_do_not_collide_on_a_phantom_file``,
``test_shared_file_behind_iterable_files_values_is_reported``,
``test_scalar_files_value_claims_no_file`` and
``test_hostile_iter_files_value_claims_no_file``.
``test_ready_patch_turns_the_red_tests_green`` applies the same patch to a
scratch copy and must stay green either way.

Ranked recipe (scored on the measured readings above):

1. (FIRST) Apply the READY-PATCH: one hunk, one anchor, red-to-green proven
   on a scratch copy; it makes the nested ``files`` path agree with the
   top-level path that already works (``files_of(<generator>) == PLANTED``,
   measured), invents no new rule, and changes no other behaviour.
2. (SECOND) Require callers to pass list/tuple values only: no module edit,
   but the module docstring promises "a dict or object carrying a ``files``
   entry" with no iterable restriction, so the promised shape keeps reading
   wrong (``["generator"]``).
3. (REJECTED) Keep stringifying scalar values on purpose: the scalar claims
   (``["5"]``) contradict ``files_of(5) == []`` and would put phantom files
   into collision reports.

RESULTS (this branch, module unmodified): measured after the first commit of
this file; see the numbers below the last section marker.
"""

import importlib
import shutil
import sys
from pathlib import Path

import pytest

from superleader import brief as brief_mod
from superleader import files_disjoint

REPO_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = REPO_ROOT / "superleader" / "files_disjoint.py"
PACKAGE_FILES = ("__init__.py", "brief.py", "brief_lint.py", "files_disjoint.py")
SCRATCH_PACKAGE = "_git6_scratch_files_disjoint"
PLANTED = ["a.py", "sub/b.py"]

_BRIEF_TEXT = brief_mod.build(
    "Row A",
    "intent for the row with enough words to state what is wanted",
    "open rows noted with enough words to state what else is open",
    ["first checkable outcome stated in words for the row",
     "second checkable outcome stated in words for the row"],
    PLANTED[:],
    "python3 -m pytest -q and read tools/sl_measures.py",
)


class _HostileIter:
    """A brief ``files`` value whose ``__iter__`` raises on purpose."""

    def __iter__(self):
        raise RuntimeError("boom")


# Each pair is (anchor, replacement). The anchor must occur exactly once in
# ``superleader/files_disjoint.py``; ``_patched_source`` checks that before it
# replaces anything, so a moved line fails the audit instead of half-patching.
PATCH = (
    (
        "    return [str(value)]\n",
        '''    # Any other iterable - a generator, ``dict_keys``, a ``map`` - is a
    # file list too: read it, never stringify the object. A value that is
    # not iterable (a number, a bare object) carries no paths, the same
    # answer ``files_of`` gives when the value is the brief itself, so a
    # scalar claims no file instead of its own repr.
    try:
        items = list(value)
    except TypeError:
        return []
    except Exception:  # noqa: BLE001 - a hostile __iter__ claims no files
        return []
    entries = []
    for item in items:
        entries.extend(_split_entries(item))
    return entries
''',
    ),
)

# When every marker is present the patch has landed and the source is read as
# it stands, so this audit stays green either way.
PATCHED_MARKERS = ("    try:\n        items = list(value)\n",)


def _patched_source():
    """Return the module source with the READY-PATCH applied, or as it
    stands when the patch has already landed.

    Every anchor must occur exactly once, so a line that moves fails this
    audit loudly instead of the patch half-applying.
    """
    text = MODULE_PATH.read_text(encoding="utf-8")
    if all(marker in text for marker in PATCHED_MARKERS):
        return text
    for anchor, replacement in PATCH:
        found = text.count(anchor)
        assert found == 1, "READY-PATCH anchor found %d times: %r" % (found, anchor[:60])
        text = text.replace(anchor, replacement)
    return text


def _assert_fixed(mod):
    """Hold the exact values the red tests above demand, on any module.

    Each assertion here is the reading the READY-PATCH produces; the real
    module is never written to, this runs against the scratch copy.
    """
    assert mod.files_of({"files": (p for p in PLANTED)}) == PLANTED
    assert mod.files_of({"files": map(str, PLANTED)}) == PLANTED
    assert mod.files_of({"files": filter(None, PLANTED)}) == PLANTED
    assert mod.files_of({"files": dict.fromkeys(PLANTED).keys()}) == PLANTED
    assert mod.overlaps([
        {"files": (p for p in ["a.py"])},
        {"files": (p for p in ["b.py"])},
    ]) == []
    found = mod.overlaps([
        {"files": (p for p in ["a.py"])},
        {"files": (p for p in ["a.py", "sub/b.py"])},
    ])
    assert len(found) == 1 and found[0].files == ["a.py"]
    assert mod.files_of({"files": 5}) == []
    assert mod.files_of({"files": 3.5}) == []
    assert mod.files_of({"files": True}) == []
    assert mod.files_of({"files": object()}) == []
    assert mod.files_of({"files": _HostileIter()}) == []


def _assert_unchanged(mod):
    """Hold the behaviour the patch must not change, on any module.

    Only behaviour that is identical before and after the patch is asserted
    here, so this stays green either way. The defective live readings
    themselves are recorded as measured output in the STUDY note above rather
    than asserted.
    """
    assert mod.files_of({"files": PLANTED[:]}) == PLANTED
    assert mod.files_of({"files": tuple(PLANTED)}) == PLANTED
    assert mod.files_of({"files": set(PLANTED)}) == PLANTED
    assert mod.files_of({"files": "a.py, sub/b.py"}) == PLANTED
    assert mod.files_of({"files": "a.py sub/b.py"}) == PLANTED
    assert mod.files_of({"files": "a.py\nsub/b.py"}) == PLANTED
    assert mod.files_of({"files": ["a.py", ["sub/b.py"]]}) == PLANTED
    assert mod.files_of({"files": "a.py the alpha module"}) == ["a.py"]
    assert mod.files_of({"files": None}) == []
    assert mod.files_of({"files": ""}) == []
    assert mod.files_of({"files": {"a.py": 1}}) == []
    assert mod.files_of(5) == []
    assert mod.files_of((p for p in PLANTED)) == PLANTED
    assert mod.files_of(map(str, PLANTED)) == PLANTED
    assert mod.files_of(_BRIEF_TEXT) == PLANTED
    assert mod.files_of(("row-a", ["a.py"])) == ["a.py"]
    assert mod.overlaps([["a.py"], ["a.py"]])[0].files == ["a.py"]
    assert mod.overlaps([["a.py"], ["b.py"]]) == []
    assert mod.is_disjoint([["a.py"], ["b.py"]]) is True


# --- Defect 1 - an iterable files value is stringified, not read -------------


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: a generator files value must read as its paths, not 'generator' (files_disjoint.py:195)",
)
def test_generator_files_value_is_read_as_its_paths():
    """Bug found: a brief's ``files`` value that is a generator claims a
    phantom file named ``generator`` and loses both real paths."""
    assert files_disjoint.files_of({"files": (p for p in PLANTED)}) == PLANTED


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: map / filter / dict_keys files values must read as their paths (files_disjoint.py:195)",
)
def test_map_filter_and_dict_keys_files_values_are_read():
    """Bug found: map, filter and dict_keys files values claim ``map`` /
    ``filter`` / ``dict_keys([...])`` instead of the paths they carry."""
    assert files_disjoint.files_of({"files": map(str, PLANTED)}) == PLANTED
    assert files_disjoint.files_of({"files": filter(None, PLANTED)}) == PLANTED
    assert files_disjoint.files_of({"files": dict.fromkeys(PLANTED).keys()}) == PLANTED


# --- Defect 2 - the collision reading breaks behind an iterable value ------


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: two disjoint iterable files values must not collide on 'generator' (files_disjoint.py:195)",
)
def test_disjoint_iterable_files_values_do_not_collide_on_a_phantom_file():
    """Bug found: two briefs whose real files are disjoint read as colliding
    on the phantom file ``generator``, so a lead serialises two rows that
    own nothing in common."""
    assert files_disjoint.overlaps([
        {"files": (p for p in ["a.py"])},
        {"files": (p for p in ["b.py"])},
    ]) == []


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: a real shared file behind iterable values must be reported (files_disjoint.py:195)",
)
def test_shared_file_behind_iterable_files_values_is_reported():
    """Bug found: the shared file behind two iterable files values is
    reported as ``generator``, never as the ``a.py`` both briefs own."""
    found = files_disjoint.overlaps([
        {"files": (p for p in ["a.py"])},
        {"files": (p for p in ["a.py", "sub/b.py"])},
    ])
    assert len(found) == 1
    assert found[0].files == ["a.py"]


# --- Defect 3 - scalar and hostile values claim their own repr -------------


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: a scalar files value must claim no file, like files_of on the same value (files_disjoint.py:195)",
)
def test_scalar_files_value_claims_no_file():
    """Bug found: a number or object ``files`` value claims its own repr
    (``5``, ``True``, ``3.5``, ``object``) while the same value handed in as
    the brief claims nothing."""
    assert files_disjoint.files_of({"files": 5}) == []
    assert files_disjoint.files_of({"files": 3.5}) == []
    assert files_disjoint.files_of({"files": True}) == []
    assert files_disjoint.files_of({"files": object()}) == []


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: a hostile __iter__ files value must claim no file (files_disjoint.py:195)",
)
def test_hostile_iter_files_value_claims_no_file():
    """Bug found: a ``files`` value whose ``__iter__`` raises claims the
    repr head ``__main__.HostileIter`` as a file name."""
    assert files_disjoint.files_of({"files": _HostileIter()}) == []


# --- Guards: what the patch must not change ---------------------------------


def test_guard_list_tuple_and_set_files_values_unchanged():
    for value in (PLANTED[:], tuple(PLANTED), set(PLANTED)):
        assert files_disjoint.files_of({"files": value}) == PLANTED


def test_guard_string_files_values_unchanged():
    for value in ("a.py, sub/b.py", "a.py sub/b.py", "a.py\nsub/b.py"):
        assert files_disjoint.files_of({"files": value}) == PLANTED
    # A prose aside after a path is not split into more entries.
    assert files_disjoint.files_of({"files": "a.py the alpha module"}) == ["a.py"]


def test_guard_nested_dict_and_empty_files_values_unchanged():
    assert files_disjoint.files_of({"files": ["a.py", ["sub/b.py"]]}) == PLANTED
    assert files_disjoint.files_of({"files": None}) == []
    assert files_disjoint.files_of({"files": ""}) == []
    assert files_disjoint.files_of({"files": "none"}) == []
    assert files_disjoint.files_of({"files": {"a.py": 1}}) == []


def test_guard_top_level_brief_shapes_unchanged():
    # The same values handed in AS the brief already read correctly.
    assert files_disjoint.files_of(5) == []
    assert files_disjoint.files_of(3.5) == []
    assert files_disjoint.files_of(True) == []
    assert files_disjoint.files_of((p for p in PLANTED)) == PLANTED
    assert files_disjoint.files_of(map(str, PLANTED)) == PLANTED


def test_guard_brief_text_and_check_line_unchanged():
    # A file named only in a CHECK line is still not a claim.
    assert files_disjoint.files_of(_BRIEF_TEXT) == PLANTED
    assert files_disjoint.files_of(_BRIEF_TEXT.encode("utf-8")) == PLANTED


def test_guard_tuple_brief_and_plain_list_overlaps_unchanged():
    assert files_disjoint.files_of(("row-a", ["a.py"])) == ["a.py"]
    assert files_disjoint.overlaps([["a.py"], ["a.py"]])[0].files == ["a.py"]
    assert files_disjoint.overlaps([["a.py"], ["b.py"]]) == []
    assert files_disjoint.is_disjoint([["a.py"], ["b.py"]]) is True


def test_ready_patch_turns_the_red_tests_green(tmp_path):
    """Apply the READY-PATCH to a scratch copy and re-run every assertion.

    Nothing in the repository tree is written; the package is copied to a
    temp folder, the patched module is imported under a private name, and
    sys.modules / sys.path are restored on the way out.
    """
    scratch = tmp_path / SCRATCH_PACKAGE
    scratch.mkdir()
    for name in PACKAGE_FILES:
        shutil.copy2(REPO_ROOT / "superleader" / name, scratch / name)
    (scratch / "files_disjoint.py").write_text(_patched_source(), encoding="utf-8")
    sys.path.insert(0, str(tmp_path))
    try:
        patched = importlib.import_module(SCRATCH_PACKAGE + ".files_disjoint")
        try:
            assert patched.__name__ != files_disjoint.__name__
            _assert_fixed(patched)
            _assert_unchanged(patched)
        finally:
            for name in (SCRATCH_PACKAGE, SCRATCH_PACKAGE + ".brief",
                         SCRATCH_PACKAGE + ".brief_lint",
                         SCRATCH_PACKAGE + ".files_disjoint"):
                sys.modules.pop(name, None)
    finally:
        sys.path.remove(str(tmp_path))