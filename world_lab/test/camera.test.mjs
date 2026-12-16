import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import {
  DEFAULT_FOCUS_STEPS,
  DEFAULT_LIMITS,
  KEY_ZOOM_FACTOR,
  PAN_STEP_FRACTION,
  REGION_KEYS,
  applyKey,
  applyToCamera,
  cameraPosition,
  clampState,
  createCameraController,
  createCameraState,
  easeInOutCubic,
  easeOutCubic,
  factorForWheel,
  interpolateState,
  keyAction,
  orbitBy,
  panByView,
  panByWorld,
  panForKeys,
  planFocus,
  poseForRegion,
  wheelZoom,
  zoomAtCursor,
  zoomBy,
} from '../pieces/camera/camera.mjs';
import { layout } from '../pieces/layout/layout.mjs';
import { buildInstancedMesh, layoutForUnits, makePicker, pick, screenPointFor } from '../pieces/picking/picking.js';
import { createManualClock, createRenderLoop } from '../pieces/rest/rest.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const near = (a, b, eps = 1e-9) => Math.abs(a - b) <= eps;
function assertNear(actual, expected, eps = 1e-9, msg = '') {
  assert.ok(near(actual, expected, eps), `${msg} expected ${expected}, got ${actual}`);
}
function assertStateNear(actual, expected, eps = 1e-9) {
  assertNear(actual.target.x, expected.target.x, eps, 'target.x');
  assertNear(actual.target.y, expected.target.y, eps, 'target.y');
  assertNear(actual.target.z, expected.target.z, eps, 'target.z');
  assertNear(actual.azimuth, expected.azimuth, eps, 'azimuth');
  assertNear(actual.polar, expected.polar, eps, 'polar');
  assertNear(actual.radius, expected.radius, eps, 'radius');
}

// A real three camera posed from a camera state, the way the Suite would pose it.
function threeCameraFor(state, aspect = 1) {
  const cam = new THREE.PerspectiveCamera(50, aspect, 0.1, 10000);
  applyToCamera(state, cam);
  return cam;
}

// The ground-plane point a screen point looks at, computed with three's own ray.
function groundAnchor(state, ndc, aspect = 1) {
  const cam = threeCameraFor(state, aspect);
  const raycaster = new THREE.Raycaster();
  raycaster.setFromCamera(new THREE.Vector2(ndc.x, ndc.y), cam);
  const plane = new THREE.Plane(new THREE.Vector3(0, 1, 0), -state.target.y);
  const p = new THREE.Vector3();
  assert.ok(raycaster.ray.intersectPlane(plane, p), 'test ray must hit the ground plane');
  return { x: p.x, y: p.y, z: p.z };
}

test('createCameraState defaults and clamps radius, polar, azimuth and target bounds', () => {
  const d = createCameraState();
  assert.deepEqual(d.target, { x: 0, y: 0, z: 0 });
  assert.equal(d.azimuth, 0);
  assert.equal(d.polar, 0.65);
  assert.equal(d.radius, 20);

  const clamped = createCameraState({
    target: { x: 999, y: 3, z: -999 },
    azimuth: Math.PI * 4 + 0.5,
    polar: 0,
    radius: 1e9,
    limits: { bounds: { minX: -10, maxX: 10, minZ: -5, maxZ: 5 } },
  });
  assert.deepEqual(clamped.target, { x: 10, y: 3, z: -5 });
  assertNear(clamped.azimuth, 0.5);
  assert.equal(clamped.polar, DEFAULT_LIMITS.minPolar);
  assert.equal(clamped.radius, DEFAULT_LIMITS.maxRadius);

  const low = createCameraState({ polar: 99, radius: 0.0001 });
  assert.equal(low.polar, DEFAULT_LIMITS.maxPolar);
  assert.equal(low.radius, DEFAULT_LIMITS.minRadius);
  assert.ok(Object.isFrozen(low) && Object.isFrozen(low.target), 'states are immutable snapshots');
});

test('createCameraState and limits refuse malformed input instead of poisoning state', () => {
  assert.throws(() => createCameraState({ radius: Number.NaN }), TypeError);
  assert.throws(() => createCameraState({ target: { x: 0, y: 0 } }), TypeError);
  assert.throws(() => createCameraState({ limits: { minRadius: 10, maxRadius: 5 } }), RangeError);
  assert.throws(() => createCameraState({ limits: { minPolar: 0 } }), RangeError);
  assert.throws(() => createCameraState({ limits: { minPolar: 1.2, maxPolar: 1.0 } }), RangeError);
  assert.throws(() => createCameraState({ limits: { bounds: { minX: 5, maxX: 5, minZ: -1, maxZ: 1 } } }), RangeError);
  assert.throws(() => createCameraState({ limits: { bounds: { minX: -1, maxX: 1, minZ: -1 } } }), TypeError);
});

