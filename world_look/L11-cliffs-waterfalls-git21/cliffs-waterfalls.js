/**
 * L11 look piece: cliffs and waterfalls.
 *
 * A code-built mesa whose stratified cliff face wraps a raised region and meets
 * the plain, with two waterfalls (animated flow shader + spray particles), a
 * plateau pond and streams, and a base pool. Nothing here is hub data, global
 * state or network I/O: every visual comes from `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 * Data shape: `{ flow: 0..1 }` — rows moving per hour, normalised. `flow` drives
 * the waterfall opacity, width, brightness and speed, the spray count and the
 * pool ripples; `flow` 0 leaves only the dry rock face (no water, no spray).
 *
 * Placement: the piece sits at one point on a planet of radius 1, given by
 * `opts = { lat, lon, scale }`; its footprint is about 0.09 across (never wider
 * than 0.12) and rises about 0.034 above the plain.
 */
import {
  AdditiveBlending,
  BufferGeometry,
  Color,
  DoubleSide,
  Float32BufferAttribute,
  Group,
  IcosahedronGeometry,
  Matrix4,
  Mesh,
  Points,
  ShaderMaterial,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;

const CLIFF_R = 0.031;
const R_BACK = 0.039;
const CLIFF_H = 0.032;
const ARC_BANDS = 6;
const ROWS_CLIFF = 12;
const SEGMENTS_AROUND = 72;
const MOUND = 0.0017;
const SETTLE_SECONDS = 0.65;

const POOL_CX = -0.003;
const POOL_CZ = 0.0375;
const POOL_RX = 0.023;
const POOL_RZ = 0.0092;
const POOL_Y = 0.0018;

const FALLS = [
  { angle: 0.22, halfWidth: 0.0046 },
  { angle: -0.62, halfWidth: 0.0027 },
];

const SPRAY_TOTAL = 180;

const ROCK_BANDS = [
  0x3a2417, 0x55331f, 0x744627, 0x916033, 0xad7b42, 0xc9a05e,
].map((hex) => new Color(hex));
const TOP_BANDS = [
  0x5d6a30, 0x72763a, 0x898044, 0x977f48, 0x6a6833,
].map((hex) => new Color(hex));

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

function smoothstep(edge0, edge1, x) {
  const t = clamp((x - edge0) / (edge1 - edge0), 0, 1);
  return t * t * (3 - 2 * t);
}

function fract(x) {
  return x - Math.floor(x);
}

/** Deterministic 2D hash in [0, 1), used to vary per-facet rock and grass colours. */
function hash2(x, y) {
  return fract(Math.sin(x * 127.1 + y * 311.7) * 43758.5453);
}

/** Small deterministic PRNG (mulberry32) for seeded boulders and spray origins. */
function mulberry32(seed) {
  let a = seed >>> 0;
  return function next() {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/**
 * Parse `{ flow: 0..1 }` (rows moving per hour, normalised) into the shape the
 * piece draws. Out-of-range numbers are clamped to [0, 1]; a missing or
 * non-finite flow is dropped and reads as 0 (dry rock face). `percent` is the
 * rounded 0..100 readout and `dry` is true at flow 0.
 */
export function parseFlow(data) {
  const isObj = Boolean(data) && typeof data === 'object' && !Array.isArray(data);
  if (!isObj) {
    return { flow: 0, percent: 0, dry: true, raw: 0, accepted: 0, dropped: 0, ignored: 1 };
  }
  const rawValue = data.flow;
  let num = NaN;
  if (typeof rawValue === 'number') num = rawValue;
  else if (typeof rawValue === 'string' && rawValue.trim() !== '') num = Number(rawValue);
  if (!Number.isFinite(num)) {
    return { flow: 0, percent: 0, dry: true, raw: 1, accepted: 0, dropped: 1, ignored: 0 };
  }
  const flow = clamp(num, 0, 1);
  return {
    flow,
    percent: Math.round(flow * 100),
    dry: flow <= 0.001,
    raw: 1,
    accepted: 1,
    dropped: 0,
    ignored: 0,
  };
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches L1-L7). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Tangent frame on the unit sphere at lat/lon: `normal` (local Y), `east`
 * (local X) and `north` (local Z). Right-handed, with a pole guard so the
 * frame stays finite at +/-90 degrees latitude.
 */
export function frameAt(lat, lon) {
  const normal = latLonToUnit(lat, lon);
  const ref = Math.abs(normal.y) > 0.999 ? new Vector3(1, 0, 0) : new Vector3(0, 1, 0);
  const east = new Vector3().crossVectors(normal, ref).normalize();
  const north = new Vector3().crossVectors(east, normal).normalize();
  return { normal, east, north };
}

/** Render-on-demand controller (same semantics as world_lab/pieces/rest). */
export function createOnDemandLoop(opts = {}) {
  const render = opts.render;
  if (typeof render !== 'function') throw new TypeError('createOnDemandLoop: render must be a function');
  const maxDeltaMs = Number.isFinite(opts.maxDeltaMs) && opts.maxDeltaMs > 0 ? opts.maxDeltaMs : 100;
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
    dirty = false;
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

/** Height of the mesa rim at angle `a` (radians around local Y, 0 = front +Z). */
function cliffHeight(a) {
  const notch = (center, depth, width) => {
    let d = a - center;
    while (d > Math.PI) d -= Math.PI * 2;
    while (d < -Math.PI) d += Math.PI * 2;
    return depth * Math.exp(-(d * d) / (width * width));
  };
  const base = CLIFF_H * (0.94 + 0.06 * Math.cos(a) + 0.03 * Math.sin(a * 3 + 0.4));
  return base - notch(FALLS[0].angle, 0.0017, 0.11) - notch(FALLS[1].angle, 0.0012, 0.09);
}

/** Top-edge plan radius: tighter at the front cliff, broader around the back. */
function baseRadius(a) {
  const back = smoothstep(1.05, Math.PI, Math.abs(a));
  return CLIFF_R + (R_BACK - CLIFF_R) * back;
}

/**
 * Radius of the cliff face at angle `a` and height fraction `t` (0 base, 1
 * rim): a talus flare at the base, six alternating sedimentary strata ledges,
 * and vertical flutes that fade toward the rim. Continuous in `a`, so the
 * full loop closes cleanly.
 */
function cliffRadius(a, t) {
  const b = clamp(t, 0, 1);
  const talus = 0.0046 * Math.pow(1 - b, 1.7);
  const bt = b * ARC_BANDS;
  const band = Math.min(ARC_BANDS - 1, Math.floor(bt));
  const within = bt - band;
  const ledge = 0.0013 * Math.sin(within * Math.PI) + 0.0008 * (band % 2 === 0 ? 1 : -1);
  const flute = 0.0016 * Math.sin(a * 9.0 + 0.45 * Math.sin(a * 3.1)) * (0.35 + 0.65 * (1 - b))
    + 0.0008 * Math.sin(a * 21.0 - b * 6.0);
  return baseRadius(a) + talus + ledge + flute;
}

/** Top-plan radius of the plateau rim at angle `a`. */
function topBoundaryRadius(a) {
  return cliffRadius(a, 1);
}

/** Analytic height of the plateau surface at angle `a`, radial fraction `rho`. */
function topYAt(a, rho) {
  const hc = CLIFF_H * 0.97;
  const blend = smoothstep(0, 0.55, rho);
  return cliffHeight(a) * blend + hc * (1 - blend) + MOUND * (1 - rho * rho);
}

/** A point on the cliff face: polar around local Y, y up from the local plain. */
function cliffPoint(a, t) {
  const r = cliffRadius(a, t);
  return [r * Math.sin(a), cliffHeight(a) * t, r * Math.cos(a)];
}

/** A point on the plateau top at angle `a` and radial fraction `rho` (0..1). */
function topPoint(a, rho) {
  const r = topBoundaryRadius(a) * rho;
  return [r * Math.sin(a), topYAt(a, rho), r * Math.cos(a)];
}

function rockFaceColor(t, a, seed) {
  const idx = clamp(Math.floor(t * ARC_BANDS + (hash2(seed, a * 2.1) - 0.5) * 0.7), 0, ARC_BANDS - 1);
  return ROCK_BANDS[idx].clone().multiplyScalar(0.82 + 0.30 * hash2(seed * 1.3 + 0.5, t * 7.0));
}

function topFaceColor(rho, a, seed) {
  const idx = Math.min(TOP_BANDS.length - 1, Math.floor(hash2(seed * 0.71 + a * 1.9, seed * 1.37 + rho * 5) * TOP_BANDS.length));
  const col = TOP_BANDS[idx].clone().multiplyScalar(0.84 + 0.28 * hash2(seed + 3.1, rho * 9.0));
  const rim = smoothstep(0.9, 1.0, rho);
  col.lerp(ROCK_BANDS[4], rim * 0.85);
  return col;
}

function addTri(positions, colors, a, b, c, color) {
  positions.push(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]);
  colors.push(color.r, color.g, color.b, color.r, color.g, color.b, color.r, color.g, color.b);
}

/**
 * Build the whole rock body as one non-indexed geometry: cliff wall around
 * the mesa (flat-shaded, per-facet strata colours), dome-topped plateau and
 * merged low-poly boulders. One material, one draw call.
 */
function buildRockGeometry() {
  const P = [];
  const C = [];
  const colors = [];

  // Cliff wall: full 360-degree loop so the mesa is closed from every angle.
  const grid = [];
  for (let iy = 0; iy <= ROWS_CLIFF; iy++) {
    const t = iy / ROWS_CLIFF;
    const row = [];
    for (let ia = 0; ia <= SEGMENTS_AROUND; ia++) {
      const a = -Math.PI + (ia / SEGMENTS_AROUND) * Math.PI * 2;
      row.push(cliffPoint(a, t));
    }
    grid.push(row);
  }
  for (let iy = 0; iy < ROWS_CLIFF; iy++) {
    const t0 = iy / ROWS_CLIFF;
    const t1 = (iy + 1) / ROWS_CLIFF;
    for (let ia = 0; ia < SEGMENTS_AROUND; ia++) {
      const aMid = -Math.PI + ((ia + 0.5) / SEGMENTS_AROUND) * Math.PI * 2;
      const p00 = grid[iy][ia];
      const p10 = grid[iy][ia + 1];
      const p01 = grid[iy + 1][ia];
      const p11 = grid[iy + 1][ia + 1];
      const tMid = (t0 + t1) / 2;
      const cA = rockFaceColor(tMid, aMid, ia * 0.37 + iy * 1.71);
      addTri(P, C, p00, p10, p11, cA);
      const cB = rockFaceColor(tMid, aMid, ia * 0.53 + iy * 0.91 + 0.4);
      addTri(P, C, p00, p11, p01, cB);
    }
  }

  // Plateau top: centre fan plus two ring strips, flat-shaded grass/earth patches.
  const seg = SEGMENTS_AROUND;
  const center = [0, topYAt(0, 0), 0];
  const ringFracs = [0.48, 0.78, 1.0];
  const rings = ringFracs.map((rho) => {
    const out = [];
    for (let ia = 0; ia <= seg; ia++) {
      const a = -Math.PI + (ia / seg) * Math.PI * 2;
      out.push(topPoint(a, rho));
    }
    return out;
  });
  for (let ia = 0; ia < seg; ia++) {
    const aMid = -Math.PI + ((ia + 0.5) / seg) * Math.PI * 2;
    const col = topFaceColor(0.24, aMid, ia * 0.61);
    addTri(P, C, center, rings[0][ia], rings[0][ia + 1], col);
  }
  for (let r = 0; r < ringFracs.length - 1; r++) {
    const inner = rings[r];
    const outer = rings[r + 1];
    const rhoMid = (ringFracs[r] + ringFracs[r + 1]) / 2;
    for (let ia = 0; ia < seg; ia++) {
      const aMid = -Math.PI + ((ia + 0.5) / seg) * Math.PI * 2;
      const A0 = inner[ia];
      const A1 = inner[ia + 1];
      const B0 = outer[ia];
      const B1 = outer[ia + 1];
      const cA = topFaceColor(rhoMid, aMid, ia * 0.43 + r * 2.3);
      addTri(P, C, A0, B0, A1, cA);
      const cB = topFaceColor(rhoMid, aMid, ia * 0.29 + r * 1.1 + 0.6);
      addTri(P, C, A1, B0, B1, cB);
    }
  }

  // Low-poly boulders: 12 around the base, 3 small ones on the plateau.
  const rng = mulberry32(0x11c11ff);
  const boulderSrc = new IcosahedronGeometry(1, 0);
  const boulderGeo = boulderSrc.index ? boulderSrc.toNonIndexed() : boulderSrc;
  const bp = boulderGeo.attributes.position;
  const faces = Math.floor(bp.count / 3);
  function addBoulder(cx, cy, cz, sx, sy, sz, yaw, shade) {
    const cyw = Math.cos(yaw);
    const syw = Math.sin(yaw);
    for (let f = 0; f < faces; f++) {
      const tri = [];
      for (let k = 0; k < 3; k++) {
        const i = f * 3 + k;
        const vx = bp.getX(i) * sx;
        const vy = bp.getY(i) * sy;
        const vz = bp.getZ(i) * sz;
        tri.push([cx + vx * cyw + vz * syw, cy + vy, cz - vx * syw + vz * cyw]);
      }
      const idx = clamp(Math.floor(hash2(f * 0.7, yaw * 3 + cx * 41) * 4) + 1, 0, ROCK_BANDS.length - 1);
      const col = ROCK_BANDS[idx].clone().multiplyScalar(shade * (0.82 + 0.26 * hash2(f * 1.9, cz * 57)));
      addTri(P, C, tri[0], tri[1], tri[2], col);
    }
  }
  let placed = 0;
  for (let i = 0; i < 40 && placed < 12; i++) {
    const a = -Math.PI + (i / 40) * Math.PI * 2 + (rng() - 0.5) * 0.09;
    const r = baseRadius(a) + 0.0042 + rng() * 0.0026;
    const x = r * Math.sin(a);
    const z = r * Math.cos(a);
    const uvx = (x - POOL_CX) / POOL_RX;
    const uvz = (z - POOL_CZ) / POOL_RZ;
    if (uvx * uvx + uvz * uvz < 1.12) continue;
    if (Math.hypot(x, z) > 0.0455) continue;
    const s = 0.0026 + rng() * 0.0032;
    addBoulder(x, 0.0010 + rng() * 0.0015, z, s, s * (0.72 + rng() * 0.4), s * (0.8 + rng() * 0.35), rng() * Math.PI, 0.78 + rng() * 0.2);
    placed++;
  }
  for (let i = 0; i < 3; i++) {
    const a = -2.1 + i * 1.75 + (rng() - 0.5) * 0.25;
    const rho = 0.5 + rng() * 0.26;
    const r = topBoundaryRadius(a) * rho;
    const x = r * Math.sin(a);
    const z = r * Math.cos(a);
    const y = topYAt(a, rho) + 0.0004;
    const s = 0.0017 + rng() * 0.0016;
    addBoulder(x, y, z, s, s * 0.8, s * 0.95, rng() * Math.PI, 0.9 + rng() * 0.12);
  }
  boulderSrc.dispose();
  if (boulderGeo !== boulderSrc) boulderGeo.dispose();

  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(P, 3));
  geo.setAttribute('aColor', new Float32BufferAttribute(C, 3));
  geo.computeVertexNormals();
  geo.computeBoundingSphere();
  return geo;
}

/**
 * Build both waterfall ribbons as one geometry. Each ribbon hugs the cliff
 * profile (plus a small outward offset that grows toward the bottom), with
 * UVs across (u) and down (v) the fall for the flow shader.
 */
function buildFallsGeometry() {
  const P = [];
  const U = [];
  const NS = 18;
  const NW = 4;
  function addVert(v, u) {
    P.push(v[0], v[1], v[2]);
    U.push(u[0], u[1]);
  }
  for (const fall of FALLS) {
    const aC = fall.angle;
    const yTop = cliffHeight(aC) - 0.0004;
    const yBottom = 0.0022;
    const wAngle = fall.halfWidth / Math.max(0.01, cliffRadius(aC, 0.55));
    const rows = [];
    for (let s = 0; s <= NS; s++) {
      const sv = s / NS;
      const y = yTop + (yBottom - yTop) * sv;
      const widen = 0.78 + 0.34 * sv;
      const row = [];
      for (let k = 0; k <= NW; k++) {
        const u = k / NW;
        const a = aC + (u - 0.5) * 2 * wAngle * widen;
        const t = clamp(y / cliffHeight(a), 0, 1);
        const r = cliffRadius(a, t) + 0.0018 + 0.0017 * sv * sv;
        row.push({ pos: [r * Math.sin(a), y, r * Math.cos(a)], uv: [u, sv] });
      }
      rows.push(row);
    }
    for (let s = 0; s < NS; s++) {
      for (let k = 0; k < NW; k++) {
        const p00 = rows[s][k];
        const p01 = rows[s + 1][k];
        const p10 = rows[s][k + 1];
        const p11 = rows[s + 1][k + 1];
        addVert(p00.pos, p00.uv); addVert(p01.pos, p01.uv); addVert(p10.pos, p10.uv);
        addVert(p10.pos, p10.uv); addVert(p01.pos, p01.uv); addVert(p11.pos, p11.uv);
      }
    }
  }
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(P, 3));
  geo.setAttribute('uv', new Float32BufferAttribute(U, 2));
  geo.computeBoundingSphere();
  return geo;
}

/** Build the two narrow streams that carry the pond over the lip into each fall. */
function buildStreamsGeometry() {
  const P = [];
  const U = [];
  const NS = 10;
  for (const fall of FALLS) {
    const aC = fall.angle;
    const rEnd = topBoundaryRadius(aC) + 0.0004;
    const rStart = 0.006;
    const rows = [];
    for (let s = 0; s <= NS; s++) {
      const sv = s / NS;
      const r = rStart + (rEnd - rStart) * sv;
      const rho = clamp(r / topBoundaryRadius(aC), 0, 1);
      const y = topYAt(aC, rho) + 0.0009;
      const halfW = 0.0015;
      const dA = Math.min(0.34, halfW / Math.max(r, 0.004));
      const aL = aC - dA;
      const aR = aC + dA;
      rows.push([
        { pos: [r * Math.sin(aL), y, r * Math.cos(aL)], uv: [0, sv] },
        { pos: [r * Math.sin(aR), y, r * Math.cos(aR)], uv: [1, sv] },
      ]);
    }
    for (let s = 0; s < NS; s++) {
      const p00 = rows[s][0];
      const p10 = rows[s][1];
      const p01 = rows[s + 1][0];
      const p11 = rows[s + 1][1];
      for (const [v, uv] of [[p00.pos, p00.uv], [p10.pos, p10.uv], [p01.pos, p01.uv], [p10.pos, p10.uv], [p11.pos, p11.uv], [p01.pos, p01.uv]]) {
        P.push(v[0], v[1], v[2]);
        U.push(uv[0], uv[1]);
      }
    }
  }
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(P, 3));
  geo.setAttribute('uv', new Float32BufferAttribute(U, 2));
  geo.computeBoundingSphere();
  return geo;
}

