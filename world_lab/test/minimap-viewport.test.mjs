import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  makeProjection,
  frameToMinimapRect,
} from '../pieces/minimap/minimap.mjs';
import {
  cameraFrame,
  cameraToMinimapRect,
  rectDistance,
  nearestPreset,
  DEFAULT_TOLERANCE_PX,
} from '../pieces/minimap-viewport/minimap-viewport.mjs';

// Hand-computed fixture: bounds 20 x 20 world units, canvas 200 x 100 px,
// padding 10 px -> usable 180 x 80, uniform scale 4 px/unit,
// offsets (200 - 20*4)/2 = 60 and (100 - 20*4)/2 = 10.
const BOUNDS = { minX: -10, maxX: 10, minZ: -5, maxZ: 15 };
const SIZE = { width: 200, height: 100 };
const projection = makeProjection(BOUNDS, SIZE, { padding: 10 });
const near = (a, b, eps = 1e-9) => Math.abs(a - b) <= eps;

const CAM = {
  target: { x: 0, y: 5, z: 0 },
  azimuth: 0,
  polar: 0,
  radius: 10, // height above ground = 5 + 10*1 = 15 -> half-extent 15
};

// --- cameraFrame: the stated derivation -------------------------------------

test('cameraFrame is centred on the target with half-extent target.y + radius*cos(polar)', () => {
  // height = 5 + 10*cos(0) = 15 -> frame [-15, 15] x [-15, 15] around (0, 0).
  assert.deepEqual(cameraFrame(CAM), { minX: -15, maxX: 15, minZ: -15, maxZ: 15 });
  // polar = pi/3, cos = 0.5, radius 20 -> height = 5 + 10 = 15; azimuth changes nothing.
  const frame = cameraFrame({ ...CAM, azimuth: 2.5, polar: Math.PI / 3, radius: 20 });
  assert.ok(near(frame.minX, -15) && near(frame.maxX, 15) && near(frame.minZ, -15) && near(frame.maxZ, 15));
  // Offset target shifts the frame; polar 0, radius 4, target.y -2 -> height 2.
  assert.deepEqual(cameraFrame({
    target: { x: 3, y: -2, z: 7 }, azimuth: 0, polar: 0, radius: 4,
  }), { minX: 1, maxX: 5, minZ: 5, maxZ: 9 });
  // Below-ground pose: height negative -> extent 0, degenerate point frame.
  assert.deepEqual(cameraFrame({ target: { x: 0, y: -10, z: 0 }, azimuth: 0, polar: 0, radius: 1 }),
    { minX: 0, maxX: 0, minZ: 0, maxZ: 0 });
});

test('cameraFrame refuses bad cameras', () => {
  assert.throws(() => cameraFrame(null), TypeError);
  assert.throws(() => cameraFrame({ target: { x: 0, y: 0, z: 0 }, azimuth: 0, polar: 0 }), TypeError);
  assert.throws(() => cameraFrame({ target: { x: 0, y: 0, z: 0 }, azimuth: 0, polar: 0, radius: -1 }), RangeError);
  assert.throws(() => cameraFrame({ target: { x: 0, y: 0 }, azimuth: 0, polar: 0, radius: 1 }), TypeError);
  assert.throws(() => cameraFrame({ target: { x: Number.NaN, y: 0, z: 0 }, azimuth: 0, polar: 0, radius: 1 }), TypeError);
});

// --- cameraToMinimapRect: pure projection cross-checked against minimap -----

test('cameraToMinimapRect matches frameToMinimapRect of cameraFrame for the same camera', () => {
  // CAM's frame [-15, 15] x [-15, 15] clamps to the scene bounds [-10, 10] x [-5, 15]
  // -> {x:60, y:10, w:80, h:80}, i.e. the whole mapped scene.
  const rect = cameraToMinimapRect(CAM, projection);
  assert.deepEqual(rect, { x: 60, y: 10, w: 80, h: 80 });
  assert.deepEqual(rect, frameToMinimapRect(projection, BOUNDS));
  // clamp:false returns the raw projected rectangle, unclamped (may be
  // negative or outside the canvas).
  const raw = cameraToMinimapRect(CAM, projection, { clamp: false });
  assert.deepEqual(raw, { x: 40, y: -30, w: 120, h: 120 });
  assert.deepEqual(raw, frameToMinimapRect(projection, cameraFrame(CAM)));
});

