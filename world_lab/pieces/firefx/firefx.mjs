// The fire effect layer (row W-world-g03 t_2612160316053e2724, 2026-12-16).
//
// pieces/fires decides WHICH fires exist (`{id, region, level, age_s, size, owner}`); this piece makes
// them look like fires for a few seconds and then leaves them still. One flame cone and one smoke puff
// per fire, drawn as two InstancedMeshes (one draw call each, never a mesh per fire), sized by the
// fire's age class and coloured by its kind.
//
// The rest rule is the point: an effect is only animated for SETTLE_MS after a fire appears or grows
// (ten percent bigger, or an age-class upgrade). After that window the state reports not-animating and
// `step` writes nothing at all - the last pose stays in the instance buffer, frozen, and the caller
// (pieces/rest) requests no further frames for this piece. Drawing is change-only by construction:
// `sync` writes only the instances that changed, `step` writes only inside a settle window.
//
// Pure logic first: kind, age class, size, colour, the settle state machine and the animation pose are
// all in this module with no DOM and no three.js import, so `node --test` proves them headless. The
// three.js layer takes THREE injected (the pieces/units pattern) and caller positions, because the
// contract carries no coordinates for a fire (see README CONTRACT ASK).

import { sizeOf } from '../fires/fires.mjs';

/** How long (ms) a fire's effect animates after it appears or grows, then freezes. */
export const DEFAULT_SETTLE_MS = 8000;

/** A fire re-arms its settle window when its base size reaches this multiple of the size it last armed at. */
export const GROWTH_RATIO = 1.1;

/** Flame colour by fire kind. Frozen: the Suite port reads the same values. */
export const KIND_COLORS = Object.freeze({
  meter: 0xff3d1f,
  unit: 0xff8c1a,
  machine: 0xffd23f,
  quest: 0xff2e88,
});

/** Smoke colour by fire kind: the same four kinds, darker and greyer, so smoke reads as smoke. */
export const SMOKE_COLORS = Object.freeze({
  meter: 0x7a4a3a,
  unit: 0x8a6a42,
  machine: 0x8a854f,
  quest: 0x6e4a7a,
});

/** Colour for a kind outside the contract's four (defensive; the feed validates upstream). */
export const UNKNOWN_KIND_COLOR = 0x8a8f98;

/** Smoke colour matching UNKNOWN_KIND_COLOR. */
export const UNKNOWN_SMOKE_COLOR = 0x5a5e66;

/** Age classes in rising order: a fire's age_s falls in exactly one, boundaries inclusive below. */
export const AGE_CLASSES = Object.freeze(['new', 'young', 'established', 'ancient']);

/**
 * Visual size multiplier by age class: an older fire burns bigger on top of whatever size the
 * fires piece already gave it, so the class step is visible at a glance. Monotone by design.
 */
export const AGE_CLASS_SCALE = Object.freeze({
  new: 0.8,
  young: 1.0,
  established: 1.4,
  ancient: 1.9,
});

// Age-class lower bounds in seconds (the class indexes AGE_CLASSES): under five minutes a fire is
// new, under an hour young, under six hours established, everything older ancient.
const AGE_CLASS_MIN_S = [0, 300, 3600, 21600];

const isFiniteNumber = (v) => typeof v === 'number' && Number.isFinite(v);

/**
 * The kind of a fire: its contract `source` when present, else a `kind` field, else the prefix of
 * its id before `:` (the pieces/fires output drops `source`, so `meter:card_parity` recovers it).
 * Anything unrecognised is 'unknown' - lookups are hasOwn-guarded so a kind of '__proto__' or
 * 'toString' falls back instead of inheriting Object.prototype members.
 * @param {object} fire a contract Fire or a pieces/fires output record
 * @returns {'meter'|'unit'|'machine'|'quest'|'unknown'}
 */
export function kindOf(fire) {
  if (!fire || typeof fire !== 'object') return 'unknown';
  for (const candidate of [fire.source, fire.kind]) {
    if (typeof candidate === 'string' && candidate) {
      return Object.hasOwn(KIND_COLORS, candidate) ? candidate : 'unknown';
    }
  }
  if (typeof fire.id === 'string') {
    const prefix = fire.id.split(':')[0];
    if (Object.hasOwn(KIND_COLORS, prefix)) return prefix;
  }
  return 'unknown';
}

