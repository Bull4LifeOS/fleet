// L17 stations: one code-built station per machine, each with three glowing gauge
// columns (CPU, GPU, RAM) and a status beacon; a station whose machine is not ok
// turns dark and lights a red beacon. Standalone three.js r186 (WebGL2) module with
// no global state, no network and no hub data: the host passes the machine rows in
// through setData(data) and calls update(dt) while the scene is animating.
//
// Study recipe credits (all MIT, three.js r186, fetched/reported 2026-12-16):
//   studies/world-a-a8-landmarks-code-r1.md section 3 #1/#2, section 4 Recipes #1-2,
//   section 5: code-built low-poly primitives, InstancedMesh per repeated part class
//   (one draw call each), sphere placement normal * radius + lookAt/roll once at
//   placement, rest-gated updates.
//   studies/world-a-a7-perf-lite-r1.md section 2 Recipe 1: render-on-demand loop
//   (dirty flag, animating flag, maxDeltaMs; held world_lab/pieces/rest/rest.js).
//   studies/world-a-a9-showcase-refs-r1.md section 3 (tiny-planet, MIT): golden key
//   light + ACES tone mapping in the demo; studies/world-a-a2-atmosphere-light-r2.md
//   section 4: warm sodium/amber emissive palette.
//   three.js r186 sources: InstancedMesh.js, CylinderGeometry.js, SphereGeometry.js,
//   ExtrudeGeometry.js, Shape.js, Vector2.js, Vector3.js, Quaternion.js, Matrix4.js,
//   Color.js, MeshStandardMaterial.js, MeshBasicMaterial.js (MIT).
//
// Data shape passed to setData(data):
//   [{ name: string, cpu: 0..1, gpu: 0..1, ram: 0..1, ok: boolean }]
//   cpu/gpu/ram are clamped to [0, 1]; rows with non-finite gauges or a non-boolean
//   ok are dropped and counted in getStats().dropped. A missing/blank name falls back
//   to `station-<n>`; names key stations across setData calls so same-name rows ease
//   from their previous gauge heights instead of popping.
//
// The piece owns no animation loop: the host calls update(dt) from its render-on-
// demand loop, and stops scheduling frames once update(dt) returns false (after the
// short settle that follows setData, or after setMotion(false)).

import * as THREE from 'three';

const DEG = Math.PI / 180;
const TWO_PI = Math.PI * 2;
const SETTLE_SECONDS = 0.75;
const STOP_SETTLE_SECONDS = 0.2;

// Footprint scale, sized for a planet of radius 1: one station sits on a deck whose
// largest dimension is 0.052..0.116 across at scale 1 (never over 0.12 across).
const CELL = 0.023;
const STATION_HALF = 0.0105;
const DECK_PAD = 0.005;
const MIN_DECK = 0.052;
const MAX_ACROSS = 0.116;
const CHAMFER = 0.006;
const RIM_WIDTH = 0.0016;
const RIM_HEIGHT = 0.0008;
const DECK_BOTTOM = -0.0015;
const DECK_THICKNESS = 0.0026;
const DECK_TOP = DECK_BOTTOM + DECK_THICKNESS;

// Station-local heights (metres in local units, y up from the station base bottom).
const BASE_HEIGHT = 0.0032;
const TRIM_TOP = 0.0039;
const CORE_Z = -0.0024;
const CORE_HEIGHT = 0.010;
const CORE_TOP = TRIM_TOP + CORE_HEIGHT;
const COLUMN_X = [-0.0042, 0, 0.0042];
const COLUMN_Z = 0.0032;
const TUBE_BASE = TRIM_TOP + 0.003;
const TUBE_HEIGHT = 0.018;
const TUBE_TOP = TUBE_BASE + TUBE_HEIGHT;
const MIN_FILL = 0.002;
const MAX_FILL = 0.0168;
const MAST_HEIGHT = 0.015;
const BEACON_Y = CORE_TOP + MAST_HEIGHT + 0.0017;

