// L19 The Beacons — one lighthouse per model provider. Beam colour shows health
// (ok green, slow amber, down red) and beam length shows calls per hour.
// Standalone three.js r186 module:
//   addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }
// update() returns true only while the beams are still settling or motion is on,
// so the host app can rest at 0 frames. No global state, no network, no hub data.
import * as THREE from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;
const BASE_FOOTPRINT = 0.05;
const SETTLE_SECONDS = 1.2;
export const BEAM_MAX = 0.45;
export const HEALTH_COLORS = { ok: 0x4ade80, slow: 0xfbbf24, down: 0xff4a42 };

function clamp(v, lo, hi) {
  const n = Number(v);
  if (!Number.isFinite(n)) return lo;
  return Math.max(lo, Math.min(hi, n));
}

export function parseLatLon(input) {
  if (!input || typeof input !== 'object') return null;
  const lat = Number(input.lat);
  const lon = Number(input.lon);
  if (!Number.isFinite(lat) || !Number.isFinite(lon)) return null;
  return { lat: Math.max(-90, Math.min(90, lat)), lon: Math.max(-180, Math.min(180, lon)) };
}

export function latLonToUnit(lat, lon, out = new THREE.Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

export function beamLengthFor(perHour) {
  const n = Number(perHour);
  if (!Number.isFinite(n) || n <= 0) return 0;
  const t = Math.log10(n + 1) / Math.log10(10001);
  return Math.min(BEAM_MAX, t * BEAM_MAX);
}

export function parseRows(input) {
  const list = Array.isArray(input) ? input : [];
  const raw = list.length;
  const rows = [];
  const indexByProvider = new Map();
  let accepted = 0;
  let dropped = 0;
  let ignored = 0;
  for (const item of list) {
    if (item === null || item === undefined || typeof item !== 'object') {
      ignored += 1;
      continue;
    }
    const provider = String(item.provider == null ? '' : item.provider).trim();
    const health = String(item.health == null ? '' : item.health).trim().toLowerCase();
    const perHourNum = Number(item.perHour);
    const validHealth = health === 'ok' || health === 'slow' || health === 'down';
    if (!provider || !validHealth || !Number.isFinite(perHourNum) || perHourNum < 0) {
      dropped += 1;
      continue;
    }
    const row = { provider, health, perHour: perHourNum };
    if (indexByProvider.has(provider)) {
      const idx = indexByProvider.get(provider);
      rows[idx] = row;
      ignored += 1;
    } else {
      indexByProvider.set(provider, rows.length);
      rows.push(row);
      accepted += 1;
    }
  }
  return { raw, accepted, dropped, ignored, rows };
}

export const normalizeRows = parseRows;

export function planPositions(count) {
  const n = Math.max(0, Math.floor(Number(count) || 0));
  const out = [];
  if (n === 0) return out;
  if (n === 1) {
    out.push({ x: 0, z: 0 });
    return out;
  }
  const r = 0.026;
  for (let i = 0; i < n; i++) {
    const a = (i / n) * TAU;
    out.push({ x: Math.cos(a) * r, z: Math.sin(a) * r });
  }
  return out;
}

// --- on-demand loop (render-on-demand, 0 frames at rest) ---------------------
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
    framesRendered += 1;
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
      coalesced += 1;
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
    framesRendered += 1;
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

function countTriangles(geo) {
  if (!geo) return 0;
  if (geo.index) return geo.index.count / 3;
  if (geo.attributes && geo.attributes.position) return geo.attributes.position.count / 3;
  return 0;
}

export function addPiece(scene, camera, opts = {}) {
  const lat = opts && opts.lat !== undefined ? opts.lat : 0;
  const lon = opts && opts.lon !== undefined ? opts.lon : 0;
  const scaleOpt = opts && Number.isFinite(Number(opts.scale)) ? Number(opts.scale) : 1;
  const scale = BASE_FOOTPRINT * Math.max(0.5, Math.min(1.2, scaleOpt));
  const lite = Boolean(opts.lite);
  const onInvalidate = typeof opts.onInvalidate === 'function' ? opts.onInvalidate : null;

  const group = new THREE.Group();
  group.name = 'L19-beacons';
  const normal = latLonToUnit(lat, lon);
  group.position.copy(normal).multiplyScalar(1.0);
  const up = new THREE.Vector3(0, 1, 0);
  if (Math.abs(normal.dot(up)) > 0.999) up.set(1, 0, 0);
  group.quaternion.setFromUnitVectors(up, normal);
  group.scale.setScalar(scale);
  if (scene && typeof scene.add === 'function') scene.add(group);

  const geometries = [];
  const materials = [];
  const keepGeo = (g) => { geometries.push(g); return g; };
  const keepMat = (m) => { materials.push(m); return m; };

  const plinthGeo = keepGeo(new THREE.CylinderGeometry(0.26, 0.30, 0.04, 8));
  const baseGeo = keepGeo(new THREE.CylinderGeometry(0.18, 0.22, 0.06, 8));
  const towerGeo = keepGeo(new THREE.CylinderGeometry(0.014, 0.022, 0.35, 8));
  const lanternGeo = keepGeo(new THREE.SphereGeometry(0.028, 10, 8));
  const beamGeo = keepGeo(new THREE.CylinderGeometry(0.04, 0.012, 1, 8, 1, true).translate(0, 0.5, 0));
  const haloGeo = keepGeo(new THREE.SphereGeometry(0.07, 8, 6));

  const plinthMat = keepMat(new THREE.MeshStandardMaterial({ color: 0x2a313b, metalness: 0.7, roughness: 0.4 }));
  const baseMat = keepMat(new THREE.MeshStandardMaterial({ color: 0x3a4553, metalness: 0.75, roughness: 0.35 }));
  const towerMat = keepMat(new THREE.MeshStandardMaterial({ color: 0x8a96a6, metalness: 0.8, roughness: 0.3 }));
  const lanternMat = keepMat(new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }));
  const beamMat = keepMat(new THREE.MeshBasicMaterial({
    color: 0xffffff, transparent: true, opacity: 0.55,
    blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false,
  }));
  const haloMat = keepMat(new THREE.MeshBasicMaterial({
    color: 0xffffff, transparent: true, opacity: 0.32,
    blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false,
  }));

  const plinth = new THREE.Mesh(plinthGeo, plinthMat);
  plinth.position.set(0, 0.02, 0);
  group.add(plinth);

  const base = new THREE.Mesh(baseGeo, baseMat);
  base.position.set(0, -0.01, 0);
  group.add(base);

  const plinthTris = countTriangles(plinthGeo);
  const baseTris = countTriangles(baseGeo);
  const towerTris = countTriangles(towerGeo);
  const lanternTris = countTriangles(lanternGeo);
  const beamTris = countTriangles(beamGeo);
  const haloTris = countTriangles(haloGeo);

  const dummy = new THREE.Matrix4();
  const pos = new THREE.Vector3();
  const quat = new THREE.Quaternion();
  const scl = new THREE.Vector3();
  const color = new THREE.Color();

  let towerMesh = null;
  let lanternMesh = null;
  let beamMesh = null;
  let haloMesh = null;
  let n = 0;
  let beamLengths = [];

  const state = {
    scene,
    camera,
    destroyed: false,
    lite,
    motion: false,
    motionLeft: 0,
    time: 0,
    rows: [],
    raw: 0,
    accepted: 0,
    dropped: 0,
    ignored: 0,
    okCount: 0,
    slowCount: 0,
    downCount: 0,
  };

  function clearLayers() {
    for (const m of [towerMesh, lanternMesh, beamMesh, haloMesh]) {
      if (m && m.parent) m.parent.remove(m);
    }
    towerMesh = null;
    lanternMesh = null;
    beamMesh = null;
    haloMesh = null;
    n = 0;
    beamLengths = [];
  }

  function buildLayers(rows) {
    clearLayers();
    const count = rows.length;
    if (count <= 0) return;
    n = count;
    towerMesh = new THREE.InstancedMesh(towerGeo, towerMat, count);
    lanternMesh = new THREE.InstancedMesh(lanternGeo, lanternMat, count);
    beamMesh = new THREE.InstancedMesh(beamGeo, beamMat, count);
    haloMesh = new THREE.InstancedMesh(haloGeo, haloMat, count);
    for (const m of [towerMesh, lanternMesh, beamMesh, haloMesh]) {
      m.frustumCulled = false;
      m.matrixAutoUpdate = false;
    }
    beamMesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    beamMesh.instanceColor = null;

    beamLengths = rows.map((r) => beamLengthFor(r.perHour));

    const radius = count === 1 ? 0 : 0.32;
    for (let i = 0; i < count; i++) {
      const row = rows[i];
      const hc = HEALTH_COLORS[row.health] || HEALTH_COLORS.ok;
      const a = count === 1 ? 0 : (i / count) * TAU;
      const x = count === 1 ? 0 : Math.cos(a) * radius;
      const z = count === 1 ? 0 : Math.sin(a) * radius;

      // tower
      pos.set(x, 0.18, z);
      quat.identity();
      scl.set(1, 1, 1);
      dummy.compose(pos, quat, scl);
      towerMesh.setMatrixAt(i, dummy);

      // lantern
      pos.set(x, 0.40, z);
      dummy.compose(pos, quat, scl);
      lanternMesh.setMatrixAt(i, dummy);
      lanternMesh.setColorAt(i, color.setHex(hc));

      // beam (base at lantern height, grows upward)
      pos.set(x, 0.42, z);
      scl.set(1, 0.001, 1);
      dummy.compose(pos, quat, scl);
      beamMesh.setMatrixAt(i, dummy);
      beamMesh.setColorAt(i, color.setHex(hc));

      // halo
      pos.set(x, 0.42, z);
      scl.set(1, 1, 1);
      dummy.compose(pos, quat, scl);
      haloMesh.setMatrixAt(i, dummy);
      haloMesh.setColorAt(i, color.setHex(hc));
    }
    towerMesh.instanceMatrix.needsUpdate = true;
    lanternMesh.instanceMatrix.needsUpdate = true;
    lanternMesh.instanceColor.needsUpdate = true;
    beamMesh.instanceMatrix.needsUpdate = true;
    beamMesh.instanceColor.needsUpdate = true;
    haloMesh.instanceMatrix.needsUpdate = true;
    haloMesh.instanceColor.needsUpdate = true;

    group.add(towerMesh);
    group.add(lanternMesh);
    group.add(beamMesh);
    group.add(haloMesh);
  }

  function setData(data) {
    if (state.destroyed) return;
    const norm = parseRows(data);
    state.rows = norm.rows;
    state.raw = norm.raw;
    state.accepted = norm.accepted;
    state.dropped = norm.dropped;
    state.ignored = norm.ignored;
    state.okCount = norm.rows.filter((r) => r.health === 'ok').length;
    state.slowCount = norm.rows.filter((r) => r.health === 'slow').length;
    state.downCount = norm.rows.filter((r) => r.health === 'down').length;
    buildLayers(norm.rows);
    state.motionLeft = SETTLE_SECONDS;
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    if (state.motion) state.time += step;
    if (state.motionLeft > 0) state.motionLeft = Math.max(0, state.motionLeft - step);
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      if (state.motion) group.rotation.y += step * 0.4;
      const rise = state.motionLeft > 0 ? 1 - clamp(state.motionLeft / SETTLE_SECONDS, 0, 1) : 1;
      if (beamMesh && n > 0) {
        const radius = n === 1 ? 0 : 0.32;
        for (let i = 0; i < n; i++) {
          const row = state.rows[i];
          const a = n === 1 ? 0 : (i / n) * TAU;
          const x = n === 1 ? 0 : Math.cos(a) * radius;
          const z = n === 1 ? 0 : Math.sin(a) * radius;
          const len = beamLengths[i] * Math.max(0.001, rise);
          pos.set(x, 0.42, z);
          quat.identity();
          scl.set(1, len, 1);
          dummy.compose(pos, quat, scl);
          beamMesh.setMatrixAt(i, dummy);
        }
        beamMesh.instanceMatrix.needsUpdate = true;
      }
      // halo pulse
      if (haloMesh && n > 0) {
        const pulse = 1 + 0.15 * Math.sin(state.time * 3 + 1);
        // keep simple: no matrix change needed; leave size static
        void pulse;
      }
    }
    if (state.lite && !active) {
      // nothing
    }
    return active;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    state.motionLeft = 0;
    if (onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return false;
    state.lite = Boolean(flag);
    if (onInvalidate) onInvalidate();
    return state.lite;
  }

  function getLite() {
    return state.lite;
  }

  function invalidate() {
    if (state.destroyed) return false;
    if (onInvalidate) onInvalidate();
    return Boolean(onInvalidate);
  }

  function getStats() {
    if (state.destroyed) {
      return {
        beaconCount: 0, okCount: 0, slowCount: 0, downCount: 0,
        raw: state.raw, accepted: 0, dropped: 0, ignored: 0,
        triangles: 0, drawCalls: 0, meshCount: 0,
        motion: false, time: state.time, motionLeft: 0, lite: state.lite, destroyed: true,
      };
    }
    const has = n > 0;
    const triangles = plinthTris + baseTris +
      (has ? towerTris * n + lanternTris * n + beamTris * n + haloTris * n : 0);
    const drawCalls = 2 + (has ? 4 : 0);
    return {
      beaconCount: n,
      okCount: state.okCount,
      slowCount: state.slowCount,
      downCount: state.downCount,
      raw: state.raw,
      accepted: state.accepted,
      dropped: state.dropped,
      ignored: state.ignored,
      triangles,
      drawCalls,
      meshCount: drawCalls,
      motion: state.motion,
      time: state.time,
      motionLeft: state.motionLeft,
      lite: state.lite,
      destroyed: false,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    clearLayers();
    if (group.parent) group.parent.remove(group);
    geometries.forEach((g) => { try { g.dispose(); } catch (e) {} });
    materials.forEach((m) => { try { m.dispose(); } catch (e) {} });
    state.rows = [];
    state.raw = 0; state.accepted = 0; state.dropped = 0; state.ignored = 0;
    state.okCount = 0; state.slowCount = 0; state.downCount = 0;
    state.motion = false;
    state.motionLeft = 0;
  }

  return { setData, update, dispose, setMotion, setLite, getLite, invalidate, getStats };
}
