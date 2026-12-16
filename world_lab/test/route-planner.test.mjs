// Tests for pieces/route-planner: cheapest region-to-region routes over the landed terrain
// road graph. The oracle below is an independent exhaustive simple-path search written from the
// stated cost model (effective = base x flow x weather; tie-break cost, hops, canonical
// rank-lex path) — it shares no code with the planner's Dijkstra, so agreement is evidence.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {
  buildRouteGraph,
  buildRouteGraphFromSnapshot,
  planRoute,
  planAllRoutes,
  legIdFor,
  effectiveLegCost,
  flowMultiplierForCount,
  flowMultipliersByLeg,
  weatherMultiplierForLoad,
  weatherMultipliersByLeg,
} from '../pieces/route-planner/route-planner.mjs';
import { buildTerrain } from '../pieces/terrain/terrain.mjs';
import { weatherByRegion } from '../pieces/weather/weather.mjs';

const snapshot = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const TERRAIN_OPTS = { width: 1200, height: 800, seed: 7 };
const realTerrain = buildTerrain(snapshot, TERRAIN_OPTS);
const realGraph = buildRouteGraph(realTerrain);

// ---------- independent brute-force oracle (test-only, from the stated model) ----------

function oracleLegs(graph, scenario = {}) {
  const rank = new Map(graph.nodes.map((n, i) => [n, i]));
  const closed = new Set(scenario.closedLegs ?? []);
  const out = [];
  for (const leg of graph.legs) {
    const id = leg.id ?? legIdFor(leg.a, leg.b, graph.nodes);
    if (closed.has(id) || leg.closed === true) continue;
    const base = leg.baseCost ?? leg.cost;
    const flow = scenario.flowByLeg?.get?.(id) ?? scenario.flowByLeg?.[id] ?? leg.flowMultiplier ?? 1;
    const weather = scenario.weatherByLeg?.get?.(id) ?? scenario.weatherByLeg?.[id] ?? leg.weatherMultiplier ?? 1;
    out.push({ id, a: leg.a, b: leg.b, cost: base * flow * weather });
  }
  return { rank, legs: out };
}

function compareCanon(x, y, rank) {
  if (x.totalCost !== y.totalCost) return x.totalCost - y.totalCost;
  if (x.hops !== y.hops) return x.hops - y.hops;
  const px = x.path;
  const py = y.path;
  const n = Math.min(px.length, py.length);
  for (let i = 0; i < n; i += 1) {
    const d = rank.get(px[i]) - rank.get(py[i]);
    if (d !== 0) return d;
  }
  return px.length - py.length;
}

/** Exhaustive optimum from lo to hi (canonical orientation) by DFS over all simple paths. */
function oracleRoute(graph, from, to, scenario = {}) {
  const { rank, legs } = oracleLegs(graph, scenario);
  if (from === to) return { status: 'found', path: [from], legs: [], totalCost: 0, hops: 0 };
  // Canonical orientation, stated independently of the planner: whichever endpoint ranks
  // lower is the DFS source, so the winner is the min-lex of (path, reversed path).
  [from, to] = rank.get(from) < rank.get(to) ? [from, to] : [to, from];
  const adj = new Map(graph.nodes.map((n) => [n, []]));
  for (const leg of legs) {
    adj.get(leg.a).push({ to: leg.b, leg });
    adj.get(leg.b).push({ to: leg.a, leg });
  }
  let best = null;
  const dfs = (node, visited, path, used, cost) => {
    if (node === to) {
      const cand = { status: 'found', path: [...path], legs: [...used], totalCost: cost, hops: used.length };
      if (best === null || compareCanon(cand, best, rank) < 0) best = cand;
      return;
    }
    for (const { to: nxt, leg } of adj.get(node)) {
      if (visited.has(nxt)) continue;
      visited.add(nxt);
      path.push(nxt);
      used.push(leg.id);
      dfs(nxt, visited, path, used, cost + leg.cost);
      used.pop();
      path.pop();
      visited.delete(nxt);
    }
  };
  dfs(from, new Set([from]), [from], [], 0);
  if (best === null) return { status: 'no-route', path: [], legs: [], totalCost: null, hops: 0 };
  return best;
}

