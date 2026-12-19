"""Deterministic discrete-tick simulation of the SuperLeader kit at scale.

``simulate(n_agents, n_rows, seed, mode, span=8)`` compares a central lead,
atomic self-dispatch, and the kit's area shards without model calls or I/O.
The same seeded row pool drives every policy.  A lead claims at most ``span``
rows per tick, self-dispatch claims ranked rows atomically, and ``shards`` uses
:class:`superleader.shards.Shard` so overlapping scopes wait rather than run
beside one another.  One stalled seat and optional double claim exercise the
recovery and accounting paths; failed rows retry once and every row lands.

This implements the measurement side of ``docs/research/sl-q14.md``'s ``Take
first``: NatureSwarm (arXiv:2612.06455) supplies coordinator-span idle and
self-dispatch, Compose (arXiv:2612.06202) supplies disjoint write scopes, and
Learning Self-Orchestration (arXiv:2610.22322) supplies local gain-per-cost
claims.  Existing ``queue.rank``, ``files_disjoint.overlaps``, ``stall`` and
``shards`` provide the mechanisms; this module only supplies the repeatable
experiment.

Its measures are ``landed``, simulated ``ticks``, ``idle_share`` (idle agent
 ticks divided by all agent ticks), ``duplicate_claims`` refused by the atomic
claim, ``scope_conflicts`` (overlapping in-flight claim pairs), the first
``stall_detect_ticks``, and ``rank_ms``.  The last is a real initial
``queue.rank`` wall-time observation cached by seed and generated row ids so a
seeded replay returns an identical dictionary.  Pure Python stdlib, no network.
"""

import argparse
import random
import time

from superleader import files_disjoint, queue, shards, stall


DEFAULT_SPAN = 8
AREAS = 6
FILES_PER_AREA = 8
_RANK_MEASUREMENTS = {}


