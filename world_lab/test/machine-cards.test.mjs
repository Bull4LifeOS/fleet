// Tests for piece machine-cards (world_lab/pieces/machine-cards/machine-cards.mjs): one pure
// view-model card per machine from the contract machines shape, every field carrying source+age,
// missing fields reading 'no reader yet' and counted, unparseable readings counted as gaps (never 0),
// and a one-machine delta changing only that machine's card (others byte-identical).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import {
  NO_READER_YET, MACHINE_FIELDS, NUMERIC_FIELDS, STRING_FIELDS,
  provenanceOf, machineField, machineCard, buildCards, createMachineCards, renderCards,
} from '../pieces/machine-cards/machine-cards.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const EXPECTED_FIELDS = ['id', 'region', 'kind', 'state', 'cpu_pct', 'ram_free_gb', 'ram_total_gb', 'disk_free_gb', 'gpu_pct', 'why'];

function machine(id, over = {}) {
  return {
    id, region: 'R7', kind: 'box', state: 'GREEN', cpu_pct: 60, ram_free_gb: 5,
    ram_total_gb: 10, disk_free_gb: 50, gpu_pct: 30, why: 'ok', ...over,
  };
}
function fakeSnap(machines, over = {}) {
  return {
    schema: 'b4l-world/1', at: '2026-12-16T12:00:00Z',
    sources: { machines: { name: 'machines feed', at: '2026-12-16T11:00:00Z' } },
    regions: snap.regions, units: [], jobs: [], meters: [], quests: [], machines, ...over,
  };
}
const field = (card, name) => card.fields.find((f) => f.name === name);
const AGE_SNAP = (Date.parse(snap.at) - Date.parse(snap.sources.machines.at)) / 1000;

test('exactly one card per machine, every field with source and age, region mapped', () => {
  assert.equal(NO_READER_YET, 'no reader yet', 'the gap words are pinned literally, not via the constant');
  assert.deepEqual([...MACHINE_FIELDS], EXPECTED_FIELDS, 'the card fields are exactly the contract Machine shape, no invented fields');
  assert.deepEqual([...NUMERIC_FIELDS], ['cpu_pct', 'ram_free_gb', 'ram_total_gb', 'disk_free_gb', 'gpu_pct']);
  assert.deepEqual([...STRING_FIELDS], ['id', 'region', 'kind', 'state', 'why']);
  assert.ok(Object.isFrozen(MACHINE_FIELDS));

  const built = buildCards(snap);
  assert.equal(built.machines_carded, 5);
  assert.equal(built.machines_carded, snap.machines.length, 'no machine dropped');
  assert.equal(built.fields_per_card, 10);
  assert.deepEqual(built.field_names, EXPECTED_FIELDS);
  assert.deepEqual(built.cards.map((c) => c.id), snap.machines.map((m) => m.id), 'one card per machine, snapshot order, id as carried');

  for (const [i, m] of snap.machines.entries()) {
    const card = built.cards[i];
    assert.equal(card.fields.length, 10, `${m.id}: 10 fields`);
    assert.deepEqual(card.fields.map((f) => f.name), EXPECTED_FIELDS);
    assert.equal(card.region, 'R7');
    assert.equal(card.region_name, 'The machines', 'R7 maps to its contract name');
    assert.equal(card.source, 'machines feed');
    assert.equal(card.at, snap.sources.machines.at);
    assert.equal(card.age_s, AGE_SNAP, 'age = snapshot.at - sources.machines.at');
    for (const f of card.fields) {
      assert.equal(f.source, 'machines feed', `${m.id}.${f.name} carries its source`);
      assert.equal(f.at, snap.sources.machines.at);
      assert.equal(f.age_s, AGE_SNAP);
      if (f.status === 'present') {
        assert.deepEqual(f.value, m[f.name], `${m.id}.${f.name} carried exactly as present`);
        assert.equal(f.display, String(m[f.name]));
      }
    }
  }
});

