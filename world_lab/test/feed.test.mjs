import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { get } from 'node:http';
import { validateSnapshot, COLLECTIONS } from '../src/feed/contract.js';
import { applyDelta } from '../src/feed/apply.js';
import { createFeedServer, diffSnapshots } from '../pieces/feed/server.mjs';

const realSnap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

function tmpSnap(obj) {
  const dir = mkdtempSync(join(tmpdir(), 'feed-'));
  const path = join(dir, 'world.json');
  writeFileSync(path, JSON.stringify(obj));
  return path;
}
const bump = () => new Promise((r) => setTimeout(r, 30)); // mtime must move past the previous write's granularity

function getJson(port, path) {
  return new Promise((resolve, reject) => {
    get({ host: '127.0.0.1', port, path }, (res) => {
      let body = '';
      res.on('data', (c) => { body += c; });
      res.on('end', () => resolve({ status: res.statusCode, json: JSON.parse(body) }));
    }).on('error', reject);
  });
}

/** Open /events, collect frames until `want` matches, then close. Resolves with the parsed frames. */
function collect(port, path, want, timeoutMs = 5000) {
  return new Promise((resolve, reject) => {
    const frames = [];
    let buf = '';
    const req = get({ host: '127.0.0.1', port, path }, (res) => {
      res.setEncoding('utf8');
      const timer = setTimeout(() => { req.destroy(); resolve(frames); }, timeoutMs);
      res.on('data', (chunk) => {
        buf += chunk;
        let i;
        while ((i = buf.indexOf('\n\n')) >= 0) {
          const block = buf.slice(0, i); buf = buf.slice(i + 2);
          const ev = /^event: (.+)$/m.exec(block)?.[1];
          const data = /^data: (.+)$/m.exec(block)?.[1];
          if (ev && data) frames.push({ event: ev, data: JSON.parse(data) });
          if (want(frames)) { clearTimeout(timer); req.destroy(); resolve(frames); return; }
        }
      });
    });
    req.on('error', reject);
  });
}

test('GET /snapshot serves a contract-valid snapshot with seq 0', async (t) => {
  const feed = await createFeedServer({ snapshotPath: tmpSnap(realSnap) });
  t.after(() => feed.close());
  const { status, json } = await getJson(feed.port, '/snapshot');
  assert.equal(status, 200);
  assert.equal(json.seq, 0);
  assert.deepEqual(validateSnapshot(json), []);
  for (const coll of COLLECTIONS) assert.deepEqual(json[coll], realSnap[coll]);
});

test('events from seq 0 land exactly on the hand-applied state (counts and ids)', async (t) => {
  const path = tmpSnap(realSnap);
  const feed = await createFeedServer({ snapshotPath: path, pollMs: 50 });
  t.after(() => feed.close());
  const framesPromise = collect(feed.port, '/events', (f) => f.some((x) => x.event === 'delta' && x.data.seq === 2));
  await bump();
  const edited = structuredClone(realSnap);
  edited.units[0].alive = edited.units[0].alive === 'stopped' ? 'working' : 'stopped';
  edited.units[0].why = 'edited by test 1';
  writeFileSync(path, JSON.stringify(edited));
  await feed.emitNow();
  await bump();
  const edited2 = structuredClone(edited);
  edited2.jobs.pop();
  edited2.meters[0].value = 42;
  edited2.quests.push({ ...edited2.quests[0], id: 'test_quest_new', status: 'todo' });
  writeFileSync(path, JSON.stringify(edited2));
  await feed.emitNow();
  const frames = await framesPromise;
  let state = frames.find((x) => x.event === 'snapshot').data;
  const deltas = frames.filter((x) => x.event === 'delta');
  assert.deepEqual(deltas.map((d) => d.data.seq), [1, 2], 'seqs in order, never twice');
  for (const d of deltas) state = applyDelta(state, d.data);
  for (const coll of COLLECTIONS) {
    assert.equal(state[coll].length, edited2[coll].length, `${coll} count`);
    assert.deepEqual(state[coll].map((r) => r.id).sort(), edited2[coll].map((r) => r.id).sort(), `${coll} ids`);
  }
  assert.equal(state.seq, 2);
});

