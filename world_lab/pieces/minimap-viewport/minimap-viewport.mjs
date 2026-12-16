// Minimap viewport sync from saved camera presets (row SL-X W-world-g46).
//
// Pure logic: a saved preset's camera ({target, azimuth, polar, radius} in the
// landed camera/scene-presets grammar) projects to a minimap viewport rectangle
// {x, y, w, h} in minimap pixels, and a query rectangle maps back to the nearest
// preset whose viewport matches within a stated tolerance (click-to-jump in the
// minimap). No renderer, no three.js, no DOM: every rule is testable in plain
// node. The projection (world bounds -> minimap pixels) is the landed minimap
// piece's makeProjection/frameToMinimapRect, imported and never re-derived here.
//
// Camera -> world frame (stated derivation): the camera sits on an orbit whose
// height above the ground plane is target.y + radius * cos(polar). The minimap
// viewport is the axis-aligned rectangle centred on the target's ground
// position {target.x, target.z} whose half-extent in world units equals that
// height — the higher the camera, the more of the scene the viewport shows.
// Azimuth rotates the view but does not change its axis-aligned minimap bounds
// (the host applies rotation separately; the minimap draws no rotated frame).
//
// The frame is clamped to the scene bounds (projection.bounds) before it is
// projected, then the pixel rectangle is clamped to the canvas
// [0, width] x [0, height], so extreme cameras never produce NaN or negative
// sizes: they clamp to a scene edge or to an empty edge rect instead.
//
// Distance between two rectangles (for nearest-preset matching) is the distance
// between their centres plus the width/height mismatch, in minimap pixels:
//   hypot(cx1 - cx2, cy1 - cy2) + |w1 - w2| + |h1 - h2|
// nearestPreset returns the nearest preset only when that distance is within
// the stated tolerance (default 8 px); otherwise it returns null and the
// nearest distance — never a guessed preset.

import { frameToMinimapRect } from '../minimap/minimap.mjs';

function finiteNumber(value, name) {
  if (typeof value !== 'number' || !Number.isFinite(value)) {
    throw new TypeError(`${name} must be a finite number`);
  }
  return value;
}

function isPlainObject(v) {
  return v !== null && typeof v === 'object' && !Array.isArray(v);
}

/** Refuse any key of `obj` outside `allowed`, naming the full dotted path. */
function refuseUnknownKeys(obj, allowed, path) {
  for (const k of Object.keys(obj)) {
    if (!allowed.includes(k)) throw new TypeError(`${path ? `${path}.` : ''}${k}: unknown field`);
  }
}

/** A saved preset's camera state: {target: {x, y, z}, azimuth, polar, radius}. */
function readCameraState(camera, name = 'camera') {
  if (!isPlainObject(camera)) throw new TypeError(`${name} must be an object {target, azimuth, polar, radius}`);
  refuseUnknownKeys(camera, ['target', 'azimuth', 'polar', 'radius'], name);
  if (!isPlainObject(camera.target)) throw new TypeError(`${name}.target must be an {x, y, z} point`);
  refuseUnknownKeys(camera.target, ['x', 'y', 'z'], `${name}.target`);
  const radius = finiteNumber(camera.radius, `${name}.radius`);
  if (radius < 0) throw new RangeError(`${name}.radius must be >= 0`);
  return {
    target: {
      x: finiteNumber(camera.target.x, `${name}.target.x`),
      y: finiteNumber(camera.target.y, `${name}.target.y`),
      z: finiteNumber(camera.target.z, `${name}.target.z`),
    },
    azimuth: finiteNumber(camera.azimuth, `${name}.azimuth`),
    polar: finiteNumber(camera.polar, `${name}.polar`),
    radius,
  };
}

/** Default nearest-preset tolerance, in minimap pixels. */
export const DEFAULT_TOLERANCE_PX = 8;

/**
 * The world frame a preset camera sees on the ground plane (stated derivation,
 * unclamped — may extend beyond the scene).
 */
export function cameraFrame(camera) {
  const c = readCameraState(camera);
  // Camera height above the ground plane y = 0; the viewport half-extent equals
  // that height, so a high overview camera shows a wide viewport and a low
  // camera shows a narrow one.
  const height = c.target.y + c.radius * Math.cos(c.polar);
  const extent = Math.max(0, height);
  const cx = c.target.x;
  const cz = c.target.z;
  return {
    minX: cx - extent,
    maxX: cx + extent,
    minZ: cz - extent,
    maxZ: cz + extent,
  };
}

function readBoundsForProjection(bounds, name) {
  if (!isPlainObject(bounds)) throw new TypeError(`${name} must be an object {minX, maxX, minZ, maxZ}`);
  const minX = finiteNumber(bounds.minX, `${name}.minX`);
  const maxX = finiteNumber(bounds.maxX, `${name}.maxX`);
  const minZ = finiteNumber(bounds.minZ, `${name}.minZ`);
  const maxZ = finiteNumber(bounds.maxZ, `${name}.maxZ`);
  if (minX > maxX || minZ > maxZ) throw new RangeError(`${name} minimums must not exceed maximums`);
  return { minX, maxX, minZ, maxZ };
}

/** Validate a projection's numeric fields (the fields makeProjection returns). */
function readProjectionFields(projection, name) {
  const b = readBoundsForProjection(projection.bounds, `${name}.bounds`);
  const width = finiteNumber(projection.width, `${name}.width`);
  const height = finiteNumber(projection.height, `${name}.height`);
  const scale = finiteNumber(projection.scale, `${name}.scale`);
  if (!(scale > 0)) throw new RangeError(`${name}.scale must be > 0`);
  if (!(width > 0)) throw new RangeError(`${name}.width must be > 0`);
  if (!(height > 0)) throw new RangeError(`${name}.height must be > 0`);
  const offsetX = finiteNumber(projection.offsetX, `${name}.offsetX`);
  const offsetY = finiteNumber(projection.offsetY, `${name}.offsetY`);
  return { bounds: b, width, height, scale, offsetX, offsetY };
}

