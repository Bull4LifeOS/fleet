// Piece layout: the 10 regions as rects on a canvas, every unit inside its own region.
//
// Sizing: a region's holds are units+jobs+meters+quests in that region, bucketed into cells of
// HOLDS_PER_CELL holds (min 1) and laid out by a squarified treemap, so areas are proportional to
// holds in 16-hold steps. The bucket is what makes a one-unit delta stable: unless that unit crosses
// a bucket boundary no rect changes, so no unit outside the delta's region can move (see README).
//
// Placement: per region a hex lattice of slots is precomputed from the rect alone (spacing
// 2*radius+SLOT_GAP, centres inset radius+SLOT_JITTER from every border), sorted centre-out and
// jittered by at most SLOT_JITTER per axis from a seeded integer hash. The i-th unit of a region in
// snapshot order takes slot i, so appending a unit never renumbers placed units. The spacing and inset
// bounds prove no two units overlap (same region or across a border); see README "Algorithm".
import { REGIONS } from '../../src/feed/contract.js';

/** Default disc radius of a unit in canvas units; also returned per unit as `r`. */
export const UNIT_RADIUS = 8;
/** Holds per treemap cell: region area is proportional to holds in steps of this many holds. */
export const HOLDS_PER_CELL = 16;
/** Extra spacing beyond 2*radius between neighbouring slot centres. */
export const SLOT_GAP = 4;
/**
 * Max per-axis jitter of a slot centre; the inset (radius + this) keeps discs inside their rect.
 * Bounded so the no-overlap proof holds for every seed: two jitters can shrink a neighbour distance by
 * at most 2*sqrt(2)*SLOT_JITTER = 3.54 < SLOT_GAP (4), whatever direction the neighbours lie in.
 */
export const SLOT_JITTER = 1.25;

/** Guard against absurd canvases: refuse a canvas whose lattice would exceed this many slots. */
const MAX_SLOTS = 4_000_000;

const COUNTED = ['units', 'jobs', 'meters', 'quests'];

/**
 * The region ids a snapshot lays out: its own `regions` when it names any, else the contract's ten.
 * Throws on a malformed list so a bad feed is refused here instead of silently dropping units.
 */
function regionIdsOf(snapshot) {
  if (snapshot?.regions !== undefined && !Array.isArray(snapshot.regions)) {
    throw new TypeError('layout: snapshot.regions must be an array when present');
  }
  if (!Array.isArray(snapshot?.regions) || snapshot.regions.length === 0) {
    return REGIONS.map((r) => r.id);
  }
  const ids = snapshot.regions.map((r) => (typeof r === 'string' ? r : r?.id));
  const seen = new Set();
  for (const id of ids) {
    if (typeof id !== 'string' || id === '') throw new TypeError('layout: every region needs a string id');
    if (seen.has(id)) throw new TypeError(`layout: duplicate region id ${id}`);
    seen.add(id);
  }
  return ids;
}

/** A counted collection of the snapshot; missing means empty, present-but-not-an-array is refused. */
function collectionOf(snapshot, coll) {
  const records = snapshot?.[coll];
  if (records === undefined) return [];
  if (!Array.isArray(records)) throw new TypeError(`layout: snapshot.${coll} must be an array`);
  return records;
}

/**
 * Holds per region: units + jobs + meters + quests in each region (machines are not holds; the brief
 * names these four). A record naming a region outside the list is refused, naming collection and id.
 */
export function regionWeights(snapshot, regionIds) {
  const ids = regionIds ?? regionIdsOf(snapshot);
  const weights = new Map(ids.map((id) => [id, 0]));
  for (const coll of COUNTED) {
    for (const rec of collectionOf(snapshot, coll)) {
      if (!weights.has(rec?.region)) {
        throw new Error(`layout: unknown region ${rec?.region} on ${coll} ${rec?.id ?? '?'}`);
      }
      weights.set(rec.region, weights.get(rec.region) + 1);
    }
  }
  return weights;
}

/**
 * Log2 of the worst aspect ratio of a row laid along a side of length `side`:
 * max(side^2 * maxArea / S^2, S^2 / (side^2 * minArea)) — the standard squarified-treemap metric
 * (Bruls, Huizing & van Wijk, 2000); lower is squarer. Areas here are cell-proportional
 * (area_i = remainingArea * cells_i / remCells), so with S_c/min/max the row's cell sum/min/max and
 * logArea = log2(width) + log2(height) the two terms become
 *   2*log2(side) + log2(max) + log2(remCells) - logArea - 2*log2(S_c) and its reciprocal form.
 * Comparing in log space keeps every intermediate finite for any positive finite canvas: the
 * direct form squares `side` and the areas, which underflow to 0 (or overflow to Infinity) on
 * extreme-aspect canvases such as 5e-324 x 1e308 and turn the comparison NaN.
 */
