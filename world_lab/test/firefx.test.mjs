// firefx tests: the pure settle/size/color logic and the three.js layer it drives, headless.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import {
  AGE_CLASS_SCALE,
  DEFAULT_SETTLE_MS,
  KIND_COLORS,
  SMOKE_COLORS,
  UNKNOWN_KIND_COLOR,
  ageClassOf,
  colorForFire,
  createFireFxLayer,
  createFireFxState,
  kindOf,
  poseFor,
  sizeForFire,
} from '../pieces/firefx/firefx.mjs';

function fire(over = {}) {
  return {
    id: 'meter:alpha', region: 'R1', level: 'AMBER', age_s: 0, size: 1, owner: 'R1', ...over,
  };
}

test('pinned kind colours, smoke colours and age scales are exact', () => {
  assert.deepEqual({ ...KIND_COLORS }, {
    meter: 0xff3d1f, unit: 0xff8c1a, machine: 0xffd23f, quest: 0xff2e88,
  });
  assert.deepEqual({ ...SMOKE_COLORS }, {
    meter: 0x7a4a3a, unit: 0x8a6a42, machine: 0x8a854f, quest: 0x6e4a7a,
  });
  assert.equal(UNKNOWN_KIND_COLOR, 0x8a8f98);
  assert.deepEqual({ ...AGE_CLASS_SCALE }, {
    new: 0.8, young: 1.0, established: 1.4, ancient: 1.9,
  });
});

test('color by kind: source and id prefix agree, kinds differ', () => {
  const kinds = ['meter', 'unit', 'machine', 'quest'];
  for (const kind of kinds) {
    assert.equal(kindOf({ source: kind, id: 'whatever:thing' }), kind);
    assert.equal(kindOf({ id: `${kind}:thing` }), kind);
    assert.equal(colorForFire({ source: kind, id: 'x:y' }), KIND_COLORS[kind]);
  }
  const colors = new Set(kinds.map((k) => KIND_COLORS[k]));
  assert.equal(colors.size, kinds.length);
  const smoke = new Set(kinds.map((k) => SMOKE_COLORS[k]));
  assert.equal(smoke.size, kinds.length);
});

test('unknown kind falls back for unrecognised source and id', () => {
  assert.equal(kindOf({ id: 'no-colon-here' }), 'unknown');
  assert.equal(kindOf({ source: 'mystery', id: 'meter:x' }), 'unknown');
  assert.equal(kindOf({ source: '__proto__', id: 'meter:x' }), 'unknown');
  assert.equal(kindOf({}), 'unknown');
  assert.equal(colorForFire({ id: '???' }), UNKNOWN_KIND_COLOR);
});

test('age class boundaries by age_s', () => {
  assert.equal(ageClassOf(0), 'new');
  assert.equal(ageClassOf(299), 'new');
  assert.equal(ageClassOf(300), 'young');
  assert.equal(ageClassOf(3599), 'young');
  assert.equal(ageClassOf(3600), 'established');
  assert.equal(ageClassOf(21599), 'established');
  assert.equal(ageClassOf(21600), 'ancient');
  assert.equal(ageClassOf(-50), 'new');
  assert.equal(ageClassOf(Number.NaN), 'new');
  assert.equal(ageClassOf(fire({ age_s: 3600 })), 'established');
});

test('size by age class scales the fire size', () => {
  assert.equal(sizeForFire(fire({ size: 2, age_s: 0 })), 2 * AGE_CLASS_SCALE.new);
  assert.equal(sizeForFire(fire({ size: 2, age_s: 300 })), 2 * AGE_CLASS_SCALE.young);
  assert.equal(sizeForFire(fire({ size: 2, age_s: 3600 })), 2 * AGE_CLASS_SCALE.established);
  assert.equal(sizeForFire(fire({ size: 2, age_s: 21600 })), 2 * AGE_CLASS_SCALE.ancient);
  assert.ok(AGE_CLASS_SCALE.ancient > AGE_CLASS_SCALE.established);
  assert.ok(AGE_CLASS_SCALE.established > AGE_CLASS_SCALE.young);
  assert.ok(AGE_CLASS_SCALE.young > AGE_CLASS_SCALE.new);
});

