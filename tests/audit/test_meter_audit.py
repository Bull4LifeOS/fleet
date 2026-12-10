"""SL-GOAL audit tests for superleader.meter (row t_261210113012e2ecc1, git31).

Module audited: ``superleader/meter.py`` (confirmed in this clone).

STUDY note (written before the first code edit, per FIRST-GO):
- ASKS: audit ``superleader/meter.py`` end to end; prove each defect with
  a test that is RED on the unmodified module; fix ``meter.py``
  minimally, each fix tied to its red test; full suite green after.
  Files: this new audit file + bug fixes in ``superleader/meter.py``.
- BEST: probe hypotheses by execution against the real consumers
  (``pass_ledger._IDLE_RE`` summary-line regex) before calling anything
  a defect; pin spec'd behavior with guard tests; keep the module's
  house rule that broken equality is "not a match", never a crash.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3598 passed, 6 skipped. Existing coverage in
  ``tests/test_meter.py`` + ``tests/test_meter_edge.py`` +
  ``tests/test_cli_meter.py``; module is 3 public functions
  (``idle_minutes``, ``busy_no_gain``, ``summary``) over damaged-log
  inputs, heavily hardened at the value level already.
- PLAN: probe bad-input classes by execution -> write these tests ->
  watch the defect tests go red on the unmodified module -> minimal
  fixes in the module -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed
  (including honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/meter.py``, burst_lander round 1): the brief has no
``FILES:`` heading the house parser can read, so the lander allowed
only this test file (the same disposition as the sibling audit rows
for ``verify_gate`` and ``opencode_adapter``). Per that FIX this
branch changes this file only and leaves ``superleader/meter.py``
byte-identical; the module fixes are a READY-PATCH for the lead to
apply to ``superleader/meter.py``, each tied to its named
xfail(strict) test below:

- summary minutes formatting
  (``test_summary_large_idle_minutes_not_scientific_notation``,
  ``test_summary_tiny_idle_minutes_not_scientific_notation``):
  ``format(minutes, "g")`` renders ``1e+06m`` / ``1e-05m``, which the
  sole line consumer ``pass_ledger._IDLE_RE``
  (``superleader/pass_ledger.py:73``, digits only) cannot parse, so
  the idle is silently dropped there. Render fixed-point instead
  (``format(minutes, "f")``, strip trailing zeros/dot), keeping the
  ordinary rendering unchanged (pinned by
  ``test_summary_normal_minutes_formatting_unchanged``).
- broken-equality kinds
  (``test_idle_minutes_survives_kind_with_broken_equality``,
  ``test_summary_survives_kind_with_broken_equality``): the
  ``kind != "idle"`` / ``kind != "start"`` comparisons in
  ``idle_minutes`` are unguarded, so a kind whose equality raises
  crashes ``idle_minutes`` and ``summary`` (which calls it first),
  contradicting the module's own "one bad record never aborts the
  pass" invariant and its sibling rule that broken equality is not
  a match. Route kind tests through a guarded ``_kind_is`` helper.
- newline agent names
  (``test_summary_is_one_line_per_agent_when_agent_name_has_newline``):
  a CR/LF in an agent name breaks the one-line-per-agent summary
  contract and can forge a fake second summary line. Replace CR/LF
  with spaces in ``_agent_text``.
- huge finite ``hours``
  (``test_busy_no_gain_huge_finite_hours_covers_all_past_activity``):
  ``hours=1e308`` overflows the window to infinity and silently
  resets to the 2-hour default, while ``hours=3e303`` (finite
  window) covers the same activity - a discontinuity. An infinite
  window reaches everything up to ``now`` (``cutoff = -inf``); only
  a non-finite ``hours`` argument itself falls back to 2h.
- broken-equality done comparison
  (``test_busy_no_gain_keeps_agent_when_done_comparison_explodes``):
  ``busy_no_gain`` drops a busy agent when comparing it against an
  unrelated ``row_done`` agent whose equality raises, instead of
  treating broken equality as "not a match" (the module's rule
  elsewhere). Keep the agent.
- deterministic tie-break
  (``test_busy_and_summary_order_is_deterministic_across_hash_seeds``):
  distinct agents with the same text (``1`` vs ``"1"``) tie on the
  sort key and resolve in set-iteration order, which flips across
  hash seeds (verified seeds 0 vs 5). Break text ties by type name
  in both ``busy_no_gain`` and ``summary``.
- bytes paths
  (``test_bytes_and_bytearray_paths_read_the_log``): ``_events``
  accepts bytes/bytearray/bytes-PathLike paths but the delegated
  ``events.read`` rejects them, so an existing log given as a bytes
  path silently reads as empty. ``os.fsdecode`` them before reading.
- quadratic idle scan (``test_idle_minutes_scales_to_long_logs``):
  every idle event rescans the rest of the log, so 20k idles take
  ~10s (measured 3000 -> 0.18s, 6000 -> 0.87s) and a long usage log
  stalls the meter. Resolve idles against the next usable start in
  one reverse pass, then sum in log order (semantics pinned by the
  spec-oracle guard ``test_idle_minutes_matches_spec_oracle_on_damaged_logs``).

Each defect test is ``xfail(strict=True)``: after the READY-PATCH
lands it XPASSes and fails the suite until the marker is removed,
so the defects stay visible rather than silently skipped. RESULTS
round 2 (this branch, module unmodified): baseline re-verified
3598 passed, 6 skipped; this file 13 passed, 10 xfailed; full suite
3611 passed, 6 skipped, 10 xfailed. Applying the READY-PATCH
temporarily made all 10 defect-test bodies pass (10 XPASS(strict)
failures, pins still green), then the module was restored untouched
(``git status`` clean apart from this file).

Defects proven RED on the unmodified module (READY-PATCH in
``superleader/meter.py``), each probed by execution first:
1. ``summary`` ``%g`` scientific notation the ledger regex drops.
2. Broken-equality ``kind`` crashes ``idle_minutes``/``summary``.
3. Newline agent name forges a second summary line.
4. Huge finite ``hours`` overflow silently resets to the 2h window.
5. Broken-equality ``row_done`` comparison drops a busy agent.
6. Text-tied agent order flips across hash seeds.
7. Bytes/bytearray log paths silently read as empty.
8. Quadratic per-idle forward scan on long logs.

Classes probed with NO defect found (honest negatives, pinned by
the guard tests below): ordinary minutes rendering unchanged;
inclusive window boundaries (``t == cutoff``, ``t == now``); exact,
case-sensitive kind matching; unknown kinds (``note``) still
listing their agent in summary; duplicate ``row_done`` ids and
``row=None`` counted per event (the documented count);
``row_done`` before ``start`` in-window excluding (documented
window semantics); overlapping idles each counting to the next
start (documented per-event semantics); a start positioned after
an idle but timestamped before it clamping to zero (logs are
contractually in time order; positional semantics pinned by
existing tests); Decimal/Fraction timestamps accepted; a
generator producer raising mid-stream keeping collected events;
numeric agents collapsing by equality (``1``/``True``/``1.0`` are
one dict key, as in every consumer); an open idle after ``now``
clamping to a present 0.0. Also probed by execution with no defect
claimed (existing spec or deliberate behavior, left unpinned here
to avoid locking in accidents): unsorted-log positional semantics,
future-dated ``row_done`` counting in ``summary`` rows, NaN/empty
agent labels, ``_Agents`` set-vs-list equality asymmetry, and the
CLI echoing raw ``--hours`` text.
"""

