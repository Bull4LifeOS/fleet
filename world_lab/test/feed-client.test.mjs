import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createServer } from 'node:http';
import { createFeedServer } from '../pieces/feed/server.mjs';
import { SCHEMA, COLLECTIONS, REGIONS } from '../src/feed/contract.js';
import { applyDelta } from '../src/feed/apply.js';
import {
  createFeedClient,
  createSseParser,
  backoffDelay,
  parseRetryAfterMs,
} from '../pieces/feed-client/feed-client.mjs';

const realSnap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function waitFor(fn, what = 'condition', timeoutMs = 5000) {
  const deadline = Date.now() + timeoutMs;
  while (!fn()) {
    if (Date.now() > deadline) throw new Error(`timed out waiting for ${what}`);
    await sleep(5);
  }
}

/** A minimal contract-valid snapshot (seq 0 unless overridden). */
function smallSnap(seq = 0, over = {}) {
  return {
    schema: SCHEMA,
    at: '2026-12-15T20:00:00Z',
    sources: Object.fromEntries(COLLECTIONS.map((c) => [c, { name: c, at: '' }])),
    regions: REGIONS,
    units: [{ id: 'u1', region: 'R1', kind: 'lead', alive: 'working', model: 'm', rating: 1, score: 1, fail_rate: 0, done_7d: 0, stealth: false, free: true }],
    jobs: [{ id: 'j1', region: 'R1', owner: 'o', every_s: 10, enabled: true }],
    meters: [{ id: 'm1', region: 'R1', value: 1, level: 'GREEN', target: 't', why: 'w' }],
    machines: [{ id: 'mc1', region: 'R7', state: 'ok', cpu_pct: 1, ram_free_gb: 1, ram_total_gb: 8, disk_free_gb: 4, gpu_pct: 0, why: '' }],
    quests: [{ id: 'q1', region: 'R1', title: 't', status: 'todo', difficulty: 1, age_h: 1 }],
    seq,
    ...over,
  };
}

const meterDelta = (seq, value) => ({
  schema: SCHEMA, at: `2026-12-15T20:00:${String(seq).padStart(2, '0')}Z`, seq,
  ops: [{ op: 'upsert', coll: 'meters', id: 'm1', value: { value } }],
});

function handApply(snap0, deltas) {
  let s = structuredClone(snap0);
  for (const d of deltas) s = applyDelta(s, structuredClone(d));
  return s;
}

const frame = (event, data) => `event: ${event}\ndata: ${JSON.stringify(data)}\n\n`;

/** Start a tiny node http server inside the test; destroy every socket on teardown. */
async function tinyServer(t, handler) {
  const server = createServer((req, res) => {
    Promise.resolve()
      .then(() => handler(req, res))
      .catch(() => { try { req.socket.destroy(); } catch { /* already gone */ } });
  });
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  t.after(async () => {
    server.closeAllConnections?.();
    await new Promise((r) => server.close(r));
  });
  return { server, port: server.address().port, base: `http://127.0.0.1:${server.address().port}` };
}

function eventsResponse(res, text, { end = false } = {}) {
  res.writeHead(200, { 'content-type': 'text/event-stream', 'cache-control': 'no-cache' });
  res.write(text);
  if (end) res.end();
}

function jsonResponse(res, obj) {
  res.writeHead(200, { 'content-type': 'application/json' });
  res.end(JSON.stringify(obj));
}

// ---------------------------------------------------------------------------
// Pure units: the SSE parser, backoffDelay, parseRetryAfterMs, validation.
// ---------------------------------------------------------------------------

test('sse parser: LF, CRLF and CR endings and per-char chunks dispatch identical events', () => {
  const want = [{ event: 'delta', data: '{"seq":1}', id: '' }];
  const texts = [
    'event: delta\ndata: {"seq":1}\n\n',
    'event: delta\r\ndata: {"seq":1}\r\n\r\n',
    'event: delta\rdata: {"seq":1}\r\r',
  ];
  for (const text of texts) {
    const p = createSseParser();
    const got = [...p.push(text), ...p.flush()];
    assert.deepEqual(got, want, JSON.stringify(text.slice(0, 20)));
  }
  const p = createSseParser();
  const got = [];
  for (const ch of 'event: delta\r\ndata: {"seq":1}\r\n\r\n') got.push(...p.push(ch));
  assert.deepEqual(got, want, 'one character at a time (CRLF split across chunks) is identical');
});

