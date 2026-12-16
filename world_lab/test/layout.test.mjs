// Tests for piece layout (world_lab/pieces/layout/layout.mjs): the 10 regions sized by their holds
// and every unit placed inside its own region without overlap, deterministically per seed.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { layout, regionWeights, UNIT_RADIUS, HOLDS_PER_CELL } from '../pieces/layout/layout.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const OPTS = { width: 1200, height: 800, seed: 7 };

const byId = (list) => new Map(list.map((x) => [x.id, x]));

/** Assert a laid-out unit's whole disc sits inside its own region rect. */
function assertDiscInside(unit, regionsById) {
  const rect = regionsById.get(unit.region);
  assert.ok(rect, `no region rect for ${unit.region}`);
  assert.ok(unit.x - unit.r >= rect.x - 1e-9, `${unit.id} escapes ${rect.id} on the left`);
  assert.ok(unit.y - unit.r >= rect.y - 1e-9, `${unit.id} escapes ${rect.id} on the top`);
  assert.ok(unit.x + unit.r <= rect.x + rect.w + 1e-9, `${unit.id} escapes ${rect.id} on the right`);
  assert.ok(unit.y + unit.r <= rect.y + rect.h + 1e-9, `${unit.id} escapes ${rect.id} on the bottom`);
}

/** Smallest (distance - radius sum) over all unit pairs; >= 0 means no overlap. */
function minSlack(units) {
  let best = Infinity;
  for (let i = 0; i < units.length; i += 1) {
    for (let j = i + 1; j < units.length; j += 1) {
      const d = Math.hypot(units[i].x - units[j].x, units[i].y - units[j].y);
      best = Math.min(best, d - (units[i].r + units[j].r));
    }
  }
  return best;
}

test('every unit lies inside its own region on the real snapshot', () => {
  const out = layout(snap, OPTS);
  const regionsById = byId(out.regions);
  assert.equal(out.units.length, snap.units.length);
  for (const unit of out.units) assertDiscInside(unit, regionsById);
  // the disc question is stricter than the centre question: centres lie inside too.
  for (const unit of out.units) {
    const rect = regionsById.get(unit.region);
    assert.ok(unit.x >= rect.x && unit.x <= rect.x + rect.w, `${unit.id} centre x outside ${rect.id}`);
    assert.ok(unit.y >= rect.y && unit.y <= rect.y + rect.h, `${unit.id} centre y outside ${rect.id}`);
  }
});

test('no two units overlap: min distance >= radius sum for all pairs', () => {
  const out = layout(snap, OPTS);
  assert.ok(minSlack(out.units) >= -1e-9, 'two units overlap at the declared radius');
  assert.ok(out.units.every((u) => u.r === UNIT_RADIUS), 'default radius must be UNIT_RADIUS');
});

test('overlap stays absent across twenty seeds at the declared radius', () => {
  for (let seed = 0; seed < 20; seed += 1) {
    const out = layout(snap, { ...OPTS, seed });
    assert.ok(minSlack(out.units) >= -1e-9, `seed ${seed} overlaps`);
  }
  for (const seed of ['alpha', 'beta-2', 'seed with spaces', 'R6/99']) {
    const out = layout(snap, { ...OPTS, seed });
    assert.ok(minSlack(out.units) >= -1e-9, `seed ${seed} overlaps`);
  }
});

test('same snapshot and seed give the same layout twice', () => {
  assert.deepEqual(layout(snap, OPTS), layout(snap, OPTS));
  assert.deepEqual(layout(snap, { ...OPTS, seed: 'fixed-string' }), layout(snap, { ...OPTS, seed: 'fixed-string' }));
});

test('a different seed moves at least one unit', () => {
  const a = layout(snap, { ...OPTS, seed: 1 });
  const b = layout(snap, { ...OPTS, seed: 2 });
  assert.notDeepEqual(b, a);
  assert.ok(a.units.some((u, i) => u.x !== b.units[i].x || u.y !== b.units[i].y), 'seed changed nothing');
});

