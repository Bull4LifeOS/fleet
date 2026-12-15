// HUD text layer (row WORLD-HUD-FMT): pure formatting of the real snapshot.
// Every number carries its source and its age. Sources come from snapshot.sources,
// keyed by collection (units, meters, machines, jobs, quests) — see
// src/feed/contract.js. A collection never named a per-region source, so lookups go
// through the collection that fed the record (meter -> meters, machine -> machines,
// quest -> quests), never through a region key, and a missing entry yields the
// 'unknown' source instead of an invented one.

/**
 * Oldest-to-newest age as one whole unit, never rounded up.
 * @param {string|null|undefined} iso  ISO reading time.
 * @param {string|number|Date} nowIso  Reference "now" (ISO string, epoch ms or Date).
 * @returns {string} 'now' | 'Ns' | 'Nm' | 'Nh' | 'Nd' | 'unknown'
 */
export function ageLabel(iso, nowIso) {
  if (iso == null || iso === '') return 'unknown';
  const t = Date.parse(iso);
  if (Number.isNaN(t)) return 'unknown';
  const now = nowIso instanceof Date ? nowIso.getTime()
    : typeof nowIso === 'number' ? nowIso
    : Date.parse(nowIso);
  // A bad reference clock makes the age unknowable; never guess one.
  if (Number.isNaN(now)) return 'unknown';
  let diffMs = now - t;
  // Clock skew (reading in the future) reads as fresh, never negative.
  if (diffMs < 1000) return 'now';
  const s = Math.floor(diffMs / 1000);
  if (s < 60) return `${s}s`;
  const m = Math.floor(s / 60);
  if (m < 60) return `${m}m`;
  const h = Math.floor(m / 60);
  if (h < 24) return `${h}h`;
  return `${Math.floor(h / 24)}d`;
}

/**
 * Compact number: 950 -> '950', 1200 -> '1.2k', 15300 -> '15k', 2400000 -> '2.4M'.
 * Under 1000 the value prints as given. Scaled (k/M/B): a scaled value under 10
 * keeps one decimal (trailing '.0' dropped: 1000 -> '1k', 1200 -> '1.2k'); at 10
 * and above it rounds to a whole number (15300 -> '15k').
 * @param {number|null|undefined} n
 * @returns {string}
 */
export function compact(n) {
  if (n == null || typeof n !== 'number' || Number.isNaN(n)) return '-';
  // Infinity has no compact form; '-' is honest, 'Infinity' would be a lie by format.
  if (!Number.isFinite(n)) return '-';
  const sign = n < 0 ? '-' : '';
  const a = Math.abs(n);
  if (a < 1000) return `${sign}${trimNum(a)}`;
  const units = ['k', 'M', 'B'];
  let i = 0;
  let v = a / 1000;
  while (v >= 1000 && i < units.length - 1) { v /= 1000; i += 1; }
  let body = fmtScaled(v);
  // Rounding 999.9k up would print '1000k'; promote to the next unit instead.
  if (Number(body) >= 1000 && i < units.length - 1) { i += 1; v /= 1000; body = fmtScaled(v); }
  return `${sign}${body}${units[i]}`;
}

// Scaled compact body: one decimal under 10 ('1.2', '1'), whole number from 10 ('15').
function fmtScaled(v) {
  if (v < 10) {
    const r = Math.round(v * 10) / 10;
    return Number.isInteger(r) ? String(r) : r.toFixed(1);
  }
  return String(Math.round(v));
}

// One decimal place at most, trailing '.0' dropped ('15.0' -> '15', '1.20' -> '1.2').
// Below 1000 the integer part is the value; decimals are kept as given (2.6 -> '2.6').
function trimNum(v) {
  const r = Math.round(v * 10) / 10;
  return Number.isInteger(r) ? String(r) : r.toFixed(1);
}

// The snapshot names sources by collection, not by region: meters are fed by
// sources.meters ('vitals'), machines by sources.machines ('machines feed'),
// quests by sources.quests ('board (open rows)'). A region-shaped key
// ('machines' as a region key) would only match R7 by accident, so the explicit
// collection argument wins when given; the region fallback is kept for callers
// that still pass a region record/key, and is documented in the README.
const UNKNOWN_SOURCE = Object.freeze({ name: 'unknown', at: null });

/**
 * The source that fed a collection (or, when given a region record, the
 * collection its key names). Returns a fresh {name, at}; never invents one.
 * @param {{sources?: Record<string, {name?: string, at?: string|null}>}} snapshot
 * @param {string|{key?: string, id?: string, region?: string}} region
 *   Collection key ('meters' | 'machines' | 'quests' | 'units' | 'jobs'), or a
 *   region record/key for back-compat: a region key that is also a collection
 *   key ('machines') resolves to that collection; any other region key has no
 *   named per-region source in the real data and yields 'unknown'.
 * @returns {{name: string, at: string|null}}
 */