test('cameraToMinimapRect clamps extreme cameras to scene bounds and canvas', () => {
  // Looking far off-world: clamps to the scene bounds, inside the canvas.
  const extreme = cameraToMinimapRect({
    target: { x: 1000, y: 0, z: 1000 }, azimuth: 0, polar: 0, radius: 10000,
  }, projection);
  assert.deepEqual(extreme, { x: 60, y: 10, w: 80, h: 80 }); // the whole mapped scene
  assert.ok(extreme.x >= 0 && extreme.y >= 0 && extreme.x + extreme.w <= SIZE.width
    && extreme.y + extreme.h <= SIZE.height);
  // Entirely off one edge collapses to an empty edge rect, never negative.
  const offEdge = cameraToMinimapRect({
    target: { x: 1000, y: 0, z: 0 }, azimuth: 0, polar: 0, radius: 1,
  }, projection);
  assert.equal(offEdge.w, 0);
  assert.equal(offEdge.x, 140);
  assert.equal(offEdge.h, 8);
  // A huge camera clamps to a scene edge: [0, 2e300] x [0, 2e300] clamps to
  // x [0, 10] and z [0, 15] -> a finite edge rect inside the canvas, never NaN.
  const huge = cameraToMinimapRect({
    target: { x: 1e300, y: 0, z: 1e300 }, azimuth: 0, polar: 0, radius: 1e300,
  }, projection);
  assert.deepEqual(huge, { x: 100, y: 30, w: 40, h: 60 });
  assert.ok([huge.x, huge.y, huge.w, huge.h].every(Number.isFinite));
});

test('cameraToMinimapRect refuses bad inputs', () => {
  assert.throws(() => cameraToMinimapRect(null, projection), TypeError);
  assert.throws(() => cameraToMinimapRect(CAM, null), TypeError);
  assert.throws(() => cameraToMinimapRect({ ...CAM, radius: -1 }, projection), RangeError);
  assert.throws(() => cameraToMinimapRect(CAM, projection, { clamp: 'yes' }), TypeError);
  assert.throws(() => cameraToMinimapRect(CAM, projection, { unknown: 1 }), TypeError);
});

// --- rectDistance -----------------------------------------------------------

test('rectDistance is symmetric, zero on identical rects, positive otherwise', () => {
  const a = { x: 10, y: 20, w: 40, h: 30 };
  const b = { x: 30, y: 40, w: 40, h: 30 }; // centres differ by (20, 20)
  assert.equal(rectDistance(a, a), 0);
  assert.equal(rectDistance(a, b), rectDistance(b, a));
  assert.ok(near(rectDistance(a, b), Math.hypot(20, 20)), String(rectDistance(a, b))); // centres differ by (20, 20), sizes equal
  assert.ok(rectDistance(a, b) > 0);
  const bigger = { x: 10, y: 20, w: 50, h: 30 };
  assert.equal(rectDistance(a, bigger), rectDistance(bigger, a));
  assert.ok(rectDistance(a, bigger) > 0);
});

test('rectDistance refuses bad rects', () => {
  assert.throws(() => rectDistance(null, { x: 0, y: 0, w: 1, h: 1 }), TypeError);
  assert.throws(() => rectDistance({ x: 0, y: 0, w: -1, h: 1 }, { x: 0, y: 0, w: 1, h: 1 }), RangeError);
});

// --- nearestPreset ----------------------------------------------------------

const presets = [
  { name: 'regional-overview', camera: { target: { x: 0, y: 0, z: 0 }, azimuth: 0, polar: 0, radius: 10 } },
  { name: 'east-flank', camera: { target: { x: 8, y: 0, z: 0 }, azimuth: 0, polar: 0, radius: 4 } },
  { name: 'precomputed', rect: { x: 150, y: 70, w: 20, h: 20 } },
];

test('nearestPreset returns the preset with an identical rect at distance 0', () => {
  const rectA = cameraToMinimapRect(presets[0].camera, projection);
  const found = nearestPreset(rectA, presets, { projection });
  assert.equal(found.preset, presets[0]);
  assert.equal(found.distance, 0);
  assert.deepEqual(found.rect, rectA);
});

test('nearestPreset returns null plus the nearest distance outside tolerance', () => {
  const far = { x: -500, y: -500, w: 4, h: 4 };
  const found = nearestPreset(far, presets, { projection });
  assert.equal(found.preset, null);
  assert.ok(found.distance > DEFAULT_TOLERANCE_PX);
  assert.ok(found.rect !== null);
  assert.ok([found.rect.x, found.rect.y, found.rect.w, found.rect.h].every(Number.isFinite));
});

