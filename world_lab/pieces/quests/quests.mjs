// The quest model (world_lab/pieces/quests): open rows per region and stage, oldest age, age heat
// and the sitting detector. One goal, one source: regions and statuses come from the engine contract
// below, never a copy written here (contract.js:25,29), and age is the record's own `age_h` (hours
// at cut, tools/snapshot.py) — the piece reads no clock and holds no state, so the same snapshot
// always renders the same board (README.md in this folder states the sitting rule and its source).
import { REGION_IDS } from '../../src/feed/contract.js';

const COUNTED = new Set(['todo', 'claimed', 'blocked']);
const emptyBucket = () => ({ todo: 0, claimed: 0, blocked: 0, sitting: [], oldest_h: 0 });

/**
 * The normal time, in hours, a quest of this difficulty may be open before it is sitting.
 * Fixed ladder: 24h for difficulty <= 2, 48h for difficulty > 2 and <= 4, 72h above 4. A difficulty that is not a
 * finite number > 0 is unknown and has no budget (null): the piece never invents a rank for it.
 */
export function budgetH(difficulty) {
  if (typeof difficulty !== 'number' || !Number.isFinite(difficulty) || difficulty <= 0) return null;
  if (difficulty <= 2) return 24;
  if (difficulty <= 4) return 48;
  return 72;
}

/** A quest's usable age in hours: finite `age_h` clamped at >= 0 (a future stamp reads 0), else null. */
function usableAgeH(quest) {
  if (!quest || typeof quest !== 'object') return null;
  return typeof quest.age_h === 'number' && Number.isFinite(quest.age_h)
    ? Math.max(quest.age_h, 0)
    : null;
}

/**
 * Age heat: `age_h / budgetH(difficulty)`, uncapped, so heat 1 is exactly at the sitting
 * boundary and heat 2 is twice the normal time. Null when age or difficulty is unusable —
 * unknown data reads as unknown (`null`), never as a made-up number.
 */
export function ageHeat(quest) {
  const budget = budgetH(quest?.difficulty);
  const age = usableAgeH(quest);
  return budget === null || age === null ? null : age / budget;
}

/**
 * The sitting detector: a `claimed` quest whose usable age strictly exceeds its difficulty
 * budget. Todo quests are unpicked, blocked quests are already fires (contract.js:115-117) and
 * done/void quests are finished — none of them sits. Unknown age or difficulty never sits.
 */
export function isSitting(quest) {
  if (!quest || typeof quest !== 'object' || quest.status !== 'claimed') return false;
  const budget = budgetH(quest.difficulty);
  const age = usableAgeH(quest);
  return budget !== null && age !== null && age > budget;
}

/**
 * The quest board of a snapshot: per region `{todo, claimed, blocked, sitting, oldest_h}`.
 * Every contract region is present even when empty (zeros — an empty region is data, not an error),
 * plus any other region string a quest actually carries. `sitting` holds the region's sitting quest
 * ids sorted lexicographically, so the board is canonical for a given quest set regardless of
 * snapshot order. `oldest_h` is the largest usable `age_h` among the region's counted stages (0 when
 * the region has none). A missing/malformed snapshot or quest entry is skipped, never thrown on,
 * and the input is never mutated.
 */
export function questBoard(snapshot) {
  const buckets = new Map(REGION_IDS.map((rid) => [rid, emptyBucket()]));
  const quests = snapshot && typeof snapshot === 'object' && Array.isArray(snapshot.quests)
    ? snapshot.quests
    : [];
  for (const quest of quests) {
    if (!quest || typeof quest !== 'object') continue;
    const { region } = quest;
    if (typeof region !== 'string' || region === '') continue;
    if (!buckets.has(region)) buckets.set(region, emptyBucket());
    const bucket = buckets.get(region);
    if (!COUNTED.has(quest.status)) continue;
    bucket[quest.status] += 1;
    const age = usableAgeH(quest);
    if (age !== null && age > bucket.oldest_h) bucket.oldest_h = age;
    if (isSitting(quest) && typeof quest.id === 'string') bucket.sitting.push(quest.id);
  }
  for (const bucket of buckets.values()) bucket.sitting.sort();
  return Object.fromEntries(buckets);
}
