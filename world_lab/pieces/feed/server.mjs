// The world's live feed server (piece feed, row t_2612152013541bd2e0).
// Serves the already-scrubbed snapshot file (data/snapshot/world.json) and streams the difference between successive
// snapshots as contract Deltas over SSE. This piece only TRANSPORTS the file: it never reads a private source itself
// (the scrub rules live in tools/snapshot.py), it invents nothing, and a delta is emitted only after the new snapshot
// passes the contract validators. Protocol:
//   GET /snapshot            -> the current snapshot JSON, with the current seq stamped in (seq rides the snapshot so
//                               a client can chain: apply snapshot, then apply every delta with seq > snapshot.seq)
//   GET /events              -> text/event-stream. On connect: a `snapshot` frame if the client is behind the retained
//                               ring (or asked with a stale/future ?since), then `delta` frames replayed from the ring,
//                               then live deltas as the file changes. Every frame carries `id: <seq>` (so a native
//                               EventSource sends it back as Last-Event-ID on reconnect):
//                               `id: <seq>\nevent: snapshot|delta\ndata: <json>\n\n`.
//   GET /events?since=<seq>  -> replay deltas with seq > since when the ring still holds them; else the snapshot frame.
//                               A Last-Event-ID header is honoured the same way when ?since is absent (?since wins when
//                               both are present). A client whose socket stops draining is queued per-client up to a
//                               cap, then dropped (it reconnects and resumes by seq/snapshot) - one slow reader never
//                               stalls the feed or grows memory without bound.
// Seq starts at 0 on the first snapshot (so the first delta is seq 1, apply.js's rule) and only ever increases:
// a file edit never resets it, and an invalid file never bumps it (the last good snapshot keeps serving).
// Exactness: applying the emitted deltas to the previous snapshot lands deep-equal on each new snapshot - records,
// field values AND array order. Two contract limits are worked around by re-emitting the whole collection
// remove-all + upsert-all in file order, never hidden: apply.js merges upserts (it cannot drop a vanished field,
// and a remove+upsert for that record alone would append it to the end), and apply.js appends new records (so a
// reordered collection cannot be reached by plain upserts). Sources are not part of any delta (see README).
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
    const changed = [];
    for (const [id, rec] of after) {
      const old = before.get(id);
      if (!old || !deepEqual(old, rec)) changed.push({ id, old, rec });
    }
    // A field that vanished cannot ride a merged upsert (apply.js merges, it never drops a key), so it must ride a
    // remove + full-record upsert - which appends the record to the END. Unless the dropped record is already last,
    // that alone reorders the collection, so any dropped field gets the same whole-collection re-emit as a reorder.
    // (Only a changed record can have dropped a field, so `changed` is the whole search space.)
    const hasDropped = changed.some(({ old, rec }) => !!old && Object.keys(old).some((k) => !Object.hasOwn(rec, k)));
    if (natural.length !== fileOrder.length || natural.some((id, i) => id !== fileOrder[i]) || hasDropped) {
      for (const r of prev[coll]) ops.push({ op: 'remove', coll, id: r.id });
      for (const r of next[coll]) ops.push({ op: 'upsert', coll, id: r.id, value: r });
      continue;
    }
    for (const { id, old, rec } of changed) {
      // apply.js merges an upsert over the existing record, so a PARTIAL value is right when every field of the old
      // record survives (nothing vanished - that case is the whole-collection re-emit above).
      ops.push({ op: 'upsert', coll, id, value: Object.fromEntries(Object.entries(rec).filter(([k, v]) => !old || !deepEqual(old[k], v))) });
    }
    for (const id of before.keys()) if (!after.has(id)) ops.push({ op: 'remove', coll, id });
  }
  return ops;
}

/** A resume position (`?since` or Last-Event-ID): a safe non-negative integer, else null (caller sends a snapshot). */
function parseSince(raw) {
  if (typeof raw !== 'string' || !/^\d+$/.test(raw)) return null;
  const n = Number(raw);
  return Number.isSafeInteger(n) ? n : null;
}

/**
 * One SSE client's outbound queue. `res.write()` returning false means backpressure: later frames queue in order
 * and flush on 'drain' instead of buffering unboundedly inside Node; past `maxQueuedBytes` the client is destroyed
 * (it reconnects and resumes from its last id) rather than letting a stuck reader grow memory or stall the feed.
 * @param {import('node:http').ServerResponse} res
 * @param {{maxQueuedBytes?: number, onDrop?: () => void}} [opts]
 */
