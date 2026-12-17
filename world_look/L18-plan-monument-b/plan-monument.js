// L18 — the Plan monument (world look, seat b)
// A code-built spiral monument for a planet of radius 1: lit steps show the goal's
// done share, the next step glows, and a canvas plaque shows the next short words.
// Standalone three.js r186 WebGL2 module; no network, no global state, no app data.
//
// Credits (MIT): three.js r186 LatheGeometry, BoxGeometry, RingGeometry,
// OctahedronGeometry, InstancedMesh, Sprite, CanvasTexture, ShaderMaterial and the
// view-space golden key/rim lighting pattern from studies/world-a-a9-showcase-refs-*:
// StarKnightt/tiny-planet (MIT) key-art light, mohnasr137/earth-3d (MIT) warm fresnel
// rim, GuMuChuan/dream-globe (MIT) cost discipline. Placement on the sphere follows
// studies/world-a-a8-landmarks-code-r1.md Recipe #2 (normal * radius, align +Y).
// Render-on-demand follows studies/world-a-a7-perf-lite-r1.md and world_lab/pieces/rest.

import * as THREE from 'three';

export const STEP_COUNT = 40;
export const MONUMENT_RADIUS = 0.047;
export const MONUMENT_HEIGHT = 0.0976;
export const MONUMENT_SCALE = 1;

const SPIRAL_TURNS = 2.4;
const SPIRAL_START = 0.35;
const SPIRAL_OUTER_NEAR = 0.0393;
const SPIRAL_OUTER_FAR = 0.0288;
const STEP_DEPTH = 0.013;
const STEP_HEIGHT = 0.0028;
const STEP_Y0 = 0.0112;
const STEP_DY = 0.00145;
const WARM_GOLD = [1.0, 0.68, 0.30];
const NEXT_CYAN = [0.72, 0.95, 1.0];
const UNLIT_BRONZE = [0.39, 0.30, 0.19];

function clamp(value, lo, hi) {
  return Math.max(lo, Math.min(hi, value));
}

function lerp(a, b, t) {
  return a + (b - a) * t;
}

function smoothstep(t) {
  const x = clamp(t, 0, 1);
  return x * x * (3 - 2 * x);
}

/** Convert latitude/longitude in degrees to a unit vector on a Y-up sphere. */
export function latLonToUnit(lat, lon) {
  const la = (Number.isFinite(Number(lat)) ? Number(lat) : 0) * Math.PI / 180;
  const lo = (Number.isFinite(Number(lon)) ? Number(lon) : 0) * Math.PI / 180;
  const c = Math.cos(la);
  return new THREE.Vector3(c * Math.cos(lo), Math.sin(la), c * Math.sin(lo));
}

/** Normalise the goal data shape `{done, total, next}` without throwing. */
export function normalizeGoal(data) {
  const source = data && typeof data === 'object' ? data : {};
  const doneRaw = Number(source.done);
  const totalRaw = Number(source.total);
  const done = Number.isFinite(doneRaw) ? Math.max(0, doneRaw) : 0;
  const total = Number.isFinite(totalRaw) ? Math.max(0, totalRaw) : 0;
  const nextRaw = typeof source.next === 'string' ? source.next.trim() : '';
  const next = (nextRaw || '—').slice(0, 48);
  return { done, total, next };
}

/**
 * Turn `{done, total}` into the plan monument's step states.
 * The lit step count is the done share of STEP_COUNT steps; any progress lights at
 * least one step, a complete plan lights all steps and has no next step (-1).
 */
export function stepStates(done, total) {
  const d = Number.isFinite(Number(done)) ? Math.max(0, Number(done)) : 0;
  const t = Number.isFinite(Number(total)) ? Math.max(0, Number(total)) : 0;
  const share = t > 0 ? clamp(d / t, 0, 1) : 0;
  let litCount;
  if (share >= 1) litCount = STEP_COUNT;
  else if (d > 0 && share > 0) {
    litCount = clamp(Math.round(share * STEP_COUNT), 1, STEP_COUNT - 1);
  } else {
    litCount = 0;
  }
  const nextIndex = litCount < STEP_COUNT ? litCount : -1;
  return { share, litCount, nextIndex, complete: litCount >= STEP_COUNT };
}

