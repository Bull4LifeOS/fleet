import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import { ALIVE_COLORS, UNKNOWN_ALIVE_COLOR, createUnitLayer, sizeForUnit } from '../pieces/units/units.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// The authored hex per alive state, pinned here so a silent recolor fails a test.
const EXPECTED_HEX = { working: 0x35d46a, waiting: 0xf5b942, stopped: 0xe5484d };

function unit(id, over = {}) {
  return {
    id, region: 'R1', kind: 'free_seat', harness: 'h', machine: 'm', model: 'model-x',
    rating: 5, alive: 'working', full_power: true, why: '', held: '', row_now: '',
    score: 5, fail_rate: null, done_7d: null, subagents: null, stealth: false, free: true,
    ...over,
  };
}

// Matrix/colour reads straight from the instanced buffers (no renderer involved).
function matrixAt(mesh, i) {
  const m = new THREE.Matrix4();
  mesh.getMatrixAt(i, m);
  return m.elements;
}
function scaleAt(mesh, i) {
  const e = matrixAt(mesh, i);
  return [e[0], e[5], e[10]];
}
function translationAt(mesh, i) {
  const e = matrixAt(mesh, i);
  return [e[12], e[13], e[14]];
}
function colorAt(mesh, i) {
  const c = new THREE.Color();
  mesh.getColorAt(i, c);
  return [c.r, c.g, c.b];
}
// Buffer reads come back through Float32Array storage, so scales compare with tolerance.
function assertClose(got, want, msg) {
  assert.ok(Math.abs(got - want) < 1e-6, `${msg ?? 'value'}: got ${got}, want ${want}`);
}
function assertColorAt(mesh, i, hex, msg) {
  const want = new THREE.Color(hex);
  const got = colorAt(mesh, i);
  const exp = [want.r, want.g, want.b];
  for (let k = 0; k < 3; k++) {
    assert.ok(Math.abs(got[k] - exp[k]) < 1e-6, `${msg ?? 'color'}[${k}]: got ${got[k]}, want ${exp[k]} (hex ${hex.toString(16)})`);
  }
}
function clearRanges(layer) {
  layer.mesh.instanceMatrix.clearUpdateRanges();
  if (layer.mesh.instanceColor) layer.mesh.instanceColor.clearUpdateRanges();
  layer.ringMesh.instanceMatrix.clearUpdateRanges();
}
function assertNoRanges(layer, msg) {
  assert.deepEqual(layer.mesh.instanceMatrix.updateRanges, [], `${msg}: instanceMatrix ranges`);
  assert.deepEqual(layer.ringMesh.instanceMatrix.updateRanges, [], `${msg}: ring ranges`);
  if (layer.mesh.instanceColor) {
    assert.deepEqual(layer.mesh.instanceColor.updateRanges, [], `${msg}: instanceColor ranges`);
  }
}
// The fallback grid the piece documents: 16 columns, spacing 2, y = 0.
function gridPos(i) {
  return [(i % 16) * 2, 0, Math.floor(i / 16) * 2];
}

