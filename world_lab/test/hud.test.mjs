import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { ageLabel, compact, sourceOf, meterLine, machineLine, questLine } from '../pieces/hud/format.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// Fixed "now" so every expected string below is hand-written and stable,
// whatever the wall clock is when the test runs. Delta from each source:
//   meters   sources.meters.at   2026-12-15T18:43:52Z  -> 50m34s before now  => '50m'
//   machines sources.machines.at 2026-12-10T22:09:52Z  -> 4d 21h24m34s       => '4d'
//   quests   sources.quests.at   2026-12-15T19:34:26Z  -> now itself        => 'now'
const NOW = '2026-12-15T19:34:26Z';

// ---------- 1. ageLabel: the brief's table + garbage + future ----------
test('ageLabel: largest whole unit, never rounds up; now / unknown edges', () => {
  const cases = [
    // [iso, now, expected]
    ['2026-12-15T19:34:26Z', NOW, 'now'],        // identical (0 s)
    ['2026-12-15T19:34:25Z', NOW, '1s'],         // exactly 1 s (never rounds up to a bigger unit)
    ['2026-12-15T19:34:14Z', NOW, '12s'],
    ['2026-12-15T19:34:15Z', NOW, '11s'],
    ['2026-12-15T19:33:26Z', NOW, '1m'],         // exactly 60 s
    ['2026-12-15T19:33:27Z', NOW, '59s'],        // 59 s stays seconds
    ['2026-12-15T19:29:26Z', NOW, '5m'],
    ['2026-12-15T18:34:26Z', NOW, '1h'],         // exactly 60 m
    ['2026-12-15T16:34:26Z', NOW, '3h'],
    ['2026-12-15T18:35:26Z', NOW, '59m'],        // 59 m stays minutes
    ['2026-12-13T19:34:26Z', NOW, '2d'],
    ['2026-12-14T19:34:26Z', NOW, '1d'],         // exactly 24 h
    ['2026-12-15T20:34:26Z', NOW, 'now'],        // future (clock skew)
    ['', NOW, 'unknown'],
    [null, NOW, 'unknown'],
    [undefined, NOW, 'unknown'],
    ['not-a-date', NOW, 'unknown'],
    ['2026-13-40T99:99:99Z', NOW, 'unknown'],
  ];
  for (const [iso, now, want] of cases) {
    assert.equal(ageLabel(iso, now), want, `ageLabel(${JSON.stringify(iso)})`);
  }
  // 119 s is '1m', never '2m' (floor, not round): 19:32:27Z is 119 s before NOW.
  assert.equal(ageLabel('2026-12-15T19:32:27Z', NOW), '1m');
  // A bad reference clock yields 'unknown', never an invented age.
  assert.equal(ageLabel('2026-12-15T19:34:26Z', 'garbage'), 'unknown');
});

// ---------- 2. compact: the brief's table + null / NaN / negative ----------
test('compact: k/M table, nullish and NaN to -, sign kept', () => {
  assert.equal(compact(950), '950');
  assert.equal(compact(1200), '1.2k');
  assert.equal(compact(15300), '15k');
  assert.equal(compact(2400000), '2.4M');
  assert.equal(compact(null), '-');
  assert.equal(compact(undefined), '-');
  assert.equal(compact(NaN), '-');
  assert.equal(compact(-1200), '-1.2k');
  assert.equal(compact(-950), '-950');
  assert.equal(compact(0), '0');
  assert.equal(compact(64), '64');
});

// ---------- sourceOf: collection keys as the real data has them ----------
test('sourceOf resolves the collection that fed the record; unknown stays unknown', () => {
  assert.deepEqual(sourceOf(snap, 'meters'), { name: 'vitals', at: '2026-12-15T18:43:52Z' });
  assert.deepEqual(sourceOf(snap, 'machines'), { name: 'machines feed', at: '2026-12-10T22:09:52Z' });
  assert.deepEqual(sourceOf(snap, 'quests'), { name: 'board (open rows)', at: '2026-12-15T19:34:26Z' });
  // Region record form: R7's key is 'machines', which is also a collection key.
  const r7 = snap.regions.find((r) => r.id === 'R7');
  assert.deepEqual(sourceOf(snap, r7), { name: 'machines feed', at: '2026-12-10T22:09:52Z' });
  // No per-region source is named for other regions: 'unknown', never invented.
  const r1 = snap.regions.find((r) => r.id === 'R1');
  assert.deepEqual(sourceOf(snap, r1), { name: 'unknown', at: null });
  assert.deepEqual(sourceOf(snap, 'no-such-collection'), { name: 'unknown', at: null });
  assert.deepEqual(sourceOf({}, 'meters'), { name: 'unknown', at: null });
});

