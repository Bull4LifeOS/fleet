// Minimap pure logic: world bounds, the projection between world XZ and minimap
// pixels, the main camera's frame rectangle, click-to-focus target math, and the
// change tracker that decides whether the minimap needs a redraw.
//
// Coordinates: the world scene is 3D with the ground plane XZ (y up), as in the
// picking piece. The minimap is top-down: world +X maps to minimap right and
// world +Z maps to minimap down (so -Z, the far side from a camera tilted back
// over the scene, is the top of the minimap). Minimap pixels are origin
// top-left, y down — the same convention as picking's ndcFromPixels. A host
// scene laid out in 2D canvas coordinates (the layout piece) hands its y over
// as z; that mapping is the host's one-line choice, documented in the README.
//
// Nothing here imports three or touches the DOM: every rule of the brief is
// testable in plain node, and the three.js half (view.mjs) is a thin shell
// over this math.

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

/** Validate and copy a {minX, maxX, minZ, maxZ} rectangle with ordered axes. */
function readBounds(bounds, name) {
  if (!bounds || typeof bounds !== 'object') throw new TypeError(`${name} must be an object {minX, maxX, minZ, maxZ}`);
  const out = {
    minX: finiteNumber(bounds.minX, `${name}.minX`),
    maxX: finiteNumber(bounds.maxX, `${name}.maxX`),
    minZ: finiteNumber(bounds.minZ, `${name}.minZ`),
    maxZ: finiteNumber(bounds.maxZ, `${name}.maxZ`),
  };
  if (out.minX > out.maxX || out.minZ > out.maxZ) {
    throw new RangeError(`${name} minimums must not exceed maximums`);
  }
  return out;
}

/** Validate a {width, height} canvas size in pixels. */
function readSize(size, name = 'size') {
  if (!size || typeof size !== 'object') throw new TypeError(`${name} must be an object {width, height}`);
  return {
    width: positiveNumber(size.width, `${name}.width`),
    height: positiveNumber(size.height, `${name}.height`),
  };
}

/** Validate a world point {x, z} on the ground plane. */
function readWorldPoint(point, name) {
  if (!point || typeof point !== 'object') throw new TypeError(`${name} must be an object {x, z}`);
  return {
    x: finiteNumber(point.x, `${name}.x`),
    z: finiteNumber(point.z, `${name}.z`),
  };
}

/** Validate a minimap pixel point {px, py}. */
function readPixelPoint(point, name = 'point') {
  if (!point || typeof point !== 'object') throw new TypeError(`${name} must be an object {px, py}`);
  return {
    px: finiteNumber(point.px, `${name}.px`),
    py: finiteNumber(point.py, `${name}.py`),
  };
}

/** Validate a projection built by makeProjection (defends the hand-made case too). */
function readProjection(projection) {
  if (!projection || typeof projection !== 'object') throw new TypeError('projection must come from makeProjection');
  const bounds = readBounds(projection.bounds, 'projection.bounds');
  readSize(projection, 'projection');
  return {
    bounds,
    scale: positiveNumber(projection.scale, 'projection.scale'),
    offsetX: finiteNumber(projection.offsetX, 'projection.offsetX'),
    offsetY: finiteNumber(projection.offsetY, 'projection.offsetY'),
  };
}

/** Compare two already-validated frames (either may be null). */
function sameParsedFrame(a, b) {
  if (a === null || b === null) return a === b;
  return a.minX === b.minX && a.maxX === b.maxX && a.minZ === b.minZ && a.maxZ === b.maxZ;
}

/**
 * Area bounds of world points [{x, z}], optionally expanded by `margin` world
 * units on every side. This is how a host derives the minimap's world extent
 * from its own layout (the contract carries no positions — see the README).
 * An empty list has no bounds and is refused rather than guessed.
 */
export function boundsOf(points, options = {}) {
  if (!Array.isArray(points)) throw new TypeError('points must be an array of {x, z}');
  if (points.length === 0) throw new RangeError('points must not be empty: an empty world has no minimap bounds');
  const margin = options?.margin === undefined ? 0 : finiteNumber(options.margin, 'margin');
  if (margin < 0) throw new RangeError('margin must be >= 0');
  let minX = Infinity, maxX = -Infinity, minZ = Infinity, maxZ = -Infinity;
  for (let i = 0; i < points.length; i += 1) {
    const p = readWorldPoint(points[i], `points[${i}]`);
    minX = Math.min(minX, p.x); maxX = Math.max(maxX, p.x);
    minZ = Math.min(minZ, p.z); maxZ = Math.max(maxZ, p.z);
  }
  return { minX: minX - margin, maxX: maxX + margin, minZ: minZ - margin, maxZ: maxZ + margin };
}

