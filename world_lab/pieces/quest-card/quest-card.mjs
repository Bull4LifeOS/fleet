// The quest detail card (world_lab/pieces/quest-card): one board row (quest) expanded — region,
// stage now, age at a pinned read time, owner-or-none, and its stage history read from the landed
// replay journal's deltas for that row id. Pure: no I/O, no wall clock (the read time is pinned by
// the caller, defaulting to the snapshot cut), no state; outputs are frozen and inputs never mutated.
// One goal, one source: regions/statuses come from the engine contract, sitting/heat extend the
// landed quests piece by import, and history reads the contract delta shape — seams and decisions
// (brief READY/landed words vs contract statuses, the producer's region rules) are in README.md.
import { REGIONS, REGION_IDS, QUEST_STATUS } from '../../src/feed/contract.js';
import { isSitting, ageHeat } from '../quests/quests.mjs';

/** The history status of a row no journal event has been read for yet (DONE WHEN 3). */
export const NO_READER_YET = 'no reader yet';

const STAGE_SOURCE = 'quest.status (contract QUEST_STATUS, src/feed/contract.js:29)';
const AGE_SOURCE = 'quest.age_h filing age at source_at (tools/snapshot.py:172-180); '
  + 'age_h_at_read projects by (read_at - source_at) when both are pinned';
const OWNER_SOURCE = 'quest.assignee (contract Quest field, src/feed/contract.js:40)';
const DELTAS_SOURCE = 'replay journal deltas filtered to coll=quests and this row id '
  + '(delta shape src/feed/contract.js:46-47)';
const SNAPSHOTS_SOURCE = 'successive snapshots diffed at this row id (ReplayBuffer.at(seq) snapshots)';
const REPLAY_SOURCE = 'landed ReplayBuffer.at(seq) snapshots diffed at this row id (oldestSeq..seq)';

// The snapshot producer's region keyword priority (tools/snapshot.py:60-70, read 2026-12-16),
// copied because the producer is Python and no JS regionOf exists in the contract yet — see the
// CONTRACT ASK in README.md. Order is load-bearing: the first tuple with a substring match wins,
// and no tuple maps to R8 (R8 is the fallthrough, tools/snapshot.py:80).
const REGION_KEYWORDS = Object.freeze([
  ['R5', Object.freeze(['phone', 'seat_app', 'adb'])],
  ['R6', Object.freeze(['burst', 'runner', 'fleet_repo', 'github', 'lane_'])],
  ['R1', Object.freeze(['gpu', 'hunt', 'loop', 'sweep', 'candle', 'stage2', 'kernel', 'card_parity',
    'trunk', 'ship', 'confirm', 'shard', 'hlev', 'engine_lab', 'grid', 'run_gate'])],
  ['R2', Object.freeze(['bot', 'fund', 'live_tag', 'sim_fidelity', 'twin', 'live_stale'])],
  ['R9', Object.freeze(['model', 'provider', 'key_', 'census_model', 'rate', 'stealth', 'gateway', 'litellm'])],
  ['R7', Object.freeze(['vitals', 'machine', 'load', 'ram', 'desktop', 'backup', 'uptime', 'vultr',
    'window', 'flash', 'process', 'census', 'disk', 'idle'])],
  ['R4', Object.freeze(['seat', 'free_', 'strength', 'roster', 'skill', 'expert', 'context_load',
    'burn', 'opencode', 'hermes'])],
  ['R10', Object.freeze(['retro', 'memory', 'lead_hold', 'correction', 'playbook', 'sl_', 'superleader'])],
  ['R3', Object.freeze(['site', 'suite', 'page', 'broadcast', 'guides', 'dead_links', 'release',
    'publish', 'feed_age'])],
]);

const regionById = new Map(REGIONS.map((r) => [r.id, r]));
const round6 = (x) => Math.round(x * 1e6) / 1e6;
const HOUR_MS = 3600000;
// Largest |ms| a Date can hold: finite numbers beyond this (e.g. 1e20) pass Number.isFinite
// but new Date(ms).toISOString() throws RangeError, so they read as unreadable pins, not crashes.
const MAX_DATE_MS = 8.64e15;

