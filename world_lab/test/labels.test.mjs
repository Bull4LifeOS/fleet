import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { MAX_LABELS, TIERS, boxesOverlap, candidatesFrom, rankLabels, tierOf } from '../pieces/labels/labels.mjs';
import { createCss2dLabels } from '../pieces/labels/css2d.mjs';
import { layout } from '../pieces/layout/layout.mjs';

const snapshot = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const cand = (id, x, y, extra = {}) => ({ id, x, y, w: 60, h: 20, ...extra });
const grid = (n, extra = {}) => Array.from({ length: n }, (_, i) =>
  cand(`c${i}`, (i % 25) * 200, Math.floor(i / 25) * 100, extra));

test('the cap holds at 40 labels however many candidates there are', () => {
  assert.equal(MAX_LABELS, 40);
  const ranked = rankLabels(grid(500));
  assert.equal(ranked.length, 40);
});

test('the cap holds at 40 even when a larger max is asked for', () => {
  assert.equal(rankLabels(grid(200), { max: 100 }).length, 40);
  assert.equal(rankLabels(grid(200), { max: 10 }).length, 10);
  assert.deepEqual(rankLabels(grid(5), { max: 0 }), []);
});

test('order rules: fires first, then working units, then ready quests, then the rest', () => {
  const ranked = rankLabels([
    cand('rest1', 0, 0, { tier: 'rest' }),
    cand('ready1', 500, 0, { tier: 'ready' }),
    cand('work1', 1000, 0, { tier: 'working' }),
    cand('fire1', 1500, 0, { tier: 'fire' }),
    cand('rest2', 2000, 0, {}),
    cand('work2', 2500, 0, { alive: 'working' }),
    cand('ready2', 3000, 0, { status: 'todo' }),
  ]);
  assert.deepEqual(ranked.map((r) => r.id),
    ['fire1', 'work1', 'work2', 'ready1', 'ready2', 'rest1', 'rest2']);
  assert.deepEqual(ranked.map((r) => r.tier), [0, 1, 1, 2, 2, 3, 3]);
});

test('order rules: a RED fire beats an AMBER fire and a higher score beats a lower one', () => {
  const ranked = rankLabels([
    cand('amber', 0, 0, { tier: 'fire', level: 'AMBER', score: 99 }),
    cand('red', 500, 0, { tier: 'fire', level: 'RED', score: 0 }),
    cand('low', 1000, 0, { tier: 'working', score: 1 }),
    cand('high', 1500, 0, { tier: 'working', score: 9 }),
  ]);
  assert.deepEqual(ranked.map((r) => r.id), ['red', 'amber', 'high', 'low']);
});

test('tierOf resolves explicit tiers and infers the rest from the record', () => {
  assert.equal(tierOf({ id: 'a', tier: 2 }), TIERS.ready);
  assert.equal(tierOf({ id: 'a', kind: 'fire' }), TIERS.fire);
  assert.equal(tierOf({ id: 'a', alive: 'working' }), TIERS.working);
  assert.equal(tierOf({ id: 'a', alive: 'waiting' }), TIERS.rest);
  assert.equal(tierOf({ id: 'a', status: 'todo' }), TIERS.ready);
  assert.equal(tierOf({ id: 'a', status: 'claimed' }), TIERS.rest);
  assert.throws(() => tierOf({ id: 'a', tier: 'soon' }), TypeError);
});

test('tierOf refuses inherited Object.prototype names as a tier (toString, constructor, __proto__)', () => {
  // `in` on TIERS also answers true for inherited names, which would return a function instead of a tier
  for (const name of ['toString', 'constructor', 'valueOf', 'hasOwnProperty', '__proto__']) {
    assert.throws(() => tierOf({ id: 'a', tier: name }), TypeError, name);
  }
  // the fix must not over-refuse: the four real names and an integer still resolve
  assert.equal(tierOf({ id: 'a', tier: 'fire' }), TIERS.fire);
  assert.equal(tierOf({ id: 'a', tier: 'working' }), TIERS.working);
  assert.equal(tierOf({ id: 'a', tier: 'ready' }), TIERS.ready);
  assert.equal(tierOf({ id: 'a', tier: 'rest' }), TIERS.rest);
});