/** Build the small plateau pond as a two-ring ellipse fan sitting on the top. */
function buildPondGeometry() {
  const POND_CX = -0.004;
  const POND_CZ = 0.004;
  const RX = 0.0075;
  const RZ = 0.0052;
  const SEG = 28;
  const P = [];
  const U = [];
  function point(theta, rho) {
    const x = POND_CX + Math.cos(theta) * RX * rho;
    const z = POND_CZ + Math.sin(theta) * RZ * rho;
    const a = Math.atan2(x, z);
    const r = Math.hypot(x, z);
    const rhoTop = clamp(r / Math.max(0.001, topBoundaryRadius(a)), 0, 1);
    return [x, topYAt(a, rhoTop) + 0.0011, z];
  }
  const center = [POND_CX, topYAt(0, 0.002) + 0.0011, POND_CZ];
  const rings = [0.55, 1.0].map((rho) => {
    const out = [];
    for (let i = 0; i <= SEG; i++) out.push({ pos: point((i / SEG) * Math.PI * 2, rho), uv: [0.5 + 0.5 * rho * Math.cos((i / SEG) * Math.PI * 2), 0.5 + 0.5 * rho * Math.sin((i / SEG) * Math.PI * 2)] });
    return out;
  });
  function push(a, b, c, ua, ub, uc) {
    P.push(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]);
    U.push(ua[0], ua[1], ub[0], ub[1], uc[0], uc[1]);
  }
  for (let i = 0; i < SEG; i++) {
    push(center, rings[0][i + 1].pos, rings[0][i].pos, [0.5, 0.5], rings[0][i + 1].uv, rings[0][i].uv);
  }
  for (let r = 0; r < 1; r++) {
    for (let i = 0; i < SEG; i++) {
      const A0 = rings[r][i];
      const A1 = rings[r][i + 1];
      const B0 = rings[r + 1][i];
      const B1 = rings[r + 1][i + 1];
      push(A0.pos, B0.pos, A1.pos, A0.uv, B0.uv, A1.uv);
      push(A1.pos, B0.pos, B1.pos, A1.uv, B0.uv, B1.uv);
    }
  }
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(P, 3));
  geo.setAttribute('uv', new Float32BufferAttribute(U, 2));
  geo.computeBoundingSphere();
  return geo;
}

