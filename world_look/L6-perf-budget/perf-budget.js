/**
 * L6 performance piece for the one-planet world (three.js r186, WebGL2).
 *
 * Why this exists: the lead's world must draw from real data, stay inside a fixed
 * draw-call / triangle budget on a shared laptop GPU, switch to a lighter tier when asked,
 * and render 0 frames at rest. This module provides:
 *   - addPiece(scene, camera, opts) -> { setData, update, dispose, ... }
 *     One InstancedMesh per mark kind per LOD bucket, camera-distance LOD, a lite flag,
 *     and data-driven transient motion that settles back to rest.
 *   - createOnDemandLoop({ render, ... })
 *     A dirty-flag + animating-flag rAF loop (Recipe 1 of
 *     studies/world-a-a7-perf-lite-r1.md, credited to world_lab/pieces/rest/rest.js).
 *   - BUDGET / computeBudget(...)
 *     The exported per-tier caps for the whole scene.
 *
 * The module carries no global mutable state, does no network I/O and knows no hub data:
 * the caller supplies every mark through setData(data).
 */
import {
  Color,
  ConeGeometry,
  Group,
  IcosahedronGeometry,
  InstancedMesh,
  MathUtils,
  Matrix4,
  MeshBasicMaterial,
  OctahedronGeometry,
  Quaternion,
  TorusGeometry,
  Vector3,
} from 'three';

const KINDS = Object.freeze(['region', 'unit', 'storm', 'rocket', 'beacon']);

/**
 * Whole-scene caps, split by tier. `baseTriangles` / one draw call are reserved for the
 * plain planet sphere the host scene draws; the piece's own meshes must fit the rest.
 */
export const BUDGET = Object.freeze({
  full: Object.freeze({
    pixelRatioCap: 1.5,
    lodBuckets: 2,
    maxDrawCalls: 12,
    maxTriangles: 32000,
    baseTriangles: 1620,
    perKind: Object.freeze({ region: 10, unit: 240, storm: 24, rocket: 60, beacon: 16 }),
  }),
  lite: Object.freeze({
    pixelRatioCap: 1.0,
    lodBuckets: 1,
    maxDrawCalls: 7,
    maxTriangles: 8000,
    baseTriangles: 320,
    perKind: Object.freeze({ region: 10, unit: 240, storm: 24, rocket: 60, beacon: 16 }),
  }),
});

const DEFAULT_COLORS = Object.freeze({
  region: '#ffcc66',
  unit: '#6ee7ff',
  storm: '#ff5a3c',
  rocket: '#ffb347',
  beacon: '#fff2cc',
});

const LEVEL_COLORS = Object.freeze({ RED: '#ff4d3d', AMBER: '#ffb347' });

/** Base radii (in planet radii) so each kind sits just above the plain sphere. */
const BASE_RADIUS = Object.freeze({
  region: 1.015,
  unit: 1.03,
  storm: 1.045,
  rocket: 1.03,
  beacon: 1.05,
});

/** Per-kind pulse amplitude/rate used only while the piece is moving. */
const PULSE = Object.freeze({
  region: Object.freeze({ amp: 0.03, rate: 2.1 }),
  unit: Object.freeze({ amp: 0.12, rate: 3.2 }),
  storm: Object.freeze({ amp: 0.14, rate: 4.0 }),
  rocket: Object.freeze({ amp: 0.0, rate: 0.0 }),
  beacon: Object.freeze({ amp: 0.08, rate: 2.6 }),
});

const UP = new Vector3(0, 1, 0);
const Z_AXIS = new Vector3(0, 0, 1);
const X_AXIS = new Vector3(1, 0, 0);
const EPS = 1e-5;

/**
 * Count triangles in a BufferGeometry: indexed or not. Used for budget accounting so the
 * stats follow the real geometry rather than a hand-typed constant.
 */
export function countTriangles(geometry) {
  const position = geometry.getAttribute('position');
  if (!position) return 0;
  if (geometry.index) return geometry.index.count / 3;
  return position.count / 3;
}

/**
 * Normalise raw input rows and apply the per-kind caps for the chosen tier.
 * Pure: returns accepted rows (in input order), dropped overflow count and per-kind counts.
 * Why: the budget must be visible before meshes are filled, and callers need to know when
 * data had to be trimmed to stay inside the scene budget.
 */
