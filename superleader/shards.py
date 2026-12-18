"""Area shards bound coordinator span and keep a silent shard moving.

One :class:`Shard` owns one row ``area``. A coordinator wake claims at most
``span`` ranked rows (default 8, configurable); after its answer timeout, a
builder self-dispatches the top-ranked unclaimed row in that same area. Claim
writes go through the supplied board adapter ``claim(row_id, builder)``, so the
board remains the exclusive-claim authority. A 409 refusal is a duplicate.

This copies the "Take first" in ``docs/research/sl-q14.md``: NatureSwarm
(arXiv:2612.06455) supplies the span cap and silent-coordinator fallback,
Compose (arXiv:2612.06202) supplies serialization of overlapping write scopes,
and Learning Self-Orchestration (arXiv:2610.22322) supplies local dispatch by
the existing ``queue.rank`` gain-per-cost bid. ``files_disjoint.overlaps``
remains the single scope parser.

The measure is ``counters()``: per-shard ``idle_waits``, ``duplicate_claims``
and ``overlapping_scopes``. These expose waiting, claim races and write-scope
conflicts as area fleets grow, rather than treating a larger roster as gain.
"""

import math

from superleader import files_disjoint, queue


DEFAULT_SPAN = 8
DEFAULT_TIMEOUT = 30.0


def _rows(rows):
    """Materialize mapping rows once so ranking and scope checks see one snapshot."""
    if isinstance(rows, dict):
        return [rows]
    try:
        return [row for row in rows if isinstance(row, dict)]
    except Exception:
        return []


def _claimed(row):
    """Read the board's claim markers; assigned-but-unclaimed work stays available."""
    return bool(
        row.get("claimed_by")
        or row.get("claimed")
        or row.get("status") == "claimed"
    )


def _overlap_count(row, active):
    """Count active rows sharing declared files, reusing the kit's normalization."""
    return sum(
        1 for other in active if files_disjoint.overlaps([row, other])
    )


class Shard:
    """Dispatch and measure one area, with independent state from every other area."""

    def __init__(self, area, span=DEFAULT_SPAN, timeout=DEFAULT_TIMEOUT):
        """Set the area, positive coordinator span, and nonnegative silence seconds."""
        if isinstance(span, bool) or not isinstance(span, int) or span <= 0:
            raise ValueError("span must be a positive integer")
        if isinstance(timeout, bool) or not isinstance(timeout, (int, float)):
            raise ValueError("timeout must be a finite nonnegative number")
        if not math.isfinite(timeout) or timeout < 0:
            raise ValueError("timeout must be a finite nonnegative number")
        self.area = area
        self.span = span
        self.timeout = float(timeout)
        self._counters = {
            "idle_waits": 0,
            "duplicate_claims": 0,
            "overlapping_scopes": 0,
        }

    def counters(self):
        """Return a copy so callers cannot mutate the shard's measured evidence."""
        return dict(self._counters)

    def _idle(self):
        """Record one builder wait; coordinator batches and claim races are not idle polls."""
        self._counters["idle_waits"] += 1

    def _claim(self, row, builder, via, claim):
        """Claim through the board, counting only its 409 conflict as a duplicate."""
        try:
            claim(row.get("id"), builder)
        except Exception as exc:
            if getattr(exc, "status", None) == 409:
                self._counters["duplicate_claims"] += 1
                return None
            raise
        return {"id": row.get("id"), "builder": builder, "via": via}

    def _candidates(self, rows):
        """Rank only unclaimed rows in this area, preserving queue.py's exact ordering."""
        return [
            row
            for row in queue.rank(rows)
            if row.get("area") == self.area and not _claimed(row)
        ]

    def _active(self, rows):
        """Find claimed local rows whose scopes new work must not overlap."""
        return [
            row
            for row in rows
            if row.get("area") == self.area and _claimed(row)
        ]

    def _silent(self, now, coordinator_answered_at):
        """Use the inclusive timeout boundary; no answer at all means silent now."""
        if coordinator_answered_at is None:
            return True
        return now - coordinator_answered_at >= self.timeout

    def coordinate(self, rows, builders, claim):
        """Claim one coordinator batch of at most ``span`` disjoint local rows.

        Rows are assigned to builders in the supplied order. An overlapping row
        stays queued while lower-ranked disjoint work may proceed; a duplicate
        refusal is counted and the same builder tries the next candidate.
        """
        snapshot = _rows(rows)
        if isinstance(builders, str):
            builders = [builders]
        else:
            builders = list(builders)
        active = self._active(snapshot)
        assignments = []

        for row in self._candidates(snapshot):
            if len(assignments) >= self.span or len(assignments) >= len(builders):
                break
            conflicts = _overlap_count(row, active)
            if conflicts:
                self._counters["overlapping_scopes"] += conflicts
                continue
            assignment = self._claim(
                row, builders[len(assignments)], "coordinator", claim
            )
            if assignment is not None:
                assignments.append(assignment)
                active = active + [row]
        return assignments

    def self_dispatch(self, rows, builder, now, coordinator_answered_at, claim):
        """Claim the best local row after silence, or return ``None`` while waiting.

        Before the timeout and when no local row is available, the wait counter
        increases. If the top-ranked row overlaps active work it waits rather
        than letting lower-ranked work bypass queue order. The board adapter
        decides stale duplicate claims atomically.
        """
        if not self._silent(now, coordinator_answered_at):
            self._idle()
            return None
        snapshot = _rows(rows)
        candidates = self._candidates(snapshot)
        if not candidates:
            self._idle()
            return None
        row = candidates[0]
        conflicts = _overlap_count(row, self._active(snapshot))
        if conflicts:
            self._counters["overlapping_scopes"] += conflicts
            self._idle()
            return None
        return self._claim(row, builder, "self", claim)


__all__ = ["DEFAULT_SPAN", "DEFAULT_TIMEOUT", "Shard"]
