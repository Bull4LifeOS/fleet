/**
 * L9 look piece: the harbour.
 *
 * A low-poly harbour built entirely in code: two stone quays, a rippling water basin,
 * a timber warehouse with a live sign, instanced ships (up to 12) moored in two rows and
 * three instanced quay cranes whose jibs swing once per landed row. `docked` drives the
 * number of ships at the quays (`min(docked, 12)`); `landedLastHour` drives one crane
 * swing per landed row, scheduled across the three cranes, and then everything rests.
 *
 * Nothing here is hub data, global state or network I/O: every visual comes from
 * `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 * Data shape: `{ docked: n, landedLastHour: n }`.
 *
 * Placement: the piece sits at one point on a planet of radius 1, given by
 * `opts = { lat, lon, scale }`; its footprint is about 0.098 x 0.058 across (under the
 * 0.12 limit) and its tallest crane reaches about 0.041 above the surface.
 */
import {
  BoxGeometry,
  BufferGeometry,
  CanvasTexture,
  Color,
  CylinderGeometry,
  DoubleSide,
  Euler,
  Float32BufferAttribute,
  Group,
  IcosahedronGeometry,
  InstancedMesh,
  LinearFilter,
  Matrix3,
  Matrix4,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  PlaneGeometry,
  Quaternion,
  ShaderMaterial,
  SphereGeometry,
  Sprite,
  SpriteMaterial,
  SRGBColorSpace,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;
const UP = new Vector3(0, 1, 0);

/** Maximum ships drawn at the quays (`min(docked, 12)`): one per berth. */
export const MAX_SHIPS = 12;
/** Berths on the two quays (the same cap the quay pips count). */
export const BERTH_COUNT = MAX_SHIPS;
/** Maximum tally pips lit for `landedLastHour` on the sign readout. */
export const MAX_LANDED = 12;
/** Number of quay cranes (the brief asks for two to four). */
export const CRANE_COUNT = 3;
/** Seconds one crane swing takes (out and back to its parked pose). */
export const SWING_DURATION = 0.8;
/** Seconds between two cranes in the same round. */
export const CRANE_STAGGER = 0.12;
/** Seconds between rounds of crane swings. */
export const ROUND_PERIOD = 1.0;
/** Radians added to the parked jib yaw at the far end of a swing. */
export const SWING_ARC = 2.8;
/** Parked jib yaw in local XZ (radians; points back over the quay). */
export const PARK_YAW = -2.15;

const QUAY_TOP = 0.0060;
const FAR_QUAY_TOP = 0.0042;
const WATER_Y = 0.0020;
const CRANE_PIVOT_Y = 0.0300;
const CRANE_XS = [-0.024, 0, 0.024];
const CRANE_Z = -0.001;
const SIGN_W = 512;
const SIGN_H = 160;

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

function toCount(value) {
  const num = Number(value);
  if (!Number.isFinite(num) || num <= 0) return 0;
  return Math.floor(num);
}

/**
 * Parse the harbour row into the shape the piece draws.
 *
 * `docked` and `landedLastHour` are non-negative integers (bad or negative values
 * become 0); `ships` is `min(docked, MAX_SHIPS)` (one per berth) and `tallyLit`
 * is `min(landedLastHour, MAX_LANDED)`, the landed rows the sign readout shows.
 */
export function parseHarbour(data) {
  const row = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  const docked = toCount(row.docked);
  const landedLastHour = toCount(row.landedLastHour);
  return {
    docked,
    landedLastHour,
    ships: Math.min(docked, MAX_SHIPS),
    tallyLit: Math.min(landedLastHour, MAX_LANDED),
  };
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches L3/L7). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Quaternion that maps local +Y onto the sphere point `latLonToUnit(lat, lon)`:
 * a piece placed with it stands upright on the planet. The poles are guarded
 * (a half turn about +X at the south pole, identity at the north) because
 * `setFromUnitVectors` has no unique axis there.
 */
export function orientationAt(lat, lon, out = new Quaternion()) {
  const n = latLonToUnit(lat, lon);
  const dot = UP.dot(n);
  if (dot <= -1 + 1e-12) return out.set(1, 0, 0, 0);
  if (dot >= 1 - 1e-12) return out.set(0, 0, 0, 1);
  return out.setFromUnitVectors(UP, n);
}

/**
 * Schedule of crane swings for a landed count: one swing per landed row, assigned to
 * cranes round-robin, staggered inside each round. Each swing is `{ row, crane, start,
 * end, duration }` in seconds from the start of the animation.
 */
export function swingSchedule(landedLastHour, craneCount = CRANE_COUNT) {
  const n = toCount(landedLastHour);
  const count = Math.max(1, Math.floor(Number(craneCount) || CRANE_COUNT));
  const swings = [];
  for (let row = 0; row < n; row++) {
    const crane = row % count;
    const round = Math.floor(row / count);
    const start = round * ROUND_PERIOD + crane * CRANE_STAGGER;
    swings.push({ row, crane, start, end: start + SWING_DURATION, duration: SWING_DURATION });
  }
  return swings;
}

/** Public alias of `swingSchedule` (the check and the app both call `planSwings`). */
export const planSwings = swingSchedule;

/** Total seconds the crane swings occupy for a landed count (0 when none). */
export function swingDuration(landedLastHour, craneCount = CRANE_COUNT) {
  const n = toCount(landedLastHour);
  if (n === 0) return 0;
  const count = Math.max(1, Math.floor(Number(craneCount) || CRANE_COUNT));
  const last = n - 1;
  const lastRound = Math.floor(last / count);
  const lastCrane = last % count;
  return lastRound * ROUND_PERIOD + lastCrane * CRANE_STAGGER + SWING_DURATION;
}

/**
 * Local 0..1 phase of the active swing on `craneIndex` at `time`, or 0 when that crane
 * is parked. At most one row per crane is active at a time because ROUND_PERIOD is
 * longer than SWING_DURATION plus the stagger.
 */
export function swingPhaseAt(landedLastHour, craneIndex, time, craneCount = CRANE_COUNT) {
  const n = toCount(landedLastHour);
  if (n === 0 || !Number.isFinite(time) || time < 0) return 0;
  const count = Math.max(1, Math.floor(Number(craneCount) || CRANE_COUNT));
  const crane = ((Math.floor(craneIndex) % count) + count) % count;
  const maxRound = Math.floor(time / ROUND_PERIOD) + 1;
  const minRound = Math.max(0, Math.floor((time - SWING_DURATION) / ROUND_PERIOD) - 1);
  for (let round = minRound; round <= maxRound; round++) {
    const row = round * count + crane;
    if (row >= n) break;
    const start = round * ROUND_PERIOD + crane * CRANE_STAGGER;
    if (time >= start && time <= start + SWING_DURATION) {
      return clamp((time - start) / SWING_DURATION, 0, 1);
    }
  }
  return 0;
}

/** Jib yaw for `craneIndex` at `time` from the data schedule (parked when idle). */
export function craneYawAt(landedLastHour, craneIndex, time, craneCount = CRANE_COUNT) {
  const phase = swingPhaseAt(landedLastHour, craneIndex, time, craneCount);
  return PARK_YAW + SWING_ARC * Math.sin(Math.PI * phase);
}

/** Render-on-demand loop controller (same semantics as world_lab/pieces/rest). */
export function createOnDemandLoop(opts = {}) {
  const render = opts.render;
  if (typeof render !== 'function') throw new TypeError('createOnDemandLoop: render must be a function');
  const maxDeltaMs = Number.isFinite(opts.maxDeltaMs) ? opts.maxDeltaMs : 100;
  const requestFrame = opts.requestFrame || ((cb) => requestAnimationFrame(cb));
  const cancelFrame = opts.cancelFrame || ((id) => cancelAnimationFrame(id));

  let rafId = null;
  let dirty = false;
  let animating = false;
  let hidden = false;
  let destroyed = false;
  let framesRendered = 0;
  let lastNow = null;
  let coalesced = 0;

  function schedule() {
    if (destroyed || hidden || rafId !== null) return false;
    rafId = requestFrame(tick);
    return true;
  }

  function tick(now) {
    rafId = null;
    if (destroyed || hidden) {
      lastNow = null;
      return;
    }
    const dt = lastNow === null ? 0 : Math.min(Math.max(0, (now - lastNow) / 1000), maxDeltaMs / 1000);
    lastNow = now;
    dirty = false;
    const frame = framesRendered;
    framesRendered++;
    let keep;
    try {
      const result = render({ now, dt, frame });
      keep = result === true || animating;
    } catch (err) {
      animating = false;
      lastNow = null;
      throw err;
    }
    if (keep || dirty) schedule();
    else lastNow = null;
  }

  function invalidate() {
    if (destroyed) return false;
    dirty = true;
    if (rafId !== null) {
      coalesced++;
      return false;
    }
    return schedule();
  }

  function setAnimating(value) {
    if (destroyed) return false;
    animating = Boolean(value);
    if (animating) {
      dirty = true;
      return schedule();
    }
    if (rafId !== null && !dirty) {
      cancelFrame(rafId);
      rafId = null;
      lastNow = null;
    }
    return false;
  }

  function setHidden(value) {
    if (destroyed) return;
    hidden = Boolean(value);
    if (hidden) {
      if (rafId !== null) cancelFrame(rafId);
      rafId = null;
      lastNow = null;
      return;
    }
    if (dirty || animating) schedule();
  }

  function cancelPending() {
    if (rafId !== null) cancelFrame(rafId);
    rafId = null;
    lastNow = null;
  }

  function renderOnce(dt = 0, now = lastNow === null ? 0 : lastNow + dt * 1000) {
    if (destroyed) return { result: undefined, frame: framesRendered };
    dirty = false;
    const frame = framesRendered;
    framesRendered++;
    lastNow = now;
    const result = render({ now, dt, frame });
    return { result, frame };
  }

  function destroy() {
    if (destroyed) return;
    destroyed = true;
    if (rafId !== null) cancelFrame(rafId);
    rafId = null;
    dirty = false;
    animating = false;
    lastNow = null;
  }

  return {
    invalidate,
    setAnimating,
    setHidden,
    cancelPending,
    renderOnce,
    destroy,
    get framesRendered() { return framesRendered; },
    stats() { return { pending: rafId !== null, hidden, destroyed, coalesced, animating, dirty }; },
  };
}

// --- geometry builders ------------------------------------------------------

const UNIT_BOX = new BoxGeometry(1, 1, 1);
const UNIT_ROCK = new IcosahedronGeometry(1, 0);
const UNIT_ORB = new SphereGeometry(1, 6, 4);

function colorOf(value) {
  return value instanceof Color ? value : new Color(value);
}

function makeBuilder() {
  return { positions: [], normals: [], colors: [] };
}

function appendGeometry(builder, geometry, matrix, color) {
  const src = geometry.index ? geometry.toNonIndexed() : geometry;
  const pos = src.attributes.position;
  const norm = src.attributes.normal;
  const nMat = new Matrix3().getNormalMatrix(matrix);
  const v = new Vector3();
  const n = new Vector3();
  const c = colorOf(color);
  for (let i = 0; i < pos.count; i++) {
    v.fromBufferAttribute(pos, i).applyMatrix4(matrix);
    builder.positions.push(v.x, v.y, v.z);
    if (norm) {
      n.fromBufferAttribute(norm, i).applyMatrix3(nMat).normalize();
      builder.normals.push(n.x, n.y, n.z);
    } else {
      builder.normals.push(0, 1, 0);
    }
    builder.colors.push(c.r, c.g, c.b);
  }
}

function pushPrimitive(builder, geometry, px, py, pz, sx, sy, sz, color, rx = 0, ry = 0, rz = 0) {
  const matrix = new Matrix4().compose(
    new Vector3(px, py, pz),
    new Quaternion().setFromEuler(new Euler(rx, ry, rz)),
    new Vector3(sx, sy, sz),
  );
  appendGeometry(builder, geometry, matrix, color);
}

function pushBox(builder, px, py, pz, sx, sy, sz, color, rx = 0, ry = 0, rz = 0) {
  pushPrimitive(builder, UNIT_BOX, px, py, pz, sx, sy, sz, color, rx, ry, rz);
}

function pushRawTri(builder, a, b, c, color) {
  const ab = new Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
  const ac = new Vector3(c[0] - a[0], c[1] - a[1], c[2] - a[2]);
  const n = new Vector3().crossVectors(ab, ac).normalize();
  const col = colorOf(color);
  builder.positions.push(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]);
  builder.normals.push(n.x, n.y, n.z, n.x, n.y, n.z, n.x, n.y, n.z);
  builder.colors.push(col.r, col.g, col.b, col.r, col.g, col.b, col.r, col.g, col.b);
}