/** Epoch ms for a pinned time in any caller form (ISO string, Date, epoch ms); null when unreadable. */
function parseMs(v) {
  const ms = typeof v === 'number' ? v
    : v instanceof Date ? v.getTime()
    : typeof v === 'string' ? Date.parse(v)
    : Number.NaN;
  return Number.isFinite(ms) && Math.abs(ms) <= MAX_DATE_MS ? ms : null;
}

/**
 * The region a quest card shows, with the reason counted by questCards.
 * A valid record region is authoritative (the landed quests piece reads it verbatim): non-R8 reads
 * `record`, and R8 reads `unmapped` because the snapshot producer reaches R8 only as its keyword
 * fallthrough (tools/snapshot.py:60-80). A missing/invalid region is derived from title+lane by the
 * producer's keyword priority (`keyword:<word>`), else falls through to the R8 board region with the
 * missing/unknown reason; the record's given region string is preserved in `given`.
 * @param {object} quest a contract Quest record (or anything malformed — read as no region)
 * @returns {object} frozen {id, key, name, mapped, reason, source, given}; id is always a contract region
 */
export function regionOfQuest(quest) {
  const given = typeof quest?.region === 'string' && quest.region !== '' ? quest.region : null;
  if (given !== null && REGION_IDS.includes(given)) {
    const r = regionById.get(given);
    if (given === 'R8') {
      return Object.freeze({
        id: 'R8', key: r.key, name: r.name, mapped: false, reason: 'unmapped', given,
        source: 'quest.region = R8: producer fallthrough (no keyword maps to R8, tools/snapshot.py:60-80)',
      });
    }
    return Object.freeze({
      id: given, key: r.key, name: r.name, mapped: true, reason: 'record', given,
      source: 'quest.region (contract region verified against REGION_IDS, src/feed/contract.js:25)',
    });
  }
  const text = (`${typeof quest?.title === 'string' ? quest.title : ''} `
    + `${typeof quest?.lane === 'string' ? quest.lane : ''}`).toLowerCase();
  for (const [rid, words] of REGION_KEYWORDS) {
    const word = words.find((w) => text.includes(w));
    if (word) {
      const r = regionById.get(rid);
      return Object.freeze({
        id: rid, key: r.key, name: r.name, mapped: true, reason: `keyword:${word}`, given,
        source: `derived from quest.title+quest.lane by the producer keyword rules `
          + `(tools/snapshot.py:60-80, keyword "${word}")`,
      });
    }
  }
  const r8 = regionById.get('R8');
  return Object.freeze({
    id: 'R8', key: r8.key, name: r8.name, mapped: false, given,
    reason: given !== null ? 'unmapped-unknown-region' : 'unmapped-missing-region',
    source: given !== null
      ? `quest.region ${given} is not a contract region and no title/lane keyword matched; `
        + 'falls through to R8 (tools/snapshot.py:80)'
      : 'quest.region missing and no title/lane keyword matched; falls through to R8 (tools/snapshot.py:80)',
  });
}

/**
 * One history object in the shared shape (frozen, events frozen). `status` is 'ok' when at least
 * one stage event was read, else NO_READER_YET with the reason no timeline could be read.
 */
function finishHistory(rowId, events, currentDwellH, reasonIfEmpty, source) {
  const dwell = new Map();
  for (const e of events) {
    if (e.from !== null && e.dwell_h !== null) dwell.set(e.from, round6((dwell.get(e.from) ?? 0) + e.dwell_h));
  }
  const ok = events.length > 0;
  // No stage is current after a removal, so current dwell reads null however late the read is.
  const current = ok && events.at(-1).to !== null ? currentDwellH : null;
  return Object.freeze({
    row_id: rowId,
    status: ok ? 'ok' : NO_READER_YET,
    reason: ok ? 'history' : reasonIfEmpty,
    events: Object.freeze(events),
    dwell_h_by_stage: Object.freeze(Object.fromEntries(dwell)),
    current_dwell_h: current,
    event_count: events.length,
    source,
  });
}