/**
 * Fit world bounds into a pixel size with one uniform scale (no distortion),
 * centred, with an optional pixel `padding` inset on every side. The returned
 * projection is the whole pixel<->world contract: `worldToMinimap` and
 * `minimapToWorld` are exact inverses, and the three.js view derives its
 * orthographic frustum from the same scale so the rendered image and this
 * math agree pixel for pixel (proved in the tests). Degenerate bounds are
 * handled by falling back to the non-degenerate axis, or scale 1 for a point.
 */
export function makeProjection(bounds, size, options = {}) {
  const b = readBounds(bounds, 'bounds');
  const { width, height } = readSize(size);
  const padding = options?.padding === undefined ? 0 : finiteNumber(options.padding, 'padding');
  if (padding < 0) throw new RangeError('padding must be >= 0');
  const usableW = width - 2 * padding;
  const usableH = height - 2 * padding;
  if (usableW <= 0 || usableH <= 0) throw new RangeError('padding must leave a positive usable area');
  const spanX = b.maxX - b.minX;
  const spanZ = b.maxZ - b.minZ;
  const scaleX = spanX > 0 ? usableW / spanX : Infinity;
  const scaleZ = spanZ > 0 ? usableH / spanZ : Infinity;
  const fitted = Math.min(scaleX, scaleZ);
  const scale = Number.isFinite(fitted) ? fitted : 1;
  return {
    bounds: b,
    width,
    height,
    padding,
    scale,
    offsetX: (width - spanX * scale) / 2,
    offsetY: (height - spanZ * scale) / 2,
  };
}

/** World point {x, z} to minimap pixel {px, py} under a projection. */
export function worldToMinimap(projection, point) {
  const p = readProjection(projection);
  const w = readWorldPoint(point, 'point');
  return {
    px: p.offsetX + (w.x - p.bounds.minX) * p.scale,
    py: p.offsetY + (w.z - p.bounds.minZ) * p.scale,
  };
}

/** Minimap pixel {px, py} to world point {x, z} under a projection (unclamped). */
export function minimapToWorld(projection, point) {
  const p = readProjection(projection);
  const px = readPixelPoint(point);
  return {
    x: p.bounds.minX + (px.px - p.offsetX) / p.scale,
    z: p.bounds.minZ + (px.py - p.offsetY) / p.scale,
  };
}

/**
 * The focus target for a minimap click: the world point under the pixel,
 * clamped into the world bounds by default (a click in the letterbox margin
 * focuses the nearest world edge, never outside the world). Pass
 * `{ clamp: false }` for the raw inverse mapping. The host moves its main
 * camera to this target; the minimap itself only answers the math.
 */
export function focusFromClick(projection, point, options = {}) {
  const p = readProjection(projection);
  const clamp = options?.clamp === undefined ? true : options.clamp;
  if (typeof clamp !== 'boolean') throw new TypeError('clamp must be a boolean');
  const w = minimapToWorld(projection, point);
  if (!clamp) return w;
  return {
    x: Math.min(Math.max(w.x, p.bounds.minX), p.bounds.maxX),
    z: Math.min(Math.max(w.z, p.bounds.minZ), p.bounds.maxZ),
  };
}

/**
 * A world camera frame {minX, maxX, minZ, maxZ} as a minimap pixel rectangle
 * {x, y, w, h}. The rectangle is deliberately not clamped to the canvas: a
 * frame partly outside the world keeps its true size and the canvas clips it.
 */
export function frameToMinimapRect(projection, frame) {
  const p = readProjection(projection);
  const f = readBounds(frame, 'frame');
  return {
    x: p.offsetX + (f.minX - p.bounds.minX) * p.scale,
    y: p.offsetY + (f.minZ - p.bounds.minZ) * p.scale,
    w: (f.maxX - f.minX) * p.scale,
    h: (f.maxZ - f.minZ) * p.scale,
  };
}

/**
 * The world frame of a top-down orthographic main camera, from its spec:
 * the lookAt target {x, z} and the frustum planes left/right/top/bottom at
 * the given zoom (default 1). Screen-up is -Z, matching the minimap's own
 * top-down camera, so the top plane maps to minZ. For a tilted main camera
 * this is the schematic centre-and-extents rectangle (see README), exact
 * only for a top-down ortho.
 *
 * The planes are measured from the target's {x, z}, so zoom divides the
 * frustum's half-extents by the factor about its CENTRE, exactly as
 * THREE.OrthographicCamera.updateProjectionMatrix does
 * (centre +- (right - left) / (2 * zoom)). Dividing each plane by zoom about
 * the origin instead would move the centre of any asymmetric frustum and
 * hand the host a shifted rectangle.
 */
