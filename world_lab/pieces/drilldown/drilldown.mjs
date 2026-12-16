// Drilldown: region drill-down with a frame budget (the world's "click a region" transition).
// Pure transition model plus the list/opacity rules a scene needs: from the map into one region's
// detail view (its units, quests and fires from the snapshot, the other regions dimmed and frozen)
// and back to the exact map state. A transition is frame-counted, never time-based: each advance(1)
// is one drawn frame, an enter leg takes enterFrames frames and an exit leg exitFrames, each leg
// inside frameBudget (default 18 + 12, so the default round trip also fits the 30 budget; a caller
// who sets both legs to the budget gets a round trip of twice it — the budget is per leg, and
// repeated interrupt/reverse cycles each stay in budget per leg). Nothing here owns a render loop, a scene or a renderer:
// the scene owner steps advance() once per frame its rest loop draws (see createDrilldownDriver),
// and applyDrilldownOpacity takes the three.js groups passed in. No DOM, no three import, no I/O.

import { REGIONS, REGION_IDS, COLLECTIONS, firesFrom } from '../../src/feed/contract.js';

export const FRAME_BUDGET = 30;
export const ENTER_FRAMES = 18;
export const EXIT_FRAMES = 12;
export const DEFAULT_DIM_OPACITY = 0.18;

function assertRegionId(id) {
  if (typeof id !== 'string') throw new TypeError(`region id must be a string (${JSON.stringify(id)})`);
  if (!REGION_IDS.includes(id)) throw new RangeError(`unknown region ${id} (known: ${REGION_IDS.join(', ')})`);
}

function intOption(name, value, fallback, min = 1) {
  if (value === undefined) return fallback;
  if (typeof value !== 'number') throw new TypeError(`${name} must be a number (${JSON.stringify(value)})`);
  if (!Number.isInteger(value) || value < min) {
    throw new RangeError(`${name} must be an integer >= ${min} (${value})`);
  }
  return value;
}

function collectionOf(snapshot, coll) {
  const v = snapshot[coll];
  if (v === undefined) return [];
  if (!Array.isArray(v)) throw new TypeError(`snapshot.${coll} must be an array`);
  return v;
}

function assertSnapshot(snapshot) {
  if (!snapshot || typeof snapshot !== 'object' || Array.isArray(snapshot)) {
    throw new TypeError('snapshot must be an object');
  }
}

// Smoothstep easing on a leg fraction: slow at both ends, 0.5 at the midpoint.
const ease = (t) => t * t * (3 - 2 * t);

/**
 * The detail lists of one region, straight from a snapshot: every collection filtered by the
 * record's own `region` field, fires derived by the contract's firesFrom and filtered the same
 * way (machine fires are attributed to R7 by that rule). Lists are frozen copies — the records
 * inside are shared with the snapshot and treated as read-only, as everywhere in the world feed.
 * A missing collection reads as [], a present non-array refuses.
 */
export function detailForRegion(snapshot, regionId) {
  assertRegionId(regionId);
  assertSnapshot(snapshot);
  const normalized = {};
  for (const coll of COLLECTIONS) normalized[coll] = collectionOf(snapshot, coll);
  // Null/non-object records cannot carry a region (and would crash firesFrom); they list nowhere.
  const clean = (arr) => arr.filter((r) => r !== null && typeof r === 'object');
  const fires = firesFrom({
    units: clean(normalized.units), meters: clean(normalized.meters),
    machines: clean(normalized.machines), quests: clean(normalized.quests),
  });
  const detail = { regionId, region: REGIONS.find((r) => r.id === regionId) };
  const counts = {};
  for (const coll of COLLECTIONS) {
    detail[coll] = Object.freeze(clean(normalized[coll]).filter((r) => r.region === regionId));
    counts[coll] = detail[coll].length;
  }
  detail.fires = Object.freeze(fires.filter((f) => f.region === regionId));
  counts.fires = detail.fires.length;
  detail.counts = Object.freeze(counts);
  return Object.freeze(detail);
}

/**
 * The bridge from a click to a region: the picking piece returns a unit id (or null), this maps
 * that id to the unit's region in the snapshot, returned as stored. A click that hit no unit —
 * a null id, or no id at all — is no region and returns null, as an unknown id (a click on empty
 * ground that a scene resolved to no unit) does. Only a PRESENT id that is not a string refuses
 * (TypeError); the snapshot is validated first, on every input.
 */
export function regionIdForUnit(snapshot, unitId) {
  assertSnapshot(snapshot);
  if (unitId === null || unitId === undefined) return null;
  if (typeof unitId !== 'string') throw new TypeError(`unit id must be a string (${JSON.stringify(unitId)})`);
  const found = collectionOf(snapshot, 'units').find((u) => u && u.id === unitId);
  return found ? (found.region ?? null) : null;
}

