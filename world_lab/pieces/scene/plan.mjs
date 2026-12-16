// Pure planning for the scene piece: every decision that needs no THREE object and no DOM.
//
// The scene composes four sibling pieces whose outputs are all canvas/region shaped:
//   layout  -> region rects + unit slots on a 2D canvas (y down)
//   units   -> instanced unit bodies at caller-supplied [x,y,z] positions
//   fires   -> derived faults carrying only a region (placement is this piece's job)
//   quests  -> a per-region board (todo/claimed/blocked/sitting), again region-only
// This module is the bridge: canvas -> flat ground coordinates, dirty-part marking for a
// contract delta, deterministic fire slots inside a region rect, and one quest marker spec
// per region. Everything here is pure and testable in plain Node; `scene.mjs` is the only
// THREE-aware file.
import { REGION_IDS } from '../../src/feed/contract.js';
import { COLLECTIONS } from '../../src/feed/contract.js';
import { UNIT_RADIUS } from '../layout/layout.mjs';

/** The four scene parts, in canonical (report) order. */
export const PARTS = Object.freeze(['layout', 'units', 'fires', 'quests']);

/** Canvas units per ground unit by default: layout disc radius, so slot spacing 20 reads as 2.5. */
export const DEFAULT_GROUND_SCALE = UNIT_RADIUS;

/** Visual ceiling for a fire cone's uniform scale. The fires piece's `size` data stays uncapped. */
export const FIRE_SCALE_MAX = 3;

/** Floor visual scale for a fire with no positive size, so a placed fire is never invisible. */
const FIRE_SCALE_FLOOR = 0.4;

/**
 * Which parts a delta touching each contract collection can move. Fires and layout are derived
 * from the whole snapshot (there is no `fires` or `layout` collection in a delta), so:
 * - units move the unit bodies, the layout weights (holds) and fires (a stopped unit burns);
 * - quests move the board, the layout weights and fires (a blocked quest burns);
 * - meters move the layout weights and fires (a non-GREEN meter burns);
 * - jobs move only the layout weights (machines are not holds, jobs never burn);
 * - machines move only fires (not holds in the layout weight).
 */
const COLL_TO_PARTS = Object.freeze({
  units: Object.freeze(['layout', 'units', 'fires']),
  quests: Object.freeze(['layout', 'fires', 'quests']),
  meters: Object.freeze(['layout', 'fires']),
  jobs: Object.freeze(['layout']),
  machines: Object.freeze(['fires']),
});

/**
 * The scene parts a contract delta can touch, de-duplicated in canonical PARTS order.
 * An empty `ops` list touches nothing. A malformed delta or an unknown collection is refused.
 * Scope is shape + collection only: schema, seq and op-name refusal stay the reference
 * `applyDelta`'s (the scene always runs that first), so this check needs no snapshot.
 * @param {{ops: {coll: string}[]}} delta a contract Delta
 * @returns {string[]} subset of PARTS
 */
export function dirtyPartsForDelta(delta) {
  if (!delta || typeof delta !== 'object' || Array.isArray(delta)) {
    throw new TypeError('dirtyPartsForDelta: delta must be an object');
  }
  if (!Array.isArray(delta.ops)) throw new TypeError('dirtyPartsForDelta: delta.ops must be an array');
  const touched = new Set();
  for (const op of delta.ops) {
    if (!op || typeof op !== 'object' || Array.isArray(op)) {
      throw new TypeError('dirtyPartsForDelta: each op must be an object');
    }
    if (typeof op.coll !== 'string' || !COLLECTIONS.includes(op.coll)) {
      throw new Error(`dirtyPartsForDelta: unknown collection ${JSON.stringify(op.coll)}`);
    }
    for (const part of COLL_TO_PARTS[op.coll]) touched.add(part);
  }
  return PARTS.filter((p) => touched.has(p));
}

/** A positive finite option value, or a refusal naming it. */
function positiveOption(name, value) {
  if (typeof value !== 'number' || !Number.isFinite(value) || value <= 0) {
    throw new TypeError(`${name} must be a positive finite number, got ${value}`);
  }
  return value;
}

/** Resolved ground options: canvas size (must match the layout call) and the canvas/ground divisor. */
function groundOpts(opts) {
  const o = opts ?? {};
  return {
    width: positiveOption('ground width', o.width ?? 1200),
    height: positiveOption('ground height', o.height ?? 800),
    scale: positiveOption('ground scale', o.scale ?? DEFAULT_GROUND_SCALE),
  };
}

