"""STUDY note, acceptance ledger, and behavior tests for SL-KIT r1 K1.

ASKS: Add only superleader/journal.py, this test, and an opt-in claim hook in
superleader/agent_run.py. Keep append-only JSONL claim, compaction, handoff and
result state; fence stale generations; reconcile a resumed holder; prove the
stale-holder case red on main and green after; keep the whole suite green.

BEST: docs/research/sl-q1.md:100-104 combines durable typed transfer records,
exact branch/head state, and fenced leases from Sources 2, 4 and 5. Source 5's
measured mechanism is refusing an obsolete worker's write. ledger.py supplies
JSONL conventions and scope_lease.py a stable sidecar lock; neither is a
row-state journal, so this module extends rather than duplicates them.

DATA: At origin/main ce620aa7, both K1 deliverables were absent and
agent_run.py:134 claimed without a lease. The disallowed studies file was
absent from the worktree and HEAD. A prior remote draft had no lock around its
read-modify-append claim, so it could not prove unique concurrent generations.
The pre-existing opencode.json modification is outside this row.

PLAN: Write real tests first and capture the absent-module red; implement the
smallest complete locked JSONL store and opt-in agent claim hook; run focused,
integration, independent and full-suite checks; inspect the final diff and
commit only the three allowed files.

DONE-10/10: G1 stale-holder append fails on main and passes after, with both
pytest summaries recorded. G2 every public behavior has a real test and
concurrent claims have unique generations. G3 stale appends add no entry;
reconcile returns stop/re-read/proceed as appropriate; no journal path leaves
existing behavior unchanged. G4 the module docstring cites its research/source
and Journal.refused measure and stays about 300 lines or less. G5 CHECK:
python3 -m pytest -q EXPECT: passed. G6 the committed diff contains only the
three allowed files. The row forbids GATES.md, so this note is the ledger.

DECIDED: The STUDY and gates live here because CHANGE ONLY forbids a studies
file or GATES.md. Tests use real temporary files and no process or network.
"""

from concurrent.futures import ThreadPoolExecutor
import json
from threading import Barrier
from types import SimpleNamespace

import pytest

from superleader import agent_registry, agent_run

try:
    from superleader import journal
except ImportError:  # Keep the red-first run a test failure, not a collection error.
    journal = None


def _module():
    """Return the implemented module or fail for its absence on main."""
    assert journal is not None, "K1 journal module must exist"
    return journal


def _journal(path):
    """Build the real file-backed journal under test."""
    return _module().Journal(path)


class FakeBoard:
    """A tiny board recording claims, notes, and the row it serves."""

    def __init__(self, rows=None):
        self.rows = rows or {}
        self.claimed = []
        self.notes = []

    def claim(self, row_id):
        self.claimed.append(row_id)
        row = dict(self.rows[row_id])
        row["status"] = "claimed"
        return row

    def row(self, row_id):
        return dict(self.rows[row_id])

    def note(self, row_id, text):
        self.notes.append((row_id, text))
        return dict(self.rows[row_id])


def _row():
    return {"id": "r1", "title": "Fix the failing test", "body": "Run the tests first."}


def _fake_run(monkeypatch, status="done"):
    """Replace only process execution; board and journal side effects stay real."""
    def run(name, target, **kwargs):
        return SimpleNamespace(status=status, returncode=0, stdout="", stderr="")

    monkeypatch.setattr(agent_registry, "run", run)


