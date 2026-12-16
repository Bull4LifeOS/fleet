// The movepanel piece (world_lab/pieces/movepanel): the preview panel for moves. A move shows its
// preview text as given, the four hard lines refuse before any preview, confirm exists only for the
// destructive subset, the audit line format is pinned, and the DOM view draws nothing at rest.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import cp from 'node:child_process';
import { moves } from '../pieces/moves/moves.mjs';
import {
  HARD_LINES, DESTRUCTIVE_MOVES, isDestructive, previewPanel, confirmPanel, panelRows, auditLine,
} from '../pieces/movepanel/panel.mjs';
import { renderMovePanel, createMovePanelView } from '../pieces/movepanel/view.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const ROW = snap.quests[0].id;
const SEAT = snap.units.find((u) => u.region === 'R4').id;
const PHONE = snap.units.find((u) => u.region === 'R5').id;
const MACHINE = snap.machines[0].id;
const JOB = snap.jobs.find((j) => j.region === 'R3').id;
const BRANCH = 'feat/moves-registry';
const SHA = 'a1b2c3d4e5f6';
const AT = '2026-12-16T00:00:00Z';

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

test('previewPanel shows the move and the moves preview exactly as rendered', () => {
  const p = previewPanel({ id: 'b4l_run.submit', args: VALID['b4l_run.submit'], at: AT, actor: 'tester' });
  assert.equal(p.id, 'b4l_run.submit');
  assert.equal(p.region, 'R6');
  assert.equal(p.tool, 'b4l_run');
  assert.equal(p.undo, 'b4l_run.cancel');
  assert.equal(p.state, 'preview');
  assert.equal(p.previewText, `b4l_run submit ${ROW}`);
  assert.equal(p.refusal, null);
  assert.equal(p.hardLine, null);
  assert.equal(p.destructive, false);
  assert.equal(p.canConfirm, false);
  assert.ok(Object.isFrozen(p));
  assert.equal('args' in p, false, 'the panel never retains caller args (planted values cannot leak)');
});

test('caller dry-run text is shown as given, but never for a refused move', () => {
  const shown = previewPanel({ id: 'b4l_run.log', args: VALID['b4l_run.log'], previewText: 'DRYRUN <b>raw</b> text' });
  assert.equal(shown.state, 'preview');
  assert.equal(shown.previewText, 'DRYRUN <b>raw</b> text');
  const refused = previewPanel({ id: 'cc.publish', args: VALID['cc.publish'], previewText: 'RAW SHOULD NOT SHOW' });
  assert.equal(refused.state, 'refused');
  assert.equal(refused.previewText, null);
  assert.ok(!JSON.stringify(refused).includes('RAW SHOULD NOT SHOW'));
  const multiline = previewPanel({ id: 'b4l_run.log', args: VALID['b4l_run.log'], previewText: 'line1\nline2' });
  assert.equal(multiline.previewText, 'line1\nline2', 'the preview itself stays verbatim');
  assert.ok(!multiline.audit.includes('\n'), 'the audit line stays one line');
  assert.ok(multiline.audit.endsWith(': line1 line2'), 'audit detail collapses control chars to spaces');
});

test('the four hard lines are refused before any preview', () => {
  const cases = [
    ['money', 'cc.say', { to: SEAT, text: 'send a payment today' }, 'hard line: money or a payment', 'send a payment'],
    ['key_value', 'b4l_run.submit', { row: ROW, api_key: 'zzzplant' }, 'hard line: a key value', 'zzzplant'],
    ['live_bot', 'agent.restart', { agent: 'bot' }, 'hard line: the live bot or its orders', 'bot'],
    ['public_post', 'cc.say', { to: SEAT, text: 'create a new account' }, 'hard line: a new public post or account', 'new account'],
  ];
  for (const [line, id, args, reason, planted] of cases) {
    const p = previewPanel({ id, args, at: AT, actor: 'tester' });
    assert.equal(p.state, 'refused', id);
    assert.equal(p.previewText, null, `${id} never previews`);
    assert.equal(p.refusal.code, 'hard_line', id);
    assert.equal(p.refusal.line, line, id);
    assert.equal(p.refusal.reason, reason, id);
    assert.equal(p.hardLine, line, id);
    assert.equal(p.canConfirm, false, id);
    assert.ok(!p.audit.includes(planted === 'bot' ? 'agent bot' : planted), `${id} audit echoes no planted value`);
    assert.ok(!JSON.stringify(p).includes(planted === 'bot' ? '"bot"' : planted), `${id} panel echoes no planted value`);
  }
  // the intrinsically refused move and the bot-region rule ride the same door
  const pub = previewPanel({ id: 'cc.publish', args: VALID['cc.publish'] });
  assert.equal(pub.refusal.line, 'public_post');
  assert.equal(pub.previewText, null);
  assert.deepEqual([...HARD_LINES], ['money', 'key_value', 'live_bot', 'public_post']);
});

