import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import {
  staleClaims, STALE_THRESHOLD_H, NO_READER, NO_READER_YET, CLAIMED,
} from '../pieces/stale-claims/stale-claims.mjs';

const HOUR_MS = 3600000;
const baseMs = Date.parse('2026-12-16T00:00:00Z');
const iso = (ms) => new Date(ms).toISOString();
const delta = (seq, at, ops) => ({ schema: 'b4l-world/1', at, seq, ops });
const up = (id, value) => ({ op: 'upsert', coll: 'quests', id, value });

const baseSnapshot = (quests) => ({
  schema: 'b4l-world/1',
  at: iso(baseMs),
  sources: { quests: { name: 'bench', at: iso(baseMs) } },
  regions: [], units: [], jobs: [], meters: [], machines: [], quests: quests ?? [],
});
const quest = (id, status, assignee = 'seat-a') => ({
  id, region: 'R8', title: id, status, lane: 'free', assignee, difficulty: 3, age_h: 1,
});

test('STALE_THRESHOLD_H is stated and the boundary is strict (== threshold is not stale)', () => {
  assert.equal(STALE_THRESHOLD_H, 48);
  assert.equal(CLAIMED, 'claimed');
  assert.equal(NO_READER, 'no-reader');
  assert.equal(NO_READER_YET, 'no reader yet');
});

test('planted quest crosses the threshold exactly at/after the boundary, both sides', () => {
  // q1: claim at baseMs, read 48h later -> dwell == 48h -> NOT stale (strict >)
  const d1 = [delta(1, iso(baseMs), [up('q1', { status: 'claimed' })])];
  const b1 = baseSnapshot([quest('q1', 'todo')]);
  const h1 = staleClaims(d1, { baseSnapshot: b1, at: iso(baseMs + 48 * HOUR_MS) });
  assert.equal(h1.claimed_read, 1);
  assert.equal(h1.stale_count, 0, 'dwell == threshold is not stale');
  assert.deepEqual(h1.stale, []);

  // q2: claim at baseMs, read 50h later -> dwell 50h > 48h -> stale, exact dwell
  const d2 = [delta(1, iso(baseMs), [up('q2', { status: 'claimed' })])];
  const b2 = baseSnapshot([quest('q2', 'todo')]);
  const h2 = staleClaims(d2, { baseSnapshot: b2, at: iso(baseMs + 50 * HOUR_MS) });
  assert.equal(h2.claimed_read, 1);
  assert.equal(h2.stale_count, 1, 'dwell above threshold is stale');
  assert.equal(h2.stale[0].id, 'q2');
  assert.equal(h2.stale[0].stage, 'claimed');
  assert.equal(h2.stale[0].seat, 'seat-a');
  assert.equal(h2.stale[0].dwell_h, 50, 'dwell_h exact at pinned read time (50h)');
  assert.equal(h2.stale[0].read_at, iso(baseMs + 50 * HOUR_MS));
});

