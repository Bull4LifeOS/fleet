// Camera steering for the world: pure spherical-orbit math, no three.js, no DOM.
//
// The camera state is a target point plus a spherical orbit around it
// ({ target, azimuth, polar, radius }): the camera sits at
// target + radius * (sin(polar)*sin(azimuth), cos(polar), sin(polar)*cos(azimuth)).
// Azimuth 0 puts the camera at +z of the target looking toward -z; polar is measured from
// straight overhead, so a strategy-game view is a small polar and the horizon is pi/2.
// Every operation returns a NEW frozen state and never mutates its input, so a pose can be
// handed to a renderer, a picker, or the rest loop without aliasing surprises.
//
// This module imports nothing. The three.js-facing half is applyToCamera(state, camera),
// which takes a camera object passed in (duck-typed: position.set, lookAt,
// updateMatrixWorld) exactly the way picking duck-types cameras. Rendering is not owned
// here at all: createCameraController calls invalidate() on a rest loop for a discrete
// move and setAnimating(true/false) around a focus tween, so at rest the loop draws
// nothing and the end of a move stops its frames.
//
// Region geometry is not in the feed (the contract carries ids only), so focus accepts a
// layout rect {x, y, w, h} and maps it to the ground plane as centre (x + w/2, y + h/2)
// in (x, z) — layout rects are the source of rects today. A resolved pose
// {target, radius}, explicit bounds {minX, maxX, minZ, maxZ}, or a region id plus a
// regions collection (array, Map, or plain object) are accepted too.

/** Default orbit limits. Polar stays off overhead (lookAt degenerates there) and off/under the horizon. */
export const DEFAULT_LIMITS = Object.freeze({
  minRadius: 1,
  maxRadius: 10000,
  minPolar: 0.15,
  maxPolar: 1.4,
  bounds: null,
});
export const DEFAULT_AZIMUTH = 0;
export const DEFAULT_POLAR = 0.65;
export const DEFAULT_RADIUS = 20;
/** Steps in a focus tween when the caller does not pick a count (~0.5 s at 60 fps). */
export const DEFAULT_FOCUS_STEPS = 30;
/** Keyboard zoom: one press multiplies the zoom by this factor. */
export const KEY_ZOOM_FACTOR = 1.25;
/** Keyboard pan step, as a fraction of the orbit radius, so panning feels even at any zoom. */
export const PAN_STEP_FRACTION = 0.12;
/** Digit keys to region ids: 1-9 are R1-R9 and 0 is R10. */
export const REGION_KEYS = Object.freeze({
  1: 'R1', 2: 'R2', 3: 'R3', 4: 'R4', 5: 'R5', 6: 'R6', 7: 'R7', 8: 'R8', 9: 'R9', 0: 'R10',
});

const TWO_PI = Math.PI * 2;

// --- validation helpers (same idiom as picking: TypeError for type, RangeError for range) -----

function finiteNumber(value, name) {
  if (typeof value !== 'number' || !Number.isFinite(value)) {
    throw new TypeError(`${name} must be a finite number`);
  }
  return value;
}

function positiveNumber(value, name) {
  finiteNumber(value, name);
  if (value <= 0) throw new RangeError(`${name} must be > 0`);
  return value;
}

/** A {x, y, z} point with every coordinate required, so a half-geocoded target is refused. */
function parseTarget(target, name = 'target') {
  if (!target || typeof target !== 'object') throw new TypeError(`${name} must be an {x, y, z} point`);
  return {
    x: finiteNumber(target.x, `${name}.x`),
    y: finiteNumber(target.y, `${name}.y`),
    z: finiteNumber(target.z, `${name}.z`),
  };
}

/** Validate and copy a camera state. Copying is what keeps callers' objects unaliased. */
function parseState(state, name = 'state') {
  if (!state || typeof state !== 'object') throw new TypeError(`${name} must be a camera state object`);
  return {
    target: parseTarget(state.target, `${name}.target`),
    azimuth: finiteNumber(state.azimuth, `${name}.azimuth`),
    polar: finiteNumber(state.polar, `${name}.polar`),
    radius: finiteNumber(state.radius, `${name}.radius`),
  };
}

function freezeState(state) {
  return Object.freeze({
    target: Object.freeze({ ...state.target }),
    azimuth: state.azimuth,
    polar: state.polar,
    radius: state.radius,
  });
}

/**
 * Wrap an angle to [-pi, pi). Values already in range come back bit-identical (the common
 * case), so clamped poses deep-equal the poses callers handed in.
 */
function wrapAzimuth(a) {
  if (a >= -Math.PI && a < Math.PI) return a;
  let w = (a + Math.PI) % TWO_PI;
  if (w < 0) w += TWO_PI;
  return w - Math.PI;
}

/** The signed shortest arc from one azimuth to another, in [-pi, pi) (the antipode reads as -pi). */
function azimuthDelta(from, to) {
  return wrapAzimuth(to - from);
}

const clampValue = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