function pushRawQuad(builder, a, b, c, d, color) {
  pushRawTri(builder, a, b, c, color);
  pushRawTri(builder, a, c, d, color);
}

function finishBuilder(builder) {
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(builder.positions, 3));
  geo.setAttribute('normal', new Float32BufferAttribute(builder.normals, 3));
  geo.setAttribute('color', new Float32BufferAttribute(builder.colors, 3));
  geo.computeBoundingSphere();
  return geo;
}

/** Build a non-indexed position-only geometry and compute flat per-face normals. */
function finishPositions(positions) {
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(positions, 3));
  geo.computeVertexNormals();
  geo.computeBoundingSphere();
  return geo;
}

function pushPosQuad(positions, a, b, c, d) {
  positions.push(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]);
  positions.push(a[0], a[1], a[2], c[0], c[1], c[2], d[0], d[1], d[2]);
}

function pushPosTri(positions, a, b, c) {
  positions.push(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]);
}

/** Low-poly ship body: pointed-bow wooden hull, deck, stern cabin and two cargo crates. */
function buildShipBodyGeometry() {
  const b = makeBuilder();
  const xs = [-0.0070, -0.0044, 0.0000, 0.0044, 0.0072];
  const deckW = [0.0020, 0.0028, 0.0029, 0.0024, 0.00025];
  const keelW = [0.0010, 0.0015, 0.0017, 0.0012, 0.00012];
  const yDeck = [0.0030, 0.0028, 0.0028, 0.0030, 0.0039];
  const yKeel = [-0.0008, -0.0010, -0.0011, -0.0010, -0.0004];
  const WOOD = 0x8f5b33;
  const WOOD_DARK = 0x6b4426;
  const HULL_BOTTOM = 0x1f4a52;
  const DECK = 0xb98a55;
  const TRIM = 0xd9b36a;

  for (let i = 0; i < xs.length - 1; i++) {
    const x0 = xs[i];
    const x1 = xs[i + 1];
    for (const side of [1, -1]) {
      const k0 = [x0, yKeel[i], side * keelW[i]];
      const k1 = [x1, yKeel[i + 1], side * keelW[i + 1]];
      const d0 = [x0, yDeck[i], side * deckW[i]];
      const d1 = [x1, yDeck[i + 1], side * deckW[i + 1]];
      // Lower plank (dark antifouling) and upper plank (warm wood).
      const midK0 = [x0, (yKeel[i] + yKeel[i] + 0.0014) / 2, side * (keelW[i] + 0.0005)];
      const midK1 = [x1, (yKeel[i + 1] + yKeel[i + 1] + 0.0014) / 2, side * (keelW[i + 1] + 0.0005)];
      const midD0 = [x0, 0.0013, side * (deckW[i] * 0.93)];
      const midD1 = [x1, 0.0013, side * (deckW[i + 1] * 0.93)];
      if (side > 0) {
        pushRawQuad(b, k0, k1, midK1, midK0, HULL_BOTTOM);
        pushRawQuad(b, midK0, midK1, midD1, midD0, WOOD);
        pushRawQuad(b, midD0, midD1, d1, d0, WOOD);
      } else {
        pushRawQuad(b, k1, k0, midK0, midK1, HULL_BOTTOM);
        pushRawQuad(b, midK1, midK0, midD0, midD1, WOOD);
        pushRawQuad(b, midD1, midD0, d0, d1, WOOD);
      }
    }
    // Bottom keel plank.
    const bk0l = [x0, yKeel[i], -keelW[i]];
    const bk0r = [x0, yKeel[i], keelW[i]];
    const bk1l = [x1, yKeel[i + 1], -keelW[i + 1]];
    const bk1r = [x1, yKeel[i + 1], keelW[i + 1]];
    pushRawQuad(b, bk0l, bk1l, bk1r, bk0r, HULL_BOTTOM);
    // Deck top.
    const dl0 = [x0, yDeck[i], -deckW[i]];
    const dr0 = [x0, yDeck[i], deckW[i]];
    const dl1 = [x1, yDeck[i + 1], -deckW[i + 1]];
    const dr1 = [x1, yDeck[i + 1], deckW[i + 1]];
    pushRawQuad(b, dl0, dl1, dr1, dr0, DECK);
  }
  // Stern transom and bow cap.
  pushRawQuad(
    b,
    [xs[0], yDeck[0], -deckW[0]],
    [xs[0], yDeck[0], deckW[0]],
    [xs[0], yKeel[0], keelW[0]],
    [xs[0], yKeel[0], -keelW[0]],
    WOOD_DARK,
  );
  pushRawQuad(
    b,
    [xs[4], yDeck[4], -deckW[4]],
    [xs[4], yDeck[4], deckW[4]],
    [xs[4], yKeel[4], keelW[4]],
    [xs[4], yKeel[4], -keelW[4]],
    WOOD_DARK,
  );
  // Gold sheer trim along both sides.
  for (const side of [1, -1]) {
    pushBox(b, -0.0022, 0.00295, side * 0.00275, 0.0052, 0.00028, 0.00022, TRIM);
    pushBox(b, 0.0022, 0.00295, side * 0.00245, 0.0044, 0.00028, 0.0002, TRIM);
  }
  // Stern cabin with terracotta roof.
  pushBox(b, -0.0038, 0.0042, 0, 0.0036, 0.0028, 0.0036, 0xe6d2a8);
  pushBox(b, -0.0038, 0.00575, 0, 0.0040, 0.00045, 0.0040, 0xb55335);
  pushBox(b, -0.0038, 0.0047, 0.00185, 0.0012, 0.0009, 0.00025, 0xffd27a);
  // Two small cargo crates on deck.
  pushBox(b, -0.0006, 0.00365, 0.0010, 0.0020, 0.0017, 0.0020, 0xc85a3c);
  pushBox(b, 0.0016, 0.00355, -0.0007, 0.0018, 0.0015, 0.0022, 0x2f8f8a);
  return finishBuilder(b);
}