def test_claim_returns_monotonic_generations_per_row(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")

    assert j.claim("r1", "holder-a") == 1
    assert j.claim("r1", "holder-b") == 2
    assert j.claim("r2", "holder-a") == 1


def test_concurrent_claims_never_share_a_generation(tmp_path):
    path = tmp_path / "journal.jsonl"
    holders = ["holder-%02d" % number for number in range(12)]
    start = Barrier(len(holders))

    def take(holder):
        start.wait()
        return _journal(path).claim("r1", holder)

    with ThreadPoolExecutor(max_workers=len(holders)) as pool:
        generations = list(pool.map(take, holders))

    assert sorted(generations) == list(range(1, len(holders) + 1))
    recorded = [entry["generation"] for entry in _module().entries(path, "r1")]
    assert sorted(recorded) == list(range(1, len(holders) + 1))


def test_a_claim_entry_records_every_boundary_field(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")

    j.claim(
        "r1", "holder-a", branch="burst/r1", head_sha="abc123",
        evidence={"check": "1 passed"}, obligations=["open FIX x"],
    )

    entry = j.entries("r1")[0]
    assert entry["kind"] == "claim"
    assert entry["row"] == "r1"
    assert entry["holder"] == "holder-a"
    assert entry["generation"] == 1
    assert entry["branch"] == "burst/r1"
    assert entry["head_sha"] == "abc123"
    assert entry["evidence"] == {"check": "1 passed"}
    assert entry["obligations"] == ["open FIX x"]
    assert entry["effect"] == "in_flight"


def test_a_stale_holders_append_is_refused(tmp_path):
    # Removing the generation comparison must make this red-first case fail.
    path = tmp_path / "journal.jsonl"
    j = _journal(path)
    j.claim("r1", "holder-a")
    j.claim("r1", "holder-b")

    with pytest.raises(_module().StaleGeneration):
        j.append("r1", "holder-a", 1, "result", evidence="lost response")

    assert j.refused == 1
    assert len(path.read_text(encoding="utf-8").strip().splitlines()) == 2


def test_appends_at_the_newest_generation_cover_all_boundary_kinds(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a")

    j.append("r1", "holder-a", 1, "compaction", evidence="state saved")
    j.append("r1", "holder-a", 1, "handoff", obligations=["fix"])
    j.append("r1", "holder-a", 1, "result", effect="committed", evidence="READY posted")

    assert [entry["kind"] for entry in j.entries("r1")] == [
        "claim", "compaction", "handoff", "result",
    ]
    assert all(entry["generation"] == 1 for entry in j.entries("r1"))
    assert j.refused == 0


def test_journal_persists_process_identity_at_every_boundary(tmp_path):
    # Dropping process from any _record boundary must fail this exact identity check.
    path = tmp_path / "journal.jsonl"
    module = _module()
    process = {"pid": 41, "started_at": 1000, "cmdline": "agent r1"}

    generation = module.claim(path, "r1", "holder-a", process=process)
    for kind in ("compaction", "handoff", "result"):
        module.append(path, "r1", "holder-a", generation, kind, process=process)

    recorded = module.entries(path, "r1")
    assert [entry["kind"] for entry in recorded] == [
        "claim", "compaction", "handoff", "result",
    ]
    assert [entry["generation"] for entry in recorded] == [1, 1, 1, 1]
    assert [entry["process"] for entry in recorded] == [process, process, process, process]


def test_reconcile_requires_the_same_live_process(tmp_path):
    # Omitting the live-process comparison must let each changed identity proceed.
    path = tmp_path / "journal.jsonl"
    module = _module()
    process = {"pid": 41, "started_at": 1000, "cmdline": "agent r1"}
    path.write_text(json.dumps({
        "kind": "claim", "row": "r1", "holder": "holder-a", "generation": 1,
        "head_sha": "aaa", "effect": "in_flight", "process": process,
    }) + "\n", encoding="utf-8")

    verdict = module.reconcile(
        path, "r1", "aaa", {"holder-a": 1},
        live_processes={"holder-a": dict(process)},
    )
    assert verdict["action"] == "proceed"

    j = _journal(path)
    missing = j.reconcile(
        "r1", "aaa", {"holder-a": 1}, live_processes={},
    )
    assert missing["action"] == "re-read"
    assert "holder-a" in missing["why"]

    for field, changed_value in (("pid", 42), ("started_at", 1001), ("cmdline", "agent r2")):
        changed = dict(process)
        changed[field] = changed_value
        verdict = j.reconcile(
            "r1", "aaa", {"holder-a": 1},
            live_processes={"holder-a": changed},
        )
        assert verdict["action"] == "re-read", field
        assert "holder-a" in verdict["why"], field

    legacy = _journal(tmp_path / "legacy.jsonl")
    legacy.claim("legacy", "holder-a", head_sha="aaa")
    verdict = legacy.reconcile(
        "legacy", "aaa", {"holder-a": 1},
        live_processes={"holder-a": {"pid": 99, "started_at": 1, "cmdline": "other"}},
    )
    assert verdict["action"] == "proceed"


def test_generic_append_cannot_bypass_the_claim_generation_counter(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a")

    with pytest.raises(ValueError, match="claim"):
        j.append("r1", "holder-b", 1, "claim")

    assert [(entry["holder"], entry["generation"]) for entry in j.entries("r1")] == [
        ("holder-a", 1),
    ]


def test_reconcile_stops_a_holder_whose_generation_is_stale(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a", head_sha="aaa")
    j.claim("r1", "holder-b", head_sha="aaa")

    verdict = j.reconcile("r1", "aaa", {"holder-a": 1, "holder-b": 2})

    assert verdict["action"] == "stop"
    assert verdict["stale"] == ["holder-a"]
    assert verdict["generation"] == 2


def test_reconcile_derives_stale_generations_for_bare_live_holder_names(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a", head_sha="aaa")
    j.claim("r1", "holder-b", head_sha="aaa")

    verdict = j.reconcile("r1", "aaa", ["holder-a", "holder-b"])

    assert verdict["action"] == "stop"
    assert verdict["stale"] == ["holder-a"]


def test_reconcile_asks_reread_when_the_head_moved(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a", head_sha="aaa")

    verdict = j.reconcile("r1", "bbb", {"holder-a": 1})

    assert verdict["action"] == "re-read"
    assert "head" in verdict["why"]


def test_reconcile_uses_the_latest_recorded_head_after_a_headless_boundary(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a", head_sha="aaa")
    j.append("r1", "holder-a", 1, "compaction", evidence="state saved")

    verdict = j.reconcile("r1", "bbb", {"holder-a": 1})

    assert verdict["action"] == "re-read"
    assert "head" in verdict["why"]


def test_reconcile_uses_the_latest_recorded_head_across_headless_claims(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a", head_sha="aaa")
    j.claim("r1", "holder-b")

    verdict = j.reconcile("r1", "bbb", {"holder-b": 2})

    assert verdict["action"] == "re-read"
    assert "head" in verdict["why"]


def test_reconcile_proceeds_for_a_current_holder_on_an_unmoved_head(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a", head_sha="aaa")

    verdict = j.reconcile("r1", "aaa", {"holder-a": 1})

    assert verdict["action"] == "proceed"


def test_reconcile_asks_reread_for_a_generation_ahead_of_the_record(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a", head_sha="aaa")

    verdict = j.reconcile("r1", "aaa", {"holder-a": 2})

    assert verdict["action"] == "re-read"


def test_reconcile_stops_when_the_newest_effect_is_committed(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a", head_sha="aaa")
    j.append("r1", "holder-a", 1, "result", effect="committed")

    verdict = j.reconcile("r1", "aaa", {"holder-a": 1})

    assert verdict["action"] == "stop"
    assert "committed" in verdict["why"]


def test_reconcile_stops_on_a_row_with_no_recorded_claim(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")

    verdict = j.reconcile("r1", "aaa", {"holder-a": 1})

    assert verdict["action"] == "stop"
    assert verdict["generation"] == 0


def test_reconcile_stops_when_entries_exist_without_a_claim(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.append("r1", "holder-a", 1, "result", evidence="unleased write")

    verdict = j.reconcile("r1", "aaa", {"holder-a": 1})

    assert verdict["action"] == "stop"
    assert "no claim" in verdict["why"]


def test_a_broken_line_is_skipped_without_lowering_the_generation(tmp_path):
    path = tmp_path / "journal.jsonl"
    j = _journal(path)
    j.claim("r1", "holder-a")
    with path.open("a", encoding="utf-8") as handle:
        handle.write("{not json\n")

    assert j.claim("r1", "holder-b") == 2
    assert len(j.entries("r1")) == 2


@pytest.mark.parametrize(
    "field,value",
    [("kind", "not-a-kind"), ("effect", "not-an-effect"), ("generation", 0)],
)
def test_invalid_append_fields_are_refused_without_a_write(tmp_path, field, value):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a")
    options = {"kind": "result", "effect": "committed", "generation": 1}
    options[field] = value

    with pytest.raises(ValueError):
        j.append(
            "r1", "holder-a", options.pop("generation"), options.pop("kind"),
            **options,
        )

    assert len(j.entries("r1")) == 1


def test_unserializable_state_cannot_leave_a_partial_json_line(tmp_path):
    path = tmp_path / "journal.jsonl"
    j = _journal(path)
    j.claim("r1", "holder-a")
    before = path.read_bytes()

    with pytest.raises(TypeError):
        j.append("r1", "holder-a", 1, "result", evidence=object())

    assert path.read_bytes() == before


def test_module_level_functions_share_the_same_file(tmp_path):
    path = tmp_path / "journal.jsonl"
    module = _module()

    generation = module.claim(path, "r1", "holder-a", head_sha="aaa")
    module.append(path, "r1", "holder-a", generation, "handoff", obligations=["fix"])

    assert generation == 1
    assert [entry["kind"] for entry in module.entries(path, "r1")] == ["claim", "handoff"]
    assert module.reconcile(path, "r1", "aaa", {"holder-a": 1})["action"] == "proceed"


def test_the_refusal_counter_counts_every_fence_rejection(tmp_path):
    j = _journal(tmp_path / "journal.jsonl")
    j.claim("r1", "holder-a")
    j.claim("r1", "holder-b")
    j.claim("r1", "holder-c")

    for stale_generation in (1, 2):
        with pytest.raises(_module().StaleGeneration):
            j.append("r1", "holder-a", stale_generation, "result")

    assert j.refused == 2


def test_journal_path_wires_generations_into_the_agent_claim_path(monkeypatch, tmp_path):
    board = FakeBoard({"r1": _row()})
    _fake_run(monkeypatch, status="done")
    path = tmp_path / "journal.jsonl"

    agent_run.run_row(
        board, "r1", "opencode", timeout=5, journal=path,
        branch="burst/r1", sha="abcdef123456",
    )
    agent_run.run_row(board, "r1", "opencode", timeout=5, journal=path)

    entries = _module().entries(path, "r1")
    assert [entry["generation"] for entry in entries] == [1, 2]
    assert [entry["holder"] for entry in entries] == ["opencode", "opencode"]
    assert entries[0]["branch"] == "burst/r1"
    assert entries[0]["head_sha"] == "abcdef123456"
    assert board.claimed == ["r1", "r1"]


def test_no_journal_path_preserves_the_existing_agent_run_behavior(monkeypatch, tmp_path):
    board = FakeBoard({"r1": _row()})
    _fake_run(monkeypatch, status="done")

    agent_run.run_row(board, "r1", "opencode", timeout=5)

    assert board.claimed == ["r1"]
    assert board.notes == [("r1", "READY")]
    assert list(tmp_path.iterdir()) == []


def test_a_journal_instance_is_accepted_as_well_as_a_path(monkeypatch, tmp_path):
    board = FakeBoard({"r1": _row()})
    _fake_run(monkeypatch, status="done")
    j = _journal(tmp_path / "journal.jsonl")

    agent_run.run_row(board, "r1", "opencode", timeout=5, journal=j)

    assert j.entries("r1")[0]["generation"] == 1


def test_a_refused_board_claim_writes_no_journal_entry(monkeypatch, tmp_path):
    board = FakeBoard({"r1": _row()})

    def refuse(row_id):
        raise RuntimeError("row already claimed")

    board.claim = refuse
    _fake_run(monkeypatch, status="done")
    path = tmp_path / "journal.jsonl"

    with pytest.raises(RuntimeError):
        agent_run.run_row(board, "r1", "opencode", timeout=5, journal=path)

    assert not path.exists()
