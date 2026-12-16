import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { applyDelta } from '../src/feed/apply.js';
import { createRenderLoop, createManualClock, browserEnv } from '../pieces/rest/rest.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

// A loop wired to a manual clock whose render records every frame it draws.
function rig({ render, frameMs = 20, ...loopOpts } = {}) {
  const clock = createManualClock({ frameMs });
  const frames = [];
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame,
    cancelFrame: clock.cancelFrame,
    ...loopOpts,
    render: render ?? ((info) => { frames.push(info); }),
  });
  return { clock, frames, loop };
}

test('60 s with no change renders 0 frames', () => {
  const { clock, frames, loop } = rig();
  // Sixty 1 s slices of vsyncs pass: nothing was ever invalidated, so nothing is queued.
  for (let s = 0; s < 60; s++) {
    clock.advance(1000);
    assert.equal(clock.runFrame(), 0, `second ${s + 1}: no frame was ever scheduled`);
  }
  assert.equal(clock.now, 60000);
  assert.equal(frames.length, 0);
  assert.equal(loop.framesRendered, 0);
  assert.equal(loop.pending, false);
  loop.destroy();
});

test('many invalidations before a frame coalesce into one render', () => {
  const { clock, frames, loop } = rig();
  for (let i = 0; i < 5; i++) loop.invalidate();
  assert.equal(loop.dirty, true);
  assert.equal(clock.pending, 1, 'five invalidations schedule exactly one frame');
  assert.equal(clock.runFrame(), 1);
  assert.equal(frames.length, 1);
  assert.equal(loop.dirty, false);
  assert.equal(loop.pending, false);
  assert.deepEqual(loop.stats(), { framesRendered: 1, invalidations: 5, coalesced: 4 });
  // And from then on, silence: further vsyncs render nothing.
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 1);
  loop.destroy();
});

test('one delta renders exactly the frames its animation needs, then stops', () => {
  // A 12-frame tween: render returns true (still animating) for 11 frames, false on the 12th.
  const seen = [];
  const { clock, loop } = rig({
    render: (info) => {
      seen.push(info.frame);
      return info.frame < 11;
    },
  });
  loop.invalidate(); // the delta
  const ran = clock.runUntilIdle();
  assert.equal(ran, 12);
  assert.deepEqual(seen, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]);
  assert.equal(loop.framesRendered, 12);
  assert.equal(loop.pending, false, 'the loop stopped on its own');
  clock.advance(10000);
  assert.equal(clock.runFrame(), 0, 'no change, no frames after the animation settled');
  assert.equal(loop.framesRendered, 12);
  loop.destroy();
});

test('the animating flag runs frames until render clears it, then stops', () => {
  const { clock, frames, loop } = rig({
    render: (info) => {
      frames.push(info);
      if (info.frame === 4) loop.setAnimating(false); // tween settled inside render
    },
  });
  loop.setAnimating(true); // a delta starts a finite tween
  assert.equal(loop.animating, true);
  assert.equal(clock.runUntilIdle(), 5);
  assert.equal(frames.length, 5);
  assert.equal(loop.animating, false);
  assert.equal(loop.pending, false);
  loop.destroy();
});

test('hidden renders 0 frames whatever arrives, and catches up with one frame when shown', () => {
  const { clock, frames, loop } = rig();
  loop.setHidden(true);
  assert.equal(loop.hidden, true);
  // Deltas keep arriving while hidden (and even a tween tries to run): nothing renders.
  loop.invalidate();
  loop.invalidate();
  loop.setAnimating(true);
  clock.advance(10000); // 10 s hidden
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 0);
  assert.equal(loop.framesRendered, 0);
  // Shown again: everything that arrived collapses into exactly ONE catch-up frame.
  loop.setHidden(false);
  assert.equal(clock.pending, 1);
  assert.equal(clock.runFrame(), 1);
  assert.equal(frames.length, 1);
  assert.equal(frames[0].dt, 0, 'the catch-up frame does not jump by the hidden duration');
  // The tween is still flagged animating, so it continues from there — then render settles it.
  loop.setAnimating(false);
  clock.runUntilIdle();
  assert.equal(loop.framesRendered, 1, 'after the catch-up the settled loop renders nothing more');
  loop.destroy();
});

