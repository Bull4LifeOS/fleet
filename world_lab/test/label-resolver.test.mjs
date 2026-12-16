import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {
  DEFAULT_LABEL_H,
  DEFAULT_LABEL_W,
  DEFAULT_MAX_NUDGE,
  resolveLabelCollisions,
} from '../pieces/label-resolver/label-resolver.mjs';
import { candidatesFrom, rankLabels } from '../pieces/labels/labels.mjs';
import { layout } from '../pieces/layout/layout.mjs';

const snapshot = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const cand = (id, x, y, extra = {}) => ({ id, x, y, w: 60, h: 20, ...extra });

// Independent overlap check (the budget piece's definition, re-derived here so a
// resolver bug cannot hide behind the resolver's own geometry): centre-based
// boxes, touching edges do not overlap.
const overlaps = (a, b) =>
  Math.abs(a.x - b.x) * 2 < a.w + b.w && Math.abs(a.y - b.y) * 2 < a.h + b.h;

function assertPairwiseNonOverlapping(placed, msg = '') {
  for (let i = 0; i < placed.length; i += 1) {
    for (let j = i + 1; j < placed.length; j += 1) {
      assert.equal(overlaps(placed[i], placed[j]), false,
        `${msg} ${placed[i].id} overlaps ${placed[j].id}`);
    }
  }
}

function assertWithinNudge(result, maxNudge) {
  for (const p of result.placed) {
    assert.ok(Number.isFinite(p.dx) && Number.isFinite(p.dy), `${p.id} carries dx/dy`);
    assert.equal(p.x - p.anchorX, p.dx, `${p.id} dx agrees with x - anchorX`);
    assert.equal(p.y - p.anchorY, p.dy, `${p.id} dy agrees with y - anchorY`);
    assert.ok(Math.abs(p.nudge - Math.hypot(p.dx, p.dy)) < 1e-9, `${p.id} nudge is |d|`);
    assert.ok(p.nudge <= maxNudge + 1e-9, `${p.id} nudge ${p.nudge} exceeds ${maxNudge}`);
  }
}

test('a clear label places at its anchor with zero nudge and carries its budget fields', () => {
  const r = resolveLabelCollisions([
    cand('a', 100, 50, { text: 'A label', tier: 'working', score: 7 }),
  ]);
  assert.deepEqual(r.counts, { in: 1, placed: 1, droppedByCollision: 0 });
  assert.deepEqual(r.droppedByCollision, []);
  const p = r.placed[0];
  assert.equal(p.id, 'a');
  assert.equal(p.text, 'A label');
  assert.deepEqual([p.x, p.y], [100, 50]);
  assert.deepEqual([p.anchorX, p.anchorY], [100, 50]);
  assert.deepEqual([p.dx, p.dy, p.nudge], [0, 0, 0]);
  assert.deepEqual([p.w, p.h], [60, 20]);
  assert.equal(p.tier, 1);
  assert.equal(p.tierName, 'working');
  assert.equal(p.score, 7);
  assert.equal(p.priorityRank, 0);
  assert.equal(p.index, 0);
});

test('placed labels are pairwise non-overlapping in a full cluster of 40 at one anchor', () => {
  const cluster = Array.from({ length: 40 }, (_, i) =>
    cand(`c${i}`, 0, 0, { w: 96, h: 22, tier: 'working', score: 100 - i }));
  const r = resolveLabelCollisions(cluster, { maxNudge: 48 });
  assert.equal(r.counts.in, 40);
  assert.equal(r.counts.placed + r.counts.droppedByCollision, 40);
  assertPairwiseNonOverlapping(r.placed, 'cluster:');
  assertWithinNudge(r, 48);
  // 96-wide boxes can only stack vertically inside 48: anchors 0, -22, +22, -44, +44.
  assert.deepEqual(r.placed.map((p) => p.id), ['c0', 'c1', 'c2', 'c3', 'c4']);
  assert.deepEqual(r.placed.map((p) => [p.dx, p.dy]),
    [[0, 0], [0, -22], [0, 22], [0, -44], [0, 44]]);
  assert.equal(r.droppedByCollision.length, 35);
  assert.deepEqual(r.droppedByCollision.map((d) => d.id),
    Array.from({ length: 35 }, (_, i) => `c${i + 5}`));
  assert.ok(r.droppedByCollision.every((d) => d.reason === 'dropped-by-collision'));
});

