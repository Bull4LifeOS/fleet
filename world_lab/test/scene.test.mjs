// Tests for piece scene: layout+units+fires+quests composed in one THREE.Scene drawn only on
// change. Headless — real three objects, a counting fake renderer, and the rest piece's manual
// clock as the frame source; no WebGL, no DOM.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import { REGIONS, SCHEMA, firesFrom } from '../src/feed/contract.js';
import { layout } from '../pieces/layout/layout.mjs';
import { questBoard } from '../pieces/quests/quests.mjs';
import { createManualClock } from '../pieces/rest/rest.js';
import {
  dirtyPartsForDelta, firePlacements, fireScaleFor, groundPoint, groundRect,
  questMarkers, regionColorFor, unitGroundPositions,
} from '../pieces/scene/plan.mjs';
import { createWorldScene } from '../pieces/scene/scene.mjs';

const realSnap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// --- synthetic snapshot ---------------------------------------------------------------

function unit(id, over = {}) {
  return {
    id, region: 'R4', kind: 'free_seat', harness: 'h', machine: 'm', model: 'model-x',
    rating: 5, alive: 'working', full_power: true, why: '', held: '', row_now: '',
    score: 5, fail_rate: null, done_7d: null, subagents: null, stealth: false, free: true,
    ...over,
  };
}

function synthSnap() {
  return {
    schema: SCHEMA,
    at: '2026-12-16T00:00:00Z',
    sources: {
      units: { name: 'test', at: '2026-12-16T00:00:00Z' },
      jobs: { name: 'test', at: '2026-12-16T00:00:00Z' },
      meters: { name: 'test', at: '2026-12-16T00:00:00Z' },
      machines: { name: 'test', at: '2026-12-16T00:00:00Z' },
      quests: { name: 'test', at: '2026-12-16T00:00:00Z' },
    },
    regions: REGIONS.map((r) => ({ ...r })),
    units: [
      unit('u_one', { region: 'R4', alive: 'working', rating: 8 }),
      unit('u_two', { region: 'R6', alive: 'waiting', rating: null, score: 4 }),
      unit('u_burn', { region: 'R6', alive: 'stopped', rating: 3 }),
    ],
    jobs: [{ id: 'j_one', region: 'R4', owner: 'u_one', every_s: 60, enabled: true }],
    meters: [{ id: 'm_red', region: 'R4', value: 9, level: 'RED', target: 'low', why: 'hot' }],
    machines: [],
    quests: [
      { id: 'q_open', region: 'R6', title: 'open work', status: 'claimed', lane: 'lane-x', assignee: 'u_two', difficulty: 2, age_h: 100 },
      { id: 'q_blocked', region: 'R4', title: 'blocked work', status: 'blocked', lane: 'lane-x', assignee: '', difficulty: 3, age_h: 5 },
    ],
  };
}

function delta(seq, ops, at = '2026-12-16T00:01:00Z') {
  return { schema: SCHEMA, at, seq, ops };
}

// --- rigs -------------------------------------------------------------------------------

function fakeRenderer() {
  return {
    calls: 0,
    lastScene: null,
    lastCamera: null,
    disposeCalls: 0,
    render(scene, camera) { this.calls += 1; this.lastScene = scene; this.lastCamera = camera; },
    dispose() { this.disposeCalls += 1; },
  };
}

function rig(snapshot = synthSnap(), extra = {}) {
  const clock = createManualClock({ frameMs: 20 });
  const renderer = fakeRenderer();
  const world = createWorldScene({ snapshot, renderer, clock, ...extra });
  return { world, clock, renderer };
}

function matrixAt(mesh, i) {
  const m = new THREE.Matrix4();
  mesh.getMatrixAt(i, m);
  return m.elements;
}
function translationAt(mesh, i) {
  const e = matrixAt(mesh, i);
  return [e[12], e[13], e[14]];
}
function scaleAt(mesh, i) {
  const e = matrixAt(mesh, i);
  return [e[0], e[5], e[10]];
}
function insideGroundRect(ground, rect) {
  return Math.abs(ground.x - rect.cx) <= rect.w / 2 + 1e-9
    && Math.abs(ground.z - rect.cz) <= rect.d / 2 + 1e-9;
}
function layOf(snapshot) {
  return layout(snapshot, { width: 1200, height: 800, seed: 0 });
}
function groundRegionOf(snapshot, regionId) {
  const lay = layOf(snapshot);
  return groundRect(lay.regions.find((r) => r.id === regionId));
}

