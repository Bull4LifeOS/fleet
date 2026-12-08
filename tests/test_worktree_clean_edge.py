"""Edge cases for superleader.worktree_clean: messy, empty and hostile input.

There is no network in this module; its external calls are ``git status``
via subprocess and the filesystem. Both are faked here where a failure is
injected. Tests that found a bug say so in their docstring.
"""

import os
import time

import pytest

pytest.importorskip("superleader.worktree")

from superleader import worktree_clean as wc


def _root(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    return root


def _wt(root, name="wt"):
    path = root / name
    path.mkdir()
    return path


def test_empty_and_missing_input_removes_nothing(tmp_path):
    """Empty calls, None values and missing directories are quiet no-ops."""
    root = _root(tmp_path)
    wt = _wt(root)
    now = time.time()
    for res in (
        wc.cleanup(),
        wc.cleanup(None, None),
        wc.cleanup(root, []),
        wc.cleanup(root, [None, {}]),
        wc.cleanup(root, [root / "missing"], now=now),
    ):
        assert list(res.removed) == []
    assert wt.exists()


def test_empty_string_worktree_does_not_delete_cwd(tmp_path, monkeypatch):
    """Bug found: '' coerced to Path('.'), so cleaning it deleted cwd's files."""
    root = _root(tmp_path)
    sub = root / "sub"
    sub.mkdir()
    keep = sub / "keep.txt"
    keep.write_text("x")
    monkeypatch.chdir(sub)
    res = wc.cleanup(root, ["", "   "], now=time.time())
    assert list(res.removed) == []
    assert keep.exists()


def test_wrong_types_do_not_crash_or_remove(tmp_path):
    """Integers, floats, bare objects and junk roots are skipped, not fatal."""
    root = _root(tmp_path)
    wt = _wt(root)
    now = time.time()
    res = wc.cleanup(root, [123, 4.5, object(), (None,), {"path": 999}], now=now)
    assert list(res.removed) == []
    assert wt.exists()
    for bad_root in (123, [], 4.5):
        res = wc.cleanup(bad_root, [wt], now=now)
        assert list(res.removed) == []
        assert wt.exists()


def test_bytes_paths_are_decoded(tmp_path):
    """Bug found: bytes paths became the literal text \"b'/tmp/...'\" and
    were never removed; they must decode like str paths."""
    root = _root(tmp_path)
    wt = _wt(root)
    res = wc.cleanup(root, [os.fsencode(wt)], now=time.time())
    assert wt in res.removed
    assert not wt.exists()
    wt2 = _wt(root, "wt2")
    res = wc.cleanup(os.fsencode(root), [wt2], now=time.time())
    assert wt2 in res.removed
    assert not wt2.exists()


def test_generator_of_worktrees_is_consumed(tmp_path):
    """Bug found: a generator of paths was wrapped as one bogus path and
    nothing was cleaned; iterators are materialised like lists."""
    root = _root(tmp_path)
    wt = _wt(root)
    res = wc.cleanup(root, (p for p in [wt]), now=time.time())
    assert wt in res.removed
    assert not wt.exists()


def test_huge_numbers_do_not_overflow(tmp_path):
    """Bug found: float(10**10000) raised OverflowError from now,
    max_age_days and mtime conversion, crashing the whole cleanup."""
    root = _root(tmp_path)
    wt = _wt(root)
    res = wc.cleanup(root, [wt], now=10**10000)
    assert wt in res.removed
    assert wc.cleanup(root, [], max_age_days=10**10000).removed == []
    wt2 = _wt(root, "wt2")
    res = wc.cleanup(root, [wt2], now=time.time(), max_age_days=0)
    assert wt2 in res.removed
    wt3 = _wt(root, "wt3")
    item = {"path": str(wt3), "porcelain": "", "mtime": 10**10000}
    res = wc.cleanup(root, [item], now=time.time())
    assert list(res.removed) == []
    assert wt3.exists()


def test_nan_and_inf_now_do_not_wave_through_stale(tmp_path):
    """Bug found: a NaN ``now`` made every age NaN, every comparison
    False, so a stale worktree read as clean and was deleted."""
    root = _root(tmp_path)
    wt = _wt(root)
    now = int(time.time())
    item = {
        "path": str(wt),
        "porcelain": "",
        "tmp_files": [(str(wt), 0)],
        "now": float("nan"),
    }
    res = wc.cleanup(root, [item], now=now)
    assert list(res.removed) == []
    assert wt.exists()
    item["now"] = float("inf")
    res = wc.cleanup(root, [item], now=now)
    assert list(res.removed) == []
    assert wt.exists()


def test_null_byte_path_does_not_crash(tmp_path):
    """Bug found: Path.stat() on a path containing a NUL raised ValueError
    (only OSError was caught), aborting the cleanup."""
    root = _root(tmp_path)
    wt = _wt(root)
    res = wc.cleanup(root, ["bad\x00path"], now=time.time())
    assert list(res.removed) == []
    item = {"path": str(wt), "tmp_files": [("bad\x00x", 0)]}
    res = wc.cleanup(root, [item], now=time.time())
    assert list(res.removed) == []
    assert wt.exists()


def test_mixed_type_stale_paths_do_not_crash_sort(tmp_path):
    """Bug found: sorted() over stale paths of mixed types (int and str)
    raised TypeError in the verdict fallback."""
    root = _root(tmp_path)
    wt = _wt(root)
    item = {
        "path": str(wt),
        "porcelain": "",
        "tmp_files": [(123, 0), ("abc", 0), (str(wt), 0)],
    }
    res = wc.cleanup(root, [item], now=time.time())
    assert list(res.removed) == []
    assert wt.exists()
    assert wt in res.aborted


def test_self_referential_input_does_not_crash(tmp_path):
    """Bug found: a dict containing itself recursed in _coerce_path until
    RecursionError, whether it arrived as a worktree or as the root."""
    root = _root(tmp_path)
    wt = _wt(root)
    item = {}
    item["path"] = item
    res = wc.cleanup(root, [item], now=time.time())
    assert list(res.removed) == []
    bad_root = {}
    bad_root["root"] = bad_root
    res = wc.cleanup(bad_root, [wt], now=time.time())
    assert list(res.removed) == []
    assert wt.exists()


def test_raising_property_and_str_do_not_crash(tmp_path):
    """Bug found: hasattr() on a property that raises propagates, and an
    object whose __str__ raises fell back to Path('.') (the cwd)."""
    root = _root(tmp_path)
    wt = _wt(root)

    class Boom:
        @property
        def path(self):
            raise RuntimeError("boom")

    class BadStr:
        def __str__(self):
            raise RuntimeError("nope")

    for junk in (Boom(), BadStr()):
        res = wc.cleanup(root, [junk], now=time.time())
        assert list(res.removed) == []
    assert wt.exists()


def test_unicode_and_very_long_names(tmp_path):
    """Unicode worktree names clean up fine; over-long names are skipped."""
    root = _root(tmp_path)
    wt = _wt(root, "wt-é-\U0001f600")
    res = wc.cleanup(root, [wt], now=time.time())
    assert wt in res.removed
    assert not wt.exists()
    res = wc.cleanup(root, ["x" * 100000, root / ("y" * 5000)], now=time.time())
    assert list(res.removed) == []


def test_windows_style_paths_are_skipped_on_posix(tmp_path):
    """Backslash Windows paths must not crash or remove anything here."""
    root = _root(tmp_path)
    wt = _wt(root)
    res = wc.cleanup(root, [r"C:\repo\wt"], now=time.time())
    assert list(res.removed) == []
    res = wc.cleanup(r"C:\repo", [r"C:\repo\wt", wt], now=time.time())
    assert list(res.removed) == []
    assert wt.exists()


def test_subprocess_failure_is_tolerated(tmp_path, monkeypatch):
    """Git itself failing (here: not found) must not crash the cleanup;
    the verdict falls back to what is known and removal still works."""
    root = _root(tmp_path)
    wt = _wt(root)

    def boom(*args, **kwargs):
        raise FileNotFoundError("git gone")

    monkeypatch.setattr(wc.subprocess, "run", boom)
    res = wc.cleanup(root, [wt], now=time.time())
    assert wt in res.removed
    assert not wt.exists()


def test_clean_verdict_failure_falls_back(tmp_path, monkeypatch):
    """If clean.verdict raises, the local fallback still judges dirtiness."""
    if wc._clean is None:
        pytest.skip("clean module unavailable")
    root = _root(tmp_path)
    wt = _wt(root)
    now = time.time()

    def boom(*args, **kwargs):
        raise RuntimeError("verdict broken")

    monkeypatch.setattr(wc._clean, "verdict", boom)
    clean_item = {"path": str(wt), "porcelain": "", "tmp_files": [(str(wt), now)]}
    res = wc.cleanup(root, [clean_item], now=now)
    assert wt in res.removed
    wt2 = _wt(root, "wt2")
    dirty_item = {
        "path": str(wt2),
        "porcelain": "?? stray.txt\n",
        "tmp_files": [(str(wt2), now)],
    }
    res = wc.cleanup(root, [dirty_item], now=now)
    assert list(res.removed) == []
    assert wt2.exists()


def test_remove_io_failure_reports_aborted(tmp_path, monkeypatch):
    """An OSError from the deletion itself is reported, not raised."""
    root = _root(tmp_path)
    wt = _wt(root)
    monkeypatch.setattr(wc, "_worktree", None)

    def boom(*args, **kwargs):
        raise OSError("disk gone")

    monkeypatch.setattr(wc.shutil, "rmtree", boom)
    res = wc.cleanup(root, [wt], now=time.time())
    assert list(res.removed) == []
    assert wt in res.aborted
    assert wt.exists()


def test_bytes_porcelain_dirty_tree_is_not_removed(tmp_path):
    """Bug found: bytes porcelain was str()-ified to \"b'?? ...'\", which
    never starts with '?? ', so a dirty tree read as clean and was deleted."""
    root = _root(tmp_path)
    wt = _wt(root)
    now = time.time()
    item = {
        "path": str(wt),
        "porcelain": b"?? untracked.txt\n",
        "tmp_files": [(str(wt), now)],
    }
    res = wc.cleanup(root, [item], now=now)
    assert list(res.removed) == []
    assert wt.exists()


def test_relative_symlink_skipped_like_absolute(tmp_path, monkeypatch):
    """Bug found: _has_symlink built paths from '/', so a relative
    symlinked worktree inside the root was removed instead of skipped."""
    root = _root(tmp_path)
    target = _wt(root, "target_real")
    (target / "keep.txt").write_text("x")
    link = root / "linkwt"
    try:
        link.symlink_to(target, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("symlink unsupported")
    res = wc.cleanup(root, [link], now=time.time())
    assert list(res.removed) == []
    assert link.is_symlink()
    monkeypatch.chdir(root)
    res = wc.cleanup(root, ["linkwt"], now=time.time())
    assert list(res.removed) == []
    assert link.is_symlink()
    assert (target / "keep.txt").exists()


def test_stale_boundary_exactly_at_limit(tmp_path):
    """Exactly max-age old is not stale (removed); one second older is."""
    root = _root(tmp_path)
    now = int(time.time())
    limit = 3 * 24 * 60 * 60
    wt = _wt(root)
    item = {
        "path": str(wt),
        "porcelain": "",
        "tmp_files": [(str(wt), now - limit)],
    }
    res = wc.cleanup(root, [item], now=now)
    assert wt in res.removed
    wt2 = _wt(root, "wt2")
    item2 = {
        "path": str(wt2),
        "porcelain": "",
        "tmp_files": [(str(wt2), now - limit - 1)],
    }
    res = wc.cleanup(root, [item2], now=now)
    assert list(res.removed) == []
    assert wt2.exists()