test('sse parser: multi-line data joins, exactly one space is stripped, empty data dispatches', () => {
  const p = createSseParser();
  assert.deepEqual(
    p.push('data:  kept\ndata:two\ndata\n\n'),
    [{ event: 'message', data: ' kept\ntwo\n', id: '' }],
    'second space kept; bare `data` line appends an empty line',
  );
  assert.deepEqual(p.push('data:\n\n'), [{ event: 'message', data: '', id: '' }], 'data: with no value still dispatches');
  assert.deepEqual(p.push('event: delta\n\n'), [], 'a block with no data line never dispatches');
  assert.deepEqual(p.push('unknownfield: x\ndata: y\n\n'), [{ event: 'message', data: 'y', id: '' }], 'unknown fields ignored');
});

test('sse parser: comments and retry-only blocks do not dispatch, retry is recorded, BOM stripped', () => {
  const p = createSseParser();
  assert.deepEqual(p.push(': ping\n\n'), []);
  assert.deepEqual(p.push('retry: 250\n\n'), []);
  assert.equal(p.retryMs, 250);
  assert.deepEqual(p.push('retry: 12x\ndata: a\n\n'), [{ event: 'message', data: 'a', id: '' }]);
  assert.equal(p.retryMs, 250, 'non-numeric retry ignored');
  const q = createSseParser();
  assert.deepEqual(q.push('\uFEFFdata: b\n\n'), [{ event: 'message', data: 'b', id: '' }], 'leading BOM stripped once');
});

test('sse parser: id checkpoints at the blank line and a NUL id is ignored', () => {
  const p = createSseParser();
  assert.deepEqual(p.push('id: 7\ndata: a\n\n'), [{ event: 'message', data: 'a', id: '7' }]);
  assert.deepEqual(p.push('id: 8\n\n'), [], 'an id-only block dispatches nothing');
  assert.equal(p.lastEventId, '8', '...but commits the checkpoint');
  assert.deepEqual(p.push('data: b\n\n'), [{ event: 'message', data: 'b', id: '8' }], 'the checkpoint rides the next event');
  assert.deepEqual(p.push('id: a\u0000b\ndata: c\n\n'), [{ event: 'message', data: 'c', id: '8' }], 'id containing NUL ignored');
});

test('sse parser: EOF discards a partial line/block and an over-long buffer is refused', () => {
  const p = createSseParser();
  assert.deepEqual(p.push('data: never terminated'), []);
  assert.deepEqual(p.flush(), [], 'no blank line before EOF: nothing dispatched');
  const q = createSseParser({ maxBufferChars: 8 });
  assert.throws(() => q.push('data: a-very-long-line-soon'), /sse buffer/);
  assert.deepEqual(q.push('data: ok\n\n'), [{ event: 'message', data: 'ok', id: '' }], 'parser usable again after a refused chunk');
  assert.throws(() => q.push(42), TypeError);
  assert.throws(() => createSseParser({ maxBufferChars: 0 }), RangeError);
  assert.throws(() => createSseParser({ maxBufferChars: Number.NaN }), RangeError);
  const big = createSseParser({ maxBufferChars: 50 });
  const many = 'data: abcd\n'.repeat(20) + '\n';
  assert.deepEqual(big.push(many), [{ event: 'message', data: Array(20).fill('abcd').join('\n'), id: '' }],
    'a chunk larger than the cap is fine when every line in it completes (cap bounds the unterminated rest)');
  const r = createSseParser();
  r.push('id: 9\nretry: 30\ndata: x\n\n');
  r.reset();
  assert.equal(r.retryMs, null);
  assert.equal(r.lastEventId, '');
  assert.deepEqual(r.push('data: y\n\n'), [{ event: 'message', data: 'y', id: '' }], 'reset returns a clean parser');
});

