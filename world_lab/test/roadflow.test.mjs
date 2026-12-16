import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import {
  createRoadFlow, touchedRegions, deltaPairs, pulseScaleForCount,
} from '../pieces/roadflow/roadflow.mjs';
import { createRoadPulseLayer } from '../pieces/roadflow/layer.mjs';
import { layout } from '../pieces/layout/layout.mjs';
import { createRenderLoop, createManualClock } from '../pieces/rest/rest.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// A small pre-delta snapshot: one quest on the board (R8), seats (R4, R1), a job in R1.
function before() {
  return {
    schema: 'b4l-world/1', at: '2026-12-16T00:00:00Z', seq: 7,
    regions: snap.regions,
    units: [
      { id: 'seat-a', region: 'R4' },
      { id: 'seat-b', region: 'R1' },
    ],
    jobs: [{ id: 'job-1', region: 'R1' }],
    meters: [], machines: [],
    quests: [{ id: 'row-1', region: 'R8' }],
  };
}
const delta = (ops, seq = 8) => ({ schema: 'b4l-world/1', at: '2026-12-16T00:00:01Z', seq, ops });
const POS = { R8: { x: 0, y: 0 }, R4: { x: 30, y: 40 }, R1: { x: 0, y: 90 }, R3: { x: 60, y: 40 } };
const flow = (over = {}) => createRoadFlow({ positions: POS, ...over });

test('no delta means no pulses at rest over 60 s and no frame is ever needed', () => {
  const f = flow();
  for (let t = 0; t <= 60000; t += 1000) {
    assert.equal(f.needsFrame(t), false, `t=${t}`);
    assert.deepEqual(f.tick(t), []);
  }
  assert.deepEqual(f.stats(), { deltas: 0, pairs: 0, spawned: 0, merged: 0, expired: 0, active: 0, lastAt: 60000 });
});

test('a single-region delta spawns no pulse', () => {
  const f = flow();
  const out = f.applyDelta(before(), delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { status: 'claimed' } }]), 0);
  assert.deepEqual(out, []);
  assert.equal(f.tick(0).length, 0);
  assert.equal(f.stats().deltas, 1);
  assert.equal(f.stats().pairs, 0);
});

test('an empty-ops delta spawns no pulse', () => {
  const f = flow();
  assert.deepEqual(f.applyDelta(before(), delta([]), 0), []);
  assert.equal(f.stats().deltas, 1);
});

test('a remove-only delta spawns no pulse', () => {
  const f = flow();
  const out = f.applyDelta(before(), delta([{ op: 'remove', coll: 'quests', id: 'row-1' }]), 0);
  assert.deepEqual(out, []);
  assert.equal(f.tick(0).length, 0);
});

test('an insert-only delta spawns no pulse', () => {
  const f = flow();
  const out = f.applyDelta(before(), delta([{ op: 'upsert', coll: 'quests', id: 'row-2', value: { region: 'R4', status: 'todo' } }]), 0);
  assert.deepEqual(out, []);
  assert.equal(f.tick(0).length, 0);
});

test('a region-changing upsert spawns one pulse from the old region to the new region for the fixed duration', () => {
  const f = flow({ durationMs: 1000 });
  const out = f.applyDelta(before(), delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } }]), 1000);
  assert.equal(out.length, 1);
  assert.equal(out[0].from, 'R8');
  assert.equal(out[0].to, 'R4');
  assert.equal(out[0].count, 1);
  assert.equal(out[0].bornAt, 1000);
  assert.equal(out[0].expiresAt, 2000);
  assert.equal(out[0].t, 0);
  assert.deepEqual([out[0].x, out[0].y], [0, 0]);
  const mid = f.tick(1500);
  assert.equal(mid.length, 1);
  assert.equal(mid[0].t, 0.5);
  assert.deepEqual([mid[0].x, mid[0].y], [15, 20]); // halfway R8(0,0) -> R4(30,40)
  assert.equal(f.tick(1999).length, 1);
  assert.deepEqual(f.tick(2000), []); // [bornAt, bornAt+duration): gone at the boundary
  assert.equal(f.stats().expired, 1);
  assert.equal(f.needsFrame(2000), false);
});

