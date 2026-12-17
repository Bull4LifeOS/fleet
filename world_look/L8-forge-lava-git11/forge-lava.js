/**
 * L8 look piece: the Forge's lava.
 *
 * A code-built foundry stands on an irregular basalt terrace with lava rivers and
 * pools (one animated emissive shader), a warm additive pool glow, and up to eight
 * smoke columns rising from eight chimney stacks. Heat drives the lava's brightness
 * and flow speed; the smoke columns number min(jobs, 8). Nothing here is hub data,
 * global state or network I/O: every visual comes from `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 * Data shape: `{ heat: 0..1, jobs: n }`.
 *
 * Placement: the piece sits at one point on a planet of radius 1, given by
 * `opts = { lat, lon, scale }`; at scale 1 it is about 0.10 across and scale is
 * clamped to 0.5..1.2 so it is 0.05..0.12 across and never wider than its region.
 */
import {
  AdditiveBlending,
  BoxGeometry,
  BufferGeometry,
  Color,
  ConeGeometry,
  CylinderGeometry,
  DodecahedronGeometry,
  DoubleSide,
  Float32BufferAttribute,
  Group,
  InstancedBufferAttribute,
  InstancedMesh,
  Matrix4,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  NormalBlending,
  Object3D,
  PlaneGeometry,
  PointLight,
  Quaternion,
  ShaderMaterial,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;

/** Most smoke columns the Forge draws, matching min(jobs, 8). */
export const MAX_SMOKE_COLUMNS = 8;
/** Scale at which the piece is about 0.10 across. */
export const DEFAULT_SCALE = 1;
/** Smallest allowed scale: 0.10 * 0.5 = 0.05 across. */
export const MIN_SCALE = 0.5;
/** Largest allowed scale: 0.10 * 1.2 = 0.12 across. */
export const MAX_SCALE = 1.2;

const SMOKE_PUFFS_PER_COLUMN = 12;
const GROUND_Y = 0.0075;
const LAVA_Y = 0.0080;
const ROOT_RADIUS = 1.0012;

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

/** Deterministic seeded PRNG (mulberry32) so the terrace looks the same every run. */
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
 * Parse `{ heat: 0..1, jobs: n }` into the shape the piece draws.
 * Heat clamps to [0, 1] (non-numbers become 0); jobs floors to a non-negative
 * integer (non-numbers become 0); smokeColumns is min(jobs, MAX_SMOKE_COLUMNS).
 */
export function parseForgeData(data) {
  const row = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  const heatRaw = row.heat === null || row.heat === undefined || row.heat === '' ? 0 : Number(row.heat);
  const jobsRaw = row.jobs === null || row.jobs === undefined || row.jobs === '' ? 0 : Number(row.jobs);
  const heat = Number.isFinite(heatRaw) ? clamp(heatRaw, 0, 1) : 0;
  const jobs = Number.isFinite(jobsRaw) ? Math.max(0, Math.floor(jobsRaw)) : 0;
  const smokeColumns = Math.min(jobs, MAX_SMOKE_COLUMNS);
  return { heat, jobs, smokeColumns };
}

/**
 * Lava flow speed for a heat value in [0, 1]: 0.15 at heat 0, 2.0 at heat 1.
 * Heat drives flow speed, so the shader scrolls faster as the Forge runs hotter.
 */
export function flowSpeedFor(heat) {
  const h = Number.isFinite(Number(heat)) ? clamp(Number(heat), 0, 1) : 0;
  return 0.15 + 1.85 * h;
}

/**
 * Lava brightness multiplier for a heat value in [0, 1]: 0.22 at heat 0
 * (dark crust) to 1.52 at heat 1 (bright molten flow).
 */
export function brightnessFor(heat) {
  const h = Number.isFinite(Number(heat)) ? clamp(Number(heat), 0, 1) : 0;
  return 0.22 + 1.30 * h;
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches the wave). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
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

// --- shaders -----------------------------------------------------------------

const LAVA_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const LAVA_FRAGMENT = `
  precision highp float;
  uniform float uTime;
  uniform float uHeat;
  uniform float uSpeed;
  varying vec2 vUv;

  float hash(vec2 p) {
    return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453123);
  }
  float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    vec2 u = f * f * (3.0 - 2.0 * f);
    return mix(
      mix(hash(i), hash(i + vec2(1.0, 0.0)), u.x),
      mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), u.x),
      u.y
    );
  }
  float fbm(vec2 p) {
    float v = 0.0;
    float a = 0.5;
    for (int i = 0; i < 4; i++) {
      v += a * noise(p);
      p = p * 2.03 + vec2(17.3, 9.1);
      a *= 0.5;
    }
    return v;
  }

  void main() {
    float h = clamp(uHeat, 0.0, 1.0);
    vec2 flow = vec2(0.0, -uTime * uSpeed);
    vec2 p = vUv * vec2(4.0, 7.0) + flow;
    float warp = fbm(p * 0.65 + vec2(0.0, 1.7));
    float n = fbm(p + vec2(warp * 1.4, warp * 0.8));
    float veins = smoothstep(0.28, 0.72, n);
    float hot = pow(veins, 1.35);

    vec3 crust = mix(vec3(0.055, 0.018, 0.012), vec3(0.42, 0.045, 0.010), h);
    vec3 orange = mix(vec3(0.35, 0.06, 0.01), vec3(1.55, 0.42, 0.04), h);
    vec3 core = mix(vec3(0.55, 0.18, 0.04), vec3(2.10, 1.35, 0.35), h);

    vec3 col = mix(crust, orange, veins);
    col = mix(col, core, hot * (0.25 + 0.75 * h));
    float cracks = smoothstep(0.60, 0.86, fbm(p * 1.9 + warp));
    col += core * cracks * (0.22 + 0.78 * h);
    float edge = smoothstep(0.0, 0.16, vUv.x) * smoothstep(1.0, 0.84, vUv.x);
    col *= mix(0.55, 1.0, edge);
    col *= 0.22 + 1.30 * h;

    gl_FragColor = vec4(col, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const GLOW_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const GLOW_FRAGMENT = `
  precision highp float;
  uniform float uHeat;
  uniform float uTime;
  varying vec2 vUv;

  void main() {
    vec2 p = vec2((vUv.x - 0.5) * 0.11, -(vUv.y - 0.5) * 0.11);
    float d1 = length(p - vec2(0.020, 0.022));
    float d2 = length(p - vec2(-0.025, 0.026));
    float d3 = length(p - vec2(0.000, 0.032));
    float g = exp(-d1 * d1 / 0.00018) + 0.85 * exp(-d2 * d2 / 0.00013) + 0.55 * exp(-d3 * d3 / 0.00008);
    float flicker = 0.88 + 0.12 * sin(uTime * 2.4 + p.x * 80.0);
    float a = clamp(g, 0.0, 1.5) * (0.07 + 0.22 * uHeat) * flicker;
    vec3 col = mix(vec3(0.55, 0.10, 0.02), vec3(1.0, 0.45, 0.08), clamp(uHeat, 0.0, 1.0));
    gl_FragColor = vec4(col * a, a);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const SMOKE_VERTEX = `
  attribute float aPhase;
  attribute float aSeed;
  attribute float aColumn;
  uniform float uTime;
  uniform float uActiveColumns;
  uniform float uHeat;
  varying vec2 vUv;
  varying float vAlpha;
  varying float vShade;

  void main() {
    vUv = uv;
    vec4 baseLocal = instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0);
    float columnOn = step(aColumn + 0.5, uActiveColumns);
    float phase = fract(aPhase + uTime * 0.16 * (0.85 + aSeed * 0.3));
    float rise = phase * 0.060;
    float sway = sin(phase * 7.0 + aSeed * 6.2831 + aColumn * 1.7) * 0.009 * phase;
    float swayZ = cos(phase * 5.0 + aSeed * 4.1 + aColumn * 0.9) * 0.006 * phase;
    vec3 localPos = baseLocal.xyz + vec3(sway, rise, swayZ);
    vec4 centerWorld = modelMatrix * vec4(localPos, 1.0);
    vec4 mvCenter = viewMatrix * centerWorld;
    float rootScale = length(modelMatrix[0].xyz);
    float sizeWorld = mix(0.0042, 0.0145, phase) * (0.78 + 0.44 * aSeed) * rootScale;
    vec2 corner = position.xy * 2.0;
    mvCenter.xy += corner * sizeWorld;
    gl_Position = projectionMatrix * mvCenter;
    float fade = smoothstep(0.0, 0.12, phase) * (1.0 - smoothstep(0.55, 1.0, phase));
    vAlpha = fade * columnOn * (0.42 + 0.26 * uHeat);
    vShade = 0.65 + 0.35 * aSeed;
  }
`;

const SMOKE_FRAGMENT = `
  precision highp float;
  uniform float uHeat;
  varying vec2 vUv;
  varying float vAlpha;
  varying float vShade;

  void main() {
    vec2 d = vUv * 2.0 - 1.0;
    float r = length(d);
    if (r > 1.0 || vAlpha < 0.01) discard;
    float soft = smoothstep(1.0, 0.15, r);
    vec3 smoke = mix(vec3(0.34, 0.31, 0.30), vec3(0.72, 0.66, 0.60), vShade);
    smoke = mix(smoke, vec3(0.85, 0.52, 0.30), (1.0 - smoothstep(0.0, 0.35, r)) * 0.18 * clamp(uHeat, 0.0, 1.0));
    gl_FragColor = vec4(smoke, soft * vAlpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

// --- geometry builders -------------------------------------------------------

/** Sample a quadratic Bezier in the local XZ plane into `steps + 1` points. */
function quadPath(p0, p1, p2, steps = 22) {
  const points = [];
  for (let i = 0; i <= steps; i++) {
    const t = i / steps;
    const u = 1 - t;
    const x = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0];
    const z = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1];
    points.push([x, z]);
  }
  return points;
}

/**
 * Build one lava BufferGeometry out of two Bezier rivers and three irregular pools.
 * Each ribbon carries uv.x across its width and uv.y along the flow; each pool
 * carries planar uv so the same emissive shader flows through both.
 */
function buildLavaGeometry() {
  const positions = [];
  const uvs = [];
  const indices = [];

  function addRibbon(points, widthStart, widthEnd) {
    const base = positions.length / 3;
    const n = points.length;
    for (let i = 0; i < n; i++) {
      const p = points[i];
      const prev = points[Math.max(0, i - 1)];
      const next = points[Math.min(n - 1, i + 1)];
      let tx = next[0] - prev[0];
      let tz = next[1] - prev[1];
      const len = Math.hypot(tx, tz) || 1;
      tx /= len;
      tz /= len;
      const nx = -tz;
      const nz = tx;
      const t = i / (n - 1);
      const half = (widthStart + (widthEnd - widthStart) * t) / 2;
      positions.push(p[0] + nx * half, LAVA_Y, p[1] + nz * half);
      positions.push(p[0] - nx * half, LAVA_Y, p[1] - nz * half);
      uvs.push(0, t * 4, 1, t * 4);
      if (i > 0) {
        const a = base + (i - 1) * 2;
        const b = base + i * 2;
        indices.push(a, b, a + 1, b, b + 1, a + 1);
      }
    }
  }

  function addPool(cx, cz, radius, seed) {
    const segs = 18;
    const base = positions.length / 3;
    positions.push(cx, LAVA_Y, cz);
    uvs.push(0.5, 0.5);
    for (let i = 0; i < segs; i++) {
      const a = (i / segs) * TAU;
      const rr = radius * (0.84 + 0.10 * Math.sin(a * 3 + seed) + 0.06 * Math.sin(a * 5 + seed * 1.7));
      const x = cx + Math.cos(a) * rr;
      const z = cz + Math.sin(a) * rr;
      positions.push(x, LAVA_Y, z);
      uvs.push(0.5 + (Math.cos(a) * rr) / (2 * radius), 0.5 + (Math.sin(a) * rr) / (2 * radius));
    }
    for (let i = 0; i < segs; i++) {
      const a = base + 1 + i;
      const b = base + 1 + ((i + 1) % segs);
      indices.push(base, a, b);
    }
  }

  // Main river: pours from the furnace mouth across the terrace into the right pool.
  addRibbon(quadPath([-0.017, 0.0025], [0.001, 0.007], [0.019, 0.020]), 0.0048, 0.0075);
  // Branch: splits off toward the left pool.
  addRibbon(quadPath([-0.002, 0.013], [-0.014, 0.030], [-0.026, 0.024]), 0.0040, 0.0060);
  addPool(0.020, 0.022, 0.0135, 1.3);
  addPool(-0.025, 0.026, 0.0105, 3.1);
  addPool(0.000, 0.032, 0.0075, 5.4);

  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(positions, 3));
  geo.setAttribute('uv', new Float32BufferAttribute(uvs, 2));
  geo.setIndex(indices);
  geo.computeBoundingSphere();
  return geo;
}

// --- the piece ---------------------------------------------------------------

/**
 * Build one L8 Forge lava piece. `opts` may carry `lat`, `lon`, `scale`,
 * `onInvalidate` and `lite`.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') throw new TypeError('addPiece: scene with add() is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const lat = Number.isFinite(Number(options.lat)) ? Number(options.lat) : 22;
  const lon = Number.isFinite(Number(options.lon)) ? Number(options.lon) : 44;
  const rawScale = Number(options.scale);
  const scale = Number.isFinite(rawScale) ? clamp(rawScale, MIN_SCALE, MAX_SCALE) : DEFAULT_SCALE;

  const normal = latLonToUnit(lat, lon);

  // Orientation: local +Y is the outward normal, local +Z points toward the camera.
  const up = normal.clone();
  let forward = null;
  if (camera && camera.position) {
    const toCam = camera.position.clone().sub(normal);
    const tangent = toCam.sub(normal.clone().multiplyScalar(toCam.dot(normal)));
    if (tangent.lengthSq() > 1e-8) forward = tangent.normalize();
  }
  if (!forward) {
    const lonR = (lon * DEG);
    forward = new Vector3(-Math.sin(lonR), 0, Math.cos(lonR));
    forward.sub(normal.clone().multiplyScalar(forward.dot(normal)));
    if (forward.lengthSq() < 1e-8) forward = new Vector3(1, 0, 0);
    forward.normalize();
  }
  const right = new Vector3().crossVectors(up, forward).normalize();
  const rotationMatrix = new Matrix4().makeBasis(right, up, forward);

  const root = new Group();
  root.name = 'l8-forge-lava';
  root.position.copy(normal).multiplyScalar(ROOT_RADIUS);
  root.quaternion.setFromRotationMatrix(rotationMatrix);
  root.scale.setScalar(scale);
  scene.add(root);

  const geos = [];
  const mats = [];
  const trackGeo = (g) => { geos.push(g); return g; };
  const trackMat = (m) => { mats.push(m); return m; };

  const state = {
    destroyed: false,
    lite: Boolean(options.lite),
    motion: true,
    motionLeft: 0,
    time: 0,
    data: parseForgeData(null),
  };

  // --- materials -------------------------------------------------------------
  const terrainMat = trackMat(new MeshStandardMaterial({
    color: 0x2b211d, roughness: 0.95, metalness: 0.05, flatShading: true,
  }));
  const rockMat = trackMat(new MeshStandardMaterial({
    color: 0x332722, roughness: 0.92, metalness: 0.06, flatShading: true,
  }));
  const ironMat = trackMat(new MeshStandardMaterial({
    color: 0x2f2b29, roughness: 0.54, metalness: 0.62, flatShading: true,
  }));
  const roofMat = trackMat(new MeshStandardMaterial({
    color: 0x201d1e, roughness: 0.72, metalness: 0.32, flatShading: true,
  }));
  const brassMat = trackMat(new MeshStandardMaterial({
    color: 0xb9813a, roughness: 0.36, metalness: 0.85, emissive: 0x2a1504, emissiveIntensity: 0.35,
  }));
  const hotMat = trackMat(new MeshBasicMaterial({ color: 0x7a2a08, toneMapped: false }));
  const capMat = trackMat(new MeshBasicMaterial({ color: 0xffffff, toneMapped: false }));

  const lavaMat = trackMat(new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uHeat: { value: 0 },
      uSpeed: { value: flowSpeedFor(0) },
    },
    vertexShader: LAVA_VERTEX,
    fragmentShader: LAVA_FRAGMENT,
    side: DoubleSide,
  }));

  const glowMat = trackMat(new ShaderMaterial({
    uniforms: {
      uHeat: { value: 0 },
      uTime: { value: 0 },
    },
    vertexShader: GLOW_VERTEX,
    fragmentShader: GLOW_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  }));

  const smokeMat = trackMat(new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uActiveColumns: { value: 0 },
      uHeat: { value: 0 },
    },
    vertexShader: SMOKE_VERTEX,
    fragmentShader: SMOKE_FRAGMENT,
    transparent: true,
    depthWrite: false,
    blending: NormalBlending,
    side: DoubleSide,
  }));

  // --- basalt terrace and scattered rocks -----------------------------------
  const terrainGeo = trackGeo(new CylinderGeometry(0.047, 0.051, GROUND_Y, 24, 1));
  const terrain = new Mesh(terrainGeo, terrainMat);
  terrain.name = 'l8-terrace';
  terrain.position.y = GROUND_Y / 2;
  root.add(terrain);

  const rockGeo = trackGeo(new DodecahedronGeometry(1, 0));
  const ROCKS = 24;
  const rocks = new InstancedMesh(rockGeo, rockMat, ROCKS);
  rocks.name = 'l8-rocks';
  rocks.frustumCulled = false;
  const dummy = new Object3D();
  const rng = mulberry32(0x8f3a11);
  for (let i = 0; i < ROCKS; i++) {
    const angle = (i / ROCKS) * TAU + (rng() - 0.5) * 0.24;
    const radius = 0.043 + rng() * 0.007;
    const s = 0.0034 + rng() * 0.0048;
    dummy.position.set(Math.cos(angle) * radius, s * 0.42, Math.sin(angle) * radius);
    dummy.rotation.set(rng() * TAU, rng() * TAU, rng() * TAU);
    dummy.scale.set(s * (0.8 + rng() * 0.5), s * (0.7 + rng() * 0.5), s * (0.8 + rng() * 0.5));
    dummy.updateMatrix();
    rocks.setMatrixAt(i, dummy.matrix);
  }
  rocks.instanceMatrix.needsUpdate = true;
  root.add(rocks);

  // --- lava rivers and pools, plus additive pool glow -----------------------
  const lavaGeo = trackGeo(buildLavaGeometry());
  const lava = new Mesh(lavaGeo, lavaMat);
  lava.name = 'l8-lava';
  lava.frustumCulled = false;
  root.add(lava);

  const glowGeo = trackGeo(new PlaneGeometry(0.11, 0.11));
  const glow = new Mesh(glowGeo, glowMat);
  glow.name = 'l8-lava-glow';
  glow.rotation.x = -Math.PI / 2;
  glow.position.y = LAVA_Y - 0.0002;
  glow.renderOrder = 1;
  root.add(glow);

  // --- code-built foundry ----------------------------------------------------
  const unitBox = trackGeo(new BoxGeometry(1, 1, 1));

  function makeBoxInstances(name, boxes, material) {
    const inst = new InstancedMesh(unitBox, material, boxes.length);
    inst.name = name;
    inst.frustumCulled = false;
    boxes.forEach((b, i) => {
      dummy.position.set(b.x, b.y, b.z);
      dummy.rotation.set(0, b.ry || 0, 0);
      dummy.scale.set(b.sx, b.sy, b.sz);
      dummy.updateMatrix();
      inst.setMatrixAt(i, dummy.matrix);
    });
    inst.instanceMatrix.needsUpdate = true;
    root.add(inst);
    return inst;
  }

  // Dark iron boxes: plinth, hall, two front buttresses, rear annex.
  makeBoxInstances('l8-foundry-iron', [
    { x: -0.017, y: 0.0100, z: -0.012, sx: 0.042, sy: 0.005, sz: 0.030 },
    { x: -0.017, y: 0.0215, z: -0.012, sx: 0.036, sy: 0.018, sz: 0.024 },
    { x: -0.0335, y: 0.0190, z: 0.0005, sx: 0.004, sy: 0.023, sz: 0.004 },
    { x: -0.0005, y: 0.0190, z: 0.0005, sx: 0.004, sy: 0.023, sz: 0.004 },
    { x: -0.012, y: 0.0175, z: -0.024, sx: 0.018, sy: 0.010, sz: 0.010 },
  ], ironMat);

  // Brass trim: base band, furnace frame, cornice, roof finial.
  makeBoxInstances('l8-foundry-brass', [
    { x: -0.017, y: 0.0128, z: -0.012, sx: 0.0435, sy: 0.0013, sz: 0.0315 },
    { x: -0.0232, y: 0.0210, z: 0.0004, sx: 0.0015, sy: 0.0105, sz: 0.0014 },
    { x: -0.0108, y: 0.0210, z: 0.0004, sx: 0.0015, sy: 0.0105, sz: 0.0014 },
    { x: -0.017, y: 0.0268, z: 0.0004, sx: 0.0139, sy: 0.0015, sz: 0.0014 },
    { x: -0.017, y: 0.0309, z: -0.012, sx: 0.038, sy: 0.0012, sz: 0.026 },
    { x: -0.017, y: 0.0430, z: -0.012, sx: 0.0022, sy: 0.0036, sz: 0.0022 },
  ], brassMat);

  // Glowing openings: furnace mouth, two windows, molten crucible top.
  makeBoxInstances('l8-foundry-hot', [
    { x: -0.017, y: 0.0212, z: 0.0002, sx: 0.0095, sy: 0.0082, sz: 0.0008 },
    { x: -0.0300, y: 0.0225, z: 0.0002, sx: 0.0024, sy: 0.0042, sz: 0.0008 },
    { x: -0.0060, y: 0.0225, z: 0.0002, sx: 0.0024, sy: 0.0042, sz: 0.0008 },
    { x: 0.0090, y: 0.0148, z: 0.0040, sx: 0.0075, sy: 0.0009, sz: 0.0075 },
  ], hotMat);

  // Pitched roof (four-sided pyramid over the hall, overhanging the walls).
  const roofGeo = trackGeo(new ConeGeometry(1, 1, 4));
  const roof = new Mesh(roofGeo, roofMat);
  roof.name = 'l8-foundry-roof';
  roof.rotation.y = Math.PI / 4;
  roof.scale.set(0.0283, 0.011, 0.0212);
  roof.position.set(-0.017, 0.0360, -0.012);
  root.add(roof);

  // Eight chimney stacks in two rows of four.
  const stacks = [
    { x: -0.030, z: -0.019, h: 0.032 },
    { x: -0.021, z: -0.019, h: 0.035 },
    { x: -0.012, z: -0.019, h: 0.031 },
    { x: -0.003, z: -0.019, h: 0.033 },
    { x: -0.027, z: -0.006, h: 0.027 },
    { x: -0.018, z: -0.006, h: 0.030 },
    { x: -0.009, z: -0.006, h: 0.028 },
    { x: 0.000, z: -0.006, h: 0.026 },
  ];
  const stackBaseY = 0.0205;
  const stackGeo = trackGeo(new CylinderGeometry(0.74, 1.0, 1, 8));
  const stackMesh = new InstancedMesh(stackGeo, ironMat, stacks.length);
  stackMesh.name = 'l8-chimney-stacks';
  stackMesh.frustumCulled = false;
  for (let i = 0; i < stacks.length; i++) {
    const s = stacks[i];
    dummy.position.set(s.x, stackBaseY + s.h / 2, s.z);
    dummy.rotation.set(0, 0, 0);
    dummy.scale.set(0.0028, s.h, 0.0028);
    dummy.updateMatrix();
    stackMesh.setMatrixAt(i, dummy.matrix);
  }
  stackMesh.instanceMatrix.needsUpdate = true;
  root.add(stackMesh);

  // Boiler, two connecting pipes and the crucible (one instanced cylinder mesh).
  const cylGeo = trackGeo(new CylinderGeometry(1, 1, 1, 8));
  const pipeSpecs = [
    { x: -0.040, y: 0.0135, z: -0.012, r: 0.0060, len: 0.020, rx: Math.PI / 2, rz: 0 },
    { x: -0.0375, y: 0.0170, z: -0.008, r: 0.0012, len: 0.011, rx: 0, rz: Math.PI / 2 },
    { x: -0.0375, y: 0.0170, z: -0.016, r: 0.0012, len: 0.011, rx: 0, rz: Math.PI / 2 },
    { x: 0.009, y: 0.0105, z: 0.004, r: 0.0042, len: 0.006, rx: 0, rz: 0 },
  ];
  const pipeMesh = new InstancedMesh(cylGeo, ironMat, pipeSpecs.length);
  pipeMesh.name = 'l8-foundry-cylinders';
  pipeMesh.frustumCulled = false;
  pipeSpecs.forEach((p, i) => {
    dummy.position.set(p.x, p.y, p.z);
    dummy.rotation.set(p.rx, 0, p.rz);
    dummy.scale.set(p.r, p.len, p.r);
    dummy.updateMatrix();
    pipeMesh.setMatrixAt(i, dummy.matrix);
  });
  pipeMesh.instanceMatrix.needsUpdate = true;
  root.add(pipeMesh);

  // Brass rings on boiler and stack collars.
  const ringSpecs = [];
  ringSpecs.push({ x: -0.040, y: 0.0135, z: -0.018, r: 0.0065, len: 0.0015, rx: Math.PI / 2, rz: 0 });
  ringSpecs.push({ x: -0.040, y: 0.0135, z: -0.006, r: 0.0065, len: 0.0015, rx: Math.PI / 2, rz: 0 });
  for (let i = 0; i < stacks.length; i++) {
    const s = stacks[i];
    ringSpecs.push({
      x: s.x, y: stackBaseY + s.h - 0.0034, z: s.z, r: 0.0031, len: 0.0012, rx: 0, rz: 0,
    });
  }
  const ringMesh = new InstancedMesh(cylGeo, brassMat, ringSpecs.length);
  ringMesh.name = 'l8-foundry-rings';
  ringMesh.frustumCulled = false;
  ringSpecs.forEach((p, i) => {
    dummy.position.set(p.x, p.y, p.z);
    dummy.rotation.set(p.rx, 0, p.rz);
    dummy.scale.set(p.r, p.len, p.r);
    dummy.updateMatrix();
    ringMesh.setMatrixAt(i, dummy.matrix);
  });
  ringMesh.instanceMatrix.needsUpdate = true;
  root.add(ringMesh);

  // Glowing caps on the stacks: active when that stack is smoking.
  const capGeo = trackGeo(new CylinderGeometry(1, 1, 1, 8));
  const capMesh = new InstancedMesh(capGeo, capMat, stacks.length);
  capMesh.name = 'l8-stack-caps';
  capMesh.frustumCulled = false;
  for (let i = 0; i < stacks.length; i++) {
    const s = stacks[i];
    dummy.position.set(s.x, stackBaseY + s.h + 0.0004, s.z);
    dummy.rotation.set(0, 0, 0);
    dummy.scale.set(0.0024, 0.0016, 0.0024);
    dummy.updateMatrix();
    capMesh.setMatrixAt(i, dummy.matrix);
    capMesh.setColorAt(i, new Color(0x1b1512));
  }
  capMesh.instanceMatrix.needsUpdate = true;
  if (capMesh.instanceColor) capMesh.instanceColor.needsUpdate = true;
  root.add(capMesh);

  // --- smoke: 8 columns x 12 billboard puffs in one InstancedMesh -------------
  const totalPuffs = MAX_SMOKE_COLUMNS * SMOKE_PUFFS_PER_COLUMN;
  const puffGeo = trackGeo(new PlaneGeometry(1, 1));
  const phases = new Float32Array(totalPuffs);
  const seeds = new Float32Array(totalPuffs);
  const columns = new Float32Array(totalPuffs);
  const smokeRng = mulberry32(0x51c0de);
  const smoke = new InstancedMesh(puffGeo, smokeMat, totalPuffs);
  smoke.name = 'l8-smoke';
  smoke.frustumCulled = false;
  for (let c = 0; c < MAX_SMOKE_COLUMNS; c++) {
    const s = stacks[c];
    const topY = stackBaseY + s.h + 0.0012;
    const colOffset = smokeRng();
    for (let p = 0; p < SMOKE_PUFFS_PER_COLUMN; p++) {
      const idx = c * SMOKE_PUFFS_PER_COLUMN + p;
      dummy.position.set(s.x, topY, s.z);
      dummy.rotation.set(0, 0, 0);
      dummy.scale.set(1, 1, 1);
      dummy.updateMatrix();
      smoke.setMatrixAt(idx, dummy.matrix);
      phases[idx] = (p / SMOKE_PUFFS_PER_COLUMN + colOffset) % 1;
      seeds[idx] = smokeRng();
      columns[idx] = c;
    }
  }
  puffGeo.setAttribute('aPhase', new InstancedBufferAttribute(phases, 1));
  puffGeo.setAttribute('aSeed', new InstancedBufferAttribute(seeds, 1));
  puffGeo.setAttribute('aColumn', new InstancedBufferAttribute(columns, 1));
  smoke.instanceMatrix.needsUpdate = true;
  root.add(smoke);

  // Warm point light near the pools so the foundry catches lava glow.
  const glowLight = new PointLight(0xff6a22, 0.001, 0.2, 2);
  glowLight.name = 'l8-lava-light';
  glowLight.position.set(0.004, 0.026, 0.016);
  root.add(glowLight);

  // --- data application ------------------------------------------------------
  const HOT_DARK = new Color().setRGB(0.22, 0.055, 0.015);
  const HOT_BRIGHT = new Color().setRGB(1.0, 0.62, 0.16);
  const CAP_COLD = new Color().setRGB(0.055, 0.048, 0.044);
  const CAP_HOT_DARK = new Color().setRGB(0.48, 0.12, 0.02);
  const CAP_HOT_BRIGHT = new Color().setRGB(1.0, 0.76, 0.28);
  const tmpColor = new Color();

  function applyData(parsed) {
    state.data = parsed;
    const h = parsed.heat;
    lavaMat.uniforms.uHeat.value = h;
    lavaMat.uniforms.uSpeed.value = flowSpeedFor(h);
    glowMat.uniforms.uHeat.value = h;
    smokeMat.uniforms.uActiveColumns.value = parsed.smokeColumns;
    smokeMat.uniforms.uHeat.value = h;

    tmpColor.copy(HOT_DARK).lerp(HOT_BRIGHT, h);
    hotMat.color.copy(tmpColor);
    glowLight.intensity = 0.0004 + 0.0018 * h;

    for (let i = 0; i < MAX_SMOKE_COLUMNS; i++) {
      if (i < parsed.smokeColumns) {
        tmpColor.copy(CAP_HOT_DARK).lerp(CAP_HOT_BRIGHT, h);
      } else {
        tmpColor.copy(CAP_COLD);
      }
      capMesh.setColorAt(i, tmpColor);
    }
    if (capMesh.instanceColor) capMesh.instanceColor.needsUpdate = true;
  }

  function setData(data) {
    if (state.destroyed) return;
    applyData(parseForgeData(data));
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion && (state.data.heat > 0 || state.data.smokeColumns > 0);
    if (active) {
      state.time += step;
      lavaMat.uniforms.uTime.value = state.time;
      glowMat.uniforms.uTime.value = state.time;
      smokeMat.uniforms.uTime.value = state.time;
    }
    state.motionLeft = 0;
    return active;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    state.motionLeft = 0;
    // Turning motion ON needs a frame to start drawing again; turning it OFF
    // needs none, because the last rendered frame is already the resting
    // picture and update() skips its uniform work when inactive. Queuing a
    // frame here left the on-demand loop stuck pending when the queued
    // requestAnimationFrame never drained after a long synchronous run.
    if (on && onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return state.lite;
    state.lite = Boolean(flag);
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

  function countGeometryTriangles(geometry) {
    if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
    if (geometry.index) return geometry.index.count / 3;
    return geometry.attributes.position.count / 3;
  }

  function countTriangles() {
    let triangles = 0;
    root.traverse((obj) => {
      if (!obj.isMesh) return;
      const base = countGeometryTriangles(obj.geometry);
      triangles += base * (obj.isInstancedMesh ? obj.count : 1);
    });
    return Math.round(triangles);
  }

  function countDrawCalls() {
    let calls = 0;
    root.traverse((obj) => {
      if ((obj.isMesh || obj.isSprite) && obj.visible) calls += 1;
    });
    return calls;
  }

  function getStats() {
    const d = state.data;
    return {
      heat: d.heat,
      jobs: d.jobs,
      smokeColumns: d.smokeColumns,
      maxSmokeColumns: MAX_SMOKE_COLUMNS,
      flowSpeed: flowSpeedFor(d.heat),
      brightness: brightnessFor(d.heat),
      motion: state.motion,
      motionLeft: state.motionLeft,
      time: state.time,
      triangles: countTriangles(),
      drawCalls: countDrawCalls(),
      lite: state.lite,
      destroyed: state.destroyed,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    if (root.parent) root.parent.remove(root);
    const geometrySet = new Set(geos);
    const materialSet = new Set(mats);
    root.traverse((obj) => {
      if (obj.isInstancedMesh && typeof obj.dispose === 'function') obj.dispose();
      if (obj.geometry) geometrySet.add(obj.geometry);
      if (obj.material) {
        if (Array.isArray(obj.material)) for (const m of obj.material) materialSet.add(m);
        else materialSet.add(obj.material);
      }
    });
    for (const material of materialSet) {
      if (material.map && typeof material.map.dispose === 'function') material.map.dispose();
      if (typeof material.dispose === 'function') material.dispose();
    }
    for (const geometry of geometrySet) {
      if (typeof geometry.dispose === 'function') geometry.dispose();
    }
  }

  applyData(parseForgeData(null));

  return {
    setData,
    update,
    dispose,
    setMotion,
    setLite,
    getLite,
    invalidate,
    getStats,
  };
}