/** Build the base pool as an irregular ellipse fan in front of the cliff. */
function buildPoolGeometry() {
  const SEG = 32;
  const P = [];
  const U = [];
  function point(theta, rho) {
    const wob = 1 + 0.055 * rho * Math.sin(theta * 3 + 0.6);
    const x = POOL_CX + Math.cos(theta) * POOL_RX * rho * wob;
    const z = POOL_CZ + Math.sin(theta) * POOL_RZ * rho * wob;
    return { pos: [x, POOL_Y, z], uv: [Math.cos(theta) * rho * wob, Math.sin(theta) * rho * wob] };
  }
  const fracs = [0.4, 0.75, 1.0];
  const rings = fracs.map((rho) => {
    const out = [];
    for (let i = 0; i <= SEG; i++) out.push(point((i / SEG) * Math.PI * 2, rho));
    return out;
  });
  function push(a, b, c, ua, ub, uc) {
    P.push(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]);
    U.push(ua[0], ua[1], ub[0], ub[1], uc[0], uc[1]);
  }
  const center = { pos: [POOL_CX, POOL_Y, POOL_CZ], uv: [0, 0] };
  for (let i = 0; i < SEG; i++) {
    push(center.pos, rings[0][i + 1].pos, rings[0][i].pos, center.uv, rings[0][i + 1].uv, rings[0][i].uv);
  }
  for (let r = 0; r < rings.length - 1; r++) {
    for (let i = 0; i < SEG; i++) {
      const A0 = rings[r][i];
      const A1 = rings[r][i + 1];
      const B0 = rings[r + 1][i];
      const B1 = rings[r + 1][i + 1];
      push(A0.pos, B0.pos, A1.pos, A0.uv, B0.uv, A1.uv);
      push(A1.pos, B0.pos, B1.pos, A1.uv, B0.uv, B1.uv);
    }
  }
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(P, 3));
  geo.setAttribute('uv', new Float32BufferAttribute(U, 2));
  geo.computeBoundingSphere();
  return geo;
}

