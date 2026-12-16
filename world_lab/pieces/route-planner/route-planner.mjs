// Piece route-planner: the cheapest route between any two regions over the landed terrain
// road graph (pieces/terrain), as pure graph logic — no renderer, no DOM, no clock.
//
// Why this shape: the contract carries region ids but no distance, cost or edge field at all
// (src/feed/contract.js), so a leg's base cost is a labelled derivation from landed geometry:
// the Euclidean length between the two regions' patch centres on the terrain road (`from`/`to`),
// the same hypot the terrain renderer (terrain.mjs) and roadflow's `road()` already use. Flow
// and weather never invent a new base cost; they enter as multipliers on top of it (see the
// README cost model), so a route changes exactly when the detour becomes cheaper.
//
// Search: Dijkstra run from the lower-ranked endpoint to the higher (rank = node order in the
// graph), tie-broken by (total cost, hops, lexicographic path by node rank in that canonical
// orientation), then reversed for output when the caller asked the other way. Canonical
// orientation is what makes reversed routes exact mirror images with bit-equal cost — a
// source-first tie-break cannot promise that. A disconnected query is an explicit
// `{status: 'no-route', totalCost: null}` result, never a throw and never a partial route;
// only malformed input, unknown nodes/legs and bad numbers are refused, by name.
import { buildTerrain } from '../terrain/terrain.mjs';
import { pulseScaleForCount } from '../roadflow/roadflow.mjs';

const isFiniteNumber = (v) => typeof v === 'number' && Number.isFinite(v);

/** Refuse a malformed value the way the sibling pieces do: TypeError named `route-planner:`. */
function refuse(message) {
  throw new TypeError(`route-planner: ${message}`);
}

/** Refuse an id that names nothing in the graph: the caller typed a wrong name, not a dead end. */
function refuseUnknown(message) {
  throw new RangeError(`route-planner: ${message}`);
}

/** A leg multiplier: finite and > 0, because 0 would erase a leg and a negative would break Dijkstra. */
function positiveMultiplier(name, value) {
  if (!isFiniteNumber(value) || value <= 0) {
    refuse(`${name} must be a positive finite number, got ${value}`);
  }
  return value;
}

/** A point from a `{x,y}` point, an `{x,y,w,h}` rect (centre used), or an `[x,y]` pair; null if none. */
function pointOf(entry) {
  if (Array.isArray(entry)) {
    return entry.length >= 2 && isFiniteNumber(entry[0]) && isFiniteNumber(entry[1])
      ? { x: entry[0], y: entry[1] }
      : null;
  }
  if (entry && typeof entry === 'object' && isFiniteNumber(entry.x) && isFiniteNumber(entry.y)) {
    if (isFiniteNumber(entry.w) && isFiniteNumber(entry.h)) {
      return { x: entry.x + entry.w / 2, y: entry.y + entry.h / 2 };
    }
    return { x: entry.x, y: entry.y };
  }
  return null;
}

/** Node ranks of a graph input, refusing duplicate or non-string ids (rank is the tie-break). */
function nodeRanksOf(nodes) {
  if (!Array.isArray(nodes) || nodes.length === 0) refuse('graph nodes must be a non-empty array');
  const rank = new Map();
  for (const id of nodes) {
    if (typeof id !== 'string' || id === '') refuse('every node needs a non-empty string id');
    if (rank.has(id)) refuse(`duplicate node ${id}`);
    rank.set(id, rank.size);
  }
  return rank;
}

/**
 * The canonical id of the leg between two nodes: `<lower-rank>-<higher-rank>` by their order
 * in `nodes`, so a leg closed by id in either orientation is the same leg. Readable ids (not
 * hashes) because the closed-legs result names them for operators and tests.
 * @param {string} a one endpoint id
 * @param {string} b the other endpoint id
 * @param {string[]} nodes node ids whose order defines rank
 * @returns {string} canonical leg id
 */
export function legIdFor(a, b, nodes) {
  const rank = nodeRanksOf(nodes);
  if (a === b) refuse(`legIdFor needs two different nodes, got ${a} twice`);
  for (const id of [a, b]) {
    if (!rank.has(id)) refuseUnknown(`unknown node ${id}`);
  }
  return rank.get(a) < rank.get(b) ? `${a}-${b}` : `${b}-${a}`;
}

