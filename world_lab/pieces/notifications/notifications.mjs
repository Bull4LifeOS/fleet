// Sound-free notification layer (row SL-X W-world-g13, 2026-12-16).
//
// World events become visual notices only: a stacking notice model with a severity on
// every notice, its source and its age named (the HUD tail shape, pieces/hud/format.js),
// dedupe of repeats while a notice is visible, expiry by age, and a hard cap on how many
// notices can be visible at once. This module is sound-free by construction: it never
// touches a sound API, and it never schedules anything - notices appear on notify() and
// leave on the next event or clock read (list / visible / prune / stats with a time),
// never on a redraw the caller did not ask for. A caller that reads at a fake or a real
// clock drives expiry itself, exactly like the rest loop drives rendering elsewhere.
//
// Events are derived, never stored in the contract: eventsFromFires and
// eventsFromSnapshotDiff diff successive fire sets / snapshots (the landed fires piece
// derives fires with firesFrom; a new fire id is "opened", a vanished one "cleared").
// The Suite may also call notify() directly with its own event objects (for example an
// answered ask, which has no feed collection yet - see the piece README's CONTRACT ASK).

import { firesFrom } from '../../src/feed/contract.js';
import { ageLabel, sourceOf } from '../hud/format.js';

/** The hard cap on visible notices: a corner stack of five, never more, in any caller's config. */
export const MAX_NOTICES = 5;

/** The default notice lifetime: a notice expires 30 s after it was born or last refreshed. */
export const DEFAULT_TTL_MS = 30_000;

/** Every world-event kind this layer turns into a notice. Anything else is counted, not shown. */
export const EVENT_KINDS = Object.freeze([
  'fire-opened',
  'fire-cleared',
  'quest-landed',
  'region-changed',
  'ask-answered',
]);

/** Severity ranks: a higher rank survives overflow longer. Success is the lowest, critical the highest. */
export const SEVERITY_RANK = Object.freeze({ success: 0, info: 1, warning: 2, critical: 3 });

const KIND_SET = new Set(EVENT_KINDS);

/** Where each fire source kind is fed from, in snapshot.sources keys (the HUD collection map). */
const FIRE_COLLECTION = Object.freeze({ meter: 'meters', unit: 'units', machine: 'machines', quest: 'quests' });

/** One non-empty trimmed string, or null. Event fields arrive untyped, so read them defensively. */
function str(v) {
  if (typeof v === 'string') {
    const t = v.trim();
    return t === '' ? null : t;
  }
  return null;
}

/** A region-ish field: a plain id string, or an object carrying id/key. Anything else is null. */
function regionOf(v) {
  if (typeof v === 'string') return str(v);
  if (v && typeof v === 'object') return str(v.id) ?? str(v.key);
  return null;
}

/**
 * One time value as epoch ms: an epoch-ms number, an ISO string, or a Date. Returns null
 * when the value names no time, so callers fall back instead of poisoning ages with NaN.
 * A finite number beyond the JS Date range (±8.64e15 ms) names no time too: it has no Date
 * form, and `toISOString()` on it would throw RangeError instead of reading as no time.
 */
function timeMs(v) {
  if (typeof v === 'number' && Number.isFinite(v) && Math.abs(v) <= 8.64e15) return v;
  if (v instanceof Date) {
    const t = v.getTime();
    return Number.isFinite(t) ? t : null;
  }
  if (typeof v === 'string' && v.trim() !== '') {
    const t = Date.parse(v);
    return Number.isNaN(t) ? null : t;
  }
  return null;
}

/** A time value stored on a notice, as an ISO string (or null when it names no time). */
function isoOf(v) {
  const t = timeMs(v);
  if (t === null) return null;
  const d = new Date(t);
  return Number.isNaN(d.getTime()) ? null : d.toISOString();
}

/**
 * The canonical kind of an event: lowercased, with '_' / '.' / space separators read as '-',
 * so 'fire_opened', 'fire.opened' and 'Fire Opened' are the one kind 'fire-opened'. An event
 * may name its kind as `kind` or as `type`. Anything unusable reads as '' (unknown).
 */