/** Ship mast, yard and bowsprit in dark timber. */
function buildShipMastGeometry() {
  const b = makeBuilder();
  pushPrimitive(b, new CylinderGeometry(0.00030, 0.00042, 0.0115, 5), 0.0008, 0.00855, 0, 1, 1, 1, 0x4a2f1c);
  pushBox(b, 0.0008, 0.0122, 0, 0.00032, 0.00032, 0.0060, 0x4a2f1c);
  pushBox(b, 0.0072, 0.0038, 0, 0.0026, 0.00028, 0.00028, 0x4a2f1c, 0, 0, -0.18);
  return finishBuilder(b);
}

/** Slightly billowed square sail plus a small jib (white material, tinted per instance). */
function buildShipSailGeometry() {
  const positions = [];
  const zs = [-0.0027, 0, 0.0027];
  const ys = [0.0066, 0.0093, 0.0120];
  const point = (iz, iy) => {
    const z = zs[iz];
    const y = ys[iy];
    const t = iy / (ys.length - 1);
    const bulge = 0.0014 * (1 - (z / 0.0027) ** 2) * Math.sin(Math.PI * t);
    return [0.0008 + 0.0002 + bulge, y, z];
  };
  for (let iz = 0; iz < zs.length - 1; iz++) {
    for (let iy = 0; iy < ys.length - 1; iy++) {
      pushPosQuad(positions, point(iz, iy), point(iz, iy + 1), point(iz + 1, iy + 1), point(iz + 1, iy));
    }
  }
  // Jib triangle from bowsprit to the upper mast.
  pushPosTri(positions, [0.0084, 0.0046, 0], [0.0012, 0.0126, 0], [0.0066, 0.0062, 0]);
  return finishPositions(positions);
}