test('missing and null fields read no reader yet, counted per card and in total (real snapshot total 8)', () => {
  const built = buildCards(snap);
  // Independent recount: null-or-absent cells in the fixture, per the contract's number|null shape.
  let wantTotal = 0;
  const wantPerCard = snap.machines.map((m) => {
    const n = EXPECTED_FIELDS.filter((f) => m[f] === null || m[f] === undefined).length;
    wantTotal += n;
    return n;
  });
  assert.equal(wantTotal, 8, 'fixture sanity: 1 (box gpu) + 2 (phones disk/gpu) + 5 (runners telemetry)');
  assert.equal(built.no_reader_total, wantTotal);
  assert.equal(built.unparseable_total, 0, 'null is a valid not-reported reading, not junk');
  built.cards.forEach((card, i) => {
    assert.equal(card.no_reader_count, wantPerCard[i], `${card.id}: per-card count`);
    assert.equal(card.missing.length, wantPerCard[i]);
    assert.equal(card.unparseable_count, 0);
  });
  const byId = Object.fromEntries(built.cards.map((c) => [c.id, c]));
  assert.deepEqual(byId.box.missing, ['gpu_pct']);
  assert.deepEqual(byId.phones_4.missing, ['disk_free_gb', 'gpu_pct']);
  assert.deepEqual(byId.runners_5.missing, ['cpu_pct', 'ram_free_gb', 'ram_total_gb', 'disk_free_gb', 'gpu_pct']);
  for (const card of built.cards) {
    for (const f of card.fields) {
      if (f.status === 'present') continue;
      assert.equal(f.display, NO_READER_YET, `${card.id}.${f.name} reads exactly '${NO_READER_YET}'`);
      assert.equal(f.value, null, `${card.id}.${f.name}: a gap carries no value, never 0`);
    }
  }
  // A machine record that simply lacks keys (the feed-client minimal shape) counts each absent key.
  const sparse = machineCard({ id: 'sparse', region: 'R7', state: 'GREEN', cpu_pct: 10, ram_free_gb: 1, gpu_pct: 2 }, provenanceOf(snap));
  assert.deepEqual(sparse.missing, ['kind', 'ram_total_gb', 'disk_free_gb', 'why']);
  assert.equal(sparse.no_reader_count, 4);
  assert.equal(field(sparse, 'kind').reason, 'missing');
  assert.equal(field(sparse, 'kind').display, NO_READER_YET);
  // A null machine entry still gets its card, every field a gap.
  const ghost = machineCard(null, provenanceOf(snap));
  assert.equal(ghost.id, null);
  assert.equal(ghost.no_reader_count, 10);
  assert.equal(buildCards(fakeSnap([null, machine('real')])).machines_carded, 2, 'even a null entry is carded, never dropped');
});

test('bench counts reconcile with the snapshot fixture exactly', () => {
  const built = buildCards(snap);
  assert.equal(built.machines_carded, snap.machines.length);
  assert.equal(built.cards.length, snap.machines.length);
  assert.equal(new Set(built.cards.map((c) => c.id)).size, snap.machines.length, 'ids unique in the fixture, one card each');
  const cells = built.cards.flatMap((c) => c.fields);
  assert.equal(cells.length, built.machines_carded * built.fields_per_card, '50 cells: 5 machines x 10 fields');
  assert.equal(cells.filter((f) => f.status !== 'present').length, built.no_reader_total, 'total is the sum over cards');
  assert.equal(built.cards.reduce((a, c) => a + c.no_reader_count, 0), built.no_reader_total, 'per-card counts add to the total');
  assert.equal(built.snapshot_at, snap.at);
  assert.equal(built.source, snap.sources.machines.name);
  // Empty and missing-machine snapshots card nothing and claim nothing.
  assert.deepEqual(buildCards(fakeSnap([])).machines_carded, 0);
  assert.equal(buildCards(fakeSnap([])).no_reader_total, 0);
  assert.equal(buildCards({}).machines_carded, 0);
  assert.equal(buildCards(null).no_reader_total, 0);
});

