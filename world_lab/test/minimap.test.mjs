import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import {
  boundsOf,
  makeProjection,
  worldToMinimap,
  minimapToWorld,
  frameToMinimapRect,
  frameFromOrtho,
  focusFromClick,
  sameFrame,
  createChangeTracker,
} from '../pieces/minimap/minimap.mjs';
import { createMinimapView } from '../pieces/minimap/view.mjs';
import { layout } from '../pieces/layout/layout.mjs';
import { createRenderLoop, createManualClock } from '../pieces/rest/rest.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// Hand-computed fixture used across the pure tests: bounds 20 x 20 world units,
// canvas 200 x 100 px, padding 10 px -> usable 180 x 80, uniform scale 4 px/unit,
// offsets (200 - 20*4)/2 = 60 and (100 - 20*4)/2 = 10. World centre (0, 5) -> (100, 50).
const BOUNDS = { minX: -10, maxX: 10, minZ: -5, maxZ: 15 };
const SIZE = { width: 200, height: 100 };
const near = (a, b, eps = 1e-9) => Math.abs(a - b) <= eps;

// --- pure projection -------------------------------------------------------

test('boundsOf computes min and max and margin expands every side', () => {
  assert.deepEqual(boundsOf([{ x: 0, z: 0 }, { x: 10, z: 20 }, { x: -3, z: 7 }]),
    { minX: -3, maxX: 10, minZ: 0, maxZ: 20 });
  assert.deepEqual(boundsOf([{ x: 0, z: 0 }, { x: 10, z: 20 }], { margin: 2 }),
    { minX: -2, maxX: 12, minZ: -2, maxZ: 22 });
});

test('boundsOf refuses empty points and points without a finite z', () => {
  assert.throws(() => boundsOf([]), RangeError);
  assert.throws(() => boundsOf('nope'), TypeError);
  assert.throws(() => boundsOf([{ x: 1 }]), TypeError);
  assert.throws(() => boundsOf([{ x: 1, z: Number.NaN }]), TypeError);
  assert.throws(() => boundsOf([{ x: 1, z: 2 }], { margin: -1 }), RangeError);
});

test('makeProjection fits with uniform scale letterboxed hand numbers', () => {
  const p = makeProjection(BOUNDS, SIZE, { padding: 10 });
  assert.equal(p.scale, 4);
  assert.equal(p.offsetX, 60);
  assert.equal(p.offsetY, 10);
  assert.deepEqual(p.bounds, BOUNDS);
  assert.equal(p.width, 200);
  assert.equal(p.height, 100);
  assert.deepEqual(worldToMinimap(p, { x: 0, z: 5 }), { px: 100, py: 50 });
  assert.deepEqual(worldToMinimap(p, { x: -10, z: -5 }), { px: 60, py: 10 });
  assert.deepEqual(worldToMinimap(p, { x: 10, z: 15 }), { px: 140, py: 90 });
});

test('worldToMinimap and minimapToWorld are exact inverses', () => {
  const p = makeProjection(BOUNDS, SIZE, { padding: 10 });
  for (const wpt of [{ x: -10, z: -5 }, { x: 10, z: 15 }, { x: 0, z: 5 }, { x: 3.25, z: -1.5 }]) {
    const back = minimapToWorld(p, worldToMinimap(p, wpt));
    assert.ok(near(back.x, wpt.x) && near(back.z, wpt.z), `${wpt.x},${wpt.z} -> ${back.x},${back.z}`);
  }
  for (const ppt of [{ px: 0, py: 0 }, { px: 200, py: 100 }, { px: 123.5, py: 44.25 }]) {
    const back = worldToMinimap(p, minimapToWorld(p, ppt));
    assert.ok(near(back.px, ppt.px) && near(back.py, ppt.py), `${ppt.px},${ppt.py}`);
  }
});

test('makeProjection handles degenerate point and line bounds', () => {
  const point = makeProjection({ minX: 3, maxX: 3, minZ: 4, maxZ: 4 }, SIZE);
  assert.deepEqual(worldToMinimap(point, { x: 3, z: 4 }), { px: 100, py: 50 });
  assert.deepEqual(minimapToWorld(point, { px: 100, py: 50 }), { x: 3, z: 4 });
  const line = makeProjection({ minX: 0, maxX: 10, minZ: 5, maxZ: 5 }, SIZE);
  assert.equal(line.scale, 20); // width-driven: 200 / 10
  assert.deepEqual(worldToMinimap(line, { x: 5, z: 5 }), { px: 100, py: 50 });
});