test('confirm only when destructive: cancel land restart require it, the rest do not', () => {
  assert.deepEqual([...DESTRUCTIVE_MOVES], ['agent.restart', 'b4l_run.cancel', 'land']);
  assert.ok(Object.isFrozen(DESTRUCTIVE_MOVES));
  const byId = new Map(moves.map((m) => [m.id, m]));
  for (const id of DESTRUCTIVE_MOVES) {
    assert.ok(byId.has(id), `${id} is a registered move`);
    assert.equal(byId.get(id).hardLine, null, `${id} can preview`);
    assert.equal(isDestructive(id), true, id);
  }
  assert.equal(isDestructive('cc.publish'), false);
  assert.equal(isDestructive('nope.x'), false);
  assert.equal(isDestructive(null), false);
  const rows = panelRows(VALID);
  for (const row of rows) {
    const wantConfirm = DESTRUCTIVE_MOVES.includes(row.id);
    if (row.state === 'refused') {
      assert.equal(row.canConfirm, false, `${row.id} refused never confirms`);
      continue;
    }
    assert.equal(row.destructive, wantConfirm, row.id);
    assert.equal(row.canConfirm, wantConfirm, row.id);
    assert.equal(row.state, wantConfirm ? 'confirm-required' : 'preview', row.id);
  }
});

test('audit line format is pinned for preview, confirm-required, refused and confirmed', () => {
  const sub = previewPanel({ id: 'b4l_run.submit', args: VALID['b4l_run.submit'], at: AT, actor: 'tester' });
  assert.equal(sub.audit, `[${AT}] tester b4l_run.submit preview: b4l_run submit ${ROW}`);
  assert.equal(auditLine(sub), sub.audit);
  const land = previewPanel({ id: 'land', args: VALID.land, at: AT, actor: 'tester' });
  assert.equal(land.audit, `[${AT}] tester land confirm-required: land ${ROW} ${BRANCH}`);
  const refused = previewPanel({ id: 'b4l_run.submit', args: { row: 'pay invoice now' }, at: AT, actor: 'tester' });
  assert.equal(refused.audit, `[${AT}] tester b4l_run.submit refused: hard line: money or a payment`);
  const confirmed = confirmPanel(land, { at: '2026-12-16T01:00:00Z', actor: 'ops' });
  assert.equal(confirmed.state, 'confirmed');
  assert.equal(confirmed.canConfirm, false);
  assert.equal(confirmed.audit, `[2026-12-16T01:00:00Z] ops land confirmed: land ${ROW} ${BRANCH}`);
  assert.equal(auditLine(confirmed), confirmed.audit);
  const bare = previewPanel({ id: 'burst.on', args: {} });
  assert.equal(bare.audit, '[-] - burst.on preview: burst on', 'missing at/actor read as -, never invented');
  assert.equal(auditLine(null), '');
});

test('confirmPanel changes nothing unless the panel awaits confirm', () => {
  const ready = previewPanel({ id: 'b4l_run.submit', args: VALID['b4l_run.submit'] });
  assert.equal(confirmPanel(ready), ready, 'a plain preview cannot be confirmed');
  assert.equal(confirmPanel(ready, { at: AT, actor: 'ops' }), ready);
  const refused = previewPanel({ id: 'cc.publish', args: VALID['cc.publish'] });
  assert.equal(confirmPanel(refused), refused, 'a refused move cannot be confirmed');
  const land = previewPanel({ id: 'land', args: VALID.land, at: AT, actor: 'tester' });
  const confirmed = confirmPanel(land);
  assert.notEqual(confirmed, land);
  assert.equal(confirmed.at, AT, 'confirm keeps the panel clock when the host gives none');
  assert.equal(confirmed.actor, 'tester');
  assert.equal(confirmPanel(confirmed), confirmed, 'double confirm is a no-op');
  assert.equal(confirmPanel(null), null);
  assert.equal(confirmPanel('land'), null);
  assert.equal(land.state, 'confirm-required', 'the original panel is untouched');
});

