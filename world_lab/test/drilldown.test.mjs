import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import { REGIONS, REGION_IDS, COLLECTIONS, firesFrom } from '../src/feed/contract.js';
import { createRenderLoop, createManualClock } from '../pieces/rest/rest.js';
import {
  FRAME_BUDGET,
  ENTER_FRAMES,
  EXIT_FRAMES,
  DEFAULT_DIM_OPACITY,
  createDrilldown,
  createDrilldownDriver,
  detailForRegion,
  regionIdForUnit,
  regionIdAtPoint,
  applyDrilldownOpacity,
} from '../pieces/drilldown/drilldown.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// A drilldown driven by the rest loop on a manual clock; draw() records every frame's state.
function rig(opts = {}) {
  const clock = createManualClock({ frameMs: 20 });
  const drilldown = createDrilldown(opts);
  const drawn = [];
  let driver;
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame,
    cancelFrame: clock.cancelFrame,
    render: () => driver.frame(),
  });
  driver = createDrilldownDriver({ drilldown, loop, draw: (s) => drawn.push(s) });
  return { clock, drilldown, loop, driver, drawn };
}

function settle(dd, max = 200) {
  let n = 0;
  while (dd.inTransition && n < max) { dd.advance(1); n += 1; }
  return n;
}

test('detail lists match the snapshot counts for every region', () => {
  const fires = firesFrom(snap);
  let totals = null;
  for (const id of REGION_IDS) {
    const d = detailForRegion(snap, id);
    assert.equal(d.regionId, id);
    assert.equal(d.region.id, id);
    assert.deepEqual(d.region, REGIONS.find((r) => r.id === id));
    for (const coll of COLLECTIONS) {
      const want = snap[coll].filter((r) => r.region === id);
      assert.deepEqual(d[coll], want, `${id}.${coll}`);
      assert.equal(d.counts[coll], want.length, `${id}.counts.${coll}`);
    }
    const wantFires = fires.filter((f) => f.region === id);
    assert.deepEqual(d.fires, wantFires, `${id}.fires`);
    assert.equal(d.counts.fires, wantFires.length);
    totals ??= { units: 0, jobs: 0, meters: 0, machines: 0, quests: 0, fires: 0 };
    for (const k of Object.keys(totals)) totals[k] += d.counts[k];
  }
  assert.deepEqual(totals, {
    units: snap.units.length, jobs: snap.jobs.length, meters: snap.meters.length,
    machines: snap.machines.length, quests: snap.quests.length, fires: fires.length,
  });
});

test('detail lists are frozen copies and the snapshot is not mutated', () => {
  const before = JSON.stringify(snap);
  const d = detailForRegion(snap, 'R4');
  for (const coll of [...COLLECTIONS, 'fires']) {
    assert.equal(Object.isFrozen(d[coll]), true, `${coll} list frozen`);
  }
  assert.equal(Object.isFrozen(d), true);
  assert.equal(Object.isFrozen(d.counts), true);
  assert.throws(() => d.units.push({ id: 'x' }), TypeError);
  assert.equal(JSON.stringify(snap), before);
});

test('detailForRegion refuses an unknown region and a malformed snapshot', () => {
  assert.throws(() => detailForRegion(snap, 'R99'), RangeError);
  assert.throws(() => detailForRegion(snap, 4), TypeError);
  assert.throws(() => detailForRegion(null, 'R1'), TypeError);
  assert.throws(() => detailForRegion({ units: 'nope' }, 'R1'), TypeError);
  // Missing collections read as empty lists (the layout piece's convention), fires included.
  const d = detailForRegion({ units: [{ id: 'u1', region: 'R2' }] }, 'R2');
  assert.equal(d.counts.units, 1);
  assert.equal(d.counts.fires, 0);
  assert.deepEqual(d.quests, []);
});

test('enter transition settles within the frame budget for every region', () => {
  assert.equal(FRAME_BUDGET, 30);
  const { clock, driver, drilldown, drawn } = rig();
  for (const id of REGION_IDS) {
    const before = drawn.length;
    driver.enter(id, snap);
    clock.runUntilIdle(200);
    const enterFrames = drawn.length - before;
    assert.equal(drilldown.mode, 'detail', `${id} settles in detail`);
    assert.equal(drilldown.regionId, id);
    assert.equal(enterFrames, 18, `${id} enter frames`);
    assert.ok(enterFrames <= FRAME_BUDGET);
    assert.equal(drilldown.detail.regionId, id);
    const midExit = drawn.length;
    driver.back();
    clock.runUntilIdle(200);
    const exitFrames = drawn.length - midExit;
    assert.equal(drilldown.mode, 'map', `${id} settles back at the map`);
    assert.equal(exitFrames, 12, `${id} exit frames`);
    assert.ok(exitFrames <= FRAME_BUDGET);
  }
  const stats = driver.stats();
  assert.equal(stats.transitions.length, REGION_IDS.length * 2);
  assert.equal(stats.maxTransitionFrames, 18);
  assert.ok(stats.transitions.every((t) => t.frames <= FRAME_BUDGET));
});