test('makeProjection refuses bad size padding and bounds', () => {
  assert.throws(() => makeProjection(BOUNDS, { width: 0, height: 100 }), RangeError);
  assert.throws(() => makeProjection(BOUNDS, { width: 200 }), TypeError);
  assert.throws(() => makeProjection(BOUNDS, SIZE, { padding: 100 }), RangeError);
  assert.throws(() => makeProjection(BOUNDS, SIZE, { padding: -1 }), RangeError);
  assert.throws(() => makeProjection({ minX: 5, maxX: -5, minZ: 0, maxZ: 1 }, SIZE), RangeError);
  assert.throws(() => makeProjection(null, SIZE), TypeError);
  const p = makeProjection(BOUNDS, SIZE);
  assert.throws(() => worldToMinimap(p, { x: Number.NaN, z: 0 }), TypeError);
  assert.throws(() => minimapToWorld(p, { px: 1, py: Infinity }), TypeError);
});

// --- camera frame rectangle + ortho spec -----------------------------------

test('frameToMinimapRect maps a world frame to its pixel rectangle unclamped', () => {
  const p = makeProjection(BOUNDS, SIZE, { padding: 10 });
  assert.deepEqual(
    frameToMinimapRect(p, { minX: -5, maxX: 5, minZ: 0, maxZ: 10 }),
    { x: 80, y: 30, w: 40, h: 40 });
  // A frame partly outside the world bounds keeps its true size (the canvas clips it).
  const wide = frameToMinimapRect(p, { minX: -20, maxX: 20, minZ: -15, maxZ: 25 });
  assert.deepEqual(wide, { x: 20, y: -30, w: 160, h: 160 });
  assert.throws(() => frameToMinimapRect(p, { minX: 5, maxX: -5, minZ: 0, maxZ: 1 }), RangeError);
  assert.throws(() => frameToMinimapRect(p, null), TypeError);
});

test('frameFromOrtho maps an ortho spec with zoom to a world frame', () => {
  const frame = frameFromOrtho({
    target: { x: 0, z: 5 }, left: -10, right: 10, top: 5, bottom: -5, zoom: 2,
  });
  assert.deepEqual(frame, { minX: -5, maxX: 5, minZ: 2.5, maxZ: 7.5 });
  const unzoomed = frameFromOrtho({
    target: { x: 1, z: 2 }, left: -4, right: 4, top: 3, bottom: -3,
  });
  assert.deepEqual(unzoomed, { minX: -3, maxX: 5, minZ: -1, maxZ: 5 });
  assert.throws(() => frameFromOrtho({
    target: { x: 0, z: 0 }, left: 5, right: -5, top: 1, bottom: -1,
  }), RangeError);
  assert.throws(() => frameFromOrtho({
    target: { x: 0, z: 0 }, left: -1, right: 1, top: 1, bottom: -1, zoom: 0,
  }), RangeError);
  assert.throws(() => frameFromOrtho({
    target: { x: 0, z: 0 }, left: -1, right: 1, top: -1, bottom: 1,
  }), RangeError);
});

