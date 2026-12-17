// L15 — the Vault hologram (three.js r186, WebGL2, no external assets).
// A code-built vault building sits on a unit-radius planet at opts { lat, lon, scale }.
// Above its roof floats an additive hologram: a candle chart of up to 96 SYNTHETIC candles
// { o, h, l, c } plus a gain line whose end height and colour show gainPct, and a live canvas
// readout of both numbers. No real prices, no fund figures, no network, no global state.
// update(dt) returns true only while the reveal settle or opted-in motion runs, so the host
// render loop can stop drawing (0 frames at rest).

import * as THREE from 'three';

export const MAX_CANDLES = 96;
export const DEFAULT_SCALE = 0.085;
export const MIN_SCALE = 0.05;
export const MAX_SCALE = 0.12;

const REVEAL_TIME = 0.85;
const CHART_W = 0.82;
const CHART_H = 0.32;
const PLOT_Y = -0.025;
const HOLO_Y = 0.94;
const HOLO_PANEL_W = 0.94;
const HOLO_PANEL_H = 0.50;
const BODY_COLOR_UP = '#3ed492';
const BODY_COLOR_DOWN = '#e64f70';
const WICK_COLOR = '#8fdcff';
export const GAIN_COLOR_UP = '#8dffc9';
export const GAIN_COLOR_DOWN = '#ff7a8e';
export const GAIN_COLOR_FLAT = '#c8f4ff';

/** Clamp latitude to [-90, 90] and wrap longitude to [-180, 180); non-numbers become 0. */
export function parseLatLon(lat, lon) {
  const la = Number(lat);
  const lo = Number(lon);
  const latClamped = Number.isFinite(la) ? Math.max(-90, Math.min(90, la)) : 0;
  let lonWrapped = Number.isFinite(lo) ? ((((lo + 180) % 360) + 360) % 360) - 180 : 0;
  if (Object.is(lonWrapped, -180) && lo > 0) lonWrapped = 180;
  return { lat: latClamped, lon: lonWrapped };
}

/** Unit vector for a lat/lon in degrees: lat = asin(y), lon = atan2(z, x). */
export function latLonToUnit(lat, lon) {
  const { lat: la, lon: lo } = parseLatLon(lat, lon);
  const latR = (la * Math.PI) / 180;
  const lonR = (lo * Math.PI) / 180;
  const cl = Math.cos(latR);
  return new THREE.Vector3(cl * Math.cos(lonR), Math.sin(latR), cl * Math.sin(lonR));
}

/**
 * Validate { candles: [{o,h,l,c}], gainPct }.
 * Non-object candle rows are ignored; object rows with any non-finite o/h/l/c are dropped.
 * At most the newest 96 valid candles are kept (overflow counted in truncated). h/l are
 * widened to include o/c when the source row is inconsistent. gainPct falls back to 0.
 */
export function validateVaultData(data) {
  const out = {
    candles: [], gainPct: 0, accepted: 0, dropped: 0, ignored: 0, truncated: 0, raw: 0,
  };
  if (!data || typeof data !== 'object' || Array.isArray(data)) return out;
  const rawCandles = Array.isArray(data.candles) ? data.candles : [];
  out.raw = rawCandles.length;
  const valid = [];
  for (const row of rawCandles) {
    if (!row || typeof row !== 'object' || Array.isArray(row)) {
      out.ignored++;
      continue;
    }
    const { o, h, l, c } = row;
    const ok = [o, h, l, c].every((v) => typeof v === 'number' && Number.isFinite(v));
    if (!ok) {
      out.dropped++;
      continue;
    }
    const high = Math.max(h, o, c);
    const low = Math.min(l, o, c);
    valid.push({ o, h: high, l: low, c });
  }
  if (valid.length > MAX_CANDLES) {
    out.truncated = valid.length - MAX_CANDLES;
    out.candles = valid.slice(valid.length - MAX_CANDLES);
  } else {
    out.candles = valid;
  }
  out.accepted = out.candles.length;
  out.gainPct = typeof data.gainPct === 'number' && Number.isFinite(data.gainPct) ? data.gainPct : 0;
  return out;
}

/**
 * Pure chart layout in chart-plane units.
 * Candles map their h/l range into the chart height; bodies and wicks sit on evenly spaced
 * x slots. The gain line follows the closes' relative shape from 0 and ends at gainPct on a
 * symmetric auto-scaled axis (positive = up, negative = down).
 */
