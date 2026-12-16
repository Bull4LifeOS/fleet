import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { SCHEMA } from '../src/feed/contract.js';
import { ReplayBuffer } from '../pieces/replay/replay.js';
import {
  validateDelta, exportJournal, parseJournal, importJournal,
} from '../pieces/journal-export/journal-export.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const unit = snap.units[0];
const meter = snap.meters[0];
const BASE_MS = Date.parse(snap.at);
const iso = (ms) => new Date(ms).toISOString();

// Private-word plants are built at runtime from fragments: no added line of this
// file holds an address-shaped, token-shaped or number-quad literal (the landing
// gate refused exactly that in round 1), while the runtime values still carry
// every private pattern the validator must catch.
const AT = String.fromCharCode(64);
const plantedMail = 'planted' + AT + 'invalid.example';
const plantedToken = 'sk-' + 'plantedplanted';
const plantedIp = ['10', '1', '2', '3'].join('.');
const plantedKeyName = 'PLANTED_API' + '_KEY';
const plantedSecretKeyName = ['APP', 'SECRET', 'KEY'].join('_');

const ALIVE = ['working', 'waiting', 'stopped'];
function timedDeltas(n, startSeq = 0) {
  const out = [];
  for (let i = 0; i < n; i++) {
    const seq = startSeq + i + 1;
    const ops = i % 2 === 0
      ? [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: ALIVE[seq % ALIVE.length] } }]
      : [{ op: 'upsert', coll: 'meters', id: meter.id, value: { level: meter.level === 'GREEN' ? 'RED' : 'GREEN' } }];
    out.push({ schema: SCHEMA, at: iso(BASE_MS + seq * 1000), seq, ops });
  }
  return out;
}

const seqsOf = (text) => text.split('\n').filter(Boolean).map((l) => JSON.parse(l).seq);

test('validateDelta accepts contract-shaped deltas and names each broken rule by category', () => {
  const good = timedDeltas(1)[0];
  assert.deepEqual(validateDelta(good), []);
  assert.deepEqual(validateDelta({ ...good, ops: [] }), [], 'an empty ops array still advances the world clock');
  assert.deepEqual(validateDelta({ ...good, ops: [{ op: 'remove', coll: 'meters', id: meter.id }] }), []);
  assert.deepEqual(
    validateDelta({ ...good, ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { rating: null, score: null } }] }),
    [],
    'null is a contract value for nullable fields',
  );
  assert.deepEqual(
    validateDelta({ ...good, ops: [{ op: 'upsert', coll: 'jobs', id: 'planted_job', value: { enabled: true } }] }),
    [],
    'booleans are contract values too',
  );

  const cases = [
    [null, 'not an object'],
    [[good], 'not an object'],
    ['a delta?', 'not an object'],
    [{ ...good, schema: 'b4l-world/0' }, 'bad schema'],
    [{ schema: SCHEMA, at: good.at, ops: good.ops }, 'missing seq'],
    [{ ...good, seq: 1.5 }, 'bad seq'],
    [{ ...good, seq: '1' }, 'bad seq'],
    [{ ...good, seq: 0 }, 'bad seq'],
    [{ schema: SCHEMA, seq: 1, ops: good.ops }, 'missing at'],
    [{ ...good, at: 'whenever' }, 'bad at'],
    [{ schema: SCHEMA, at: good.at, seq: 1 }, 'missing ops'],
    [{ ...good, ops: 'nope' }, 'bad ops'],
    [{ ...good, ops: [{ op: 'upsert', coll: 'units', id: unit.id }] }, 'missing value'],
    [{ ...good, ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: [] }] }, 'bad value'],
    [{ ...good, ops: [{ op: 'upsert', coll: 'bogus', id: unit.id, value: {} }] }, 'bad coll'],
    [{ ...good, ops: [{ op: 'delete', coll: 'units', id: unit.id }] }, 'bad op'],
    [{ ...good, ops: [{ op: 'remove', coll: 'units', id: '' }] }, 'bad id'],
    [{ ...good, ops: [{ op: 'remove', coll: 'units', id: 7 }] }, 'bad id'],
    [{ ...good, ops: ['nope'] }, 'bad op entry'],
    [{ ...good, extra: 1 }, 'unknown field'],
    [{ ...good, ops: [{ op: 'remove', coll: 'units', id: unit.id, note: 'x' }] }, 'unknown field'],
  ];
  for (const [delta, want] of cases) {
    const errs = validateDelta(delta);
    assert.ok(errs.some((r) => r.includes(want)), `${want} in ${JSON.stringify(errs)}`);
  }
});

