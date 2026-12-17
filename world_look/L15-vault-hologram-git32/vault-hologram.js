// L15 the Vault hologram: a code-built vault strongroom with a floating holographic
// candle chart (up to MAX_CANDLES bars) and a gain line. Standalone three.js r186 WebGL2
// module. No global state, no timers, no network, no hub data, synthetic candles only.
//
// Study recipe credit (MIT, three.js r186):
//   studies/world-a-a8-landmarks-code-r2.md §4 Recipe #1 and §5: code-built near landmark
//   from LatheGeometry/primitives merged into static geometry, InstancedMesh for repeated
//   parts, ~0 per-frame CPU at rest.
//   studies/world-a-a8-landmarks-code-r1.md §3 #4 / §4 Recipe #1-2: placement along the
//   surface normal once (position = normal * radius; front rolled toward the camera).
//   studies/world-a-a7-perf-lite-r1.md §2 Recipe 1: render on demand, 0 frames at rest.
//   studies/world-a-a9-showcase-refs-r1.md §4/§5 and -r2.md §4/§5: ACES warm golden key.
//   three.js r186 sources/docs (fetched 2026-12-17 via Context7): InstancedMesh.setColorAt,
//   instanceColor.needsUpdate, CanvasTexture/map.needsUpdate, ShaderMaterial.
//
// Data shape passed to setData(data):
//   {
//     candles: [{ o, h, l, c }, ...],  // synthetic OHLC bars; last MAX_CANDLES (96) kept
//     gainPct: number                  // signed percent shown on the readout + gain line end
//   }
// A candle is drawn as a wick (low..high) and a body (open..close); rising bars glow
// teal-green, falling bars glow coral. The gain line plots the running close-to-close gain
// scaled so its last point is gainPct. setData starts a finite reveal; update(dt) returns
// true only while that reveal moves, then false so the host rests at 0 frames.
//
// API: addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }
//      opts: { lat = 0, lon = 0, scale = 1, planetRadius = 1 }

import * as THREE from 'three';

export const MAX_CANDLES = 96;
export const REVEAL_SECONDS = 1.4;

const DEG = Math.PI / 180;

// Chart plot rectangle in piece-local coordinates (planet radii at scale 1).
// The piece is ~0.095 wide and ~0.115 tall, inside the brief's 0.05-0.12 band.
const PLOT = {
  left: -0.036,
  right: 0.036,
  bottom: 0.0795,
  top: 0.1045,
};
PLOT.width = PLOT.right - PLOT.left;
PLOT.height = PLOT.top - PLOT.bottom;

const PANEL = { width: 0.078, height: 0.038, centerY: 0.096, z: 0.001 };

function isFiniteNumber(value) {
  return typeof value === 'number' && Number.isFinite(value);
}

function clamp(value, lo, hi) {
  return value < lo ? lo : value > hi ? hi : value;
}

function smoothstep(a, b, x) {
  const t = clamp((x - a) / (b - a), 0, 1);
  return t * t * (3 - 2 * t);
}

function easeOutCubic(t) {
  const u = 1 - clamp(t, 0, 1);
  return 1 - u * u * u;
}

/** Convert lat/lon degrees (planet radius 1 convention, Y up, lon 0 on +X) to a unit vector. */
export function latLonToUnit(lat, lon, out = new THREE.Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Validate the brief's data shape. Returns normalised candles (finite OHLC, high/low
 * repaired to cover open/close, the last MAX_CANDLES kept), a finite gainPct, and counts
 * of rejected malformed bars and overflow bars.
 */
export function parseData(data) {
  if (!data || typeof data !== 'object') {
    return { candles: [], gainPct: 0, rejected: 0, overflow: 0 };
  }
  const rawList = Array.isArray(data.candles) ? data.candles : [];
  const valid = [];
  let rejected = 0;
  for (const raw of rawList) {
    if (!raw || typeof raw !== 'object') {
      rejected += 1;
      continue;
    }
    const { o, h, l, c } = raw;
    if (!isFiniteNumber(o) || !isFiniteNumber(h) || !isFiniteNumber(l) || !isFiniteNumber(c)) {
      rejected += 1;
      continue;
    }
    const high = Math.max(h, o, c);
    const low = Math.min(l, o, c);
    valid.push({ o, h: high, l: low, c });
  }
  const overflow = Math.max(0, valid.length - MAX_CANDLES);
  const candles = overflow > 0 ? valid.slice(valid.length - MAX_CANDLES) : valid;
  const gainPct = isFiniteNumber(data.gainPct) ? data.gainPct : 0;
  return { candles, gainPct, rejected, overflow };
}

/**
 * Running close-to-close gain % across the candles, scaled so the last point is exactly
 * gainPct (the shared endpoint of the readout and the spark line). With fewer than two
 * candles it is the straight segment [0, gainPct].
 */
