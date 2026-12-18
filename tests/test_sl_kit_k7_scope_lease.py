"""STUDY note and behavior tests for K7 SCOPE-LEASE.

ASKS: Add only superleader/scope_lease.py and this test. Build an atomic,
expiring JSON-backed path/glob lease with fenced renewal, release and write
checks, waiting on collisions, four counters, red-first proof and a green suite.

BEST: docs/research/sl-q3.md:64-68 takes expiring path claims from StackEvolve
and fencing/safe renewal from Kith. Reuse files_disjoint.overlaps() as the only
path normalizer. A stable sidecar lock must cover each read-modify-write;
os.replace alone does not stop lost updates.

DATA: Both deliverables were absent. files_disjoint normalizes paths but only
compares exact entries, so glob matching is needed in addition to its overlap
result. The pre-existing opencode.json modification is outside this row.

PLAN: Capture the absent-module red; implement the smallest complete stdlib
store; test overlap, disjoint grants, fencing, expiry, normalization, counters,
corrupt-state failure, replacement failure and concurrent acquisition; run
independent checks and the whole suite; commit only the two allowed files.

DONE-10/10: overlapping globs wait; disjoint work grants; stale landing tokens
and out-of-scope writes fail; renew/release are fenced; expiry is closed and
counted; every public function and counter has a test; the module docstring
cites research/source/counters; red and green summaries are quoted; python3 -m
pytest -q passes; the final diff contains only the two named files.
CHECK: python3 -m pytest -q. EXPECT: passed.

DECIDED: check(), renew() and release() return booleans, expire() returns the
number removed, and counters persist in the store for cross-process evidence.
The row forbids GATES.md, so this note is the acceptance ledger.
"""

from concurrent.futures import ThreadPoolExecutor
import json
import threading

import pytest

try:
    from superleader import scope_lease
except ImportError:  # Keeps the red-first run a test failure, not a collection error.
    scope_lease = None


def _module():
    assert scope_lease is not None, "K7 scope_lease module must exist"
    return scope_lease


def _store(tmp_path):
    return tmp_path / "leases.json"


def test_overlapping_glob_scopes_make_the_second_holder_wait(tmp_path):
    """Ignoring glob intersection would let two holders edit the same files."""
    module = _module()
    store = _store(tmp_path)

    assert module.lease(store, "row-a", "holder-a", ["src/*.py"], 100, 30) == (True, 1)
    waiting, conflict = module.lease(store, "row-b", "holder-b", ["src/test_*.py"], 101, 30)

    assert waiting is False
    assert conflict == {
        "row": "row-a",
        "holder": "holder-a",
        "paths": ["src/*.py"],
        "generation": 1,
        "granted_at": 100,
        "expires_at": 130,
    }
    assert module.counters(store) == {
        "granted": 1,
        "waits": 1,
        "collisions_refused": 0,
        "expired": 0,
    }


def test_intersecting_character_classes_make_the_second_holder_wait(tmp_path):
    """Treating bracket expressions as literals would allow a shared concrete path."""
    module = _module()
    store = _store(tmp_path)

    assert module.lease(store, "row-a", "holder-a", ["src/file[12].py"], 100, 30) == (True, 1)
    waiting, conflict = module.lease(store, "row-b", "holder-b", ["src/file[23].py"], 101, 30)

    assert waiting is False
    assert conflict["generation"] == 1
    assert module.counters(store)["waits"] == 1


def test_disjoint_work_grants_persistent_monotonic_generations(tmp_path):
    """Resetting generations or the store on each call would break fencing."""
    module = _module()
    store = _store(tmp_path)

    assert module.lease(store, "row-a", "holder-a", ["src/a.py"], 10, 20) == (True, 1)
    assert module.lease(store, "row-b", "holder-b", ["src/b.py"], 11, 20) == (True, 2)

    saved = json.loads(store.read_text(encoding="utf-8"))
    assert [item["generation"] for item in saved["leases"]] == [1, 2]
    snapshot = module.counters(store)
    snapshot["granted"] = 99
    assert module.counters(store)["granted"] == 2


def test_overlaps_uses_the_existing_path_normalizer(tmp_path):
    """A second normalizer would disagree about markers and repeated separators."""
    module = _module()
    store = _store(tmp_path)

    assert module.lease(store, "row-a", "holder-a", ["- `./src//new.py` (new)"], 1, 20) == (True, 1)
    waiting, conflict = module.lease(store, "row-b", "holder-b", ["src/new.py"], 2, 20)

    assert waiting is False
    assert conflict["paths"] == ["src/new.py"]
    assert module.check(store, "row-a", "holder-a", 1, ["./src/new.py"]) is True


def test_release_is_fenced_and_frees_the_scope(tmp_path):
    """Releasing by row alone would let a stale holder free another's lease."""
    module = _module()
    store = _store(tmp_path)
    module.lease(store, "row-a", "holder-a", ["src/a.py"], 1, 20)

    assert module.release(store, "row-a", "holder-b", 1) is False
    assert module.release(store, "row-a", "holder-a", 99) is False
    assert module.lease(store, "row-b", "holder-b", ["src/a.py"], 2, 20)[0] is False
    assert module.release(store, "row-a", "holder-a", 1) is True
    assert module.release(store, "row-a", "holder-a", 1) is False
    assert module.lease(store, "row-b", "holder-b", ["src/a.py"], 3, 20) == (True, 2)