test('a chain of overlapping labels all place within the max nudge pairwise non-overlapping', () => {
  const chain = Array.from({ length: 6 }, (_, i) =>
    cand(`ch${i}`, i * 30, 0, { tier: 'working', score: 60 - i * 10 }));
  const r = resolveLabelCollisions(chain, { maxNudge: 25 });
  assert.equal(r.counts.placed, 6);
  assert.equal(r.counts.droppedByCollision, 0);
  assertPairwiseNonOverlapping(r.placed, 'chain:');
  assertWithinNudge(r, 25);
  // Odd labels hop one label-height (20) sideways; even ones keep their anchor.
  assert.deepEqual(r.placed.map((p) => [p.x, p.y]),
    [[0, 0], [30, -20], [60, 0], [90, -20], [120, 0], [150, -20]]);
});

test('every placed label is within maxNudge and labels beyond it are dropped-by-collision named by id', () => {
  const r = resolveLabelCollisions([
    cand('winner', 0, 0, { tier: 'fire', score: 5 }),
    cand('shadowed', 10, 0, { tier: 'working', score: 9, dx: 99, dy: 88, nudge: 77 }),
    cand('far-clear', 500, 0, { tier: 'rest', score: 0 }),
  ], { maxNudge: 5 });
  assertWithinNudge(r, 5);
  assert.deepEqual(r.placed.map((p) => p.id), ['winner', 'far-clear']);
  assert.deepEqual(r.droppedByCollision.map((d) => d.id), ['shadowed']);
  assert.deepEqual(r.counts, { in: 3, placed: 2, droppedByCollision: 1 });
  const d = r.droppedByCollision[0];
  assert.equal(d.reason, 'dropped-by-collision');
  assert.deepEqual([d.anchorX, d.anchorY], [10, 0]);
  assert.equal(d.tierName, 'working');
  assert.equal('dx' in d, false); // not placed anywhere: no zero-nudge fiction,
  assert.equal('dy' in d, false); // and no stale dx/dy/nudge carried in on the input
  assert.equal('nudge' in d, false);
  // The default budget is the stated DEFAULT_MAX_NUDGE and binds when unasked.
  assert.equal(DEFAULT_MAX_NUDGE, 48);
  const unasked = resolveLabelCollisions([
    cand('top', 0, 0, { tier: 'fire' }),
    cand('next', 0, 0, { tier: 'working' }),
  ]);
  assertWithinNudge(unasked, DEFAULT_MAX_NUDGE);
});

test('priority inversion: a fire listed last beats a rest label listed first for the spot', () => {
  const low = cand('low-rest', 0, 0, { tier: 'rest', score: 99 });
  const high = cand('high-fire', 10, 0, { tier: 'fire', score: 0 });
  for (const input of [[low, high], [high, low]]) {
    const r = resolveLabelCollisions(input, { maxNudge: 5 });
    assert.deepEqual(r.placed.map((p) => p.id), ['high-fire']);
    assert.deepEqual([r.placed[0].x, r.placed[0].y], [10, 0]); // the spot itself, unmoved
    assert.deepEqual(r.droppedByCollision.map((d) => d.id), ['low-rest']);
    assert.deepEqual(r.counts, { in: 2, placed: 1, droppedByCollision: 1 });
  }
});

test('priority inversion: RED beats AMBER regardless of score or input order', () => {
  const amber = cand('amber', 0, 0, { tier: 'fire', level: 'AMBER', score: 99 });
  const red = cand('red', 5, 0, { tier: 'fire', level: 'RED', score: 0 });
  for (const input of [[amber, red], [red, amber]]) {
    const r = resolveLabelCollisions(input, { maxNudge: 5 });
    assert.deepEqual(r.placed.map((p) => p.id), ['red']);
    assert.deepEqual(r.droppedByCollision.map((d) => d.id), ['amber']);
  }
});

