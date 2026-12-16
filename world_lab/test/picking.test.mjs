// Tests for piece picking: click picking of a unit on the instanced layer.
// Both pickers (three Raycaster over an InstancedMesh, and the fast grid picker) are exercised
// headless — no WebGL, no DOM — over the real snapshot layout and synthetic layouts.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import {
  pick,
  pickHit,
  makePicker,
  buildInstancedMesh,
  layoutForUnits,
  cameraFor,
  screenPointFor,
  ndcFromPixels,
} from '../pieces/picking/picking.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// Deterministic RNG so the random clicks are the same clicks on every run.
function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// The real snapshot layout: 77 units on the piece's sorted ground grid, one instanced mesh, one fast picker.
function realWorld() {
  const positions = layoutForUnits(snap.units);
  const camera = cameraFor(positions);
  const mesh = buildInstancedMesh(positions);
  const scene = new THREE.Scene();
  scene.add(mesh);
  return { positions, camera, mesh, scene, picker: makePicker(positions) };
}

test('exports pick and makePicker (and its helpers)', () => {
  for (const fn of [pick, pickHit, makePicker, buildInstancedMesh, layoutForUnits, cameraFor, screenPointFor, ndcFromPixels]) {
    assert.equal(typeof fn, 'function');
  }
});

test('both pickers return the same id on 200 random clicks over the real snapshot layout', () => {
  const { positions, camera, scene, picker } = realWorld();
  assert.equal(positions.length, 77);
  const rng = mulberry32(20261216);
  for (let i = 0; i < 200; i += 1) {
    if (i % 2 === 0) {
      // A click aimed at a random unit's centre must return that unit from both pickers.
      const target = positions[Math.floor(rng() * positions.length)];
      const { x, y } = screenPointFor(camera, target);
      assert.equal(pick(scene, camera, x, y), target.id, `raycast click ${i}`);
      assert.equal(picker.pick(camera, x, y), target.id, `fast click ${i}`);
    } else {
      // A random screen point: whatever it hits (or misses), both pickers must agree.
      const x = rng() * 2 - 1;
      const y = rng() * 2 - 1;
      assert.equal(picker.pick(camera, x, y), pick(scene, camera, x, y), `agreement click ${i} at ${x},${y}`);
    }
  }
});

test('both pickers agree on random clicks over a synthetic 1000-unit layout', () => {
  const units = Array.from({ length: 1000 }, (_, i) => ({ id: `bench_${i}` }));
  const positions = layoutForUnits(units);
  const camera = cameraFor(positions);
  const scene = new THREE.Scene();
  scene.add(buildInstancedMesh(positions));
  const picker = makePicker(positions);
  const rng = mulberry32(1000);
  for (let i = 0; i < 60; i += 1) {
    const target = positions[Math.floor(rng() * positions.length)];
    const { x, y } = screenPointFor(camera, target);
    assert.equal(pick(scene, camera, x, y), target.id, `raycast click ${i}`);
    assert.equal(picker.pick(camera, x, y), target.id, `fast click ${i}`);
  }
});

test('a click on empty ground returns null from both pickers', () => {
  const { positions, camera, scene, picker } = realWorld();
  // The midpoint between two neighbouring unit centres: ground no box covers.
  const a = positions[0];
  const b = positions[1];
  const mid = { x: (a.x + b.x) / 2, y: 0, z: (a.z + b.z) / 2 };
  const { x, y } = screenPointFor(camera, mid);
  assert.equal(pick(scene, camera, x, y), null);
  assert.equal(picker.pick(camera, x, y), null);
  // A vertical ray straight down between units misses too.
  assert.equal(picker.pickRay({ x: mid.x, y: 10, z: mid.z }, { x: 0, y: -1, z: 0 }), null);
});

test('the nearest unit along a ray wins in both pickers', () => {
  const positions = [
    { id: 'front', x: 0, y: 0, z: 0 },
    { id: 'back', x: 0, y: 0, z: -4 },
  ];
  const camera = new THREE.PerspectiveCamera(60, 1, 0.1, 100);
  camera.position.set(0, 0, 6);
  camera.lookAt(0, 0, 0);
  const scene = new THREE.Scene();
  scene.add(buildInstancedMesh(positions));
  assert.equal(pick(scene, camera, 0, 0), 'front');
  assert.equal(makePicker(positions).pick(camera, 0, 0), 'front');
});

test('pixel clicks match NDC clicks in both pickers', () => {
  const { positions, camera, scene, picker } = realWorld();
  const target = positions[20];
  const ndc = screenPointFor(camera, target);
  const width = 800;
  const height = 600;
  const px = ((ndc.x + 1) / 2) * width;
  const py = ((1 - ndc.y) / 2) * height;
  assert.deepEqual(ndcFromPixels(px, py, width, height), { x: ndc.x, y: ndc.y });
  assert.equal(pick(scene, camera, px, py, { width, height }), target.id);
  assert.equal(picker.pick(camera, px, py, { width, height }), target.id);
  assert.equal(pick(scene, camera, ndc.x, ndc.y), target.id);
});