test('a one-machine delta changes only that card, other cards byte-identical', () => {
  const store = createMachineCards(snap);
  const before = store.cards().map((c) => JSON.stringify(c));
  const changed = store.applyDelta({
    schema: 'b4l-world/1', at: '2026-12-16T12:00:00Z', seq: 1,
    ops: [{ op: 'upsert', coll: 'machines', id: 'laptop', value: { cpu_pct: 5 } }],
  });
  assert.deepEqual(changed, ['laptop'], 'exactly the delta machine is reported');
  const after = store.cards().map((c) => JSON.stringify(c));
  assert.equal(after.length, before.length);
  store.cards().forEach((card, i) => {
    if (card.id === 'laptop') {
      assert.notEqual(after[i], before[i], 'the touched card changed');
      assert.equal(field(card, 'cpu_pct').value, 5);
      assert.equal(field(card, 'cpu_pct').display, '5');
      assert.equal(field(card, 'gpu_pct').value, 16.4, 'merge keeps untouched fields exactly');
    } else {
      assert.equal(after[i], before[i], `${card.id}: byte-identical after a one-machine delta`);
    }
  });
  // Same-value upsert and unknown remove are no-ops: nothing reported, everything identical.
  assert.deepEqual(store.applyDelta({ ops: [{ op: 'upsert', coll: 'machines', id: 'laptop', value: { cpu_pct: 5 } }] }), []);
  assert.deepEqual(store.applyDelta({ ops: [{ op: 'remove', coll: 'machines', id: 'nope' }] }), []);
  // Another collection's op is not this piece's business.
  assert.deepEqual(store.applyDelta({ ops: [{ op: 'upsert', coll: 'units', id: 'laptop', value: { cpu_pct: 99 } }] }), []);
  assert.equal(field(store.card('laptop'), 'cpu_pct').value, 5);
  // Add then remove a machine through deltas.
  assert.deepEqual(store.applyDelta([{ op: 'upsert', coll: 'machines', id: 'extra', value: machine('extra', { cpu_pct: null }) }]), ['extra']);
  assert.equal(store.machineCount, 6);
  assert.equal(store.totals().no_reader_total, built8PlusExtra());
  function built8PlusExtra() { return buildCards(snap).no_reader_total + 1; }
  assert.deepEqual(store.applyDelta({ ops: [{ op: 'remove', coll: 'machines', id: 'extra' }] }), ['extra']);
  assert.equal(store.machineCount, 5);
  assert.equal(store.card('extra'), undefined);
  // The single-op form (no ops wrapper) is the same machines-only upsert.
  assert.deepEqual(
    store.applyDelta({ op: 'upsert', coll: 'machines', id: 'desktop', value: { gpu_pct: 7 } }),
    ['desktop'],
  );
  assert.equal(field(store.card('desktop'), 'gpu_pct').value, 7);
  assert.equal(store.fields_per_card, 10);
  assert.equal(store.no_reader_total, buildCards(snap).no_reader_total);
  assert.equal(store.unparseable_total, 0);
  assert.equal(store.indexOfId('extra'), -1);
  assert.equal(store.indexOfId('laptop'), 0);
  assert.deepEqual(store.ids(), snap.machines.map((m) => m.id));
});

