// The composed scene: layout+units+fires+quests mounted terrain-free in ONE THREE.Scene,
// drawn only on change.
//
// Terrain-free means a flat ground plane: region rects become flat ground planes, units are
// boxes standing on y=0, fires are cones rising from y=0 and quests are flat markers — no
// heightmap anywhere. The four parts keep their own pieces' rules: units are the units
// piece's single InstancedMesh layer, fires are exactly the contract's derived set aged by
// the fires piece, quests are the quests piece's board, and region rects are the layout
// piece's treemap. This file only mounts them (canvas -> ground), marks the parts a delta
// can touch dirty, and owns every geometry/material it creates.
import * as THREE_NS from 'three';
import { applyDelta as applyContractDelta } from '../../src/feed/apply.js';
import { layout } from '../layout/layout.mjs';
import { createUnitLayer, sizeForUnit } from '../units/units.mjs';
import { fireState } from '../fires/fires.mjs';
import { questBoard } from '../quests/quests.mjs';
import { createRenderLoop } from '../rest/rest.js';
import {
  DEFAULT_GROUND_SCALE, PARTS, dirtyPartsForDelta, firePlacements, groundRect,
  questMarkers, regionColorFor, unitGroundPositions,
} from './plan.mjs';

// THREE members this piece uses; an injected THREE missing any is refused up front.
const REQUIRED_THREE = [
  'Scene', 'PerspectiveCamera', 'Group', 'InstancedMesh', 'InstancedBufferAttribute',
  'PlaneGeometry', 'ConeGeometry', 'CylinderGeometry', 'MeshBasicMaterial',
  'Matrix4', 'Vector3', 'Quaternion', 'Color',
];

const FIRE_COLORS = Object.freeze({ RED: 0xff4632, AMBER: 0xffb020 });
const FIRE_FALLBACK_COLOR = 0xffb020;
const QUEST_COLOR_BLOCKED = 0xe5484d;
const QUEST_COLOR_SITTING = 0xf5b942;
const QUEST_COLOR_OPEN = 0x7aa2f7;
const QUEST_COLOR_EMPTY = 0x555f6b;

/** Unit records of a snapshot by id (layout already refused unknown regions upstream). */
function unitById(snapshot) {
  const out = new Map();
  for (const u of Array.isArray(snapshot.units) ? snapshot.units : []) out.set(u.id, u);
  return out;
}

/**
 * Layout signature: region rects plus placed unit canvas positions. Two layouts with the same
 * signature move nothing on the ground, so fire/quest placements inside the rects stay valid.
 */
function layoutSig(lay) {
  return JSON.stringify([
    lay.regions.map((r) => [r.id, r.x, r.y, r.w, r.h]),
    lay.units.map((u) => [u.id, u.x, u.y]),
  ]);
}

/**
 * Compose one world scene.
 *
 * @param {object} opts
 * @param {object} opts.snapshot Contract snapshot the scene renders (held by reference after
 *   each successful delta; never mutated).
 * @param {{render: Function}} opts.renderer Caller-owned renderer: anything with
 *   `render(scene, camera)` (a real WebGLRenderer or a counting fake). Never disposed here.
 * @param {object} [opts.camera] Caller camera; a default perspective camera above the ground
 *   centre is built when omitted. Never disposed here.
 * @param {object} [opts.scene] Caller THREE.Scene to mount into; a new one is created when
 *   omitted. The four groups are removed again by `dispose()`.
 * @param {object} [opts.THREE] Injected three module (defaults to the pinned `three` import);
 *   the units layer receives the same object.
 * @param {{requestFrame: Function, cancelFrame: Function}} [opts.clock] Manual clock
 *   (`createManualClock` from the rest piece) driving the render loop headless.
 * @param {object} [opts.loopEnv] Extra rest-loop env (requestFrame/cancelFrame/visibility…);
 *   wins over `clock`. Without either, the global rAF pair is used (a host with none and no
 *   injection is refused by the loop).
 * @param {object} [opts.layout] Layout options forwarded to `layout()` (width/height/seed/radius).
 * @param {number} [opts.scale] Canvas-per-ground divisor (default the layout disc radius).
 * @returns {object} the world scene handle (see README API)
 */
