// The snapshot diff (piece snapshot-diff, row W-world-g24): what changed between two reads.
//
// Pure and total: given two snapshot-shaped inputs (before, after) it returns counts and id lists
// only — per collection added/removed/changed/state-changed, quest stage movements, and fires
// opened/cleared/aged — reconciling exactly (before + delta = after) for every counted kind.
// It never throws and never mutates its inputs: a missing or malformed section is counted in
// `gaps` and reads as null counts on that side, never as a silent zero (an absent collection is
// not an empty one). Free-text fields (title, why, row_now, held, target) are never diffed or
// quoted — ids and field names only, per the brief. This is a report, not feed ops: the feed's
// own diffSnapshots (pieces/feed/server.mjs:38) produces apply-delta ops and throws on a missing
// collection; this piece reuses its key-order-insensitive canon semantics and the contract's
// COLLECTIONS (src/feed/contract.js:30) and firesFrom (:102-119), and adds the accounting on top.
import { COLLECTIONS, firesFrom } from '../../src/feed/contract.js';

/** The headline state field per collection: the field a same-id change is a state change in. */
export const HEADLINE_FIELDS = Object.freeze({
  units: 'alive',
  jobs: 'enabled',
  meters: 'level',
  machines: 'state',
  quests: 'status',
});

// Free-text fields: never diffed, never quoted (the brief: texts/titles never diffed beyond ids).
const TEXT_FIELDS = new Set(['title', 'why', 'row_now', 'held', 'target']);

// Quest progress rank (DECIDED, README STUDY note): the brief's lifecycle
// todo -> claimed -> READY -> landed, with the contract's `done` aliased to the landed rank.
// `blocked`, `void`, `(missing)` and any other stage are lateral: counted in transitions,
// classified neither progression nor regression.
const STAGE_RANK = Object.freeze({ todo: 0, claimed: 1, READY: 2, landed: 3, done: 3 });
const MISSING_STAGE = '(missing)';
const ADDED_STAGE = '(added)';
const REMOVED_STAGE = '(removed)';

// Key-order-insensitive equality for JSON data (same canon as pieces/feed/server.mjs:30-35):
// a producer reordering object keys must not mint a phantom change. Also total on non-JSON
// field values a damaged read might carry: BigInt serializes distinctly, a circular reference
// reads as one fixed token instead of recursing forever (review D4). Rendered over an explicit
// frame stack rather than by recursion, so a value nested deeper than the JS stack still reads
// as one comparable string and never crashes snapshotDiff with a RangeError (fix row
// t_2612160752329b4a38).
function canon(root) {
  if (typeof root === 'bigint') return `bigint:${root}`;
  if (root === null || typeof root !== 'object') return JSON.stringify(root);
  // Each frame renders one array/object node over its slots; a deferred (object) child writes
  // its finished string into its parent's slot through `pending`. `seen` holds only the current
  // path, exactly as the recursive form's add/delete did: the same object twice as siblings still
  // renders twice, while a reference back to an ancestor reads as the one fixed circular token.
  const seen = new Set();
  const frames = [];
  const pending = [];
  const open = (node) => {
    if (seen.has(node)) return '"[circular]"';
    seen.add(node);
    const isArr = Array.isArray(node);
    const keys = isArr ? null : Object.keys(node).sort();
    frames.push({
      node,
      isArr,
      keys,
      count: isArr ? node.length : keys.length,
      i: 0,
      parts: new Array(isArr ? node.length : keys.length),
    });
    return null;
  };
  open(root); // a fresh Set makes the circular branch unreachable for the root
  let result;
  while (frames.length > 0) {
    const f = frames[frames.length - 1];
    if (f.i < f.count) {
      const i = f.i;
      f.i += 1;
      // A hole in a sparse array reads as the empty join slot, not as undefined.
      if (f.isArr && !Object.hasOwn(f.node, i)) {
        f.parts[i] = '';
        continue;
      }
      const key = f.isArr ? null : f.keys[i];
      const child = f.isArr ? f.node[i] : f.node[key];
      const prefix = key === null ? '' : `${JSON.stringify(key)}:`;
      if (typeof child === 'bigint') {
        f.parts[i] = `${prefix}bigint:${child}`;
      } else if (child === null || typeof child !== 'object') {
        f.parts[i] = `${prefix}${JSON.stringify(child)}`;
      } else {
        const token = open(child);
        if (token !== null) f.parts[i] = `${prefix}${token}`;
        else pending.push({ frame: f, index: i, prefix });
      }
      continue;
    }
    const body = f.isArr ? `[${f.parts.join(',')}]` : `{${f.parts.join(',')}}`;
    frames.pop();
    seen.delete(f.node);
    const parent = frames[frames.length - 1];
    if (parent === undefined) {
      result = body;
      break;
    }
    const slot = pending.pop();
    parent.parts[slot.index] = `${slot.prefix}${body}`;
  }
  return result;
}