test('a refused delta mutates nothing', () => {
  const store = createMachineCards(snap);
  const before = store.cards().map((c) => JSON.stringify(c));
  const badDeltas = [
    null,
    {},
    { schema: 'other/9', ops: [{ op: 'upsert', coll: 'machines', id: 'laptop', value: { cpu_pct: 1 } }] },
    { ops: [{ op: 'upsert', coll: 'machines', value: { cpu_pct: 1 } }] },
    { ops: [{ op: 'upsert', coll: 'machines', id: '', value: { cpu_pct: 1 } }] },
    { ops: [{ op: 'upsert', coll: 'machines', id: 'laptop', value: 'nope' }] },
    { ops: [{ op: 'explode', coll: 'machines', id: 'laptop' }] },
    { ops: [{ op: 'upsert', coll: 'bogus', id: 'laptop', value: {} }] },
    // One good op followed by one bad op: the good one must not land either (atomic refusal).
    { ops: [
      { op: 'upsert', coll: 'machines', id: 'laptop', value: { cpu_pct: 1 } },
      { op: 'upsert', coll: 'machines', id: 'desktop', value: 42 },
    ] },
  ];
  for (const bad of badDeltas) {
    assert.throws(() => store.applyDelta(bad), Error, JSON.stringify(bad));
    assert.deepEqual(store.cards().map((c) => JSON.stringify(c)), before, 'refusal left every card untouched');
  }
});

test('an unparseable reading is a counted gap on that field, never shown as 0', () => {
  const prov = provenanceOf(fakeSnap([]));
  for (const bad of ['86', 'high', NaN, Infinity, -Infinity, true, {}, []]) {
    const card = machineCard(machine('bad', { cpu_pct: bad }), prov);
    const f = field(card, 'cpu_pct');
    assert.equal(f.status, 'unparseable', `cpu_pct=${String(bad)}`);
    assert.equal(f.reason, 'unparseable');
    assert.equal(f.value, null, 'never coerced to a number');
    assert.equal(f.display, NO_READER_YET, 'never shown as 0');
    assert.notEqual(f.display, '0');
    assert.equal(card.unparseable_count, 1);
    assert.equal(card.no_reader_count, 1, 'a gap counts in the no-reader total');
    assert.deepEqual(card.missing, ['cpu_pct']);
  }
  // Non-string junk in a string field is the same gap.
  const state = machineCard(machine('bad2', { state: 42, kind: null }), prov);
  assert.equal(field(state, 'state').status, 'unparseable');
  assert.equal(field(state, 'state').value, null);
  assert.equal(field(state, 'kind').status, 'no-reader', 'null string field: not reported, still counted');
  assert.equal(field(state, 'kind').reason, 'null');
  assert.equal(state.unparseable_count, 1);
  assert.equal(state.no_reader_count, 2);
  // A reported 0 is a real reading: present, displayed '0', counted nowhere.
  const zero = machineCard(machine('idle', { cpu_pct: 0, gpu_pct: 0, ram_free_gb: 0 }), prov);
  assert.equal(zero.no_reader_count, 0);
  assert.equal(field(zero, 'cpu_pct').status, 'present');
  assert.equal(field(zero, 'cpu_pct').value, 0);
  assert.equal(field(zero, 'cpu_pct').display, '0');
  // machineField pins the same matrix directly, and refuses unknown field names.
  assert.equal(machineField(machine('x', { gpu_pct: 'fast' }), 'gpu_pct', prov).status, 'unparseable');
  assert.throws(() => machineField(machine('x'), 'temp_c', prov), /unknown machine field temp_c/);
  // Cards carry values exactly as present: no clamping, no range invention (the contract has none).
  const wild = machineCard(machine('wild', { cpu_pct: -5, gpu_pct: 150 }), prov);
  assert.equal(field(wild, 'cpu_pct').value, -5);
  assert.equal(field(wild, 'gpu_pct').value, 150);
  assert.equal(wild.no_reader_count, 0);
  // Region is mapped where the contract maps it, and stays honest where it does not.
  const unmapped = machineCard(machine('elsewhere', { region: 'R99' }), prov);
  assert.equal(unmapped.region, 'R99', 'an unmapped region string still shows as carried');
  assert.equal(unmapped.region_name, null, 'no contract name is invented for it');
  const noRegion = machineCard(machine('nowhere', { region: null }), prov);
  assert.equal(noRegion.region, null);
  assert.equal(noRegion.region_name, null);
  assert.ok(noRegion.missing.includes('region'));
});