export function gainSeries(candles, gainPct) {
  const gp = isFiniteNumber(gainPct) ? gainPct : 0;
  const n = Array.isArray(candles) ? candles.length : 0;
  if (n < 2) return [0, gp];
  const base = candles[0].o;
  const denom = Math.abs(base) > 1e-12 ? Math.abs(base) : 1;
  const raw = candles.map((bar) => ((bar.c - base) / denom) * 100);
  const last = raw[n - 1];
  if (Math.abs(last) > 1e-9) {
    const scale = gp / last;
    return raw.map((value) => value * scale);
  }
  // Flat raw curve: keep a clean ramp from 0 to the reported gain.
  return raw.map((_, index) => (gp * index) / (n - 1));
}

// ---------------------------------------------------------------------------------------
// Code-built vault geometry: primitive parts merged into two static non-indexed meshes.
// ---------------------------------------------------------------------------------------

function makeMatrix(tx, ty, tz, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1) {
  return new THREE.Matrix4().compose(
    new THREE.Vector3(tx, ty, tz),
    new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)),
    new THREE.Vector3(sx, sy, sz),
  );
}

function makeBucket() {
  return { positions: [], normals: [], colors: [] };
}

function pushPart(bucket, geometry, matrix, color) {
  const g = geometry.index ? geometry.toNonIndexed() : geometry;
  if (matrix) g.applyMatrix4(matrix);
  if (!g.attributes.normal) g.computeVertexNormals();
  g.normalizeNormals();
  const pos = g.attributes.position.array;
  const nor = g.attributes.normal.array;
  const col = new Float32Array(pos.length);
  for (let i = 0; i < pos.length; i += 3) {
    col[i] = color.r;
    col[i + 1] = color.g;
    col[i + 2] = color.b;
  }
  bucket.positions.push(new Float32Array(pos));
  bucket.normals.push(new Float32Array(nor));
  bucket.colors.push(col);
  g.dispose();
  if (g !== geometry) geometry.dispose();
}