/** Canonical (lo, hi) pair by node rank, refusing endpoints that are not nodes of the graph. */
function canonicalPair(a, b, rank, context) {
  for (const id of [a, b]) {
    if (typeof id !== 'string' || !rank.has(id)) refuseUnknown(`${context} names unknown node ${id}`);
  }
  if (a === b) refuse(`${context} is a self-loop on ${a}`);
  return rank.get(a) < rank.get(b) ? [a, b] : [b, a];
}

/**
 * Validate and normalise one leg into the planner's leg shape
 * `{id, a, b, baseCost, length, shared, jobs, quests, kind, closed, flowMultiplier,
 * weatherMultiplier}` with `a`/`b` in rank order. Fresh objects only: the input is never
 * mutated (tests deep-freeze it). Base cost falls back baseCost -> cost -> length, because the
 * terrain builder writes baseCost, hand fixtures write cost, and a measured leg carries length.
 */
function normaliseLeg(raw, rank, seenIds, seenPairs) {
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) refuse('every leg must be an object');
  const aIn = raw.a ?? raw.from;
  const bIn = raw.b ?? raw.to;
  const [a, b] = canonicalPair(aIn, bIn, rank, `leg ${raw.id ?? `${aIn}-${bIn}`}`);
  // Pair presence keyed by endpoint (a -> set of b), never by `${a} ${b}`: node ids may
  // contain spaces, so 'a b'/'c' and 'a'/'b c' are different legs and must not collide.
  const seenByA = seenPairs.get(a) ?? new Set();
  if (seenByA.has(b)) refuse(`duplicate leg ${a}-${b}`);
  seenByA.add(b);
  seenPairs.set(a, seenByA);
  const id = raw.id ?? `${a}-${b}`;
  if (typeof id !== 'string' || id === '') refuse(`leg ${a}-${b} needs a non-empty string id`);
  if (seenIds.has(id)) refuse(`duplicate leg id ${id}`);
  seenIds.add(id);
  const baseCost = raw.baseCost ?? raw.cost ?? raw.length;
  if (!isFiniteNumber(baseCost) || baseCost <= 0) {
    refuse(`leg ${id} baseCost must be a positive finite number, got ${baseCost}`);
  }
  let length = null;
  if (raw.length !== undefined && raw.length !== null) {
    if (!isFiniteNumber(raw.length) || raw.length <= 0) {
      refuse(`leg ${id} length must be a positive finite number, got ${raw.length}`);
    }
    length = raw.length;
  }
  const counted = (name) => {
    const v = raw[name];
    if (v === undefined || v === null) return null;
    if (!isFiniteNumber(v) || v < 0) refuse(`leg ${id} ${name} must be a non-negative finite number, got ${v}`);
    return v;
  };
  if (raw.kind !== undefined && (typeof raw.kind !== 'string' || raw.kind === '')) {
    refuse(`leg ${id} kind must be a non-empty string`);
  }
  if (raw.closed !== undefined && typeof raw.closed !== 'boolean') {
    refuse(`leg ${id} closed must be a boolean, got ${raw.closed}`);
  }
  return {
    id,
    a,
    b,
    baseCost,
    length,
    shared: counted('shared'),
    jobs: counted('jobs'),
    quests: counted('quests'),
    kind: raw.kind ?? 'leg',
    closed: raw.closed ?? false,
    flowMultiplier: positiveMultiplier(`leg ${id} flowMultiplier`, raw.flowMultiplier ?? 1),
    weatherMultiplier: positiveMultiplier(`leg ${id} weatherMultiplier`, raw.weatherMultiplier ?? 1),
  };
}

/**
 * Raw legs of a terrain-shaped input (`{regions, roads}` from `buildTerrain`): each road's
 * base cost is its length — the hypot between its `from`/`to` patch centres, falling back to
 * the regions' own centre points when a road carries none — because the contract has no
 * distance field and both landed renderers derive length exactly this way.
 */