test('source and age pass through every field and are never invented when absent', () => {
  assert.deepEqual(provenanceOf(snap), { source: 'machines feed', at: snap.sources.machines.at, age_s: AGE_SNAP });
  assert.deepEqual(provenanceOf(fakeSnap([], { sources: {} })), { source: 'missing-source', at: '', age_s: null });
  const unnamed = provenanceOf(fakeSnap([], { sources: { machines: { name: '', at: '2026-12-16T11:00:00Z' } } }));
  assert.equal(unnamed.source, 'missing-source');
  assert.equal(unnamed.at, '2026-12-16T11:00:00Z', 'a real at string is still copied');
  assert.equal(unnamed.age_s, null, 'age needs a named source and both times');
  assert.equal(provenanceOf(fakeSnap([], { at: '2026-12-16T10:00:00Z' })).age_s, 0, 'age clamps at zero, never negative');
  assert.deepEqual(provenanceOf(null), { source: 'missing-source', at: '', age_s: null });
  const card = machineCard(machine('m'), provenanceOf(fakeSnap([], { sources: {} })));
  assert.equal(card.source, 'missing-source');
  assert.equal(card.age_s, null);
  assert.ok(card.fields.every((f) => f.source === 'missing-source' && f.age_s === null));
  // A delta carries no sources: applying one must not refresh provenance or disturb other cards.
  const store = createMachineCards(snap);
  const before = store.cards().map((c) => JSON.stringify(c));
  store.applyDelta({ at: '2027-01-01T00:00:00Z', ops: [{ op: 'upsert', coll: 'machines', id: 'desktop', value: { gpu_pct: 1 } }] });
  assert.equal(store.totals().age_s, AGE_SNAP, 'delta at does not recompute the collection age');
  store.cards().forEach((card2, i) => {
    if (card2.id !== 'desktop') assert.equal(JSON.stringify(card2), before[i], `${card2.id} untouched incl. provenance`);
  });
});

test('applySnapshot rewrites only JSON-changed cards on the same id sequence', () => {
  const store = createMachineCards(snap);
  assert.deepEqual(store.applySnapshot(snap), [], 'identical snapshot: nothing changed');
  const changedSnap = {
    ...snap,
    machines: snap.machines.map((m) => (m.id === 'box' ? { ...m, gpu_pct: 44 } : m)),
  };
  assert.deepEqual(store.applySnapshot(changedSnap), ['box']);
  assert.equal(field(store.card('box'), 'gpu_pct').value, 44);
  assert.equal(store.totals().no_reader_total, 7, 'box gap filled: total drops by one');
  // Append / remove / reorder rewrite the live list, like the weather overlay.
  const appended = { ...changedSnap, machines: [...changedSnap.machines, machine('extra')] };
  const onAppend = store.applySnapshot(appended);
  assert.ok(onAppend.includes('extra') && onAppend.length > 1, 'sequence change reports the live list');
  assert.equal(store.machineCount, 6);
  const reordered = { ...appended, machines: [...appended.machines].reverse() };
  assert.ok(store.applySnapshot(reordered).length > 0);
  assert.deepEqual(store.ids(), reordered.machines.map((m) => m.id));
  assert.deepEqual(store.applySnapshot(reordered), [], 'same order again: settled');
  // A provenance refresh (new source time) is a real change to every card's age.
  const refreshed = { ...reordered, sources: { machines: { name: 'machines feed', at: snap.at } } };
  const onRefresh = store.applySnapshot(refreshed);
  assert.equal(onRefresh.length, 6, 'every card carries the new age');
  assert.equal(store.totals().age_s, 0);
});