/**
 * The layout rect under a point: rects are the layout piece's `{id, x, y, w, h}` regions, the
 * left/top edges inclusive and the right/bottom exclusive, so neighbouring rects never both claim
 * an edge point. No rect under the point (or no rects) returns null. Malformed rects (no string
 * id, non-finite geometry) are skipped; the first containing rect wins.
 */
export function regionIdAtPoint(rects, x, y) {
  if (!Array.isArray(rects)) throw new TypeError('rects must be an array of {id, x, y, w, h}');
  if (typeof x !== 'number' || !Number.isFinite(x) || typeof y !== 'number' || !Number.isFinite(y)) {
    throw new TypeError(`point coordinates must be finite numbers (${x}, ${y})`);
  }
  for (const r of rects) {
    if (!r || typeof r.id !== 'string') continue;
    if (![r.x, r.y, r.w, r.h].every((v) => typeof v === 'number' && Number.isFinite(v))) continue;
    if (x >= r.x && x < r.x + r.w && y >= r.y && y < r.y + r.h) return r.id;
  }
  return null;
}

/**
 * The transition model. Modes: 'map' -> 'entering' -> 'detail' -> 'exiting' -> 'map'.
 * `progress` is the focus amount (0 at the map, 1 in detail); every other region's opacity is
 * lerped from 1 to dimOpacity by progress and every other region is frozen while progress > 0
 * or a leg is running. Interrupting a leg reverses it with a proportionally shorter leg (still
 * inside the budget); entering a different region while drilled in refuses — back() first.
 *
 * @param {object} [opts]
 * @param {number} [opts.frameBudget=30] Max drawn frames for any single transition leg.
 * @param {number} [opts.enterFrames=18] Frames for a full map -> detail leg (<= frameBudget).
 * @param {number} [opts.exitFrames=12] Frames for a full detail -> map leg (<= frameBudget).
 * @param {number} [opts.dimOpacity=0.18] Opacity of the non-focused regions in detail, in [0, 1].
 */