/**
 * The age class of a fire (or of a bare age in seconds): 'new' under 300 s, 'young' under 3600 s,
 * 'established' under 21600 s, 'ancient' beyond. A missing or non-finite age is newborn ('new'), and
 * a negative age clamps to newborn - the fires piece never reports one, this only guards callers.
 * @param {object|number} fireOrAgeS a fire record (its age_s is read) or seconds
 * @returns {'new'|'young'|'established'|'ancient'}
 */
export function ageClassOf(fireOrAgeS) {
  const raw = fireOrAgeS && typeof fireOrAgeS === 'object' ? fireOrAgeS.age_s : fireOrAgeS;
  const ageS = isFiniteNumber(raw) && raw > 0 ? raw : 0;
  if (ageS < AGE_CLASS_MIN_S[1]) return AGE_CLASSES[0];
  if (ageS < AGE_CLASS_MIN_S[2]) return AGE_CLASSES[1];
  if (ageS < AGE_CLASS_MIN_S[3]) return AGE_CLASSES[2];
  return AGE_CLASSES[3];
}

/**
 * The flame colour of a fire, by kind (see kindOf). Level does not tint it: kind is the signal the
 * brief asks for, and the size already carries level and age.
 * @param {object} fire
 * @returns {number} a hex colour
 */
export function colorForFire(fire) {
  const kind = kindOf(fire);
  return kind === 'unknown' ? UNKNOWN_KIND_COLOR : KIND_COLORS[kind];
}

/** The smoke colour of a fire, by kind (see kindOf). */
function smokeColorForFire(fire) {
  const kind = kindOf(fire);
  return kind === 'unknown' ? UNKNOWN_SMOKE_COLOR : SMOKE_COLORS[kind];
}

/**
 * A fire's base size before the age-class scale: the `size` the fires piece computed when it carries
 * one, else the fires piece's own sizeOf(level, age_s) rule. A listed fire with no usable size
 * (unknown level, no size field) draws at base 1 rather than vanishing - it is in the caller's fire
 * list because something is burning there (the units piece's unknown-alive precedent).
 */
function baseSizeFor(fire) {
  if (fire && isFiniteNumber(fire.size) && fire.size > 0) return fire.size;
  const ageS = fire && isFiniteNumber(fire.age_s) && fire.age_s > 0 ? fire.age_s : 0;
  const sized = sizeOf(fire?.level, ageS);
  return sized > 0 ? sized : 1;
}

/**
 * The visual size of a fire's effect: its base size (the fires piece's size, or the level rule)
 * scaled by its age class. Older and bigger-level fires draw bigger; the class scale is what makes
 * the age step visible even between two fires the fires piece sized alike.
 * @param {object} fire a contract Fire or a pieces/fires output record
 * @returns {number}
 */
export function sizeForFire(fire) {
  return baseSizeFor(fire) * AGE_CLASS_SCALE[ageClassOf(fire)];
}

/**
 * A deterministic per-fire phase seed in [0, 1) from the fire id: the flicker offset of a fire is a
 * function of its id alone, so two runs (and the port) flicker identically and neighbours rarely sync.
 * @param {string} id
 * @returns {number}
 */