/** Small mast-top pennant (tinted per instance). */
function buildShipFlagGeometry() {
  const positions = [];
  pushPosTri(positions, [0.0008, 0.0143, 0], [0.0044, 0.0138, 0], [0.0008, 0.0131, 0]);
  return finishPositions(positions);
}

/** Instanced lattice crane tower with base pad, legs, braces and cab. */
function buildCraneTowerGeometry() {
  const b = makeBuilder();
  const OCHRE = 0xd99a3f;
  const OCHRE_DARK = 0xb87a2e;
  const STEEL = 0x3f3a33;
  const STONE = 0x5a534a;
  pushBox(b, 0, 0.0010, 0, 0.0054, 0.0020, 0.0054, STONE);
  for (const sx of [-1, 1]) {
    for (const sz of [-1, 1]) {
      pushBox(b, sx * 0.0018, 0.0125, sz * 0.0018, 0.00075, 0.023, 0.00075, OCHRE);
    }
  }
  for (const y of [0.007, 0.014, 0.021]) {
    for (const s of [-1, 1]) {
      pushBox(b, 0, y, s * 0.0018, 0.0042, 0.0005, 0.0005, OCHRE_DARK);
      pushBox(b, s * 0.0018, y, 0, 0.0005, 0.0005, 0.0042, OCHRE_DARK);
    }
  }
  for (const s of [-1, 1]) {
    pushBox(b, 0, 0.0105, s * 0.0018, 0.0076, 0.00045, 0.00045, OCHRE_DARK, 0, 0, 0.78);
    pushBox(b, 0, 0.0175, s * 0.0018, 0.0076, 0.00045, 0.00045, OCHRE_DARK, 0, 0, -0.78);
  }
  pushBox(b, 0, 0.0252, 0, 0.0050, 0.0004, 0.0044, OCHRE_DARK);
  pushBox(b, 0, 0.0268, 0, 0.0050, 0.0032, 0.0044, STEEL);
  pushBox(b, 0, 0.0270, 0.00225, 0.0030, 0.0013, 0.0002, 0xffd27a);
  pushBox(b, 0, 0.0287, 0, 0.0056, 0.0005, 0.0050, OCHRE);
  pushBox(b, 0, 0.0294, 0, 0.0018, 0.0010, 0.0018, STONE);
  return finishBuilder(b);
}

/** Instanced swinging crane jib with counterweight, cable and hanging container. */
function buildCraneJibGeometry() {
  const b = makeBuilder();
  const OCHRE = 0xd99a3f;
  const OCHRE_DARK = 0xb87a2e;
  const STEEL = 0x3f3a33;
  const CABLE = 0x2a2724;
  pushBox(b, 0.0110, 0.0006, 0, 0.0220, 0.0012, 0.0014, OCHRE);
  pushBox(b, 0.0110, 0.0020, 0, 0.0200, 0.0004, 0.0004, OCHRE_DARK);
  for (const x of [0.004, 0.010, 0.016, 0.021]) {
    pushBox(b, x, 0.0015, 0, 0.0004, 0.0009, 0.0004, OCHRE_DARK);
  }
  pushBox(b, -0.0045, 0.0005, 0, 0.0090, 0.0008, 0.0010, OCHRE);
  pushBox(b, -0.0075, -0.0010, 0, 0.0034, 0.0030, 0.0028, STEEL);
  pushBox(b, 0, 0.0030, 0, 0.0014, 0.0024, 0.0014, OCHRE_DARK);
  pushBox(b, 0.0210, -0.0050, 0, 0.00032, 0.0100, 0.00032, CABLE);
  pushBox(b, 0.0210, -0.0102, 0, 0.0034, 0.0004, 0.0022, CABLE);
  pushBox(b, 0.0210, -0.0118, 0, 0.0034, 0.0026, 0.0028, 0xc85a3c);
  return finishBuilder(b);
}

/** Instanced bollard: short iron post on a wider base. */
function buildBollardGeometry() {
  const b = makeBuilder();
  const IRON = 0x2d2b29;
  pushPrimitive(b, new CylinderGeometry(0.00095, 0.00125, 0.0024, 6), 0, 0.00125, 0, 1, 1, 1, IRON);
  pushPrimitive(b, new CylinderGeometry(0.00155, 0.00165, 0.0005, 6), 0, 0.00025, 0, 1, 1, 1, 0x3a3734);
  pushPrimitive(b, new CylinderGeometry(0.00115, 0.0010, 0.00035, 6), 0, 0.00255, 0, 1, 1, 1, 0x8a6a3a);
  return finishBuilder(b);
}

