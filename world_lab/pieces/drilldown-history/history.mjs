// Visit history: the back/forward stack of regions the user has drilled into
// (world -> region -> sub-view), layered on the landed drilldown piece's
// transitions without touching its folder.
//
// Each stack entry is plain serialisable data: a region id plus a camera
// snapshot exactly as the drilldown piece carries it (drilldown.state() at
// entry time). Browser semantics:
//   * push() on drill-in: appended at the current position; the forward cache
//     (every entry ahead of the current position) is dropped first, so a fresh
//     drill-in from mid-stack clears forward;
//   * back() moves one step toward the root; at the root it is a no-op that
//     returns the current state — never throws, never underflows;
//   * forward() moves one step toward the tip; at the tip it is a no-op that
//     returns the current state;
//   * cycles (A->B->A) are kept as visited, never silently deduped;
//   * stack depth is capped at maxDepth (stated default DEFAULT_MAX_DEPTH =
//     50): when a push exceeds it the oldest entries are dropped from the
//     bottom, the drop count is recorded, and the current position is
//     preserved (shifted down with the stack).
//
// No DOM, no three.js, no render loop, no I/O: a seat stores and restores it
// with JSON.parse/JSON.stringify.

export const DEFAULT_MAX_DEPTH = 50;
export const HISTORY_VERSION = 1;

function assertMaxDepth(value) {
  if (typeof value !== 'number') throw new TypeError(`maxDepth must be a number (${JSON.stringify(value)})`);
  if (!Number.isInteger(value) || value < 1) {
    throw new RangeError(`maxDepth must be an integer >= 1 (${value})`);
  }
  return value;
}

function assertRegionId(id) {
  if (typeof id !== 'string') throw new TypeError(`region id must be a string (${JSON.stringify(id)})`);
  if (id === '') throw new RangeError('region id must not be empty');
}

function isEntry(v) {
  return v !== null && typeof v === 'object' && !Array.isArray(v);
}

function corruptEntry(i, reason) {
  return new Error(`history entry at index ${i} is corrupted: ${reason}`);
}

/**
 * Create a visit-history stack.
 * @param {object} [opts]
 * @param {number} [opts.maxDepth=DEFAULT_MAX_DEPTH] Stated maximum stack depth
 *   (an integer >= 1). Overflows drop the oldest entries from the bottom and
 *   count them in `dropped`.
 */