/**
 * Validate limits into a frozen record: {minRadius, maxRadius, minPolar, maxPolar, bounds}.
 * `bounds` is null (unbounded target) or {minX, maxX, minZ, maxZ} with every side required —
 * a half-specified bound would silently let the target escape on the unspecified axis.
 */
export function normalizeLimits(limits) {
  if (limits === undefined || limits === null) {
    return Object.freeze({ ...DEFAULT_LIMITS, bounds: null });
  }
  if (typeof limits !== 'object') throw new TypeError('limits must be an object');
  const minRadius = limits.minRadius === undefined ? DEFAULT_LIMITS.minRadius : positiveNumber(limits.minRadius, 'limits.minRadius');
  const maxRadius = limits.maxRadius === undefined ? DEFAULT_LIMITS.maxRadius : positiveNumber(limits.maxRadius, 'limits.maxRadius');
  if (minRadius >= maxRadius) throw new RangeError('limits.minRadius must be < limits.maxRadius');
  const minPolar = limits.minPolar === undefined ? DEFAULT_LIMITS.minPolar : finiteNumber(limits.minPolar, 'limits.minPolar');
  const maxPolar = limits.maxPolar === undefined ? DEFAULT_LIMITS.maxPolar : finiteNumber(limits.maxPolar, 'limits.maxPolar');
  if (minPolar <= 0 || minPolar >= Math.PI) throw new RangeError('limits.minPolar must be between 0 and pi');
  if (maxPolar <= minPolar || maxPolar >= Math.PI) throw new RangeError('limits.maxPolar must be > limits.minPolar and < pi');
  let bounds = null;
  if (limits.bounds !== undefined && limits.bounds !== null) {
    const b = limits.bounds;
    if (typeof b !== 'object') throw new TypeError('limits.bounds must be an object {minX, maxX, minZ, maxZ}');
    const minX = finiteNumber(b.minX, 'limits.bounds.minX');
    const maxX = finiteNumber(b.maxX, 'limits.bounds.maxX');
    const minZ = finiteNumber(b.minZ, 'limits.bounds.minZ');
    const maxZ = finiteNumber(b.maxZ, 'limits.bounds.maxZ');
    if (minX >= maxX) throw new RangeError('limits.bounds.minX must be < limits.bounds.maxX');
    if (minZ >= maxZ) throw new RangeError('limits.bounds.minZ must be < limits.bounds.maxZ');
    bounds = Object.freeze({ minX, maxX, minZ, maxZ });
  }
  return Object.freeze({ minRadius, maxRadius, minPolar, maxPolar, bounds });
}

/** The limits an options object carries: `{limits}` when present, else the argument itself. */
function limitsFrom(optionsOrLimits) {
  if (optionsOrLimits && typeof optionsOrLimits === 'object' && 'limits' in optionsOrLimits) {
    return optionsOrLimits.limits;
  }
  return optionsOrLimits;
}

// --- state construction and clamping -----------------------------------------------------------

/** A frozen copy of a state with its azimuth wrapped; numbers otherwise preserved exactly. */
export function cloneState(state) {
  const s = parseState(state);
  return freezeState({ ...s, azimuth: wrapAzimuth(s.azimuth) });
}

/**
 * A clamped frozen copy of a state: azimuth wrapped to [-pi, pi), polar and radius clamped
 * to the limits, and the target clamped into bounds when bounds are given. Every operation
 * in this module funnels its result through here, so no pose can sit outside its limits.
 * The second argument may be a limits object or an options object carrying one.
 */
export function clampState(state, limitsOrOptions) {
  const limits = normalizeLimits(limitsFrom(limitsOrOptions));
  const s = parseState(state);
  const b = limits.bounds;
  return freezeState({
    target: {
      x: b ? clampValue(s.target.x, b.minX, b.maxX) : s.target.x,
      y: s.target.y,
      z: b ? clampValue(s.target.z, b.minZ, b.maxZ) : s.target.z,
    },
    azimuth: wrapAzimuth(s.azimuth),
    polar: clampValue(s.polar, limits.minPolar, limits.maxPolar),
    radius: clampValue(s.radius, limits.minRadius, limits.maxRadius),
  });
}

/**
 * Build a state from {target, azimuth, polar, radius, limits}, with strategy-view defaults
 * (target origin, azimuth 0, polar 0.65, radius 20), clamped to the limits.
 */
export function createCameraState(options = {}) {
  const opts = options ?? {};
  if (typeof opts !== 'object') throw new TypeError('createCameraState: options must be an object');
  const limits = normalizeLimits(opts.limits);
  return clampState({
    target: opts.target === undefined ? { x: 0, y: 0, z: 0 } : parseTarget(opts.target),
    azimuth: opts.azimuth === undefined ? DEFAULT_AZIMUTH : finiteNumber(opts.azimuth, 'azimuth'),
    polar: opts.polar === undefined ? DEFAULT_POLAR : finiteNumber(opts.polar, 'polar'),
    radius: opts.radius === undefined ? DEFAULT_RADIUS : finiteNumber(opts.radius, 'radius'),
  }, limits);
}