test('buffers hold one instance per unit with the right color per alive state', () => {
  assert.deepEqual({ ...ALIVE_COLORS }, EXPECTED_HEX, 'pinned alive hex values');
  assert.equal(UNKNOWN_ALIVE_COLOR, 0x8a8f98, 'pinned unknown-alive hex value');
  const units = [
    unit('w', { alive: 'working' }),
    unit('a', { alive: 'waiting' }),
    unit('s', { alive: 'stopped' }),
    unit('u', { alive: 'mystery' }),
  ];
  const layer = createUnitLayer(THREE, units, (id, u, i) => [i * 10, 1, -i]);
  assert.equal(layer.mesh.isInstancedMesh, true, 'unit mesh is an InstancedMesh');
  assert.equal(layer.count, 4);
  assert.equal(layer.mesh.count, 4, 'one instance per unit');
  assert.equal(layer.mesh.instanceMatrix.array.length, 16 * 4, 'matrix buffer is 16 floats per instance');
  assert.equal(layer.mesh.instanceColor.array.length, 3 * 4, 'colour buffer is 3 floats per instance');
  assert.equal(layer.mesh.instanceMatrix.itemSize, 16);
  assert.equal(layer.mesh.instanceColor.itemSize, 3);
  assertColorAt(layer.mesh, 0, EXPECTED_HEX.working, 'working');
  assertColorAt(layer.mesh, 1, EXPECTED_HEX.waiting, 'waiting');
  assertColorAt(layer.mesh, 2, EXPECTED_HEX.stopped, 'stopped');
  assertColorAt(layer.mesh, 3, UNKNOWN_ALIVE_COLOR, 'unknown alive falls back');
  // Three alive states never share a colour.
  const seen = new Set([0, 1, 2].map((i) => colorAt(layer.mesh, i).join(',')));
  assert.equal(seen.size, 3);
  // Construction itself registers no partial update.
  assertNoRanges(layer, 'after construction');
});

test('the real snapshot builds 77 instances coloured by each unit alive state', () => {
  const layer = createUnitLayer(THREE, snap.units, (id, u, i) => [i % 16, 0, Math.floor(i / 16)]);
  assert.equal(snap.units.length, 77, 'snapshot premise (cut 2026-12-15)');
  assert.equal(layer.count, 77);
  assert.equal(layer.mesh.count, 77);
  assert.equal(layer.ringMesh.count, 77);
  for (let i = 0; i < snap.units.length; i++) {
    const hex = EXPECTED_HEX[snap.units[i].alive] ?? UNKNOWN_ALIVE_COLOR;
    assertColorAt(layer.mesh, i, hex, `${snap.units[i].id} (${snap.units[i].alive})`);
    assert.equal(layer.idAt(i), snap.units[i].id);
  }
});

test('size grows with public rating and defaults when no rating is known', () => {
  assert.equal(sizeForUnit({ rating: 0, score: 9 }), 0.6);
  assert.equal(sizeForUnit({ rating: 5, score: null }), 1.0);
  assert.equal(sizeForUnit({ rating: 10, score: 0 }), 1.4);
  assert.equal(sizeForUnit({ rating: 99, score: null }), 1.4, 'clamped at the top of the 0-10 scale');
  assert.equal(sizeForUnit({ rating: -3, score: null }), 0.6, 'clamped at the bottom');
  assert.equal(sizeForUnit({ rating: null, score: 5 }), 1.0, 'score is the fallback when rating is null');
  assert.equal(sizeForUnit({ rating: null, score: null }), 1.0, 'default size when nothing is known');
  assert.equal(sizeForUnit({}), 1.0);
  assert.equal(sizeForUnit(null), 1.0, 'a null unit sizes at the default');
  assert.equal(sizeForUnit({ rating: NaN, score: 5 }), 1.0, 'NaN rating falls back to score');
  assert.equal(sizeForUnit({ rating: Infinity, score: null }), 1.0, 'non-finite rating is ignored');
  assert.equal(sizeForUnit({ rating: '9', score: 5 }), 1.0, 'a string rating is ignored');
  assert.ok(sizeForUnit({ rating: 8 }) > sizeForUnit({ rating: 4 }), 'monotonic in rating');

  const layer = createUnitLayer(THREE, [
    unit('small', { rating: 0, score: 0 }),
    unit('mid', { rating: 5, score: 5 }),
    unit('big', { rating: 10, score: 10 }),
    unit('unknown', { rating: null, score: null }),
  ]);
  const scales = [0, 1, 2, 3].map((i) => scaleAt(layer.mesh, i)[0]);
  [0.6, 1.0, 1.4, 1.0].forEach((want, i) => assertClose(scales[i], want, `scale of instance ${i}`));
  for (let i = 0; i < 4; i++) {
    const [sx, sy, sz] = scaleAt(layer.mesh, i);
    assertClose(sy, sx, 'uniform scale y');
    assertClose(sz, sx, 'uniform scale z');
  }
});