/** Canonical (lo->hi by node rank) view of a planner result, so mirrors compare to the oracle. */
function canonicalOf(result, graph) {
  const rank = new Map(graph.nodes.map((n, i) => [n, i]));
  if (result.status !== 'found') return result;
  const path = [...result.path];
  const forward = rank.get(path[0]) <= rank.get(path[path.length - 1]);
  if (forward) return result;
  return {
    ...result,
    path: path.reverse(),
    legs: [...result.legs].reverse().map((l) => ({ ...l, from: l.to, to: l.from })),
  };
}

function assertMatchesOracle(graph, from, to, scenario = {}, label = '') {
  const got = planRoute(graph, from, to, scenario);
  const want = oracleRoute(graph, from, to, scenario);
  assert.equal(got.status, want.status, `${label} ${from}->${to} status`);
  if (want.status === 'found') {
    const canon = canonicalOf(got, graph);
    assert.deepEqual(canon.path, want.path, `${label} ${from}->${to} canonical path`);
    assert.deepEqual(canon.legs.map((l) => l.id), want.legs, `${label} ${from}->${to} legs`);
    assert.ok(Math.abs(got.totalCost - want.totalCost) < 1e-9, `${label} ${from}->${to} cost ${got.totalCost} vs ${want.totalCost}`);
    assert.equal(got.hops, want.hops, `${label} ${from}->${to} hops`);
  } else {
    assert.equal(got.totalCost, null, `${label} ${from}->${to} no-route cost`);
    assert.deepEqual(got.path, []);
    assert.deepEqual(got.legs, []);
  }
  return got;
}

// Planted triangle: direct A-B costs 10, detour A-C-B costs 6+6=12. The direct leg stays
// cheapest while its multiplier m satisfies 10*m < 12 (m < 1.2), ties at exactly 1.2 (fewer
// hops wins, so direct), and loses above 1.2.
const triangle = {
  nodes: ['A', 'B', 'C'],
  legs: [
    { a: 'A', b: 'B', cost: 10 },
    { a: 'A', b: 'C', cost: 6 },
    { a: 'C', b: 'B', cost: 6 },
  ],
};

// ---------- DONE-WHEN 1: full graph, 90 pairs, brute-force optimal ----------

test('all 90 ordered pairs are routed on the full real graph', () => {
  assert.equal(realGraph.nodes.length, 10);
  assert.equal(realGraph.legs.length, 18);
  const all = planAllRoutes(realGraph);
  assert.equal(all.length, 90);
  assert.equal(all.filter((r) => r.status === 'found').length, 90);
  for (const r of all) {
    assert.equal(r.legs.length, r.hops);
    assert.equal(r.path.length, r.hops + 1);
    assert.equal(r.path[0], r.from);
    assert.equal(r.path[r.path.length - 1], r.to);
    // Leg chain matches the path, each leg is a real graph leg, total is its canonical sum.
    for (let i = 0; i < r.legs.length; i += 1) {
      assert.equal(r.legs[i].from, r.path[i]);
      assert.equal(r.legs[i].to, r.path[i + 1]);
    }
    const canon = canonicalOf(r, realGraph);
    const canonSum = canon.legs.reduce((s, l) => s + l.cost, 0);
    assert.ok(Math.abs(canonSum - r.totalCost) < 1e-9, `${r.from}->${r.to} total is the leg sum`);
  }
});

test('every pair on the real graph matches the brute-force oracle optimum', () => {
  for (const from of realGraph.nodes) {
    for (const to of realGraph.nodes) {
      if (from !== to) assertMatchesOracle(realGraph, from, to);
    }
  }
});

test('random planted graphs match the brute-force oracle (seeded)', () => {
  let seed = 123456789;
  const rnd = () => {
    seed = (Math.imul(seed, 1103515245) + 12345) | 0;
    return (seed >>> 0) / 4294967296;
  };
  for (let trial = 0; trial < 12; trial += 1) {
    const nodes = Array.from({ length: 7 }, (_, i) => `N${i}`);
    const legs = [];
    for (let i = 0; i < nodes.length; i += 1) {
      for (let j = i + 1; j < nodes.length; j += 1) {
        if (rnd() < 0.45) legs.push({ a: nodes[i], b: nodes[j], cost: 1 + Math.floor(rnd() * 9) });
      }
    }
    const graph = { nodes, legs };
    const flowByLeg = {};
    for (const [idx, leg] of legs.entries()) {
      if (rnd() < 0.3) flowByLeg[`${leg.a}-${leg.b}`] = [1, 1.5, 2][Math.floor(rnd() * 3)];
    }
    for (const from of nodes) {
      for (const to of nodes) {
        if (from !== to) assertMatchesOracle(graph, from, to, { flowByLeg }, `trial${trial}`);
      }
    }
  }
});