test('unknown moves and bad or missing args refuse with no preview', () => {
  const unknown = previewPanel({ id: 'nope.x', args: {}, previewText: 'RAW' });
  assert.equal(unknown.state, 'refused');
  assert.equal(unknown.refusal.code, 'unknown_move');
  assert.equal(unknown.region, null);
  assert.equal(unknown.tool, null);
  assert.equal(unknown.previewText, null);
  assert.equal(unknown.audit, '[-] - nope.x refused: unknown move: nope.x');
  assert.equal(previewPanel({ id: 'land', args: null }).refusal.code, 'invalid_args');
  assert.equal(previewPanel({ id: 'land', args: [] }).refusal.code, 'invalid_args');
  const missing = previewPanel({ id: 'land', args: {} });
  assert.equal(missing.state, 'refused');
  assert.equal(missing.refusal.code, 'missing_arg');
  assert.equal(missing.previewText, null);
  assert.equal(previewPanel().state, 'refused');
});

test('panelRows covers the whole registry in order and ignores unknown ids', () => {
  const rows = panelRows(VALID);
  assert.equal(rows.length, moves.length);
  assert.deepEqual(rows.map((r) => r.id), moves.map((m) => m.id));
  const byId = new Map(rows.map((r) => [r.id, r]));
  assert.equal(byId.get('cc.publish').state, 'refused');
  assert.equal(byId.get('cc.publish').refusal.line, 'public_post');
  assert.equal(byId.get('land').state, 'confirm-required');
  assert.equal(byId.get('agent.wake').state, 'preview');
  for (const m of moves) {
    const row = byId.get(m.id);
    assert.equal(row.region, m.region, m.id);
    assert.equal(row.tool, m.tool, m.id);
    assert.equal(row.undo, m.undo, m.id);
    assert.equal(row.hardLine, row.refusal ? row.refusal.line : m.hardLine, m.id);
  }
  const extra = panelRows({ ...VALID, 'bogus.move': { row: ROW } });
  assert.equal(extra.length, moves.length, 'unknown ids in the args map are ignored');
  assert.ok(!extra.some((r) => r.id === 'bogus.move'));
  const bare = panelRows(null);
  assert.equal(bare.length, moves.length);
  // no args refuse every row that needs args; the two no-arg burst moves legitimately preview
  assert.deepEqual(
    bare.filter((r) => r.state !== 'refused').map((r) => r.id),
    ['burst.on', 'burst.off'],
  );
  assert.equal(panelRows().length, moves.length);
});

test('panelRows never throws: an args-map entry whose getter throws previews that move with no args', () => {
  const map = { ...VALID };
  Object.defineProperty(map, 'gpu_loop.pace', {
    enumerable: true,
    get() { throw new Error('unreadable args entry'); },
  });
  const rows = panelRows(map);
  assert.equal(rows.length, moves.length);
  assert.ok(Object.isFrozen(rows));
  assert.deepEqual(rows.map((r) => r.id), moves.map((m) => m.id));
  const byId = new Map(rows.map((r) => [r.id, r]));
  // an unreadable entry reads as a missing one: no args, so the schema refuses the move
  const paced = byId.get('gpu_loop.pace');
  assert.equal(paced.state, 'refused');
  assert.equal(paced.refusal.code, 'missing_arg');
  assert.equal(paced.previewText, null);
  assert.equal(paced.canConfirm, false);
  // every other row is exactly the row the good map gives
  const good = panelRows(VALID);
  for (let i = 0; i < moves.length; i += 1) {
    if (moves[i].id === 'gpu_loop.pace') continue;
    assert.deepEqual({ ...rows[i] }, { ...good[i] }, moves[i].id);
  }
  // reading the caller's map never mutates it
  assert.deepEqual(Object.keys(map), Object.keys(VALID));
});