function kindOf(event) {
  const raw = event && typeof event === 'object' ? (str(event.kind) ?? str(event.type)) : null;
  if (!raw) return '';
  return raw.toLowerCase().replace(/[\s_.]+/g, '-');
}

/**
 * The severity of one event. An explicit `severity` naming a known rank wins; otherwise the
 * kind decides: a RED fire opening is critical, any other fire opening is a warning, a fire
 * clearing or a quest landing is a success, and a region change or an answered ask is info.
 * An unknown kind has no severity and reads null (it produces no notice).
 * @param {{kind?: string, type?: string, level?: string, severity?: string}|null} event
 * @returns {'critical'|'warning'|'info'|'success'|null}
 */
export function severityOf(event) {
  if (!event || typeof event !== 'object') return null;
  const kind = kindOf(event);
  if (!KIND_SET.has(kind)) return null;
  const explicit = str(event.severity)?.toLowerCase();
  if (explicit && explicit in SEVERITY_RANK) return explicit;
  if (kind === 'fire-opened') {
    return str(event.level)?.toUpperCase() === 'RED' ? 'critical' : 'warning';
  }
  if (kind === 'fire-cleared' || kind === 'quest-landed') return 'success';
  return 'info';
}

/** The default one-line title of a notice whose event carries no title/message of its own. */
function defaultTitle(kind, ref, region, level) {
  const what = ref ?? region ?? '';
  const head = {
    'fire-opened': 'Fire opened',
    'fire-cleared': 'Fire cleared',
    'quest-landed': 'Quest landed',
    'region-changed': region ? `Region changed to ${region}` : 'Region changed',
    'ask-answered': 'Ask answered',
  }[kind];
  const tail = [what && kind !== 'region-changed' ? what : '', level ?? ''].filter(Boolean).join(' ');
  return tail ? `${head} ${tail}` : head;
}

/**
 * The source of one event as {name, at}: an explicit source object or string wins, then
 * `sourceName`, then the event's own `sourceAt` time. A missing source is honestly
 * 'unknown' with no time - never an invented name (the HUD sourceOf rule).
 */
function sourceOfEvent(event) {
  const s = event.source;
  if (s && typeof s === 'object') {
    return { name: str(s.name) ?? 'unknown', at: isoOf(s.at) ?? isoOf(event.sourceAt) };
  }
  return {
    name: str(s) ?? str(event.sourceName) ?? 'unknown',
    at: isoOf(event.sourceAt),
  };
}

/** Born-or-refreshed title: the event's own title/message when given, else the kind default. */
function titleOf(event, kind, ref, region, level) {
  return str(event.title) ?? str(event.message) ?? defaultTitle(kind, ref, region, level);
}

/**
 * A notification layer: one instance per visible stack (one world view / live session).
 * Options: `maxNotices` (honoured below MAX_NOTICES, clamped at it - the hard cap holds
 * even under a larger ask; 0 shows nothing) and `ttlMs` (the notice lifetime). A bad
 * option is a programmer error and throws TypeError; bad event data never throws.
 * @param {{maxNotices?: number, ttlMs?: number}} [options]
 * @returns {{
 *   notify: (event: object|null, now?: string|number|Date) => object|null,
 *   notifyMany: (events: Iterable<object>, now?: string|number|Date) => object,
 *   list: (now?: string|number|Date) => object[],
 *   visible: (now?: string|number|Date) => object[],
 *   prune: (now?: string|number|Date) => number,
 *   stats: (now?: string|number|Date) => object,
 *   dismiss: (id: string, now?: string|number|Date) => boolean,
 *   clear: () => number,
 * }}
 */
