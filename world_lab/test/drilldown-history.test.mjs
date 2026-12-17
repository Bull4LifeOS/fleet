import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  DEFAULT_MAX_DEPTH,
  HISTORY_VERSION,
  createVisitHistory,
  captureDrilldown,
} from '../pieces/drilldown-history/history.mjs';

// Visit history: the back/forward stack of regions the user has drilled into
// (world -> region -> sub-view), layered on the landed drilldown piece's
// transitions without touching its folder. Pure serialisable data.

test('empty history: current null, back and forward are no-ops', () => {
  const h = createVisitHistory();
  const s = h.state();
  assert.equal(s.current, null);
  assert.equal(s.position, -1);
  assert.equal(s.entries.length, 0);
  assert.equal(s.canBack, false);
  assert.equal(s.canForward, false);
  assert.equal(s.dropped, 0);
  assert.equal(s.maxDepth, DEFAULT_MAX_DEPTH);
  assert.equal(s.version, HISTORY_VERSION);
  const before = h.state();
  assert.deepEqual(h.back(), before);
  assert.deepEqual(h.forward(), before);
});

test('push on empty lands at the root', () => {
  const h = createVisitHistory();
  const s = h.push('R1', { zoom: 1 });
  assert.equal(s.position, 0);
  assert.equal(s.current.regionId, 'R1');
  assert.deepEqual(s.current.camera, { zoom: 1 });
  assert.equal(s.entries.length, 1);
  assert.equal(s.canBack, false);
  assert.equal(s.canForward, false);
});

test('push builds the stack and back walks to the root', () => {
  const h = createVisitHistory();
  h.push('R1', {}); h.push('R2', {}); h.push('R3', {});
  let s = h.state();
  assert.equal(s.position, 2);
  assert.equal(s.current.regionId, 'R3');
  s = h.back();
  assert.equal(s.position, 1);
  assert.equal(s.current.regionId, 'R2');
  s = h.back();
  assert.equal(s.position, 0);
  assert.equal(s.current.regionId, 'R1');
  s = h.back();
  assert.equal(s.position, 0);   // root: no-op, never throws
  assert.equal(s.current.regionId, 'R1');
  assert.equal(s.canBack, false);
});

test('forward walks to the tip and stops there', () => {
  const h = createVisitHistory();
  h.push('R1', {}); h.push('R2', {}); h.push('R3', {});
  h.back(); h.back();            // at R1
  let s = h.forward();
  assert.equal(s.position, 1);
  assert.equal(s.current.regionId, 'R2');
  s = h.forward();
  assert.equal(s.position, 2);
  assert.equal(s.current.regionId, 'R3');
  s = h.forward();
  assert.equal(s.position, 2);   // tip: no-op, never throws
  assert.equal(s.current.regionId, 'R3');
  assert.equal(s.canForward, false);
});

test('a fresh drill-in from mid-stack clears the forward cache', () => {
  const h = createVisitHistory();
  h.push('R1', {}); h.push('R2', {}); h.push('R3', {});
  h.back(); h.back();            // position 0, forward holds R2 and R3
  const s = h.push('R9', { zoom: 9 });
  assert.equal(s.entries.length, 2);
  assert.equal(s.entries[0].regionId, 'R1');
  assert.equal(s.entries[1].regionId, 'R9');
  assert.equal(s.position, 1);
  assert.equal(s.current.regionId, 'R9');
  assert.equal(s.canForward, false);
});

test('cycles are kept as separate visits, never deduped', () => {
  const h = createVisitHistory();
  h.push('R1', {}); h.push('R2', {}); h.push('R1', {});
  const s = h.state();
  assert.equal(s.entries.length, 3);
  assert.equal(s.position, 2);
  assert.equal(s.current.regionId, 'R1');
  assert.equal(s.entries[0].regionId, 'R1');
  assert.equal(s.entries[2].regionId, 'R1');
  assert.notStrictEqual(s.entries[0], s.entries[2]);
});

test('the depth cap drops the oldest from the bottom and counts them', () => {
  const h = createVisitHistory({ maxDepth: 3 });
  for (const id of ['R1', 'R2', 'R3', 'R4', 'R5']) h.push(id, {});
  const s = h.state();
  assert.equal(s.dropped, 2);
  assert.equal(s.entries.length, 3);
  assert.deepEqual(s.entries.map((e) => e.regionId), ['R3', 'R4', 'R5']);
  assert.equal(s.position, 2);   // current position preserved at the tip
  assert.equal(s.current.regionId, 'R5');
});

