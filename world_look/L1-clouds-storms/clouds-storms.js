import * as THREE from 'three';

// L1 look piece: a moving procedural cloud shell plus cyclone storms with
// red/amber lightning over regions in trouble. Standalone three.js r186 (WebGL2)
// module with no global state, no network and no hub data: the host passes the
// storm rows in and calls update(dt) while the scene is animating.

const DEG = Math.PI / 180;
const TWO_PI = Math.PI * 2;
const CLOUD_RADIUS = 1.018;
const STORM_RADIUS = 1.036;
const SETTLE_SECONDS = 0.5;
const STOP_SETTLE_SECONDS = 0.2;

function finiteNumber(value) {
  return typeof value === 'number' && Number.isFinite(value);
}

/**
 * Convert latitude/longitude degrees to a unit vector on the sphere.
 * `lat`/`lon` are in degrees; the returned vector has y = sin(lat), matching
 * three.js's +Y up convention so a lat/lon pair lands where the camera expects.
 */
export function latLonToUnit(lat, lon, out = new THREE.Vector3()) {
  const la = lat * DEG;
  const lo = lon * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Validate and normalise one storm coordinate pair.
 * Strict numbers only (null, '', booleans and arrays are dropped instead of
 * silently becoming 0), latitude clamped to [-90, 90], longitude wrapped to
 * [-180, 180). Returns null when the row has no usable coordinates.
 */
export function parseLatLon(point) {
  if (!point || typeof point !== 'object') return null;
  const lat = point.lat;
  const lon = point.lon;
  if (!finiteNumber(lat) || !finiteNumber(lon)) return null;
  const clampedLat = lat < -90 ? -90 : lat > 90 ? 90 : lat;
  const wrappedLon = ((lon + 180) % 360 + 360) % 360 - 180;
  return { lat: clampedLat, lon: wrappedLon };
}

/** 32-bit FNV-1a string hash, used to seed deterministic storm geometry. */
function hashString(text) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

/**
 * Small deterministic PRNG (mulberry32): the same storm row always produces the
 * same bolt jitter and flash phase, so rebuilds and checks are reproducible.
 */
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

function countTriangles(geometry) {
  if (!geometry) return 0;
  if (geometry.index) return geometry.index.count / 3;
  const pos = geometry.attributes && geometry.attributes.position;
  return pos ? pos.count / 3 : 0;
}

/**
 * Render-on-demand controller (the held rest.js pattern, see
 * studies/world-a-a7-perf-lite-r1.md §2 Recipe 1): schedules a frame only on
 * invalidate() or while the render callback returns true / animating is set.
 * Keeps a `continuing` flag so hide/unhide mid-animation resumes the next frame,
 * validates maxDeltaMs, and counts only frames whose render callback succeeded.
 */
export function createOnDemandLoop(opts = {}) {
  const render = opts.render;
  if (typeof render !== 'function') {
    throw new TypeError('createOnDemandLoop: render must be a function');
  }
  const maxDeltaMs = finiteNumber(opts.maxDeltaMs) && opts.maxDeltaMs > 0 ? opts.maxDeltaMs : 100;
  const requestFrame = opts.requestFrame || ((cb) => requestAnimationFrame(cb));
  const cancelFrame = opts.cancelFrame || ((id) => cancelAnimationFrame(id));

  let rafId = null;
  let dirty = false;
  let animating = false;
  let continuing = false;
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
    continuing = false;
    if (destroyed || hidden) { lastNow = null; return; }
    const dt = lastNow === null ? 0 : Math.min(Math.max(0, (now - lastNow) / 1000), maxDeltaMs / 1000);
    lastNow = now;
    dirty = false;
    let result;
    try {
      result = render({ now, dt, frame: framesRendered });
    } catch (err) {
      animating = false;
      lastNow = null;
      throw err;
    }
    framesRendered++;
    const keep = result === true || animating;
    continuing = keep;
    if (keep || dirty) schedule();
    else lastNow = null;
  }

  function invalidate() {
    if (destroyed) return false;
    dirty = true;
    if (rafId !== null) { coalesced++; return false; }
    return schedule();
  }

  function setAnimating(value) {
    if (destroyed) return false;
    animating = Boolean(value);
    if (animating) {
      dirty = true;
      continuing = true;
      return schedule();
    }
    if (rafId !== null && !dirty && !continuing) {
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
    if (dirty || animating || continuing) schedule();
  }

  /**
   * Cancel a queued frame and clear pending dirty state. Used by a host before a
   * synchronous benchmark pass or when tearing the loop down for an instant.
   */
  function cancelPending() {
    if (rafId !== null) cancelFrame(rafId);
    rafId = null;
    lastNow = null;
    dirty = false;
    continuing = false;
  }

  /**
   * Draw one frame synchronously on the caller's clock without scheduling rAF;
   * returns the render callback result and the frame index it was given.
   */
  function renderOnce(dt = 0, now = (lastNow === null ? 0 : lastNow + dt * 1000)) {
    if (destroyed || hidden) return { result: undefined, frame: framesRendered, skipped: true };
    dirty = false;
    const frame = framesRendered;
    const result = render({ now, dt, frame });
    framesRendered++;
    lastNow = now;
    continuing = result === true || animating;
    return { result, frame, skipped: false };
  }

  function destroy() {
    if (destroyed) return;
    destroyed = true;
    if (rafId !== null) cancelFrame(rafId);
    rafId = null;
    dirty = false;
    animating = false;
    continuing = false;
    lastNow = null;
  }

  return {
    invalidate, setAnimating, setHidden, cancelPending, renderOnce, destroy,
    get framesRendered() { return framesRendered; },
    stats() {
      return { pending: rafId !== null, hidden, destroyed, coalesced, animating, dirty, continuing };
    },
  };
}

const CLOUD_VS = `
  varying vec3 vPos;
  void main() {
    vPos = position;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

/**
 * Cloud shell fragment shader. Follows the moving noise-shell recipe
 * (studies/world-a-a9-showcase-refs-r2.md §5 Recipe 2, dgreenheck, MIT):
 * noise sampled on the shell position and scrolled by time, lit by a warm
 * sun direction, with opacity/scale/speed as uniforms. The final tonemapping
 * and colours-space includes follow world-a-a2-atmosphere-light-r2.md §6 #2.
 */
function cloudFragmentShader(octaves) {
  return `
  #define CLOUD_OCTAVES ${octaves}
  uniform float uTime;
  uniform vec3 uColor;
  uniform vec3 uSunDir;
  uniform float uOpacity;
  uniform float uCoverage;
  uniform float uSpeed;
  varying vec3 vPos;

  float hash(vec3 p) {
    return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453123);
  }
  float vnoise(vec3 p) {
    vec3 i = floor(p);
    vec3 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    float n000 = hash(i);
    float n100 = hash(i + vec3(1.0, 0.0, 0.0));
    float n010 = hash(i + vec3(0.0, 1.0, 0.0));
    float n110 = hash(i + vec3(1.0, 1.0, 0.0));
    float n001 = hash(i + vec3(0.0, 0.0, 1.0));
    float n101 = hash(i + vec3(1.0, 0.0, 1.0));
    float n011 = hash(i + vec3(0.0, 1.0, 1.0));
    float n111 = hash(i + vec3(1.0, 1.0, 1.0));
    float nx00 = mix(n000, n100, f.x);
    float nx10 = mix(n010, n110, f.x);
    float nx01 = mix(n001, n101, f.x);
    float nx11 = mix(n011, n111, f.x);
    float nxy0 = mix(nx00, nx10, f.y);
    float nxy1 = mix(nx01, nx11, f.y);
    return mix(nxy0, nxy1, f.z);
  }
  float fbm(vec3 p) {
    float v = 0.0;
    float a = 0.5;
    for (int i = 0; i < CLOUD_OCTAVES; i++) {
      v += a * vnoise(p);
      p = p * 2.03 + vec3(1.7, -2.3, 0.9);
      a *= 0.5;
    }
    return v;
  }
  void main() {
    vec3 n = normalize(vPos);
    vec3 drift = vec3(uTime * uSpeed, uTime * uSpeed * 0.35, -uTime * uSpeed * 0.6);
    float f = fbm(n * 2.6 + drift);
    float cloud = smoothstep(uCoverage, uCoverage + 0.24, f);
    float sun = dot(n, normalize(uSunDir));
    float shade = 0.42 + 0.58 * smoothstep(-0.2, 0.8, sun);
    vec3 col = uColor * shade;
    gl_FragColor = vec4(col, cloud * uOpacity);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
  `;
}

const STORM_VS = `
  attribute vec2 aLocal;
  varying vec2 vLocal;
  void main() {
    vLocal = aLocal;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

/**
 * Cyclone cap fragment shader: three spiral arms winding into a calm eye,
 * faded at the cap rim. uTime advances the spiral so the storm visibly turns;
 * uPhase offsets each storm; uOpacity and uColor come from the RED/AMBER level.
 */
const STORM_FS = `
  uniform float uTime;
  uniform float uPhase;
  uniform float uSpin;
  uniform float uOpacity;
  uniform vec3 uColor;
  varying vec2 vLocal;
  void main() {
    float r = length(vLocal);
    float theta = atan(vLocal.y, vLocal.x);
    float arm = sin(3.0 * theta - 7.0 * log(r + 0.16) - uTime * uSpin + uPhase);
    float bands = smoothstep(-0.2, 0.75, arm);
    float eye = smoothstep(0.10, 0.34, r);
    float rim = 1.0 - smoothstep(0.76, 1.0, r);
    float density = (0.10 + 0.72 * bands * eye) * rim;
    vec3 col = mix(uColor * 0.45, uColor * 1.25, bands * eye);
    gl_FragColor = vec4(col, density * uOpacity);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

/** Build a spherical cap hugging the planet at the storm's lat/lon. */
function buildStormCapGeometry(normal, t, b, maxAlpha, rings, segments, radius = STORM_RADIUS) {
  const positions = [];
  const locals = [];
  const indices = [];
  const dir = new THREE.Vector3();

  positions.push(normal.x * radius, normal.y * radius, normal.z * radius);
  locals.push(0, 0);

  for (let ring = 1; ring <= rings; ring++) {
    const rf = ring / rings;
    const alpha = maxAlpha * rf;
    const sinA = Math.sin(alpha);
    const cosA = Math.cos(alpha);
    for (let s = 0; s < segments; s++) {
      const theta = (s / segments) * TWO_PI;
      const dx = Math.cos(theta);
      const dy = Math.sin(theta);
      dir.copy(normal).multiplyScalar(cosA)
        .addScaledVector(t, sinA * dx)
        .addScaledVector(b, sinA * dy)
        .normalize();
      positions.push(dir.x * radius, dir.y * radius, dir.z * radius);
      locals.push(rf * dx, rf * dy);
    }
  }

  for (let s = 0; s < segments; s++) {
    const a = 1 + s;
    const c = 1 + ((s + 1) % segments);
    indices.push(0, a, c);
  }
  for (let ring = 1; ring < rings; ring++) {
    const inner = 1 + (ring - 1) * segments;
    const outer = 1 + ring * segments;
    for (let s = 0; s < segments; s++) {
      const s1 = (s + 1) % segments;
      const a = inner + s;
      const bIdx = inner + s1;
      const c = outer + s;
      const d = outer + s1;
      indices.push(a, c, d, a, d, bIdx);
    }
  }

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geo.setAttribute('aLocal', new THREE.Float32BufferAttribute(locals, 2));
  geo.setIndex(indices);
  geo.computeBoundingSphere();
  return geo;
}

/**
 * Build jagged lightning ribbon geometry arching over a cyclone cap. Each bolt
 * is a deterministic jittered polyline (recipe 3 in studies/world-a-a9-showcase-refs-r2.md
 * §5, three.js r186 examples, MIT) expanded into camera-readable triangles so it
 * shows at 1-3 px even without bloom. All bolts of one storm share one mesh/draw call.
 */
function buildLightningGeometry(normal, t, b, maxAlpha, specs, rng) {
  const positions = [];
  const indices = [];
  const p = new THREE.Vector3();
  const side = new THREE.Vector3();

  for (const spec of specs) {
    const a1 = rng() * TWO_PI;
    const a2 = a1 + Math.PI + (rng() - 0.5) * 1.2;
    const r1 = maxAlpha * (0.25 + 0.55 * rng());
    const r2 = maxAlpha * (0.25 + 0.55 * rng());
    const x1 = Math.cos(a1) * (r1 / maxAlpha) * maxAlpha;
    const y1 = Math.sin(a1) * (r1 / maxAlpha) * maxAlpha;
    const x2 = Math.cos(a2) * (r2 / maxAlpha) * maxAlpha;
    const y2 = Math.sin(a2) * (r2 / maxAlpha) * maxAlpha;
    const arch = 0.035 + 0.055 * rng();
    const base = STORM_RADIUS + 0.012;
    const count = spec.segments;
    const points = [];

    for (let i = 0; i <= count; i++) {
      const u = i / count;
      const bulge = Math.sin(Math.PI * u);
      const jitterX = (rng() - 0.5) * 0.045 * bulge;
      const jitterY = (rng() - 0.5) * 0.045 * bulge;
      const jitterR = (rng() - 0.5) * 0.018 * bulge;
      const lx = x1 + (x2 - x1) * u + jitterX;
      const ly = y1 + (y2 - y1) * u + jitterY;
      p.copy(normal).addScaledVector(t, lx).addScaledVector(b, ly).normalize();
      const r = base + bulge * arch + jitterR;
      points.push(p.clone().multiplyScalar(r));
    }

    const ringStart = positions.length / 3;
    for (let i = 0; i <= count; i++) {
      const point = points[i];
      const u = i / count;
      const radial = point.clone().normalize();
      const prev = points[Math.max(0, i - 1)];
      const next = points[Math.min(count, i + 1)];
      const dir = next.clone().sub(prev).normalize();
      side.crossVectors(dir, radial);
      if (side.lengthSq() < 1e-8) side.set(0, 1, 0);
      side.normalize();
      const width = 0.012 * Math.pow(1 - 0.7 * u, 1.2) + 0.0025;
      positions.push(
        point.x + side.x * width, point.y + side.y * width, point.z + side.z * width,
        point.x - side.x * width, point.y - side.y * width, point.z - side.z * width,
      );
      if (i < count) {
        const a = ringStart + i * 2;
        indices.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
      }
    }
  }

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geo.setIndex(indices);
  geo.computeBoundingSphere();
  return geo;
}

/**
 * Deterministic flash envelope: a short bright pulse once per cycle, 0 between
 * pulses. Phase and rate are per storm so storms do not flash in lockstep.
 */
function flashAt(time, level, phase) {
  const rate = level === 'RED' ? 1.9 : 0.9;
  const cycle = (((time * rate + phase) % 1) + 1) % 1;
  const window = level === 'RED' ? 0.20 : 0.14;
  if (cycle > window) return 0;
  return Math.sin((cycle / window) * Math.PI);
}

/**
 * Add the L1 piece (cloud shell + cyclone storms) to a scene.
 *
 * `opts`: `{ lite?: boolean, onInvalidate?: () => void, onLite?: (flag) => void }`.
 * Returns `{ setData(data), update(dt), dispose() }` plus `setMotion`, `setLite`,
 * `getLite`, `invalidate` and `getStats`.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const onLite = typeof options.onLite === 'function' ? options.onLite : null;

  const root = new THREE.Group();
  root.name = 'l1-clouds-storms';
  scene.add(root);

  const state = {
    scene, camera, destroyed: false,
    lite: Boolean(options.lite),
    motion: false,
    motionLeft: SETTLE_SECONDS,
    time: 0,
    storms: [],
    rawCount: 0, accepted: 0, dropped: 0,
    cloudMesh: null,
    cloudGeo: null,
    cloudMat: null,
    stormCount: 0,
  };

  const sunDir = new THREE.Vector3(0.62, 0.48, 0.82).normalize();

  function buildCloud(geometry, material) {
    const geo = new THREE.IcosahedronGeometry(CLOUD_RADIUS, state.lite ? 3 : 5);
    const mat = new THREE.ShaderMaterial({
      uniforms: {
        uTime: { value: state.time },
        uColor: { value: new THREE.Color(0xfff1d8) },
        uSunDir: { value: sunDir.clone() },
        uOpacity: { value: 0.8 },
        uCoverage: { value: 0.4 },
        uSpeed: { value: 0.06 },
      },
      vertexShader: CLOUD_VS,
      fragmentShader: cloudFragmentShader(state.lite ? 3 : 5),
      transparent: true,
      depthWrite: false,
      side: THREE.FrontSide,
    });
    return { geo, mat };
  }

  const cloudInit = buildCloud();
  state.cloudGeo = cloudInit.geo;
  state.cloudMat = cloudInit.mat;
  const cloudMesh = new THREE.Mesh(cloudInit.geo, cloudInit.mat);
  cloudMesh.name = 'l1-cloud-layer';
  cloudMesh.renderOrder = 1;
  root.add(cloudMesh);
  state.cloudMesh = cloudMesh;

  function rebuildCloud() {
    const oldGeo = state.cloudGeo;
    const oldMat = state.cloudMat;
    const next = buildCloud();
    if (state.cloudMesh) {
      state.cloudMesh.geometry = next.geo;
      state.cloudMesh.material = next.mat;
    }
    state.cloudGeo = next.geo;
    state.cloudMat = next.mat;
    if (oldGeo) oldGeo.dispose();
    if (oldMat) oldMat.dispose();
  }

  function disposeStorm(part) {
    if (!part) return;
    if (part.mesh) {
      if (part.mesh.parent) part.mesh.parent.remove(part.mesh);
      if (part.mesh.geometry) part.mesh.geometry.dispose();
    }
    if (part.material) part.material.dispose();
    if (part.bolts) {
      if (part.bolts.parent) part.bolts.parent.remove(part.bolts);
      if (part.bolts.geometry) part.bolts.geometry.dispose();
    }
    if (part.boltMaterial) part.boltMaterial.dispose();
  }

  function makeStorm(parsed, level, key, occurrence, phaseOverride) {
    const normal = latLonToUnit(parsed.lat, parsed.lon);
    const ref = Math.abs(normal.y) < 0.9 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0);
    const t = new THREE.Vector3().crossVectors(ref, normal).normalize();
    const b = new THREE.Vector3().crossVectors(normal, t).normalize();
    const isRed = level === 'RED';
    const maxAlpha = isRed ? 0.3 : 0.22;
    const rings = state.lite ? 3 : 5;
    const segments = state.lite ? 20 : 32;
    const seed = hashString(`${key}#${occurrence}`);
    const rng = mulberry32(seed);
    const phase = phaseOverride !== undefined ? phaseOverride : rng();

    const geo = buildStormCapGeometry(normal, t, b, maxAlpha, rings, segments);
    const color = new THREE.Color(isRed ? 0xff3322 : 0xffa02e);
    const mat = new THREE.ShaderMaterial({
      uniforms: {
        uTime: { value: state.time },
        uPhase: { value: phase * TWO_PI },
        uSpin: { value: isRed ? 2.6 : 1.6 },
        uOpacity: { value: isRed ? 0.9 : 0.72 },
        uColor: { value: color },
      },
      vertexShader: STORM_VS,
      fragmentShader: STORM_FS,
      transparent: true,
      depthWrite: false,
      side: THREE.FrontSide,
    });
    const mesh = new THREE.Mesh(geo, mat);
    mesh.name = 'l1-storm-cyclone';
    mesh.renderOrder = 2;
    root.add(mesh);

    const boltSpecs = isRed
      ? [{ segments: state.lite ? 4 : 7 }, { segments: state.lite ? 3 : 5 }]
      : [{ segments: state.lite ? 4 : 6 }];
    const boltGeo = buildLightningGeometry(normal, t, b, maxAlpha, boltSpecs, rng);
    const boltMaterial = new THREE.MeshBasicMaterial({
      color: isRed ? 0xff2a14 : 0xffb347,
      transparent: true,
      opacity: 0.9,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
      side: THREE.DoubleSide,
    });
    const bolts = new THREE.Mesh(boltGeo, boltMaterial);
    bolts.name = 'l1-storm-lightning';
    bolts.renderOrder = 3;
    root.add(bolts);

    return {
      key, occurrence, level, parsed, normal, t, b, maxAlpha,
      seed, phase, mesh, material: mat, bolts, boltMaterial,
    };
  }

  function clearStorms() {
    for (const storm of state.storms) disposeStorm(storm);
    state.storms = [];
    state.stormCount = 0;
  }

  /**
   * Replace the storm set from the current fault rows. Rows with the same
   * lat/lon/level are kept in place (so unchanged storms do not reset their
   * phase), new rows appear, absent rows are removed and disposed.
   */
  function setData(data) {
    if (state.destroyed) return;
    const rows = Array.isArray(data) ? data : [];
    state.rawCount = rows.length;
    state.accepted = 0;
    state.dropped = 0;

    const pool = new Map();
    for (const storm of state.storms) {
      if (!pool.has(storm.key)) pool.set(storm.key, []);
      pool.get(storm.key).push(storm);
    }
    const next = [];
    const seenOccurrence = new Map();

    for (const row of rows) {
      if (!row || typeof row !== 'object') { state.dropped++; continue; }
      const level = row.level;
      if (level !== 'RED' && level !== 'AMBER') { state.dropped++; continue; }
      const parsed = parseLatLon(row);
      if (!parsed) { state.dropped++; continue; }
      const key = `${parsed.lat.toFixed(4)}|${parsed.lon.toFixed(4)}|${level}`;
      const occurrence = seenOccurrence.get(key) || 0;
      seenOccurrence.set(key, occurrence + 1);
      const available = pool.get(key);
      const reused = available && available.length ? available.shift() : null;
      if (reused) {
        next.push(reused);
      } else {
        next.push(makeStorm(parsed, level, key, occurrence));
      }
      state.accepted++;
    }

    for (const leftovers of pool.values()) {
      for (const storm of leftovers) disposeStorm(storm);
    }
    state.storms = next;
    state.stormCount = next.length;

    state.motionLeft = Math.max(state.motionLeft, SETTLE_SECONDS);
    if (onInvalidate) onInvalidate();
  }

  function applyStormVisual(storm) {
    storm.material.uniforms.uTime.value = state.time;
    const flash = flashAt(state.time, storm.level, storm.phase);
    const isRed = storm.level === 'RED';
    storm.boltMaterial.opacity = (isRed ? 0.22 : 0.16) + (isRed ? 0.78 : 0.5) * flash;
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = finiteNumber(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (!active) return false;
    if (step > 0) state.time += step;
    if (state.cloudMat) state.cloudMat.uniforms.uTime.value = state.time;
    if (state.cloudMesh) state.cloudMesh.rotation.y = state.time * 0.02;
    for (const storm of state.storms) applyStormVisual(storm);
    if (!state.motion) state.motionLeft = Math.max(0, state.motionLeft - step);
    return state.motion || state.motionLeft > 0;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (state.motion) state.motionLeft = 0;
    else state.motionLeft = Math.max(state.motionLeft, STOP_SETTLE_SECONDS);
    if (onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return state.lite;
    const next = Boolean(flag);
    if (next === state.lite) return state.lite;
    state.lite = next;
    rebuildCloud();
    const rebuilt = [];
    for (const storm of state.storms) {
      const replacement = makeStorm(storm.parsed, storm.level, storm.key, storm.occurrence, storm.phase);
      disposeStorm(storm);
      rebuilt.push(replacement);
    }
    state.storms = rebuilt;
    state.stormCount = rebuilt.length;
    if (onLite) onLite(state.lite);
    if (onInvalidate) onInvalidate();
    return state.lite;
  }

  function getLite() { return state.lite; }
  function invalidate() { if (!state.destroyed && onInvalidate) onInvalidate(); }

  function getStats() {
    if (state.destroyed) {
      return {
        stormCount: 0, total: 0, triangles: 0, drawCalls: 0,
        accepted: state.accepted, dropped: state.dropped, raw: state.rawCount,
        motion: false, time: state.time, motionLeft: 0, lite: state.lite, destroyed: true,
      };
    }
    let triangles = countTriangles(state.cloudGeo);
    let drawCalls = 1;
    for (const storm of state.storms) {
      triangles += countTriangles(storm.mesh.geometry);
      triangles += countTriangles(storm.bolts.geometry);
      drawCalls += 2;
    }
    return {
      stormCount: state.stormCount,
      total: state.stormCount,
      triangles,
      drawCalls,
      accepted: state.accepted,
      dropped: state.dropped,
      raw: state.rawCount,
      motion: state.motion,
      time: state.time,
      motionLeft: state.motionLeft,
      lite: state.lite,
      destroyed: state.destroyed,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    state.motion = false;
    state.motionLeft = 0;
    clearStorms();
    if (state.cloudMesh && state.cloudMesh.parent) state.cloudMesh.parent.remove(state.cloudMesh);
    if (state.cloudGeo) state.cloudGeo.dispose();
    if (state.cloudMat) state.cloudMat.dispose();
    state.cloudMesh = null;
    state.cloudGeo = null;
    state.cloudMat = null;
    if (root.parent) root.parent.remove(root);
    if (onInvalidate) onInvalidate();
  }

  applyStormVisualForExisting();
  function applyStormVisualForExisting() {
    for (const storm of state.storms) applyStormVisual(storm);
  }
  if (onLite) onLite(state.lite);

  return {
    setData, update, dispose,
    setMotion, setLite, getLite, invalidate, getStats,
  };
}