/** The world position of the camera for a state: target plus the orbit offset. */
export function cameraPosition(state) {
  const s = parseState(state);
  const sinPolar = Math.sin(s.polar);
  return {
    x: s.target.x + s.radius * sinPolar * Math.sin(s.azimuth),
    y: s.target.y + s.radius * Math.cos(s.polar),
    z: s.target.z + s.radius * sinPolar * Math.cos(s.azimuth),
  };
}

// --- pan, orbit, zoom --------------------------------------------------------------------------

/**
 * Pan in world axes: move the target by (dx, dz) on the ground plane. The camera follows
 * because its position is derived from the target; azimuth/polar/radius are unchanged.
 */
export function panByWorld(state, dx, dz, options = {}) {
  finiteNumber(dx, 'dx');
  finiteNumber(dz, 'dz');
  const s = parseState(state);
  return clampState({ ...s, target: { ...s.target, x: s.target.x + dx, z: s.target.z + dz } }, options);
}

/**
 * Pan relative to the view: `forward` steps away from the camera along its ground-plane
 * heading (W), `right` steps along screen-right (D). At azimuth 0 (camera at +z looking
 * toward -z) forward is -z and right is +x; rotating the azimuth rotates both with it.
 */
export function panByView(state, { forward = 0, right = 0 } = {}, options = {}) {
  finiteNumber(forward, 'forward');
  finiteNumber(right, 'right');
  const s = parseState(state);
  const sinA = Math.sin(s.azimuth);
  const cosA = Math.cos(s.azimuth);
  // Ground-plane heading away from the camera, and screen-right perpendicular to it.
  const dx = right * cosA - forward * sinA;
  const dz = -right * sinA - forward * cosA;
  return clampState({ ...s, target: { ...s.target, x: s.target.x + dx, z: s.target.z + dz } }, options);
}

/**
 * Orbit by delta azimuth/polar radians. Azimuth wraps through +-pi (there is no wall at
 * the seam); polar hard-clamps to the orbit limits so the camera can never go overhead-
 * degenerate or under the ground.
 */
export function orbitBy(state, dAzimuth, dPolar, options = {}) {
  finiteNumber(dAzimuth, 'dAzimuth');
  finiteNumber(dPolar, 'dPolar');
  const s = parseState(state);
  return clampState({ ...s, azimuth: s.azimuth + dAzimuth, polar: s.polar + dPolar }, options);
}

/**
 * Zoom by a multiplicative factor: factor > 1 zooms in (radius / factor), factor < 1 out.
 * The radius clamps to the zoom limits, so repeated zooming stops instead of overshooting.
 */
export function zoomBy(state, factor, options = {}) {
  positiveNumber(factor, 'factor');
  const s = parseState(state);
  return clampState({ ...s, radius: s.radius / factor }, options);
}

/**
 * Fit distance for a bounding-sphere radius, the picking cameraFor formula: the sphere
 * must fit the tighter of the vertical/horizontal half-FOVs, with a margin.
 */
export function fitRadius(boundingRadius, { fov = 50, aspect = 1, margin = 1.15 } = {}) {
  finiteNumber(boundingRadius, 'boundingRadius');
  if (boundingRadius < 0) throw new RangeError('boundingRadius must be >= 0');
  finiteNumber(fov, 'fov');
  if (fov <= 0 || fov >= 180) throw new RangeError('fov must be between 0 and 180 degrees');
  positiveNumber(aspect, 'aspect');
  positiveNumber(margin, 'margin');
  const halfV = (fov * Math.PI) / 360;
  const halfH = Math.atan(Math.tan(halfV) * aspect);
  return (boundingRadius / Math.sin(Math.min(halfV, halfH))) * margin;
}

const addScaled = (a, b, k) => ({ x: a.x + b.x * k, y: a.y + b.y * k, z: a.z + b.z * k });
const cross = (a, b) => ({
  x: a.y * b.z - a.z * b.y,
  y: a.z * b.x - a.x * b.z,
  z: a.x * b.y - a.y * b.x,
});
function normalizeVec(v, name) {
  const len = Math.hypot(v.x, v.y, v.z);
  if (!(len > 0) || !Number.isFinite(len)) throw new TypeError(`${name} must be a non-zero finite vector`);
  return { x: v.x / len, y: v.y / len, z: v.z / len };
}

/**
 * Zoom by `factor` about a cursor point (`ndc`, x/y in [-1, 1], y up — picking's screen
 * convention). The ground-plane point under the cursor stays under the cursor: the target
 * moves toward/away from that anchor by the same ratio the radius changes, using the
 * CLAMPED radius ratio, so hitting a zoom limit does not break the anchor. At the exact
 * centre on the target's own plane (the default) the anchor is the target itself and the
 * target is returned bit-identical; an explicit planeY away from the target still anchors
 * on that plane. If the cursor ray misses the plane (parallel, or the plane is behind
 * the camera), the zoom falls back to zooming about the target. Target bounds, when set,
 * clamp last and can break the anchor — there is no pose that both keeps the anchor and
 * leaves the bounds.
 * Options: {fov = 50, aspect = 1, planeY = target.y, limits}.
 */