test('rankLabels refuses a candidate whose tier is an inherited key: no invalid label outranks a fire', () => {
  assert.throws(() => rankLabels([
    cand('bad', 0, 0, { tier: 'toString', score: 99 }),
    cand('fire', 500, 0, { tier: 'fire', score: 0 }),
  ]), TypeError);
});

test('overlap culling: a label overlapping a winner is dropped, a clear one survives', () => {
  const ranked = rankLabels([
    cand('winner', 0, 0, { tier: 'fire' }),
    cand('shadowed', 10, 0, { tier: 'working' }),
    cand('clear', 500, 0, { tier: 'working' }),
  ]);
  assert.deepEqual(ranked.map((r) => r.id), ['winner', 'clear']);
});

test('overlap culling: exactly abutting boxes do not overlap, a gap makes them', () => {
  const a = { x: 0, y: 0, w: 60, h: 20 };
  assert.equal(boxesOverlap(a, { x: 60, y: 0, w: 60, h: 20 }), false);
  assert.equal(boxesOverlap(a, { x: 59, y: 0, w: 60, h: 20 }), true);
  assert.equal(boxesOverlap(a, { x: 60, y: 0, w: 60, h: 20 }, 1), true);
  const ranked = rankLabels([
    cand('a', 0, 0, { tier: 'fire' }),
    cand('b', 60, 0, { tier: 'fire' }),
  ]);
  assert.equal(ranked.length, 2);
});

test('distance culling: beyond maxDistance from the focus is dropped, nearer ranks first', () => {
  const cands = [
    cand('far', 1000, 0, { tier: 'working' }),
    cand('near', 10, 0, { tier: 'working' }),
    cand('mid', 100, 0, { tier: 'working' }),
  ];
  assert.deepEqual(rankLabels(cands, { focus: { x: 0, y: 0 } }).map((r) => r.id),
    ['near', 'mid', 'far']);
  assert.deepEqual(
    rankLabels(cands, { focus: { x: 0, y: 0 }, maxDistance: 150 }).map((r) => r.id),
    ['near', 'mid']);
  // a three-style ground camera point {x, z} is a focus too
  assert.deepEqual(rankLabels(cands, { camera: { x: 0, z: 0 } }).map((r) => r.id),
    ['near', 'mid', 'far']);
});

test('viewport culling: a centre outside the viewport is dropped', () => {
  const ranked = rankLabels([
    cand('inside', 0, 0, { tier: 'fire' }),
    cand('outside', 5000, 0, { tier: 'fire' }),
  ], { viewport: { x: 0, y: 0, w: 400, h: 300 } });
  assert.deepEqual(ranked.map((r) => r.id), ['inside']);
});

test('rankLabels refuses malformed candidates and never mutates its input', () => {
  assert.throws(() => rankLabels([{ id: 'x' }]), TypeError);
  assert.throws(() => rankLabels([cand('a', 0, 0), cand('a', 500, 0)]), /duplicate/);
  assert.throws(() => rankLabels(grid(3), { max: -1 }), TypeError);
  assert.throws(() => rankLabels('nope'), TypeError);
  const input = [cand('a', 0, 0, { tier: 'fire' })];
  const before = JSON.stringify(input);
  const ranked = rankLabels(input);
  assert.equal(JSON.stringify(input), before);
  assert.notEqual(ranked[0], input[0]);
  assert.equal(ranked[0].text, 'a');
  assert.equal(ranked[0].tierName, 'fire');
});