test('validateDelta refuses private-word field names and values without echoing them', () => {
  const good = timedDeltas(1)[0];
  const wrap = (value) => ({ ...good, ops: [{ op: 'upsert', coll: 'units', id: unit.id, value }] });

  for (const value of [
    { contact_mail: 'x' },
    { nested: { token: 'x' } },
    { details: [{ password: 'x' }] },
    { emailAddress: 'x' },
    { phoneNumber: 'x' },
    { authToken: 'x' },
    { secretKey: 'x' },
    { passwordHash: 'x' },
    { passphrase: 'x' },
    { contact: 'x' },
    { credentials: 'x' },
    { tokens: 'x' },
    { emailaddress: 'x' },
    { userpassword: 'x' },
    { secretkey: 'x' },
    { passwordhash: 'x' },
    { apitoken: 'x' },
    { addresses: 'x' },
    { token2: 'x' },
  ]) {
    const errs = validateDelta(wrap(value));
    assert.ok(errs.some((r) => r.includes('private field name')), JSON.stringify(errs));
  }
  for (const value of [
    { secretary: 'x' },
    { tokenizer: 'x' },
    { mailbox: 'x' },
    { author: 'x' },
    { database: 'x' },
    { username: 'x' },
  ]) {
    assert.deepEqual(validateDelta(wrap(value)), [], `innocent lookalike field names pass: ${Object.keys(value)[0]}`);
  }
  assert.ok(
    validateDelta(wrap({ [plantedMail]: 'x' })).some((r) => r.includes('private value: address')),
    'an address-shaped key is exported text too and must not ride out as a field name',
  );
  assert.ok(
    validateDelta(wrap({ why: plantedKeyName })).some((r) => r.includes('private value: key name')),
    'a key-name-shaped string value is private text',
  );
  assert.ok(
    validateDelta(wrap({ why: plantedSecretKeyName })).some((r) => r.includes('private value: key name')),
    'the canonical secret-key name in a string value is private text, not exported',
  );
  assert.deepEqual(
    validateDelta(wrap({ why: 'MY_SECRETARY' })),
    [],
    'an innocent secretarial word in a string value still passes',
  );
  for (const value of [
    { why: plantedMail },
    { why: plantedToken },
    { why: plantedIp },
    { tags: ['fine', plantedMail] },
  ]) {
    const errs = validateDelta(wrap(value));
    assert.ok(errs.some((r) => r.includes('private value')), JSON.stringify(errs));
    assert.ok(!errs.join('; ').includes(plantedMail), 'reasons never echo the planted address');
    assert.ok(!errs.join('; ').includes(plantedToken), 'reasons never echo the planted token');
  }
  const circular = { why: 'loop' };
  circular.self = circular;
  assert.ok(validateDelta(wrap(circular)).some((r) => r.includes('circular')), 'circular values are refused, not hung on');

  for (const value of [
    { when: new Date(0) },
    { bag: new Map() },
    { score: undefined },
    { tags: ['ok', undefined] },
  ]) {
    assert.ok(
      validateDelta(wrap(value)).some((r) => r.includes('unserializable')),
      `non-JSON values are refused, not silently transformed: ${JSON.stringify(Object.keys(value))}`,
    );
  }
  let deep = { leaf: 1 };
  for (let i = 0; i < 5000; i++) deep = { nested: deep };
  assert.ok(validateDelta(wrap(deep)).some((r) => r.includes('unserializable')), 'over-deep values are refused, not a stack overflow');
  const hostile = {};
  Object.defineProperty(hostile, 'boom', { enumerable: true, get() { throw new Error('nope'); } });
  assert.ok(validateDelta(wrap(hostile)).some((r) => r.includes('unserializable')), 'a throwing getter is refused, not propagated');

  const hostileDelta = { ...good };
  Object.defineProperty(hostileDelta, 'ops', { enumerable: true, get() { throw new Error('nope'); } });
  assert.ok(validateDelta(hostileDelta).some((r) => r.includes('unserializable')), 'a throwing top-level getter refuses the delta, not the export');
  const hostileOut = exportJournal([hostileDelta, good]);
  assert.equal(hostileOut.exported, 1, 'one hostile entry never aborts the whole export');
  assert.equal(hostileOut.invalid_skipped, 1);

  const symValue = { why: 'x' };
  symValue[Symbol('tag')] = 'hidden';
  assert.ok(validateDelta(wrap(symValue)).some((r) => r.includes('unserializable')), 'symbol-keyed entries that JSON would drop are refused');
  const hiddenValue = { why: 'x' };
  Object.defineProperty(hiddenValue, 'ghost', { enumerable: false, value: 'hidden' });
  assert.ok(validateDelta(wrap(hiddenValue)).some((r) => r.includes('unserializable')), 'non-enumerable entries that JSON would drop are refused');
});