test('size fallback uses level base when size is absent', () => {
  // RED base 4 and AMBER base 1 at age 0, each scaled by the new class.
  assert.equal(sizeForFire({ id: 'meter:a', level: 'RED', age_s: 0 }), 4 * AGE_CLASS_SCALE.new);
  assert.equal(sizeForFire({ id: 'meter:b', level: 'AMBER', age_s: 0 }), 1 * AGE_CLASS_SCALE.new);
  // A listed fire with no usable size still draws at the unit base, never invisible.
  assert.equal(sizeForFire({ id: 'meter:c', level: 'GREEN', age_s: 0 }), 1 * AGE_CLASS_SCALE.new);
});

test('settle window ends the frames', () => {
  const st = createFireFxState({ settleMs: 1000 });
  const r = st.sync([fire()], 0);
  assert.equal(r.animating, true);
  assert.equal(st.step(0), true);
  assert.equal(st.step(999), true);
  assert.equal(st.step(1000), false);
  assert.equal(st.step(60000), false);
});

test('identical resync after settle does not re-arm', () => {
  const st = createFireFxState({ settleMs: 1000 });
  st.sync([fire()], 0);
  assert.equal(st.step(5000), false);
  const r = st.sync([fire()], 5000);
  assert.equal(r.changed, false);
  assert.equal(st.step(5000), false);
  assert.equal(st.step(5999), false);
});

test('growth of ten percent re-arms the settle window', () => {
  const st = createFireFxState({ settleMs: 1000 });
  st.sync([fire({ size: 1 })], 0);
  assert.equal(st.step(5000), false);
  st.sync([fire({ size: 1.09 })], 5000);
  assert.equal(st.step(5000), false);
  const r = st.sync([fire({ size: 1.1 })], 6000);
  assert.equal(r.changed, true);
  assert.equal(st.step(6000), true);
  assert.equal(st.step(6999), true);
  assert.equal(st.step(7000), false);
});

test('age class upgrade re-arms even at the same size', () => {
  const st = createFireFxState({ settleMs: 1000 });
  st.sync([fire({ age_s: 0, size: 1 })], 0);
  assert.equal(st.step(10000), false);
  st.sync([fire({ age_s: 300, size: 1 })], 10000);
  assert.equal(st.step(10000), true);
  assert.equal(st.step(11000), false);
});

test('shrinking does not re-arm', () => {
  const st = createFireFxState({ settleMs: 1000 });
  st.sync([fire({ size: 4 })], 0);
  assert.equal(st.step(9000), false);
  const r = st.sync([fire({ size: 1 })], 9000);
  assert.equal(r.changed, true);
  assert.equal(st.step(9000), false);
});

test('growth threshold holds at float boundary sizes', () => {
  const st = createFireFxState({ settleMs: 1000 });
  st.sync([fire({ size: 3 })], 0);
  assert.equal(st.step(9000), false);
  // 3 * 1.1 is 3.3000000000000003 in IEEE754; a size of exactly 3.3 must still re-arm.
  st.sync([fire({ size: 3.3 })], 9000);
  assert.equal(st.step(9000), true);
  assert.equal(st.step(10000), false);
});

test('poseFor is deterministic and clamps to the frozen end pose', () => {
  const st = createFireFxState({ settleMs: 1000 });
  st.sync([fire({ id: 'meter:pose', size: 2, age_s: 3600 })], 500);
  const d = st.instances()[0];
  assert.deepEqual(poseFor(d, 750), poseFor(d, 750));
  assert.equal(poseFor(d, 500).phase, 0);
  assert.equal(poseFor(d, 1500).phase, 1);
  assert.deepEqual(poseFor(d, 1500), poseFor(d, 99999));
  assert.ok(poseFor(d, 1500).smokeScale > poseFor(d, 500).smokeScale);
  assert.ok(poseFor(d, 1500).smokeY > poseFor(d, 500).smokeY);
});

test('a removed fire frees its instance and is born new on return', () => {
  const st = createFireFxState({ settleMs: 1000 });
  st.sync([fire({ id: 'meter:a' }), fire({ id: 'meter:b' })], 0);
  const r = st.sync([fire({ id: 'meter:b' })], 2000);
  assert.deepEqual(r.removed, ['meter:a']);
  assert.deepEqual(st.instances().map((i) => i.id), ['meter:b']);
  assert.equal(st.step(2000), false);
  st.sync([fire({ id: 'meter:b' }), fire({ id: 'meter:a' })], 3000);
  assert.equal(st.step(3000), true);
  assert.equal(st.step(4000), false);
});