function mergeBucket(bucket) {
  let total = 0;
  for (const arr of bucket.positions) total += arr.length;
  const pos = new Float32Array(total);
  const nor = new Float32Array(total);
  const col = new Float32Array(total);
  let offset = 0;
  for (let i = 0; i < bucket.positions.length; i += 1) {
    pos.set(bucket.positions[i], offset);
    nor.set(bucket.normals[i], offset);
    col.set(bucket.colors[i], offset);
    offset += bucket.positions[i].length;
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  geo.computeBoundingBox();
  geo.computeBoundingSphere();
  return geo;
}

/**
 * Build the vault building from code primitives: a three-tier octagonal plinth, a drum with
 * brass ribs, cornice, lathe dome, front vault door (disc, ring, hub, spokes, bolts, glowing
 * seam), side glow slits, corner finials, steps and a roof projector emitter. Returns
 * `{ vault, trim }`: vertex-coloured lit geometry and bright emissive trim geometry.
 */
export function buildVaultGeometry() {
  const vault = makeBucket();
  const trim = makeBucket();

  const STONE_DARK = new THREE.Color(0x3e352f);
  const STONE_MID = new THREE.Color(0x5a4a3c);
  const STONE_LIGHT = new THREE.Color(0x76614a);
  const BRASS = new THREE.Color(0xc9933e);
  const BRASS_LIGHT = new THREE.Color(0xe3b568);
  const STEEL = new THREE.Color(0x1c2530);
  const STEEL_MID = new THREE.Color(0x303c4a);
  const GLOW_GOLD = new THREE.Color(0xffd489).multiplyScalar(2.1);
  const GLOW_CYAN = new THREE.Color(0x8ff6ff).multiplyScalar(2.2);

  const add = (bucket, geo, matrix, color) => pushPart(bucket, geo, matrix, color);
  const octSave = 8;

  // Three-tier octagonal plinth.
  add(vault, new THREE.CylinderGeometry(0.038, 0.042, 0.010, octSave), makeMatrix(0, 0.005, 0, 0, 22.5 * DEG, 0), STONE_DARK);
  add(vault, new THREE.CylinderGeometry(0.032, 0.036, 0.008, octSave), makeMatrix(0, 0.014, 0, 0, 22.5 * DEG, 0), STONE_MID);
  // Brass belt where the drum meets the plinth.
  add(vault, new THREE.CylinderGeometry(0.0318, 0.0318, 0.0022, 16), makeMatrix(0, 0.019, 0), BRASS);

  // Strongroom drum.
  add(vault, new THREE.CylinderGeometry(0.029, 0.031, 0.028, 16), makeMatrix(0, 0.032, 0), STONE_DARK);

  // Eight vertical brass ribs around the drum (ribs at 22.5 deg + k*45 deg).
  for (let k = 0; k < 8; k += 1) {
    const a = (22.5 + k * 45) * DEG;
    const r = 0.0298;
    add(
      vault,
      new THREE.BoxGeometry(0.0036, 0.024, 0.0026),
      makeMatrix(Math.sin(a) * r, 0.032, Math.cos(a) * r, 0, a, 0),
      BRASS,
    );
  }

  // Cornice ring and upper frieze.
  add(vault, new THREE.CylinderGeometry(0.035, 0.0295, 0.006, 16), makeMatrix(0, 0.049, 0), BRASS);
  add(vault, new THREE.CylinderGeometry(0.0295, 0.0305, 0.003, 16), makeMatrix(0, 0.0455, 0), STONE_MID);

  // Lathe dome.
  const domeProfile = [
    new THREE.Vector2(0.0, 0.0),
    new THREE.Vector2(0.0300, 0.0),
    new THREE.Vector2(0.0275, 0.006),
    new THREE.Vector2(0.0200, 0.012),
    new THREE.Vector2(0.0100, 0.0155),
    new THREE.Vector2(0.0, 0.0168),
  ];
  add(vault, new THREE.LatheGeometry(domeProfile, 16), makeMatrix(0, 0.052, 0), BRASS);
  add(vault, new THREE.TorusGeometry(0.0293, 0.0015, 5, 24), makeMatrix(0, 0.0525, 0, Math.PI / 2, 0, 0), BRASS_LIGHT);

  // Four corner finials on the cornice.
  for (const deg of [45, 135, 225, 315]) {
    const a = deg * DEG;
    add(
      vault,
      new THREE.ConeGeometry(0.0036, 0.010, 6),
      makeMatrix(Math.sin(a) * 0.0315, 0.0565, Math.cos(a) * 0.0315),
      BRASS_LIGHT,
    );
  }

  // Front steps (+Z).
  add(vault, new THREE.BoxGeometry(0.032, 0.004, 0.010), makeMatrix(0, 0.004, 0.041), STONE_LIGHT);
  add(vault, new THREE.BoxGeometry(0.038, 0.0025, 0.012), makeMatrix(0, 0.00125, 0.047), STONE_LIGHT);

  // Vault door assembly on the drum front (+Z), centred at y = 0.030.
  const doorY = 0.030;
  add(vault, new THREE.CylinderGeometry(0.016, 0.016, 0.007, 20), makeMatrix(0, doorY, 0.0315, Math.PI / 2, 0, 0), STEEL);
  add(vault, new THREE.TorusGeometry(0.0175, 0.0030, 6, 24), makeMatrix(0, doorY, 0.0345), BRASS);
  add(vault, new THREE.TorusGeometry(0.0112, 0.0011, 4, 20), makeMatrix(0, doorY, 0.0352), BRASS_LIGHT);
  add(vault, new THREE.CylinderGeometry(0.0050, 0.0058, 0.007, 12), makeMatrix(0, doorY, 0.0365, Math.PI / 2, 0, 0), BRASS_LIGHT);

  // Six spokes radiating from the hub to the inner ring.
  for (let k = 0; k < 6; k += 1) {
    const a = k * 60 * DEG;
    const spokeMat = new THREE.Matrix4()
      .makeTranslation(0, doorY, 0.036)
      .multiply(new THREE.Matrix4().makeRotationZ(a))
      .multiply(new THREE.Matrix4().makeTranslation(0, 0.0085, 0));
    add(vault, new THREE.BoxGeometry(0.0022, 0.010, 0.0018), spokeMat, BRASS);
  }

  // Eight bolt studs around the door face.
  for (let k = 0; k < 8; k += 1) {
    const a = (22.5 + k * 45) * DEG;
    add(
      vault,
      new THREE.SphereGeometry(0.0018, 6, 4),
      makeMatrix(Math.sin(a) * 0.0144, doorY + Math.cos(a) * 0.0144, 0.0356),
      BRASS_LIGHT,
    );
  }
  // Glowing door seam ring (trim).
  add(trim, new THREE.TorusGeometry(0.0148, 0.00075, 4, 24), makeMatrix(0, doorY, 0.0365), GLOW_GOLD);

  // Four glowing slits set into the drum sides (trim).
  for (const deg of [72, 108, -72, -108]) {
    const a = deg * DEG;
    const r = 0.0304;
    add(
      trim,
      new THREE.BoxGeometry(0.0026, 0.010, 0.0020),
      makeMatrix(Math.sin(a) * r, 0.034, Math.cos(a) * r, 0, a, 0),
      GLOW_GOLD,
    );
  }

  // Roof projector emitter: brass ring, three prongs and a glowing cyan lens.
  add(vault, new THREE.CylinderGeometry(0.0082, 0.0100, 0.0045, 12), makeMatrix(0, 0.0705, 0), BRASS);
  for (let k = 0; k < 3; k += 1) {
    const a = k * 120 * DEG;
    add(
      vault,
      new THREE.BoxGeometry(0.0016, 0.0065, 0.0016),
      makeMatrix(Math.sin(a) * 0.0072, 0.0725, Math.cos(a) * 0.0072, 0, a, 0),
      BRASS_LIGHT,
    );
  }
  add(trim, new THREE.SphereGeometry(0.0032, 10, 6), makeMatrix(0, 0.0732, 0), GLOW_CYAN);

  return { vault: mergeBucket(vault), trim: mergeBucket(trim) };
}

// ---------------------------------------------------------------------------------------
// Hologram helper geometry: hours of code-built chart layers.
// ---------------------------------------------------------------------------------------

function makeRgbColor(hex, mul = 1) {
  return new THREE.Color(hex).multiplyScalar(mul);
}

/** Build the static hologram grid/frame LineSegments geometry (one draw call). */
function buildGridGeometry() {
  const positions = [];
  const colors = [];
  const teal = makeRgbColor(0x4fd8e8, 0.55);
  const tealBright = makeRgbColor(0x7ef4ff, 0.95);
  const gold = makeRgbColor(0xffd489, 0.9);
  const z = 0.0012;

  const seg = (x0, y0, x1, y1, c) => {
    positions.push(x0, y0, z, x1, y1, z);
    colors.push(c.r, c.g, c.b, c.r, c.g, c.b);
  };

  // Plot frame.
  const L = PLOT.left;
  const R = PLOT.right;
  const B = PLOT.bottom;
  const T = PLOT.top;
  seg(L, B, R, B, tealBright);
  seg(L, T, R, T, tealBright);
  seg(L, B, L, T, tealBright);
  seg(R, B, R, T, tealBright);

  // Horizontal grid lines.
  for (let i = 1; i <= 3; i += 1) {
    const y = B + (PLOT.height * i) / 4;
    seg(L, y, R, y, teal);
  }
  // Vertical grid lines and bottom tick marks.
  const cols = 8;
  for (let i = 1; i < cols; i += 1) {
    const x = L + (PLOT.width * i) / cols;
    seg(x, B, x, T, teal);
  }
  for (let i = 0; i <= cols * 2; i += 1) {
    const x = L + (PLOT.width * i) / (cols * 2);
    seg(x, B, x, B - 0.0022, teal);
  }

  // Warm-gold corner brackets of the hologram panel.
  const pad = 0.0045;
  const arm = 0.009;
  const x0 = L - pad;
  const x1 = R + pad;
  const y0 = 0.0775;
  const y1 = 0.1145;
  const bracket = (x, y, sx, sy) => {
    seg(x, y, x + arm * sx, y, gold);
    seg(x, y, x, y + arm * sy, gold);
  };
  bracket(x0, y0, 1, 1);
  bracket(x1, y0, -1, 1);
  bracket(x0, y1, 1, -1);
  bracket(x1, y1, -1, -1);

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
  geo.computeBoundingSphere();
  return geo;
}

/**
 * Build the merged hologram panel + projector beam geometry with a per-vertex kind flag
 * (0 = panel, 1 = beam) so one additive ShaderMaterial draws both in a single call.
 */
function buildHoloShellGeometry() {
  const positions = [];
  const uvs = [];
  const kinds = [];

  const pushNonIndexed = (geometry, matrix, kind) => {
    const g = geometry.index ? geometry.toNonIndexed() : geometry;
    if (matrix) g.applyMatrix4(matrix);
    const pos = g.attributes.position.array;
    const uv = g.attributes.uv.array;
    for (let i = 0; i < pos.length; i += 3) {
      positions.push(pos[i], pos[i + 1], pos[i + 2]);
      kinds.push(kind);
    }
    for (let i = 0; i < uv.length; i += 2) uvs.push(uv[i], uv[i + 1]);
    g.dispose();
    if (g !== geometry) geometry.dispose();
  };

  // Hologram panel.
  const panel = new THREE.PlaneGeometry(PANEL.width, PANEL.height);
  pushNonIndexed(panel, makeMatrix(0, PANEL.centerY, PANEL.z), 0);

  // Projector beam: open cone flaring from the roof lens up to the panel bottom.
  const beam = new THREE.CylinderGeometry(0.024, 0.004, 0.008, 12, 1, true);
  pushNonIndexed(beam, makeMatrix(0, 0.0775, 0), 1);

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
  geo.setAttribute('aKind', new THREE.Float32BufferAttribute(kinds, 1));
  geo.computeBoundingSphere();
  return geo;
}

const HOLO_VERTEX = `
  attribute float aKind;
  varying vec2 vUv;
  varying float vKind;
  void main() {
    vUv = uv;
    vKind = aKind;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const HOLO_FRAGMENT = `
  uniform float uReveal;
  uniform float uScan;
  uniform vec3 uTint;
  varying vec2 vUv;
  varying float vKind;
  void main() {
    float isBeam = step(0.5, vKind);
    float lines = 0.55 + 0.45 * sin(vUv.y * 150.0 + uScan * 14.0);
    float sweep = exp(-pow((vUv.y - (1.0 - uScan)) * 10.0, 2.0));
    float edgePanel = smoothstep(0.0, 0.07, vUv.x) * smoothstep(0.0, 0.07, 1.0 - vUv.x)
                    * smoothstep(0.0, 0.10, vUv.y) * smoothstep(0.0, 0.10, 1.0 - vUv.y);
    float edgeBeam = smoothstep(0.0, 0.30, vUv.y) * smoothstep(0.0, 0.30, 1.0 - vUv.y);
    float edge = mix(edgePanel, edgeBeam, isBeam);
    float baseAlpha = mix(0.20 + 0.10 * lines, 0.20 + 0.08 * lines, isBeam);
    float alpha = (baseAlpha + 0.45 * sweep * (1.0 - 0.5 * isBeam)) * edge * uReveal;
    vec3 col = uTint * (0.75 + 0.45 * lines + 1.8 * sweep * (1.0 - 0.5 * isBeam));
    gl_FragColor = vec4(col, alpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

/** Build the gain line triangles: area fill to the 0% baseline, ribbon, and end diamond. */
function buildGainGeometry(series, gainPct) {
  const positions = [];
  const colors = [];
  const base = new THREE.Color(gainPct >= 0 ? 0xffd489 : 0xff7565);
  const fillColor = base.clone().multiplyScalar(0.30);
  const fillBase = base.clone().multiplyScalar(0.06);
  const lineColor = base.clone().multiplyScalar(1.35);
  const markerColor = base.clone().multiplyScalar(1.8);

  const values = series.length >= 2 ? series : [0, gainPct];
  const m = values.length;
  let gMin = 0;
  let gMax = 0;
  for (const v of values) {
    if (v < gMin) gMin = v;
    if (v > gMax) gMax = v;
  }
  if (gMax - gMin < 1e-9) {
    const pad = Math.max(Math.abs(gainPct), 1);
    gMin -= pad;
    gMax += pad;
  }
  const pad = (gMax - gMin) * 0.12;
  gMin -= pad;
  gMax += pad;
  const yOf = (v) => ((v - gMin) / (gMax - gMin)) * PLOT.height;
  const baseY = yOf(0);
  const xs = values.map((_, i) => (PLOT.width * i) / (m - 1));
  const ys = values.map((v) => yOf(v));

  const tri = (ax, ay, bx, by, cx, cy, ca, cb, cc) => {
    positions.push(ax, ay, 0, bx, by, 0, cx, cy, 0);
    colors.push(ca.r, ca.g, ca.b, cb.r, cb.g, cb.b, cc.r, cc.g, cc.b);
  };

  // Area fill between the curve and the 0% baseline.
  for (let i = 0; i < m - 1; i += 1) {
    const x0 = xs[i];
    const x1 = xs[i + 1];
    const y0 = ys[i];
    const y1 = ys[i + 1];
    tri(x0, baseY, x1, baseY, x1, y1, fillBase, fillBase, fillColor);
    tri(x0, baseY, x1, y1, x0, y0, fillBase, fillColor, fillColor);
  }

  // Ribbon along the curve (constant half width in piece units).
  const half = 0.00065;
  for (let i = 0; i < m - 1; i += 1) {
    const dx = xs[i + 1] - xs[i];
    const dy = ys[i + 1] - ys[i];
    const len = Math.hypot(dx, dy) || 1;
    const nx = (-dy / len) * half;
    const ny = (dx / len) * half;
    const ax = xs[i] - nx;
    const ay = ys[i] - ny;
    const bx = xs[i] + nx;
    const by = ys[i] + ny;
    const cx = xs[i + 1] - nx;
    const cy = ys[i + 1] - ny;
    const dx2 = xs[i + 1] + nx;
    const dy2 = ys[i + 1] + ny;
    tri(ax, ay, bx, by, dx2, dy2, lineColor, lineColor, lineColor);
    tri(ax, ay, dx2, dy2, cx, cy, lineColor, lineColor, lineColor);
  }

  // End diamond marker at (lastX, lastY).
  const ex = xs[m - 1];
  const ey = ys[m - 1];
  const r = 0.0019;
  tri(ex - r, ey, ex, ey + r, ex + r, ey, markerColor, markerColor, markerColor);
  tri(ex - r, ey, ex + r, ey, ex, ey - r, markerColor, markerColor, markerColor);

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
  geo.computeBoundingSphere();
  return geo;
}

function formatGain(gainPct) {
  const v = Math.abs(gainPct) < 0.05 ? 0 : gainPct;
  const sign = v > 0 ? '+' : '';
  return `${sign}${v.toFixed(1)}%`;
}

/**
 * addPiece: place one vault hologram on the planet surface at opts.lat/opts.lon.
 * Returns { setData, update, dispose } plus isAnimating() and stats() helpers.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') {
    throw new TypeError('addPiece: scene is required');
  }
  const options = opts && typeof opts === 'object' ? opts : {};
  const lat = isFiniteNumber(options.lat) ? clamp(options.lat, -90, 90) : 0;
  const lon = isFiniteNumber(options.lon) ? options.lon : 0;
  const scale = isFiniteNumber(options.scale) && options.scale > 0 ? options.scale : 1;
  const planetRadius = isFiniteNumber(options.planetRadius) && options.planetRadius > 0
    ? options.planetRadius
    : 1;

  const geometries = new Set();
  const materials = new Set();
  const textures = new Set();
  const trackGeo = (geo) => { geometries.add(geo); return geo; };
  const trackMat = (mat) => { materials.add(mat); return mat; };

  // --- placement frame: +Y = surface normal, +Z = tangent toward the camera -------------
  const up = latLonToUnit(lat, lon).clone();
  const anchor = up.clone().multiplyScalar(planetRadius);
  const fallbackEast = new THREE.Vector3().crossVectors(up, new THREE.Vector3(0, 1, 0));
  if (fallbackEast.lengthSq() < 1e-8) fallbackEast.set(1, 0, 0);
  fallbackEast.normalize();
  let front = fallbackEast.clone();
  if (camera && camera.position) {
    const toCam = new THREE.Vector3().subVectors(camera.position, anchor);
    const tangent = toCam.clone().sub(up.clone().multiplyScalar(toCam.dot(up)));
    if (tangent.lengthSq() > 1e-10) {
      front = tangent.normalize();
    }
  }
  const right = new THREE.Vector3().crossVectors(up, front).normalize();
  const basis = new THREE.Matrix4().makeBasis(right, up, front);
  const orientation = new THREE.Quaternion().setFromRotationMatrix(basis);

  const group = new THREE.Group();
  group.name = 'vault-hologram-piece';
  group.position.copy(anchor);
  group.quaternion.copy(orientation);
  group.scale.setScalar(scale);

  // --- vault building --------------------------------------------------------------------
  const { vault, trim } = buildVaultGeometry();
  trackGeo(vault);
  trackGeo(trim);
  const vaultMat = trackMat(new THREE.MeshStandardMaterial({
    vertexColors: true,
    roughness: 0.58,
    metalness: 0.42,
    emissive: 0x130c06,
    emissiveIntensity: 0.35,
  }));
  const trimMat = trackMat(new THREE.MeshBasicMaterial({
    vertexColors: true,
    toneMapped: true,
  }));
  const vaultMesh = new THREE.Mesh(vault, vaultMat);
  vaultMesh.name = 'vault-building';
  const trimMesh = new THREE.Mesh(trim, trimMat);
  trimMesh.name = 'vault-trim';
  group.add(vaultMesh, trimMesh);

  // --- hologram shell: panel + projector beam (one shader draw call) ---------------------
  const shellGeo = trackGeo(buildHoloShellGeometry());
  const holoMat = trackMat(new THREE.ShaderMaterial({
    uniforms: {
      uReveal: { value: 0 },
      uScan: { value: 0 },
      uTint: { value: new THREE.Color(0x58dff2) },
    },
    vertexShader: HOLO_VERTEX,
    fragmentShader: HOLO_FRAGMENT,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
  }));
  const shellMesh = new THREE.Mesh(shellGeo, holoMat);
  shellMesh.name = 'holo-shell';
  shellMesh.frustumCulled = false;
  group.add(shellMesh);

  // --- static grid / frame linework ------------------------------------------------------
  const gridGeo = trackGeo(buildGridGeometry());
  const lineMat = trackMat(new THREE.LineBasicMaterial({
    vertexColors: true,
    transparent: true,
    opacity: 0.85,
    blending: THREE.AdditiveBlending,
    depthWrite: false,
    toneMapped: true,
  }));
  const grid = new THREE.LineSegments(gridGeo, lineMat);
  grid.name = 'holo-grid';
  grid.frustumCulled = false;
  group.add(grid);

  // --- chart content pivoted on the 0% baseline so the reveal grows upward ----------------
  const chartPivot = new THREE.Group();
  chartPivot.name = 'chart-pivot';
  chartPivot.position.y = PLOT.bottom;
  group.add(chartPivot);

  const bodyGeo = trackGeo(new THREE.BoxGeometry(1, 1, 1));
  const candleMat = trackMat(new THREE.MeshBasicMaterial({
    color: 0xffffff,
    transparent: true,
    opacity: 0.92,
    blending: THREE.AdditiveBlending,
    depthWrite: false,
    toneMapped: true,
  }));
  const bodies = new THREE.InstancedMesh(bodyGeo, candleMat, MAX_CANDLES);
  bodies.name = 'candle-bodies';
  bodies.count = 0;
  bodies.frustumCulled = false;
  const wicks = new THREE.InstancedMesh(bodyGeo, candleMat, MAX_CANDLES);
  wicks.name = 'candle-wicks';
  wicks.count = 0;
  wicks.frustumCulled = false;

  const gainPivot = new THREE.Group();
  gainPivot.name = 'gain-pivot';
  gainPivot.position.x = PLOT.left;
  chartPivot.add(bodies, wicks, gainPivot);

  const gainMat = trackMat(new THREE.MeshBasicMaterial({
    vertexColors: true,
    transparent: true,
    opacity: 0.95,
    blending: THREE.AdditiveBlending,
    depthWrite: false,
    side: THREE.DoubleSide,
    toneMapped: true,
  }));
  const gainMesh = new THREE.Mesh(trackGeo(new THREE.BufferGeometry()), gainMat);
  gainMesh.name = 'gain-line';
  gainMesh.frustumCulled = false;
  gainPivot.add(gainMesh);

  // --- canvas text readout (skipped when there is no DOM, e.g. Node self-tests) ----------
  let readoutCanvas = null;
  let readoutCtx = null;
  let readoutTex = null;
  let readoutMat = null;
  let readoutMesh = null;
  if (typeof document !== 'undefined' && typeof document.createElement === 'function') {
    readoutCanvas = document.createElement('canvas');
    readoutCanvas.width = 1024;
    readoutCanvas.height = 128;
    readoutCtx = readoutCanvas.getContext('2d');
    readoutTex = new THREE.CanvasTexture(readoutCanvas);
    readoutTex.colorSpace = THREE.SRGBColorSpace;
    readoutTex.minFilter = THREE.LinearFilter;
    readoutTex.magFilter = THREE.LinearFilter;
    readoutTex.generateMipmaps = false;
    textures.add(readoutTex);
    readoutMat = trackMat(new THREE.MeshBasicMaterial({
      map: readoutTex,
      transparent: true,
      depthWrite: false,
      toneMapped: false,
      side: THREE.DoubleSide,
    }));
    const readoutGeo = trackGeo(new THREE.PlaneGeometry(0.074, 0.00925));
    readoutMesh = new THREE.Mesh(readoutGeo, readoutMat);
    readoutMesh.name = 'gain-readout';
    readoutMesh.position.set(0, 0.1095, 0.0026);
    readoutMesh.frustumCulled = false;
    group.add(readoutMesh);
  }

  function drawReadout(candleCount, gainPct) {
    if (!readoutCtx || !readoutTex) return;
    const ctx = readoutCtx;
    ctx.clearRect(0, 0, 1024, 128);
    ctx.textBaseline = 'middle';
    const positive = gainPct >= 0;
    ctx.fillStyle = positive ? '#ffd98f' : '#ff8a70';
    ctx.font = 'bold 88px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
    ctx.textAlign = 'left';
    ctx.fillText(formatGain(gainPct), 10, 68);
    ctx.fillStyle = '#9df4ff';
    ctx.font = '44px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
    ctx.textAlign = 'right';
    const bars = `${candleCount} ${candleCount === 1 ? 'BAR' : 'BARS'} · SYNTHETIC`;
    ctx.fillText(bars, 1014, 72);
    readoutTex.needsUpdate = true;
  }

  // --- state ------------------------------------------------------------------------------
  let disposed = false;
  let animating = false;
  let reveal = 1;
  let stateCandles = [];
  let stateGainPct = 0;
  let stateRejected = 0;
  let stateOverflow = 0;

  const tmpPos = new THREE.Vector3();
  const tmpQuat = new THREE.Quaternion();
  const tmpScale = new THREE.Vector3();
  const tmpMat = new THREE.Matrix4();
  const upColor = new THREE.Color(0x62f5d8);
  const downColor = new THREE.Color(0xff7a5e);
  const wickUp = new THREE.Color(0x62f5d8).multiplyScalar(0.8);
  const wickDown = new THREE.Color(0xff7a5e).multiplyScalar(0.8);

  function applyReveal(value) {
    const r = clamp(value, 0, 1);
    const grow = 0.02 + 0.98 * easeOutCubic(clamp(r * 1.12, 0, 1));
    chartPivot.scale.y = r >= 1 ? 1 : grow;
    const lineP = clamp((r - 0.12) / 0.88, 0, 1);
    gainPivot.scale.x = r >= 1 ? 1 : Math.max(0.015, easeOutCubic(lineP));
    holoMat.uniforms.uReveal.value = smoothstep(0, 0.45, r);
    holoMat.uniforms.uScan.value = r * 1.15;
    if (readoutMat) readoutMat.opacity = smoothstep(0.35, 0.9, r);
  }

  function rebuildChart() {
    const n = stateCandles.length;
    // Candle price range.
    let lo = Infinity;
    let hi = -Infinity;
    for (const bar of stateCandles) {
      if (bar.l < lo) lo = bar.l;
      if (bar.h > hi) hi = bar.h;
    }
    if (!Number.isFinite(lo) || !Number.isFinite(hi)) {
      lo = 0;
      hi = 1;
    }
    if (hi - lo < 1e-9) {
      const pad = Math.max(Math.abs(hi) * 0.01, 0.01);
      lo -= pad;
      hi += pad;
    } else {
      const pad = (hi - lo) * 0.05;
      lo -= pad;
      hi += pad;
    }

    bodies.count = n;
    wicks.count = n;
    const slotW = n > 0 ? PLOT.width / n : 0;
    const bodyW = Math.max(slotW * 0.62, 0.00025);
    const wickW = Math.max(slotW * 0.13, 0.00016);
    const yOf = (v) => ((v - lo) / (hi - lo)) * PLOT.height;
    for (let i = 0; i < n; i += 1) {
      const bar = stateCandles[i];
      const up = bar.c >= bar.o;
      const x = PLOT.left + slotW * (i + 0.5);
      const yOpen = yOf(bar.o);
      const yClose = yOf(bar.c);
      const bodyBottom = Math.min(yOpen, yClose);
      const bodyH = Math.max(Math.abs(yClose - yOpen), 0.00055);
      const bodyMid = bodyBottom + bodyH / 2;
      const yLow = yOf(bar.l);
      const yHigh = yOf(bar.h);
      const wickH = Math.max(yHigh - yLow, 0.0004);
      const wickMid = yLow + wickH / 2;

      tmpPos.set(x, bodyMid, 0.0019);
      tmpQuat.identity();
      tmpScale.set(bodyW, bodyH, 0.0016);
      tmpMat.compose(tmpPos, tmpQuat, tmpScale);
      bodies.setMatrixAt(i, tmpMat);
      bodies.setColorAt(i, up ? upColor : downColor);

      tmpPos.set(x, wickMid, 0.0011);
      tmpScale.set(wickW, wickH, 0.0012);
      tmpMat.compose(tmpPos, tmpQuat, tmpScale);
      wicks.setMatrixAt(i, tmpMat);
      wicks.setColorAt(i, up ? wickUp : wickDown);
    }
    bodies.instanceMatrix.needsUpdate = true;
    wicks.instanceMatrix.needsUpdate = true;
    if (bodies.instanceColor) bodies.instanceColor.needsUpdate = true;
    if (wicks.instanceColor) wicks.instanceColor.needsUpdate = true;
    bodies.computeBoundingSphere();
    wicks.computeBoundingSphere();

    // Gain line geometry (replaces the previous buffer).
    const series = gainSeries(stateCandles, stateGainPct);
    const nextGain = trackGeo(buildGainGeometry(series, stateGainPct));
    const oldGain = gainMesh.geometry;
    gainMesh.geometry = nextGain;
    if (oldGain && oldGain !== nextGain) {
      geometries.delete(oldGain);
      oldGain.dispose();
    }

    drawReadout(n, stateGainPct);
  }

  function setData(data) {
    if (disposed) return;
    const parsed = parseData(data);
    stateCandles = parsed.candles;
    stateGainPct = parsed.gainPct;
    stateRejected = parsed.rejected;
    stateOverflow = parsed.overflow;
    rebuildChart();
    reveal = 0;
    animating = true;
    applyReveal(0);
  }

  function update(dt) {
    if (disposed || !animating) return false;
    const step = isFiniteNumber(dt) && dt > 0 ? dt : 0;
    reveal = Math.min(1, reveal + step / REVEAL_SECONDS);
    applyReveal(reveal);
    if (reveal >= 1) {
      animating = false;
      return false;
    }
    return true;
  }

  function stats() {
    let triangles = 0;
    let drawCalls = 0;
    group.traverse((obj) => {
      if (!obj.isMesh && !obj.isLine && !obj.isLineSegments && !obj.isPoints) return;
      drawCalls += 1;
      if (obj.isMesh && obj.geometry && obj.geometry.attributes.position) {
        const pos = obj.geometry.attributes.position;
        const tris = obj.geometry.index ? obj.geometry.index.count / 3 : pos.count / 3;
        const instances = obj.isInstancedMesh ? obj.count : 1;
        triangles += tris * instances;
      }
    });
    return {
      candles: stateCandles.length,
      rejected: stateRejected,
      overflow: stateOverflow,
      gainPct: stateGainPct,
      animating,
      reveal,
      triangles: Math.round(triangles),
      drawCalls,
      maxCandles: MAX_CANDLES,
    };
  }

  function dispose() {
    if (disposed) return;
    disposed = true;
    animating = false;
    if (group.parent) group.parent.remove(group);
    for (const geo of geometries) geo.dispose();
    for (const mat of materials) mat.dispose();
    for (const tex of textures) tex.dispose();
    geometries.clear();
    materials.clear();
    textures.clear();
    group.clear();
  }

  scene.add(group);

  return {
    setData,
    update,
    dispose,
    isAnimating: () => animating,
    stats,
  };
}