/** Static stone quays, masonry, warehouse, roof, lamp posts and breakwater rocks. */
function buildStaticGeometry() {
  const b = makeBuilder();
  // Rock shelf under the whole piece; it sits into the planet's curve.
  pushBox(b, 0, -0.0006, 0.0125, 0.098, 0.0036, 0.059, 0x24343c);
  // Breakwater rocks along the edges.
  const rocks = [
    [-0.050, -0.0002, -0.004, 0.0048, 0.0036, 0.0052, 0x34454d, 0.4],
    [0.050, -0.0004, 0.010, 0.0044, 0.0034, 0.0056, 0x2c3c44, 1.1],
    [-0.050, -0.0003, 0.026, 0.0042, 0.0030, 0.0048, 0x3a4a52, 2.0],
    [0.049, 0.0001, 0.031, 0.0046, 0.0038, 0.0050, 0x31424a, 0.7],
    [0.036, 0.0002, 0.043, 0.0048, 0.0032, 0.0040, 0x3a4a52, 1.7],
    [-0.038, 0.0002, 0.042, 0.0044, 0.0030, 0.0038, 0x2c3c44, 0.2],
    [0.000, -0.0001, -0.017, 0.0050, 0.0032, 0.0044, 0x31424a, 0.9],
  ];
  for (const [x, y, z, sx, sy, sz, color, ry] of rocks) {
    pushPrimitive(b, UNIT_ROCK, x, y, z, sx, sy, sz, color, 0.2, ry, 0.15);
  }

  // Main quay body and paving slabs.
  pushBox(b, 0, 0.0036, -0.0055, 0.098, 0.0048, 0.023, 0x8a7a66);
  const slabCols = [0x9a8a74, 0x8f7f6a, 0xa2917a, 0x93836d];
  for (let row = 0; row < 2; row++) {
    const z = row === 0 ? -0.0112 : -0.0010;
    for (let col = 0; col < 7; col++) {
      const x = -0.039 + col * 0.013;
      pushBox(b, x, 0.00612, z, 0.0122, 0.00024, 0.0100, slabCols[(row * 3 + col) % slabCols.length]);
    }
  }
  // Quay edge kerb and front masonry blocks.
  pushBox(b, 0, 0.00642, 0.0052, 0.096, 0.00055, 0.0014, 0x5a5348);
  const wallCols = [0x6e6254, 0x7d7060, 0x655a4d, 0x74685a];
  for (let i = 0; i < 10; i++) {
    const x = -0.0441 + i * 0.0098;
    pushBox(b, x, 0.0035, 0.0058, 0.0090, 0.0040, 0.0009, wallCols[i % wallCols.length]);
  }
  // Far breakwater quay facing the basin.
  pushBox(b, 0, 0.0027, 0.039, 0.098, 0.0030, 0.0060, 0x7d7262);
  pushBox(b, 0, 0.00435, 0.039, 0.096, 0.00035, 0.0050, 0x958a78);
  for (let i = 0; i < 10; i++) {
    const x = -0.0441 + i * 0.0098;
    pushBox(b, x, 0.0026, 0.0357, 0.0090, 0.0026, 0.0008, wallCols[(i + 1) % wallCols.length]);
  }

  // Timber warehouse on the left of the main quay.
  const WALL = 0xc9a36b;
  const TIMBER = 0x5a4632;
  pushBox(b, -0.0395, 0.0125, -0.0120, 0.0170, 0.0130, 0.0090, WALL);
  pushBox(b, -0.0395, 0.0074, -0.0120, 0.0174, 0.0024, 0.0094, 0x6b5a44);
  for (const sx of [-1, 1]) {
    for (const sz of [-1, 1]) {
      pushBox(b, -0.0395 + sx * 0.0082, 0.0125, -0.0120 + sz * 0.0042, 0.0008, 0.0130, 0.0008, TIMBER);
    }
  }
  pushBox(b, -0.0395, 0.0187, -0.0120, 0.0176, 0.0007, 0.0094, TIMBER);
  // Pitched terracotta roof with gable ends.
  const roofRidgeY = 0.0240;
  const roofEaveY = 0.0189;
  const rz0 = -0.0168;
  const rz1 = -0.0072;
  const rx0 = -0.0488;
  const rx1 = -0.0302;
  const ridgeZ = -0.0120;
  pushRawQuad(b, [rx0, roofEaveY, rz0], [rx1, roofEaveY, rz0], [rx1, roofRidgeY, ridgeZ], [rx0, roofRidgeY, ridgeZ], 0xb55335);
  pushRawQuad(b, [rx0, roofRidgeY, ridgeZ], [rx1, roofRidgeY, ridgeZ], [rx1, roofEaveY, rz1], [rx0, roofEaveY, rz1], 0xa84b30);
  pushRawTri(b, [rx0, roofEaveY, rz0], [rx0, roofRidgeY, ridgeZ], [rx0, roofEaveY, rz1], 0xa3472e);
  pushRawTri(b, [rx1, roofEaveY, rz1], [rx1, roofRidgeY, ridgeZ], [rx1, roofEaveY, rz0], 0xa3472e);
  pushBox(b, -0.0462, 0.0228, -0.0134, 0.0018, 0.0064, 0.0018, 0x5a534a);
  // Door on the seaward wall.
  pushBox(b, -0.0448, 0.0104, -0.00735, 0.0034, 0.0060, 0.0004, 0x4a3524);

  // Lamp posts along the quay edge (orbs are in the emissive mesh).
  for (const x of [-0.036, -0.012, 0.012, 0.036]) {
    pushPrimitive(b, new CylinderGeometry(0.00035, 0.00055, 0.0105, 5), x, 0.0113, 0.0042, 1, 1, 1, 0x2f2c29);
    pushBox(b, x, 0.0166, 0.0042, 0.0022, 0.00045, 0.00045, 0x2f2c29);
  }
  return finishBuilder(b);
}

/** Bright unlit geometry: warehouse windows, door lamp and lamp orbs. */
function buildEmissiveGeometry() {
  const b = makeBuilder();
  const WARM = 0xffd27a;
  const AMBER = 0xffb850;
  pushBox(b, -0.0404, 0.0145, -0.00725, 0.0022, 0.0026, 0.00024, WARM);
  pushBox(b, -0.0352, 0.0145, -0.00725, 0.0022, 0.0026, 0.00024, WARM);
  pushBox(b, -0.03085, 0.0145, -0.0120, 0.00024, 0.0026, 0.0022, WARM);
  pushBox(b, -0.0448, 0.0148, -0.00725, 0.0014, 0.0010, 0.00024, AMBER);
  for (const x of [-0.036, -0.012, 0.012, 0.036]) {
    pushPrimitive(b, UNIT_ORB, x, 0.0175, 0.0042, 0.00125, 0.00125, 0.00125, AMBER);
  }
  // Crane cab windows are baked bright in the instanced tower shader-free material,
  // and the beacons are their own InstancedMesh.
  return finishBuilder(b);
}