test('same input twice gives identical placement and does not mutate the input', () => {
  const input = [
    cand('b', 15, 5, { tier: 'working', score: 2 }),
    cand('a', 0, 0, { tier: 'fire', score: 1 }),
    cand('c', 30, -5, { tier: 'rest', score: 3 }),
    cand('d', 0, 0, { tier: 'working', score: 9 }),
  ];
  const before = JSON.stringify(input);
  const first = resolveLabelCollisions(input, { maxNudge: 40 });
  const second = resolveLabelCollisions(input, { maxNudge: 40 });
  assert.deepEqual(second, first);
  assert.equal(JSON.stringify(input), before);
  assert.ok(first.placed.every((p) => !input.includes(p)), 'placed entries are copies');
});

test('removing a label never moves already-placed higher-priority labels', () => {
  const mk = (id, score) => cand(id, 0, 0, { w: 60, h: 20, tier: 'working', score });
  const full = [mk('p50', 50), mk('p40', 40), mk('p30', 30), mk('p20', 20), mk('p10', 10)];
  const rFull = resolveLabelCollisions(full, { maxNudge: 100 });
  assert.deepEqual(rFull.placed.map((p) => [p.id, p.dx, p.dy]),
    [['p50', 0, 0], ['p40', 0, -20], ['p30', 0, 20], ['p20', 0, -40], ['p10', 0, 40]]);

  const spot = (r, id) => {
    const p = r.placed.find((q) => q.id === id);
    return p ? [p.x, p.y, p.dx, p.dy, p.nudge] : null;
  };
  // Remove the middle label: everything placed before it stays byte-identical.
  const withoutMiddle = resolveLabelCollisions(full.filter((c) => c.id !== 'p30'), { maxNudge: 100 });
  for (const id of ['p50', 'p40']) assert.deepEqual(spot(withoutMiddle, id), spot(rFull, id), id);
  // p20 (below the removed label) is free to move into the vacated slot.
  assert.deepEqual([withoutMiddle.placed.find((p) => p.id === 'p20').dx,
    withoutMiddle.placed.find((p) => p.id === 'p20').dy], [0, 20]);
  // Remove the lowest label: nothing at all moves.
  const withoutLowest = resolveLabelCollisions(full.filter((c) => c.id !== 'p10'), { maxNudge: 100 });
  assert.deepEqual(withoutLowest.placed, rFull.placed.slice(0, 4));
});

test('gap clearance pushes a nudged label one gap past abutting', () => {
  const pair = [
    cand('a', 0, 0, { tier: 'fire' }),
    cand('b', 60, 0, { tier: 'working' }), // exactly abutting a (60 wide)
  ];
  const snug = resolveLabelCollisions(pair);
  assert.deepEqual(snug.placed.map((p) => [p.id, p.dx]), [['a', 0], ['b', 0]]);
  const gapped = resolveLabelCollisions(pair, { gap: 2 });
  assert.deepEqual(gapped.placed.map((p) => [p.id, p.x, p.dx]),
    [['a', 0, 0], ['b', 62, 2]]);
  // With the gap read as extra clearance, the pair is clear by exactly the gap.
  assert.equal(Math.abs(gapped.placed[1].x - gapped.placed[0].x) * 2, 60 + 60 + 2 * 2);
});

test('rankLabels output shape and defaults are accepted and carried through', () => {
  // Raw candidates without a size get the budget piece's default box; width/height
  // aliases rank the same; an `anchor` object supplies the anchor the same way.
  const r = resolveLabelCollisions([
    { id: 'sized', x: 0, y: 0, width: 44, height: 18, tier: 2, score: 3, index: 7 },
    { id: 'unsized', x: 500, y: 0, tier: 3 },
    { id: 'anchored', anchor: { x: 900, y: 10 }, tier: 'rest', score: 1 },
  ]);
  const byId = new Map(r.placed.map((p) => [p.id, p]));
  assert.deepEqual([byId.get('sized').w, byId.get('sized').h], [44, 18]);
  assert.equal(byId.get('sized').index, 7); // a rankLabels index survives untouched
  assert.deepEqual([byId.get('unsized').w, byId.get('unsized').h],
    [DEFAULT_LABEL_W, DEFAULT_LABEL_H]);
  assert.deepEqual([byId.get('anchored').anchorX, byId.get('anchored').anchorY], [900, 10]);
  assert.equal(byId.get('anchored').text, 'anchored');
});

