// The label budget (row SL-X W-world-g06, 2026-12-16): at most 40 CSS2D labels on the world map, by priority.
//
// With 77+ units and two dozen fires, labelling everything drowns the map. This pure ranker decides which
// labels survive: fires first, then working units, then ready quests, then the rest; inside a tier a RED
// fire beats an AMBER one, a higher score beats a lower one, and (when a focus/camera point is given) the
// nearer label beats the farther. Labels too far from the focus, outside the viewport, or overlapping a
// label that already won are culled. The CSS2D layer (css2d.mjs) shows only this ranked set.
//
// Pure logic only: no DOM, no three.js, no clock. The same ranker runs in the bench, the tests, and the
// Suite port. Positions are the 2D layout coordinates of pieces/layout (no position exists in the contract).
import { firesFrom } from '../../src/feed/contract.js';

/** The hard budget: never more than this many labels visible at once, whatever a caller asks for. */
export const MAX_LABELS = 40;

/** Priority tiers, best first. A candidate's tier is resolved by `tierOf` below. */
export const TIERS = Object.freeze({ fire: 0, working: 1, ready: 2, rest: 3 });

const TIER_NAMES = Object.freeze(['fire', 'working', 'ready', 'rest']);
const LEVEL_RANK = Object.freeze({ RED: 0, AMBER: 1 });

const isFiniteNumber = (v) => typeof v === 'number' && Number.isFinite(v);

/**
 * The priority tier index (0 best .. 3 rest) of one candidate.
 * Explicit `tier` wins (an own name in TIERS or an integer 0..3); otherwise the tier is inferred:
 * a fire (`kind:'fire'`), a working unit (`alive:'working'`), a ready quest (`status:'todo'` or
 * `ready:true` - the contract has no READY status, see the README CONTRACT ASK), else the rest.
 * @param {object} c a label candidate
 * @returns {number} 0..3
 */
export function tierOf(c) {
  if (!c || typeof c !== 'object') throw new TypeError('labels: candidate must be an object');
  if (c.tier !== undefined) {
    // hasOwn, not `in`: an inherited name ('toString', 'constructor', '__proto__') is a bad tier, never an inherited member.
    if (typeof c.tier === 'string' && Object.hasOwn(TIERS, c.tier)) return TIERS[c.tier];
    if (Number.isInteger(c.tier) && c.tier >= 0 && c.tier <= 3) return c.tier;
    throw new TypeError(`labels: bad tier ${JSON.stringify(c.tier)} on ${c.id ?? '?'}`);
  }
  const kind = c.kind ?? c.category;
  if (kind === 'fire' || (c.source !== undefined && (c.level === 'RED' || c.level === 'AMBER'))) return TIERS.fire;
  if (c.alive === 'working' || kind === 'working') return TIERS.working;
  if (c.ready === true || kind === 'ready' || c.status === 'ready' || c.status === 'todo') return TIERS.ready;
  return TIERS.rest;
}

/**
 * One label box centred on (x, y): does it overlap `b` (expanded by `gap` on every side)?
 * Touching edges do not overlap, so a grid of exactly abutting labels all survive.
 * @param {{x:number,y:number,w:number,h:number}} a
 * @param {{x:number,y:number,w:number,h:number}} b
 * @param {number} [gap] extra clearance required between boxes
 * @returns {boolean}
 */
export function boxesOverlap(a, b, gap = 0) {
  const g = isFiniteNumber(gap) && gap > 0 ? gap : 0;
  return Math.abs(a.x - b.x) * 2 < a.w + b.w + 2 * g && Math.abs(a.y - b.y) * 2 < a.h + b.h + 2 * g;
}

/**
 * Validate and normalise one candidate into the ranker's working shape. Throws on a missing id or a
 * non-finite position so a bad feed is refused here instead of silently mis-ranking. Box size falls
 * back to the caller's label size, then to 96x22 (a typical one-line label at map scale).
 * @param {object} c
 * @param {number} index position in the caller's list (the final, stable tie-break)
 * @param {{labelW:number,labelH:number}} dflt
 */
function normalise(c, index, dflt) {
  if (!c || typeof c !== 'object') throw new TypeError(`labels: candidate ${index} must be an object`);
  if (typeof c.id !== 'string' || c.id === '') throw new TypeError(`labels: candidate ${index} needs a string id`);
  if (!isFiniteNumber(c.x) || !isFiniteNumber(c.y)) {
    throw new TypeError(`labels: candidate ${c.id} needs finite x and y`);
  }
  const w = isFiniteNumber(c.w) ? c.w : isFiniteNumber(c.width) ? c.width : dflt.labelW;
  const h = isFiniteNumber(c.h) ? c.h : isFiniteNumber(c.height) ? c.height : dflt.labelH;
  if (!(w > 0) || !(h > 0)) throw new TypeError(`labels: candidate ${c.id} needs a positive box size`);
  const score = isFiniteNumber(c.priority) ? c.priority : isFiniteNumber(c.score) ? c.score : 0;
  const tier = tierOf(c);
  return {
    ...c,
    id: c.id,
    text: typeof c.text === 'string' && c.text !== '' ? c.text : c.id,
    tier,
    tierName: TIER_NAMES[tier],
    level: typeof c.level === 'string' ? c.level : null,
    score,
    x: c.x,
    y: c.y,
    w,
    h,
    index,
  };
}