test('going hidden cancels a pending frame and keeps its work for the catch-up', () => {
  const { clock, frames, loop } = rig();
  loop.invalidate();
  assert.equal(clock.pending, 1);
  loop.setHidden(true);
  assert.equal(clock.pending, 0, 'the pending frame was cancelled, not rendered');
  assert.equal(loop.dirty, true, 'the invalidated work is kept, not dropped');
  clock.advance(10000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 0);
  loop.setHidden(false);
  assert.equal(clock.runUntilIdle(), 1);
  assert.equal(frames.length, 1);
  loop.destroy();
});

test('off screen renders 0 frames and catches up with one frame when back on screen', () => {
  const { clock, frames, loop } = rig();
  loop.setOnScreen(false);
  loop.invalidate();
  clock.advance(10000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 0);
  loop.setOnScreen(true);
  assert.equal(clock.runUntilIdle(), 1);
  assert.equal(frames.length, 1);
  assert.equal(frames[0].dt, 0);
  loop.destroy();
});

test('a visibility event from the environment drives the same hidden behaviour', () => {
  let hiddenNow = false;
  let listener = null;
  let unsubscribed = false;
  const { clock, frames, loop } = rig({
    isHidden: () => hiddenNow,
    onVisibilityChange: (cb) => {
      listener = cb;
      return () => { unsubscribed = true; listener = null; };
    },
  });
  loop.invalidate();
  assert.equal(clock.pending, 1);
  hiddenNow = true;
  listener(true);
  assert.equal(loop.hidden, true);
  assert.equal(clock.pending, 0, 'the event cancelled the pending frame');
  loop.invalidate();
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 0);
  hiddenNow = false;
  listener(false);
  assert.equal(clock.runUntilIdle(), 1, 'one catch-up frame, however much arrived while hidden');
  assert.equal(frames.length, 1);
  loop.destroy();
  assert.equal(unsubscribed, true, 'destroy unsubscribes the visibility listener');
});

test('an invalidate issued during render queues exactly one more frame', () => {
  let again = true;
  const { clock, frames, loop } = rig({
    render: (info) => {
      frames.push(info);
      if (again) { again = false; loop.invalidate(); } // e.g. a control settling mid-draw
    },
  });
  loop.invalidate();
  assert.equal(clock.runUntilIdle(), 2);
  assert.equal(frames.length, 2);
  loop.destroy();
});

test('dt is 0 on the first frame, the frame delta while animating, clamped, and reset after idle', () => {
  // Within one continuous run each frame's dt is the frame delta; once the loop goes idle
  // the clock resets, so a later one-off frame (and any post-idle gap) starts at dt 0.
  const { clock, frames, loop } = rig({
    frameMs: 20,
    maxDeltaMs: 100,
    render: (info) => {
      frames.push(info);
      if (info.frame === 2) loop.setAnimating(false);
    },
  });
  loop.setAnimating(true);
  clock.runUntilIdle();
  assert.deepEqual(frames.map((f) => f.dt), [0, 20, 20]);
  clock.advance(5000); // a long visible gap with the loop idle
  loop.invalidate();
  clock.runFrame();
  assert.deepEqual(frames.map((f) => f.dt), [0, 20, 20, 0], 'idle reset: the gap is not charged to the next frame');
  loop.destroy();

  const clamped = rig({ frameMs: 1000, maxDeltaMs: 100, render: (info) => { clamped.frames.push(info); return info.frame < 1; } });
  clamped.loop.invalidate();
  clamped.clock.runUntilIdle();
  assert.deepEqual(clamped.frames.map((f) => f.dt), [0, 100], 'a 1 s frame delta clamps to maxDeltaMs');
  clamped.loop.destroy();
});

test('destroy cancels the pending frame, unsubscribes, and makes later calls no-ops', () => {
  let unsubscribed = false;
  const { clock, frames, loop } = rig({
    onVisibilityChange: () => () => { unsubscribed = true; },
  });
  loop.invalidate();
  assert.equal(clock.pending, 1);
  loop.destroy();
  assert.equal(loop.destroyed, true);
  assert.equal(clock.pending, 0);
  assert.equal(unsubscribed, true);
  assert.equal(loop.invalidate(), false);
  loop.setAnimating(true);
  loop.setHidden(true);
  loop.setOnScreen(false);
  assert.equal(loop.animating, false);
  assert.equal(loop.hidden, false);
  assert.equal(loop.onScreen, true);
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 0);
  loop.destroy(); // idempotent
  assert.equal(loop.destroyed, true);
});

