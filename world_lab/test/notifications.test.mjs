// The notifications piece (world_lab/pieces/notifications): a sound-free stacking notice model.
// World events become visual notices only - severity, source + age on every notice, dedupe of
// repeats, expiry by age, a hard cap on visible notices. No audio, no timers: notices appear and
// expire on events / clock reads only. Fake time everywhere (explicit epoch ms), real snapshot
// at module top per the repo convention.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { firesFrom } from '../src/feed/contract.js';
import {
  DEFAULT_TTL_MS,
  EVENT_KINDS,
  MAX_NOTICES,
  SEVERITY_RANK,
  createNotifications,
  eventsFromFires,
  eventsFromSnapshotDiff,
  severityOf,
} from '../pieces/notifications/notifications.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const T0 = Date.parse('2026-12-15T19:00:00Z');
const iso = (ms) => new Date(ms).toISOString();

const fireOpened = (over = {}) => ({
  kind: 'fire-opened', id: 'meter:alpha', ref: 'alpha', region: 'R1', level: 'RED',
  source: { name: 'vitals', at: iso(T0) }, ...over,
});

test('each known event kind produces exactly one notice with source and age named', () => {
  const layer = createNotifications();
  const cases = [
    [{ kind: 'fire-opened', id: 'meter:a', ref: 'a', region: 'R1', level: 'RED', source: 'vitals' }, 'fire-opened', 'critical'],
    [{ kind: 'fire-opened', id: 'meter:b', ref: 'b', region: 'R1', level: 'AMBER', source: 'vitals' }, 'fire-opened', 'warning'],
    [{ kind: 'fire-cleared', id: 'meter:a', ref: 'a', region: 'R1', source: 'vitals' }, 'fire-cleared', 'success'],
    [{ kind: 'quest-landed', id: 't_1', ref: 't_1', region: 'R8', source: 'board (open rows)' }, 'quest-landed', 'success'],
    [{ kind: 'region-changed', id: 'quest:t_2', ref: 't_2', region: 'R4', source: 'board (open rows)' }, 'region-changed', 'info'],
    [{ kind: 'ask-answered', id: 'ask1', ref: 'ask1', region: 'R8', source: 'board' }, 'ask-answered', 'info'],
  ];
  cases.forEach(([event, kind, severity], i) => {
    // A fresh layer per case: the hard cap is 5, so one shared layer cannot hold all six.
    const fresh = createNotifications();
    const notice = fresh.notify(event, T0 + i);
    assert.ok(notice, `${kind} should show a notice`);
    assert.equal(notice.kind, kind);
    assert.equal(notice.severity, severity);
    assert.equal(notice.severityRank, SEVERITY_RANK[severity]);
    assert.ok(notice.source && notice.source !== 'unknown', `${kind} names its source`);
    assert.equal(fresh.list(T0 + i).filter((n) => n.kind === kind && n.id === notice.id).length, 1);
    assert.equal(fresh.list(T0 + i).length, 1, `${kind} adds exactly one notice`);
    assert.match(notice.text, /\[src .+, .+ old\]/, `${kind} text carries source + age`);
    assert.equal(layer.stats().eventsIn, 0, 'the shared layer was never touched');
  });
  for (const kind of EVENT_KINDS) assert.ok(cases.some((c) => c[1] === kind), `kind ${kind} covered`);
});

test('a notice carries source name, source time and a hud-style age at read time', () => {
  const layer = createNotifications();
  layer.notify(fireOpened(), T0);
  const at = layer.list(T0 + 90_000); // 90s later: but TTL is 30s, so use a fresh layer below
  assert.deepEqual(at, []);
  const layer2 = createNotifications({ ttlMs: 600_000 });
  layer2.notify(fireOpened(), T0);
  const [n] = layer2.list(T0 + 90_000);
  assert.equal(n.source, 'vitals');
  assert.equal(n.sourceAt, iso(T0));
  assert.equal(n.ageMs, 90_000);
  assert.equal(n.age, '1m');
  assert.equal(n.sourceAge, '1m');
  assert.equal(n.text, 'Fire opened alpha RED  [src vitals, 1m old]');
  assert.equal(n.count, 1);
  assert.equal(n.region, 'R1');
  assert.equal(n.ref, 'alpha');
});