test('backoffDelay grows by factor and caps at maxMs, jitter stays bounded', () => {
  const seq = [0, 1, 2, 3, 9].map((a) => backoffDelay(a, { baseMs: 100, maxMs: 400, factor: 2 }));
  assert.deepEqual(seq, [100, 200, 400, 400, 400]);
  assert.equal(backoffDelay(5, { baseMs: 100, maxMs: 1000, factor: 1 }), 100, 'factor 1 is constant');
  let r = 0;
  const rand = () => r;
  for (r of [0, 0.25, 0.5, 0.75, 1]) {
    const d = backoffDelay(2, { baseMs: 100, maxMs: 400, factor: 2, jitterRatio: 0.5, randomImpl: rand });
    assert.ok(d >= 200 && d <= 400, `jittered delay ${d} within [200, maxMs]`);
  }
  assert.throws(() => backoffDelay(-1), RangeError);
  assert.throws(() => backoffDelay(1.5), RangeError);
  assert.throws(() => backoffDelay(0, { baseMs: 0 }), RangeError);
  assert.throws(() => backoffDelay(0, { baseMs: 100, maxMs: 50 }), RangeError);
  assert.throws(() => backoffDelay(0, { baseMs: 100, factor: 0.5 }), RangeError);
  assert.throws(() => backoffDelay(0, { jitterRatio: 2 }), RangeError);
  const jitterAt = (unit) => backoffDelay(2, { baseMs: 100, maxMs: 400, factor: 2, jitterRatio: 0.5, randomImpl: () => unit });
  assert.equal(jitterAt(0), 200, 'jitter floor is capped*(1-jitterRatio)');
  assert.equal(jitterAt(0.5), 400, 'jitter midpoint is the capped value');
  assert.equal(jitterAt(1), 400, 'jitter above the cap is clamped to maxMs');
  assert.throws(() => backoffDelay(0, { jitterRatio: 0.5, randomImpl: () => Number.NaN }), TypeError);
  assert.throws(() => backoffDelay(0, { jitterRatio: 0.5, randomImpl: () => 'half' }), TypeError);
});

test('parseRetryAfterMs parses seconds and HTTP dates, null otherwise', () => {
  assert.equal(parseRetryAfterMs('2'), 2000);
  assert.equal(parseRetryAfterMs('0'), 0);
  const now = Date.parse('2026-12-15T20:00:00Z');
  assert.equal(parseRetryAfterMs(new Date(now + 3000).toUTCString(), now), 3000);
  assert.equal(parseRetryAfterMs(new Date(now - 3000).toUTCString(), now), 0, 'a past date floors at 0');
  assert.equal(parseRetryAfterMs('soon'), null);
  assert.equal(parseRetryAfterMs(null), null);
  assert.equal(parseRetryAfterMs(''), null);
});

test('createFeedClient validates its options eagerly', async () => {
  assert.throws(() => createFeedClient({}), /baseUrl|eventsUrl/);
  assert.throws(() => createFeedClient({ baseUrl: 'http://x', eventsUrl: 'http://x/e' }), TypeError);
  assert.throws(() => createFeedClient({ baseUrl: 'http://x', backoffBaseMs: 0 }), RangeError);
  assert.throws(() => createFeedClient({ baseUrl: 'http://x', backoffBaseMs: 100, backoffMaxMs: 50 }), RangeError);
  const c = createFeedClient({ baseUrl: 'http://127.0.0.1:1', backoffBaseMs: 10, backoffMaxMs: 20 });
  assert.equal(c.getState(), null, 'no state before the first snapshot');
  await c.close();
  assert.throws(() => c.start(), /closed/);
  await c.close(); // idempotent
});

// ---------------------------------------------------------------------------
// Integration against a tiny node http server started inside the test.
// ---------------------------------------------------------------------------

test('a stream of 100 deltas ends in the same state as applying them by hand', async (t) => {
  const snap0 = { ...structuredClone(realSnap), seq: 0 };
  const deltas = [];
  for (let i = 1; i <= 100; i++) {
    const ops = [];
    if (i % 4 === 0) ops.push({ op: 'upsert', coll: 'meters', id: realSnap.meters[0].id, value: { value: i } });
    else if (i % 4 === 1) ops.push({ op: 'upsert', coll: 'units', id: realSnap.units[0].id, value: { alive: i % 8 < 4 ? 'working' : 'stopped' } });
    else if (i % 4 === 2) ops.push({ op: 'upsert', coll: 'jobs', id: realSnap.jobs[0].id, value: { enabled: i % 2 === 0 } });
    else ops.push({ op: 'upsert', coll: 'quests', id: realSnap.quests[0].id, value: { age_h: i } });
    deltas.push({ schema: SCHEMA, at: '2026-12-15T20:00:00Z', seq: i, ops });
  }
  const expected = handApply(snap0, deltas);
  const srv = await tinyServer(t, (req, res) => {
    if (new URL(req.url, srvBase(req)).pathname !== '/events') { res.writeHead(404).end(); return; }
    const text = frame('snapshot', snap0)
      + ': ping\n\n'
      + frame('heartbeat', { ignored: true })
      + deltas.map((d) => frame('delta', d)).join('');
    eventsResponse(res, text);
  });
  function srvBase() { return srv.base; }
  const states = [];
  const snapshotsCb = [];
  const eventsCb = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onState: (s) => states.push(s),
    onSnapshot: (s) => snapshotsCb.push(s),
    onEvent: (e) => eventsCb.push(e),
  });
  t.after(() => client.close());
  client.start();
  const final = await client.waitForSeq(100);
  assert.equal(snapshotsCb.length, 1);
  assert.equal(snapshotsCb[0].seq, 0);
  assert.equal(eventsCb.filter((e) => e.event === 'delta').length, 100, 'onEvent saw every delta');
  assert.equal(eventsCb.filter((e) => e.event === 'heartbeat').length, 1, 'onEvent saw the unknown event the client ignores');
  assert.equal(client.seq, 100);
  assert.equal((await client.waitForSeq(50)).seq, 100, 'waitForSeq already satisfied resolves with the held state');
  assert.equal(final.seq, 100);
  const held = client.getState();
  for (const coll of COLLECTIONS) assert.deepEqual(held[coll], expected[coll], `${coll} records deep-equal the hand-applied state`);
  assert.equal(held.at, expected.at);
  assert.deepEqual({ connections: client.stats.connections, snapshots: client.stats.snapshots, applied: client.stats.deltasApplied, resyncs: client.stats.resyncs },
    { connections: 1, snapshots: 1, applied: 100, resyncs: 0 });
  const first = states[0];
  assert.equal(first.seq, 0, 'the first handed-out snapshot is still seq 0 after 100 deltas (apply never mutates)');
  assert.equal(first.meters[0].value, realSnap.meters[0].value);
});