export function zoomAtCursor(state, factor, ndc, options = {}) {
  positiveNumber(factor, 'factor');
  if (!ndc || typeof ndc !== 'object') throw new TypeError('ndc must be an {x, y} screen point');
  finiteNumber(ndc.x, 'ndc.x');
  finiteNumber(ndc.y, 'ndc.y');
  const fov = options.fov === undefined ? 50 : finiteNumber(options.fov, 'fov');
  if (options.fov !== undefined && (fov <= 0 || fov >= 180)) throw new RangeError('fov must be between 0 and 180 degrees');
  const aspect = options.aspect === undefined ? 1 : positiveNumber(options.aspect, 'aspect');
  const limits = normalizeLimits(limitsFrom(options));
  const base = clampState(state, limits);
  const planeY = options.planeY === undefined ? base.target.y : finiteNumber(options.planeY, 'planeY');
  if (ndc.x === 0 && ndc.y === 0 && planeY === base.target.y) return zoomBy(base, factor, { limits });
  const pos = cameraPosition(base);
  const backward = {
    x: Math.sin(base.polar) * Math.sin(base.azimuth),
    y: Math.cos(base.polar),
    z: Math.sin(base.polar) * Math.cos(base.azimuth),
  };
  const forward = { x: -backward.x, y: -backward.y, z: -backward.z };
  // Screen-right and true-up from the orbit basis (world up (0,1,0) is safe: polar is
  // clamped away from overhead, so the cross product never degenerates).
  const right = normalizeVec(cross({ x: 0, y: 1, z: 0 }, backward), 'right');
  const up = cross(backward, right);
  const tanV = Math.tan((fov * Math.PI) / 360);
  const dir = normalizeVec(
    addScaled(addScaled(forward, right, ndc.x * tanV * aspect), up, ndc.y * tanV),
    'cursor ray direction',
  );
  if (Math.abs(dir.y) < 1e-12) return zoomBy(base, factor, { limits });
  const t = (planeY - pos.y) / dir.y;
  if (!(t > 0)) return zoomBy(base, factor, { limits });
  const anchor = addScaled(pos, dir, t);

  const clampedRadius = clampValue(base.radius / factor, limits.minRadius, limits.maxRadius);
  const k = clampedRadius / base.radius;
  const target = {
    x: anchor.x + (base.target.x - anchor.x) * k,
    y: anchor.y + (base.target.y - anchor.y) * k,
    z: anchor.z + (base.target.z - anchor.z) * k,
  };
  return clampState({ target, azimuth: base.azimuth, polar: base.polar, radius: clampedRadius }, limits);
}

/**
 * The zoom factor for one wheel event: exp(-delta * zoomSpeed) after normalizing the
 * delta by its DOM mode (0 = pixels, 1 = lines, 2 = pages), so a trackpad's many small
 * deltas and a wheel's few large ones zoom at the same rate. Scroll up (negative
 * deltaY) zooms in. Options: {zoomSpeed = 0.0015, deltaMode = 0, lineHeight = 16, pageHeight = 800}.
 */
export function factorForWheel(deltaY, options = {}) {
  finiteNumber(deltaY, 'deltaY');
  const zoomSpeed = options.zoomSpeed === undefined ? 0.0015 : positiveNumber(options.zoomSpeed, 'zoomSpeed');
  const deltaMode = options.deltaMode === undefined ? 0 : options.deltaMode;
  if (!Number.isInteger(deltaMode) || deltaMode < 0 || deltaMode > 2) {
    throw new RangeError('deltaMode must be 0 (pixels), 1 (lines) or 2 (pages)');
  }
  const lineHeight = options.lineHeight === undefined ? 16 : positiveNumber(options.lineHeight, 'lineHeight');
  const pageHeight = options.pageHeight === undefined ? 800 : positiveNumber(options.pageHeight, 'pageHeight');
  const scale = deltaMode === 1 ? lineHeight : deltaMode === 2 ? pageHeight : 1;
  return Math.exp(-deltaY * scale * zoomSpeed);
}

/** Wheel zoom about a cursor point: factorForWheel composed with zoomAtCursor. */
export function wheelZoom(state, deltaY, ndc, options = {}) {
  return zoomAtCursor(state, factorForWheel(deltaY, options), ndc, options);
}

// --- easing and focus plans --------------------------------------------------------------------

const easingClamp = (t) => clampValue(finiteNumber(t, 't'), 0, 1);

/** Linear easing, t clamped to [0, 1]. */
export function linear(t) {
  return easingClamp(t);
}

/** Cubic ease-out: fast start, soft landing. */
export function easeOutCubic(t) {
  const x = easingClamp(t);
  return 1 - (1 - x) ** 3;
}

/** Cubic ease-in-out: soft start and landing, the default focus move. */
export function easeInOutCubic(t) {
  const x = easingClamp(t);
  return x < 0.5 ? 4 * x * x * x : 1 - ((-2 * x + 2) ** 3) / 2;
}

const EASINGS = Object.freeze({ linear, easeOutCubic, easeInOutCubic });

