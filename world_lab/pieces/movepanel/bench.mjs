// Bench for piece movepanel: one JSON line {"piece": "movepanel", ...}.
// Workload: render 50 previews (cycling the 16 renderable moves with args from the real
// snapshot) through the DOM view on a manual frame scheduler, then one pass of hard-line
// plants. Run: node pieces/movepanel/bench.mjs   (from world_lab/)
// The guard throws instead of printing a rate when a clean preview does not render, a plant
// previews, the planted value reaches the DOM, or any frame is scheduled at rest.
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { moves } from '../moves/moves.mjs';
import { previewPanel } from './panel.mjs';
import { createMovePanelView, renderMovePanel } from './view.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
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

const PLANTS = [
  ['b4l_run.submit', { row: 'pay invoice now' }],
  ['b4l_run.submit', { row: ROW, api_key: 'zzzplant' }],
  ['agent.restart', { agent: 'bot' }],
  ['cc.say', { to: SEAT, text: 'place an order now' }],
  ['cc.publish', { text: 'hello there' }],
  ['cc.say', { to: SEAT, text: 'create a new account' }],
];

// Minimal fake document and manual scheduler: enough DOM for the view, no browser (bench-local).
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
  addEventListener(name, fn) { (this.listeners[name] ??= []).push(fn); }
}
const doc = { createElement: (tag) => new FakeEl(tag) };
const queue = new Map();
let nextId = 1;
const scheduler = {
  requestFrame(cb) { const id = nextId++; queue.set(id, cb); return id; },
  cancelFrame(id) { queue.delete(id); },
  tick() { const cbs = [...queue.values()]; queue.clear(); for (const cb of cbs) cb(0); return cbs.length; },
  get pending() { return queue.size; },
};

const container = doc.createElement('div');
const view = createMovePanelView({
  document: doc, container, requestFrame: scheduler.requestFrame, cancelFrame: scheduler.cancelFrame,
});
if (scheduler.pending !== 0 || scheduler.tick() !== 0 || view.stats().renders !== 0) {
  throw new Error('bench guard: the view scheduled a frame before any update');
}

const renderable = moves.filter((m) => !m.hardLine);
const PREVIEWS = 50;
const started = performance.now();
for (let i = 0; i < PREVIEWS; i += 1) {
  const move = renderable[i % renderable.length];
  const panel = previewPanel({ id: move.id, args: VALID[move.id], at: AT, actor: 'bench' });
  if (panel.state === 'refused' || panel.previewText === null) {
    throw new Error(`bench guard: clean move ${move.id} did not preview`);
  }
  view.update(panel);
  if (scheduler.tick() !== 1) throw new Error(`bench guard: preview ${i} scheduled no frame`);
  if (!container.textContent.includes(panel.previewText) || !container.textContent.includes(panel.audit)) {
    throw new Error(`bench guard: preview ${i} (${move.id}) did not render its text and audit`);
  }
}

const FORBIDDEN = ['pay invoice now', 'zzzplant', 'place an order now', 'hello there', 'create a new account', 'agent bot'];
let refusals = 0;
for (const [id, args] of PLANTS) {
  const panel = previewPanel({ id, args, at: AT, actor: 'bench' });
  if (panel.state !== 'refused' || panel.previewText !== null) {
    throw new Error(`bench guard: hard-line plant for ${id} was not refused`);
  }
  renderMovePanel(doc, container, panel);
  for (const bad of FORBIDDEN) {
    if (container.textContent.includes(bad)) {
      throw new Error(`bench guard: planted text ${JSON.stringify(bad)} reached the DOM`);
    }
  }
  refusals += 1;
}

const framesAtRest = scheduler.tick();
if (framesAtRest !== 0 || scheduler.pending !== 0) {
  throw new Error('bench guard: frames were scheduled at rest');
}
const stats = view.stats();
if (stats.renders !== PREVIEWS || stats.framesScheduled !== PREVIEWS) {
  throw new Error('bench guard: render/frame counts drifted');
}
view.destroy();

const ms = performance.now() - started;
console.log(JSON.stringify({
  piece: 'movepanel',
  previews: PREVIEWS,
  renders: stats.renders,
  frames_scheduled: stats.framesScheduled,
  frames_at_rest: framesAtRest,
  refusals,
  moves: moves.length,
  ms: Number(ms.toFixed(2)),
  ms_per_preview: Number((ms / PREVIEWS).toFixed(4)),
}));