test('panelRows never throws: args whose getter throws preview that move with no args', () => {
  const args = {};
  Object.defineProperty(args, 'machine', {
    enumerable: true,
    get() { throw new Error('unreadable arg value'); },
  });
  const rows = panelRows({ ...VALID, 'gpu_loop.pace': args });
  assert.equal(rows.length, moves.length);
  const byId = new Map(rows.map((r) => [r.id, r]));
  const paced = byId.get('gpu_loop.pace');
  assert.equal(paced.state, 'refused');
  assert.equal(paced.refusal.code, 'missing_arg');
  // the planted text reaches no row, its panel or its audit
  for (const r of rows) assert.ok(!JSON.stringify(r).includes('unreadable'), r.id);
  // a no-arg move with unreadable args still previews with no args, like a missing entry
  const burstArgs = Object.defineProperty({}, 'x', {
    enumerable: true,
    get() { throw new Error('unreadable arg value'); },
  });
  const bare = new Map(panelRows({ ...VALID, 'burst.on': burstArgs }).map((r) => [r.id, r]));
  assert.equal(bare.get('burst.on').state, 'preview');
  assert.equal(bare.get('burst.on').previewText, 'burst on');
  assert.equal(bare.get('land').state, 'confirm-required');
});

test('previewPanel never mutates caller args, frozen or not', () => {
  const frozen = Object.freeze({ row: ROW });
  const p = previewPanel({ id: 'b4l_run.submit', args: frozen });
  assert.equal(p.state, 'preview');
  assert.deepEqual(frozen, { row: ROW });
  const nested = { to: SEAT, text: 'hello there' };
  previewPanel({ id: 'cc.say', args: nested });
  assert.deepEqual(nested, { to: SEAT, text: 'hello there' });
});

// --- DOM view on a hand-rolled fake document (no DOM library in this repo; rest.test.mjs precedent) ---

class FakeEl {
  constructor(tag) {
    this.tagName = tag.toUpperCase();
    this.children = [];
    this.attributes = {};
    this.className = '';
    this._text = '';
    this.listeners = {};
  }
  set textContent(v) { this._text = String(v); this.children = []; }
  get textContent() { return this._text + this.children.map((c) => c.textContent).join(''); }
  appendChild(c) { this.children.push(c); return c; }
  setAttribute(k, v) { this.attributes[k] = String(v); }
  getAttribute(k) { return k in this.attributes ? this.attributes[k] : null; }
  addEventListener(name, fn) { (this.listeners[name] ??= []).push(fn); }
  click() { for (const fn of this.listeners.click ?? []) fn({ type: 'click' }); }
}
const fakeDocument = () => ({ createElement: (tag) => new FakeEl(tag) });
function findAll(el, tag, out = []) {
  if (el.tagName === tag) out.push(el);
  for (const c of el.children) findAll(c, tag, out);
  return out;
}
function manualScheduler() {
  const queue = new Map();
  let next = 1;
  return {
    requestFrame(cb) { const id = next++; queue.set(id, cb); return id; },
    cancelFrame(id) { queue.delete(id); },
    tick() { const cbs = [...queue.values()]; queue.clear(); for (const cb of cbs) cb(0); return cbs.length; },
    get pending() { return queue.size; },
  };
}

test('the DOM view shows the confirm button only for a destructive preview', () => {
  const doc = fakeDocument();
  const container = doc.createElement('div');
  const land = previewPanel({ id: 'land', args: VALID.land, at: AT, actor: 'tester' });
  renderMovePanel(doc, container, land);
  assert.ok(container.textContent.includes('land'));
  assert.ok(container.textContent.includes(`land ${ROW} ${BRANCH}`));
  assert.ok(container.textContent.includes(land.audit));
  const buttons = findAll(container, 'BUTTON');
  assert.equal(buttons.length, 1);
  assert.equal(buttons[0].textContent, 'Confirm');
  assert.equal(findAll(container, 'PRE').length, 1);
  assert.equal(findAll(container, 'PRE')[0].textContent, `land ${ROW} ${BRANCH}`);

  const plain = previewPanel({ id: 'b4l_run.submit', args: VALID['b4l_run.submit'] });
  renderMovePanel(doc, container, plain);
  assert.equal(findAll(container, 'BUTTON').length, 0, 'a reversible move gets no confirm button');
  assert.equal(findAll(container, 'PRE')[0].textContent, plain.previewText);

  const refused = previewPanel({ id: 'land', args: { row: ROW, branch: BRANCH, api_key: 'zzzplant' }, previewText: 'RAW' });
  renderMovePanel(doc, container, refused);
  assert.equal(findAll(container, 'BUTTON').length, 0, 'a refused move gets no confirm button');
  assert.equal(findAll(container, 'PRE').length, 0, 'a refused move renders no preview element');
  assert.ok(container.textContent.includes('hard line: a key value'));
  assert.ok(!container.textContent.includes('zzzplant'), 'the planted value never reaches the DOM');
  assert.ok(!container.textContent.includes('RAW'));
});