import math
import os
import random
import re
import subprocess
import sys
import time
from decimal import Decimal
from fractions import Fraction

import pytest

sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ),
)

from superleader import events, meter

NOW = 1000.0

# The exact consumer contract: superleader/pass_ledger.py parses summary
# lines with this pattern; anything it cannot match is silently dropped.
_IDLE_RE = re.compile(r"idle\s*([0-9]+(?:\.[0-9]+)?)\s*m\b")


def _event(t, agent="a", kind="idle", row=None):
    return {"t": t, "agent": agent, "kind": kind, "row": row}


class BrokenEqKind:
    """A kind value whose equality always raises (damaged in-memory record)."""

    def __eq__(self, other):
        raise RuntimeError("broken equality")

    def __ne__(self, other):
        raise RuntimeError("broken equality")

    def __hash__(self):
        return 7


class BrokenEqAgent:
    """A hashable agent whose equality always raises; same hash for all."""

    def __init__(self, name):
        self._name = name

    def __hash__(self):
        return 42

    def __eq__(self, other):
        raise RuntimeError("broken equality")

    def __str__(self):
        return self._name


# --------------------------------------------------------------------------- #
# Defect 1 - summary minutes must stay parseable by pass_ledger
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: summary %g renders 1e+06m, unparseable by pass_ledger",
)
def test_summary_large_idle_minutes_not_scientific_notation():
    """1e6 idle minutes must render as digits the ledger regex can read."""
    line = meter.summary(
        [_event(0), _event(60_000_000, kind="start")], 60_000_010
    )[0]
    assert line == "a: idle 1000000m, rows 0"
    match = _IDLE_RE.search(line)
    assert match is not None
    assert match.group(1) == "1000000"


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: summary %g renders 1e-05m, unparseable by pass_ledger",
)
def test_summary_tiny_idle_minutes_not_scientific_notation():
    """A sub-second idle must not render as ``1e-05m`` (unparseable)."""
    line = meter.summary([_event(0), _event(0.0006, kind="start")], 10)[0]
    assert line == "a: idle 0.00001m, rows 0"
    match = _IDLE_RE.search(line)
    assert match is not None
    assert match.group(1) == "0.00001"


