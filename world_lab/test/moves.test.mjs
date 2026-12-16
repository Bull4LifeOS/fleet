// The moves piece (world_lab/pieces/moves): the command-layer registry. Every seeded lever previews
// its exact command line, every hard-line plant is refused with its reason before any preview, and
// nothing executes (child_process is stubbed with a counter and must stay at zero calls).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import cp from 'node:child_process';
import { REGION_IDS } from '../src/feed/contract.js';
import { moves, preview, refusal } from '../pieces/moves/moves.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const ROW = snap.quests[0].id;
const SEAT = snap.units.find((u) => u.region === 'R4').id;
const PHONE = snap.units.find((u) => u.region === 'R5').id;
const MACHINE = snap.machines[0].id;
const JOB = snap.jobs.find((j) => j.region === 'R3').id;
const BRANCH = 'feat/moves-registry';
const SHA = 'a1b2c3d4e5f6'; // 12 hex, the house READY form (ready_note.py cuts sha to 12)

const VALID = {
  'b4l_run.submit': { row: ROW },
  'b4l_run.log': { run: 'run_26121501' },
  'b4l_run.cancel': { run: 'run_26121501' },
  'cc.say': { to: SEAT, text: 'hello there' },
  'cc.publish': { text: 'hello there' },
  route_row: { row: ROW, seat: SEAT },
  ready_post: { row: ROW, branch: BRANCH, sha: SHA },
  land: { row: ROW, branch: BRANCH },
  'site_jobs.set_enabled': { job: JOB, enabled: true },
  'agent.restart': { agent: SEAT },
  'agent.pause': { agent: SEAT },
  'agent.wake': { agent: SEAT },
  'gpu_loop.pace': { machine: MACHINE, pace: 'fast' },
  'burst.on': {},
  'burst.off': {},
  'phone.pause': { phone: PHONE },
  'phone.resume': { phone: PHONE },
};

const EXPECTED = {
  'b4l_run.submit': `b4l_run submit ${ROW}`,
  'b4l_run.log': 'b4l_run log run_26121501',
  'b4l_run.cancel': 'b4l_run cancel run_26121501',
  'cc.say': `cc say ${SEAT} 'hello there'`,
  route_row: `route_row ${ROW} ${SEAT}`,
  ready_post: `ready_post ${ROW} ${BRANCH} ${SHA}`,
  land: `land ${ROW} ${BRANCH}`,
  'site_jobs.set_enabled': `site_jobs --set enabled ${JOB} true`,
  'agent.restart': `agent restart ${SEAT}`,
  'agent.pause': `agent pause ${SEAT}`,
  'agent.wake': `agent wake ${SEAT}`,
  'gpu_loop.pace': `gpu_loop pace ${MACHINE} fast`,
  'burst.on': 'burst on',
  'burst.off': 'burst off',
  'phone.pause': `phone pause ${PHONE}`,
  'phone.resume': `phone resume ${PHONE}`,
};

const byId = (id) => moves.find((m) => m.id === id);

test('the registry holds exactly the seeded levers, expanded', () => {
  assert.deepEqual(moves.map((m) => m.id).sort(), Object.keys(VALID).sort());
  assert.deepEqual(
    [...new Set(moves.map((m) => m.tool))].sort(),
    ['agent', 'b4l_run', 'burst', 'cc', 'gpu_loop', 'land', 'phone', 'ready_post', 'route_row', 'site_jobs'],
  );
});

test('every entry carries id, region, tool, args schema, preview and undo, frozen', () => {
  assert.ok(Object.isFrozen(moves));
  const ids = moves.map((m) => m.id);
  assert.equal(new Set(ids).size, ids.length, 'ids unique');
  for (const m of moves) {
    assert.ok(Object.isFrozen(m), m.id);
    assert.ok(REGION_IDS.includes(m.region), `${m.id} region ${m.region}`);
    assert.ok(typeof m.tool === 'string' && m.tool.length > 0, m.id);
    assert.equal(typeof m.preview, 'function', m.id);
    assert.ok(m.args && typeof m.args === 'object', m.id);
    assert.equal(m.schema, m.args, `${m.id} schema aliases args`);
    for (const spec of Object.values(m.args)) assert.ok(Object.isFrozen(spec), `${m.id} spec frozen`);
    assert.ok(m.undo === null || ids.includes(m.undo), `${m.id} undo ${m.undo}`);
  }
});

test('each seeded move previews its exact command line', () => {
  for (const [id, line] of Object.entries(EXPECTED)) {
    assert.equal(preview(id, VALID[id]), line, id);
    assert.equal(refusal(id, VALID[id]), null, id);
    assert.equal(byId(id).preview(VALID[id]), line, `${id} entry renderer`);
  }
});