test('malformed input is refused and empty input resolves empty', () => {
  assert.deepEqual(resolveLabelCollisions([]),
    { placed: [], droppedByCollision: [], counts: { in: 0, placed: 0, droppedByCollision: 0 } });
  assert.throws(() => resolveLabelCollisions('nope'), TypeError);
  assert.throws(() => resolveLabelCollisions([{ x: 0, y: 0, w: 60, h: 20 }]), /label-resolver:.*id/);
  assert.throws(() => resolveLabelCollisions([cand('a', Number.NaN, 0)]), /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([cand('a', 0, 0, { w: 0 })]), /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([cand('a', 0, 0), cand('a', 500, 0)]), /duplicate/);
  assert.throws(() => resolveLabelCollisions([cand('a', 0, 0)], { maxNudge: -1 }), /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([cand('a', 0, 0)], { gap: -1 }), /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([cand('a', 0, 0)], { maxNudge: Number.POSITIVE_INFINITY }),
    /label-resolver:/);
});

test('real snapshot max-budget set resolves pairwise non-overlapping within the nudge', () => {
  // The budget piece at its 40 cap with 1x1 boxes (its anchor-overlap cull
  // shrunk to sub-unit coincidences, so priority selects the visible set),
  // given the realistic default box the port would draw.
  const visible = rankLabels(candidatesFrom(snapshot, layout(snapshot)),
    { labelW: 1, labelH: 1 }).map((c) => ({ ...c, w: 96, h: 22 }));
  assert.equal(visible.length, 40);
  const r = resolveLabelCollisions(visible); // default maxNudge stands
  assert.equal(r.counts.in, 40);
  assert.equal(r.counts.placed, r.placed.length);
  assert.equal(r.counts.droppedByCollision, r.droppedByCollision.length);
  assert.equal(r.counts.placed + r.counts.droppedByCollision, 40);
  assertPairwiseNonOverlapping(r.placed, 'snapshot:');
  assertWithinNudge(r, DEFAULT_MAX_NUDGE);
  const placedIds = new Set(r.placed.map((p) => p.id));
  const droppedIds = new Set(r.droppedByCollision.map((d) => d.id));
  assert.equal(new Set([...placedIds, ...droppedIds]).size, 40);
  assert.ok(r.droppedByCollision.every((d) => d.reason === 'dropped-by-collision'));
  // Deterministic on the real set too.
  assert.deepEqual(resolveLabelCollisions(visible), r);
});

test('already non-overlapping ranked survivors place at their anchors with zero nudge', () => {
  const ranked = rankLabels(candidatesFrom(snapshot, layout(snapshot)),
    { labelW: 40, labelH: 12, gap: 2 });
  assert.ok(ranked.length > 0);
  const r = resolveLabelCollisions(ranked, { gap: 2 });
  assert.equal(r.counts.droppedByCollision, 0);
  assert.deepEqual(r.placed.map((p) => p.id), ranked.map((p) => p.id));
  assert.ok(r.placed.every((p) => p.nudge === 0 && p.x === p.anchorX && p.y === p.anchorY));
});

test('dist, score and priority fields break contested spots against array order', () => {
  // Same tier: the nearer label (smaller dist) wins the spot although listed second.
  const byDist = resolveLabelCollisions([
    cand('far-first', 0, 0, { tier: 'working', score: 5, dist: 900 }),
    cand('near-second', 4, 0, { tier: 'working', score: 5, dist: 3 }),
  ], { maxNudge: 5 });
  assert.deepEqual(byDist.placed.map((p) => p.id), ['near-second']);
  assert.deepEqual(byDist.droppedByCollision.map((d) => d.id), ['far-first']);
  // Same tier and dist: the higher score wins although listed second.
  const byScore = resolveLabelCollisions([
    cand('low-first', 0, 0, { tier: 'working', score: 1 }),
    cand('high-second', 4, 0, { tier: 'working', score: 9 }),
  ], { maxNudge: 5 });
  assert.deepEqual(byScore.placed.map((p) => p.id), ['high-second']);
  // `priority` outranks `score` when both are carried (the budget piece's rule).
  const byPriority = resolveLabelCollisions([
    cand('score-rich', 0, 0, { tier: 'working', score: 99, priority: 1 }),
    cand('priority-rich', 4, 0, { tier: 'working', score: 0, priority: 5 }),
  ], { maxNudge: 5 });
  assert.deepEqual(byPriority.placed.map((p) => p.id), ['priority-rich']);
  assert.equal(byPriority.placed[0].score, 5);
  // Score outranks dist when they point opposite ways (the budget order).
  const scoreOverDist = resolveLabelCollisions([
    cand('near-low', 0, 0, { tier: 'working', score: 1, dist: 1 }),
    cand('far-high', 4, 0, { tier: 'working', score: 9, dist: 900 }),
  ], { maxNudge: 5 });
  assert.deepEqual(scoreOverDist.placed.map((p) => p.id), ['far-high']);
});