/**
 * One canvas point (layout space: origin top-left, y down) as flat ground coordinates:
 * centred on the canvas, canvas x -> ground x, canvas y -> ground z, divided by `scale`.
 * @param {number} x canvas x @param {number} y canvas y
 * @param {{width?: number, height?: number, scale?: number}} [opts]
 * @returns {{x: number, z: number}}
 */
export function groundPoint(x, y, opts) {
  if (!Number.isFinite(x) || !Number.isFinite(y)) {
    throw new TypeError(`groundPoint: x and y must be finite numbers, got ${x}, ${y}`);
  }
  const { width, height, scale } = groundOpts(opts);
  return { x: (x - width / 2) / scale, z: (y - height / 2) / scale };
}

/**
 * A canvas region rect as ground {cx, cz, w, d}: centre x/z plus ground width/depth.
 * @param {{x: number, y: number, w: number, h: number}} rect a layout region rect
 * @param {{width?: number, height?: number, scale?: number}} [opts]
 * @returns {{cx: number, cz: number, w: number, d: number}}
 */
export function groundRect(rect, opts) {
  if (!rect || typeof rect !== 'object'
    || ![rect.x, rect.y, rect.w, rect.h].every(Number.isFinite) || rect.w <= 0 || rect.h <= 0) {
    throw new TypeError('groundRect: rect needs finite x/y and positive w/h');
  }
  const { width, height, scale } = groundOpts(opts);
  return {
    cx: (rect.x + rect.w / 2 - width / 2) / scale,
    cz: (rect.y + rect.h / 2 - height / 2) / scale,
    w: rect.w / scale,
    d: rect.h / scale,
  };
}

/**
 * Ground [x, z] per unit id from a layout result, in layout order. The y coordinate is the
 * scene's business (unit half-height), so this stays a flat plan.
 * @param {{units: {id: string, x: number, y: number}[]}} layoutResult
 * @param {{width?: number, height?: number, scale?: number}} [opts]
 * @returns {Map<string, [number, number]>}
 */
export function unitGroundPositions(layoutResult, opts) {
  if (!layoutResult || !Array.isArray(layoutResult.units)) {
    throw new TypeError('unitGroundPositions: layoutResult.units must be an array');
  }
  const out = new Map();
  for (const u of layoutResult.units) {
    const g = groundPoint(u.x, u.y, opts);
    out.set(u.id, [g.x, g.z]);
  }
  return out;
}

/**
 * The visual scale of one fire cone from the fires piece's (uncapped) `size`: data honest,
 * picture bounded. RED at birth (size 4) reads 2.5x an AMBER at birth (size 1); a fire with
 * no positive size still draws at the floor.
 * @param {number} size
 * @returns {number}
 */
export function fireScaleFor(size) {
  if (!Number.isFinite(size) || size <= 0) return FIRE_SCALE_FLOOR;
  return Math.min(0.5 + 0.5 * size, FIRE_SCALE_MAX);
}

/** Region rects of a layout result by id, or a refusal: placement must never silently drop data. */
function rectsById(layoutResult, caller) {
  if (!layoutResult || !Array.isArray(layoutResult.regions)) {
    throw new TypeError(`${caller}: layoutResult.regions must be an array`);
  }
  const out = new Map();
  for (const r of layoutResult.regions) out.set(r.id, r);
  return out;
}

/**
 * Deterministic ground placement for every fire: fires of one region take grid slots inside
 * that region's rect in input order (fractions (col+1)/(cols+1) x (row+1)/(rows+1), so every
 * slot is strictly inside). A fire whose region has no rect in the layout is refused, never
 * dropped — the contract floor is "never find fewer".
 * @param {{id: string, region: string, level?: string, size?: number}[]} fires
 * @param {{regions: {id: string, x: number, y: number, w: number, h: number}[]}} layoutResult
 * @param {{width?: number, height?: number, scale?: number}} [opts]
 * @returns {{id: string, region: string, level: *, x: number, y: number, z: number, scale: number}[]}
 */