/** Resolve an ease option (function or known name) to a function. */
function resolveEase(ease) {
  if (ease === undefined) return easeInOutCubic;
  if (typeof ease === 'function') return ease;
  if (typeof ease === 'string') {
    const fn = EASINGS[ease];
    if (!fn) throw new RangeError(`unknown ease: ${ease} (known: ${Object.keys(EASINGS).join(', ')})`);
    return fn;
  }
  throw new TypeError('ease must be a function or one of: ' + Object.keys(EASINGS).join(', '));
}

/**
 * The pose between two states at parameter t (0..1, eased by `ease`, default
 * easeInOutCubic). Target and polar interpolate linearly, radius in log space (equal
 * perceived zoom steps, never dwelling near zero), azimuth by the shortest arc.
 * Endpoints are exact clones of the inputs — a+(b-a) at t=1 is not guaranteed === b.
 */
export function interpolateState(fromState, toState, t, ease = easeInOutCubic) {
  const from = parseState(fromState, 'from');
  const to = parseState(toState, 'to');
  finiteNumber(t, 't');
  if (t < 0 || t > 1) throw new RangeError('t must be between 0 and 1');
  const easeFn = resolveEase(ease);
  if (t === 0) return freezeState({ ...from, azimuth: wrapAzimuth(from.azimuth) });
  if (t === 1) return freezeState({ ...to, azimuth: wrapAzimuth(to.azimuth) });
  positiveNumber(from.radius, 'from.radius');
  positiveNumber(to.radius, 'to.radius');
  const e = finiteNumber(easeFn(t), 'ease(t)');
  const dAz = azimuthDelta(from.azimuth, to.azimuth);
  const lerp = (a, b) => a + (b - a) * e;
  return freezeState({
    target: {
      x: lerp(from.target.x, to.target.x),
      y: lerp(from.target.y, to.target.y),
      z: lerp(from.target.z, to.target.z),
    },
    azimuth: wrapAzimuth(from.azimuth + dAz * e),
    polar: lerp(from.polar, to.polar),
    radius: Math.exp(lerp(Math.log(from.radius), Math.log(to.radius))),
  });
}

/** Look a region id up in an array of {id, ...}, a Map, or a plain object. */
function lookupRegion(regions, id) {
  if (regions === undefined || regions === null) {
    throw new TypeError('focus by region id requires options.regions (array, Map or object)');
  }
  let entry;
  if (Array.isArray(regions)) {
    entry = regions.find((r) => r && typeof r === 'object' && r.id === id);
  } else if (regions instanceof Map) {
    entry = regions.get(id);
  } else if (typeof regions === 'object') {
    entry = Object.hasOwn(regions, id) ? regions[id] : undefined;
  } else {
    throw new TypeError('regions must be an array, a Map or an object keyed by region id');
  }
  if (entry === undefined) throw new RangeError(`unknown region: ${id}`);
  return entry;
}

/**
 * Resolve a focus target to a pose {target, radius}. Accepted shapes:
 * - a layout rect {x, y, w, h}: centre (x + w/2, 0, y + h/2), radius fitted to the rect's
 *   bounding sphere (fitRadius with options {fov = 50, aspect = 1, margin = 1.15});
 * - explicit bounds {minX, maxX, minZ, maxZ}: same, from the bounds extents;
 * - a resolved pose {target, radius}, passed through (validated and copied);
 * - a region id string, resolved through options.regions (or options.rects).
 * Anything else is refused rather than guessed at.
 */
export function poseForRegion(region, options = {}) {
  const resolved = typeof region === 'string'
    ? lookupRegion(options.regions ?? options.rects, region)
    : region;
  if (!resolved || typeof resolved !== 'object') {
    throw new TypeError('region must be a rect {x,y,w,h}, a pose {target,radius}, bounds {minX,maxX,minZ,maxZ}, or a region id with options.regions');
  }
  if ('target' in resolved || 'radius' in resolved) {
    return {
      target: parseTarget(resolved.target, 'region.target'),
      radius: positiveNumber(resolved.radius, 'region.radius'),
    };
  }
  if ('minX' in resolved || 'maxX' in resolved || 'minZ' in resolved || 'maxZ' in resolved) {
    const minX = finiteNumber(resolved.minX, 'region.minX');
    const maxX = finiteNumber(resolved.maxX, 'region.maxX');
    const minZ = finiteNumber(resolved.minZ, 'region.minZ');
    const maxZ = finiteNumber(resolved.maxZ, 'region.maxZ');
    if (minX >= maxX || minZ >= maxZ) throw new RangeError('region bounds must have min < max on both axes');
    return {
      target: { x: (minX + maxX) / 2, y: 0, z: (minZ + maxZ) / 2 },
      radius: fitRadius(Math.hypot(maxX - minX, maxZ - minZ) / 2, options),
    };
  }
  if ('x' in resolved || 'y' in resolved || 'w' in resolved || 'h' in resolved) {
    const x = finiteNumber(resolved.x, 'region.x');
    const y = finiteNumber(resolved.y, 'region.y');
    const w = positiveNumber(resolved.w, 'region.w');
    const h = positiveNumber(resolved.h, 'region.h');
    return {
      target: { x: x + w / 2, y: 0, z: y + h / 2 },
      radius: fitRadius(Math.hypot(w, h) / 2, options),
    };
  }
  throw new TypeError('region must be a rect {x,y,w,h}, a pose {target,radius}, bounds {minX,maxX,minZ,maxZ}, or a region id with options.regions');
}