export function createFrameSink(res, { maxQueuedBytes = 1 << 20, onDrop } = {}) {
  const queue = [];
  let queuedBytes = 0;
  let blocked = false;
  let dead = false;
  const drop = () => {
    if (dead) return;
    dead = true; blocked = false; queue.length = 0; queuedBytes = 0;
    try { res.destroy?.(); } catch { /* already gone */ }
    try { onDrop?.(); } catch { /* listener's problem, never the feed's */ }
  };
  const flush = () => {
    blocked = false;
    while (queue.length && !dead) {
      const frame = queue.shift();
      queuedBytes -= Buffer.byteLength(frame);
      let ok;
      try { ok = res.write(frame); } catch { drop(); return; }
      if (ok === false) { blocked = true; res.once?.('drain', flush); return; }
    }
  };
  return {
    get dead() { return dead; },
    get queuedBytes() { return queuedBytes; },
    /** Queue/write one frame. Returns false once this sink is dead (dropped, ended, or the socket is gone). */
    send(frame) {
      if (dead) return false;
      if (res.writableEnded || res.destroyed) {
        // The socket ended outside the sink: dead exactly like drop(), but without destroying anything further -
        // and still notify, so the owner removes this sink from its client set instead of leaking it there.
        dead = true; blocked = false; queue.length = 0; queuedBytes = 0;
        try { onDrop?.(); } catch { /* listener's problem, never the feed's */ }
        return false;
      }
      if (blocked) {
        queue.push(frame);
        queuedBytes += Buffer.byteLength(frame);
        if (queuedBytes > maxQueuedBytes) { drop(); return false; }
        return true;
      }
      let ok;
      try { ok = res.write(frame); } catch { drop(); return false; }
      if (ok === false) { blocked = true; res.once?.('drain', flush); }
      return true;
    },
    /** Server shutdown: mark dead and end the response (never destroy a socket we are politely closing). */
    end() {
      if (dead) return;
      dead = true; blocked = false; queue.length = 0; queuedBytes = 0;
      try { res.end?.(); } catch { /* already gone */ }
    },
    /** Client gone or dropped: mark dead and destroy the socket. Idempotent. */
    destroy() { drop(); },
  };
}

const frameOf = (kind, seq, payload) => `id: ${seq}\nevent: ${kind}\ndata: ${JSON.stringify(payload)}\n\n`;

/**
 * @param {{snapshotPath: string, ringSize?: number, pollMs?: number}} opts
 * @returns {Promise<{server: import('node:http').Server, port: number, seq: number, emitNow: () => Promise<boolean>, close: () => Promise<void>}>}
 */
export async function createFeedServer({ snapshotPath, ringSize = 128, pollMs = 250 }) {
  const ringCap = Math.max(1, Math.floor(ringSize) || 1);
  const clients = new Set(); // frame sinks, one per connected /events client
  const ring = []; // retained deltas as {seq, frame} (frame pre-serialized once), oldest first
  let snap = null; // last VALID snapshot, with seq stamped
  let seq = 0;
  let lastStat = null; // {mtimeMs, ctimeMs, size} of the last read - any move re-reads (same-mtime edits included)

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
    const frame = frameOf('delta', seq, delta);
    ring.push({ seq, frame });
    while (ring.length > ringCap) ring.shift();
    for (const sink of [...clients]) sink.send(frame);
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
  const heartbeat = setInterval(() => {
    for (const sink of [...clients]) if (!sink.dead && sink.queuedBytes === 0) sink.send(': ping\n\n');
  }, 15000);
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
    res.flushHeaders?.(); // headers now, not whenever the first frame happens to be written
    // Register the sink and its cleanup BEFORE any write, and keep snapshot+replay synchronous after that: a
    // broadcast can then never slip between the replay and the registration (missed or duplicated delta).
    const sink = createFrameSink(res, { onDrop: () => clients.delete(sink) });
    clients.add(sink);
    const cleanup = () => { clients.delete(sink); sink.destroy(); };
    res.on('close', cleanup);
    res.on('error', cleanup);
    req.on('close', cleanup);
    req.on('error', cleanup);
    // An explicit ?since wins; a native EventSource reconnect carries only Last-Event-ID.
    const sinceParam = url.searchParams.get('since');
    const since = parseSince(sinceParam !== null ? sinceParam : req.headers['last-event-id']);
    const held = ring.length ? ring[0].seq : seq + 1; // first seq the ring can replay from (seq+1 when empty)
    if (since === null || since < held - 1 || since > seq) {
      sink.send(frameOf('snapshot', snap.seq, snap));
    } else {
      for (const entry of ring) if (entry.seq > since) sink.send(entry.frame);
    }
    sink.send('retry: 1000\n\n');
  });

  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const port = server.address().port;
  return {
    server, port,
    get seq() { return seq; },
    emitNow: () => load(),
    close: () => new Promise((resolve) => {
      clearInterval(timer); clearInterval(heartbeat);
      for (const sink of [...clients]) sink.end();
      clients.clear();
      server.close(resolve);
      server.closeIdleConnections?.();
    }),
  };
}
