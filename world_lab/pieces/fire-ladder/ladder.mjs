// The fire age ladder (row W-world-g43, 2026-12-16).
//
// Open fires bucketed by size class (<1h, <6h, <24h, older - the landed fire-card piece's
// classes) at a pinned read time, oldest first per bucket with a deterministic id tie-break.
// Per-bucket counts reconcile to the open-fire total; undated fires are counted separately and
// never bucketed by guess; cleared fires never appear; advancing the pinned read time moves fires
// between buckets exactly when they cross.
//
// Builds on the landed fires piece (fireState: first-seen tracking across updates, the floor rule
// "a piece may show fires better, never find fewer", src/feed/contract.js:97-98) and the landed
// fire-card piece (sizeClassForAge: edges belong to the older class - exactly 1h is <6h, exactly
// 24h is older; an unknown age is null, never invented). Neither is edited.
import { fireState } from '../fires/fires.mjs';
import { sizeClassForAge } from '../fire-card/fire-card.mjs';

/** The four size classes, young to old (the fire-card piece's classes). */
export const SIZE_CLASSES = Object.freeze(['<1h', '<6h', '<24h', 'older']);

// The largest |epoch ms| a Date can hold (the JS Date range, ±8.64e15). A finite number beyond it
// passes Number.isFinite but `new Date(ms).toISOString()` throws RangeError "Invalid time value",
// so such a time is unreadable and pins nothing - the same rule the sibling pieces pin for a
// read time (quest-card.mjs:46-57, stale-claims.mjs:26-32, seat-health.mjs:54-69).
const MAX_DATE_MS = 8.64e15;

/**
 * A time in any caller form (epoch ms, a Date, an ISO string) as epoch ms, or null.
 * Null when the value names no readable time: unparseable, non-finite, or outside the Date range
 * a Date can hold - never a crash and never a guessed time.
 */
function timeMs(value) {
  const ms = typeof value === 'number' ? value
    : value instanceof Date ? value.getTime()
    : typeof value === 'string' && value ? Date.parse(value)
    : Number.NaN;
  return Number.isFinite(ms) && Math.abs(ms) <= MAX_DATE_MS ? ms : null;
}

/** An age in ms, never negative (a clock-skewed future birth reads as age zero). */
function clampAgeMs(ms) {
  return ms > 0 ? ms : 0;
}

/**
 * A ladder state: one fire view of the world.
 *
 * `update(snapshot, at)` records when each fire first started burning (first-seen across updates;
 * a fire that goes out and comes back is born new) and keeps the current open-fire set - never
 * fewer fires than contract.firesFrom.
 *
 * `ladder(options)` buckets the current open fires by age at the pinned read time
 * (`options.at`, aliases `readAt`/`now`: epoch ms, a Date, or an ISO string):
 *   ageMs = pinnedReadMs - firstSeenMs, clamped at zero
 *   class = sizeClassForAge(ageMs)
 * Without a pinned read time no fire can be dated: every open fire is undated, none is bucketed,
 * pinned_at is null (never a guessed age).
 * @returns {{
 *   update: (snapshot: object, at?: string|number) => object[],
 *   ladder: (options?: {at?: string|number|Date, readAt?: string|number|Date, now?: string|number|Date}) => object,
 *   fires: () => object[],
 *   seen: () => Map<string, number>,
 * }}
 */
export function ladderState() {
  const state = fireState();

  /**
   * One update of the world: the fires of `snapshot` (the reference rule, never fewer), each
   * primed with its first-seen time when it first shows. Fires absent from this update are
   * forgotten, so a returning fire is born new.
   * @param {object} snapshot a world snapshot (`b4l-world/1`)
   * @param {string|number} [at] when this world was read (ISO time or epoch ms)
   * @returns {object[]} the current open fires, `{id, region, level, age_s, size, owner}`
   */
  function update(snapshot, at) {
    return state.update(snapshot, at);
  }

  /**
   * The ladder at a pinned read time.
   * @param {object} [options]
   * @param {string|number|Date} [options.at] the pinned read time (aliases `readAt`, `now`);
   *   absent means no read time is pinned and every open fire is undated
   * @returns {{
   *   piece: string, pinned_at: string|null,
   *   buckets: { '<1h': object[], '<6h': object[], '<24h': object[], older: object[] },
   *   counts: { '<1h': number, '<6h': number, '<24h': number, older: number },
   *   dated: number, undated: object[], open: number
   * }} each bucket entry is `{id, region, level, age_ms, age_s}`, oldest first per bucket with
   *   ties broken deterministically by id; `counts` sums to `dated`; `dated + undated.length === open`
   */
  function ladder(options = {}) {
    const readMs = timeMs(options?.at ?? options?.readAt ?? options?.now);
    const pinnedAt = readMs !== null ? new Date(readMs).toISOString() : null;
    const seen = state.seen();
    const buckets = {};
    for (const k of SIZE_CLASSES) buckets[k] = [];
    const undated = [];
    for (const f of state.fires()) {
      const firstSeen = seen.get(f.id);
      let ageMs = null;
      if (readMs !== null && typeof firstSeen === 'number' && Number.isFinite(firstSeen)) {
        ageMs = clampAgeMs(readMs - firstSeen);
      }
      const cls = ageMs === null ? null : sizeClassForAge(ageMs);
      const entry = {
        id: f.id, region: f.region, level: f.level,
        age_ms: ageMs, age_s: ageMs === null ? null : ageMs / 1000,
      };
      if (cls === null || !(cls in buckets)) { undated.push(entry); continue; }
      buckets[cls].push(entry);
    }
    for (const k of SIZE_CLASSES) {
      buckets[k].sort((a, b) => (b.age_ms ?? 0) - (a.age_ms ?? 0) || (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
    }
    const counts = {};
    let dated = 0;
    for (const k of SIZE_CLASSES) { counts[k] = buckets[k].length; dated += buckets[k].length; }
    return {
      piece: 'fire-ladder',
      pinned_at: pinnedAt,
      buckets,
      counts,
      undated,
      dated,
      open: dated + undated.length,
    };
  }

  return { update, ladder, fires: state.fires, seen: state.seen };
}