def test_renew_preserves_generation_and_cannot_steal_a_stale_lease(tmp_path):
    """Renewing without owner and generation checks would resurrect stale ownership."""
    module = _module()
    store = _store(tmp_path)
    module.lease(store, "row-a", "holder-a", ["src/a.py"], 10, 5)

    assert module.renew(store, "row-a", "holder-a", 99, 11, 10) is False
    assert module.renew(store, "row-a", "holder-a", 1, 12, 10) is True
    waiting, conflict = module.lease(store, "row-b", "holder-b", ["src/a.py"], 21, 5)
    assert waiting is False
    assert conflict["generation"] == 1
    assert conflict["expires_at"] == 22
    assert module.renew(store, "row-a", "holder-a", 1, 22, 10) is False


def test_expire_is_closed_at_the_expiry_instant_and_counts_each_lease(tmp_path):
    """A strict-greater expiry check would keep a dead holder blocking at expiry."""
    module = _module()
    store = _store(tmp_path)
    module.lease(store, "row-a", "holder-a", ["src/a.py"], 10, 5)

    assert module.expire(store, 14) == 0
    assert module.expire(store, 15) == 1
    assert module.expire(store, 15) == 0
    assert module.lease(store, "row-b", "holder-b", ["src/a.py"], 15, 5) == (True, 2)
    assert module.counters(store)["expired"] == 1


def test_acquisition_lazily_expires_a_dead_holder(tmp_path):
    """Requiring a separate sweeper would let dead holders block dispatch forever."""
    module = _module()
    store = _store(tmp_path)
    module.lease(store, "row-a", "holder-a", ["src/a.py"], 10, 5)

    assert module.lease(store, "row-b", "holder-b", ["src/a.py"], 15, 5) == (True, 2)
    assert module.check(store, "row-a", "holder-a", 1, ["src/a.py"]) is False
    assert module.counters(store)["expired"] == 1


def test_check_allows_only_paths_covered_by_the_lease(tmp_path):
    """Checking only the token would authorize edits outside the declared scope."""
    module = _module()
    store = _store(tmp_path)
    module.lease(store, "row-a", "holder-a", ["src/*.py", "README.md"], 1, 20)

    assert module.check(store, "row-a", "holder-a", 1, ["src/pkg/a.py", "README.md"]) is True
    assert module.check(store, "row-a", "holder-a", 1, []) is True
    assert module.check(store, "row-a", "holder-a", 1, ["docs/a.md"]) is False
    assert module.check(store, "row-a", "holder-a", 1, ["src/a.py", "docs/a.md"]) is False
    assert module.counters(store)["collisions_refused"] == 2


def test_landing_with_a_stale_generation_is_refused(tmp_path):
    """Accepting a row and holder without fencing would admit the old landing."""
    module = _module()
    store = _store(tmp_path)
    module.lease(store, "row-a", "holder-a", ["src/a.py"], 1, 20)
    module.release(store, "row-a", "holder-a", 1)
    module.lease(store, "row-a", "holder-a", ["src/a.py"], 2, 20)

    assert module.check(store, "row-a", "holder-a", 1, ["src/a.py"]) is False
    assert module.check(store, "row-a", "holder-a", 2, ["src/a.py"]) is True
    assert module.check(store, "row-b", "holder-a", 2, ["src/a.py"]) is False
    assert module.check(store, "row-a", "holder-b", 2, ["src/a.py"]) is False
    assert module.counters(store)["collisions_refused"] == 3


def test_disjoint_glob_patterns_do_not_block_each_other(tmp_path):
    """Locking a whole directory for every glob would needlessly serialize work."""
    module = _module()
    store = _store(tmp_path)

    assert module.lease(store, "row-a", "holder-a", ["src/a*.py"], 1, 20)[0] is True
    assert module.lease(store, "row-b", "holder-b", ["src/b*.py"], 1, 20)[0] is True


def test_competing_atomic_acquisitions_have_exactly_one_winner(tmp_path):
    """Replacing JSON without locking the read-modify-write would lose one lease."""
    module = _module()
    store = _store(tmp_path)
    barrier = threading.Barrier(2)

    def acquire(row):
        barrier.wait()
        return module.lease(store, row, row, ["src/shared.py"], 10, 20)

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(acquire, ("row-a", "row-b")))

    assert [granted for granted, _detail in results].count(True) == 1
    assert [granted for granted, _detail in results].count(False) == 1
    assert len(json.loads(store.read_text(encoding="utf-8"))["leases"]) == 1
    assert module.counters(store)["granted"] == 1
    assert module.counters(store)["waits"] == 1


def test_failed_atomic_replace_preserves_the_last_valid_store(tmp_path, monkeypatch):
    """Truncating the destination before replacement would destroy live ownership."""
    module = _module()
    store = _store(tmp_path)
    module.lease(store, "row-a", "holder-a", ["src/a.py"], 1, 20)
    before = store.read_bytes()

    def fail_replace(source, destination):
        raise OSError("injected replacement failure")

    monkeypatch.setattr(module.os, "replace", fail_replace)
    with pytest.raises(OSError, match="injected"):
        module.lease(store, "row-b", "holder-b", ["src/b.py"], 2, 20)

    assert store.read_bytes() == before
    assert sorted(path.name for path in tmp_path.iterdir()) == ["leases.json", "leases.json.lock"]


def test_corrupt_store_fails_closed_instead_of_granting_unowned_paths(tmp_path):
    """Tearing or malformed JSON must not look like an empty lease store."""
    module = _module()
    store = _store(tmp_path)
    store.write_text("{not-json", encoding="utf-8")

    with pytest.raises(ValueError, match="lease store"):
        module.lease(store, "row-a", "holder-a", ["src/a.py"], 1, 20)

    assert store.read_text(encoding="utf-8") == "{not-json"