export function createVisitHistory(opts = {}) {
  if (opts === null) opts = {};
  if (typeof opts !== 'object' || Array.isArray(opts)) {
    throw new TypeError('createVisitHistory options must be an object');
  }
  let maxDepth = assertMaxDepth(opts.maxDepth === undefined ? DEFAULT_MAX_DEPTH : opts.maxDepth);

  let entries = [];   // { regionId, camera }[]
  let position = -1;  // index of the current entry; -1 means the stack is empty
  let dropped = 0;    // oldest entries dropped by the cap, total

  /** Readable snapshot of the stack: a fresh object on every call. */
  function snapshot() {
    return {
      version: HISTORY_VERSION,
      maxDepth,
      position,
      dropped,
      canBack: position > 0,
      canForward: position >= 0 && position < entries.length - 1,
      current: position >= 0 ? entries[position] : null,
      entries: entries.map((e) => ({ regionId: e.regionId, camera: e.camera })),
    };
  }

  return {
    get maxDepth() { return maxDepth; },
    get dropped() { return dropped; },
    get position() { return position; },
    get canBack() { return position > 0; },
    get canForward() { return position >= 0 && position < entries.length - 1; },
    get current() { return position >= 0 ? entries[position] : null; },
    /** Readable snapshot of the stack: a fresh object on every call. */
    state() { return snapshot(); },

    /** Drill in: append {regionId, camera} at the current position after
     *  dropping the forward cache. Cycles are kept as new visits. */
    push(regionId, camera) {
      assertRegionId(regionId);
      if (position < entries.length - 1) entries.length = position + 1; // drop forward cache
      entries.push({ regionId, camera });
      position = entries.length - 1;
      if (entries.length > maxDepth) {
        const cut = entries.length - maxDepth;
        entries = entries.slice(cut);
        position -= cut;
        dropped += cut;
      }
      return snapshot();
    },

    /** One step toward the root. At the root (or an empty stack) it is a
     *  no-op that returns the current state — never throws, never underflows. */
    back() {
      if (position > 0) position -= 1;
      return snapshot();
    },

    /** One step toward the tip. At the tip (or an empty stack) it is a
     *  no-op that returns the current state — never throws. */
    forward() {
      if (position >= 0 && position < entries.length - 1) position += 1;
      return snapshot();
    },

    /** Serialisable snapshot: { version, maxDepth, dropped, position, entries }
     *  — JSON-safe when the camera snapshots are. */
    serialise() {
      return {
        version: HISTORY_VERSION,
        maxDepth,
        dropped,
        position,
        entries: entries.map((e) => ({ regionId: e.regionId, camera: e.camera })),
      };
    },

    /**
     * Replace the stack from a serialised snapshot. A corrupted entry is
     * refused with its index named ("history entry at index 2 is corrupted:
     * ..."); so are a corrupted position, maxDepth or entries array. The
     * stack is left untouched when restoration is refused.
     */
    restore(serialised) {
      if (!serialised || typeof serialised !== 'object' || Array.isArray(serialised)) {
        throw new TypeError('history serialised state must be an object');
      }
      const { version, maxDepth: md, dropped: dr, position: pos, entries: ents } = serialised;
      if (version !== undefined && version !== HISTORY_VERSION) {
        throw new Error(`unsupported history version ${JSON.stringify(version)} (expected ${HISTORY_VERSION})`);
      }
      const depth = md === undefined ? maxDepth : assertMaxDepth(md);
      if (!Array.isArray(ents)) throw new TypeError('history entries must be an array');
      for (let i = 0; i < ents.length; i += 1) {
        const e = ents[i];
        if (!isEntry(e)) throw corruptEntry(i, `expected an object, got ${JSON.stringify(e)}`);
        if (typeof e.regionId !== 'string' || e.regionId === '') {
          throw corruptEntry(i, `region id must be a non-empty string, got ${JSON.stringify(e.regionId)}`);
        }
      }
      let posn;
      if (pos === undefined) {
        if (ents.length === 0) posn = -1;
        else throw new Error('history position is corrupted: missing for a non-empty stack');
      } else if (!Number.isInteger(pos)) {
        throw new Error(`history position is corrupted: not an integer (${JSON.stringify(pos)})`);
      } else if (ents.length === 0) {
        if (pos !== -1) throw new Error(`history position is corrupted: ${pos} for an empty stack`);
        posn = -1;
      } else if (pos < 0 || pos >= ents.length) {
        throw new Error(`history position is corrupted: ${pos} outside [0, ${ents.length - 1}]`);
      } else {
        posn = pos;
      }
      if (dr !== undefined) {
        if (typeof dr !== 'number' || !Number.isInteger(dr) || dr < 0) {
          throw new Error(`history dropped count is corrupted: ${JSON.stringify(dr)}`);
        }
        dropped = dr;
      }
      // Apply the recorded cap only once every other field has validated, so a
      // refused restore leaves the receiving instance (cap included) untouched.
      maxDepth = depth;
      entries = ents.map((e) => ({ regionId: e.regionId, camera: e.camera }));
      position = posn;
      return snapshot();
    },
  };
}

/**
 * Read the camera snapshot the drilldown piece carries at entry time.
 * Duck-typed: needs drilldown.state() returning { regionId, ... }. Returns
 * { regionId, camera: drilldown.state() } while a region is drilled in, or
 * null at the map (nothing to record). Throws TypeError for anything that is
 * not a drilldown controller.
 */
export function captureDrilldown(drilldown) {
  if (!drilldown || typeof drilldown.state !== 'function') {
    throw new TypeError('captureDrilldown needs a drilldown controller exposing state()');
  }
  const st = drilldown.state();
  if (st.regionId === null || st.regionId === undefined) return null;
  return { regionId: st.regionId, camera: st };
}