// ---------- DONE-WHEN 4: self route and mirrors ----------

test('route(a,a) is the empty route with cost 0', () => {
  for (const id of realGraph.nodes) {
    const r = planRoute(realGraph, id, id);
    assert.equal(r.status, 'found');
    assert.deepEqual(r.path, [id]);
    assert.deepEqual(r.legs, []);
    assert.equal(r.totalCost, 0);
    assert.equal(r.hops, 0);
  }
  // Even a node whose every leg is closed still routes to itself.
  const isolated = { nodes: ['A', 'B'], legs: [{ a: 'A', b: 'B', cost: 3, closed: true }] };
  const r = planRoute(isolated, 'A', 'A');
  assert.equal(r.status, 'found');
  assert.equal(r.totalCost, 0);
  assert.deepEqual(r.excludedLegs, ['A-B']);
});

test('reversed routes are mirror images with equal cost', () => {
  for (const from of realGraph.nodes) {
    for (const to of realGraph.nodes) {
      if (from === to) continue;
      const fwd = planRoute(realGraph, from, to);
      const rev = planRoute(realGraph, to, from);
      assert.equal(rev.status, fwd.status, `${from}<->${to} status`);
      assert.equal(rev.totalCost, fwd.totalCost, `${from}<->${to} exact equal cost`);
      assert.equal(rev.hops, fwd.hops);
      assert.deepEqual(rev.path, [...fwd.path].reverse(), `${from}<->${to} mirrored path`);
      assert.deepEqual(rev.legs.map((l) => l.id), fwd.legs.map((l) => l.id).reverse());
      for (let i = 0; i < fwd.legs.length; i += 1) {
        const m = rev.legs[rev.legs.length - 1 - i];
        assert.equal(m.from, fwd.legs[i].to);
        assert.equal(m.to, fwd.legs[i].from);
        assert.equal(m.cost, fwd.legs[i].cost);
      }
    }
  }
});

// ---------- DONE-WHEN 2: closing legs, re-routing, cut-set no-route ----------

test('closing a leg excludes it (named in the result) and re-routes optimally', () => {
  const base = planRoute(realGraph, 'R8', 'R10');
  assert.equal(base.status, 'found');
  assert.ok(base.legs.length >= 1);
  for (const leg of base.legs) {
    const got = planRoute(realGraph, 'R8', 'R10', { closedLegs: [leg.id] });
    assert.deepEqual(got.excludedLegs, [leg.id], 'closed leg is named');
    assert.ok(!got.legs.some((l) => l.id === leg.id), 'closed leg is not travelled');
    assert.ok(got.totalCost >= base.totalCost, 'closing a leg never improves the optimum');
    assertMatchesOracle(realGraph, 'R8', 'R10', { closedLegs: [leg.id] });
  }
  // Closed by unordered pair in either orientation, and by {a,b} object.
  const byPair = planRoute(triangle, 'A', 'B', { closedLegs: [['B', 'A']] });
  assert.deepEqual(byPair.excludedLegs, ['A-B']);
  assert.deepEqual(byPair.path, ['A', 'C', 'B']);
  const byObject = planRoute(triangle, 'A', 'B', { closedLegs: [{ from: 'B', to: 'A' }] });
  assert.deepEqual(byObject.excludedLegs, ['A-B']);
  // Closing a leg that is not on the route changes nothing but is still named.
  const unused = planRoute(realGraph, 'R8', 'R10', { closedLegs: ['R2-R10'] });
  assert.deepEqual(unused.excludedLegs, ['R2-R10']);
  assert.equal(unused.totalCost, base.totalCost);
});