export function frameFromOrtho(spec) {
  if (!spec || typeof spec !== 'object') throw new TypeError('spec must be an object {target, left, right, top, bottom, zoom?}');
  const target = readWorldPoint(spec.target, 'target');
  const left = finiteNumber(spec.left, 'left');
  const right = finiteNumber(spec.right, 'right');
  const top = finiteNumber(spec.top, 'top');
  const bottom = finiteNumber(spec.bottom, 'bottom');
  const zoom = spec.zoom === undefined ? 1 : positiveNumber(spec.zoom, 'zoom');
  if (left > right) throw new RangeError('left must not exceed right');
  if (bottom > top) throw new RangeError('bottom must not exceed top');
  // Frustum centre in world coordinates, then the zoomed half-extents about it.
  const centreX = target.x + (left + right) / 2;
  const centreZ = target.z - (top + bottom) / 2;
  const halfX = (right - left) / (2 * zoom);
  const halfZ = (top - bottom) / (2 * zoom);
  return {
    minX: centreX - halfX,
    maxX: centreX + halfX,
    minZ: centreZ - halfZ,
    maxZ: centreZ + halfZ,
  };
}

/**
 * Whether two camera frames (each a {minX, maxX, minZ, maxZ} or null) are the
 * same frame by value. Null and undefined both mean "no frame drawn".
 */
export function sameFrame(a, b) {
  const pa = a == null ? null : readBounds(a, 'a');
  const pb = b == null ? null : readBounds(b, 'b');
  return sameParsedFrame(pa, pb);
}

/**
 * The minimap's change tracker: scene version + camera frame + dirty flag.
 *
 * The scene version is anything compared by identity — a snapshot object
 * (src/feed/apply.js returns a fresh snapshot per delta, so reference
 * inequality is the canonical "world changed" test) or a numeric seq. The
 * camera frame is cloned on the way in, so later mutation of the caller's
 * object can neither corrupt the stored frame nor fake a change. The tracker
 * starts dirty (the first draw always renders), changes raise the flag once,
 * and `consume()` clears it BEFORE the render runs — the same rule as the
 * rest loop — so a change raised during a render is not lost.
 */
export function createChangeTracker() {
  const UNSET = Symbol('minimap-unset-version');
  let version = UNSET;
  let frame = null;
  let dirty = true;
  let sceneChanges = 0;
  let frameChanges = 0;
  let invalidations = 0;

  function setSceneVersion(next) {
    if (next === undefined) throw new TypeError('scene version must not be undefined');
    if (version !== UNSET && next === version) return false;
    version = next;
    sceneChanges += 1;
    dirty = true;
    return true;
  }

  function setCameraFrame(next) {
    const parsed = next == null ? null : readBounds(next, 'frame');
    if (sameParsedFrame(frame, parsed)) return false;
    frame = parsed;
    frameChanges += 1;
    dirty = true;
    return true;
  }

  return {
    get dirty() { return dirty; },
    get sceneVersion() { return version === UNSET ? undefined : version; },
    get frame() { return frame === null ? null : { ...frame }; },

    /** Record a new scene version; returns true only when it actually changed. */
    setSceneVersion,

    /** Record a camera frame (or null for none); returns true only on a real change. */
    setCameraFrame,

    /**
     * Apply whichever of {sceneVersion, cameraFrame} are present; returns
     * true when anything changed. Both parts are validated before either is
     * applied, so a refused update changes nothing.
     */
    update(parts = {}) {
      if (!parts || typeof parts !== 'object') throw new TypeError('update expects an object {sceneVersion?, cameraFrame?}');
      if ('sceneVersion' in parts && parts.sceneVersion === undefined) {
        throw new TypeError('scene version must not be undefined');
      }
      if ('cameraFrame' in parts && parts.cameraFrame != null) readBounds(parts.cameraFrame, 'frame');
      let changed = false;
      if ('sceneVersion' in parts) changed = setSceneVersion(parts.sceneVersion) || changed;
      if ('cameraFrame' in parts) changed = setCameraFrame(parts.cameraFrame) || changed;
      return changed;
    },

    /** Force the dirty flag (a resize, a host-side style change). */
    invalidate() {
      invalidations += 1;
      dirty = true;
      return true;
    },

    /** Take the pending-work flag: returns whether work was waiting, then clears it. */
    consume() {
      const was = dirty;
      dirty = false;
      return was;
    },

    stats() { return { sceneChanges, frameChanges, invalidations }; },
  };
}