test('a throwing render propagates, stops the loop, and the loop can start again', () => {
  let boom = true;
  const { clock, frames, loop } = rig({
    render: (info) => {
      if (boom) throw new Error('draw failed');
      frames.push(info);
    },
  });
  loop.invalidate();
  assert.throws(() => clock.runFrame(), /draw failed/);
  assert.equal(loop.framesRendered, 0, 'a failed frame is not counted as rendered');
  assert.equal(loop.pending, false, 'no silent retry loop after a throw');
  boom = false;
  loop.invalidate();
  assert.equal(clock.runUntilIdle(), 1);
  assert.equal(frames.length, 1);
  assert.equal(frames[0].dt, 0, 'restart after an error starts the clock again');
  loop.destroy();
});

test('constructor refuses a missing render, bad maxDeltaMs, and a frame source that is not a function', () => {
  assert.throws(() => createRenderLoop({}), TypeError);
  assert.throws(() => createRenderLoop({ render: 'draw' }), TypeError);
  const clock = createManualClock();
  const base = { render: () => {}, requestFrame: clock.requestFrame, cancelFrame: clock.cancelFrame };
  assert.throws(() => createRenderLoop({ ...base, maxDeltaMs: 0 }), RangeError);
  assert.throws(() => createRenderLoop({ ...base, maxDeltaMs: -5 }), RangeError);
  assert.throws(() => createRenderLoop({ ...base, maxDeltaMs: Number.NaN }), RangeError);
  assert.throws(() => createRenderLoop({ render: () => {}, requestFrame: 42 }), TypeError);
  assert.throws(() => createRenderLoop({ render: () => {} }), TypeError, 'Node has no global rAF to fall back on');
  assert.throws(() => createRenderLoop({ ...base, isHidden: 'yes' }), TypeError);
});

test('a snapshot delta through applyDelta renders one frame with the new state', () => {
  const unit = snap.units[0];
  const delta = {
    schema: snap.schema,
    at: '2026-12-15T20:00:00Z',
    seq: 1,
    ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: unit.alive === 'stopped' ? 'working' : 'stopped' } }],
  };
  let shown = snap;
  const { clock, frames, loop } = rig({
    render: (info) => { frames.push({ ...info, seq: shown.seq ?? 0 }); },
  });
  shown = applyDelta(shown, delta); // the scene applies the delta, then invalidates
  loop.invalidate();
  assert.equal(clock.runUntilIdle(), 1);
  assert.equal(frames[0].seq, 1, 'the frame drew the post-delta snapshot');
  loop.destroy();
});

test('the manual clock runs queued callbacks on the next frame and honours cancel', () => {
  const clock = createManualClock({ frameMs: 20 });
  const calls = [];
  const id1 = clock.requestFrame((now) => {
    calls.push(['a', now]);
    clock.requestFrame((later) => calls.push(['b', later])); // queued during a frame -> next frame
  });
  const id2 = clock.requestFrame((now) => calls.push(['c', now]));
  assert.equal(typeof id1, 'number');
  assert.equal(clock.pending, 2);
  clock.cancelFrame(id2);
  assert.equal(clock.pending, 1);
  assert.equal(clock.runFrame(), 1);
  assert.deepEqual(calls, [['a', 20]]);
  assert.equal(clock.now, 20);
  assert.equal(clock.runFrame(), 1);
  assert.deepEqual(calls, [['a', 20], ['b', 40]]);
  assert.equal(clock.runFrame(), 0, 'an empty clock runs nothing and time does not move');
  assert.equal(clock.now, 40);
  clock.advance(60);
  assert.equal(clock.now, 100);
  assert.throws(() => createManualClock({ frameMs: 0 }), RangeError);
  assert.throws(() => clock.requestFrame('cb'), TypeError);
  assert.throws(() => clock.runUntilIdle(0), RangeError);
});