test('carried budget index breaks exact ties regardless of array order', () => {
  // Two labels identical on tier/level/score/dist: the budget index decides, so
  // shuffling a rankLabels output cannot change who keeps the contested spot.
  const earlier = cand('earlier', 0, 0, { tier: 'working', score: 5, index: 3 });
  const later = cand('later', 4, 0, { tier: 'working', score: 5, index: 9 });
  for (const input of [[earlier, later], [later, earlier]]) {
    const r = resolveLabelCollisions(input, { maxNudge: 5 });
    assert.deepEqual(r.placed.map((p) => p.id), ['earlier']);
    assert.deepEqual(r.droppedByCollision.map((d) => d.id), ['later']);
  }
});

test('a zero nudge budget places only labels already clear at their anchors', () => {
  const r = resolveLabelCollisions([
    cand('kept', 0, 0, { tier: 'fire' }),
    cand('blocked', 10, 0, { tier: 'working' }),
    cand('clear', 500, 0, { tier: 'rest' }),
  ], { maxNudge: 0 });
  assert.deepEqual(r.placed.map((p) => p.id), ['kept', 'clear']);
  assert.deepEqual(r.droppedByCollision.map((d) => d.id), ['blocked']);
  assertWithinNudge(r, 0);
});

test('custom default box and inferred tiers resolve like explicit ones', () => {
  const r = resolveLabelCollisions([
    { id: 'inferred-fire', x: 0, y: 0, kind: 'fire' },
    { id: 'inferred-working', x: 500, y: 0, alive: 'working' },
    { id: 'inferred-ready', x: 900, y: 0, status: 'todo' },
    { id: 'inferred-rest', x: 1300, y: 0, status: 'claimed' },
  ], { labelW: 50, labelH: 10 });
  assert.deepEqual(r.placed.map((p) => [p.id, p.tier, p.w, p.h]),
    [['inferred-fire', 0, 50, 10], ['inferred-working', 1, 50, 10],
     ['inferred-ready', 2, 50, 10], ['inferred-rest', 3, 50, 10]]);
});

test('anchor objects nudge from their anchor and malformed anchors are refused', () => {
  const input = [
    { id: 'top', anchor: { x: 0, y: 0 }, w: 60, h: 20, tier: 'fire' },
    { id: 'under', anchor: { x: 5, y: 0 }, w: 60, h: 20, tier: 'working' },
  ];
  const r = resolveLabelCollisions(input, { maxNudge: 30 });
  const under = r.placed.find((p) => p.id === 'under');
  assert.deepEqual([under.anchorX, under.anchorY], [5, 0]);
  assert.deepEqual([under.anchor.x, under.anchor.y], [5, 0]); // the anchor itself never moves
  assert.ok(under.nudge > 0 && under.nudge <= 30);
  assertPairwiseNonOverlapping(r.placed, 'anchor:');
  assert.notEqual(under.anchor, input[1].anchor); // a fresh object, not the caller's
  assert.throws(() => resolveLabelCollisions([{ id: 'bad', anchor: { x: 0 }, w: 60, h: 20 }]),
    /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([{ id: 'bad', anchor: null, x: 0, y: 0 }]),
    /label-resolver:/);
});

