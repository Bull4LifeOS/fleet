// The world's live feed server (piece feed, row t_2612152013541bd2e0).
// Serves the already-scrubbed snapshot file (data/snapshot/world.json) and streams the difference between successive
// snapshots as contract Deltas over SSE. This piece only TRANSPORTS the file: it never reads a private source itself
// (the scrub rules live in tools/snapshot.py), it invents nothing, and a delta is emitted only after the new snapshot
// passes the contract validators. Protocol:
//   GET /snapshot            -> the current snapshot JSON, with the current seq stamped in (seq rides the snapshot so
//                               a client can chain: apply snapshot, then apply every delta with seq > snapshot.seq)
//   GET /events              -> text/event-stream. On connect: a `snapshot` frame if the client is behind the retained
//                               ring (or asked with a stale/future ?since), then `delta` frames replayed from the ring,
//                               then live deltas as the file changes. Frames: `event: snapshot|delta\ndata: <json>\n\n`.
//   GET /events?since=<seq>  -> replay deltas with seq > since when the ring still holds them; else the snapshot frame.
// Seq starts at 0 on the first snapshot (so the first delta is seq 1, apply.js's rule) and only ever increases:
// a file edit never resets it, and an invalid file never bumps it (the last good snapshot keeps serving).
// Exactness: applying the emitted deltas to the previous snapshot lands deep-equal on each new snapshot - records,
// field values AND array order. Two contract limits are worked around, not hidden: apply.js merges upserts (it cannot
// drop a field), so a dropped field rides a remove+upsert pair; and apply.js appends new records, so a reordered
// collection is re-emitted remove-all + upsert-all in file order. Sources are not part of any delta (see README).
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { COLLECTIONS, validateSnapshot } from '../../src/feed/contract.js';

/** Key-order-insensitive equality for JSON data (a producer reordering keys must not mint a phantom delta). */
function canon(v) {
  if (Array.isArray(v)) return `[${v.map(canon).join(',')}]`;
  if (v && typeof v === 'object') return `{${Object.keys(v).sort().map((k) => `${JSON.stringify(k)}:${canon(v[k])}`).join(',')}}`;
  return JSON.stringify(v);
}
const deepEqual = (a, b) => canon(a) === canon(b);

/** The ops that move `prev` to `next` collection by collection. Pure and total given contract-valid inputs. */
export function diffSnapshots(prev, next) {
  const ops = [];
  for (const coll of COLLECTIONS) {
    const before = new Map(prev[coll].map((r) => [r.id, r]));
    const after = new Map(next[coll].map((r) => [r.id, r]));
    // What apply.js would produce order-wise from plain upserts/removes: kept records in prev order, new ones appended
    // in next order. If the file's order differs (a swap, a mid-array insert), re-emit the collection whole.
    const natural = [...prev[coll].filter((r) => after.has(r.id)).map((r) => r.id),
      ...next[coll].filter((r) => !before.has(r.id)).map((r) => r.id)];
    const fileOrder = next[coll].map((r) => r.id);
    if (natural.length !== fileOrder.length || natural.some((id, i) => id !== fileOrder[i])) {
      for (const r of prev[coll]) ops.push({ op: 'remove', coll, id: r.id });
      for (const r of next[coll]) ops.push({ op: 'upsert', coll, id: r.id, value: r });
      continue;
    }
    for (const [id, rec] of after) {
      const old = before.get(id);
      if (!old || !deepEqual(old, rec)) {
        // apply.js merges an upsert over the existing record, so a PARTIAL value is right when every field of the old
        // record survives; when a field disappears the merge could never drop it - remove + full upsert instead.
        const dropped = old && Object.keys(old).some((k) => !Object.hasOwn(rec, k));
        if (dropped) ops.push({ op: 'remove', coll, id }, { op: 'upsert', coll, id, value: rec });
        else ops.push({ op: 'upsert', coll, id, value: Object.fromEntries(Object.entries(rec).filter(([k, v]) => !old || !deepEqual(old[k], v))) });
      }
    }
    for (const id of before.keys()) if (!after.has(id)) ops.push({ op: 'remove', coll, id });
  }
  return ops;
}

/**
 * @param {{snapshotPath: string, ringSize?: number, pollMs?: number}} opts
 * @returns {Promise<{server: import('node:http').Server, port: number, seq: number, emitNow: () => Promise<boolean>, close: () => Promise<void>}>}
 */