const WATER_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const WATER_FRAGMENT = `
  uniform float uTime;
  varying vec2 vUv;
  void main() {
    vec2 p = vUv;
    float t = uTime;
    float w1 = sin(p.x * 38.0 + p.y * 14.0 + t * 2.2);
    float w2 = sin(p.x * 23.0 - p.y * 31.0 - t * 1.6);
    float w3 = sin((p.x + p.y) * 55.0 + t * 3.0);
    float ripple = w1 * 0.5 + w2 * 0.3 + w3 * 0.2;
    vec3 deep = vec3(0.025, 0.10, 0.14);
    vec3 mid = vec3(0.055, 0.21, 0.24);
    vec3 shallow = vec3(0.12, 0.36, 0.37);
    float centre = abs(p.y - 0.5) * 2.0;
    vec3 base = mix(deep, shallow, smoothstep(0.10, 0.95, centre));
    base = mix(base, mid, 0.35 + 0.25 * ripple);
    float glint = pow(max(0.0, sin(p.x * 70.0 + p.y * 25.0 + t * 2.5) * 0.5 + 0.5), 6.0);
    float glint2 = pow(max(0.0, sin(p.x * 31.0 - p.y * 42.0 - t * 1.7) * 0.5 + 0.5), 8.0);
    vec3 col = base + vec3(1.0, 0.72, 0.35) * (glint * 0.22 + glint2 * 0.12);
    float edge = min(p.y, 1.0 - p.y);
    float foamWave = sin(p.x * 60.0 + t * 1.4) * 0.5 + 0.5;
    float foam = smoothstep(0.10, 0.0, edge + (foamWave - 0.5) * 0.025);
    col = mix(col, vec3(0.86, 0.93, 0.88), foam * 0.55);
    gl_FragColor = vec4(col, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const SURFACE_VERTEX = `
  varying vec3 vColor;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    #ifdef USE_INSTANCING
      mat4 instMatrix = instanceMatrix;
    #else
      mat4 instMatrix = mat4(1.0);
    #endif
    vec4 world = modelMatrix * instMatrix * vec4(position, 1.0);
    vWorldW = world.xyz;
    vNormalW = normalize(mat3(modelMatrix) * mat3(instMatrix) * normal);
    #ifdef USE_INSTANCING_COLOR
      vColor = color * instanceColor;
    #elif defined(USE_COLOR)
      vColor = color;
    #else
      vColor = vec3(1.0);
    #endif
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

/**
 * Warm golden key light for every solid part of the piece (quays, hulls, cranes,
 * bollards): one key direction, a sky/ground hemisphere wrap and a golden rim that
 * keeps the silhouette readable at a three-quarter angle. The same uniforms are
 * shared by the static merge and every InstancedMesh, so instanced parts and the
 * merged quay read as one object under one light.
 */