function terrainLegs(input) {
  if (!Array.isArray(input.regions)) refuse('terrain input regions must be an array');
  if (!Array.isArray(input.roads)) refuse('terrain input roads must be an array');
  const pointByRegion = new Map();
  for (const region of input.regions) {
    const id = typeof region === 'string' ? region : region?.id;
    if (typeof id !== 'string' || id === '') refuse('every terrain region needs a string id');
    pointByRegion.set(id, pointOf(region?.centre) ?? pointOf(region));
  }
  return input.roads.map((road) => {
    if (!road || typeof road !== 'object') refuse('every terrain road must be an object');
    const from = pointOf(road.from) ?? pointByRegion.get(road.a) ?? null;
    const to = pointOf(road.to) ?? pointByRegion.get(road.b) ?? null;
    if (!from || !to) refuse(`road ${road.a}-${road.b} has no centre points to price its length`);
    const length = Math.hypot(to.x - from.x, to.y - from.y);
    if (!isFiniteNumber(length) || length <= 0) {
      refuse(`road ${road.a}-${road.b} length must be positive, got ${length} (coincident centres?)`);
    }
    return {
      a: road.a,
      b: road.b,
      baseCost: length,
      length,
      shared: road.shared,
      jobs: road.jobs,
      quests: road.quests,
      kind: 'road',
    };
  });
}

/**
 * Build the planner's normalised graph `{nodes, legs}` from either landed shape:
 *  - a terrain output `{regions, roads}` (from `buildTerrain`), priced by centre distance, or
 *  - a generic `{nodes, legs}` where each leg is `{a, b, baseCost|cost|length, id?, closed?,
 *    flowMultiplier?, weatherMultiplier?}` (hand fixtures, tests, a Suite-side graph).
 * Legs come out sorted canonically by (rank of a, rank of b) so two builds of the same graph
 * are deep-equal. The input is never mutated. Malformed shapes, duplicate nodes/pairs/ids,
 * self-loops and unknown endpoints are refused by name.
 * @param {object} input terrain `{regions, roads}` or generic `{nodes, legs}`
 * @returns {{nodes: string[], legs: object[]}} normalised graph, fresh objects
 */
export function buildRouteGraph(input) {
  if (!input || typeof input !== 'object' || Array.isArray(input)) {
    refuse('graph must be an object: {nodes, legs} or a terrain {regions, roads}');
  }
  let nodes;
  let rawLegs;
  if (Array.isArray(input.roads) || (input.regions !== undefined && input.nodes === undefined)) {
    nodes = input.regions?.map((r) => (typeof r === 'string' ? r : r?.id));
    rawLegs = terrainLegs(input);
  } else if (input.nodes !== undefined) {
    nodes = input.nodes;
    if (!Array.isArray(input.legs)) refuse('graph legs must be an array');
    rawLegs = input.legs;
  } else {
    refuse('graph must be an object: {nodes, legs} or a terrain {regions, roads}');
  }
  const rank = nodeRanksOf(nodes);
  const seenIds = new Set();
  // a -> set of b: node ids may contain spaces, so `${a} ${b}` is not a unique pair key.
  const seenPairs = new Map();
  const legs = rawLegs.map((raw) => normaliseLeg(raw, rank, seenIds, seenPairs));
  legs.sort((x, y) => (rank.get(x.a) - rank.get(y.a)) || (rank.get(x.b) - rank.get(y.b)));
  return { nodes: [...nodes], legs };
}

/**
 * The route graph of a snapshot in one call: `buildTerrain` (same width/height/seed the scene
 * uses, so centres agree with the rendered roads) then `buildRouteGraph`. A malformed snapshot
 * is refused by the terrain piece's own checks before any graph is built.
 * @param {object} snapshot a contract Snapshot
 * @param {object} [terrainOptions] forwarded to `buildTerrain` ({width, height, seed, ...})
 * @returns {{nodes: string[], legs: object[]}} normalised graph over the snapshot's regions
 */
export function buildRouteGraphFromSnapshot(snapshot, terrainOptions = {}) {
  return buildRouteGraph(buildTerrain(snapshot, terrainOptions));
}

