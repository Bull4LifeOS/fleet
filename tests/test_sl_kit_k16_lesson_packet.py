"""STUDY note and behavior tests for K16 LESSON-PACKET.

ASKS: Add only superleader/lesson_packet.py and this test file. Project confirmed,
applicable, fresh claims from named MemoryPages into one runner's read-only packet;
keep newest lessons first within lesson/text budgets; render them as untrusted
advisory lines with claim ids; expose every requested counter; never write memory.

BEST: docs/research/sl-q20.md:146-150 takes first a supervisor-brokered,
read-only packet. S-Code (arXiv:2612.07455) supplies scoped, expiring, advisory
lessons and BECOS (arXiv:2611.40983) compact source/status evidence packets.
MemoryPages.page() is already the defensive read boundary, so extend that read
path rather than build another store or change agent_prompt.py.

DATA: superleader/memory_pages.py:103-108 returns defensive page copies and
:139-154 gives claims status plus supporting receipts; :28-59 preserves receipt
metadata without interpreting it. Repository searches found no lesson-packet or
equivalent renderer. The pre-existing opencode.json modification is outside this
row. The row forbids GATES.md, so this note is the acceptance ledger.

PLAN: Capture an absent-module red with the brief's confirmed/contradicted/expired
case before implementation. Add focused tests for provenance, expiry, applicability,
ordering, both caps, rendering, counters, and non-mutation; implement the smallest
pure-stdlib projection over page(); rerun focused and full suites; obtain independent
check and diff review; inspect the final diff and commit only the two allowed files.

DONE-10/10: the red-first case fails on fleet main and passes after with both pytest
summary lines recorded here; packet() returns exactly the confirmed, unexpired,
applicable lessons with all seven fields in newest-first order and enforces both
caps without truncating a lesson; render() uses the exact advisory heading and one
claim-id line per lesson; all six counters and reset have tests; memory and row data
stay unchanged; the module docstring cites research, sources, and counters; no network
or dependency is added; python3 -m pytest -q passes; independent checker and diff
review find no gap. CHECK: python3 -m pytest -q. EXPECT: passed.

DECIDED: return a fresh ordinary list of fresh dictionaries because the requested
packet is data and MemoryPages establishes defensive-copy, not frozen-object,
semantics. Read observed_at/expires_at/applies_to from the first supporting receipt;
treat a present empty applies_to list as applicable to no row. Count every eligible
lesson omitted after either budget as over_cap. The caps are the brief's local
transport limits, not research-derived optima.

RED-FIRST: on fleet main ce620aa7 before the module existed, the focused command
printed "10 failed in 0.19s"; after the implementation it printed
"10 passed in 0.08s". The failing case is the required confirmed/contradicted/
expired page, not an import-time skip or a weakened assertion.
"""

import copy

from superleader.memory_pages import MemoryPages

try:
    from superleader import lesson_packet
except ImportError:  # Keep the red-first run a test failure, not a collection error.
    lesson_packet = None


NOW = "2026-12-18T12:00:00Z"
HEADING = "LESSONS (advisory, from the fleet's memory; check them against the code before you act)"


def _module():
    assert lesson_packet is not None, "K16 lesson_packet module must exist"
    return lesson_packet


def _receipt(**changes):
    receipt = {
        "file": "checks/result.txt",
        "start_line": 3,
        "end_line": 4,
        "text": "The same check passed after the repair.",
        "observed_at": "2026-12-18T10:00:00Z",
    }
    receipt.update(changes)
    return receipt


def _store():
    store = MemoryPages(source_check=lambda receipt: True, held_out_check=lambda edit: True)
    store.create_page("agent-page", "owner-a")
    return store


def _claim(store, text, status="confirmed", source=None):
    edit = store.propose(
        "agent-page",
        "owner-a",
        text,
        source=source or _receipt(),
        status=status,
    )
    return store.promote(edit)


def test_red_first_only_confirmed_unexpired_claim_reaches_runner():
    """Including contradicted or expired claims would spread stale memory."""
    module = _module()
    module.reset_counters()
    store = _store()
    source = _receipt(observed_at="2026-12-18T11:00:00Z", expires_at="2026-12-18T13:00:00Z")
    confirmed = _claim(store, "Keep the source check.", source=source)
    _claim(store, "A contradicted claim.", status="contradicted")
    _claim(store, "An expired claim.", source=_receipt(expires_at=NOW))

    result = module.packet(store, ["agent-page"], {"id": "row-1", "area": "runner"}, NOW)

    assert result == [{
        "claim_id": confirmed["id"],
        "page_id": "agent-page",
        "text": "Keep the source check.",
        "status": "confirmed",
        "source": source,
        "observed_at": "2026-12-18T11:00:00Z",
        "expires_at": "2026-12-18T13:00:00Z",
    }]
    assert module.render(result) == HEADING + "\n- %s: Keep the source check." % confirmed["id"]


def test_applicability_matches_either_area_or_row_id_and_unscoped_is_global():
    """Ignoring scope would send a near-miss repair to the wrong row."""
    module = _module()
    module.reset_counters()
    store = _store()
    _claim(store, "Area match", source=_receipt(applies_to=["runner"]))
    _claim(store, "Row match", source=_receipt(applies_to=["row-1"]))
    _claim(store, "Other row only", source=_receipt(applies_to=["other"]))
    _claim(store, "Global lesson")

    result = module.packet(store, ["agent-page"], {"id": "row-1", "area": "runner"}, NOW)

    assert {lesson["text"] for lesson in result} == {"Area match", "Row match", "Global lesson"}
    assert module.counters["not_applicable"] == 1