test('a notice without a named source says unknown, never an invented source', () => {
  const layer = createNotifications();
  const n = layer.notify({ kind: 'region-changed', region: 'R2' }, T0);
  assert.equal(n.source, 'unknown');
  assert.equal(n.sourceAt, null);
  assert.match(n.text, /\[src unknown, unknown old\]/);
  assert.equal(layer.list(T0)[0].sourceAge, 'unknown');
});

test('a finite source time outside the JS Date range names no time instead of throwing', () => {
  // the JS Date range is ±8.64e15 ms; a finite time beyond it has no ISO form, so it must
  // read as null (no time) like a missing source, never throw RangeError from toISOString.
  for (const at of [8.64e15 + 1, -(8.64e15) - 1, 1e308]) {
    const layer = createNotifications();
    const n = layer.notify(fireOpened({ source: { name: 'vitals', at } }), T0);
    assert.ok(n, `source time ${at} still shows its notice`);
    assert.equal(n.source, 'vitals');
    assert.equal(n.sourceAt, null, `source time ${at} names no time`);
    assert.equal(n.sourceAge, 'unknown');
    assert.match(n.text, /\[src vitals, unknown old\]/);
  }
  // the same unusable time via the event's own sourceAt field also names no time
  const direct = createNotifications().notify(
    fireOpened({ source: 'vitals', sourceAt: 8.64e15 + 1 }), T0,
  );
  assert.equal(direct.sourceAt, null);
  // an unusable source.at falls back to a usable event.sourceAt, as a missing one does
  const fallback = createNotifications().notify(
    fireOpened({ source: { name: 'vitals', at: 8.64e15 + 1 }, sourceAt: iso(T0) }), T0,
  );
  assert.equal(fallback.sourceAt, iso(T0), 'out-of-range source.at falls back to sourceAt');
  // the range endpoints themselves are valid times and keep their ISO form
  for (const at of [8.64e15, -8.64e15]) {
    const n = createNotifications().notify(fireOpened({ source: { name: 'vitals', at } }), T0);
    assert.equal(n.sourceAt, iso(at), `boundary source time ${at} is a real time`);
  }
});

test('unknown event kinds are counted, never crashed on, and show no notice', () => {
  const layer = createNotifications();
  for (const bad of [{ kind: 'exploded' }, { kind: '' }, {}, null, undefined, 'fire-opened', 42]) {
    assert.equal(layer.notify(bad, T0), null);
  }
  // an explicit severity (or any other field) never rescues an unknown kind into a notice
  assert.equal(layer.notify({ kind: 'mystery', severity: 'critical', id: 'x', source: 's' }, T0), null);
  assert.equal(layer.notify({ severity: 'critical', id: 'y' }, T0), null);
  const s = layer.stats();
  assert.equal(s.unknown, 9);
  assert.equal(s.eventsIn, 9);
  assert.equal(s.noticesShown, 0);
  assert.equal(layer.list(T0).length, 0);
});

test('severityOf maps levels and kinds, and an explicit severity wins', () => {
  assert.equal(severityOf({ kind: 'fire-opened', level: 'RED' }), 'critical');
  assert.equal(severityOf({ kind: 'fire-opened', level: 'AMBER' }), 'warning');
  assert.equal(severityOf({ kind: 'fire-opened' }), 'warning');
  assert.equal(severityOf({ kind: 'fire-cleared', level: 'RED' }), 'success');
  assert.equal(severityOf({ kind: 'quest-landed' }), 'success');
  assert.equal(severityOf({ kind: 'region-changed' }), 'info');
  assert.equal(severityOf({ kind: 'ask-answered' }), 'info');
  assert.equal(severityOf({ kind: 'fire_opened', level: 'amber' }), 'warning');
  assert.equal(severityOf({ kind: 'region-changed', severity: 'critical' }), 'critical');
  assert.equal(severityOf({ kind: 'nope', severity: 'critical' }), null, 'an explicit severity never rescues an unknown kind');
  assert.equal(severityOf({ severity: 'critical' }), null, 'severity with no kind is still unknown');
  assert.equal(severityOf({ kind: 'nope' }), null);
  assert.equal(severityOf(null), null);
});