export async function createFeedServer({ snapshotPath, ringSize = 128, pollMs = 250 }) {
  const ringCap = Math.max(1, Math.floor(ringSize) || 1);
  const clients = new Set();
  const ring = []; // retained deltas, oldest first
  let snap = null; // last VALID snapshot, with seq stamped
  let seq = 0;
  let lastStat = null; // {mtimeMs, ctimeMs, size} of the last read - any move re-reads (same-mtime edits included)

  const send = (res, frame) => {
    try { res.write(frame); } catch { clients.delete(res); }
  };

  async function doLoad() {
    const st = await stat(snapshotPath);
    const now = { mtimeMs: st.mtimeMs, ctimeMs: st.ctimeMs, size: st.size };
    if (lastStat && now.mtimeMs === lastStat.mtimeMs && now.ctimeMs === lastStat.ctimeMs && now.size === lastStat.size) return false;
    const raw = JSON.parse(await readFile(snapshotPath, 'utf8'));
    const errs = validateSnapshot(raw);
    if (errs.length) throw new Error(`snapshot invalid: ${errs.slice(0, 3).join('; ')}`);
    lastStat = now;
    if (!snap) { snap = { ...raw, seq: 0 }; return true; }
    // Same content under a newer stamp: no delta, no seq bump. (Sources/at-only changes DO emit below - their delta
    // carries ops:[] and a fresh at; sources themselves ride snapshot frames, see README CONTRACT ASK.)
    if (deepEqual({ ...snap, seq: undefined }, { ...raw, seq: undefined })) return true;
    const ops = diffSnapshots(snap, raw);
    seq += 1;
    const delta = { schema: raw.schema, at: raw.at, seq, ops };
    snap = { ...raw, seq };
    ring.push(delta);
    while (ring.length > ringCap) ring.shift();
    for (const res of clients) send(res, `event: delta\ndata: ${JSON.stringify(delta)}\n\n`);
    return true;
  }

  // Serialized: the poll timer and emitNow() can never interleave a diff (two overlapping diffs against one snap
  // could broadcast seq 2 before seq 1, which apply.js rightly refuses).
  let tail = Promise.resolve();
  const load = () => {
    const run = tail.then(doLoad, doLoad);
    tail = run.then(() => {}, () => {});
    return run;
  };

  const timer = setInterval(() => { load().catch(() => {}); }, pollMs);
  timer.unref();
  const heartbeat = setInterval(() => { for (const res of clients) send(res, ': ping\n\n'); }, 15000);
  heartbeat.unref();
  await load(); // fail fast at startup: no valid first snapshot, nothing honest to serve

  const server = createServer((req, res) => {
    const url = new URL(req.url, 'http://127.0.0.1');
    if (req.method !== 'GET') { res.writeHead(405).end('method not allowed'); return; }
    if (url.pathname === '/snapshot') {
      res.writeHead(200, { 'content-type': 'application/json' }).end(JSON.stringify(snap));
      return;
    }
    if (url.pathname !== '/events') { res.writeHead(404).end('not found'); return; }
    res.writeHead(200, { 'content-type': 'text/event-stream', 'cache-control': 'no-cache', connection: 'keep-alive' });
    const sinceRaw = url.searchParams.get('since');
    const since = sinceRaw !== null && /^\d+$/.test(sinceRaw) ? Number(sinceRaw) : null;
    const held = ring.length ? ring[0].seq : seq + 1; // first seq the ring can replay from (seq+1 when empty)
    if (since === null || since < held - 1 || since > seq) {
      send(res, `event: snapshot\ndata: ${JSON.stringify(snap)}\n\n`);
    } else {
      for (const d of ring) if (d.seq > since) send(res, `event: delta\ndata: ${JSON.stringify(d)}\n\n`);
    }
    res.write('retry: 1000\n\n');
    clients.add(res);
    res.on('error', () => clients.delete(res));
    req.on('close', () => clients.delete(res));
  });

  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const port = server.address().port;
  return {
    server, port,
    get seq() { return seq; },
    emitNow: () => load(),
    close: () => new Promise((resolve) => {
      clearInterval(timer); clearInterval(heartbeat);
      for (const res of clients) res.end();
      server.close(resolve);
    }),
  };
}