test('nearestPreset respects the stated tolerance boundary', () => {
  const rectA = cameraToMinimapRect(presets[0].camera, projection);
  // Nudge the query rect exactly DEFAULT_TOLERANCE_PX away: still within.
  const atLimit = { ...rectA, x: rectA.x + DEFAULT_TOLERANCE_PX };
  const inLimit = nearestPreset(atLimit, presets, { projection, tolerancePx: DEFAULT_TOLERANCE_PX });
  assert.equal(inLimit.preset, presets[0]);
  assert.equal(inLimit.distance, DEFAULT_TOLERANCE_PX);
  // One pixel further: outside.
  const out = { ...rectA, x: rectA.x + DEFAULT_TOLERANCE_PX + 1 };
  const outside = nearestPreset(out, presets, { projection, tolerancePx: DEFAULT_TOLERANCE_PX });
  assert.equal(outside.preset, null);
  assert.ok(outside.distance > DEFAULT_TOLERANCE_PX);
  // A tolerance of 0 only matches an identical rect.
  const exact = nearestPreset(rectA, presets, { projection, tolerancePx: 0 });
  assert.equal(exact.preset, presets[0]);
});

test('nearestPreset ties resolve to array order and precomputed rect entries work', () => {
  const shared = { x: 0, y: 0, w: 10, h: 10 };
  const tied = [
    { name: 'first', rect: shared },
    { name: 'second', rect: shared },
  ];
  assert.equal(nearestPreset(shared, tied, { projection }).preset, tied[0]);
  const byRect = nearestPreset({ x: 150, y: 70, w: 20, h: 20 }, presets, { projection });
  assert.equal(byRect.preset, presets[2]);
  assert.equal(byRect.distance, 0);
});

test('nearestPreset round-trips planted presets within tolerance', () => {
  const planted = [
    { name: 'alpha', camera: { target: { x: -6, y: 0, z: -2 }, azimuth: 0, polar: 0, radius: 5 } },
    { name: 'beta', camera: { target: { x: 6, y: 0, z: 10 }, azimuth: 1, polar: 0.7, radius: 12 } },
  ];
  for (const p of planted) {
    const rect = cameraToMinimapRect(p.camera, projection);
    const found = nearestPreset(rect, planted, { projection });
    assert.equal(found.preset, p, `${p.name} round-trips`);
    assert.equal(found.distance, 0);
    assert.deepEqual(found.rect, rect);
  }
});

test('nearestPreset is deterministic across repeated calls', () => {
  const rect = cameraToMinimapRect(presets[1].camera, projection);
  const first = nearestPreset(rect, presets, { projection });
  const second = nearestPreset(rect, presets, { projection });
  assert.deepEqual(first, second);
  assert.equal(first.preset, presets[1]);
});

test('nearestPreset refuses bad inputs', () => {
  assert.throws(() => nearestPreset(null, presets, { projection }), TypeError);
  assert.throws(() => nearestPreset({ x: 0, y: 0, w: 1, h: 1 }, 'nope', { projection }), TypeError);
  assert.throws(() => nearestPreset({ x: 0, y: 0, w: 1, h: 1 }, presets, {}), TypeError);
  assert.throws(() => nearestPreset({ x: 0, y: 0, w: 1, h: 1 }, presets, { projection, tolerancePx: -1 }), RangeError);
  assert.throws(() => nearestPreset({ x: 0, y: 0, w: 1, h: 1 }, [{ name: 'nope' }], { projection }), TypeError);
  assert.throws(() => nearestPreset({ x: 0, y: 0, w: -1, h: 1 }, presets, { projection }), RangeError);
  // An entry whose camera is invalid is refused, naming the field.
  assert.throws(() => nearestPreset({ x: 0, y: 0, w: 1, h: 1 },
    [{ name: 'bad', camera: { target: { x: 0, y: 0, z: 0 }, azimuth: 0, polar: 0, radius: -3 } }],
    { projection }), RangeError);
});

test('nearestPreset with an empty preset list returns null and null distance', () => {
  const found = nearestPreset({ x: 0, y: 0, w: 1, h: 1 }, [], { projection });
  assert.equal(found.preset, null);
  assert.equal(found.distance, null);
  assert.equal(found.rect, null);
});