test('cameraPosition places the camera on the spherical orbit around the target', () => {
  // The default polar limit stops at 1.4 rad, so the horizon cases widen it explicitly.
  const wide = { limits: { minPolar: 0.15, maxPolar: 2.5 } };
  const horizon = createCameraState({ polar: Math.PI / 2, radius: 10, azimuth: 0, ...wide });
  const p0 = cameraPosition(horizon);
  assertNear(p0.x, 0); assertNear(p0.y, 0); assertNear(p0.z, 10);
  const east = createCameraState({ polar: Math.PI / 2, radius: 10, azimuth: Math.PI / 2, ...wide });
  const p1 = cameraPosition(east);
  assertNear(p1.x, 10); assertNear(p1.y, 0); assertNear(p1.z, 0);
  const tilted = createCameraState({ target: { x: 100, y: 0, z: -50 }, polar: Math.PI / 2, radius: 5, ...wide });
  const p2 = cameraPosition(tilted);
  assertNear(p2.x, 100); assertNear(p2.z, -45);
});

test('orbitBy wraps azimuth, clamps polar to the orbit limits, and never mutates its input', () => {
  const s = createCameraState({ azimuth: Math.PI - 0.1, polar: 1.0 });
  const wrapped = orbitBy(s, 0.3, 0);
  assertNear(wrapped.azimuth, -Math.PI + 0.2);
  const clamped = orbitBy(s, 0, 10);
  assert.equal(clamped.polar, DEFAULT_LIMITS.maxPolar);
  const clampedLow = orbitBy(s, 0, -10);
  assert.equal(clampedLow.polar, DEFAULT_LIMITS.minPolar);
  assert.deepEqual(s, createCameraState({ azimuth: Math.PI - 0.1, polar: 1.0 }), 'input state untouched');
  assert.throws(() => orbitBy(s, Number.NaN, 0), TypeError);
});

test('zoom limits clamp the radius on zoom and on clampState', () => {
  const s = createCameraState({ radius: 20 });
  assertNear(zoomBy(s, 2).radius, 10);
  assertNear(zoomBy(s, 0.5).radius, 40);
  assert.equal(zoomBy(s, 1e12).radius, DEFAULT_LIMITS.minRadius, 'zooming in stops at minRadius, never through it');
  assert.equal(zoomBy(s, 1e-12).radius, DEFAULT_LIMITS.maxRadius);
  assert.equal(clampState({ ...s, radius: 1e12 }).radius, DEFAULT_LIMITS.maxRadius);
  assert.throws(() => zoomBy(s, 0), RangeError);
  assert.throws(() => zoomBy(s, -2), RangeError);
  assert.throws(() => zoomBy(s, Number.NaN), TypeError);
});

test('panByWorld moves only the target, clamps to bounds, and refuses NaN', () => {
  const s = createCameraState({ target: { x: 1, y: 2, z: 3 } });
  const moved = panByWorld(s, 10, -4);
  assert.deepEqual(moved.target, { x: 11, y: 2, z: -1 });
  assert.equal(moved.radius, s.radius);
  assert.equal(moved.azimuth, s.azimuth);
  const bounded = panByWorld(s, 999, 999, { limits: { bounds: { minX: -10, maxX: 10, minZ: -5, maxZ: 5 } } });
  assert.deepEqual(bounded.target, { x: 10, y: 2, z: 5 });
  assert.deepEqual(s.target, { x: 1, y: 2, z: 3 });
  assert.throws(() => panByWorld(s, Number.NaN, 0), TypeError);
});

test('panByView is view-relative: forward and right follow the orbit azimuth', () => {
  const south = createCameraState({ azimuth: 0 });
  // Camera south of the target looking north: W goes to -z, D goes to +x.
  assert.deepEqual(panByView(south, { forward: 10 }).target, { x: 0, y: 0, z: -10 });
  assert.deepEqual(panByView(south, { right: 10 }).target, { x: 10, y: 0, z: 0 });
  const east = createCameraState({ azimuth: Math.PI / 2 });
  // Camera east of the target looking west: W goes to -x, D goes to -z.
  const f = panByView(east, { forward: 10 }).target;
  assertNear(f.x, -10); assertNear(f.z, 0);
  const r = panByView(east, { right: 10 }).target;
  assertNear(r.x, 0); assertNear(r.z, -10);
});