test('frameFromOrtho scales an asymmetric frustum about its centre, as THREE.OrthographicCamera zoom does', () => {
  // The README host pattern copies the main camera's planes, zoom and target, so the
  // frame must be the rectangle that camera shows. three.js divides the frustum's
  // half-extents by zoom about its CENTRE (OrthographicCamera.updateProjectionMatrix),
  // never each plane about the origin: an off-centre frustum keeps its centre when
  // zoomed, and a plane-by-plane division shifts it.
  const spec = { target: { x: 2, z: -7 }, left: -10, right: 6, top: 8, bottom: -4, zoom: 2 };
  const frame = frameFromOrtho(spec);
  // centreX = 2 + (-10 + 6)/2 = 0, halfW = (6 - -10)/2/2 = 4
  // centreZ = -7 - (8 + -4)/2 = -9, halfZ = (8 - -4)/2/2 = 3
  assert.deepEqual(frame, { minX: -4, maxX: 4, minZ: -12, maxZ: -6 });
  // the zoomed extents are the unzoomed ones divided by zoom about that same centre
  const plain = frameFromOrtho({ ...spec, zoom: 1 });
  assert.ok(near(plain.minX + plain.maxX, frame.minX + frame.maxX), 'centre X survives zoom');
  assert.ok(near(plain.minZ + plain.maxZ, frame.minZ + frame.maxZ), 'centre Z survives zoom');
  assert.ok(near(frame.maxX - frame.minX, (plain.maxX - plain.minX) / 2), 'extent X shrinks by zoom');
  assert.ok(near(frame.maxZ - frame.minZ, (plain.maxZ - plain.minZ) / 2), 'extent Z shrinks by zoom');

  // Cross-check through a real orthographic camera holding the same planes and zoom:
  // every frame corner must land on an NDC edge, and the frustum centre on the middle.
  const camera = new THREE.OrthographicCamera(spec.left, spec.right, spec.top, spec.bottom, 0.1, 1000);
  camera.up.set(0, 0, -1);
  camera.position.set(spec.target.x, 50, spec.target.z);
  camera.lookAt(spec.target.x, 0, spec.target.z);
  camera.zoom = spec.zoom;
  camera.updateProjectionMatrix();
  camera.updateMatrixWorld(true);
  const ndc = (x, z) => {
    const v = new THREE.Vector3(x, 0, z).project(camera);
    return [v.x, v.y];
  };
  // screen-up is -Z, so minZ is the top edge: NDC y = +1.
  const corners = [
    ['minX/minZ', frame.minX, frame.minZ, -1, 1],
    ['maxX/minZ', frame.maxX, frame.minZ, 1, 1],
    ['maxX/maxZ', frame.maxX, frame.maxZ, 1, -1],
    ['minX/maxZ', frame.minX, frame.maxZ, -1, -1],
    ['frustum centre', 0, -9, 0, 0],
  ];
  for (const [name, x, z, wantX, wantY] of corners) {
    const [nx, ny] = ndc(x, z);
    assert.ok(near(nx, wantX) && near(ny, wantY), `${name} -> ndc ${nx},${ny}, want ${wantX},${wantY}`);
  }
});

test('sameFrame compares frames by value and handles null', () => {
  const f = { minX: 0, maxX: 1, minZ: 2, maxZ: 3 };
  assert.equal(sameFrame(null, null), true);
  assert.equal(sameFrame(undefined, null), true);
  assert.equal(sameFrame(f, null), false);
  assert.equal(sameFrame(f, { ...f }), true);
  assert.equal(sameFrame(f, { ...f, maxZ: 4 }), false);
  assert.throws(() => sameFrame(f, { minX: 0 }), TypeError);
});

// --- click to focus ----------------------------------------------------------

test('focusFromClick clamps the target to the world bounds by default', () => {
  const p = makeProjection(BOUNDS, SIZE, { padding: 10 });
  assert.deepEqual(focusFromClick(p, { px: 100, py: 50 }), { x: 0, z: 5 });
  assert.deepEqual(focusFromClick(p, { px: worldToMinimap(p, { x: 0, z: -5 }).px, py: 0 }), { x: 0, z: -5 });
  assert.deepEqual(focusFromClick(p, { px: -999, py: 999 }), { x: -10, z: 15 });
  assert.deepEqual(focusFromClick(p, { px: 9999, py: -50 }), { x: 10, z: -5 });
});

test('focusFromClick unclamped passes the point through and refuses NaN', () => {
  const p = makeProjection(BOUNDS, SIZE, { padding: 10 });
  const far = focusFromClick(p, { px: -999, py: 999 }, { clamp: false });
  assert.ok(far.x < -10 && far.z > 15, `expected outside bounds, got ${far.x},${far.z}`);
  assert.throws(() => focusFromClick(p, { px: Number.NaN, py: 0 }), TypeError);
  assert.throws(() => focusFromClick(p, { px: 0, py: 0 }, { clamp: 'yes' }), TypeError);
});

// --- change tracker ----------------------------------------------------------

test('tracker starts dirty and consume clears it once', () => {
  const t = createChangeTracker();
  assert.equal(t.dirty, true);
  assert.equal(t.consume(), true);
  assert.equal(t.dirty, false);
  assert.equal(t.consume(), false);
});