// --- pure plan: dirty marking -------------------------------------------------------------

test('dirtyPartsForDelta maps each collection to only the parts it can move', () => {
  const one = (coll) => delta(1, [{ op: 'upsert', coll, id: 'x', value: {} }]);
  assert.deepEqual(dirtyPartsForDelta(one('units')), ['layout', 'units', 'fires']);
  assert.deepEqual(dirtyPartsForDelta(one('quests')), ['layout', 'fires', 'quests']);
  assert.deepEqual(dirtyPartsForDelta(one('meters')), ['layout', 'fires']);
  assert.deepEqual(dirtyPartsForDelta(one('jobs')), ['layout']);
  assert.deepEqual(dirtyPartsForDelta(one('machines')), ['fires']);
  // A mixed delta unions its parts, de-duplicated, in canonical PART order.
  assert.deepEqual(
    dirtyPartsForDelta(delta(1, [
      { op: 'upsert', coll: 'quests', id: 'q', value: {} },
      { op: 'upsert', coll: 'units', id: 'u', value: {} },
      { op: 'remove', coll: 'units', id: 'u2' },
    ])),
    ['layout', 'units', 'fires', 'quests'],
  );
  // No ops touches nothing.
  assert.deepEqual(dirtyPartsForDelta(delta(9, [])), []);
});

test('dirtyPartsForDelta refuses a malformed delta or unknown collection', () => {
  assert.throws(() => dirtyPartsForDelta(null), TypeError);
  assert.throws(() => dirtyPartsForDelta({ schema: SCHEMA, seq: 1 }), TypeError);
  assert.throws(() => dirtyPartsForDelta(delta(1, [{ op: 'upsert', coll: 'fires', id: 'f', value: {} }])), /unknown collection/);
  assert.throws(() => dirtyPartsForDelta(delta(1, [null])), TypeError);
});

// --- pure plan: ground mapping -------------------------------------------------------------

test('groundPoint and groundRect centre the canvas on the ground plane', () => {
  assert.deepEqual(groundPoint(600, 400), { x: 0, z: 0 });
  assert.deepEqual(groundPoint(0, 0), { x: -75, z: -50 });
  assert.deepEqual(groundPoint(1200, 800), { x: 75, z: 50 });
  assert.deepEqual(groundRect({ x: 0, y: 0, w: 1200, h: 800 }), { cx: 0, cz: 0, w: 150, d: 100 });
  assert.throws(() => groundPoint(NaN, 0), TypeError);
  assert.throws(() => groundPoint(0, 0, { scale: 0 }), TypeError);
  assert.throws(() => groundRect({ x: 0, y: 0, w: -1, h: 10 }), TypeError);
});

test('unitGroundPositions puts every unit inside its own region ground rect', () => {
  const snap = synthSnap();
  const lay = layOf(snap);
  const pos = unitGroundPositions(lay);
  assert.equal(pos.size, snap.units.length);
  for (const u of lay.units) {
    const [x, z] = pos.get(u.id);
    assert.ok(insideGroundRect({ x, z }, groundRegionOf(snap, u.region)), `${u.id} inside ${u.region}`);
  }
});

test('firePlacements keeps every fire, inside its region, with a clamped visual scale', () => {
  const snap = synthSnap();
  const lay = layOf(snap);
  const fires = firesFrom(snap).map((f, i) => ({ ...f, size: i === 0 ? 4 : 1, age_s: 0 }));
  const placed = firePlacements(fires, lay);
  assert.deepEqual(placed.map((p) => p.id), fires.map((f) => f.id), 'no fire dropped, order kept');
  for (const p of placed) {
    assert.ok(insideGroundRect(p, groundRegionOf(snap, p.region)), `${p.id} inside ${p.region}`);
    assert.ok(p.scale > 0 && p.scale <= 3, `${p.id} scale ${p.scale} clamped`);
    assert.equal(p.y, 0);
  }
  assert.ok(fireScaleFor(4) > fireScaleFor(1), 'RED base out-scales AMBER base');
  assert.equal(fireScaleFor(1000), 3, 'an ancient fire stops growing visually (data size is uncapped)');
  assert.equal(fireScaleFor(0), 0.4, 'a zero-size fire still gets the floor scale');
  assert.throws(() => firePlacements([{ id: 'f', region: 'R9', level: 'RED', size: 4 }], { regions: lay.regions.slice(0, 2), units: [] }), /R9/);
});

