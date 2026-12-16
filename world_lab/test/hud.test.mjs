import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, renameSync, existsSync } from 'node:fs';
import { ageLabel, compact, sourceOf, meterLine, machineLine, questLine } from '../pieces/hud/format.js';
import { REGION_IDS, firesFrom } from '../src/feed/contract.js';
import { loadHudComponent, renderHudRegion } from '../pieces/hud/server.mjs';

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

// ---------- 7. Hud.svelte: compiles runes-mode, server, with no warnings ----------
// The component is compiled with svelte/compiler (generate:'server', css:'injected' so the panel
// styles land in render().head) and rendered with svelte/server render() — see pieces/hud/server.mjs.
// Ages at NOW: units '2m' (19:31:27Z), meters '50m' (18:43:52Z), quests 'now' (19:34:26Z), machines '4d'.

function decodeEntities(s) {
  return s.replaceAll('&lt;', '<').replaceAll('&gt;', '>').replaceAll('&quot;', '"')
    .replaceAll('&#39;', "'").replaceAll('&amp;', '&');
}
// Visible text of the block elements the panel uses (li / p / h2 / h3): one entry per line of the panel.
function blockTexts(body) {
  const out = [];
  const re = /<(li|p|h2|h3)\b[^>]*>([\s\S]*?)<\/\1>/g;
  let m;
  while ((m = re.exec(body)) !== null) {
    const text = decodeEntities(m[2].replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ').trim();
    if (text) out.push(text);
  }
  return out;
}
const countAttr = (body, attr) => (body.match(new RegExp(`${attr}="`, 'g')) ?? []).length;

test('Hud.svelte compiles with no warnings in runes mode', async () => {
  const loaded = await loadHudComponent();
  assert.deepEqual(loaded.warnings.map((w) => w.code), [], loaded.warnings.map((w) => w.message).join('\n'));
  assert.equal(loaded.runes, true, 'component must use runes ($props/$derived)');
  assert.equal(typeof loaded.component, 'function');
});

test('every region HTML names every number with its source and age', async () => {
  for (const regionId of REGION_IDS) {
    const { body } = await renderHudRegion(snap, regionId, NOW);
    const blocks = blockTexts(body);
    // DONE WHEN 1: every digit-bearing line of the panel carries its [src <name>, <age> old] tail.
    for (const line of blocks) {
      if (/\d/.test(line)) {
        assert.ok(line.includes('[src ') && line.includes(' old]'), `${regionId}: number without source/age: ${line}`);
      }
    }
    // All four contributing collections are named with their ages, whatever the region holds.
    for (const tail of ['[src agent table, 2m old]', '[src vitals, 50m old]', '[src machines feed, 4d old]', '[src board (open rows), now old]']) {
      assert.ok(body.includes(tail), `${regionId}: missing ${tail}`);
    }
    // Region identity and per-collection line counts match the snapshot tallies exactly.
    const region = snap.regions.find((r) => r.id === regionId);
    assert.ok(body.includes(region.name), `${regionId}: region name missing`);
    assert.equal(countAttr(body, 'data-unit'), snap.units.filter((u) => u.region === regionId).length, `${regionId} units`);
    assert.equal(countAttr(body, 'data-meter'), snap.meters.filter((m) => m.region === regionId).length, `${regionId} meters`);
    assert.equal(countAttr(body, 'data-quest'), snap.quests.filter((q) => q.region === regionId).length, `${regionId} quests`);
    assert.equal(countAttr(body, 'data-fire'), firesFrom(snap).filter((f) => f.region === regionId).length, `${regionId} fires`);
  }
});

test('hand tallies: R4 has 20 units / 11 meters / 3 quests / 8 fires; R6 has 50 units; R8 has 51 quests', async () => {
  const r4 = blockTexts((await renderHudRegion(snap, 'R4', NOW)).body);
  assert.ok(r4.some((l) => l.startsWith('Units 20 ')), 'R4 units stat');
  assert.ok(r4.some((l) => l.startsWith('Meters 11 ')), 'R4 meters stat');
  assert.ok(r4.some((l) => l.startsWith('Quests 3 ')), 'R4 quests stat');
  assert.ok(r4.some((l) => l.startsWith('Fires 8 ')), 'R4 fires stat');
  const r6 = blockTexts((await renderHudRegion(snap, 'R6', NOW)).body);
  assert.ok(r6.some((l) => l.startsWith('Units 50 ')), 'R6 units stat');
  const r8 = blockTexts((await renderHudRegion(snap, 'R8', NOW)).body);
  assert.ok(r8.some((l) => l.startsWith('Quests 51 ')), 'R8 quests stat');
  assert.ok(r8.some((l) => l.startsWith('Quests sitting (todo) 32 ')), 'R8 sitting-todo quests');
});

test('unit lines show alive, model, rating and power (full / not full / unknown)', async () => {
  const r4 = blockTexts((await renderHudRegion(snap, 'R4', NOW)).body);
  const altair = r4.find((l) => l.startsWith('altair '));
  assert.ok(altair.includes('working'), altair);
  assert.ok(altair.includes('muse-ember-1.1'), altair);
  assert.ok(altair.includes('rating 8'), altair);
  assert.ok(altair.includes('not full power'), altair);
  assert.ok(altair.includes('[src agent table, 2m old]'), altair);
  const nous1 = r4.find((l) => l.startsWith('nous1 '));
  assert.ok(nous1.includes('full power') && !nous1.includes('not full power'), nous1);
  const r6 = blockTexts((await renderHudRegion(snap, 'R6', NOW)).body);
  const git1 = r6.find((l) => l.startsWith('git1 '));
  assert.ok(git1.includes('waiting'), git1);
  assert.ok(git1.includes('rating -'), git1);
  assert.ok(git1.includes('power unknown'), git1);
});

test('a region with no fires shows none: R5, R6, R9 render zero fire lines, no placeholder', async () => {
  for (const regionId of ['R5', 'R6', 'R9']) {
    assert.equal(firesFrom(snap).filter((f) => f.region === regionId).length, 0, `${regionId} premise`);
    const { body } = await renderHudRegion(snap, regionId, NOW);
    assert.equal(countAttr(body, 'data-fire'), 0, `${regionId} fire lines`);
    assert.ok(!/no fires/i.test(body), `${regionId}: placeholder fire text`);
    assert.ok(blockTexts(body).some((l) => l.startsWith('Fires 0 ')), `${regionId} fires stat`);
  }
  // And a fire appears the moment the data burns: synthetic RED meter in R5 -> one fire line.
  const copy = JSON.parse(JSON.stringify(snap));
  copy.meters.find((m) => m.region === 'R5').level = 'RED';
  const { body } = await renderHudRegion(copy, 'R5', NOW);
  assert.equal(countAttr(body, 'data-fire'), 1, 'synthetic R5 fire');
  assert.ok(blockTexts(body).some((l) => l.startsWith('Fires 1 ')), 'synthetic fires stat');
});

test('quest lines carry status, difficulty, assignee, title and record age with the quests source', async () => {
  const { body } = await renderHudRegion(snap, 'R8', NOW);
  const blocks = blockTexts(body);
  const line = blocks.find((l) => l.includes('t_26121503561653aaad') || l.includes('polaris'));
  assert.ok(line, 'R8 quest line present');
  assert.ok(line.includes('[age 15.6h]'), line);
  assert.ok(line.includes('[src board (open rows), now old]'), line);
  // Sitting: todo quests are the sitting quests; waiting units are the sitting units. Both labelled as such.
  assert.ok(blocks.some((l) => l.startsWith('Quests sitting (todo) ')), 'quest sitting stat');
  assert.ok(blocks.some((l) => l.startsWith('Sitting (waiting) ')), 'unit sitting stat');
});

test('meter and machine lines reuse the text layer tails; R7 shows its machines', async () => {
  const r1 = blockTexts((await renderHudRegion(snap, 'R1', NOW)).body);
  assert.ok(r1.some((l) => l === 'Card parity 64 RED [src vitals, 50m old]'), 'R1 card_parity line');
  const r7 = await renderHudRegion(snap, 'R7', NOW);
  const r7blocks = blockTexts(r7.body);
  assert.ok(r7blocks.some((l) => l.includes('laptop cpu 86.7%') && l.includes('[src machines feed, 4d old]')), 'R7 laptop line');
  assert.equal(countAttr(r7.body, 'data-machine'), 5, 'R7 machine lines');
  assert.ok(r7blocks.some((l) => l.startsWith('Machines 5 ')), 'R7 machines stat');
});

test('panel styles render in head (injected css), scrollable lists fit a wide screen', async () => {
  const { head } = await renderHudRegion(snap, 'R4', NOW);
  assert.ok(head.includes('<style'), 'head carries the panel style');
  assert.ok(head.includes('.hud'), 'panel class styled');
  assert.ok(head.includes('overflow'), 'lists scroll inside the panel');
});

test('every stat chip value equals its snapshot tally, tailed by its own collection', async () => {
  const unitsOf = (id) => snap.units.filter((u) => u.region === id);
  const questsOf = (id) => snap.quests.filter((q) => q.region === id);
  const metersOf = (id) => snap.meters.filter((m) => m.region === id);
  for (const regionId of REGION_IDS) {
    const blocks = blockTexts((await renderHudRegion(snap, regionId, NOW)).body);
    const has = (prefix, tail) => blocks.some((l) => l.startsWith(prefix) && l.includes(tail));
    const uTail = '[src agent table, 2m old]';
    const qTail = '[src board (open rows), now old]';
    const mTail = '[src vitals, 50m old]';
    const mcTail = '[src machines feed, 4d old]';
    const units = unitsOf(regionId); const quests = questsOf(regionId); const meters = metersOf(regionId);
    assert.ok(has('Units ', uTail) && blocks.some((l) => l.startsWith(`Units ${units.length} `)), `${regionId} units chip`);
    assert.ok(blocks.some((l) => l === `Working ${units.filter((u) => u.alive === 'working').length} ${uTail}`), `${regionId} working chip`);
    assert.ok(blocks.some((l) => l === `Sitting (waiting) ${units.filter((u) => u.alive === 'waiting').length} ${uTail}`), `${regionId} waiting chip`);
    assert.ok(blocks.some((l) => l === `Stopped ${units.filter((u) => u.alive === 'stopped').length} ${uTail}`), `${regionId} stopped chip`);
    assert.ok(blocks.some((l) => l === `Quests ${quests.length} ${qTail}`), `${regionId} quests chip`);
    for (const status of ['todo', 'claimed', 'blocked', 'done', 'void']) {
      const label = status === 'todo' ? 'Quests sitting (todo)' : `Quests ${status}`;
      const n = quests.filter((q) => q.status === status).length;
      assert.ok(blocks.some((l) => l === `${label} ${n} ${qTail}`), `${regionId} quests ${status} chip`);
    }
    assert.ok(blocks.some((l) => l === `Meters ${meters.length} ${mTail}`), `${regionId} meters chip`);
    for (const level of ['RED', 'AMBER', 'GREEN']) {
      const n = meters.filter((m) => m.level === level).length;
      assert.ok(blocks.some((l) => l === `Meters ${level} ${n} ${mTail}`), `${regionId} meters ${level} chip`);
    }
    const nMachines = snap.machines.filter((m) => m.region === regionId).length;
    assert.ok(blocks.some((l) => l === `Machines ${nMachines} ${mcTail}`), `${regionId} machines chip`);
  }
});

test('each line kind carries its own collection tail (units/meters/quests/machines/fires)', async () => {
  const fireTail = { meter: '[src vitals, 50m old]', unit: '[src agent table, 2m old]', machine: '[src machines feed, 4d old]', quest: '[src board (open rows), now old]' };
  for (const regionId of REGION_IDS) {
    const { body } = await renderHudRegion(snap, regionId, NOW);
    const segment = (attr, id) => {
      const m = body.match(new RegExp(`<li data-${attr}="${id}"[\\s\\S]*?</li>`));
      assert.ok(m, `${regionId} ${attr} ${id} line`);
      return decodeEntities(m[0].replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ');
    };
    for (const u of snap.units.filter((x) => x.region === regionId)) {
      assert.ok(segment('unit', u.id).includes('[src agent table, 2m old]'), `${regionId} unit ${u.id} tail`);
    }
    for (const m of snap.meters.filter((x) => x.region === regionId)) {
      assert.ok(segment('meter', m.id).includes('[src vitals, 50m old]'), `${regionId} meter ${m.id} tail`);
    }
    for (const q of snap.quests.filter((x) => x.region === regionId)) {
      assert.ok(segment('quest', q.id).includes('[src board (open rows), now old]'), `${regionId} quest ${q.id} tail`);
    }
    for (const mc of snap.machines.filter((x) => x.region === regionId)) {
      assert.ok(segment('machine', mc.id).includes('[src machines feed, 4d old]'), `${regionId} machine ${mc.id} tail`);
    }
    for (const f of firesFrom(snap).filter((x) => x.region === regionId)) {
      assert.ok(segment('fire', f.id).includes(fireTail[f.source]), `${regionId} fire ${f.id} (${f.source}) tail`);
    }
  }
});

test('a blocked quest in a quiet region becomes a quest fire with the quests tail', async () => {
  const copy = JSON.parse(JSON.stringify(snap));
  const q = copy.quests.find((x) => x.region === 'R9');
  q.status = 'blocked';
  const { body } = await renderHudRegion(copy, 'R9', NOW);
  assert.equal(countAttr(body, 'data-fire'), 1, 'synthetic quest fire');
  const line = blockTexts(body).find((l) => l.includes('AMBER') && l.includes(q.id.slice(0, 12)));
  assert.ok(line, 'quest fire line present');
  assert.ok(line.includes('[src board (open rows), now old]'), line);
});

test('panel source uses no CSS framework and caps the panel width for the admin screen', async () => {
  const src = readFileSync(new URL('../pieces/hud/Hud.svelte', import.meta.url), 'utf8');
  assert.ok(!/tailwind|bootstrap|bulma|foundation|@apply/i.test(src), 'no CSS framework in the component');
  const { head } = await renderHudRegion(snap, 'R1', NOW);
  assert.ok(head.includes('max-width:1680px'), 'panel width capped under the 1707px screen');
});

test('rendering an unknown region refuses (RangeError), naming the id', async () => {
  await assert.rejects(() => renderHudRegion(snap, 'R99', NOW), (err) => {
    assert.ok(err instanceof RangeError, String(err));
    assert.ok(err.message.includes('R99'), err.message);
    return true;
  });
});
