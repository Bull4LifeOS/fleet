/**
 * L12 look piece: roads and traffic between places.
 *
 * Great-circle roads between `{lat, lon}` places, with instanced small vehicles
 * moving along them. Each road's vehicle density is its `perHour` (capped at 40);
 * a road with `perHour: 0` is drawn faint. Standalone three.js r186 (WebGL2)
 * module: no global state, no network I/O, no hub data. Every shown number
 * comes from `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose(),
 * getStats(), setMotion(on) }`. `opts` is `{ lat, lon, scale }` (degrees, scale
 * default 1): the piece is placed at that point on a unit-radius sphere, stands
 * along the surface normal, and is about 0.10 planet radii across times scale.
 *
 * Data shape: `[{ from: {lat, lon}, to: {lat, lon}, perHour: n }, ...]`.
 */
import {
  AdditiveBlending,
  BoxGeometry,
  BufferGeometry,
  Color,
  CylinderGeometry,
  DoubleSide,
  Float32BufferAttribute,
  Group,
  InstancedMesh,
  Matrix4,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  Quaternion,
  SphereGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;
const UP = new Vector3(0, 1, 0);

/** Most vehicles any single road draws (perHour is capped to this). */
export const MAX_ROAD_VEHICLES = 40;
/** Hard cap on total vehicles across all roads in one piece. */
export const MAX_VEHICLES = 400;
/** Samples per great-circle road ribbon. */
export const ROAD_SAMPLES = 32;
/** Altitude of a road above the planet surface (planet radii). */
export const ROAD_ALTITUDE = 0.006;
/** Half-width of a road ribbon (planet radii). */
export const ROAD_HALF_WIDTH = 0.0018;

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

function finiteNumber(value) {
  if (value === null || value === undefined || value === '') return 0;
  const n = Number(value);
  return Number.isFinite(n) ? n : 0;
}

function countTriangles(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  const position = geometry.attributes.position;
  return geometry.index ? geometry.index.count / 3 : position.count / 3;
}

/**
 * Convert lat/lon in degrees to a unit vector on the sphere (Y up).
 */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number.isFinite(Number(lat)) ? Number(lat) : 0) * DEG;
  const lo = (Number.isFinite(Number(lon)) ? Number(lon) : 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Vehicles per road for a given `perHour`: 0 when perHour <= 0, otherwise
 * clamp(round(perHour), 1, 40). Exported so the demo and checks share one rule.
 */
export function vehicleCountFor(perHour) {
  const n = finiteNumber(perHour);
  if (n <= 0) return 0;
  return clamp(Math.round(n), 1, MAX_ROAD_VEHICLES);
}

function toUnit(value) {
  if (value instanceof Vector3) {
    const u = value.clone();
    if (u.length() > 0) u.normalize();
    else u.set(1, 0, 0);
    return u;
  }
  if (value && typeof value.lat === 'number' && typeof value.lon === 'number') {
    return latLonToUnit(value.lat, value.lon).clone();
  }
  if (value && typeof value.x === 'number') {
    const u = new Vector3(value.x, value.y, value.z);
    if (u.length() > 0) u.normalize();
    else u.set(1, 0, 0);
    return u;
  }
  return new Vector3(1, 0, 0);
}

/**
 * Axis of the great circle through two points. Accepts lat/lon pairs, unit
 * vectors, or `{lat, lon}` / `{x, y, z}` objects:
 *   greatCircleAxis(lat1, lon1, lat2, lon2, out?)
 *   greatCircleAxis(from, to, out?)
 */
export function greatCircleAxis(...args) {
  let from;
  let to;
  let out;
  if (typeof args[0] === 'number' && typeof args[2] === 'number') {
    from = latLonToUnit(args[0], args[1]);
    to = latLonToUnit(args[2], args[3]);
    out = args[4] instanceof Vector3 ? args[4] : new Vector3();
  } else {
    from = toUnit(args[0]);
    to = toUnit(args[1]);
    out = args[2] instanceof Vector3 ? args[2] : new Vector3();
  }
  out.crossVectors(from, to);
  if (out.length() < 1e-9) {
    // Near-(anti)podal: pick an axis perpendicular to `from`.
    out.set(1, 0, 0);
    if (Math.abs(from.dot(out)) > 0.9) out.set(0, 1, 0);
    out.cross(from).normalize();
    if (out.length() < 1e-9) out.set(0, 0, 1);
  } else {
    out.normalize();
  }
  return out;
}

/**
 * Sanitize a list of roads. Accepts an array or `{ roads: [...] }`.
 * Each row becomes `{ from: {lat, lon}, to: {lat, lon}, perHour, count }`.
 */
export function normalizeRoads(data) {
  const src = Array.isArray(data)
    ? data
    : (data && Array.isArray(data.roads) ? data.roads : []);
  return src.map((row) => {
    const r = row && typeof row === 'object' ? row : {};
    const from = r.from && typeof r.from === 'object' ? r.from : {};
    const to = r.to && typeof r.to === 'object' ? r.to : {};
    const lat1 = Number.isFinite(Number(from.lat)) ? Number(from.lat) : 0;
    const lon1 = Number.isFinite(Number(from.lon)) ? Number(from.lon) : 0;
    const lat2 = Number.isFinite(Number(to.lat)) ? Number(to.lat) : 0;
    const lon2 = Number.isFinite(Number(to.lon)) ? Number(to.lon) : 0;
    const perHour = finiteNumber(r.perHour);
    return {
      from: { lat: lat1, lon: lon1 },
      to: { lat: lat2, lon: lon2 },
      perHour,
      count: vehicleCountFor(perHour),
    };
  });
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

  function stats() {
    return { rafId, pending: rafId !== null, dirty, animating, hidden, destroyed, coalesced, framesRendered };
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

/**
 * Build the roads piece and attach its root group to the scene.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') {
    throw new TypeError('addPiece: scene with add() is required');
  }
  const lat = Number.isFinite(Number(opts.lat)) ? Number(opts.lat) : 0;
  const lon = Number.isFinite(Number(opts.lon)) ? Number(opts.lon) : 0;
  const scaleRaw = Number(opts.scale);
  const scale = Number.isFinite(scaleRaw) && scaleRaw > 0 ? scaleRaw : 1;
  const radiusRaw = Number(opts.radius);
  const radius = Number.isFinite(radiusRaw) && radiusRaw > 0 ? radiusRaw : 1;
  const onInvalidate = typeof opts.onInvalidate === 'function' ? opts.onInvalidate : null;

  const normal = latLonToUnit(lat, lon);
  const root = new Group();
  root.name = 'L12-roads-traffic';
  root.position.copy(normal).multiplyScalar(radius);
  root.quaternion.setFromUnitVectors(UP, normal);
  root.scale.setScalar(scale);

  const geometries = [];
  const materials = [];
  const track = (geo, mat) => {
    if (geo) geometries.push(geo);
    if (mat) materials.push(mat);
  };

  function disposeOwned() {
    for (const geo of geometries) { try { geo.dispose(); } catch (e) {} }
    for (const mat of materials) { try { mat.dispose(); } catch (e) {} }
    geometries.length = 0;
    materials.length = 0;
    root.clear();
  }

  const invQ = root.quaternion.clone().invert();

  let roads = [];
  let roadPoints = [];
  let totalVehicles = 0;
  let vehicleRoadIndex = [];
  let vehiclePhase = [];
  let vehicleMesh = null;
  let state = { motion: true, time: 0, destroyed: false };
  let destroyed = false;

  function roadColor(road) {
    const c = vehicleCountFor(road.perHour);
    const base = c <= 0 ? new Color(0x5a4a30) : new Color(0xffc766);
    if (c <= 0) base.multiplyScalar(0.35);
    else {
      const t = c / MAX_ROAD_VEHICLES;
      base.lerp(new Color(0xfff2cc), t * 0.6);
      base.multiplyScalar(0.7 + 0.3 * t);
    }
    return base;
  }

  function toLocal(globalVec) {
    return globalVec.clone().sub(root.position).applyQuaternion(invQ).divideScalar(scale);
  }

  function sampleRoad(road) {
    const a = latLonToUnit(road.from.lat, road.from.lon);
    const b = latLonToUnit(road.to.lat, road.to.lon);
    const axis = greatCircleAxis(a, b);
    const angle = a.angleTo(b);
    const pts = [];
    for (let i = 0; i <= ROAD_SAMPLES; i++) {
      const t = i / ROAD_SAMPLES;
      const q = new Quaternion().setFromAxisAngle(axis, angle * t);
      const p = a.clone().applyQuaternion(q).multiplyScalar(1 + ROAD_ALTITUDE);
      pts.push(toLocal(p));
    }
    return pts;
  }

  function buildRoadMesh(pts, road) {
    const n = pts.length;
    const positions = new Float32Array(n * 2 * 3);
    const colors = new Float32Array(n * 2 * 3);
    const col = roadColor(road);
    for (let i = 0; i < n; i++) {
      const c = pts[i];
      let tangent;
      if (n === 1) tangent = new Vector3(1, 0, 0);
      else if (i === 0) tangent = pts[1].clone().sub(pts[0]);
      else if (i === n - 1) tangent = pts[n - 1].clone().sub(pts[n - 2]);
      else tangent = pts[i + 1].clone().sub(pts[i - 1]);
      if (tangent.length() < 1e-9) tangent.set(1, 0, 0);
      tangent.normalize();
      const radial = new Vector3(0, 1, 0);
      const binormal = new Vector3().crossVectors(tangent, radial);
      if (binormal.length() < 1e-9) binormal.set(1, 0, 0);
      binormal.normalize();
      const left = c.clone().addScaledVector(binormal, -ROAD_HALF_WIDTH);
      const right = c.clone().addScaledVector(binormal, ROAD_HALF_WIDTH);
      const base = i * 2 * 3;
      positions[base] = left.x; positions[base + 1] = left.y; positions[base + 2] = left.z;
      positions[base + 3] = right.x; positions[base + 4] = right.y; positions[base + 5] = right.z;
      const cb = i * 2 * 3;
      colors[cb] = col.r; colors[cb + 1] = col.g; colors[cb + 2] = col.b;
      colors[cb + 3] = col.r; colors[cb + 4] = col.g; colors[cb + 5] = col.b;
    }
    const indices = [];
    for (let i = 0; i < n - 1; i++) {
      const a = 2 * i, b = 2 * i + 1, c = 2 * i + 2, d = 2 * i + 3;
      indices.push(a, c, b, b, c, d);
    }
    const geo = new BufferGeometry();
    geo.setAttribute('position', new Float32BufferAttribute(positions, 3));
    geo.setAttribute('color', new Float32BufferAttribute(colors, 3));
    if (indices.length) geo.setIndex(indices);
    geo.computeVertexNormals();
    const mat = new MeshBasicMaterial({
      vertexColors: true,
      transparent: true,
      opacity: road.perHour > 0 ? 0.85 : 0.32,
      depthWrite: false,
      side: DoubleSide,
      toneMapped: false,
    });
    const mesh = new Mesh(geo, mat);
    root.add(mesh);
    track(geo, mat);
  }

  function rebuild(data) {
    if (destroyed) return;
    disposeOwned();
    roads = normalizeRoads(data);
    roadPoints = roads.map((r) => sampleRoad(r));

    // Hub pads at unique places.
    const places = [];
    const placeSet = new Set();
    for (const r of roads) {
      for (const p of [r.from, r.to]) {
        const key = `${p.lat.toFixed(5)},${p.lon.toFixed(5)}`;
        if (placeSet.has(key)) continue;
        placeSet.add(key);
        places.push(p);
      }
    }
    if (places.length > 0) {
      const padGeo = new CylinderGeometry(0.0022, 0.0026, 0.0012, 8);
      const padMat = new MeshStandardMaterial({ color: 0x3a3328, metalness: 0.5, roughness: 0.5 });
      const padMesh = new InstancedMesh(padGeo, padMat, places.length);
      padMesh.frustumCulled = false;
      const lightGeo = new SphereGeometry(0.0016, 8, 6);
      const lightMat = new MeshBasicMaterial({ color: 0xffc766, toneMapped: false });
      const lightMesh = new InstancedMesh(lightGeo, lightMat, places.length);
      lightMesh.frustumCulled = false;
      const dummy = new Object3D();
      for (let i = 0; i < places.length; i++) {
        const u = latLonToUnit(places[i].lat, places[i].lon);
        const local = toLocal(u.clone().multiplyScalar(1 + 0.001));
        dummy.position.copy(local);
        dummy.scale.setScalar(1);
        dummy.updateMatrix();
        padMesh.setMatrixAt(i, dummy.matrix);
        const lightLocal = local.clone();
        lightLocal.y += 0.0022;
        dummy.position.copy(lightLocal);
        dummy.updateMatrix();
        lightMesh.setMatrixAt(i, dummy.matrix);
      }
      padMesh.instanceMatrix.needsUpdate = true;
      lightMesh.instanceMatrix.needsUpdate = true;
      root.add(padMesh);
      root.add(lightMesh);
      track(padGeo, padMat);
      track(lightGeo, lightMat);
    }

    // Road ribbons.
    for (let ri = 0; ri < roads.length; ri++) {
      buildRoadMesh(roadPoints[ri], roads[ri]);
    }

    // Vehicles.
    totalVehicles = 0;
    vehicleRoadIndex = [];
    vehiclePhase = [];
    for (let ri = 0; ri < roads.length; ri++) {
      const count = roads[ri].count;
      for (let k = 0; k < count; k++) {
        if (totalVehicles >= MAX_VEHICLES) break;
        vehicleRoadIndex.push(ri);
        vehiclePhase.push(count > 1 ? k / count : 0);
        totalVehicles++;
      }
    }
    if (totalVehicles > 0) {
      const vGeo = new BoxGeometry(0.0022, 0.0010, 0.0010);
      const vMat = new MeshBasicMaterial({ color: 0xfff2cc, toneMapped: false });
      vehicleMesh = new InstancedMesh(vGeo, vMat, totalVehicles);
      vehicleMesh.frustumCulled = false;
      root.add(vehicleMesh);
      track(vGeo, vMat);
      updateVehicleMatrices(0);
      vehicleMesh.instanceMatrix.needsUpdate = true;
    } else {
      vehicleMesh = null;
    }

    state.time = 0;
    if (onInvalidate) onInvalidate();
  }

  function updateVehicleMatrices(time) {
    if (!vehicleMesh) return;
    const dummy = new Object3D();
    const mat4 = new Matrix4();
    for (let i = 0; i < totalVehicles; i++) {
      const ri = vehicleRoadIndex[i];
      const pts = roadPoints[ri];
      if (!pts || pts.length < 2) continue;
      const progress = (vehiclePhase[i] + time * 0.12) % 1;
      const f = progress * (pts.length - 1);
      const i0 = Math.floor(f);
      const i1 = Math.min(pts.length - 1, i0 + 1);
      const frac = f - i0;
      const pos = pts[i0].clone().lerp(pts[i1], frac);
      let tangent;
      if (i1 > i0) tangent = pts[i1].clone().sub(pts[i0]);
      else tangent = new Vector3(1, 0, 0);
      if (tangent.length() < 1e-9) tangent.set(1, 0, 0);
      tangent.normalize();
      const quat = new Quaternion().setFromUnitVectors(new Vector3(1, 0, 0), tangent);
      dummy.position.copy(pos);
      dummy.quaternion.copy(quat);
      dummy.scale.setScalar(1);
      dummy.updateMatrix();
      vehicleMesh.setMatrixAt(i, dummy.matrix);
    }
  }

  function setData(data) {
    if (destroyed) return;
    rebuild(data);
  }

  function update(dt) {
    if (destroyed) return false;
    if (!state.motion) return false;
    if (totalVehicles <= 0) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    state.time += step;
    updateVehicleMatrices(state.time);
    if (vehicleMesh) vehicleMesh.instanceMatrix.needsUpdate = true;
    return true;
  }

  function setMotion(on) {
    if (destroyed) return false;
    state.motion = Boolean(on);
    if (state.motion && totalVehicles > 0 && onInvalidate) onInvalidate();
    return state.motion;
  }

  function getStats() {
    let triangles = 0;
    let drawCalls = 0;
    if (!destroyed) {
      root.traverse((obj) => {
        if (!obj.isMesh) return;
        const instances = obj.isInstancedMesh ? obj.count : 1;
        if (instances <= 0) return;
        drawCalls += 1;
        triangles += countTriangles(obj.geometry) * instances;
      });
    }
    return {
      roads: roads.length,
      vehicles: totalVehicles,
      motion: !destroyed && state.motion && totalVehicles > 0,
      motionLeft: 0,
      triangles: Math.round(triangles),
      drawCalls,
      destroyed,
    };
  }

  function invalidate() {
    if (destroyed) return;
    if (onInvalidate) onInvalidate();
  }

  function dispose() {
    if (destroyed) return;
    destroyed = true;
    state.destroyed = true;
    if (root.parent) root.parent.remove(root);
    disposeOwned();
    roads = [];
    roadPoints = [];
    totalVehicles = 0;
    vehicleRoadIndex = [];
    vehiclePhase = [];
    vehicleMesh = null;
  }

  scene.add(root);

  // Start empty; caller pushes live numbers with setData().
  rebuild([]);

  return { setData, update, dispose, getStats, setMotion, invalidate };
}