test('keyAction maps WASD, arrows, plus/minus and digits 1-0 to regions R1-R10', () => {
  for (const k of ['w', 'W', 'ArrowUp']) assert.deepEqual(keyAction(k), { type: 'pan', forward: 1, right: 0 }, k);
  for (const k of ['s', 'S', 'ArrowDown']) assert.deepEqual(keyAction(k), { type: 'pan', forward: -1, right: 0 }, k);
  for (const k of ['a', 'A', 'ArrowLeft']) assert.deepEqual(keyAction(k), { type: 'pan', forward: 0, right: -1 }, k);
  for (const k of ['d', 'D', 'ArrowRight']) assert.deepEqual(keyAction(k), { type: 'pan', forward: 0, right: 1 }, k);
  for (const k of ['+', '=']) assert.deepEqual(keyAction(k), { type: 'zoom', factor: KEY_ZOOM_FACTOR }, k);
  for (const k of ['-', '_']) assert.deepEqual(keyAction(k), { type: 'zoom', factor: 1 / KEY_ZOOM_FACTOR }, k);
  for (let d = 1; d <= 9; d++) {
    assert.deepEqual(keyAction(String(d)), { type: 'focus', regionId: `R${d}`, index: d - 1 }, String(d));
  }
  assert.deepEqual(keyAction('0'), { type: 'focus', regionId: 'R10', index: 9 });
  assert.deepEqual(REGION_KEYS, {
    1: 'R1', 2: 'R2', 3: 'R3', 4: 'R4', 5: 'R5', 6: 'R6', 7: 'R7', 8: 'R8', 9: 'R9', 0: 'R10',
  }, 'every digit key in the exported map focuses the region keyAction names');
  assert.equal(keyAction('q'), null);
  assert.equal(keyAction('F5'), null);
  assert.equal(keyAction('Escape'), null);
  assert.equal(keyAction(''), null);
  assert.throws(() => keyAction(3), TypeError);
  assert.throws(() => keyAction(null), TypeError);
});

test('applyKey pans and zooms, reports unhandled keys, and focuses digits only with regions', () => {
  const s = createCameraState({ radius: 20 });
  const panned = applyKey(s, 'w');
  assert.equal(panned.handled, true);
  assertNear(panned.state.target.z, -20 * PAN_STEP_FRACTION);
  const zoomed = applyKey(s, '+');
  assert.equal(zoomed.handled, true);
  assertNear(zoomed.state.radius, 20 / KEY_ZOOM_FACTOR);
  const ignored = applyKey(s, 'q');
  assert.equal(ignored.handled, false);
  assertStateNear(ignored.state, s);

  const rects = [{ id: 'R3', x: 100, y: 200, w: 100, h: 50 }];
  const noRegions = applyKey(s, '3');
  assert.equal(noRegions.handled, false, 'a digit with no regions supplied cannot focus');
  const focused = applyKey(s, '3', { regions: rects, steps: 4 });
  assert.equal(focused.handled, true);
  assert.equal(focused.action.regionId, 'R3');
  assert.deepEqual(focused.plan.at(4).target, { x: 150, y: 0, z: 225 });
  assert.equal(focused.plan.to.polar, s.polar);
});

test('panForKeys normalizes diagonals so W+D is not faster than W alone', () => {
  const s = createCameraState({ radius: 20, azimuth: 0 });
  const straight = panForKeys(s, ['w']);
  const diagonal = panForKeys(s, ['w', 'd']);
  const stepLen = (t) => Math.hypot(t.target.x - s.target.x, t.target.z - s.target.z);
  assertNear(stepLen(straight), 20 * PAN_STEP_FRACTION);
  assertNear(stepLen(diagonal), 20 * PAN_STEP_FRACTION, 1e-9, 'diagonal length equals straight length');
  assertStateNear(panForKeys(s, []), s);
  assertStateNear(panForKeys(s, ['q', 'F5']), s, 1e-12);
  assertStateNear(panForKeys(s, new Set(['ArrowLeft'])), panByView(s, { right: -20 * PAN_STEP_FRACTION }));
});

test('poseForRegion maps a layout rect to its centre and fit radius', () => {
  const rect = { id: 'R3', x: 100, y: 200, w: 100, h: 50 };
  const pose = poseForRegion(rect);
  assert.deepEqual(pose.target, { x: 150, y: 0, z: 225 }, 'rect y maps to ground-plane z');
  const bounding = Math.hypot(100, 50) / 2;
  const expected = (bounding / Math.sin((50 * Math.PI) / 360)) * 1.15;
  assertNear(pose.radius, expected, 1e-9);
  const narrow = poseForRegion(rect, { aspect: 0.5 });
  assert.ok(narrow.radius > pose.radius, 'a narrower viewport needs a larger fit radius');
  assert.deepEqual(poseForRegion({ target: { x: 1, y: 2, z: 3 }, radius: 42 }), { target: { x: 1, y: 2, z: 3 }, radius: 42 });
  const boundsPose = poseForRegion({ minX: 0, maxX: 100, minZ: 200, maxZ: 250 });
  assert.deepEqual(boundsPose.target, { x: 50, y: 0, z: 225 });
  assertNear(boundsPose.radius, expected, 1e-9, 'bounds extents fit like the equal-size rect');
  assert.throws(() => poseForRegion({ minX: 10, maxX: 0, minZ: 0, maxZ: 1 }), RangeError);
});

