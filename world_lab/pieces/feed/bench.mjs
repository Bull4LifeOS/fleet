// Bench for piece feed: one JSON line {"piece": "feed", ...}.
// Measures (a) ms to serve one /snapshot over loopback HTTP on the REAL snapshot, and (b) server-side
// diff+emit throughput: N pre-written single-record edits pushed through load() - producer serialization and
// file writes happen BEFORE the timer, so the rate is the server's, not the harness's.
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { get } from 'node:http';
import { createFeedServer } from './server.mjs';

const real = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const dir = mkdtempSync(join(tmpdir(), 'feed-bench-'));
const path = join(dir, 'world.json');
writeFileSync(path, JSON.stringify(real));

const EDITS = 200;
const files = [];
for (let i = 1; i <= EDITS; i++) {
  const edited = structuredClone(real);
  edited.meters[0].why = `bench edit ${i}`;
  const f = join(dir, `edit-${i}.json`);
  writeFileSync(f, JSON.stringify(edited));
  files.push(f);
}

const feed = await createFeedServer({ snapshotPath: path, pollMs: 60000 });
try {
  const t0 = performance.now();
  await new Promise((resolve, reject) => {
    get({ host: '127.0.0.1', port: feed.port, path: '/snapshot' }, (res) => {
      res.resume();
      res.on('end', resolve);
    }).on('error', reject);
  });
  const snapshotMs = performance.now() - t0;

  const start = performance.now();
  for (const f of files) {
    writeFileSync(path, readFileSync(f, 'utf8'));
    await feed.emitNow();
  }
  const elapsed = (performance.now() - start) / 1000;
  const emitted = feed.seq;
  if (emitted !== EDITS) throw new Error(`bench broken: ${emitted} of ${EDITS} edits emitted - the rate would lie`);
  console.log(JSON.stringify({
    piece: 'feed',
    snapshot_ms: Math.round(snapshotMs * 100) / 100,
    edits: EDITS,
    deltas_emitted: emitted,
    deltas_per_second: Math.round((emitted / elapsed) * 100) / 100,
    elapsed_s: Math.round(elapsed * 1000) / 1000,
  }));
} finally {
  await feed.close();
}
