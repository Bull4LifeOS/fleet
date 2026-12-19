"""K7: dispatch leases a row's paths atomically so colliding work waits, not corrupts.

Two builders handed overlapping files overwrite each other. superleader.scope_lease
gives one of them an atomic, expiring claim on those paths at dispatch; the other
waits. It reuses superleader.files_disjoint.overlaps() for path normalisation
(never a second normalizer) and publishes the lease store with os.replace. Spec:
docs/research/sl-q3.md "Take first" (lines 66-68) with Source 1 (StackEvolve: an
expiring atomic (area, path-glob) claim lease), Source 4 (Kith: a session-fenced
generation token; stale tokens rejected; renewal preserves still-owned locks) and
Source 5 (sea-lite: an overlapping successor waits for the held ticket or expiry
instead of failing or sleep-polling).

Red-first: the two-holder wait and the stale-generation refusal do not exist on
fleet main, where superleader.scope_lease is absent.
"""

import importlib

import pytest


def _lease():
    """Import the new module lazily so the red-first fails inside a test, not at collection."""
    return importlib.import_module("superleader.scope_lease")


@pytest.fixture()
def store(tmp_path):
    """A fresh, empty lease-store path for one test."""
    return tmp_path / "leases.json"


# ------------------------------------------------------- red-first: overlaps wait

def test_two_holders_lease_overlapping_paths_and_the_second_waits(store):
    """The brief's red-first: a colliding dispatch waits instead of editing beside the holder."""
    sl = _lease()
    sl.reset_counters()

    granted, generation = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=60
    )
    assert granted is True
    assert generation == 1

    waited, conflict = sl.lease(
        store, "row-b", "bob", ["superleader/scope_lease.py"], now=101, ttl_s=60
    )
    assert waited is False
    assert conflict["holder"] == "alice"
    assert conflict["row"] == "row-a"

    assert sl.counters()["granted"] == 1
    assert sl.counters()["waits"] == 1


def test_overlapping_glob_tokens_wait(store):
    """Two holders leasing the same glob token collide, as files_disjoint normalises them equal."""
    sl = _lease()
    sl.reset_counters()

    granted, _gen = sl.lease(store, "row-a", "alice", ["superleader/*.py"], now=100, ttl_s=60)
    assert granted is True

    waited, conflict = sl.lease(store, "row-b", "bob", ["superleader/*.py"], now=101, ttl_s=60)
    assert waited is False
    assert conflict["holder"] == "alice"


def test_disjoint_scopes_are_both_granted(store):
    """Only an overlap makes a holder wait; disjoint work dispatches in parallel."""
    sl = _lease()
    sl.reset_counters()

    first, gen_a = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=60
    )
    second, gen_b = sl.lease(
        store, "row-b", "bob", ["superleader/review.py"], now=100, ttl_s=60
    )
    assert (first, second) == (True, True)
    assert gen_a != gen_b
    assert sl.counters()["waits"] == 0
    assert sl.counters()["granted"] == 2


# ------------------------------------------------------- red-first: stale generation

def test_a_landing_by_a_stale_generation_is_refused(store):
    """The brief's red-first: a superseded holder's generation cannot land."""
    sl = _lease()
    sl.reset_counters()

    _, generation = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=60
    )
    assert sl.release(store, "row-a", "alice", generation) is True
    _, newer = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=101, ttl_s=60
    )
    assert newer > generation

    # The old generation is stale: a write it authorises must be refused.
    assert sl.check(store, "row-a", "alice", generation, ["superleader/scope_lease.py"]) is False
    assert sl.check(store, "row-a", "alice", newer, ["superleader/scope_lease.py"]) is True
    assert sl.counters()["refused"] == 1


# ------------------------------------------------------- check: path containment

def test_check_allows_every_path_inside_the_lease(store):
    """A write wholly within the leased scope is authorised."""
    sl = _lease()
    paths = ["superleader/scope_lease.py", "superleader/journal.py"]
    _, generation = sl.lease(store, "row-a", "alice", paths, now=100, ttl_s=60)

    assert sl.check(store, "row-a", "alice", generation, ["superleader/scope_lease.py"]) is True
    assert sl.check(store, "row-a", "alice", generation, paths) is True


def test_check_refuses_a_path_outside_the_lease(store):
    """Editing a file the row never leased is a collision, refused at the write."""
    sl = _lease()
    sl.reset_counters()
    _, generation = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=60
    )

    assert sl.check(store, "row-a", "alice", generation, ["superleader/review.py"]) is False
    assert sl.counters()["refused"] == 1


def test_check_refuses_when_no_lease_exists(store):
    """An unleased row has no generation to authorise a write with."""
    sl = _lease()
    sl.reset_counters()

    assert sl.check(store, "row-a", "alice", 1, ["superleader/scope_lease.py"]) is False
    assert sl.counters()["refused"] == 1