test('empty ids, null labels and non-finite fields are refused', () => {
  assert.throws(() => resolveLabelCollisions([cand('', 0, 0)]), /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([null]), /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([cand('a', 0, Number.NaN)]), /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([cand('a', 0, 0, { h: -2 })]), /label-resolver:/);
  assert.throws(() => resolveLabelCollisions([cand('a', 0, 0)], { gap: Number.NaN }),
    /label-resolver:/);
});

test('a hole in the labels array is refused by its index, never crashed on in the placement loop', () => {
  // Phone-review defect (row t_2612160952412679aa): Array.prototype.map skips a hole and preserves
  // it, items.sort moves the hole to the end, and the placement loop then read item.anchorX on
  // undefined — a raw TypeError after earlier labels had already been placed — instead of the
  // refusal normalise carries for a missing slot. Every slot is read, so the hole is refused here.
  const good = (id, x = 0) => cand(id, x, 0, { tier: 'fire' });
  // Each hole is refused at its own index, exactly like the null label above.
  assert.throws(() => resolveLabelCollisions([, good('after-hole')]),
    /label-resolver: label 0 must be an object/);
  // A hole mid-feed: the labels before it were already placed when the old code crashed.
  assert.throws(() => resolveLabelCollisions([good('a'), , good('c')]),
    /label-resolver: label 1 must be an object/);
  assert.throws(() => resolveLabelCollisions([good('a'), good('b'), ,]),
    /label-resolver: label 2 must be an object/);
  assert.throws(() => resolveLabelCollisions(new Array(3)),
    /label-resolver: label 0 must be an object/);
  // An explicit undefined slot is the same hole and is refused the same way.
  assert.throws(() => resolveLabelCollisions([good('a'), undefined]),
    /label-resolver: label 1 must be an object/);
  // No over-refusal: the same dense feed still resolves, every label placed at its anchor.
  const dense = resolveLabelCollisions([good('a'), good('b', 900)]);
  assert.deepEqual(dense.counts, { in: 2, placed: 2, droppedByCollision: 0 });
  assert.deepEqual(dense.placed.map((p) => [p.id, p.dx, p.dy]),
    [['a', 0, 0], ['b', 0, 0]]);
});

test('a non-array feed is refused at the guard, never dropped as a successful empty by the index loop', () => {
  // Phone-review row t_26121614003218ddc1: the index-read loop (`i < labels.length`) needs only a
  // READABLE length, and `0 < undefined` is false, so a bare loop over a Set/Map/generator would run
  // ZERO iterations and return a successful empty result — the whole feed silently dropped with no
  // error. The guard above the loop (`label-resolver: labels must be an array`, label-resolver.mjs:205)
  // refuses every non-array feed before the first iteration, so the loop never sees one. This test pins
  // that refusal; with the guard removed each shape below drops the feed silently (or resolves the
  // array-like) instead of throwing — the exact defect the review named, which does not reproduce here.
  const a = { id: 'a', x: 0, y: 0, w: 60, h: 20, tier: 'fire' };
  const b = { id: 'b', x: 900, y: 0, w: 60, h: 20, tier: 'fire' };
  const refused = /label-resolver: labels must be an array/;
  assert.throws(() => resolveLabelCollisions(new Set([a, b])), refused);
  assert.throws(() => resolveLabelCollisions(new Map([['a', a]])), refused);
  assert.throws(() => resolveLabelCollisions((function* () { yield a; yield b; })()), refused);
  assert.throws(() => resolveLabelCollisions([a, b].values()), refused);
  // An array-like carrying a numeric length AND real slots: the bare loop would read it happily
  // (two iterations, two resolved labels) instead of refusing it.
  assert.throws(() => resolveLabelCollisions({ length: 2, 0: a, 1: b }), refused);
  // The silent-empty shapes: an object with no readable length, and a readable length of zero.
  assert.throws(() => resolveLabelCollisions({ a, b }), refused);
  assert.throws(() => resolveLabelCollisions({ length: 0 }), refused);
  // No over-refusal: a real array feed still resolves, every label placed at its anchor.
  const r = resolveLabelCollisions([a, b]);
  assert.deepEqual(r.counts, { in: 2, placed: 2, droppedByCollision: 0 });
  assert.deepEqual(r.placed.map((p) => [p.id, p.dx, p.dy]), [['a', 0, 0], ['b', 0, 0]]);
});