test('runUntilIdle refuses to spin forever on an animation that never settles', () => {
  const { clock, loop } = rig({ render: () => true });
  loop.invalidate();
  assert.throws(() => clock.runUntilIdle(10), /did not settle/);
  loop.destroy();
});

test('browserEnv wires document visibility and IntersectionObserver into the env shape', () => {
  const listeners = new Map();
  const fakeDoc = {
    visibilityState: 'visible',
    addEventListener: (name, cb) => listeners.set(name, cb),
    removeEventListener: (name) => listeners.delete(name),
  };
  const clock = createManualClock({ frameMs: 20 });
  const fakeWin = { requestAnimationFrame: clock.requestFrame, cancelAnimationFrame: clock.cancelFrame };
  const observed = [];
  let ioCallback = null;
  let disconnected = false;
  class FakeIO {
    constructor(cb) { ioCallback = cb; }
    observe(el) { observed.push(el); }
    disconnect() { disconnected = true; }
  }
  const element = { tag: 'canvas' };
  const env = browserEnv({ document: fakeDoc, window: fakeWin, element, IntersectionObserver: FakeIO });
  assert.equal(env.isHidden(), false);
  assert.equal(env.isOnScreen(), true, 'on screen until the observer first says otherwise');

  const frames = [];
  const loop = createRenderLoop({ ...env, render: (info) => { frames.push(info); } });

  fakeDoc.visibilityState = 'hidden';
  listeners.get('visibilitychange')();
  assert.equal(loop.hidden, true);
  loop.invalidate();
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 0);
  fakeDoc.visibilityState = 'visible';
  listeners.get('visibilitychange')();
  assert.equal(clock.runUntilIdle(), 1, 'one catch-up frame on return to visible');
  assert.equal(frames.length, 1);

  assert.deepEqual(observed, [element], 'the observer watched the canvas element');
  ioCallback([{ isIntersecting: false }]);
  assert.equal(loop.onScreen, false);
  assert.equal(env.isOnScreen(), false);
  loop.invalidate();
  assert.equal(clock.runFrame(), 0, 'off screen through the observer renders nothing');
  ioCallback([{ isIntersecting: true }]);
  assert.equal(clock.runUntilIdle(), 1);

  loop.destroy();
  assert.equal(disconnected, true, 'destroy disconnects the observer');
  assert.equal(listeners.has('visibilitychange'), false, 'destroy removes the visibility listener');

  assert.throws(() => browserEnv({ document: fakeDoc, window: fakeWin, element }), TypeError,
    'an element with no IntersectionObserver available is refused, not silently ungated');
  const bare = browserEnv({ window: fakeWin });
  assert.equal(bare.isHidden(), false, 'no document: treated as never hidden');
  assert.equal(bare.isOnScreen(), true);
  assert.equal(bare.onVisibilityChange, undefined);
});

test('frame info carries now and animating, and an accepted invalidate returns true', () => {
  const { clock, frames, loop } = rig({
    render: (info) => {
      frames.push(info);
      if (info.frame === 1) loop.setAnimating(false);
    },
  });
  loop.setAnimating(true);
  clock.runUntilIdle();
  assert.deepEqual(frames.map((f) => [f.now, f.animating]), [[20, true], [40, true]]);
  assert.equal(loop.invalidate(), true, 'accepted while alive');
  clock.runFrame();
  assert.equal(frames[2].animating, false);
  assert.equal(frames[2].now, 60);
  loop.destroy();
});

test('setAnimating(false) with dirty work pending still draws that frame once', () => {
  const { clock, frames, loop } = rig();
  loop.invalidate();
  loop.setAnimating(true);
  loop.setAnimating(false);
  assert.equal(clock.pending, 1, 'the dirty frame was not cancelled');
  assert.equal(clock.runUntilIdle(), 1);
  assert.equal(frames.length, 1);
  loop.destroy();
});

test('destroy during render stops the loop after that frame even if render returns true', () => {
  let ref;
  const { clock, frames, loop } = rig({
    render: (info) => {
      frames.push(info);
      ref.destroy();
      return true;
    },
  });
  ref = loop;
  loop.invalidate();
  assert.equal(clock.runUntilIdle(), 1);
  assert.equal(frames.length, 1);
  assert.equal(loop.destroyed, true);
});