/** Deterministic layout of one spiral step in local monument space (Y up). */
export function spiralStep(index) {
  const i = clamp(Math.floor(Number.isFinite(Number(index)) ? Number(index) : 0), 0, STEP_COUNT - 1);
  const t = STEP_COUNT > 1 ? i / (STEP_COUNT - 1) : 0;
  const dTheta = (SPIRAL_TURNS * Math.PI * 2) / STEP_COUNT;
  const theta = SPIRAL_START + dTheta * i;
  const outer = lerp(SPIRAL_OUTER_NEAR, SPIRAL_OUTER_FAR, t);
  const radius = outer - STEP_DEPTH * 0.5;
  const width = Math.max(0.009, 2 * radius * Math.sin(dTheta * 0.5) * 1.28);
  const y = STEP_Y0 + STEP_DY * i;
  return { theta, outer, radius, width, y, depth: STEP_DEPTH, height: STEP_HEIGHT };
}

/**
 * Render-on-demand loop: renders only while `render()` returns true, while
 * `animating` is set, or once after `invalidate()`. Mirrors the held rest pattern.
 */
export function createOnDemandLoop(options = {}) {
  const render = options.render;
  if (typeof render !== 'function') throw new TypeError('createOnDemandLoop: render must be a function');
  const maxDeltaMs = Number.isFinite(options.maxDeltaMs) && options.maxDeltaMs > 0 ? options.maxDeltaMs : 100;
  const maxDt = maxDeltaMs / 1000;
  const requestFrame = typeof options.requestFrame === 'function'
    ? options.requestFrame
    : (cb) => requestAnimationFrame(cb);
  const cancelFrame = typeof options.cancelFrame === 'function'
    ? options.cancelFrame
    : (id) => cancelAnimationFrame(id);
  const nowFn = typeof options.now === 'function'
    ? options.now
    : () => (typeof performance !== 'undefined' ? performance.now() : Date.now());

  let destroyed = false;
  let pending = null;
  let lastNow = null;
  let dirty = false;
  let animating = false;
  let hidden = false;
  let continuing = false;
  let frame = 0;
  let framesRendered = 0;
  let coalesced = 0;
  let renders = 0;

  function schedule() {
    if (destroyed || hidden || pending !== null) return;
    dirty = true;
    pending = requestFrame(step);
  }

  function step(now) {
    pending = null;
    if (destroyed || hidden) return;
    const dt = lastNow === null ? 0 : clamp((now - lastNow) / 1000, 0, maxDt);
    lastNow = now;
    dirty = false;
    framesRendered++;
    renders++;
    const result = render({ now, dt, frame: frame++ });
    continuing = Boolean(result);
    if (continuing || animating) {
      dirty = true;
      schedule();
    } else {
      lastNow = null;
    }
  }

  function invalidate() {
    if (destroyed) return;
    if (pending !== null) {
      coalesced++;
      dirty = true;
      return;
    }
    dirty = true;
    schedule();
  }

  function setAnimating(on) {
    if (destroyed) return;
    animating = Boolean(on);
    if (animating) {
      dirty = true;
      schedule();
    }
  }

  function setHidden(on) {
    if (destroyed) return;
    hidden = Boolean(on);
    if (hidden) {
      if (pending !== null) {
        cancelFrame(pending);
        pending = null;
      }
      lastNow = null;
    } else if (dirty || animating || continuing) {
      schedule();
    }
  }

  function cancelPending() {
    if (pending !== null) {
      cancelFrame(pending);
      pending = null;
    }
    dirty = false;
    lastNow = null;
    continuing = false;
  }

  function renderOnce(dt = 0, now = nowFn()) {
    if (destroyed) return { result: false, frame, skipped: true };
    if (hidden) return { result: false, frame, skipped: true };
    const safeDt = Number.isFinite(dt) ? clamp(dt, 0, maxDt) : 0;
    dirty = false;
    framesRendered++;
    renders++;
    const result = render({ now, dt: safeDt, frame: frame++ });
    continuing = Boolean(result);
    return { result: continuing, frame, skipped: false };
  }

  function destroy() {
    if (destroyed) return;
    destroyed = true;
    if (pending !== null) {
      cancelFrame(pending);
      pending = null;
    }
    dirty = false;
    animating = false;
    continuing = false;
    lastNow = null;
  }

  function stats() {
    return {
      pending: pending !== null,
      hidden,
      destroyed,
      coalesced,
      animating,
      dirty,
      continuing,
      framesRendered,
      renders,
      frame,
    };
  }

  return {
    invalidate,
    setAnimating,
    setHidden,
    cancelPending,
    renderOnce,
    destroy,
    stats,
    get framesRendered() { return framesRendered; },
  };
}