function worstAspectLog(row, side, remCells, logArea) {
  let sum = 0;
  let min = Infinity;
  let max = 0;
  for (const item of row) {
    sum += item.cells;
    min = Math.min(min, item.cells);
    max = Math.max(max, item.cells);
  }
  const logSide = Math.log2(side);
  const logSum = Math.log2(sum);
  const logRem = Math.log2(remCells);
  return Math.max(
    2 * logSide + Math.log2(max) + logRem - logArea - 2 * logSum,
    logArea + 2 * logSum - 2 * logSide - Math.log2(min) - logRem,
  );
}

/**
 * Squarified treemap: place `items` ({id, cells}, biggest first) as rects tiling (x, y, w, h) by growing
 * a row along the shorter side while the row stays squarer. Deterministic for a given item order, and
 * fills the last rect with whatever remains so the rects always tile exactly. Strip and item sizes are
 * cell fractions of a single canvas dimension — (rowCells/remCells) * w, (itemCells/rowCells) * h — never
 * quotients of areas, so no intermediate underflows or overflows on extreme-aspect canvases.
 */
function squarify(items, x, y, w, h, out, remCells) {
  if (items.length === 0) return;
  if (items.length === 1) {
    out.set(items[0].id, { x, y, w, h });
    return;
  }
  const side = Math.min(w, h);
  const logArea = Math.log2(w) + Math.log2(h);
  const row = [items[0]];
  let rest = items.slice(1);
  for (let i = 1; i < items.length; i += 1) {
    if (worstAspectLog([...row, items[i]], side, remCells, logArea) > worstAspectLog(row, side, remCells, logArea)) break;
    row.push(items[i]);
    rest = items.slice(i + 1);
  }
  const rowCells = row.reduce((sum, item) => sum + item.cells, 0);
  let remaining;
  if (w >= h) {
    const stripW = (rowCells / remCells) * w;
    let cy = y;
    for (const item of row) {
      const itemH = (item.cells / rowCells) * h;
      out.set(item.id, { x, y: cy, w: stripW, h: itemH });
      cy += itemH;
    }
    remaining = { x: x + stripW, y, w: w - stripW, h };
  } else {
    const stripH = (rowCells / remCells) * h;
    let cx = x;
    for (const item of row) {
      const itemW = (item.cells / rowCells) * w;
      out.set(item.id, { x: cx, y, w: itemW, h: stripH });
      cx += itemW;
    }
    remaining = { x, y: y + stripH, w, h: h - stripH };
  }
  squarify(rest, remaining.x, remaining.y, remaining.w, remaining.h, out, remCells - rowCells);
}

/** Rects tiling a width x height canvas, areas proportional to cells, biggest region first placed. */
function regionRects(ids, cellsOf, width, height) {
  const totalCells = ids.reduce((sum, id) => sum + cellsOf(id), 0);
  const items = ids
    .map((id, index) => ({ id, index, cells: cellsOf(id) }))
    .sort((a, b) => (b.cells - a.cells) || (a.index - b.index));
  const out = new Map();
  squarify(items, 0, 0, width, height, out, totalCells);
  return out;
}

/**
 * One jitter coordinate in [-SLOT_JITTER, SLOT_JITTER) from (seed, region, row, col, salt), hashed with
 * FNV-1a and a mulberry finaliser over integers only, so the same seed draws the same jitter on every
 * engine (no Math.random, no iteration-order dependence).
 */
function jitter(seedText, regionId, row, col, salt) {
  let hash = 0x811c9dc5;
  const text = `${seedText}${regionId}${row}${col}${salt}`;
  for (let i = 0; i < text.length; i += 1) {
    hash ^= text.charCodeAt(i);
    hash = Math.imul(hash, 0x01000193);
  }
  hash = Math.imul(hash ^ (hash >>> 15), hash | 1);
  hash ^= hash + Math.imul(hash ^ (hash >>> 7), hash | 61);
  hash ^= hash >>> 14;
  return (((hash >>> 0) / 4294967296) * 2 - 1) * SLOT_JITTER;
}

/**
 * The hex slots of a rect: centres on a lattice of spacing 2*radius+SLOT_GAP (row pitch spacing*sqrt(3)/2,
 * alternate rows offset half a spacing), inset radius+SLOT_JITTER from every border so a jittered disc
 * still lies wholly inside, sorted centre-out by (distance to rect centre, row, col) with the seeded
 * jitter attached to each lattice point. Depends on the rect, radius and seed only — never on how many
 * units the region holds — which is what makes appending one unit leave every placed unit in place.
 */
