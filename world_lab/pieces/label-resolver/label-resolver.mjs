// The label collision resolver (row SL-X W-world-g39, 2026-12-16): nudge the label budget's
// visible set apart so no two placed labels overlap, within a stated maximum nudge.
//
// The budget piece (pieces/labels/labels.mjs) decides which labels are visible, at most 40 by priority.
// Its survivors already avoid overlap at their anchors, so feeding them here places every label at
// zero nudge. The general case this piece exists for is a visible set ranked by that same priority
// rule before any overlap culling (the likely Suite port feed): anchors there can stack on one spot.
// This resolver re-derives the budget priority itself (tierOf + the budget sort), then places labels
// greedily in that order — each at the nearest deterministic offset, inside the nudge budget, whose
// centre-based box overlaps no already-placed box. A label with no such offset is dropped-by-collision:
// counted and named by id, in priority attempt order (a clear lower-priority label far away still places).
//
// Pure geometry only: no DOM, no three.js, no clock, no randomness. Inputs are never mutated.
// Placement is prefix-stable by construction — a label is only ever tested against labels placed
// before it and never moved afterwards — so removing a label cannot move a higher-priority one.
import { boxesOverlap, tierOf } from '../labels/labels.mjs';

/** The stated maximum nudge (Euclidean layout units from the anchor) when a caller states none. */
export const DEFAULT_MAX_NUDGE = 48;

/** The budget piece's default label box width (`pieces/labels/labels.mjs` normaliser). */
export const DEFAULT_LABEL_W = 96;

/** The budget piece's default label box height (`pieces/labels/labels.mjs` normaliser). */
export const DEFAULT_LABEL_H = 22;

const TIER_NAMES = Object.freeze(['fire', 'working', 'ready', 'rest']);
const LEVEL_RANK = Object.freeze({ RED: 0, AMBER: 1 });
const EPS = 1e-9;

const isFiniteNumber = (v) => typeof v === 'number' && Number.isFinite(v);

/**
 * Validate and normalise one budget-shape label into the resolver's working shape. Mirrors the
 * budget piece's normaliser (`labels.mjs` `normalise`): box from `w` else `width` else the caller's
 * default, score from `priority` else `score` else 0, tier via the budget piece's `tierOf`. The
 * anchor is the label's `anchor` point when given, else its `x`/`y` centre. Throws on a missing id,
 * a non-finite anchor, or a non-positive box so a bad feed is refused here, never silently placed.
 * @param {object} label one `{id, x, y, ...}` (or `{id, anchor: {x, y}, ...}`) label
 * @param {number} inputIndex position in the caller's list (final priority tie-break)
 * @param {{labelW:number,labelH:number}} dflt default box size
 */
function normalise(label, inputIndex, dflt) {
  if (!label || typeof label !== 'object') {
    throw new TypeError(`label-resolver: label ${inputIndex} must be an object`);
  }
  if (typeof label.id !== 'string' || label.id === '') {
    throw new TypeError(`label-resolver: label ${inputIndex} needs a string id`);
  }
  let anchorX;
  let anchorY;
  if (label.anchor !== undefined) {
    const a = label.anchor;
    if (!a || typeof a !== 'object' || !isFiniteNumber(a.x) || !isFiniteNumber(a.y)) {
      throw new TypeError(`label-resolver: label ${label.id} needs a finite anchor {x, y}`);
    }
    anchorX = a.x;
    anchorY = a.y;
  } else {
    if (!isFiniteNumber(label.x) || !isFiniteNumber(label.y)) {
      throw new TypeError(`label-resolver: label ${label.id} needs finite x and y`);
    }
    anchorX = label.x;
    anchorY = label.y;
  }
  const w = isFiniteNumber(label.w) ? label.w : isFiniteNumber(label.width) ? label.width : dflt.labelW;
  const h = isFiniteNumber(label.h) ? label.h : isFiniteNumber(label.height) ? label.height : dflt.labelH;
  if (!(w > 0) || !(h > 0)) {
    throw new TypeError(`label-resolver: label ${label.id} needs a positive box size`);
  }
  const tier = tierOf(label);
  return {
    ...label,
    // A fresh anchor object (never the caller's): it stays the pre-nudge anchor
    // on the returned entry however far the label itself is nudged.
    anchor: { x: anchorX, y: anchorY },
    id: label.id,
    text: typeof label.text === 'string' && label.text !== '' ? label.text : label.id,
    tier,
    tierName: TIER_NAMES[tier],
    level: typeof label.level === 'string' ? label.level : null,
    score: isFiniteNumber(label.priority) ? label.priority
      : isFiniteNumber(label.score) ? label.score : 0,
    dist: isFiniteNumber(label.dist) ? label.dist : null,
    x: anchorX,
    y: anchorY,
    w,
    h,
    anchorX,
    anchorY,
    inputIndex,
    index: Number.isInteger(label.index) ? label.index : inputIndex,
  };
}