/** The empty-history reading: `no reader yet` with `reason`, never an invented timeline. */
function emptyHistory(rowId, reason, source) {
  return finishHistory(rowId, [], null, reason, source);
}

/**
 * Append one stage event to `events` and advance the tracked stage. `dwell_h` is the hours spent
 * in the `from` stage before this event: null when the from-stage or either time is unknown, or
 * the times run backwards — unknown dwell is never invented and never negative. A transition back
 * to `todo` from `done`/`void` (the brief's landed->todo) is flagged `reopened`/`re-opened`.
 */
function emitEvent(events, state, { seq, at, atMs, to, removed }) {
  const from = state.prevStatus;
  const dwellH = from !== null && state.prevAtMs !== null && atMs !== null && atMs >= state.prevAtMs
    ? round6((atMs - state.prevAtMs) / HOUR_MS)
    : null;
  // Re-opened: a direct done/void -> todo, or a todo arrival after the row ever reached
  // done/void in this history (e.g. done -> removed -> recreated as todo: from reads null
  // because the row was gone, but the re-offer is still its own re-opened entry).
  const reopened = to === 'todo' && (from === 'done' || from === 'void' || state.everDone === true);
  events.push(Object.freeze({
    seq, at, from, to, removed,
    reopened,
    kind: removed ? 'removed' : reopened ? 're-opened' : 'stage',
    dwell_h: dwellH,
  }));
  if (to === 'done' || to === 'void') state.everDone = true;
  state.prevStatus = to;
  state.prevAtMs = atMs;
  state.lastAtMs = atMs;
}

function currentDwell(eventsState, readAt) {
  const readMs = parseMs(readAt);
  if (!eventsState || readMs === null || eventsState.lastAtMs === null || readMs < eventsState.lastAtMs) return null;
  return round6((readMs - eventsState.lastAtMs) / HOUR_MS);
}

/**
 * Stage history for one row from replay journal deltas, in journal order.
 * A stage event is an upsert op for this row whose `value.status` differs from the tracked status
 * (a first sighting reads `from: null`), or a remove of a known row (`to: null`). Age-only and
 * other-statusless patches, other rows, and other collections never emit. `fromStatus`/`baseAt`
 * name the baseline (your base snapshot's status and time for the row) so the first dwell is real;
 * `at` pins the read time for `current_dwell_h`. Malformed input reads `no reader yet`, never throws.
 * @param {string} rowId the quest id
 * @param {Array} deltas contract deltas {schema, at, seq, ops}
 * @param {object} [opts] {fromStatus, baseAt, at}
 */
export function stageHistoryFromDeltas(rowId, deltas, opts = {}) {
  if (typeof rowId !== 'string' || rowId === '') return emptyHistory(null, 'no-row-id', DELTAS_SOURCE);
  if (!Array.isArray(deltas) || deltas.length === 0) return emptyHistory(rowId, 'no-deltas', DELTAS_SOURCE);
  const o = opts && typeof opts === 'object' ? opts : {};
  const state = {
    prevStatus: typeof o.fromStatus === 'string' ? o.fromStatus : null,
    prevAtMs: parseMs(o.baseAt),
    lastAtMs: null,
    everDone: o.fromStatus === 'done' || o.fromStatus === 'void',
  };
  const events = [];
  for (const delta of deltas) {
    if (!delta || typeof delta !== 'object' || !Array.isArray(delta.ops)) continue;
    const seq = typeof delta.seq === 'number' && Number.isFinite(delta.seq) ? delta.seq : null;
    const at = typeof delta.at === 'string' ? delta.at : null;
    const atMs = parseMs(delta.at);
    for (const op of delta.ops) {
      if (!op || typeof op !== 'object' || op.coll !== 'quests' || op.id !== rowId) continue;
      if (op.op === 'remove') {
        if (state.prevStatus !== null) emitEvent(events, state, { seq, at, atMs, to: null, removed: true });
        else { state.prevAtMs = atMs; }
      } else if (op.op === 'upsert') {
        const status = op.value && typeof op.value === 'object' && typeof op.value.status === 'string'
          ? op.value.status : null;
        if (status === null || status === state.prevStatus) continue; // not a stage change: stint continues
        emitEvent(events, state, { seq, at, atMs, to: status, removed: false });
      }
    }
  }
  if (events.length === 0) return emptyHistory(rowId, 'no-stage-events', DELTAS_SOURCE);
  return finishHistory(rowId, events, currentDwell(state, o.at), 'no-stage-events', DELTAS_SOURCE);
}