test('a dropped delta triggers exactly one resync and ends correct', async (t) => {
  const snap0 = smallSnap(0);
  const deltas = [1, 2, 3, 4, 5].map((i) => meterDelta(i, i * 10));
  const snap3 = handApply(snap0, deltas.slice(0, 3));
  const expected = handApply(snap0, deltas);
  let eventsHits = 0;
  let snapshotFetches = 0;
  const sinceSeen = [];
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { snapshotFetches++; jsonResponse(res, snap3); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    eventsHits++;
    sinceSeen.push(url.searchParams.get('since'));
    if (eventsHits === 1) {
      eventsResponse(res, frame('snapshot', snap0) + frame('delta', deltas[0]) + frame('delta', deltas[2])); // seq 2 dropped
    } else {
      eventsResponse(res, frame('delta', deltas[3]) + frame('delta', deltas[4]));
    }
  });
  const appliedSeqs = [];
  const resyncs = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onDelta: (d) => appliedSeqs.push(d.seq),
    onResync: (info) => resyncs.push(info),
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(5);
  await sleep(80); // settle: a second resync would show up here
  assert.equal(client.stats.resyncs, 1, 'exactly one resync for the one dropped delta');
  assert.equal(resyncs.length, 1);
  assert.equal(resyncs[0].reason.kind, 'gap');
  assert.equal(resyncs[0].seq, 1, 'the held state was still at seq 1 when the gap was seen');
  assert.equal(snapshotFetches, 1);
  assert.equal(client.stats.snapshotFetches, 1);
  assert.deepEqual(sinceSeen, [null, '3'], 'first connect has no since; the resync reconnect chains at the fresh snapshot seq');
  assert.deepEqual(appliedSeqs, [1, 4, 5], 'the out-of-order seq 3 delta was never applied on top of seq 1');
  const held = client.getState();
  for (const coll of COLLECTIONS) assert.deepEqual(held[coll], expected[coll], `${coll} ends correct`);
  assert.equal(held.seq, 5);
});

test('a refused delta (apply.js refuses the record) triggers exactly one resync and ends correct', async (t) => {
  const snap0 = smallSnap(0);
  const d1 = meterDelta(1, 10);
  const dBad = { schema: SCHEMA, at: 'x', seq: 2, ops: [{ op: 'upsert', coll: 'meters', id: 'm1', value: { level: 'PURPLE' } }] };
  const d2Valid = meterDelta(2, 20);
  const d3 = meterDelta(3, 30);
  const snap2 = handApply(snap0, [d1, d2Valid]); // the server's corrected seq-2 state
  const expected = handApply(snap0, [d1, d2Valid, d3]);
  let eventsHits = 0;
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { jsonResponse(res, snap2); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    eventsHits++;
    if (eventsHits === 1) eventsResponse(res, frame('snapshot', snap0) + frame('delta', d1) + frame('delta', dBad));
    else eventsResponse(res, frame('delta', d3));
  });
  const appliedSeqs = [];
  const resyncs = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onDelta: (d) => appliedSeqs.push(d.seq),
    onResync: (i) => resyncs.push(i),
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(3);
  await sleep(60);
  assert.equal(client.stats.resyncs, 1);
  assert.equal(resyncs[0].reason.kind, 'refused');
  assert.deepEqual(appliedSeqs, [1, 3], 'the refused delta was never applied');
  const held = client.getState();
  for (const coll of COLLECTIONS) assert.deepEqual(held[coll], expected[coll], `${coll} ends correct`);
});