export function computeBudget(data, lite = false) {
  const rows = Array.isArray(data) ? data : [];
  const tier = BUDGET[lite ? 'lite' : 'full'];
  const counts = {};
  for (const kind of KINDS) counts[kind] = { accepted: 0, dropped: 0 };
  const accepted = [];
  let dropped = 0;
  let ignored = 0;
  for (const raw of rows) {
    const kind = raw && typeof raw === 'object' ? raw.kind : null;
    if (!KINDS.includes(kind)) {
      ignored++;
      continue;
    }
    if (counts[kind].accepted >= tier.perKind[kind]) {
      counts[kind].dropped++;
      dropped++;
      continue;
    }
    counts[kind].accepted++;
    accepted.push(raw);
  }
  return { accepted, dropped, ignored, counts, tier };
}

/** Convert a lat/lon pair in degrees to an outward unit normal on the sphere. */
function latLonToNormal(lat, lon, out = new Vector3()) {
  const safeLat = Math.max(-90, Math.min(90, Number.isFinite(lat) ? lat : 0));
  const phi = MathUtils.degToRad(90 - safeLat);
  const theta = MathUtils.degToRad(Number.isFinite(lon) ? lon : 0);
  const sinPhi = Math.sin(phi);
  return out.set(sinPhi * Math.cos(theta), Math.cos(phi), sinPhi * Math.sin(theta)).normalize();
}

/** Shortest-arc interpolation between two unit normals (slerp), including antipodes. */
function slerpNormals(a, b, t, out = new Vector3()) {
  const dot = Math.max(-1, Math.min(1, a.dot(b)));
  if (dot < -1 + 1e-6) {
    // Antipodal endpoints have no unique great circle; pick a deterministic perpendicular
    // meridian so the rocket still travels a valid half-circle instead of NaN matrices.
    let px;
    let py;
    let pz;
    if (Math.abs(a.x) < 0.9) {
      px = 0;
      py = -a.z;
      pz = a.y;
    } else {
      px = a.z;
      py = 0;
      pz = -a.x;
    }
    const plen = Math.hypot(px, py, pz) || 1;
    px /= plen;
    py /= plen;
    pz /= plen;
    const angle = Math.PI * t;
    const c = Math.cos(angle);
    const s = Math.sin(angle);
    return out.set(a.x * c + px * s, a.y * c + py * s, a.z * c + pz * s).normalize();
  }
  const omega = Math.acos(dot);
  if (omega < EPS) return out.copy(a).lerp(b, t).normalize();
  const sinOmega = Math.sin(omega);
  const wa = Math.sin((1 - t) * omega) / sinOmega;
  const wb = Math.sin(t * omega) / sinOmega;
  return out.copy(a).multiplyScalar(wa).addScaledVector(b, wb).normalize();
}

/**
 * Build the two-detail geometry for each kind once per piece.
 * Why two tiers: full mode splits near/far instances between hi and lo geometry; lite mode
 * renders every visible instance with the lo geometry so triangles and draw calls drop.
 */
function createGeometries() {
  return {
    region: {
      hi: new OctahedronGeometry(0.075, 1),
      lo: new OctahedronGeometry(0.075, 0),
    },
    unit: {
      hi: new IcosahedronGeometry(0.032, 1),
      lo: new IcosahedronGeometry(0.032, 0),
    },
    storm: {
      hi: new TorusGeometry(0.085, 0.02, 6, 14),
      lo: new TorusGeometry(0.085, 0.02, 4, 8),
    },
    rocket: {
      hi: new ConeGeometry(0.028, 0.11, 8),
      lo: new ConeGeometry(0.028, 0.11, 4),
    },
    beacon: {
      hi: new ConeGeometry(0.018, 0.16, 6),
      lo: new ConeGeometry(0.018, 0.16, 4),
    },
  };
}