test('questMarkers carries one marker per region with blocked and sitting heat', () => {
  const snap = synthSnap();
  const lay = layOf(snap);
  const markers = questMarkers(questBoard(snap), lay);
  assert.equal(markers.length, lay.regions.length);
  const byRegion = new Map(markers.map((m) => [m.region, m]));
  assert.equal(byRegion.get('R4').blocked, 1);
  assert.equal(byRegion.get('R4').heat, 2, 'a blocked quest is the hottest marker');
  assert.equal(byRegion.get('R6').sittingCount, 1, 'the claimed overdue quest sits');
  assert.equal(byRegion.get('R6').heat, 1);
  assert.equal(byRegion.get('R1').open, 0);
  assert.equal(byRegion.get('R1').heat, 0);
  for (const m of markers) {
    assert.ok(insideGroundRect(m, groundRegionOf(snap, m.region)), `${m.region} marker inside`);
    assert.ok(m.scale > 0);
  }
  assert.ok(byRegion.get('R6').scale > byRegion.get('R1').scale, 'more open quests, bigger marker');
});

test('regionColorFor is deterministic per region', () => {
  assert.equal(regionColorFor('R1', 0), regionColorFor('R1', 7));
  assert.notEqual(regionColorFor('R1', 0), regionColorFor('R2', 1));
});

// --- construction ----------------------------------------------------------------------------

test('construction mounts layout, units, fires and quests in one scene and draws nothing', () => {
  const { world, clock, renderer } = rig();
  try {
    assert.equal(renderer.calls, 0, 'mounting alone draws no frame');
    assert.deepEqual(world.scene.children.map((c) => c.name), ['regions', 'units', 'fires', 'quests']);
    assert.equal(world.regionMesh.count, 10);
    assert.equal(world.unitLayer.count, 3);
    assert.equal(world.fireMesh.count, 3, 'stopped unit + RED meter + blocked quest');
    assert.equal(world.questMesh.count, 10);
    assert.equal(world.framesRendered, 0);
    clock.advance(60000);
    assert.equal(clock.runUntilIdle(), 0, 'no frame is even scheduled at rest');
    assert.equal(renderer.calls, 0);
    assert.equal(world.loopPending(), false);
  } finally { world.dispose(); }
});

test('a passed-in scene and camera are the ones drawn into', () => {
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(60, 1, 0.1, 500);
  const clock = createManualClock();
  const renderer = fakeRenderer();
  const world = createWorldScene({ snapshot: synthSnap(), renderer, clock, scene, camera });
  try {
    assert.equal(world.scene, scene);
    assert.equal(world.camera, camera);
    world.invalidate();
    clock.runUntilIdle();
    assert.equal(renderer.lastScene, scene);
    assert.equal(renderer.lastCamera, camera);
    assert.equal(renderer.calls, 1);
  } finally { world.dispose(); }
});

test('default camera frames the whole ground between near and far at tiny and huge positive scales', () => {
  for (const scale of [0.1, 20000]) {
    const { world } = rig(synthSnap(), { scale });
    try {
      const camera = world.camera;
      camera.updateMatrixWorld(true);
      const halfW = 1200 / (2 * scale);
      const halfH = 800 / (2 * scale);
      for (const x of [-halfW, halfW]) {
        for (const z of [-halfH, halfH]) {
          const corner = new THREE.Vector3(x, 0, z);
          const view = corner.clone().applyMatrix4(camera.matrixWorldInverse);
          const depth = -view.z;
          assert.ok(
            depth > camera.near && depth < camera.far,
            `scale ${scale} corner (${x}, 0, ${z}) depth ${depth} outside near/far (${camera.near}, ${camera.far})`,
          );
          const ndc = corner.clone().project(camera);
          assert.ok(
            Number.isFinite(ndc.z) && ndc.z >= -1 && ndc.z <= 1,
            `scale ${scale} corner (${x}, 0, ${z}) projected z ${ndc.z} clipped`,
          );
        }
      }
    } finally { world.dispose(); }
  }
});

test('construction without a frame source refuses before touching the passed scene', () => {
  const scene = new THREE.Scene();
  assert.throws(
    () => createWorldScene({ snapshot: synthSnap(), renderer: fakeRenderer(), scene }),
    /requestFrame/,
  );
  assert.equal(scene.children.length, 0, 'the passed scene was never touched');
});