test('pickHit reports the id, instanceId, distance and hit point', () => {
  const { positions, camera, scene } = realWorld();
  const target = positions[5];
  const { x, y } = screenPointFor(camera, target);
  const hit = pickHit(scene, camera, x, y);
  assert.equal(hit.id, target.id);
  assert.equal(hit.instanceId, 5);
  assert.ok(hit.distance > 0);
  assert.ok(Math.abs(hit.point.x - target.x) <= 0.5);
  assert.ok(Math.abs(hit.point.z - target.z) <= 0.5);
  assert.equal(pickHit(scene, camera, 2, 2), null);
});

test('a unit under a moved ancestor group is picked at its moved world position', () => {
  const positions = [
    { id: 'gate', x: 0, y: 0, z: 0 },
    { id: 'yard', x: 5, y: 0, z: 0 },
  ];
  const mesh = buildInstancedMesh(positions);
  // A group the units hang on, moved after the mesh was built. Headless there is no render loop,
  // so nothing has refreshed the group's world matrix since: picking must refresh the whole
  // ancestor chain of the mesh it picks against, not the found mesh node alone.
  const group = new THREE.Group();
  group.position.set(-5, 0, 0);
  group.add(mesh);
  const scene = new THREE.Scene();
  scene.add(group);
  const moved = positions.map((p) => ({ x: p.x - 5, y: p.y, z: p.z }));
  const camera = cameraFor(moved);

  // A click aimed at the moved world position of 'gate': the group's new spot for that unit.
  const gate = screenPointFor(camera, { x: -5, y: 0, z: 0 });
  assert.equal(pick(scene, camera, gate.x, gate.y), 'gate');
  const hit = pickHit(scene, camera, gate.x, gate.y);
  assert.equal(hit.id, 'gate');
  assert.ok(Math.abs(hit.point.x + 5) <= 0.5, 'hit point is where the group put the unit');

  // A click aimed at the moved world position of 'yard' — the exact spot 'gate' still occupies
  // locally, so a stale matrixWorld answers the wrong unit rather than missing.
  const yard = screenPointFor(camera, { x: 0, y: 0, z: 0 });
  assert.equal(pick(scene, camera, yard.x, yard.y), 'yard');
  assert.equal(pickHit(scene, camera, yard.x, yard.y).instanceId, 1);
});

test('a unit under a nested moved ancestor is picked through the whole chain', () => {
  const positions = [{ id: 'solo', x: 1, y: 0, z: 2 }];
  const mesh = buildInstancedMesh(positions);
  const inner = new THREE.Group();
  inner.position.set(4, 0, 0);
  inner.add(mesh);
  const outer = new THREE.Group();
  outer.position.set(0, 0, 8);
  outer.add(inner);
  const scene = new THREE.Scene();
  scene.add(outer);
  const world = { x: 5, y: 0, z: 10 };
  const camera = cameraFor([world]);
  const sp = screenPointFor(camera, world);
  assert.equal(pick(scene, camera, sp.x, sp.y), 'solo');
  assert.equal(pickHit(scene, camera, sp.x, sp.y).id, 'solo');
});

test('pick returns the numeric instanceId for a mesh that carries no ids', () => {
  const mesh = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial(), 2);
  const m = new THREE.Matrix4();
  mesh.setMatrixAt(0, m.makeTranslation(-3, 0, 0));
  mesh.setMatrixAt(1, m.makeTranslation(0, 0, 0));
  mesh.instanceMatrix.needsUpdate = true;
  mesh.computeBoundingSphere();
  const camera = new THREE.PerspectiveCamera(60, 1, 0.1, 100);
  camera.position.set(0, 0, 5);
  camera.lookAt(0, 0, 0);
  const scene = new THREE.Scene();
  scene.add(mesh);
  assert.equal(pick(scene, camera, 0, 0), 1);
  // The mesh itself (not a scene) is accepted too.
  assert.equal(pick(mesh, camera, 0, 0), 1);
});

test('buildInstancedMesh preserves position order, carries ids and sets matrices', () => {
  const positions = [
    { id: 'zeta', x: 4, y: 0, z: 0 },
    { id: 'alpha', x: -2, y: 1, z: 3 },
  ];
  const mesh = buildInstancedMesh(positions);
  assert.equal(mesh.count, 2);
  assert.deepEqual(mesh.userData.ids, ['zeta', 'alpha']);
  const m = new THREE.Matrix4();
  mesh.getMatrixAt(1, m);
  assert.deepEqual([m.elements[12], m.elements[13], m.elements[14]], [-2, 1, 3]);
  assert.ok(mesh.boundingSphere.radius > 0);
});