export function createNotifications(options = {}) {
  const opts = options ?? {};
  if (typeof opts !== 'object') throw new TypeError('createNotifications options must be an object');
  let cap = MAX_NOTICES;
  if (opts.maxNotices !== undefined) {
    if (!Number.isInteger(opts.maxNotices) || opts.maxNotices < 0) {
      throw new TypeError(`maxNotices must be a non-negative integer, got ${opts.maxNotices}`);
    }
    cap = Math.min(opts.maxNotices, MAX_NOTICES);
  }
  let ttlMs = DEFAULT_TTL_MS;
  if (opts.ttlMs !== undefined) {
    if (typeof opts.ttlMs !== 'number' || !Number.isFinite(opts.ttlMs) || opts.ttlMs <= 0) {
      throw new TypeError(`ttlMs must be a positive finite number, got ${opts.ttlMs}`);
    }
    ttlMs = opts.ttlMs;
  }

  /** Visible internal notices, each plus a private insertion sequence for recency/age ties. */
  let current = [];
  let seq = 0;
  const counters = {
    eventsIn: 0,
    noticesShown: 0,
    deduped: 0,
    droppedOverflow: 0,
    evicted: 0,
    expired: 0,
    unknown: 0,
  };

  /** The read clock: an explicit now, else the event's own at, else the real clock. */
  function clockMs(now, event) {
    return timeMs(now) ?? (event ? timeMs(event.at) : null) ?? Date.now();
  }

  /** Remove every notice whose deadline the read clock has reached; returns how many left. */
  function pruneAt(ms) {
    const before = current.length;
    current = current.filter((n) => n.expiresAt > ms);
    const gone = before - current.length;
    counters.expired += gone;
    return gone;
  }

  /** A public copy of one notice at one read time: ages and the source/age text computed now. */
  function copyOf(n, ms) {
    const ageMs = Math.max(0, ms - n.bornAt);
    const age = ageLabel(n.bornAtIso, ms);
    const sourceAge = ageLabel(n.sourceAt, ms);
    return {
      id: n.id,
      kind: n.kind,
      severity: n.severity,
      severityRank: n.severityRank,
      region: n.region,
      ref: n.ref,
      title: n.title,
      source: n.source,
      sourceAt: n.sourceAt,
      bornAt: n.bornAt,
      expiresAt: n.expiresAt,
      count: n.count,
      ageMs,
      age,
      sourceAge,
      text: `${n.title}  [src ${n.source}, ${sourceAge} old]`,
    };
  }

  /** The weakest notice to drop under overflow: lowest severity, then oldest born, then oldest seq. */
  function victimIndex() {
    let victim = 0;
    for (let i = 1; i < current.length; i += 1) {
      const a = current[i];
      const b = current[victim];
      if (
        a.severityRank < b.severityRank
        || (a.severityRank === b.severityRank && a.bornAt < b.bornAt)
        || (a.severityRank === b.severityRank && a.bornAt === b.bornAt && a.seq < b.seq)
      ) victim = i;
    }
    return victim;
  }

  /**
   * One world event in. A known kind shows exactly one notice (or refreshes the visible
   * one for the same kind+subject, counting the dedupe); an unknown kind is counted and
   * shows nothing. Expiry runs first, at the event's own clock read - that, never a
   * schedule, is how expired notices leave. Returns the notice copy, or null when the
   * event is unknown or the notice itself dropped under the cap on arrival.
   */
  function notify(event, now) {
    counters.eventsIn += 1;
    const ms = clockMs(now, eventish(event));
    pruneAt(ms);
    const severity = severityOf(event);
    if (!severity) {
      counters.unknown += 1;
      return null;
    }
    const kind = kindOf(event);
    const region = regionOf(event.region);
    const subject = str(event.id) ?? str(event.ref) ?? region
      ?? str(event.title) ?? str(event.message);
    // An unnamed event gets a unique identity: it must stack, never falsely dedupe others.
    const id = `${kind}:${subject ?? `#${seq + 1}`}`;
    const ref = str(event.ref) ?? subject;
    const level = str(event.level)?.toUpperCase() ?? null;
    const eventTtl = typeof event.ttlMs === 'number' && Number.isFinite(event.ttlMs) && event.ttlMs > 0
      ? event.ttlMs
      : ttlMs;
    const rank = SEVERITY_RANK[severity];

    const existing = current.find((n) => n.id === id);
    if (existing) {
      existing.count += 1;
      existing.bornAt = ms;
      existing.bornAtIso = new Date(ms).toISOString();
      existing.expiresAt = ms + eventTtl;
      existing.seq = ++seq;
      if (rank > existing.severityRank) {
        existing.severity = severity;
        existing.severityRank = rank;
      }
      if (region) existing.region = region;
      if (ref) existing.ref = ref;
      const src = sourceOfEvent(event);
      if (event.source !== undefined || event.sourceName !== undefined || event.sourceAt !== undefined) {
        existing.source = src.name;
        existing.sourceAt = src.at;
      }
      const titled = str(event.title) ?? str(event.message);
      if (titled) existing.title = titled;
      counters.deduped += 1;
      return copyOf(existing, ms);
    }

    const src = sourceOfEvent(event);
    const notice = {
      id,
      kind,
      severity,
      severityRank: rank,
      region,
      ref,
      title: titleOf(event, kind, ref, region, level),
      source: src.name,
      sourceAt: src.at,
      bornAt: ms,
      bornAtIso: new Date(ms).toISOString(),
      expiresAt: ms + eventTtl,
      count: 1,
      seq: ++seq,
    };
    current.push(notice);
    let droppedOnArrival = false;
    while (current.length > cap) {
      const [victim] = current.splice(victimIndex(), 1);
      counters.droppedOverflow += 1;
      if (victim === notice) droppedOnArrival = true;
      else counters.evicted += 1;
    }
    if (droppedOnArrival) return null;
    counters.noticesShown += 1;
    return copyOf(notice, ms);
  }

  function eventish(event) {
    return event && typeof event === 'object' ? event : undefined;
  }

  /**
   * A batch of events at one clock read; returns the batch's own deltas (never cumulative):
   * {events, shown, deduped, droppedOverflow, unknown, expired}. A non-iterable batch is
   * an empty batch, not a crash.
   */
  function notifyMany(events, now) {
    const before = { ...counters };
    const list = events && typeof events[Symbol.iterator] === 'function' ? [...events] : [];
    for (const e of list) notify(e, now);
    return {
      events: list.length,
      shown: counters.noticesShown - before.noticesShown,
      deduped: counters.deduped - before.deduped,
      droppedOverflow: counters.droppedOverflow - before.droppedOverflow,
      unknown: counters.unknown - before.unknown,
      expired: counters.expired - before.expired,
    };
  }

  /** The visible notices, newest first, at one clock read (expiry runs at the read). Copies. */
  function list(now) {
    const ms = clockMs(now, undefined);
    pruneAt(ms);
    return [...current]
      .sort((a, b) => b.bornAt - a.bornAt || b.seq - a.seq)
      .map((n) => copyOf(n, ms));
  }

  /** The explicit clock read: drop expired notices now, report how many left. */
  function prune(now) {
    return pruneAt(clockMs(now, undefined));
  }

  /**
   * The counters, plus the current visible count. With a time argument the read also
   * prunes expired notices first; without one it reports the stored stack as-is (expiry
   * is event-driven, so no time means no read means nothing secretly leaves).
   */
  function stats(now) {
    if (now !== undefined) pruneAt(clockMs(now, undefined));
    return { ...counters, visible: current.length };
  }

  /** Remove one visible notice by its notice id (the `kind:subject` id). Returns whether it was there. */
  function dismiss(id, now) {
    if (now !== undefined) pruneAt(clockMs(now, undefined));
    const i = current.findIndex((n) => n.id === id);
    if (i < 0) return false;
    current.splice(i, 1);
    return true;
  }

  /** Empty the stack. Counters are cumulative history and stay; returns how many notices left. */
  function clear() {
    const n = current.length;
    current = [];
    return n;
  }

  return { notify, notifyMany, list, visible: list, prune, stats, dismiss, clear };
}