test('constructor refuses a missing renderer, snapshot or bad seam', () => {
  const clock = createManualClock();
  assert.throws(() => createWorldScene({ snapshot: synthSnap(), clock }), /renderer\.render/);
  assert.throws(() => createWorldScene({ snapshot: synthSnap(), renderer: {}, clock }), /renderer\.render/);
  assert.throws(() => createWorldScene({ renderer: fakeRenderer(), clock }), /snapshot/);
  assert.throws(() => createWorldScene({ snapshot: synthSnap(), renderer: fakeRenderer(), clock, THREE: {} }), /THREE\.Scene/);
});

// --- render on change --------------------------------------------------------------------------

test('60 s with no change renders 0 frames and invalidate coalesces to one frame', () => {
  const { world, clock, renderer } = rig();
  try {
    clock.advance(60000);
    clock.runUntilIdle();
    assert.equal(renderer.calls, 0, '60 s at rest: 0 frames');
    for (let i = 0; i < 5; i += 1) world.invalidate();
    assert.equal(clock.pending, 1, 'five invalidations schedule exactly one frame');
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1);
    assert.equal(world.stats().invalidations, 5);
    assert.equal(world.stats().coalesced, 4);
    clock.advance(60000);
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1, 'still nothing after another idle minute');
  } finally { world.dispose(); }
});

test('a delta to one unit redraws once and rewrites no quest part', () => {
  const { world, clock, renderer } = rig();
  try {
    const out = world.applyDelta(delta(1, [{ op: 'upsert', coll: 'units', id: 'u_one', value: { alive: 'waiting' } }]));
    assert.deepEqual(out.dirty, ['layout', 'units', 'fires']);
    assert.equal(out.seq, 1);
    assert.equal(renderer.calls, 0, 'applying a delta draws nothing by itself');
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1, 'exactly one frame for the one-unit delta');
    assert.equal(world.unitLayer.unit('u_one').alive, 'waiting', 'the unit layer took the change');
    const flushes = world.stats().flushes;
    assert.equal(flushes.units, 1);
    assert.equal(flushes.quests, 0, 'a unit delta never rewrites the quest markers');
    clock.advance(1000);
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1, 'no second frame follows');
  } finally { world.dispose(); }
});

test('several deltas before one frame draw one frame total (frames <= deltas)', () => {
  const { world, clock, renderer } = rig();
  try {
    for (let seq = 1; seq <= 5; seq += 1) {
      world.applyDelta(delta(seq, [{ op: 'upsert', coll: 'units', id: 'u_two', value: { alive: seq % 2 ? 'working' : 'waiting' } }]));
    }
    assert.equal(renderer.calls, 0);
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1, 'five deltas coalesced into one drawn frame');
    assert.equal(world.snapshot.seq, 5);
    assert.equal(world.unitLayer.unit('u_two').alive, 'working');
  } finally { world.dispose(); }
});

test('a quest delta rewrites quests and fires but not the unit bodies', () => {
  const { world, clock, renderer } = rig();
  try {
    const firesBefore = world.fireMesh.count;
    const out = world.applyDelta(delta(1, [{ op: 'upsert', coll: 'quests', id: 'q_open', value: { status: 'blocked' } }]));
    assert.deepEqual(out.dirty, ['layout', 'fires', 'quests']);
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1);
    const flushes = world.stats().flushes;
    assert.equal(flushes.quests, 1);
    assert.equal(flushes.units, 0, 'no unit instance was rewritten');
    assert.ok(world.fireMesh.count > firesBefore, 'the newly blocked quest burns as a new fire');
  } finally { world.dispose(); }
});

test('a refused delta changes nothing, marks nothing and draws nothing', () => {
  const { world, clock, renderer } = rig();
  try {
    const before = world.snapshot;
    assert.throws(
      () => world.applyDelta(delta(7, [{ op: 'upsert', coll: 'units', id: 'u_one', value: { alive: 'stopped' } }])),
      /ask for a fresh snapshot/,
    );
    assert.throws(
      () => world.applyDelta(delta(1, [{ op: 'upsert', coll: 'bogus', id: 'x', value: {} }])),
      /unknown collection/,
    );
    assert.equal(world.snapshot, before, 'snapshot reference untouched');
    assert.equal(world.unitLayer.unit('u_one').alive, 'working');
    assert.deepEqual(world.stats().dirty, []);
    assert.deepEqual(world.stats().flushes, { layout: 0, units: 0, fires: 0, quests: 0 });
    clock.advance(1000);
    clock.runUntilIdle();
    assert.equal(renderer.calls, 0);
  } finally { world.dispose(); }
});