test('a server that dies is reconnected with growing backoff, capped', async (t) => {
  let hits = 0;
  const srv = await tinyServer(t, (req, res) => {
    hits++;
    if (hits <= 4) { req.socket.destroy(); return; } // dies before answering
    eventsResponse(res, frame('snapshot', smallSnap(0)));
  });
  const delays = [];
  const reconnects = [];
  const client = createFeedClient({
    baseUrl: srv.base,
    backoffBaseMs: 20, backoffMaxMs: 50, backoffFactor: 2, jitterRatio: 0,
    sleepImpl: async (ms) => { delays.push(ms); }, // record the curve without waiting it out
    onReconnect: (i) => reconnects.push(i),
  });
  t.after(() => client.close());
  client.start();
  await waitFor(() => client.getState() !== null, 'the healthy fifth connection');
  await client.close();
  assert.deepEqual(delays, [20, 40, 50, 50], 'delays grow 2x then cap at maxMs');
  assert.deepEqual(reconnects.map((r) => r.attempt), [0, 1, 2, 3]);
  assert.ok(reconnects.every((r) => r.delayMs <= 50), 'never above the cap');
  assert.equal(client.stats.connections, 5, 'four dead connections plus the healthy one');
  assert.equal(hits, 5);
});

test('clean EOF reconnects with ?since, duplicate replays are dropped, server retry sets the base', async (t) => {
  const snap0 = smallSnap(0);
  const deltas = [1, 2, 3].map((i) => meterDelta(i, i));
  const expected = handApply(snap0, deltas);
  let hits = 0;
  const sinceSeen = [];
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    hits++;
    sinceSeen.push(url.searchParams.get('since'));
    if (hits === 1) {
      eventsResponse(res, frame('snapshot', snap0) + 'retry: 5\n\n' + frame('delta', deltas[0]) + frame('delta', deltas[1]), { end: true });
    } else {
      eventsResponse(res, frame('delta', deltas[0]) + frame('delta', deltas[1]) + frame('delta', deltas[2])); // replay + the missed one
    }
  });
  const reconnects = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onReconnect: (i) => reconnects.push(i),
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(3);
  assert.deepEqual(sinceSeen, [null, '2'], 'the EOF reconnect asks for everything after the held seq');
  assert.equal(client.stats.duplicatesDropped, 2, 'the replayed seqs 1-2 are dropped, not re-applied');
  assert.equal(client.stats.resyncs, 0, 'replay overlap is not a resync');
  assert.equal(client.stats.deltasApplied, 3);
  assert.equal(client.stats.reconnects, 1);
  assert.equal(reconnects[0].delayMs, 5, 'the server retry: 5 line set the base (attempt was reset by progress)');
  const held = client.getState();
  for (const coll of COLLECTIONS) assert.deepEqual(held[coll], expected[coll], `${coll} ends correct`);
});

test('a delta before any snapshot resyncs instead of inventing a baseline', async (t) => {
  const snap0 = smallSnap(0);
  const d1 = meterDelta(1, 11);
  const d2 = meterDelta(2, 22);
  let hits = 0;
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { jsonResponse(res, snap0); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    hits++;
    if (hits === 1) eventsResponse(res, frame('delta', d1)); // no snapshot first
    else eventsResponse(res, frame('delta', d1) + frame('delta', d2));
  });
  const resyncs = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onResync: (i) => resyncs.push(i),
  });
  t.after(() => client.close());
  assert.equal(client.getState(), null);
  client.start();
  await client.waitForSeq(2);
  assert.equal(client.stats.resyncs, 1);
  assert.equal(resyncs[0].reason.kind, 'no-state');
  assert.equal(client.getState().meters[0].value, 22);
});

test('an invalid snapshot frame is refused and resynced, never installed', async (t) => {
  const snap0 = smallSnap(0);
  const d1 = meterDelta(1, 7);
  let hits = 0;
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { jsonResponse(res, snap0); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    hits++;
    if (hits === 1) eventsResponse(res, frame('snapshot', { ...snap0, schema: 'not-the-schema' }));
    else eventsResponse(res, frame('delta', d1));
  });
  const resyncs = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onResync: (i) => resyncs.push(i),
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(1);
  assert.equal(client.stats.resyncs, 1);
  assert.equal(resyncs[0].reason.kind, 'bad-snapshot');
  assert.equal(client.stats.snapshots, 1, 'only the valid fetched snapshot was installed');
  assert.equal(client.getState().meters[0].value, 7);
});