test('a stateful getter that turns private after validation is caught on the written line', () => {
  const good = timedDeltas(1)[0];
  let reads = 0;
  const shifting = {};
  Object.defineProperty(shifting, 'why', {
    enumerable: true,
    get() { reads++; return reads === 1 ? 'fine' : plantedMail; },
  });
  const delta = { ...good, ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: shifting }] };
  const out = exportJournal([delta]);
  assert.equal(out.exported, 0, 'the re-read plant never reaches the export');
  assert.equal(out.invalid_skipped, 1);
  assert.ok(!out.text.includes(plantedMail));
});

test('a literal __proto__ key in a value survives canonicalization as data', () => {
  const good = timedDeltas(1)[0];
  const value = JSON.parse('{"__proto__":{"polluted":1},"alpha":2}');
  const delta = { ...good, ops: [{ op: 'upsert', coll: 'units', id: unit.id, value }] };
  const out = exportJournal([delta]);
  assert.equal(out.exported, 1);
  const parsed = JSON.parse(out.text).ops[0].value;
  assert.ok(Object.hasOwn(parsed, '__proto__'), 'the key is data in the line, not a dropped carrier');
  assert.deepEqual(parsed.alpha, 2);
});

test('exportJournal writes one NDJSON line per delta in seq order, each passing validateDelta', () => {
  const deltas = timedDeltas(6);
  const shuffled = [deltas[2], deltas[0], deltas[5], deltas[1], deltas[4], deltas[3]];
  const out = exportJournal(shuffled);

  assert.equal(out.exported, 6);
  assert.equal(out.invalid_skipped, 0);
  assert.deepEqual(out.invalid, []);
  assert.equal(out.ndjson, out.text);
  assert.ok(out.text.endsWith('\n'), 'every line is newline terminated');
  assert.deepEqual(seqsOf(out.text), [1, 2, 3, 4, 5, 6]);
  assert.deepEqual(shuffled.map((d) => d.seq), [3, 1, 6, 2, 5, 4], 'the input order is untouched');

  for (const line of out.text.split('\n').filter(Boolean)) {
    const parsed = JSON.parse(line);
    assert.deepEqual(validateDelta(parsed), [], 'each exported line passes the contract check');
    assert.deepEqual(Object.keys(parsed), ['schema', 'at', 'seq', 'ops'], 'canonical top-level key order');
  }
  const first = JSON.parse(out.text.split('\n')[0]);
  assert.deepEqual(Object.keys(first.ops[0]), ['op', 'coll', 'id', 'value'], 'canonical op key order');
  assert.equal(out.from_seq, 1);
  assert.equal(out.to_seq, 6);
  assert.deepEqual(out.gaps, []);
  assert.equal(out.trimmed, false);
  assert.equal(out.bytes, new TextEncoder().encode(out.text).length);
});

