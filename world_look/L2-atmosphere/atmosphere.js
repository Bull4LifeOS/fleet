/**
 * L2 look piece: atmosphere rim, sun and the night side with city lights.
 */
import {
  AdditiveBlending,
  BackSide,
  Color,
  DoubleSide,
  Group,
  Mesh,
  ShaderMaterial,
  SphereGeometry,
  Sprite,
  SpriteMaterial,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const SETTLE_TIME = 0.8;

const DEFAULT_SUN = { x: -0.6, y: 0.35, z: -0.7 };

const DEFAULT_CITIES = [
  { lat: 12, lon: 40, brightness: 0.85 },
  { lat: -8, lon: 120, brightness: 0.70 },
  { lat: 22, lon: -60, brightness: 0.90 },
  { lat: -18, lon: -150, brightness: 0.60 },
  { lat: 35, lon: 90, brightness: 0.75 },
  { lat: -30, lon: 30, brightness: 0.55 },
  { lat: 5, lon: -110, brightness: 0.80 },
  { lat: -10, lon: 170, brightness: 0.65 },
];

export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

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

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

function normalizeCity(c) {
  const obj = c && typeof c === 'object' && !Array.isArray(c) ? c : {};
  const lat = Number.isFinite(Number(obj.lat)) ? Number(obj.lat) : 0;
  const lon = Number.isFinite(Number(obj.lon)) ? Number(obj.lon) : 0;
  const brightness = clamp(Number.isFinite(Number(obj.brightness)) ? Number(obj.brightness) : (Number.isFinite(Number(obj.level)) ? Number(obj.level) : 0.7), 0, 1);
  return { lat, lon, brightness };
}

function extractCities(data) {
  if (Array.isArray(data)) return data.map(normalizeCity);
  if (data && typeof data === 'object') {
    if (Array.isArray(data.cities)) return data.cities.map(normalizeCity);
    if (Array.isArray(data.lights)) return data.lights.map(normalizeCity);
    if (Array.isArray(data.data)) return data.data.map(normalizeCity);
  }
  return null;
}

const SHELL_VERTEX = `
  uniform float uShellScale;
  varying vec3 vShell;
  void main() {
    vShell = position * uShellScale;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(vShell, 1.0);
  }
`;

const SHELL_FRAGMENT = `
  uniform vec3 uSun;
  uniform float uAirHeight;
  uniform float uAirDensity;
  uniform vec3 uScatter;
  uniform vec3 uTwilight;
  uniform float uShellScale;
  varying vec3 vShell;
  float phase(float c){ return 0.75*(1.0+c*c) + 0.06*0.4816/pow(1.5184-1.44*c,1.5); }
  void main() {
    vec3 V = normalize(cameraPosition - vShell);
    vec3 P = vShell - V*dot(vShell, V);
    float rc = length(P);
    float alt = max(rc - 1.0, 0.0);
    float tau = exp(-alt / max(uAirHeight, 1e-4)) * (1.0 - smoothstep(uShellScale - uAirHeight, uShellScale, rc));
    vec3 sunDir = normalize(uSun);
    float sun = dot(normalize(P + vec3(1e-5)), sunDir);
    vec3 light = (1.0 - exp(-tau * uAirDensity * uScatter))
               * mix(vec3(1.0), uTwilight, exp(-pow((sun - 0.02) / 0.08, 2.0)))
               * smoothstep(-0.15, 0.1, sun) * phase(-dot(V, sunDir));
    float alpha = 1.0 - exp(-tau * uAirDensity * 0.55);
    gl_FragColor = vec4(light, alpha);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const CITY_VERTEX = `
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec4 world = modelMatrix * vec4(position, 1.0);
    vWorldW = world.xyz;
    vNormalW = normalize(mat3(modelMatrix) * normal);
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const CITY_FRAGMENT = `
  uniform vec3 uSun;
  uniform vec3 uColor;
  uniform float uBrightness;
  uniform float uTime;
  uniform float uIndex;
  varying vec3 vNormalW;
  varying vec3 vWorldW;
  void main() {
    vec3 n = normalize(vNormalW);
    vec3 sunDir = normalize(uSun);
    float sunDot = dot(n, sunDir);
    float night = 1.0 - smoothstep(-0.12, 0.10, sunDot);
    float twinkle = 0.85 + 0.15 * sin(uTime * 2.0 + uIndex * 1.7);
    float alpha = night * uBrightness * twinkle;
    vec3 rgb = uColor * (0.9 + 0.3 * night) * (0.6 + 0.4 * uBrightness);
    gl_FragColor = vec4(rgb, clamp(alpha, 0.0, 1.0));
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

function countGeometryTriangles(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  if (geometry.index) return geometry.index.count / 3;
  return geometry.attributes.position.count / 3;
}

function makeCityMaterial(color, brightness, index) {
  const mat = new ShaderMaterial({
    uniforms: {
      uSun: { value: new Vector3(0.55, 0.32, 0.77) },
      uColor: { value: new Color(color) },
      uBrightness: { value: brightness },
      uTime: { value: 0 },
      uIndex: { value: index },
    },
    vertexShader: CITY_VERTEX,
    fragmentShader: CITY_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
  return mat;
}

export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;

  const sunVec = options.sun || options.sunDirection || DEFAULT_SUN;
  const sun = new Vector3(Number(sunVec.x) || DEFAULT_SUN.x, Number(sunVec.y) || DEFAULT_SUN.y, Number(sunVec.z) || DEFAULT_SUN.z).normalize();

  const initialCities = Array.isArray(options.cities) ? options.cities.map(normalizeCity) : DEFAULT_CITIES.map(normalizeCity);

  const root = new Group();
  root.name = 'l2-atmosphere';
  scene.add(root);

  const state = {
    destroyed: false,
    lite: Boolean(options.lite),
    motion: false,
    motionLeft: 0,
    time: 0,
    sun: sun.clone(),
    cities: initialCities,
    cityMeshes: [],
    cityMaterials: [],
    shellMaterial: null,
    haloSprite: null,
    sunSprite: null,
    raw: 0,
    accepted: 0,
    dropped: 0,
    ignored: 0,
  };

  const shellGeo = new SphereGeometry(1, 40, 28);
  const shellMat = new ShaderMaterial({
    uniforms: {
      uSun: { value: state.sun.clone() },
      uAirHeight: { value: 0.025 },
      uAirDensity: { value: 1.2 },
      uScatter: { value: new Color(0.55, 0.72, 1.0) },
      uTwilight: { value: new Color(1.0, 0.5, 0.18) },
      uShellScale: { value: 1.2 },
    },
    vertexShader: SHELL_VERTEX,
    fragmentShader: SHELL_FRAGMENT,
    side: BackSide,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
  });
  const shell = new Mesh(shellGeo, shellMat);
  shell.name = 'l2-shell';
  shell.scale.setScalar(1.0);
  shell.renderOrder = -1;
  shell.frustumCulled = false;
  root.add(shell);
  state.shellMaterial = shellMat;

  const haloMat = new SpriteMaterial({
    color: 0xffd27a,
    transparent: true,
    blending: AdditiveBlending,
    depthWrite: false,
    opacity: 0.32,
  });
  const haloSprite = new Sprite(haloMat);
  haloSprite.name = 'l2-halo';
  haloSprite.scale.set(2.6, 2.6, 1);
  haloSprite.renderOrder = -2;
  root.add(haloSprite);
  state.haloSprite = haloSprite;

  const sunMat = new SpriteMaterial({
    color: 0xffe6a8,
    transparent: true,
    blending: AdditiveBlending,
    depthWrite: false,
    opacity: 0.85,
  });
  const sunSprite = new Sprite(sunMat);
  sunSprite.name = 'l2-sun';
  sunSprite.scale.set(0.55, 0.55, 1);
  const sunPos = state.sun.clone().multiplyScalar(3.2);
  sunSprite.position.copy(sunPos);
  sunSprite.renderOrder = -1;
  root.add(sunSprite);
  state.sunSprite = sunSprite;

  function buildCities() {
    for (const m of state.cityMeshes) {
      if (m.parent) m.parent.remove(m);
      if (m.geometry) m.geometry.dispose();
      if (m.material) m.material.dispose();
    }
    state.cityMeshes = [];
    state.cityMaterials = [];
    for (let i = 0; i < state.cities.length; i++) {
      const c = state.cities[i];
      const pos = latLonToUnit(c.lat, c.lon);
      const geo = new SphereGeometry(0.05, 12, 10);
      const mat = makeCityMaterial(0xffb060, c.brightness, i);
      mat.uniforms.uSun.value.copy(state.sun);
      const mesh = new Mesh(geo, mat);
      mesh.name = 'l2-city';
      mesh.position.copy(pos).multiplyScalar(1.005);
      mesh.renderOrder = 1;
      mesh.userData.index = i;
      mat.uniforms.uBrightness.value = c.brightness;
      root.add(mesh);
      state.cityMeshes.push(mesh);
      state.cityMaterials.push(mat);
    }
  }

  buildCities();

  function setSun(s) {
    if (!s) return;
    const v = new Vector3(Number(s.x), Number(s.y), Number(s.z));
    if (v.length() < 1e-6) return;
    state.sun.copy(v.normalize());
    shellMat.uniforms.uSun.value.copy(state.sun);
    for (const m of state.cityMaterials) m.uniforms.uSun.value.copy(state.sun);
    const sp = state.sun.clone().multiplyScalar(3.2);
    state.sunSprite.position.copy(sp);
    if (onInvalidate) onInvalidate();
  }

  function applyCities(cities) {
    state.cities = cities.map(normalizeCity);
    buildCities();
    for (const m of state.cityMaterials) m.uniforms.uSun.value.copy(state.sun);
  }

  function setData(data) {
    if (state.destroyed) return;
    const cities = extractCities(data);
    state.raw = data ? 1 : 0;
    state.accepted = cities ? 1 : 0;
    state.dropped = cities ? 0 : (data ? 1 : 0);
    state.ignored = 0;
    if (cities) {
      applyCities(cities);
    }
    if (data && typeof data === 'object' && data.sun) setSun(data.sun);
    state.motionLeft = Math.max(state.motionLeft, SETTLE_TIME);
    state.time = 0;
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      state.time += step;
      const env = state.motion ? 1 : clamp(state.motionLeft / SETTLE_TIME, 0, 1);
      const pulse = 1 + 0.16 * Math.sin(state.time * 2.6) * env;
      shellMat.uniforms.uAirDensity.value = 1.2 * (0.92 + 0.08 * pulse);
      if (state.haloSprite) state.haloSprite.scale.set(2.6 * (0.96 + 0.04 * pulse), 2.6 * (0.96 + 0.04 * pulse), 1);
      if (state.sunSprite) state.sunSprite.scale.set(0.55 * (0.95 + 0.05 * pulse), 0.55 * (0.95 + 0.05 * pulse), 1);
      for (let i = 0; i < state.cityMaterials.length; i++) {
        const m = state.cityMaterials[i];
        m.uniforms.uTime.value = state.time;
        m.uniforms.uBrightness.value = state.cities[i].brightness;
        m.uniforms.uIndex.value = i;
      }
    }
    if (!state.motion) {
      state.motionLeft = Math.max(0, state.motionLeft - step);
    }
    return state.motion || state.motionLeft > 0;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (state.motion) state.motionLeft = 0;
    else state.motionLeft = Math.max(state.motionLeft, 0.25);
    if (onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return state.lite;
    state.lite = Boolean(flag);
    if (onInvalidate) onInvalidate();
    return state.lite;
  }

  function getLite() { return state.lite; }

  function invalidate() {
    if (state.destroyed) return;
    if (onInvalidate) onInvalidate();
  }

  function countTriangles() {
    let t = 0;
    root.traverse((obj) => {
      if (!obj.isMesh) return;
      t += countGeometryTriangles(obj.geometry) * (obj.isInstancedMesh ? obj.count : 1);
    });
    return Math.round(t);
  }

  function countDrawCalls() {
    let c = 0;
    root.traverse((obj) => {
      if ((obj.isMesh || obj.isSprite) && obj.visible) c += 1;
    });
    return c;
  }

  function getStats() {
    return {
      cities: state.cities.length,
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
    const geos = new Set();
    const mats = new Set();
    root.traverse((obj) => {
      if (obj.geometry) geos.add(obj.geometry);
      if (obj.material) {
        if (Array.isArray(obj.material)) for (const m of obj.material) mats.add(m);
        else mats.add(obj.material);
      }
    });
    for (const m of mats) {
      if (m.map && typeof m.map.dispose === 'function') m.map.dispose();
      if (typeof m.dispose === 'function') m.dispose();
    }
    for (const g of geos) {
      if (typeof g.dispose === 'function') g.dispose();
    }
    state.cityMeshes = [];
    state.cityMaterials = [];
  }

  setSun(state.sun);
  setData({ cities: initialCities });

  return {
    setData,
    update,
    dispose,
    setMotion,
    setLite,
    getLite,
    invalidate,
    getStats,
    setSun,
  };
}