test('the store refuses duplicate ids and non-array machines atomically; pure buildCards still cards them', () => {
  assert.throws(() => createMachineCards(fakeSnap([machine('a'), machine('a')])), /duplicate machine id/);
  assert.throws(() => createMachineCards(null), /snapshot/);
  assert.throws(() => createMachineCards({ machines: 'x' }), /machines/);
  const store = createMachineCards(snap);
  const before = store.cards().map((c) => JSON.stringify(c));
  assert.throws(() => store.applySnapshot(fakeSnap([machine('a'), machine('a')])), /duplicate machine id/);
  assert.throws(() => store.applySnapshot({ machines: 42 }), /machines/);
  assert.deepEqual(store.cards().map((c) => JSON.stringify(c)), before, 'a refused snapshot mutates nothing');
  const dup = buildCards(fakeSnap([machine('a'), machine('a', { cpu_pct: 1 })]));
  assert.equal(dup.machines_carded, 2, 'pure listing cards every record, duplicates included');
});

test('renderCards projects cards to deterministic text with gaps shown, never zero-filled', () => {
  const text = renderCards(buildCards(snap).cards);
  const lines = text.split('\n');
  assert.equal(lines.length, 5 * (1 + EXPECTED_FIELDS.length), 'one header + one line per field, per card');
  assert.ok(text.includes('laptop'), 'header names the machine');
  assert.ok(text.includes('The machines'), 'header maps the region');
  assert.ok(text.includes('cpu_pct: 86.7'), 'present values rendered exactly');
  assert.ok(text.includes(`gpu_pct: ${NO_READER_YET}`), 'gaps rendered as the gap words');
  assert.ok(!text.includes('gpu_pct: 0'), 'a gap is never rendered as 0');
  assert.equal(renderCards([]), '');
  const gappedHeader = renderCards([machineCard({ cpu_pct: 1 }, provenanceOf(snap))]).split('\n')[0];
  assert.ok(gappedHeader.startsWith(`no reader yet [no reader yet]`), `gapped id/region header: ${gappedHeader}`);
  assert.throws(() => renderCards('nope'), /cards must be an array/);
  assert.equal(renderCards(buildCards(snap).cards), text, 'same input, same text');
  assert.equal(machineCard(machine('bare')).source, 'missing-source', 'omitted provenance invents nothing');
});

test('pure functions never mutate inputs and returned cards are isolated copies', () => {
  const before = JSON.stringify(snap);
  buildCards(snap);
  machineCard(snap.machines[0], provenanceOf(snap));
  const store = createMachineCards(snap);
  store.applySnapshot(snap);
  assert.equal(JSON.stringify(snap), before, 'snapshot untouched');
  const copy = store.cards();
  copy[0].id = 'hacked';
  copy[0].fields[0].value = 'hacked';
  copy[0].missing.push('hacked');
  assert.equal(store.cards()[0].id, 'laptop', 'mutating a returned card cannot reach the store');
  assert.notEqual(store.cards()[0].fields[0].value, 'hacked');
  const one = store.card('laptop');
  one.fields[4].value = 12345;
  assert.notEqual(field(store.card('laptop'), 'cpu_pct').value, 12345);
});

test('bench.mjs prints exactly one JSON line with the required counts', () => {
  const benchPath = new URL('../pieces/machine-cards/bench.mjs', import.meta.url).pathname;
  const worldLab = new URL('../', import.meta.url).pathname;
  const out = execFileSync(process.execPath, [benchPath], { cwd: worldLab, encoding: 'utf8' });
  const lines = out.trim().split('\n');
  assert.equal(lines.length, 1, 'exactly one JSON line');
  const bench = JSON.parse(lines[0]);
  assert.equal(bench.piece, 'machine-cards');
  assert.equal(bench.machines_carded, snap.machines.length);
  assert.equal(bench.fields_per_card, 10);
  assert.deepEqual(bench.field_names, EXPECTED_FIELDS);
  assert.equal(bench.no_reader_total, 8);
  assert.equal(bench.unparseable_total, 0);
  assert.equal(typeof bench.ms, 'number');
  assert.ok(bench.ms >= 0 && bench.ms < 1000, `build ms sane: ${bench.ms}`);
  assert.deepEqual(bench.delta_changed, ['laptop']);
});