test('tracker scene version change dirties once and repeats do not', () => {
  const t = createChangeTracker();
  t.consume();
  const v1 = { seq: 1 };
  assert.equal(t.setSceneVersion(v1), true);
  assert.equal(t.dirty, true);
  t.consume();
  assert.equal(t.setSceneVersion(v1), false, 'same reference is no change');
  assert.equal(t.setSceneVersion({ seq: 1 }), true, 'a new snapshot identity is a change');
  t.consume();
  assert.equal(t.setSceneVersion(7), true, 'a seq number works as a version too');
  t.consume();
  assert.equal(t.setSceneVersion(7), false);
  assert.equal(t.sceneVersion, 7);
  assert.equal(t.stats().sceneChanges, 3);
});

test('tracker camera frame change dirties only on real change and clones input', () => {
  const t = createChangeTracker();
  t.consume();
  const frame = { minX: -5, maxX: 5, minZ: 0, maxZ: 10 };
  assert.equal(t.setCameraFrame(frame), true);
  t.consume();
  frame.minX = -999; // caller-side mutation after handing the frame over
  assert.deepEqual(t.frame, { minX: -5, maxX: 5, minZ: 0, maxZ: 10 }, 'caller mutation must not leak in');
  assert.equal(t.setCameraFrame({ minX: -5, maxX: 5, minZ: 0, maxZ: 10 }), false);
  assert.equal(t.setCameraFrame({ minX: -5, maxX: 6, minZ: 0, maxZ: 10 }), true);
  t.consume();
  assert.equal(t.setCameraFrame(null), true, 'dropping the frame is a change');
  assert.equal(t.frame, null);
  t.consume();
  assert.equal(t.setCameraFrame(null), false);
});

test('tracker update applies parts independently and invalidate forces dirty', () => {
  const t = createChangeTracker();
  t.consume();
  const f = { minX: 0, maxX: 1, minZ: 0, maxZ: 1 };
  assert.equal(t.update({ sceneVersion: 's1' }), true);
  t.consume();
  assert.equal(t.update({ sceneVersion: 's1', cameraFrame: f }), true, 'frame part changed');
  assert.equal(t.sceneVersion, 's1');
  assert.deepEqual(t.frame, f);
  t.consume();
  assert.equal(t.update({}), false);
  assert.equal(t.invalidate(), true);
  assert.equal(t.dirty, true);
  assert.deepEqual(t.stats(), { sceneChanges: 1, frameChanges: 1, invalidations: 1 });
  assert.throws(() => t.setCameraFrame({ minX: 2, maxX: 1, minZ: 0, maxZ: 1 }), RangeError);
  assert.equal(t.dirty, true, 'a refused frame leaves the pending state alone');
  t.consume();
  assert.throws(() => t.update({ sceneVersion: 's2', cameraFrame: { minX: 2, maxX: 1, minZ: 0, maxZ: 1 } }), RangeError);
  assert.equal(t.sceneVersion, 's1', 'a refused update applies neither part');
  assert.deepEqual(t.frame, f);
  assert.equal(t.dirty, false);
});

// --- three view --------------------------------------------------------------

function fakeRenderer() {
  const calls = [];
  return {
    calls,
    autoClear: true,
    fail: false,
    render(scene, camera) {
      if (this.fail) throw new Error('renderer boom');
      calls.push({ scene, camera, autoClear: this.autoClear });
    },
  };
}

function makeView(opts = {}) {
  const scene = new THREE.Scene();
  scene.add(new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial()));
  const childrenBefore = scene.children.length;
  const renderer = opts.renderer ?? fakeRenderer();
  const view = createMinimapView(THREE, {
    scene,
    renderer,
    bounds: BOUNDS,
    size: SIZE,
    padding: 10,
    ...opts,
    scene,
    renderer,
  });
  return { scene, renderer, view, childrenBefore };
}

function projectPx(camera, x, z, width, height) {
  camera.updateMatrixWorld(true);
  const v = new THREE.Vector3(x, 0, z).project(camera);
  return { px: ((v.x + 1) / 2) * width, py: ((1 - v.y) / 2) * height };
}