/**
 * Stage history for one row by diffing successive snapshots' quests. The first snapshot that
 * carries a quests list is the baseline (never an event); a status change, disappearance
 * (`removed`), and reappearance (`from: null`) each emit exactly as the delta route does.
 * @param {string} rowId the quest id
 * @param {Array} snapshots snapshots in seq order (e.g. ReplayBuffer.at(seq) results)
 * @param {object} [opts] {at} pinned read time for current_dwell_h
 */
export function stageHistoryFromSnapshots(rowId, snapshots, opts = {}) {
  if (typeof rowId !== 'string' || rowId === '') return emptyHistory(null, 'no-row-id', SNAPSHOTS_SOURCE);
  if (!Array.isArray(snapshots) || snapshots.length === 0) return emptyHistory(rowId, 'no-snapshots', SNAPSHOTS_SOURCE);
  const o = opts && typeof opts === 'object' ? opts : {};
  const state = { prevStatus: null, prevAtMs: null, lastAtMs: null, everDone: false };
  const events = [];
  let baseline = false;
  for (const snap of snapshots) {
    if (!snap || typeof snap !== 'object' || !Array.isArray(snap.quests)) continue;
    const found = snap.quests.find((x) => x && typeof x === 'object' && x.id === rowId) ?? null;
    const cur = found && typeof found.status === 'string' ? found.status : null;
    // A present record with no readable status is an unusable observation, not a stage
    // change (the delta route likewise ignores status-less patches): skip it entirely.
    if (found !== null && cur === null) continue;
    if (!baseline) {
      baseline = true;
      state.prevStatus = cur;
      state.prevAtMs = parseMs(snap.at);
      state.everDone = cur === 'done' || cur === 'void';
      continue;
    }
    if (cur === state.prevStatus) continue;
    emitEvent(events, state, {
      seq: typeof snap.seq === 'number' && Number.isFinite(snap.seq) ? snap.seq : null,
      at: typeof snap.at === 'string' ? snap.at : null,
      atMs: parseMs(snap.at),
      to: cur,
      removed: found === null,
    });
  }
  if (events.length === 0) return emptyHistory(rowId, 'no-stage-events', SNAPSHOTS_SOURCE);
  return finishHistory(rowId, events, currentDwell(state, o.at), 'no-stage-events', SNAPSHOTS_SOURCE);
}

/**
 * Stage history for one row from a landed ReplayBuffer, diffing its public at(seq) snapshots from
 * oldestSeq to seq (the buffer exposes no delta enumeration — see README CONTRACT ASK). A buffer
 * that cannot be walked reads `no reader yet` (`no-replay-buffer`), never a guessed timeline.
 * @param {string} rowId the quest id
 * @param {object} buffer a ReplayBuffer (duck-typed: at/oldestSeq/seq)
 * @param {object} [opts] {at} pinned read time for current_dwell_h
 */