/**
 * The budget priority comparator, best first — tier, RED before AMBER, higher score, nearer
 * `dist` (a missing dist counts as 0, exactly as the budget piece treats it), then the carried
 * budget `index` (the budget piece assigns it from input order, so a shuffled `rankLabels`
 * output still resolves ties in budget order), then array position for labels carrying equal
 * or no index.
 * @param {object} a normalised label
 * @param {object} b normalised label
 * @returns {number}
 */
function byBudgetPriority(a, b) {
  return a.tier - b.tier
    || (LEVEL_RANK[a.level] ?? 2) - (LEVEL_RANK[b.level] ?? 2)
    || b.score - a.score
    || ((a.dist ?? 0) - (b.dist ?? 0))
    || a.index - b.index
    || a.inputIndex - b.inputIndex;
}

/**
 * Candidate centre positions for one label that overlaps a placed box: the anchor, every
 * edge-aligned x (abutting a placed box, plus `gap`, on either side) crossed with every
 * edge-aligned y, the nudge-disk extremes on the anchor's axes, and where an edge-aligned
 * line meets the nudge circle. Filtered to the nudge disk and sorted nearest-first
 * (ties: smaller `dy`, then smaller `dx`) so the winner is the smallest deterministic nudge.
 * @param {object} item normalised label (anchor = item.x/item.y)
 * @param {object[]} placedBoxes already-placed `{x, y, w, h}` boxes
 * @param {number} maxNudge nudge budget (Euclidean)
 * @param {number} gap extra clearance beyond abutting
 * @returns {{x:number,y:number,dx:number,dy:number,nudge:number}[]}
 */
function candidatePositions(item, placedBoxes, maxNudge, gap) {
  const ax = item.anchorX;
  const ay = item.anchorY;
  const xs = new Set([ax, ax - maxNudge, ax + maxNudge]);
  const ys = new Set([ay, ay - maxNudge, ay + maxNudge]);
  for (const p of placedBoxes) {
    const halfW = (item.w + p.w) / 2 + gap;
    xs.add(p.x - halfW);
    xs.add(p.x + halfW);
    const halfH = (item.h + p.h) / 2 + gap;
    ys.add(p.y - halfH);
    ys.add(p.y + halfH);
  }
  const inRangeX = [...xs].filter((x) => Math.abs(x - ax) <= maxNudge + EPS);
  const inRangeY = [...ys].filter((y) => Math.abs(y - ay) <= maxNudge + EPS);

  const points = [];
  const seenPoints = new Set();
  const add = (x, y) => {
    const key = `${x}|${y}`;
    if (seenPoints.has(key)) return;
    seenPoints.add(key);
    const dx = x - ax;
    const dy = y - ay;
    const nudge = Math.hypot(dx, dy);
    if (nudge <= maxNudge + EPS) points.push({ x, y, dx, dy, nudge });
  };
  for (const x of inRangeX) {
    for (const y of inRangeY) add(x, y);
    // Where this edge-aligned line meets the nudge circle: the only feasible points
    // on the line when the disk, not a box edge, is the binding boundary.
    const rem = maxNudge * maxNudge - (x - ax) * (x - ax);
    if (rem > 0) {
      const s = Math.sqrt(rem);
      add(x, ay - s);
      add(x, ay + s);
    }
  }
  for (const y of inRangeY) {
    const rem = maxNudge * maxNudge - (y - ay) * (y - ay);
    if (rem > 0) {
      const s = Math.sqrt(rem);
      add(ax - s, y);
      add(ax + s, y);
    }
  }
  points.sort((a, b) =>
    Math.round(a.nudge * 1e9) - Math.round(b.nudge * 1e9)
    || a.dy - b.dy
    || a.dx - b.dx);
  return points;
}

