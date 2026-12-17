/**
 * L5 look piece: space backdrop (starfield + nebula) and the golden
 * post-processing grade (bloom, tone map, vignette). Standalone three.js r186
 * (WebGL2) module with no global state, no network and no hub data.
 *
 * The grade is applied through an EffectComposer built from the renderer passed
 * in `opts.renderer`; when no renderer is given the piece still renders the
 * backdrop on its own and the grade is skipped.
 */
import {
  AdditiveBlending,
  BackSide,
  BufferGeometry,
  Color,
  Float32BufferAttribute,
  Group,
  Mesh,
  Points,
  PointsMaterial,
  ShaderMaterial,
  SphereGeometry,
  Vector2,
  Vector3,
} from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { FXAAShader } from 'three/addons/shaders/FXAAShader.js';

const DEG = Math.PI / 180;
const SETTLE_SECONDS = 0.6;
const STOP_SETTLE_SECONDS = 0.25;
const STAR_COUNT_DEFAULT = 4000;
const STAR_COUNT_LITE = 1200;

function finiteNumber(value) {
  return typeof value === 'number' && Number.isFinite(value);
}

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
    if (destroyed || hidden) { lastNow = null; return; }
    const dt = lastNow === null ? 0 : Math.min(Math.max(0, (now - lastNow) / 1000), maxDeltaMs / 1000);
    lastNow = now;
    dirty = false;
    const result = render({ now, dt, frame: framesRendered });
    framesRendered++;
    const keep = result === true || animating;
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
    if (animating) { dirty = true; return schedule(); }
    if (rafId !== null && !dirty) { cancelFrame(rafId); rafId = null; lastNow = null; }
    return false;
  }
  function setHidden(value) {
    if (destroyed) return;
    hidden = Boolean(value);
    if (hidden) { if (rafId !== null) cancelFrame(rafId); rafId = null; lastNow = null; return; }
    if (dirty || animating) schedule();
  }
  function cancelPending() {
    if (rafId !== null) cancelFrame(rafId);
    rafId = null; lastNow = null; dirty = false; continuing = false;
  }
  let continuing = false;
  // redefine cancelPending continuing scope handled above via closure var declared below? fix:
  return {
    invalidate, setAnimating, setHidden, cancelPending, renderOnce(dt = 0, now) {
      if (destroyed || hidden) return { result: undefined, frame: framesRendered, skipped: true };
      dirty = false;
      const frame = framesRendered;
      const t = now === undefined ? (lastNow === null ? 0 : lastNow + dt * 1000) : now;
      const result = render({ now: t, dt, frame });
      framesRendered++;
      lastNow = t;
      continuing = result === true || animating;
      return { result, frame, skipped: false };
    },
    destroy() {
      if (destroyed) return;
      destroyed = true;
      if (rafId !== null) cancelFrame(rafId);
      rafId = null; dirty = false; animating = false; continuing = false; lastNow = null;
    },
    get framesRendered() { return framesRendered; },
    stats() { return { pending: rafId !== null, hidden, destroyed, coalesced, animating, dirty, continuing }; },
  };
}

function countGeometryTriangles(geometry) {
  if (!geometry) return 0;
  if (geometry.index) return geometry.index.count / 3;
  const pos = geometry.attributes && geometry.attributes.position;
  return pos ? pos.count / 3 : 0;
}