/** Build the spray particle cloud at the two fall impacts (one Points draw call). */
function buildSprayGeometry() {
  const rng = mulberry32(0x5a9a7);
  const positions = [];
  const seeds = [];
  for (let i = 0; i < SPRAY_TOTAL; i++) {
    const fall = i % 2 === 0 ? FALLS[0] : FALLS[1];
    const a = fall.angle;
    const base = cliffRadius(a, 0.08);
    const jitterA = (rng() - 0.5) * (fall.halfWidth / base) * 2.4;
    const r = base + 0.0022 + rng() * 0.0025;
    const aa = a + jitterA;
    positions.push(r * Math.sin(aa), 0.0026 + rng() * 0.0012, r * Math.cos(aa));
    seeds.push(rng(), rng(), rng(), rng());
  }
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(positions, 3));
  geo.setAttribute('aSeed', new Float32BufferAttribute(seeds, 4));
  return geo;
}

const ROCK_VERTEX = `
  attribute vec3 aColor;
  varying vec3 vColor;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vColor = aColor;
    vec4 world = modelMatrix * vec4(position, 1.0);
    vWorldW = world.xyz;
    vNormalW = normalize(mat3(modelMatrix) * normal);
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const ROCK_FRAGMENT = `
  uniform vec3 uKeyDir;
  uniform float uFlow;
  varying vec3 vColor;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec3 n = normalize(vNormalW);
    vec3 key = normalize(uKeyDir);
    float ndl = dot(n, key) * 0.5 + 0.5;
    float band = floor(ndl * 4.0) / 4.0 * 0.74 + 0.36;
    vec3 viewDir = normalize(cameraPosition - vWorldW);
    float rim = pow(1.0 - max(dot(n, viewDir), 0.0), 2.6);
    vec3 warm = vec3(1.0, 0.82, 0.54);
    vec3 wet = mix(vColor, vColor * vec3(0.55, 0.65, 0.85), 0.75 * uFlow);
    vec3 rgb = wet * (0.20 + 0.95 * band) + warm * rim * 0.30 + vColor * 0.06;
    gl_FragColor = vec4(rgb, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const FLOW_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const FLOW_FRAGMENT = `
  uniform float uTime;
  uniform float uFlow;
  uniform float uStreak;
  uniform float uSpeed;
  uniform float uFlowSpeed;
  uniform float uHalfWidth;
  uniform float uHalfWidthFlow;
  uniform float uAlpha;
  uniform float uFoamMix;
  uniform vec3 uDeep;
  uniform vec3 uFoam;
  varying vec2 vUv;
  void main() {
    float t = uTime * (uSpeed + uFlowSpeed * uFlow);
    float flowV = vUv.y * uStreak - t;
    float wob = sin(vUv.x * 9.0 + vUv.y * 4.0 + t * 0.6) * 0.7;
    float streak = 0.5 + 0.5 * sin((flowV + wob) * 6.2831853);
    float fine = 0.5 + 0.5 * sin((vUv.y * uStreak * 2.7 - t * 2.1) * 6.2831853 + vUv.x * 21.0);
    float foam = smoothstep(0.55, 0.92, streak * 0.62 + fine * 0.38 + 0.14 * uFlow + uFoamMix);
    float halfW = uHalfWidth + uHalfWidthFlow * uFlow;
    float across = 1.0 - smoothstep(halfW - 0.12, halfW, abs(vUv.x - 0.5));
    float ends = smoothstep(0.0, 0.045, vUv.y) * smoothstep(1.0, 0.92, vUv.y);
    vec3 water = mix(uDeep, vec3(0.62, 0.90, 0.97), 0.35 + 0.35 * streak);
    vec3 col = mix(water, uFoam, clamp(foam, 0.0, 1.0)) * (0.86 + 0.34 * uFlow);
    float alpha = across * ends * (uAlpha + 0.14 * uFlow) * smoothstep(0.0, 0.05, uFlow);
    if (alpha < 0.01) discard;
    gl_FragColor = vec4(col, clamp(alpha, 0.0, 0.98));
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const POOL_FRAGMENT = `
  uniform float uTime;
  uniform float uFlow;
  uniform vec3 uDeep;
  uniform vec3 uShallow;
  uniform vec3 uFoam;
  uniform vec3 uDry;
  varying vec2 vUv;
  void main() {
    float d = length(vUv);
    float edge = 1.0 - smoothstep(0.82, 1.0, d);
    float t = uTime * (0.8 + 2.0 * uFlow);
    float r1 = length(vUv - vec2(0.48, -0.42));
    float r2 = length(vUv - vec2(-0.72, -0.55));
    float rings = 0.55 + 0.45 * sin(r1 * 26.0 - t * 6.0) * exp(-r1 * 1.8)
                + 0.30 * sin(r2 * 30.0 - t * 5.2) * exp(-r2 * 2.2);
    float foam = smoothstep(0.62, 0.95, rings) * (0.30 + 0.70 * uFlow);
    vec3 water = mix(uDeep, uShallow, clamp(0.25 + 0.55 * rings, 0.0, 1.0));
    water = mix(water, uFoam, clamp(foam + 0.28 * exp(-r1 * 5.0) * (0.35 + 0.65 * uFlow), 0.0, 1.0));
    water *= 0.82 + 0.36 * uFlow;
    float wet = smoothstep(0.0, 0.10, uFlow);
    vec3 dry = uDry * (0.78 + 0.22 * rings);
    vec3 col = mix(dry, water, wet);
    float alpha = edge * mix(0.94, 0.88, wet);
    if (alpha < 0.01) discard;
    gl_FragColor = vec4(col, alpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const SPRAY_VERTEX = `
  attribute vec4 aSeed;
  uniform float uTime;
  uniform float uFlow;
  uniform float uPointScale;
  varying float vAlpha;
  varying float vHeat;
  void main() {
    float rate = 0.55 + 0.75 * uFlow;
    float phase = fract(aSeed.x + uTime * rate * (0.55 + 0.45 * aSeed.y));
    vec3 p = position;
    float spread = (aSeed.z - 0.5) * 2.0;
    p.x += spread * (0.0025 + 0.0095 * phase) * (0.55 + 0.55 * aSeed.w);
    p.z += 0.0020 + phase * (0.006 + 0.009 * (0.5 + 0.5 * aSeed.w));
    p.y += 0.0012 + phase * (0.010 + 0.010 * aSeed.y) - phase * phase * 0.0045;
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    float sz = (0.0013 + 0.0031 * aSeed.w) * (0.55 + 0.75 * phase) * (0.62 + 0.55 * uFlow);
    gl_PointSize = clamp(sz * uPointScale / max(0.05, -mv.z), 1.0, 52.0);
    vAlpha = smoothstep(0.0, 0.12, phase) * (1.0 - phase) * (0.32 + 0.68 * uFlow) * smoothstep(0.0, 0.05, uFlow);
    vHeat = aSeed.w;
  }
`;

const SPRAY_FRAGMENT = `
  varying float vAlpha;
  varying float vHeat;
  void main() {
    vec2 c = gl_PointCoord - vec2(0.5);
    float d = length(c);
    if (d > 0.5) discard;
    float a = pow(smoothstep(0.5, 0.02, d), 1.6) * vAlpha;
    vec3 col = mix(vec3(0.58, 0.88, 0.98), vec3(1.0, 0.98, 0.92), smoothstep(0.15, 0.75, vHeat));
    gl_FragColor = vec4(col, a);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

function makeFlowMaterial(cfg) {
  return new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uFlow: { value: 0 },
      uStreak: { value: cfg.streak },
      uSpeed: { value: cfg.speed },
      uFlowSpeed: { value: cfg.flowSpeed },
      uHalfWidth: { value: cfg.halfWidth },
      uHalfWidthFlow: { value: cfg.halfWidthFlow },
      uAlpha: { value: cfg.alpha },
      uFoamMix: { value: cfg.foamMix },
      uDeep: { value: new Color(cfg.deep) },
      uFoam: { value: new Color(0xeafcff) },
    },
    vertexShader: FLOW_VERTEX,
    fragmentShader: FLOW_FRAGMENT,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
}

const SETTLE_TIME = 0.65;
const UP = new Vector3(0, 1, 0);

function finiteNumber(value) {
  if (value === null || value === undefined || value === '') return 0;
  const n = Number(value);
  return Number.isFinite(n) ? n : 0;
}

function makeRockMaterial(keyDir) {
  return new ShaderMaterial({
    uniforms: { uKeyDir: { value: keyDir.clone() }, uFlow: { value: 0 } },
    vertexShader: ROCK_VERTEX,
    fragmentShader: ROCK_FRAGMENT,
  });
}

function makePondMaterial() {
  return new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uFlow: { value: 0 },
      uDeep: { value: new Color(0x1a3a5c) },
      uShallow: { value: new Color(0x4fa6d6) },
      uFoam: { value: new Color(0xeafcff) },
      uDry: { value: new Color(0x5a4a3a) },
    },
    vertexShader: FLOW_VERTEX.replace('vUv = uv;', 'vUv = uv;'),
    fragmentShader: POOL_FRAGMENT,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
}

function makePoolMaterial() {
  return new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uFlow: { value: 0 },
      uDeep: { value: new Color(0x0e2a44) },
      uShallow: { value: new Color(0x2f7fb0) },
      uFoam: { value: new Color(0xdaf4ff) },
      uDry: { value: new Color(0x3a2a1c) },
    },
    vertexShader: FLOW_VERTEX,
    fragmentShader: POOL_FRAGMENT,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
}

function makeSprayMaterial() {
  return new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uFlow: { value: 0 },
      uPointScale: { value: 0.12 },
    },
    vertexShader: SPRAY_VERTEX,
    fragmentShader: SPRAY_FRAGMENT,
    transparent: true,
    depthWrite: false,
    blending: AdditiveBlending,
  });
}

function countTriangles(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  const position = geometry.attributes.position;
  return geometry.index ? geometry.index.count / 3 : position.count / 3;
}

/**
 * Build the cliffs-and-waterfalls piece and attach its root group to `scene`.
 * Returns `{ setData, update, dispose, getStats, setMotion }`.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') {
    throw new TypeError('addPiece: scene with add() is required');
  }
  const lat = Number.isFinite(Number(opts.lat)) ? Number(opts.lat) : 0;
  const lon = Number.isFinite(Number(opts.lon)) ? Number(opts.lon) : 0;
  const scaleRaw = Number(opts.scale);
  const scale = Number.isFinite(scaleRaw) && scaleRaw > 0 ? scaleRaw : 1;
  const radiusRaw = Number(opts.radius);
  const radius = Number.isFinite(radiusRaw) && radiusRaw > 0 ? radiusRaw : 1;

  const normal = latLonToUnit(lat, lon);
  const root = new Group();
  root.name = 'L11-cliffs-waterfalls';
  root.position.copy(normal).multiplyScalar(radius);
  root.quaternion.setFromUnitVectors(UP, normal);
  root.scale.setScalar(scale);

  const geometries = [];
  const materials = [];
  const track = (geo, mat) => {
    if (geo) geometries.push(geo);
    if (mat) materials.push(mat);
  };

  const keyDir = new Vector3(0.6, 0.8, 0.5).normalize();

  // --- Rock body (cliff + plateau + boulders): one draw call --------------
  const rockGeo = buildRockGeometry();
  const rockMat = makeRockMaterial(keyDir);
  const rockMesh = new Mesh(rockGeo, rockMat);
  rockMesh.name = 'l11-rock';
  root.add(rockMesh);
  track(rockGeo, rockMat);

  // --- Waterfalls: two ribbons, one material, one draw call ---------------
  const fallsGeo = buildFallsGeometry();
  const fallsMat = makeFlowMaterial({
    streak: 26,
    speed: 0.55,
    flowSpeed: 1.35,
    halfWidth: 0.24,
    halfWidthFlow: 0.12,
    alpha: 0.58,
    foamMix: 0.12,
    deep: 0x0a2a4a,
  });
  const fallsMesh = new Mesh(fallsGeo, fallsMat);
  fallsMesh.name = 'l11-falls';
  fallsMesh.renderOrder = 2;
  root.add(fallsMesh);
  track(fallsGeo, fallsMat);

  // --- Streams: two ribbons from pond to falls ----------------------------
  const streamsGeo = buildStreamsGeometry();
  const streamsMat = makeFlowMaterial({
    streak: 14,
    speed: 0.4,
    flowSpeed: 0.9,
    halfWidth: 0.34,
    halfWidthFlow: 0.10,
    alpha: 0.52,
    foamMix: 0.08,
    deep: 0x1a4a7a,
  });
  const streamsMesh = new Mesh(streamsGeo, streamsMat);
  streamsMesh.name = 'l11-streams';
  streamsMesh.renderOrder = 2;
  root.add(streamsMesh);
  track(streamsGeo, streamsMat);

  // --- Pond on the plateau ----------------------------------------------
  const pondGeo = buildPondGeometry();
  const pondMat = makePondMaterial();
  const pondMesh = new Mesh(pondGeo, pondMat);
  pondMesh.name = 'l11-pond';
  pondMesh.renderOrder = 1;
  root.add(pondMesh);
  track(pondGeo, pondMat);

  // --- Pool at the base --------------------------------------------------
  const poolGeo = buildPoolGeometry();
  const poolMat = makePoolMaterial();
  const poolMesh = new Mesh(poolGeo, poolMat);
  poolMesh.name = 'l11-pool';
  poolMesh.renderOrder = 1;
  root.add(poolMesh);
  track(poolGeo, poolMat);

  // --- Spray particles at the fall impacts -------------------------------
  const sprayGeo = buildSprayGeometry();
  const sprayMat = makeSprayMaterial();
  const spray = new Points(sprayGeo, sprayMat);
  spray.name = 'l11-spray';
  spray.frustumCulled = false;
  spray.renderOrder = 3;
  root.add(spray);
  track(sprayGeo, sprayMat);

  const drawCalls = 6;
  const triangles = countTriangles(rockGeo) + countTriangles(fallsGeo) +
    countTriangles(streamsGeo) + countTriangles(pondGeo) +
    countTriangles(poolGeo) + countTriangles(sprayGeo);

  const state = {
    destroyed: false,
    flow: 0,
    targetFlow: 0,
    percent: 0,
    dry: true,
    time: 0,
    motion: false,
    motionLeft: 0,
  };

  function applyUniforms() {
    if (state.destroyed) return;
    const flow = state.flow;
    rockMat.uniforms.uFlow.value = flow;
    fallsMat.uniforms.uTime.value = state.time;
    fallsMat.uniforms.uFlow.value = flow;
    streamsMat.uniforms.uTime.value = state.time;
    streamsMat.uniforms.uFlow.value = flow;
    pondMat.uniforms.uTime.value = state.time;
    pondMat.uniforms.uFlow.value = flow;
    poolMat.uniforms.uTime.value = state.time;
    poolMat.uniforms.uFlow.value = flow;
    sprayMat.uniforms.uTime.value = state.time;
    sprayMat.uniforms.uFlow.value = flow;
  }

  function setData(data) {
    if (state.destroyed) return;
    const parsed = parseFlow(data);
    state.flow = parsed.flow;
    state.targetFlow = parsed.flow;
    state.percent = parsed.percent;
    state.dry = parsed.dry;
    state.motionLeft = Math.max(state.motionLeft, SETTLE_TIME);
    applyUniforms();
    if (typeof opts.onInvalidate === 'function') opts.onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      state.time += step * (0.7 + 1.1 * state.flow);
      if (!state.motion) {
        state.motionLeft = Math.max(0, state.motionLeft - step);
        if (state.motionLeft === 0) state.flow = state.targetFlow;
      }
      applyUniforms();
    }
    return state.motion || state.motionLeft > 0;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (state.motion) {
      state.motionLeft = 0;
    } else {
      state.motionLeft = Math.max(state.motionLeft, 0.25);
    }
    if (typeof opts.onInvalidate === 'function') opts.onInvalidate();
    return state.motion;
  }

  function getStats() {
    return {
      flow: state.flow,
      targetFlow: state.targetFlow,
      percent: state.percent,
      dry: state.dry,
      motion: state.motion,
      motionLeft: state.motionLeft,
      time: state.time,
      triangles,
      drawCalls,
      destroyed: state.destroyed,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    if (scene && typeof scene.remove === 'function') scene.remove(root);
    for (const g of geometries) {
      try { g.dispose(); } catch (e) { /* ignore */ }
    }
    for (const m of materials) {
      try { m.dispose(); } catch (e) { /* ignore */ }
    }
  }

  scene.add(root);

  return { setData, update, dispose, getStats, setMotion };
}