/** The source a fire event names: the snapshot's source for its collection, else its own kind. */
function fireSource(fire, snapshot) {
  const coll = FIRE_COLLECTION[fire?.source];
  if (snapshot && coll) return sourceOf(snapshot, coll);
  const name = str(fire?.source);
  return { name: name ?? 'unknown', at: null };
}

/**
 * The events between two fire sets (firesFrom outputs, or firefx-style lists carrying
 * id/region/source/ref/level): a fire id only in `next` opened, one only in `prev`
 * cleared. Opened events come first in next order, then cleared in prev order. With a
 * snapshot, each event's source is that collection's named source and read time; without
 * one, the source is the fire's own source kind with no time. Non-arrays read as empty.
 * @param {object[]} prevFires
 * @param {object[]} nextFires
 * @param {object} [snapshot]
 * @returns {object[]}
 */
export function eventsFromFires(prevFires, nextFires, snapshot) {
  const prev = Array.isArray(prevFires) ? prevFires : [];
  const next = Array.isArray(nextFires) ? nextFires : [];
  const prevIds = new Set(prev.map((f) => f?.id));
  const nextIds = new Set(next.map((f) => f?.id));
  const out = [];
  for (const f of next) {
    if (!f || prevIds.has(f.id)) continue;
    out.push({
      kind: 'fire-opened', id: f.id, ref: str(f.ref) ?? f.id, region: regionOf(f.region),
      level: str(f.level)?.toUpperCase() ?? null, why: str(f.why),
      source: fireSource(f, snapshot), at: str(snapshot?.at),
    });
  }
  for (const f of prev) {
    if (!f || nextIds.has(f.id)) continue;
    out.push({
      kind: 'fire-cleared', id: f.id, ref: str(f.ref) ?? f.id, region: regionOf(f.region),
      level: str(f.level)?.toUpperCase() ?? null, why: str(f.why),
      source: fireSource(f, snapshot), at: str(snapshot?.at),
    });
  }
  return out;
}