const NEBULA_VS = `
  varying vec3 vDir;
  void main() {
    vDir = position;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const NEBULA_FS = `
  uniform float uTime;
  uniform vec3 uNebulaColor;
  uniform float uNebulaDensity;
  uniform vec3 uStarColor;
  varying vec3 vDir;
  vec3 hash33(vec3 p){ p = fract(p*vec3(0.1031,0.1030,0.0973)); p += dot(p, p.yzx + 33.33);
    return fract((p.xxy + p.yzx) * p.zyx) - 0.5; }
  float noise(vec3 p){
    vec3 i = floor(p), f = fract(p);
    vec3 u = f * f * (3.0 - 2.0 * f);
    return mix(mix(mix(dot(hash33(i), f), dot(hash33(i + vec3(1,0,0)), f - vec3(1,0,0)), u.x),
                   mix(dot(hash33(i + vec3(0,1,0)), f - vec3(0,1,0)), dot(hash33(i + vec3(1,1,0)), f - vec3(1,1,0)), u.x), u.y),
                   mix(mix(dot(hash33(i + vec3(0,0,1)), f - vec3(0,0,1)), dot(hash33(i + vec3(1,0,1)), f - vec3(1,0,1)), u.x),
                       mix(dot(hash33(i + vec3(0,1,1)), f - vec3(0,1,1)), dot(hash33(i + vec3(1,1,1)), f - vec3(1,1,1)), u.x), u.y), u.z); }
  float fbm(vec3 p){ float a = 0.5, s = 0.0;
    for (int o = 0; o < 3; o++) { s += a * noise(p); a *= 0.5; p *= 2.0; p += vec3(0.1, 0.13, 0.17); }
    return s; }
  void main(){
    vec3 dir = normalize(vDir);
    float n = fbm(dir * 4.0 + uTime * 0.02);
    vec3 neb = uNebulaColor * uNebulaDensity * (0.5 + 0.5 * n);
    vec3 col = neb;
    col += uStarColor * 0.05;
    gl_FragColor = vec4(col, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const STARS_VS = `
  attribute float mag;
  uniform float uTime;
  uniform float uSize;
  varying float vMag;
  varying float vTwinkle;
  void main() {
    vMag = mag;
    vTwinkle = 0.7 + 0.3 * sin(uTime * 1.3 + mag * 6.2831);
    gl_PointSize = uSize * (0.6 + 0.8 * mag) * vTwinkle;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;
const STARS_FS = `
  uniform vec3 uColor;
  varying float vMag;
  varying float vTwinkle;
  void main() {
    vec2 uv = gl_PointCoord - vec2(0.5);
    float d = length(uv);
    if (d > 0.5) discard;
    float a = smoothstep(0.5, 0.0, d);
    vec3 col = uColor * (0.5 + 0.5 * vMag) * vTwinkle;
    gl_FragColor = vec4(col, a);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const VIGNETTE_FS = `
  uniform sampler2D tDiffuse;
  uniform vec3 uTint;
  uniform float uVignette;
  varying vec2 vUv;
  void main() {
    vec3 c = texture(tDiffuse, vUv).rgb * uTint;
    float vig = 1.0 - uVignette * length(2.0 * vUv - 1.0);
    gl_FragColor = vec4(c * vig, 1.0);
  }
`;

function buildStarsGeometry(count) {
  const pos = new Float32Array(count * 3);
  const mag = new Float32Array(count);
  for (let i = 0; i < count; i++) {
    const z = 1 - 2 * Math.random();
    const a = Math.PI * 2 * Math.random();
    const r = Math.sqrt(Math.max(0, 1 - z * z));
    pos[i * 3] = r * Math.cos(a);
    pos[i * 3 + 1] = r * Math.sin(a);
    pos[i * 3 + 2] = z;
    mag[i] = Math.random();
  }
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(pos, 3));
  geo.setAttribute('mag', new Float32BufferAttribute(mag, 1));
  return geo;
}

function parseSettings(data) {
  if (!data) return null;
  let src = data;
  if (Array.isArray(src)) src = src.length ? src[0] : null;
  if (!src || typeof src !== 'object') return null;
  for (const key of ['settings', 'backdrop', 'grade', 'data', 'config']) {
    if (src[key] && typeof src[key] === 'object' && !Array.isArray(src[key])) {
      src = { ...src, ...src[key] };
    }
  }
  const out = {};
  if (finiteNumber(src.starCount)) out.starCount = src.starCount;
  if (finiteNumber(src.stars)) out.starCount = src.stars;
  if (finiteNumber(src.nebulaDensity)) out.nebulaDensity = src.nebulaDensity;
  if (src.nebulaColor !== undefined) out.nebulaColor = src.nebulaColor;
  if (finiteNumber(src.exposure)) out.exposure = src.exposure;
  if (finiteNumber(src.toneMappingExposure)) out.toneMappingExposure = src.toneMappingExposure;
  if (src.tint !== undefined) out.tint = src.tint;
  if (finiteNumber(src.vignette)) out.vignette = src.vignette;
  if (finiteNumber(src.bloom)) out.bloomStrength = src.bloom;
  if (finiteNumber(src.bloomStrength)) out.bloomStrength = src.bloomStrength;
  if (finiteNumber(src.bloomRadius)) out.bloomRadius = src.bloomRadius;
  if (finiteNumber(src.bloomThreshold)) out.bloomThreshold = src.bloomThreshold;
  if (finiteNumber(src.lite) || typeof src.lite === 'boolean') out.lite = Boolean(src.lite);
  if (typeof src.motion === 'boolean') out.motion = src.motion;
  return Object.keys(out).length ? out : null;
}

function toColor(value, fallback) {
  if (value instanceof Color) return value.clone();
  if (typeof value === 'number') return new Color(value);
  if (value && typeof value === 'object') {
    if (finiteNumber(value.r) || finiteNumber(value.g) || finiteNumber(value.b)) {
      return new Color(
        finiteNumber(value.r) ? value.r : 1,
        finiteNumber(value.g) ? value.g : 1,
        finiteNumber(value.b) ? value.b : 1,
      );
    }
    if (value.hex !== undefined) return new Color(value.hex);
  }
  return fallback ? fallback.clone() : new Color(1, 1, 1);
}

export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const renderer = options.renderer || null;

  const root = new Group();
  root.name = 'l5-space-backdrop';
  scene.add(root);

  const state = {
    destroyed: false,
    lite: Boolean(options.lite),
    motion: Boolean(options.motion),
    motionLeft: SETTLE_SECONDS,
    time: 0,
    starCount: stateLiteCount(Boolean(options.lite)),
    nebulaDensity: 0.35,
    nebulaColor: new Color(1.0, 0.85, 0.60),
    starColor: new Color(1.0, 1.0, 1.0),
    exposure: 1.15,
    tint: new Color(1.0, 0.90, 0.70),
    vignette: 0.45,
    bloomStrength: 1.0,
    bloomRadius: 0.4,
    bloomThreshold: 0.85,
    raw: 0,
    accepted: 0,
    dropped: 0,
    ignored: 0,
  };

  function stateLiteCount(lite) { return lite ? STAR_COUNT_LITE : STAR_COUNT_DEFAULT; }

  // Stars
  let starGeo = buildStarsGeometry(state.starCount);
  const starMat = new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uColor: { value: state.starColor.clone() },
      uSize: { value: 2.0 },
    },
    vertexShader: STARS_VS,
    fragmentShader: STARS_FS,
    blending: AdditiveBlending,
    depthTest: false,
    depthWrite: false,
    transparent: true,
  });
  const stars = new Points(starGeo, starMat);
  stars.name = 'l5-stars';
  stars.frustumCulled = false;
  root.add(stars);

  // Nebula
  const nebGeo = new SphereGeometry(1, state.lite ? 32 : 48, state.lite ? 24 : 32);
  const nebMat = new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uNebulaColor: { value: state.nebulaColor.clone() },
      uNebulaDensity: { value: state.nebulaDensity },
      uStarColor: { value: state.starColor.clone() },
    },
    vertexShader: NEBULA_VS,
    fragmentShader: NEBULA_FS,
    side: BackSide,
    depthWrite: false,
  });
  const nebula = new Mesh(nebGeo, nebMat);
  nebula.name = 'l5-nebula';
  nebula.renderOrder = -10;
  root.add(nebula);

  // Grade setup on renderer
  if (renderer) {
    renderer.toneMapping = 6; // AgXToneMapping
    renderer.toneMappingExposure = state.exposure;
  }

  // Composer
  let composer = null;
  let bloomPass = null;
  let gradePass = null;
  let fxaaPass = null;
  if (renderer) {
    composer = new EffectComposer(renderer);
    composer.addPass(new RenderPass(scene, camera));
    bloomPass = new UnrealBloomPass(
      new Vector2(renderer.domElement.width || 1, renderer.domElement.height || 1),
      state.bloomStrength, state.bloomRadius, state.bloomThreshold,
    );
    composer.addPass(bloomPass);
    gradePass = new ShaderPass({
      uniforms: {
        tDiffuse: { value: null },
        uTint: { value: state.tint.clone() },
        uVignette: { value: state.vignette },
      },
      vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }`,
      fragmentShader: VIGNETTE_FS,
    });
    composer.addPass(gradePass);
    fxaaPass = new ShaderPass(FXAAShader);
    composer.addPass(fxaaPass);
  }

  function applyGrade() {
    if (renderer) {
      renderer.toneMappingExposure = state.exposure;
      if (bloomPass) {
        bloomPass.strength = state.bloomStrength;
        bloomPass.radius = state.bloomRadius;
        bloomPass.threshold = state.bloomThreshold;
      }
      if (gradePass) {
        gradePass.uniforms.uTint.value.copy(state.tint);
        gradePass.uniforms.uVignette.value = state.vignette;
      }
      if (fxaaPass) {
        const size = new Vector2();
        renderer.getSize(size);
        const pr = renderer.getPixelRatio();
        fxaaPass.uniforms.resolution.value.set(1 / (size.width * pr), 1 / (size.height * pr));
      }
    }
  }

  function rebuildStars() {
    const next = buildStarsGeometry(state.starCount);
    if (stars) stars.geometry = next;
    const old = starGeo;
    starGeo = next;
    if (old) old.dispose();
  }

  function applySettings(s) {
    if (!s) return;
    if (finiteNumber(s.starCount)) { state.starCount = Math.max(0, Math.round(s.starCount)); rebuildStars(); }
    if (finiteNumber(s.nebulaDensity)) { state.nebulaDensity = s.nebulaDensity; nebMat.uniforms.uNebulaDensity.value = s.nebulaDensity; }
    if (s.nebulaColor !== undefined) { state.nebulaColor = toColor(s.nebulaColor, state.nebulaColor); nebMat.uniforms.uNebulaColor.value.copy(state.nebulaColor); }
    if (finiteNumber(s.exposure) || finiteNumber(s.toneMappingExposure)) {
      state.exposure = finiteNumber(s.exposure) ? s.exposure : s.toneMappingExposure;
    }
    if (s.tint !== undefined) state.tint = toColor(s.tint, state.tint);
    if (finiteNumber(s.vignette)) state.vignette = s.vignette;
    if (finiteNumber(s.bloomStrength)) state.bloomStrength = s.bloomStrength;
    if (finiteNumber(s.bloom)) state.bloomStrength = s.bloom;
    if (finiteNumber(s.bloomRadius)) state.bloomRadius = s.bloomRadius;
    if (finiteNumber(s.bloomThreshold)) state.bloomThreshold = s.bloomThreshold;
    if (typeof s.lite === 'boolean') {
      if (s.lite !== state.lite) {
        state.lite = s.lite;
        // rebuild nebula geometry density
      }
    }
    if (typeof s.motion === 'boolean') state.motion = s.motion;
    nebMat.uniforms.uNebulaColor.value.copy(state.nebulaColor);
    nebMat.uniforms.uNebulaDensity.value = state.nebulaDensity;
    starMat.uniforms.uColor.value.copy(state.starColor);
    applyGrade();
    state.motionLeft = Math.max(state.motionLeft, SETTLE_SECONDS);
    state.time = 0;
    if (onInvalidate) onInvalidate();
  }

  function setData(data) {
    if (state.destroyed) return;
    state.raw++;
    const settings = parseSettings(data);
    if (settings) {
      applySettings(settings);
      state.accepted++;
      state.dropped = 0;
    } else {
      state.dropped = data ? 1 : 0;
      state.accepted = 0;
    }
    if (data && typeof data === 'object' && data.sun) {
      // no-op for backdrop
    }
    state.motionLeft = Math.max(state.motionLeft, SETTLE_SECONDS);
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = finiteNumber(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      state.time += step;
      starMat.uniforms.uTime.value = state.time;
      nebMat.uniforms.uTime.value = state.time;
      nebula.rotation.y = state.time * 0.03;
      stars.rotation.y = state.time * 0.01;
    }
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
    state.starCount = next ? STAR_COUNT_LITE : STAR_COUNT_DEFAULT;
    rebuildStars();
    if (onInvalidate) onInvalidate();
    return state.lite;
  }

  function getLite() { return state.lite; }
  function invalidate() { if (!state.destroyed && onInvalidate) onInvalidate(); }

  function countTriangles() {
    let t = 0;
    root.traverse((obj) => {
      if (!obj.isMesh && !obj.isPoints) return;
      t += countGeometryTriangles(obj.geometry) * (obj.isInstancedMesh ? obj.count : 1);
    });
    return Math.round(t);
  }
  function countDrawCalls() {
    let c = 0;
    root.traverse((obj) => {
      if ((obj.isMesh || obj.isPoints || obj.isSprite) && obj.visible) c += 1;
    });
    return c;
  }
  function getStats() {
    return {
      stars: state.starCount,
      nebulaDensity: state.nebulaDensity,
      motion: state.motion,
      motionLeft: state.motionLeft,
      time: state.time,
      triangles: countTriangles(),
      drawCalls: countDrawCalls(),
      accepted: state.accepted,
      dropped: state.dropped,
      ignored: state.ignored,
      raw: state.raw,
      lite: state.lite,
      destroyed: state.destroyed,
      hasComposer: Boolean(composer),
    };
  }

  function render() {
    if (state.destroyed) return;
    if (composer) composer.render();
    else if (renderer) renderer.render(scene, camera);
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    state.motion = false;
    state.motionLeft = 0;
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
    for (const m of mats) { if (m.map && typeof m.map.dispose === 'function') m.map.dispose(); if (typeof m.dispose === 'function') m.dispose(); }
    for (const g of geos) { if (typeof g.dispose === 'function') g.dispose(); }
    if (composer) {
      // dispose render targets
      try { composer.dispose(); } catch (e) {}
    }
    starGeo = null;
  }


  applySettings(parseSettings(options.data) || {});
  // ensure some data
  if (!state.raw) {
    setData({ starCount: STAR_COUNT_DEFAULT, nebulaDensity: 0.35, exposure: 1.15, tint: [1.0, 0.9, 0.7], vignette: 0.45, bloom: 1.0 });
  }
  applyGrade();

  return {
    setData, update, dispose,
    setMotion, setLite, getLite, invalidate, getStats,
    composer, render,
  };
}

function stateLiteCount(lite) { return lite ? STAR_COUNT_LITE : STAR_COUNT_DEFAULT; }
// fix: stateLiteCount defined after use? It's function declaration, hoisted. Good.