test('a two-region delta with no region change spawns one pulse in op order', () => {
  const f = flow();
  // a row claimed: the quest op lives on the board (R8), the seat's unit op in R4.
  const out = f.applyDelta(before(), delta([
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { status: 'claimed', assignee: 'seat-a' } },
    { op: 'upsert', coll: 'units', id: 'seat-a', value: { row_now: 'row-1' } },
  ]), 0);
  assert.equal(out.length, 1);
  assert.equal(out[0].from, 'R8');
  assert.equal(out[0].to, 'R4');
});

test('touchedRegions and deltaPairs derive the region sequence from the pre-delta snapshot', () => {
  const b = before();
  // region change: old then new, consecutive
  assert.deepEqual(touchedRegions(b, delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } }])), ['R8', 'R4']);
  assert.deepEqual(deltaPairs(b, delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } }])), [{ from: 'R8', to: 'R4' }]);
  // same-region edit collapses to one region, no pair
  assert.deepEqual(touchedRegions(b, delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { status: 'done' } }])), ['R8']);
  assert.deepEqual(deltaPairs(b, delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { status: 'done' } }])), []);
  // remove contributes only its old region; insert only its new one
  assert.deepEqual(touchedRegions(b, delta([{ op: 'remove', coll: 'units', id: 'seat-a' }])), ['R4']);
  assert.deepEqual(touchedRegions(b, delta([{ op: 'upsert', coll: 'units', id: 'seat-c', value: { region: 'R3' } }])), ['R3']);
  // a span over three regions chains consecutive pairs
  const span = delta([
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { status: 'claimed' } },
    { op: 'upsert', coll: 'units', id: 'seat-a', value: { row_now: 'row-1' } },
    { op: 'upsert', coll: 'jobs', id: 'job-1', value: { enabled: false } },
  ]);
  assert.deepEqual(touchedRegions(b, span), ['R8', 'R4', 'R1']);
  assert.deepEqual(deltaPairs(b, span), [{ from: 'R8', to: 'R4' }, { from: 'R4', to: 'R1' }]);
  // no snapshot at all: only the values' own regions speak
  assert.deepEqual(touchedRegions(null, delta([{ op: 'upsert', coll: 'units', id: 'x', value: { region: 'R1' } }])), ['R1']);
});

test('many deltas on one road within one second merge into one pulse with a count', () => {
  const f = flow({ durationMs: 5000, batchMs: 1000 });
  const cross = () => delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } }]);
  for (const t of [0, 200, 400, 600, 800]) f.applyDelta(before(), cross(), t);
  const live = f.tick(800);
  assert.equal(live.length, 1);
  assert.equal(live[0].count, 5);
  assert.equal(f.stats().spawned, 1);
  assert.equal(f.stats().merged, 4);
  assert.equal(f.stats().pairs, 5);
  assert.equal(f.stats().deltas, 5);
});

test('a delta at exactly born plus batchMs spawns a new pulse instead of merging', () => {
  const f = flow({ durationMs: 5000, batchMs: 1000 });
  const cross = () => delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } }]);
  f.applyDelta(before(), cross(), 0);
  f.applyDelta(before(), cross(), 999); // inside the window: merges
  let live = f.tick(999);
  assert.equal(live.length, 1);
  assert.equal(live[0].count, 2);
  f.applyDelta(before(), cross(), 1000); // window closed: a second pulse, beside the first
  live = f.tick(1000);
  assert.equal(live.length, 2);
  assert.deepEqual(live.map((p) => p.count), [2, 1]);
  assert.equal(f.stats().merged, 1);
});