export function createDrilldown(opts = {}) {
  if (opts === null) opts = {};
  if (typeof opts !== 'object' || Array.isArray(opts)) throw new TypeError('createDrilldown options must be an object');
  const frameBudget = intOption('frameBudget', opts.frameBudget, FRAME_BUDGET);
  const enterFrames = intOption('enterFrames', opts.enterFrames, ENTER_FRAMES);
  const exitFrames = intOption('exitFrames', opts.exitFrames, EXIT_FRAMES);
  if (enterFrames > frameBudget) {
    throw new RangeError(`enterFrames ${enterFrames} exceeds frameBudget ${frameBudget}`);
  }
  if (exitFrames > frameBudget) {
    throw new RangeError(`exitFrames ${exitFrames} exceeds frameBudget ${frameBudget}`);
  }
  let dimOpacity = opts.dimOpacity === undefined ? DEFAULT_DIM_OPACITY : opts.dimOpacity;
  if (typeof dimOpacity !== 'number') throw new TypeError(`dimOpacity must be a number (${JSON.stringify(dimOpacity)})`);
  if (!Number.isFinite(dimOpacity) || dimOpacity < 0 || dimOpacity > 1) {
    throw new RangeError(`dimOpacity must be between 0 and 1 (${dimOpacity})`);
  }

  let mode = 'map';
  let regionId = null;
  let detail = null;
  let progress = 0;
  let leg = null; // {kind: 'enter'|'exit', total, step, from, to}

  function state() {
    return {
      mode,
      regionId,
      progress,
      frame: leg ? leg.step : 0,
      transitionFrames: leg ? leg.total : 0,
      detail,
    };
  }

  function startLeg(kind, from, to, total) {
    leg = { kind, total: Math.max(1, total), step: 0, from, to };
    mode = kind === 'enter' ? 'entering' : 'exiting';
    progress = from;
  }

  function settleLeg() {
    if (leg.kind === 'enter') {
      mode = 'detail';
      progress = 1;
    } else {
      mode = 'map';
      progress = 0;
      regionId = null;
      detail = null;
    }
    leg = null;
  }

  function opacityFor(id) {
    assertRegionId(id);
    if (id === regionId || progress <= 0) return 1;
    if (progress >= 1) return dimOpacity;
    return 1 - (1 - dimOpacity) * progress;
  }

  function isFrozen(id) {
    assertRegionId(id);
    if (mode === 'map' || regionId === null) return false;
    return id !== regionId;
  }

  return {
    get mode() { return mode; },
    get regionId() { return regionId; },
    get progress() { return progress; },
    get detail() { return detail; },
    get inTransition() { return mode === 'entering' || mode === 'exiting'; },
    get frameBudget() { return frameBudget; },
    get enterFrames() { return enterFrames; },
    get exitFrames() { return exitFrames; },
    get dimOpacity() { return dimOpacity; },
    state,
    opacityFor,
    isFrozen,

    /** Region ids currently dimmed-and-frozen (empty at the map). */
    frozenRegions() { return REGION_IDS.filter((id) => isFrozen(id)); },

    /**
     * Start (or resume) the trip into a region. From the map the detail lists are computed from
     * the snapshot now, so the panel data is ready for the whole leg. Re-entering the focused
     * region while entering/detail is a no-op; during an exit it resumes inward. A different
     * region while drilled in refuses.
     */
    enter(id, snapshot) {
      assertRegionId(id);
      if (mode === 'map') {
        const next = snapshot === undefined || snapshot === null ? null : detailForRegion(snapshot, id);
        regionId = id;
        detail = next;
        startLeg('enter', 0, 1, enterFrames);
      } else if (id === regionId) {
        if (mode === 'exiting') {
          if (snapshot !== undefined && snapshot !== null) detail = detailForRegion(snapshot, id);
          startLeg('enter', progress, 1, Math.ceil((1 - progress) * enterFrames));
        }
        // entering/detail: already on the way (or there) — a no-op that keeps the frame count.
      } else {
        throw new Error(`cannot enter ${id} while focused on ${regionId}: call back() first`);
      }
      return state();
    },

    /** Start (or reverse into) the trip back to the map. At the map it is a no-op. */
    back() {
      if (mode === 'map' || mode === 'exiting') return state();
      if (mode === 'entering') {
        startLeg('exit', progress, 0, Math.ceil(progress * exitFrames));
      } else {
        startLeg('exit', 1, 0, exitFrames);
      }
      return state();
    },

    /**
     * Advance the transition by `frames` drawn frames (default 1). Steps past a settle clamp:
     * once in detail or at the map, extra steps change nothing and draw nothing new.
     */
    advance(frames = 1) {
      if (typeof frames !== 'number') throw new TypeError(`frames must be a number (${JSON.stringify(frames)})`);
      if (!Number.isInteger(frames) || frames < 0) {
        throw new RangeError(`frames must be a non-negative integer (${frames})`);
      }
      for (let i = 0; i < frames && leg; i++) {
        leg.step += 1;
        if (leg.step >= leg.total) settleLeg();
        else progress = leg.from + (leg.to - leg.from) * ease(leg.step / leg.total);
      }
      return state();
    },
  };
}

/**
 * Apply a drilldown state to three.js scene objects: one group (or any Object3D) per region,
 * passed in as a Map or a plain object keyed by region id. Dimmed regions get their materials'
 * opacity set (transparent while dimmed, depthWrite back on at full opacity) and their nodes'
 * matrixAutoUpdate turned off (frozen); the focused region — and every region at the map — is
 * restored to full opacity, opaque, depth-write on, matrix updates on. Restore is to those
 * opaque defaults, not to each material's original settings — the world's materials are opaque
 * (the units layer's MeshBasicMaterial), and a scene with originally transparent materials
 * should not use this adapter on them. A single shared material across regions likewise cannot
 * be dimmed per region this way; that scene shape needs the units layer's per-instance colours
 * instead (see README CONTRACT ASK).
 */
export function applyDrilldownOpacity(objectsByRegion, drilldown) {
  if (!objectsByRegion || typeof objectsByRegion !== 'object') {
    throw new TypeError('objectsByRegion must be a Map or a plain object keyed by region id');
  }
  if (!drilldown || typeof drilldown.opacityFor !== 'function' || typeof drilldown.isFrozen !== 'function') {
    throw new TypeError('drilldown must expose opacityFor(id) and isFrozen(id)');
  }
  const entries = objectsByRegion instanceof Map ? [...objectsByRegion.entries()] : Object.entries(objectsByRegion);
  for (const [id, obj] of entries) {
    assertRegionId(id);
    if (!obj || (typeof obj !== 'object' && typeof obj !== 'function')) {
      throw new TypeError(`${id}: scene object required`);
    }
    const opacity = drilldown.opacityFor(id);
    const frozen = drilldown.isFrozen(id);
    const visit = (node) => {
      if (!node || typeof node !== 'object') return;
      if (node.material) {
        const mats = Array.isArray(node.material) ? node.material : [node.material];
        for (const m of mats) {
          if (!m || typeof m !== 'object') continue;
          if ('opacity' in m) m.opacity = opacity;
          if ('transparent' in m) m.transparent = opacity < 1;
          if ('depthWrite' in m) m.depthWrite = opacity >= 1;
        }
      }
      if ('matrixAutoUpdate' in node) {
        node.matrixAutoUpdate = !frozen;
        if (!frozen && typeof node.updateMatrix === 'function') node.updateMatrix();
      }
    };
    if (typeof obj.traverse === 'function') obj.traverse(visit);
    else visit(obj);
  }
  return objectsByRegion;
}