/**
 * An eased focus move from `fromState` to a region/pose, as a stepwise plan the caller
 * drives per rendered frame: at(i) is pose i of steps+1, next() advances one step,
 * current() is the pose reached so far, cancel() freezes the plan where it stands.
 * at(0) is exactly the (clamped) start and at(steps) exactly the clamped goal. The goal
 * keeps the start's azimuth/polar unless options.azimuth / options.polar, or a full goal
 * state {target, radius, azimuth, polar}, says otherwise. Options: {steps = 30, ease,
 * fov, aspect, margin, regions, limits, azimuth, polar}.
 */
export function planFocus(fromState, region, options = {}) {
  const steps = options.steps === undefined ? DEFAULT_FOCUS_STEPS : options.steps;
  if (!Number.isInteger(steps) || steps < 1) throw new RangeError('steps must be an integer >= 1');
  const easeFn = resolveEase(options.ease);
  const limits = normalizeLimits(limitsFrom(options));
  const from = clampState(fromState, limits);

  const resolved = typeof region === 'string' ? lookupRegion(options.regions ?? options.rects, region) : region;
  const pose = poseForRegion(resolved, options);
  const goalAzimuth = options.azimuth ?? (resolved && typeof resolved === 'object' ? resolved.azimuth : undefined) ?? from.azimuth;
  const goalPolar = options.polar ?? (resolved && typeof resolved === 'object' ? resolved.polar : undefined) ?? from.polar;
  const to = clampState({ target: pose.target, radius: pose.radius, azimuth: goalAzimuth, polar: goalPolar }, limits);

  let index = 0;
  let cancelled = false;
  const plan = {
    from: cloneState(from),
    to: cloneState(to),
    steps,
    ease: easeFn,
    get index() { return index; },
    get cancelled() { return cancelled; },
    get done() { return cancelled || index >= steps; },
    at(i) {
      if (!Number.isInteger(i) || i < 0 || i > steps) throw new RangeError(`step must be an integer between 0 and ${steps}`);
      if (i === 0) return cloneState(from);
      if (i === steps) return cloneState(to);
      return interpolateState(from, to, i / steps, easeFn);
    },
    current() { return plan.at(index); },
    next() {
      if (!cancelled && index < steps) index += 1;
      return plan.at(index);
    },
    cancel() { cancelled = true; },
  };
  return plan;
}

// --- keyboard grammar --------------------------------------------------------------------------

/**
 * The action a key name means, or null when it means nothing (the caller ignores it):
 * WASD and arrows pan (forward/right in {-1, 0, 1}), '+'/'=' zoom in and '-'/'_' out by
 * KEY_ZOOM_FACTOR, digits '1'-'9' focus R1-R9 and '0' focuses R10. Letters are
 * case-insensitive (a shifted WASD still pans). A non-string key is a TypeError, so a
 * wiring bug surfaces instead of silently swallowing every keypress.
 */
export function keyAction(key) {
  if (typeof key !== 'string') throw new TypeError('key must be a string (KeyboardEvent.key)');
  if (key.length === 1 && key >= '1' && key <= '9') return { type: 'focus', regionId: `R${key}`, index: Number(key) - 1 };
  if (key === '0') return { type: 'focus', regionId: 'R10', index: 9 };
  if (key === '+' || key === '=') return { type: 'zoom', factor: KEY_ZOOM_FACTOR };
  if (key === '-' || key === '_') return { type: 'zoom', factor: 1 / KEY_ZOOM_FACTOR };
  switch (key) {
    case 'ArrowUp': return { type: 'pan', forward: 1, right: 0 };
    case 'ArrowDown': return { type: 'pan', forward: -1, right: 0 };
    case 'ArrowLeft': return { type: 'pan', forward: 0, right: -1 };
    case 'ArrowRight': return { type: 'pan', forward: 0, right: 1 };
    default: break;
  }
  if (key.length === 1) {
    switch (key.toLowerCase()) {
      case 'w': return { type: 'pan', forward: 1, right: 0 };
      case 's': return { type: 'pan', forward: -1, right: 0 };
      case 'a': return { type: 'pan', forward: 0, right: -1 };
      case 'd': return { type: 'pan', forward: 0, right: 1 };
      default: break;
    }
  }
  return null;
}

/**
 * Apply one key to a state. Returns {state, action, handled, plan?}: pan and zoom return
 * the moved state; a focus digit returns the unchanged state plus a ready-to-drive plan
 * (handled only when regions were supplied to resolve the digit — without them the digit
 * is honestly unhandled, not a silent no-op that looks like a focus); unknown keys return
 * handled:false with the state untouched.
 */