test('a repeat of the same event while visible dedupes: one notice, refreshed age and count', () => {
  const layer = createNotifications();
  layer.notify(fireOpened(), T0);
  const again = layer.notify(fireOpened(), T0 + 20_000);
  assert.equal(again.count, 2);
  assert.equal(again.bornAt, T0 + 20_000, 'age refreshes to the latest event');
  const [n] = layer.list(T0 + 20_000);
  assert.equal(n.ageMs, 0);
  assert.equal(layer.list(T0 + 20_000).length, 1);
  assert.equal(layer.stats().deduped, 1);
  assert.equal(layer.stats().noticesShown, 1);
  // refreshed expiry: still alive 29s after the repeat, gone 30s after it
  assert.equal(layer.list(T0 + 20_000 + 29_999).length, 1);
  assert.equal(layer.list(T0 + 20_000 + 30_000).length, 0);
});

test('different subjects stack, and the same subject under a different kind stacks too', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  layer.notify(fireOpened(), T0);
  layer.notify(fireOpened({ id: 'meter:beta', ref: 'beta' }), T0 + 1);
  layer.notify({ kind: 'fire-cleared', id: 'meter:alpha', ref: 'alpha', region: 'R1', source: 'vitals' }, T0 + 2);
  const seen = layer.list(T0 + 3).map((n) => n.id);
  assert.deepEqual(seen.sort(), ['fire-cleared:meter:alpha', 'fire-opened:meter:alpha', 'fire-opened:meter:beta']);
  assert.equal(layer.stats().deduped, 0);
});

test('the same event after expiry is a fresh notice, not a dedupe', () => {
  const layer = createNotifications();
  layer.notify(fireOpened(), T0);
  const fresh = layer.notify(fireOpened(), T0 + DEFAULT_TTL_MS); // exactly at expiry: old one is gone first
  assert.equal(fresh.count, 1);
  assert.equal(layer.stats().deduped, 0);
  assert.equal(layer.stats().expired, 1);
  assert.equal(layer.stats().noticesShown, 2);
});

test('visible notices never exceed the cap; overflow drops the lowest severity oldest first', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  assert.equal(MAX_NOTICES, 5);
  // two info (oldest), one success, then warnings, then a critical
  layer.notify({ kind: 'region-changed', id: 'r1', region: 'R1', source: 's' }, T0);
  layer.notify({ kind: 'region-changed', id: 'r2', region: 'R2', source: 's' }, T0 + 1);
  layer.notify({ kind: 'quest-landed', id: 'q1', ref: 'q1', region: 'R3', source: 's' }, T0 + 2); // success = rank 0, lowest of all
  layer.notify(fireOpened({ id: 'meter:w1', ref: 'w1', level: 'AMBER' }), T0 + 3);
  layer.notify(fireOpened({ id: 'meter:w2', ref: 'w2', level: 'AMBER' }), T0 + 4);
  assert.equal(layer.list(T0 + 4).length, 5);
  // a 6th notice arrives: the success (lowest severity) must drop, not the oldest info
  const crit = layer.notify(fireOpened({ id: 'meter:c1', ref: 'c1', level: 'RED' }), T0 + 5);
  assert.ok(crit);
  const ids = layer.list(T0 + 5).map((n) => n.id);
  assert.ok(!ids.includes('quest-landed:q1'), 'lowest severity (success q1) dropped first');
  assert.ok(ids.includes('region-changed:r1') && ids.includes('region-changed:r2'), 'older info notices survive a higher-severity rival');
  assert.equal(layer.stats().droppedOverflow, 1);
  // next overflow: among info r1/r2 (rank 1, the lowest left), the oldest (r1) drops
  layer.notify({ kind: 'ask-answered', id: 'a1', ref: 'a1', region: 'R4', source: 's' }, T0 + 6);
  const ids2 = layer.list(T0 + 6).map((n) => n.id);
  assert.ok(!ids2.includes('region-changed:r1'), 'oldest of the lowest severity drops next');
  assert.ok(ids2.includes('region-changed:r2'));
  assert.equal(layer.stats().droppedOverflow, 2);
  assert.equal(layer.list(T0 + 6).length, MAX_NOTICES);
});