/**
 * Drive a drilldown through a rest render loop. The caller creates the loop with
 * `render: () => driver.frame()` (the closure runs after construction) and passes loop + draw;
 * draw(state) is the caller's own scene drawing — its scene/renderer/camera live in that closure,
 * typically `applyDrilldownOpacity(groups, drilldown)` then `renderer.render(scene, camera)`.
 * frame() advances the transition one step and draws when a frame exists, returning true while
 * transitioning so the rest loop keeps framing; settled, it draws only on invalidate() (a delta
 * for the focused region) and nothing at rest. Completed legs are recorded in stats() with their
 * drawn-frame counts. An interrupted leg is discarded from stats, not counted as completed.
 */
export function createDrilldownDriver({ drilldown, loop = null, draw } = {}) {
  if (!drilldown || typeof drilldown.enter !== 'function' || typeof drilldown.back !== 'function'
      || typeof drilldown.advance !== 'function' || typeof drilldown.state !== 'function') {
    throw new TypeError('drilldown must be a createDrilldown() controller');
  }
  if (typeof draw !== 'function') throw new TypeError('draw must be a function (state) => void');
  if (loop !== null && (typeof loop !== 'object' || typeof loop.invalidate !== 'function')) {
    throw new TypeError('loop must be a rest render loop (with invalidate()) or null');
  }

  let destroyed = false;
  let framesDrawn = 0;
  const transitions = [];
  let legKind = null;
  let legRegion = null;
  let legFrames = 0;

  function frame() {
    if (destroyed) return false;
    let st = drilldown.state();
    if (st.mode === 'entering' || st.mode === 'exiting') {
      const kind = st.mode === 'entering' ? 'enter' : 'exit';
      if (legKind !== null && legKind !== kind) legFrames = 0; // interrupted leg: not completed
      legKind = kind;
      legRegion = st.regionId;
      legFrames += 1;
      drilldown.advance(1);
      st = drilldown.state();
      if (st.mode === 'detail' || st.mode === 'map') {
        transitions.push({ kind: legKind, regionId: legRegion, frames: legFrames });
        legKind = null;
        legRegion = null;
        legFrames = 0;
      }
    }
    draw(st);
    framesDrawn += 1;
    return st.mode === 'entering' || st.mode === 'exiting';
  }

  return {
    get destroyed() { return destroyed; },
    frame,
    state: () => drilldown.state(),

    /**
     * Enter a region and schedule the first transition frame. A no-op enter (already entering
     * or in detail on that region) schedules nothing when no frame is already owed the leg's
     * next step — mid-leg the loop is already framing. A no-op after destroy().
     */
    enter(id, snapshot) {
      if (destroyed) return drilldown.state();
      const before = drilldown.state();
      const st = drilldown.enter(id, snapshot);
      const changed = before.mode !== st.mode || before.regionId !== st.regionId;
      // From the map/exiting a leg (re)starts: schedule. Mid-leg or settled no-ops: the loop
      // already has the leg's frames queued, or nothing is owed at all.
      if (loop && changed) loop.invalidate();
      return st;
    },

    /** Head back to the map; a map-level back schedules nothing, preserving 0 frames at rest. */
    back() {
      if (destroyed) return drilldown.state();
      const before = drilldown.state();
      const st = drilldown.back();
      if (loop && (st.mode === 'entering' || st.mode === 'exiting' || before.mode === 'detail')) {
        loop.invalidate();
      }
      return st;
    },

    /** A delta arrived: draw exactly one frame (the focused region's update; frozen regions are skipped by the caller via state). */
    invalidate() {
      if (destroyed || !loop) return false;
      return loop.invalidate();
    },

    /** Drawn-frame accounting: every frame() that reached draw(), plus each completed leg. */
    stats() {
      return {
        framesDrawn,
        transitions: transitions.map((t) => ({ ...t })),
        maxTransitionFrames: transitions.reduce((m, t) => Math.max(m, t.frames), 0),
      };
    },

    /** Stop drawing and scheduling. The caller's loop is not destroyed — it is the caller's. */
    destroy() { destroyed = true; },
  };
}