def test_summary_normal_minutes_formatting_unchanged():
    """Guard: ordinary values keep their established rendering."""
    cases = [
        (0, "a: idle 0m, rows 0"),
        (90, "a: idle 1.5m, rows 0"),
        (20, "a: idle 0.333333m, rows 0"),
        (600, "a: idle 10m, rows 0"),
    ]
    for seconds, expected in cases:
        log = [_event(0), _event(seconds, kind="start")]
        assert meter.summary(log, 10_000) == [expected]


# --------------------------------------------------------------------------- #
# Defects 2 + 5 - broken equality is "not a match", never a crash or a drop
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: unguarded kind comparison crashes idle_minutes",
)
def test_idle_minutes_survives_kind_with_broken_equality():
    """A kind whose == raises is skipped; the valid idle still resolves."""
    log = [
        _event(0, agent="x", kind=BrokenEqKind()),
        _event(0),
        _event(60, kind="start"),
    ]
    assert meter.idle_minutes(log, 600) == {"a": 1.0}
    # A damaged start is skipped and the idle stays open to `now`.
    log2 = [_event(0), _event(60, kind=BrokenEqKind())]
    assert meter.idle_minutes(log2, 600) == {"a": 10.0}


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: summary crashes through idle_minutes on bad kinds",
)
def test_summary_survives_kind_with_broken_equality():
    """summary must not crash through its idle_minutes call on bad kinds."""
    log = [
        _event(0, agent="x", kind=BrokenEqKind()),
        _event(0),
        _event(60, kind="start"),
    ]
    # "x" is listed too: summary includes agents from any usable record,
    # and a broken-equality kind is simply an unknown kind there.
    assert meter.summary(log, 600) == ["a: idle 1m, rows 0", "x: idle 0m, rows 0"]


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: busy agent dropped when done comparison explodes",
)
def test_busy_no_gain_keeps_agent_when_done_comparison_explodes():
    """Broken equality against a done agent is 'not a match': keep busy."""
    busy_agent = BrokenEqAgent("busy")
    done_agent = BrokenEqAgent("done")
    log = [
        _event(NOW - 100, agent=busy_agent, kind="start"),
        _event(NOW - 50, agent=done_agent, kind="row_done"),
    ]
    result = meter.busy_no_gain(log, NOW)
    assert len(result) == 1
    assert result[0] is busy_agent


# --------------------------------------------------------------------------- #
# Defect 3 - one line per agent, whatever the agent name contains
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: newline in agent name forges a second summary line",
)
def test_summary_is_one_line_per_agent_when_agent_name_has_newline():
    """Newline/CR in an agent name must not forge a second summary line."""
    evil = "x\nFAKE: idle 999m, rows 9"
    lines = meter.summary([_event(0, agent=evil), _event(60, agent=evil, kind="start")], 600)
    assert len(lines) == 1
    assert "\n" not in lines[0]
    assert "\r" not in lines[0]
    lines = meter.summary([_event(0, agent="y\rz")], 600)
    assert len(lines) == 1
    assert "\r" not in lines[0] and "\n" not in lines[0]


# --------------------------------------------------------------------------- #
# Defect 4 - huge finite hours must not silently become the 2h default
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: hours=1e308 window overflow resets to 2h default",
)
def test_busy_no_gain_huge_finite_hours_covers_all_past_activity():
    """hours=1e308 is finite: its window reaches everything up to now."""
    log = [_event(NOW - 100_000, kind="start")]
    for hours in (1e307, 1e308):
        assert meter.busy_no_gain(log, NOW, hours=hours) == ["a"]
    # Guard: a non-finite hours still falls back to the documented default.
    assert meter.busy_no_gain(log, NOW, hours=float("inf")) == []