/**
 * Create the piece and add its instanced meshes to `scene`.
 *
 * opts:
 *   lite          initial lite flag (default false)
 *   settleSeconds motion window after setData so the change is visible (default 0.4)
 *   onInvalidate  called when the caller's on-demand loop should schedule a frame
 *   onLite        called with (lite, tier) when the flag changes (host updates renderer/DPR)
 *   settleOnData  set false to skip the settle animation on setData (default true)
 *
 * The returned object always has setData(data), update(dt) and dispose(); it also exposes
 * setLite, getLite, setMotion, invalidate and getStats for the host.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') throw new TypeError('addPiece: scene is required');
  if (!camera || !camera.isCamera) throw new TypeError('addPiece: camera is required');

  const settleSeconds = Number.isFinite(opts.settleSeconds) ? Math.max(0, opts.settleSeconds) : 0.4;
  const settleOnData = opts.settleOnData !== false;
  const hostRenderer = opts.renderer && typeof opts.renderer.setPixelRatio === 'function' ? opts.renderer : null;
  const group = new Group();
  group.name = 'L6-perf-budget';
  scene.add(group);

  const geometries = createGeometries();
  const material = new MeshBasicMaterial({ toneMapped: false });
  const triangleCounts = {};
  const meshes = {};
  for (const kind of KINDS) {
    triangleCounts[kind] = {
      hi: countTriangles(geometries[kind].hi),
      lo: countTriangles(geometries[kind].lo),
    };
    meshes[kind] = { hi: null, lo: null };
  }

  const state = {
    lite: Boolean(opts.lite),
    moving: false,
    time: 0,
    motionLeft: 0,
    needsLayout: false,
    destroyed: false,
    items: [],
    dropped: 0,
    ignored: 0,
    rawCount: 0,
  };

  const tmpMatrix = new Matrix4();
  const tmpPos = new Vector3();
  const tmpQuat = new Quaternion();
  const tmpScale = new Vector3();
  const tmpNormal = new Vector3();
  const tmpAhead = new Vector3();
  const tmpToCam = new Vector3();
  const tmpSlope = new Vector3();

  /** Apply the tier's pixel-ratio cap to the host renderer when one was supplied. */
  function applyRendererTier() {
    if (!hostRenderer) return;
    const tier = BUDGET[state.lite ? 'lite' : 'full'];
    const dpr = typeof globalThis.devicePixelRatio === 'number' ? globalThis.devicePixelRatio : 1;
    hostRenderer.setPixelRatio(Math.min(dpr, tier.pixelRatioCap));
  }

  /** Lazily build a bucket's InstancedMesh so empty buckets never become scene objects. */
  function ensureMesh(kind, lod) {
    if (meshes[kind][lod]) return meshes[kind][lod];
    const cap = Math.max(BUDGET.full.perKind[kind], BUDGET.lite.perKind[kind]);
    const mesh = new InstancedMesh(geometries[kind][lod], material, cap);
    mesh.count = 0;
    mesh.visible = false;
    mesh.frustumCulled = false;
    mesh.name = `L6-${kind}-${lod}`;
    mesh.userData.kind = kind;
    mesh.userData.lod = lod;
    meshes[kind][lod] = mesh;
    group.add(mesh);
    return mesh;
  }

  /** Convert one accepted raw row into internal item state with precomputed normals. */
  function makeItem(raw, index) {
    const kind = raw.kind;
    const normal = latLonToNormal(raw.lat, raw.lon);
    const color = new Color();
    if (kind === 'storm' && (raw.level === 'RED' || raw.level === 'AMBER')) {
      color.set(LEVEL_COLORS[raw.level]);
    } else if (typeof raw.color === 'string' && raw.color.length > 0) {
      color.set(raw.color);
    } else {
      color.set(DEFAULT_COLORS[kind]);
    }
    const pulse = PULSE[kind];
    const item = {
      kind,
      id: raw.id ?? `${kind}-${index}`,
      normal,
      color,
      from: normal.clone(),
      to: null,
      radius: BASE_RADIUS[kind],
      progress: (index * 0.137) % 1,
      speed: Number.isFinite(raw.speed) ? raw.speed : 0.22,
      phase: (index * 0.61) % (Math.PI * 2),
      pulseAmp: pulse.amp,
      pulseRate: pulse.rate,
      bucket: 'cull',
      mesh: null,
      slot: -1,
    };
    if (kind === 'rocket') {
      if (raw.from && raw.to) {
        latLonToNormal(raw.from.lat, raw.from.lon, item.from);
        item.to = latLonToNormal(raw.to.lat, raw.to.lon, new Vector3());
      } else {
        // No route given: make a short arc from the item's position toward east.
        item.to = latLonToNormal(raw.lat, (Number.isFinite(raw.lon) ? raw.lon : 0) + 24, new Vector3());
      }
    }
    return item;
  }

  /**
   * Write the matrix for one item at the current time and place it in its mesh slot.
   * Why separate from placement: animation updates matrices in place without re-bucketing
   * every frame, keeping CPU cost bounded.
   */
  function writeItemMatrix(item) {
    const pulse = 1 + item.pulseAmp * Math.sin(state.time * item.pulseRate + item.phase);
    tmpScale.setScalar(pulse);
    tmpQuat.identity();
    if (item.kind === 'rocket') {
      const t = item.progress;
      slerpNormals(item.from, item.to, t, tmpNormal);
      const lift = 1 + Math.sin(Math.PI * t) * 0.16;
      tmpPos.copy(tmpNormal).multiplyScalar(BASE_RADIUS.rocket + lift - 1);
      // Point the cone along the arc tangent so the rocket reads as travelling.
      const aheadT = (t + 0.02) % 1;
      slerpNormals(item.from, item.to, aheadT, tmpAhead);
      tmpSlope.copy(tmpAhead).sub(tmpNormal);
      if (tmpSlope.lengthSq() < 1e-8) {
        // Degenerate tangent (e.g. at a pole): take an orthogonal axis instead.
        if (Math.abs(tmpNormal.y) < 0.9) tmpSlope.copy(tmpNormal).cross(UP);
        else tmpSlope.copy(tmpNormal).cross(X_AXIS);
      }
      if (tmpSlope.lengthSq() < 1e-8) tmpSlope.set(1, 0, 0);
      tmpSlope.normalize();
      tmpQuat.setFromUnitVectors(UP, tmpSlope);
    } else {
      tmpPos.copy(item.normal).multiplyScalar(item.radius);
      if (item.kind === 'storm') {
        // Torus lies in its XY plane; align its Z axis to the sphere normal (flat ring).
        tmpQuat.setFromUnitVectors(Z_AXIS, item.normal);
      } else {
        tmpQuat.setFromUnitVectors(UP, item.normal);
      }
    }
    tmpMatrix.compose(tmpPos, tmpQuat, tmpScale);
    if (item.mesh) item.mesh.setMatrixAt(item.slot, tmpMatrix);
  }

  /**
   * Recompute LOD buckets for every item from camera distance and facing, then fill the
   * instanced meshes. Full mode uses hi (near) + lo (far) buckets and culls the far
   * hemisphere; lite mode uses one lo bucket for all visible instances.
   */
  function refreshLayout() {
    if (state.destroyed) return;
    const tier = BUDGET[state.lite ? 'lite' : 'full'];
    const lite = state.lite;
    const camDist = camera.position.length();
    const nearDist = camDist * 0.83;
    // Front-facing sphere points top out at ~0.97 * camDist (limb tangent); cull the far
    // limb ring and back hemisphere so the budget only pays for readable marks.
    const midDist = camDist * 0.94;
    const counts = {};
    const colorTouched = new Set();
    for (const kind of KINDS) counts[kind] = { hi: 0, lo: 0 };
    for (const mesh of Object.values(meshes)) {
      for (const lod of ['hi', 'lo']) {
        if (mesh[lod]) mesh[lod].count = 0;
      }
    }
    for (const item of state.items) {
      // Rocket positions move along an arc; use the current position for LOD/facing.
      if (item.kind === 'rocket') {
        slerpNormals(item.from, item.to, item.progress, tmpNormal);
        tmpPos.copy(tmpNormal).multiplyScalar(BASE_RADIUS.rocket + Math.sin(Math.PI * item.progress) * 0.16);
      } else {
        tmpNormal.copy(item.normal);
        tmpPos.copy(item.normal).multiplyScalar(item.radius);
      }
      tmpToCam.subVectors(camera.position, tmpPos);
      const dist = tmpToCam.length();
      tmpToCam.divideScalar(dist || 1);
      const facing = tmpNormal.dot(tmpToCam);
      const prevMesh = item.mesh;
      const prevSlot = item.slot;
      item.mesh = null;
      item.slot = -1;
      if (facing <= -0.02) {
        item.bucket = 'cull';
        continue;
      }
      if (!lite && dist > midDist) {
        item.bucket = 'cull';
        continue;
      }
      const lod = lite ? 'lo' : dist <= nearDist ? 'hi' : 'lo';
      const slot = counts[item.kind][lod];
      if (slot >= tier.perKind[item.kind]) {
        item.bucket = 'cull';
        continue;
      }
      counts[item.kind][lod] = slot + 1;
      const mesh = ensureMesh(item.kind, lod);
      item.mesh = mesh;
      item.slot = slot;
      item.bucket = lod;
      writeItemMatrix(item);
      // Only re-upload the colour buffer when an item changes mesh/slot.
      if (prevMesh !== mesh || prevSlot !== slot) {
        mesh.setColorAt(slot, item.color);
        colorTouched.add(mesh);
      }
    }
    for (const mesh of colorTouched) {
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    }
    for (const kind of KINDS) {
      for (const lod of ['hi', 'lo']) {
        const mesh = meshes[kind][lod];
        if (!mesh) continue;
        mesh.count = counts[kind][lod];
        mesh.visible = mesh.count > 0;
        mesh.instanceMatrix.needsUpdate = true;
      }
    }
    state.needsLayout = false;
  }

  /** Update matrices of visible animated items in place (no bucket churn per frame). */
  function updateVisibleMatrices() {
    const touched = new Set();
    for (const item of state.items) {
      if (!item.mesh) continue;
      writeItemMatrix(item);
      touched.add(item.mesh);
    }
    for (const mesh of touched) mesh.instanceMatrix.needsUpdate = true;
  }

  /** Replace the data: validate, cap, lay out and wake the host loop. */
  function setData(data) {
    if (state.destroyed) return;
    const plan = computeBudget(data, state.lite);
    state.rawCount = Array.isArray(data) ? data.length : 0;
    state.dropped = plan.dropped;
    state.ignored = plan.ignored;
    state.items = plan.accepted.map((row, i) => makeItem(row, i));
    if (settleOnData) state.motionLeft = Math.max(state.motionLeft, settleSeconds);
    refreshLayout();
    opts.onInvalidate?.();
  }

  /**
   * Advance animation by dt seconds. Returns true while the piece is still moving so the
   * caller's loop schedules another frame; once it settles it returns false and the loop
   * goes to 0 frames at rest.
   */
  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    if (state.needsLayout) {
      refreshLayout();
      if (!state.moving && state.motionLeft <= 0) return false;
    }
    if (!state.moving && state.motionLeft <= 0) return false;
    state.time += step;
    let rocketMoved = false;
    if (state.moving) {
      for (const item of state.items) {
        if (item.kind === 'rocket') {
          item.progress = (item.progress + item.speed * step) % 1;
          rocketMoved = true;
        }
      }
    }
    // Moving rockets can cross LOD/facing thresholds; re-layout then so buckets and stats
    // stay truthful. Other kinds only pulse in place, so matrix updates suffice.
    if (rocketMoved) refreshLayout();
    else updateVisibleMatrices();
    if (!state.moving) state.motionLeft = Math.max(0, state.motionLeft - step);
    return state.moving || state.motionLeft > 0;
  }

  /** Toggle the lite flag; switches geometry tier, caps and wakes the host loop. */
  function setLite(flag) {
    if (state.destroyed) return false;
    const next = Boolean(flag);
    if (next === state.lite) return state.lite;
    state.lite = next;
    const capped = capItems(state.items, state.lite);
    if (capped.dropped > 0) {
      state.dropped += capped.dropped;
      state.items = capped.kept;
    }
    applyRendererTier();
    refreshLayout();
    opts.onLite?.(state.lite, BUDGET[state.lite ? 'lite' : 'full']);
    opts.onInvalidate?.();
    return state.lite;
  }

  /** Filter existing items against a tier's per-kind caps in input order. */
  function capItems(items, lite) {
    const tier = BUDGET[lite ? 'lite' : 'full'];
    const seen = {};
    const kept = [];
    let dropped = 0;
    for (const item of items) {
      const n = (seen[item.kind] || 0) + 1;
      if (n > tier.perKind[item.kind]) {
        dropped++;
        continue;
      }
      seen[item.kind] = n;
      kept.push(item);
    }
    return { kept, dropped };
  }

  /** Mark layout dirty (e.g. after moving the camera) and wake the host loop. */
  function invalidate() {
    if (state.destroyed) return;
    state.needsLayout = true;
    opts.onInvalidate?.();
  }

  /** Turn continuous movement on/off; turning it on wakes the loop, off lets it settle. */
  function setMotion(on) {
    if (state.destroyed) return false;
    state.moving = Boolean(on);
    if (state.moving) opts.onInvalidate?.();
    return state.moving;
  }

  /** Current lite flag. */
  function getLite() {
    return state.lite;
  }

  /**
   * Snapshot the budget and LOD accounting. Counts come from the live buckets, so the
   * numbers are what the scene will draw, not a plan estimate.
   */
  function getStats() {
    const tier = BUDGET[state.lite ? 'lite' : 'full'];
    const byKind = {};
    let visible = 0;
    let hi = 0;
    let lo = 0;
    let culled = 0;
    let triangles = 0;
    let drawCalls = 0;
    for (const kind of KINDS) {
      const kh = meshes[kind].hi ? meshes[kind].hi.count : 0;
      const kl = meshes[kind].lo ? meshes[kind].lo.count : 0;
      byKind[kind] = { hi: kh, lo: kl };
      hi += kh;
      lo += kl;
      visible += kh + kl;
      triangles += kh * triangleCounts[kind].hi + kl * triangleCounts[kind].lo;
      if (kh > 0) drawCalls++;
      if (kl > 0) drawCalls++;
    }
    for (const item of state.items) if (item.bucket === 'cull') culled++;
    const totalTriangles = triangles + tier.baseTriangles;
    const totalDrawCalls = drawCalls + 1;
    return {
      lite: state.lite,
      moving: state.moving,
      time: state.time,
      raw: state.rawCount,
      accepted: state.items.length,
      dropped: state.dropped,
      ignored: state.ignored,
      visible,
      culled,
      hi,
      lo,
      byKind,
      triangles,
      baseTriangles: tier.baseTriangles,
      totalTriangles,
      drawCalls,
      totalDrawCalls,
      budget: {
        maxTriangles: tier.maxTriangles,
        maxDrawCalls: tier.maxDrawCalls,
        pixelRatioCap: tier.pixelRatioCap,
        perKind: tier.perKind,
      },
      withinBudget: totalTriangles <= tier.maxTriangles && totalDrawCalls <= tier.maxDrawCalls,
      destroyed: state.destroyed,
    };
  }

  /** Remove the whole group, dispose geometry/material and make later calls no-ops. */
  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    state.items = [];
    if (group.parent) group.parent.remove(group);
    for (const kind of KINDS) {
      for (const lod of ['hi', 'lo']) {
        if (meshes[kind][lod]) {
          meshes[kind][lod].dispose();
          meshes[kind][lod] = null;
        }
      }
      geometries[kind].hi.dispose();
      geometries[kind].lo.dispose();
    }
    material.dispose();
  }

  // Apply the initial tier callback before the first frame so the host can sync DPR/shader.
  opts.onLite?.(state.lite, BUDGET[state.lite ? 'lite' : 'full']);

  return {
    setData,
    update,
    dispose,
    setLite,
    getLite,
    setMotion,
    invalidate,
    getStats,
    get group() {
      return group;
    },
  };
}

