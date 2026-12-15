// The world's core contract (engine 12-15, row WORLD-LAB t_261215192521169de6).
// The plan: hub engine/current/plan/world-master-plan.md (sections 1-5). Every piece in world_lab/pieces/ reads the world
// through these shapes, so a piece ported into the Suite (apps/ui) reads the live feed the same way it read the snapshot.
//
// Rules the shapes carry (plan section 3):
// - real data only: every collection names its source and the time it was read (snapshot.sources); a stale source is a fire;
// - the world never computes truth of its own: a number a piece needs and no feed has becomes a feed row, never a guess;
// - privacy: no account id, name, path, IP, email, key value or fund figure in any field (data/snapshot passes a scan).

export const SCHEMA = 'b4l-world/1';

/** The ten regions: every system engine leads (plan section 2). */
export const REGIONS = Object.freeze([
  { id: 'R1', key: 'engine', name: 'Engine and hunts' },
  { id: 'R2', key: 'bot', name: 'The bot and the fund (read only)' },
  { id: 'R3', key: 'suite', name: 'The Suite and the site' },
  { id: 'R4', key: 'seats', name: 'The free fleet seats' },
  { id: 'R5', key: 'phones', name: 'The phones' },
  { id: 'R6', key: 'runners', name: 'The GitHub runners' },
  { id: 'R7', key: 'machines', name: 'The machines' },
  { id: 'R8', key: 'board', name: 'The board and the plan' },
  { id: 'R9', key: 'models', name: 'Models and keys (names only)' },
  { id: 'R10', key: 'hq', name: 'HQ: engine itself' },
]);
export const REGION_IDS = Object.freeze(REGIONS.map((r) => r.id));
export const UNIT_KINDS = Object.freeze(['lead', 'paid_seat', 'free_seat', 'phone_seat', 'runner', 'server']);
export const ALIVE = Object.freeze(['working', 'waiting', 'stopped']);
export const LEVELS = Object.freeze(['RED', 'AMBER', 'GREEN']);
export const QUEST_STATUS = Object.freeze(['todo', 'claimed', 'blocked', 'done', 'void']);
export const COLLECTIONS = Object.freeze(['units', 'jobs', 'meters', 'machines', 'quests']);

/**
 * @typedef {{id:string, region:string, kind:string, harness:string, machine:string, model:string, rating:number|null,
 *   alive:'working'|'waiting'|'stopped', full_power:boolean|null, why:string, held:string, row_now:string,
 *   score:number|null, fail_rate:number|null, done_7d:number|null, subagents:boolean|null, stealth:boolean, free:boolean}} Unit
 * @typedef {{id:string, region:string, owner:string, every_s:number|null, enabled:boolean}} Job
 * @typedef {{id:string, region:string, value:number|null, level:'RED'|'AMBER'|'GREEN', target:string, why:string}} Meter
 * @typedef {{id:string, region:string, kind:string, state:string, cpu_pct:number|null, ram_free_gb:number|null,
 *   ram_total_gb:number|null, disk_free_gb:number|null, gpu_pct:number|null, why:string}} Machine
 * @typedef {{id:string, region:string, title:string, status:string, lane:string, assignee:string,
 *   difficulty:number|null, age_h:number|null}} Quest
 * @typedef {{name:string, at:string}} Source
 * @typedef {{schema:string, at:string, sources:Record<string, Source>, regions:typeof REGIONS, units:Unit[], jobs:Job[],
 *   meters:Meter[], machines:Machine[], quests:Quest[]}} Snapshot
 * A delta moves the world from one snapshot to the next (the live feed sends a snapshot on connect, then deltas):
 * @typedef {{op:'upsert'|'remove', coll:'units'|'jobs'|'meters'|'machines'|'quests', id:string, value?:object}} Op
 * @typedef {{schema:string, at:string, seq:number, ops:Op[]}} Delta
 * A fire is derived, never stored: see firesFrom.
 * @typedef {{id:string, region:string, source:'meter'|'unit'|'machine'|'quest', ref:string, level:'RED'|'AMBER', why:string}} Fire
 */