export function computeChartLayout(candles, gainPct, chartW = CHART_W, chartH = CHART_H) {
  const list = Array.isArray(candles) ? candles : [];
  const gain = Number.isFinite(gainPct) ? gainPct : 0;
  const bodies = [];
  const wicks = [];
  const gainPoints = [];
  const n = list.length;
  const halfW = chartW / 2;
  if (n > 0) {
    let lo = Infinity;
    let hi = -Infinity;
    for (const c of list) {
      if (c.l < lo) lo = c.l;
      if (c.h > hi) hi = c.h;
    }
    if (!Number.isFinite(lo) || !Number.isFinite(hi) || !(hi > lo)) {
      const mid = Number.isFinite(lo) && Number.isFinite(hi) ? (lo + hi) / 2 : 0;
      lo = mid - 1;
      hi = mid + 1;
    }
    const span = hi - lo;
    const pad = span * 0.08;
    const pLo = lo - pad;
    const pHi = hi + pad;
    const pMid = (pLo + pHi) / 2;
    const pRange = pHi - pLo;
    const mapY = (v) => ((v - pMid) / pRange) * chartH;
    const slot = chartW / n;
    const bodyW = Math.max(slot * 0.58, 0.0001);
    const wickW = Math.max(slot * 0.11, 0.00005);
    for (let i = 0; i < n; i++) {
      const c = list[i];
      const x = -halfW + (i + 0.5) * slot;
      const yo = mapY(c.o);
      const yc = mapY(c.c);
      const yh = mapY(c.h);
      const yl = mapY(c.l);
      bodies.push({
        x,
        y: (yo + yc) / 2,
        w: bodyW,
        h: Math.max(Math.abs(yc - yo), chartH * 0.008),
        up: c.c >= c.o,
      });
      wicks.push({
        x,
        y: (yh + yl) / 2,
        w: wickW,
        h: Math.max(yh - yl, chartH * 0.012),
      });
    }
    const gainMax = Math.max(Math.abs(gain), 1) * 1.18;
    const mapGain = (v) => (v / gainMax) * (chartH / 2);
    if (n === 1) {
      gainPoints.push({ x: -halfW, y: 0 }, { x: halfW, y: mapGain(gain) });
    } else {
      const base = list[0].c;
      const denom = Math.abs(base) > 1e-9 ? base : 1;
      const shape = list.map((c) => (c.c - base) / denom);
      const last = shape[n - 1];
      const useShape = Math.abs(last) > 1e-6;
      for (let i = 0; i < n; i++) {
        const frac = i / (n - 1);
        const k = useShape ? shape[i] / last : frac;
        gainPoints.push({ x: -halfW + frac * chartW, y: mapGain(gain * k) });
      }
    }
  }
  const gainColor = gain > 1e-9 ? GAIN_COLOR_UP : gain < -1e-9 ? GAIN_COLOR_DOWN : GAIN_COLOR_FLAT;
  return { width: chartW, height: chartH, bodies, wicks, gainPoints, gainColor };
}

/**
 * Minimal render-on-demand loop. A frame is scheduled only by invalidate() or when the
 * previous render returned true; nothing is scheduled while hidden/off-screen. renderOnce
 * draws synchronously (used for the initial frame and the moving benchmark).
 */
export function createOnDemandLoop(opts = {}) {
  const render = opts.render;
  if (typeof render !== 'function') throw new TypeError('render must be a function');
  const requestFrame = typeof opts.requestFrame === 'function'
    ? opts.requestFrame
    : (cb) => globalThis.requestAnimationFrame(cb);
  const cancelFrame = typeof opts.cancelFrame === 'function'
    ? opts.cancelFrame
    : (id) => globalThis.cancelAnimationFrame(id);
  const isHidden = typeof opts.isHidden === 'function' ? opts.isHidden : () => false;
  const isOnScreen = typeof opts.isOnScreen === 'function' ? opts.isOnScreen : () => true;

  let destroyed = false;
  let pending = false;
  let pendingId = null;
  let dirty = false;
  let lastTime = null;
  let framesRendered = 0;

  function blocked() {
    return isHidden() || !isOnScreen();
  }

  function schedule() {
    if (destroyed || pending || blocked()) return false;
    pending = true;
    pendingId = requestFrame(tick);
    return true;
  }

  function tick(now) {
    pending = false;
    pendingId = null;
    if (destroyed) return;
    if (blocked()) {
      dirty = false;
      lastTime = null;
      return;
    }
    const dtMs = lastTime === null ? 0 : Math.min(Math.max(now - lastTime, 0), 100);
    lastTime = now;
    dirty = false;
    let moving = false;
    try {
      moving = render({ dt: dtMs / 1000, ms: dtMs, now, frame: framesRendered });
    } catch (err) {
      lastTime = null;
      throw err;
    }
    framesRendered++;
    if (destroyed) return;
    if (moving === true) {
      schedule();
    } else {
      lastTime = null;
    }
  }

  function invalidate() {
    if (destroyed) return false;
    dirty = true;
    return schedule();
  }

  function cancelPending() {
    if (pendingId !== null) {
      try { cancelFrame(pendingId); } catch { /* ignore */ }
    }
    pending = false;
    pendingId = null;
  }

  function renderOnce(dt = 0) {
    if (destroyed) return false;
    dirty = false;
    cancelPending();
    lastTime = null;
    const step = Number.isFinite(dt) ? dt : 0;
    const moving = render({ dt: step, ms: step * 1000, now: 0, frame: framesRendered });
    framesRendered++;
    return moving === true;
  }

  function destroy() {
    destroyed = true;
    cancelPending();
    dirty = false;
    lastTime = null;
  }

  function stats() {
    return { pending, dirty, destroyed, framesRendered };
  }

  return {
    invalidate,
    renderOnce,
    cancelPending,
    destroy,
    stats,
    get framesRendered() { return framesRendered; },
  };
}