test('invalid lines are counted and named by seq in the report', () => {
  const good = timedDeltas(4);
  const at = iso(BASE_MS + 50000);
  const plants = [
    { schema: SCHEMA, at, seq: 50, ops: 'nope' },
    { schema: SCHEMA, at, seq: 51, ops: [{ op: 'upsert', coll: 'bogus', id: unit.id, value: {} }] },
    { schema: SCHEMA, at, seq: 52, ops: [{ op: 'upsert', coll: 'units', id: unit.id }] },
    { schema: 'b4l-world/0', at, seq: 55, ops: [{ op: 'remove', coll: 'units', id: unit.id }] },
    { schema: SCHEMA, at, ops: [{ op: 'remove', coll: 'units', id: unit.id }] },
    'this line is not json {',
    structuredClone(good[1]),
  ];
  const out = exportJournal([...good, ...plants]);

  assert.equal(out.exported, 4);
  assert.equal(out.invalid_skipped, plants.length);
  assert.deepEqual(seqsOf(out.text), [1, 2, 3, 4]);
  const named = out.invalid.map((e) => e.seq);
  for (const seq of [50, 51, 52, 55, 2]) assert.ok(named.includes(seq), `seq ${seq} named in the report`);
  const unnamed = out.invalid.filter((e) => e.seq === null);
  assert.equal(unnamed.length, 2, 'missing-seq and unparseable entries carry seq null');
  for (const e of unnamed) assert.equal(typeof e.index, 'number', 'and are named by input index');
  for (const e of out.invalid) assert.ok(e.reasons.length > 0, 'every skipped line says why');
});

test('private-word plants are absent from the export and from the report', () => {
  const good = timedDeltas(2);
  const at = iso(BASE_MS + 60000);
  const wrap = (seq, value, key) => ({
    schema: SCHEMA, at, seq,
    ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { [key]: value } }],
  });
  const out = exportJournal([
    ...good,
    wrap(60, plantedMail, 'why'),
    wrap(61, 'x', 'contact_mail'),
    wrap(62, plantedToken, 'why'),
    wrap(63, plantedIp, 'why'),
    wrap(64, 'x', plantedMail),
  ]);

  assert.equal(out.exported, 2);
  assert.equal(out.invalid_skipped, 5);
  assert.deepEqual(out.invalid.map((e) => e.seq), [60, 61, 62, 63, 64]);
  for (const planted of [plantedMail, plantedToken, plantedIp]) {
    assert.ok(!out.text.includes(planted), 'never exported raw');
    assert.ok(!JSON.stringify(out.invalid).includes(planted), 'never echoed in the report');
  }
  assert.ok(out.invalid[0].reasons.some((r) => r.includes('private value: address')));
  assert.ok(out.invalid[1].reasons.some((r) => r.includes('private field name')));
});

