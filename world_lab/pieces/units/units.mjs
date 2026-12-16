// The unit layer: ONE three.js InstancedMesh for every unit in the world, updated by deltas.
//
// Why one mesh: the world can hold thousands of units (agents, seats, runners) and a mesh per unit
// would be thousands of draw calls. One InstancedMesh is one draw call; a delta then rewrites only
// the touched instances and registers exactly their slice of instanceMatrix/instanceColor as an
// update range, so the GPU only re-uploads those floats. Building and reading the buffers needs no
// renderer and no GPU, which is what makes this piece testable in plain Node.
//
// Shapes come from the engine contract (src/feed/contract.js, dated 12-15): a unit's `alive` is
// 'working' | 'waiting' | 'stopped', `full_power` is boolean | null, and a delta is
// {schema, at, seq, ops:[{op, coll, id, value?}]}. The merge rule mirrors src/feed/apply.js: an
// upsert is {...existing, ...value, id}. Positions are NOT in the contract, so they are caller
// layout (see README DECIDED): a Map, an id-keyed object, a function, or an index-aligned array,
// with a deterministic grid fallback for missing entries.
import { COLLECTIONS, SCHEMA } from '../../src/feed/contract.js';

/** The colour each alive state draws in. Frozen: the Suite port reads the same values. */
export const ALIVE_COLORS = Object.freeze({
  working: 0x35d46a,
  waiting: 0xf5b942,
  stopped: 0xe5484d,
});

/** Colour for an alive value outside the contract enum (defensive; the feed validates upstream). */
export const UNKNOWN_ALIVE_COLOR = 0x8a8f98;

// Ring instances draw in one warning amber; `instanceColor` is left unset on the ring mesh so the
// ring's presence (its scale) is the only signal it carries.
const RING_COLOR = 0xffb020;
// A ringed unit's ring is this much wider than the unit itself, so bigger units wear bigger rings.
const RING_SCALE_FACTOR = 1.5;
// Fallback layout when the caller supplies no position for a unit: a flat 16-column grid, spacing 2.
// Slots are allocated uniquely among live fallback units (a removed unit's slot is freed and reused),
// so an appended unit never collides with a slot a surviving unit still holds.
const GRID_COLUMNS = 16;
const GRID_SPACING = 2;

const isFiniteNumber = (v) => typeof v === 'number' && Number.isFinite(v);

/**
 * The size rule: a unit's scale from its public rating. `rating` wins; when it is null (every
 * runner in the snapshot) `score` sizes the unit instead; with neither, the default size 1.
 * The value is clamped to the 0–10 scale the snapshot's ratings live on, then mapped to
 * 0.6–1.4 so even a zero-rated unit stays visible. Pure and exported for benches and tests.
 *
 * @param {object} unit a contract Unit (only `rating` / `score` are read)
 * @returns {number} uniform instance scale
 */
export function sizeForUnit(unit) {
  const v = unit && isFiniteNumber(unit.rating) ? unit.rating
    : unit && isFiniteNumber(unit.score) ? unit.score
      : null;
  if (v === null) return 1;
  const t = Math.min(10, Math.max(0, v));
  return (6 + 0.8 * t) / 10;
}

/**
 * Parse one caller position entry into {x, y, z}, or null when the entry is missing/invalid.
 * Accepted entries: [x, y, z], {x, y, z}, or an object wrapping one of those under
 * `position` / `pos` (a Vector3-like value is an {x, y, z} object, so it parses as-is).
 */
function parsePosition(entry) {
  if (Array.isArray(entry)) {
    return entry.length >= 3 && entry.slice(0, 3).every(isFiniteNumber)
      ? { x: entry[0], y: entry[1], z: entry[2] }
      : null;
  }
  if (entry && typeof entry === 'object') {
    if (isFiniteNumber(entry.x) && isFiniteNumber(entry.y) && isFiniteNumber(entry.z)) {
      return { x: entry.x, y: entry.y, z: entry.z };
    }
    if ('position' in entry) return parsePosition(entry.position);
    if ('pos' in entry) return parsePosition(entry.pos);
  }
  return null;
}