test('back restores the map state exactly', () => {
  const dd = createDrilldown();
  const initial = dd.state();
  assert.deepEqual(initial, { mode: 'map', regionId: null, progress: 0, frame: 0, transitionFrames: 0, detail: null });
  dd.enter('R3', snap);
  settle(dd);
  assert.equal(dd.mode, 'detail');
  dd.back();
  settle(dd);
  assert.deepEqual(dd.state(), initial);
  for (const id of REGION_IDS) {
    assert.equal(dd.opacityFor(id), 1, `${id} opacity restored`);
    assert.equal(dd.isFrozen(id), false, `${id} unfrozen`);
  }
  assert.deepEqual(dd.frozenRegions(), []);
});

test('other regions dim and freeze during drill-down and restore after back', () => {
  const dd = createDrilldown();
  for (const id of REGION_IDS) assert.equal(dd.opacityFor(id), 1);
  dd.enter('R8', snap);
  dd.advance(9); // halfway in (of 18)
  assert.equal(dd.mode, 'entering');
  assert.equal(dd.opacityFor('R8'), 1, 'focused region stays full opacity');
  const mid = dd.opacityFor('R1');
  assert.ok(mid < 1 && mid > dd.dimOpacity, `mid-enter opacity between dim and 1 (${mid})`);
  assert.equal(dd.isFrozen('R1'), true, 'other regions frozen while entering');
  assert.equal(dd.isFrozen('R8'), false);
  settle(dd);
  assert.equal(dd.mode, 'detail');
  for (const id of REGION_IDS) {
    if (id === 'R8') assert.equal(dd.opacityFor(id), 1);
    else assert.equal(dd.opacityFor(id), dd.dimOpacity, `${id} dimmed in detail`);
    assert.equal(dd.isFrozen(id), id !== 'R8');
  }
  assert.equal(dd.frozenRegions().length, REGION_IDS.length - 1);
  dd.back();
  dd.advance(6); // halfway out (of 12)
  assert.equal(dd.mode, 'exiting');
  const rising = dd.opacityFor('R1');
  assert.ok(rising > dd.dimOpacity && rising < 1, `mid-exit opacity rising (${rising})`);
  assert.equal(dd.isFrozen('R1'), true, 'still frozen until the map is restored');
  settle(dd);
  assert.equal(dd.mode, 'map');
  assert.equal(dd.opacityFor('R1'), 1);
  assert.equal(dd.isFrozen('R1'), false);
});

test('interrupting an enter with back settles within budget and restores the map', () => {
  const dd = createDrilldown();
  const initial = dd.state();
  dd.enter('R4', snap);
  dd.advance(5);
  assert.equal(dd.mode, 'entering');
  dd.back();
  const frames = settle(dd);
  assert.ok(frames >= 1 && frames <= 12, `reversed exit took ${frames} frames`);
  assert.deepEqual(dd.state(), initial);
});

test('re-entering the same region during exit resumes to detail', () => {
  const dd = createDrilldown();
  dd.enter('R5', snap);
  settle(dd);
  dd.back();
  dd.advance(4);
  assert.equal(dd.mode, 'exiting');
  dd.enter('R5', snap);
  assert.equal(dd.mode, 'entering');
  const frames = settle(dd);
  assert.ok(frames >= 1 && frames <= 18, `resumed enter took ${frames} frames`);
  assert.equal(dd.mode, 'detail');
  assert.equal(dd.regionId, 'R5');
  assert.equal(dd.progress, 1);
});

test('entering another region while drilled in is refused', () => {
  const dd = createDrilldown();
  dd.enter('R1', snap);
  assert.throws(() => dd.enter('R2', snap), /call back\(\) first/);
  settle(dd);
  assert.throws(() => dd.enter('R2', snap), /call back\(\) first/);
  dd.back();
  assert.throws(() => dd.enter('R2', snap), /call back\(\) first/);
  settle(dd);
  dd.enter('R2', snap); // at the map again: allowed
  assert.equal(dd.regionId, 'R2');
});