export function createWorldScene(opts = {}) {
  const options = opts ?? {};
  if (!options.snapshot || typeof options.snapshot !== 'object' || Array.isArray(options.snapshot)) {
    throw new TypeError('createWorldScene: snapshot is required and must be an object');
  }
  if (!options.renderer || typeof options.renderer.render !== 'function') {
    throw new TypeError('createWorldScene: renderer.render is required (pass a renderer or a counting fake with render(scene, camera))');
  }
  const T = options.THREE ?? THREE_NS;
  for (const key of REQUIRED_THREE) {
    if (!T || typeof T[key] !== 'function') throw new TypeError(`createWorldScene: THREE.${key} is required`);
  }
  if (options.scene !== undefined && (!options.scene || typeof options.scene.add !== 'function' || typeof options.scene.remove !== 'function')) {
    throw new TypeError('createWorldScene: scene must be a THREE.Scene-like object with add/remove');
  }
  const layoutOpts = options.layout ?? {};
  const ground = {
    width: layoutOpts.width ?? 1200,
    height: layoutOpts.height ?? 800,
    scale: options.scale ?? DEFAULT_GROUND_SCALE,
  };

  // Resolve and validate the loop env before any THREE object exists: a host with no rAF and
  // no injected clock/env is refused here, not halfway through construction.
  const env = {};
  if (options.clock !== undefined && options.clock !== null) {
    if (typeof options.clock.requestFrame !== 'function' || typeof options.clock.cancelFrame !== 'function') {
      throw new TypeError('createWorldScene: clock must provide requestFrame and cancelFrame');
    }
    env.requestFrame = options.clock.requestFrame;
    env.cancelFrame = options.clock.cancelFrame;
  }
  Object.assign(env, options.loopEnv ?? {});
  for (const name of ['requestFrame', 'cancelFrame', 'isHidden', 'isOnScreen', 'onVisibilityChange', 'onIntersectionChange']) {
    if (env[name] !== undefined && typeof env[name] !== 'function') {
      throw new TypeError(`createWorldScene: ${name} must be a function`);
    }
  }
  if (env.requestFrame === undefined && typeof globalThis.requestAnimationFrame !== 'function') {
    throw new TypeError('createWorldScene: requestFrame is required: this host has no requestAnimationFrame (pass clock or loopEnv)');
  }

  // Pure first: every derivation that can refuse (layout capacity, a fire region with no rect,
  // duplicate unit ids) runs before a single THREE object exists or the caller's scene is touched.
  let currentSnap = options.snapshot;
  let lastLayout = layout(currentSnap, layoutOpts);
  const groundOf = (lay) => unitGroundPositions(lay, ground);
  const to3D = (lay, snap) => {
    const byId = unitById(snap);
    const out = new Map();
    for (const [id, [x, z]] of groundOf(lay)) out.set(id, [x, (sizeForUnit(byId.get(id)) ?? 1) / 2, z]);
    return out;
  };
  const fires = fireState();
  const initialFires = fires.update(currentSnap, currentSnap.at);
  const initialPlacements = firePlacements(initialFires, lastLayout, ground);
  const initialMarkers = questMarkers(questBoard(currentSnap), lastLayout, ground);
  const unitLayer = createUnitLayer(T, currentSnap.units, to3D(lastLayout, currentSnap));

  const sceneObj = options.scene ?? new T.Scene();
  let cameraObj = options.camera;
  if (!cameraObj) {
    const dist = Math.max(ground.width / ground.scale, ground.height / ground.scale);
    // Near/far scale with the camera distance, so any positive ground scale stays framed.
    const reach = Math.hypot(dist * 0.9, dist * 1.05);
    cameraObj = new T.PerspectiveCamera(50, ground.width / ground.height, reach * 0.01, reach * 20);
    cameraObj.position.set(0, dist * 0.9, dist * 1.05);
    cameraObj.lookAt(0, 0, 0);
  }

  const _m = new T.Matrix4();
  const _p = new T.Vector3();
  const _q = new T.Quaternion();
  const _s = new T.Vector3();
  const _c = new T.Color();
  const capacities = new Map();

  function makeInstanced(geometry, material, capacity, name) {
    const mesh = new T.InstancedMesh(geometry, material, Math.max(1, capacity));
    mesh.name = name;
    mesh.count = 0;
    capacities.set(mesh, Math.max(1, capacity));
    if (typeof T.DynamicDrawUsage === 'number') mesh.instanceMatrix.setUsage(T.DynamicDrawUsage);
    return mesh;
  }

  /**
   * Grow an instanced mesh's buffers (doubling, same mesh object) when `needed` outgrows it.
   * Replaced buffers are left for the renderer's attribute cache, exactly as the units piece
   * does on append — `mesh.dispose()` at scene disposal frees the live buffers.
   */
  function ensureCapacity(mesh, needed) {
    const cap = capacities.get(mesh) ?? mesh.count;
    if (cap >= needed) return;
    const newCap = Math.max(needed, cap * 2, 1);
    const live = mesh.count;
    const newMatrix = new T.InstancedBufferAttribute(new Float32Array(newCap * 16), 16);
    if (typeof T.DynamicDrawUsage === 'number') newMatrix.setUsage(T.DynamicDrawUsage);
    if (live > 0) newMatrix.array.set(mesh.instanceMatrix.array.subarray(0, live * 16));
    mesh.instanceMatrix = newMatrix;
    if (mesh.instanceColor) {
      const newColor = new T.InstancedBufferAttribute(new Float32Array(newCap * 3).fill(1), 3);
      if (typeof T.DynamicDrawUsage === 'number') newColor.setUsage(T.DynamicDrawUsage);
      if (live > 0) newColor.array.set(mesh.instanceColor.array.subarray(0, live * 3));
      mesh.instanceColor = newColor;
    }
    capacities.set(mesh, newCap);
  }

  /**
   * Write every instance of `mesh` from [{x,y,z,sx,sy,sz,hex}] and register exactly those
   * slices (whole small buffers: 10 regions, ~24 fires, 10 quest markers).
   */
  function writeInstances(mesh, items) {
    ensureCapacity(mesh, items.length);
    mesh.count = items.length;
    items.forEach((it, i) => {
      _p.set(it.x, it.y, it.z);
      _q.identity();
      _s.set(it.sx, it.sy, it.sz);
      _m.compose(_p, _q, _s);
      mesh.setMatrixAt(i, _m);
      _c.setHex(it.hex);
      mesh.setColorAt(i, _c);
    });
    for (const attr of [mesh.instanceMatrix, mesh.instanceColor]) {
      if (!attr) continue;
      if (typeof attr.clearUpdateRanges === 'function') attr.clearUpdateRanges();
      if (typeof attr.addUpdateRange === 'function') {
        for (let i = 0; i < items.length; i += 1) attr.addUpdateRange(i * attr.itemSize, attr.itemSize);
      }
      attr.needsUpdate = true;
    }
  }

  unitLayer.mesh.name = 'unit-boxes';
  unitLayer.ringMesh.name = 'unit-rings';

  const regionGroup = new T.Group(); regionGroup.name = 'regions';
  const unitGroup = new T.Group(); unitGroup.name = 'units';
  const fireGroup = new T.Group(); fireGroup.name = 'fires';
  const questGroup = new T.Group(); questGroup.name = 'quests';

  const regionMesh = makeInstanced(
    new T.PlaneGeometry(1, 1).rotateX(-Math.PI / 2),
    new T.MeshBasicMaterial({ color: 0xffffff }),
    lastLayout.regions.length,
    'region-planes',
  );
  const fireMesh = makeInstanced(
    new T.ConeGeometry(0.45, 1.2, 8).translate(0, 0.6, 0),
    new T.MeshBasicMaterial({ color: 0xffffff }),
    Math.max(1, initialPlacements.length),
    'fire-cones',
  );
  const questMesh = makeInstanced(
    new T.CylinderGeometry(0.5, 0.5, 0.25, 16).translate(0, 0.125, 0),
    new T.MeshBasicMaterial({ color: 0xffffff }),
    lastLayout.regions.length,
    'quest-markers',
  );
  regionGroup.add(regionMesh);
  unitGroup.add(unitLayer.mesh, unitLayer.ringMesh);
  fireGroup.add(fireMesh);
  questGroup.add(questMesh);

  function writeRegions(lay) {
    writeInstances(regionMesh, lay.regions.map((r, i) => {
      const g = groundRect(r, ground);
      return { x: g.cx, y: 0, z: g.cz, sx: g.w, sy: 1, sz: g.d, hex: regionColorFor(r.id, i) };
    }));
  }
  function writeFires(placements) {
    writeInstances(fireMesh, placements.map((p) => ({
      x: p.x, y: p.y, z: p.z, sx: p.scale, sy: p.scale, sz: p.scale,
      hex: Object.hasOwn(FIRE_COLORS, p.level) ? FIRE_COLORS[p.level] : FIRE_FALLBACK_COLOR,
    })));
  }
  function writeQuests(markers) {
    writeInstances(questMesh, markers.map((m) => ({
      x: m.x, y: m.y, z: m.z, sx: m.scale, sy: 1, sz: m.scale,
      hex: m.heat >= 2 ? QUEST_COLOR_BLOCKED : m.heat >= 1 ? QUEST_COLOR_SITTING : m.heat > 0 ? QUEST_COLOR_OPEN : QUEST_COLOR_EMPTY,
    })));
  }

  writeRegions(lastLayout);
  writeFires(initialPlacements);
  writeQuests(initialMarkers);

  // State the flush reads: last applied layout/ground positions are the initial mount.
  let lastSig = layoutSig(lastLayout);
  let lastGroundPos = to3D(lastLayout, currentSnap);
  const pendingDirty = new Set();
  let pendingUnitOps = [];
  let pendingLayout = null;
  const flushes = { layout: 0, units: 0, fires: 0, quests: 0 };
  let disposed = false;

  /**
   * Rewrite only the dirty parts from the current snapshot. Runs inside the render callback,
   * before the draw, so any number of deltas coalesced into one frame still rebuild once.
   * The layout rewrite cascades to fires/quests only when the layout actually moved
   * (placements live inside region rects); an unchanged signature moves nothing.
   */
  function flushDirty() {
    if (disposed) return;
    const parts = PARTS.filter((p) => pendingDirty.has(p));
    if (parts.length === 0) return;
    // Compute everything first, write nothing yet: if the unit layer refuses (it validates
    // atomically before writing), the dirty set and the pending ops survive for the next
    // invalidate instead of being silently dropped mid-flush.
    let layoutChanged = false;
    let movedLayout = null;
    let movedSig = null;
    let computedLayout = null;
    let nextGroundPos = null;
    const positionOps = [];
    if (parts.includes('layout')) {
      const lay = pendingLayout ?? layout(currentSnap, layoutOpts);
      computedLayout = lay;
      const sig = layoutSig(lay);
      if (sig !== lastSig) {
        layoutChanged = true;
        movedLayout = lay;
        movedSig = sig;
        nextGroundPos = to3D(lay, currentSnap);
        for (const [id, spot] of nextGroundPos) {
          const prev = lastGroundPos.get(id);
          if (!prev || prev[0] !== spot[0] || prev[1] !== spot[1] || prev[2] !== spot[2]) {
            positionOps.push({ op: 'upsert', coll: 'units', id, value: { position: [...spot] } });
          }
        }
      } else {
        // Same slots: adopt the fresh layout object (equivalent rects), and reseat only the
        // height — a rating/score delta resizes the box, and its Y must follow to size/2 or
        // the box floats/sinks. XZ stays the last applied slot.
        nextGroundPos = new Map(lastGroundPos);
        if (parts.includes('units')) {
          for (const u of Array.isArray(currentSnap.units) ? currentSnap.units : []) {
            const prev = nextGroundPos.get(u.id);
            if (!prev) continue;
            const y = sizeForUnit(u) / 2;
            if (prev[1] !== y) {
              positionOps.push({ op: 'upsert', coll: 'units', id: u.id, value: { position: [prev[0], y, prev[2]] } });
              nextGroundPos.set(u.id, [prev[0], y, prev[2]]);
            }
          }
        }
      }
    }
    const unitOps = [...pendingUnitOps, ...positionOps];
    if (unitOps.length > 0) {
      unitLayer.apply(unitOps);
      pendingUnitOps = [];
      flushes.units += 1;
    }
    // Unit writes landed (or none were pending): commit the layout state and rewrite meshes.
    if (parts.includes('layout')) {
      pendingLayout = null;
      if (layoutChanged) {
        lastLayout = movedLayout;
        lastSig = movedSig;
        writeRegions(movedLayout);
        flushes.layout += 1;
      } else {
        lastLayout = computedLayout;
      }
      if (nextGroundPos) lastGroundPos = nextGroundPos;
    }
    if (parts.includes('fires') || layoutChanged) {
      const burning = fires.update(currentSnap, currentSnap.at);
      writeFires(firePlacements(burning, lastLayout, ground));
      flushes.fires += 1;
    }
    if (parts.includes('quests') || layoutChanged) {
      writeQuests(questMarkers(questBoard(currentSnap), lastLayout, ground));
      flushes.quests += 1;
    }
    for (const p of parts) pendingDirty.delete(p);
  }

  // The one loop (env already validated above, before any THREE object existed).
  const loop = createRenderLoop({
    ...env,
    render: () => {
      flushDirty();
      options.renderer.render(sceneObj, cameraObj);
    },
  });

  sceneObj.add(regionGroup, unitGroup, fireGroup, questGroup);
  const groups = { regions: regionGroup, units: unitGroup, fires: fireGroup, quests: questGroup };

  /** Schedule the single frame that draws pending work (a delta, camera move, hover…). */
  function invalidate() {
    if (disposed) return false;
    return loop.invalidate();
  }

  /**
   * Apply one contract delta through the reference `applyDelta`, mark only the parts it can
   * touch dirty, and invalidate once. A refused delta (bad schema, seq gap, layout overflow,
   * a fire with no region rect, a malformed unit op) changes nothing and schedules nothing.
   * An empty delta advances seq but schedules no frame. A stray `id` inside a unit upsert
   * value is stripped: the contract forces the op id (`apply.js`), and the unit layer gets
   * the same forced id instead of refusing a delta the contract accepted.
   * @param {object} delta contract Delta ({schema, at, seq, ops})
   * @returns {{seq: number, dirty: string[]}} the seq reached and the parts marked dirty
   */
  function applyDelta(delta) {
    if (disposed) throw new Error('createWorldScene: scene is disposed');
    const next = applyContractDelta(currentSnap, delta);
    const parts = dirtyPartsForDelta(delta);
    // Unit-layer refusals are pre-checked here, before commit: the reference apply accepts
    // an empty-string id and a non-object upsert value, but the unit layer (rightly) does
    // not — forwarding those would only explode at flush time, after the snapshot moved.
    for (const op of delta.ops) {
      if (op.coll !== 'units') continue;
      if (typeof op.id !== 'string' || op.id.length === 0) {
        throw new TypeError(`createWorldScene: units op id must be a non-empty string, got ${JSON.stringify(op.id)}`);
      }
      if (op.op === 'upsert' && op.value !== undefined
        && (!op.value || typeof op.value !== 'object' || Array.isArray(op.value))) {
        throw new TypeError(`createWorldScene: units upsert value for ${op.id} must be an object`);
      }
    }
    let nextLayout = null;
    if (parts.includes('layout')) nextLayout = layout(next, layoutOpts);
    if (parts.includes('fires')) {
      // Dry-run placement against the layout the flush will use: a fire with no rect is
      // refused here, while the scene is still untouched, never mid-frame.
      firePlacements(currentFiresOf(next), nextLayout ?? lastLayout, ground);
    }
    currentSnap = next;
    if (nextLayout) pendingLayout = nextLayout;
    for (const p of parts) pendingDirty.add(p);
    for (const op of delta.ops) {
      if (op.coll !== 'units') continue;
      if (op.op === 'remove') {
        pendingUnitOps.push({ op: 'remove', coll: 'units', id: op.id });
      } else {
        const value = { ...(op.value ?? {}) };
        delete value.id; // the contract forces the op id; the unit layer must see the same id
        pendingUnitOps.push({ op: 'upsert', coll: 'units', id: op.id, value });
      }
    }
    if (parts.length === 0) return { seq: next.seq, dirty: [] };
    invalidate();
    return { seq: next.seq, dirty: [...parts] };
  }

  /** Derived fires of a snapshot, via the fires piece's own state shape (size placeholder). */
  function currentFiresOf(snap) {
    // Placement only needs id/region/level here; the flush recomputes real sizes by ageing.
    const state = fireState();
    return state.update(snap, snap.at);
  }

  /**
   * Free everything this scene created: destroy the loop, remove the four groups from the
   * scene, and dispose every owned geometry, material and instanced mesh exactly once.
   * The caller's renderer, camera and scene are not disposed. Idempotent; a dispose that
   * throws does not stop the others (the rest loop's destroy precedent).
   */
  function dispose() {
    if (disposed) return;
    disposed = true;
    const attempt = (fn) => { try { fn(); } catch { /* keep freeing the rest */ } };
    attempt(() => loop.destroy());
    pendingDirty.clear();
    pendingUnitOps = [];
    pendingLayout = null;
    for (const g of Object.values(groups)) attempt(() => sceneObj.remove(g));
    const meshes = [regionMesh, unitLayer.mesh, unitLayer.ringMesh, fireMesh, questMesh];
    const geos = new Set();
    const mats = new Set();
    for (const m of meshes) {
      if (m && m.geometry) geos.add(m.geometry);
      const list = m && Array.isArray(m.material) ? m.material : m && m.material ? [m.material] : [];
      for (const mt of list) mats.add(mt);
    }
    for (const m of meshes) attempt(() => { if (m && typeof m.dispose === 'function') m.dispose(); });
    for (const g of geos) attempt(() => g.dispose());
    for (const mt of mats) attempt(() => mt.dispose());
  }

  return {
    scene: sceneObj,
    camera: cameraObj,
    renderer: options.renderer,
    groups,
    unitLayer,
    regionMesh,
    fireMesh,
    questMesh,
    get snapshot() { return currentSnap; },
    get framesRendered() { return loop.framesRendered; },
    get disposed() { return disposed; },
    loopPending() { return loop.pending; },
    stats() {
      return {
        framesRendered: loop.framesRendered,
        invalidations: loop.stats().invalidations,
        coalesced: loop.stats().coalesced,
        flushes: { ...flushes },
        dirty: PARTS.filter((p) => pendingDirty.has(p)),
      };
    },
    invalidate,
    applyDelta,
    dispose,
  };
}
