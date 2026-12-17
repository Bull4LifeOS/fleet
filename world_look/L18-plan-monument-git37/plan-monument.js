/**
 * L18 look piece: the Plan monument.
 *
 * A spiral staircase monument built entirely in code. The lit steps climb from the
 * bottom to the goal's done share, the next step pulses with an additive glow and a
 * rising beam, a central spire fills to the same share, and a CanvasTexture plaque
 * shows the next short words. Nothing here is hub data, global state or network I/O:
 * every visual comes from `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 * Data shape: `{ done: n, total: n, next: 'short words' }`.
 *
 * Placement: the piece sits at one point on a planet of radius 1, given by
 * `opts = { lat, lon, scale }`; it is about 0.10 across and never wider than 0.12.
 */
import {
  AdditiveBlending,
  BufferGeometry,
  CanvasTexture,
  CircleGeometry,
  Color,
  ConeGeometry,
  CylinderGeometry,
  DoubleSide,
  Float32BufferAttribute,
  Group,
  InstancedMesh,
  LinearFilter,
  Mesh,
  Object3D,
  Quaternion,
  ShaderMaterial,
  SphereGeometry,
  Sprite,
  SpriteMaterial,
  SRGBColorSpace,
  TorusGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;

/** Number of spiral steps that divide the goal's done share. */
export const STEP_COUNT = 20;

const SPIRAL_TURNS = 1.55;
const STEP_RISE = 0.0040;
const STEP_HEIGHT = 0.0044;
const STEP_BASE_Y = 0.0085;
const STEP_INNER = 0.013;
const STEP_OUTER = 0.043;
const STEP_START = -0.55;
const CORE_BASE_Y = 0.0095;
const CORE_HEIGHT = 0.083;
const SETTLE_TIME = 0.75;

const LIT_STEP = new Color(0xffc45e).multiplyScalar(1.42);
const UNLIT_STEP = new Color(0x5c4228);
const PLAQUE_W = 512;
const PLAQUE_H = 160;

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

/**
 * Parse the goal row into the shape the monument draws.
 *
 * `done` is clamped to [0, total]; `share` is done/total (0 when total is 0);
 * `litSteps` is the rounded share over STEP_COUNT; `nextIndex` is the first unlit
 * step (-1 when complete); `next` is the trimmed short words string ('' otherwise).
 */
export function parsePlan(data) {
  const row = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  const doneRaw = row.done;
  const totalRaw = row.total;
  const doneNum = doneRaw === null || doneRaw === undefined || doneRaw === '' ? 0 : Number(doneRaw);
  const totalNum = totalRaw === null || totalRaw === undefined || totalRaw === '' ? 0 : Number(totalRaw);
  const done = Number.isFinite(doneNum) ? Math.max(0, doneNum) : 0;
  const total = Number.isFinite(totalNum) ? Math.max(0, totalNum) : 0;
  const share = total > 0 ? clamp(done / total, 0, 1) : 0;
  const litSteps = Math.round(share * STEP_COUNT);
  const complete = total > 0 && done >= total;
  const nextIndex = complete ? -1 : Math.min(litSteps, STEP_COUNT - 1);
  const next = typeof row.next === 'string' ? row.next.trim() : '';
  return { done, total, share, litSteps, complete, nextIndex, next };
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches L3/L7). */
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

const SURFACE_VERTEX = `
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec4 world = modelMatrix * vec4(position, 1.0);
    vWorldW = world.xyz;
    vNormalW = normalize(mat3(modelMatrix) * normal);
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const SURFACE_FRAGMENT = `
  uniform vec3 uColor;
  uniform float uEmissive;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec3 n = normalize(vNormalW);
    vec3 key = normalize(vec3(-0.55, 0.65, 0.55));
    float diff = clamp(dot(n, key) * 0.62 + 0.38, 0.0, 1.0);
    vec3 viewDir = normalize(cameraPosition - vWorldW);
    float rim = pow(1.0 - max(dot(n, viewDir), 0.0), 2.6);
    vec3 rgb = uColor * (0.26 + 0.95 * diff + 0.32 * rim) + uColor * uEmissive;
    gl_FragColor = vec4(rgb, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const STEP_VERTEX = `
  varying vec3 vColor;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec4 world = modelMatrix * instanceMatrix * vec4(position, 1.0);
    vWorldW = world.xyz;
    vNormalW = normalize(mat3(modelMatrix) * mat3(instanceMatrix) * normal);
    vColor = instanceColor;
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const STEP_FRAGMENT = `
  varying vec3 vColor;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec3 n = normalize(vNormalW);
    vec3 key = normalize(vec3(-0.55, 0.65, 0.55));
    float diff = clamp(dot(n, key) * 0.58 + 0.42, 0.0, 1.0);
    vec3 viewDir = normalize(cameraPosition - vWorldW);
    float rim = pow(1.0 - max(dot(n, viewDir), 0.0), 2.2);
    vec3 rgb = vColor * (0.34 + 0.82 * diff + 0.28 * rim);
    gl_FragColor = vec4(rgb, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const GLOW_VERTEX = `
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec4 world = modelMatrix * vec4(position, 1.0);
    vWorldW = world.xyz;
    vNormalW = normalize(mat3(modelMatrix) * normal);
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const GLOW_FRAGMENT = `
  uniform vec3 uColor;
  uniform float uOpacity;
  uniform float uFresnel;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec3 n = normalize(vNormalW);
    vec3 viewDir = normalize(cameraPosition - vWorldW);
    float f = pow(1.0 - max(dot(n, viewDir), 0.0), uFresnel);
    float gain = 0.72 + 0.90 * f;
    vec3 rgb = uColor * gain * uOpacity;
    float alpha = clamp((0.55 + 0.45 * f) * uOpacity, 0.0, 1.0);
    gl_FragColor = vec4(rgb, alpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const CORE_VERTEX = `
  varying vec2 vUv;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vUv = uv;
    vec4 world = modelMatrix * vec4(position, 1.0);
    vWorldW = world.xyz;
    vNormalW = normalize(mat3(modelMatrix) * normal);
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const CORE_FRAGMENT = `
  uniform vec3 uColor;
  uniform float uOpacity;
  varying vec2 vUv;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec3 n = normalize(vNormalW);
    vec3 viewDir = normalize(cameraPosition - vWorldW);
    float f = pow(1.0 - max(dot(n, viewDir), 0.0), 1.8);
    float rise = smoothstep(0.0, 1.0, vUv.y);
    vec3 rgb = uColor * (0.55 + 0.65 * rise + 0.80 * f) * uOpacity;
    float alpha = clamp((0.45 + 0.35 * rise + 0.20 * f) * uOpacity, 0.0, 1.0);
    gl_FragColor = vec4(rgb, alpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const BEAM_VERTEX = `
  uniform float uHeight;
  varying vec3 vNormalW;
  varying vec3 vViewDirW;
  varying float vRise;
  void main() {
    vec4 world = modelMatrix * vec4(position, 1.0);
    vNormalW = normalize(mat3(modelMatrix) * normal);
    vViewDirW = normalize(cameraPosition - world.xyz);
    vRise = clamp(position.y / max(uHeight, 0.0001), 0.0, 1.0);
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const BEAM_FRAGMENT = `
  uniform vec3 uColor;
  uniform float uFresnelPower;
  uniform float uOpacity;
  varying vec3 vNormalW;
  varying vec3 vViewDirW;
  varying float vRise;
  void main() {
    float f = pow(1.0 - max(dot(normalize(vNormalW), normalize(vViewDirW)), 0.0), uFresnelPower);
    float fall = pow(1.0 - vRise, 1.5);
    float alpha = clamp((0.24 + 0.76 * f) * fall * uOpacity, 0.0, 0.95);
    vec3 rgb = uColor * (0.72 + 1.25 * f) * uOpacity;
    gl_FragColor = vec4(rgb, alpha);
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
  uniform vec3 uColor;
  uniform float uOpacity;
  varying vec2 vUv;
  void main() {
    float d = length(vUv - vec2(0.5));
    float a = pow(smoothstep(0.5, 0.06, d), 1.8);
    gl_FragColor = vec4(uColor * (0.45 + 0.80 * a), a * uOpacity);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

/** Build one annular-sector wedge prism with flat per-face normals (12 triangles). */
function makeWedgeGeometry(r0, r1, span, height) {
  const a0 = -span / 2;
  const a1 = span / 2;
  const mid = (a0 + a1) / 2;
  const p = (r, a, y) => [r * Math.cos(a), y, r * Math.sin(a)];
  const positions = [];
  const normals = [];
  const tri = (a, b, c, n) => {
    positions.push(...a, ...b, ...c);
    normals.push(...n, ...n, ...n);
  };
  const quad = (a, b, c, d, n) => {
    tri(a, b, c, n);
    tri(a, c, d, n);
  };
  const t00 = p(r0, a0, height);
  const t01 = p(r0, a1, height);
  const t10 = p(r1, a0, height);
  const t11 = p(r1, a1, height);
  const b00 = p(r0, a0, 0);
  const b01 = p(r0, a1, 0);
  const b10 = p(r1, a0, 0);
  const b11 = p(r1, a1, 0);
  const up = [0, 1, 0];
  const down = [0, -1, 0];
  const outer = [Math.cos(mid), 0, Math.sin(mid)];
  const inner = [-Math.cos(mid), 0, -Math.sin(mid)];
  const cap0 = [Math.sin(a0), 0, -Math.cos(a0)];
  const cap1 = [-Math.sin(a1), 0, Math.cos(a1)];
  quad(t00, t10, t11, t01, up);
  quad(b00, b01, b11, b10, down);
  quad(t10, b10, b11, t11, outer);
  quad(t00, t01, b01, b00, inner);
  quad(t00, b00, b10, t10, cap0);
  quad(t01, t11, b11, b01, cap1);
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(positions, 3));
  geo.setAttribute('normal', new Float32BufferAttribute(normals, 3));
  geo.computeBoundingSphere();
  return geo;
}

function makeSurfaceMaterial(color, emissive = 0) {
  return new ShaderMaterial({
    uniforms: {
      uColor: { value: new Color(color) },
      uEmissive: { value: emissive },
    },
    vertexShader: SURFACE_VERTEX,
    fragmentShader: SURFACE_FRAGMENT,
  });
}

function makeGlowMaterial(color, opacity = 0.9, fresnel = 1.6) {
  return new ShaderMaterial({
    uniforms: {
      uColor: { value: new Color(color) },
      uOpacity: { value: opacity },
      uFresnel: { value: fresnel },
    },
    vertexShader: GLOW_VERTEX,
    fragmentShader: GLOW_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
}

function countGeometryTriangles(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  if (geometry.index) return geometry.index.count / 3;
  return geometry.attributes.position.count / 3;
}

function roundRectPath(ctx, x, y, w, h, r) {
  const rr = Math.min(r, w / 2, h / 2);
  ctx.beginPath();
  ctx.moveTo(x + rr, y);
  ctx.lineTo(x + w - rr, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + rr);
  ctx.lineTo(x + w, y + h - rr);
  ctx.quadraticCurveTo(x + w, y + h, x + w - rr, y + h);
  ctx.lineTo(x + rr, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - rr);
  ctx.lineTo(x, y + rr);
  ctx.quadraticCurveTo(x, y, x + rr, y);
  ctx.closePath();
}

/**
 * Build one L18 Plan monument. `opts` may carry `lat`, `lon`, `scale`,
 * `onInvalidate` and `lite` (accepted for API parity; the piece is already light).
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const lat = Number.isFinite(Number(options.lat)) ? Number(options.lat) : 18;
  const lon = Number.isFinite(Number(options.lon)) ? Number(options.lon) : 52;
  const scale = Number.isFinite(Number(options.scale)) ? clamp(Number(options.scale), 0.2, 5) : 1;

  const root = new Group();
  root.name = 'l18-plan-monument';

  const normal = latLonToUnit(lat, lon);
  root.position.copy(normal).multiplyScalar(1.0005);
  const up = new Vector3(0, 1, 0);
  if (normal.y < -0.999) {
    root.quaternion.setFromAxisAngle(new Vector3(1, 0, 0), Math.PI);
  } else {
    root.quaternion.copy(new Quaternion().setFromUnitVectors(up, normal));
  }
  root.scale.setScalar(scale);
  scene.add(root);

  const state = {
    destroyed: false,
    lite: Boolean(options.lite),
    motion: false,
    motionLeft: 0,
    time: 0,
    plan: parsePlan(null),
    haloBase: 0.28,
    raw: 0,
    accepted: 0,
    dropped: 0,
    ignored: 0,
  };

  // --- base plinth ---------------------------------------------------------
  const stoneMat = makeSurfaceMaterial(0x3a2a1e, 0.02);
  const bronzeMat = makeSurfaceMaterial(0x6b4c28, 0.05);
  const goldMat = makeSurfaceMaterial(0xf5c870, 0.34);

  const lowerGeo = new CylinderGeometry(0.044, 0.049, 0.006, 12);
  const lower = new Mesh(lowerGeo, stoneMat);
  lower.name = 'l18-plinth-lower';
  lower.position.y = 0.001;
  root.add(lower);

  const upperGeo = new CylinderGeometry(0.036, 0.043, 0.0045, 12);
  const upper = new Mesh(upperGeo, bronzeMat);
  upper.name = 'l18-plinth-upper';
  upper.position.y = 0.00625;
  root.add(upper);

  const trimGeo = new TorusGeometry(0.0395, 0.0014, 6, 40);
  const trim = new Mesh(trimGeo, goldMat);
  trim.name = 'l18-base-trim';
  trim.rotation.x = Math.PI / 2;
  trim.position.y = 0.0086;
  root.add(trim);

  // Ground halo: additive radial glow around the base.
  const haloMat = new ShaderMaterial({
    uniforms: {
      uColor: { value: new Color(0xf5c870) },
      uOpacity: { value: state.haloBase },
    },
    vertexShader: HALO_VERTEX,
    fragmentShader: HALO_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
  });
  const haloGeo = new CircleGeometry(0.058, 48);
  const halo = new Mesh(haloGeo, haloMat);
  halo.name = 'l18-halo';
  halo.rotation.x = -Math.PI / 2;
  halo.position.y = 0.0030;
  halo.renderOrder = 1;
  root.add(halo);

  const groundRingMat = makeGlowMaterial(0xffc45e, 0.55, 0.6);
  const groundRingGeo = new TorusGeometry(0.0525, 0.0012, 6, 48);
  const groundRing = new Mesh(groundRingGeo, groundRingMat);
  groundRing.name = 'l18-ground-ring';
  groundRing.rotation.x = Math.PI / 2;
  groundRing.position.y = 0.0062;
  groundRing.renderOrder = 1;
  root.add(groundRing);

  // --- spiral staircase ----------------------------------------------------
  const angleStep = (TAU * SPIRAL_TURNS) / STEP_COUNT;
  const stepGeometry = makeWedgeGeometry(STEP_INNER, STEP_OUTER, angleStep * 0.84, STEP_HEIGHT);
  const stepMaterial = new ShaderMaterial({
    vertexShader: STEP_VERTEX,
    fragmentShader: STEP_FRAGMENT,
    side: DoubleSide,
  });
  const steps = new InstancedMesh(stepGeometry, stepMaterial, STEP_COUNT);
  steps.name = 'l18-spiral-steps';
  steps.frustumCulled = false;
  const dummy = new Object3D();
  const stepAngle = (i) => STEP_START + i * angleStep;
  const stepY = (i) => STEP_BASE_Y + i * STEP_RISE;
  for (let i = 0; i < STEP_COUNT; i++) {
    dummy.position.set(0, stepY(i), 0);
    dummy.rotation.set(0, -stepAngle(i), 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    steps.setMatrixAt(i, dummy.matrix);
    steps.setColorAt(i, UNLIT_STEP);
  }
  steps.instanceMatrix.needsUpdate = true;
  if (steps.instanceColor) steps.instanceColor.needsUpdate = true;
  root.add(steps);

  // Four small obelisk pillars on the plinth corners.
  const pillarGeo = new CylinderGeometry(0.0016, 0.0026, 0.014, 5);
  pillarGeo.translate(0, 0.007, 0);
  const pillarMat = makeSurfaceMaterial(0x8a6a3a, 0.10);
  const pillars = new InstancedMesh(pillarGeo, pillarMat, 4);
  pillars.name = 'l18-pillars';
  pillars.frustumCulled = false;
  for (let i = 0; i < 4; i++) {
    const a = Math.PI / 4 + (i * Math.PI) / 2;
    dummy.position.set(Math.cos(a) * 0.0455, 0.0080, Math.sin(a) * 0.0455);
    dummy.rotation.set(0, -a, 0);
    dummy.scale.set(1, 1, 1);
    dummy.updateMatrix();
    pillars.setMatrixAt(i, dummy.matrix);
  }
  pillars.instanceMatrix.needsUpdate = true;
  root.add(pillars);

  // --- central progress spire ---------------------------------------------
  const columnGeo = new CylinderGeometry(0.0122, 0.0132, 0.0855, 12, 1, true);
  const columnMat = makeGlowMaterial(0xa87838, 0.62, 1.7);
  const column = new Mesh(columnGeo, columnMat);
  column.name = 'l18-spire-column';
  column.position.y = 0.05125;
  column.renderOrder = 2;
  root.add(column);

  const coreGeo = new CylinderGeometry(0.0072, 0.0072, 1, 12, 1, false);
  coreGeo.translate(0, 0.5, 0);
  const coreMat = new ShaderMaterial({
    uniforms: {
      uColor: { value: new Color(0xffd27a) },
      uOpacity: { value: 0.95 },
    },
    vertexShader: CORE_VERTEX,
    fragmentShader: CORE_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
  const core = new Mesh(coreGeo, coreMat);
  core.name = 'l18-spire-fill';
  core.position.y = CORE_BASE_Y;
  core.renderOrder = 1;
  root.add(core);

  const ringGeo = new TorusGeometry(0.0125, 0.0016, 6, 28);
  const ringMat = makeGlowMaterial(0xffe6a8, 0.9, 1.2);
  const ring = new Mesh(ringGeo, ringMat);
  ring.name = 'l18-progress-ring';
  ring.rotation.x = Math.PI / 2;
  ring.position.y = CORE_BASE_Y;
  ring.renderOrder = 3;
  root.add(ring);

  const crownGeo = new SphereGeometry(0.0048, 14, 10);
  const crownMat = makeGlowMaterial(0xffd27a, 0.82, 1.5);
  const crown = new Mesh(crownGeo, crownMat);
  crown.name = 'l18-crown-orb';
  crown.position.y = 0.0965;
  crown.renderOrder = 3;
  root.add(crown);

  const crownRingGeo = new TorusGeometry(0.0105, 0.0009, 6, 32);
  const crownRingMat = makeGlowMaterial(0xffc45e, 0.65, 1.1);
  const crownRing = new Mesh(crownRingGeo, crownRingMat);
  crownRing.name = 'l18-crown-ring';
  crownRing.position.y = 0.0965;
  crownRing.rotation.x = Math.PI * 0.36;
  crownRing.renderOrder = 3;
  root.add(crownRing);

  // --- next step glow + rising beam ----------------------------------------
  const nextMat = makeGlowMaterial(0xffc45e, 0.90, 1.15);
  const nextStep = new Mesh(stepGeometry, nextMat);
  nextStep.name = 'l18-next-step';
  nextStep.scale.set(1.015, 1.08, 1.015);
  nextStep.renderOrder = 4;
  root.add(nextStep);

  const BEAM_HEIGHT = 0.042;
  const beamGeo = new ConeGeometry(0.0036, BEAM_HEIGHT, 10, 1, true);
  beamGeo.translate(0, BEAM_HEIGHT / 2, 0);
  const beamMat = new ShaderMaterial({
    uniforms: {
      uColor: { value: new Color(0xffb850) },
      uHeight: { value: BEAM_HEIGHT },
      uFresnelPower: { value: 2.8 },
      uOpacity: { value: 0.88 },
    },
    vertexShader: BEAM_VERTEX,
    fragmentShader: BEAM_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
  const beam = new Mesh(beamGeo, beamMat);
  beam.name = 'l18-next-beam';
  beam.renderOrder = 4;
  root.add(beam);

  // --- next-words plaque ---------------------------------------------------
  let plaqueCanvas = null;
  let plaqueCtx = null;
  let plaqueTexture = null;
  if (typeof document !== 'undefined' && typeof document.createElement === 'function') {
    plaqueCanvas = document.createElement('canvas');
    plaqueCanvas.width = PLAQUE_W;
    plaqueCanvas.height = PLAQUE_H;
    plaqueCtx = plaqueCanvas.getContext('2d');
    plaqueTexture = new CanvasTexture(plaqueCanvas);
    plaqueTexture.colorSpace = SRGBColorSpace;
    plaqueTexture.minFilter = LinearFilter;
    plaqueTexture.magFilter = LinearFilter;
    plaqueTexture.generateMipmaps = false;
  }
  const plaqueMat = new SpriteMaterial({
    map: plaqueTexture || null,
    transparent: true,
    depthWrite: false,
    color: 0xffffff,
  });
  const plaque = new Sprite(plaqueMat);
  plaque.name = 'l18-plaque';
  plaque.position.set(0, 0.114, 0);
  plaque.scale.set(0.074, 0.0231, 1);
  plaque.renderOrder = 5;
  root.add(plaque);

  function drawPlaque(plan) {
    if (!plaqueCtx || !plaqueTexture) return;
    const ctx = plaqueCtx;
    ctx.clearRect(0, 0, PLAQUE_W, PLAQUE_H);
    roundRectPath(ctx, 4, 4, PLAQUE_W - 8, PLAQUE_H - 8, 22);
    ctx.fillStyle = 'rgba(7, 10, 17, 0.88)';
    ctx.fill();
    ctx.lineWidth = 4;
    ctx.strokeStyle = '#f5c870';
    ctx.stroke();
    ctx.textBaseline = 'alphabetic';
    ctx.fillStyle = '#f5c870';
    ctx.font = 'bold 24px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
    ctx.textAlign = 'left';
    ctx.fillText(`PLAN \u00b7 ${plan.done}/${plan.total}`, 28, 44);
    ctx.textAlign = 'right';
    ctx.fillText(`${Math.round(plan.share * 100)}%`, PLAQUE_W - 28, 44);
    ctx.textAlign = 'center';
    ctx.fillStyle = plan.complete ? '#ffe8b0' : '#ffffff';
    const text = plan.complete ? 'goal complete' : (plan.next || '\u2014');
    let size = 54;
    ctx.font = `bold ${size}px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`;
    while (ctx.measureText(text).width > PLAQUE_W - 56 && size > 20) {
      size -= 2;
      ctx.font = `bold ${size}px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`;
    }
    ctx.fillText(text, PLAQUE_W / 2, 112);
    plaqueTexture.needsUpdate = true;
  }

  function updatePulse(pulse) {
    const plan = state.plan;
    nextMat.uniforms.uOpacity.value = 0.92 * pulse;
    beamMat.uniforms.uOpacity.value = 0.88 * pulse;
    crownMat.uniforms.uOpacity.value = 0.82 + 0.22 * (pulse - 1);
    ringMat.uniforms.uOpacity.value = 0.88 + 0.20 * (pulse - 1);
    haloMat.uniforms.uOpacity.value = state.haloBase + 0.10 * (pulse - 1);
    if (plan.nextIndex < 0) {
      nextStep.visible = false;
      beam.visible = false;
    }
  }

  function applyPlan(plan) {
    state.plan = plan;
    for (let i = 0; i < STEP_COUNT; i++) {
      steps.setColorAt(i, i < plan.litSteps ? LIT_STEP : UNLIT_STEP);
    }
    if (steps.instanceColor) steps.instanceColor.needsUpdate = true;

    const fill = plan.share * CORE_HEIGHT;
    core.visible = fill > 0.0008;
    core.scale.y = Math.max(0.0008, fill);
    core.position.y = CORE_BASE_Y;
    ring.position.y = CORE_BASE_Y + fill;

    if (plan.nextIndex >= 0) {
      const a = stepAngle(plan.nextIndex);
      const y = stepY(plan.nextIndex);
      nextStep.visible = true;
      nextStep.position.set(0, y + 0.0005, 0);
      nextStep.rotation.set(0, -a, 0);
      const br = 0.031;
      beam.visible = true;
      beam.position.set(br * Math.cos(a), y + STEP_HEIGHT, br * Math.sin(a));
    } else {
      nextStep.visible = false;
      beam.visible = false;
    }

    state.haloBase = 0.28 + 0.36 * plan.share;
    haloMat.uniforms.uOpacity.value = state.haloBase;
    drawPlaque(plan);
    updatePulse(1);
  }

  function setData(data) {
    if (state.destroyed) return;
    state.raw = data && typeof data === 'object' ? 1 : 0;
    const plan = parsePlan(data);
    state.accepted = data && typeof data === 'object' ? 1 : 0;
    state.dropped = data && typeof data === 'object' ? 0 : 1;
    state.ignored = 0;
    state.motionLeft = Math.max(state.motionLeft, SETTLE_TIME);
    state.time = 0;
    applyPlan(plan);
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      state.time += step;
      const env = state.motion ? 1 : clamp(state.motionLeft / SETTLE_TIME, 0, 1);
      const pulse = 1 + 0.24 * Math.sin(state.time * 3.4) * env;
      updatePulse(pulse);
    }
    if (!state.motion) {
      state.motionLeft = Math.max(0, state.motionLeft - step);
      if (state.motionLeft === 0 && active) updatePulse(1);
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
    const plan = state.plan;
    return {
      done: plan.done,
      total: plan.total,
      share: plan.share,
      litSteps: plan.litSteps,
      totalSteps: STEP_COUNT,
      nextIndex: plan.nextIndex,
      next: plan.next,
      complete: plan.complete,
      motion: state.motion,
      motionLeft: state.motionLeft,
      time: state.time,
      triangles: countTriangles(),
      drawCalls: countDrawCalls(),
      accepted: state.accepted,
      dropped: state.dropped,
      ignored: state.ignored,
      lite: state.lite,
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

  applyPlan(state.plan);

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