test('a loop constructed hidden renders nothing until shown', () => {
  let pollHidden = true;
  const { clock, frames, loop } = rig({ isHidden: () => pollHidden });
  assert.equal(loop.hidden, true, 'initial state comes from the poll');
  loop.invalidate();
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 0);
  pollHidden = false;
  loop.setHidden(false);
  assert.equal(clock.runUntilIdle(), 1);
  loop.destroy();
});

test('a poll-only hide racing a pending frame keeps the work and catches up on the next event', () => {
  let pollHidden = false;
  let listener = null;
  const { clock, frames, loop } = rig({
    isHidden: () => pollHidden,
    onVisibilityChange: (cb) => { listener = cb; return () => {}; },
  });
  loop.invalidate();
  assert.equal(clock.pending, 1);
  pollHidden = true; // the document hides before the event arrives: the tick poll sees it first
  assert.equal(clock.runFrame(), 1, 'the queued callback ran but drew nothing');
  assert.equal(frames.length, 0);
  assert.equal(loop.hidden, true, 'the raced tick synced the internal flag from the poll');
  assert.equal(loop.dirty, true);
  pollHidden = false;
  listener(false); // the late event now transitions hidden -> visible and schedules the catch-up
  assert.equal(clock.runUntilIdle(), 1);
  assert.equal(frames.length, 1);
  loop.destroy();
});

test('a visibility callback invoked with no value falls back to the poll', () => {
  let pollHidden = false;
  let listener = null;
  const { clock, frames, loop } = rig({
    isHidden: () => pollHidden,
    onVisibilityChange: (cb) => { listener = cb; return () => {}; },
  });
  pollHidden = true;
  listener(); // no argument: the loop must ask the poll
  assert.equal(loop.hidden, true);
  loop.invalidate();
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 0);
  pollHidden = false;
  listener();
  assert.equal(loop.hidden, false);
  assert.equal(clock.runUntilIdle(), 1);
  loop.destroy();
});

test('a throwing render clears the animating flag', () => {
  const { clock, loop } = rig({ render: () => { throw new Error('draw failed'); } });
  loop.setAnimating(true);
  assert.equal(loop.animating, true);
  assert.throws(() => clock.runFrame(), /draw failed/);
  assert.equal(loop.animating, false);
  loop.destroy();
});

test('a throwing unsubscribe does not stop the other unsubscribes on destroy', () => {
  let secondCalled = false;
  const { loop } = rig({
    onVisibilityChange: () => () => { throw new Error('unsub failed'); },
    onIntersectionChange: () => () => { secondCalled = true; },
  });
  loop.destroy();
  assert.equal(secondCalled, true);
});

test('browserEnv without an element has no intersection gate, and a window without cancelAnimationFrame is safe', () => {
  const clock = createManualClock({ frameMs: 20 });
  const fakeWin = { requestAnimationFrame: clock.requestFrame }; // no cancelAnimationFrame
  let optsSeen = null;
  class FakeIO {
    constructor(cb, opts) { optsSeen = opts; }
    observe() {}
    disconnect() {}
  }
  const noElement = browserEnv({ window: fakeWin, IntersectionObserver: FakeIO });
  assert.equal(noElement.onIntersectionChange, undefined);
  assert.equal(noElement.isOnScreen(), true);
  assert.equal(typeof noElement.cancelFrame, 'function', 'missing cancelAnimationFrame degrades to a no-op');

  const frames = [];
  const loop = createRenderLoop({ ...noElement, render: (info) => frames.push(info) });
  loop.invalidate();
  loop.destroy(); // cancels via the no-op: must not throw even though the fake queue still holds the cb
  assert.equal(loop.destroyed, true);
  assert.equal(clock.runFrame(), 1, 'the stale queued callback still fired and was ignored after destroy');
  assert.equal(frames.length, 0);

  browserEnv({ window: fakeWin, element: {}, IntersectionObserver: FakeIO }).onIntersectionChange(() => {})();
  assert.deepEqual(optsSeen, { threshold: 0 });
});

// PHONE-REVIEW fix (row t_261216075235cdb0cf): a render that returned true asked for another frame
// without recording it, so a hide/off-screen block (between frames, or during the returning render)
// stranded the animation — `result === true` was not recorded in dirty or animating. Both tests
// below were RED on `const wantsMore = result === true || animating || dirty;`.