function slotsOf(rect, regionId, seedText, radius) {
  const inset = radius + SLOT_JITTER;
  const x0 = rect.x + inset;
  const x1 = rect.x + rect.w - inset;
  const y0 = rect.y + inset;
  const y1 = rect.y + rect.h - inset;
  if (x1 < x0 || y1 < y0) return [];
  const spacing = 2 * radius + SLOT_GAP;
  const pitch = (spacing * Math.sqrt(3)) / 2;
  const centreX = rect.x + rect.w / 2;
  const centreY = rect.y + rect.h / 2;
  const slots = [];
  let row = 0;
  for (let cy = y0; cy <= y1 + 1e-9; cy += pitch, row += 1) {
    const offset = row % 2 === 1 ? spacing / 2 : 0;
    let col = 0;
    for (let cx = x0 + offset; cx <= x1 + 1e-9; cx += spacing, col += 1) {
      slots.push({ row, col, x: cx, y: cy });
    }
  }
  slots.sort((a, b) => {
    const da = (a.x - centreX) ** 2 + (a.y - centreY) ** 2;
    const db = (b.x - centreX) ** 2 + (b.y - centreY) ** 2;
    return (da - db) || (a.row - b.row) || (a.col - b.col);
  });
  for (const slot of slots) {
    slot.x += jitter(seedText, regionId, slot.row, slot.col, 'x');
    slot.y += jitter(seedText, regionId, slot.row, slot.col, 'y');
  }
  return slots;
}

/** Positive finite option or a refusal naming it, so a bad canvas is never laid out by guesswork. */
function positiveOption(name, value) {
  if (typeof value !== 'number' || !Number.isFinite(value) || value <= 0) {
    throw new TypeError(`layout: ${name} must be a positive number, got ${value}`);
  }
  return value;
}

/**
 * Lay out a snapshot: `layout(snapshot, {width = 1200, height = 800, seed = 0, radius = UNIT_RADIUS})`
 * -> `{regions: [{id, x, y, w, h, weight, cells}], units: [{id, region, x, y, r}]}`.
 * Every unit's disc lies inside its own region rect, no two units overlap (centre distance at least the
 * radius sum), and the same snapshot + seed always produce the identical layout. A region that cannot
 * fit its units at this canvas/radius throws (enlarge the canvas or shrink the radius) rather than
 * overlapping; a unit in an unknown region throws.
 */
export function layout(snapshot, options = {}) {
  if (!snapshot || typeof snapshot !== 'object') throw new TypeError('layout: snapshot must be an object');
  if (!Array.isArray(snapshot.units)) throw new TypeError('layout: snapshot.units must be an array');
  const opts = options ?? {};
  const width = positiveOption('width', opts.width ?? 1200);
  const height = positiveOption('height', opts.height ?? 800);
  const radius = positiveOption('radius', opts.radius ?? UNIT_RADIUS);
  const area = width * height;
  if (!Number.isFinite(area) || area <= 0) {
    throw new TypeError(`layout: width x height canvas area must be finite and positive, got ${width}x${height}`);
  }
  const spacing = 2 * radius + SLOT_GAP;
  const estimatedSlots = area / ((spacing * spacing * Math.sqrt(3)) / 2);
  if (estimatedSlots > MAX_SLOTS) {
    throw new Error(
      `layout: a ${width}x${height} canvas at radius ${radius} implies ~${Math.round(estimatedSlots)} slots;`
      + ` shrink the canvas or enlarge the radius (slot generation is capped at ${MAX_SLOTS})`,
    );
  }
  const seedText = String(opts.seed ?? 0);

  const ids = regionIdsOf(snapshot);
  const weights = regionWeights(snapshot, ids);
  const cellsOf = (id) => Math.max(1, Math.ceil(weights.get(id) / HOLDS_PER_CELL));
  const rects = regionRects(ids, cellsOf, width, height);

  const regions = ids.map((id) => ({
    id,
    ...rects.get(id),
    weight: weights.get(id),
    cells: cellsOf(id),
  }));

  const needed = new Map(ids.map((id) => [id, 0]));
  for (const unit of snapshot.units) needed.set(unit.region, needed.get(unit.region) + 1);

  const slotsByRegion = new Map();
  const slotsFor = (regionId) => {
    if (!slotsByRegion.has(regionId)) {
      slotsByRegion.set(regionId, slotsOf(rects.get(regionId), regionId, seedText, radius));
    }
    return slotsByRegion.get(regionId);
  };

  const placed = new Map(ids.map((id) => [id, 0]));
  const units = snapshot.units.map((unit) => {
    const slots = slotsFor(unit.region);
    const index = placed.get(unit.region);
    if (index >= slots.length) {
      throw new Error(
        `layout: region ${unit.region} needs ${needed.get(unit.region)} slots but its rect fits ${slots.length} slots`
        + ` at radius ${radius} on a ${width}x${height} canvas; enlarge width/height or pass a smaller radius`,
      );
    }
    placed.set(unit.region, index + 1);
    return { id: unit.id, region: unit.region, x: slots[index].x, y: slots[index].y, r: radius };
  });

  return { regions, units };
}