test('view renders the same scene object through its own orthographic camera', () => {
  const { scene, renderer, view, childrenBefore } = makeView();
  assert.equal(scene.children.length, childrenBefore, 'construction added nothing to the shared scene');
  assert.equal(view.dirty, true, 'a fresh view starts dirty: the first flush draws');
  assert.equal(view.scene, scene);
  assert.equal(view.flush(), true);
  assert.equal(renderer.calls.length, 1);
  assert.equal(renderer.calls[0].scene, scene, 'the passed scene itself, not a copy');
  assert.equal(renderer.calls[0].camera, view.camera);
  assert.ok(view.camera.isOrthographicCamera);
  assert.equal(scene.children.length, childrenBefore, 'construction added nothing to the shared scene');
});

test('view camera projections match the pure projection pixels', () => {
  const { view } = makeView();
  const p = view.projection;
  for (const wpt of [{ x: -10, z: -5 }, { x: 10, z: 15 }, { x: 0, z: 5 }, { x: 3.25, z: -1.5 }]) {
    const expected = worldToMinimap(p, wpt);
    const got = projectPx(view.camera, wpt.x, wpt.z, SIZE.width, SIZE.height);
    assert.ok(near(got.px, expected.px, 1e-6) && near(got.py, expected.py, 1e-6),
      `(${wpt.x},${wpt.z}) camera ${got.px},${got.py} vs pure ${expected.px},${expected.py}`);
  }
  // Top-down with north (-Z) at the top: centre above the bounds centre, up is -Z.
  assert.deepEqual([view.camera.up.x, view.camera.up.y, view.camera.up.z], [0, 0, -1]);
  assert.ok(near(view.camera.position.x, 0), `camera x ${view.camera.position.x} should centre on 0`);
  assert.ok(view.camera.position.y > 0, 'camera sits above the ground plane');
  assert.ok(near(view.camera.position.z, 5), `camera z ${view.camera.position.z} should centre on 5`);
});

test('view flush at rest renders nothing and returns false', () => {
  const { renderer, view } = makeView();
  assert.equal(view.flush(), true, 'the first flush draws the initial view');
  assert.equal(view.dirty, false);
  for (let i = 0; i < 5; i++) assert.equal(view.flush(), false);
  assert.equal(view.renders, 1);
  assert.equal(renderer.calls.length, 1);
  view.setSceneVersion('later');
  assert.equal(view.dirty, true);
});

test('view update applies version and frame parts and syncs the frame line', () => {
  const { view } = makeView();
  view.flush();
  assert.equal(view.update({ sceneVersion: 'v1' }), true);
  assert.equal(view.flush(), true);
  assert.equal(view.frameLine.visible, false, 'a version-only update sets no frame');
  const f = { minX: -5, maxX: 5, minZ: 0, maxZ: 10 };
  assert.equal(view.update({ sceneVersion: 'v1', cameraFrame: f }), true, 'the frame part changed');
  assert.equal(view.frameLine.visible, true);
  assert.deepEqual(view.frame, f);
  assert.equal(view.flush(), true);
  assert.equal(view.update({ sceneVersion: 'v1', cameraFrame: { ...f } }), false);
  assert.equal(view.flush(), false);
  assert.equal(view.renders, 3);
  assert.throws(() => view.update({ sceneVersion: 'v2', cameraFrame: { minX: 9, maxX: 1, minZ: 0, maxZ: 1 } }), RangeError);
  assert.equal(view.sceneVersion, 'v1', 'a refused view update applies neither part');
  assert.equal(view.flush(), false);
});

test('view render count follows scene and frame changes and coalesces', () => {
  const { renderer, view } = makeView();
  const f = { minX: -5, maxX: 5, minZ: 0, maxZ: 10 };
  view.flush();
  assert.equal(view.setSceneVersion('a'), true);
  view.flush();
  assert.equal(view.renders, 2);
  assert.equal(view.setSceneVersion('a'), false);
  assert.equal(view.flush(), false);
  // Three changes before one flush coalesce into a single render (two passes: scene + frame).
  view.setCameraFrame(f);
  view.setSceneVersion('b');
  view.invalidate();
  const passesBefore = renderer.calls.length;
  assert.equal(view.flush(), true);
  assert.equal(view.renders, 3);
  assert.equal(renderer.calls.length, passesBefore + 2);
  assert.equal(view.setCameraFrame({ ...f }), false, 'same frame values are no change');
  assert.equal(view.flush(), false);
  assert.equal(view.renders, 3);
});