test('poseForRegion resolves a region id from an array, a Map, or an object, and refuses unknown ids', () => {
  const rect = { x: 0, y: 0, w: 10, h: 10 };
  assert.deepEqual(poseForRegion('R2', { regions: [{ id: 'R2', ...rect }] }).target, { x: 5, y: 0, z: 5 });
  assert.deepEqual(poseForRegion('R2', { regions: new Map([['R2', rect]]) }).target, { x: 5, y: 0, z: 5 });
  assert.deepEqual(poseForRegion('R2', { regions: { R2: rect } }).target, { x: 5, y: 0, z: 5 });
  assert.throws(() => poseForRegion('R99', { regions: [rect] }), RangeError);
  assert.throws(() => poseForRegion('R2'), TypeError, 'id lookup without regions is refused');
  assert.throws(() => poseForRegion(42), TypeError);
  assert.throws(() => poseForRegion({ x: 0, y: 0, w: 0, h: 10 }), RangeError);
  assert.throws(() => poseForRegion({ target: { x: 0, y: 0, z: 0 }, radius: -1 }), RangeError);
});

test('focus path ends exactly on the region and starts exactly on the current pose', () => {
  const from = createCameraState({ target: { x: 0.1, y: 0, z: -0.2 }, radius: 7.3, azimuth: 0.3, polar: 0.9 });
  const rect = { x: 100, y: 200, w: 100, h: 50 };
  const plan = planFocus(from, rect, { steps: 10 });
  assert.equal(plan.steps, 10);
  assert.deepEqual(plan.at(0), from, 'step 0 is the starting pose, bit for bit');
  assert.deepEqual(plan.at(10), plan.to, 'step N is the goal pose, bit for bit');
  assert.equal(plan.to.target.x, 150);
  assert.equal(plan.to.target.z, 225);
  assert.equal(plan.to.azimuth, from.azimuth, 'focus keeps the current azimuth unless told otherwise');
  assert.equal(plan.to.polar, from.polar);
  const mid = plan.at(5);
  assert.ok(mid.target.x > from.target.x && mid.target.x < 150, 'midpoint is between start and goal');
  assert.throws(() => plan.at(11), RangeError);
  assert.throws(() => plan.at(2.5), RangeError);
  assert.throws(() => planFocus(from, rect, { steps: 0 }), RangeError);
  assert.equal(planFocus(from, rect).steps, DEFAULT_FOCUS_STEPS);
});

test('eased focus interpolates radius in log space and azimuth by the shortest arc', () => {
  const from = createCameraState({ radius: 10, azimuth: 3.0, polar: 0.8 });
  const goal = { target: { x: 0, y: 0, z: 0 }, radius: 90, azimuth: -3.0, polar: 0.8 };
  const plan = planFocus(from, goal, { steps: 8, ease: 'linear' });
  const mid = plan.at(4);
  assertNear(mid.radius, 30, 1e-9, 'log-space midpoint of 10 and 90 is 30, not 50');
  assert.ok(Math.abs(mid.azimuth) > 3.0, `azimuth takes the short arc through +-pi, got ${mid.azimuth}`);
  assert.deepEqual(plan.at(8), plan.to);

  // Ease-in-out is slow at the ends: at t=0.25 only 6.25% of the way (cubic 4t^3).
  const glideFrom = createCameraState({ target: { x: 0, y: 0, z: 0 }, radius: 20 });
  const glideTo = createCameraState({ target: { x: 100, y: 0, z: 0 }, radius: 20 });
  assertNear(interpolateState(glideFrom, glideTo, 0.25).target.x, 6.25, 1e-9);
  assertNear(interpolateState(glideFrom, glideTo, 0.25, 'linear').target.x, 25, 1e-9);
  assertNear(easeInOutCubic(0), 0); assertNear(easeInOutCubic(1), 1); assertNear(easeInOutCubic(0.5), 0.5);
  assertNear(easeOutCubic(0), 0); assertNear(easeOutCubic(1), 1); assertNear(easeOutCubic(0.5), 0.875);
  assertNear(easeOutCubic(2), 1, 1e-12, 'easings clamp t above 1');
  assertNear(easeOutCubic(-2), 0, 1e-12, 'easings clamp t below 0');
  assert.throws(() => planFocus(from, goal, { ease: 'bounce' }), RangeError);
  const custom = planFocus(from, goal, { steps: 4, ease: (t) => t });
  assertNear(custom.at(2).radius, 30, 1e-9);
});