/** The fires of a snapshot, or [] when the snapshot carries no usable fire inputs. */
function safeFires(snapshot) {
  if (!snapshot || typeof snapshot !== 'object') return [];
  try {
    return firesFrom(snapshot);
  } catch {
    return [];
  }
}

/** The records of one collection of a snapshot, or [] when absent. */
function recordsOf(snapshot, coll) {
  const rows = snapshot && typeof snapshot === 'object' ? snapshot[coll] : null;
  return Array.isArray(rows) ? rows : [];
}

/**
 * The world events between two snapshots (either may be null: a null prev reads as an
 * empty world, so every current fire opens). Fire opened/cleared come from the fire-id
 * diff; a quest landed is a quest present in both whose status becomes 'done' (a quest
 * that merely disappears from an open-rows snapshot is not a landing - it may be void);
 * a region change is any record present in both whose region differs. Every event names
 * its collection's snapshot source and carries the newer snapshot's `at`. Order: fires,
 * then landings, then region changes, each in snapshot order.
 * @param {object|null} prev
 * @param {object|null} next
 * @returns {object[]}
 */
export function eventsFromSnapshotDiff(prev, next) {
  if (!next || typeof next !== 'object') return [];
  const at = str(next.at);
  const out = eventsFromFires(safeFires(prev), safeFires(next), next);

  const prevQuests = new Map(recordsOf(prev, 'quests').filter((q) => q?.id).map((q) => [q.id, q]));
  for (const q of recordsOf(next, 'quests')) {
    if (!q?.id) continue;
    const before = prevQuests.get(q.id);
    if (before && before.status !== 'done' && q.status === 'done') {
      out.push({
        kind: 'quest-landed', id: q.id, ref: q.id, region: regionOf(q.region),
        title: str(q.title), source: sourceOf(next, 'quests'), at,
      });
    }
  }

  for (const coll of ['units', 'jobs', 'meters', 'machines', 'quests']) {
    const beforeById = new Map(recordsOf(prev, coll).filter((r) => r?.id).map((r) => [r.id, r]));
    for (const rec of recordsOf(next, coll)) {
      if (!rec?.id) continue;
      const before = beforeById.get(rec.id);
      if (before && regionOf(before.region) && regionOf(rec.region) && before.region !== rec.region) {
        out.push({
          kind: 'region-changed', id: `${coll}:${rec.id}`, ref: rec.id, region: regionOf(rec.region),
          source: sourceOf(next, coll), at,
        });
      }
    }
  }
  return out;
}