def _scope_shape(scopes, n_agents):
    """Return ``(areas, files_per_area)`` for one workload.

    ``scopes`` is optional; when it is given, it pins the workload (the K7
    table rows replay exactly).  Otherwise it grows with the run: at least six
    areas and, past ten agents, one new area for every further ten agents, so
    the shard policy's concurrency ceiling is no longer pinned at 48 scopes.
    """
    if scopes is not None:
        return scopes, FILES_PER_AREA
    return max(AREAS, n_agents // 10), FILES_PER_AREA


def _row_pool(n_rows, rng, scopes=None):
    """Generate one seeded workload shared by comparable dispatch policies.

    ``scopes`` pins the workload when supplied (the K7 table rows replay
    exactly); by default it grows with n_agents via :func:`_scope_shape`.
    """
    areas, files_per_area = _scope_shape(scopes, n_rows // 3 if n_rows >= 3 else 1)
    rows = []
    for index in range(n_rows):
        area = rng.randrange(areas)
        file_index = rng.randrange(files_per_area)
        service_time = rng.randint(1, 4)
        rows.append({
            "id": "row-%05d" % index,
            "area": area,
            "files": ["superleader/area_%d/file_%d.py" % (area, file_index)],
            "score": rng.randint(1, 20),
            "cost": rng.randint(1, 10),
            "service_time": service_time,
            "remaining": service_time,
            "fail_once": rng.random() < 0.08,
            "attempts": 0,
        })
    return rows


def _rank_ms(rows, seed):
    """Measure initial queue ranking once per seeded generated row set."""
    key = (repr(seed), tuple(row["id"] for row in rows))
    if key not in _RANK_MEASUREMENTS:
        started = time.perf_counter()
        queue.rank(rows)
        _RANK_MEASUREMENTS[key] = (time.perf_counter() - started) * 1000.0
    return _RANK_MEASUREMENTS[key]


def _direct_claims(mode, idle, waiting, span):
    """Return ranked central-lead or atomic self-dispatch claims."""
    ranked = queue.rank(waiting)
    count = len(idle) if mode == "self" else min(span, len(idle))
    return list(zip(idle, ranked[:count]))


def _shard_claims(idle, waiting, in_flight, span, overlap_cache, areas=None):
    """Prefilter with cached overlaps, then let the real area shard dispatch.

    Shard.coordinate intentionally re-reads every candidate's active overlaps.
    At 1000 agents that repeats identical JSON-less path normalization hundreds
    of thousands of times.  The prefilter changes no decision: it uses the same
    overlaps() call and queue order, while the shard remains the final authority.
    ``areas`` is the workload's scope count (defaults to AREAS so the K7 table
    rows replay exactly); a scaled workload supplies its own larger count.
    """
    if areas is None:
        areas = AREAS
    claims = []
    for area in range(areas):
        builders = [agent for agent in idle if agent % areas == area]
        if not builders:
            continue
        local_waiting = [row for row in waiting if row["area"] == area]
        local_active = [row for row in in_flight if row["area"] == area]
        selected = []
        active = list(local_active)
        for row in queue.rank(local_waiting):
            if any(_scope_overlap(row, other, overlap_cache) for other in active):
                continue
            selected.append(row)
            active.append(row)
            if len(selected) >= min(span, len(builders)):
                break
        local = selected + local_active
        shard = shards.Shard(area, span=span)
        assignments = shard.coordinate(
            local, builders, lambda _row_id, _builder: None
        )
        by_id = {row["id"]: row for row in local}
        claims.extend(
            (assignment["builder"], by_id[assignment["id"]])
            for assignment in assignments
        )
    return claims


def _plant_duplicate(claims):
    """Replace the second claim with one double claim, returning a new list."""
    if len(claims) < 2:
        return list(claims)
    planted = list(claims)
    planted[1] = (planted[1][0], planted[0][1])
    return planted


def _scope_overlap(left, right, cache):
    """Reuse files_disjoint for a symmetric, memoized scope comparison."""
    left_key = tuple(left["files"])
    right_key = tuple(right["files"])
    key = (left_key, right_key) if left_key <= right_key else (right_key, left_key)
    if key not in cache:
        cache[key] = bool(files_disjoint.overlaps([
            {"id": "left", "files": left_key},
            {"id": "right", "files": right_key},
        ]))
    return cache[key]


def _claim(claims, waiting, in_flight, agent_rows, overlap_cache):
    """Atomically accept first claims and measure duplicates and active overlaps."""
    claimed_ids = {row["id"] for row in in_flight}
    duplicates = 0
    conflicts = 0
    for agent, row in claims:
        if row["id"] in claimed_ids:
            duplicates += 1
            continue
        conflicts += sum(
            _scope_overlap(row, active, overlap_cache) for active in in_flight
        )
        claimed_ids.add(row["id"])
        in_flight.append(row)
        agent_rows[agent] = row
        row["claimed_by"] = "agent-%d" % agent
    if claimed_ids:
        claimed_this_tick = {row["id"] for _agent, row in claims}
        waiting[:] = [row for row in waiting if row["id"] not in claimed_this_tick]
    return duplicates, conflicts


def _release(row, agent, waiting, in_flight, agent_rows):
    """Release one agent and its active scope back to the queue or landing."""
    del agent_rows[agent]
    in_flight.remove(row)
    row.pop("claimed_by", None)
    return waiting


def _advance(agent_rows, waiting, in_flight, stall_state, stalled, tick):
    """Advance service, replan the planted stall, and return landing counts."""
    completed = []
    replanned = []
    detected = 0
    for agent, row in list(agent_rows.items()):
        if agent == 0 and not stalled[0]:
            stall.update(stall_state, row["id"], False)
            if stall.replan(stall_state, row["id"]):
                stalled[0] = True
                detected = tick
                replanned.append((agent, row))
            continue
        row["remaining"] -= 1
        if row["remaining"] <= 0:
            completed.append((agent, row))

    landed = 0
    for agent, row in replanned:
        _release(row, agent, waiting, in_flight, agent_rows)
        stall.update(stall_state, row["id"], True)
        waiting.append(row)
    for agent, row in completed:
        _release(row, agent, waiting, in_flight, agent_rows)
        if row["fail_once"] and row["attempts"] == 0:
            row["attempts"] = 1
            row["remaining"] = row["service_time"]
            waiting.append(row)
        else:
            landed += 1
    return landed, detected


def _positive_integer(value, name):
    """Reject booleans and lossy coercion at the experiment boundary."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError("%s must be a positive integer" % name)


def simulate(n_agents, n_rows, seed, mode, span=DEFAULT_SPAN,
             plant_double_claim=False, scopes=None):
    """Run one seeded experiment and return its seven comparable measures.

    ``scopes`` pins the workload when supplied (the K7 table rows replay
    exactly).  By default the workload grows with the fleet: the shard policy's
    idle share then measures the policy, not the workload's 48-scope cap.
    """
    _positive_integer(n_agents, "n_agents")
    _positive_integer(n_rows, "n_rows")
    _positive_integer(span, "span")
    if mode not in ("lead", "self", "shards"):
        raise ValueError("unknown mode: %s" % mode)

    rng = random.Random(seed)
    waiting = _row_pool(n_rows, rng, scopes=scopes)
    areas, _files_per_area = _scope_shape(scopes, n_agents)
    rank_duration = _rank_ms(waiting, seed)
    in_flight = []
    agent_rows = {}
    stall_state = {}
    stalled = [False]
    overlap_cache = {}
    duplicate_claims = 0
    scope_conflicts = 0
    idle_agent_ticks = 0
    landed = 0
    tick = 0
    stall_detect_ticks = 0

    while waiting or in_flight:
        tick += 1
        idle = [agent for agent in range(n_agents) if agent not in agent_rows]
        if mode == "shards":
            claims = _shard_claims(idle, waiting, in_flight, span, overlap_cache,
                                   areas=areas)
        else:
            claims = _direct_claims(mode, idle, waiting, span)
        if plant_double_claim and tick == 1:
            claims = _plant_duplicate(claims)
        duplicates, conflicts = _claim(
            claims, waiting, in_flight, agent_rows, overlap_cache
        )
        duplicate_claims += duplicates
        scope_conflicts += conflicts
        idle_agent_ticks += n_agents - len(agent_rows)
        finished, detected = _advance(
            agent_rows, waiting, in_flight, stall_state, stalled, tick
        )
        landed += finished
        if detected and not stall_detect_ticks:
            stall_detect_ticks = detected

    return {
        "landed": landed,
        "ticks": tick,
        "idle_share": idle_agent_ticks / float(n_agents * tick),
        "duplicate_claims": duplicate_claims,
        "scope_conflicts": scope_conflicts,
        "stall_detect_ticks": stall_detect_ticks,
        "rank_ms": rank_duration,
    }


def _markdown_table(results):
    """Format ``(agents, mode, result)`` tuples as one markdown table."""
    lines = [
        "| agents | mode | landed | ticks | idle_share | duplicate_claims | scope_conflicts | stall_detect_ticks | rank_ms |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for agents, mode, result in results:
        lines.append("| %d | %s | %d | %d | %.6f | %d | %d | %d | %.6f |" % (
            agents, mode, result["landed"], result["ticks"],
            result["idle_share"], result["duplicate_claims"],
            result["scope_conflicts"], result["stall_detect_ticks"],
            result["rank_ms"],
        ))
    return "\n".join(lines)


def main(argv=None):
    """Print lead, self, and shard evidence for each requested fleet size."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--agents", default="10,100,1000")
    parser.add_argument("--rows-per-agent", type=int, default=3)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--scopes", type=int, default=None,
                        help="Pin the workload's scope count instead of letting it grow with the fleet")
    args = parser.parse_args(argv)
    agent_counts = [int(item.strip()) for item in args.agents.split(",") if item.strip()]
    results = []
    for agents in agent_counts:
        for mode in ("lead", "self", "shards"):
            result = simulate(agents, agents * args.rows_per_agent, args.seed, mode,
                              scopes=args.scopes)
            results.append((agents, mode, result))
    print(_markdown_table(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