// Colours. CPU amber, GPU cyan, RAM green; healthy beacons warm gold, failed beacons
// red; failed station bodies lerp to near-black.
const GAUGE_HEX = [0xffb347, 0x4fd8ff, 0x6dff8f];
const OK_BEACON_HEX = 0xffd98a;
const DOWN_BEACON_HEX = 0xff2f24;
const OK_BAND_HEX = 0xffb45e;
const DOWN_BAND_HEX = 0x1a0c08;
const BASE_OK_HEX = 0x465066;
const BASE_DOWN_HEX = 0x14181f;
const TRIM_OK_HEX = 0xb8894a;
const TRIM_DOWN_HEX = 0x2a231b;
const CORE_OK_HEX = 0x2b3648;
const CORE_DOWN_HEX = 0x111419;
const MANIFOLD_OK_HEX = 0x364152;
const MANIFOLD_DOWN_HEX = 0x13161c;
const COLLAR_OK_HEX = 0x6d7f99;
const COLLAR_DOWN_HEX = 0x1a1d24;
const MAST_OK_HEX = 0x55657c;
const MAST_DOWN_HEX = 0x1b1f27;
const FILL_DOWN_HEX = 0x1a0c0a;

function finiteNumber(value) {
  return typeof value === 'number' && Number.isFinite(value);
}

function clamp(value, lo, hi) {
  return value < lo ? lo : value > hi ? hi : value;
}

/**
 * Convert latitude/longitude degrees to a unit vector on the sphere.
 * `lat`/`lon` are degrees; y = sin(lat) matches three.js's +Y up convention.
 */
