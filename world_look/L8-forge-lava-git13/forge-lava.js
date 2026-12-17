/**
 * L8 look piece: the Forge's lava.
 *
 * A code-built foundry (hall, annex, gantry mast + jib + crucible, eight smoke
 * stacks), lava rivers and pools with an animated emissive shader, a warm ground
 * glow, drifting embers and up to eight smoke columns built as one Points cloud.
 * Nothing here is hub data, global state or network I/O: every visual comes from
 * `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 * Data shape: `{ heat: 0..1, jobs: n }`.
 *   - `heat` drives lava brightness and flow speed (and furnace/stack glow);
 *   - the smoke columns number `min(jobs, 8)`.
 *
 * Placement: the piece sits at one point on a planet of radius 1, given by
 * `opts = { lat, lon, scale }`; it is about 0.11 across and never wider than 0.12.
 * `update(dt)` returns true only while something still moves, so the app rests at
 * 0 frames once the settle finishes and motion is off.
 */
import {
  AdditiveBlending,
  BoxGeometry,
  BufferGeometry,
  CircleGeometry,
  Color,
  CylinderGeometry,
  DoubleSide,
  Float32BufferAttribute,
  Group,
  IcosahedronGeometry,
  InstancedMesh,
  Matrix4,
  Mesh,
  MeshStandardMaterial,
  NormalBlending,
  Object3D,
  Points,
  Quaternion,
  ShaderMaterial,
  Shape,
  ShapeGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;

/** Largest number of smoke columns the forge can draw (`min(jobs, 8)`). */
export const MAX_SMOKE_COLUMNS = 8;
/** Number of puffs in each smoke column. */
export const SMOKE_PUFFS = 10;
/** Number of embers drifting above the lava. */
export const EMBER_COUNT = 48;
/** Seconds the heat eases from its old value to the new one after setData. */
export const SETTLE_TIME = 0.9;

const LAVA_FLOW_MIN = 0.25;
const LAVA_FLOW_MAX = 2.0;
const BASE_TOP_Y = 0.0044;
const LAVA_Y = 0.0050;
const TERRACE_TOP_Y = 0.0092;

/** Eight smoke stacks ordered tallest to shortest; the first min(jobs, 8) smoke. */
const STACKS = [
  { x: -0.021, z: -0.019, base: 0.0290, top: 0.066, r: 0.0042 },
  { x: -0.012, z: -0.022, base: 0.0290, top: 0.060, r: 0.0040 },
  { x: -0.002, z: -0.018, base: 0.0290, top: 0.055, r: 0.0036 },
  { x: -0.023, z: -0.009, base: 0.0290, top: 0.049, r: 0.0032 },
  { x: 0.003, z: -0.010, base: 0.0290, top: 0.046, r: 0.0030 },
  { x: 0.013, z: -0.014, base: 0.0178, top: 0.039, r: 0.0026 },
  { x: 0.024, z: -0.004, base: BASE_TOP_Y, top: 0.034, r: 0.0028 },
  { x: -0.028, z: -0.014, base: BASE_TOP_Y, top: 0.031, r: 0.0028 },
];

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

function moveToward(value, target, maxStep) {
  if (value < target) return Math.min(target, value + maxStep);
  if (value > target) return Math.max(target, value - maxStep);
  return target;
}

/** Deterministic small PRNG so the demo still is repeatable (no Math.random). */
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

/**
 * Parse a forge row into the shape the piece draws.
 *
 * `heat` is clamped to [0, 1] (non-finite or missing becomes 0); `jobs` is a
 * non-negative integer (fractional values floor, non-finite becomes 0);
 * `smokeColumns` is `min(jobs, MAX_SMOKE_COLUMNS)`.
 */
export function parseForge(data) {
  const row = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  const heatNum = row.heat === null || row.heat === undefined || row.heat === '' ? 0 : Number(row.heat);
  const jobsNum = row.jobs === null || row.jobs === undefined || row.jobs === '' ? 0 : Number(row.jobs);
  const heat = Number.isFinite(heatNum) ? clamp(heatNum, 0, 1) : 0;
  const jobs = Number.isFinite(jobsNum) ? Math.max(0, Math.floor(jobsNum)) : 0;
  const smokeColumns = Math.min(jobs, MAX_SMOKE_COLUMNS);
  return { heat, jobs, smokeColumns };
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches L1/L18). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Tangent basis at a lat/lon on the unit sphere: `normal` (up), `right` (east)
 * and `front` (right x normal), a right-handed frame the demo uses for its camera.
 */
export function basisAt(lat, lon) {
  const normal = latLonToUnit(lat, lon);
  const right = new Vector3().crossVectors(new Vector3(0, 1, 0), normal);
  if (right.lengthSq() < 1e-8) right.set(1, 0, 0);
  right.normalize();
  const front = new Vector3().crossVectors(right, normal).normalize();
  return { normal, right, front };
}

/**
 * Render-on-demand loop controller (same semantics as world_lab/pieces/rest):
 * renders only while the render callback returns true or an invalidate is pending.
 */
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

// ---------------------------------------------------------------------------
// Shaders
// ---------------------------------------------------------------------------

const LAVA_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

// Flowing magma: dark cooled crust plates with bright warped veins. uHeat raises
// both the brightness and the hot-core mix; uTime advances faster with heat.
const LAVA_FRAGMENT = `
  uniform float uTime;
  uniform float uHeat;
  varying vec2 vUv;

  float hash21(vec2 p) {
    p = fract(p * vec2(123.34, 345.45));
    p += dot(p, p + 34.345);
    return fract(p.x * p.y);
  }
  float vnoise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    vec2 u = f * f * (3.0 - 2.0 * f);
    float a = hash21(i);
    float b = hash21(i + vec2(1.0, 0.0));
    float c = hash21(i + vec2(0.0, 1.0));
    float d = hash21(i + vec2(1.0, 1.0));
    return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
  }
  float fbm(vec2 p) {
    float s = 0.0;
    float a = 0.5;
    for (int i = 0; i < 4; i++) {
      s += a * vnoise(p);
      p = p * 2.03 + vec2(11.3, 7.1);
      a *= 0.5;
    }
    return s;
  }

  void main() {
    float t = uTime;
    vec2 p = vUv * 1.45;
    vec2 warp = vec2(
      fbm(p + vec2(0.0, -t * 0.55)),
      fbm(p + vec2(5.2, -t * 0.42 + 3.1))
    );
    float n = fbm(p * 1.35 + warp * 1.15 + vec2(0.0, -t * 0.35));
    float ridge = 1.0 - abs(2.0 * n - 1.0);
    float heat = clamp(uHeat, 0.0, 1.0);

    float crack = smoothstep(0.52, 0.92, ridge);
    float pool = smoothstep(0.30, 0.78, n + 0.18 * heat);

    vec3 crust = vec3(0.075, 0.012, 0.006);
    vec3 deep = vec3(0.62, 0.055, 0.008);
    vec3 orange = vec3(1.55, 0.42, 0.035);
    vec3 hot = vec3(2.25, 1.42, 0.46);

    vec3 vein = mix(deep, orange, smoothstep(0.05, 0.72, heat));
    vein = mix(vein, hot, smoothstep(0.55, 1.0, heat) * smoothstep(0.35, 0.9, pool));

    float molten = clamp(pool * (0.35 + 0.75 * heat) + crack * (0.35 + 0.35 * heat), 0.0, 1.0);
    vec3 col = mix(crust, vein, molten);
    col += hot * pow(ridge, 5.0) * (0.12 + 0.85 * heat);
    col *= 0.32 + 1.15 * heat;

    gl_FragColor = vec4(col, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const HALO_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const HALO_FRAGMENT = `
  uniform float uHeat;
  uniform float uTime;
  varying vec2 vUv;
  void main() {
    float r = length(vUv - vec2(0.5)) * 2.0;
    float fall = pow(max(0.0, 1.0 - r), 2.2);
    float pulse = 0.92 + 0.08 * sin(uTime * 2.4 + r * 5.0);
    vec3 col = mix(vec3(1.0, 0.24, 0.03), vec3(1.0, 0.58, 0.16), clamp(uHeat, 0.0, 1.0));
    float a = fall * (0.08 + 0.55 * clamp(uHeat, 0.0, 1.0)) * pulse;
    gl_FragColor = vec4(col, a);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

// Emissive furnace/window/stack-top material: dim ember when cold, bright gold when hot.
const HEAT_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    vec4 world = vec4(position, 1.0);
    #ifdef USE_INSTANCING
      world = instanceMatrix * world;
    #endif
    world = modelMatrix * world;
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const HEAT_FRAGMENT = `
  uniform float uHeat;
  uniform vec3 uDim;
  uniform vec3 uHot;
  uniform float uGain;
  varying vec2 vUv;
  void main() {
    float h = clamp(uHeat, 0.0, 1.0);
    vec3 col = mix(uDim, uHot, h) * uGain * (0.45 + 0.85 * h);
    gl_FragColor = vec4(col, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

// Smoke columns: one Points cloud, all animation in the vertex shader (uTime).
// uJobs hides columns with index >= min(jobs, 8) by zeroing size and alpha.
const SMOKE_VERTEX = `
  uniform float uTime;
  uniform float uJobs;
  uniform float uViewportH;
  attribute vec4 aSeed;
  attribute float aCol;
  varying float vAlpha;
  varying float vLife;
  void main() {
    float active = step(aCol + 0.5, uJobs);
    float speed = 0.20 + 0.09 * aSeed.z;
    float life = fract(uTime * speed + aSeed.x);
    vec3 p = position;
    p.y += life * 0.052;
    p.x += life * life * 0.015 + sin(aSeed.y * 6.2831 + life * 4.0) * 0.0045 * life;
    p.z += life * life * 0.005 + cos(aSeed.y * 5.1 + life * 3.4) * 0.0040 * life;
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    float size = mix(0.0075, 0.024, life) * (0.85 + 0.30 * aSeed.w);
    gl_PointSize = active * size * uViewportH * projectionMatrix[1][1] * 0.5 / max(0.001, -mv.z);
    float fade = smoothstep(0.0, 0.10, life) * (1.0 - smoothstep(0.55, 1.0, life));
    vAlpha = fade * active * (0.62 + 0.26 * (1.0 - life));
    vLife = life;
  }
`;

const SMOKE_FRAGMENT = `
  varying float vAlpha;
  varying float vLife;
  void main() {
    float d = length(gl_PointCoord - vec2(0.5)) * 2.0;
    float soft = smoothstep(1.0, 0.15, d);
    if (soft * vAlpha <= 0.001) discard;
    vec3 warm = vec3(1.05, 0.46, 0.18);
    vec3 cool = vec3(0.56, 0.50, 0.46);
    vec3 col = mix(warm, cool, smoothstep(0.0, 0.26, vLife));
    gl_FragColor = vec4(col, soft * vAlpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const EMBER_VERTEX = `
  uniform float uTime;
  uniform float uHeat;
  uniform float uViewportH;
  attribute vec4 aSeed;
  varying float vAlpha;
  void main() {
    float life = fract(uTime * (0.35 + 0.35 * aSeed.y) + aSeed.x);
    vec3 p = position;
    p.y += 0.002 + life * (0.016 + 0.022 * aSeed.w);
    p.x += sin(aSeed.z * 6.2831 + life * 5.0) * 0.006 * life + (aSeed.y - 0.5) * 0.010 * life;
    p.z += cos(aSeed.z * 4.7 + life * 4.2) * 0.006 * life;
    vec4 mv = modelViewMatrix * vec4(p, 1.0);
    gl_Position = projectionMatrix * mv;
    float size = mix(0.0019, 0.0008, life);
    gl_PointSize = max(1.0, size * uViewportH * projectionMatrix[1][1] * 0.5 / max(0.001, -mv.z));
    vAlpha = (0.20 + 0.80 * clamp(uHeat, 0.0, 1.0)) * smoothstep(0.0, 0.12, life) * (1.0 - smoothstep(0.55, 1.0, life));
  }
`;

const EMBER_FRAGMENT = `
  uniform float uHeat;
  varying float vAlpha;
  void main() {
    float d = length(gl_PointCoord - vec2(0.5)) * 2.0;
    float soft = smoothstep(1.0, 0.1, d);
    if (soft * vAlpha <= 0.001) discard;
    vec3 col = mix(vec3(1.0, 0.36, 0.06), vec3(2.0, 1.2, 0.42), clamp(uHeat, 0.0, 1.0));
    gl_FragColor = vec4(col, soft * vAlpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

// ---------------------------------------------------------------------------
// Geometry helpers
// ---------------------------------------------------------------------------

/** Irregular lava pool fan on the XZ plane, uv in local units for the shader. */
function makePoolGeometry(cx, cz, radius, seed, y = LAVA_Y, uvScale = 40) {
  const lobes = 16;
  const positions = [cx, y, cz];
  const uvs = [0, 0];
  const indices = [];
  for (let i = 0; i < lobes; i++) {
    const a = (i / lobes) * TAU;
    const wobble = 1 + 0.13 * Math.sin(a * 3 + seed) + 0.07 * Math.sin(a * 5 + seed * 2.1);
    const r = radius * wobble;
    const x = cx + Math.cos(a) * r;
    const z = cz + Math.sin(a) * r;
    positions.push(x, y, z);
    uvs.push((x - cx) * uvScale, (z - cz) * uvScale);
  }
  for (let i = 0; i < lobes; i++) {
    const a = 1 + i;
    const b = 1 + ((i + 1) % lobes);
    indices.push(0, b, a);
  }
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(positions, 3));
  geo.setAttribute('uv', new Float32BufferAttribute(uvs, 2));
  geo.setIndex(indices);
  return geo;
}

/** Curved lava ribbon along XZ control points with tapering half-widths. */
function makeRiverGeometry(pointsXZ, halfWidths, y = LAVA_Y, segments = 28, uvScale = 40) {
  const pts = pointsXZ.map(([x, z]) => new Vector3(x, y, z));
  // Catmull-Rom interpolation in plain JS keeps the ribbon math dependency-free.
  const curvePoint = (t) => {
    const n = pts.length - 1;
    const f = clamp(t, 0, 1) * n;
    const i = Math.min(n - 1, Math.floor(f));
    const u = f - i;
    const p0 = pts[Math.max(0, i - 1)];
    const p1 = pts[i];
    const p2 = pts[Math.min(n, i + 1)];
    const p3 = pts[Math.min(n, i + 2)];
    const u2 = u * u;
    const u3 = u2 * u;
    const x = 0.5 * ((2 * p1.x) + (-p0.x + p2.x) * u + (2 * p0.x - 5 * p1.x + 4 * p2.x - p3.x) * u2 + (-p0.x + 3 * p1.x - 3 * p2.x + p3.x) * u3);
    const z = 0.5 * ((2 * p1.z) + (-p0.z + p2.z) * u + (2 * p0.z - 5 * p1.z + 4 * p2.z - p3.z) * u2 + (-p0.z + 3 * p1.z - 3 * p2.z + p3.z) * u3);
    return new Vector3(x, y, z);
  };
  const samples = [];
  let length = 0;
  for (let i = 0; i <= segments; i++) {
    const p = curvePoint(i / segments);
    if (i > 0) length += p.distanceTo(samples[i - 1]);
    samples.push(p);
  }
  const positions = [];
  const uvs = [];
  const indices = [];
  for (let i = 0; i <= segments; i++) {
    const t = i / segments;
    const p = samples[i];
    const prev = samples[Math.max(0, i - 1)];
    const next = samples[Math.min(segments, i + 1)];
    const tan = new Vector3().subVectors(next, prev);
    tan.y = 0;
    if (tan.lengthSq() < 1e-12) tan.set(0, 0, 1);
    tan.normalize();
    const px = -tan.z;
    const pz = tan.x;
    const wf = t * (halfWidths.length - 1);
    const wi = Math.min(halfWidths.length - 2, Math.floor(wf));
    const w = halfWidths[wi] + (halfWidths[wi + 1] - halfWidths[wi]) * (wf - wi);
    const dist = t * length;
    for (const side of [-1, 1]) {
      const x = p.x + px * w * side;
      const z = p.z + pz * w * side;
      positions.push(x, p.y, z);
      uvs.push(side * w * uvScale, dist * uvScale);
    }
    if (i < segments) {
      const a = i * 2;
      indices.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
    }
  }
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(positions, 3));
  geo.setAttribute('uv', new Float32BufferAttribute(uvs, 2));
  geo.setIndex(indices);
  return geo;
}

function makeHeatMaterial(dim, hot, gain = 1.0) {
  return new ShaderMaterial({
    uniforms: {
      uHeat: { value: 0 },
      uDim: { value: new Color(...dim) },
      uHot: { value: new Color(...hot) },
      uGain: { value: gain },
    },
    vertexShader: HEAT_VERTEX,
    fragmentShader: HEAT_FRAGMENT,
  });
}

// ---------------------------------------------------------------------------
// addPiece
// ---------------------------------------------------------------------------

/**
 * Add the Forge's lava piece to `scene` at `opts.lat`/`opts.lon` on the unit
 * sphere. Returns the module API plus demo helpers (setMotion, setLite,
 * invalidate, setViewportHeight, getStats).
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const lat = Number.isFinite(Number(options.lat)) ? Number(options.lat) : 24;
  const lon = Number.isFinite(Number(options.lon)) ? Number(options.lon) : 36;
  const scale = Number.isFinite(Number(options.scale)) ? clamp(Number(options.scale), 0.2, 5) : 1;

  const root = new Group();
  root.name = 'l8-forge-lava';

  const { normal, right, front } = basisAt(lat, lon);
  root.position.copy(normal).multiplyScalar(1.0005);
  root.quaternion.setFromRotationMatrix(new Matrix4().makeBasis(right, normal, front));
  root.scale.setScalar(scale);
  scene.add(root);

  const state = {
    destroyed: false,
    lite: false,
    motion: false,
    motionLeft: 0,
    time: 0,
    heat: 0,
    targetHeat: 0,
    jobs: 0,
    smokeColumns: 0,
    accepted: 0,
    dropped: 0,
    viewportH: 960,
  };

  // --- materials -----------------------------------------------------------
  const stoneMat = new MeshStandardMaterial({ color: 0x241813, roughness: 0.95, metalness: 0.02, flatShading: true });
  const terraceMat = new MeshStandardMaterial({ color: 0x30221b, roughness: 0.92, metalness: 0.03, flatShading: true });
  const rimMat = new MeshStandardMaterial({ color: 0x120b08, roughness: 0.98, metalness: 0.0, flatShading: true });
  const rockMat = new MeshStandardMaterial({ color: 0xffffff, roughness: 0.95, metalness: 0.02, flatShading: true });
  const ironMat = new MeshStandardMaterial({ color: 0xffffff, roughness: 0.72, metalness: 0.35, flatShading: true });
  const stackMat = new MeshStandardMaterial({ color: 0xffffff, roughness: 0.82, metalness: 0.22, flatShading: true });

  const lavaMat = new ShaderMaterial({
    uniforms: { uTime: { value: 0 }, uHeat: { value: 0 } },
    vertexShader: LAVA_VERTEX,
    fragmentShader: LAVA_FRAGMENT,
    side: DoubleSide,
  });
  const haloMat = new ShaderMaterial({
    uniforms: { uHeat: { value: 0 }, uTime: { value: 0 } },
    vertexShader: HALO_VERTEX,
    fragmentShader: HALO_FRAGMENT,
    transparent: true,
    depthWrite: false,
    blending: AdditiveBlending,
  });
  const heatMat = makeHeatMaterial([0.30, 0.025, 0.004], [2.15, 1.0, 0.24], 1.25);
  const heatInstMat = makeHeatMaterial([0.30, 0.025, 0.004], [2.15, 1.0, 0.24], 1.1);
  const smokeMat = new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uJobs: { value: 0 },
      uViewportH: { value: state.viewportH },
    },
    vertexShader: SMOKE_VERTEX,
    fragmentShader: SMOKE_FRAGMENT,
    transparent: true,
    depthWrite: false,
    blending: NormalBlending,
  });
  const emberMat = new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uHeat: { value: 0 },
      uViewportH: { value: state.viewportH },
    },
    vertexShader: EMBER_VERTEX,
    fragmentShader: EMBER_FRAGMENT,
    transparent: true,
    depthWrite: false,
    blending: AdditiveBlending,
  });
  const heatMats = [heatMat, heatInstMat];

  // --- plateau, terrace and pools -----------------------------------------
  const plateau = new Mesh(new CylinderGeometry(0.050, 0.053, 0.006, 12), stoneMat);
  plateau.name = 'l8-plateau';
  plateau.position.y = 0.0014;
  root.add(plateau);

  const terrace = new Mesh(new CylinderGeometry(0.024, 0.028, 0.005, 10), terraceMat);
  terrace.name = 'l8-terrace';
  terrace.position.set(-0.010, 0.0067, -0.012);
  root.add(terrace);

  const poolDefs = [
    { cx: 0.017, cz: 0.014, r: 0.0165, seed: 1.3 },
    { cx: -0.031, cz: 0.005, r: 0.0062, seed: 4.1 },
  ];
  for (let i = 0; i < poolDefs.length; i++) {
    const def = poolDefs[i];
    const rim = new Mesh(makePoolGeometry(def.cx, def.cz, def.r + 0.0030, def.seed + 0.7, BASE_TOP_Y + 0.0002), rimMat);
    rim.name = `l8-pool-rim-${i}`;
    root.add(rim);
    const pool = new Mesh(makePoolGeometry(def.cx, def.cz, def.r, def.seed), lavaMat);
    pool.name = `l8-pool-${i}`;
    root.add(pool);
  }

  const rivers = [
    // furnace channel to the main pool
    { pts: [[-0.010, -0.002], [-0.010, 0.004], [-0.006, 0.009], [0.002, 0.011], [0.010, 0.014]], widths: [0.0026, 0.0044] },
    // main pool out to the front-left edge
    { pts: [[0.006, 0.019], [-0.003, 0.025], [-0.013, 0.033], [-0.021, 0.041]], widths: [0.0044, 0.0026] },
    // main pool out to the right edge
    { pts: [[0.030, 0.016], [0.037, 0.021], [0.041, 0.027]], widths: [0.0036, 0.0020] },
  ];
  for (let i = 0; i < rivers.length; i++) {
    const river = new Mesh(makeRiverGeometry(rivers[i].pts, rivers[i].widths), lavaMat);
    river.name = `l8-river-${i}`;
    root.add(river);
  }

  // --- warm ground halo ----------------------------------------------------
  const halo = new Mesh(new CircleGeometry(0.040, 40), haloMat);
  halo.name = 'l8-halo';
  halo.rotation.x = -Math.PI / 2;
  halo.position.set(0.008, BASE_TOP_Y + 0.0003, 0.010);
  halo.renderOrder = 2;
  root.add(halo);

  // --- foundry: instanced iron/stone boxes --------------------------------
  const dummy = new Object3D();
  const color = new Color();
  const boxes = [];
  const addBox = (x, y, z, sx, sy, sz, hex, rx = 0, ry = 0, rz = 0) => {
    boxes.push({ x, y, z, sx, sy, sz, hex, rx, ry, rz });
  };
  const addBeam = (a, b, thickness, hex) => {
    const dir = new Vector3().subVectors(b, a);
    const len = dir.length();
    if (len < 1e-9) return;
    const mid = new Vector3().addVectors(a, b).multiplyScalar(0.5);
    const q = new Quaternion().setFromUnitVectors(new Vector3(1, 0, 0), dir.clone().normalize());
    boxes.push({ x: mid.x, y: mid.y, z: mid.z, sx: len, sy: thickness, sz: thickness, hex, quat: q });
  };

  // Hall, roof, annex and trim.
  addBox(-0.010, 0.0197, -0.013, 0.0300, 0.0210, 0.0210, 0x3a2a22);
  addBox(-0.010, 0.0100, -0.013, 0.0325, 0.0022, 0.0235, 0x4a3428);
  addBox(-0.010, 0.0322, -0.013, 0.0335, 0.0032, 0.0245, 0x241a16);
  addBox(-0.010, 0.0350, -0.014, 0.0200, 0.0026, 0.0150, 0x2c201b);
  addBox(-0.010, 0.0372, -0.014, 0.0080, 0.0022, 0.0080, 0x3a2a22);
  addBox(0.012, 0.0102, -0.010, 0.0140, 0.0120, 0.0160, 0x33251f);
  addBox(0.012, 0.0170, -0.010, 0.0160, 0.0024, 0.0180, 0x261c18);
  addBox(-0.0262, 0.0190, -0.013, 0.0025, 0.0190, 0.0080, 0x2b1f1a);
  addBox(0.0062, 0.0190, -0.017, 0.0025, 0.0190, 0.0060, 0x2b1f1a);
  // Furnace mouth frame and hearth ledge.
  addBox(-0.0170, 0.0165, -0.0021, 0.0024, 0.0120, 0.0022, 0x1b1411);
  addBox(-0.0030, 0.0165, -0.0021, 0.0024, 0.0120, 0.0022, 0x1b1411);
  addBox(-0.0100, 0.0228, -0.0021, 0.0164, 0.0022, 0.0024, 0x1b1411);
  addBox(-0.0100, 0.0102, 0.0008, 0.0170, 0.0018, 0.0065, 0x241a16);
  // Gantry mast, jib, brace, chain.
  addBeam(new Vector3(0.030, BASE_TOP_Y, -0.016), new Vector3(0.030, 0.040, -0.016), 0.0032, 0x231915);
  addBeam(new Vector3(0.030, 0.039, -0.016), new Vector3(0.008, 0.039, 0.010), 0.0028, 0x2a1e19);
  addBeam(new Vector3(0.030, 0.030, -0.016), new Vector3(0.022, 0.039, -0.003), 0.0016, 0x231915);
  addBeam(new Vector3(0.010, 0.039, 0.007), new Vector3(0.010, 0.026, 0.007), 0.0008, 0x1a1310);
  // Small stone buttresses around the plateau edge.
  addBox(-0.040, 0.0060, 0.014, 0.0050, 0.0040, 0.0040, 0x2b1f1a, 0, 0.4, 0);
  addBox(0.039, 0.0058, -0.022, 0.0045, 0.0036, 0.0045, 0x2b1f1a, 0, -0.5, 0);
  addBox(-0.010, 0.0058, 0.044, 0.0060, 0.0034, 0.0038, 0x2b1f1a, 0, 0.2, 0);

  const boxGeo = new BoxGeometry(1, 1, 1);
  const ironInst = new InstancedMesh(boxGeo, ironMat, boxes.length);
  ironInst.name = 'l8-foundry';
  for (let i = 0; i < boxes.length; i++) {
    const b = boxes[i];
    dummy.position.set(b.x, b.y, b.z);
    if (b.quat) dummy.quaternion.copy(b.quat);
    else dummy.quaternion.setFromEuler(dummy.rotation.set(b.rx, b.ry, b.rz));
    dummy.scale.set(b.sx, b.sy, b.sz);
    dummy.updateMatrix();
    ironInst.setMatrixAt(i, dummy.matrix);
    ironInst.setColorAt(i, color.setHex(b.hex));
  }
  ironInst.instanceMatrix.needsUpdate = true;
  if (ironInst.instanceColor) ironInst.instanceColor.needsUpdate = true;
  root.add(ironInst);

  // --- eight smoke stacks (one InstancedMesh) + glowing top discs ----------
  const stackGeo = new CylinderGeometry(0.72, 1.0, 1.0, 10, 1, false);
  stackGeo.translate(0, 0.5, 0);
  const stacksInst = new InstancedMesh(stackGeo, stackMat, STACKS.length);
  stacksInst.name = 'l8-stacks';
  const stackGlowGeo = new CylinderGeometry(1, 1, 1, 10, 1, false);
  stackGlowGeo.translate(0, 0.5, 0);
  const stackGlowInst = new InstancedMesh(stackGlowGeo, heatInstMat, STACKS.length);
  stackGlowInst.name = 'l8-stack-glow';
  const stackHexes = [0x3a2a24, 0x33241f, 0x3d2c25, 0x30221d, 0x3a2a24, 0x34251f, 0x2e201b, 0x33241f];
  for (let i = 0; i < STACKS.length; i++) {
    const s = STACKS[i];
    const h = s.top - s.base;
    dummy.position.set(s.x, s.base, s.z);
    dummy.quaternion.identity();
    dummy.scale.set(s.r, h, s.r);
    dummy.updateMatrix();
    stacksInst.setMatrixAt(i, dummy.matrix);
    stacksInst.setColorAt(i, color.setHex(stackHexes[i]));

    const topR = s.r * 0.72 * 0.72;
    dummy.position.set(s.x, s.top - 0.0003, s.z);
    dummy.scale.set(topR, 0.0012, topR);
    dummy.updateMatrix();
    stackGlowInst.setMatrixAt(i, dummy.matrix);
  }
  stacksInst.instanceMatrix.needsUpdate = true;
  if (stacksInst.instanceColor) stacksInst.instanceColor.needsUpdate = true;
  stackGlowInst.instanceMatrix.needsUpdate = true;
  root.add(stacksInst);
  root.add(stackGlowInst);

  // --- furnace mouth (arched shape) + windows/seams (instanced boxes) ------
  const mouthW = 0.012;
  const mouthH = 0.012;
  const mouthR = mouthW / 2;
  const mouthShape = new Shape();
  mouthShape.moveTo(-mouthW / 2, 0);
  mouthShape.lineTo(-mouthW / 2, mouthH - mouthR);
  mouthShape.absarc(0, mouthH - mouthR, mouthR, Math.PI, 0, true);
  mouthShape.lineTo(mouthW / 2, 0);
  mouthShape.closePath();
  const mouth = new Mesh(new ShapeGeometry(mouthShape, 14), heatMat);
  mouth.name = 'l8-mouth';
  mouth.position.set(-0.010, 0.0110, -0.00195);
  root.add(mouth);

  const glowBoxes = [
    { x: -0.0215, y: 0.0220, z: -0.00245, sx: 0.0032, sy: 0.0060, sz: 0.0008 },
    { x: 0.0015, y: 0.0220, z: -0.00245, sx: 0.0032, sy: 0.0060, sz: 0.0008 },
    { x: 0.0120, y: 0.0110, z: -0.00195, sx: 0.0065, sy: 0.0026, sz: 0.0008 },
    { x: -0.0100, y: 0.0308, z: -0.00240, sx: 0.0280, sy: 0.0008, sz: 0.0008 },
    { x: 0.0120, y: 0.0065, z: 0.0022, sx: 0.0070, sy: 0.0012, sz: 0.0008 },
  ];
  const glowBoxGeo = new BoxGeometry(1, 1, 1);
  const glowBoxInst = new InstancedMesh(glowBoxGeo, heatInstMat, glowBoxes.length);
  glowBoxInst.name = 'l8-windows';
  for (let i = 0; i < glowBoxes.length; i++) {
    const g = glowBoxes[i];
    dummy.position.set(g.x, g.y, g.z);
    dummy.quaternion.identity();
    dummy.scale.set(g.sx, g.sy, g.sz);
    dummy.updateMatrix();
    glowBoxInst.setMatrixAt(i, dummy.matrix);
  }
  glowBoxInst.instanceMatrix.needsUpdate = true;
  root.add(glowBoxInst);

  // --- molten chute from the furnace mouth to the river --------------------
  const chute = new Mesh(new BoxGeometry(0.0048, 0.0018, 0.0085), heatMat);
  chute.name = 'l8-chute';
  chute.position.set(-0.010, 0.0080, 0.00075);
  chute.rotation.x = 0.93;
  root.add(chute);

  // --- hanging crucible and its pour stream --------------------------------
  const crucible = new Mesh(new CylinderGeometry(0.0048, 0.0036, 0.0060, 10), ironMat);
  crucible.name = 'l8-crucible';
  crucible.position.set(0.010, 0.0230, 0.0070);
  root.add(crucible);
  const crucibleGlow = new Mesh(new CylinderGeometry(0.0040, 0.0040, 0.0010, 10), heatMat);
  crucibleGlow.name = 'l8-crucible-glow';
  crucibleGlow.position.set(0.010, 0.0258, 0.0070);
  root.add(crucibleGlow);
  const pour = new Mesh(new CylinderGeometry(0.0016, 0.0024, 0.0150, 8), heatMat);
  pour.name = 'l8-pour';
  pour.position.set(0.010, 0.0128, 0.0070);
  root.add(pour);

  // --- scattered low-poly boulders ----------------------------------------
  const rockGeo = new IcosahedronGeometry(1, 0);
  const rocks = [
    { x: -0.041, z: 0.024, s: 0.0042, ry: 0.3 },
    { x: 0.035, z: 0.036, s: 0.0036, ry: 1.1 },
    { x: 0.043, z: -0.004, s: 0.0038, ry: 2.2 },
    { x: -0.035, z: -0.028, s: 0.0046, ry: 0.7 },
    { x: 0.002, z: 0.043, s: 0.0032, ry: 1.8 },
    { x: -0.020, z: 0.037, s: 0.0030, ry: 2.6 },
  ];
  const rockInst = new InstancedMesh(rockGeo, rockMat, rocks.length);
  rockInst.name = 'l8-rocks';
  const rockHexes = [0x2a1d18, 0x241813, 0x30221b, 0x271b16, 0x2c1f19, 0x241813];
  for (let i = 0; i < rocks.length; i++) {
    const r = rocks[i];
    dummy.position.set(r.x, BASE_TOP_Y + r.s * 0.45, r.z);
    dummy.quaternion.setFromEuler(dummy.rotation.set(r.ry * 0.7, r.ry, r.ry * 0.3));
    dummy.scale.set(r.s, r.s * 0.72, r.s * 0.88);
    dummy.updateMatrix();
    rockInst.setMatrixAt(i, dummy.matrix);
    rockInst.setColorAt(i, color.setHex(rockHexes[i]));
  }
  rockInst.instanceMatrix.needsUpdate = true;
  if (rockInst.instanceColor) rockInst.instanceColor.needsUpdate = true;
  root.add(rockInst);

  // --- smoke columns: one Points cloud, up to 8 columns of SMOKE_PUFFS ------
  const rand = mulberry32(0x8f0e1a);
  const smokeCount = STACKS.length * SMOKE_PUFFS;
  const smokePos = new Float32Array(smokeCount * 3);
  const smokeSeed = new Float32Array(smokeCount * 4);
  const smokeCol = new Float32Array(smokeCount);
  let si = 0;
  for (let col = 0; col < STACKS.length; col++) {
    const s = STACKS[col];
    for (let k = 0; k < SMOKE_PUFFS; k++) {
      smokePos[si * 3] = s.x;
      smokePos[si * 3 + 1] = s.top + 0.001;
      smokePos[si * 3 + 2] = s.z;
      smokeSeed[si * 4] = (k + rand() * 0.45) / SMOKE_PUFFS;
      smokeSeed[si * 4 + 1] = rand();
      smokeSeed[si * 4 + 2] = rand();
      smokeSeed[si * 4 + 3] = rand();
      smokeCol[si] = col;
      si++;
    }
  }
  const smokeGeo = new BufferGeometry();
  smokeGeo.setAttribute('position', new Float32BufferAttribute(smokePos, 3));
  smokeGeo.setAttribute('aSeed', new Float32BufferAttribute(smokeSeed, 4));
  smokeGeo.setAttribute('aCol', new Float32BufferAttribute(smokeCol, 1));
  const smoke = new Points(smokeGeo, smokeMat);
  smoke.name = 'l8-smoke';
  smoke.frustumCulled = false;
  smoke.renderOrder = 4;
  root.add(smoke);

  // --- embers drifting above the main pool and river ------------------------
  const emberPos = new Float32Array(EMBER_COUNT * 3);
  const emberSeed = new Float32Array(EMBER_COUNT * 4);
  for (let i = 0; i < EMBER_COUNT; i++) {
    const r = rand();
    let ex;
    let ez;
    if (r < 0.6) {
      const a = rand() * TAU;
      const rad = Math.sqrt(rand()) * 0.015;
      ex = 0.017 + Math.cos(a) * rad;
      ez = 0.014 + Math.sin(a) * rad;
    } else if (r < 0.82) {
      const t = rand();
      ex = -0.010 + t * 0.020;
      ez = -0.001 + t * 0.014;
    } else {
      const t = rand();
      ex = 0.006 - t * 0.027;
      ez = 0.019 + t * 0.022;
    }
    emberPos[i * 3] = ex;
    emberPos[i * 3 + 1] = LAVA_Y;
    emberPos[i * 3 + 2] = ez;
    emberSeed[i * 4] = rand();
    emberSeed[i * 4 + 1] = rand();
    emberSeed[i * 4 + 2] = rand();
    emberSeed[i * 4 + 3] = rand();
  }
  const emberGeo = new BufferGeometry();
  emberGeo.setAttribute('position', new Float32BufferAttribute(emberPos, 3));
  emberGeo.setAttribute('aSeed', new Float32BufferAttribute(emberSeed, 4));
  const embers = new Points(emberGeo, emberMat);
  embers.name = 'l8-embers';
  embers.frustumCulled = false;
  embers.renderOrder = 3;
  root.add(embers);

  // --- uniforms and state application --------------------------------------
  function applyUniforms() {
    lavaMat.uniforms.uHeat.value = state.heat;
    lavaMat.uniforms.uTime.value = state.time;
    haloMat.uniforms.uHeat.value = state.heat;
    haloMat.uniforms.uTime.value = state.time;
    smokeMat.uniforms.uTime.value = state.time;
    smokeMat.uniforms.uJobs.value = state.smokeColumns;
    smokeMat.uniforms.uViewportH.value = state.viewportH;
    emberMat.uniforms.uTime.value = state.time;
    emberMat.uniforms.uHeat.value = state.heat;
    emberMat.uniforms.uViewportH.value = state.viewportH;
    for (const m of heatMats) m.uniforms.uHeat.value = state.heat;
  }

  function setData(data) {
    if (state.destroyed) return;
    const isObject = Boolean(data && typeof data === 'object' && !Array.isArray(data));
    state.accepted = isObject ? 1 : 0;
    state.dropped = isObject ? 0 : 1;
    const parsed = parseForge(data);
    state.targetHeat = parsed.heat;
    state.jobs = parsed.jobs;
    state.smokeColumns = parsed.smokeColumns;
    state.motionLeft = Math.max(state.motionLeft, SETTLE_TIME);
    applyUniforms();
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      state.time += step * (LAVA_FLOW_MIN + (LAVA_FLOW_MAX - LAVA_FLOW_MIN) * state.heat);
      state.heat = moveToward(state.heat, state.targetHeat, step / SETTLE_TIME);
      if (!state.motion) {
        state.motionLeft = Math.max(0, state.motionLeft - step);
        if (state.motionLeft === 0) state.heat = state.targetHeat;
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
    if (onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return state.lite;
    state.lite = Boolean(flag);
    embers.visible = !state.lite;
    if (onInvalidate) onInvalidate();
    return state.lite;
  }

  function getLite() {
    return state.lite;
  }

  function invalidate() {
    if (state.destroyed) return;
    if (onInvalidate) onInvalidate();
  }

  function setViewportHeight(height) {
    const h = Number(height);
    if (!Number.isFinite(h) || h <= 0) return state.viewportH;
    state.viewportH = clamp(h, 120, 8192);
    applyUniforms();
    return state.viewportH;
  }

  function countTriangles() {
    let triangles = 0;
    root.traverse((obj) => {
      if (!obj.geometry) return;
      const geo = obj.geometry;
      const instances = obj.isInstancedMesh ? obj.count : 1;
      if (geo.index) triangles += (geo.index.count / 3) * instances;
      else if (geo.attributes && geo.attributes.position) triangles += (geo.attributes.position.count / 3) * instances;
    });
    return Math.round(triangles);
  }

  function countDrawCalls() {
    let calls = 0;
    root.traverse((obj) => {
      if ((obj.isMesh || obj.isPoints) && obj.visible) calls += 1;
    });
    return calls;
  }

  function getStats() {
    return {
      heat: state.heat,
      targetHeat: state.targetHeat,
      jobs: state.jobs,
      smokeColumns: state.smokeColumns,
      totalStacks: STACKS.length,
      motion: state.motion,
      motionLeft: state.motionLeft,
      time: state.time,
      triangles: countTriangles(),
      drawCalls: countDrawCalls(),
      accepted: state.accepted,
      dropped: state.dropped,
      lite: state.lite,
      viewportH: state.viewportH,
      destroyed: state.destroyed,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    if (root.parent) root.parent.remove(root);
    const geometries = new Set();
    const materials = new Set();
    root.traverse((obj) => {
      if (obj.isInstancedMesh && typeof obj.dispose === 'function') obj.dispose();
      if (obj.geometry) geometries.add(obj.geometry);
      if (obj.material) {
        if (Array.isArray(obj.material)) for (const m of obj.material) materials.add(m);
        else materials.add(obj.material);
      }
    });
    for (const material of materials) {
      if (material.map && typeof material.map.dispose === 'function') material.map.dispose();
      if (typeof material.dispose === 'function') material.dispose();
    }
    for (const geometry of geometries) {
      if (typeof geometry.dispose === 'function') geometry.dispose();
    }
  }

  applyUniforms();

  return {
    setData,
    update,
    dispose,
    setMotion,
    setLite,
    getLite,
    invalidate,
    setViewportHeight,
    getStats,
  };
}