/**
 * Resolve collisions among a label-budget visible set by nudging anchors apart.
 *
 * Labels are placed in budget priority order (see `byBudgetPriority`). Each takes the
 * smallest-nudge candidate (Euclidean from its anchor, ties by smaller `dy` then `dx`)
 * within `maxNudge` whose centre-based box — `{x, y, w, h}` in layout coordinates,
 * touching edges do not overlap, `gap` extra clearance if asked — overlaps no
 * already-placed box. A label clear at its anchor places there at zero nudge. A label
 * with no candidate inside the budget is dropped-by-collision. Placed labels never move
 * again, so removing any label leaves every higher-priority placement identical.
 * Inputs are never mutated; every returned entry is a copy.
 *
 * @param {object[]} labels the budget piece's output shape: each
 *   `{id, x, y, text?, tier?|kind?|alive?|status?, level?, priority?|score?, dist?, w?|width?, h?|height?}`
 *   (or `{id, anchor: {x, y}, ...}` in place of `x`/`y`)
 * @param {object} [options] `{maxNudge? (default DEFAULT_MAX_NUDGE), gap? (default 0),
 *   labelW?/labelH? (default box for labels without a size, defaults 96x22)}`
 * @returns {{placed: object[], droppedByCollision: object[],
 *   counts: {in: number, placed: number, droppedByCollision: number}}}
 *   `placed` entries carry the input fields with `x`/`y`/`w`/`h` resolved to the placed
 *   box, plus `anchorX`/`anchorY`, `dx`/`dy`/`nudge`, budget `tier`/`tierName`/`score`,
 *   `priorityRank` (0-based, priority order) and `index`; `droppedByCollision` entries
 *   carry `id`, budget fields, `priorityRank` and `reason: 'dropped-by-collision'`.
 */
export function resolveLabelCollisions(labels, options = {}) {
  if (!Array.isArray(labels)) throw new TypeError('label-resolver: labels must be an array');
  const opts = options ?? {};
  if (typeof opts !== 'object') throw new TypeError('label-resolver: options must be an object');
  const maxNudge = opts.maxNudge ?? DEFAULT_MAX_NUDGE;
  if (!isFiniteNumber(maxNudge) || maxNudge < 0) {
    throw new TypeError('label-resolver: maxNudge must be a finite number >= 0');
  }
  const gap = opts.gap ?? 0;
  if (!isFiniteNumber(gap) || gap < 0) {
    throw new TypeError('label-resolver: gap must be a finite number >= 0');
  }
  const dflt = {
    labelW: isFiniteNumber(opts.labelW) && opts.labelW > 0 ? opts.labelW : DEFAULT_LABEL_W,
    labelH: isFiniteNumber(opts.labelH) && opts.labelH > 0 ? opts.labelH : DEFAULT_LABEL_H,
  };

  const seen = new Set();
  // Every slot of the feed is read by index, never through map alone: map skips a hole and
  // preserves it, sort moves the hole to the end, and the placement loop then read
  // item.anchorX on undefined — a raw TypeError after earlier labels had already been placed
  // (phone-review row t_2612160952412679aa). Reading the slot hands a hole to normalise, which
  // refuses it as `label <index> must be an object` before any label is placed.
  const items = [];
  for (let i = 0; i < labels.length; i += 1) {
    const label = labels[i];
    const n = normalise(label, i, dflt);
    if (seen.has(n.id)) throw new TypeError(`label-resolver: duplicate label id ${n.id}`);
    seen.add(n.id);
    items.push(n);
  }
  items.sort(byBudgetPriority);
  items.forEach((item, rank) => { item.priorityRank = rank; });

  const overlapsPlaced = (box) =>
    placedBoxes.some((p) => boxesOverlap(box, p, gap));

  const placed = [];
  const placedBoxes = [];
  const droppedByCollision = [];
  for (const item of items) {
    let spot = null;
    const anchorBox = { x: item.anchorX, y: item.anchorY, w: item.w, h: item.h };
    if (!overlapsPlaced(anchorBox)) {
      spot = { x: item.anchorX, y: item.anchorY, dx: 0, dy: 0, nudge: 0 };
    } else {
      for (const candPos of candidatePositions(item, placedBoxes, maxNudge, gap)) {
        const box = { x: candPos.x, y: candPos.y, w: item.w, h: item.h };
        if (!overlapsPlaced(box)) {
          spot = candPos;
          break;
        }
      }
    }
    const { inputIndex, ...base } = item;
    if (spot === null) {
      // No dx/dy/nudge on a dropped entry: it was not placed anywhere, and a
      // zero nudge at the anchor would read as placed-at-anchor. Any stale
      // dx/dy/nudge carried in on the input (e.g. a re-fed placed entry) is
      // stripped for the same reason.
      const { dx: _dx, dy: _dy, nudge: _nudge, ...dropBase } = base;
      droppedByCollision.push({
        ...dropBase,
        x: item.anchorX,
        y: item.anchorY,
        reason: 'dropped-by-collision',
      });
      continue;
    }
    const entry = {
      ...base,
      x: spot.x,
      y: spot.y,
      dx: spot.dx,
      dy: spot.dy,
      nudge: spot.nudge,
    };
    placed.push(entry);
    placedBoxes.push({ x: spot.x, y: spot.y, w: item.w, h: item.h });
  }

  return {
    placed,
    droppedByCollision,
    counts: {
      in: items.length,
      placed: placed.length,
      droppedByCollision: droppedByCollision.length,
    },
  };
}