test('view frame line geometry follows the camera frame and hides without one', () => {
  const { view } = makeView();
  assert.equal(view.frameLine.visible, false);
  view.setCameraFrame({ minX: -5, maxX: 5, minZ: 0, maxZ: 10 });
  view.flush();
  assert.equal(view.frameLine.visible, true);
  const attr = view.frameLine.geometry.getAttribute('position');
  const lift = attr.getY(0);
  assert.ok(lift > 0, 'the rectangle floats above the ground plane');
  const corners = [
    [attr.getX(0), attr.getZ(0)], [attr.getX(1), attr.getZ(1)],
    [attr.getX(2), attr.getZ(2)], [attr.getX(3), attr.getZ(3)],
  ];
  assert.deepEqual(corners, [[-5, 0], [5, 0], [5, 10], [-5, 10]]);
  assert.ok(attr.array.every((v, i) => i % 3 !== 1 || v === lift), 'every corner at the same lift');
  const version = attr.version;
  view.setCameraFrame({ minX: -2, maxX: 2, minZ: 3, maxZ: 6 });
  assert.ok(attr.version > version, 'moving the frame re-uploads the line');
  view.setCameraFrame(null);
  assert.equal(view.frameLine.visible, false);
  const lifted = makeView({ frameLift: 2 }).view;
  lifted.setCameraFrame({ minX: 0, maxX: 1, minZ: 0, maxZ: 1 });
  assert.equal(lifted.frameLine.geometry.getAttribute('position').getY(0), 2);
  assert.throws(() => makeView({ frameLift: -1 }), RangeError);
});

test('view annotation pass renders its own scene second and restores autoClear', () => {
  const { renderer, view } = makeView();
  view.setCameraFrame({ minX: -5, maxX: 5, minZ: 0, maxZ: 10 });
  view.flush();
  assert.equal(renderer.calls.length, 2);
  assert.equal(renderer.calls[0].scene, view.scene);
  assert.equal(renderer.calls[1].scene, view.frameScene);
  assert.notEqual(view.frameScene, view.scene);
  assert.equal(renderer.calls[1].autoClear, false, 'the frame pass must not clear the scene pass');
  assert.equal(renderer.autoClear, true, 'autoClear is restored after the pass');
});

test('view change raised during render is not lost', () => {
  let duringRender = null;
  const renderer = fakeRenderer();
  const baseRender = renderer.render.bind(renderer);
  renderer.render = (sceneArg, cameraArg) => {
    baseRender(sceneArg, cameraArg);
    if (duringRender) { const fn = duringRender; duringRender = null; fn(); }
  };
  const { view } = makeView({ renderer });
  duringRender = () => { view.setSceneVersion('during'); };
  assert.equal(view.flush(), true);
  assert.equal(view.renders, 1);
  assert.equal(view.dirty, true, 'the mid-render change re-dirtied the view');
  assert.equal(view.flush(), true);
  assert.equal(view.renders, 2);
  assert.equal(view.flush(), false);
});

test('view annotation pass failure still restores autoClear and counts no render', () => {
  const renderer = fakeRenderer();
  let view;
  renderer.render = function (sceneArg, cameraArg) {
    if (view && sceneArg === view.frameScene) throw new Error('annotation boom');
    this.calls.push({ scene: sceneArg, camera: cameraArg, autoClear: this.autoClear });
  };
  ({ view } = makeView({ renderer }));
  view.setCameraFrame({ minX: -5, maxX: 5, minZ: 0, maxZ: 10 });
  assert.throws(() => view.flush(), /annotation boom/);
  assert.equal(renderer.autoClear, true, 'autoClear restored even when the annotation pass throws');
  assert.equal(view.renders, 0);
});

test('view focusAt answers the clamped target calls onFocus and does not dirty', () => {
  const seen = [];
  const { view } = makeView({ onFocus: (t) => seen.push(t) });
  view.flush();
  assert.deepEqual(view.focusAt(100, 50), { x: 0, z: 5 });
  assert.deepEqual(view.focusAt(-999, 999), { x: -10, z: 15 });
  assert.deepEqual(seen, [{ x: 0, z: 5 }, { x: -10, z: 15 }]);
  assert.equal(view.flush(), false, 'a click alone does not redraw the minimap');
  assert.throws(() => view.focusAt(Number.NaN, 0), TypeError);
  assert.equal(seen.length, 2, 'a refused click never reaches onFocus');
});