test("a delta adding one unit moves no unit outside its region (tried in every region)", () => {
  const base = layout(snap, OPTS);
  const baseById = byId(base.units);
  for (const rect of base.regions) {
    const added = { ...snap.units[0], id: `delta_new_${rect.id}`, region: rect.id };
    const next = layout({ ...snap, units: [...snap.units, added] }, OPTS);
    const nextById = byId(next.units);
    assert.ok(nextById.has(added.id), 'the added unit was not placed');
    assertDiscInside(nextById.get(added.id), byId(next.regions));
    for (const unit of snap.units) {
      if (unit.region === rect.id) continue;
      const before = baseById.get(unit.id);
      const after = nextById.get(unit.id);
      assert.equal(after.x, before.x, `${unit.id} in ${unit.region} moved when a unit joined ${rect.id}`);
      assert.equal(after.y, before.y, `${unit.id} in ${unit.region} moved when a unit joined ${rect.id}`);
    }
  }
});

test('region areas are proportional to quantised holds and tile the canvas', () => {
  const out = layout(snap, OPTS);
  const weights = regionWeights(snap);
  let totalArea = 0;
  let perCell = null;
  for (const rect of out.regions) {
    const cells = Math.max(1, Math.ceil(weights.get(rect.id) / HOLDS_PER_CELL));
    assert.equal(rect.cells, cells, `${rect.id} cell count`);
    assert.equal(rect.weight, weights.get(rect.id), `${rect.id} weight`);
    const area = rect.w * rect.h;
    totalArea += area;
    if (perCell === null) perCell = area / cells;
    assert.ok(Math.abs(area / cells - perCell) < 1e-6 * perCell, `${rect.id} area not proportional to cells`);
    assert.ok(rect.x >= 0 && rect.y >= 0 && rect.x + rect.w <= OPTS.width + 1e-9, `${rect.id} off canvas`);
    assert.ok(rect.y + rect.h <= OPTS.height + 1e-9, `${rect.id} off canvas`);
  }
  assert.ok(Math.abs(totalArea - OPTS.width * OPTS.height) < 1e-6, 'rects do not tile the canvas');
  const areaOf = (id) => { const r = byId(out.regions).get(id); return r.w * r.h; };
  assert.ok(areaOf('R8') > areaOf('R2'), 'the biggest holder (R8) must get the biggest rect');
});

test('regionWeights counts units+jobs+meters+quests per region', () => {
  const weights = regionWeights(snap);
  assert.equal(weights.get('R8'), 170);
  assert.equal(weights.get('R6'), 56);
  let sum = 0;
  for (const id of snap.regions.map((r) => r.id)) {
    const expected = ['units', 'jobs', 'meters', 'quests']
      .reduce((n, coll) => n + snap[coll].filter((rec) => rec.region === id).length, 0);
    assert.equal(weights.get(id), expected, id);
    sum += weights.get(id);
  }
  assert.equal(sum, snap.units.length + snap.jobs.length + snap.meters.length + snap.quests.length);
});

test('regions and units keep snapshot order and the brief shape', () => {
  const out = layout(snap, OPTS);
  assert.deepEqual(out.regions.map((r) => r.id), snap.regions.map((r) => r.id));
  assert.deepEqual(out.units.map((u) => u.id), snap.units.map((u) => u.id));
  for (const rect of out.regions) {
    for (const k of ['id', 'x', 'y', 'w', 'h']) assert.ok(k in rect, `region ${rect.id} lacks ${k}`);
  }
  for (const unit of out.units) {
    for (const k of ['id', 'x', 'y']) assert.ok(k in unit, `unit ${unit.id} lacks ${k}`);
  }
});

test('a 500-unit synthetic copy lays out without overlap', () => {
  const units = [];
  for (let i = 0; i < 500; i += 1) {
    const src = snap.units[i % snap.units.length];
    units.push({ ...src, id: `${src.id}#${Math.floor(i / snap.units.length)}` });
  }
  const out = layout({ ...snap, units }, { width: 1600, height: 1200, seed: 3 });
  const regionsById = byId(out.regions);
  assert.equal(out.units.length, 500);
  for (const unit of out.units) assertDiscInside(unit, regionsById);
  assert.ok(minSlack(out.units) >= -1e-9, 'two synthetic units overlap');
});