export function stageHistoryFromReplay(rowId, buffer, opts = {}) {
  if (typeof rowId !== 'string' || rowId === '') return emptyHistory(null, 'no-row-id', REPLAY_SOURCE);
  if (!buffer || typeof buffer !== 'object' || typeof buffer.at !== 'function'
    || !Number.isFinite(buffer.seq) || !Number.isFinite(buffer.oldestSeq)) {
    return emptyHistory(rowId, 'no-replay-buffer', REPLAY_SOURCE);
  }
  let snaps;
  try {
    snaps = [];
    for (let s = buffer.oldestSeq; s <= buffer.seq; s += 1) snaps.push(buffer.at(s));
  } catch {
    return emptyHistory(rowId, 'no-replay-buffer', REPLAY_SOURCE);
  }
  const h = stageHistoryFromSnapshots(rowId, snaps, opts);
  if (h.source === REPLAY_SOURCE) return h;
  return finishHistory(h.row_id, [...h.events], h.current_dwell_h, h.reason, REPLAY_SOURCE);
}

/**
 * The detail card of one quest record. Field groups each carry their source: region via
 * regionOfQuest, stage is `status` verbatim, owner is `assignee` or null, age is the record's
 * filing `age_h` projected to the pinned read time when both source and read times are pinned
 * (clamped at >= 0). `sitting`/`age_heat` extend the landed quests piece by import. History comes
 * from `opts.replay` > `opts.snapshots` > `opts.deltas` (baseline defaulting to the row in
 * `opts.baseSnapshot`); with none it reads `no reader yet`. Malformed input never throws.
 * @param {object} quest a contract Quest record
 * @param {object} [opts] {at, sourceAt, deltas, snapshots, replay, baseSnapshot, fromStatus, baseAt}
 */
export function questCard(quest, opts = {}) {
  const o = opts && typeof opts === 'object' ? opts : {};
  const rec = quest && typeof quest === 'object' && !Array.isArray(quest) ? quest : null;
  const regionInfo = regionOfQuest(rec);
  const ageH = rec && typeof rec.age_h === 'number' && Number.isFinite(rec.age_h)
    ? Math.max(rec.age_h, 0) : null;
  const sourceAtMs = parseMs(o.sourceAt);
  const readAtMs = o.at !== undefined ? parseMs(o.at) : sourceAtMs;
  // Projected only when both pins are known; with neither pin the record age stands; with
  // exactly one pin the at-read age is unknown (null) — the field never claims a projection
  // it cannot compute.
  const ageHAtRead = ageH === null ? null
    : sourceAtMs !== null && readAtMs !== null
      ? round6(Math.max(ageH + (readAtMs - sourceAtMs) / HOUR_MS, 0))
      : sourceAtMs === null && readAtMs === null ? ageH : null;
  const age = Object.freeze({
    age_h: ageH,
    age_h_at_read: ageHAtRead,
    read_at: readAtMs !== null ? new Date(readAtMs).toISOString() : null,
    source_at: sourceAtMs !== null ? new Date(sourceAtMs).toISOString() : null,
    source: AGE_SOURCE,
  });
  const id = typeof rec?.id === 'string' && rec.id !== '' ? rec.id : null;
  // History read time is the card's effective read time (pinned `at`, else the source pin),
  // so age and current dwell always describe the same moment. Explicit nulls fall through
  // to the next history source instead of blocking it.
  const histOpts = { ...o, at: o.at ?? o.sourceAt };
  let history;
  if (o.replay != null) {
    history = stageHistoryFromReplay(id, o.replay, histOpts);
  } else if (o.snapshots != null) {
    history = stageHistoryFromSnapshots(id, o.snapshots, histOpts);
  } else if (o.deltas != null) {
    const baseQ = id !== null && o.baseSnapshot && typeof o.baseSnapshot === 'object'
      && Array.isArray(o.baseSnapshot.quests)
      ? o.baseSnapshot.quests.find((x) => x && typeof x === 'object' && x.id === id) ?? null
      : null;
    history = stageHistoryFromDeltas(id, o.deltas, {
      fromStatus: o.fromStatus !== undefined
        ? o.fromStatus
        : (typeof baseQ?.status === 'string' ? baseQ.status : undefined),
      baseAt: o.baseAt ?? o.baseSnapshot?.at ?? null,
      at: histOpts.at,
    });
  } else {
    history = emptyHistory(id, 'no-deltas', DELTAS_SOURCE);
  }
  // Sitting/heat extend the quests rule at the card's pinned read age (the age the card shows),
  // falling back to the record age when no projection exists.
  const heatRec = rec !== null && ageHAtRead !== null ? { ...rec, age_h: ageHAtRead } : rec;
  return Object.freeze({
    id,
    title: typeof rec?.title === 'string' ? rec.title : null,
    region: regionInfo.id,
    region_info: regionInfo,
    stage: typeof rec?.status === 'string' && QUEST_STATUS.includes(rec.status) ? rec.status : null,
    stage_source: STAGE_SOURCE,
    age,
    owner: typeof rec?.assignee === 'string' && rec.assignee.trim() !== '' ? rec.assignee : null,
    owner_source: OWNER_SOURCE,
    lane: typeof rec?.lane === 'string' ? rec.lane : null,
    difficulty: typeof rec?.difficulty === 'number' && Number.isFinite(rec.difficulty) ? rec.difficulty : null,
    sitting: isSitting(heatRec),
    age_heat: ageHeat(heatRec),
    history,
    sources: Object.freeze({
      region: regionInfo.source,
      stage: STAGE_SOURCE,
      age: AGE_SOURCE,
      owner: OWNER_SOURCE,
      difficulty: 'quest.difficulty (contract Quest field; budget ladder in pieces/quests/quests.mjs:16-21)',
      sitting: 'quests piece isSitting at the pinned read age (pieces/quests/quests.mjs:47-52)',
      age_heat: 'quests piece ageHeat at the pinned read age (pieces/quests/quests.mjs:36-40)',
      history: history.source,
    }),
  });
}