test('a ring instance is shown exactly when full_power is false', () => {
  const noPower = unit('nopower', { rating: 5 });
  delete noPower.full_power;
  const layer = createUnitLayer(THREE, [
    unit('notfull', { full_power: false, rating: 5 }),
    unit('full', { full_power: true, rating: 5 }),
    unit('nullpower', { full_power: null, rating: 5 }),
    noPower,
  ]);
  const ringScales = [0, 1, 2, 3].map((i) => scaleAt(layer.ringMesh, i)[0]);
  assertClose(ringScales[0], 1.5, 'ring at 1.5x the unit size');
  assert.equal(ringScales[1], 0, 'full power: no ring');
  assert.equal(ringScales[2], 0, 'null power (the snapshot runner tail): no ring, null is not false');
  assert.equal(ringScales[3], 0, 'absent power is not false either: no ring');
  assert.deepEqual(translationAt(layer.ringMesh, 0), translationAt(layer.mesh, 0), 'ring sits on its unit');

  // A delta back to full power takes the ring off again.
  layer.apply({ id: 'notfull', full_power: true });
  assert.equal(scaleAt(layer.ringMesh, 0)[0], 0, 'ring removed by delta');
  assertClose(scaleAt(layer.mesh, 0)[0], 1.0, 'unit size itself unchanged by the ring delta');
});

test('apply() of a 1-unit delta touches only that instance', () => {
  const layer = createUnitLayer(THREE, [
    unit('a', { alive: 'working', rating: 2 }),
    unit('b', { alive: 'waiting', rating: 5 }),
    unit('c', { alive: 'stopped', rating: 8 }),
  ], (id, u, i) => [i * 3, 0, 0]);
  const beforeColors = [0, 1, 2].map((i) => [...layer.mesh.instanceColor.array.slice(i * 3, i * 3 + 3)]);
  const beforeMatrices = [0, 1, 2].map((i) => [...layer.mesh.instanceMatrix.array.slice(i * 16, i * 16 + 16)]);

  const changed = layer.apply({
    schema: 'b4l-world/1', seq: 1, at: '2026-12-16T00:00:00Z',
    ops: [{ op: 'upsert', coll: 'units', id: 'b', value: { alive: 'stopped', rating: 10, full_power: false } }],
  });
  assert.deepEqual(changed, ['b']);
  // Exactly one ranged upload per buffer, naming only instance 1 (16 floats / 3 floats).
  assert.deepEqual(layer.mesh.instanceMatrix.updateRanges, [{ start: 16, count: 16 }]);
  assert.deepEqual(layer.mesh.instanceColor.updateRanges, [{ start: 3, count: 3 }]);
  assert.deepEqual(layer.ringMesh.instanceMatrix.updateRanges, [{ start: 16, count: 16 }]);
  // Instance 1 took the new state; instances 0 and 2 are byte-identical.
  assertColorAt(layer.mesh, 1, EXPECTED_HEX.stopped, 'b after delta');
  assertClose(scaleAt(layer.mesh, 1)[0], 1.4, 'b resized by the delta rating');
  assertClose(scaleAt(layer.ringMesh, 1)[0], 1.4 * 1.5, 'b gained a ring in the delta');
  for (let i = 0; i < 3; i++) {
    if (i === 1) continue;
    assert.deepEqual([...layer.mesh.instanceColor.array.slice(i * 3, i * 3 + 3)], beforeColors[i], `instance ${i} colour untouched`);
    assert.deepEqual([...layer.mesh.instanceMatrix.array.slice(i * 16, i * 16 + 16)], beforeMatrices[i], `instance ${i} matrix untouched`);
  }
  assertNoRangesAfterClearCheck(layer);
});