test('closing a cut-set yields the explicit no-route result, never a throw', () => {
  // R2 has exactly one road (R2-R10): closing it isolates R2 (a one-leg cut-set).
  const incident = realGraph.legs.filter((l) => l.a === 'R2' || l.b === 'R2').map((l) => l.id);
  assert.deepEqual(incident, ['R2-R10']);
  let got;
  assert.doesNotThrow(() => {
    got = planRoute(realGraph, 'R1', 'R2', { closedLegs: incident });
  });
  assert.equal(got.status, 'no-route');
  assert.equal(got.totalCost, null);
  assert.deepEqual(got.path, []);
  assert.deepEqual(got.legs, []);
  assert.equal(got.hops, 0);
  assert.equal(got.reason, 'disconnected');
  assert.deepEqual(got.excludedLegs, ['R2-R10']);
  // Routes not touching the cut-set are unaffected.
  assert.equal(planRoute(realGraph, 'R1', 'R8', { closedLegs: incident }).status, 'found');
  // A bridge in a planted line graph, closed, strands everything beyond it.
  const line = {
    nodes: ['A', 'B', 'C'],
    legs: [
      { a: 'A', b: 'B', cost: 1 },
      { a: 'B', b: 'C', cost: 1 },
    ],
  };
  const stranded = planRoute(line, 'A', 'C', { closedLegs: ['B-C'] });
  assert.equal(stranded.status, 'no-route');
  assert.equal(stranded.totalCost, null);
  // A disconnected graph: explicit no-route both ways, self-route still found.
  const split = { nodes: ['A', 'B', 'Z'], legs: [{ a: 'A', b: 'B', cost: 1 }] };
  assert.equal(planRoute(split, 'A', 'Z').status, 'no-route');
  assert.equal(planRoute(split, 'Z', 'A').status, 'no-route');
  assert.equal(planRoute(split, 'Z', 'Z').status, 'found');
});

// ---------- DONE-WHEN 2 (cont.): space-containing node ids resolve leg pairs unambiguously ----------

test('closing a pair that names no leg is refused even when a space-joined key collides', () => {
  // Nodes 'a', 'b c', 'a b', 'c' with the single leg ('a b','c') -> id 'a b-c'.
  // The space-joined pair key 'a b c' collides with the absent pair ('a','b c'): the flat
  // `${a} ${b}` index resolved closing ['a','b c'] to leg 'a b-c' instead of refusing an
  // unknown leg. Pair keys are now the endpoint pair (a, b), so no collision and a refusal.
  const g = buildRouteGraph({
    nodes: ['a', 'b c', 'a b', 'c'],
    legs: [{ a: 'a b', b: 'c', cost: 1 }],
  });
  assert.throws(
    () => planRoute(g, 'a', 'b c', { closedLegs: [['a', 'b c']] }),
    /route-planner:.*unknown closed leg/,
  );
  // The real leg still resolves and closes by its own pair.
  const closed = planRoute(g, 'a b', 'c', { closedLegs: [['a b', 'c']] });
  assert.deepEqual(closed.excludedLegs, ['a b-c']);
  assert.equal(closed.status, 'no-route');
  assert.deepEqual(closed.path, []);
});

test('distinct legs whose space-joined pair keys collide both build and close by their own pair', () => {
  // ('a b','c') and ('a','b c') both join to 'a b c' but are different legs over four
  // different nodes: the pair index must not reject one as a duplicate, and each closes
  // by its own pair while the other leg's route stays intact.
  const g = buildRouteGraph({
    nodes: ['a', 'b c', 'a b', 'c'],
    legs: [
      { a: 'a b', b: 'c', cost: 1 },
      { a: 'a', b: 'b c', cost: 2 },
    ],
  });
  assert.deepEqual(
    g.legs.map((l) => [l.id, l.a, l.b]).sort((x, y) => (x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0)),
    [
      ['a b-c', 'a b', 'c'],
      ['a-b c', 'a', 'b c'],
    ],
  );
  const closeFirst = planRoute(g, 'a', 'b c', { closedLegs: [['a', 'b c']] });
  assert.deepEqual(closeFirst.excludedLegs, ['a-b c']);
  assert.equal(closeFirst.status, 'no-route');
  const closeSecond = planRoute(g, 'a b', 'c', { closedLegs: [['a b', 'c']] });
  assert.deepEqual(closeSecond.excludedLegs, ['a b-c']);
  assert.equal(closeSecond.status, 'no-route');
  assert.deepEqual(planRoute(g, 'a b', 'c', { closedLegs: [['a', 'b c']] }).path, ['a b', 'c']);
  assert.deepEqual(planRoute(g, 'a', 'b c', { closedLegs: [['a b', 'c']] }).path, ['a', 'b c']);
});

// ---------- DONE-WHEN 3: flow/weather threshold, both directions ----------

