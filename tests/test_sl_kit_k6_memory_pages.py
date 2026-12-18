"""STUDY note and behavior tests for K6 MEMORY-PAGES.

ASKS: Add only superleader/memory_pages.py and this test. Build one-owner
memory pages, source-linked candidate edits, three claim states with positive
and negative receipts, gated promote(edit), visible contradictions, and a
measure. Prove missing-source refusal red-first and keep the whole suite green.

BEST: docs/research/sl-q5.md:80-82 requires verification-gated per-agent
consolidation with immutable evidence. fleet_diff.py is the nearby pure-dict
precedent; ledger.py supplies validation conventions, but persistence is not
requested. Repository search found no memory-page/receipt module to extend.

DATA: sl-q5.md:19-22 specifies single-writer pages; :37-40 hypotheses and
non-destructive corrections; :46-49 held-out promotion; :55-58 positive and
negative provenance; :73-76 verbatim temporal evidence. Both deliverables were
absent. The pre-existing opencode.json change is outside this row.

PLAN: Write real behavior tests and capture the absent-module red; implement
the smallest complete in-memory API; test ownership, receipt validation,
states, both promotion gates, contradiction visibility, immutable evidence,
counters, and defensive copies; run independent checks and the full suite;
inspect the diff and commit only the two allowed files.

DONE-10/10: missing source fails before implementation and passes after with
both summaries quoted; every public behavior has a test; contradictions retain
both claims and cross-link receipts; failed gates cannot mutate pages; the
module docstring cites its research/source mechanism and counters; python3 -m
pytest -q passes; independent checker and diff review find no gap; final diff
contains only the two named files. CHECK: python3 -m pytest -q. EXPECT: passed.

DECIDED: use an in-memory MemoryPages store with injected source and held-out
callables, because the brief requires promotion gating but no persistence or
network layer. The row forbids GATES.md, so this note is the acceptance ledger.
"""

import copy

import pytest

try:
    from superleader import memory_pages
except ImportError:  # Keeps the red-first run a test failure, not a collection error.
    memory_pages = None


def _module():
    assert memory_pages is not None, "K6 memory_pages module must exist"
    return memory_pages


def _receipt(text="The deploy is still running.", **changes):
    receipt = {
        "file": "transcript.txt",
        "start_line": 4,
        "end_line": 6,
        "text": text,
        "observed_at": "2026-12-18T05:00:00Z",
    }
    receipt.update(changes)
    return receipt


def _store(source_result=True, held_out_result=True):
    module = _module()
    return module.MemoryPages(
        source_check=lambda receipt: source_result,
        held_out_check=lambda edit: held_out_result,
    )


def _propose(store, text="The deploy is running.", **changes):
    options = {
        "page_id": "agent-page",
        "owner": "owner-a",
        "text": text,
        "source": _receipt(),
    }
    options.update(changes)
    return store.propose(**options)


def test_edit_without_source_receipt_is_refused():
    store = _store()
    store.create_page("agent-page", "owner-a")

    with pytest.raises(ValueError, match="source"):
        _propose(store, source=None)

    assert store.page("agent-page")["claims"] == []
    assert store.counters["missing_source_refusals"] == 1


def test_edit_with_omitted_source_receipt_is_also_refused():
    store = _store()
    store.create_page("agent-page", "owner-a")

    with pytest.raises(ValueError, match="source"):
        store.propose(page_id="agent-page", owner="owner-a", text="Unsupported claim")

    assert store.counters["missing_source_refusals"] == 1


def test_page_has_one_owner_and_rejects_cross_owner_writes():
    store = _store()
    created = store.create_page("agent-page", "owner-a")
    assert created == {"id": "agent-page", "owner": "owner-a", "claims": []}

    with pytest.raises(ValueError, match="owner"):
        store.create_page("agent-page", "owner-b")
    with pytest.raises(ValueError, match="owner"):
        _propose(store, owner="owner-b")

    assert store.page("agent-page")["owner"] == "owner-a"
    assert store.page("agent-page")["claims"] == []
    assert store.counters["ownership_refusals"] == 2


def test_promote_passes_source_and_held_out_checks_and_preserves_status():
    seen_sources = []
    seen_edits = []
    module = _module()
    store = module.MemoryPages(
        source_check=lambda source: seen_sources.append(source) or True,
        held_out_check=lambda edit: seen_edits.append(edit) or True,
    )
    store.create_page("agent-page", "owner-a")
    edit = _propose(store, status="confirmed")

    claim = store.promote(edit)

    assert claim["text"] == "The deploy is running."
    assert claim["status"] == "confirmed"
    assert claim["supporting_receipts"] == [_receipt()]
    assert claim["contradicting_receipts"] == []
    assert seen_sources == [_receipt()]
    assert seen_edits[0]["id"] == edit["id"]
    assert store.page("agent-page")["claims"] == [claim]
    assert store.counters["promoted_edits"] == 1