test('planFocus next() advances step by step, settles at the goal, and cancel stops it', () => {
  const from = createCameraState({ radius: 10 });
  const plan = planFocus(from, { x: 0, y: 0, w: 100, h: 100 }, { steps: 3 });
  assert.equal(plan.done, false);
  assert.deepEqual(plan.current(), from);
  plan.next();
  assert.equal(plan.done, false);
  plan.next();
  assert.equal(plan.done, false, 'one step left: not done until the last next()');
  const last = plan.next();
  assert.equal(plan.done, true);
  assert.deepEqual(last, plan.to);
  assert.deepEqual(plan.next(), plan.to, 'next() at the end keeps returning the goal');

  const cancelled = planFocus(from, { x: 0, y: 0, w: 100, h: 100 }, { steps: 5 });
  cancelled.next();
  cancelled.cancel();
  assert.equal(cancelled.done, true);
  assert.equal(cancelled.cancelled, true);
  assert.deepEqual(cancelled.current(), cancelled.at(1), 'cancel freezes at the current step');
});

test('interpolateState endpoints are exact even for awkward floats', () => {
  const from = createCameraState({ target: { x: 0.1, y: 0.2, z: 0.3 }, radius: 0.30000000000000004, azimuth: 2.9, polar: 1.1 });
  const to = createCameraState({ target: { x: 123.456, y: -7, z: 0.1 }, radius: 987.654, azimuth: -2.9, polar: 0.4 });
  assert.deepEqual(interpolateState(from, to, 0), from);
  assert.deepEqual(interpolateState(from, to, 1), to);
  assert.throws(() => interpolateState(from, to, -0.1), RangeError);
  assert.throws(() => interpolateState(from, to, 1.1), RangeError);
  assert.throws(() => interpolateState(from, to, Number.NaN), TypeError);
});

test('wheel zoom about the cursor keeps the anchor screen point fixed', () => {
  const s = createCameraState({ target: { x: 5, y: 0, z: -3 }, radius: 30, azimuth: 0.4, polar: 0.8 });
  const ndc = { x: 0.4, y: 0.3 };
  const anchor = groundAnchor(s, ndc, 1.4);
  const before = screenPointFor(threeCameraFor(s, 1.4), anchor);
  assertNear(before.x, ndc.x, 1e-6); assertNear(before.y, ndc.y, 1e-6);

  const zoomed = zoomAtCursor(s, 1.6, ndc, { aspect: 1.4 });
  assertNear(zoomed.radius, 30 / 1.6);
  const after = screenPointFor(threeCameraFor(zoomed, 1.4), anchor);
  assertNear(after.x, before.x, 1e-5, 'anchor x unchanged by wheel zoom');
  assertNear(after.y, before.y, 1e-5, 'anchor y unchanged by wheel zoom');
});

test('wheel zoom about the cursor stays anchored even when the zoom limit clamps the radius', () => {
  const s = createCameraState({ target: { x: 0, y: 0, z: 0 }, radius: 4, azimuth: 0.2, polar: 0.9 });
  const ndc = { x: -0.5, y: 0.25 };
  const anchor = groundAnchor(s, ndc);
  const zoomed = zoomAtCursor(s, 1e9, ndc);
  assert.equal(zoomed.radius, DEFAULT_LIMITS.minRadius, 'radius stops at the zoom limit');
  const after = screenPointFor(threeCameraFor(zoomed), anchor);
  assertNear(after.x, ndc.x, 1e-4);
  assertNear(after.y, ndc.y, 1e-4);
});

test('wheel zoom at the screen centre leaves the target untouched, and a missed plane falls back to target zoom', () => {
  const s = createCameraState({ target: { x: 5, y: 0, z: -3 }, radius: 30, azimuth: 0.7, polar: 0.75 });
  const centred = zoomAtCursor(s, 1.5, { x: 0, y: 0 });
  assert.deepEqual(centred.target, s.target, 'centre cursor: target is bit-identical');
  assertNear(centred.radius, 20);

  const pos = cameraPosition(s);
  const missed = zoomAtCursor(s, 1.5, { x: 0.3, y: 0.2 }, { planeY: pos.y + 100 });
  assert.deepEqual(missed, zoomBy(s, 1.5), 'plane behind the camera: fall back to zooming about the target');

  assert.throws(() => zoomAtCursor(s, 1.5, { x: Number.NaN, y: 0 }), TypeError);
  assert.throws(() => zoomAtCursor(s, 1.5, { x: 0, y: 0 }, { fov: 180 }), RangeError);
});