test('the reverse road in the same second is its own pulse', () => {
  const f = flow({ durationMs: 5000 });
  f.spawn('R8', 'R4', 0);
  f.spawn('R4', 'R8', 100);
  const live = f.tick(100);
  assert.equal(live.length, 2);
  assert.deepEqual(live.map((p) => `${p.from}->${p.to}:${p.count}`), ['R8->R4:1', 'R4->R8:1']);
});

test('merging never extends the fixed lifetime', () => {
  const f = flow({ durationMs: 1000, batchMs: 1000 });
  f.spawn('R8', 'R4', 0);
  f.spawn('R8', 'R4', 900); // merges; expiry must stay at 1000, not slide to 1900
  assert.equal(f.tick(999)[0].count, 2);
  assert.deepEqual(f.tick(1000), []);
});

test('pulses on different roads expire independently', () => {
  const f = flow({ durationMs: 1000 });
  f.spawn('R8', 'R4', 0);
  f.spawn('R8', 'R1', 500);
  assert.equal(f.tick(1000).length, 1);
  assert.equal(f.tick(1000)[0].to, 'R1');
  assert.deepEqual(f.tick(1500), []);
  assert.equal(f.stats().expired, 2);
});

test('positions come from layout region centres and road length is the centre distance', () => {
  const laid = layout(snap, { width: 1200, height: 800, seed: 7 });
  const f = createRoadFlow({ positions: laid.regions });
  const rect = laid.regions.find((r) => r.id === 'R8');
  assert.deepEqual(f.positionOf('R8'), { x: rect.x + rect.w / 2, y: rect.y + rect.h / 2 });
  const road = f.road('R8', 'R4');
  const other = laid.regions.find((r) => r.id === 'R4');
  const want = Math.hypot(
    (other.x + other.w / 2) - (rect.x + rect.w / 2),
    (other.y + other.h / 2) - (rect.y + rect.h / 2),
  );
  assert.ok(Math.abs(road.length - want) < 1e-9, 'length');
  f.spawn('R8', 'R4', 0);
  const p = f.positionAt(f.tick(600)[0], 600); // half of the default 1200 ms
  assert.equal(p.t, 0.5);
  assert.ok(Math.abs(p.x - (road.fromPos.x + road.toPos.x) / 2) < 1e-9, 'mid x');
  assert.ok(Math.abs(p.y - (road.fromPos.y + road.toPos.y) / 2) < 1e-9, 'mid y');
});

test('positions accept a Map, an object, pairs and a function', () => {
  const forms = [
    new Map(Object.entries(POS)),
    POS,
    { R8: [0, 0], R4: [30, 40] },
    (id) => POS[id],
    [{ id: 'R8', x: 0, y: 0, w: 60, h: 80 }, { id: 'R4', x: 30, y: 40 }], // layout rect centre + point
  ];
  for (const positions of forms) {
    const f = createRoadFlow({ positions });
    const p = f.positionOf('R8');
    assert.ok(p && Number.isFinite(p.x) && Number.isFinite(p.y), 'R8 positioned');
  }
  const rects = createRoadFlow({ positions: forms[4] });
  assert.deepEqual(rects.positionOf('R8'), { x: 30, y: 40 }); // centre of the rect
  assert.deepEqual(rects.positionOf('R4'), { x: 30, y: 40 }); // bare point as-is
});

test('a region without a position refuses the whole delta and spawns nothing', () => {
  const f = createRoadFlow({ positions: { R8: POS.R8, R4: POS.R4 } }); // no R1
  const d = delta([
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } }, // R8 -> R4, fine alone
    { op: 'upsert', coll: 'jobs', id: 'job-1', value: { region: 'R2' } }, // ... -> R1 -> R2, no positions
  ]);
  assert.throws(() => f.applyDelta(before(), d, 0), /no position for region R1/);
  assert.equal(f.stats().spawned, 0);
  assert.equal(f.stats().deltas, 0);
  assert.deepEqual(f.tick(0), []);
});

