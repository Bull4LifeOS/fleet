"""Verification-gated, single-owner memory pages with visible contradictions.

This implements the Take first mechanism in ``docs/research/sl-q5.md``. It
copies the "Components of Agent Memory" source's single-writer, source-checked
page design, and that file's PreCoMem/BoRSI guidance to retain hypotheses,
contradicted claims, and positive/negative receipts rather than overwrite them.
Candidate edits carry verbatim evidence; canonical pages change only after
source and held-out checks pass. There is no I/O or network access.

The ``counters`` property is the module's measure: candidate and promoted
writes, stored-write refusals by cause, and contradictions kept visible.
"""

from copy import deepcopy

__all__ = ["MemoryPages"]

_STATUSES = frozenset(("confirmed", "hypothesis", "contradicted"))


def _nonempty(value, field):
    """Return validated text so ids and claims cannot become ambiguous."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("%s must be non-empty text" % field)
    return value


def _receipt(source):
    """Copy and validate an immutable file span or transcript receipt.

    Verbatim evidence is required beside the source pointer so later temporal
    wording cannot be silently flattened during consolidation.
    """
    if not isinstance(source, dict):
        raise ValueError("source receipt must be a dict")
    receipt = deepcopy(source)
    source_file = receipt.get("file")
    transcript = receipt.get("transcript_id")
    if bool(source_file) == bool(transcript):
        raise ValueError("source needs exactly one file or transcript_id")
    if source_file:
        _nonempty(source_file, "source file")
        start = receipt.get("start_line", receipt.get("line_start"))
        end = receipt.get("end_line", receipt.get("line_end"))
        if (
            isinstance(start, bool)
            or isinstance(end, bool)
            or not isinstance(start, int)
            or not isinstance(end, int)
            or start < 1
            or end < start
        ):
            raise ValueError("source file needs a valid line range")
    else:
        _nonempty(transcript, "source transcript_id")
    evidence = receipt.get("text", receipt.get("evidence"))
    if not isinstance(evidence, str) or not evidence.strip():
        raise ValueError("source receipt needs verbatim evidence text")
    return receipt


class MemoryPages:
    """Own candidate edits and canonical claims for isolated memory pages."""

    def __init__(self, source_check=None, held_out_check=None):
        """Inject the two promotion gates; absent gates refuse promotion."""
        self._source_check = source_check
        self._held_out_check = held_out_check
        self._pages = {}
        self._edits = {}
        self._next_edit = 1
        self._next_claim = 1
        self._counters = {
            "candidate_edits": 0,
            "promoted_edits": 0,
            "missing_source_refusals": 0,
            "invalid_source_refusals": 0,
            "ownership_refusals": 0,
            "source_check_refusals": 0,
            "held_out_refusals": 0,
            "contradictions": 0,
        }

    @property
    def counters(self):
        """Return a copy so callers can measure without rewriting evidence."""
        return dict(self._counters)

    def create_page(self, page_id, owner):
        """Create an owned page, refusing any attempt to transfer its owner."""
        page_id = _nonempty(page_id, "page_id")
        owner = _nonempty(owner, "owner")
        existing = self._pages.get(page_id)
        if existing is not None:
            if existing["owner"] != owner:
                self._counters["ownership_refusals"] += 1
                raise ValueError("page already has a different owner")
            return deepcopy(existing)
        page = {"id": page_id, "owner": owner, "claims": []}
        self._pages[page_id] = page
        return deepcopy(page)

    def page(self, page_id):
        """Return a defensive page copy to keep reads from changing memory."""
        try:
            return deepcopy(self._pages[page_id])
        except KeyError:
            raise KeyError("unknown memory page: %s" % page_id) from None

    def propose(self, page_id, owner, text, source=None, status="hypothesis", contradicts=None):
        """Stage a sourced candidate without changing the canonical page.

        The owner check prevents cross-agent false merges. A contradiction
        names an existing claim, allowing promotion to retain both sides.
        """
        page = self._pages.get(page_id)
        if page is None:
            raise KeyError("unknown memory page: %s" % page_id)
        if owner != page["owner"]:
            self._counters["ownership_refusals"] += 1
            raise ValueError("candidate owner does not own this page")
        text = _nonempty(text, "claim text")
        if status not in _STATUSES:
            raise ValueError("status must be confirmed, hypothesis or contradicted")
        if source is None:
            self._counters["missing_source_refusals"] += 1
            raise ValueError("candidate edit needs a source receipt")
        try:
            receipt = _receipt(source)
        except (TypeError, ValueError):
            self._counters["invalid_source_refusals"] += 1
            raise
        target = None
        if contradicts is not None:
            target = next((claim for claim in page["claims"] if claim["id"] == contradicts), None)
            if target is None:
                raise ValueError("contradicted claim is not on this page")

        edit_id = "edit-%d" % self._next_edit
        claim_id = "claim-%d" % self._next_claim
        self._next_edit += 1
        self._next_claim += 1
        edit = {
            "id": edit_id,
            "page_id": page_id,
            "owner": owner,
            "source": deepcopy(receipt),
            "claim": {
                "id": claim_id,
                "text": text,
                "status": status,
                "supporting_receipts": [deepcopy(receipt)],
                "contradicting_receipts": [],
            },
            "contradicts": contradicts,
            "promoted": False,
        }
        self._edits[edit_id] = edit
        self._counters["candidate_edits"] += 1
        return deepcopy(edit)

    def promote(self, edit):
        """Promote a candidate only after both injected checks pass.

        A contradicting edit cross-links supporting receipts on both claims
        and marks both contradicted; neither claim nor its evidence is erased.
        Repeating a promotion returns the original claim without duplication.
        """
        edit_id = edit.get("id") if isinstance(edit, dict) else None
        candidate = self._edits.get(edit_id)
        if candidate is None:
            raise ValueError("unknown candidate edit")
        page = self._pages[candidate["page_id"]]
        if candidate["promoted"]:
            claim_id = candidate["claim"]["id"]
            return deepcopy(next(claim for claim in page["claims"] if claim["id"] == claim_id))

        if self._source_check is None:
            self._counters["source_check_refusals"] += 1
            raise ValueError("source check did not pass: no check configured")
        try:
            source_ok = self._source_check(deepcopy(candidate["source"]))
        except Exception:
            source_ok = False
        if not source_ok:
            self._counters["source_check_refusals"] += 1
            raise ValueError("source check did not pass")

        if self._held_out_check is None:
            self._counters["held_out_refusals"] += 1
            raise ValueError("held-out check did not pass: no check configured")
        try:
            held_out_ok = self._held_out_check(deepcopy(candidate))
        except Exception:
            held_out_ok = False
        if not held_out_ok:
            self._counters["held_out_refusals"] += 1
            raise ValueError("held-out check did not pass")

        claim = deepcopy(candidate["claim"])
        target_id = candidate["contradicts"]
        if target_id is not None:
            target = next(item for item in page["claims"] if item["id"] == target_id)
            target["status"] = "contradicted"
            claim["status"] = "contradicted"
            target["contradicting_receipts"].extend(deepcopy(claim["supporting_receipts"]))
            claim["contradicting_receipts"].extend(deepcopy(target["supporting_receipts"]))
            self._counters["contradictions"] += 1
        page["claims"].append(claim)
        candidate["promoted"] = True
        self._counters["promoted_edits"] += 1
        return deepcopy(claim)