test('flow costs flip the route exactly when the cheaper-through-detour condition holds', () => {
  // Direct leg A-B = 10*m; detour = 12. Direct wins iff m < 1.2, ties at 1.2 (fewer hops).
  const cases = [
    [1, ['A', 'B']],
    [1.1, ['A', 'B']],
    [1.2, ['A', 'B']],
    [1.21, ['A', 'C', 'B']],
    [1.5, ['A', 'C', 'B']],
    [3, ['A', 'C', 'B']],
  ];
  for (const [m, wantPath] of cases) {
    const r = planRoute(triangle, 'A', 'B', { flowByLeg: { 'A-B': m } });
    assert.deepEqual(r.path, wantPath, `flow x${m}`);
    assertMatchesOracle(triangle, 'A', 'B', { flowByLeg: { 'A-B': m } });
  }
  // Congesting the detour flips it back: direct 10*1.5=15 vs detour 6*2+6=18.
  const back = planRoute(triangle, 'A', 'B', { flowByLeg: { 'A-B': 1.5, 'A-C': 2 } });
  assert.deepEqual(back.path, ['A', 'B']);
  assert.equal(back.totalCost, 15);
});

test('weather costs flip the route exactly at the same threshold, in both orders', () => {
  for (const [m, wantAB] of [[1.1, ['A', 'B']], [1.2, ['A', 'B']], [1.5, ['A', 'C', 'B']]]) {
    const fwd = planRoute(triangle, 'A', 'B', { weatherByLeg: { 'A-B': m } });
    assert.deepEqual(fwd.path, wantAB, `weather x${m} A->B`);
    const rev = planRoute(triangle, 'B', 'A', { weatherByLeg: { 'A-B': m } });
    assert.deepEqual(rev.path, [...wantAB].reverse(), `weather x${m} B->A both orders`);
    assert.equal(rev.totalCost, fwd.totalCost);
  }
  // Flow in the reverse order too (mirror of the exact-cost condition).
  const revFlow = planRoute(triangle, 'B', 'A', { flowByLeg: { 'A-B': 1.5 } });
  assert.deepEqual(revFlow.path, ['B', 'C', 'A']);
  assert.equal(revFlow.totalCost, 12);
  const fwdFlow = planRoute(triangle, 'A', 'B', { flowByLeg: { 'A-B': 1.5 } });
  assert.deepEqual(fwdFlow.path, ['A', 'C', 'B']);
  assert.equal(fwdFlow.totalCost, 12);
});

test('derived flow and weather helpers feed the same threshold condition', () => {
  // roadflow's landed curve: count 1 -> x1 (direct 10 < 12); count 16 -> x1.8 (18 > 12, detour).
  assert.equal(flowMultiplierForCount(1), 1);
  assert.equal(flowMultiplierForCount(16), 1.8);
  assert.equal(flowMultiplierForCount(1024), 2);
  const counts = flowMultipliersByLeg(triangle, { 'A-B': 16 });
  assert.deepEqual(planRoute(triangle, 'A', 'B', { flowByLeg: counts }).path, ['A', 'C', 'B']);
  const calm = flowMultipliersByLeg(triangle, { 'A-B': 1 });
  assert.deepEqual(planRoute(triangle, 'A', 'B', { flowByLeg: calm }).path, ['A', 'B']);
  // Weather load: 0% -> x1; 100% -> x2 (direct 20 > 12, detour). A leg takes its worse endpoint.
  assert.equal(weatherMultiplierForLoad(null), 1);
  assert.equal(weatherMultiplierForLoad(0), 1);
  assert.equal(weatherMultiplierForLoad(50), 1.5);
  assert.equal(weatherMultiplierForLoad(100), 2);
  const storm = weatherMultipliersByLeg(triangle, [{ region: 'A', load_pct: 100 }]);
  assert.deepEqual(storm, { 'A-B': 2, 'A-C': 2, 'B-C': 1 });
  assert.deepEqual(planRoute(triangle, 'A', 'B', { weatherByLeg: storm }).path, ['A', 'C', 'B']);
});

// ---------- builders ----------