export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') throw new TypeError('scene with add() is required');
  const onInvalidate = typeof opts.onInvalidate === 'function' ? opts.onInvalidate : () => {};
  const { lat, lon } = parseLatLon(opts.lat, opts.lon);
  const rawScale = Number(opts.scale);
  const scale = Number.isFinite(rawScale)
    ? Math.max(MIN_SCALE, Math.min(MAX_SCALE, rawScale))
    : DEFAULT_SCALE;
  const normal = latLonToUnit(lat, lon);

  const geos = [];
  const mats = [];
  const trackGeo = (g) => { geos.push(g); return g; };
  const trackMat = (m) => { mats.push(m); return m; };

  // --- orientation: local +Y = outward normal, local +Z = tangent toward the camera --------
  const up = normal.clone();
  let forward = null;
  if (camera && camera.position) {
    const toCam = camera.position.clone().sub(normal);
    const tangent = toCam.sub(normal.clone().multiplyScalar(toCam.dot(normal)));
    if (tangent.lengthSq() > 1e-8) forward = tangent.normalize();
  }
  if (!forward) {
    const lonR = (lon * Math.PI) / 180;
    forward = new THREE.Vector3(-Math.sin(lonR), 0, Math.cos(lonR));
    forward.sub(normal.clone().multiplyScalar(forward.dot(normal)));
    if (forward.lengthSq() < 1e-8) forward = new THREE.Vector3(1, 0, 0);
    forward.normalize();
  }
  const right = new THREE.Vector3().crossVectors(up, forward).normalize();
  const basis = new THREE.Matrix4().makeBasis(right, up, forward);
  const orientation = new THREE.Quaternion().setFromRotationMatrix(basis);

  const root = new THREE.Group();
  root.name = 'vault-hologram';
  root.position.copy(normal).multiplyScalar(0.999);
  root.quaternion.copy(orientation);
  root.scale.setScalar(scale);
  scene.add(root);

  // --- materials (vault is lit by the host scene's warm key light; hologram is unlit) ------
  const matPlinth = trackMat(new THREE.MeshStandardMaterial({
    color: 0x3a3028, metalness: 0.32, roughness: 0.82,
  }));
  const matBody = trackMat(new THREE.MeshStandardMaterial({
    color: 0x2c2b33, metalness: 0.72, roughness: 0.42,
  }));
  const matRoof = trackMat(new THREE.MeshStandardMaterial({
    color: 0x35323a, metalness: 0.7, roughness: 0.4,
  }));
  const matGold = trackMat(new THREE.MeshStandardMaterial({
    color: 0xd9a24a, metalness: 0.9, roughness: 0.26, emissive: 0x2a1a05, emissiveIntensity: 0.35,
  }));
  const matGoldDark = trackMat(new THREE.MeshStandardMaterial({
    color: 0x8a5f2a, metalness: 0.85, roughness: 0.35, emissive: 0x120b02, emissiveIntensity: 0.2,
  }));
  const matDoorDisc = trackMat(new THREE.MeshStandardMaterial({
    color: 0x4a3a24, metalness: 0.86, roughness: 0.36,
  }));
  const matEmissiveCyan = trackMat(new THREE.MeshBasicMaterial({
    color: 0x8ff6ff, toneMapped: false,
  }));
  const matEmissiveGold = trackMat(new THREE.MeshBasicMaterial({
    color: 0xffd98a, toneMapped: false,
  }));

  const boxGeo = trackGeo(new THREE.BoxGeometry(1, 1, 1));
  const addMesh = (name, geo, mat, x, y, z, rx = 0, ry = 0, rz = 0) => {
    const m = new THREE.Mesh(geo, mat);
    m.name = name;
    m.position.set(x, y, z);
    m.rotation.set(rx, ry, rz);
    root.add(m);
    return m;
  };

  // --- vault building (all code-built, unit footprint ~0.92 before group scale) ------------
  addMesh('vault-plinth', trackGeo(new THREE.CylinderGeometry(0.46, 0.48, 0.05, 10)),
    matPlinth, 0, 0.025, 0);
  addMesh('vault-base-ring', trackGeo(new THREE.TorusGeometry(0.452, 0.011, 8, 40)),
    matGold, 0, 0.052, 0, Math.PI / 2, 0, 0);

  addMesh('vault-body', trackGeo(new THREE.BoxGeometry(0.62, 0.30, 0.42)),
    matBody, 0, 0.20, 0);
  addMesh('vault-cornice', trackGeo(new THREE.BoxGeometry(0.70, 0.045, 0.48)),
    matGoldDark, 0, 0.365, 0);
  addMesh('vault-trim', trackGeo(new THREE.BoxGeometry(0.72, 0.014, 0.50)),
    matGold, 0, 0.392, 0);
  addMesh('vault-roof-1', trackGeo(new THREE.BoxGeometry(0.50, 0.05, 0.34)),
    matRoof, 0, 0.4125, 0);
  addMesh('vault-roof-2', trackGeo(new THREE.BoxGeometry(0.34, 0.045, 0.24)),
    matRoof, 0, 0.46, 0);

  // portal frame on the camera-facing (+Z) face
  addMesh('portal-left', trackGeo(new THREE.BoxGeometry(0.045, 0.28, 0.05)),
    matGoldDark, -0.135, 0.20, 0.222);
  addMesh('portal-right', trackGeo(new THREE.BoxGeometry(0.045, 0.28, 0.05)),
    matGoldDark, 0.135, 0.20, 0.222);
  addMesh('portal-top', trackGeo(new THREE.BoxGeometry(0.315, 0.042, 0.05)),
    matGoldDark, 0, 0.332, 0.222);

  // circular brass vault door with outer ring, inner ring, hub, instanced spokes and seam
  addMesh('vault-door', trackGeo(new THREE.CylinderGeometry(0.105, 0.105, 0.028, 28)),
    matDoorDisc, 0, 0.20, 0.236, Math.PI / 2, 0, 0);
  addMesh('vault-door-ring', trackGeo(new THREE.TorusGeometry(0.108, 0.015, 10, 32)),
    matGold, 0, 0.20, 0.252);
  addMesh('vault-door-inner', trackGeo(new THREE.TorusGeometry(0.07, 0.006, 8, 28)),
    matGold, 0, 0.20, 0.256);
  addMesh('vault-door-hub', trackGeo(new THREE.CylinderGeometry(0.032, 0.036, 0.04, 16)),
    matGold, 0, 0.20, 0.262, Math.PI / 2, 0, 0);
  addMesh('vault-door-seam', trackGeo(new THREE.TorusGeometry(0.056, 0.0045, 6, 28)),
    matEmissiveCyan, 0, 0.20, 0.257);

  const spokes = new THREE.InstancedMesh(boxGeo, matGold, 6);
  spokes.name = 'vault-door-spokes';
  spokes.frustumCulled = false;
  const dummy = new THREE.Object3D();
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * Math.PI * 2;
    dummy.position.set(-Math.sin(a) * 0.062, 0.20 + Math.cos(a) * 0.062, 0.258);
    dummy.rotation.set(0, 0, a);
    dummy.scale.set(0.015, 0.082, 0.012);
    dummy.updateMatrix();
    spokes.setMatrixAt(i, dummy.matrix);
  }
  spokes.instanceMatrix.needsUpdate = true;
  root.add(spokes);

  // front steps on the plinth
  addMesh('vault-step-1', boxGeo, matPlinth, 0, 0.065, 0.262).scale.set(0.26, 0.03, 0.07);
  addMesh('vault-step-2', boxGeo, matPlinth, 0, 0.06, 0.325).scale.set(0.32, 0.02, 0.09);

  // four corner pilasters + gold caps (instanced), two glowing front seams
  const pilasters = new THREE.InstancedMesh(boxGeo, matGoldDark, 4);
  pilasters.name = 'vault-pilasters';
  pilasters.frustumCulled = false;
  const caps = new THREE.InstancedMesh(boxGeo, matGold, 4);
  caps.name = 'vault-pilaster-caps';
  caps.frustumCulled = false;
  const corners = [
    [-0.318, -0.218], [0.318, -0.218], [-0.318, 0.218], [0.318, 0.218],
  ];
  corners.forEach(([x, z], i) => {
    dummy.rotation.set(0, 0, 0);
    dummy.position.set(x, 0.21, z);
    dummy.scale.set(0.045, 0.33, 0.05);
    dummy.updateMatrix();
    pilasters.setMatrixAt(i, dummy.matrix);
    dummy.position.set(x, 0.345, z);
    dummy.scale.set(0.058, 0.03, 0.064);
    dummy.updateMatrix();
    caps.setMatrixAt(i, dummy.matrix);
  });
  pilasters.instanceMatrix.needsUpdate = true;
  caps.instanceMatrix.needsUpdate = true;
  root.add(pilasters, caps);

  for (const sx of [-1, 1]) {
    const seam = addMesh(`vault-seam-${sx > 0 ? 'r' : 'l'}`, boxGeo, matEmissiveGold,
      sx * 0.24, 0.22, 0.224);
    seam.scale.set(0.012, 0.17, 0.012);
  }

  // roof projector: pedestal, gold ring, lens
  addMesh('projector-pedestal', trackGeo(new THREE.CylinderGeometry(0.075, 0.10, 0.045, 16)),
    matRoof, 0, 0.505, 0);
  addMesh('projector-ring', trackGeo(new THREE.TorusGeometry(0.085, 0.014, 10, 32)),
    matGold, 0, 0.532, 0, Math.PI / 2, 0, 0);
  addMesh('projector-lens', trackGeo(new THREE.SphereGeometry(0.038, 16, 10)),
    matEmissiveCyan, 0, 0.545, 0);

  // four small gold finials on the cornice corners
  const finials = new THREE.InstancedMesh(trackGeo(new THREE.OctahedronGeometry(0.03, 0)), matGold, 4);
  finials.name = 'vault-finials';
  finials.frustumCulled = false;
  corners.forEach(([x, z], i) => {
    dummy.position.set(x * 0.92, 0.425, z * 0.92);
    dummy.rotation.set(0, Math.PI / 4, 0);
    dummy.scale.setScalar(1);
    dummy.updateMatrix();
    finials.setMatrixAt(i, dummy.matrix);
  });
  finials.instanceMatrix.needsUpdate = true;
  root.add(finials);

  // --- hologram root (bobs/turns only while moving) ---------------------------------------
  const holoRoot = new THREE.Group();
  holoRoot.name = 'holo-root';
  holoRoot.position.set(0, HOLO_Y, 0);
  root.add(holoRoot);

  const chartGroup = new THREE.Group();
  chartGroup.name = 'holo-chart';
  chartGroup.rotation.x = -Math.PI / 2 + 0.22; // tangent plane tilted slightly toward camera
  holoRoot.add(chartGroup);

  // projection beam cone from the lens up to the panel
  const beamGeo = trackGeo(new THREE.CylinderGeometry(0.36, 0.055, 0.36, 24, 1, true));
  const beamMat = trackMat(new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uOpacity: { value: 1 },
      uReveal: { value: 1 },
      uColor: { value: new THREE.Color(0x6fe9ff) },
    },
    vertexShader: /* glsl */ `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform float uOpacity;
      uniform float uReveal;
      uniform vec3 uColor;
      varying vec2 vUv;
      void main() {
        float fade = pow(vUv.y, 0.55) * 0.55 + 0.08;
        float stripes = 0.72 + 0.28 * sin(vUv.y * 34.0 + uTime * 5.0 - vUv.x * 6.28318);
        float a = fade * stripes * uOpacity * uReveal;
        gl_FragColor = vec4(uColor * (0.75 + 0.35 * stripes), clamp(a, 0.0, 1.0));
      }
    `,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    toneMapped: false,
  }));
  const beam = new THREE.Mesh(beamGeo, beamMat);
  beam.name = 'holo-beam';
  beam.position.set(0, 0.74, 0);
  beam.renderOrder = 1;
  root.add(beam);

  // holographic panel shader (grid, moving scanline, sweep band, bright edge)
  const panelMat = trackMat(new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uOpacity: { value: 1 },
      uReveal: { value: 1 },
      uColor: { value: new THREE.Color(0x3fd8f0) },
      uEdge: { value: new THREE.Color(0xa8fbff) },
    },
    vertexShader: /* glsl */ `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform float uOpacity;
      uniform float uReveal;
      uniform vec3 uColor;
      uniform vec3 uEdge;
      varying vec2 vUv;
      void main() {
        float gx = 1.0 - smoothstep(0.0, 0.025, abs(fract(vUv.x * 16.0 + 0.5) - 0.5));
        float gy = 1.0 - smoothstep(0.0, 0.035, abs(fract(vUv.y * 8.0 + 0.5) - 0.5));
        float grid = max(gx, gy) * 0.16;
        float scan = 0.5 + 0.5 * sin(vUv.y * 46.0 + uTime * 4.0);
        float sweep = smoothstep(0.16, 0.0, abs(fract(vUv.y * 0.85 - uTime * 0.18) - 0.5));
        float ex = min(vUv.x, 1.0 - vUv.x);
        float ey = min(vUv.y, 1.0 - vUv.y);
        float edge = smoothstep(0.03, 0.0, min(ex, ey));
        float base = 0.032 + grid + scan * 0.026 + sweep * 0.10;
        vec3 col = uColor * (0.8 + 0.35 * scan) + uEdge * edge * 0.9 + uColor * sweep * 0.9;
        float a = (base + edge * 0.55) * uOpacity * uReveal;
        gl_FragColor = vec4(col, clamp(a, 0.0, 1.0));
      }
    `,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    toneMapped: false,
  }));
  const panel = new THREE.Mesh(trackGeo(new THREE.PlaneGeometry(HOLO_PANEL_W, HOLO_PANEL_H)), panelMat);
  panel.name = 'holo-panel';
  panel.renderOrder = 2;
  chartGroup.add(panel);

  // candles: two InstancedMesh batches (bodies + wicks), budget 96
  const bodiesMat = trackMat(new THREE.MeshBasicMaterial({
    color: 0xffffff, transparent: true, opacity: 0.95, depthWrite: false,
    blending: THREE.AdditiveBlending, toneMapped: false,
  }));
  const wicksMat = trackMat(new THREE.MeshBasicMaterial({
    color: 0xffffff, transparent: true, opacity: 0.85, depthWrite: false,
    blending: THREE.AdditiveBlending, toneMapped: false,
  }));
  const bodies = new THREE.InstancedMesh(boxGeo, bodiesMat, MAX_CANDLES);
  bodies.name = 'holo-candles';
  bodies.count = 0;
  bodies.frustumCulled = false;
  bodies.renderOrder = 5;
  const wicks = new THREE.InstancedMesh(boxGeo, wicksMat, MAX_CANDLES);
  wicks.name = 'holo-wicks';
  wicks.count = 0;
  wicks.frustumCulled = false;
  wicks.renderOrder = 6;
  chartGroup.add(bodies, wicks);
  const upColor = new THREE.Color(BODY_COLOR_UP);
  const downColor = new THREE.Color(BODY_COLOR_DOWN);
  const wickColor = new THREE.Color(WICK_COLOR);

  // zero baseline (thin additive line across the plot)
  const zeroGeo = trackGeo(new THREE.BufferGeometry().setFromPoints([
    new THREE.Vector3(-CHART_W / 2, PLOT_Y, 0.002),
    new THREE.Vector3(CHART_W / 2, PLOT_Y, 0.002),
  ]));
  const zeroMat = trackMat(new THREE.LineBasicMaterial({
    color: 0x7fe6ff, transparent: true, opacity: 0.38, depthWrite: false,
    blending: THREE.AdditiveBlending, toneMapped: false,
  }));
  const zeroLine = new THREE.LineSegments(zeroGeo, zeroMat);
  zeroLine.name = 'gain-zero';
  zeroLine.renderOrder = 3;
  chartGroup.add(zeroLine);

  // gain ribbon (BufferGeometry swapped on setData) + endpoint marker
  const ribbonMat = trackMat(new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uOpacity: { value: 1 },
      uReveal: { value: 1 },
      uColor: { value: new THREE.Color(GAIN_COLOR_UP) },
    },
    vertexShader: /* glsl */ `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform float uOpacity;
      uniform float uReveal;
      uniform vec3 uColor;
      varying vec2 vUv;
      void main() {
        float across = abs(vUv.y * 2.0 - 1.0);
        float core = pow(1.0 - across, 1.6);
        float pulse = 0.82 + 0.18 * sin(vUv.x * 16.0 - uTime * 5.0);
        float a = (0.32 + 0.68 * core) * pulse * uOpacity * uReveal;
        gl_FragColor = vec4(uColor * (0.85 + 0.75 * core), clamp(a, 0.0, 1.0));
      }
    `,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    toneMapped: false,
  }));
  let ribbonGeo = trackGeo(new THREE.BufferGeometry());
  const gainRibbon = new THREE.Mesh(ribbonGeo, ribbonMat);
  gainRibbon.name = 'gain-line';
  gainRibbon.renderOrder = 4;
  gainRibbon.visible = false;
  chartGroup.add(gainRibbon);
  const markerMat = trackMat(new THREE.MeshBasicMaterial({
    color: 0xffffff, transparent: true, opacity: 0.95, depthWrite: false,
    blending: THREE.AdditiveBlending, toneMapped: false,
  }));
  const gainMarker = new THREE.Mesh(trackGeo(new THREE.OctahedronGeometry(0.021, 0)), markerMat);
  gainMarker.name = 'gain-marker';
  gainMarker.renderOrder = 7;
  gainMarker.visible = false;
  chartGroup.add(gainMarker);

  // live readout plane: canvas texture with SYNTH GAIN +/-x.x% · N CANDLES
  const canvas = document.createElement('canvas');
  canvas.width = 1024;
  canvas.height = 96;
  const ctx = canvas.getContext('2d');
  const labelTexture = new THREE.CanvasTexture(canvas);
  labelTexture.colorSpace = THREE.SRGBColorSpace;
  labelTexture.minFilter = THREE.LinearFilter;
  labelTexture.magFilter = THREE.LinearFilter;
  const labelMat = trackMat(new THREE.MeshBasicMaterial({
    map: labelTexture, transparent: true, depthWrite: false,
    blending: THREE.AdditiveBlending, side: THREE.DoubleSide, toneMapped: false,
  }));
  const label = new THREE.Mesh(trackGeo(new THREE.PlaneGeometry(0.78, 0.0731)), labelMat);
  label.name = 'holo-readout';
  label.position.set(0, 0.205, 0.008);
  label.renderOrder = 8;
  chartGroup.add(label);

  function drawLabel(gainPct, count) {
    if (!ctx) return;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    const color = gainPct > 1e-9 ? '#a8ffd6' : gainPct < -1e-9 ? '#ffb0bc' : '#d4f6ff';
    ctx.font = 'bold 44px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillStyle = color;
    const sign = gainPct >= 0 ? '+' : '';
    const word = count === 1 ? 'CANDLE' : 'CANDLES';
    ctx.fillText(`SYNTH GAIN ${sign}${gainPct.toFixed(1)}% · ${count} ${word}`, canvas.width / 2, canvas.height / 2 + 2);
    labelTexture.needsUpdate = true;
    labelMat.color.set(color);
  }

  function buildRibbonGeometry(points, halfWidth) {
    if (!points || points.length < 2) return new THREE.BufferGeometry();
    const positions = [];
    const uvs = [];
    const indices = [];
    for (let i = 0; i < points.length; i++) {
      const p = points[i];
      const prev = points[Math.max(0, i - 1)];
      const next = points[Math.min(points.length - 1, i + 1)];
      let tx = next.x - prev.x;
      let ty = next.y - prev.y;
      const len = Math.hypot(tx, ty) || 1;
      tx /= len;
      ty /= len;
      const nx = -ty;
      const ny = tx;
      const u = i / (points.length - 1);
      positions.push(p.x + nx * halfWidth, p.y + ny * halfWidth, 0.004);
      positions.push(p.x - nx * halfWidth, p.y - ny * halfWidth, 0.004);
      uvs.push(u, 1, u, 0);
      if (i < points.length - 1) {
        const a = i * 2;
        indices.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
      }
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
    geo.setIndex(indices);
    return geo;
  }

  const EMPTY_DATA = validateVaultData(null);
  const state = {
    destroyed: false,
    data: EMPTY_DATA,
    layout: computeChartLayout([], 0, CHART_W, CHART_H),
    motion: false,
    motionLeft: 0,
    reveal: 1,
    time: 0,
    version: 0,
    triangles: 0,
    drawCalls: 0,
  };

  function refreshStats() {
    let triangles = 0;
    let drawCalls = 0;
    root.traverse((obj) => {
      if (!obj.isMesh && !obj.isLine && !obj.isPoints) return;
      if (!obj.visible) return;
      drawCalls++;
      if (obj.isMesh && obj.geometry) {
        const g = obj.geometry;
        const count = g.index ? g.index.count : (g.attributes.position ? g.attributes.position.count : 0);
        const inst = obj.isInstancedMesh ? obj.count : 1;
        triangles += Math.floor(count / 3) * inst;
      }
    });
    state.triangles = triangles;
    state.drawCalls = drawCalls;
  }

  function applyVisualState() {
    const reveal = state.reveal;
    panelMat.uniforms.uReveal.value = reveal;
    beamMat.uniforms.uReveal.value = reveal;
    ribbonMat.uniforms.uReveal.value = reveal;
    bodiesMat.opacity = 0.95 * reveal;
    wicksMat.opacity = 0.85 * reveal;
    markerMat.opacity = 0.95 * reveal;
    zeroMat.opacity = 0.38 * reveal;
    labelMat.opacity = reveal;
    holoRoot.scale.setScalar(0.94 + 0.06 * reveal);
    const t = state.time;
    holoRoot.position.y = HOLO_Y + Math.sin(t * 1.35) * 0.012;
    holoRoot.rotation.y = Math.sin(t * 0.65) * 0.05;
    panelMat.uniforms.uTime.value = t;
    beamMat.uniforms.uTime.value = t;
    ribbonMat.uniforms.uTime.value = t;
    gainMarker.scale.setScalar(1 + Math.sin(t * 4.0) * 0.16);
  }

  function setData(data) {
    if (state.destroyed) return;
    const validated = validateVaultData(data);
    const layout = computeChartLayout(validated.candles, validated.gainPct, CHART_W, CHART_H);
    state.data = validated;
    state.layout = layout;
    state.version++;

    // candles -> two instanced batches
    const n = layout.bodies.length;
    bodies.count = n;
    wicks.count = n;
    const bodyDepth = 0.018;
    const wickDepth = 0.006;
    for (let i = 0; i < n; i++) {
      const b = layout.bodies[i];
      dummy.position.set(b.x, b.y + PLOT_Y, 0);
      dummy.rotation.set(0, 0, 0);
      dummy.scale.set(b.w, b.h, bodyDepth);
      dummy.updateMatrix();
      bodies.setMatrixAt(i, dummy.matrix);
      bodies.setColorAt(i, b.up ? upColor : downColor);
      const w = layout.wicks[i];
      dummy.position.set(w.x, w.y + PLOT_Y, 0);
      dummy.scale.set(w.w, w.h, wickDepth);
      dummy.updateMatrix();
      wicks.setMatrixAt(i, dummy.matrix);
      wicks.setColorAt(i, wickColor);
    }
    bodies.instanceMatrix.needsUpdate = true;
    wicks.instanceMatrix.needsUpdate = true;
    if (bodies.instanceColor) bodies.instanceColor.needsUpdate = true;
    if (wicks.instanceColor) wicks.instanceColor.needsUpdate = true;

    // gain ribbon + endpoint marker
    const pts = layout.gainPoints.map((p) => ({ x: p.x, y: p.y + PLOT_Y }));
    const nextGeo = buildRibbonGeometry(pts, 0.0042);
    chartGroup.remove(gainRibbon);
    gainRibbon.geometry.dispose();
    ribbonGeo = nextGeo;
    gainRibbon.geometry = ribbonGeo;
    gainRibbon.visible = pts.length >= 2;
    ribbonMat.uniforms.uColor.value.set(layout.gainColor);
    if (pts.length >= 2) {
      const end = pts[pts.length - 1];
      gainMarker.position.set(end.x, end.y, 0.008);
      markerMat.color.set(layout.gainColor);
      gainMarker.visible = true;
    } else {
      gainMarker.visible = false;
    }
    zeroLine.visible = n > 0;

    drawLabel(validated.gainPct, n);

    // start the power-on reveal; settle then rest
    state.reveal = 0;
    state.motionLeft = REVEAL_TIME;
    applyVisualState();
    refreshStats();
    onInvalidate();
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (!state.motion) state.motionLeft = 0;
    if (state.motion) onInvalidate();
    return state.motion;
  }

  function update(dt) {
    if (state.destroyed) return false;
    if (!state.motion && state.motionLeft <= 0 && state.reveal >= 1) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    if (state.motion) state.time += step;
    if (state.reveal < 1) state.reveal = Math.min(1, state.reveal + step / REVEAL_TIME);
    if (!state.motion) state.motionLeft = Math.max(0, state.motionLeft - step);
    applyVisualState();
    return state.motion || state.motionLeft > 0 || state.reveal < 1;
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    scene.remove(root);
    root.traverse((obj) => {
      if (obj.geometry) obj.geometry.dispose();
      if (obj.material) {
        const list = Array.isArray(obj.material) ? obj.material : [obj.material];
        for (const m of list) {
          if (m.map) m.map.dispose();
          m.dispose();
        }
      }
    });
    for (const g of geos) g.dispose();
    for (const m of mats) m.dispose();
    if (ribbonGeo && !geos.includes(ribbonGeo)) ribbonGeo.dispose();
    root.clear();
    geos.length = 0;
    mats.length = 0;
  }

  function getStats() {
    return {
      candleCount: state.data.candles.length,
      gainPct: state.data.gainPct,
      accepted: state.data.accepted,
      dropped: state.data.dropped,
      ignored: state.data.ignored,
      truncated: state.data.truncated,
      raw: state.data.raw,
      triangles: state.triangles,
      drawCalls: state.drawCalls,
      motion: state.motion,
      motionLeft: state.motionLeft,
      reveal: state.reveal,
      time: state.time,
      version: state.version,
      destroyed: state.destroyed,
      lat,
      lon,
      scale,
    };
  }

  applyVisualState();
  refreshStats();

  return {
    setData,
    update,
    dispose,
    setMotion,
    getStats,
    getLatLon: () => ({ lat, lon }),
    getScale: () => scale,
  };
}