/**
 * The focus point of a camera/viewport option: `{x, y}`, or a three-style `{x, z}` ground point.
 * @param {object|undefined} p
 * @returns {{x:number,y:number}|null}
 */
function focusPoint(p) {
  if (!p || typeof p !== 'object') return null;
  if (isFiniteNumber(p.x) && isFiniteNumber(p.y)) return { x: p.x, y: p.y };
  if (isFiniteNumber(p.x) && isFiniteNumber(p.z)) return { x: p.x, y: p.z };
  return null;
}

/**
 * Rank label candidates and keep at most MAX_LABELS that do not overlap.
 *
 * Order (best first): tier (fire, working, ready, rest), then RED before AMBER, then higher
 * `priority`/`score`, then nearer the focus when one is given, then input order. Culling, in order:
 * candidates beyond `maxDistance` from the focus, candidates whose centre is outside `viewport`
 * (centre-based `{x, y, w, h}` in the same coordinates), and any candidate overlapping an accepted
 * one (with `gap` clearance). The cap is MAX_LABELS even when `max` asks for more; a smaller `max`
 * is honoured. Inputs are never mutated.
 *
 * @param {object[]} candidates each `{id, x, y, text?, tier?/kind?, level?, priority?/score?, w?/width?, h?/height?}`
 * @param {object} [options] `{max?, focus?/camera?, maxDistance?/radius?, viewport?, labelW?, labelH?, gap?}`
 * @returns {object[]} the surviving labels, best first, at most MAX_LABELS of them
 */
export function rankLabels(candidates, options = {}) {
  if (!Array.isArray(candidates)) throw new TypeError('labels: candidates must be an array');
  const opts = options ?? {};
  const maxRaw = opts.max ?? opts.limit ?? MAX_LABELS;
  if (!isFiniteNumber(maxRaw) || maxRaw < 0) throw new TypeError('labels: max must be a finite number >= 0');
  const max = Math.min(Math.floor(maxRaw), MAX_LABELS);
  if (max === 0 || candidates.length === 0) return [];
  const dflt = {
    labelW: isFiniteNumber(opts.labelW) && opts.labelW > 0 ? opts.labelW : 96,
    labelH: isFiniteNumber(opts.labelH) && opts.labelH > 0 ? opts.labelH : 22,
  };
  const gap = isFiniteNumber(opts.gap) && opts.gap > 0 ? opts.gap : 0;
  const focus = focusPoint(opts.focus ?? opts.camera);
  const maxDistance = isFiniteNumber(opts.maxDistance) ? opts.maxDistance
    : isFiniteNumber(opts.radius) ? opts.radius : null;
  if (maxDistance !== null && maxDistance < 0) throw new TypeError('labels: maxDistance must be >= 0');
  let viewport = null;
  if (opts.viewport != null) {
    const v = opts.viewport;
    const vw = isFiniteNumber(v.w) ? v.w : v.width;
    const vh = isFiniteNumber(v.h) ? v.h : v.height;
    if (!isFiniteNumber(v.x) || !isFiniteNumber(v.y) || !(vw > 0) || !(vh > 0)) {
      throw new TypeError('labels: viewport needs finite x, y and positive w/h');
    }
    viewport = { x: v.x, y: v.y, w: vw, h: vh };
  }

  const seen = new Set();
  const items = candidates.map((c, i) => {
    const n = normalise(c, i, dflt);
    if (seen.has(n.id)) throw new TypeError(`labels: duplicate candidate id ${n.id}`);
    seen.add(n.id);
    n.dist = focus ? Math.hypot(n.x - focus.x, n.y - focus.y) : null;
    return n;
  });

  const visible = items.filter((n) => {
    if (focus && maxDistance !== null && n.dist > maxDistance) return false;
    if (viewport) {
      if (Math.abs(n.x - viewport.x) * 2 > viewport.w || Math.abs(n.y - viewport.y) * 2 > viewport.h) return false;
    }
    return true;
  });

  visible.sort((a, b) =>
    a.tier - b.tier
    || (LEVEL_RANK[a.level] ?? 2) - (LEVEL_RANK[b.level] ?? 2)
    || b.score - a.score
    || ((a.dist ?? 0) - (b.dist ?? 0))
    || a.index - b.index);

  const kept = [];
  for (const n of visible) {
    if (kept.length >= max) break;
    if (kept.some((k) => boxesOverlap(n, k, gap))) continue;
    kept.push(n);
  }
  return kept;
}