function makeStoneMaterial({ base, accent, rim, bands }) {
  return new THREE.ShaderMaterial({
    uniforms: {
      uBase: { value: new THREE.Vector3(...base) },
      uAccent: { value: new THREE.Vector3(...accent) },
      uRim: { value: new THREE.Vector3(...rim) },
      uBands: { value: bands },
    },
    vertexShader: `
      varying vec3 vNormal;
      varying vec3 vViewPos;
      varying vec3 vLocal;
      void main() {
        vec4 mv = modelViewMatrix * vec4(position, 1.0);
        vNormal = normalize(normalMatrix * normal);
        vViewPos = mv.xyz;
        vLocal = position;
        gl_Position = projectionMatrix * mv;
      }
    `,
    fragmentShader: `
      uniform vec3 uBase;
      uniform vec3 uAccent;
      uniform vec3 uRim;
      uniform float uBands;
      varying vec3 vNormal;
      varying vec3 vViewPos;
      varying vec3 vLocal;
      void main() {
        vec3 N = normalize(vNormal);
        vec3 V = normalize(-vViewPos);
        vec3 L = normalize(vec3(-0.42, 0.78, 0.56));
        float diff = max(dot(N, L), 0.0);
        float rim = pow(1.0 - max(dot(N, V), 0.0), 2.3);
        vec3 col = uBase * (0.28 + 0.92 * diff);
        col *= mix(vec3(1.0), uAccent, diff);
        col += uRim * rim * 0.55;
        float strata = 0.94 + 0.06 * sin(vLocal.y * uBands);
        col *= strata;
        gl_FragColor = vec4(col, 1.0);
      }
    `,
  });
}

function makeStepMaterial() {
  return new THREE.ShaderMaterial({
    uniforms: {
      uPulse: { value: 1.0 },
    },
    vertexShader: `
      attribute vec3 aTint;
      attribute float aGlow;
      varying vec3 vNormal;
      varying vec3 vViewPos;
      varying vec3 vTint;
      varying float vGlow;
      varying vec3 vLocal;
      void main() {
        vec4 localPos = instanceMatrix * vec4(position, 1.0);
        vec4 mv = modelViewMatrix * localPos;
        vNormal = normalize(normalMatrix * mat3(instanceMatrix) * normal);
        vViewPos = mv.xyz;
        vTint = aTint;
        vGlow = aGlow;
        vLocal = position;
        gl_Position = projectionMatrix * mv;
      }
    `,
    fragmentShader: `
      uniform float uPulse;
      varying vec3 vNormal;
      varying vec3 vViewPos;
      varying vec3 vTint;
      varying float vGlow;
      varying vec3 vLocal;
      void main() {
        vec3 N = normalize(vNormal);
        vec3 V = normalize(-vViewPos);
        vec3 L = normalize(vec3(-0.42, 0.78, 0.56));
        float diff = max(dot(N, L), 0.0);
        float rim = pow(1.0 - max(dot(N, V), 0.0), 2.2);
        vec3 edgeCoord = abs(vLocal) / vec3(0.5, 0.0014, 0.5);
        float edge = max(max(edgeCoord.x, edgeCoord.z), edgeCoord.y);
        float border = smoothstep(0.72, 0.98, edge);
        vec3 col = vTint * (0.24 + 0.95 * diff);
        col *= mix(vec3(1.0), vec3(1.14, 1.03, 0.86), diff);
        col += rim * vec3(1.0, 0.70, 0.34) * 0.40;
        float boost = 1.0 + (uPulse - 1.0) * smoothstep(0.75, 0.95, vGlow);
        col += vTint * vGlow * boost * (1.15 + 0.9 * border);
        col += vec3(1.0, 0.93, 0.72) * border * 0.14 * (0.35 + vGlow);
        gl_FragColor = vec4(col, 1.0);
      }
    `,
  });
}