test('a new notice that is itself the lowest severity oldest is dropped on arrival and counted', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  for (let i = 0; i < MAX_NOTICES; i += 1) {
    layer.notify(fireOpened({ id: `meter:r${i}`, ref: `r${i}`, level: 'RED' }), T0 + i);
  }
  const dropped = layer.notify({ kind: 'quest-landed', id: 'q9', ref: 'q9', region: 'R1', source: 's' }, T0 + 9);
  assert.equal(dropped, null, 'success arrival against a full stack of criticals is dropped');
  assert.equal(layer.list(T0 + 9).length, MAX_NOTICES);
  assert.equal(layer.stats().droppedOverflow, 1);
  assert.equal(layer.stats().noticesShown, MAX_NOTICES, 'a dropped-on-arrival notice was never shown');
});

test('the cap honours a smaller maxNotices and clamps a larger one at MAX_NOTICES', () => {
  const small = createNotifications({ maxNotices: 2, ttlMs: 600_000 });
  small.notify(fireOpened({ id: 'meter:a', ref: 'a' }), T0);
  small.notify(fireOpened({ id: 'meter:b', ref: 'b' }), T0 + 1);
  small.notify(fireOpened({ id: 'meter:c', ref: 'c', level: 'AMBER' }), T0 + 2);
  assert.equal(small.list(T0 + 2).length, 2);
  assert.equal(small.stats().droppedOverflow, 1);

  const clamped = createNotifications({ maxNotices: 99, ttlMs: 600_000 });
  for (let i = 0; i < 9; i += 1) clamped.notify(fireOpened({ id: `meter:z${i}`, ref: `z${i}` }), T0 + i);
  assert.equal(clamped.list(T0 + 9).length, MAX_NOTICES, 'an explicit larger max never raises the hard cap');
});

test('a zero cap shows nothing and counts every drop', () => {
  const layer = createNotifications({ maxNotices: 0 });
  assert.equal(layer.notify(fireOpened(), T0), null);
  assert.equal(layer.list(T0).length, 0);
  assert.equal(layer.stats().droppedOverflow, 1);
  assert.equal(layer.stats().noticesShown, 0);
});

test('bad layer options throw TypeError', () => {
  assert.throws(() => createNotifications({ maxNotices: -1 }), TypeError);
  assert.throws(() => createNotifications({ maxNotices: 1.5 }), TypeError);
  assert.throws(() => createNotifications({ maxNotices: NaN }), TypeError);
  assert.throws(() => createNotifications({ ttlMs: 0 }), TypeError);
  assert.throws(() => createNotifications({ ttlMs: -5 }), TypeError);
  assert.throws(() => createNotifications({ ttlMs: NaN }), TypeError);
});

test('expired notices leave on the next clock read with fake time, at the exact boundary', () => {
  const layer = createNotifications();
  layer.notify(fireOpened(), T0);
  assert.equal(layer.list(T0 + DEFAULT_TTL_MS - 1).length, 1, 'alive 1ms before the deadline');
  assert.equal(layer.list(T0 + DEFAULT_TTL_MS).length, 0, 'gone at the deadline');
  assert.equal(layer.stats().expired, 1);
  // independent expiry: a later notice outlives an earlier one
  const layer2 = createNotifications();
  layer2.notify(fireOpened({ id: 'meter:a', ref: 'a' }), T0);
  layer2.notify(fireOpened({ id: 'meter:b', ref: 'b' }), T0 + 20_000);
  const left = layer2.list(T0 + DEFAULT_TTL_MS);
  assert.deepEqual(left.map((n) => n.ref), ['b']);
});

test('expired notices also leave on the next event, without any read in between', () => {
  const layer = createNotifications();
  layer.notify(fireOpened(), T0);
  layer.notify({ kind: 'region-changed', region: 'R3', source: 's' }, T0 + DEFAULT_TTL_MS + 1);
  assert.deepEqual(layer.list(T0 + DEFAULT_TTL_MS + 1).map((n) => n.kind), ['region-changed']);
  assert.equal(layer.stats().expired, 1);
});