/**
 * Effective cost of one leg: `baseCost x flowMultiplier x weatherMultiplier`. Overrides replace
 * (never re-multiply) the leg's own multipliers, so a scenario value is the leg's price factor
 * for this query, stated once. Used by the planner for every leg it prices.
 * @param {object} leg `{baseCost|cost|length, flowMultiplier?, weatherMultiplier?}`
 * @param {{flowMultiplier?: number, weatherMultiplier?: number}} [overrides] scenario factors
 * @returns {number} effective leg cost
 */
export function effectiveLegCost(leg, overrides = {}) {
  if (!leg || typeof leg !== 'object') refuse('effectiveLegCost needs a leg object');
  const base = leg.baseCost ?? leg.cost ?? leg.length;
  if (!isFiniteNumber(base) || base <= 0) {
    refuse(`leg baseCost must be a positive finite number, got ${base}`);
  }
  const flow = positiveMultiplier('flowMultiplier', overrides?.flowMultiplier ?? leg.flowMultiplier ?? 1);
  const weather = positiveMultiplier('weatherMultiplier', overrides?.weatherMultiplier ?? leg.weatherMultiplier ?? 1);
  return base * flow * weather;
}

/**
 * Congestion multiplier for a leg carrying `count` merged road-flow crossings, reusing
 * roadflow's landed curve (`pulseScaleForCount`: 1 for a lone crossing, then
 * 1 + 0.2*log2(count), capped at 2) so the price of a busy road grows exactly as its pulse
 * does. Counts below 1 read as no congestion (x1).
 * @param {number} count merged crossings on the leg
 * @returns {number} flow multiplier in [1, 2]
 */
export function flowMultiplierForCount(count) {
  if (!isFiniteNumber(count)) refuse(`flowMultiplierForCount: count must be a finite number, got ${count}`);
  return pulseScaleForCount(count);
}

/**
 * Weather multiplier for a region load: `1 + load/100`, so a calm region (0%) leaves a leg
 * alone and a saturated one (100%) doubles it. No reading (`null`/`undefined`) is x1 — a
 * missing reading is never priced as a storm, mirroring the weather piece's "null, never 0".
 * @param {number|null} loadPct region load percentage 0-100, or null for no reading
 * @returns {number} weather multiplier in [1, 2]
 */
export function weatherMultiplierForLoad(loadPct) {
  if (loadPct === null || loadPct === undefined) return 1;
  if (!isFiniteNumber(loadPct)) refuse(`weather load must be a finite number or null, got ${loadPct}`);
  if (loadPct < 0 || loadPct > 100) refuseUnknown(`weather load out of range 0-100: ${loadPct}`);
  return 1 + loadPct / 100;
}

/** Entries of a Map or plain object as [key, value] pairs; anything else is refused by name. */
function entriesOf(value, name) {
  if (value === null || value === undefined) return [];
  if (value instanceof Map) return [...value.entries()];
  if (typeof value === 'object' && !Array.isArray(value)) return Object.entries(value);
  refuse(`${name} must be a Map or a plain object keyed by leg id`);
}

/**
 * Per-leg flow multipliers for every leg of a graph from merged-crossing counts keyed by leg
 * id (Map or object): legs with no count read x1 (no crossings measured). Unknown leg ids are
 * refused — a typo must not silently price a road as empty. Feed the result to `planRoute` as
 * its `flowByLeg` scenario.
 * @param {object} graph a graph input (see buildRouteGraph)
 * @param {Map<string, number>|Object<string, number>} countsByLeg leg id -> merged count
 * @returns {Object<string, number>} plain object leg id -> flow multiplier, all legs
 */
export function flowMultipliersByLeg(graph, countsByLeg) {
  const g = buildRouteGraph(graph);
  const known = new Set(g.legs.map((l) => l.id));
  const byLeg = new Map(g.legs.map((l) => [l.id, 1]));
  for (const [id, count] of entriesOf(countsByLeg, 'countsByLeg')) {
    if (!known.has(id)) refuseUnknown(`unknown leg ${id} in flow counts`);
    byLeg.set(id, flowMultiplierForCount(count));
  }
  return Object.fromEntries(byLeg);
}