test('HTTP 503 with Retry-After floors the reconnect delay; a wrong content-type is refused', async (t) => {
  const snap0 = smallSnap(0);
  let hits = 0;
  const srv = await tinyServer(t, (req, res) => {
    hits++;
    if (hits === 1) { res.writeHead(503, { 'retry-after': '1' }).end('busy'); return; }
    if (hits === 2) { res.writeHead(200, { 'content-type': 'text/html' }).end('<html>login</html>'); return; }
    eventsResponse(res, frame('snapshot', snap0) + frame('delta', meterDelta(1, 3)));
  });
  const delays = [];
  const errors = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 20, backoffMaxMs: 5000, backoffFactor: 2,
    sleepImpl: async (ms) => { delays.push(ms); },
    onError: (e) => errors.push(e),
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(1);
  await client.close();
  assert.equal(delays[0], 1000, 'Retry-After: 1 floors the first delay at 1000ms despite a 20ms base');
  assert.ok(errors.some((e) => /503/.test(e.message)), 'the 503 surfaced as an error');
  assert.ok(errors.some((e) => /text\/event-stream/.test(e.message)), 'the HTML page was refused as a stream');
  assert.equal(client.getState().meters[0].value, 3);
});

test('close() during a backoff sleep stops every further connection', async (t) => {
  let hits = 0;
  const srv = await tinyServer(t, (req, res) => { hits++; req.socket.destroy(); });
  const reconnects = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 30, backoffMaxMs: 30,
    onReconnect: (i) => reconnects.push(i),
  });
  t.after(() => client.close());
  client.start();
  await waitFor(() => reconnects.length >= 1, 'the first backoff');
  await client.close();
  const atClose = hits;
  await sleep(120);
  assert.equal(hits, atClose, 'no connection after close, even mid-sleep');
  assert.equal(client.closed, true);
  await client.done;
});

test('a fetch stream split inside a UTF-8 character, a CRLF pair and a line still applies the delta', async (t) => {
  const snap0 = smallSnap(0);
  const why = 'café \u{1F30D} split everywhere';
  const d1 = { schema: SCHEMA, at: 'x', seq: 1, ops: [{ op: 'upsert', coll: 'meters', id: 'm1', value: { why } }] };
  const text = frame('snapshot', snap0) + frame('delta', d1).replaceAll('\n', '\r\n');
  const bytes = new TextEncoder().encode(text);
  const stream = new ReadableStream({
    start(c) {
      for (let i = 0; i < bytes.length; i++) c.enqueue(bytes.subarray(i, i + 1)); // one byte per chunk
      c.close();
    },
  });
  const urls = [];
  const client = createFeedClient({
    baseUrl: 'http://feed.invalid',
    fetchImpl: async (url) => { urls.push(String(url)); return new Response(stream, { headers: { 'content-type': 'text/event-stream' } }); },
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(1);
  assert.equal(client.getState().meters[0].why, why, 'no mojibake from split multi-byte characters');
  assert.ok(urls[0].startsWith('http://feed.invalid/events'), 'the first connect asks for the stream with no since');
});

test('a 204 answer stops the client for good (no reconnect loop)', async (t) => {
  let calls = 0;
  const client = createFeedClient({
    baseUrl: 'http://feed.invalid', backoffBaseMs: 5, backoffMaxMs: 10,
    fetchImpl: async () => { calls++; return new Response(null, { status: 204 }); },
  });
  t.after(() => client.close());
  client.start();
  await sleep(80);
  assert.equal(calls, 1);
  assert.equal(client.getState(), null);
});

test('against the real feed server piece: snapshot then live file-edit deltas land correct', async (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'feed-client-'));
  const path = join(dir, 'world.json');
  const snap0 = smallSnap(0);
  delete snap0.seq; // the on-disk shape has no seq; the server stamps it
  writeFileSync(path, JSON.stringify(snap0));
  const feed = await createFeedServer({ snapshotPath: path, pollMs: 50 });
  const client = createFeedClient({
    baseUrl: `http://127.0.0.1:${feed.port}`, backoffBaseMs: 10, backoffMaxMs: 20,
  });
  t.after(async () => { await client.close(); await feed.close(); });
  client.start();
  const first = await client.ready;
  assert.equal(first.seq, 0, 'the real server snapshot frame installs at seq 0');
  let edited = structuredClone(snap0);
  for (const [i, value] of [[1, 41], [2, 42]]) {
    edited = structuredClone(edited);
    edited.meters[0].value = value;
    edited.at = `2026-12-15T20:01:0${i}Z`;
    writeFileSync(path, JSON.stringify(edited));
    await feed.emitNow();
    const held = await client.waitForSeq(i);
    assert.equal(held.meters[0].value, value, `live edit ${i} applied`);
    assert.equal(held.seq, i);
  }
  assert.equal(client.stats.resyncs, 0);
  assert.equal(client.stats.deltasApplied, 2);
  const held = client.getState();
  for (const coll of COLLECTIONS) assert.deepEqual(held[coll], edited[coll], `${coll} matches the served file`);
});