test('a confirm click only reports to the host; the view runs nothing itself', () => {
  const doc = fakeDocument();
  const container = doc.createElement('div');
  const land = previewPanel({ id: 'land', args: VALID.land });
  const seen = [];
  renderMovePanel(doc, container, land, { onConfirm: (p) => seen.push(p) });
  const [button] = findAll(container, 'BUTTON');
  button.click();
  assert.deepEqual(seen, [land]);
  const bare = doc.createElement('div');
  renderMovePanel(doc, bare, land); // no host callback: the click is a harmless no-op
  findAll(bare, 'BUTTON')[0].click();
  assert.equal(seen.length, 1);
});

test('at rest the view schedules no frame and draws nothing', () => {
  const doc = fakeDocument();
  const container = doc.createElement('div');
  const sched = manualScheduler();
  const view = createMovePanelView({
    document: doc, container, requestFrame: sched.requestFrame, cancelFrame: sched.cancelFrame,
  });
  assert.equal(sched.pending, 0);
  assert.equal(sched.tick(), 0, 'no update, no frame runs');
  assert.equal(view.stats().renders, 0);
  const submit = previewPanel({ id: 'b4l_run.submit', args: VALID['b4l_run.submit'] });
  const land = previewPanel({ id: 'land', args: VALID.land });
  const wake = previewPanel({ id: 'agent.wake', args: VALID['agent.wake'] });
  view.update(submit);
  view.update(land);
  view.update(wake);
  assert.equal(sched.pending, 1, 'three updates coalesce into one frame');
  assert.equal(view.stats().renders, 0, 'nothing draws before the frame');
  assert.equal(sched.tick(), 1);
  assert.equal(view.stats().renders, 1);
  assert.ok(container.textContent.includes('agent.wake'), 'the latest panel wins');
  assert.equal(sched.tick(), 0, 'at rest no further frame is scheduled');
  assert.equal(view.stats().renders, 1);
  view.update(land);
  assert.equal(sched.pending, 1);
  view.destroy();
  assert.equal(sched.pending, 0, 'destroy cancels the pending frame');
  assert.equal(sched.tick(), 0);
  assert.equal(view.stats().renders, 1, 'a destroyed view draws nothing more');
  assert.equal(view.update(wake), false, 'update after destroy is refused');
});

test('the view validates its injected document, container and callbacks', () => {
  const doc = fakeDocument();
  const container = doc.createElement('div');
  const sched = manualScheduler();
  assert.throws(() => createMovePanelView({ container, requestFrame: sched.requestFrame }), TypeError);
  assert.throws(() => createMovePanelView({ document: {}, container, requestFrame: sched.requestFrame }), TypeError);
  assert.throws(() => createMovePanelView({ document: doc, requestFrame: sched.requestFrame }), TypeError);
  assert.throws(() => createMovePanelView({ document: doc, container, requestFrame: 'x' }), TypeError);
  assert.throws(() => createMovePanelView({ document: doc, container, requestFrame: sched.requestFrame, onConfirm: 'x' }), TypeError);
  assert.throws(() => renderMovePanel(null, container, null), TypeError);
  assert.throws(() => renderMovePanel(doc, null, null), TypeError);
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
  const doc = fakeDocument();
  const container = doc.createElement('div');
  for (const row of panelRows(VALID)) renderMovePanel(doc, container, row);
  const land = previewPanel({ id: 'land', args: VALID.land });
  renderMovePanel(doc, container, confirmPanel(land), { onConfirm: () => { calls += 100; } });
  findAll(container, 'BUTTON'); // a confirmed panel renders no button to click
  assert.equal(calls, 0);
});

test('the panel piece sources never name a process launcher', () => {
  for (const name of ['panel.mjs', 'view.mjs', 'bench.mjs']) {
    const src = readFileSync(new URL(`../pieces/movepanel/${name}`, import.meta.url), 'utf8');
    assert.ok(!src.includes('child_process'), name);
    assert.ok(!/\b(exec|execFile|execSync|spawn|spawnSync|fork)\s*\(|\beval\s*\(|\bFunction\s*\(|import\s*\(|createRequire/.test(src), name);
  }
});