/**
 * Per-leg weather multipliers for every leg of a graph from per-region weather: each leg takes
 * the worse (larger) multiplier of its two endpoint regions, because a storm over either end
 * slows the whole leg. Accepted weather shapes: the weather piece's `weatherByRegion` array
 * (`{region, load_pct}` entries), a Map region -> entry-or-load, or a plain object the same
 * way. Regions with no entry or no reading are x1; unknown regions are refused by name.
 * @param {object} graph a graph input (see buildRouteGraph)
 * @param {Array|Map|object} weatherByRegionInput per-region weather entries
 * @returns {Object<string, number>} plain object leg id -> weather multiplier, all legs
 */
export function weatherMultipliersByLeg(graph, weatherByRegionInput) {
  const g = buildRouteGraph(graph);
  const known = new Set(g.nodes);
  const loadOf = (entry, regionId) => {
    const load = typeof entry === 'number' ? entry : entry?.load_pct;
    return weatherMultiplierForLoad(load === undefined ? null : load);
  };
  const byRegion = new Map(g.nodes.map((id) => [id, 1]));
  const seen = new Set();
  const put = (regionId, entry) => {
    if (!known.has(regionId)) refuseUnknown(`unknown region ${regionId} in weather`);
    if (seen.has(regionId)) refuse(`duplicate weather for region ${regionId}`);
    seen.add(regionId);
    byRegion.set(regionId, loadOf(entry, regionId));
  };
  if (Array.isArray(weatherByRegionInput)) {
    for (const entry of weatherByRegionInput) {
      const regionId = entry?.region ?? entry?.regionId ?? entry?.id;
      if (typeof regionId !== 'string' || regionId === '') refuse('weather entries need a region id');
      put(regionId, entry);
    }
  } else {
    for (const [regionId, entry] of entriesOf(weatherByRegionInput, 'weatherByRegion')) {
      put(regionId, entry);
    }
  }
  const out = {};
  for (const leg of g.legs) {
    out[leg.id] = Math.max(byRegion.get(leg.a), byRegion.get(leg.b));
  }
  return out;
}

/** Resolve one closed-leg entry (id, [a,b] pair, {id}, {a,b} or {from,to}) to its leg id. */
function resolveClosedEntry(entry, graph, rank, legById, legByPair) {
  if (typeof entry === 'string') {
    if (legById.has(entry)) return entry;
    refuseUnknown(`unknown closed leg ${entry}`);
  }
  if (Array.isArray(entry)) {
    if (entry.length !== 2) refuse(`closed leg pair must name two nodes, got ${JSON.stringify(entry)}`);
    const [a, b] = canonicalPair(entry[0], entry[1], rank, `closed leg ${entry[0]}-${entry[1]}`);
    const id = legByPair.get(a)?.get(b);
    if (id === undefined) refuseUnknown(`unknown closed leg ${entry[0]}-${entry[1]}`);
    return id;
  }
  if (entry && typeof entry === 'object') {
    if (entry.id !== undefined) {
      if (legById.has(entry.id)) return entry.id;
      refuseUnknown(`unknown closed leg ${entry.id}`);
    }
    const a = entry.a ?? entry.from;
    const b = entry.b ?? entry.to;
    if (a !== undefined && b !== undefined) {
      const [lo, hi] = canonicalPair(a, b, rank, `closed leg ${a}-${b}`);
      const id = legByPair.get(lo)?.get(hi);
      if (id === undefined) refuseUnknown(`unknown closed leg ${a}-${b}`);
      return id;
    }
  }
  refuse('closedLegs entries must be a leg id, an [a, b] pair, {id}, {a, b} or {from, to}');
}

/** Scenario multipliers keyed by leg id, validated: unknown leg or bad factor is refused by name. */
function scenarioMultipliers(value, name, legById) {
  const out = new Map();
  for (const [id, multiplier] of entriesOf(value, name)) {
    if (!legById.has(id)) refuseUnknown(`unknown leg ${id} in ${name}`);
    out.set(id, positiveMultiplier(`${name} ${id}`, multiplier));
  }
  return out;
}