test('prune() is the explicit clock read and returns how many expired', () => {
  const layer = createNotifications();
  layer.notify(fireOpened(), T0);
  assert.equal(layer.prune(T0 + 1_000), 0);
  assert.equal(layer.prune(T0 + DEFAULT_TTL_MS), 1);
  assert.equal(layer.prune(T0 + DEFAULT_TTL_MS), 0, 'already gone: a second prune at the same time removes nothing');
});

test('the piece uses no timers and no audio API: expiry is event-driven only', () => {
  const src = readFileSync(new URL('../pieces/notifications/notifications.mjs', import.meta.url), 'utf8');
  assert.ok(!/setTimeout|setInterval|setImmediate|requestAnimationFrame/.test(src), 'no scheduling calls');
  assert.ok(!/\bAudio\b|AudioContext|webkitAudio/.test(src), 'no audio API');
});

test('ages never go negative when the clock reads backwards', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  layer.notify(fireOpened(), T0 + 5_000);
  const [n] = layer.list(T0);
  assert.equal(n.ageMs, 0);
  assert.equal(n.age, 'now');
  assert.equal(layer.list(T0).length, 1, 'a backwards read expires nothing');
});

test('event at may be ISO, epoch ms or a Date; the explicit now wins over it', () => {
  const layer = createNotifications();
  const byIso = layer.notify(fireOpened({ at: iso(T0) }), T0 + 10_000);
  assert.equal(byIso.bornAt, T0 + 10_000);
  const layer2 = createNotifications();
  const byEvent = layer2.notify({ ...fireOpened(), at: iso(T0) });
  assert.equal(byEvent.bornAt, T0, 'with no now argument the event time is the birth');
  const layer3 = createNotifications();
  assert.equal(layer3.notify(fireOpened(), new Date(T0)).bornAt, T0);
});

test('notifyMany returns the batch deltas and matches the stats movement', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  const summary = layer.notifyMany([
    fireOpened({ id: 'meter:a', ref: 'a' }),
    fireOpened({ id: 'meter:a', ref: 'a' }), // dedupe
    { kind: 'mystery' }, // unknown
    { kind: 'quest-landed', id: 'q1', ref: 'q1', region: 'R8', source: 's' },
  ], T0);
  assert.deepEqual(summary, { events: 4, shown: 2, deduped: 1, droppedOverflow: 0, unknown: 1, expired: 0 });
  const s = layer.stats();
  assert.equal(s.eventsIn, 4);
  assert.equal(s.noticesShown, 2);
  assert.equal(s.deduped, 1);
  assert.equal(s.unknown, 1);
  assert.equal(s.visible, 2);
});

test('dismiss removes one notice by id and frees its dedupe slot; clear empties but counters stay', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  layer.notify(fireOpened({ id: 'meter:a', ref: 'a' }), T0);
  assert.equal(layer.dismiss('fire-opened:meter:a', T0 + 1), true);
  assert.equal(layer.dismiss('fire-opened:meter:a', T0 + 1), false);
  assert.equal(layer.dismiss('nope', T0 + 1), false);
  const again = layer.notify(fireOpened({ id: 'meter:a', ref: 'a' }), T0 + 2);
  assert.equal(again.count, 1, 're-notified after dismiss is fresh, not a dedupe');
  assert.equal(layer.stats().deduped, 0);
  layer.notify(fireOpened({ id: 'meter:b', ref: 'b' }), T0 + 3);
  assert.equal(layer.clear(), 2);
  assert.equal(layer.list(T0 + 3).length, 0);
  assert.equal(layer.stats().eventsIn, 3, 'clear empties notices, never the counters');
  assert.equal(layer.stats().noticesShown, 3);
});

test('notify never mutates the event it reads, and returned notices are copies', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  const event = fireOpened();
  const before = structuredClone(event);
  const notice = layer.notify(event, T0);
  assert.deepEqual(event, before);
  notice.title = 'vandalised';
  notice.count = 99;
  const [stored] = layer.list(T0);
  assert.notEqual(stored.title, 'vandalised');
  assert.equal(stored.count, 1);
  stored.count = 42;
  assert.equal(layer.list(T0)[0].count, 1);
});