test('bindClick maps client coordinates through the element rect and detaches', () => {
  const seen = [];
  const { view } = makeView({ onFocus: (t) => seen.push(t) });
  const listeners = new Map();
  const element = {
    rect: { left: 10, top: 20, width: 200, height: 100 },
    getBoundingClientRect() { return this.rect; },
    addEventListener(name, fn) { listeners.set(name, fn); },
    removeEventListener(name, fn) { if (listeners.get(name) === fn) listeners.delete(name); },
  };
  const detach = view.bindClick(element);
  listeners.get('click')({ clientX: 110, clientY: 70 });
  assert.deepEqual(seen, [{ x: 0, z: 5 }]);
  // CSS size half the canvas pixels: the same canvas point scales up by the rect ratio.
  element.rect = { left: 10, top: 20, width: 100, height: 50 };
  listeners.get('click')({ clientX: 60, clientY: 45 });
  assert.deepEqual(seen[1], { x: 0, z: 5 });
  detach();
  assert.equal(listeners.has('click'), false);
  assert.throws(() => view.bindClick({}), TypeError);
  // A zero-size rect (canvas not laid out yet) is ignored, never divided by.
  const detach2 = view.bindClick(element);
  element.rect = { left: 0, top: 0, width: 0, height: 0 };
  listeners.get('click')({ clientX: 5, clientY: 5 });
  assert.equal(seen.length, 2);
  detach2();
});

test('view resize rebuilds projection and camera frustum and keeps alignment', () => {
  const { view } = makeView();
  view.flush();
  assert.equal(view.camera.left, -25); // 200 px / (2 * scale 4)
  view.resize({ width: 400, height: 100 });
  assert.equal(view.projection.scale, 4);
  assert.equal(view.projection.offsetX, 160);
  assert.equal(view.camera.left, -50);
  assert.equal(view.camera.right, 50);
  assert.equal(view.camera.top, 12.5);
  assert.equal(view.camera.bottom, -12.5);
  assert.equal(view.flush(), true, 'a resize redraws once');
  const expected = worldToMinimap(view.projection, { x: 0, z: 5 });
  const got = projectPx(view.camera, 0, 5, 400, 100);
  assert.ok(near(got.px, expected.px, 1e-6) && near(got.py, expected.py, 1e-6));
  // The click path follows the new projection, not the pre-resize one.
  assert.deepEqual(view.focusAt(200, 50), { x: 0, z: 5 });
  assert.throws(() => view.resize({ width: 0, height: 10 }), RangeError);
  assert.equal(view.projection.width, 400, 'a refused resize keeps the old size');
  const returned = view.resize({ width: 200, height: 100 });
  assert.equal(returned.scale, 4);
  const snapshotCopy = view.projection;
  snapshotCopy.bounds.minX = 9999;
  assert.equal(view.projection.bounds.minX, BOUNDS.minX, 'projection getter hands out copies');
});

test('view bound to a rest loop draws zero frames idle and one per change', () => {
  const clock = createManualClock({ frameMs: 20 });
  const renderer = fakeRenderer();
  const scene = new THREE.Scene();
  let view;
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame,
    cancelFrame: clock.cancelFrame,
    render: () => { view.flush(); },
  });
  view = createMinimapView(THREE, {
    scene, renderer, bounds: BOUNDS, size: SIZE, padding: 10, loop,
  });
  // 60 s idle: the loop is never invalidated, so the pending first draw never happens.
  for (let s = 0; s < 60; s++) {
    clock.advance(1000);
    assert.equal(clock.runFrame(), 0, `second ${s + 1}: no minimap frame scheduled at rest`);
  }
  assert.equal(view.renders, 0);
  assert.equal(loop.framesRendered, 0);
  view.setSceneVersion({ seq: 1 });
  clock.runUntilIdle();
  assert.equal(view.renders, 1, 'one change, one minimap render, initial dirty included');
  assert.equal(loop.framesRendered, 1);
  view.setCameraFrame({ minX: -5, maxX: 5, minZ: 0, maxZ: 10 });
  clock.runUntilIdle();
  assert.equal(view.renders, 2);
  view.setCameraFrame({ minX: -5, maxX: 5, minZ: 0, maxZ: 10 });
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0, 'an identical frame schedules nothing');
  assert.equal(view.renders, 2);
  loop.destroy();
});