function assertNoRangesAfterClearCheck(layer) {
  // The renderer clears ranges after upload; clearing must leave an empty list, not a stale one.
  clearRanges(layer);
  assertNoRanges(layer, 'after a renderer-style clear');
}

test('idAt() maps every instance back to its unit id', () => {
  const units = [unit('altair'), unit('bot'), unit('git1'), unit('omega')];
  const layer = createUnitLayer(THREE, units);
  for (let i = 0; i < units.length; i++) assert.equal(layer.idAt(i), units[i].id, `instance ${i}`);
  assert.deepEqual(layer.ids(), ['altair', 'bot', 'git1', 'omega']);
  assert.equal(layer.indexOfId('git1'), 2);
  assert.equal(layer.indexOfId('nobody'), -1);
  for (const bad of [-1, 4, 100, 1.5, NaN, '1', null, undefined]) {
    assert.equal(layer.idAt(bad), null, `idAt(${String(bad)}) is null`);
  }
});

test('apply accepts a contract delta, a single op, an array, and a bare partial unit', () => {
  const layer = createUnitLayer(THREE, [unit('a', { alive: 'waiting' }), unit('b', { alive: 'waiting' })]);
  // Single op, no envelope.
  assert.deepEqual(
    layer.apply({ op: 'upsert', coll: 'units', id: 'a', value: { alive: 'working' } }),
    ['a'],
  );
  assertColorAt(layer.mesh, 0, EXPECTED_HEX.working, 'a after single-op apply');
  // Bare partial unit.
  clearRanges(layer);
  assert.deepEqual(layer.apply({ id: 'b', alive: 'stopped', rating: 0 }), ['b']);
  assertColorAt(layer.mesh, 1, EXPECTED_HEX.stopped, 'b after bare-unit apply');
  assertClose(scaleAt(layer.mesh, 1)[0], 0.6, 'b scale from delta rating 0');
  // Array of mixed forms.
  clearRanges(layer);
  assert.deepEqual(
    layer.apply([
      { op: 'upsert', coll: 'units', id: 'a', value: { alive: 'waiting' } },
      { id: 'b', alive: 'working' },
    ]),
    ['a', 'b'],
  );
  assert.deepEqual(layer.mesh.instanceColor.updateRanges, [{ start: 0, count: 3 }, { start: 3, count: 3 }]);
  // Empty forms change nothing.
  clearRanges(layer);
  assert.deepEqual(layer.apply([]), []);
  assertNoRanges(layer, 'empty array apply');
});

test('apply ignores ops for other collections and merges partial upserts', () => {
  const layer = createUnitLayer(THREE, [unit('a', { alive: 'working', rating: 7, model: 'kept-model' })]);
  const changed = layer.apply({
    schema: 'b4l-world/1', seq: 1,
    ops: [
      { op: 'upsert', coll: 'jobs', id: 'a', value: { enabled: false } },
      { op: 'upsert', coll: 'meters', id: 'a', value: { level: 'RED' } },
      { op: 'upsert', coll: 'units', id: 'a', value: { alive: 'waiting' } },
    ],
  });
  assert.deepEqual(changed, ['a'], 'only the units op rewrites an instance');
  const stored = layer.unit('a');
  assert.equal(stored.alive, 'waiting', 'merged field');
  assert.equal(stored.rating, 7, 'unmentioned field survives the merge');
  assert.equal(stored.model, 'kept-model');
  assertClose(scaleAt(layer.mesh, 0)[0], sizeForUnit({ rating: 7 }), 'size follows the kept rating');
  assert.equal(layer.count, 1, 'foreign ops create no units');
});