test('eventsFromFires derives opened and cleared from fire id sets, with snapshot sources', () => {
  const prev = [
    { id: 'meter:alpha', region: 'R1', source: 'meter', ref: 'alpha', level: 'RED', why: 'w' },
    { id: 'unit:old', region: 'R2', source: 'unit', ref: 'old', level: 'AMBER', why: 'stopped' },
  ];
  const next = [
    { id: 'meter:alpha', region: 'R1', source: 'meter', ref: 'alpha', level: 'RED', why: 'w' },
    { id: 'quest:q1', region: 'R8', source: 'quest', ref: 'q1', level: 'AMBER', why: 'blocked' },
  ];
  const events = eventsFromFires(prev, next, snap);
  assert.deepEqual(events.map((e) => `${e.kind}:${e.id}`), ['fire-opened:quest:q1', 'fire-cleared:unit:old']);
  assert.equal(events[0].level, 'AMBER');
  assert.equal(events[0].source.name, snap.sources.quests.name);
  assert.equal(events[0].source.at, snap.sources.quests.at);
  assert.equal(events[1].source.name, snap.sources.units.name);
  // without a snapshot the fire's own source kind names the source, time unknown
  const bare = eventsFromFires([], next).find((e) => e.id === 'quest:q1');
  assert.equal(bare.source.name, 'quest');
  assert.equal(bare.source.at, null);
  assert.deepEqual(eventsFromFires(null, null), []);
});

test('eventsFromSnapshotDiff from an empty prev opens every fire of the real snapshot, source named', () => {
  const events = eventsFromSnapshotDiff(null, snap);
  const fires = firesFrom(snap);
  const opened = events.filter((e) => e.kind === 'fire-opened');
  assert.equal(opened.length, fires.length);
  assert.equal(opened.length, 24);
  const collOf = { meter: 'meters', unit: 'units', machine: 'machines', quest: 'quests' };
  for (const f of fires) {
    const e = opened.find((x) => x.id === f.id);
    assert.ok(e, f.id);
    assert.equal(e.level, f.level, f.id);
    assert.equal(e.region, f.region, f.id);
    assert.equal(e.ref, f.ref, f.id);
    assert.equal(e.source.name, snap.sources[collOf[f.source]].name, f.id);
    assert.equal(e.at, snap.at, f.id);
  }
  assert.equal(events.filter((e) => e.kind === 'fire-cleared').length, 0);
  assert.equal(events.filter((e) => e.kind === 'quest-landed').length, 0);
  assert.equal(events.filter((e) => e.kind === 'region-changed').length, 0);
});

test('eventsFromSnapshotDiff derives cleared, landed and region-changed from a changed snapshot', () => {
  const next = structuredClone(snap);
  const red = next.meters.find((m) => m.level === 'RED');
  const blocked = next.meters.find((m) => m.level === 'GREEN');
  red.level = 'GREEN'; // its fire clears
  blocked.level = 'AMBER'; // a new fire opens
  const quest = next.quests[0];
  quest.status = 'done'; // landed
  const moved = next.quests[1];
  moved.region = moved.region === 'R1' ? 'R2' : 'R1'; // region changed
  const events = eventsFromSnapshotDiff(snap, next);
  const cleared = events.filter((e) => e.kind === 'fire-cleared');
  const opened = events.filter((e) => e.kind === 'fire-opened');
  const landed = events.filter((e) => e.kind === 'quest-landed');
  const movedEv = events.filter((e) => e.kind === 'region-changed');
  assert.deepEqual(cleared.map((e) => e.id), [`meter:${red.id}`]);
  assert.deepEqual(opened.map((e) => e.id), [`meter:${blocked.id}`]);
  assert.deepEqual(landed.map((e) => e.id), [quest.id]);
  assert.equal(landed[0].region, quest.region);
  assert.equal(landed[0].source.name, snap.sources.quests.name);
  assert.deepEqual(movedEv.map((e) => e.id), [`quests:${moved.id}`]);
  assert.equal(movedEv[0].region, moved.region);
  // A quest that merely disappears (open-rows snapshot) is NOT a landing: it may be void.
  const gone = structuredClone(snap);
  gone.quests = gone.quests.filter((q) => q.id !== snap.quests[0].id);
  assert.equal(eventsFromSnapshotDiff(snap, gone).filter((e) => e.kind === 'quest-landed').length, 0);
});