function seedPhaseFor(id) {
  let h = 2166136261;
  for (let i = 0; i < id.length; i++) {
    h ^= id.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return ((h >>> 0) % 10000) / 10000;
}

/**
 * The animation pose of one fire instance at `nowMs`: a flickering flame scale and a smoke puff that
 * rises and swells across the settle window. Pure and total - outside the window the phase clamps to
 * its end, so the frozen pose is exactly the last animated one. The caller (layer step) decides
 * whether a pose is written at all; this function only computes it.
 * @param {{id: string, size: number, animStartMs: number, settleMs: number}} instance a state descriptor
 * @param {number} nowMs simulated clock, same domain as the sync that armed the fire
 * @returns {{phase: number, flameScale: number, flameY: number, smokeScale: number, smokeY: number}}
 */
export function poseFor(instance, nowMs) {
  const settleMs = isFiniteNumber(instance?.settleMs) && instance.settleMs >= 0 ? instance.settleMs : DEFAULT_SETTLE_MS;
  const startMs = isFiniteNumber(instance?.animStartMs) ? instance.animStartMs : 0;
  const now = isFiniteNumber(nowMs) ? nowMs : startMs;
  const phase = settleMs > 0 ? Math.min(1, Math.max(0, (now - startMs) / settleMs)) : 1;
  const size = isFiniteNumber(instance?.size) && instance.size > 0 ? instance.size : 1;
  const seed = seedPhaseFor(String(instance?.id ?? ''));
  // The flicker runs on the clamped settle clock, not raw now: at or past the window's end the
  // clamped time stops, so a settled fire's pose is frozen exactly, however late it is read.
  const clampedNow = startMs + phase * settleMs;
  const flicker = 0.88 + 0.24 * (0.5 + 0.5 * Math.sin(clampedNow / 140 + seed * Math.PI * 2));
  const growIn = 0.7 + 0.3 * Math.min(1, phase * 5);
  return {
    phase,
    flameScale: size * flicker * growIn,
    flameY: 0,
    smokeScale: size * (0.45 + 0.85 * phase),
    smokeY: size * (1.15 + 1.35 * phase),
  };
}

/**
 * The pure settle state machine: which fires exist, what each draws at, and until when each one is
 * animating. No clock of its own - every method takes the caller's `nowMs`, so tests and the bench
 * drive a simulated clock and a live scene drives its render-loop time.
 * @param {{settleMs?: number}} [options] settleMs default DEFAULT_SETTLE_MS, must be finite and >= 0
 * @returns {{settleMs: number, count: number, sync: Function, step: Function, animating: Function, instances: Function}}
 */
export function createFireFxState(options = {}) {
  const settleMs = options?.settleMs === undefined ? DEFAULT_SETTLE_MS : options.settleMs;
  if (!isFiniteNumber(settleMs) || settleMs < 0) {
    throw new TypeError('createFireFxState: settleMs must be a finite number >= 0');
  }
  /** @type {Map<string, object>} fire id -> internal descriptor (never handed out by reference). */
  const live = new Map();
  let lastNowMs = 0;

  function checkNow(nowMs) {
    if (!isFiniteNumber(nowMs)) throw new TypeError('firefx: nowMs must be a finite number');
    return nowMs;
  }

  function isAnimating(nowMs) {
    for (const d of live.values()) if (nowMs < d.animUntilMs) return true;
    return false;
  }

  /**
   * Reconcile the state with a fire list at `nowMs`: new fires are born animating, a fire whose base
   * size reached GROWTH_RATIO times the size it last armed at - or whose age class upgraded - re-arms,
   * and a fire absent from the list frees its instance (a later return is a new birth). The whole
   * list is validated before anything mutates, so a refusal leaves the state untouched.
   * @param {object[]} fires contract Fires or pieces/fires output records
   * @param {number} [nowMs] simulated clock
   * @returns {{added: string[], removed: string[], changed: boolean, animating: boolean}}
   */
  function sync(fires, nowMs = 0) {
    if (!Array.isArray(fires)) throw new TypeError('firefx sync: fires must be an array');
    const now = checkNow(nowMs);
    const seen = new Set();
    fires.forEach((f, i) => {
      if (!f || typeof f !== 'object' || typeof f.id !== 'string' || !f.id) {
        throw new TypeError(`firefx sync: fires[${i}] needs a non-empty string id`);
      }
      if (seen.has(f.id)) throw new Error(`firefx sync: duplicate fire id ${JSON.stringify(f.id)}`);
      seen.add(f.id);
    });

    const added = [];
    let changed = false;
    for (const f of fires) {
      const kind = kindOf(f);
      const ageClass = ageClassOf(f);
      const baseSize = baseSizeFor(f);
      const descriptor = {
        id: f.id,
        kind,
        level: typeof f.level === 'string' ? f.level : null,
        ageClass,
        age_s: isFiniteNumber(f.age_s) && f.age_s > 0 ? f.age_s : 0,
        baseSize,
        size: baseSize * AGE_CLASS_SCALE[ageClass],
        color: colorForFire(f),
        smokeColor: smokeColorForFire(f),
        settleMs,
      };
      const prev = live.get(f.id);
      if (!prev) {
        live.set(f.id, {
          ...descriptor, animStartMs: now, animUntilMs: now + settleMs, armSize: baseSize,
        });
        added.push(f.id);
        changed = true;
        continue;
      }
      // Relative epsilon: 3 * 1.1 is 3.3000000000000003 in IEEE754, and a true 3.3 must re-arm.
      const grew = baseSize * (1 + 1e-9) >= prev.armSize * GROWTH_RATIO;
      const classUpgraded = AGE_CLASSES.indexOf(ageClass) > AGE_CLASSES.indexOf(prev.ageClass);
      for (const key of ['kind', 'level', 'ageClass', 'age_s', 'baseSize', 'size', 'color', 'smokeColor']) {
        if (prev[key] !== descriptor[key]) changed = true;
      }
      Object.assign(prev, descriptor);
      if (grew || classUpgraded) {
        prev.animStartMs = now;
        prev.animUntilMs = now + settleMs;
        prev.armSize = baseSize;
        changed = true;
      }
    }
    const removed = [];
    for (const id of [...live.keys()]) {
      if (!seen.has(id)) {
        live.delete(id);
        removed.push(id);
        changed = true;
      }
    }
    lastNowMs = now;
    return { added, removed, changed, animating: isAnimating(now) };
  }

  return {
    settleMs,
    /** Live instance count (a removed fire frees its instance immediately). */
    get count() { return live.size; },
    sync,
    /**
     * Advance the simulated clock: true while any fire is inside its settle window (the caller
     * should render a frame), false once every window has closed (the caller renders nothing).
     * @param {number} nowMs
     * @returns {boolean}
     */
    step(nowMs) {
      const now = checkNow(nowMs);
      lastNowMs = now;
      return isAnimating(now);
    },
    /**
     * Whether any fire is animating at `nowMs` (default: the last time given to sync/step).
     * @param {number} [nowMs]
     * @returns {boolean}
     */
    animating(nowMs) {
      return isAnimating(nowMs === undefined ? lastNowMs : checkNow(nowMs));
    },
    /**
     * Copies of the live descriptors, in instance order (survivors keep their order, new fires
     * append): {id, kind, level, ageClass, age_s, baseSize, size, color, smokeColor, settleMs,
     * animStartMs, animUntilMs, armSize}.
     * @returns {object[]}
     */
    instances() {
      return [...live.values()].map((d) => ({ ...d }));
    },
  };
}

// --- the three.js layer ----------------------------------------------------------------------------

// Fallback layout when the caller supplies no position for a fire (the units piece's rule): a flat
// 16-column grid, spacing 2, unique slots among live fallback fires, freed slots reused.
const GRID_COLUMNS = 16;
const GRID_SPACING = 2;

/**
 * Parse one caller position entry into {x, y, z}, or null when missing/invalid. Accepted: [x, y, z],
 * {x, y, z}, or an object wrapping one under `position` / `pos` (a Vector3-like parses as {x,y,z}).
 */
function parsePosition(entry, depth = 0) {
  if (depth > 4) return null;
  if (Array.isArray(entry)) {
    return entry.length >= 3 && entry.slice(0, 3).every(isFiniteNumber)
      ? { x: entry[0], y: entry[1], z: entry[2] }
      : null;
  }
  if (entry && typeof entry === 'object') {
    if (isFiniteNumber(entry.x) && isFiniteNumber(entry.y) && isFiniteNumber(entry.z)) {
      return { x: entry.x, y: entry.y, z: entry.z };
    }
    if ('position' in entry) return parsePosition(entry.position, depth + 1);
    if ('pos' in entry) return parsePosition(entry.pos, depth + 1);
  }
  return null;
}

/** The deterministic fallback spot for fallback slot `slot` (see GRID_COLUMNS above). */
function gridPosition(slot) {
  return {
    x: (slot % GRID_COLUMNS) * GRID_SPACING,
    y: 0,
    z: Math.floor(slot / GRID_COLUMNS) * GRID_SPACING,
  };
}

/**
 * Build the fire effect layer over `fires` (contract Fires or pieces/fires output records; cloned
 * into the state, never mutated): one flame InstancedMesh and one smoke InstancedMesh, one instance
 * of each per fire, in the fires' order.
 *
 * @param {object} THREE the three.js module object (injected so tests and the Suite supply the same
 *   pinned build; only InstancedMesh/InstancedBufferAttribute/ConeGeometry/SphereGeometry/
 *   MeshBasicMaterial/Matrix4/Vector3/Quaternion/Color are used)
 * @param {object[]} fires initial fires
 * @param {{positions?: Map|object|Function|Array, settleMs?: number, nowMs?: number}} [options]
 *   positions is caller layout (Map id->entry, object keyed by id, function (id, fire, index) ->
 *   entry, or index-aligned array; entries [x,y,z] or {x,y,z}); a position carried on the fire
 *   itself (position/pos/{x,y,z}) is honoured next, then a unique grid slot. settleMs and nowMs
 *   seed the settle state machine (nowMs default 0).
 * @returns {{mesh: object, smokeMesh: object, count: number, capacity: number, settleMs: number,
 *   ids: Function, idAt: Function, indexOfId: Function, instanceOf: Function, sync: Function,
 *   step: Function, animating: Function}}
 */
export function createFireFxLayer(THREE, fires, options = {}) {
  for (const key of ['InstancedMesh', 'ConeGeometry', 'SphereGeometry', 'InstancedBufferAttribute', 'MeshBasicMaterial', 'Matrix4', 'Vector3', 'Quaternion', 'Color']) {
    if (!THREE || typeof THREE[key] !== 'function') {
      throw new TypeError(`createFireFxLayer: THREE.${key} is required`);
    }
  }
  if (!Array.isArray(fires)) throw new TypeError('createFireFxLayer: fires must be an array');
  const positions = options?.positions;
  const state = createFireFxState({ settleMs: options?.settleMs });

  let capacity = 0;
  let mesh = null;
  let smokeMesh = null;
  // records[i] aligns with state.instances()[i]: the spot that instance draws at and its grid slot.
  let records = [];
  let descriptors = [];
  const usedGridSlots = new Set();

  const _m = new THREE.Matrix4();
  const _p = new THREE.Vector3();
  const _q = new THREE.Quaternion();
  const _s = new THREE.Vector3();
  const _c = new THREE.Color();

  // Allocate the smallest fallback slot not held in `working` and hold it there. `working` is the
  // sync's scratch copy of usedGridSlots (see syncLayer), so an allocation only becomes real once
  // the whole sync commits - a positions function that throws mid-map leaves `working` discarded.
  function allocGridSlot(working) {
    let slot = 0;
    while (working.has(slot)) slot++;
    working.add(slot);
    return slot;
  }

  // Resolve one fire's spot: caller positions first, then a position carried on the fire, then a
  // fresh grid slot out of the working set. A throwing positions function propagates; the caller
  // (syncLayer) discards its working set on that throw, so a free or an allocation performed here
  // is never published to the live bookkeeping - the state reconcile aside, nothing is committed.
  function resolveSpot(id, fireRecord, index, working) {
    let entry;
    if (typeof positions === 'function') entry = positions(id, { ...fireRecord }, index);
    else if (positions instanceof Map) entry = positions.get(id);
    else if (Array.isArray(positions)) entry = positions[index];
    else if (positions && typeof positions === 'object') entry = positions[id];
    const spot = parsePosition(entry) ?? parsePosition(fireRecord);
    if (spot) return { spot, slot: -1 };
    const slot = allocGridSlot(working);
    return { spot: gridPosition(slot), slot };
  }

  function makeMeshes(cap) {
    const flameGeometry = new THREE.ConeGeometry(0.5, 1.2, 6);
    flameGeometry.translate(0, 0.6, 0); // base on the ground plane, scaling grows upward
    const flames = new THREE.InstancedMesh(
      flameGeometry,
      new THREE.MeshBasicMaterial({ color: 0xffffff }),
      cap,
    );
    const smokes = new THREE.InstancedMesh(
      new THREE.SphereGeometry(0.45, 6, 5),
      new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.5, depthWrite: false }),
      cap,
    );
    return [flames, smokes];
  }

  /**
   * Grow allocated capacity (doubling) by swapping larger buffers onto the SAME meshes, so a mesh
   * already added to a scene keeps its identity across an append (the units piece's rule). Live
   * floats are copied; orphaned buffers are left for the renderer's attribute cache to purge.
   */
  function ensureCapacity(needed, copyCount) {
    if (capacity >= needed) return;
    const newCapacity = Math.max(needed, capacity * 2, 1);
    const newFlameMatrix = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * 16), 16);
    const newSmokeMatrix = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * 16), 16);
    const newFlameColor = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * 3).fill(1), 3);
    const newSmokeColor = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * 3).fill(1), 3);
    if (copyCount > 0) {
      newFlameMatrix.array.set(mesh.instanceMatrix.array.subarray(0, copyCount * 16));
      newSmokeMatrix.array.set(smokeMesh.instanceMatrix.array.subarray(0, copyCount * 16));
      if (mesh.instanceColor) newFlameColor.array.set(mesh.instanceColor.array.subarray(0, copyCount * 3));
      if (smokeMesh.instanceColor) newSmokeColor.array.set(smokeMesh.instanceColor.array.subarray(0, copyCount * 3));
    }
    mesh.instanceMatrix = newFlameMatrix;
    smokeMesh.instanceMatrix = newSmokeMatrix;
    mesh.instanceColor = newFlameColor;
    smokeMesh.instanceColor = newSmokeColor;
    capacity = newCapacity;
  }

  // Queue one instance's slice for the next upload (at most once per pending list, the units rule).
  function addRange(attr, start, count) {
    if (!attr.updateRanges.some((r) => r.start === start && r.count === count)) {
      attr.addUpdateRange(start, count);
    }
    attr.needsUpdate = true;
  }

  // Drop queued ranges beyond the live instances after a removal shrinks the live range.
  function pruneRanges(attr, liveCount) {
    const limit = liveCount * attr.itemSize;
    for (let i = attr.updateRanges.length - 1; i >= 0; i--) {
      if (attr.updateRanges[i].start >= limit) attr.updateRanges.splice(i, 1);
    }
  }

  /** Write instance `i` (flame and smoke) at its pose for `nowMs`, optionally queueing its ranges. */
  function writeInstance(i, nowMs, register) {
    const d = descriptors[i];
    const spot = records[i].spot;
    const pose = poseFor(d, nowMs);
    const flameScale = pose.flameScale;
    _q.identity();
    _p.set(spot.x, spot.y + pose.flameY, spot.z);
    _s.set(flameScale, flameScale, flameScale);
    _m.compose(_p, _q, _s);
    mesh.setMatrixAt(i, _m);
    _c.setHex(d.color);
    mesh.setColorAt(i, _c);
    _p.set(spot.x, spot.y + pose.smokeY, spot.z);
    _s.set(pose.smokeScale, pose.smokeScale, pose.smokeScale);
    _m.compose(_p, _q, _s);
    smokeMesh.setMatrixAt(i, _m);
    _c.setHex(d.smokeColor);
    smokeMesh.setColorAt(i, _c);
    if (register) {
      addRange(mesh.instanceMatrix, i * 16, 16);
      addRange(mesh.instanceColor, i * 3, 3);
      addRange(smokeMesh.instanceMatrix, i * 16, 16);
      addRange(smokeMesh.instanceColor, i * 3, 3);
    }
  }

  function descriptorChanged(prev, next) {
    return !prev || ['kind', 'level', 'ageClass', 'age_s', 'baseSize', 'size', 'color', 'smokeColor', 'animStartMs']
      .some((k) => prev[k] !== next[k]);
  }

  function syncLayer(firesIn, nowMs = 0, initial = false) {
    const prevById = new Map(descriptors.map((d, i) => [d.id, { d, i, rec: records[i] }]));
    const result = state.sync(firesIn, nowMs);
    const desired = state.instances();
    const inputById = new Map(firesIn.map((f) => [f.id, f]));
    const desiredIds = new Set(desired.map((d) => d.id));
    // The grid bookkeeping is atomic against the whole sync: frees and allocations are applied to a
    // scratch copy of usedGridSlots and published only after every new instance has resolved its
    // spot. A positions function that throws mid-map therefore leaves usedGridSlots - and, because
    // records/descriptors are only swapped in at the commit below, the committed records - exactly
    // as the last committed sync left them, so a later successful sync cannot hand two live fires
    // the same freed slot and spot (the phone-found atomicity defect). Records stay aligned to the
    // state because a re-appearing fire keeps the slot its committed record still names.
    const working = new Set(usedGridSlots);
    // Free the grid slots of fires that left, before any new fire allocates one.
    for (const [id, prev] of prevById) {
      if (!desiredIds.has(id) && prev.rec.slot >= 0) working.delete(prev.rec.slot);
    }
    const nextRecords = desired.map((d, i) => {
      const prev = prevById.get(d.id);
      if (prev) return prev.rec;
      return resolveSpot(d.id, inputById.get(d.id) ?? { id: d.id }, i, working);
    });
    // Committed only here, where nothing can throw: publish the working set onto the SAME
    // usedGridSlots identity (so the initial build's direct allocations and every caller's view
    // stay valid) before the records swap, keeping usedGridSlots == the set of slots records use.
    usedGridSlots.clear();
    for (const slot of working) usedGridSlots.add(slot);
    ensureCapacity(desired.length, initial ? 0 : records.length);
    const prevDescriptors = descriptors;
    records = nextRecords;
    descriptors = desired;
    mesh.count = desired.length;
    smokeMesh.count = desired.length;
    desired.forEach((d, i) => {
      const prev = prevById.get(d.id);
      const shifted = !prev || prev.i !== i;
      if (initial || shifted || descriptorChanged(prev?.d, d)) {
        writeInstance(i, nowMs, !initial);
      }
    });
    if (!initial) {
      pruneRanges(mesh.instanceMatrix, desired.length);
      pruneRanges(mesh.instanceColor, desired.length);
      pruneRanges(smokeMesh.instanceMatrix, desired.length);
      pruneRanges(smokeMesh.instanceColor, desired.length);
    }
    return result;
  }

  // Initial build: reconcile the state first so capacity is exactly the live count, then write all.
  const initialNow = options?.nowMs === undefined ? 0 : options.nowMs;
  state.sync(fires, initialNow);
  capacity = state.count;
  [mesh, smokeMesh] = makeMeshes(capacity);
  const initialById = new Map(fires.map((f) => [f.id, f]));
  descriptors = state.instances();
  records = descriptors.map((d, i) => resolveSpot(d.id, initialById.get(d.id) ?? { id: d.id }, i, usedGridSlots));
  mesh.count = descriptors.length;
  smokeMesh.count = descriptors.length;
  descriptors.forEach((_, i) => writeInstance(i, initialNow, false));

  return {
    mesh: mesh,
    smokeMesh: smokeMesh,
    settleMs: state.settleMs,
    /** Live instance count (equals mesh.count; a removed fire frees its instance). */
    get count() { return records.length; },
    /** Allocated instance capacity (>= count; doubles on growth, never shrinks). */
    get capacity() { return capacity; },
    /**
     * Reconcile with a fire list at `nowMs`: births and growths re-arm their settle windows, a
     * removed fire's instance is freed (survivors shift down, keeping order), and only changed
     * instances are rewritten and queued for upload.
     * @param {object[]} firesIn
     * @param {number} [nowMs]
     * @returns {{added: string[], removed: string[], changed: boolean, animating: boolean}} the state result
     */
    sync(firesIn, nowMs = 0) { return syncLayer(firesIn, nowMs, false); },
    /**
     * Advance one frame at `nowMs`: while any fire is inside its settle window, rewrite only the
     * still-animating fires' poses and return true (the caller renders); outside every window,
     * write nothing and return false - this is the 0-frames-at-rest guarantee the caller wires to
     * its render loop (pieces/rest).
     * @param {number} nowMs
     * @returns {boolean}
     */
    step(nowMs) {
      if (!state.step(nowMs)) return false;
      // Only fires inside their own window are rewritten: a settled fire's buffer stays frozen
      // even while a later-born neighbour is still animating.
      descriptors.forEach((d, i) => {
        if (nowMs < d.animUntilMs) writeInstance(i, nowMs, true);
      });
      return true;
    },
    /**
     * Whether any fire is animating at `nowMs` (default: the last sync/step time).
     * @param {number} [nowMs]
     * @returns {boolean}
     */
    animating(nowMs) { return state.animating(nowMs); },
    /** Live fire ids in instance order (a copy). */
    ids() { return descriptors.map((d) => d.id); },
    /** The fire id at instance `i`, or null outside the live range. */
    idAt(i) { return Number.isInteger(i) && i >= 0 && i < descriptors.length ? descriptors[i].id : null; },
    /** Instance index of a fire id, or -1 when it is not live. */
    indexOfId(id) { return descriptors.findIndex((d) => d.id === id); },
    /** A copy of a live fire's descriptor, or null when it is not live. */
    instanceOf(id) {
      const d = descriptors.find((x) => x.id === id);
      return d ? { ...d } : null;
    },
  };
}