test('a return-true animation survives a hide between frames and finishes on show', () => {
  // The tween is driven purely by render returning true (no animating flag): frame 0 drew and
  // frame 1 is pending when the document hides.
  const { clock, frames, loop } = rig({
    render: (info) => {
      frames.push(info);
      return info.frame < 9; // ten frames, the tenth settles the tween
    },
  });
  loop.invalidate(); // the delta starts the tween
  assert.equal(clock.runFrame(), 1);
  assert.equal(frames.length, 1);
  assert.equal(clock.pending, 1, 'the tween asked for its next frame');
  loop.setHidden(true);
  assert.equal(clock.pending, 0, 'the pending frame was cancelled');
  clock.advance(10000); // 10 s hidden: renders nothing, keeps the requested frame
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 1);
  loop.setHidden(false);
  assert.equal(clock.pending, 1, 'show resumes the animation with one catch-up frame');
  assert.equal(clock.runUntilIdle(), 9, 'the tween runs its remaining frames');
  assert.equal(frames.length, 10);
  assert.equal(loop.framesRendered, 10, 'the animation finished instead of being stranded');
  assert.equal(loop.pending, false);
  clock.advance(5000);
  assert.equal(clock.runFrame(), 0, 'settled: silence after the animation finished');
  loop.destroy();
});

test('an off-screen applied during the returning render keeps the animation for the next show', () => {
  // The catch-up frame itself scrolls the canvas off screen (e.g. the route it opened moved it
  // away) and still returns true: the requested next frame must survive that block too.
  let ref;
  const { clock, frames, loop } = rig({
    render: (info) => {
      frames.push(info);
      if (info.frame === 0) ref.setOnScreen(false);
      return info.frame < 9; // ten frames, the tenth settles the tween
    },
  });
  ref = loop;
  loop.invalidate(); // the delta
  loop.setOnScreen(false); // off screen before the first draw: the invalidate is the kept work
  clock.advance(1000);
  loop.setOnScreen(true);
  assert.equal(clock.pending, 1, 'back on screen: one catch-up frame');
  assert.equal(clock.runFrame(), 1); // the returning render goes off screen mid-frame
  assert.equal(loop.onScreen, false, 'the render scrolled the canvas off screen mid-frame');
  assert.equal(frames.length, 1);
  assert.equal(clock.pending, 0, 'blocked during the render: no frame is scheduled');
  clock.advance(1000);
  assert.equal(clock.runFrame(), 0, 'still off screen: nothing renders');
  loop.setOnScreen(true);
  assert.equal(clock.runUntilIdle(), 9, 'the next show resumes the tween where it was blocked');
  assert.equal(frames.length, 10);
  assert.equal(loop.framesRendered, 10, 'the animation finished instead of being stranded');
  loop.destroy();
});

test('a throwing render does not resurrect a requested frame on a later show', () => {
  // The remembered request is loop state, so it follows the error contract too: a failed draw
  // stops the loop, and only a fresh invalidate() starts it again — a hide/show alone must not
  // quietly re-arm the animation the host believes it stopped.
  let boom = false;
  const { clock, frames, loop } = rig({
    render: (info) => {
      if (boom) throw new Error('draw failed');
      frames.push(info);
      return info.frame < 9; // the tween runs on render-true alone
    },
  });
  loop.invalidate();
  clock.runFrame(); // frame 0 returns true: a next frame is requested and pending
  assert.equal(clock.pending, 1);
  boom = true;
  assert.throws(() => clock.runFrame(), /draw failed/);
  assert.equal(loop.pending, false, 'the failed draw stopped the loop');
  boom = false;
  loop.setHidden(true);
  loop.setHidden(false);
  assert.equal(clock.pending, 0, 'the requested frame was dropped with the error, not kept for the catch-up');
  clock.advance(10000);
  assert.equal(clock.runFrame(), 0);
  assert.equal(frames.length, 1, 'nothing drew: the loop waited for a real invalidation');
  loop.invalidate(); // the documented restart
  assert.equal(clock.runUntilIdle(), 9, 'the tween finishes from where it stopped');
  assert.equal(frames.length, 10, 'frame 0 plus the nine the restart ran');
  loop.destroy();
});