test('back at the map is a no-op that schedules no frame', () => {
  const { clock, driver, drilldown, drawn } = rig();
  const st = driver.back();
  assert.equal(st.mode, 'map');
  assert.equal(drilldown.back().mode, 'map');
  clock.advance(60000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(drawn.length, 0, 'nothing drawn at rest after a map-level back');
});

test('advance refuses negative and fractional steps', () => {
  const dd = createDrilldown();
  dd.enter('R6', snap);
  assert.throws(() => dd.advance(-1), RangeError);
  assert.throws(() => dd.advance(1.5), RangeError);
  assert.throws(() => dd.advance('1'), TypeError);
  assert.equal(dd.advance(0).frame, 0, 'advance(0) is a no-op');
  const n = settle(dd, 1000);
  assert.equal(dd.mode, 'detail');
  const settled = dd.state();
  assert.deepEqual(dd.advance(50), settled, 'extra steps clamp at the settled state');
  assert.equal(n, 18);
});

test('createDrilldown refuses frames over budget and bad dim opacity', () => {
  assert.throws(() => createDrilldown({ enterFrames: 31 }), RangeError);
  assert.throws(() => createDrilldown({ exitFrames: 31 }), RangeError);
  assert.throws(() => createDrilldown({ frameBudget: 0 }), RangeError);
  assert.throws(() => createDrilldown({ enterFrames: 0 }), RangeError);
  assert.throws(() => createDrilldown({ enterFrames: 2.5 }), RangeError);
  assert.throws(() => createDrilldown({ enterFrames: '18' }), TypeError);
  assert.throws(() => createDrilldown({ dimOpacity: 1.5 }), RangeError);
  assert.throws(() => createDrilldown({ dimOpacity: -0.1 }), RangeError);
  assert.throws(() => createDrilldown({ dimOpacity: 'dim' }), TypeError);
  const dd = createDrilldown({ frameBudget: 5, enterFrames: 5, exitFrames: 3 });
  dd.enter('R7', snap);
  assert.equal(settle(dd), 5, 'custom enter leg is exactly enterFrames');
  dd.back();
  assert.equal(settle(dd), 3, 'custom exit leg is exactly exitFrames');
  assert.equal(dd.mode, 'map');
});

test('regionIdForUnit maps a picked unit to its region and misses to null', () => {
  const u = snap.units.find((x) => x.region === 'R6');
  assert.equal(regionIdForUnit(snap, u.id), 'R6');
  assert.equal(regionIdForUnit(snap, 'no-such-unit'), null);
  assert.equal(regionIdForUnit({ units: [] }, 'u1'), null);
  assert.throws(() => regionIdForUnit(snap, 42), TypeError);
  assert.throws(() => regionIdForUnit({ units: 'nope' }, 'u1'), TypeError);
});

test('regionIdForUnit reads an empty-ground click as no region, not a TypeError', () => {
  // The picking piece answers a click that hit no unit with null (its gate: a click on empty
  // ground returns null from both pickers), and that null is exactly what reaches this bridge.
  // No unit picked is no region: null, never a throw. Only a PRESENT id that is not a string
  // refuses (a number, an object), as the piece's API says.
  assert.equal(regionIdForUnit(snap, null), null, 'a click on empty ground reads as no region');
  assert.equal(regionIdForUnit(snap, undefined), null, 'no unit id at all reads as no region');
  assert.equal(regionIdForUnit({ units: [] }, null), null, 'an empty snapshot has no unit to miss');
  assert.equal(regionIdForUnit({ units: [{ id: 'u1' }] }, null), null, 'no id never reaches the collection');
  assert.throws(() => regionIdForUnit(snap, 42), TypeError, 'a number is not a unit id');
  assert.throws(() => regionIdForUnit(snap, { id: 'engine' }), TypeError);
  // The documented paths either side of the defect hold: a hit maps to its region, an unknown
  // id and a unit record with no region both read as no region.
  const u = snap.units.find((x) => x.region === 'R6');
  assert.equal(regionIdForUnit(snap, u.id), 'R6');
  assert.equal(regionIdForUnit(snap, 'no-such-unit'), null);
  assert.equal(regionIdForUnit({ units: [{ id: 'u1' }] }, 'u1'), null);
});

test('regionIdAtPoint finds the layout rect under a point and misses outside', () => {
  const rects = [
    { id: 'R1', x: 0, y: 0, w: 100, h: 50 },
    { id: 'R2', x: 100, y: 0, w: 100, h: 50 },
  ];
  assert.equal(regionIdAtPoint(rects, 50, 25), 'R1');
  assert.equal(regionIdAtPoint(rects, 100, 25), 'R2', 'left edge inclusive');
  assert.equal(regionIdAtPoint(rects, 200, 25), null, 'right edge exclusive');
  assert.equal(regionIdAtPoint(rects, 50, 50), null, 'bottom edge exclusive');
  assert.equal(regionIdAtPoint(rects, -1, 25), null);
  assert.equal(regionIdAtPoint([], 10, 10), null);
  assert.throws(() => regionIdAtPoint(rects, NaN, 10), TypeError);
  assert.throws(() => regionIdAtPoint('nope', 10, 10), TypeError);
});

test('applyDrilldownOpacity dims and freezes three region groups and restores them at the map', () => {
  const groups = new Map();
  for (const id of REGION_IDS) {
    const g = new THREE.Group();
    g.add(new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial()));
    groups.set(id, g);
  }
  const dd = createDrilldown();
  applyDrilldownOpacity(groups, dd); // at the map: everything full, nothing frozen
  for (const id of REGION_IDS) {
    const mat = groups.get(id).children[0].material;
    assert.equal(mat.opacity, 1);
    assert.equal(mat.transparent, false);
    assert.equal(groups.get(id).matrixAutoUpdate, true);
  }
  dd.enter('R4', snap);
  settle(dd);
  applyDrilldownOpacity(groups, dd);
  for (const id of REGION_IDS) {
    const g = groups.get(id);
    const mat = g.children[0].material;
    if (id === 'R4') {
      assert.equal(mat.opacity, 1);
      assert.equal(mat.transparent, false);
      assert.equal(g.matrixAutoUpdate, true);
    } else {
      assert.equal(mat.opacity, dd.dimOpacity, `${id} dimmed`);
      assert.equal(mat.transparent, true, `${id} transparent when dimmed`);
      assert.equal(mat.depthWrite, false, `${id} depthWrite off when dimmed`);
      assert.equal(g.matrixAutoUpdate, false, `${id} frozen`);
    }
  }
  dd.back();
  settle(dd);
  applyDrilldownOpacity(groups, dd);
  for (const id of REGION_IDS) {
    const g = groups.get(id);
    const mat = g.children[0].material;
    assert.equal(mat.opacity, 1, `${id} restored`);
    assert.equal(mat.transparent, false);
    assert.equal(mat.depthWrite, true);
    assert.equal(g.matrixAutoUpdate, true, `${id} unfrozen`);
  }
  // Plain-object form (the Suite may hand in a record instead of a Map).
  const plain = {};
  for (const id of REGION_IDS) plain[id] = groups.get(id);
  dd.enter('R1', snap);
  settle(dd);
  applyDrilldownOpacity(plain, dd);
  assert.equal(plain.R2.children[0].material.opacity, dd.dimOpacity);
  assert.throws(() => applyDrilldownOpacity({ R99: new THREE.Group() }, dd), RangeError);
  assert.throws(() => applyDrilldownOpacity(null, dd), TypeError);
  assert.throws(() => applyDrilldownOpacity(groups, {}), TypeError);
});