test('the real snapshot end to end: 24 fire-opened events into a fresh layer respect the cap', () => {
  const layer = createNotifications();
  const events = eventsFromSnapshotDiff(null, snap);
  layer.notifyMany(events, Date.parse(snap.at));
  const visible = layer.visible(Date.parse(snap.at));
  assert.equal(visible.length, MAX_NOTICES);
  for (const n of visible) {
    assert.equal(n.kind, 'fire-opened');
    assert.ok(n.source && n.source !== 'unknown', `${n.id} names its source`);
    assert.ok(n.sourceAt, `${n.id} names its source time`);
    assert.match(n.text, /\[src .+, .+ old\]/);
  }
  // RED fires (3 in the snapshot) outrank every AMBER under overflow
  assert.equal(visible.filter((n) => n.severity === 'critical').length, 3);
  const s = layer.stats(Date.parse(snap.at));
  assert.equal(s.eventsIn, 24);
  assert.equal(s.droppedOverflow, 24 - MAX_NOTICES);
  assert.equal(s.noticesShown, 24, 'each AMBER admission evicts the oldest AMBER, so every event was shown at some moment');
});

test('stats accounting identity holds over a mixed scripted stream', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  layer.notify(fireOpened({ id: 'meter:a', ref: 'a', level: 'RED' }), T0); // shown
  layer.notify(fireOpened({ id: 'meter:a', ref: 'a', level: 'RED' }), T0 + 1); // deduped
  layer.notify({ kind: 'nope' }, T0 + 2); // unknown
  layer.notify({ kind: 'quest-landed', id: 'q1', ref: 'q1', region: 'R1', source: 's' }, T0 + 3); // shown
  const s = layer.stats();
  assert.equal(s.eventsIn, 4);
  assert.equal(s.eventsIn, s.noticesShown + s.deduped + s.unknown + s.droppedOverflow - s.evicted);
});

test('a dedupe keeps the higher severity when a repeat escalates', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  layer.notify(fireOpened({ level: 'AMBER' }), T0);
  const escalated = layer.notify(fireOpened({ level: 'RED' }), T0 + 1_000);
  assert.equal(escalated.severity, 'critical');
  assert.equal(escalated.count, 2);
  const calmed = layer.notify(fireOpened({ level: 'AMBER' }), T0 + 2_000);
  assert.equal(calmed.severity, 'critical', 'a calmer repeat never downgrades the notice');
  assert.equal(layer.list(T0 + 2_000).length, 1);
});

test('stats(now) and dismiss(id, now) are clock reads that prune expired notices', () => {
  const layer = createNotifications();
  layer.notify(fireOpened({ id: 'meter:a', ref: 'a' }), T0);
  layer.notify(fireOpened({ id: 'meter:b', ref: 'b' }), T0 + 20_000);
  const s = layer.stats(T0 + DEFAULT_TTL_MS); // a expired at this read, b has 20 s left
  assert.equal(s.expired, 1);
  assert.equal(s.visible, 1);
  assert.equal(layer.dismiss('fire-opened:meter:b', T0 + DEFAULT_TTL_MS + 20_000), false, 'b expired at the dismiss read');
  assert.equal(layer.stats().expired, 2);
});

test('list order is most recently born or refreshed first', () => {
  const layer = createNotifications({ ttlMs: 600_000 });
  layer.notify(fireOpened({ id: 'meter:a', ref: 'a' }), T0);
  layer.notify(fireOpened({ id: 'meter:b', ref: 'b' }), T0 + 1);
  assert.deepEqual(layer.list(T0 + 2).map((n) => n.ref), ['b', 'a']);
  layer.notify(fireOpened({ id: 'meter:a', ref: 'a' }), T0 + 3); // refresh a to the top
  assert.deepEqual(layer.list(T0 + 3).map((n) => n.ref), ['a', 'b']);
});