test('apply appends a new unit and removes one, keeping instance order', () => {
  const layer = createUnitLayer(THREE, [unit('a'), unit('b'), unit('c')]);
  assert.deepEqual(layer.apply({ id: 'd', alive: 'stopped', rating: 10, full_power: false }), ['d']);
  assert.equal(layer.count, 4);
  assert.equal(layer.mesh.count, 4);
  assert.equal(layer.ringMesh.count, 4);
  assert.ok(layer.capacity >= 4);
  assert.equal(layer.idAt(3), 'd');
  assertColorAt(layer.mesh, 3, EXPECTED_HEX.stopped, 'appended d');
  assert.ok(scaleAt(layer.ringMesh, 3)[0] > 0, 'appended d carries its ring');
  assert.deepEqual(translationAt(layer.mesh, 3), gridPos(3), 'appended unit lands on the fallback grid');

  clearRanges(layer);
  assert.deepEqual(layer.apply({ op: 'remove', coll: 'units', id: 'b' }), ['b']);
  assert.equal(layer.count, 3);
  assert.deepEqual(layer.ids(), ['a', 'c', 'd'], 'order-preserving remove');
  assert.equal(layer.idAt(1), 'c');
  assert.equal(layer.idAt(2), 'd');
  assertColorAt(layer.mesh, 2, EXPECTED_HEX.stopped, 'd shifted into instance 2 with its colour');
  // The shifted tail (instances 1..2) is exactly what the ranges name.
  assert.deepEqual(layer.mesh.instanceColor.updateRanges, [{ start: 3, count: 3 }, { start: 6, count: 3 }]);
  assert.deepEqual(layer.mesh.instanceMatrix.updateRanges, [{ start: 16, count: 16 }, { start: 32, count: 16 }]);

  clearRanges(layer);
  assert.deepEqual(layer.apply({ op: 'remove', coll: 'units', id: 'nobody' }), [], 'removing an unknown id is a no-op');
  assertNoRanges(layer, 'unknown remove');
  assert.equal(layer.count, 3);
});

test('a bad schema or a seq gap is refused atomically, with no instance written', () => {
  const layer = createUnitLayer(THREE, [unit('a', { alive: 'working' })]);
  assert.throws(
    () => layer.apply({ schema: 'other/9', seq: 1, ops: [{ op: 'upsert', coll: 'units', id: 'a', value: { alive: 'stopped' } }] }),
    /schema/,
  );
  assert.equal(layer.unit('a').alive, 'working', 'schema refusal mutated nothing');
  assertNoRanges(layer, 'after schema refusal');

  layer.apply({ schema: 'b4l-world/1', seq: 5, ops: [{ op: 'upsert', coll: 'units', id: 'a', value: { alive: 'waiting' } }] });
  clearRanges(layer);
  assert.throws(
    () => layer.apply({
      schema: 'b4l-world/1', seq: 7,
      ops: [
        { op: 'upsert', coll: 'units', id: 'a', value: { alive: 'stopped' } },
        { op: 'upsert', coll: 'units', id: 'new', value: { alive: 'working' } },
      ],
    }),
    /seq/,
  );
  assert.equal(layer.unit('a').alive, 'waiting', 'seq-gap refusal mutated nothing');
  assert.equal(layer.count, 1, 'the refused append never landed');
  assertNoRanges(layer, 'after seq-gap refusal');
  // A seq-less delta still applies and does not consume the next seq.
  layer.apply({ id: 'a', alive: 'working' });
  clearRanges(layer);
  layer.apply({ schema: 'b4l-world/1', seq: 6, ops: [{ op: 'upsert', coll: 'units', id: 'a', value: { alive: 'stopped' } }] });
  assert.equal(layer.unit('a').alive, 'stopped');
  // Replaying the same seq is stale and refused.
  assert.throws(() => layer.apply({ schema: 'b4l-world/1', seq: 6, ops: [] }), /seq/);
});