const SURFACE_FRAGMENT = `
  uniform vec3 uKeyDir;
  uniform vec3 uKeyColor;
  uniform float uKeyIntensity;
  uniform vec3 uSkyColor;
  uniform vec3 uGroundColor;
  uniform float uAmbient;
  uniform vec3 uRimColor;
  uniform float uRimIntensity;
  varying vec3 vColor;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec3 N = normalize(vNormalW);
    vec3 V = normalize(cameraPosition - vWorldW);
    float diff = max(dot(N, uKeyDir), 0.0);
    float hemi = N.y * 0.5 + 0.5;
    vec3 ambient = mix(uGroundColor, uSkyColor, hemi) * uAmbient;
    float facing = max(dot(N, V), 0.0);
    float rim = pow(1.0 - facing, 2.5) * uRimIntensity;
    vec3 col = vColor * (uKeyColor * uKeyIntensity * diff + ambient) + uRimColor * rim;
    gl_FragColor = vec4(col, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

/** Warm key-light direction shared by the piece (world space, towards the sun). */
const KEY_DIR = new Vector3(-0.42, 0.66, 0.62).normalize();

function makeSurfaceUniforms() {
  return {
    uKeyDir: { value: KEY_DIR.clone() },
    uKeyColor: { value: new Color(0xffd9a0) },
    uKeyIntensity: { value: 1.35 },
    uSkyColor: { value: new Color(0x6f88b0) },
    uGroundColor: { value: new Color(0x8a4a1e) },
    uAmbient: { value: 0.5 },
    uRimColor: { value: new Color(0xffb35c) },
    uRimIntensity: { value: 0.5 },
  };
}

const SIGN_W_CANVAS = 480;
const SIGN_H_CANVAS = 200;

/**
 * Draw the warehouse sign board: the harbour name plus the two numbers the piece
 * reads (`docked` at the quays, `landedLastHour` as crane swings). Words are laid
 * out whole and centred so the canvas never cuts one mid-word.
 */
function drawSign(ctx, docked, tallyLit) {
  ctx.fillStyle = '#241a12';
  ctx.fillRect(0, 0, SIGN_W_CANVAS, SIGN_H_CANVAS);
  ctx.strokeStyle = '#d9a441';
  ctx.lineWidth = 8;
  ctx.strokeRect(4, 4, SIGN_W_CANVAS - 8, SIGN_H_CANVAS - 8);
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillStyle = '#ffd88f';
  ctx.font = "600 40px 'Georgia', 'Times New Roman', serif";
  ctx.fillText('H A R B O U R', SIGN_W_CANVAS / 2, 46);
  ctx.fillStyle = '#f3e2bd';
  ctx.font = "600 56px 'Georgia', 'Times New Roman', serif";
  ctx.fillText(`DOCKED ${docked}`, SIGN_W_CANVAS * 0.26, 122);
  ctx.fillStyle = '#f3e2bd';
  ctx.fillText(`LANDED ${tallyLit}`, SIGN_W_CANVAS * 0.74, 122);
  ctx.fillStyle = '#c8a06a';
  ctx.font = "500 26px 'Georgia', 'Times New Roman', serif";
  ctx.fillText(`ONE CRANE SWING PER LANDED ROW`, SIGN_W_CANVAS / 2, 172);
}

/** Build (and return) the sign canvas texture for the current numbers. */
function makeSignTexture(docked, tallyLit) {
  const canvas = document.createElement('canvas');
  canvas.width = SIGN_W_CANVAS;
  canvas.height = SIGN_H_CANVAS;
  const ctx = canvas.getContext('2d');
  drawSign(ctx, docked, tallyLit);
  const texture = new CanvasTexture(canvas);
  texture.colorSpace = SRGBColorSpace;
  texture.anisotropy = 4;
  return texture;
}

/** Berth x positions (six per quay, two quays, twelve berths in total). */
const BERTH_XS = [-0.0396, -0.0238, -0.0080, 0.0080, 0.0238, 0.0396];
const NEAR_BERTH_Z = 0.0102;
const FAR_BERTH_Z = 0.0332;

/**
 * Instance transform for berth `i`: ships sit bow-to-bow along the two quays, the
 * near row facing east (+X) and the far row west, all upright on the planet
 * (local +Y is the surface normal the group orientation supplies).
 */
function berthMatrix(i, out = new Object3D()) {
  const near = i < BERTH_XS.length;
  const x = BERTH_XS[i % BERTH_XS.length];
  const z = near ? NEAR_BERTH_Z : FAR_BERTH_Z;
  out.position.set(x, 0.0022, z);
  out.rotation.set(0, near ? 0 : Math.PI, 0);
  out.scale.set(1, 1, 1);
  out.updateMatrix();
  return out;
}

const dummy = new Object3D();

/**
 * Build the harbour piece and add it to `scene` as one group named
 * `l9-harbour`, placed upright at `{ lat, lon, scale }` on a planet of radius 1.
 *
 * Returns the module API `{ setData(data), update(dt), dispose() }` plus the demo
 * hooks `getStats()`, `setMotion(on)`, `setLite(flag)` and `invalidate()`. The
 * piece is fully instanced: ships (4 meshes), cranes (3 meshes), bollards,
 * containers and quay pips are each one InstancedMesh, so the whole port draws
 * in a handful of calls and `update(dt)` returns false once every crane has
 * finished its swing (0 frames at rest).
 */
export function addPiece(scene, camera, opts = {}) {
  const lat = Number.isFinite(opts.lat) ? opts.lat : 0;
  const lon = Number.isFinite(opts.lon) ? opts.lon : 0;
  const scale = Number.isFinite(opts.scale) && opts.scale > 0 ? opts.scale : 1;
  const radius = Number.isFinite(opts.radius) && opts.radius > 0 ? opts.radius : 1;
  const onInvalidate = typeof opts.onInvalidate === 'function' ? opts.onInvalidate : null;

  const group = new Group();
  group.name = 'l9-harbour';
  const normal = latLonToUnit(lat, lon);
  group.position.copy(normal).multiplyScalar(radius);
  group.quaternion.copy(orientationAt(lat, lon));
  group.scale.setScalar(scale);

  const uniforms = makeSurfaceUniforms();
  const surfaceMaterial = new ShaderMaterial({
    uniforms,
    vertexShader: SURFACE_VERTEX,
    fragmentShader: SURFACE_FRAGMENT,
    vertexColors: true,
  });
  const emissiveMaterial = new MeshBasicMaterial({ vertexColors: true });
  const waterMaterial = new ShaderMaterial({
    uniforms: { uTime: { value: 0 } },
    vertexShader: WATER_VERTEX,
    fragmentShader: WATER_FRAGMENT,
  });

  // Static merged quay, warehouse, lamps and breakwater: one draw call.
  const staticMesh = new Mesh(buildStaticGeometry(), surfaceMaterial);
  staticMesh.name = 'harbour-static';
  group.add(staticMesh);

  const emissiveMesh = new Mesh(buildEmissiveGeometry(), emissiveMaterial);
  emissiveMesh.name = 'harbour-windows';
  group.add(emissiveMesh);

  // Water basin between the two quays: ripples only while the port works.
  const waterGeo = new PlaneGeometry(0.086, 0.026, 24, 8);
  const water = new Mesh(waterGeo, waterMaterial);
  water.name = 'harbour-water';
  water.rotation.x = -Math.PI / 2;
  water.position.set(0, WATER_Y, 0.0215);
  group.add(water);

  // Instanced ships: merged hull, mast, sail and flag share one transform per berth.
  const shipBodyMat = surfaceMaterial.clone();
  shipBodyMat.side = DoubleSide;
  const sailMat = surfaceMaterial.clone();
  const flagMat = surfaceMaterial.clone();
  const shipParts = [
    new InstancedMesh(buildShipBodyGeometry(), shipBodyMat, BERTH_COUNT),
    new InstancedMesh(buildShipMastGeometry(), sailMat, BERTH_COUNT),
    new InstancedMesh(buildShipSailGeometry(), sailMat, BERTH_COUNT),
    new InstancedMesh(buildShipFlagGeometry(), flagMat, BERTH_COUNT),
  ];
  shipParts.forEach((mesh, part) => {
    mesh.name = `harbour-ship-${part}`;
    mesh.count = 0;
    mesh.frustumCulled = false;
    group.add(mesh);
  });
  const sailPaints = [0xf6ead0, 0xdfe6ea, 0xf2dfc0];
  const flagPaints = [0xc85a3c, 0xe0b23c, 0x2f8f8a];
  const shipColor = new Color();
  const flagColor = new Color();

  // Instanced cranes: static tower, swinging jib with its load, mast beacon.
  const cranes = new InstancedMesh(buildCraneTowerGeometry(), surfaceMaterial.clone(), CRANE_COUNT);
  cranes.name = 'harbour-cranes';
  cranes.frustumCulled = false;
  const jibs = new InstancedMesh(buildCraneJibGeometry(), surfaceMaterial.clone(), CRANE_COUNT);
  jibs.name = 'harbour-jibs';
  jibs.frustumCulled = false;
  const beacons = new InstancedMesh(UNIT_ORB, emissiveMaterial.clone(), CRANE_COUNT);
  beacons.name = 'harbour-beacons';
  beacons.frustumCulled = false;
  group.add(cranes, jibs, beacons);
  for (let c = 0; c < CRANE_COUNT; c++) {
    dummy.position.set(CRANE_XS[c], QUAY_TOP, CRANE_Z);
    dummy.rotation.set(0, 0, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    cranes.setMatrixAt(c, dummy.matrix);
    dummy.position.y = QUAY_TOP + 0.0305;
    dummy.scale.set(0.0013, 0.0013, 0.0013);
    dummy.updateMatrix();
    beacons.setMatrixAt(c, dummy.matrix);
    dummy.position.y = CRANE_PIVOT_Y;
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    jibs.setMatrixAt(c, dummy.matrix);
  }
  cranes.instanceMatrix.needsUpdate = true;
  beacons.instanceMatrix.needsUpdate = true;
  jibs.instanceMatrix.needsUpdate = true;

  // Bollards along the quay kerb, containers stacked on the quay, quay pips.
  const bollards = new InstancedMesh(buildBollardGeometry(), surfaceMaterial.clone(), 10);
  bollards.name = 'harbour-bollards';
  bollards.frustumCulled = false;
  for (let i = 0; i < 10; i++) {
    dummy.position.set(-0.0405 + i * 0.009, QUAY_TOP + 0.0015, 0.0042);
    dummy.rotation.set(0, i * 0.7, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    bollards.setMatrixAt(i, dummy.matrix);
  }
  bollards.instanceMatrix.needsUpdate = true;
  group.add(bollards);

  const containerGeo = new BoxGeometry(0.0072, 0.0034, 0.0040);
  const containerMat = surfaceMaterial.clone();
  const containers = new InstancedMesh(containerGeo, containerMat, 6);
  containers.name = 'harbour-containers';
  containers.frustumCulled = false;
  const CONTAINER_SPOTS = [
    [0.0125, -0.0125, 0], [0.0300, -0.0125, 0.6], [0.0415, -0.0125, 0],
    [0.0415, -0.0075, 0.3], [0.0125, -0.0060, 1.2], [0.0300, -0.0060, 0],
  ];
  const containerColors = [0xc85a3c, 0x2f6f8a, 0xb5822f, 0x39534a, 0xc85a3c, 0x2f6f8a];
  for (let i = 0; i < CONTAINER_SPOTS.length; i++) {
    const [x, z, ry] = CONTAINER_SPOTS[i];
    dummy.position.set(x, QUAY_TOP + 0.0017, z);
    dummy.rotation.set(0, ry, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    containers.setMatrixAt(i, dummy.matrix);
    containers.setColorAt(i, colorOf(containerColors[i]));
  }
  containers.instanceMatrix.needsUpdate = true;
  if (containers.instanceColor) containers.instanceColor.needsUpdate = true;
  group.add(containers);

  const pipGeo = new BoxGeometry(0.0038, 0.0007, 0.0007);
  const pipMat = surfaceMaterial.clone();
  const pips = new InstancedMesh(pipGeo, pipMat, BERTH_COUNT);
  pips.name = 'harbour-quay-pips';
  pips.frustumCulled = false;
  for (let i = 0; i < BERTH_COUNT; i++) {
    dummy.position.set(-0.0432 + i * 0.00786, 0.0071, 0.0052);
    dummy.rotation.set(0, 0, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    pips.setMatrixAt(i, dummy.matrix);
  }
  pips.instanceMatrix.needsUpdate = true;
  group.add(pips);

  // Warehouse sign board: the two numbers, redrawn from setData.
  const signTexture = makeSignTexture(0, 0);
  const sign = new Mesh(
    new PlaneGeometry(0.0120, 0.0050),
    new MeshBasicMaterial({ map: signTexture, toneMapped: true }),
  );
  sign.name = 'harbour-sign';
  sign.position.set(-0.0395, 0.0134, -0.00715);
  group.add(sign);

  // The breakwater rocks, quay masonry and warehouse stay in the static merge;
  // the lite flag hides the decorative bollards and containers to save calls.
  scene.add(group);

  // --- state -----------------------------------------------------------------
  let docked = 0;
  let landedLastHour = 0;
  let ships = 0;
  let tallyLit = 0;
  let swings = [];
  let swingTotal = 0;
  let swingT = 0;
  let elapsed = 0;
  let forcedMotion = false;
  let lite = false;
  let destroyed = false;

  function applyShipInstances() {
    for (const mesh of shipParts) mesh.count = ships;
    for (let i = 0; i < ships; i++) {
      berthMatrix(i, dummy);
      const m = dummy.matrix;
      for (const mesh of shipParts) mesh.setMatrixAt(i, m);
      shipColor.set(sailPaints[i % sailPaints.length]);
      flagColor.set(flagPaints[i % flagPaints.length]);
      shipParts[2].setColorAt(i, shipColor);
      shipParts[3].setColorAt(i, flagColor);
      shipParts[1].setColorAt(i, shipColor);
    }
    for (const mesh of shipParts) {
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    }
  }

  function applyQuayPips() {
    for (let i = 0; i < BERTH_COUNT; i++) {
      const lit = i < ships;
      pips.setColorAt(i, colorOf(lit ? 0xffcf7a : 0x2a2622));
    }
    if (pips.instanceColor) pips.instanceColor.needsUpdate = true;
  }

  function applySign() {
    const canvas = signTexture.image;
    const ctx = canvas.getContext('2d');
    drawSign(ctx, docked, tallyLit);
    signTexture.needsUpdate = true;
  }

  function applyCranePose() {
    for (let c = 0; c < CRANE_COUNT; c++) {
      const yaw = craneYawAt(landedLastHour, c, swingT, CRANE_COUNT);
      dummy.position.set(CRANE_XS[c], CRANE_PIVOT_Y, CRANE_Z);
      dummy.rotation.set(0, yaw, 0);
      dummy.scale.set(1, 1, 1);
      dummy.updateMatrix();
      jibs.setMatrixAt(c, dummy.matrix);
    }
    jibs.instanceMatrix.needsUpdate = true;
  }

  function setData(data) {
    if (destroyed) return false;
    const parsed = parseHarbour(data);
    docked = parsed.docked;
    landedLastHour = parsed.landedLastHour;
    ships = parsed.ships;
    tallyLit = parsed.tallyLit;
    swings = planSwings(landedLastHour);
    swingTotal = swingDuration(landedLastHour);
    swingT = 0;
    applyShipInstances();
    applyQuayPips();
    applySign();
    applyCranePose();
    if (onInvalidate) onInvalidate();
    return true;
  }

  function swingsDoneAt(t) {
    let done = 0;
    for (const swing of swings) if (swing.end <= t + 1e-9) done += 1;
    return done;
  }

  function getStats() {
    const motion = !destroyed && (forcedMotion || swingT < swingTotal);
    return {
      docked,
      landedLastHour,
      ships,
      shipsShown: ships,
      tallyLit,
      swingsScheduled: swings.length,
      swingsDone: swingsDoneAt(swingT),
      craneCount: CRANE_COUNT,
      craneSwingSeconds: SWING_DURATION,
      motion,
      motionLeft: Math.max(0, swingTotal - swingT),
      time: elapsed,
      lite,
      destroyed,
    };
  }

  function update(dt) {
    if (destroyed) return false;
    const step = Math.max(0, Number(dt) || 0);
    const busy = forcedMotion || swingT < swingTotal;
    if (!busy) return false;
    swingT += step;
    if (swingT >= swingTotal && forcedMotion) swingT = 0;
    swingT = Math.min(swingT, swingTotal);
    elapsed += step;
    waterMaterial.uniforms.uTime.value += step;
    applyCranePose();
    return true;
  }

  function setMotion(on) {
    if (destroyed) return false;
    forcedMotion = Boolean(on);
    if (!forcedMotion && swingT < swingTotal) {
      // Turning forced motion off finishes the scheduled swings at once: the
      // cranes park and the piece rests (update() then returns false).
      swingT = swingTotal;
    }
    if (forcedMotion && onInvalidate) onInvalidate();
    return true;
  }

  function setLite(flag) {
    if (destroyed) return false;
    lite = Boolean(flag);
    bollards.visible = !lite;
    containers.visible = !lite;
    if (onInvalidate) onInvalidate();
    return lite;
  }

  function invalidate() {
    if (onInvalidate) onInvalidate();
  }

  function dispose() {
    if (destroyed) return;
    destroyed = true;
    scene.remove(group);
    group.traverse((obj) => {
      if (obj.geometry) obj.geometry.dispose();
      if (obj.material) {
        const mats = Array.isArray(obj.material) ? obj.material : [obj.material];
        for (const mat of mats) mat.dispose();
      }
    });
    signTexture.dispose();
    shipBodyMat.dispose();
    sailMat.dispose();
    flagMat.dispose();
    emissiveMaterial.dispose();
    waterMaterial.dispose();
    surfaceMaterial.dispose();
  }

  return {
    group,
    setData,
    update,
    dispose,
    getStats,
    setMotion,
    setLite,
    invalidate,
  };
}