test('zoomAtCursor at the exact centre honours an explicit planeY away from the target', () => {
  const s = createCameraState({ target: { x: 0, y: 0, z: 0 }, radius: 20, azimuth: 0, polar: 0.65 });
  const zoomed = zoomAtCursor(s, 2, { x: 0, y: 0 }, { planeY: 10 });
  assertNear(zoomed.radius, 10);
  assertNear(zoomed.target.x, 0);
  assertNear(zoomed.target.y, 5);
  assertNear(zoomed.target.z, 5 * Math.tan(0.65), 1e-9, 'centre zoom preserves the anchor on planeY=10');
  assertNear(zoomed.azimuth, 0);
  assertNear(zoomed.polar, 0.65);

  const samePlane = zoomAtCursor(s, 2, { x: 0, y: 0 }, { planeY: 0 });
  assert.deepEqual(samePlane.target, s.target, 'centre on the target plane: target is bit-identical');
  assertNear(samePlane.radius, 10);
  assert.throws(() => zoomAtCursor(s, 2, { x: 0, y: 0 }, { planeY: Number.NaN }), TypeError);
});

test('factorForWheel turns wheel deltas into zoom factors, lines included', () => {
  assert.ok(factorForWheel(-100) > 1, 'scroll up zooms in');
  assert.ok(factorForWheel(100) < 1, 'scroll down zooms out');
  assert.equal(factorForWheel(0), 1);
  assertNear(factorForWheel(-5, { deltaMode: 1 }), factorForWheel(-80), 1e-12, 'one line notch == 16 px by default');
  assertNear(factorForWheel(-100), Math.exp(100 * 0.0015), 1e-12);
  const s = createCameraState({ radius: 20 });
  const w = wheelZoom(s, -100, { x: 0, y: 0 });
  assertNear(w.radius, s.radius / factorForWheel(-100));
  assert.deepEqual(w.target, s.target);
  assert.throws(() => factorForWheel(Number.NaN), TypeError);
});

test('applyToCamera poses a duck-typed camera and a real PerspectiveCamera', () => {
  const s = createCameraState({
    target: { x: 10, y: 0, z: 20 }, radius: 25, azimuth: Math.PI / 2, polar: Math.PI / 2,
    limits: { minPolar: 0.15, maxPolar: 2.5 },
  });
  const calls = [];
  const fake = {
    position: { set: (x, y, z) => calls.push(['position', x, y, z]) },
    lookAt: (x, y, z) => calls.push(['lookAt', x, y, z]),
    updateProjectionMatrix: () => calls.push(['updateProjectionMatrix']),
    updateMatrixWorld: (force) => calls.push(['updateMatrixWorld', force]),
    near: 0.1, far: 500,
  };
  applyToCamera(s, fake);
  assert.equal(calls[0][0], 'position');
  assertNear(calls[0][1], 35, 1e-9);
  assertNear(calls[0][2], 0, 1e-9);
  assertNear(calls[0][3], 20, 1e-9);
  assert.deepEqual(calls[1], ['lookAt', 10, 0, 20]);
  assert.ok(calls.some((c) => c[0] === 'updateMatrixWorld' && c[1] === true), 'matrix refreshed so picking is not stale');
  assertNear(fake.near, Math.max(0.05, 25 * 0.01), 1e-12);
  assertNear(fake.far, 25 * 20 + 10, 1e-12);
  assert.throws(() => applyToCamera(s, null), TypeError);
  assert.throws(() => applyToCamera(s, {}), TypeError);

  const cam = threeCameraFor(s);
  const expectedPos = cameraPosition(s);
  assertNear(cam.position.x, expectedPos.x, 1e-9);
  assertNear(cam.position.z, expectedPos.z, 1e-9);
  const centre = screenPointFor(cam, s.target);
  assertNear(centre.x, 0, 1e-9); assertNear(centre.y, 0, 1e-9);
});

test('controller discrete moves invalidate exactly one rest frame and report through onMove', () => {
  const clock = createManualClock({ frameMs: 20 });
  const frames = [];
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame, cancelFrame: clock.cancelFrame,
    render: (info) => { frames.push(info.frame); },
  });
  const moves = [];
  const controller = createCameraController(createCameraState({ radius: 20 }), {
    renderLoop: loop, onMove: (state) => moves.push(state),
  });
  controller.panByView({ forward: 5 });
  assert.equal(moves.length, 1, 'onMove fires once per discrete move');
  assert.equal(clock.runUntilIdle(), 1, 'one frame for one discrete move');
  clock.advance(10000);
  assert.equal(clock.runFrame(), 0, 'no frames after the move settles');
  assert.equal(loop.framesRendered, 1);

  // A zoom already at its limit changes nothing, so it must not draw at all.
  controller.zoomBy(1e-9); // radius to maxRadius ... then zooming out further is a no-op
  clock.runUntilIdle();
  const framesAtMax = loop.framesRendered;
  const movesAtMax = moves.length;
  controller.zoomBy(1e-9);
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(loop.framesRendered, framesAtMax, 'a no-op move renders nothing');
  assert.equal(moves.length, movesAtMax, 'a no-op move does not call onMove');
  loop.destroy();
});