export function latLonToUnit(lat, lon, out = new THREE.Vector3()) {
  const la = lat * DEG;
  const lo = lon * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/** 32-bit FNV-1a string hash, used to phase beacons deterministically by name. */
function hashString(text) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

/**
 * Validate and normalise machine rows. Returns `{ stations, raw, dropped }` where
 * every station has `{ key, name, occurrence, cpu, gpu, ram, ok }`; gauges are
 * clamped to 0..1, duplicate names get occurrence suffixes, and rows with missing
 * or non-finite gauges / non-boolean ok are dropped rather than quietly zeroed.
 */
export function normalizeStations(data) {
  const rows = Array.isArray(data) ? data : [];
  const stations = [];
  const counts = new Map();
  let dropped = 0;
  for (let i = 0; i < rows.length; i++) {
    const row = rows[i];
    if (!row || typeof row !== 'object' || Array.isArray(row)) { dropped++; continue; }
    if (!finiteNumber(row.cpu) || !finiteNumber(row.gpu) || !finiteNumber(row.ram)) { dropped++; continue; }
    if (typeof row.ok !== 'boolean') { dropped++; continue; }
    const name = typeof row.name === 'string' && row.name.trim().length > 0
      ? row.name.trim()
      : `station-${i + 1}`;
    const occurrence = counts.get(name) || 0;
    counts.set(name, occurrence + 1);
    stations.push({
      key: `${name}#${occurrence}`,
      name,
      occurrence,
      cpu: clamp(row.cpu, 0, 1),
      gpu: clamp(row.gpu, 0, 1),
      ram: clamp(row.ram, 0, 1),
      ok: row.ok,
    });
  }
  return { stations, raw: rows.length, dropped };
}

/**
 * Render-on-demand controller (the held rest.js pattern, see
 * studies/world-a-a7-perf-lite-r1.md §2 Recipe 1): schedules a frame only on
 * invalidate() or while the render callback returns true / animating is set.
 * Keeps a `continuing` flag, validates maxDeltaMs, and counts rendered frames.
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

  /** Cancel a queued frame and clear pending dirty state before a sync benchmark. */
  function cancelPending() {
    if (rafId !== null) cancelFrame(rafId);
    rafId = null;
    lastNow = null;
    dirty = false;
    continuing = false;
  }

  /** Draw one frame synchronously without scheduling rAF; returns its result/frame. */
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

function countTriangles(geometry) {
  if (!geometry) return 0;
  if (geometry.index) return geometry.index.count / 3;
  const pos = geometry.attributes && geometry.attributes.position;
  return pos ? pos.count / 3 : 0;
}

/**
 * Station layout on one deck: a centered grid of `count` slots, deck dimensions
 * that grow with the grid, and a fit factor that keeps the deck at most
 * MAX_ACROSS across (so the piece never grows wider than its region).
 */
function computeLayout(count) {
  if (count <= 0) {
    return { cols: 0, rows: 0, deckW: MIN_DECK, deckD: MIN_DECK, scale: 1, across: MIN_DECK, positions: [] };
  }
  const cols = Math.ceil(Math.sqrt(count));
  const rows = Math.ceil(count / cols);
  const deckW = Math.max(MIN_DECK, (cols - 1) * CELL + 2 * STATION_HALF + 2 * DECK_PAD);
  const deckD = Math.max(MIN_DECK, (rows - 1) * CELL + 2 * STATION_HALF + 2 * DECK_PAD);
  const maxDim = Math.max(deckW, deckD);
  const scale = maxDim > MAX_ACROSS ? MAX_ACROSS / maxDim : 1;
  const positions = [];
  for (let i = 0; i < count; i++) {
    const col = i % cols;
    const row = Math.floor(i / cols);
    positions.push({
      x: (col - (cols - 1) / 2) * CELL,
      z: (row - (rows - 1) / 2) * CELL,
    });
  }
  return { cols, rows, deckW, deckD, scale, across: maxDim * scale, positions };
}

/** Eight-point chamfered rectangle for the deck body (counter-clockwise). */
function chamferedPoints(width, depth, chamfer) {
  const hw = width / 2;
  const hd = depth / 2;
  const c = Math.min(chamfer, hw * 0.45, hd * 0.45);
  return [
    [-hw + c, -hd], [hw - c, -hd], [hw, -hd + c], [hw, hd - c],
    [hw - c, hd], [-hw + c, hd], [-hw, hd - c], [-hw, -hd + c],
  ];
}

function shapeFromPoints(points, ShapeClass = THREE.Shape) {
  const shape = new ShapeClass();
  shape.moveTo(points[0][0], points[0][1]);
  for (let i = 1; i < points.length; i++) shape.lineTo(points[i][0], points[i][1]);
  shape.closePath();
  return shape;
}

/** Extruded chamfered deck slab, rotated to lie in XZ with thickness along +Y. */
function buildDeckGeometry(width, depth, thickness) {
  const shape = shapeFromPoints(chamferedPoints(width, depth, CHAMFER));
  const geo = new THREE.ExtrudeGeometry(shape, { depth: thickness, bevelEnabled: false, curveSegments: 1 });
  geo.rotateX(-Math.PI / 2);
  return geo;
}

/** Extruded glowing frame around the deck perimeter (outer shape with an inner hole). */
function buildRimGeometry(width, depth) {
  const outerW = Math.max(0.02, width - 0.006);
  const outerD = Math.max(0.02, depth - 0.006);
  const outer = shapeFromPoints(chamferedPoints(outerW, outerD, CHAMFER * 0.7));
  const innerW = Math.max(0.01, outerW - 2 * RIM_WIDTH);
  const innerD = Math.max(0.01, outerD - 2 * RIM_WIDTH);
  const hole = shapeFromPoints(
    chamferedPoints(innerW, innerD, Math.max(0.001, CHAMFER * 0.7 - RIM_WIDTH)).reverse(),
    THREE.Path,
  );
  outer.holes.push(hole);
  const geo = new THREE.ExtrudeGeometry(outer, { depth: RIM_HEIGHT, bevelEnabled: false, curveSegments: 1 });
  geo.rotateX(-Math.PI / 2);
  return geo;
}

/**
 * Add the L17 Stations piece to a scene.
 *
 * `opts`: `{ lat?: number, lon?: number, scale?: number, planetRadius?: number,
 * lite?: boolean, onInvalidate?: () => void, onLite?: (flag) => void }`.
 * Returns `{ setData(data), update(dt), dispose() }` plus `setMotion`, `setLite`,
 * `getLite`, `invalidate` and `getStats`.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const onLite = typeof options.onLite === 'function' ? options.onLite : null;

  const radius = finiteNumber(options.planetRadius)
    ? options.planetRadius
    : finiteNumber(options.radius) ? options.radius : 1;
  const lat = finiteNumber(options.lat) ? clamp(options.lat, -90, 90) : 18;
  const lon = finiteNumber(options.lon) ? options.lon : 32;
  const scaleOpt = finiteNumber(options.scale) && options.scale > 0 ? options.scale : 1;

  const root = new THREE.Group();
  root.name = 'l17-stations';
  const cluster = new THREE.Group();
  cluster.name = 'l17-stations-cluster';
  root.add(cluster);
  scene.add(root);

  // Place the deck on the sphere along its surface normal, once, then roll local +Z
  // toward the camera (when it has a position) so the gauge faces read on first view.
  const normal = latLonToUnit(lat, lon);
  root.position.copy(normal).multiplyScalar(radius);
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), normal);
  const camPos = camera && camera.position;
  if (camPos && finiteNumber(camPos.x) && finiteNumber(camPos.y) && finiteNumber(camPos.z)) {
    const localZ = new THREE.Vector3(0, 0, 1).applyQuaternion(q);
    const toCam = new THREE.Vector3(camPos.x, camPos.y, camPos.z).sub(root.position);
    toCam.addScaledVector(normal, -toCam.dot(normal));
    if (toCam.lengthSq() > 1e-10) {
      toCam.normalize();
      const cross = new THREE.Vector3().crossVectors(localZ, toCam);
      const angle = Math.atan2(cross.dot(normal), localZ.dot(toCam));
      if (Math.abs(angle) > 1e-8) {
        q.premultiply(new THREE.Quaternion().setFromAxisAngle(normal, angle));
      }
    }
  }
  root.quaternion.copy(q);

  const state = {
    scene, camera, destroyed: false,
    lite: Boolean(options.lite),
    motion: false,
    motionLeft: 0,
    time: 0,
    stations: [],
    rawCount: 0,
    accepted: 0,
    dropped: 0,
    layout: computeLayout(0),
    meshList: [],
    meshes: null,
    capacity: -1,
  };

  // Per-piece scratch objects (no shared mutable module state).
  const _m = new THREE.Matrix4();
  const _col = new THREE.Color();
  const _colB = new THREE.Color();
  const _fillCol = new THREE.Color();
  const _glowCol = new THREE.Color();
  const _beaconCol = new THREE.Color();

  function notify() {
    if (onInvalidate) onInvalidate();
  }

  function clearMeshes() {
    for (const item of state.meshList) {
      if (item.parent) item.parent.remove(item);
      if (item.geometry) item.geometry.dispose();
      if (item.material) item.material.dispose();
    }
    state.meshList = [];
    state.meshes = null;
  }

  function setInstanceTransform(mesh, index, px, py, pz, sx = 1, sy = 1, sz = 1) {
    _m.makeScale(sx, sy, sz);
    _m.setPosition(px, py, pz);
    mesh.setMatrixAt(index, _m);
  }

  function markMesh(mesh) {
    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
  }

  function makeInstanced(geometry, material, count, name) {
    const mesh = new THREE.InstancedMesh(geometry, material, count);
    mesh.name = name;
    mesh.count = count;
    mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    mesh.frustumCulled = false;
    cluster.add(mesh);
    state.meshList.push(mesh);
    return mesh;
  }

  function makeSimple(geometry, material, name) {
    const mesh = new THREE.Mesh(geometry, material);
    mesh.name = name;
    mesh.frustumCulled = false;
    cluster.add(mesh);
    state.meshList.push(mesh);
    return mesh;
  }

  /** Rebuild the deck and all instanced station parts for the current layout + lite. */
  function rebuildGeometry() {
    clearMeshes();
    const n = state.stations.length;
    const lite = state.lite;
    const layout = state.layout;
    cluster.scale.setScalar(layout.scale * scaleOpt);

    const deckGeo = buildDeckGeometry(layout.deckW, layout.deckD, DECK_THICKNESS);
    const deckMat = new THREE.MeshStandardMaterial({
      color: 0x202a3a, metalness: 0.72, roughness: 0.38,
      emissive: 0x0a0d14, emissiveIntensity: 0.35,
    });
    const deck = makeSimple(deckGeo, deckMat, 'l17-deck');
    deck.position.y = DECK_BOTTOM;

    const rimGeo = buildRimGeometry(layout.deckW, layout.deckD);
    const rimMat = new THREE.MeshBasicMaterial({ color: 0xf2b466, toneMapped: false });
    const rim = makeSimple(rimGeo, rimMat, 'l17-deck-rim');
    rim.position.y = DECK_TOP - 0.0002;

    state.meshes = { deck, rim, capacity: n };
    if (n <= 0) {
      state.capacity = 0;
      return;
    }

    const baseSeg = lite ? 6 : 6;
    const coreSeg = lite ? 6 : 8;
    const tubeSeg = lite ? 6 : 8;
    const bulbW = lite ? 6 : 8;
    const bulbH = lite ? 4 : 6;
    const haloW = lite ? 6 : 10;
    const haloH = lite ? 4 : 6;

    const standard = (extra) => new THREE.MeshStandardMaterial({
      color: 0xffffff, metalness: 0.74, roughness: 0.36, ...extra,
    });
    const basic = (extra) => new THREE.MeshBasicMaterial({
      color: 0xffffff, toneMapped: false, ...extra,
    });

    const meshes = {
      deck, rim, capacity: n,
      base: makeInstanced(new THREE.CylinderGeometry(0.0086, 0.0098, BASE_HEIGHT, baseSeg), standard(), n, 'l17-base'),
      trim: makeInstanced(new THREE.CylinderGeometry(0.0072, 0.008, 0.0007, baseSeg), standard({ roughness: 0.28 }), n, 'l17-base-trim'),
      core: makeInstanced(new THREE.CylinderGeometry(0.0044, 0.0062, CORE_HEIGHT, coreSeg), standard({ roughness: 0.3 }), n, 'l17-core'),
      band: makeInstanced(new THREE.CylinderGeometry(0.00535, 0.00535, 0.0014, coreSeg), basic(), n, 'l17-core-band'),
      manifold: makeInstanced(new THREE.BoxGeometry(0.0138, 0.004, 0.0048), standard({ roughness: 0.42 }), n, 'l17-manifold'),
      mast: makeInstanced(new THREE.CylinderGeometry(0.00045, 0.00065, MAST_HEIGHT, lite ? 4 : 6), standard(), n, 'l17-mast'),
      bulb: makeInstanced(new THREE.SphereGeometry(1, bulbW, bulbH), basic(), n, 'l17-beacon-bulb'),
      halo: makeInstanced(new THREE.SphereGeometry(1, haloW, haloH), basic({
        transparent: true, opacity: 0.34, blending: THREE.AdditiveBlending, depthWrite: false,
      }), n, 'l17-beacon-halo'),
      tube: makeInstanced(new THREE.CylinderGeometry(0.00175, 0.00175, TUBE_HEIGHT, tubeSeg), new THREE.MeshStandardMaterial({
        color: 0x0c1c2c, metalness: 0.25, roughness: 0.12,
        transparent: true, opacity: 0.34, depthWrite: false,
      }), n * 3, 'l17-gauge-tube'),
      fill: makeInstanced(new THREE.CylinderGeometry(0.00125, 0.00125, 1, tubeSeg), basic(), n * 3, 'l17-gauge-fill'),
      glow: makeInstanced(new THREE.CylinderGeometry(0.00235, 0.00235, 1, tubeSeg), basic({
        transparent: true, opacity: 0.2, blending: THREE.AdditiveBlending, depthWrite: false,
      }), n * 3, 'l17-gauge-glow'),
      cap: makeInstanced(new THREE.SphereGeometry(1, lite ? 6 : 8, lite ? 4 : 5), basic(), n * 3, 'l17-gauge-cap'),
      collar: makeInstanced(new THREE.CylinderGeometry(0.00225, 0.00225, 0.0009, tubeSeg), standard({ roughness: 0.3 }), n * 3, 'l17-gauge-collar'),
    };
    meshes.tube.renderOrder = 4;
    meshes.glow.renderOrder = 5;
    meshes.halo.renderOrder = 6;
    state.meshes = meshes;
    state.capacity = n;
  }

  function lerpColor(target, hexA, hexB, t) {
    target.setHex(hexA);
    _colB.setHex(hexB);
    return target.lerp(_colB, t);
  }

  /** Push every station's current values, health and beacon pulse into the instances. */
  function applyVisuals() {
    const meshes = state.meshes;
    const n = state.stations.length;
    if (!meshes || n <= 0) return;
    const awake = state.motion || state.motionLeft > 0;
    const baseY = DECK_TOP;

    for (let i = 0; i < n; i++) {
      const st = state.stations[i];
      const pos = state.layout.positions[i];
      const px = pos.x;
      const pz = pos.z;
      const down = 1 - st.health;

      // Body parts: fixed geometry positions; colour darkens with `down`.
      setInstanceTransform(meshes.base, i, px, baseY + BASE_HEIGHT / 2, pz);
      setInstanceTransform(meshes.trim, i, px, baseY + BASE_HEIGHT + 0.00035, pz);
      setInstanceTransform(meshes.core, i, px, baseY + TRIM_TOP + CORE_HEIGHT / 2, pz + CORE_Z);
      setInstanceTransform(meshes.band, i, px, baseY + TRIM_TOP + 0.007, pz + CORE_Z);
      setInstanceTransform(meshes.manifold, i, px, baseY + TRIM_TOP + 0.002, pz + 0.0024);
      setInstanceTransform(meshes.mast, i, px, baseY + CORE_TOP + MAST_HEIGHT / 2, pz + CORE_Z);

      meshes.base.setColorAt(i, lerpColor(_col, BASE_OK_HEX, BASE_DOWN_HEX, down));
      meshes.trim.setColorAt(i, lerpColor(_col, TRIM_OK_HEX, TRIM_DOWN_HEX, down));
      meshes.core.setColorAt(i, lerpColor(_col, CORE_OK_HEX, CORE_DOWN_HEX, down));
      meshes.manifold.setColorAt(i, lerpColor(_col, MANIFOLD_OK_HEX, MANIFOLD_DOWN_HEX, down));
      meshes.mast.setColorAt(i, lerpColor(_col, MAST_OK_HEX, MAST_DOWN_HEX, down));

      // Core band glows warm amber when healthy, goes dark when down.
      const bandBreath = awake ? 0.9 + 0.1 * Math.sin(state.time * 2.6 + st.phase * TWO_PI) : 1;
      lerpColor(_col, OK_BAND_HEX, DOWN_BAND_HEX, down).multiplyScalar(bandBreath);
      meshes.band.setColorAt(i, _col);

      // Beacon: warm gold when ok, bright red when down; pulses while awake.
      let pulse = 1;
      if (awake) {
        const fast = 0.5 + 0.5 * Math.sin(state.time * 7.2 + st.phase * TWO_PI);
        const slow = 0.5 + 0.5 * Math.sin(state.time * 2.2 + st.phase * TWO_PI);
        pulse = (0.88 + 0.12 * slow) * st.health + (0.3 + 0.7 * fast) * (1 - st.health);
      }
      const haloScale = (0.8 + 0.45 * down) * (awake ? (0.8 + 0.5 * pulse) : 1);
      const bulbIntensity = awake ? 0.45 + 0.55 * pulse : 1;
      const haloIntensity = (awake ? 0.25 + 0.75 * pulse : 1) * (0.35 + 0.65 * down);
      setInstanceTransform(meshes.bulb, i, px, baseY + BEACON_Y, pz + CORE_Z, 0.00185, 0.00185, 0.00185);
      setInstanceTransform(meshes.halo, i, px, baseY + BEACON_Y, pz + CORE_Z, 0.0034 * haloScale, 0.0034 * haloScale, 0.0034 * haloScale);
      lerpColor(_beaconCol, OK_BEACON_HEX, DOWN_BEACON_HEX, down);
      _col.copy(_beaconCol).multiplyScalar(bulbIntensity);
      meshes.bulb.setColorAt(i, _col);
      _col.copy(_beaconCol).multiplyScalar(haloIntensity);
      meshes.halo.setColorAt(i, _col);

      // Three gauge columns per station: CPU, GPU, RAM.
      const values = [st.curCpu, st.curGpu, st.curRam];
      const gaugeBreath = awake ? 0.92 + 0.08 * Math.sin(state.time * 3.1 + st.phase * TWO_PI) : 1;
      for (let k = 0; k < 3; k++) {
        const idx = i * 3 + k;
        const value = clamp(values[k], 0, 1);
        const h = MIN_FILL + value * (MAX_FILL - MIN_FILL);
        const cx = px + COLUMN_X[k];
        const cz = pz + COLUMN_Z;

        setInstanceTransform(meshes.tube, idx, cx, baseY + TUBE_BASE + TUBE_HEIGHT / 2, cz);
        setInstanceTransform(meshes.collar, idx, cx, baseY + TUBE_TOP + 0.0002, cz);
        setInstanceTransform(meshes.fill, idx, cx, baseY + TUBE_BASE + h / 2, cz, 1, h, 1);
        setInstanceTransform(meshes.glow, idx, cx, baseY + TUBE_BASE + h / 2, cz, 1, h, 1);
        setInstanceTransform(meshes.cap, idx, cx, baseY + TUBE_BASE + h, cz, 0.00185, 0.00185, 0.00185);

        lerpColor(_col, COLLAR_OK_HEX, COLLAR_DOWN_HEX, down);
        meshes.collar.setColorAt(idx, _col);

        const intensity = (0.55 + 0.45 * value) * gaugeBreath * st.health;
        _col.setHex(GAUGE_HEX[k]).multiplyScalar(intensity);
        lerpColor(_fillCol, FILL_DOWN_HEX, GAUGE_HEX[k], st.health);
        if (st.health > 0) _fillCol.copy(_col);
        meshes.fill.setColorAt(idx, _fillCol);
        meshes.cap.setColorAt(idx, _fillCol);

        _col.setHex(GAUGE_HEX[k]).multiplyScalar((0.45 + 0.45 * value) * gaugeBreath * st.health);
        _glowCol.copy(_col);
        meshes.glow.setColorAt(idx, _glowCol);
      }
    }

    markMesh(meshes.base);
    markMesh(meshes.trim);
    markMesh(meshes.core);
    markMesh(meshes.band);
    markMesh(meshes.manifold);
    markMesh(meshes.mast);
    markMesh(meshes.bulb);
    markMesh(meshes.halo);
    markMesh(meshes.tube);
    markMesh(meshes.fill);
    markMesh(meshes.glow);
    markMesh(meshes.cap);
    markMesh(meshes.collar);
  }

  function snapToTargets() {
    for (const st of state.stations) {
      st.curCpu = st.cpu;
      st.curGpu = st.gpu;
      st.curRam = st.ram;
      st.health = st.ok ? 1 : 0;
    }
  }

  /**
   * Replace the machine list. Same-name rows keep their current gauge heights and
   * ease to the new values; new rows rise from zero; removed rows disappear. A short
   * settle lets the gauges/beacons animate and then stops the loop.
   */
  function setData(data) {
    if (state.destroyed) return;
    const parsed = normalizeStations(data);
    state.rawCount = parsed.raw;
    state.dropped = parsed.dropped;
    state.accepted = parsed.stations.length;

    const previous = new Map();
    for (const st of state.stations) previous.set(st.key, st);

    const next = [];
    for (const row of parsed.stations) {
      const old = previous.get(row.key);
      const phase = ((hashString(row.key) % 1024) / 1024);
      if (old) {
        next.push({
          ...row,
          phase: old.phase,
          curCpu: old.curCpu,
          curGpu: old.curGpu,
          curRam: old.curRam,
          health: old.health,
        });
      } else {
        next.push({
          ...row,
          phase,
          curCpu: 0,
          curGpu: 0,
          curRam: 0,
          health: 0,
        });
      }
    }
    state.stations = next;

    const layout = computeLayout(next.length);
    const layoutChanged = layout.deckW !== state.layout.deckW || layout.deckD !== state.layout.deckD;
    state.layout = layout;
    state.motionLeft = Math.max(state.motionLeft, SETTLE_SECONDS);

    if (state.capacity !== next.length || layoutChanged) rebuildGeometry();
    else cluster.scale.setScalar(layout.scale * scaleOpt);
    applyVisuals();
    notify();
  }

  /**
   * Advance the gauge/beacon animation by `dt` seconds. Returns true only while
   * something still moves (settle after setData, or continuous motion via setMotion).
   */
  function update(dt) {
    if (state.destroyed) return false;
    const step = finiteNumber(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (!active) return false;
    if (step > 0) {
      state.time += step;
      const k = 1 - Math.exp(-step * 8.5);
      for (const st of state.stations) {
        st.curCpu += (st.cpu - st.curCpu) * k;
        st.curGpu += (st.gpu - st.curGpu) * k;
        st.curRam += (st.ram - st.curRam) * k;
        st.health += ((st.ok ? 1 : 0) - st.health) * k;
      }
      if (!state.motion) {
        state.motionLeft = Math.max(0, state.motionLeft - step);
        if (state.motionLeft <= 0) snapToTargets();
      }
    }
    applyVisuals();
    return state.motion || state.motionLeft > 0;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (state.motion) state.motionLeft = 0;
    else state.motionLeft = Math.max(state.motionLeft, STOP_SETTLE_SECONDS);
    notify();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return state.lite;
    const next = Boolean(flag);
    if (next === state.lite) return state.lite;
    state.lite = next;
    rebuildGeometry();
    applyVisuals();
    if (onLite) onLite(state.lite);
    notify();
    return state.lite;
  }

  function getLite() { return state.lite; }

  function invalidate() {
    if (!state.destroyed) notify();
  }

  function getStats() {
    if (state.destroyed) {
      return {
        total: 0, stationCount: 0, healthy: 0, down: 0,
        raw: state.rawCount, accepted: state.accepted, dropped: state.dropped,
        triangles: 0, drawCalls: 0,
        motion: false, time: state.time, motionLeft: 0,
        footprint: 0, lite: state.lite, destroyed: true,
      };
    }
    let triangles = 0;
    let drawCalls = 0;
    for (const mesh of state.meshList) {
      const tris = countTriangles(mesh.geometry);
      triangles += mesh.isInstancedMesh ? tris * mesh.count : tris;
      drawCalls += 1;
    }
    let healthy = 0;
    for (const st of state.stations) if (st.ok) healthy++;
    const total = state.stations.length;
    return {
      total,
      stationCount: total,
      healthy,
      down: total - healthy,
      raw: state.rawCount,
      accepted: state.accepted,
      dropped: state.dropped,
      triangles,
      drawCalls,
      motion: state.motion,
      time: state.time,
      motionLeft: state.motionLeft,
      footprint: state.layout.across * scaleOpt,
      lite: state.lite,
      destroyed: state.destroyed,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    state.motion = false;
    state.motionLeft = 0;
    state.stations = [];
    clearMeshes();
    if (root.parent) root.parent.remove(root);
    notify();
  }

  // Start with an empty deck (no stations yet); setData fills the slots.
  rebuildGeometry();
  if (onLite) onLite(state.lite);

  return {
    setData, update, dispose,
    setMotion, setLite, getLite, invalidate, getStats,
  };
}