export function sourceOf(snapshot, region) {
  const key = typeof region === 'string' ? region : (region?.key ?? null);
  const entry = key && snapshot?.sources ? snapshot.sources[key] : null;
  if (entry && typeof entry.name === 'string' && entry.name !== '') {
    return { name: entry.name, at: entry.at ?? null };
  }
  return { name: UNKNOWN_SOURCE.name, at: UNKNOWN_SOURCE.at };
}

function findOrThrow(list, id, kind) {
  const rec = (list ?? []).find((r) => r.id === id);
  if (!rec) throw new RangeError(`unknown ${kind} id: ${id}`);
  return rec;
}

// '[src <name>, <age> old]' — the shared tail every HUD line carries.
function srcTail(snapshot, collection, nowIso) {
  const src = sourceOf(snapshot, collection);
  const age = ageLabel(src.at, nowIso);
  return `[src ${src.name}, ${age} old]`;
}

// 'burn_per_row' -> 'Burn per row' (underscores to spaces, first letter upper).
function humanise(id) {
  const spaced = String(id).replaceAll('_', ' ');
  return spaced.charAt(0).toUpperCase() + spaced.slice(1);
}

/**
 * e.g. 'Burn per row  1.2k  AMBER  [src loop-live, 5m old]'
 * @param {object} snapshot
 * @param {string} meterId
 * @param {string|number|Date} nowIso
 * @returns {string}
 */
export function meterLine(snapshot, meterId, nowIso) {
  const m = findOrThrow(snapshot?.meters, meterId, 'meter');
  const label = humanise(m.id);
  const value = compact(m.value);
  const level = m.level ?? '-';
  return `${label}  ${value}  ${level}  ${srcTail(snapshot, 'meters', nowIso)}`;
}

// GB as given by the snapshot (already GB): 9.2 -> '9.2', 31.7 -> '31.7'.
// A null reading prints '-' (never 0, never invented).
function gb(n) {
  if (n == null || typeof n !== 'number' || Number.isNaN(n)) return '-';
  return trimNum(n);
}
function pct(n) {
  if (n == null || typeof n !== 'number' || Number.isNaN(n)) return '-';
  return trimNum(n);
}

/**
 * '<id>  cpu 43%  ram 3.1/16 GB  disk 120 GB free  [src <name>, <age> old]'
 * Reading formats: cpu_pct -> trimNum + '%'; ram_free_gb/ram_total_gb -> 'free/total GB';
 * disk_free_gb -> trimNum + ' GB free'. Any null reading prints '-'.
 * @param {object} snapshot
 * @param {string} machineId
 * @param {string|number|Date} nowIso
 * @returns {string}
 */
export function machineLine(snapshot, machineId, nowIso) {
  const m = findOrThrow(snapshot?.machines, machineId, 'machine');
  const cpu = m.cpu_pct == null ? '-' : `${pct(m.cpu_pct)}%`;
  const ramFree = gb(m.ram_free_gb);
  const ramTotal = gb(m.ram_total_gb);
  const ram = ramFree === '-' && ramTotal === '-' ? '-' : `${ramFree}/${ramTotal} GB`;
  const disk = m.disk_free_gb == null ? '-' : `${gb(m.disk_free_gb)} GB free`;
  return `${m.id}  cpu ${cpu}  ram ${ram}  disk ${disk}  ${srcTail(snapshot, 'machines', nowIso)}`;
}

// Title cut to 60 chars with a trailing ellipsis when longer; the snapshot's
// own 110-char scrub cap is respected (we only ever shorten further).
function cutTitle(title) {
  const t = title ?? '';
  if (t.length <= 60) return t;
  return `${t.slice(0, 60)}…`;
}

/**
 * '<status>  d<difficulty>  <assignee or ->  <title cut to 60 chars with …>  [age <age_h as hours, e.g. 3h>]'
 * difficulty null prints 'd-' (never an invented rank); assignee empty/missing
 * prints '-'; age_h null prints '[age unknown]'; age_h formats as trimNum + 'h'.
 * @param {object} snapshot
 * @param {string} questId
 * @param {string|number|Date} nowIso  Accepted for a uniform HUD signature; the
 *   quest age comes from the record's own age_h, not from a clock.
 * @returns {string}
 */
export function questLine(snapshot, questId, nowIso) {
  void nowIso;
  const q = findOrThrow(snapshot?.quests, questId, 'quest');
  const status = q.status ?? '-';
  const diff = q.difficulty == null ? '-' : `d${q.difficulty}`;
  const assignee = q.assignee ? q.assignee : '-';
  const title = cutTitle(q.title);
  const age = q.age_h == null ? 'unknown' : `${trimNum(q.age_h)}h`;
  return `${status}  ${diff}  ${assignee}  ${title}  [age ${age}]`;
}