test('the fast picker agrees with raycast when grid cells are smaller than a box', () => {
  const { positions, camera, scene } = realWorld();
  const picker = makePicker(positions, { cellSize: 0.4 });
  assert.equal(picker.cellSize, 0.4);
  const rng = mulberry32(7);
  for (let i = 0; i < 40; i += 1) {
    const target = positions[Math.floor(rng() * positions.length)];
    const { x, y } = screenPointFor(camera, target);
    assert.equal(picker.pick(camera, x, y), target.id, `click ${i}`);
    assert.equal(pick(scene, camera, x, y), target.id, `raycast click ${i}`);
  }
});

test('near and far clipping hide units that are out of range', () => {
  const { positions, camera, scene, picker } = realWorld();
  const { x, y } = screenPointFor(camera, positions[0]);
  assert.equal(pick(scene, camera, x, y, { far: 0.01 }), null);
  assert.equal(picker.pick(camera, x, y, { far: 0.01 }), null);
  assert.equal(pick(scene, camera, x, y, { near: 1e9 }), null);
  assert.equal(picker.pick(camera, x, y, { near: 1e9 }), null);
  assert.throws(() => pick(scene, camera, x, y, { near: 5, far: 1 }), RangeError);
  assert.throws(() => picker.pick(camera, x, y, { near: 5, far: 1 }), RangeError);
});

test('layoutForUnits lays units out sorted by id on a centred spaced grid without mutating its input', () => {
  const input = [{ id: 'b' }, { id: 'a' }, { id: 'c' }];
  const laid = layoutForUnits(input);
  assert.deepEqual(input.map((u) => u.id), ['b', 'a', 'c'], 'input order untouched');
  assert.deepEqual(laid.map((p) => p.id), ['a', 'b', 'c']);
  assert.equal(laid.length, 3);
  // The grid's bounding box is centred on the origin (a partial last row shifts the mean, not the box).
  const boxCentre = (k) => (Math.min(...laid.map((p) => p[k])) + Math.max(...laid.map((p) => p[k]))) / 2;
  assert.ok(Math.abs(boxCentre('x')) < 1e-9 && Math.abs(boxCentre('z')) < 1e-9, 'centred on the origin');
  assert.ok(laid.every((p) => p.y === 0));
  const cells = new Set(laid.map((p) => `${p.x},${p.z}`));
  assert.equal(cells.size, 3, 'no two units share a cell');
  // The real snapshot: every unit placed once, no overlaps.
  const real = layoutForUnits(snap.units);
  assert.equal(real.length, snap.units.length);
  assert.equal(new Set(real.map((p) => `${p.x},${p.z}`)).size, real.length);
  assert.deepEqual(layoutForUnits([]), []);
});

test('cameraFor frames every real snapshot unit inside the view', () => {
  const positions = layoutForUnits(snap.units);
  const camera = cameraFor(positions);
  for (const p of positions) {
    const { x, y } = screenPointFor(camera, p);
    assert.ok(Math.abs(x) <= 1 && Math.abs(y) <= 1, `${p.id} at ${x},${y}`);
  }
  assert.ok(cameraFor([]) instanceof THREE.PerspectiveCamera);
});

test('pickRay handles vertical rays, misses and a zero direction', () => {
  const picker = makePicker([{ id: 'only', x: 1, y: 0, z: 2 }]);
  const hit = picker.pickRay({ x: 1, y: 10, z: 2 }, { x: 0, y: -2, z: 0 });
  assert.equal(hit.id, 'only');
  assert.ok(Math.abs(hit.distance - 9.5) < 1e-9, 'distance along the normalised ray to the box top');
  assert.equal(picker.pickRay({ x: 5, y: 10, z: 2 }, { x: 0, y: -1, z: 0 }), null);
  assert.equal(picker.pickRay({ x: 1, y: 10, z: 2 }, { x: 0, y: 0, z: 0 }), null);
});

test('both pickers agree under orbited cameras over units at varied heights', () => {
  const rng = mulberry32(4242);
  const positions = Array.from({ length: 30 }, (_, i) => ({
    id: `u${i}`,
    x: rng() * 16 - 8,
    y: rng() * 2,
    z: rng() * 16 - 8,
  }));
  const scene = new THREE.Scene();
  scene.add(buildInstancedMesh(positions));
  const picker = makePicker(positions, { cellSize: 1.3 });
  for (let c = 0; c < 8; c += 1) {
    const azimuth = rng() * Math.PI * 2;
    const elevation = 0.35 + rng() * 0.9;
    const dist = 20;
    const camera = new THREE.PerspectiveCamera(55, 1.4, 0.1, 200);
    camera.position.set(
      Math.cos(azimuth) * Math.cos(elevation) * dist,
      Math.sin(elevation) * dist,
      Math.sin(azimuth) * Math.cos(elevation) * dist,
    );
    camera.lookAt(0, 1, 0);
    for (let i = 0; i < 25; i += 1) {
      const target = positions[Math.floor(rng() * positions.length)];
      const { x, y } = screenPointFor(camera, target);
      assert.equal(picker.pick(camera, x, y), pick(scene, camera, x, y), `camera ${c} click ${i}`);
    }
  }
});