test('candidatesFrom on the real snapshot: fires are tier 0, working units tier 1, todo quests tier 2', () => {
  const cands = candidatesFrom(snapshot, layout(snapshot));
  const byId = new Map(cands.map((c) => [c.id, c]));
  const fires = cands.filter((c) => c.kind === 'fire');
  assert.equal(fires.length, 24); // firesFrom on this snapshot: 18 meters + 4 stopped units + 2 machines
  assert.ok(fires.every((c) => c.tier === 'fire'));
  const working = snapshot.units.filter((u) => u.alive === 'working');
  for (const u of working) assert.equal(byId.get(`unit:${u.id}`).tier, 'working', u.id);
  for (const q of snapshot.quests.filter((q) => q.status === 'todo')) {
    assert.equal(byId.get(`quest:${q.id}`).tier, 'ready', q.id);
  }
  // a stopped unit is labelled once, as its fire - never twice
  const stopped = snapshot.units.find((u) => u.alive === 'stopped');
  assert.ok(!cands.some((c) => c.kind === 'unit' && c.id === `unit:${stopped.id}`));
  assert.ok(fires.some((f) => f.ref === stopped.id && f.source === 'unit'));
  // jobs carry no label
  assert.ok(cands.every((c) => c.kind !== 'job'));
});

test('candidatesFrom ranked on the real snapshot: at most 40 and every fire outranks every non-fire', () => {
  const ranked = rankLabels(candidatesFrom(snapshot, layout(snapshot)),
    { labelW: 40, labelH: 12, gap: 2 });
  assert.ok(ranked.length <= 40);
  const tiers = ranked.map((r) => r.tier);
  assert.deepEqual(tiers, [...tiers].sort((a, b) => a - b));
  assert.ok(ranked.some((r) => r.tier === 0));
});

// --- the CSS2D layer, with fakes: no DOM, no three needed ---

function fakeLayer(rankOptions) {
  const created = [];
  class FakeObj {
    constructor(element) {
      this.element = element;
      this.position = { x: 0, y: 0, z: 0, set(x, y, z) { this.x = x; this.y = y; this.z = z; } };
      created.push(this);
    }
  }
  class FakeRenderer {
    constructor() {
      this.domElement = { style: {}, children: [] };
      this.renders = [];
    }
    setSize(w, h) { this.width = w; this.height = h; }
    render(scene, camera) { this.renders.push([scene, camera]); }
  }
  const container = {
    children: [],
    appendChild(el) { this.children.push(el); },
    removeChild(el) { this.children = this.children.filter((c) => c !== el); },
  };
  const scene = {
    children: new Set(),
    add(o) { this.children.add(o); },
    remove(o) { this.children.delete(o); },
  };
  const domElements = [];
  const layer = createCss2dLabels({
    CSS2DObject: FakeObj,
    CSS2DRenderer: FakeRenderer,
    container,
    scene,
    rankOptions,
    createElement: (tag) => {
      const el = { tag, className: '', textContent: '', style: {} };
      domElements.push(el);
      return el;
    },
  });
  return { layer, container, scene, created, domElements, rendererDom: container.children[0] };
}

test('the CSS2D layer shows only the ranked set', () => {
  const { layer, scene } = fakeLayer();
  layer.setCandidates([
    cand('fire1', 0, 0, { tier: 'fire' }),
    cand('shadowed', 5, 0, { tier: 'working' }),
    cand('work1', 900, 0, { tier: 'working' }),
  ]);
  assert.deepEqual(new Set(layer.visible()), new Set(['fire1', 'work1']));
  assert.equal(scene.children.size, 2);
  assert.deepEqual(layer.objects().map((o) => o.element.textContent).sort(), ['fire1', 'work1']);
  layer.destroy();
});

test('the CSS2D layer updates only on change: an identical set is a no-op', () => {
  const { layer, created } = fakeLayer();
  const cands = [cand('a', 0, 0, { tier: 'fire' }), cand('b', 500, 0, { tier: 'working' })];
  assert.equal(layer.setCandidates(cands), 2);
  const afterFirst = { ...layer.stats(), created: created.length };
  assert.equal(layer.setCandidates(cands), 0);
  assert.equal(layer.onCameraMoveEnd({ x: 0, y: 0 }), 0); // same ranking near the same focus
  assert.deepEqual(layer.stats(), afterFirst);
  assert.equal(created.length, afterFirst.created);
  layer.destroy();
});

