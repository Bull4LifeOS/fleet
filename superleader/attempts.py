"""Plan a clean second attempt and judge an attempt pool by its own checks.

What this does: allocates a second attempt only to a row whose last attempt
failed, builds the next attempt's brief without its failed transcript, filters
out candidates that did not pass the row's check, and selects among the survivors
without a model call. If no candidate passes, the whole pool abstains with a
diagnosis that the next clean attempt can carry.

Research file and sources it copies: ``docs/research/sl-q19.md``
(PARALLEL-ATTEMPTS). Source 3 (arXiv:2612.05399, 3 Dec 2026) supplies the
filter-before-judging rule: restricting selection to public passers, then
preferring the best public pass rate, recovers 61-75% of a judge's gain without
a model call. Source 1 (arXiv:2611.20983, 16 Nov 2026) supplies rejection of an
indefensible pool with a diagnosis for adaptive retry. Source 8 in the study
supplies independent clean-context attempts rather than an anchored continuation.

Counters exposed as its measure: ``pools_1`` and ``pools_2`` (plans returned),
``picks`` (passing candidates selected), ``abstains`` (pools with no passing
candidate), and ``second_attempt_passed`` (the second candidate was selected
after the first failed its check). ``reset_counters`` starts a new measurement
window. The module is pure Python stdlib and performs no I/O or network calls.
"""

from __future__ import annotations


counters = {
    "pools_1": 0,
    "pools_2": 0,
    "picks": 0,
    "abstains": 0,
    "second_attempt_passed": 0,
}


def reset_counters():
    """Zero every exposed counter for a fresh reporting window or test."""
    for name in counters:
        counters[name] = 0


def plan(row_history):
    """Return one attempt normally, or two when the latest attempt failed.

    Only the last result decides: an earlier failure followed by a passing
    attempt needs no extra pool. Each returned plan increments its pool counter.
    """
    history = list(row_history or [])
    failed_last = bool(history) and history[-1].get("check_passed") is False
    size = 2 if failed_last else 1
    counters["pools_2" if size == 2 else "pools_1"] += 1
    return size


def _one_line(value):
    """Collapse free-form check evidence to one safe, reusable diagnosis line."""
    if value is None:
        return ""
    return " ".join(str(value).split())


def brief(row, diagnosis):
    """Return the row's own brief plus one previous-pool diagnosis line.

    Only the ``brief`` field is read from the row, so its failed attempt's
    transcript cannot anchor the clean attempt. ``diagnosis`` may be the string
    itself or the abstain record returned by :func:`pick`; empty diagnoses leave
    the original brief unchanged.
    """
    base = row.get("brief", "") if isinstance(row, dict) else str(row)
    if isinstance(diagnosis, dict):
        diagnosis = diagnosis.get("diagnosis")
    text = _one_line(diagnosis)
    if not text:
        return base
    line = "Previous pool diagnosis: " + text
    return base + "\n" + line if base else line


def _failure_diagnosis(candidate):
    """Describe one failed check without consulting the attempt transcript.

    Check output or a supplied failure reason is preferred; the explicit false
    verdict remains when a candidate has only the four required fields.
    """
    candidate_id = _one_line(candidate.get("id", "unknown")) or "unknown"
    detail = ""
    for field in ("check", "check_output", "diagnosis", "error"):
        detail = _one_line(candidate.get(field))
        if detail:
            break
    verdict = candidate_id + ": check_passed=False"
    return verdict + " - " + detail if detail else verdict


def pick(candidates):
    """Pick the strongest passing candidate, or abstain with every failure.

    Filtering precedes all comparison. Survivors are ranked by highest numeric
    ``public_pass_rate`` and then fewest ``changed_lines``; exact ties retain
    input order. A successful pick returns the original candidate. An all-failing
    or empty pool returns ``{"abstain": True, "diagnosis": ...}`` instead.
    """
    pool = list(candidates or [])
    passing = [candidate for candidate in pool if candidate.get("check_passed") is True]
    if not passing:
        counters["abstains"] += 1
        diagnosis = "; ".join(_failure_diagnosis(candidate) for candidate in pool)
        if not diagnosis:
            diagnosis = "no candidates: no candidate passed the row check"
        return {"abstain": True, "diagnosis": diagnosis}

    winner = min(
        passing,
        key=lambda candidate: (
            -candidate["public_pass_rate"],
            candidate["changed_lines"],
        ),
    )
    counters["picks"] += 1
    if (
        len(pool) >= 2
        and pool[0].get("check_passed") is False
        and winner is pool[1]
    ):
        counters["second_attempt_passed"] += 1
    return winner