test('fires settle independently', () => {
  const st = createFireFxState({ settleMs: 1000 });
  st.sync([fire({ id: 'meter:a' })], 0);
  st.sync([fire({ id: 'meter:a' }), fire({ id: 'meter:b' })], 5000);
  assert.equal(st.step(5500), true);
  assert.equal(st.step(6000), false);
  const a = st.instances().find((i) => i.id === 'meter:a');
  const b = st.instances().find((i) => i.id === 'meter:b');
  assert.equal(a.animUntilMs, 1000);
  assert.equal(b.animUntilMs, 6000);
});

test('state rejects bad settle, duplicate ids and non-array input', () => {
  assert.throws(() => createFireFxState({ settleMs: -1 }), TypeError);
  assert.throws(() => createFireFxState({ settleMs: Number.NaN }), TypeError);
  const st = createFireFxState({ settleMs: 1000 });
  assert.throws(() => st.sync('nope', 0), TypeError);
  assert.throws(() => st.sync([fire(), fire()], 0), /duplicate/);
  assert.throws(() => st.sync([{ id: '' }], 0), TypeError);
  assert.equal(DEFAULT_SETTLE_MS, 8000);
});

test('layer draws one flame and one smoke instance per fire', () => {
  const fires = [
    fire({ id: 'meter:a', region: 'R1', level: 'RED', size: 4 }),
    fire({ id: 'unit:b', region: 'R4', size: 1 }),
    fire({ id: 'machine:c', region: 'R7', size: 1 }),
  ];
  const layer = createFireFxLayer(THREE, fires, { settleMs: 8000, nowMs: 0 });
  assert.equal(layer.count, 3);
  assert.equal(layer.mesh.count, 3);
  assert.equal(layer.smokeMesh.count, 3);
  assert.deepEqual(layer.ids(), ['meter:a', 'unit:b', 'machine:c']);
  assert.equal(layer.idAt(1), 'unit:b');
  assert.equal(layer.indexOfId('machine:c'), 2);
  assert.equal(layer.indexOfId('meter:nope'), -1);
  // Instance colour of the first flame is the meter kind colour (compared through THREE.Color,
  // which applies the same sRGB conversion on both sides - the units test's assertColorAt rule).
  const want = new THREE.Color(KIND_COLORS.meter);
  const got = new THREE.Color();
  layer.mesh.getColorAt(0, got);
  assert.ok(Math.abs(got.r - want.r) < 1e-6 && Math.abs(got.g - want.g) < 1e-6 && Math.abs(got.b - want.b) < 1e-6);
  assert.equal(layer.instanceOf('unit:b').kind, 'unit');
  assert.equal(layer.instanceOf('meter:nope'), null);
  // Smoke instance colour is the meter smoke colour, read back through THREE.Color.
  const wantSmoke = new THREE.Color(SMOKE_COLORS.meter);
  const gotSmoke = new THREE.Color();
  layer.smokeMesh.getColorAt(0, gotSmoke);
  assert.ok(Math.abs(gotSmoke.r - wantSmoke.r) < 1e-6 && Math.abs(gotSmoke.g - wantSmoke.g) < 1e-6
    && Math.abs(gotSmoke.b - wantSmoke.b) < 1e-6);
});

test('layer step leaves settled fires untouched while another animates', () => {
  const layer = createFireFxLayer(THREE, [fire({ id: 'meter:a' })], { settleMs: 1000, nowMs: 0 });
  layer.sync([fire({ id: 'meter:a' }), fire({ id: 'meter:b' })], 5000);
  // a settled at t=1000; its flame matrix must be byte-identical while b animates and after.
  const aSettled = Float32Array.from(layer.mesh.instanceMatrix.array.slice(0, 16));
  assert.equal(layer.step(5500), true);
  assert.deepEqual(Float32Array.from(layer.mesh.instanceMatrix.array.slice(0, 16)), aSettled);
  assert.equal(layer.step(6000), false);
  assert.deepEqual(Float32Array.from(layer.mesh.instanceMatrix.array.slice(0, 16)), aSettled);
});

