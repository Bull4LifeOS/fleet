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
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { COLLECTIONS, validateSnapshot } from '../../src/feed/contract.js';

const deepEqual = (a, b) => JSON.stringify(a) === JSON.stringify(b);

/** The ops that move `prev` to `next` collection by collection. Pure and total: applyDelta(prev, this) deep-equals next (modulo seq/at). */
export function diffSnapshots(prev, next) {
  const ops = [];
  for (const coll of COLLECTIONS) {
    const before = new Map(prev[coll].map((r) => [r.id, r]));
    const after = new Map(next[coll].map((r) => [r.id, r]));
    for (const [id, rec] of after) {
      const old = before.get(id);
      if (!old || !deepEqual(old, rec)) {
        // apply.js merges an upsert over the existing record, so a PARTIAL value is right when every field of the old
        // record survives; when a field disappears the merge could never drop it - send the full record then.
        const dropped = old && Object.keys(old).some((k) => !(k in rec));
        ops.push({ op: 'upsert', coll, id, value: dropped ? rec : Object.fromEntries(Object.entries(rec).filter(([k, v]) => !old || !deepEqual(old[k], v))) });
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
  const clients = new Set();
  const ring = []; // retained deltas, oldest first, each {seq, delta}
  let snap = null; // last VALID snapshot, with seq stamped
  let seq = 0;
  let lastMtime = null;

  async function load() {
    const st = await stat(snapshotPath);
    if (lastMtime !== null && st.mtimeMs === lastMtime) return false;
    const raw = JSON.parse(await readFile(snapshotPath, 'utf8'));
    const errs = validateSnapshot(raw);
    if (errs.length) throw new Error(`snapshot invalid: ${errs.slice(0, 3).join('; ')}`);
    lastMtime = st.mtimeMs;
    if (!snap) { snap = { ...raw, seq: 0 }; return true; }
    if (deepEqual({ ...snap, seq: undefined }, { ...raw, seq: undefined })) return true; // same content, newer mtime: no delta, no seq bump
    const ops = diffSnapshots(snap, raw);
    seq += 1;
    const delta = { schema: raw.schema, at: raw.at, seq, ops };
    snap = { ...raw, seq };
    ring.push(delta);
    while (ring.length > ringSize) ring.shift();
    for (const res of clients) res.write(`event: delta\ndata: ${JSON.stringify(delta)}\n\n`);
    return true;
  }

  const timer = setInterval(() => { load().catch(() => {}); }, pollMs);
  timer.unref();
  await load();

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
    const since = sinceRaw === null ? null : Number(sinceRaw);
    const held = ring.length ? ring[0].seq : seq + 1; // first seq the ring can replay from (seq+1 when empty)
    if (since === null || !Number.isInteger(since) || since < 0 || since < held - 1 || since > seq) {
      res.write(`event: snapshot\ndata: ${JSON.stringify(snap)}\n\n`);
    } else {
      for (const d of ring) if (d.seq > since) res.write(`event: delta\ndata: ${JSON.stringify(d)}\n\n`);
    }
    res.write('retry: 1000\n\n');
    clients.add(res);
    req.on('close', () => clients.delete(res));
  });

  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const port = server.address().port;
  return {
    server, port,
    get seq() { return seq; },
    emitNow: () => load(),
    close: () => new Promise((resolve) => { clearInterval(timer); for (const res of clients) res.end(); server.close(resolve); }),
  };
}