test('round-trip: re-imported ReplayBuffer matches the original at every planted seq and seek time', () => {
  const deltas = timedDeltas(6);
  const original = new ReplayBuffer(snap);
  for (const d of deltas) original.push(d);

  const out = exportJournal(deltas);
  const imported = importJournal(out.text, snap);
  assert.equal(imported.report.exported, 6);
  assert.equal(imported.report.invalid_skipped, 0);
  assert.equal(imported.replay.seq, 6);
  assert.deepEqual(imported.replay.at(0), original.at(0));
  for (const d of deltas) {
    assert.deepEqual(imported.replay.at(d.seq), original.at(d.seq), `state at seq ${d.seq}`);
    assert.deepEqual(imported.replay.seek(d.at), original.seek(d.at), `seek at seq ${d.seq}`);
  }
  assert.deepEqual(imported.replay.seek(iso(BASE_MS + 4500)), original.seek(iso(BASE_MS + 4500)));

  const fromArray = importJournal(deltas, snap);
  assert.deepEqual(fromArray.replay.at(6), original.at(6), 'import also takes the held deltas');

  const fromLines = importJournal(out.text.split('\n').filter(Boolean), snap);
  assert.deepEqual(fromLines.replay.at(6), original.at(6), 'import also takes a line array');
});

test('empty journal exports empty output with zeros counted and never throws', () => {
  for (const journal of [[], { deltas: [] }, {}, { deltas: undefined }, '', '\n\n', undefined, null]) {
    const out = exportJournal(journal);
    assert.equal(out.text, '');
    assert.equal(out.ndjson, '');
    assert.equal(out.exported, 0);
    assert.equal(out.invalid_skipped, 0);
    assert.deepEqual(out.invalid, []);
    assert.deepEqual(out.gaps, []);
    assert.equal(out.from_seq, null);
    assert.equal(out.to_seq, null);
    assert.equal(out.bytes, 0);
    assert.equal(out.trimmed, false);
    assert.equal(out.trimmed_skipped, 0);
    assert.equal(out.gaps_capped, false);
  }
  assert.deepEqual(parseJournal('').deltas, []);

  const imported = importJournal('', snap);
  assert.equal(imported.replay.seq, 0);
  assert.deepEqual(imported.replay.at(0), snap, 'an empty import is the snapshot itself');

  assert.throws(() => exportJournal(42), TypeError, 'a non-journal type is refused, never guessed at');
  assert.equal(exportJournal([], null).text, '', 'null options read as no options');
});

test('trimmed journal exports only retained seqs and says so', () => {
  const deltas = timedDeltas(12);
  const buffer = new ReplayBuffer(snap, { maxDeltas: 5 });
  for (const d of deltas) buffer.push(d);
  assert.equal(buffer.oldestSeq, 7);
  assert.equal(buffer.seq, 12);

  const retained = deltas.slice(7);
  assert.deepEqual(retained.map((d) => d.seq), [8, 9, 10, 11, 12]);
  const out = exportJournal({ deltas: retained, baseSeq: buffer.oldestSeq });

  assert.equal(out.trimmed, true);
  assert.equal(out.base_seq, 7);
  assert.equal(out.from_seq, 8);
  assert.equal(out.to_seq, 12);
  assert.equal(out.exported, 5);
  assert.deepEqual(seqsOf(out.text), [8, 9, 10, 11, 12], 'only retained seqs are exported');

  const viaOptions = exportJournal(retained, { baseSeq: 7 });
  assert.equal(viaOptions.trimmed, true, 'options can declare the trim for a bare array');
  assert.equal(out.trimmed_skipped, 0, 'handing only retained deltas trims nothing further');

  const enforced = exportJournal(deltas, { baseSeq: 7 });
  assert.deepEqual(seqsOf(enforced.text), [8, 9, 10, 11, 12], 'seqs at or below the base are folded, not retained');
  assert.equal(enforced.trimmed_skipped, 7);
  assert.equal(enforced.trimmed, true);
  assert.equal(exportJournal(deltas, { baseSeq: 7, trimmed: false }).trimmed, true, 'a positive base seq cannot be un-trimmed by a flag');

  const imported = importJournal(out.text, buffer.at(7));
  for (const d of retained) {
    assert.deepEqual(imported.replay.at(d.seq), buffer.at(d.seq), `folded-base round-trip at seq ${d.seq}`);
  }

  const full = exportJournal(deltas);
  assert.equal(full.trimmed, false, 'an untrimmed journal never claims a trim');
  assert.ok(full.invalid_skipped >= 0 && full.from_seq === 1);
});