test('layer growth doubles capacity on the same meshes and keeps survivors', () => {
  const fires = [fire({ id: 'meter:a' }), fire({ id: 'unit:b' })];
  const layer = createFireFxLayer(THREE, fires, {
    settleMs: 1000,
    nowMs: 0,
    positions: new Map([['meter:a', [3, 0, 4]]]),
  });
  const meshBefore = layer.mesh;
  const smokeBefore = layer.smokeMesh;
  const capBefore = layer.capacity;
  const more = [...fires, fire({ id: 'machine:c' }), fire({ id: 'quest:d' }), fire({ id: 'meter:e' })];
  layer.sync(more, 100);
  assert.equal(layer.mesh, meshBefore);
  assert.equal(layer.smokeMesh, smokeBefore);
  assert.equal(layer.count, 5);
  assert.ok(layer.capacity >= 5 && layer.capacity > capBefore);
  const a = layer.mesh.instanceMatrix.array;
  assert.deepEqual([a[12], a[13], a[14]], [3, 0, 4]);
  assert.deepEqual(layer.ids(), ['meter:a', 'unit:b', 'machine:c', 'quest:d', 'meter:e']);
});

test('grid fallback slot is reused exactly after removal', () => {
  const layer = createFireFxLayer(THREE, [fire({ id: 'meter:x' }), fire({ id: 'meter:y' })], {
    settleMs: 1000,
    nowMs: 0,
  });
  const at = (i) => {
    const a = layer.mesh.instanceMatrix.array;
    return [a[12 + i * 16], a[13 + i * 16], a[14 + i * 16]];
  };
  assert.deepEqual(at(0), [0, 0, 0]);
  assert.deepEqual(at(1), [2, 0, 0]);
  layer.sync([fire({ id: 'meter:y' }), fire({ id: 'meter:z' })], 100);
  // y kept its slot (now index 0 at x=2); z reuses the slot x freed (x=0).
  assert.deepEqual(at(0), [2, 0, 0]);
  assert.deepEqual(at(1), [0, 0, 0]);
});

test('a throwing positions call leaves layer sync atomic (no shared fallback slot/spot after recovery)', () => {
  // A positions function the caller can make throw for one id, per sync.
  const throwing = new Set();
  const layer = createFireFxLayer(THREE, [], {
    settleMs: 100000,
    nowMs: 0,
    positions: (id) => { if (throwing.has(id)) throw new Error('boom'); return null; },
  });
  // Commit three fallback fires at grid slots 0, 1, 2.
  layer.sync([fire({ id: 'meter:a' }), fire({ id: 'meter:b' }), fire({ id: 'meter:c' })], 0);
  // A sync that removes 'a' (freeing slot 0) and then throws at a NEW fire's positions call
  // before slot 0 can be re-allocated: the free must NOT persist across the refusal.
  throwing.add('meter:boom');
  assert.throws(
    () => layer.sync([fire({ id: 'meter:b' }), fire({ id: 'meter:c' }), fire({ id: 'meter:boom' })], 1000),
    /boom/,
  );
  // A later successful sync: 'a' returns (a birth to the state) and a brand-new fallback fire 'e' appears.
  throwing.clear();
  layer.sync([fire({ id: 'meter:a' }), fire({ id: 'meter:b' }), fire({ id: 'meter:c' }), fire({ id: 'meter:e' })], 2000);
  // The bug: usedGridSlots lost slot 0 to the throw while records still showed (a -> slot 0), so the
  // recovered 'a' kept the stale slot and the new 'e' was handed the same freed slot - two live fires
  // at one fallback spot. The fix must keep the bookkeeping atomic through the refusal.
  assert.equal(layer.count, 4);
  assert.ok(layer.indexOfId('meter:a') >= 0 && layer.indexOfId('meter:e') >= 0);
  const m = layer.mesh.instanceMatrix.array;
  const spots = layer.ids().map((_, i) => [m[12 + i * 16], m[13 + i * 16], m[14 + i * 16]].join(','));
  assert.equal(new Set(spots).size, spots.length, `two live fires share a fallback spot: ${spots.join(' | ')}`);
});

test('layer handles zero fires then a birth', () => {
  const layer = createFireFxLayer(THREE, [], { settleMs: 1000, nowMs: 0 });
  assert.equal(layer.count, 0);
  assert.equal(layer.step(0), false);
  layer.sync([fire({ id: 'meter:a' })], 0);
  assert.equal(layer.count, 1);
  assert.equal(layer.step(0), true);
  assert.equal(layer.step(1000), false);
});

