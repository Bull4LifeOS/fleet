"""Build a bounded, read-only lesson packet for one sandboxed runner job.

What this does: reads only the named :class:`MemoryPages` pages, selects confirmed
claims whose first supporting receipt is fresh and applicable to the row, sorts
newest observations first, and returns detached lesson dictionaries within the
requested lesson and text-character budgets. :func:`render` turns that data into
untrusted advisory prompt lines; neither public function writes canonical memory.

Research file and sources it copies: ``docs/research/sl-q20.md`` (LESSON-PACKET),
especially its "Take first". S-Code (arXiv:2612.07455) supplies scoped, expiring
lessons delivered as advisory context rather than permissions. BECOS
(arXiv:2611.40983) supplies the compact claim/source/status evidence packet.

Counters exposed as its measure: ``packets_built``, ``lessons_sent``, ``expired``,
``unconfirmed``, ``not_applicable``, and ``over_cap`` (eligible lessons left out
by either budget). ``reset_counters`` starts a new measurement window. The module
is pure Python stdlib and performs no I/O or network calls.
"""

from copy import deepcopy

__all__ = ["packet", "render", "counters", "reset_counters"]


_HEADING = "LESSONS (advisory, from the fleet's memory; check them against the code before you act)"

counters = {
    "packets_built": 0,
    "lessons_sent": 0,
    "expired": 0,
    "unconfirmed": 0,
    "not_applicable": 0,
    "over_cap": 0,
}


def reset_counters():
    """Zero every exposed counter for a fresh reporting window or test."""
    for name in counters:
        counters[name] = 0


def packet(pages, page_ids, row, now, max_lessons=5, max_chars=2000):
    """Return fresh, applicable, confirmed lessons for one row, newest first.

    Receipt metadata governs freshness and scope because ``MemoryPages`` stores
    it verbatim but deliberately does not interpret it. A present ``applies_to``
    list requires either the row's area or id to match. Expiry at exactly ``now``
    is stale. Budgets stop at whole-lesson boundaries and all eligible lessons
    left after that stop are counted as ``over_cap``.
    """
    eligible = []
    for page_id in page_ids:
        page = pages.page(page_id)
        for claim in page["claims"]:
            if claim.get("status") != "confirmed":
                counters["unconfirmed"] += 1
                continue
            source = deepcopy(claim["supporting_receipts"][0])
            expires_at = source.get("expires_at")
            if expires_at is not None and expires_at <= now:
                counters["expired"] += 1
                continue
            if "applies_to" in source:
                applies_to = source.get("applies_to") or ()
                area = row.get("area")
                row_id = row.get("id")
                if not ((area is not None and area in applies_to) or (row_id is not None and row_id in applies_to)):
                    counters["not_applicable"] += 1
                    continue
            eligible.append({
                "claim_id": claim["id"],
                "page_id": page_id,
                "text": claim["text"],
                "status": claim["status"],
                "source": source,
                "observed_at": source.get("observed_at"),
                "expires_at": expires_at,
            })

    eligible.sort(key=lambda lesson: str(lesson["observed_at"] or ""), reverse=True)
    selected = []
    used_chars = 0
    for index, lesson in enumerate(eligible):
        text_chars = len(lesson["text"])
        if index >= max_lessons or used_chars + text_chars > max_chars:
            counters["over_cap"] += len(eligible) - index
            break
        selected.append(lesson)
        used_chars += text_chars

    counters["packets_built"] += 1
    counters["lessons_sent"] += len(selected)
    return selected


def render(packet):
    """Render one advisory line per lesson, retaining its auditable claim id.

    Whitespace is collapsed so claim text cannot escape its one-line boundary;
    an empty packet still carries the warning and never invents a lesson.
    """
    lines = [_HEADING]
    for lesson in packet:
        text = " ".join(str(lesson["text"]).split())
        lines.append("- %s: %s" % (lesson["claim_id"], text))
    return "\n".join(lines)
