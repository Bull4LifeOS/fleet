// Bench for piece route-planner: route every ordered region pair (90) over the real snapshot's
// terrain road graph, timed as one batch, plus the planted triangle case (direct leg closed ->
// detour, leg named). Prints ONE JSON line:
// {"piece":"route-planner","nodes":10,"legs":18,"pairs_total":90,"pairs_routed":90,
//  "ms_90_pairs":<number>,"longest_hops":<number>,"planted_excluded_legs":["A-B"],
//  "planted_route":["A","C","B"],"planted_total_cost":12}
// Guards throw instead of printing a lying line: the snapshot graph must route all 90 pairs,
// and the planted closed leg must be excluded, named, and travelled around.
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { buildRouteGraphFromSnapshot, planAllRoutes, planRoute } from './route-planner.mjs';

const snapshot = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const graph = buildRouteGraphFromSnapshot(snapshot, { width: 1200, height: 800, seed: 7 });
if (graph.nodes.length !== 10) throw new Error(`bench: expected 10 regions, got ${graph.nodes.length}`);

const started = performance.now();
const all = planAllRoutes(graph);
const ms = performance.now() - started;
const routed = all.filter((r) => r.status === 'found');
if (all.length !== 90 || routed.length !== 90) {
  throw new Error(`bench: expected 90/90 pairs routed, got ${routed.length}/${all.length}`);
}
const longestHops = Math.max(...routed.map((r) => r.hops));

// Planted case: triangle A-B (10) vs detour A-C-B (6+6). Closing the direct leg names it in
// excludedLegs and the planner travels the detour at total cost 12.
const triangle = {
  nodes: ['A', 'B', 'C'],
  legs: [
    { a: 'A', b: 'B', cost: 10 },
    { a: 'A', b: 'C', cost: 6 },
    { a: 'C', b: 'B', cost: 6 },
  ],
};
const open = planRoute(triangle, 'A', 'B');
if (open.totalCost !== 10 || open.path.join('-') !== 'A-B') {
  throw new Error(`bench: planted baseline should be the direct leg at 10, got ${JSON.stringify(open.path)} at ${open.totalCost}`);
}
const planted = planRoute(triangle, 'A', 'B', { closedLegs: ['A-B'] });
if (planted.excludedLegs.join(',') !== 'A-B' || planted.path.join('-') !== 'A-C-B' || planted.totalCost !== 12) {
  throw new Error(`bench: planted closed-leg case wrong: ${JSON.stringify(planted)}`);
}

console.log(JSON.stringify({
  piece: 'route-planner',
  nodes: graph.nodes.length,
  legs: graph.legs.length,
  pairs_total: all.length,
  pairs_routed: routed.length,
  ms_90_pairs: Number(ms.toFixed(2)),
  longest_hops: longestHops,
  planted_excluded_legs: planted.excludedLegs,
  planted_route: planted.path,
  planted_total_cost: planted.totalCost,
}));