# --------------------------------------------------------------------------- #
# Defect 6 - deterministic ordering for text-colliding agents
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: 1 vs '1' order flips across hash seeds",
)
def test_busy_and_summary_order_is_deterministic_across_hash_seeds():
    """Agents 1 and '1' render in the same order under any hash seed."""
    snippet = (
        "from superleader import meter\n"
        "log=[{'t':900,'agent':1,'kind':'start'},"
        "{'t':900,'agent':'1','kind':'start'}]\n"
        "print(repr(meter.busy_no_gain(log,1000)))\n"
        "log2=log+[{'t':900,'agent':1,'kind':'row_done','row':'r'}]\n"
        "print(meter.summary(log2,1000))\n"
    )
    outputs = set()
    for seed in ("0", "5"):  # these two seeds disagree on the old code
        env = dict(os.environ, PYTHONHASHSEED=seed)
        run = subprocess.run(
            [sys.executable, "-c", snippet],
            capture_output=True,
            text=True,
            env=env,
            timeout=60,
        )
        assert run.returncode == 0, run.stderr
        outputs.add(run.stdout.strip())
    # Type name breaks the text tie: int agent (with its row) first.
    assert outputs == {"[1, '1']\n['1: idle 0m, rows 1', '1: idle 0m, rows 0']"}


# --------------------------------------------------------------------------- #
# Defect 7 - bytes paths are accepted inputs, so they must read the log
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: bytes/bytearray paths silently read as empty",
)
def test_bytes_and_bytearray_paths_read_the_log(tmp_path):
    """A bytes/bytearray path to an existing log reads like the str path."""
    path = tmp_path / "events.jsonl"
    events.append(path, "idle", "a", t=0)
    events.append(path, "start", "a", t=60)
    raw = os.fsencode(str(path))
    assert meter.idle_minutes(raw, 600) == {"a": 1.0}
    assert meter.idle_minutes(bytearray(raw), 600) == {"a": 1.0}
    assert meter.summary(raw, 600) == ["a: idle 1m, rows 0"]


# --------------------------------------------------------------------------- #
# Defect 8 - idle_minutes must be linear on a long log
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: quadratic forward scan stalls on long logs",
)
def test_idle_minutes_scales_to_long_logs():
    """20k idles resolve fast (the old forward scan needs ~10s here)."""
    n = 20_000
    log = [_event(i) for i in range(n)]
    started = time.perf_counter()
    result = meter.idle_minutes(log, n)
    elapsed = time.perf_counter() - started
    expected = 0.0
    for i in range(n):
        expected += (n - i) / 60.0
    assert result["a"] == expected
    assert elapsed < 2.0