const isNum = (v) => v === null || (typeof v === 'number' && Number.isFinite(v));
const isStr = (v) => typeof v === 'string';

const FIELDS = {
  units: { id: isStr, region: isStr, kind: (v) => UNIT_KINDS.includes(v), alive: (v) => ALIVE.includes(v), model: isStr,
    rating: isNum, score: isNum, fail_rate: isNum, done_7d: isNum, stealth: (v) => typeof v === 'boolean',
    free: (v) => typeof v === 'boolean' },
  jobs: { id: isStr, region: isStr, owner: isStr, every_s: isNum, enabled: (v) => typeof v === 'boolean' },
  meters: { id: isStr, region: isStr, value: isNum, level: (v) => LEVELS.includes(v), target: isStr, why: isStr },
  machines: { id: isStr, region: isStr, state: isStr, cpu_pct: isNum, ram_free_gb: isNum, gpu_pct: isNum },
  quests: { id: isStr, region: isStr, title: isStr, status: (v) => QUEST_STATUS.includes(v), difficulty: isNum, age_h: isNum },
};

/** Every way a record breaks the contract, as text; an empty list means valid. */
export function validateRecord(coll, rec) {
  const spec = FIELDS[coll];
  if (!spec) return [`unknown collection ${coll}`];
  if (!rec || typeof rec !== 'object') return [`${coll}: not an object`];
  const errs = [];
  for (const [k, ok] of Object.entries(spec)) {
    if (!ok(rec[k])) errs.push(`${coll}/${rec.id ?? '?'}: bad ${k} (${JSON.stringify(rec[k])})`);
  }
  if (isStr(rec.region) && !REGION_IDS.includes(rec.region)) errs.push(`${coll}/${rec.id}: unknown region ${rec.region}`);
  return errs;
}

/** Every way a snapshot breaks the contract; an empty list means valid. */
export function validateSnapshot(s) {
  if (!s || s.schema !== SCHEMA) return [`schema is not ${SCHEMA}`];
  const errs = [];
  if (!isStr(s.at) || Number.isNaN(Date.parse(s.at))) errs.push('at is not a time');
  for (const coll of COLLECTIONS) {
    if (!Array.isArray(s[coll])) { errs.push(`${coll} missing`); continue; }
    if (!s.sources || !s.sources[coll]) errs.push(`${coll} names no source`);
    const seen = new Set();
    for (const rec of s[coll]) {
      errs.push(...validateRecord(coll, rec));
      if (seen.has(rec.id)) errs.push(`${coll}/${rec.id}: duplicate id`);
      seen.add(rec.id);
    }
  }
  return errs;
}

/**
 * The fires of a snapshot (plan section 1): a RED or AMBER meter, a stopped unit, a machine not ok, a blocked quest.
 * This is the reference rule; a piece may show fires better, never find fewer.
 * @param {Snapshot} s
 * @returns {Fire[]}
 */
export function firesFrom(s) {
  const out = [];
  for (const m of s.meters) {
    if (m.level !== 'GREEN') out.push({ id: `meter:${m.id}`, region: m.region, source: 'meter', ref: m.id, level: m.level, why: m.why });
  }
  for (const u of s.units) {
    if (u.alive === 'stopped') out.push({ id: `unit:${u.id}`, region: u.region, source: 'unit', ref: u.id, level: 'AMBER', why: 'stopped' });
  }
  for (const m of s.machines) {
    if (m.state && !/^(ok|up|green|fresh)$/i.test(m.state)) {
      out.push({ id: `machine:${m.id}`, region: 'R7', source: 'machine', ref: m.id, level: 'AMBER', why: m.why || m.state });
    }
  }
  for (const q of s.quests) {
    if (q.status === 'blocked') out.push({ id: `quest:${q.id}`, region: q.region, source: 'quest', ref: q.id, level: 'AMBER', why: q.title });
  }
  return out;
}