test('the cap preserves a mid-stack current position', () => {
  const h = createVisitHistory({ maxDepth: 3 });
  for (const id of ['R1', 'R2', 'R3', 'R4', 'R5']) h.push(id, {}); // position 2
  h.back();                        // position 1 (R4)
  const s = h.push('R9', {});      // forward cache (R5) cleared, R9 appended
  assert.equal(s.dropped, 2);
  assert.deepEqual(s.entries.map((e) => e.regionId), ['R3', 'R4', 'R9']);
  assert.equal(s.position, 2);
  assert.equal(s.current.regionId, 'R9');
  assert.equal(s.canForward, false);
});

test('the stated default maximum depth is 50', () => {
  const h = createVisitHistory();
  for (let i = 0; i < 60; i += 1) h.push('R1', { i });   // cycles are visits
  const s = h.state();
  assert.equal(s.maxDepth, DEFAULT_MAX_DEPTH);
  assert.equal(s.dropped, 10);
  assert.equal(s.entries.length, 50);
  assert.equal(s.position, 49);
});

test('serialise/restore round-trips the full stack exactly', () => {
  const h = createVisitHistory({ maxDepth: 8 });
  const camera = { kind: 'perspective', zoom: 17, focus: 'R4' };
  h.push('R1', { zoom: 1 }); h.push('R2', camera); h.push('R3', { zoom: 3 });
  h.back();
  const serial = h.serialise();
  assert.doesNotThrow(() => JSON.stringify(serial));     // JSON-safe
  const parsed = JSON.parse(JSON.stringify(serial));
  const h2 = createVisitHistory({ maxDepth: 8 });
  const restored = h2.restore(parsed);
  assert.deepEqual(restored, h.state());
  assert.equal(restored.entries.length, 3);
  assert.equal(restored.position, 1);
  assert.equal(restored.current.regionId, 'R2');
  assert.deepEqual(restored.current.camera, camera);
  // the restored stack keeps navigating
  assert.equal(h2.back().current.regionId, 'R1');
  assert.equal(h2.forward().current.regionId, 'R2');
});

test('restore refuses a corrupted entry and names its index', () => {
  const h = createVisitHistory();
  h.push('R1', {}); h.push('R2', {}); h.push('R3', {});
  const serial = h.serialise();

  const bad = JSON.parse(JSON.stringify(serial));
  bad.entries[2] = { regionId: 42 };
  assert.throws(() => h.restore(bad), /history entry at index 2 is corrupted/);

  const bad2 = JSON.parse(JSON.stringify(serial));
  bad2.entries[1] = null;
  assert.throws(() => h.restore(bad2), /history entry at index 1 is corrupted/);

  const bad3 = JSON.parse(JSON.stringify(serial));
  bad3.entries[0] = { camera: {} };   // no region id
  assert.throws(() => h.restore(bad3), /history entry at index 0 is corrupted/);

  // the stack is untouched by a refused restore
  assert.equal(h.state().current.regionId, 'R3');
});

test('restore refuses a corrupted position', () => {
  const h = createVisitHistory();
  h.push('R1', {}); h.push('R2', {});
  const serial = JSON.parse(JSON.stringify(h.serialise()));
  serial.position = 99;
  assert.throws(() => h.restore(serial), /position is corrupted/);
  serial.position = -7;
  assert.throws(() => h.restore(serial), /position is corrupted/);
  serial.position = 1.5;
  assert.throws(() => h.restore(serial), /position is corrupted/);
});

test('restore refuses non-array entries', () => {
  const h = createVisitHistory();
  const serial = JSON.parse(JSON.stringify(h.serialise()));
  serial.entries = 'not an array';
  assert.throws(() => h.restore(serial), TypeError);
});

test('push refuses a bad region id', () => {
  const h = createVisitHistory();
  assert.throws(() => h.push(42, {}), TypeError);
  assert.throws(() => h.push(null, {}), TypeError);
  assert.throws(() => h.push(undefined, {}), TypeError);
  assert.throws(() => h.push('', {}), RangeError);
});

test('camera is stored and returned verbatim', () => {
  const h = createVisitHistory();
  const camera = { zoom: 2.5, mode: 'orthographic', focus: ['R4', 'R7'] };
  const s = h.push('R4', camera);
  assert.equal(s.current.camera, camera);
  assert.deepEqual(s.current.camera, camera);
});