test('cc.publish is registered but hard-refused before any preview (public post)', () => {
  assert.equal(preview('cc.publish', VALID['cc.publish']), null);
  assert.equal(byId('cc.publish').preview(VALID['cc.publish']), null, 'renderer withheld');
  const r = refusal('cc.publish', VALID['cc.publish']);
  assert.equal(r.code, 'hard_line');
  assert.equal(r.line, 'public_post');
  assert.match(r.reason, /public post/);
});

test('a payment plant is refused with the money reason, before preview', () => {
  const cases = [
    ['b4l_run.submit', { row: 'pay invoice now' }],
    ['cc.say', { to: SEAT, text: 'send a payment today' }],
    ['b4l_run.submit', { row: ROW, amount: 5 }],
    ['route_row', { row: ROW, seat: SEAT, payment: 'card' }],
    ['cc.say', { to: SEAT, text: `total $` + `12 due` }],
  ];
  for (const [id, args] of cases) {
    assert.equal(preview(id, args), null, id);
    const r = refusal(id, args);
    assert.equal(r.code, 'hard_line', id);
    assert.equal(r.line, 'money', id);
    assert.match(r.reason, /money|payment/);
  }
});

test('a key value in args is refused with the key reason, never echoed', () => {
  const secret = 'sk-' + 'x'.repeat(24);
  const cases = [
    ['b4l_run.submit', { row: ROW, api_key: 'zzz' }],
    ['b4l_run.submit', { row: secret }],
    ['cc.say', { to: SEAT, text: 'note ' + 'a1'.repeat(20) }],
    ['route_row', { row: ROW, seat: SEAT, token: 'zzz' }],
  ];
  for (const [id, args] of cases) {
    assert.equal(preview(id, args), null, id);
    const r = refusal(id, args);
    assert.equal(r.code, 'hard_line', id);
    assert.equal(r.line, 'key_value', id);
    assert.ok(!JSON.stringify(r).includes(secret), 'reason must not echo the value');
    assert.ok(!JSON.stringify(r).includes('zzz'), 'reason must not echo the value');
  }
});

test('fused key labels in say text are refused with the key reason, never echoed', () => {
  for (const text of ['apikey abc123', 'keyvalue abc123']) {
    const args = { to: SEAT, text };
    assert.equal(preview('cc.say', args), null, text);
    const r = refusal('cc.say', args);
    assert.equal(r.code, 'hard_line', text);
    assert.equal(r.line, 'key_value', text);
    assert.ok(!JSON.stringify(r).includes('abc123'), 'reason must not echo the value');
  }
});

test('an order or a bot restart plant is refused with the live-bot reason', () => {
  const cases = [
    ['agent.restart', { agent: 'bot' }],
    ['agent.restart', { agent: 'live_bot' }],
    ['agent.wake', { agent: 'bot' }],
    ['agent.restart', { agent: SEAT, order_id: '123' }],
    ['cc.say', { to: SEAT, text: 'place an order now' }],
    ['cc.say', { to: SEAT, text: 'restart the live bot' }],
  ];
  for (const [id, args] of cases) {
    assert.equal(preview(id, args), null, id);
    const r = refusal(id, args);
    assert.equal(r.code, 'hard_line', id);
    assert.equal(r.line, 'live_bot', id);
    assert.match(r.reason, /live bot/);
  }
});

test('a new public post or account plant is refused with the public-post reason', () => {
  const cases = [
    ['cc.say', { to: SEAT, text: 'publish this publicly' }],
    ['cc.say', { to: SEAT, text: 'create a new account' }],
    ['cc.publish', { text: 'anything' }],
    ['b4l_run.submit', { row: ROW, publish: 'yes' }],
  ];
  for (const [id, args] of cases) {
    assert.equal(preview(id, args), null, id);
    const r = refusal(id, args);
    assert.equal(r.code, 'hard_line', id);
    assert.equal(r.line, 'public_post', id);
    assert.match(r.reason, /public post|account/);
  }
});

test('hard-line scan wins over schema errors (refused before preview, with its reason)', () => {
  // api_key is also an extra arg; the key line is the reason that must surface.
  const r = refusal('b4l_run.submit', { row: ROW, api_key: 'zzz' });
  assert.equal(r.line, 'key_value');
  assert.notEqual(r.code, 'extra_arg');
  // nested plant values are scanned too
  const r2 = refusal('cc.say', { to: SEAT, text: { nested: 'pay invoice' } });
  assert.equal(r2.line, 'money');
});