export function firePlacements(fires, layoutResult, opts) {
  if (!Array.isArray(fires)) throw new TypeError('firePlacements: fires must be an array');
  const rects = rectsById(layoutResult, 'firePlacements');
  const countByRegion = new Map();
  for (const f of fires) {
    if (!f || typeof f !== 'object') throw new TypeError('firePlacements: each fire must be an object');
    if (!rects.has(f.region)) {
      throw new Error(`firePlacements: fire ${JSON.stringify(f.id)} region ${JSON.stringify(f.region)} has no rect in the layout`);
    }
    countByRegion.set(f.region, (countByRegion.get(f.region) ?? 0) + 1);
  }
  const seenByRegion = new Map();
  return fires.map((f) => {
    const rect = rects.get(f.region);
    const index = seenByRegion.get(f.region) ?? 0;
    seenByRegion.set(f.region, index + 1);
    const n = countByRegion.get(f.region);
    const cols = Math.ceil(Math.sqrt(n));
    const rows = Math.ceil(n / cols);
    const col = index % cols;
    const row = Math.floor(index / cols);
    const cx = rect.x + (rect.w * (col + 1)) / (cols + 1);
    const cy = rect.y + (rect.h * (row + 1)) / (rows + 1);
    const g = groundPoint(cx, cy, opts);
    return { id: f.id, region: f.region, level: f.level, x: g.x, y: 0, z: g.z, scale: fireScaleFor(f.size) };
  });
}

/** Visual scale of a region's quest marker from its open-quest count: grows like sqrt, bounded. */
function questMarkerScale(open) {
  if (!(open > 0)) return 0.5;
  return Math.min(0.6 + 0.35 * Math.sqrt(open), 2.2);
}

/** A board bucket count as a non-negative number (unknown reads 0; the board itself is trusted shape). */
function countOf(value) {
  return typeof value === 'number' && Number.isFinite(value) && value > 0 ? value : 0;
}

/**
 * One quest marker spec per layout region, in layout order: placed at the region's bottom
 * centre (inside the rect, clear of the centre-out unit slots). `heat` is 2 with any blocked
 * quest, 1 with any sitting quest, 0.5 with open quests only, 0 empty. A region missing from
 * the board reads as empty.
 * @param {object} board a `questBoard(snapshot)` result
 * @param {{regions: {id: string, x: number, y: number, w: number, h: number}[]}} layoutResult
 * @param {{width?: number, height?: number, scale?: number}} [opts]
 * @returns {{region: string, x: number, y: number, z: number, open: number, blocked: number,
 *   sittingCount: number, scale: number, heat: number}[]}
 */
export function questMarkers(board, layoutResult, opts) {
  rectsById(layoutResult, 'questMarkers'); // validates the regions array shape
  const source = board && typeof board === 'object' ? board : {};
  return layoutResult.regions.map((rect) => {
    const entry = source[rect.id] && typeof source[rect.id] === 'object' ? source[rect.id] : {};
    const todo = countOf(entry.todo);
    const claimed = countOf(entry.claimed);
    const blocked = countOf(entry.blocked);
    const open = todo + claimed + blocked;
    const sittingCount = Array.isArray(entry.sitting) ? entry.sitting.length : countOf(entry.sittingCount);
    const inset = Math.min(2 * UNIT_RADIUS, rect.h / 4);
    const g = groundPoint(rect.x + rect.w / 2, rect.y + rect.h - inset, opts);
    return {
      region: rect.id,
      x: g.x, y: 0, z: g.z,
      open, blocked, sittingCount,
      scale: questMarkerScale(open),
      heat: blocked > 0 ? 2 : sittingCount > 0 ? 1 : open > 0 ? 0.5 : 0,
    };
  });
}

/** One muted ground colour per contract region (R1..R10), cycled for any extra region id. */
export const REGION_PALETTE = Object.freeze([
  0x2e4a62, 0x3a5f4a, 0x5f4a2e, 0x4a2e4f, 0x2e5f5a,
  0x5f2e35, 0x3d4a7a, 0x6b5a2e, 0x2e4f3d, 0x54426b,
]);

/**
 * The ground colour of a region: by contract index when the id is a contract region, else by
 * the caller's layout index; either way cycled through REGION_PALETTE deterministically.
 * @param {string} regionId @param {number} [index=0] layout index (>= 0 integer)
 * @returns {number} hex colour
 */
export function regionColorFor(regionId, index = 0) {
  if (!Number.isInteger(index) || index < 0) {
    throw new TypeError(`regionColorFor: index must be a non-negative integer, got ${index}`);
  }
  const contractIndex = REGION_IDS.indexOf(regionId);
  const slot = contractIndex >= 0 ? contractIndex : index;
  return REGION_PALETTE[slot % REGION_PALETTE.length];
}