test('controller focus renders exactly N rest frames for one focus move, then stops', () => {
  const clock = createManualClock({ frameMs: 20 });
  let controller;
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame, cancelFrame: clock.cancelFrame,
    render: () => { controller.step(); return controller.moving; },
  });
  controller = createCameraController(createCameraState({ radius: 20 }), { renderLoop: loop });
  const rect = { x: 0, y: 0, w: 200, h: 100 };
  const plan = controller.focus(rect, { steps: 12 });
  assert.equal(controller.moving, true);
  assert.equal(clock.runUntilIdle(), 12, 'one focus move = exactly its 12 frames');
  assert.equal(loop.framesRendered, 12);
  assert.equal(controller.moving, false);
  assert.equal(loop.pending, false, 'the loop stopped itself at the end of the move');
  assertStateNear(controller.state, plan.to);
  clock.advance(60000);
  assert.equal(clock.runFrame(), 0, 'at rest after the move: no frames, ever');
  assert.equal(loop.framesRendered, 12);
  loop.destroy();
});

test('a discrete move mid-focus cancels the plan instead of being yanked back', () => {
  const clock = createManualClock({ frameMs: 20 });
  let controller;
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame, cancelFrame: clock.cancelFrame,
    render: () => { controller.step(); return controller.moving; },
  });
  controller = createCameraController(createCameraState({ radius: 20 }), { renderLoop: loop });
  const plan = controller.focus({ x: 500, y: 500, w: 100, h: 100 }, { steps: 20 });
  for (let i = 0; i < 5; i++) clock.runFrame();
  assert.equal(controller.moving, true);
  const midTarget = controller.state.target;
  controller.panByWorld(3, 0);
  assert.equal(controller.moving, false, 'pan cancels the focus plan');
  assert.equal(plan.cancelled, true);
  assertNear(controller.state.target.x, midTarget.x + 3, 1e-9, 'pan starts from the interpolated pose');
  assert.equal(clock.runUntilIdle(), 1, 'only the discrete move frame remains');
  clock.advance(10000);
  assert.equal(clock.runFrame(), 0, 'no further frames chase the cancelled plan');
  loop.destroy();
});

test('controller keys and digit focus use stored regions, including 0 for R10', () => {
  const regions = [{ id: 'R10', x: 900, y: 600, w: 120, h: 90 }];
  const controller = createCameraController(createCameraState(), { regions });
  const r = controller.key('0', { steps: 6 });
  assert.equal(r.handled, true);
  assert.equal(controller.moving, true);
  let guard = 0;
  while (controller.moving && guard++ < 100) controller.step();
  assert.equal(controller.state.target.x, 960);
  assert.equal(controller.state.target.z, 645);
  const ignored = controller.key('q');
  assert.equal(ignored.handled, false);
  assert.throws(() => createCameraController(createCameraState(), { renderLoop: {} }), TypeError);
});

test('real snapshot regions focus exactly on their layout rect centres', () => {
  const laid = layout(snap);
  assert.equal(laid.regions.length, 10);
  const from = createCameraState();
  for (const rect of laid.regions) {
    const plan = planFocus(from, rect, { steps: 5 });
    assert.equal(plan.at(5).target.x, rect.x + rect.w / 2, `${rect.id} centre x`);
    assert.equal(plan.at(5).target.z, rect.y + rect.h / 2, `${rect.id} centre z (rect y)`);
    assert.ok(Number.isFinite(plan.to.radius) && plan.to.radius > 0, `${rect.id} fit radius`);
    assert.deepEqual(plan.at(0), from);
  }
  // And by id, through the controller, for the mixed-case spelling the board uses.
  const controller = createCameraController(from, { regions: laid.regions });
  assert.equal(controller.key('1', { steps: 3 }).handled, true);
  let guard = 0;
  while (controller.moving && guard++ < 100) controller.step();
  const r1 = laid.regions.find((r) => r.id === 'R1');
  assert.equal(controller.state.target.x, r1.x + r1.w / 2);
});