test('view constructor refuses missing injections', () => {
  const scene = new THREE.Scene();
  const renderer = fakeRenderer();
  assert.throws(() => createMinimapView({}, { scene, renderer, bounds: BOUNDS, size: SIZE }), TypeError);
  assert.throws(() => createMinimapView(THREE, { renderer, bounds: BOUNDS, size: SIZE }), TypeError);
  assert.throws(() => createMinimapView(THREE, { scene, bounds: BOUNDS, size: SIZE }), TypeError);
  assert.throws(() => createMinimapView(THREE, { scene, renderer: {}, bounds: BOUNDS, size: SIZE }), TypeError);
  assert.throws(() => createMinimapView(THREE, { scene, renderer, size: SIZE }), TypeError);
  assert.throws(() => createMinimapView(THREE, { scene, renderer, bounds: BOUNDS, size: { width: 0, height: 0 } }), RangeError);
  assert.throws(() => createMinimapView(THREE, { scene, renderer, bounds: BOUNDS, size: SIZE, onFocus: 3 }), TypeError);
  assert.throws(() => createMinimapView(THREE, { scene, renderer, bounds: BOUNDS, size: SIZE, loop: {} }), TypeError);
});

test('view throwing renderer propagates counts no render and consumes the dirty flag', () => {
  const renderer = fakeRenderer();
  renderer.fail = true;
  const { view } = makeView({ renderer });
  assert.throws(() => view.flush(), /renderer boom/);
  assert.equal(view.renders, 0);
  assert.equal(view.flush(), false, 'the failed draw consumed the pending work (rest-loop rule)');
  renderer.fail = false;
  view.invalidate();
  assert.equal(view.flush(), true);
  assert.equal(view.renders, 1);
});

test('view refused camera frame keeps the previous frame and clean state', () => {
  const { view } = makeView();
  view.setCameraFrame({ minX: -5, maxX: 5, minZ: 0, maxZ: 10 });
  view.flush();
  assert.throws(() => view.setCameraFrame({ minX: 5, maxX: -5, minZ: 0, maxZ: 10 }), RangeError);
  assert.deepEqual(view.frame, { minX: -5, maxX: 5, minZ: 0, maxZ: 10 });
  assert.equal(view.flush(), false);
  assert.deepEqual(view.stats(), { renders: 1, sceneChanges: 0, frameChanges: 1, invalidations: 0 });
});

test('real snapshot layout units all project inside the minimap', () => {
  const laid = layout(snap, { width: 1200, height: 800, seed: 0 });
  const points = laid.units.map((u) => ({ x: u.x, z: u.y }));
  assert.equal(points.length, snap.units.length);
  const bounds = boundsOf(points);
  const p = makeProjection(bounds, { width: 240, height: 160 }, { padding: 8 });
  for (const pt of points) {
    const { px, py } = worldToMinimap(p, pt);
    assert.ok(px >= 0 && px <= 240 && py >= 0 && py <= 160, `unit at ${px},${py} escapes the minimap`);
  }
  const centre = focusFromClick(p, { px: 120, py: 80 });
  assert.ok(centre.x >= bounds.minX && centre.x <= bounds.maxX
    && centre.z >= bounds.minZ && centre.z <= bounds.maxZ);
});

test('README answers the burst_lander round 1 FIX with a literal FILES block', () => {
  const readme = readFileSync(new URL('../pieces/minimap/README.md', import.meta.url), 'utf8');
  assert.ok(readme.includes('[burst_lander round 1]'), 'the FIX being answered is named');
  assert.ok(readme.includes('files_disjoint.py:284-286'), 'the empty-allowlist root cause is cited');
  assert.ok(readme.includes('DECIDED:'), 'the scope decision is written on the piece');
  const marker = '\n## FILES\n';
  const at = readme.lastIndexOf(marker);
  assert.ok(at >= 0, 'a standalone FILES block exists');
  const listed = readme.slice(at + marker.length).split('\n').map((ln) => ln.trim()).filter(Boolean);
  assert.deepEqual(listed, [
    'world_lab/pieces/minimap/minimap.mjs',
    'world_lab/pieces/minimap/view.mjs',
    'world_lab/pieces/minimap/bench.mjs',
    'world_lab/pieces/minimap/README.md',
    'world_lab/pieces/minimap/GATES.md',
    'world_lab/test/minimap.test.mjs',
  ]);
});