test('a resync that makes no progress backs off with growing capped delays instead of spinning', async (t) => {
  const snap0 = smallSnap(0);
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { jsonResponse(res, snap0); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    // Every connection replays the same gap (seq 2 after seq 0) and /snapshot keeps returning seq 0:
    // a resync changes nothing, so the client must slow down, not hot-loop.
    eventsResponse(res, frame('snapshot', snap0) + frame('delta', meterDelta(2, 99)));
  });
  const delays = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 25, backoffFactor: 2, jitterRatio: 0,
    sleepImpl: async (ms) => { delays.push(ms); },
  });
  t.after(() => client.close());
  client.start();
  await waitFor(() => delays.length >= 3, 'three no-progress backoffs');
  await client.close();
  assert.deepEqual(delays.slice(0, 3), [10, 20, 25], 'delays grow then cap even though each cycle resyncs');
  assert.ok(client.stats.resyncs >= 3);
  assert.ok(delays.every((d) => d <= 25), 'never above the cap');
});

test('a snapshot frame with a null record is refused as bad-snapshot and resynced', async (t) => {
  const snap0 = smallSnap(0);
  let hits = 0;
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { jsonResponse(res, snap0); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    hits++;
    // validateSnapshot throws on a null record in the engine contract; the client must still resync.
    if (hits === 1) eventsResponse(res, frame('snapshot', { ...snap0, meters: [null] }));
    else eventsResponse(res, frame('delta', meterDelta(1, 5)));
  });
  const resyncs = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onResync: (i) => resyncs.push(i),
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(1);
  assert.equal(client.stats.resyncs, 1);
  assert.equal(resyncs[0].reason.kind, 'bad-snapshot');
  assert.equal(client.getState().meters[0].value, 5);
});

test('when the snapshot fetch fails, the forced-snapshot reconnect survives a transport death', async (t) => {
  const snap0 = smallSnap(0);
  const deltas = [1, 2, 3, 4].map((i) => meterDelta(i, i));
  const snap3 = handApply(snap0, deltas.slice(0, 3));
  const expected = handApply(snap0, deltas);
  let hits = 0;
  let snapshotHits = 0;
  const sinceSeen = [];
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { snapshotHits++; res.writeHead(500).end('broken'); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    hits++;
    sinceSeen.push(url.searchParams.get('since'));
    if (hits === 1) eventsResponse(res, frame('snapshot', snap0) + frame('delta', deltas[0]) + frame('delta', deltas[2])); // seq 2 dropped
    else if (hits === 2) req.socket.destroy(); // the forced reconnect dies before any frame
    else eventsResponse(res, frame('snapshot', snap3) + frame('delta', deltas[3]));
  });
  const client = createFeedClient({ baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20 });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(4);
  assert.equal(client.stats.resyncs, 1, 'the transport death on the forced reconnect is not a second gap episode');
  assert.equal(client.stats.snapshotFetches, 1);
  assert.equal(snapshotHits, 1);
  assert.deepEqual(sinceSeen, [null, null, null], 'every retry until a snapshot lands carries no since');
  const held = client.getState();
  for (const coll of COLLECTIONS) assert.deepEqual(held[coll], expected[coll], `${coll} ends correct`);
});

test('a bad-JSON delta resyncs as refused, and a throwing onDelta is reported without stopping the stream', async (t) => {
  const snap0 = smallSnap(0);
  let hits = 0;
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { jsonResponse(res, snap0); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    hits++;
    if (hits === 1) eventsResponse(res, frame('snapshot', snap0) + 'event: delta\ndata: {not json}\n\n');
    else eventsResponse(res, frame('delta', meterDelta(1, 1)) + frame('delta', meterDelta(2, 2)));
  });
  const resyncs = [];
  const errors = [];
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onResync: (i) => resyncs.push(i),
    onError: (e, info) => errors.push({ message: e.message, reason: info.reason }),
    onDelta: (d) => { if (d.seq === 1) throw new Error('renderer boom'); },
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(2);
  assert.equal(client.stats.resyncs, 1);
  assert.equal(resyncs[0].reason.kind, 'refused');
  assert.ok(errors.some((e) => e.reason === 'callback' && /renderer boom/.test(e.message)), 'the throwing callback was reported, not fatal');
  assert.equal(client.getState().meters[0].value, 2);
});