test('both pickers agree for larger boxes and an orthographic camera', () => {
  const positions = layoutForUnits(snap.units, { spacing: 3 });
  const scene = new THREE.Scene();
  scene.add(buildInstancedMesh(positions, { size: 2 }));
  const picker = makePicker(positions, { size: 2 });
  const persp = cameraFor(positions);
  const rng = mulberry32(99);
  for (let i = 0; i < 30; i += 1) {
    const target = positions[Math.floor(rng() * positions.length)];
    const { x, y } = screenPointFor(persp, target);
    assert.equal(picker.pick(persp, x, y), pick(scene, persp, x, y), `persp click ${i}`);
  }
  const ortho = new THREE.OrthographicCamera(-14, 14, 12, -12, 0.1, 200);
  ortho.position.set(0, 26, 8);
  ortho.lookAt(0, 0, 0);
  for (let i = 0; i < 30; i += 1) {
    const target = positions[Math.floor(rng() * positions.length)];
    const { x, y } = screenPointFor(ortho, target);
    assert.equal(picker.pick(ortho, x, y), pick(scene, ortho, x, y), `ortho click ${i}`);
  }
});

test('layoutForUnits and cameraFor reject bad options', () => {
  assert.throws(() => layoutForUnits([{ id: 'a' }, { id: 'a' }]), RangeError);
  assert.throws(() => layoutForUnits([{ id: 'a' }], { spacing: 0 }), RangeError);
  assert.throws(() => layoutForUnits([{ id: 'a' }], { cols: 0 }), RangeError);
  assert.throws(() => cameraFor([{ x: 0 }], { fov: 190 }), RangeError);
  assert.throws(() => cameraFor([{ x: 0 }], { aspect: 0 }), RangeError);
});

test('makePicker rejects bad positions and duplicate ids', () => {
  assert.throws(() => makePicker('nope'), TypeError);
  assert.throws(() => makePicker([{ x: 0, y: 0, z: 0 }]), TypeError);
  assert.throws(() => makePicker([{ id: 'a', x: Number.NaN }]), TypeError);
  assert.throws(() => makePicker([{ id: 'a', x: 0 }, { id: 'a', x: 2 }]), RangeError);
  assert.throws(() => buildInstancedMesh([{ id: '', x: 0 }]), TypeError);
});

test('pick rejects a missing scene or camera', () => {
  const { camera, scene } = realWorld();
  assert.throws(() => pick(null, camera, 0, 0), TypeError);
  assert.throws(() => pick(scene, null, 0, 0), TypeError);
  assert.throws(() => pick(new THREE.Scene(), camera, 0, 0), TypeError);
});

test('an empty picker and mesh pick nothing', () => {
  const picker = makePicker([]);
  assert.equal(picker.size, 0);
  const { camera, positions } = realWorld();
  assert.equal(picker.pick(camera, 0, 0), null);
  assert.equal(picker.pick(camera, screenPointFor(camera, positions[0]).x, screenPointFor(camera, positions[0]).y), null);
  const mesh = buildInstancedMesh([]);
  assert.equal(mesh.count, 0);
  const scene = new THREE.Scene();
  scene.add(mesh);
  assert.equal(pick(scene, camera, 0, 0), null);
});

test('a picker keeps its own copy of the positions it was given', () => {
  const positions = [{ id: 'one', x: 0, y: 0, z: 0 }];
  const picker = makePicker(positions);
  positions[0].x = 100;
  positions.push({ id: 'two', x: 0, y: 0, z: 0 });
  assert.equal(picker.size, 1);
  assert.deepEqual(picker.ids, ['one']);
  assert.equal(picker.pickRay({ x: 0, y: 5, z: 0 }, { x: 0, y: -1, z: 0 }).id, 'one');
});

test('ndcFromPixels maps corners and centre, and rejects a bad canvas', () => {
  assert.deepEqual(ndcFromPixels(0, 0, 100, 50), { x: -1, y: 1 });
  assert.deepEqual(ndcFromPixels(100, 50, 100, 50), { x: 1, y: -1 });
  assert.deepEqual(ndcFromPixels(50, 25, 100, 50), { x: 0, y: 0 });
  assert.throws(() => ndcFromPixels(0, 0, 0, 50), RangeError);
});