/**
 * Cards for every quest in a snapshot, in snapshot order, plus the counted summary the brief asks
 * for: quests carded, unmapped-R8 count with per-reason counts, no-reader count, history events
 * read, re-opened count, and sitting count. Non-object entries are skipped and counted. The read
 * time defaults pinned to `snapshot.at` (both source and read), never the wall clock.
 * @param {object} snapshot a contract snapshot (or anything malformed — reads as no quests)
 * @param {object} [opts] as questCard opts; at/sourceAt default to snapshot.at
 */
export function questCards(snapshot, opts = {}) {
  const o = opts && typeof opts === 'object' ? opts : {};
  const quests = snapshot && typeof snapshot === 'object' && Array.isArray(snapshot.quests) ? snapshot.quests : [];
  const cards = [];
  let skipped = 0;
  for (const entry of quests) {
    if (!entry || typeof entry !== 'object' || Array.isArray(entry)) { skipped += 1; continue; }
    cards.push(questCard(entry, {
      ...o,
      sourceAt: o.sourceAt ?? snapshot?.at ?? null,
      at: o.at ?? snapshot?.at ?? null,
    }));
  }
  const regionReasons = {};
  let unmappedR8 = 0;
  let noReader = 0;
  let historyEvents = 0;
  let reopened = 0;
  let sitting = 0;
  for (const card of cards) {
    regionReasons[card.region_info.reason] = (regionReasons[card.region_info.reason] ?? 0) + 1;
    if (card.region === 'R8' && !card.region_info.mapped) unmappedR8 += 1;
    if (card.history.status === NO_READER_YET) noReader += 1;
    historyEvents += card.history.event_count;
    reopened += card.history.events.filter((e) => e.reopened).length;
    if (card.sitting) sitting += 1;
  }
  return Object.freeze({
    cards: Object.freeze(cards),
    summary: Object.freeze({
      quests_carded: cards.length,
      skipped,
      unmapped_r8_count: unmappedR8,
      region_reasons: Object.freeze(regionReasons),
      no_reader_count: noReader,
      history_events_read: historyEvents,
      reopened_count: reopened,
      sitting_count: sitting,
      read_at: cards.length > 0 ? cards[0].age.read_at : null,
    }),
  });
}