function readPixelRect(rect, name = 'rect') {
  if (!isPlainObject(rect)) throw new TypeError(`${name} must be an object {x, y, w, h}`);
  refuseUnknownKeys(rect, ['x', 'y', 'w', 'h'], name);
  const w = finiteNumber(rect.w, `${name}.w`);
  const h = finiteNumber(rect.h, `${name}.h`);
  if (w < 0) throw new RangeError(`${name}.w must be >= 0`);
  if (h < 0) throw new RangeError(`${name}.h must be >= 0`);
  return {
    x: finiteNumber(rect.x, `${name}.x`),
    y: finiteNumber(rect.y, `${name}.y`),
    w,
    h,
  };
}

/**
 * Project a preset's camera to a minimap pixel rectangle clamped to the scene
 * bounds and then to the canvas [0, width] x [0, height]. With `{clamp: false}`
 * (default true) the raw projected rectangle is returned instead.
 */
export function cameraToMinimapRect(camera, projection, options = {}) {
  if (!isPlainObject(options)) throw new TypeError('options must be an object {clamp?}');
  refuseUnknownKeys(options, ['clamp'], 'options');
  let clamp = true;
  if (options.clamp !== undefined) {
    if (typeof options.clamp !== 'boolean') throw new TypeError('clamp must be a boolean');
    clamp = options.clamp;
  }
  const p = readProjectionFields(projection, 'projection');

  let frame = cameraFrame(camera);
  if (clamp) {
    // Clamp to the scene bounds first: a preset looking off-world never claims
    // to show ground outside the scene.
    frame = {
      minX: Math.min(Math.max(frame.minX, p.bounds.minX), p.bounds.maxX),
      maxX: Math.min(Math.max(frame.maxX, p.bounds.minX), p.bounds.maxX),
      minZ: Math.min(Math.max(frame.minZ, p.bounds.minZ), p.bounds.maxZ),
      maxZ: Math.min(Math.max(frame.maxZ, p.bounds.minZ), p.bounds.maxZ),
    };
  }
  const { x, y, w, h } = frameToMinimapRect(p, frame);
  if (!clamp) return { x, y, w, h }; // raw: may be negative or outside the canvas
  // Final pixel guard: floating point can place a frame a hair outside the
  // canvas; clamp so the rect is always inside, never negative.
  const cx = Math.min(Math.max(x, 0), p.width);
  const cy = Math.min(Math.max(y, 0), p.height);
  return {
    x: cx,
    y: cy,
    w: Math.max(0, Math.min(w, p.width - cx)),
    h: Math.max(0, Math.min(h, p.height - cy)),
  };
}

/** Distance between two minimap rectangles in pixels. */
export function rectDistance(a, b) {
  const ra = readPixelRect(a, 'a');
  const rb = readPixelRect(b, 'b');
  const cxA = ra.x + ra.w / 2;
  const cyA = ra.y + ra.h / 2;
  const cxB = rb.x + rb.w / 2;
  const cyB = rb.y + rb.h / 2;
  return Math.hypot(cxA - cxB, cyA - cyB) + Math.abs(ra.w - rb.w) + Math.abs(ra.h - rb.h);
}

/**
 * The preset whose viewport rectangle is nearest to `queryRect`, only when it
 * is within `tolerancePx` pixels (default DEFAULT_TOLERANCE_PX). Each entry is
 * `{name?, camera}` (projected through the projection) or `{rect}` (used as-is,
 * already in minimap pixel space). Returns `{preset, distance, rect}`; when no
 * preset is within tolerance, `preset` is null and `distance` is the nearest
 * distance — never a guessed preset.
 */
export function nearestPreset(queryRect, presets, options = {}) {
  const q = readPixelRect(queryRect, 'queryRect');
  if (!Array.isArray(presets)) throw new TypeError('presets must be an array of {name?, camera} or {rect} entries');
  if (!isPlainObject(options)) throw new TypeError('options must be an object {projection, tolerancePx?}');
  refuseUnknownKeys(options, ['projection', 'tolerancePx'], 'options');
  if (options.projection === undefined) throw new TypeError('options.projection is required (a makeProjection result)');
  let tolerance = DEFAULT_TOLERANCE_PX;
  if (options.tolerancePx !== undefined) {
    tolerance = finiteNumber(options.tolerancePx, 'options.tolerancePx');
    if (tolerance < 0) throw new RangeError('options.tolerancePx must be >= 0');
  }
  const p = readProjectionFields(options.projection, 'options.projection');
  const projection = { bounds: p.bounds, width: p.width, height: p.height, scale: p.scale, offsetX: p.offsetX, offsetY: p.offsetY };

  let best = null;
  let bestDistance = Infinity;
  let bestRect = null;
  for (let i = 0; i < presets.length; i += 1) {
    const entry = presets[i];
    let rect;
    if (entry && isPlainObject(entry) && 'rect' in entry) {
      rect = readPixelRect(entry.rect, `presets[${i}].rect`);
    } else if (entry && isPlainObject(entry)) {
      rect = cameraToMinimapRect(entry.camera, projection, { clamp: true });
    } else {
      throw new TypeError(`presets[${i}] must be an object {name?, camera} or {rect}`);
    }
    const d = rectDistance(q, rect);
    if (best === null || d < bestDistance) {
      best = entry;
      bestDistance = d;
      bestRect = rect;
    }
  }

  return {
    preset: best === null || bestDistance > tolerance ? null : best,
    distance: best === null ? null : bestDistance,
    rect: bestRect,
  };
}