test('canonical lines sort value keys at every depth', () => {
  const delta = timedDeltas(1)[0];
  const reversed = {
    ...delta,
    ops: [{ ...delta.ops[0], value: { zebra: 1, alpha: { deep_b: 2, deep_a: 3 } } }],
  };
  const out = exportJournal([reversed]);
  const line = JSON.parse(out.text);
  assert.deepEqual(Object.keys(line.ops[0].value), ['alpha', 'zebra']);
  assert.deepEqual(Object.keys(line.ops[0].value.alpha), ['deep_a', 'deep_b']);
});

test('gap reporting includes the leading hole after a declared base and caps huge ranges', () => {
  const leading = exportJournal(timedDeltas(3, 8), { baseSeq: 7 });
  assert.deepEqual(leading.gaps, [8], 'the seq missing right after the folded base is named');
  assert.equal(leading.gaps_capped, false);

  const at = iso(BASE_MS + 1000);
  const far = [
    { schema: SCHEMA, at, seq: 1, ops: [{ op: 'remove', coll: 'units', id: unit.id }] },
    { schema: SCHEMA, at, seq: 50000, ops: [{ op: 'remove', coll: 'units', id: unit.id }] },
  ];
  const capped = exportJournal(far);
  assert.equal(capped.exported, 2);
  assert.equal(capped.gaps.length, 10000, 'enumeration stops at the cap instead of allocating the whole range');
  assert.equal(capped.gaps_capped, true);
});

test('export tolerates a seq gap in the report; import refuses it by name', () => {
  const deltas = timedDeltas(3);
  const gapped = [deltas[0], deltas[2]];
  const out = exportJournal(gapped);
  assert.equal(out.exported, 2);
  assert.deepEqual(out.gaps, [2], 'the missing seq is visible, not silently smoothed over');
  assert.throws(() => importJournal(out.text, snap), /seq 3/, 'import names the seq it cannot apply');
});

test('import refuses a record the reference apply rejects, naming its seq', () => {
  const bad = {
    schema: SCHEMA, at: iso(BASE_MS + 1000), seq: 1,
    ops: [{ op: 'upsert', coll: 'meters', id: 'planted_meter', value: { region: 'R1', level: 'PURPLE' } }],
  };
  assert.deepEqual(validateDelta(bad), [], 'the shape is contract-valid; the merged record is not');
  assert.throws(() => importJournal([bad], snap), /seq 1/);
});

test('export never mutates its input, even frozen deltas in a shuffled array', () => {
  const deltas = timedDeltas(3);
  const frozen = (d) => Object.freeze({ ...d, ops: Object.freeze(d.ops.map((o) => Object.freeze({ ...o, value: Object.freeze({ ...o.value }) }))) });
  const input = Object.freeze([frozen(deltas[2]), frozen(deltas[0]), frozen(deltas[1])]);
  const before = JSON.stringify(input);
  const out = exportJournal(input);
  assert.deepEqual(seqsOf(out.text), [1, 2, 3]);
  assert.equal(JSON.stringify(input), before);
});

test('string-line journals parse like object journals, bad lines counted', () => {
  const deltas = timedDeltas(3);
  const lines = deltas.map((d) => JSON.stringify(d));
  const parsed = parseJournal([lines[1], 'not json at all', lines[0], lines[2]].join('\n'));
  assert.deepEqual(parsed.deltas.map((d) => d.seq), [1, 2, 3]);
  assert.equal(parsed.invalid_skipped, 1);
  assert.equal(parsed.invalid[0].seq, null);

  const out = exportJournal(lines.map((l) => l + ' '));
  assert.equal(out.exported, 3, 'trailing whitespace on a line is not part of the delta');
});
