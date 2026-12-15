// applyDelta: the reference way a live delta moves a snapshot (engine 12-15). Pure: it returns a new snapshot and never
// changes its input, so a renderer can compare old and new by reference. A delta out of order is refused, never applied:
// a missed delta means the client asks for a fresh snapshot (the feed's rule), never guesses the gap.
import { COLLECTIONS, SCHEMA, validateRecord } from './contract.js';

export class DeltaError extends Error {}

/**
 * @param {import('./contract.js').Snapshot & {seq?: number}} snap
 * @param {import('./contract.js').Delta} delta
 */
export function applyDelta(snap, delta) {
  if (!delta || delta.schema !== SCHEMA) throw new DeltaError('delta schema');
  const seq = snap.seq ?? 0;
  if (delta.seq !== seq + 1) throw new DeltaError(`delta seq ${delta.seq} after ${seq}: ask for a fresh snapshot`);
  const next = { ...snap, at: delta.at, seq: delta.seq };
  const touched = new Set();
  for (const op of delta.ops) {
    if (!COLLECTIONS.includes(op.coll)) throw new DeltaError(`unknown collection ${op.coll}`);
    if (!touched.has(op.coll)) { next[op.coll] = [...snap[op.coll]]; touched.add(op.coll); }
    const list = next[op.coll];
    const i = list.findIndex((r) => r.id === op.id);
    if (op.op === 'remove') {
      if (i >= 0) list.splice(i, 1);
    } else if (op.op === 'upsert') {
      const rec = { ...(i >= 0 ? list[i] : {}), ...op.value, id: op.id };
      const errs = validateRecord(op.coll, rec);
      if (errs.length) throw new DeltaError(errs.join('; '));
      if (i >= 0) list[i] = rec; else list.push(rec);
    } else {
      throw new DeltaError(`unknown op ${op.op}`);
    }
  }
  return next;
}