export function applyKey(state, key, options = {}) {
  const action = keyAction(key);
  const base = clampState(state, options);
  if (!action) return { state: base, action: null, handled: false };
  if (action.type === 'pan') {
    const amount = base.radius * PAN_STEP_FRACTION;
    return {
      state: panByView(base, { forward: action.forward * amount, right: action.right * amount }, options),
      action, handled: true,
    };
  }
  if (action.type === 'zoom') {
    return { state: zoomBy(base, action.factor, options), action, handled: true };
  }
  // focus
  if ((options.regions ?? options.rects) === undefined) return { state: base, action, handled: false };
  return { state: base, action, handled: true, plan: planFocus(base, action.regionId, options) };
}

/**
 * Pan for a SET of held keys (keydown repeats included): forward/right components sum,
 * clamp to [-1, 1] each, and the combined vector is normalized to unit length when it
 * would exceed it — so W+D moves at the same speed as W alone, not sqrt(2)x. Non-pan keys
 * are ignored. The step is PAN_STEP_FRACTION of the radius.
 */
export function panForKeys(state, keys, options = {}) {
  if (typeof keys === 'string' || !keys || typeof keys[Symbol.iterator] !== 'function') {
    throw new TypeError('keys must be an iterable of key names (array or Set)');
  }
  let forward = 0;
  let right = 0;
  for (const key of keys) {
    const action = keyAction(key);
    if (action && action.type === 'pan') {
      forward += action.forward;
      right += action.right;
    }
  }
  const base = clampState(state, options);
  forward = clampValue(forward, -1, 1);
  right = clampValue(right, -1, 1);
  const len = Math.hypot(forward, right);
  if (len > 1) { forward /= len; right /= len; }
  const amount = base.radius * PAN_STEP_FRACTION;
  return panByView(base, { forward: forward * amount, right: right * amount }, options);
}

// --- three.js adapter --------------------------------------------------------------------------

/**
 * Pose a camera object from a state: position on the orbit, lookAt the target, near/far
 * scaled to the orbit radius (near = max(0.05, radius*0.01), far = radius*20 + 10 — the
 * near proportion picking uses, widened so zooms-out never clip the world) when the
 * camera carries numeric near/far, then refresh the
 * projection and world matrices so a picker never raycasts against last frame's pose.
 * The camera is taken as passed in — three's PerspectiveCamera qualifies, and a test
 * double with the same methods does too. Returns the camera.
 */
export function applyToCamera(state, camera) {
  // Pose exactly the state given: states are clamped when built, and re-clamping here
  // with default limits would silently move a pose built under wider custom limits.
  const s = parseState(state);
  if (!camera || (typeof camera !== 'object' && typeof camera !== 'function')) {
    throw new TypeError('applyToCamera: camera is required');
  }
  if (!camera.position || typeof camera.position.set !== 'function'
    || typeof camera.lookAt !== 'function' || typeof camera.updateMatrixWorld !== 'function') {
    throw new TypeError('applyToCamera: camera must have position.set, lookAt and updateMatrixWorld');
  }
  const pos = cameraPosition(s);
  camera.position.set(pos.x, pos.y, pos.z);
  camera.lookAt(s.target.x, s.target.y, s.target.z);
  if (typeof camera.near === 'number' && typeof camera.far === 'number') {
    camera.near = Math.max(0.05, s.radius * 0.01);
    camera.far = s.radius * 20 + 10;
  }
  if (typeof camera.updateProjectionMatrix === 'function') camera.updateProjectionMatrix();
  camera.updateMatrixWorld(true);
  return camera;
}

// --- controller: owns the live pose and the render-loop wiring ---------------------------------

function statesEqual(a, b) {
  return a.target.x === b.target.x && a.target.y === b.target.y && a.target.z === b.target.z
    && a.azimuth === b.azimuth && a.polar === b.polar && a.radius === b.radius;
}

/**
 * The live camera a scene steers with. Holds the current pose and an optional plan;
 * discrete moves (pan/orbit/zoom/wheel/key) cancel any in-flight focus and continue from
 * the interpolated pose, focus() starts a plan, and step() advances it one frame.
 *
 * Render wiring is injected, rest-style: pass `renderLoop` (an object with invalidate()
 * and setAnimating(), e.g. pieces/rest's loop) and a discrete move invalidates exactly
 * one frame while a focus tween animates and then settles the loop off — so the world
 * renders only during a move and stops at its end. A move that changes nothing (a zoom
 * already at its limit) neither invalidates nor calls onMove. `onMove(state)` fires once
 * per discrete move and once per focus step with the new frozen pose. Options:
 * {limits, regions, renderLoop, onMove}.
 */