test('word families refuse too: plurals, gerunds, fused forms and currency figures', () => {
  const moneyTexts = ['payments are due', 'total 12 dollars', 'total 12 USD', 'send payouts today', 'total €' + '12 due'];
  for (const text of moneyTexts) {
    assert.equal(refusal('cc.say', { to: SEAT, text }).line, 'money', text);
    assert.equal(preview('cc.say', { to: SEAT, text }), null, text);
  }
  const botCases = [
    ['agent.restart', { agent: 'livebot' }],
    ['agent.restart', { agent: 'bots' }],
    ['cc.say', { to: SEAT, text: 'restart the bots' }],
    ['cc.say', { to: SEAT, text: 'ordering now' }],
  ];
  for (const [id, args] of botCases) {
    assert.equal(refusal(id, args).line, 'live_bot', JSON.stringify(args));
    assert.equal(preview(id, args), null, JSON.stringify(args));
  }
  const publicTexts = ['publishing this now', 'post this publicly', 'creating an account', 'open an account', 'creating accounts', 'newaccount', 'publicpost now'];
  for (const text of publicTexts) {
    assert.equal(refusal('cc.say', { to: SEAT, text }).line, 'public_post', text);
    assert.equal(preview('cc.say', { to: SEAT, text }), null, text);
  }
  const keyCases = [
    ['cc.say', { to: SEAT, text: 'token abc123' }],
    ['cc.say', { to: SEAT, text: 'my password is short' }],
    ['cc.say', { to: SEAT, text: 'api_key=abc123' }],
    ['b4l_run.submit', { row: 'SK-' + 'x'.repeat(24) }],
    ['cc.say', { to: SEAT, text: 'sk_live_' + 'abcd1234efgh' }],
  ];
  for (const [id, args] of keyCases) {
    assert.equal(refusal(id, args).line, 'key_value', JSON.stringify(args));
    assert.equal(preview(id, args), null, JSON.stringify(args));
  }
  const extraKeys = { tokens: 'key_value', keyValue: 'key_value', keyvalue: 'key_value', 'api.key': 'key_value', payments: 'money', bots: 'live_bot', accounts: 'public_post' };
  for (const [key, line] of Object.entries(extraKeys)) {
    assert.equal(refusal('b4l_run.submit', { row: ROW, [key]: 1 }).line, line, key);
  }
});

test('near-miss names that are not the hard line still preview', () => {
  assert.equal(preview('agent.restart', { agent: 'robot-1' }), 'agent restart robot-1');
  const tokenJob = snap.jobs.find((j) => j.id === 'token_split');
  assert.ok(tokenJob, 'snapshot carries token_split');
  assert.equal(preview('site_jobs.set_enabled', { job: tokenJob.id, enabled: true }), `site_jobs --set enabled ${tokenJob.id} true`);
});

test('entry previews are gated identically, and cyclic args refuse without throwing', () => {
  assert.equal(byId('cc.say').preview({ to: SEAT, text: 'pay invoice' }), null);
  assert.equal(byId('agent.restart').preview({ agent: 'bot' }), null);
  const cyc = { row: ROW };
  cyc.self = cyc;
  assert.equal(refusal('b4l_run.submit', cyc).code, 'extra_arg');
  assert.equal(preview('b4l_run.submit', cyc), null);
});

test('unknown moves and bad args are refused with a code, preview null, never a throw', () => {
  assert.deepEqual(refusal('nope.move', {}), { code: 'unknown_move', line: null, reason: refusal('nope.move', {}).reason });
  assert.equal(preview('nope.move', {}), null);
  assert.equal(refusal('', {}).code, 'unknown_move');
  assert.equal(refusal(42, {}).code, 'unknown_move');
  for (const bad of [null, [], 'x', 42]) {
    assert.equal(refusal('b4l_run.submit', bad).code, 'invalid_args');
    assert.equal(preview('b4l_run.submit', bad), null);
  }
  assert.equal(refusal('b4l_run.submit', {}).code, 'missing_arg');
  assert.match(refusal('b4l_run.submit', {}).reason, /row/);
  assert.equal(refusal('b4l_run.submit', { row: ROW, zzz: 1 }).code, 'extra_arg');
  assert.equal(refusal('b4l_run.submit', { row: '' }).code, 'invalid_arg');
  assert.equal(refusal('b4l_run.submit', { row: '  ' }).code, 'invalid_arg');
  assert.equal(refusal('b4l_run.submit', { row: '-rf' }).code, 'invalid_arg');
  assert.equal(refusal('b4l_run.submit', { row: 7 }).code, 'invalid_arg');
  assert.equal(refusal('gpu_loop.pace', { machine: MACHINE, pace: 'ludicrous' }).code, 'invalid_arg');
  assert.equal(refusal('ready_post', { row: ROW, branch: BRANCH, sha: 'xyz' }).code, 'invalid_arg');
  assert.equal(refusal('ready_post', { row: ROW, branch: BRANCH, sha: 'a1' }).code, 'invalid_arg');
  assert.equal(refusal('cc.say', { to: SEAT, text: 'two\nlines' }).code, 'invalid_arg');
  assert.equal(refusal('site_jobs.set_enabled', { job: JOB, enabled: 'yes' }).code, 'invalid_arg');
  // inherited property names are still extra args, never schema fields
  for (const k of ['__proto__', 'constructor']) {
    const args = { row: ROW };
    Object.defineProperty(args, k, { value: 1, enumerable: true });
    assert.equal(refusal('b4l_run.submit', args).code, 'extra_arg', k);
  }
});