test('captureDrilldown reads a drilldown state', () => {
  const drilldown = { state: () => ({ mode: 'detail', regionId: 'R4', progress: 1 }) };
  const cap = captureDrilldown(drilldown);
  assert.equal(cap.regionId, 'R4');
  assert.deepEqual(cap.camera, { mode: 'detail', regionId: 'R4', progress: 1 });
  const atMap = { state: () => ({ mode: 'map', regionId: null }) };
  assert.equal(captureDrilldown(atMap), null);
  assert.throws(() => captureDrilldown(null), TypeError);
  assert.throws(() => captureDrilldown({}), TypeError);
});

test('restore applies the serialised maxDepth to the receiving instance (source cap, not receiver cap)', () => {
  const src = createVisitHistory({ maxDepth: 3 });
  for (const id of ['R1', 'R2', 'R3', 'R4', 'R5']) src.push(id, {});
  const serial = JSON.parse(JSON.stringify(src.serialise()));
  assert.equal(serial.maxDepth, 3);

  const dst = createVisitHistory({ maxDepth: 8 }); // receiving instance with a different cap
  const restored = dst.restore(serial);
  // reports the source history's recorded cap, not the receiver's
  assert.equal(restored.maxDepth, 3);
  assert.equal(dst.maxDepth, 3);
  assert.equal(restored.entries.length, 3);

  // enforces that cap on the next push: no silent over-shoot past the source cap
  const after = dst.push('R9', {});
  assert.equal(after.entries.length, 3);
  assert.equal(after.current.regionId, 'R9');
  assert.equal(after.dropped, 3); // 2 recorded + 1 new
});

// PHONE-REVIEW (row t_26121704014828b0f9): the review named restore() as rejecting a
// valid serialised history whose source cap is larger than the receiver's old cap and
// whose entries outnumber that old cap, because the recorded cap is assigned after
// entries validation. Both claims are tested here: the first is refuted, the second is
// why the quoted line is right.

test('restore accepts a serialised history longer than the receiver old cap (PHONE-REVIEW case, not a rejection)', () => {
  // The phone scenario verbatim: the source's recorded maxDepth (12) is larger than the
  // receiver's old cap (5) and the history carries more entries (12) than that old cap.
  // restore() must accept it: entry validation reads each entry's shape and the position
  // against entries.length -- never against maxDepth -- so the late cap assignment
  // cannot reject a valid over-cap restore.
  const src = createVisitHistory({ maxDepth: 12 });
  for (let i = 1; i <= 12; i += 1) src.push(`R${i}`, { i });
  const serial = JSON.parse(JSON.stringify(src.serialise()));
  assert.equal(serial.maxDepth, 12);
  assert.equal(serial.entries.length, 12);

  const dst = createVisitHistory({ maxDepth: 5 }); // the receiver's OLD cap
  assert.doesNotThrow(() => dst.restore(serial));
  const restored = dst.state();
  assert.equal(restored.entries.length, 12);   // every entry survived
  assert.equal(restored.position, 11);
  assert.equal(restored.current.regionId, 'R12');
  assert.equal(restored.maxDepth, 12);         // the SOURCE cap, not the receiver's 5
  assert.equal(dst.maxDepth, 12);

  // the source cap is enforced from the restored tip onwards
  const after = dst.push('R99', {});
  assert.equal(after.entries.length, 12);
  assert.equal(after.current.regionId, 'R99');
  assert.equal(after.dropped, 1);              // 0 recorded + 1 new oldest dropped
});

test('a refused restore leaves the receiver cap and stack untouched, which is why the cap is applied last (PHONE-REVIEW)', () => {
  // The quoted line assigns the recorded cap only after every other field has
  // validated. This test pins why that order is load-bearing: hoisting the
  // assignment above entry validation is the real bug -- a refused restore would
  // then overwrite the receiver's cap. Here the refused copy carries a LARGER
  // recorded cap (9) and the receiver keeps its own (5) and its whole stack.
  const dst = createVisitHistory({ maxDepth: 5 });
  dst.push('R1', { zoom: 1 }); dst.push('R2', { zoom: 2 });
  const before = dst.state();

  const src = createVisitHistory({ maxDepth: 9 });
  for (let i = 1; i <= 9; i += 1) src.push(`R${i}`, { i });
  const bad = JSON.parse(JSON.stringify(src.serialise()));
  bad.entries[3] = { regionId: 42 };
  assert.throws(() => dst.restore(bad), /history entry at index 3 is corrupted/);

  assert.equal(dst.maxDepth, 5);               // the refused restore changed nothing
  assert.equal(dst.position, 1);
  assert.deepEqual(dst.state(), before);
});