/** Assign an own enumerable key even for `__proto__`, where plain assignment would set the prototype. */
function setKey(obj, key, value) {
  Object.defineProperty(obj, key, { value, enumerable: true, writable: true, configurable: true });
}
const differs = (a, b) => canon(a) !== canon(b);

/** A usable record id: a non-empty string. Anything else is a malformed record (a gap). */
function usableId(rec) {
  return rec && typeof rec === 'object' && !Array.isArray(rec) && typeof rec.id === 'string' && rec.id !== ''
    ? rec.id
    : null;
}

/**
 * Index one side of one collection by id, recording gaps for a missing/non-array collection,
 * malformed records, and later duplicate ids (first occurrence wins).
 * @returns {{present: boolean, byId: Map<string, object>, valid: object[]}}
 */
function indexSide(snapshot, side, coll, gaps) {
  const isSnap = snapshot && typeof snapshot === 'object' && !Array.isArray(snapshot);
  if (!isSnap || !Object.hasOwn(snapshot, coll)) {
    gaps.push({ side, collection: coll, kind: 'missing-collection' });
    return { present: false, byId: new Map(), valid: [] };
  }
  const list = snapshot[coll];
  if (!Array.isArray(list)) {
    gaps.push({ side, collection: coll, kind: 'malformed-collection' });
    return { present: false, byId: new Map(), valid: [] };
  }
  const byId = new Map();
  const valid = [];
  list.forEach((rec, index) => {
    const id = usableId(rec);
    if (id === null) {
      gaps.push({ side, collection: coll, kind: 'malformed-record', index });
    } else if (byId.has(id)) {
      gaps.push({ side, collection: coll, kind: 'duplicate-id', id, index });
    } else {
      byId.set(id, rec);
      valid.push(rec);
    }
  });
  return { present: true, byId, valid };
}

/** Top-level non-text fields whose values differ between two records of the same id, sorted. */
function changedFields(a, b) {
  const keys = new Set([...Object.keys(a), ...Object.keys(b)]);
  const fields = [];
  for (const k of keys) {
    if (TEXT_FIELDS.has(k)) continue;
    if (differs(a[k], b[k])) fields.push(k);
  }
  return fields.sort();
}

/** One collection's diff entry; null counts/sets when either side's collection is absent. */
function diffCollection(coll, beforeSide, afterSide) {
  const headline = HEADLINE_FIELDS[coll];
  const entry = {
    before: beforeSide.present ? beforeSide.byId.size : null,
    after: afterSide.present ? afterSide.byId.size : null,
    delta: null,
    added: null,
    removed: null,
    changed: null,
    stateChanged: null,
    unchanged: null,
    headline,
  };
  if (!beforeSide.present || !afterSide.present) return entry;
  entry.delta = entry.after - entry.before;
  entry.added = [...afterSide.byId.keys()].filter((id) => !beforeSide.byId.has(id)).sort();
  entry.removed = [...beforeSide.byId.keys()].filter((id) => !afterSide.byId.has(id)).sort();
  entry.changed = [];
  entry.stateChanged = [];
  let unchanged = 0;
  for (const [id, rec] of afterSide.byId) {
    const old = beforeSide.byId.get(id);
    if (!old) continue;
    const fields = changedFields(old, rec);
    if (fields.length === 0) {
      unchanged += 1;
    } else {
      entry.changed.push({ id, fields });
    }
    if (differs(old[headline], rec[headline])) {
      entry.stateChanged.push({ id, from: old[headline], to: rec[headline] });
    }
  }
  entry.changed.sort((x, y) => (x.id < y.id ? -1 : x.id > y.id ? 1 : 0));
  entry.stateChanged.sort((x, y) => (x.id < y.id ? -1 : x.id > y.id ? 1 : 0));
  entry.unchanged = unchanged;
  return entry;
}