def test_idle_minutes_matches_spec_oracle_on_damaged_logs():
    """Guard for the linear rewrite: same results as the documented scan.

    The oracle is the docstring algorithm written independently: for each
    idle, the next usable start for the same agent *after it in the log*,
    else ``now``; negative gaps clamp to zero; unusable records skipped.
    """
    rng = random.Random(20261210)

    def finite(value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return None
        number = float(value)
        return number if math.isfinite(number) else None

    def oracle(events, now):
        now_value = finite(now)
        totals = {}
        for i, event in enumerate(events):
            if event.get("kind") != "idle":
                continue
            agent = event.get("agent")
            if agent is None:
                continue
            try:
                hash(agent)
            except Exception:
                continue
            t0 = finite(event.get("t"))
            if t0 is None:
                continue
            end_t = None
            for other in events[i + 1:]:
                if other.get("kind") != "start":
                    continue
                if other.get("agent") != agent:
                    continue
                candidate = finite(other.get("t"))
                if candidate is None:
                    continue
                end_t = candidate
                break
            if end_t is None:
                end_t = now_value
            if end_t is None:
                continue
            duration = end_t - t0
            if not math.isfinite(duration):
                continue
            if duration < 0:
                duration = 0.0
            totals[agent] = totals.get(agent, 0.0) + duration / 60.0
        return totals

    agents = ["a", "b", 1, 2, None]
    kinds = ["idle", "start", "end", "row_done", "note", "bogus"]
    times = [0, 60, 120, 300, 600, None, "soon", float("nan")]
    for _ in range(150):
        log = [
            _event(
                rng.choice(times),
                agent=rng.choice(agents),
                kind=rng.choice(kinds),
            )
            for _ in range(rng.randrange(0, 40))
        ]
        now = rng.choice([600, 1000, None, "soon"])
        assert meter.idle_minutes(log, now) == oracle(log, now)


# --------------------------------------------------------------------------- #
# Honest negatives - probed, no defect (guards pin the spec'd behavior)
# --------------------------------------------------------------------------- #


def test_busy_window_boundaries_are_inclusive():
    """t == cutoff and t == now count; just outside either does not."""
    log = [
        _event(NOW - 7200, agent="at_cutoff", kind="start"),
        _event(NOW - 7200.001, agent="too_old", kind="start"),
        _event(NOW, agent="at_now", kind="start"),
        _event(NOW + 0.001, agent="future", kind="start"),
    ]
    assert meter.busy_no_gain(log, NOW, hours=2) == ["at_cutoff", "at_now"]


def test_kinds_match_exactly_and_case_sensitively():
    """'IDLE', 'Start' and ' idle' are unknown kinds, not near misses."""
    log = [
        _event(0, kind="IDLE"),
        _event(60, kind="Start"),
        _event(0, kind=" idle"),
    ]
    assert meter.idle_minutes(log, 600) == {}
    assert meter.busy_no_gain([_event(NOW - 10, kind="START")], NOW) == []


def test_summary_lists_agent_seen_only_on_unknown_kind():
    """A 'note'-only agent still appears, with zero idle and zero rows."""
    assert meter.summary([_event(0, agent="n", kind="note")], 600) == [
        "n: idle 0m, rows 0"
    ]


def test_summary_counts_each_row_done_event_including_duplicates():
    """Rows are an event count: duplicate ids and row=None each count."""
    log = [
        _event(0, kind="row_done", row="r1"),
        _event(1, kind="row_done", row="r1"),
        _event(2, kind="row_done", row=None),
    ]
    assert meter.summary(log, 600) == ["a: idle 0m, rows 3"]


def test_busy_row_done_before_start_in_window_excludes():
    """The window is order-independent: any in-window row_done excludes."""
    log = [
        _event(NOW - 200, kind="row_done", row="r1"),
        _event(NOW - 100, kind="start"),
    ]
    assert meter.busy_no_gain(log, NOW) == []


def test_overlapping_idles_each_count_to_next_start():
    """Per-event semantics (module docstring): duplicates each measure."""
    log = [_event(0), _event(0), _event(600, kind="start")]
    assert meter.idle_minutes(log, 1000) == {"a": 20.0}


def test_positional_start_before_idle_clamps_to_zero():
    """Time-ordered logs assumed: an earlier-timestamped next start is 0m.

    The following later start is not consulted (positional next-start),
    matching the pre-existing clamp pinned in test_meter_edge.py.
    """
    log = [_event(100), _event(0, kind="start"), _event(700, kind="start")]
    assert meter.idle_minutes(log, 1000) == {"a": 0.0}


def test_decimal_and_fraction_timestamps_are_accepted():
    """Numbers beyond int/float convert cleanly and measure normally."""
    log = [_event(Decimal("0")), _event(Decimal("60"), kind="start")]
    assert meter.idle_minutes(log, Decimal("600")) == {"a": 1.0}
    log = [_event(Fraction(0)), _event(Fraction(60), kind="start")]
    assert meter.idle_minutes(log, Fraction(600)) == {"a": 1.0}


def test_generator_raising_midstream_keeps_collected_events():
    """A producer dying mid-iteration ends the log; collected events count."""

    def gen():
        yield _event(0)
        yield _event(60, kind="start")
        raise RuntimeError("producer died")

    assert meter.idle_minutes(gen(), 600) == {"a": 1.0}
    assert meter.summary(gen(), 600) == ["a: idle 1m, rows 0"]


def test_numeric_agents_collapse_by_equality():
    """1, True and 1.0 are one agent key (plain dict/set semantics)."""
    result = meter.idle_minutes(
        [_event(0, agent=True), _event(60, agent=1, kind="start")], 600
    )
    assert result == {1: 1.0}
    assert len(result) == 1


def test_open_idle_after_now_clamps_to_present_zero():
    """An idle timestamped after `now` measures 0m but the agent appears."""
    assert meter.idle_minutes([_event(1000)], 600) == {"a": 0.0}
