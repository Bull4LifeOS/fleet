// Bench for piece feed-client: one JSON line {"piece": "feed-client", ...}.
// Measures client-side throughput on one core: the REAL snapshot plus N pre-generated contract deltas are
// streamed from a tiny in-bench http server (frames serialized BEFORE the timer), and the clock runs from
// client.start() to the Nth delta applied. Loopback transfer is inside the number — that is the path the
// Suite's client actually walks. The bench refuses to print a rate unless the client's collections and
// seq deep-equal the hand-applied state (apply.js over the same deltas).
import { readFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { isDeepStrictEqual } from 'node:util';
import { SCHEMA, COLLECTIONS } from '../../src/feed/contract.js';
import { applyDelta } from '../../src/feed/apply.js';
import { createFeedClient } from './feed-client.mjs';

const DELTAS = 30000;

const real = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const snap0 = { ...structuredClone(real), seq: 0 };
const meterId = real.meters[0].id;

// Pre-generate every input before the timer: deltas, the wire text, and the hand-applied expected state.
const deltas = [];
for (let i = 1; i <= DELTAS; i++) {
  deltas.push({
    schema: SCHEMA,
    at: '2026-12-15T20:00:00Z',
    seq: i,
    ops: [{ op: 'upsert', coll: 'meters', id: meterId, value: { value: i } }],
  });
}
const expected = deltas.reduce(applyDelta, snap0);
const wire = `event: snapshot\ndata: ${JSON.stringify(snap0)}\n\n`
  + deltas.map((d) => `event: delta\ndata: ${JSON.stringify(d)}\n\n`).join('');

const server = createServer((req, res) => {
  const url = new URL(req.url, 'http://127.0.0.1');
  if (url.pathname !== '/events') { res.writeHead(404).end(); return; }
  res.writeHead(200, { 'content-type': 'text/event-stream', 'cache-control': 'no-cache' });
  res.write(wire); // then hold the stream open; the client closes once done
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));

const client = createFeedClient({
  baseUrl: `http://127.0.0.1:${server.address().port}`,
  backoffBaseMs: 1000,
  backoffMaxMs: 30000,
});
try {
  const start = performance.now();
  client.start();
  await client.waitForSeq(DELTAS, 60000);
  const elapsed = (performance.now() - start) / 1000;
  const held = client.getState();
  const matches = held.seq === DELTAS
    && COLLECTIONS.every((c) => isDeepStrictEqual(held[c], expected[c]));
  if (!matches || client.stats.deltasApplied !== DELTAS || client.stats.resyncs !== 0) {
    throw new Error(
      `bench broken: applied=${client.stats.deltasApplied} resyncs=${client.stats.resyncs} seq=${held.seq} - the rate would lie`,
    );
  }
  console.log(JSON.stringify({
    piece: 'feed-client',
    deltas: DELTAS,
    deltas_per_second: Math.round((DELTAS / elapsed) * 100) / 100,
    elapsed_s: Math.round(elapsed * 1000) / 1000,
    snapshot: Object.fromEntries(COLLECTIONS.map((c) => [c, real[c].length])),
  }));
} finally {
  await client.close();
  server.closeAllConnections?.();
  await new Promise((r) => server.close(r));
}