test('the driver draws exactly the transition frames then 0 at rest for 60 s', () => {
  const { clock, driver, drilldown, loop, drawn } = rig();
  driver.enter('R8', snap);
  clock.runUntilIdle(200);
  assert.equal(drawn.length, 18);
  assert.equal(loop.pending, false);
  const restFrames = loop.framesRendered;
  for (let s = 0; s < 60; s++) {
    clock.advance(1000);
    assert.equal(clock.runFrame(), 0, `second ${s + 1}: nothing scheduled at rest`);
  }
  assert.equal(clock.now, 60000 + 18 * 20);
  assert.equal(loop.framesRendered, restFrames);
  assert.equal(drawn.length, 18);
  assert.equal(drilldown.mode, 'detail');
  driver.back();
  clock.runUntilIdle(200);
  assert.equal(drawn.length, 30, 'round trip is 18 + 12 frames');
  assert.deepEqual(driver.stats().transitions.map((t) => t.frames), [18, 12]);
});

test('driver invalidate in detail draws one frame and destroy stops drawing', () => {
  const { clock, driver, drawn } = rig();
  driver.enter('R2', snap);
  clock.runUntilIdle(200);
  assert.equal(drawn.length, 18);
  driver.invalidate(); // a delta for the focused region: exactly one drawn frame
  clock.runUntilIdle(200);
  assert.equal(drawn.length, 19);
  const stats = driver.stats();
  assert.equal(stats.framesDrawn, 19);
  assert.equal(stats.maxTransitionFrames, 18, 'the single redraw is not a transition');
  driver.destroy();
  assert.equal(driver.destroyed, true);
  const st = driver.enter('R3', snap); // no-op after destroy: no frame scheduled, no draw
  assert.equal(st.regionId, 'R2');
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(drawn.length, 19);
});