test('an empty delta advances seq but schedules no frame', () => {
  const { world, clock, renderer } = rig();
  try {
    const out = world.applyDelta(delta(1, []));
    assert.deepEqual(out, { seq: 1, dirty: [] });
    assert.equal(world.snapshot.seq, 1);
    clock.runUntilIdle();
    assert.equal(renderer.calls, 0, 'nothing changed, nothing drawn');
  } finally { world.dispose(); }
});

test('a layout-moving delta resizes region planes and repositions their markers', () => {
  const { world, clock, renderer } = rig();
  try {
    const r6 = layOf(world.snapshot).regions.findIndex((r) => r.id === 'R6');
    const before = scaleAt(world.regionMesh, r6);
    const markerBefore = translationAt(world.questMesh, r6);
    const ops = [];
    for (let i = 0; i < 40; i += 1) {
      ops.push({ op: 'upsert', coll: 'jobs', id: `j_fill_${i}`, value: { region: 'R6', owner: 'u_two', every_s: 30, enabled: true } });
    }
    const out = world.applyDelta(delta(1, ops));
    assert.deepEqual(out.dirty, ['layout']);
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1);
    const after = scaleAt(world.regionMesh, r6);
    assert.ok(Math.abs(after[0] - before[0]) > 1e-9 || Math.abs(after[2] - before[2]) > 1e-9, 'R6 ground rect resized');
    assert.equal(world.stats().flushes.layout, 1);
    // The R6 quest marker moved with its rect and still sits inside the new R6 ground rect.
    const rect = groundRegionOf(world.snapshot, 'R6');
    const [mx, , mz] = translationAt(world.questMesh, r6);
    assert.ok(Math.abs(mx - markerBefore[0]) > 1e-9 || Math.abs(mz - markerBefore[2]) > 1e-9, 'marker translation followed the resized rect');
    assert.ok(insideGroundRect({ x: mx, z: mz }, rect), 'marker inside the new rect');
  } finally { world.dispose(); }
});

test('the real snapshot composes whole: 77 units, 10 regions, 24 fires, one frame per delta', () => {
  assert.equal(realSnap.units.length, 77, 'snapshot premise: 77 units');
  assert.equal(realSnap.regions.length, 10, 'snapshot premise: 10 regions');
  assert.equal(firesFrom(realSnap).length, 24, 'snapshot premise: 24 derived fires');
  const { world, clock, renderer } = rig(realSnap);
  try {
    assert.equal(world.unitLayer.count, 77);
    assert.equal(world.regionMesh.count, 10);
    assert.equal(world.fireMesh.count, 24);
    assert.equal(world.questMesh.count, 10);
    const first = realSnap.units[0];
    world.applyDelta(delta(1, [{ op: 'upsert', coll: 'units', id: first.id, value: { alive: first.alive === 'working' ? 'waiting' : 'working' } }]));
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1);
    assert.equal(world.unitLayer.count, 77);
  } finally { world.dispose(); }
});

test('a rating delta reseats the unit box on the ground', () => {
  const { world, clock, renderer } = rig();
  try {
    const i = world.unitLayer.indexOfId('u_one');
    const before = matrixAt(world.unitLayer.mesh, i);
    world.applyDelta(delta(1, [{ op: 'upsert', coll: 'units', id: 'u_one', value: { rating: 0 } }]));
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1);
    const after = matrixAt(world.unitLayer.mesh, i);
    assert.ok(after[5] < before[5], `box shrank (${before[5]} -> ${after[5]})`);
    assert.ok(Math.abs(after[13] - after[5] / 2) < 1e-6, `box bottom stays on the ground: y=${after[13]}, half-height=${after[5] / 2}`);
  } finally { world.dispose(); }
});