test('positions accept a Map, an object, a function, or an aligned array; missing entries use the grid', () => {
  const units = [unit('a'), unit('b'), unit('c')];
  const byMap = createUnitLayer(THREE, units, new Map([['a', [1, 2, 3]], ['b', { x: 4, y: 5, z: 6 }]]));
  assert.deepEqual(translationAt(byMap.mesh, 0), [1, 2, 3]);
  assert.deepEqual(translationAt(byMap.mesh, 1), [4, 5, 6]);
  assert.deepEqual(translationAt(byMap.mesh, 2), gridPos(0), 'unlisted id takes the smallest free grid slot');

  const byObject = createUnitLayer(THREE, units, { a: { x: -1, y: 0, z: 9 } });
  assert.deepEqual(translationAt(byObject.mesh, 0), [-1, 0, 9]);
  assert.deepEqual(translationAt(byObject.mesh, 1), gridPos(0));

  const byFunction = createUnitLayer(THREE, units, (id) => (id === 'b' ? [7, 8, 9] : undefined));
  assert.deepEqual(translationAt(byFunction.mesh, 1), [7, 8, 9]);
  assert.deepEqual(translationAt(byFunction.mesh, 0), gridPos(0));

  const byArray = createUnitLayer(THREE, units, [[10, 0, 0], null, { x: 0, y: 3, z: 0 }]);
  assert.deepEqual(translationAt(byArray.mesh, 0), [10, 0, 0]);
  assert.deepEqual(translationAt(byArray.mesh, 1), gridPos(0), 'null array slot falls back to the smallest free grid slot');
  assert.deepEqual(translationAt(byArray.mesh, 2), [0, 3, 0]);

  // A delta can move a unit.
  byMap.apply({ id: 'a', position: [42, 1, 42] });
  assert.deepEqual(translationAt(byMap.mesh, 0), [42, 1, 42], 'delta position moves the instance');
  assert.deepEqual(translationAt(byMap.ringMesh, 0), [42, 1, 42], 'and its ring with it');
  byMap.apply({ id: 'b', pos: [5, 5, 5] });
  assert.deepEqual(translationAt(byMap.mesh, 1), [5, 5, 5], 'delta pos moves the instance');
  byMap.apply({ id: 'b', x: 6, y: 7, z: 8 });
  assert.deepEqual(translationAt(byMap.mesh, 1), [6, 7, 8], 'delta bare x/y/z moves the instance');
});

test('constructor clones its input and rejects bad shapes', () => {
  const units = [unit('a', { alive: 'working' }), unit('b')];
  const frozen = JSON.parse(JSON.stringify(units));
  const layer = createUnitLayer(THREE, units, () => [0, 0, 0]);
  layer.apply({ id: 'a', alive: 'stopped' });
  layer.apply({ id: 'c', alive: 'working' });
  assert.deepEqual(units, frozen, 'caller units (array and records) are never mutated');
  assert.equal(units.length, 2, 'an appended unit does not grow the caller array');

  const copy = layer.unit('a');
  copy.alive = 'working';
  assert.equal(layer.unit('a').alive, 'stopped', 'unit(id) hands out a copy, not the stored record');
  assert.equal(layer.unit('nobody'), undefined);

  assert.throws(() => createUnitLayer(THREE, [unit('a'), unit('a')]), /duplicate/);
  assert.throws(() => createUnitLayer(THREE, 'nope'), TypeError);
  assert.throws(() => createUnitLayer(THREE, [{ alive: 'working' }]), /id/);
  assert.throws(() => createUnitLayer(THREE, [unit('')]), /id/);
  assert.throws(() => createUnitLayer(null, []), TypeError);
  assert.throws(() => createUnitLayer({}, []), TypeError);
});

test('an empty layer builds, maps nothing, and accepts its first unit by delta', () => {
  const layer = createUnitLayer(THREE, []);
  assert.equal(layer.count, 0);
  assert.equal(layer.mesh.count, 0);
  assert.equal(layer.ringMesh.count, 0);
  assert.equal(layer.idAt(0), null);
  assert.deepEqual(layer.apply({ id: 'first', alive: 'waiting', rating: 3 }), ['first']);
  assert.equal(layer.count, 1);
  assert.equal(layer.idAt(0), 'first');
  assertColorAt(layer.mesh, 0, EXPECTED_HEX.waiting, 'first appended unit');
  assert.deepEqual(translationAt(layer.mesh, 0), gridPos(0));
});