def test_empty_applicability_list_matches_no_row():
    """Treating an empty scope as global would broaden a lesson without evidence."""
    module = _module()
    module.reset_counters()
    store = _store()
    _claim(store, "Scoped to nobody", source=_receipt(applies_to=[]))

    assert module.packet(store, ["agent-page"], {"id": "row-1", "area": "runner"}, NOW) == []
    assert module.counters["not_applicable"] == 1


def test_newest_observed_claims_come_first_across_named_pages():
    """Failing to sort would hide the freshest evidence behind older claims."""
    module = _module()
    module.reset_counters()
    store = _store()
    store.create_page("second-page", "owner-a")
    _claim(store, "Oldest", source=_receipt(observed_at="2026-12-18T09:00:00Z"))
    _claim(store, "Newest", source=_receipt(observed_at="2026-12-18T11:00:00Z"))
    edit = store.propose(
        "second-page", "owner-a", "Middle",
        source=_receipt(observed_at="2026-12-18T10:00:00Z"), status="confirmed",
    )
    store.promote(edit)

    result = module.packet(store, ["agent-page", "second-page"], {"id": "row-1"}, NOW)

    assert [lesson["text"] for lesson in result] == ["Newest", "Middle", "Oldest"]
    assert [lesson["page_id"] for lesson in result] == ["agent-page", "second-page", "agent-page"]


def test_lesson_cap_stops_output_and_counts_every_eligible_remainder():
    """Silently dropping the remainder without a counter would hide retrieval loss."""
    module = _module()
    module.reset_counters()
    store = _store()
    for text, hour in (("Oldest", "09"), ("Newest", "11"), ("Middle", "10")):
        _claim(store, text, source=_receipt(observed_at="2026-12-18T%s:00:00Z" % hour))

    result = module.packet(store, ["agent-page"], {"id": "row-1"}, NOW, max_lessons=2)

    assert [lesson["text"] for lesson in result] == ["Newest", "Middle"]
    assert module.counters["lessons_sent"] == 2
    assert module.counters["over_cap"] == 1


def test_character_cap_stops_at_a_whole_lesson_boundary():
    """Splitting text or skipping an oversized head would corrupt or reorder advice."""
    module = _module()
    module.reset_counters()
    store = _store()
    _claim(store, "aa", source=_receipt(observed_at="2026-12-18T11:00:00Z"))
    _claim(store, "bbbb", source=_receipt(observed_at="2026-12-18T10:00:00Z"))
    _claim(store, "cc", source=_receipt(observed_at="2026-12-18T09:00:00Z"))

    result = module.packet(store, ["agent-page"], {"id": "row-1"}, NOW, max_chars=6)

    assert [lesson["text"] for lesson in result] == ["aa", "bbbb"]
    assert module.counters["over_cap"] == 1


def test_first_lesson_over_character_cap_returns_empty_and_counts_the_tail():
    """Continuing after the cap would let shorter, older lessons bypass the budget."""
    module = _module()
    module.reset_counters()
    store = _store()
    _claim(store, "too long", source=_receipt(observed_at="2026-12-18T11:00:00Z"))
    _claim(store, "tiny", source=_receipt(observed_at="2026-12-18T10:00:00Z"))

    result = module.packet(store, ["agent-page"], {"id": "row-1"}, NOW, max_chars=4)

    assert result == []
    assert module.counters["over_cap"] == 2


def test_packet_and_render_do_not_mutate_memory_or_row_and_detach_their_output():
    """A runner editing its packet must never edit canonical evidence."""
    module = _module()
    module.reset_counters()
    store = _store()
    claim = _claim(store, "First line\nSecond line")
    row = {"id": "row-1", "area": "runner"}
    before_page = store.page("agent-page")
    before_row = copy.deepcopy(row)

    result = module.packet(store, ["agent-page"], row, NOW)
    rendered = module.render(result)
    result[0]["text"] = "runner changed the lesson"
    result[0]["source"]["text"] = "runner changed the receipt"
    result.append("runner addition")

    assert rendered == HEADING + "\n- %s: First line Second line" % claim["id"]
    assert module.render([]) == HEADING
    assert store.page("agent-page") == before_page
    assert row == before_row


def test_counters_cover_every_exclusion_and_reset_cleanly():
    """A missing outcome counter would make packet quality impossible to audit."""
    module = _module()
    module.reset_counters()
    store = _store()
    _claim(store, "Sent", source=_receipt(observed_at="2026-12-18T11:00:00Z"))
    _claim(store, "Over cap", source=_receipt(observed_at="2026-12-18T10:00:00Z"))
    _claim(store, "Hypothesis", status="hypothesis")
    _claim(store, "Contradicted", status="contradicted")
    _claim(store, "Expired", source=_receipt(expires_at="2026-12-18T11:59:59Z"))
    _claim(store, "Wrong scope", source=_receipt(applies_to=["other"]))

    result = module.packet(store, ["agent-page"], {"id": "row-1"}, NOW, max_lessons=1)

    assert [lesson["text"] for lesson in result] == ["Sent"]
    assert module.counters == {
        "packets_built": 1,
        "lessons_sent": 1,
        "expired": 1,
        "unconfirmed": 2,
        "not_applicable": 1,
        "over_cap": 1,
    }
    module.reset_counters()
    assert set(module.counters.values()) == {0}


def test_module_docstring_names_research_sources_and_counters():
    """The engine port needs the evidence and measurement contract in the module."""
    doc = _module().__doc__ or ""

    assert "sl-q20" in doc
    assert "2612.07455" in doc
    assert "2611.40983" in doc
    for name in ("packets_built", "lessons_sent", "expired", "unconfirmed", "not_applicable", "over_cap"):
        assert name in doc