test('malformed options and deltas throw instead of flowing', () => {
  assert.throws(() => createRoadFlow({ durationMs: 0 }), TypeError);
  assert.throws(() => createRoadFlow({ durationMs: -5 }), TypeError);
  assert.throws(() => createRoadFlow({ durationMs: Number.NaN }), TypeError);
  assert.throws(() => createRoadFlow({ batchMs: -1 }), TypeError);
  assert.throws(() => createRoadFlow({ positions: 42 }), TypeError);
  assert.throws(() => createRoadFlow({ positions: { R8: { x: 'a', y: 1 } } }), TypeError);
  const f = flow();
  assert.throws(() => f.applyDelta(before(), null, 0), TypeError);
  assert.throws(() => f.applyDelta(before(), { ops: 'x' }, 0), TypeError);
  assert.throws(() => f.applyDelta(before(), delta([{ op: 'patch', coll: 'units', id: 'seat-a' }]), 0), TypeError);
  assert.throws(() => f.applyDelta(before(), delta([{ op: 'upsert', coll: 'nope', id: 'x', value: {} }]), 0), TypeError);
  assert.throws(() => f.applyDelta(before(), delta([{ op: 'upsert', coll: 'units', id: '', value: {} }]), 0), TypeError);
  assert.throws(() => f.applyDelta(before(), delta([{ op: 'upsert', coll: 'units', id: 'seat-a', value: { region: 7 } }]), 0), TypeError);
  assert.throws(() => f.applyDelta(before(), delta([{ op: 'upsert', coll: 'units', id: 'seat-a', value: { region: 'RX' } }]), 0), /no position for region RX/);
  assert.throws(() => f.spawn('R8', 'R8', 0), TypeError);
  assert.throws(() => createRoadFlow().spawn('R8', 'RX', 0), /unknown region RX/);
  assert.throws(() => f.tick(Number.NaN), TypeError);
  // the whole refused batch above left no partial state behind
  assert.equal(f.stats().spawned, 0);
  f.spawn('R8', 'R4', 100);
  assert.throws(() => f.tick(50), RangeError); // time never goes backwards
  assert.throws(() => f.spawn('R8', 'R4', 99), RangeError);
});

test('returned pulses are snapshots the caller cannot mutate into the flow', () => {
  const f = flow({ durationMs: 5000 });
  const [p] = f.spawn('R8', 'R4', 0);
  assert.ok(Object.isFrozen(p));
  assert.equal(Reflect.set(p, 'count', 999), false);
  assert.equal(f.tick(0)[0].count, 1);
  const pos = f.positionOf('R8');
  pos.x = 999;
  assert.equal(f.positionOf('R8').x, 0);
});

test('a rest render loop driven by needsFrame renders nothing at rest and stops when the pulse expires', () => {
  const f = flow({ durationMs: 1200 });
  const clock = createManualClock({ frameMs: 20 });
  let frames = 0;
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame, cancelFrame: clock.cancelFrame,
    render: (info) => { frames += 1; return f.needsFrame(info.now); },
  });
  clock.advance(60000);
  clock.runFrame();
  assert.equal(frames, 0); // nothing invalidated in 60 s: nothing drawn
  f.applyDelta(before(), delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } }]), clock.now);
  loop.invalidate();
  clock.runUntilIdle(); // frames while the pulse lives, then the loop stops itself
  const afterPulse = frames;
  assert.ok(afterPulse > 0, 'the pulse drew frames');
  assert.ok(clock.now >= 60000 + 1200, 'ran at least the pulse lifetime');
  clock.advance(60000);
  clock.runFrame();
  assert.equal(frames, afterPulse); // and stays stopped
  loop.destroy();
});

function translationAt(mesh, i) {
  const m = new THREE.Matrix4();
  mesh.getMatrixAt(i, m);
  return [m.elements[12], m.elements[13], m.elements[14]];
}
function scaleAt(mesh, i) {
  const m = new THREE.Matrix4();
  mesh.getMatrixAt(i, m);
  return [m.elements[0], m.elements[5], m.elements[10]];
}