test('malformed unit ops are refused at apply time and never poison the next frame', () => {
  const { world, clock, renderer } = rig();
  try {
    const before = world.snapshot;
    assert.throws(
      () => world.applyDelta(delta(1, [{ op: 'remove', coll: 'units', id: '' }])),
      /non-empty string/,
      'a remove the contract silently no-ops is refused here before commit',
    );
    assert.throws(
      () => world.applyDelta(delta(1, [{ op: 'upsert', coll: 'units', id: '', value: unit('') }])),
      /non-empty string/,
      'a contract-valid empty-id upsert is refused here (the unit layer needs a real id)',
    );
    assert.throws(
      () => world.applyDelta(delta(1, [{ op: 'upsert', coll: 'units', id: 'u_one', value: ['waiting'] }])),
      /must be an object/,
    );
    assert.equal(world.snapshot, before, 'refusals commit nothing');
    assert.deepEqual(world.stats().dirty, []);
    // The scene is not poisoned: the next valid delta (still seq 1) applies and draws.
    world.applyDelta(delta(1, [{ op: 'upsert', coll: 'units', id: 'u_one', value: { alive: 'waiting' } }]));
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1);
    assert.equal(world.unitLayer.unit('u_one').alive, 'waiting');
  } finally { world.dispose(); }
});

test('a unit upsert value carrying a stray id follows the contract and forces the op id', () => {
  const { world, clock, renderer } = rig();
  try {
    world.applyDelta(delta(1, [{ op: 'upsert', coll: 'units', id: 'u_one', value: { id: 'stray', alive: 'waiting' } }]));
    clock.runUntilIdle();
    assert.equal(renderer.calls, 1);
    assert.equal(world.unitLayer.unit('u_one').alive, 'waiting');
    assert.equal(world.unitLayer.indexOfId('stray'), -1);
  } finally { world.dispose(); }
});

test('a delta can remove and add units end to end', () => {
  const { world, clock, renderer } = rig();
  try {
    world.applyDelta(delta(1, [{ op: 'remove', coll: 'units', id: 'u_burn' }]));
    clock.runUntilIdle();
    assert.equal(world.unitLayer.count, 2);
    assert.equal(world.fireMesh.count, 2, 'the stopped unit no longer burns');
    world.applyDelta(delta(2, [{ op: 'upsert', coll: 'units', id: 'u_new', value: unit('u_new', { region: 'R4', alive: 'working' }) }]));
    clock.runUntilIdle();
    assert.equal(renderer.calls, 2);
    assert.equal(world.unitLayer.count, 3);
    assert.equal(world.unitLayer.unit('u_new').alive, 'working');
    const i = world.unitLayer.indexOfId('u_new');
    const [tx, , tz] = translationAt(world.unitLayer.mesh, i);
    assert.ok(insideGroundRect({ x: tx, z: tz }, groundRegionOf(world.snapshot, 'R4')), 'the new unit lands inside R4');
  } finally { world.dispose(); }
});

// --- dispose -------------------------------------------------------------------------------------

test('dispose frees every geometry and material exactly once and removes the groups', () => {
  const { world, clock, renderer } = rig();
  const geos = new Set();
  const mats = new Set();
  const meshes = new Set();
  world.scene.traverse((o) => {
    if (o.geometry) geos.add(o.geometry);
    const list = Array.isArray(o.material) ? o.material : o.material ? [o.material] : [];
    for (const m of list) mats.add(m);
    if (o.isInstancedMesh) meshes.add(o);
  });
  assert.ok(geos.size >= 4 && mats.size >= 4 && meshes.size >= 5, `premise: ${geos.size} geos, ${mats.size} mats, ${meshes.size} meshes`);
  const counts = new Map();
  const wrap = (obj, tag) => {
    const orig = obj.dispose.bind(obj);
    counts.set(tag, 0);
    obj.dispose = () => { counts.set(tag, counts.get(tag) + 1); orig(); };
  };
  [...geos].forEach((g, i) => wrap(g, `geo${i}`));
  [...mats].forEach((m, i) => wrap(m, `mat${i}`));
  [...meshes].forEach((m, i) => wrap(m, `mesh${i}`));
  world.dispose();
  for (const [tag, n] of counts) assert.equal(n, 1, `${tag} disposed exactly once`);
  assert.equal(world.scene.children.length, 0, 'groups removed from the scene');
  assert.equal(renderer.disposeCalls, 0, 'the caller-owned renderer is never disposed');
  assert.equal(world.loopPending(), false);
  world.dispose();
  for (const [tag, n] of counts) assert.equal(n, 1, `${tag} still once after a second dispose`);
  assert.equal(world.invalidate(), false, 'invalidate after dispose is a no-op refusal');
  assert.throws(() => world.applyDelta(delta(1, [])), /disposed/);
  assert.equal(clock.runUntilIdle(), 0);
});