test('close() from inside onDelta stops the current batch at once', async (t) => {
  const snap0 = smallSnap(0);
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    eventsResponse(res, frame('snapshot', snap0) + frame('delta', meterDelta(1, 1)) + frame('delta', meterDelta(2, 2)) + frame('delta', meterDelta(3, 3)));
  });
  const client = createFeedClient({
    baseUrl: srv.base, backoffBaseMs: 10, backoffMaxMs: 20,
    onDelta: (d) => { if (d.seq === 1) void client.close(); },
  });
  t.after(() => client.close());
  client.start();
  await waitFor(() => client.closed, 'close from the callback');
  await sleep(60);
  assert.equal(client.getState().seq, 1, 'deltas 2-3 in the same chunk were never applied');
  assert.equal(client.stats.deltasApplied, 1);
  assert.equal(client.seq, 1);
  await client.done;
});

test('explicit eventsUrl and snapshotUrl work without baseUrl, and a snapshot without seq is seq 0', async (t) => {
  const snap0 = smallSnap(0);
  const snap0NoSeq = { ...snap0 };
  delete snap0NoSeq.seq;
  const deltas = [1, 2, 3].map((i) => meterDelta(i, i * 3));
  const snap2 = handApply(snap0, deltas.slice(0, 2));
  let hits = 0;
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname === '/snapshot') { jsonResponse(res, snap2); return; }
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    hits++;
    if (hits === 1) eventsResponse(res, frame('snapshot', snap0NoSeq) + frame('delta', deltas[1])); // gap at seq 1
    else eventsResponse(res, frame('delta', deltas[2]));
  });
  const snapshotsCb = [];
  const client = createFeedClient({
    eventsUrl: `${srv.base}/events`,
    snapshotUrl: `${srv.base}/snapshot`,
    backoffBaseMs: 10, backoffMaxMs: 20,
    onSnapshot: (s) => snapshotsCb.push(s),
  });
  t.after(() => client.close());
  client.start();
  await client.waitForSeq(3);
  assert.equal(snapshotsCb[0].seq, 0, 'a snapshot frame with no seq installs at seq 0');
  assert.equal(client.stats.resyncs, 1);
  assert.equal(client.getState().meters[0].value, 9);
});

test('a snapshot with seq null installs at seq 0, and every hand-out carries seq 0', async (t) => {
  const snapNullSeq = { ...smallSnap(0), seq: null };
  const srv = await tinyServer(t, (req, res) => {
    const url = new URL(req.url, srv.base);
    if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
    eventsResponse(res, frame('snapshot', snapNullSeq), { end: true });
  });
  const snapshotsCb = [];
  const states = [];
  const client = createFeedClient({
    eventsUrl: `${srv.base}/events`,
    snapshotUrl: `${srv.base}/snapshot`,
    backoffBaseMs: 10, backoffMaxMs: 20,
    onSnapshot: (s) => snapshotsCb.push(s),
    onState: (s, meta) => states.push({ seq: s.seq, metaSeq: meta ? meta.seq : undefined }),
  });
  t.after(() => client.close());
  client.start();
  const installed = await client.ready;
  assert.equal(installed.seq, 0, 'an explicit null seq normalizes to 0, exactly like a missing seq');
  assert.equal(client.getState().seq, 0);
  assert.equal(client.seq, 0);
  assert.equal(snapshotsCb.length, 1);
  assert.equal(snapshotsCb[0].seq, 0, 'onSnapshot sees seq 0');
  assert.equal(states.length, 1);
  assert.equal(states[0].seq, 0, 'onState sees state.seq 0, not null');
  assert.equal(states[0].metaSeq, 0, 'onState sees the emitted meta seq 0, not null');
  await client.close();
});

test('waitForSeq rejects on timeout and on close', async () => {
  const c1 = createFeedClient({ baseUrl: 'http://feed.invalid', fetchImpl: async () => new Response(null, { status: 204 }) });
  await assert.rejects(c1.waitForSeq(1, 30), /timed out/);
  await c1.close();
  const c2 = createFeedClient({ baseUrl: 'http://feed.invalid', backoffBaseMs: 10, backoffMaxMs: 10 });
  const pending = c2.waitForSeq(9, 5000);
  const assertion = assert.rejects(pending, /closed/);
  c2.start();
  await c2.close();
  await assertion;
});