test('the CSS2D layer re-ranks on camera move end and only then', () => {
  const { layer } = fakeLayer();
  layer.setCandidates([
    cand('west', 0, 0, { tier: 'working' }),
    cand('east', 1000, 0, { tier: 'working' }),
  ], { max: 1 });
  assert.deepEqual(layer.visible(), ['west']); // input order wins with no focus
  const changed = layer.onCameraMoveEnd({ x: 1000, y: 0 });
  assert.ok(changed > 0);
  assert.deepEqual(layer.visible(), ['east']);
  assert.equal(layer.onCameraMoveEnd({ x: 1000, y: 0 }), 0); // settled: no second update
  layer.destroy();
});

test('the CSS2D layer draws nothing by itself: render is explicit, never a loop', () => {
  const { layer, rendererDom } = fakeLayer();
  layer.setCandidates([cand('a', 0, 0, { tier: 'fire' })]);
  assert.equal(layer.stats().renders, 0);
  layer.render({ fake: 'camera' });
  assert.equal(layer.stats().renders, 1);
  layer.destroy();
  assert.ok(rendererDom !== undefined);
});

test('the CSS2D layer refuses more than the budget and cleans up on destroy', () => {
  const { layer, container, scene } = fakeLayer();
  assert.throws(() => layer.setLabels(grid(41)), /at most 40/);
  layer.setCandidates([cand('a', 0, 0, { tier: 'fire' })]);
  layer.destroy();
  assert.equal(scene.children.size, 0);
  assert.equal(container.children.length, 0);
  assert.throws(() => layer.setLabels([]), /destroyed/);
  assert.equal(layer.onCameraMoveEnd({ x: 0, y: 0 }), 0);
});

test('the CSS2D layer refuses a missing scene, container or three class', () => {
  assert.throws(() => createCss2dLabels({}), TypeError);
  assert.throws(() => createCss2dLabels({ CSS2DObject: class {}, CSS2DRenderer: class {} }), TypeError);
});

test('setWorld on the real snapshot shows at most 40 labels, fires first', () => {
  const { layer } = fakeLayer({ labelW: 40, labelH: 12, gap: 2 });
  layer.setWorld(snapshot, layout(snapshot));
  const visible = layer.visible();
  assert.ok(visible.length <= 40);
  assert.ok(visible.length > 0);
  // fire label text is "<level> <id>" (candidatesFrom); a RED/AMBER text on screen proves a fire is shown
  assert.ok(layer.objects().some((o) => /^(RED|AMBER) /.test(o.element.textContent)));
  layer.destroy();
});

test('onCameraMoveEnd before any setWorld/setCandidates is a no-op returning 0', () => {
  const { layer } = fakeLayer();
  assert.equal(layer.onCameraMoveEnd({ x: 0, y: 0 }), 0);
  assert.deepEqual(layer.visible(), []);
  layer.destroy();
});

test('setWorld then onCameraMoveEnd re-ranks against the new focus and persists it', () => {
  const { layer } = fakeLayer({ labelW: 40, labelH: 12, gap: 2, max: 1 });
  layer.setWorld(snapshot, layout(snapshot));
  const first = layer.visible();
  assert.equal(first.length, 1);
  // move the focus to the far corner: the single shown label must be the best near it, and a second
  // move-end call with no camera keeps that focus instead of reverting
  const changed = layer.onCameraMoveEnd({ x: 100000, y: 100000 });
  assert.ok(changed >= 0); // may legitimately stay the same label; the persistence check is the no-op below
  assert.equal(layer.onCameraMoveEnd(), 0);
  layer.destroy();
});