/**
 * Build label candidates from a real snapshot the way the map would label it. Anchors come from
 * `layout(snapshot)` (pieces/layout): a unit fire sits on its unit, everything else on its region
 * centre, with same-region infrastructure fires spread by a deterministic per-region offset so the
 * overlap culler - not the anchor - decides which of them is visible. A record that is already a
 * fire (a stopped unit, a blocked quest, a non-GREEN meter, a not-ok machine) is labelled once, as
 * the fire. Jobs are not labelled: they carry no place on the map. Quest text is the title, cut to
 * 40 characters; a `todo` quest is the ready tier (see the README CONTRACT ASK).
 * @param {import('../../src/feed/contract.js').Snapshot} snapshot
 * @param {{regions: object[], units: object[]}} layoutResult output of layout(snapshot)
 * @param {object} [options] `{fires?}` to reuse an already-derived fire list
 * @returns {object[]} candidates for rankLabels, in fire, unit, quest, meter, machine order
 */
export function candidatesFrom(snapshot, layoutResult, options = {}) {
  if (!snapshot || typeof snapshot !== 'object') throw new TypeError('labels: snapshot must be an object');
  if (!layoutResult || !Array.isArray(layoutResult.regions) || !Array.isArray(layoutResult.units)) {
    throw new TypeError('labels: layoutResult must be layout(snapshot) output {regions, units}');
  }
  const unitPos = new Map(layoutResult.units.map((u) => [u.id, u]));
  const regionCentre = new Map(layoutResult.regions.map((r) => [r.id, { x: r.x + r.w / 2, y: r.y + r.h / 2 }]));
  const centreOf = (region) => regionCentre.get(region) ?? { x: 0, y: 0 };
  const fires = options.fires ?? firesFrom(snapshot);
  if (!Array.isArray(fires)) throw new TypeError('labels: fires must be an array');

  const out = [];
  const firedRefs = new Set();
  const perRegion = new Map();
  for (const f of fires) {
    firedRefs.add(`${f.source}:${f.ref}`);
    let base;
    if (f.source === 'unit' && unitPos.has(f.ref)) {
      const u = unitPos.get(f.ref);
      base = { x: u.x, y: u.y };
    } else {
      const c = centreOf(f.region);
      const n = perRegion.get(f.region) ?? 0;
      perRegion.set(f.region, n + 1);
      base = { x: c.x + ((n * 37) % 81) - 40, y: c.y + (((n * 53) % 61) - 30) };
    }
    out.push({
      id: f.id, text: `${f.level} ${f.id}`, kind: 'fire', tier: 'fire',
      level: f.level, region: f.region, source: f.source, ref: f.ref,
      x: base.x, y: base.y,
    });
  }

  for (const u of snapshot.units ?? []) {
    if (firedRefs.has(`unit:${u.id}`)) continue;
    const p = unitPos.get(u.id);
    if (!p) continue;
    out.push({
      id: `unit:${u.id}`, text: u.id, kind: 'unit', alive: u.alive,
      tier: u.alive === 'working' ? 'working' : 'rest',
      score: isFiniteNumber(u.rating) ? u.rating : isFiniteNumber(u.score) ? u.score : 0,
      region: u.region, x: p.x, y: p.y,
    });
  }

  for (const q of snapshot.quests ?? []) {
    if (firedRefs.has(`quest:${q.id}`)) continue;
    const c = centreOf(q.region);
    const title = typeof q.title === 'string' ? q.title : q.id;
    out.push({
      id: `quest:${q.id}`, text: title.length > 40 ? `${title.slice(0, 39)}…` : title,
      kind: 'quest', status: q.status,
      tier: q.status === 'todo' ? 'ready' : 'rest',
      score: isFiniteNumber(q.difficulty) ? q.difficulty : 0,
      region: q.region, x: c.x, y: c.y,
    });
  }

  for (const m of snapshot.meters ?? []) {
    if (firedRefs.has(`meter:${m.id}`)) continue;
    const c = centreOf(m.region);
    out.push({
      id: `meter:${m.id}`, text: m.id, kind: 'meter', level: m.level,
      region: m.region, x: c.x, y: c.y,
    });
  }

  for (const m of snapshot.machines ?? []) {
    if (firedRefs.has(`machine:${m.id}`)) continue;
    const c = centreOf(m.region);
    out.push({
      id: `machine:${m.id}`, text: m.id, kind: 'machine',
      region: m.region, x: c.x, y: c.y,
    });
  }

  return out;
}