test('a multi-unit delta rewrites exactly the touched instances, in op order', () => {
  const units = Array.from({ length: 10 }, (_, i) => unit(`u${i}`, { alive: 'waiting' }));
  const layer = createUnitLayer(THREE, units);
  const changed = layer.apply({
    schema: 'b4l-world/1', seq: 1,
    ops: [2, 5, 9].map((i) => ({ op: 'upsert', coll: 'units', id: `u${i}`, value: { alive: 'working' } })),
  });
  assert.deepEqual(changed, ['u2', 'u5', 'u9']);
  assert.deepEqual(layer.mesh.instanceColor.updateRanges, [
    { start: 6, count: 3 }, { start: 15, count: 3 }, { start: 27, count: 3 },
  ]);
  assert.deepEqual(layer.mesh.instanceMatrix.updateRanges, [
    { start: 32, count: 16 }, { start: 80, count: 16 }, { start: 144, count: 16 },
  ]);
  for (let i = 0; i < 10; i++) {
    assertColorAt(layer.mesh, i, [2, 5, 9].includes(i) ? EXPECTED_HEX.working : EXPECTED_HEX.waiting, `u${i}`);
  }
});

test('prototype-key alive values fall back to the unknown colour, never to inherited members', () => {
  const layer = createUnitLayer(THREE, [
    unit('p', { alive: '__proto__' }),
    unit('t', { alive: 'toString' }),
    unit('c', { alive: 'constructor' }),
  ]);
  for (let i = 0; i < 3; i++) assertColorAt(layer.mesh, i, UNKNOWN_ALIVE_COLOR, `instance ${i}`);
});

test('growth keeps the same mesh objects and copies live instances faithfully', () => {
  const layer = createUnitLayer(THREE, [
    unit('a', { alive: 'stopped', rating: 10, full_power: false }),
    unit('b', { alive: 'waiting', rating: 0, full_power: true }),
  ], (id, u, i) => [i * 10, 0, 0]);
  const meshBefore = layer.mesh;
  const ringBefore = layer.ringMesh;
  // Three appends force two doublings (capacity 2 -> 4 -> 8).
  layer.apply({ id: 'c', alive: 'working', rating: 5 });
  layer.apply({ id: 'd', alive: 'working', rating: 5 });
  layer.apply({ id: 'e', alive: 'working', rating: 5 });
  assert.equal(layer.mesh, meshBefore, 'unit mesh identity survives growth (a scene keeps its mesh)');
  assert.equal(layer.ringMesh, ringBefore, 'ring mesh identity survives growth');
  assert.equal(layer.capacity, 8);
  assert.deepEqual(layer.ids(), ['a', 'b', 'c', 'd', 'e']);
  // The pre-growth instances came through both copies byte-faithful.
  assertColorAt(layer.mesh, 0, EXPECTED_HEX.stopped, 'a colour after growths');
  assertColorAt(layer.mesh, 1, EXPECTED_HEX.waiting, 'b colour after growths');
  assertClose(scaleAt(layer.mesh, 0)[0], 1.4, 'a scale after growths');
  assertClose(scaleAt(layer.mesh, 1)[0], 0.6, 'b scale after growths');
  assertClose(scaleAt(layer.ringMesh, 0)[0], 1.4 * 1.5, 'a ring after growths');
  assert.equal(scaleAt(layer.ringMesh, 1)[0], 0, 'b ring after growths');
  assert.deepEqual(translationAt(layer.mesh, 0), [0, 0, 0], 'a spot after growths');
  assert.deepEqual(translationAt(layer.mesh, 1), [10, 0, 0], 'b spot after growths');
});