/** A quest's stage: its status string, or `(missing)` when unusable (counted, never dropped). */
function questStage(rec) {
  return typeof rec.status === 'string' && rec.status !== '' ? rec.status : MISSING_STAGE;
}

/**
 * Quest stage movements over the valid-id quests of both sides: per-stage buckets with
 * {before, after, entries, exits, stayed} (before + entries - exits = after, and each stage's
 * entries/exits equal its incoming/outgoing transition sums), the transition counts incl. the
 * `(added)`/`(removed)` pseudo-stages, and the progression/regression subsets by STAGE_RANK.
 */
function diffQuestStages(beforeSide, afterSide) {
  if (!beforeSide.present || !afterSide.present) return null;
  // Counts are kept as structured (from -> to) pairs, never re-split from a rendered key: a
  // status containing `->` or colliding with a pseudo-stage cannot corrupt the accounting.
  const pairs = new Map();
  const bump = (from, to) => {
    if (!pairs.has(from)) pairs.set(from, new Map());
    const inner = pairs.get(from);
    inner.set(to, (inner.get(to) ?? 0) + 1);
  };
  const stages = new Map();
  const bucket = (s) => {
    if (!stages.has(s)) stages.set(s, { before: 0, after: 0, entries: 0, exits: 0, stayed: 0 });
    return stages.get(s);
  };
  for (const [id, rec] of beforeSide.byId) {
    const s = questStage(rec);
    bucket(s).before += 1;
    const next = afterSide.byId.get(id);
    if (!next) {
      bump(s, REMOVED_STAGE);
    } else if (questStage(next) !== s) {
      bump(s, questStage(next));
    } else {
      bucket(s).stayed += 1;
    }
  }
  for (const [id, rec] of afterSide.byId) {
    const s = questStage(rec);
    bucket(s).after += 1;
    if (!beforeSide.byId.has(id)) bump(ADDED_STAGE, s);
  }
  // Entries/exits are defined by the transitions themselves, so the per-stage sums hold by
  // construction: entries = arrivals from another stage or from (added); exits likewise.
  for (const [from, inner] of pairs) {
    for (const [to, n] of inner) {
      if (from !== ADDED_STAGE) bucket(from).exits += n;
      if (to !== REMOVED_STAGE) bucket(to).entries += n;
    }
  }
  const progressions = {};
  const regressions = {};
  const transitions = {};
  for (const from of [...pairs.keys()].sort()) {
    for (const to of [...pairs.get(from).keys()].sort()) {
      const n = pairs.get(from).get(to);
      const k = `${from}->${to}`;
      setKey(transitions, k, (Object.hasOwn(transitions, k) ? transitions[k] : 0) + n);
      if (!(from in STAGE_RANK) || !(to in STAGE_RANK)) continue;
      if (STAGE_RANK[to] > STAGE_RANK[from]) setKey(progressions, k, n);
      else if (STAGE_RANK[to] < STAGE_RANK[from]) setKey(regressions, k, n);
    }
  }
  const sortedStages = {};
  for (const s of [...stages.keys()].sort()) setKey(sortedStages, s, stages.get(s));
  return { stages: sortedStages, transitions, progressions, regressions };
}