/** The deterministic fallback spot for instance `index` (see GRID_COLUMNS above). */
function gridPosition(index) {
  return {
    x: (index % GRID_COLUMNS) * GRID_SPACING,
    y: 0,
    z: Math.floor(index / GRID_COLUMNS) * GRID_SPACING,
  };
}

/**
 * A position carried inside a delta value ({position} / {pos} / bare {x, y, z}), or null when the
 * value carries none. The contract Unit has no position field; this is the piece-local override a
 * layout owner can send without touching the feed.
 */
function deltaPosition(value) {
  if (!value || typeof value !== 'object') return null;
  if ('position' in value) {
    const p = parsePosition(value.position);
    if (p) return p;
  }
  if ('pos' in value) {
    const p = parsePosition(value.pos);
    if (p) return p;
  }
  if (isFiniteNumber(value.x) && isFiniteNumber(value.y) && isFiniteNumber(value.z)) {
    return { x: value.x, y: value.y, z: value.z };
  }
  return null;
}

/**
 * Build the unit layer over `units` (contract Unit records; cloned, never mutated).
 *
 * @param {object} THREE the three.js module object (injected so tests and the Suite supply the
 *   same pinned build; only InstancedMesh/BoxGeometry/TorusGeometry/MeshBasicMaterial/Matrix4/
 *   Vector3/Quaternion/Color are used)
 * @param {object[]} units initial units, in instance order; ids must be unique non-empty strings
 * @param {Map|object|Function|Array} [positions] caller layout: Map id->entry, object keyed by id,
 *   function (id, unit, index) -> entry, or array aligned by index. Missing/invalid entries fall
 *   back to the grid. Entries are [x,y,z] or {x,y,z}.
 * @returns {{mesh: object, ringMesh: object, count: number, capacity: number,
 *   idAt: Function, indexOfId: Function, unit: Function, ids: Function, apply: Function}}
 */