test('layer step animates during settle then writes nothing after', () => {
  const layer = createFireFxLayer(THREE, [fire({ size: 2 })], { settleMs: 1000, nowMs: 0 });
  const flame0 = Float32Array.from(layer.mesh.instanceMatrix.array);
  const smoke0 = Float32Array.from(layer.smokeMesh.instanceMatrix.array);
  assert.equal(layer.step(400), true);
  assert.notDeepEqual(Float32Array.from(layer.smokeMesh.instanceMatrix.array), smoke0);
  assert.notDeepEqual(Float32Array.from(layer.mesh.instanceMatrix.array), flame0);
  assert.equal(layer.step(999), true);
  const flame1 = Float32Array.from(layer.mesh.instanceMatrix.array);
  const smoke1 = Float32Array.from(layer.smokeMesh.instanceMatrix.array);
  assert.equal(layer.step(1000), false);
  assert.equal(layer.step(60000), false);
  assert.deepEqual(Float32Array.from(layer.mesh.instanceMatrix.array), flame1);
  assert.deepEqual(Float32Array.from(layer.smokeMesh.instanceMatrix.array), smoke1);
});

test('layer removal frees instances and keeps order', () => {
  const fires = [fire({ id: 'meter:a' }), fire({ id: 'unit:b' }), fire({ id: 'machine:c' })];
  const layer = createFireFxLayer(THREE, fires, { settleMs: 1000, nowMs: 0 });
  const cap = layer.capacity;
  layer.sync([fires[0], fires[2]], 2000);
  assert.equal(layer.count, 2);
  assert.equal(layer.mesh.count, 2);
  assert.deepEqual(layer.ids(), ['meter:a', 'machine:c']);
  assert.equal(layer.indexOfId('unit:b'), -1);
  layer.sync(fires, 3000);
  assert.equal(layer.count, 3);
  assert.equal(layer.capacity, cap);
});

test('layer growth sync re-arms animation', () => {
  const layer = createFireFxLayer(THREE, [fire({ size: 1 })], { settleMs: 1000, nowMs: 0 });
  assert.equal(layer.step(5000), false);
  layer.sync([fire({ size: 3 })], 5000);
  assert.equal(layer.step(5000), true);
  assert.equal(layer.step(5999), true);
  assert.equal(layer.step(6000), false);
});

test('layer honours caller positions and falls back to a grid', () => {
  const fires = [fire({ id: 'meter:a' }), fire({ id: 'unit:b' })];
  const layer = createFireFxLayer(THREE, fires, {
    settleMs: 1000,
    nowMs: 0,
    positions: new Map([['meter:a', [10, 0, 20]]]),
  });
  const a = layer.mesh.instanceMatrix.array;
  assert.deepEqual([a[12], a[13], a[14]], [10, 0, 20]);
  // The unit fire has no caller spot: a distinct grid slot on the ground plane.
  const b = layer.mesh.instanceMatrix.array;
  assert.notDeepEqual([b[12 + 16], b[13 + 16], b[14 + 16]], [10, 0, 20]);
  assert.equal(b[13 + 16], 0);
  const fnLayer = createFireFxLayer(THREE, fires, {
    positions: (id) => (id === 'unit:b' ? { x: -4, y: 0, z: 7 } : null),
  });
  const fb = fnLayer.mesh.instanceMatrix.array;
  assert.deepEqual([fb[12 + 16], fb[13 + 16], fb[14 + 16]], [-4, 0, 7]);
});

test('layer rejects a THREE missing a required constructor', () => {
  assert.throws(() => createFireFxLayer(null, []), TypeError);
  assert.throws(() => createFireFxLayer({ InstancedMesh: THREE.InstancedMesh }, []), /ConeGeometry/);
});

test('bench source drives a simulated clock with no frame loop', () => {
  const src = readFileSync(new URL('../pieces/firefx/bench.mjs', import.meta.url), 'utf8');
  assert.match(src, /simulated/);
  assert.doesNotMatch(src, /requestAnimationFrame/);
  assert.doesNotMatch(src, /setInterval/);
  assert.doesNotMatch(src, /setTimeout/);
  assert.doesNotMatch(src, /child_process/);
});