// ---------- 3. meterLine: three real meters, one per level, exact strings ----------
test('meterLine: RED / AMBER / GREEN real meters, exact hand-written strings', () => {
  // card_parity: id -> 'Card parity', value 64, RED; src vitals at 18:43:52Z, 50m34s old.
  assert.equal(
    meterLine(snap, 'card_parity', NOW),
    'Card parity  64  RED  [src vitals, 50m old]',
  );
  // laptop_load: id -> 'Laptop load', value 927 (< 1000, so '927'), AMBER.
  assert.equal(
    meterLine(snap, 'laptop_load', NOW),
    'Laptop load  927  AMBER  [src vitals, 50m old]',
  );
  // run_gate: id -> 'Run gate', value 943, GREEN.
  assert.equal(
    meterLine(snap, 'run_gate', NOW),
    'Run gate  943  GREEN  [src vitals, 50m old]',
  );
  // A null-valued meter still names its level and source; value prints '-'.
  assert.equal(
    meterLine(snap, 'broadcast', NOW),
    'Broadcast  -  AMBER  [src vitals, 50m old]',
  );
});

// ---------- 4. machineLine: real machine + a nulled copy ----------
test('machineLine: real machine exact; a nulled reading prints - (snapshot untouched)', () => {
  // laptop: cpu 86.7, ram 9.2/31.7 GB, disk 175.3 GB free; src machines feed, 4d old.
  assert.equal(
    machineLine(snap, 'laptop', NOW),
    'laptop  cpu 86.7%  ram 9.2/31.7 GB  disk 175.3 GB free  [src machines feed, 4d old]',
  );
  // desktop: cpu 86.8, ram 17/34.2 GB (17.0 trims to '17'), disk 129.4 GB free.
  assert.equal(
    machineLine(snap, 'desktop', NOW),
    'desktop  cpu 86.8%  ram 17/34.2 GB  disk 129.4 GB free  [src machines feed, 4d old]',
  );
  // phones_4 already carries disk_free_gb null in the real snapshot: '-' for disk.
  assert.equal(
    machineLine(snap, 'phones_4', NOW),
    'phones_4  cpu 12.9%  ram 4.7/10.8 GB  disk -  [src machines feed, 4d old]',
  );
  // Copy a real machine and null one field; the snapshot itself must not change.
  const copy = JSON.parse(JSON.stringify(snap));
  copy.machines.find((m) => m.id === 'laptop').cpu_pct = null;
  assert.equal(
    machineLine(copy, 'laptop', NOW),
    'laptop  cpu -  ram 9.2/31.7 GB  disk 175.3 GB free  [src machines feed, 4d old]',
  );
  assert.equal(snap.machines.find((m) => m.id === 'laptop').cpu_pct, 86.7, 'snapshot mutated');
  // Every reading null (runners_5 in the real snapshot): all '-', never 0.
  assert.equal(
    machineLine(snap, 'runners_5', NOW),
    'runners_5  cpu -  ram -  disk -  [src machines feed, 4d old]',
  );
});

// ---------- 5. questLine: real quests, >60-char cut, empty assignee ----------
test('questLine: real quests exact; long title cut at 60 + …; empty assignee to -', () => {
  // Short title (51 chars), claimed, assignee present, d2, 6.2h.
  assert.equal(
    questLine(snap, 't_261215132401e8c294', NOW),
    'claimed  d2  engine_helper  [D2] AUDIT-FIX tools/engine_tab_feed.py: 1 findings  [age 6.2h]',
  );
  // Long title (110 chars): first 60 chars + trailing ellipsis. Hand-counted:
  // '[D2] AUDIT-FIX-FOLLOWUP F2 born-this-bar guards missing on c' is 60 chars.
  const longLine = questLine(snap, 't_261215141939c7d06a', NOW);
  assert.equal(
    longLine,
    'claimed  d2  lyra  [D2] AUDIT-FIX-FOLLOWUP F2 born-this-bar guards missing on c…  [age 5.2h]',
  );
  assert.ok(longLine.includes('…  [age'), 'ellipsis present before the age tail');
  // Empty assignee prints '-'; status/difficulty/age from the record.
  assert.equal(
    questLine(snap, 't_26121515181729a346', NOW),
    'todo  d2  -  [D2] AUDIT-FIX tools/land.py: 1 findings  [age 4.3h]',
  );
  // A 63-char title is also cut: first 60 chars + ellipsis (hand-counted slice).
  assert.equal(
    questLine(snap, 't_26121503561653aaad', NOW),
    'claimed  d2  polaris  [D2] AUDIT-FIX engines/bull4life_backtest_alt_v1.py: 6 findi…  [age 15.6h]',
  );
});

// ---------- 6. Unknown ids throw RangeError ----------
test('unknown meter / machine / quest id throws RangeError', () => {
  assert.throws(() => meterLine(snap, 'no_such_meter', NOW), RangeError);
  assert.throws(() => machineLine(snap, 'no_such_machine', NOW), RangeError);
  assert.throws(() => questLine(snap, 'no_such_quest', NOW), RangeError);
});