export function createUnitLayer(THREE, units, positions) {
  for (const key of ['InstancedMesh', 'InstancedBufferAttribute', 'BoxGeometry', 'TorusGeometry', 'MeshBasicMaterial', 'Matrix4', 'Vector3', 'Quaternion', 'Color']) {
    if (!THREE || typeof THREE[key] !== 'function') {
      throw new TypeError(`createUnitLayer: THREE.${key} is required`);
    }
  }
  if (!Array.isArray(units)) throw new TypeError('createUnitLayer: units must be an array');

  // Authoritative state: cloned records, the id table (instance i <-> ids[i] via records), and one
  // stored position per instance. The instanced buffers are a projection of these arrays.
  const records = [];
  const spots = [];
  // gridSlot[i] is the fallback-grid slot unit i holds, or -1 when its spot came from the caller
  // (or a delta). usedGridSlots keeps live fallback spots collision-free across remove/append.
  const gridSlots = [];
  const usedGridSlots = new Set();
  const indexById = new Map();
  // An index loop, not forEach: forEach skips holes, and a hole is an absent unit that must fail
  // this validation like any other slot. A skipped hole once stored the raw index in the id table
  // while records compacted past it, so indexOfId read out of range and a later upsert crashed in
  // writeInstance on an undefined spot (phone-review fix, row t_261216082215c2d4d9).
  for (let i = 0; i < units.length; i++) {
    const u = units[i];
    if (!u || typeof u !== 'object' || typeof u.id !== 'string' || u.id.length === 0) {
      throw new TypeError(`createUnitLayer: units[${i}] needs a non-empty string id`);
    }
    if (indexById.has(u.id)) throw new Error(`createUnitLayer: duplicate unit id ${JSON.stringify(u.id)}`);
    indexById.set(u.id, i);
    records.push({ ...u });
    spots.push(null); // resolved below, once the resolver exists
    gridSlots.push(-1);
  }

  let capacity = 0;
  let mesh = null;
  let ringMesh = null;
  // Seq of the last applied seq-bearing delta; null until the first one sets the baseline (the
  // snapshot file carries no seq, so the first delta a layer sees cannot be judged against one).
  let lastSeq = null;

  const _m = new THREE.Matrix4();
  const _p = new THREE.Vector3();
  const _q = new THREE.Quaternion();
  const _s = new THREE.Vector3();
  const _c = new THREE.Color();

  // The smallest grid slot no live fallback unit holds.
  function allocGridSlot() {
    let slot = 0;
    while (usedGridSlots.has(slot)) slot++;
    usedGridSlots.add(slot);
    return slot;
  }

  // Resolve a caller position entry; a missing/invalid entry allocates a fresh grid slot. Returns
  // {spot, slot} (slot -1 for a caller-supplied spot). A throwing positions function propagates
  // BEFORE any slot is allocated, so a failed resolve mutates nothing.
  function resolvePosition(id, record, index) {
    let entry;
    if (typeof positions === 'function') entry = positions(id, { ...record }, index);
    else if (positions instanceof Map) entry = positions.get(id);
    else if (Array.isArray(positions)) entry = positions[index];
    else if (positions && typeof positions === 'object') entry = positions[id];
    const spot = parsePosition(entry);
    if (spot) return { spot, slot: -1 };
    const slot = allocGridSlot();
    return { spot: gridPosition(slot), slot };
  }
  records.forEach((rec, i) => {
    const resolved = resolvePosition(rec.id, rec, i);
    spots[i] = resolved.spot;
    gridSlots[i] = resolved.slot;
  });

  function makeMeshes(cap) {
    const unitMesh = new THREE.InstancedMesh(
      new THREE.BoxGeometry(1, 1, 1),
      // White so instanceColor shows the authored alive colour unmultiplied.
      new THREE.MeshBasicMaterial({ color: 0xffffff }),
      cap,
    );
    const ringGeometry = new THREE.TorusGeometry(0.72, 0.07, 8, 28);
    ringGeometry.rotateX(Math.PI / 2); // torus lies in XZ, ringing the unit's base
    const rings = new THREE.InstancedMesh(
      ringGeometry,
      new THREE.MeshBasicMaterial({ color: RING_COLOR }),
      cap,
    );
    unitMesh.count = records.length;
    rings.count = records.length;
    return [unitMesh, rings];
  }

  /**
   * Grow the allocated capacity to `needed` (doubling) by swapping in larger buffers on the SAME
   * mesh objects, so a mesh already added to a scene keeps rendering (and keeps its identity)
   * across an append. Live instance floats are copied across; the fresh attributes carry no
   * update ranges (a fresh attribute uploads whole on its next render, which is exactly the
   * append case). The orphaned old buffers are left for the renderer's attribute cache to purge.
   */
  function ensureCapacity(needed, copyCount) {
    if (capacity >= needed) return;
    const newCapacity = Math.max(needed, capacity * 2, 1);
    const newMatrix = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * 16), 16);
    const newRingMatrix = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * 16), 16);
    const newColor = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * 3).fill(1), 3);
    if (copyCount > 0) {
      newMatrix.array.set(mesh.instanceMatrix.array.subarray(0, copyCount * 16));
      newRingMatrix.array.set(ringMesh.instanceMatrix.array.subarray(0, copyCount * 16));
      if (mesh.instanceColor) newColor.array.set(mesh.instanceColor.array.subarray(0, copyCount * 3));
    }
    mesh.instanceMatrix = newMatrix;
    ringMesh.instanceMatrix = newRingMatrix;
    mesh.instanceColor = newColor;
    capacity = newCapacity;
  }

  // Queue one instance's slice for the next upload, at most once per pending range list (a delta
  // naming the same unit twice must not double-upload it; the renderer would merge, we just do
  // not queue the duplicate). needsUpdate bumps the attribute version, which is what makes the
  // renderer consume the ranges at all.
  function addRange(attr, start, count) {
    if (!attr.updateRanges.some((r) => r.start === start && r.count === count)) {
      attr.addUpdateRange(start, count);
    }
    attr.needsUpdate = true;
  }

  // Drop queued ranges beyond the live instances (a remove shrinks the live range; a range queued
  // for a since-removed tail slot must not upload past the end).
  function pruneRanges(attr, liveCount) {
    const limit = liveCount * attr.itemSize;
    for (let i = attr.updateRanges.length - 1; i >= 0; i--) {
      if (attr.updateRanges[i].start >= limit) attr.updateRanges.splice(i, 1);
    }
  }

  /**
   * Write instance `i` (unit body, colour, ring) from records[i]/spots[i]. With `register`, also
   * queue exactly this instance's slice of each buffer for the next upload — never the whole
   * buffer (an empty updateRanges list would make the renderer re-upload everything).
   */
  function writeInstance(i, register) {
    const rec = records[i];
    const pos = spots[i];
    const size = sizeForUnit(rec);
    _p.set(pos.x, pos.y, pos.z);
    _q.identity();
    _s.set(size, size, size);
    _m.compose(_p, _q, _s);
    mesh.setMatrixAt(i, _m);
    // hasOwn, not a plain lookup: an alive of '__proto__'/'toString' must fall back, not inherit.
    _c.setHex(Object.hasOwn(ALIVE_COLORS, rec.alive) ? ALIVE_COLORS[rec.alive] : UNKNOWN_ALIVE_COLOR);
    mesh.setColorAt(i, _c);
    // The ring rule, strictly: full_power === false rings; true, null (the snapshot's runner
    // tail) and absent do not. A hidden ring is a zero-scale instance at the same index.
    const ringSize = rec.full_power === false ? size * RING_SCALE_FACTOR : 0;
    _s.set(ringSize, ringSize, ringSize);
    _m.compose(_p, _q, _s);
    ringMesh.setMatrixAt(i, _m);
    if (register) {
      addRange(mesh.instanceMatrix, i * 16, 16);
      addRange(mesh.instanceColor, i * 3, 3);
      addRange(ringMesh.instanceMatrix, i * 16, 16);
    }
  }

  capacity = records.length;
  [mesh, ringMesh] = makeMeshes(capacity);
  records.forEach((_, i) => writeInstance(i, false));

  /**
   * Normalise every accepted delta form and validate the whole thing BEFORE any instance is
   * written, so a refusal (bad schema, seq gap, malformed op) mutates nothing — the same atomic
   * refusal src/feed/apply.js keeps. Returns the units ops to apply plus the seq to record.
   */
  function normalize(delta) {
    let rawOps = [];
    let schema;
    let seq;
    if (Array.isArray(delta)) {
      rawOps = delta;
    } else if (delta && typeof delta === 'object') {
      if (Array.isArray(delta.ops)) {
        rawOps = delta.ops;
        schema = delta.schema;
        seq = delta.seq;
      } else if (typeof delta.op === 'string') {
        rawOps = [delta];
        schema = delta.schema;
        seq = delta.seq;
      } else if (typeof delta.id === 'string' && delta.id.length > 0) {
        rawOps = [{ op: 'upsert', coll: 'units', id: delta.id, value: delta }];
        schema = delta.schema;
        seq = delta.seq;
      } else {
        throw new TypeError('apply: delta must be a Delta, an Op, an array of ops, or a partial unit with an id');
      }
    } else {
      throw new TypeError('apply: delta must be a Delta, an Op, an array of ops, or a partial unit with an id');
    }
    if (schema !== undefined && schema !== SCHEMA) {
      throw new Error(`apply: delta schema ${JSON.stringify(schema)} is not ${SCHEMA}`);
    }
    const hasSeq = seq !== undefined;
    if (hasSeq) {
      if (!Number.isInteger(seq)) throw new TypeError('apply: delta seq must be an integer');
      if (lastSeq !== null && seq !== lastSeq + 1) {
        throw new Error(`apply: delta seq ${seq} after ${lastSeq}: ask for a fresh snapshot`);
      }
    }
    const ops = [];
    for (const raw of rawOps) {
      if (!raw || typeof raw !== 'object' || Array.isArray(raw)) {
        throw new TypeError('apply: each op must be an object');
      }
      if (raw.coll !== undefined && raw.coll !== 'units') {
        if (!COLLECTIONS.includes(raw.coll)) throw new Error(`apply: unknown collection ${JSON.stringify(raw.coll)}`);
        continue; // a mixed feed delta: other collections are not this layer's instances
      }
      const bare = raw.op === undefined;
      const opName = bare ? 'upsert' : raw.op;
      if (opName !== 'upsert' && opName !== 'remove') {
        throw new Error(`apply: unknown op ${JSON.stringify(raw.op)}`);
      }
      if (typeof raw.id !== 'string' || raw.id.length === 0) {
        throw new TypeError('apply: each op needs a non-empty string id');
      }
      let value = {};
      if (opName === 'upsert') {
        value = bare ? raw : raw.value ?? {};
        if (!value || typeof value !== 'object' || Array.isArray(value)) {
          throw new TypeError(`apply: upsert value for ${raw.id} must be an object`);
        }
        if (value.id !== undefined && value.id !== raw.id) {
          throw new Error(`apply: upsert value id ${JSON.stringify(value.id)} does not match op id ${JSON.stringify(raw.id)}`);
        }
      }
      ops.push({ op: opName, id: raw.id, value });
    }
    return { ops, seq, hasSeq };
  }

  /**
   * Apply a delta (contract Delta, single Op, array of ops/partial units, or one bare partial
   * unit). Only the touched instances are rewritten and ranged; other collections' ops are
   * ignored. Returns the ids rewritten, in op order (each id once).
   *
   * @param {object} delta see module header for the accepted forms
   * @returns {string[]} changed unit ids
   */
  function apply(delta) {
    const { ops, seq, hasSeq } = normalize(delta);
    const changed = [];
    const markChanged = (id) => {
      if (!changed.includes(id)) changed.push(id);
    };
    for (const op of ops) {
      if (op.op === 'remove') {
        const i = indexById.get(op.id);
        if (i === undefined) continue;
        records.splice(i, 1);
        spots.splice(i, 1);
        if (gridSlots[i] >= 0) usedGridSlots.delete(gridSlots[i]);
        gridSlots.splice(i, 1);
        indexById.delete(op.id);
        for (let j = i; j < records.length; j++) indexById.set(records[j].id, j);
        mesh.count = records.length;
        ringMesh.count = records.length;
        pruneRanges(mesh.instanceMatrix, records.length);
        if (mesh.instanceColor) pruneRanges(mesh.instanceColor, records.length);
        pruneRanges(ringMesh.instanceMatrix, records.length);
        // Order is preserved, so every shifted tail instance is rewritten and ranged.
        for (let j = i; j < records.length; j++) writeInstance(j, true);
        markChanged(op.id);
        continue;
      }
      const i = indexById.get(op.id);
      if (i !== undefined) {
        records[i] = { ...records[i], ...op.value, id: op.id };
        const moved = deltaPosition(op.value);
        if (moved) {
          if (gridSlots[i] >= 0) {
            usedGridSlots.delete(gridSlots[i]);
            gridSlots[i] = -1;
          }
          spots[i] = moved;
        }
        writeInstance(i, true);
      } else {
        const merged = { ...op.value, id: op.id };
        const at = records.length;
        // Resolve the spot BEFORE growing anything, so a throwing positions function refuses
        // before a single buffer or record has changed.
        const moved = deltaPosition(op.value);
        let resolved;
        if (moved) resolved = { spot: moved, slot: -1 };
        else resolved = resolvePosition(op.id, merged, at);
        ensureCapacity(at + 1, at);
        spots.push(resolved.spot);
        gridSlots.push(resolved.slot);
        records.push(merged);
        indexById.set(op.id, at);
        mesh.count = records.length;
        ringMesh.count = records.length;
        writeInstance(at, true);
      }
      markChanged(op.id);
    }
    if (hasSeq) lastSeq = seq;
    return changed;
  }

  /** The unit id at instance `instanceId`, or null for any id outside the live instances. */
  function idAt(instanceId) {
    return Number.isInteger(instanceId) && instanceId >= 0 && instanceId < records.length
      ? records[instanceId].id
      : null;
  }

  /** The live instance index of a unit id, or -1 when the layer holds no such unit. */
  function indexOfId(id) {
    const i = indexById.get(id);
    return i === undefined ? -1 : i;
  }

  /** A copy of the stored record for `id`, or undefined when the layer holds no such unit. */
  function unit(id) {
    const i = indexById.get(id);
    return i === undefined ? undefined : { ...records[i] };
  }

  /** The live unit ids in instance order (a copy). */
  function ids() {
    return records.map((r) => r.id);
  }

  return {
    get mesh() { return mesh; },
    get ringMesh() { return ringMesh; },
    get count() { return records.length; },
    get capacity() { return capacity; },
    apply,
    idAt,
    indexOfId,
    unit,
    ids,
  };
}