@pytest.mark.parametrize("status", ["confirmed", "hypothesis"])
def test_claim_states_survive_promotion(status):
    store = _store()
    store.create_page("agent-page", "owner-a")
    claim = store.promote(_propose(store, status=status))
    assert claim["status"] == status


def test_transcript_receipt_and_verbatim_temporal_evidence_are_retained():
    store = _store()
    store.create_page("agent-page", "owner-a")
    receipt = {
        "transcript_id": "transcript-7",
        "span": "messages 8-9",
        "text": "I am working on the migration.",
        "observed_at": "2026-12-18T05:01:00Z",
    }

    claim = store.promote(_propose(store, source=receipt))

    assert claim["supporting_receipts"] == [receipt]
    assert claim["supporting_receipts"][0]["text"] == "I am working on the migration."


@pytest.mark.parametrize(
    "source",
    [
        {},
        {"file": "notes.txt", "start_line": 2, "text": "missing end"},
        {"file": "notes.txt", "start_line": 3, "end_line": 2, "text": "reversed"},
        {"transcript_id": "", "text": "missing id"},
        {"file": "notes.txt", "start_line": 1, "end_line": 2},
        _receipt(text="  \n  "),
    ],
)
def test_malformed_or_evidence_free_receipts_are_refused(source):
    store = _store()
    store.create_page("agent-page", "owner-a")
    with pytest.raises(ValueError, match="source|evidence"):
        _propose(store, source=source)
    assert store.page("agent-page")["claims"] == []


def test_unknown_claim_state_is_refused():
    store = _store()
    store.create_page("agent-page", "owner-a")
    with pytest.raises(ValueError, match="status"):
        _propose(store, status="certain")
    assert store.page("agent-page")["claims"] == []


def test_failed_or_missing_source_check_cannot_promote():
    for store in (_store(source_result=False), _module().MemoryPages(held_out_check=lambda edit: True)):
        store.create_page("agent-page", "owner-a")
        edit = _propose(store)
        before = copy.deepcopy(edit)

        with pytest.raises(ValueError, match="source check"):
            store.promote(edit)

        assert store.page("agent-page")["claims"] == []
        assert edit == before
        assert store.counters["source_check_refusals"] == 1


def test_failed_or_missing_held_out_check_cannot_promote():
    for store in (_store(held_out_result=False), _module().MemoryPages(source_check=lambda source: True)):
        store.create_page("agent-page", "owner-a")
        edit = _propose(store)

        with pytest.raises(ValueError, match="held-out check"):
            store.promote(edit)

        assert store.page("agent-page")["claims"] == []
        assert store.counters["held_out_refusals"] == 1


def test_contradiction_keeps_both_claims_and_cross_links_receipts():
    store = _store()
    store.create_page("agent-page", "owner-a")
    first_receipt = _receipt(text="The worker is active.")
    first = store.promote(_propose(store, text="The worker is active.", source=first_receipt, status="confirmed"))
    second_receipt = _receipt(text="The worker stopped at 05:10Z.", start_line=9, end_line=9)
    second_edit = _propose(
        store,
        text="The worker is stopped.",
        source=second_receipt,
        contradicts=first["id"],
    )

    second = store.promote(second_edit)
    claims = {claim["id"]: claim for claim in store.page("agent-page")["claims"]}

    assert len(claims) == 2
    assert claims[first["id"]]["text"] == "The worker is active."
    assert claims[second["id"]]["text"] == "The worker is stopped."
    assert claims[first["id"]]["status"] == "contradicted"
    assert claims[second["id"]]["status"] == "contradicted"
    assert claims[first["id"]]["supporting_receipts"] == [first_receipt]
    assert claims[first["id"]]["contradicting_receipts"] == [second_receipt]
    assert claims[second["id"]]["supporting_receipts"] == [second_receipt]
    assert claims[second["id"]]["contradicting_receipts"] == [first_receipt]
    assert store.counters["contradictions"] == 1


def test_returned_edits_and_pages_cannot_mutate_canonical_receipts():
    seen = []
    module = _module()
    store = module.MemoryPages(
        source_check=lambda source: seen.append(copy.deepcopy(source)) or True,
        held_out_check=lambda edit: True,
    )
    store.create_page("agent-page", "owner-a")
    edit = _propose(store)
    edit["source"]["text"] = "caller changed the evidence"
    edit["claim"]["text"] = "caller changed the claim"

    claim = store.promote(edit)
    page = store.page("agent-page")
    page["claims"][0]["supporting_receipts"][0]["text"] = "reader changed it"
    counters = store.counters
    counters["promoted_edits"] = 999

    assert seen[0]["text"] == "The deploy is still running."
    assert claim["text"] == "The deploy is running."
    assert store.page("agent-page")["claims"][0]["supporting_receipts"][0]["text"] == "The deploy is still running."
    assert store.counters["promoted_edits"] == 1