test('non-claimed stages never appear', () => {
  // q1: claimed -> done (moved off claimed), current stage done
  const d = [delta(1, iso(baseMs), [up('q1', { status: 'done' })])];
  const b = baseSnapshot([quest('q1', 'claimed')]);
  const h = staleClaims(d, { baseSnapshot: b, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(h.claimed_read, 0);
  assert.equal(h.stale_count, 0);
  assert.deepEqual(h.stale, []);

  // q2: stays todo (no stage change -> no history), never claimed, never stale
  const d2 = [delta(1, iso(baseMs), [up('q2', { status: 'todo' })])];
  const b2 = baseSnapshot([quest('q2', 'todo')]);
  const h2 = staleClaims(d2, { baseSnapshot: b2, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(h2.claimed_read, 0);
  assert.equal(h2.stale_count, 0);
});

test('ordering is longest-stale first with deterministic tie-break by id', () => {
  const d = [
    delta(1, iso(baseMs), [up('b', { status: 'claimed' })]), // dwell 100h
    delta(2, iso(baseMs + 50 * HOUR_MS), [up('a', { status: 'claimed' })]), // dwell 50h
    delta(3, iso(baseMs + 10 * HOUR_MS), [up('c', { status: 'claimed' })]), // dwell 90h
  ];
  const b = baseSnapshot([quest('a', 'todo'), quest('b', 'todo'), quest('c', 'todo')]);
  const h = staleClaims(d, { baseSnapshot: b, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(h.stale_count, 3);
  const ids = h.stale.map((s) => s.id);
  assert.deepEqual(ids, ['b', 'c', 'a'], 'longest-stale first');
  assert.equal(h.stale[0].dwell_h, 100);
  assert.equal(h.stale[1].dwell_h, 90);
  assert.equal(h.stale[2].dwell_h, 50);

  // tie-break by id ascending when dwells are equal
  const d2 = [
    delta(1, iso(baseMs), [up('zeta', { status: 'claimed' })]),
    delta(2, iso(baseMs), [up('alpha', { status: 'claimed' })]),
    delta(3, iso(baseMs), [up('mid', { status: 'claimed' })]),
  ];
  const h2 = staleClaims(d2, { baseSnapshot: baseSnapshot([quest('zeta','todo'), quest('alpha','todo'), quest('mid','todo')]), at: iso(baseMs + 100 * HOUR_MS) });
  assert.deepEqual(h2.stale.map((s) => s.id), ['alpha', 'mid', 'zeta']);
});

test('dwell times are exact at a pinned read time', () => {
  // claim at baseMs + 7h, read at baseMs + 72h -> dwell exactly 65h
  const d = [delta(1, iso(baseMs + 7 * HOUR_MS), [up('q1', { status: 'claimed' })])];
  const b = baseSnapshot([quest('q1', 'todo')]);
  const h = staleClaims(d, { baseSnapshot: b, at: iso(baseMs + 72 * HOUR_MS) });
  assert.equal(h.claimed_read, 1);
  assert.equal(h.stale_count, 1);
  assert.equal(h.stale[0].dwell_h, 65, 'dwell_h exact: 72h - 7h = 65h');
  assert.equal(h.stale[0].read_at, iso(baseMs + 72 * HOUR_MS));
});

test('a quest that moved stage recently drops off the list', () => {
  // q1: claimed -> done at baseMs + 10h, read at +12h: current stage done, not claimed
  const d = [delta(1, iso(baseMs + 10 * HOUR_MS), [up('q1', { status: 'done' })])];
  const b = baseSnapshot([quest('q1', 'claimed')]);
  const h = staleClaims(d, { baseSnapshot: b, at: iso(baseMs + 12 * HOUR_MS) });
  assert.equal(h.claimed_read, 0);
  assert.equal(h.stale_count, 0);
  assert.deepEqual(h.stale, []);
});

test('a re-claimed quest restarts its dwell from the new claim event', () => {
  // q1: base claimed -> done at +0h (dwell would be 100h from original claim if not restarted)
  //     -> done->claimed at +60h, read at +100h: dwell since re-claim = 40h < 48 -> NOT stale
  const d = [
    delta(1, iso(baseMs), [up('q1', { status: 'done' })]),
    delta(2, iso(baseMs + 60 * HOUR_MS), [up('q1', { status: 'claimed' })]),
  ];
  const b = baseSnapshot([quest('q1', 'claimed')]);
  const h = staleClaims(d, { baseSnapshot: b, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(h.claimed_read, 1);
  assert.equal(h.stale_count, 0, 're-claimed dwell restarts from the new claim event (40h < 48)');
  assert.deepEqual(h.stale, []);

  // same chain but re-claim long enough ago -> stale from the re-claim event
  const d2 = [
    delta(1, iso(baseMs), [up('q1', { status: 'done' })]),
    delta(2, iso(baseMs + 10 * HOUR_MS), [up('q1', { status: 'claimed' })]),
  ];
  const h2 = staleClaims(d2, { baseSnapshot: b, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(h2.stale_count, 1, 're-claimed dwell 90h > 48 -> stale from re-claim event');
  assert.equal(h2.stale[0].dwell_h, 90);
});

test('quests without stage history are counted no-reader and never listed as stale', () => {
  // q1: base claimed, NO journal events -> no reader yet, counted, never stale
  const d = []; // no deltas at all
  const b = baseSnapshot([quest('q1', 'claimed')]);
  const h = staleClaims(d, { baseSnapshot: b, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(h.quests_read, 1);
  assert.equal(h.no_reader_count, 1);
  assert.equal(h.claimed_read, 0);
  assert.equal(h.stale_count, 0);
  assert.deepEqual(h.stale, []);

  // q2: in deltas but only a no-op patch (status unchanged -> no stage event) -> no reader yet
  const d2 = [delta(1, iso(baseMs), [up('q2', { status: 'todo' })])];
  const b2 = baseSnapshot([quest('q2', 'todo')]);
  const h2 = staleClaims(d2, { baseSnapshot: b2, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(h2.no_reader_count, 1);
  assert.equal(h2.stale_count, 0);
});

test('mixed pool: counts, ordering, seat, and no-reader all at once', () => {
  const d = [
    delta(1, iso(baseMs), [up('s1', { status: 'claimed' })]),        // dwell 100h -> stale, seat-a
    delta(2, iso(baseMs + 10 * HOUR_MS), [up('s2', { status: 'claimed' })]), // dwell 90h -> stale, seat-b
    delta(3, iso(baseMs + 190 * HOUR_MS), [up('s3', { status: 'claimed' })]), // dwell 10h -> fresh
    delta(4, iso(baseMs + 152 * HOUR_MS), [up('s4', { status: 'claimed' })]), // dwell 48h -> boundary, not stale
    delta(5, iso(baseMs + 195 * HOUR_MS), [up('s5', { status: 'done' })]),    // moved off claimed -> not claimed
    // s6: base claimed, no events -> no reader
    // s7: base todo, no events -> no reader
  ];
  const b = baseSnapshot([
    quest('s1', 'todo', 'seat-a'),
    quest('s2', 'todo', 'seat-b'),
    quest('s3', 'todo', 'seat-a'),
    quest('s4', 'todo', 'seat-b'),
    quest('s5', 'claimed', 'seat-a'),
    quest('s6', 'claimed', 'seat-a'),
    quest('s7', 'todo', 'seat-b'),
  ]);
  const h = staleClaims(d, { baseSnapshot: b, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(h.quests_read, 7);
  assert.equal(h.no_reader_count, 2, 's6 and s7 have no stage history');
  assert.equal(h.claimed_read, 4, 's1,s2,s3,s4 are currently claimed (s5 moved to done)');
  assert.equal(h.stale_count, 2, 'only s1 (100h) and s2 (90h) exceed 48h');
  assert.deepEqual(h.stale.map((s) => s.id), ['s1', 's2']);
  assert.equal(h.stale[0].seat, 'seat-a');
  assert.equal(h.stale[1].seat, 'seat-b');
  assert.equal(h.stale[0].dwell_h, 100);
  assert.equal(h.stale[1].dwell_h, 90);
});

test('unknown or unreadable dwell is never treated as stale', () => {
  const d = [delta(1, iso(baseMs), [up('q1', { status: 'claimed' })])];
  // no read pin -> defaults to the snapshot cut -> dwell 0, not stale
  const h = staleClaims(d, { baseSnapshot: baseSnapshot([quest('q1', 'todo')]) });
  assert.equal(h.claimed_read, 1);
  assert.equal(h.stale_count, 0);
  assert.equal(h.read_at, iso(baseMs));
  // explicitly unreadable read time -> dwell null -> not stale, read_at null
  const h2 = staleClaims(d, { baseSnapshot: baseSnapshot([quest('q1', 'todo')]), at: 'not-a-time' });
  assert.equal(h2.claimed_read, 1);
  assert.equal(h2.stale_count, 0);
  assert.equal(h2.read_at, null);
  // unusable threshold falls back to the stated default, never filters everything
  const h3 = staleClaims(d, { baseSnapshot: baseSnapshot([quest('q1', 'todo')]), at: iso(baseMs + 100 * HOUR_MS), threshold_h: NaN });
  assert.equal(h3.threshold_h, STALE_THRESHOLD_H);
  assert.equal(h3.stale_count, 1);
});

test('accepts object input form {deltas, baseSnapshot, at}', () => {
  const d = [delta(1, iso(baseMs), [up('q1', { status: 'claimed' })])];
  const h = staleClaims({
    deltas: d,
    baseSnapshot: baseSnapshot([quest('q1', 'todo')]),
    at: iso(baseMs + 100 * HOUR_MS),
  });
  assert.equal(h.claimed_read, 1);
  assert.equal(h.stale_count, 1);
});

test('a single contract delta as the input object keeps its at as event time, not the read pin', () => {
  // The documented ops carrier is a contract delta {schema, at, seq, ops}; its `at` is the
  // delta's event timestamp, never the pinned read time. The pin comes from opts or the
  // snapshot cut.
  const b = baseSnapshot([quest('q1', 'todo')]);
  const singleDelta = delta(1, iso(baseMs), [up('q1', { status: 'claimed' })]);

  // opts.at pins the read time: dwell is 100h -> stale, read_at is the pin not the event time.
  const readAt = iso(baseMs + 100 * HOUR_MS);
  const h = staleClaims(singleDelta, { baseSnapshot: b, at: readAt });
  assert.equal(h.read_at, readAt, 'read_at is the pinned read time, not the delta event time');
  assert.equal(h.claimed_read, 1);
  assert.equal(h.stale_count, 1, 'dwell 100h > 48h is stale');
  assert.equal(h.stale[0].id, 'q1');
  assert.equal(h.stale[0].dwell_h, 100);
  assert.equal(h.stale[0].read_at, readAt);

  // With no opts.at the pin defaults to the snapshot cut, not the delta's event time.
  const lateDelta = delta(1, iso(baseMs + 7 * HOUR_MS), [up('q1', { status: 'claimed' })]);
  const h2 = staleClaims(lateDelta, { baseSnapshot: b });
  assert.equal(h2.read_at, iso(baseMs), 'read_at defaults to the snapshot cut, not the delta at');
});

test('never mutates input and returns frozen output', () => {
  const d = [delta(1, iso(baseMs), [up('q1', { status: 'claimed' })])];
  const b = baseSnapshot([quest('q1', 'todo')]);
  const before = JSON.stringify(d);
  const h = staleClaims(d, { baseSnapshot: b, at: iso(baseMs + 100 * HOUR_MS) });
  assert.equal(JSON.stringify(d), before, 'input deltas not mutated');
  assert.equal(Object.isFrozen(h), true);
  assert.equal(Object.isFrozen(h.stale), true);
  if (h.stale[0]) assert.equal(Object.isFrozen(h.stale[0]), true);
  assert.throws(() => { h.stale_count = 999; }, TypeError);
});

test('bench prints one JSON line with required fields', () => {
  const out = execFileSync('node', ['pieces/stale-claims/bench.mjs'], { cwd: process.cwd(), encoding: 'utf8' });
  const lines = out.trim().split(/\n/).filter(Boolean);
  assert.equal(lines.length, 1, 'bench prints exactly one line');
  const j = JSON.parse(lines[0]);
  assert.equal(j.piece, 'stale-claims');
  assert.ok(typeof j.claimed_quests_read === 'number');
  assert.ok(typeof j.stale_count === 'number');
  assert.ok(typeof j.no_reader_count === 'number');
  assert.ok(typeof j.ms === 'number');
  assert.ok(j.ms >= 0);
});