test('buildRouteGraph turns terrain roads into canonical legs priced by length', () => {
  assert.deepEqual(realGraph.nodes, ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9', 'R10']);
  const roadById = new Map(realTerrain.roads.map((r) => [legIdFor(r.a, r.b, realGraph.nodes), r]));
  assert.equal(realGraph.legs.length, roadById.size);
  for (const leg of realGraph.legs) {
    const road = roadById.get(leg.id);
    assert.ok(road, `${leg.id} is a terrain road`);
    const len = Math.hypot(road.to.x - road.from.x, road.to.y - road.from.y);
    assert.ok(Math.abs(leg.baseCost - len) < 1e-9, `${leg.id} baseCost is its length`);
    assert.equal(leg.shared, road.shared);
    assert.equal(leg.jobs, road.jobs);
    assert.equal(leg.quests, road.quests);
  }
  assert.equal(legIdFor('R10', 'R2', realGraph.nodes), 'R2-R10', 'ids are canonical by node rank');
});

test('buildRouteGraphFromSnapshot matches buildRouteGraph(buildTerrain(...))', () => {
  assert.deepEqual(buildRouteGraphFromSnapshot(snapshot, TERRAIN_OPTS), realGraph);
});

test('generic graphs are normalised: cost alias, canonical orientation, generated ids', () => {
  const g = buildRouteGraph({
    nodes: ['X', 'Y'],
    legs: [{ a: 'Y', b: 'X', cost: 4 }],
  });
  assert.deepEqual(g.legs, [
    { id: 'X-Y', a: 'X', b: 'Y', baseCost: 4, length: null, shared: null, jobs: null, quests: null, kind: 'leg', closed: false, flowMultiplier: 1, weatherMultiplier: 1 },
  ]);
  const r = planRoute(g, 'Y', 'X');
  assert.deepEqual(r.path, ['Y', 'X']);
  assert.deepEqual(r.legs[0], {
    id: 'X-Y', from: 'Y', to: 'X', a: 'X', b: 'Y', baseCost: 4, flowMultiplier: 1, weatherMultiplier: 1, cost: 4,
  });
});

test('effectiveLegCost applies flow and weather multipliers to the base cost', () => {
  assert.equal(effectiveLegCost({ baseCost: 10 }), 10);
  assert.equal(effectiveLegCost({ baseCost: 10, flowMultiplier: 1.5, weatherMultiplier: 2 }), 30);
  assert.equal(effectiveLegCost({ cost: 10 }, { flowMultiplier: 0.5 }), 5);
  assert.throws(() => effectiveLegCost({ baseCost: 0 }), /route-planner:/);
});

test('leg-level multipliers and statically closed legs are honoured and named', () => {
  const g = {
    nodes: ['A', 'B', 'C'],
    legs: [
      { a: 'A', b: 'B', cost: 10, weatherMultiplier: 2 },
      { a: 'A', b: 'C', cost: 6 },
      { a: 'C', b: 'B', cost: 6, closed: true },
    ],
  };
  const r = planRoute(g, 'A', 'B');
  assert.deepEqual(r.path, ['A', 'B']); // detour's B-leg is closed; direct 20 is the only way
  assert.equal(r.totalCost, 20);
  assert.deepEqual(r.excludedLegs, ['B-C']);
  assert.equal(r.legs[0].weatherMultiplier, 2);
  // A scenario multiplier replaces (does not re-multiply) the leg-level one.
  const replaced = planRoute(g, 'A', 'B', { weatherByLeg: { 'A-B': 1 } });
  assert.equal(replaced.totalCost, 10);
});

test('real weather scenario: legs touching the loaded region cost more and stay optimal', () => {
  const entries = weatherByRegion(snapshot);
  const multipliers = weatherMultipliersByLeg(realGraph, entries);
  for (const leg of realGraph.legs) {
    const touchingR7 = leg.a === 'R7' || leg.b === 'R7';
    assert.equal(multipliers[leg.id] > 1, touchingR7, `${leg.id} weather > 1 iff it touches R7`);
  }
  for (const [from, to] of [['R4', 'R10'], ['R1', 'R9'], ['R8', 'R2']]) {
    assertMatchesOracle(realGraph, from, to, { weatherByLeg: multipliers, closedLegs: ['R8-R10'] });
  }
});

test('planAllRoutes is deterministic, ordered, and 90 on the real graph', () => {
  const all = planAllRoutes(realGraph, { closedLegs: ['R2-R10'] });
  assert.equal(all.length, 90);
  assert.equal(all[0].from, 'R1');
  assert.equal(all[0].to, 'R2');
  assert.equal(all[0].status, 'no-route', 'R2 is cut off by the closed leg');
  assert.equal(all.filter((r) => r.status === 'no-route').length, 18, 'every pair touching R2');
  assert.deepEqual(planAllRoutes(realGraph).map((r) => `${r.from}>${r.to}`), all.map((r) => `${r.from}>${r.to}`));
});

// ---------- validation: refusals name the bad input, no-route never throws ----------

test('unknown nodes, legs and bad costs are refused by name', () => {
  assert.throws(() => planRoute(realGraph, 'R1', 'NOWHERE'), /route-planner:.*NOWHERE/);
  assert.throws(() => planRoute(realGraph, 'NOWHERE', 'NOWHERE'), /route-planner:.*NOWHERE/);
  assert.throws(() => planRoute(realGraph, 'R1', 'R2', { closedLegs: ['R1-R9'] }), /route-planner:.*R1-R9/);
  assert.throws(() => planRoute(realGraph, 'R1', 'R2', { flowByLeg: { 'R1-R9': 2 } }), /route-planner:.*R1-R9/);
  assert.throws(() => planRoute(realGraph, 'R1', 'R2', { weatherByLeg: { 'R1-R2': 2 } }), /route-planner:.*R1-R2/);
  for (const bad of [0, -1, NaN, Infinity, 'x', null]) {
    assert.throws(
      () => planRoute({ nodes: ['A', 'B'], legs: [{ a: 'A', b: 'B', cost: bad }] }, 'A', 'B'),
      /route-planner:/,
      `cost ${bad}`,
    );
    assert.throws(
      () => planRoute(triangle, 'A', 'B', { flowByLeg: { 'A-B': bad } }),
      /route-planner:/,
      `flow ${bad}`,
    );
  }
  assert.throws(() => weatherMultiplierForLoad(-1), /route-planner:/);
  assert.throws(() => weatherMultiplierForLoad(101), /route-planner:/);
  assert.throws(() => weatherMultiplierForLoad(NaN), /route-planner:/);
  assert.throws(() => flowMultiplierForCount(NaN), /route-planner:/);
});

test('malformed graphs are refused: duplicate nodes, duplicate pairs, self-loops, unknown endpoints', () => {
  assert.throws(() => buildRouteGraph({ nodes: ['A', 'A'], legs: [] }), /route-planner:.*duplicate.*A/);
  assert.throws(
    () => buildRouteGraph({ nodes: ['A', 'B'], legs: [{ a: 'A', b: 'B', cost: 1 }, { a: 'B', b: 'A', cost: 2 }] }),
    /route-planner:.*duplicate.*A-B/,
  );
  assert.throws(
    () => buildRouteGraph({ nodes: ['A'], legs: [{ a: 'A', b: 'A', cost: 1 }] }),
    /route-planner:.*self-loop/,
  );
  assert.throws(
    () => buildRouteGraph({ nodes: ['A'], legs: [{ a: 'A', b: 'B', cost: 1 }] }),
    /route-planner:.*B/,
  );
  assert.throws(
    () => buildRouteGraph({ nodes: ['A', 'B'], legs: [{ id: 'x', a: 'A', b: 'B', cost: 1 }, { id: 'x', a: 'A', b: 'B', cost: 1 }] }),
    /route-planner:/,
  );
  assert.throws(() => buildRouteGraph(null), /route-planner:/);
  assert.throws(() => buildRouteGraph({ regions: [{ id: 'A' }], roads: [{ a: 'A', b: 'B' }] }), /route-planner:.*B/);
});

test('the planner is pure: inputs are never mutated and results are fresh', () => {
  const frozenGraph = {
    nodes: ['A', 'B', 'C'],
    legs: [
      { a: 'A', b: 'B', cost: 10 },
      { a: 'A', b: 'C', cost: 6 },
      { a: 'C', b: 'B', cost: 6 },
    ],
  };
  const before = JSON.stringify(frozenGraph);
  const deepFreeze = (v) => {
    if (v && typeof v === 'object') {
      for (const child of Object.values(v)) deepFreeze(child);
      Object.freeze(v);
    }
    return v;
  };
  deepFreeze(frozenGraph);
  const r1 = planRoute(frozenGraph, 'A', 'B', { flowByLeg: { 'A-B': 1.5 } });
  assert.deepEqual(r1.path, ['A', 'C', 'B']);
  assert.equal(JSON.stringify(frozenGraph), before);
  r1.legs[0].cost = 999;
  r1.path.push('Z');
  const r2 = planRoute(frozenGraph, 'A', 'B', { flowByLeg: { 'A-B': 1.5 } });
  assert.equal(r2.legs[0].cost, 6);
  assert.deepEqual(r2.path, ['A', 'C', 'B']);
});

test('every documented input form resolves: string/Set closures, Map multipliers, helper refusals', () => {
  // Bare-string and Set closedLegs, and the {id} entry form, all name the same leg.
  assert.deepEqual(planRoute(triangle, 'A', 'B', { closedLegs: 'A-B' }).excludedLegs, ['A-B']);
  assert.deepEqual(planRoute(triangle, 'A', 'B', { closedLegs: new Set(['A-B']) }).excludedLegs, ['A-B']);
  assert.deepEqual(planRoute(triangle, 'A', 'B', { closedLegs: [{ id: 'A-B' }] }).excludedLegs, ['A-B']);
  // Map-form scenario multipliers price identically to the object form.
  const byMap = planRoute(triangle, 'A', 'B', { flowByLeg: new Map([['A-B', 1.5]]) });
  assert.deepEqual(byMap.path, ['A', 'C', 'B']);
  const byMapWeather = planRoute(triangle, 'A', 'B', { weatherByLeg: new Map([['A-B', 1.5]]) });
  assert.deepEqual(byMapWeather.path, ['A', 'C', 'B']);
  // Map-form counts and object/Map-form weather entries feed the helpers.
  assert.equal(flowMultipliersByLeg(triangle, new Map([['A-B', 16]]))['A-B'], 1.8);
  assert.deepEqual(weatherMultipliersByLeg(triangle, { A: { load_pct: 100 } }), { 'A-B': 2, 'A-C': 2, 'B-C': 1 });
  assert.deepEqual(weatherMultipliersByLeg(triangle, new Map([['A', 100]])), { 'A-B': 2, 'A-C': 2, 'B-C': 1 });
  // Helper refusals name the bad key, including a duplicate weather region at load 0.
  assert.throws(() => flowMultipliersByLeg(triangle, { 'A-Z': 4 }), /route-planner:.*A-Z/);
  assert.throws(() => weatherMultipliersByLeg(triangle, [{ region: 'Z', load_pct: 10 }]), /route-planner:.*Z/);
  assert.throws(
    () => weatherMultipliersByLeg(triangle, [{ region: 'A', load_pct: 0 }, { region: 'A', load_pct: 0 }]),
    /route-planner:.*duplicate.*A/,
  );
  // legIdFor refusals: unknown node and self-pair.
  assert.throws(() => legIdFor('A', 'Z', triangle.nodes), /route-planner:.*Z/);
  assert.throws(() => legIdFor('A', 'A', triangle.nodes), /route-planner:/);
});

test('terrain roads without from/to price from region centres; README example routes are pinned', () => {
  const fallback = buildRouteGraph({
    regions: [
      { id: 'A', centre: { x: 0, y: 0 } },
      { id: 'B', centre: { x: 3, y: 4 } },
    ],
    roads: [{ a: 'A', b: 'B', shared: 2, jobs: 1, quests: 1 }],
  });
  assert.equal(fallback.legs[0].baseCost, 5);
  assert.equal(fallback.legs[0].shared, 2);
  // The exact routes and costs quoted in the README, pinned so they cannot go stale silently.
  const direct = planRoute(realGraph, 'R8', 'R10');
  assert.deepEqual(direct.path, ['R8', 'R10']);
  assert.ok(Math.abs(direct.totalCost - 924.4) < 0.05, `R8->R10 cost ${direct.totalCost}`);
  const viaHub = planRoute(realGraph, 'R2', 'R3');
  assert.deepEqual(viaHub.path, ['R2', 'R10', 'R3']);
  assert.ok(Math.abs(viaHub.totalCost - 1007.1) < 0.05, `R2->R3 cost ${viaHub.totalCost}`);
  const longest = planRoute(realGraph, 'R3', 'R6');
  assert.deepEqual(longest.path, ['R3', 'R4', 'R5', 'R6']);
  assert.equal(longest.hops, 3);
  assert.ok(Math.abs(longest.totalCost - 1088.0) < 0.05, `R3->R6 cost ${longest.totalCost}`);
  // The R7 load behind the README weather figure (54.52), from the landed weather piece.
  const entries = weatherByRegion(snapshot);
  assert.equal(entries.length, 1);
  assert.equal(entries[0].region, 'R7');
  assert.ok(Math.abs(entries[0].load_pct - 54.52) < 0.01, `R7 load ${entries[0].load_pct}`);
});