/**
 * Render-on-demand loop controller. Recipe 1 of studies/world-a-a7-perf-lite-r1.md,
 * following the semantics of world_lab/pieces/rest/rest.js: frames are scheduled only by
 * invalidate() or while the render callback returns true (or setAnimating(true) is set);
 * hidden/off-screen gates cancel pending work and the next frame after idle gets dt = 0.
 */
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
  let invalidations = 0;
  let coalesced = 0;

  /** Schedule one rAF tick if none is pending; returns true when this call scheduled. */
  function schedule() {
    if (destroyed || hidden || rafId !== null) return false;
    rafId = requestFrame(tick);
    return true;
  }

  /** One animation frame: clamp dt, clear dirty, render, and continue only if asked. */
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

  /** Mark dirty and request a frame; coalesces while a frame is pending. */
  function invalidate() {
    if (destroyed) return false;
    dirty = true;
    invalidations++;
    if (rafId !== null) {
      coalesced++;
      return false;
    }
    return schedule();
  }

  /** Continuous animation on/off; turning off drops a pending idle frame. */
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

  /** Hidden pages render nothing; unhiding resumes pending dirty/animation work. */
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

  /** Cancel any scheduled rAF without changing dirty/animation state (for sync benches). */
  function cancelPending() {
    if (rafId !== null) cancelFrame(rafId);
    rafId = null;
    lastNow = null;
  }

  /**
   * Run one render synchronously through the same path (for fixed-step benchmarks); it
   * never schedules an rAF tick, so callers control exactly how many frames run.
   */
  function renderOnce(dt = 0, now = lastNow === null ? 0 : lastNow + dt * 1000) {
    if (destroyed) return { result: undefined, frame: framesRendered };
    dirty = false;
    const frame = framesRendered;
    framesRendered++;
    lastNow = now;
    const result = render({ now, dt, frame });
    return { result, frame };
  }

  /** Stop all scheduling and cancel pending work; idempotent. */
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
    get framesRendered() {
      return framesRendered;
    },
    get pending() {
      return rafId !== null;
    },
    get dirty() {
      return dirty;
    },
    get animating() {
      return animating;
    },
    get hidden() {
      return hidden;
    },
    get destroyed() {
      return destroyed;
    },
    stats() {
      return { framesRendered, invalidations, coalesced, pending: rafId !== null, destroyed };
    },
  };
}