# ------------------------------------------------------- renew

def test_renew_extends_a_live_lease_and_preserves_ownership(store):
    """Renewal keeps a still-working holder's scope past the original expiry."""
    sl = _lease()
    # Original scope dies at 110; renewal at 105 pushes it to 115.
    _, generation = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=10
    )
    assert sl.renew(store, "row-a", "alice", generation, now=105, ttl_s=10) is True

    # At 112 the scope would have expired unrenewed, so a colliding holder must still wait.
    waited, _conflict = sl.lease(
        store, "row-b", "bob", ["superleader/scope_lease.py"], now=112, ttl_s=60
    )
    assert waited is False


def test_renew_refuses_a_stale_generation_and_a_dead_lease(store):
    """Only the current holder of a live lease may renew; a dead holder re-leases."""
    sl = _lease()
    _, generation = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=10
    )

    assert sl.renew(store, "row-a", "alice", generation + 5, now=105, ttl_s=10) is False
    assert sl.renew(store, "row-a", "bob", generation, now=105, ttl_s=10) is False
    # Past expiry the lease is dead: renewal fails even for its owner.
    assert sl.renew(store, "row-a", "alice", generation, now=200, ttl_s=10) is False


# ------------------------------------------------------- release

def test_release_frees_the_scope_for_the_next_holder(store):
    """Releasing lets the next dispatch of the same paths proceed."""
    sl = _lease()
    _, gen_a = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=60
    )
    assert sl.release(store, "row-a", "alice", gen_a) is True

    granted, gen_b = sl.lease(
        store, "row-b", "bob", ["superleader/scope_lease.py"], now=101, ttl_s=60
    )
    assert granted is True
    # Releasing twice, or by the wrong generation, refuses.
    assert sl.release(store, "row-a", "alice", gen_a) is False
    assert sl.release(store, "row-b", "bob", gen_a) is False
    assert sl.release(store, "row-b", "bob", gen_b) is True


# ------------------------------------------------------- expire

def test_expire_reclaims_dead_holders_and_counts_them(store):
    """A holder that never renewed is reclaimed so its scope can be re-dispatched."""
    sl = _lease()
    sl.reset_counters()
    sl.lease(store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=10)  # dies at 110
    sl.lease(store, "row-b", "bob", ["superleader/review.py"], now=100, ttl_s=100)        # dies at 200

    removed = sl.expire(store, now=150)
    assert removed == 1
    assert sl.counters()["expired"] == 1

    # Alice's scope is free; Bob's is untouched.
    granted, _gen = sl.lease(
        store, "row-c", "carol", ["superleader/scope_lease.py"], now=151, ttl_s=60
    )
    assert granted is True
    blocked, _conflict = sl.lease(
        store, "row-d", "dave", ["superleader/review.py"], now=151, ttl_s=60
    )
    assert blocked is False


# ------------------------------------------------------- store + counters plumbing

def test_the_store_is_one_json_file_holding_the_live_leases(store):
    """The durable claim is a single JSON document a crash cannot leave half-written."""
    import json
    sl = _lease()
    sl.lease(store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=60)

    data = json.loads(store.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    assert len(data["leases"]) == 1
    lease = data["leases"][0]
    assert lease["row"] == "row-a"
    assert lease["holder"] == "alice"
    assert lease["expires_at"] == 160


def test_counters_snapshot_is_independent_and_reset_starts_a_new_window(store):
    """A mutable snapshot or missing zero would corrupt the exposed measure."""
    sl = _lease()
    sl.reset_counters()
    expected = {"granted": 0, "waits": 0, "refused": 0, "expired": 0}
    assert sl.counters() == expected

    snapshot = sl.counters()
    snapshot["granted"] = 99
    assert sl.counters()["granted"] == 0

    sl.lease(store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=60)
    assert sl.counters()["granted"] == 1
    sl.reset_counters()
    assert sl.counters() == expected


def test_generations_are_a_monotonic_fencing_token(store):
    """Each grant mints a higher token so a superseded holder is detectably stale."""
    sl = _lease()
    _, gen_a = sl.lease(
        store, "row-a", "alice", ["superleader/scope_lease.py"], now=100, ttl_s=60
    )
    _, gen_b = sl.lease(
        store, "row-b", "bob", ["superleader/review.py"], now=100, ttl_s=60
    )
    sl.release(store, "row-a", "alice", gen_a)
    _, gen_c = sl.lease(
        store, "row-c", "carol", ["superleader/scope_lease.py"], now=101, ttl_s=60
    )
    assert gen_b > gen_a
    assert gen_c > gen_b