test('an unknown region on a unit throws', () => {
  assert.throws(
    () => layout({ units: [{ id: 'x', region: 'R99' }] }, OPTS),
    /unknown region R99/,
  );
});

test('an invalid canvas throws', () => {
  assert.throws(() => layout(snap, { width: 0, height: 800, seed: 1 }), /width/);
  assert.throws(() => layout(snap, { width: 1200, height: -5, seed: 1 }), /height/);
  assert.throws(() => layout(snap, { ...OPTS, radius: 0 }), /radius/);
  assert.throws(() => layout(snap, { width: 1e200, height: 1e200, seed: 1 }), /width x height/);
  assert.throws(() => layout(snap, { width: 100000, height: 100000, seed: 1 }), /slots/);
  assert.equal(layout(snap, null).units.length, snap.units.length, 'null options mean defaults');
});

test('a capacity overflow throws instead of overlapping', () => {
  assert.throws(() => layout(snap, { width: 160, height: 120, seed: 1 }), /fits \d+ slots/);
});

test('a minimal snapshot without jobs/meters/quests still lays out', () => {
  const out = layout({ units: [{ id: 'a', region: 'R4' }, { id: 'b', region: 'R4' }] }, OPTS);
  assert.deepEqual(out.regions.map((r) => r.id), ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9', 'R10']);
  assert.equal(out.units.length, 2);
  const regionsById = byId(out.regions);
  for (const unit of out.units) assertDiscInside(unit, regionsById);
});

test('an empty unit list still returns all regions', () => {
  const out = layout({ ...snap, units: [] }, OPTS);
  assert.equal(out.regions.length, snap.regions.length);
  assert.equal(out.units.length, 0);
});

test('an empty snapshot on an extreme-aspect canvas positively tiles instead of NaN rects', () => {
  for (const { width, height } of [
    { width: 5e-324, height: 1e308 },
    { width: 1e308, height: 5e-324 },
  ]) {
    const out = layout({ units: [] }, { width, height });
    assert.equal(out.units.length, 0);
    assert.equal(out.regions.length, 10);
    const canvasArea = width * height;
    let totalArea = 0;
    let perCell = null;
    for (const rect of out.regions) {
      for (const k of ['x', 'y', 'w', 'h']) {
        assert.ok(Number.isFinite(rect[k]), `${rect.id} ${k} is not finite on a ${width}x${height} canvas`);
      }
      assert.ok(rect.w > 0 && rect.h > 0, `${rect.id} has no positive area on a ${width}x${height} canvas`);
      assert.ok(rect.x >= 0 && rect.y >= 0, `${rect.id} starts off canvas`);
      assert.ok(rect.x + rect.w <= width * (1 + 1e-9), `${rect.id} escapes the canvas on the right`);
      assert.ok(rect.y + rect.h <= height * (1 + 1e-9), `${rect.id} escapes the canvas on the bottom`);
      const area = rect.w * rect.h;
      totalArea += area;
      if (perCell === null) perCell = area / rect.cells;
      assert.ok(Math.abs(area / rect.cells - perCell) <= 1e-6 * perCell, `${rect.id} area not proportional to cells`);
    }
    assert.ok(Math.abs(totalArea - canvasArea) <= 1e-6 * canvasArea, 'rects do not tile the canvas');
    for (let i = 0; i < out.regions.length; i += 1) {
      for (let j = i + 1; j < out.regions.length; j += 1) {
        const a = out.regions[i];
        const b = out.regions[j];
        const separated = a.x + a.w <= b.x * (1 + 1e-9) + width * 1e-12 || b.x + b.w <= a.x * (1 + 1e-9) + width * 1e-12
          || a.y + a.h <= b.y * (1 + 1e-9) + height * 1e-12 || b.y + b.h <= a.y * (1 + 1e-9) + height * 1e-12;
        assert.ok(separated, `${a.id} and ${b.id} overlap on a ${width}x${height} canvas`);
      }
    }
  }
});

test('the radius option is respected in output and spacing', () => {
  const out = layout(snap, { ...OPTS, radius: 4 });
  assert.ok(out.units.every((u) => u.r === 4));
  assert.ok(minSlack(out.units) >= -1e-9, 'units overlap at radius 4');
});