test('the three layer draws one instanced sphere per live pulse at the interpolated position and zero at rest', () => {
  const f = flow({ durationMs: 1000 });
  const layer = createRoadPulseLayer(THREE, f, {});
  assert.equal(layer.sync(0), 0); // at rest: nothing drawn
  assert.equal(layer.mesh.count, 0);
  f.spawn('R8', 'R4', 0);
  assert.equal(layer.sync(0), 1);
  assert.deepEqual(translationAt(layer.mesh, 0), [0, 0, 0]);
  assert.equal(layer.sync(500), 1);
  assert.deepEqual(translationAt(layer.mesh, 0), [15, 20, 0]); // midpoint of R8(0,0)->R4(30,40)
  assert.equal(layer.sync(1000), 0); // expired: drawn no more
  assert.equal(layer.mesh.count, 0);
  layer.dispose();
});

test('the layer scales a merged pulse up with its count, capped', () => {
  assert.equal(pulseScaleForCount(1), 1);
  assert.equal(pulseScaleForCount(0), 1);
  assert.ok(pulseScaleForCount(2) > 1);
  assert.ok(pulseScaleForCount(8) > pulseScaleForCount(2));
  assert.equal(pulseScaleForCount(100000), 2); // capped
  const f = flow({ durationMs: 60000, batchMs: 1000 });
  for (const t of [0, 100, 200, 300]) f.spawn('R8', 'R4', t); // count 4
  const layer = createRoadPulseLayer(THREE, f, { radius: 2 });
  layer.sync(300);
  const [sx] = scaleAt(layer.mesh, 0);
  assert.ok(Math.abs(sx - 2 * pulseScaleForCount(4)) < 1e-6, `scale ${sx}`);
  layer.dispose();
});

test('the layer honours a caller toVector3 mapper and dispose releases its geometry', () => {
  const f = flow({ durationMs: 1000 });
  f.spawn('R8', 'R4', 0);
  const layer = createRoadPulseLayer(THREE, f, {
    toVector3: (p) => new THREE.Vector3(p.x, 0, p.y), // Suite ground plane: layout y becomes z
  });
  layer.sync(500);
  assert.deepEqual(translationAt(layer.mesh, 0), [15, 0, 20]);
  let geometryDisposes = 0;
  const origDispose = layer.mesh.geometry.dispose.bind(layer.mesh.geometry);
  layer.mesh.geometry.dispose = () => { geometryDisposes += 1; origDispose(); };
  layer.dispose();
  assert.ok(geometryDisposes >= 1, 'geometry disposed');
  assert.throws(() => layer.sync(500), /disposed/); // sync after dispose writes nothing
});

test('the layer adds its mesh to a scene passed in', () => {
  const scene = new THREE.Scene();
  const layer = createRoadPulseLayer(THREE, flow(), { scene });
  assert.ok(scene.children.includes(layer.mesh));
  layer.dispose();
});

test('the layer refuses a flow without positions, an exceeded capacity and a THREE missing pieces', () => {
  assert.throws(() => createRoadPulseLayer({}, flow(), {}), TypeError);
  const noPos = createRoadFlow({ durationMs: 1000 });
  noPos.spawn('R8', 'R4', 0);
  const layer = createRoadPulseLayer(THREE, noPos, {});
  assert.throws(() => layer.sync(0), /needs positions/);
  layer.dispose();
  const f = flow({ durationMs: 1000 });
  f.spawn('R8', 'R4', 0);
  f.spawn('R8', 'R1', 0);
  const small = createRoadPulseLayer(THREE, f, { capacity: 1 });
  assert.throws(() => small.sync(0), RangeError);
  small.dispose();
});