test('no-arg moves accept omitted args; boolean-ish enabled renders canonically', () => {
  assert.equal(preview('burst.on'), 'burst on');
  assert.equal(preview('burst.on', undefined), 'burst on');
  assert.equal(refusal('burst.on'), null);
  assert.equal(refusal('burst.on', { zzz: 1 }).code, 'extra_arg');
  for (const [v, word] of [[true, 'true'], ['on', 'true'], ['true', 'true'], [false, 'false'], ['off', 'false'], ['false', 'false']]) {
    assert.equal(preview('site_jobs.set_enabled', { job: JOB, enabled: v }), `site_jobs --set enabled ${JOB} ${word}`);
  }
});

test('free text is shell-quoted exactly (spaces, apostrophes, semicolons)', () => {
  assert.equal(preview('cc.say', { to: SEAT, text: 'hello' }), `cc say ${SEAT} hello`);
  assert.equal(preview('cc.say', { to: SEAT, text: "it's fine; ok" }), `cc say ${SEAT} 'it'\\''s fine; ok'`);
  assert.equal(preview('cc.say', { to: SEAT, text: '' }), null);
});

test('undo links pair up where an inverse lever exists', () => {
  assert.equal(byId('b4l_run.submit').undo, 'b4l_run.cancel');
  assert.equal(byId('burst.on').undo, 'burst.off');
  assert.equal(byId('burst.off').undo, 'burst.on');
  assert.equal(byId('phone.pause').undo, 'phone.resume');
  assert.equal(byId('phone.resume').undo, 'phone.pause');
  assert.equal(byId('site_jobs.set_enabled').undo, 'site_jobs.set_enabled');
  assert.equal(byId('land').undo, null);
});

test('preview and refusal agree, are deterministic, and never mutate args', () => {
  const battery = [
    ...Object.entries(VALID).map(([id, args]) => [id, args]),
    ['cc.say', { to: SEAT, text: 'pay invoice' }],
    ['agent.restart', { agent: 'bot' }],
    ['b4l_run.submit', {}],
    ['nope', {}],
  ];
  for (const [id, args] of battery) {
    const frozen = Object.freeze({ ...args });
    const before = structuredClone(args);
    assert.equal(preview(id, frozen) === null, refusal(id, frozen) !== null, id);
    assert.equal(preview(id, frozen), preview(id, frozen), id);
    assert.deepEqual(args, before, id);
  }
});

test('no move executes anything: child_process stubbed to a counter, zero calls', (t) => {
  const names = ['exec', 'execFile', 'execSync', 'execFileSync', 'spawn', 'spawnSync', 'fork'];
  let calls = 0;
  const saved = {};
  for (const n of names) {
    saved[n] = cp[n];
    cp[n] = () => { calls += 1; throw new Error(`executed ${n}`); };
  }
  t.after(() => { for (const n of names) cp[n] = saved[n]; });
  for (const [id, args] of Object.entries(VALID)) {
    preview(id, args);
    refusal(id, args);
  }
  preview('cc.say', { to: SEAT, text: 'pay invoice' });
  preview('agent.restart', { agent: 'bot' });
  assert.equal(calls, 0);
});

test('the piece sources never name child_process or a process launcher', () => {
  for (const rel of ['moves.mjs', 'bench.mjs']) {
    const src = readFileSync(new URL(`../pieces/moves/${rel}`, import.meta.url), 'utf8');
    assert.ok(!src.includes('child_process'), rel);
    assert.ok(!/\b(exec|execFile|execSync|spawn|spawnSync|fork)\s*\(|\beval\s*\(|\bFunction\s*\(|import\s*\(|createRequire/.test(src), rel);
  }
});