/** Label order: total cost, then hops, then lexicographic path by node rank (canonical). */
function compareLabels(x, y, rank) {
  if (x.cost !== y.cost) return x.cost - y.cost;
  if (x.hops !== y.hops) return x.hops - y.hops;
  const n = Math.min(x.path.length, y.path.length);
  for (let i = 0; i < n; i += 1) {
    const d = rank.get(x.path[i]) - rank.get(y.path[i]);
    if (d !== 0) return d;
  }
  return x.path.length - y.path.length;
}

/** One priced leg record for a result, in travel direction; `a`/`b` stay in canonical rank order. */
function resultLeg(leg, from, to, flowMultiplier, weatherMultiplier) {
  return {
    id: leg.id,
    from,
    to,
    a: leg.a,
    b: leg.b,
    baseCost: leg.baseCost,
    flowMultiplier,
    weatherMultiplier,
    cost: leg.baseCost * flowMultiplier * weatherMultiplier,
  };
}

/**
 * The cheapest route between two nodes of a graph.
 *
 * @param {object} graph a graph input (see buildRouteGraph); never mutated
 * @param {string} fromId start node id (unknown ids are refused)
 * @param {string} toId end node id (unknown ids are refused)
 * @param {object} [scenario] `{closedLegs, flowByLeg, weatherByLeg}`:
 *   - `closedLegs`: entries (leg id, `[a,b]` pair, `{id}`, `{a,b}` or `{from,to}`, in any
 *     orientation; string = one entry, or any iterable such as a Set) excluded before the
 *     search and named in `excludedLegs`. Legs built with `closed: true` are always excluded
 *     and named too. An entry naming no leg is refused.
 *   - `flowByLeg` / `weatherByLeg`: Map or plain object leg id -> multiplier (finite, > 0),
 *     replacing that leg's own multiplier for this query only (see `flowMultipliersByLeg` /
 *     `weatherMultipliersByLeg` to derive them from counts/loads). Unknown leg ids refused.
 * @returns {{status: 'found'|'no-route', from: string, to: string, path: string[],
 *   legs: object[], totalCost: number|null, hops: number, excludedLegs: string[],
 *   reason: null|'disconnected'}} a fresh result: `path` runs from `fromId` to `toId`, `legs`
 *   are the travel-direction records `{id, from, to, a, b, baseCost, flowMultiplier,
 *   weatherMultiplier, cost}` along it, `totalCost` is summed in canonical (lo->hi) order so
 *   reversed routes are bit-equal, `route(a,a)` is `{path:[a], legs:[], totalCost:0}`, and a
 *   disconnected pair is `{status:'no-route', path:[], legs:[], totalCost:null,
 *   reason:'disconnected'}` — a result, never a throw.
 */