test('picking still agrees with the fast picker after a camera move', () => {
  const positions = layoutForUnits(snap.units);
  const scene = new THREE.Scene();
  scene.add(buildInstancedMesh(positions));
  const fast = makePicker(positions);
  const controller = createCameraController(createCameraState({ radius: 40, azimuth: 0.3, polar: 0.7 }));
  const cam = new THREE.PerspectiveCamera(50, 1.2, 0.1, 10000);

  for (const unit of [positions[0], positions[37], positions[76]]) {
    applyToCamera(controller.state, cam);
    cam.aspect = 1.2;
    cam.updateProjectionMatrix();
    const pt = screenPointFor(cam, unit);
    assert.equal(pick(scene, cam, pt.x, pt.y), fast.pick(cam, pt.x, pt.y), `pickers agree on ${unit.id}`);
    controller.panByView({ forward: 2, right: -1 });
  }
});

test('cancelFocus stops the tween and the rest loop, and an externally cancelled plan settles on step', () => {
  const clock = createManualClock({ frameMs: 20 });
  let controller;
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame, cancelFrame: clock.cancelFrame,
    render: () => { controller.step(); return controller.moving; },
  });
  controller = createCameraController(createCameraState({ radius: 20 }), { renderLoop: loop });
  controller.focus({ x: 500, y: 500, w: 100, h: 100 }, { steps: 20 });
  clock.runFrame(); clock.runFrame();
  assert.equal(loop.framesRendered, 2);
  assert.equal(controller.cancelFocus(), true);
  assert.equal(controller.cancelFocus(), false, 'no tween left to cancel');
  assert.equal(controller.moving, false);
  assert.equal(loop.animating, false);
  assert.equal(clock.runUntilIdle(), 0, 'the pending frame was cancelled with the tween');
  clock.advance(10000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(loop.framesRendered, 2, 'no frames chase a cancelled focus');

  // Cancelling through the exposed plan object must not wedge the loop either:
  // the next step() settles the controller and drops the animating flag.
  controller.focus({ x: 900, y: 900, w: 100, h: 100 }, { steps: 20 });
  clock.runFrame();
  controller.plan.cancel();
  const poseAtCancel = controller.state;
  clock.runUntilIdle();
  assert.equal(controller.moving, false);
  assert.equal(loop.animating, false, 'external cancel settles the loop on the next step');
  assertStateNear(controller.state, poseAtCancel);
  clock.advance(10000);
  assert.equal(clock.runFrame(), 0, 'and stays stopped');
  loop.destroy();
});

test('a per-call wider limit in focus is honoured by every step, not reclamped by the controller', () => {
  const controller = createCameraController(createCameraState({ radius: 20, polar: 0.8 }));
  const goal = { target: { x: 0, y: 0, z: 0 }, radius: 20, azimuth: 0, polar: 2.0 };
  const plan = controller.focus(goal, { steps: 3, limits: { minPolar: 0.15, maxPolar: 2.5 } });
  assert.equal(plan.to.polar, 2.0, 'goal sits under the per-call wider polar limit');
  controller.step(); controller.step(); controller.step();
  assert.equal(controller.state.polar, 2.0, 'final pose keeps the per-call limit, not the controller default maxPolar 1.4');
});

test('controller wrappers orbit, zoom at cursor, wheel, held keys, position and applyTo', () => {
  const controller = createCameraController(createCameraState({ radius: 20, azimuth: 0, polar: 0.65 }));
  assert.equal(controller.limits.maxPolar, DEFAULT_LIMITS.maxPolar);
  controller.orbitBy(0.5, 0.1);
  assertNear(controller.state.azimuth, 0.5);
  assertNear(controller.state.polar, 0.75);
  const pos = controller.position();
  const expected = cameraPosition(controller.state);
  assertNear(pos.x, expected.x); assertNear(pos.y, expected.y); assertNear(pos.z, expected.z);

  const centred = controller.zoomAtCursor(2, { x: 0, y: 0 });
  assertNear(centred.radius, 10);
  const wheeled = controller.wheelZoom(-100, { x: 0, y: 0 });
  assertNear(wheeled.radius, 10 / factorForWheel(-100));
  assert.deepEqual(wheeled.target, centred.target, 'centre wheel zoom leaves the target alone');

  const before = controller.state;
  controller.keys(['w', 'd']);
  const moved = Math.hypot(controller.state.target.x - before.target.x, controller.state.target.z - before.target.z);
  assertNear(moved, before.radius * PAN_STEP_FRACTION, 1e-9, 'diagonal held keys move one step length');

  const cam = new THREE.PerspectiveCamera(50, 1, 0.1, 1000);
  assert.equal(controller.applyTo(cam), cam);
  assertNear(cam.position.x, controller.position().x, 1e-9);
});