test('detail stays available during exit and clears at the map', () => {
  const dd = createDrilldown();
  dd.enter('R10', snap);
  settle(dd);
  const detail = dd.detail;
  assert.equal(detail.regionId, 'R10');
  dd.back();
  dd.advance(6);
  assert.equal(dd.mode, 'exiting');
  assert.equal(dd.detail, detail, 'panel data survives the exit leg');
  settle(dd);
  assert.equal(dd.detail, null);
});

test('exported frame constants match the drilldown defaults', () => {
  assert.equal(FRAME_BUDGET, 30);
  assert.equal(ENTER_FRAMES, 18);
  assert.equal(EXIT_FRAMES, 12);
  assert.equal(DEFAULT_DIM_OPACITY, 0.18);
  const dd = createDrilldown();
  assert.equal(dd.frameBudget, FRAME_BUDGET);
  assert.equal(dd.enterFrames, ENTER_FRAMES);
  assert.equal(dd.exitFrames, EXIT_FRAMES);
  assert.equal(dd.dimOpacity, DEFAULT_DIM_OPACITY);
  assert.ok(ENTER_FRAMES + EXIT_FRAMES <= FRAME_BUDGET, 'the default round trip fits the budget');
});

test('re-entering the focused region in detail draws no extra frame', () => {
  const { clock, driver, drawn } = rig();
  driver.enter('R2', snap);
  clock.runUntilIdle(200);
  assert.equal(drawn.length, 18);
  driver.enter('R2', snap); // model no-op: already in detail there
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0, 'no frame was scheduled for the no-op enter');
  assert.equal(drawn.length, 18);
});

test('driver without a loop steps manually and invalidate returns false', () => {
  const dd = createDrilldown();
  const drawn = [];
  const driver = createDrilldownDriver({ drilldown: dd, draw: (s) => drawn.push(s) });
  assert.equal(driver.invalidate(), false, 'no loop to invalidate');
  driver.enter('R9', snap);
  let last = true;
  for (let i = 0; i < 18; i++) last = driver.frame();
  assert.equal(last, false, 'the 18th frame settles the enter leg');
  assert.equal(dd.mode, 'detail');
  assert.equal(drawn.length, 18);
  driver.back();
  for (let i = 0; i < 12; i++) last = driver.frame();
  assert.equal(last, false);
  assert.equal(dd.mode, 'map');
  assert.equal(drawn.length, 30);
  assert.deepEqual(driver.stats().transitions.map((t) => t.frames), [18, 12]);
});

test('enter without a snapshot settles in detail with no detail lists', () => {
  const dd = createDrilldown();
  dd.enter('R1');
  settle(dd);
  assert.equal(dd.mode, 'detail');
  assert.equal(dd.regionId, 'R1');
  assert.equal(dd.detail, null, 'no snapshot given: the caller renders its own lists');
});

test('back during exiting is a no-op', () => {
  const dd = createDrilldown();
  dd.enter('R5', snap);
  settle(dd);
  dd.back();
  dd.advance(3);
  const during = dd.state();
  assert.deepEqual(dd.back(), during);
  settle(dd);
  assert.equal(dd.mode, 'map');
});

test('destroy mid-transition stops all further drawing', () => {
  const { clock, driver, drawn } = rig();
  driver.enter('R6', snap);
  clock.runFrame();
  clock.runFrame();
  clock.runFrame();
  assert.equal(drawn.length, 3);
  driver.destroy();
  assert.equal(driver.frame(), false);
  clock.runUntilIdle(50); // a frame may still be queued in the loop; it must draw nothing
  assert.equal(drawn.length, 3);
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(drawn.length, 3);
});

test('detailForRegion skips null records instead of crashing', () => {
  const d = detailForRegion({
    units: [null, { id: 'u1', region: 'R1' }],
    meters: [null],
    machines: [undefined],
    quests: [null],
  }, 'R1');
  assert.equal(d.counts.units, 1);
  assert.equal(d.counts.fires, 0);
});

test('opacityFor and isFrozen refuse an unknown region', () => {
  const dd = createDrilldown();
  assert.throws(() => dd.opacityFor('R99'), RangeError);
  assert.throws(() => dd.opacityFor(1), TypeError);
  assert.throws(() => dd.isFrozen('RX'), RangeError);
  assert.throws(() => dd.enter('R99', snap), RangeError);
  assert.throws(() => dd.enter(9, snap), TypeError);
});