test('ops on the same record in one delta follow the sequential merge and echo no reverse pulse', () => {
  // applyDelta applies ops onto the evolving list: op 2 sees the region op 1 left behind.
  const hop = delta([
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } },
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { status: 'claimed' } },
  ]);
  assert.deepEqual(deltaPairs(before(), hop), [{ from: 'R8', to: 'R4' }]);
  const f = flow();
  const out = f.applyDelta(before(), hop, 0);
  assert.equal(out.length, 1);
  assert.equal(`${out[0].from}->${out[0].to}:${out[0].count}`, 'R8->R4:1');
  const chain = delta([
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } },
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R1' } },
  ]);
  assert.deepEqual(deltaPairs(before(), chain), [{ from: 'R8', to: 'R4' }, { from: 'R4', to: 'R1' }]);
});

test('one delta revisiting a road still counts only once on that pulse', () => {
  const f = flow({ durationMs: 5000 });
  const d = delta([
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { status: 'claimed' } }, // R8
    { op: 'upsert', coll: 'units', id: 'seat-a', value: { row_now: 'row-1' } }, // R4
    { op: 'upsert', coll: 'quests', id: 'row-1', value: { assignee: 'seat-a' } }, // R8 again
    { op: 'upsert', coll: 'units', id: 'seat-a', value: { alive: 'working' } }, // R4 again
  ]);
  const out = f.applyDelta(before(), d, 0);
  assert.equal(out.length, 3); // R8->R4, R4->R8, then R8->R4 revisits the first pulse
  assert.deepEqual(f.tick(0).map((p) => p.count), [1, 1]); // one delta, one count per road
  assert.equal(f.stats().spawned, 2);
  assert.equal(f.stats().merged, 0);
  assert.equal(f.stats().pairs, 3);
});

test('a delta envelope the feed would refuse spawns nothing', () => {
  const f = flow();
  const ops = [{ op: 'upsert', coll: 'quests', id: 'row-1', value: { region: 'R4' } }];
  const at = '2026-12-16T00:00:01Z';
  assert.throws(() => f.applyDelta(before(), { at, seq: 8, ops }, 0), /schema/);
  assert.throws(() => f.applyDelta(before(), { schema: 'b4l-world/1', at, seq: '8', ops }, 0), /seq/);
  assert.throws(() => f.applyDelta(before(), { schema: 'b4l-world/1', at: 'not-a-time', seq: 8, ops }, 0), /delta at/);
  assert.throws(() => f.applyDelta(before(), delta(ops, 99), 0), RangeError); // after seq 7 comes 8
  assert.equal(f.stats().spawned, 0);
  assert.equal(f.stats().deltas, 0);
});

test('a snapshot with a duplicate record id refuses derivation instead of guessing', () => {
  const b = before();
  b.quests.push({ id: 'row-1', region: 'R4' });
  assert.throws(
    () => touchedRegions(b, delta([{ op: 'upsert', coll: 'quests', id: 'row-1', value: { status: 'done' } }])),
    /duplicate id/,
  );
});

test('positionAt uses the pulse own lifetime, not the querying flow duration', () => {
  const [p] = flow({ durationMs: 1000 }).spawn('R8', 'R4', 0);
  const other = flow({ durationMs: 2000 });
  assert.equal(other.positionAt(p, 500).t, 0.5);
  assert.equal(other.positionAt(p, 1000).t, 1);
});

test('a real quest region change on the real snapshot spawns a pulse to the new region', () => {
  const quest = snap.quests.find((q) => q.region !== 'R4');
  const f = createRoadFlow({ positions: layout(snap, { width: 1200, height: 800 }).regions });
  const [p] = f.applyDelta(snap, delta([
    { op: 'upsert', coll: 'quests', id: quest.id, value: { region: 'R4' } },
  ], (snap.seq ?? 0) + 1), 0);
  assert.equal(p.from, quest.region);
  assert.equal(p.to, 'R4');
  assert.equal(p.count, 1);
});