export function createCameraController(initial = {}, options = {}) {
  const opts = options ?? {};
  if (typeof opts !== 'object') throw new TypeError('createCameraController: options must be an object');
  const limits = normalizeLimits(opts.limits ?? initial?.limits);
  const regions = opts.regions ?? opts.rects;
  const loop = opts.renderLoop ?? null;
  if (loop !== null && (typeof loop.invalidate !== 'function' || typeof loop.setAnimating !== 'function')) {
    throw new TypeError('createCameraController: renderLoop must have invalidate() and setAnimating()');
  }
  const onMove = opts.onMove ?? null;
  if (onMove !== null && typeof onMove !== 'function') {
    throw new TypeError('createCameraController: onMove must be a function');
  }

  let state = createCameraState({ ...(initial ?? {}), limits: opts.limits ?? initial?.limits });
  let plan = null;
  let planLimits = limits;

  const effLimits = (o) => (o && o.limits !== undefined ? o.limits : limits);
  const effRegions = (o) => (o?.regions ?? o?.rects ?? regions);

  function cancelActivePlan() {
    if (!plan) return false;
    plan.cancel();
    plan = null;
    if (loop) loop.setAnimating(false);
    return true;
  }

  // Commit a discrete move: cancel any tween, swap the pose, invalidate once. A pose that
  // did not change draws nothing and reports nothing.
  function commit(next, useLimits = limits) {
    const clamped = clampState(next, useLimits);
    if (statesEqual(clamped, state)) return cloneState(state);
    cancelActivePlan();
    state = clamped;
    if (loop) loop.invalidate();
    if (onMove) onMove(cloneState(state));
    return cloneState(state);
  }

  function startPlan(nextPlan, useLimits = limits) {
    cancelActivePlan();
    plan = nextPlan;
    planLimits = normalizeLimits(useLimits);
    if (loop) loop.setAnimating(true);
    return plan;
  }

  const controller = {
    get state() { return cloneState(state); },
    get limits() { return limits; },
    get plan() { return plan; },
    get moving() { return plan !== null && !plan.done; },
    position() { return cameraPosition(state); },
    applyTo(camera) { return applyToCamera(state, camera); },

    panByWorld(dx, dz, o = {}) { return commit(panByWorld(state, dx, dz, { limits: effLimits(o) }), effLimits(o)); },
    panByView(delta, o = {}) { return commit(panByView(state, delta, { limits: effLimits(o) }), effLimits(o)); },
    orbitBy(dAzimuth, dPolar, o = {}) { return commit(orbitBy(state, dAzimuth, dPolar, { limits: effLimits(o) }), effLimits(o)); },
    zoomBy(factor, o = {}) { return commit(zoomBy(state, factor, { limits: effLimits(o) }), effLimits(o)); },
    zoomAtCursor(factor, ndc, o = {}) {
      return commit(zoomAtCursor(state, factor, ndc, { ...o, limits: effLimits(o) }), effLimits(o));
    },
    wheelZoom(deltaY, ndc, o = {}) {
      return commit(wheelZoom(state, deltaY, ndc, { ...o, limits: effLimits(o) }), effLimits(o));
    },
    keys(iterable, o = {}) {
      return commit(panForKeys(state, iterable, { limits: effLimits(o) }), effLimits(o));
    },

    /** Start an eased focus tween to a region/pose. Returns the plan; frames advance via step(). */
    focus(region, o = {}) {
      return startPlan(planFocus(state, region, {
        ...o, regions: effRegions(o), limits: effLimits(o),
      }), effLimits(o));
    },

    /**
     * One key through the keyboard grammar: pan/zoom commit immediately; a focus digit
     * starts a tween with the controller's regions (unless o.regions overrides). Returns
     * applyKey's {state, action, handled, plan?} with the controller's fresh state.
     */
    key(key, o = {}) {
      const result = applyKey(state, key, { ...o, regions: effRegions(o), limits: effLimits(o) });
      if (!result.handled) return { state: cloneState(state), action: result.action, handled: false };
      if (result.action.type === 'focus') {
        startPlan(result.plan, effLimits(o));
        return { state: cloneState(state), action: result.action, handled: true, plan: result.plan };
      }
      commit(result.state, effLimits(o));
      return { state: cloneState(state), action: result.action, handled: true };
    },

    /**
     * Advance the focus tween by one frame and return the new pose. On the last step the
     * tween settles: the plan clears and the render loop's animating flag drops, so the
     * loop stops. With no tween this is a no-op returning the current pose.
     */
    step() {
      if (!plan) return cloneState(state);
      if (plan.done) {
        // The exposed plan was driven or cancelled from outside step(): settle here —
        // sync to wherever the plan stands, clear it, and drop the loop's animating
        // flag, instead of leaving rest framing on a stale pose forever.
        const pose = clampState(plan.current(), planLimits);
        const changed = !statesEqual(pose, state);
        state = pose;
        plan = null;
        if (loop) loop.setAnimating(false);
        if (changed && onMove) onMove(cloneState(state));
        return cloneState(state);
      }
      state = clampState(plan.next(), planLimits);
      if (plan.done) {
        plan = null;
        if (loop) loop.setAnimating(false);
      }
      if (onMove) onMove(cloneState(state));
      return cloneState(state);
    },

    /** Cancel the focus tween where it stands. Returns true when a tween was cancelled. */
    cancelFocus() {
      return cancelActivePlan();
    },
  };
  return controller;
}
