// Bench for piece feed: one JSON line {"piece": "feed", ...}.
// Measures (a) ms to serve one /snapshot over loopback HTTP on the REAL snapshot, and (b) deltas emitted per second
// on one core by pushing N single-record edits through the diff+emit path (the server's own load()).
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { get } from 'node:http';
import { createFeedServer } from './server.mjs';

const real = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const dir = mkdtempSync(join(tmpdir(), 'feed-bench-'));
const path = join(dir, 'world.json');
writeFileSync(path, JSON.stringify(real));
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

  const EDITS = 200;
  const start = performance.now();
  for (let i = 1; i <= EDITS; i++) {
    const edited = structuredClone(real);
    edited.meters[0].why = `bench edit ${i}`;
    writeFileSync(path, JSON.stringify(edited));
    // mtimes can collide inside one timer tick on some filesystems; the delta still lands because content is re-read
    // whenever mtime moved - same-mtime writes are the known poll limit, noted in the README.
    await feed.emitNow();
  }
  const elapsed = (performance.now() - start) / 1000;
  const emitted = feed.seq;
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