test('a fallback grid slot freed by a remove is reused by an append without colliding', () => {
  const layer = createUnitLayer(THREE, [unit('a'), unit('b'), unit('c')]);
  assert.deepEqual(translationAt(layer.mesh, 0), gridPos(0));
  assert.deepEqual(translationAt(layer.mesh, 1), gridPos(1));
  assert.deepEqual(translationAt(layer.mesh, 2), gridPos(2));
  layer.apply({ op: 'remove', coll: 'units', id: 'a' });
  layer.apply({ id: 'd', alive: 'waiting' });
  assert.deepEqual(layer.ids(), ['b', 'c', 'd']);
  const spots = [0, 1, 2].map((i) => translationAt(layer.mesh, i).join(','));
  assert.equal(new Set(spots).size, 3, 'no two live fallback units share a spot');
  assert.deepEqual(translationAt(layer.mesh, 2), gridPos(0), 'd reuses the slot a freed');
  assert.deepEqual(translationAt(layer.mesh, 0), gridPos(1), 'b keeps its slot');
  assert.deepEqual(translationAt(layer.mesh, 1), gridPos(2), 'c keeps its slot');
});

test('malformed ops are refused atomically and consume no seq', () => {
  const layer = createUnitLayer(THREE, [unit('a', { alive: 'working' })]);
  const bad = [
    { schema: 'b4l-world/1', seq: 1, ops: [{ op: 'explode', coll: 'units', id: 'a', value: {} }] },
    { schema: 'b4l-world/1', seq: 1, ops: [{ op: 'upsert', coll: 'bogus', id: 'a', value: {} }] },
    { schema: 'b4l-world/1', seq: 1, ops: [{ op: 'upsert', coll: 'units', id: 'a', value: { id: 'other' } }] },
    { schema: 'b4l-world/1', seq: 1.5, ops: [] },
    { schema: 'b4l-world/1', seq: 'one', ops: [] },
    { schema: 'b4l-world/1', seq: 1, ops: [null] },
    { op: 'upsert', coll: 'units', id: 'a', value: { alive: 'stopped' }, schema: 'bogus/9' },
  ];
  for (const delta of bad) {
    assert.throws(() => layer.apply(delta), Error, JSON.stringify(delta));
    assert.equal(layer.unit('a').alive, 'working', 'a refusal mutated nothing');
    assert.equal(layer.count, 1);
    assertNoRanges(layer, 'after a malformed-delta refusal');
  }
  // None of the refusals consumed seq 1.
  layer.apply({ schema: 'b4l-world/1', seq: 1, ops: [{ op: 'upsert', coll: 'units', id: 'a', value: { alive: 'stopped' } }] });
  assert.equal(layer.unit('a').alive, 'stopped');
});

// ---------- phone-review fix (row t_261216082215c2d4d9): a sparse units array is refused, not skipped ----------
// The defect: the constructor built its id table with units.forEach, and forEach skips holes.
// units[1]={id:'later'} with a hole at 0 stored indexById 'later'->1 while records compacted to
// index 0, so indexOfId('later') read out of range and a later upsert to 'later' crashed in
// writeInstance on an undefined spot. A hole is an absent unit, so every slot must be read and
// the same per-unit validation must refuse it.
test('a sparse units array is refused by the per-unit validation, not skipped', () => {
  // The phone seat's exact case: a hole at 0, a unit at 1. The old line built the layer anyway,
  // with the id table holding index 1 while records held one record.
  assert.throws(() => createUnitLayer(THREE, [, unit('later')]), /units\[0\] needs a non-empty string id/);
  // A hole between two units.
  const middle = [unit('first')];
  middle[2] = unit('later');
  assert.throws(() => createUnitLayer(THREE, middle), /units\[1\] needs a non-empty string id/);
  // A hole at the end (a deleted slot).
  const tail = [unit('a'), unit('b')];
  delete tail[1];
  assert.throws(() => createUnitLayer(THREE, tail), /units\[1\] needs a non-empty string id/);
  // Well-formed arrays build exactly as before.
  assert.equal(createUnitLayer(THREE, [unit('a'), unit('b')]).count, 2);
});