/**
 * Fires opened/cleared/aged between the two sides, from the contract's firesFrom on each side's
 * valid records. `aged` is the persisting set (fires carry no birth time in the contract);
 * `ageDeltaS` is the gap between the two snapshots' `at` stamps, null when either is unparsable.
 * Null overall when a fire-relevant collection is absent on either side (already a gap).
 */
function diffFires(before, after, sides) {
  const fireColls = ['units', 'meters', 'machines', 'quests'];
  const complete = fireColls.every((c) => sides.before[c].present && sides.after[c].present);
  if (!complete) return null;
  const fireList = (side) => {
    const s = {};
    for (const c of fireColls) s[c] = side[c].valid;
    // A non-string machine state is contract-invalid and would throw inside firesFrom's regex;
    // it reads as '' there (no fire), exactly as an empty state does.
    s.machines = s.machines.map((m) => (typeof m.state === 'string' ? m : { ...m, state: '' }));
    return firesFrom(s);
  };
  const beforeFires = fireList(sides.before);
  const afterFires = fireList(sides.after);
  const beforeById = new Map(beforeFires.map((f) => [f.id, f]));
  const afterById = new Map(afterFires.map((f) => [f.id, f]));
  const opened = [...afterById.keys()].filter((id) => !beforeById.has(id)).sort();
  const cleared = [...beforeById.keys()].filter((id) => !afterById.has(id)).sort();
  const aged = [...afterById.keys()].filter((id) => beforeById.has(id)).sort();
  const levelChanged = aged
    .filter((id) => beforeById.get(id).level !== afterById.get(id).level)
    .map((id) => ({ id, from: beforeById.get(id).level, to: afterById.get(id).level }));
  const stamp = (snap) => {
    const v = snap && typeof snap === 'object' ? snap.at : undefined;
    return typeof v === 'string' || typeof v === 'number' ? Date.parse(v) : NaN;
  };
  const t0 = stamp(before);
  const t1 = stamp(after);
  const ageDeltaS = Number.isFinite(t0) && Number.isFinite(t1) ? (t1 - t0) / 1000 : null;
  return {
    before: beforeFires.length,
    after: afterFires.length,
    opened,
    cleared,
    aged,
    levelChanged,
    ageDeltaS,
  };
}

/**
 * The change summary between two snapshot-shaped reads: counts and id lists only, reconciling
 * per collection (before + delta = after) and per quest stage (before + entries - exits = after).
 * Pure and total — never throws, never mutates; damage is counted in `gaps`, never hidden.
 * @param {object} before the earlier snapshot-shaped read
 * @param {object} after the later snapshot-shaped read
 */
export function snapshotDiff(before, after) {
  const gaps = [];
  const sides = { before: {}, after: {} };
  for (const coll of COLLECTIONS) {
    sides.before[coll] = indexSide(before, 'before', coll, gaps);
    sides.after[coll] = indexSide(after, 'after', coll, gaps);
  }
  const collections = {};
  for (const coll of COLLECTIONS) {
    collections[coll] = diffCollection(coll, sides.before[coll], sides.after[coll]);
  }
  const sumOrNull = (fn) => {
    let total = 0;
    for (const coll of COLLECTIONS) {
      const v = fn(collections[coll]);
      if (v === null) return null;
      total += v;
    }
    return total;
  };
  const totals = {
    before: sumOrNull((c) => c.before),
    after: sumOrNull((c) => c.after),
    delta: null,
    added: sumOrNull((c) => (c.added === null ? null : c.added.length)),
    removed: sumOrNull((c) => (c.removed === null ? null : c.removed.length)),
    changed: sumOrNull((c) => (c.changed === null ? null : c.changed.length)),
    unchanged: sumOrNull((c) => c.unchanged),
  };
  totals.delta = totals.before !== null && totals.after !== null ? totals.after - totals.before : null;
  return {
    collections,
    totals,
    questStages: diffQuestStages(sides.before.quests, sides.after.quests),
    fires: diffFires(before, after, sides),
    gaps,
    gapCount: gaps.length,
  };
}