test('seq continues across edits and never resets to 0 mid-stream', async (t) => {
  const path = tmpSnap(realSnap);
  const feed = await createFeedServer({ snapshotPath: path, pollMs: 50 });
  t.after(() => feed.close());
  const framesPromise = collect(feed.port, '/events', (f) => f.filter((x) => x.event === 'delta').length >= 3);
  for (let i = 1; i <= 3; i++) {
    await bump();
    const edited = structuredClone(realSnap);
    edited.meters[0].why = `edit ${i}`;
    writeFileSync(path, JSON.stringify(edited));
    await feed.emitNow();
    assert.equal(feed.seq, i);
  }
  const frames = await framesPromise;
  assert.deepEqual(frames.filter((x) => x.event === 'delta').map((d) => d.data.seq), [1, 2, 3]);
});

test('a reconnect with a stale ?since gets a fresh snapshot, not a gap', async (t) => {
  const path = tmpSnap(realSnap);
  const feed = await createFeedServer({ snapshotPath: path, ringSize: 1, pollMs: 50 });
  t.after(() => feed.close());
  for (let i = 1; i <= 3; i++) {
    await bump();
    const edited = structuredClone(realSnap);
    edited.meters[0].why = `ring edit ${i}`;
    writeFileSync(path, JSON.stringify(edited));
    await feed.emitNow();
  }
  assert.equal(feed.seq, 3); // ring of 1 holds only seq 3
  const stale = await collect(feed.port, '/events?since=0', (f) => f.length >= 1, 800);
  assert.equal(stale[0].event, 'snapshot', 'stale since must be answered with the snapshot');
  assert.equal(stale[0].data.seq, 3);
  const fresh = await collect(feed.port, '/events?since=99', (f) => f.length >= 1, 800);
  assert.equal(fresh[0].event, 'snapshot', 'a future since must also get the snapshot, never a silent gap');
});

test('a ?since inside the retained ring replays only the missed deltas', async (t) => {
  const path = tmpSnap(realSnap);
  const feed = await createFeedServer({ snapshotPath: path, ringSize: 8, pollMs: 50 });
  t.after(() => feed.close());
  for (let i = 1; i <= 2; i++) {
    await bump();
    const edited = structuredClone(realSnap);
    edited.meters[0].why = `replay edit ${i}`;
    writeFileSync(path, JSON.stringify(edited));
    await feed.emitNow();
  }
  const frames = await collect(feed.port, '/events?since=1', (f) => f.length >= 1, 800);
  assert.equal(frames[0].event, 'delta');
  assert.equal(frames[0].data.seq, 2, 'only the missed delta, no snapshot, no replay of seq 1');
});

test('an invalid snapshot file is never emitted and never bumps seq', async (t) => {
  const path = tmpSnap(realSnap);
  const feed = await createFeedServer({ snapshotPath: path, pollMs: 50 });
  t.after(() => feed.close());
  await bump();
  writeFileSync(path, JSON.stringify({ schema: 'wrong', units: [] }));
  await assert.rejects(() => feed.emitNow(), /snapshot invalid/);
  assert.equal(feed.seq, 0);
  const { json } = await getJson(feed.port, '/snapshot');
  assert.equal(json.seq, 0);
  assert.deepEqual(json.units, realSnap.units, 'last good snapshot keeps serving');
  await bump();
  writeFileSync(path, JSON.stringify(realSnap)); // valid again, same content: still no delta
  await feed.emitNow();
  assert.equal(feed.seq, 0, 'identical content emits nothing');
});

test('diffSnapshots: upsert/remove/partial-field/full-record-on-drop', () => {
  const prev = { units: [{ id: 'a', alive: 'working', why: 'x' }, { id: 'b', alive: 'working' }], jobs: [], meters: [], machines: [], quests: [] };
  const next = { units: [{ id: 'a', alive: 'stopped', why: 'x' }, { id: 'c', alive: 'waiting' }], jobs: [], meters: [], machines: [], quests: [] };
  const ops = diffSnapshots(prev, next);
  assert.deepEqual(ops.find((o) => o.id === 'a').value, { alive: 'stopped' }, 'partial upsert carries only the changed field');
  assert.deepEqual(ops.find((o) => o.id === 'c').value, { id: 'c', alive: 'waiting' }, 'new record rides whole');
  assert.equal(ops.find((o) => o.id === 'b').op, 'remove');
  const dropped = diffSnapshots(next, { ...next, units: [{ id: 'a', alive: 'stopped' }] });
  assert.deepEqual(dropped.find((o) => o.id === 'a').value, { id: 'a', alive: 'stopped' }, 'a vanished field forces the full record (merge cannot drop)');
});