export function planRoute(graph, fromId, toId, scenario = {}) {
  const g = buildRouteGraph(graph);
  const rank = new Map(g.nodes.map((id, i) => [id, i]));
  for (const id of [fromId, toId]) {
    if (typeof id !== 'string' || !rank.has(id)) refuseUnknown(`unknown node ${id}`);
  }
  const opts = scenario ?? {};
  if (typeof opts !== 'object' || Array.isArray(opts)) refuse('scenario must be an object {closedLegs, flowByLeg, weatherByLeg}');

  const legById = new Map(g.legs.map((l) => [l.id, l]));
  // Leg id by canonical endpoint pair (a, b), nested so node ids containing spaces collide
  // with nothing: 'a b'/'c' and 'a'/'b c' are different keys. A flat `${a} ${b}` key closed
  // the wrong leg for space-containing ids (pair ['a','b c'] resolved to leg ('a b','c')).
  const legByPair = new Map();
  for (const leg of g.legs) {
    let byA = legByPair.get(leg.a);
    if (!byA) {
      byA = new Map();
      legByPair.set(leg.a, byA);
    }
    byA.set(leg.b, leg.id);
  }

  const excluded = new Set(g.legs.filter((l) => l.closed).map((l) => l.id));
  const closedInput = opts.closedLegs ?? [];
  const closedEntries = typeof closedInput === 'string'
    ? [closedInput]
    : (closedInput[Symbol.iterator] ? [...closedInput] : refuse('closedLegs must be a leg id or an iterable of leg entries'));
  for (const entry of closedEntries) {
    excluded.add(resolveClosedEntry(entry, g, rank, legById, legByPair));
  }
  const excludedLegs = g.legs
    .filter((l) => excluded.has(l.id))
    .sort((x, y) => (rank.get(x.a) - rank.get(y.a)) || (rank.get(x.b) - rank.get(y.b)))
    .map((l) => l.id);

  const flowScenario = scenarioMultipliers(opts.flowByLeg, 'flowByLeg', legById);
  const weatherScenario = scenarioMultipliers(opts.weatherByLeg, 'weatherByLeg', legById);

  const base = {
    from: fromId,
    to: toId,
    excludedLegs,
  };
  if (fromId === toId) {
    return { status: 'found', ...base, path: [fromId], legs: [], totalCost: 0, hops: 0, reason: null };
  }

  const [lo, hi] = rank.get(fromId) < rank.get(toId) ? [fromId, toId] : [toId, fromId];

  // Adjacency over open legs only, neighbours in rank order so extraction is deterministic.
  const adjacency = new Map(g.nodes.map((id) => [id, []]));
  for (const leg of g.legs) {
    if (excluded.has(leg.id)) continue;
    const flow = flowScenario.get(leg.id) ?? leg.flowMultiplier;
    const weather = weatherScenario.get(leg.id) ?? leg.weatherMultiplier;
    const cost = leg.baseCost * flow * weather;
    adjacency.get(leg.a).push({ to: leg.b, leg, flow, weather, cost });
    adjacency.get(leg.b).push({ to: leg.a, leg, flow, weather, cost });
  }
  for (const list of adjacency.values()) {
    list.sort((x, y) => (rank.get(x.to) - rank.get(y.to)) || (x.leg.id < y.leg.id ? -1 : 1));
  }

  // Dijkstra over (cost, hops, canonical path). Linear extract-min is exact at this scale
  // (10 regions) and keeps the tie-break order explicit; no heap to get wrong.
  const labels = new Map([[lo, { cost: 0, hops: 0, path: [lo], legs: [] }]]);
  const settled = new Set();
  for (;;) {
    let node = null;
    let best = null;
    for (const [id, label] of labels) {
      if (settled.has(id)) continue;
      if (best === null || compareLabels(label, best, rank) < 0) {
        node = id;
        best = label;
      }
    }
    if (node === null) break;
    settled.add(node);
    for (const edge of adjacency.get(node)) {
      if (settled.has(edge.to)) continue;
      const cand = {
        cost: best.cost + edge.cost,
        hops: best.hops + 1,
        path: [...best.path, edge.to],
        legs: [...best.legs, resultLeg(edge.leg, node, edge.to, edge.flow, edge.weather)],
      };
      const current = labels.get(edge.to);
      if (current === undefined || compareLabels(cand, current, rank) < 0) {
        labels.set(edge.to, cand);
      }
    }
  }

  const label = labels.get(hi);
  if (label === undefined) {
    return { status: 'no-route', ...base, path: [], legs: [], totalCost: null, hops: 0, reason: 'disconnected' };
  }
  if (fromId === lo) {
    return { status: 'found', ...base, path: label.path, legs: label.legs, totalCost: label.cost, hops: label.hops, reason: null };
  }
  const path = [...label.path].reverse();
  const legs = [...label.legs].reverse().map((l) => ({ ...l, from: l.to, to: l.from }));
  return { status: 'found', ...base, path, legs, totalCost: label.cost, hops: label.hops, reason: null };
}

/**
 * Routes for every ordered pair of distinct nodes (90 on the 10-region graph), in node-rank
 * order: outer loop `from`, inner loop `to`, each entry exactly a `planRoute` result for the
 * one given scenario. The bench times this; a UI times one `planRoute` call instead.
 * @param {object} graph a graph input (see buildRouteGraph)
 * @param {object} [scenario] same scenario as `planRoute`
 * @returns {object[]} one result per ordered pair, deterministic order
 */
export function planAllRoutes(graph, scenario = {}) {
  const g = buildRouteGraph(graph);
  const out = [];
  for (const from of g.nodes) {
    for (const to of g.nodes) {
      if (from !== to) out.push(planRoute(g, from, to, scenario));
    }
  }
  return out;
}
