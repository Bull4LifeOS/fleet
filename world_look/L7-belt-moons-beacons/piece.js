/**
 * L7 look piece: the asteroid belt, three small moons and beacon beams.
 *
 * Standalone three.js r186 (WebGL2) module. It carries no global state, does no
 * network I/O and knows no hub data: every object comes from `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 *
 * Data shape (see README): rows with `kind` of `belt`, `moon` or `beacon`. A belt row
 * builds one instanced rock mesh; moon and beacon rows build one group each. Unknown
 * kinds are ignored and counted in `getStats().ignored`; known kinds with an explicitly
 * non-finite numeric field are dropped and counted in `getStats().dropped`.
 */
import {
  AdditiveBlending,
  Color,
  ConeGeometry,
  Group,
  IcosahedronGeometry,
  InstancedMesh,
  Matrix4,
  Mesh,
  MeshBasicMaterial,
  Object3D,
  Quaternion,
  ShaderMaterial,
  SphereGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;

/** Parse a {lat, lon} point; returns null when either value is not finite. */
export function parseLatLon(point) {
  if (!point || typeof point !== 'object') return null;
  const lat = Number(point.lat);
  const lon = Number(point.lon);
  if (!Number.isFinite(lat) || !Number.isFinite(lon)) return null;
  return { lat: Math.max(-90, Math.min(90, lat)), lon };
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches L3). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

function parseColor(value, fallback) {
  const out = new Color(fallback);
  if (typeof value === 'number' && Number.isFinite(value)) {
    out.setHex(value);
    return out;
  }
  if (typeof value === 'string') {
    const text = value.trim();
    if (/^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$/.test(text)) {
      out.set(text);
    }
  }
  return out;
}

function countTriangles(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  const position = geometry.attributes.position;
  if (geometry.index) return geometry.index.count / 3;
  return position.count / 3;
}

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

/** Deterministic 32-bit PRNG (mulberry32) so belt placement and still.png repeat. */
function makeRng(seed) {
  let t = (Math.trunc(Number(seed)) >>> 0) || 1;
  return () => {
    t = (t + 0x6d2b79f5) >>> 0;
    let r = Math.imul(t ^ (t >>> 15), 1 | t);
    r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
    return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
  };
}

function readNums(row, specs) {
  const out = {};
  for (const [key, fallback, min, max] of specs) {
    const raw = row ? row[key] : undefined;
    if (raw === undefined || raw === null || raw === '') {
      out[key] = fallback;
      continue;
    }
    const n = Number(raw);
    if (!Number.isFinite(n)) return null;
    out[key] = clamp(n, min, max);
  }
  return out;
}

function readLatLon(row) {
  const latRaw = row ? row.lat : undefined;
  const lonRaw = row ? row.lon : undefined;
  const lat = latRaw === undefined || latRaw === null || latRaw === '' ? 0 : Number(latRaw);
  const lon = lonRaw === undefined || lonRaw === null || lonRaw === '' ? 0 : Number(lonRaw);
  if (!Number.isFinite(lat) || !Number.isFinite(lon)) return null;
  return { lat: clamp(lat, -90, 90), lon };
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

const ROCK_VERTEX = `
  varying vec3 vNormalW;
  varying vec3 vColor;
  void main() {
    vec4 world = modelMatrix * instanceMatrix * vec4(position, 1.0);
    vNormalW = normalize(mat3(modelMatrix) * mat3(instanceMatrix) * normal);
    vColor = instanceColor;
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const ROCK_FRAGMENT = `
  varying vec3 vNormalW;
  varying vec3 vColor;
  void main() {
    vec3 n = normalize(vNormalW);
    vec3 key = normalize(vec3(-0.55, 0.65, 0.55));
    float diff = clamp(dot(n, key) * 0.6 + 0.4, 0.0, 1.0);
    gl_FragColor = vec4(vColor * (0.30 + 1.05 * diff), 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const MOON_VERTEX = `
  varying vec3 vNormalW;
  void main() {
    vec4 world = modelMatrix * vec4(position, 1.0);
    vNormalW = normalize(mat3(modelMatrix) * normal);
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const MOON_FRAGMENT = `
  uniform vec3 uColor;
  varying vec3 vNormalW;
  void main() {
    vec3 n = normalize(vNormalW);
    vec3 key = normalize(vec3(-0.55, 0.65, 0.55));
    float wrap = clamp(dot(n, key) * 0.5 + 0.5, 0.0, 1.0);
    float shade = 0.20 + 0.95 * pow(wrap, 1.35);
    gl_FragColor = vec4(uColor * shade, 1.0);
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
  uniform float uIntensity;
  uniform float uOpacity;
  varying vec3 vNormalW;
  varying vec3 vViewDirW;
  varying float vRise;
  void main() {
    float f = pow(1.0 - max(dot(normalize(vNormalW), normalize(vViewDirW)), 0.0), uFresnelPower);
    float fall = pow(1.0 - vRise, 1.6);
    float gain = clamp(uIntensity, 0.0, 2.0);
    float alpha = clamp((0.20 + 0.80 * f) * fall * gain * uOpacity, 0.0, 0.95);
    vec3 rgb = uColor * (0.70 + 1.40 * f) * (0.40 + 0.60 * gain);
    gl_FragColor = vec4(rgb, alpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

/**
 * Build one L7 piece. `opts` may carry `lite`, `onInvalidate` and `onLite`.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const onLite = typeof options.onLite === 'function' ? options.onLite : null;

  const root = new Group();
  root.name = 'l7-belt-moons-beacons';

  const state = {
    scene,
    camera,
    destroyed: false,
    lite: Boolean(options.lite),
    motion: false,
    motionLeft: 0.35,
    time: 0,
    parts: [],
    beltCount: 0,
    moonCount: 0,
    beaconCount: 0,
    rawCount: 0,
    accepted: 0,
    dropped: 0,
    ignored: 0,
  };

  function removeAndDispose(part) {
    if (!part) return;
    const group = part.group;
    if (!group) return;
    if (group.parent) group.parent.remove(group);
    const geometries = new Set();
    const materials = new Set();
    group.traverse((obj) => {
      if (obj.isInstancedMesh && typeof obj.dispose === 'function') obj.dispose();
      if (obj.geometry) geometries.add(obj.geometry);
      if (obj.material) materials.add(obj.material);
    });
    for (const geometry of geometries) geometry.dispose();
    for (const material of materials) material.dispose();
  }

  function clearParts() {
    for (const part of state.parts) removeAndDispose(part);
    state.parts = [];
    state.beltCount = 0;
    state.moonCount = 0;
    state.beaconCount = 0;
  }

  function applyLiteToBelt(part) {
    const half = Math.max(60, Math.ceil(part.fullCount * 0.5));
    part.count = state.lite ? Math.min(part.fullCount, half) : part.fullCount;
    part.mesh.count = part.count;
    return part.count;
  }

  function makeBelt(item) {
    const nums = readNums(item, [
      ['count', 900, 60, 5000],
      ['radius', 2.15, 1.05, 40],
      ['width', 0.45, 0.02, 10],
      ['thickness', 0.26, 0, 5],
      ['speed', 0.08, -2, 2],
      ['seed', 1, -1e9, 1e9],
    ]);
    if (!nums) return null;
    const count = clamp(Math.round(nums.count), 60, 5000);
    const color = parseColor(item && item.color, 0x9a9aa0);
    const rockGeo = new IcosahedronGeometry(0.034, 0);
    const rockMat = new ShaderMaterial({
      vertexShader: ROCK_VERTEX,
      fragmentShader: ROCK_FRAGMENT,
    });
    const mesh = new InstancedMesh(rockGeo, rockMat, count);
    mesh.name = 'l7-belt';
    mesh.frustumCulled = false;
    const rng = makeRng(nums.seed);
    const dummy = new Object3D();
    const tint = new Color();
    for (let i = 0; i < count; i++) {
      const a = rng() * TAU;
      const r = nums.radius + (rng() - 0.5) * nums.width;
      const y = (rng() - 0.5) * nums.thickness;
      const scale = 0.50 + rng() * 1.05;
      dummy.position.set(r * Math.cos(a), y, r * Math.sin(a));
      dummy.rotation.set(rng() * Math.PI, rng() * Math.PI, rng() * Math.PI);
      dummy.scale.setScalar(scale);
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);
      tint.copy(color).multiplyScalar(0.65 + rng() * 0.65);
      mesh.setColorAt(i, tint);
    }
    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    const group = new Group();
    group.name = 'l7-belt-group';
    group.add(mesh);
    const part = {
      kind: 'belt',
      group,
      mesh,
      fullCount: count,
      count: count,
      speed: nums.speed,
    };
    applyLiteToBelt(part);
    state.parts.push(part);
    state.beltCount += part.count;
    root.add(group);
    return part;
  }

  function makeMoon(item) {
    const nums = readNums(item, [
      ['orbitRadius', 3.0, 1.2, 40],
      ['size', 0.13, 0.01, 1],
      ['speed', 0.22, -3, 3],
      ['phase', 0, -1e6, 1e6],
    ]);
    const point = readLatLon(item);
    if (!nums || !point) return null;
    const color = parseColor(item && item.color, 0xcfe3ff);
    const geo = new SphereGeometry(nums.size, 16, 12);
    const mat = new ShaderMaterial({
      uniforms: { uColor: { value: color } },
      vertexShader: MOON_VERTEX,
      fragmentShader: MOON_FRAGMENT,
    });
    const mesh = new Mesh(geo, mat);
    mesh.name = 'l7-moon';
    const pivot = new Object3D();
    pivot.name = 'l7-moon-pivot';
    pivot.rotation.y = point.lon * DEG + nums.phase;
    mesh.position.set(nums.orbitRadius, 0, 0);
    pivot.add(mesh);
    const tilt = new Group();
    tilt.name = 'l7-moon-orbit';
    tilt.rotation.x = point.lat * DEG;
    tilt.add(pivot);
    const part = { kind: 'moon', group: tilt, pivot, mesh, speed: nums.speed };
    state.parts.push(part);
    state.moonCount += 1;
    root.add(tilt);
    return part;
  }

  function makeBeacon(item) {
    const nums = readNums(item, [
      ['height', 0.75, 0.05, 20],
      ['baseRadius', 0.12, 0.005, 5],
      ['intensity', 1, 0, 4],
      ['pulse', 1, 0, 10],
    ]);
    const point = readLatLon(item);
    if (!nums || !point) return null;
    const color = parseColor(item && item.color, 0x70e0ff);
    const normal = latLonToUnit(point.lat, point.lon);
    const surface = normal.clone().multiplyScalar(1.005);

    const geo = new ConeGeometry(nums.baseRadius, nums.height, 14, 1, true);
    geo.translate(0, nums.height / 2, 0);
    const mat = new ShaderMaterial({
      uniforms: {
        uColor: { value: color },
        uHeight: { value: nums.height },
        uFresnelPower: { value: 3.2 },
        uIntensity: { value: nums.intensity },
        uOpacity: { value: 1 },
      },
      vertexShader: BEAM_VERTEX,
      fragmentShader: BEAM_FRAGMENT,
      blending: AdditiveBlending,
      transparent: true,
      depthWrite: false,
    });
    const beam = new Mesh(geo, mat);
    beam.name = 'l7-beacon-beam';
    beam.position.copy(surface);
    beam.quaternion.copy(new Quaternion().setFromUnitVectors(new Vector3(0, 1, 0), normal));

    const baseGeo = new SphereGeometry(0.05, 10, 8);
    const baseMat = new MeshBasicMaterial({ color });
    const base = new Mesh(baseGeo, baseMat);
    base.name = 'l7-beacon-base';
    base.position.copy(normal.clone().multiplyScalar(1.02));

    const group = new Group();
    group.name = 'l7-beacon';
    group.add(beam);
    group.add(base);
    const part = {
      kind: 'beacon',
      group,
      mesh: beam,
      base,
      material: mat,
      intensity: nums.intensity,
      pulse: nums.pulse,
      phase: state.parts.length * 1.7,
    };
    state.parts.push(part);
    state.beaconCount += 1;
    root.add(group);
    return part;
  }

  function setData(data) {
    if (state.destroyed) return;
    clearParts();
    const rows = Array.isArray(data) ? data : [];
    state.rawCount = rows.length;
    state.accepted = 0;
    state.dropped = 0;
    state.ignored = 0;
    for (const row of rows) {
      const kind = row && typeof row === 'object' ? row.kind : null;
      let part = null;
      if (kind === 'belt') part = makeBelt(row);
      else if (kind === 'moon') part = makeMoon(row);
      else if (kind === 'beacon') part = makeBeacon(row);
      else {
        state.ignored += 1;
        continue;
      }
      if (part) state.accepted += 1;
      else state.dropped += 1;
    }
    state.motionLeft = Math.max(state.motionLeft, 0.35);
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    if (state.motion) state.time += step;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      for (const part of state.parts) {
        if (part.kind === 'belt') {
          const s = state.motion ? part.speed : part.speed * 0.45;
          part.group.rotation.y += s * step;
        } else if (part.kind === 'moon') {
          const s = state.motion ? part.speed : part.speed * 0.45;
          part.pivot.rotation.y += s * step;
        } else if (part.kind === 'beacon') {
          const pulse = 1 + 0.12 * Math.sin(state.time * 4.0 + part.phase) * part.pulse;
          part.material.uniforms.uOpacity.value = pulse;
        }
      }
    }
    if (!state.motion) state.motionLeft = Math.max(0, state.motionLeft - step);
    return state.motion || state.motionLeft > 0;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (state.motion) state.motionLeft = 0;
    else state.motionLeft = Math.max(state.motionLeft, 0.2);
    if (onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return state.lite;
    state.lite = Boolean(flag);
    state.beltCount = 0;
    for (const part of state.parts) {
      if (part.kind === 'belt') {
        applyLiteToBelt(part);
        state.beltCount += part.count;
      }
    }
    if (onLite) onLite(state.lite);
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

  function getStats() {
    let triangles = 0;
    let drawCalls = 0;
    for (const part of state.parts) {
      if (part.kind === 'belt') {
        triangles += countTriangles(part.mesh.geometry) * part.count;
        drawCalls += 1;
      } else if (part.kind === 'moon') {
        triangles += countTriangles(part.mesh.geometry);
        drawCalls += 1;
      } else if (part.kind === 'beacon') {
        triangles += countTriangles(part.mesh.geometry);
        if (part.base) triangles += countTriangles(part.base.geometry);
        drawCalls += 2;
      }
    }
    return {
      beltCount: state.beltCount,
      moonCount: state.moonCount,
      beaconCount: state.beaconCount,
      triangles,
      drawCalls,
      accepted: state.accepted,
      dropped: state.dropped,
      ignored: state.ignored,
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
    clearParts();
    if (root.parent) root.parent.remove(root);
  }

  // Seed an empty body; the demo calls setData with its own small list.
  if (onLite) onLite(state.lite);
  scene.add(root);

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