function makeRingMaterial() {
  return new THREE.ShaderMaterial({
    uniforms: {
      uProgress: { value: 0 },
      uBase: { value: new THREE.Vector3(0.18, 0.13, 0.08) },
      uLit: { value: new THREE.Vector3(1.0, 0.66, 0.28) },
      uNext: { value: new THREE.Vector3(0.72, 0.95, 1.0) },
    },
    vertexShader: `
      varying vec2 vPlane;
      void main() {
        vPlane = position.xy;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: `
      uniform float uProgress;
      uniform vec3 uBase;
      uniform vec3 uLit;
      uniform vec3 uNext;
      varying vec2 vPlane;
      const float PI = 3.141592653589793;
      void main() {
        float ang = atan(vPlane.y, vPlane.x);
        float a = fract(ang / (2.0 * PI) + 0.25 + 1.0);
        float p = clamp(uProgress, 0.0, 1.0);
        float lit = smoothstep(0.014, -0.014, a - p) * step(0.0005, p);
        if (p >= 0.999) lit = 1.0;
        float nextD = abs(a - p);
        nextD = min(nextD, 1.0 - nextD);
        float next = smoothstep(0.025, 0.0, nextD) * (1.0 - step(0.999, p));
        float tick = smoothstep(0.42, 0.5, abs(fract(a * 40.0) - 0.5));
        vec3 base = uBase * (0.65 + 0.35 * (1.0 - tick));
        vec3 col = mix(base, uLit * (1.5 + 0.3 * (1.0 - tick)), lit);
        col += uNext * next * 2.0;
        gl_FragColor = vec4(col, 1.0);
      }
    `,
  });
}

function makeCrystalMaterial() {
  return new THREE.ShaderMaterial({
    uniforms: {
      uColor: { value: new THREE.Vector3(1.0, 0.76, 0.38) },
      uGlow: { value: 0.55 },
      uPulse: { value: 1.0 },
    },
    vertexShader: `
      varying vec3 vNormal;
      varying vec3 vViewPos;
      void main() {
        vec4 mv = modelViewMatrix * vec4(position, 1.0);
        vNormal = normalize(normalMatrix * normal);
        vViewPos = mv.xyz;
        gl_Position = projectionMatrix * mv;
      }
    `,
    fragmentShader: `
      uniform vec3 uColor;
      uniform float uGlow;
      uniform float uPulse;
      varying vec3 vNormal;
      varying vec3 vViewPos;
      void main() {
        vec3 N = normalize(vNormal);
        vec3 V = normalize(-vViewPos);
        vec3 L = normalize(vec3(-0.42, 0.78, 0.56));
        float diff = max(dot(N, L), 0.0);
        float fres = pow(1.0 - max(dot(N, V), 0.0), 1.8);
        vec3 col = uColor * (0.50 + 0.85 * diff);
        col += uColor * uGlow * uPulse * (0.85 + 1.15 * fres);
        gl_FragColor = vec4(col, 1.0);
      }
    `,
  });
}

function makeRadialTexture() {
  const canvas = document.createElement('canvas');
  canvas.width = 128;
  canvas.height = 128;
  const ctx = canvas.getContext('2d');
  const grad = ctx.createRadialGradient(64, 64, 0, 64, 64, 64);
  grad.addColorStop(0.0, 'rgba(255,255,255,1)');
  grad.addColorStop(0.22, 'rgba(190,244,255,0.85)');
  grad.addColorStop(0.5, 'rgba(120,220,255,0.32)');
  grad.addColorStop(1.0, 'rgba(80,180,255,0)');
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, 128, 128);
  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.minFilter = THREE.LinearFilter;
  tex.magFilter = THREE.LinearFilter;
  tex.generateMipmaps = false;
  tex.needsUpdate = true;
  return tex;
}

function roundRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.lineTo(x + w - r, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + r);
  ctx.lineTo(x + w, y + h - r);
  ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  ctx.lineTo(x + r, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - r);
  ctx.lineTo(x, y + r);
  ctx.quadraticCurveTo(x, y, x + r, y);
  ctx.closePath();
}

function fitText(ctx, text, maxWidth) {
  if (ctx.measureText(text).width <= maxWidth) return text;
  const ellipsis = '…';
  let lo = 0;
  let hi = text.length;
  while (lo < hi) {
    const mid = Math.ceil((lo + hi) / 2);
    const candidate = text.slice(0, mid) + ellipsis;
    if (ctx.measureText(candidate).width <= maxWidth) lo = mid;
    else hi = mid - 1;
  }
  return lo > 0 ? text.slice(0, lo) + ellipsis : ellipsis;
}

function makeLabelCanvas() {
  const canvas = document.createElement('canvas');
  canvas.width = 512;
  canvas.height = 180;
  const ctx = canvas.getContext('2d');
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  roundRect(ctx, 8, 8, 496, 164, 24);
  ctx.fillStyle = 'rgba(9, 8, 6, 0.80)';
  ctx.fill();
  ctx.lineWidth = 4;
  ctx.strokeStyle = 'rgba(255, 198, 112, 0.72)';
  ctx.stroke();
  ctx.fillStyle = 'rgba(255, 198, 112, 0.90)';
  ctx.fillRect(34, 94, 444, 2);
  ctx.textBaseline = 'middle';
  ctx.textAlign = 'left';
  ctx.font = 'bold 54px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
  ctx.fillStyle = '#ffd58a';
  const countText = `${Math.max(0, Math.round(0))} / ${Math.max(0, Math.round(0))}`;
  ctx.fillText(countText, 34, 58);
  ctx.textAlign = 'right';
  ctx.fillStyle = '#c9f7ff';
  ctx.fillText('0%', 478, 58);
  ctx.textAlign = 'left';
  ctx.font = 'bold 30px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
  ctx.fillStyle = '#8fe8ff';
  ctx.fillText('NEXT', 34, 132);
  ctx.fillStyle = '#f5e8cf';
  ctx.fillText('—', 126, 132);
  return { canvas, ctx };
}

function drawLabel(canvas, ctx, goal) {
  const pct = goal.total > 0 ? Math.round(clamp(goal.done / goal.total, 0, 1) * 100) : 0;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  roundRect(ctx, 8, 8, 496, 164, 24);
  ctx.fillStyle = 'rgba(9, 8, 6, 0.80)';
  ctx.fill();
  ctx.lineWidth = 4;
  ctx.strokeStyle = 'rgba(255, 198, 112, 0.72)';
  ctx.stroke();
  ctx.fillStyle = 'rgba(255, 198, 112, 0.90)';
  ctx.fillRect(34, 94, 444, 2);
  ctx.textBaseline = 'middle';
  ctx.textAlign = 'left';
  ctx.font = 'bold 54px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
  ctx.fillStyle = '#ffd58a';
  ctx.fillText(`${Math.round(goal.done)} / ${Math.round(goal.total)}`, 34, 58);
  ctx.textAlign = 'right';
  ctx.fillStyle = '#c9f7ff';
  ctx.fillText(`${pct}%`, 478, 58);
  ctx.textAlign = 'left';
  ctx.font = 'bold 30px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
  ctx.fillStyle = '#8fe8ff';
  ctx.fillText('NEXT', 34, 132);
  ctx.font = 'bold 31px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
  ctx.fillStyle = '#f5e8cf';
  ctx.fillText(fitText(ctx, goal.next, 346), 126, 132);
}

function disposeMaterial(material) {
  if (!material) return;
  if (material.map) material.map.dispose();
  material.dispose();
}

/**
 * Add the Plan monument to a three.js r186 scene.
 * Returns { setData, update, dispose, setMotion, invalidate, getStats }.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') {
    throw new TypeError('addPiece: scene with add() is required');
  }
  if (!camera) {
    throw new TypeError('addPiece: camera is required');
  }
  const options = opts && typeof opts === 'object' ? opts : {};
  const lat = Number.isFinite(Number(options.lat)) ? Number(options.lat) : 0;
  const lon = Number.isFinite(Number(options.lon)) ? Number(options.lon) : 0;
  const planetRadius = Number.isFinite(Number(options.planetRadius)) && Number(options.planetRadius) > 0
    ? Number(options.planetRadius)
    : 1;
  const scale = Number.isFinite(Number(options.scale)) && Number(options.scale) > 0
    ? Number(options.scale)
    : MONUMENT_SCALE;
  const roll = Number.isFinite(Number(options.roll)) ? Number(options.roll) : 0;

  const state = {
    destroyed: false,
    lite: Boolean(options.lite),
    lat,
    lon,
    planetRadius,
    scale,
    data: normalizeGoal({ done: 0, total: 0, next: '—' }),
    target: { share: 0, litCount: 0, nextIndex: 0, complete: false },
    currentShare: 0,
    currentLit: 0,
    currentNextIndex: 0,
    currentComplete: false,
    animating: false,
    animTime: 0,
    animDuration: 0.85,
    fromShare: 0,
    toShare: 0,
    fromLit: 0,
    toLit: 0,
    motion: false,
    time: 0,
    pulse: 1.0,
    visualSignature: -1,
  };

  const root = new THREE.Group();
  root.name = 'l18-plan-monument';
  const normal = latLonToUnit(lat, lon);
  root.position.copy(normal).multiplyScalar(planetRadius);
  const align = new THREE.Quaternion();
  const up = new THREE.Vector3(0, 1, 0);
  if (normal.dot(up) < -0.999999) align.setFromAxisAngle(new THREE.Vector3(1, 0, 0), Math.PI);
  else if (normal.dot(up) > 0.999999) align.identity();
  else align.setFromUnitVectors(up, normal);
  if (roll !== 0) align.multiply(new THREE.Quaternion().setFromAxisAngle(up, roll));
  root.quaternion.copy(align);
  root.scale.setScalar(scale);

  // Base plinth: one lathed stepped disc.
  const baseProfile = [
    new THREE.Vector2(0.000, 0.000),
    new THREE.Vector2(0.047, 0.000),
    new THREE.Vector2(0.047, 0.0032),
    new THREE.Vector2(0.0455, 0.0042),
    new THREE.Vector2(0.0435, 0.0042),
    new THREE.Vector2(0.0435, 0.0084),
    new THREE.Vector2(0.0425, 0.0092),
    new THREE.Vector2(0.000, 0.0092),
  ];
  const baseGeo = new THREE.LatheGeometry(baseProfile, 28);
  const baseMat = makeStoneMaterial({
    base: [0.34, 0.26, 0.16],
    accent: [1.15, 1.02, 0.82],
    rim: [1.0, 0.68, 0.32],
    bands: 250,
  });
  const baseMesh = new THREE.Mesh(baseGeo, baseMat);
  baseMesh.name = 'plan-base';
  root.add(baseMesh);

  // Central obelisk: lathed, non-indexed for a faceted stone silhouette.
  const columnProfile = [
    new THREE.Vector2(0.000, 0.0075),
    new THREE.Vector2(0.0140, 0.0075),
    new THREE.Vector2(0.0125, 0.014),
    new THREE.Vector2(0.0110, 0.030),
    new THREE.Vector2(0.0095, 0.046),
    new THREE.Vector2(0.0080, 0.062),
    new THREE.Vector2(0.0062, 0.074),
    new THREE.Vector2(0.0040, 0.080),
    new THREE.Vector2(0.000, 0.082),
  ];
  let columnGeo = new THREE.LatheGeometry(columnProfile, 10);
  columnGeo = columnGeo.toNonIndexed();
  columnGeo.computeVertexNormals();
  const columnMat = makeStoneMaterial({
    base: [0.31, 0.23, 0.145],
    accent: [1.12, 1.0, 0.80],
    rim: [1.0, 0.72, 0.36],
    bands: 70,
  });
  const columnMesh = new THREE.Mesh(columnGeo, columnMat);
  columnMesh.name = 'plan-obelisk';
  root.add(columnMesh);

  // Spiral steps: one InstancedMesh, per-instance tint/glow attributes.
  const stepGeo = new THREE.BoxGeometry(1, STEP_HEIGHT, 1);
  const stepTints = new THREE.InstancedBufferAttribute(new Float32Array(STEP_COUNT * 3), 3);
  const stepGlows = new THREE.InstancedBufferAttribute(new Float32Array(STEP_COUNT), 1);
  stepGeo.setAttribute('aTint', stepTints);
  stepGeo.setAttribute('aGlow', stepGlows);
  const stepMat = makeStepMaterial();
  const steps = new THREE.InstancedMesh(stepGeo, stepMat, STEP_COUNT);
  steps.name = 'plan-steps';
  steps.instanceMatrix.setUsage(THREE.StaticDrawUsage);
  const dummy = new THREE.Object3D();
  for (let i = 0; i < STEP_COUNT; i++) {
    const s = spiralStep(i);
    dummy.position.set(Math.cos(s.theta) * s.radius, s.y, Math.sin(s.theta) * s.radius);
    dummy.rotation.set(0, Math.PI / 2 - s.theta, 0);
    dummy.scale.set(s.width, 1, s.depth);
    dummy.updateMatrix();
    steps.setMatrixAt(i, dummy.matrix);
  }
  steps.instanceMatrix.needsUpdate = true;
  root.add(steps);

  // Base ticks around the shoulder: 40 small markers matching the step states.
  const tickGeo = new THREE.BoxGeometry(1, 1, 1);
  const tickMat = new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false });
  const ticks = new THREE.InstancedMesh(tickGeo, tickMat, STEP_COUNT);
  ticks.name = 'plan-ticks';
  ticks.instanceMatrix.setUsage(THREE.StaticDrawUsage);
  const tickColorUnlit = new THREE.Color(0x4a3824);
  const tickColorLit = new THREE.Color(0xffc56a);
  const tickColorNext = new THREE.Color(0xbff4ff);
  for (let i = 0; i < STEP_COUNT; i++) {
    const theta = (Math.PI * 2 * i) / STEP_COUNT;
    dummy.position.set(Math.cos(theta) * 0.0444, 0.0048, Math.sin(theta) * 0.0444);
    dummy.rotation.set(0, Math.PI / 2 - theta, 0);
    dummy.scale.set(0.0018, 0.0012, 0.0028);
    dummy.updateMatrix();
    ticks.setMatrixAt(i, dummy.matrix);
    ticks.setColorAt(i, tickColorUnlit);
  }
  ticks.instanceMatrix.needsUpdate = true;
  if (ticks.instanceColor) ticks.instanceColor.needsUpdate = true;
  root.add(ticks);

  // Progress ring laid on the top of the plinth.
  const ringGeo = new THREE.RingGeometry(0.0398, 0.0422, 64, 1);
  const ringMat = makeRingMaterial();
  const ringMesh = new THREE.Mesh(ringGeo, ringMat);
  ringMesh.name = 'plan-progress-ring';
  ringMesh.rotation.x = -Math.PI / 2;
  ringMesh.position.y = 0.00935;
  root.add(ringMesh);

  // Crown crystal at the top of the obelisk.
  const crownGeo = new THREE.OctahedronGeometry(0.0068, 0);
  const crownMat = makeCrystalMaterial();
  const crownMesh = new THREE.Mesh(crownGeo, crownMat);
  crownMesh.name = 'plan-crown';
  crownMesh.position.y = 0.086;
  crownMesh.scale.set(1, 1.7, 1);
  root.add(crownMesh);

  // Glowing halo that sits on the next step (or the crown when complete).
  const haloTex = makeRadialTexture();
  const haloMat = new THREE.SpriteMaterial({
    map: haloTex,
    color: 0xc9f7ff,
    transparent: true,
    blending: THREE.AdditiveBlending,
    depthWrite: false,
    depthTest: true,
  });
  const halo = new THREE.Sprite(haloMat);
  halo.name = 'plan-next-halo';
  halo.scale.setScalar(0.032);
  root.add(halo);

  // Floating plaque: canvas text for done/total, percent and next words.
  const label = makeLabelCanvas();
  const labelTex = new THREE.CanvasTexture(label.canvas);
  labelTex.colorSpace = THREE.SRGBColorSpace;
  labelTex.minFilter = THREE.LinearFilter;
  labelTex.magFilter = THREE.LinearFilter;
  labelTex.generateMipmaps = false;
  const labelMat = new THREE.SpriteMaterial({
    map: labelTex,
    transparent: true,
    depthTest: false,
    depthWrite: false,
    toneMapped: false,
  });
  const labelSprite = new THREE.Sprite(labelMat);
  labelSprite.name = 'plan-plaque';
  labelSprite.position.set(0, 0.108, 0);
  labelSprite.scale.set(0.078, 0.0274, 1);
  root.add(labelSprite);

  scene.add(root);

  function nextIndexFor(litCount) {
    return litCount < STEP_COUNT ? litCount : -1;
  }

  function applyVisual(share, litCount, nextIndex, complete, pulse) {
    const sig = litCount * 1000 + (nextIndex + 1) * 2 + (complete ? 1 : 0);
    if (sig !== state.visualSignature) {
      state.visualSignature = sig;
      for (let i = 0; i < STEP_COUNT; i++) {
        let tint = UNLIT_BRONZE;
        let glow = 0;
        if (i === nextIndex) {
          tint = NEXT_CYAN;
          glow = 0.95;
        } else if (i < litCount) {
          tint = WARM_GOLD;
          glow = 0.36;
        }
        stepTints.setXYZ(i, tint[0], tint[1], tint[2]);
        stepGlows.setX(i, glow);
      }
      stepTints.needsUpdate = true;
      stepGlows.needsUpdate = true;
      for (let i = 0; i < STEP_COUNT; i++) {
        if (i === nextIndex) ticks.setColorAt(i, tickColorNext);
        else if (i < litCount) ticks.setColorAt(i, tickColorLit);
        else ticks.setColorAt(i, tickColorUnlit);
      }
      if (ticks.instanceColor) ticks.instanceColor.needsUpdate = true;
      if (complete) {
        crownMat.uniforms.uColor.value.set(0.72, 0.95, 1.0);
        crownMat.uniforms.uGlow.value = 1.15;
      } else {
        crownMat.uniforms.uColor.value.set(1.0, 0.76, 0.38);
        crownMat.uniforms.uGlow.value = 0.55;
      }
    }
    ringMat.uniforms.uProgress.value = share;
    if (nextIndex >= 0) {
      const s = spiralStep(nextIndex);
      const r = s.radius + s.depth * 0.55;
      halo.position.set(Math.cos(s.theta) * r, s.y + 0.0045, Math.sin(s.theta) * r);
      haloMat.color.setHex(0xc9f7ff);
    } else {
      halo.position.set(0, 0.091, 0);
      haloMat.color.setHex(0xbff4ff);
    }
    applyPulse(pulse);
  }

  function applyPulse(pulse) {
    state.pulse = pulse;
    stepMat.uniforms.uPulse.value = pulse;
    crownMat.uniforms.uPulse.value = pulse;
    const baseScale = state.currentComplete ? 0.026 : 0.032;
    halo.scale.setScalar(baseScale * (0.94 + 0.08 * pulse));
    haloMat.opacity = clamp(0.78 + 0.22 * (pulse - 0.8), 0, 1);
  }

  function setLabel(goal) {
    drawLabel(label.canvas, label.ctx, goal);
    labelTex.needsUpdate = true;
  }

  function setData(data) {
    if (state.destroyed) return false;
    const goal = normalizeGoal(data);
    const targetStates = stepStates(goal.done, goal.total);
    const same = goal.done === state.data.done
      && goal.total === state.data.total
      && goal.next === state.data.next;
    state.data = goal;
    state.target = targetStates;
    setLabel(goal);
    if (same) {
      return false;
    }
    state.fromShare = state.currentShare;
    state.fromLit = state.currentLit;
    state.toShare = targetStates.share;
    state.toLit = targetStates.litCount;
    state.animTime = 0;
    state.animating = true;
    applyVisual(state.currentShare, state.currentLit, state.currentNextIndex, state.currentComplete, state.pulse);
    if (typeof options.onInvalidate === 'function') options.onInvalidate();
    return true;
  }

  function update(dt) {
    if (state.destroyed) return false;
    const d = Number.isFinite(Number(dt)) && Number(dt) > 0 ? Math.min(0.1, Number(dt)) : 0;
    let moving = false;
    if (state.animating) {
      state.animTime += d;
      const t = clamp(state.animTime / state.animDuration, 0, 1);
      const e = smoothstep(t);
      const share = lerp(state.fromShare, state.toShare, e);
      const litFloat = lerp(state.fromLit, state.toLit, e);
      if (t >= 1) {
        state.animating = false;
        state.currentShare = state.toShare;
        state.currentLit = state.toLit;
        state.currentNextIndex = nextIndexFor(state.toLit);
        state.currentComplete = state.currentLit >= STEP_COUNT;
        applyVisual(state.currentShare, state.currentLit, state.currentNextIndex, state.currentComplete, state.pulse);
        moving = false;
      } else {
        const litCount = clamp(Math.floor(litFloat + 1e-6), 0, STEP_COUNT);
        state.currentShare = share;
        state.currentLit = litCount;
        state.currentNextIndex = nextIndexFor(litCount);
        state.currentComplete = litCount >= STEP_COUNT;
        applyVisual(state.currentShare, state.currentLit, state.currentNextIndex, state.currentComplete, state.pulse);
        moving = true;
      }
    }
    if (state.motion) {
      state.time += d;
      const pulse = 1.0 + 0.26 * Math.sin(state.time * 3.6);
      applyPulse(pulse);
      moving = true;
    } else if (!state.animating && state.pulse !== 1.0) {
      applyPulse(1.0);
    }
    return moving;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    state.time = 0;
    if (!state.motion) applyPulse(1.0);
    if (typeof options.onInvalidate === 'function') options.onInvalidate();
    return state.motion;
  }

  function invalidate() {
    if (typeof options.onInvalidate === 'function') options.onInvalidate();
  }

  function countTriangles() {
    let total = 0;
    root.traverse((obj) => {
      if (obj.isMesh && obj.geometry) {
        const g = obj.geometry;
        const count = g.index ? g.index.count : g.attributes.position.count;
        const base = Math.floor(count / 3);
        total += obj.isInstancedMesh ? base * obj.count : base;
      } else if (obj.isSprite) {
        total += 2;
      }
    });
    return total;
  }

  function countDrawCalls() {
    let calls = 0;
    root.traverse((obj) => {
      if (obj.visible && (obj.isMesh || obj.isSprite)) calls++;
    });
    return calls;
  }

  function getStats() {
    return {
      done: state.data.done,
      total: state.data.total,
      next: state.data.next,
      share: state.currentShare,
      litCount: state.currentLit,
      nextIndex: state.currentNextIndex,
      complete: state.currentComplete,
      stepCount: STEP_COUNT,
      triangles: countTriangles(),
      drawCalls: countDrawCalls(),
      motion: state.motion,
      animating: state.animating,
      transitionLeft: state.animating ? Math.max(0, state.animDuration - state.animTime) : 0,
      moving: state.motion || state.animating,
      time: state.time,
      lite: state.lite,
      destroyed: state.destroyed,
      scale: state.scale,
      lat: state.lat,
      lon: state.lon,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    scene.remove(root);
    root.traverse((obj) => {
      if (obj.geometry) obj.geometry.dispose();
      if (Array.isArray(obj.material)) obj.material.forEach(disposeMaterial);
      else if (obj.material) disposeMaterial(obj.material);
    });
    root.clear();
    if (typeof options.onInvalidate === 'function') options.onInvalidate();
  }

  // Initial visual (empty goal) before the host's first setData.
  setLabel(state.data);
  applyVisual(0, 0, 0, false, 1.0);

  return { setData, update, dispose, setMotion, invalidate, getStats };
}
