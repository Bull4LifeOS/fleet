import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createPerfHud, NO_READER_YET } from '../pieces/perf-hud/perf-hud.mjs';
import { createRenderLoop, createManualClock } from '../pieces/rest/rest.js';

// A rest loop on a manual clock whose render is wrapped by the hud (the production wiring:
// the scene draws, the hud counts only draws that returned without throwing).
function rigLoop(hud, { render, frameMs = 20, label = 'scene', source = 'rest-loop' } = {}) {
  const clock = createManualClock({ frameMs });
  let draws = 0;
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame,
    cancelFrame: clock.cancelFrame,
    render: hud.wrapRender((info) => {
      draws += 1;
      return render ? render(info) : undefined;
    }, { label, source }),
  });
  return { clock, loop, draws: () => draws };
}

test('counts only actual renders: scripted scenario exact, idle window 0', () => {
  const hud = createPerfHud();
  let mode = 'static';
  let animFrame = 0;
  const { clock, loop, draws } = rigLoop(hud, {
    render: () => {
      if (mode !== 'anim') return undefined;
      animFrame += 1;
      return animFrame < 5; // 5-frame animation, then settles
    },
  });

  clock.advance(20000); // 20 s idle before anything happens
  assert.equal(clock.runFrame(), 0, 'idle: nothing scheduled, nothing rendered');
  assert.equal(hud.stats().framesRendered, 0, 'idle window renders 0 frames');

  mode = 'anim'; animFrame = 0;
  loop.invalidate();
  assert.equal(clock.runUntilIdle(), 5, 'the animation needs exactly 5 frames');
  mode = 'static';
  loop.invalidate();
  assert.equal(clock.runUntilIdle(), 1, 'one static redraw');

  clock.advance(60000); // a full idle minute after settling
  assert.equal(clock.runFrame(), 0);
  assert.equal(loop.framesRendered, 6);
  assert.equal(draws(), 6, 'the scene drew 6 frames');
  assert.equal(hud.stats().framesRendered, 6, 'hud counted exactly the renders that happened');
  assert.equal(hud.read(clock.now).frames.value, 6);
  assert.equal(hud.framesRendered, 6);
  loop.destroy();
  hud.destroy();
});

test('counts only actual renders: a throwing render is not counted', () => {
  const hud = createPerfHud();
  let calls = 0;
  const { clock, loop } = rigLoop(hud, {
    render: () => {
      calls += 1;
      if (calls === 2) throw new Error('draw failed');
    },
  });
  loop.invalidate();
  clock.runUntilIdle();
  loop.invalidate();
  assert.throws(() => clock.runFrame(), /draw failed/, 'the error propagates out of the frame');
  assert.equal(loop.framesRendered, 1, 'rest counts only successful draws');
  assert.equal(hud.stats().framesRendered, 1, 'hud matches: the failed draw is not a rendered frame');
  loop.destroy();
  hud.destroy();
});

test('frame time and cpu_pct are ring means over the stated window', () => {
  const hud = createPerfHud({ ringCapacity: 240 });
  hud.push({ atMs: 1000, frameMs: 10, cpuPct: 10, source: 'scene-feed' });
  hud.push({ atMs: 1020, frameMs: 20, cpuPct: 20, source: 'scene-feed' });
  hud.push({ atMs: 1040, frameMs: 30, cpuPct: 60, source: 'scene-feed' });

  const r = hud.read(1040);
  assert.equal(r.label, 'scene');
  assert.equal(r.frameMs.value, 20, 'mean of 10, 20, 30');
  assert.equal(r.frameMs.source, 'scene-feed');
  assert.deepEqual(r.frameMs.window, { kind: 'ring', capacity: 240, samples: 3, spanMs: 40 });
  assert.equal(r.cpuPct.value, 30, 'mean of 10, 20, 60');
  assert.deepEqual(r.cpuPct.window, { kind: 'ring', capacity: 240, samples: 3, spanMs: 40 });
  assert.equal(r.ringSamples, 3);
  hud.destroy();
});

test('ring eviction drops oldest beyond capacity and counts it', () => {
  const hud = createPerfHud({ ringCapacity: 3 });
  for (const [i, frameMs] of [10, 20, 30, 40].entries()) {
    hud.push({ atMs: 1000 + i * 20, frameMs, cpuPct: frameMs });
  }
  const r = hud.read(1060);
  assert.equal(r.frameMs.value, 30, 'window is the last 3 samples: 20, 30, 40');
  assert.deepEqual(r.frameMs.window, { kind: 'ring', capacity: 3, samples: 3, spanMs: 40 });
  assert.equal(hud.stats().evicted, 1);
  assert.equal(hud.stats().ringSize, 3);
  assert.equal(hud.stats().samplesIn, 4, 'samples in counts every accepted push, evicted or not');
  hud.destroy();
});

test('a ring with no samples reads no reader yet, counted per read metric', () => {
  assert.equal(NO_READER_YET, 'no reader yet');
  const hud = createPerfHud();
  const r = hud.read(5000);
  assert.equal(r.frameMs.value, null, 'never a fake 0 that looks measured');
  assert.equal(r.frameMs.noReaderYet, true);
  assert.equal(r.cpuPct.value, null);
  assert.equal(r.cpuPct.noReaderYet, true);
  assert.equal(r.frames.value, 0, 'the frames counter is measured: zero renders happened');
  assert.equal(r.frames.noReaderYet, false);
  assert.equal(hud.stats().noReaderYetReads, 2, 'one count per no-reader metric read (frame time + cpu)');
  hud.read(6000);
  assert.equal(hud.stats().noReaderYetReads, 4, 'every further empty read counts again');
  hud.destroy();
});

test('a sample missing a metric contributes nothing to that metric (null, not 0)', () => {
  const hud = createPerfHud();
  hud.push({ atMs: 1000, frameMs: 12 }); // no cpuPct: the cpu reader has not reported yet
  const r = hud.read(1000);
  assert.equal(r.frameMs.value, 12);
  assert.equal(r.cpuPct.value, null);
  assert.equal(r.cpuPct.noReaderYet, true);
  assert.equal(hud.stats().noReaderYetReads, 1, 'only the cpu read counted');

  hud.push({ atMs: 1020, cpuPct: 0 }); // a measured 0 is a real reading, not an absence
  const r2 = hud.read(1020);
  assert.equal(r2.cpuPct.value, 0);
  assert.equal(r2.cpuPct.noReaderYet, false);
  assert.equal(hud.stats().noReaderYetReads, 1, 'no new no-reader count once cpu reported');
  hud.destroy();
});

test('readings older than the stated stale age are marked stale, never live', () => {
  const hud = createPerfHud({ staleAfterMs: 2000 });
  hud.push({ atMs: 1000, frameMs: 16, cpuPct: 40, source: 'scene-cpu-reader' });

  const live = hud.read(1500);
  assert.equal(live.frameMs.source, 'scene-cpu-reader', 'every number carries its source');
  assert.equal(live.frameMs.atMs, 1000);
  assert.equal(live.frameMs.ageMs, 500, 'every number carries its age');
  assert.equal(live.frameMs.stale, false);
  assert.equal(hud.read(3000).frameMs.stale, false, 'age == stale age is not yet stale (strictly greater)');

  const stale = hud.read(3001);
  assert.equal(stale.frameMs.ageMs, 2001);
  assert.equal(stale.frameMs.stale, true, 'past the stated age the reading is stale, never presented live');
  assert.equal(stale.cpuPct.stale, true);
  assert.ok(hud.lines(3001).some((l) => l.includes('[stale]')), 'stale lines say so');

  const future = createPerfHud();
  future.push({ atMs: 5000, cpuPct: 10 });
  const clamped = future.read(1000);
  assert.equal(clamped.cpuPct.ageMs, 0, 'clock skew clamps age to 0, never negative');
  assert.equal(clamped.cpuPct.stale, false);
  hud.destroy();
  future.destroy();
});

test('the hud adds 0 renders of its own at rest (fake timer, 60 s, no samples)', () => {
  const hud = createPerfHud();
  const events = [];
  hud.subscribe((e) => events.push(e));
  const { clock, loop } = rigLoop(hud);

  // 60 s of fake time pass with the loop wired but nothing invalidated and no samples fed:
  // the hud schedules nothing, renders nothing, updates nothing.
  for (let s = 0; s < 60; s++) {
    clock.advance(1000);
    assert.equal(clock.runFrame(), 0, `second ${s + 1}: no frame scheduled by anyone`);
  }
  assert.equal(clock.now, 60000);
  assert.equal(loop.framesRendered, 0);
  assert.equal(hud.stats().framesRendered, 0, 'rendered-at-rest = 0 is the hud proof too');
  assert.equal(hud.stats().sampleEvents, 0, 'no sample events, no hud updates');
  assert.equal(events.length, 0, 'subscribers were never called at rest');

  loop.invalidate(); // one real change: exactly one frame, one hud update riding it
  assert.equal(clock.runUntilIdle(), 1);
  assert.equal(hud.stats().framesRendered, 1);
  assert.equal(hud.stats().sampleEvents, 1);
  assert.equal(events.length, 1);
  loop.destroy();
  hud.destroy();
});

test('updates ride sample events only: push notifies synchronously, unsubscribe stops it', () => {
  const hud = createPerfHud();
  const seen = [];
  const off = hud.subscribe((e) => seen.push(e));
  assert.equal(hud.push({ atMs: 100, cpuPct: 5 }), true);
  assert.equal(seen.length, 1, 'notified synchronously inside push, no timer involved');
  assert.deepEqual(seen[0], { kind: 'sample', atMs: 100, label: 'scene', ringSize: 1, framesRendered: 0 });
  off();
  off(); // unsubscribe is idempotent
  hud.push({ atMs: 120, cpuPct: 6 });
  assert.equal(seen.length, 1, 'no notification after unsubscribe');
  assert.equal(hud.stats().sampleEvents, 2, 'the sample still landed in the ring');
  hud.destroy();
});

test('onRender frame time skips run-start frames and uses unclamped now deltas', () => {
  const hud = createPerfHud();
  // As rest reports them: dt 0 on the first frame of a run and after idle; dt clamped at 100.
  hud.onRender({ now: 0, dt: 0, frame: 0 });
  hud.onRender({ now: 16, dt: 16, frame: 1 });
  hud.onRender({ now: 32, dt: 16, frame: 2 });
  hud.onRender({ now: 60032, dt: 0, frame: 3 }); // after a 60 s idle gap: counted, no frame time
  hud.onRender({ now: 60048, dt: 16, frame: 4 });
  hud.onRender({ now: 60298, dt: 100, frame: 5 }); // true delta 250 ms, dt was clamped to 100

  const r = hud.read(60298);
  assert.equal(r.frames.value, 6, 'every render counted, including run-start frames');
  assert.equal(r.frameMs.window.samples, 4, 'frame times from renders 2, 3, 5, 6 only');
  assert.equal(r.frameMs.value, (16 + 16 + 16 + 250) / 4, 'unclamped now deltas, idle gap excluded');
  hud.destroy();
});

test('readings stay per label: cpu and frames never mix pieces', () => {
  const hud = createPerfHud();
  hud.push({ atMs: 1000, cpuPct: 10, label: 'scene' });
  hud.push({ atMs: 1000, cpuPct: 90, label: 'units' });
  hud.onRender({ now: 1000, dt: 0, frame: 0 }, { label: 'units' });
  hud.onRender({ now: 1016, dt: 16, frame: 1 }, { label: 'units' });

  const scene = hud.read(1016, 'scene');
  assert.equal(scene.cpuPct.value, 10);
  assert.equal(scene.frames.value, 0);
  assert.equal(scene.frameMs.noReaderYet, true, 'scene has frames from the scene loop only — none here');

  const units = hud.read(1016, 'units');
  assert.equal(units.cpuPct.value, 90);
  assert.equal(units.frames.value, 2);
  assert.equal(units.frameMs.value, 16);
  assert.deepEqual(units.frames.window, { kind: 'lifetime', samples: 2 });
  assert.deepEqual(hud.stats().framesByLabel, { scene: 0, units: 2 });
  hud.destroy();
});

test('lines carry source and age on every number; no reader yet instead of a fake 0', () => {
  const hud = createPerfHud({ staleAfterMs: 2000 });
  const empty = hud.lines(5000);
  assert.ok(empty.some((l) => l.includes('frame_ms no reader yet')), 'empty ring: frame_ms says no reader yet');
  assert.ok(empty.some((l) => l.includes('cpu_pct no reader yet')), 'empty ring: cpu_pct says no reader yet');
  assert.ok(!empty.some((l) => /frame_ms 0(\D|$)/.test(l)), 'never a fake frame_ms 0');
  assert.ok(empty.every((l) => l.includes('[src ')), 'every line carries its source');

  hud.push({ atMs: 1000, frameMs: 20, cpuPct: 42, source: 'scene-feed' });
  hud.onRender({ now: 1000, dt: 0, frame: 0 });
  const lines = hud.lines(1500);
  assert.ok(lines.includes('scene frames 1 [src rest-loop, now old]'), lines.join('\n'));
  assert.ok(lines.includes('scene frame_ms 20 [src scene-feed, now old, window 1/240 samples]'), lines.join('\n'));
  assert.ok(lines.includes('scene cpu_pct 42 [src scene-feed, now old, window 1/240 samples]'), lines.join('\n'));

  const staleLines = hud.lines(9000);
  assert.ok(staleLines.every((l) => l.includes('[stale]')), 'past the stale age every line is marked stale');
  hud.destroy();
});

test('read uses the injected now() when nowMs is omitted', () => {
  let t = 1000;
  const hud = createPerfHud({ now: () => t });
  hud.push({ atMs: 1000, cpuPct: 25 });
  assert.equal(hud.read().cpuPct.ageMs, 0);
  t = 1600;
  assert.equal(hud.read().cpuPct.ageMs, 600);
  assert.throws(() => hud.read('soon'), TypeError);
  hud.destroy();
});

test('constructor and sample refusals name the bad value', () => {
  assert.throws(() => createPerfHud({ ringCapacity: 0 }), RangeError);
  assert.throws(() => createPerfHud({ ringCapacity: 2.5 }), RangeError);
  assert.throws(() => createPerfHud({ staleAfterMs: -1 }), RangeError);
  assert.throws(() => createPerfHud({ now: 42 }), TypeError);
  assert.throws(() => createPerfHud({ defaultLabel: '' }), TypeError);

  const hud = createPerfHud();
  assert.throws(() => hud.push(null), TypeError);
  assert.throws(() => hud.push({ cpuPct: 1 }), TypeError, 'atMs is required');
  assert.throws(() => hud.push({ atMs: -5 }), RangeError);
  assert.throws(() => hud.push({ atMs: 0, frameMs: -1 }), RangeError);
  assert.throws(() => hud.push({ atMs: 0, frameMs: Number.NaN }), RangeError);
  assert.throws(() => hud.push({ atMs: 0, cpuPct: 'high' }), TypeError);
  assert.throws(() => hud.push({ atMs: 0, label: '' }), TypeError);
  assert.throws(() => hud.push({ atMs: 0, source: 7 }), TypeError);
  assert.throws(() => hud.onRender(null), TypeError);
  assert.throws(() => hud.onRender({ now: 'x' }), TypeError);
  assert.throws(() => hud.wrapRender(42), TypeError);
  assert.throws(() => hud.subscribe(42), TypeError);
  assert.throws(() => hud.read(), TypeError, 'read needs nowMs or an injected now()');
  assert.equal(hud.stats().samplesIn, 0, 'refused samples never enter the ring');
  hud.destroy();
});

test('destroy stops recording and notifying, idempotent; readings still answer', () => {
  const hud = createPerfHud();
  const seen = [];
  hud.subscribe((e) => seen.push(e));
  hud.push({ atMs: 1000, cpuPct: 33 });
  hud.destroy();
  hud.destroy(); // idempotent
  assert.equal(hud.destroyed, true);
  assert.equal(hud.push({ atMs: 1020, cpuPct: 99 }), false, 'push after destroy records nothing');
  assert.equal(hud.onRender({ now: 1020, dt: 20, frame: 0 }), false);
  assert.equal(seen.length, 1, 'nobody is notified after destroy');
  assert.equal(hud.stats().samplesIn, 1);
  assert.equal(hud.read(2000).cpuPct.value, 33, 'last readings still answer after destroy');

  // A wrapped render still draws (the scene is unaffected); the dead hud just stops counting.
  const hud2 = createPerfHud();
  hud2.destroy();
  let drew = 0;
  const counting = hud2.wrapRender(() => { drew += 1; });
  counting({ now: 0, dt: 0, frame: 0 });
  assert.equal(drew, 1);
  assert.equal(hud2.stats().framesRendered, 0);
});

test('capacity 1 ring holds only the newest sample; cpu_pct above 100 is measured, not clamped', () => {
  const hud = createPerfHud({ ringCapacity: 1 });
  hud.push({ atMs: 0, cpuPct: 150 }); // multicore process cpu can exceed 100: no invented cap
  hud.push({ atMs: 20, cpuPct: 50 });
  const r = hud.read(20);
  assert.equal(r.cpuPct.value, 50, 'only the newest sample survives a capacity-1 ring');
  assert.equal(hud.stats().evicted, 1);
  hud.destroy();
});

test('manual onRender without dt uses now deltas; a backwards clock contributes no frame time', () => {
  const hud = createPerfHud();
  hud.onRender({ now: 100 });
  hud.onRender({ now: 116 });
  hud.onRender({ now: 50 }); // clock went backwards: render counted, no frame time ingested
  hud.onRender({ now: 66 });
  const r = hud.read(116);
  assert.equal(r.frames.value, 4);
  assert.equal(r.frameMs.value, 16, 'deltas 16 and 16 only; the backwards jump added none');
  assert.equal(r.frameMs.window.samples, 2);
  hud.destroy();
});

test('wrapRender with no render counts only; a throwing listener propagates after recording', () => {
  const hud = createPerfHud();
  const counting = hud.wrapRender();
  assert.equal(counting({ now: 0, dt: 0, frame: 0 }), undefined);
  assert.equal(hud.stats().framesRendered, 1, 'counting-only wrap recorded the render');

  hud.subscribe(() => { throw new Error('listener failed'); });
  assert.throws(() => hud.push({ atMs: 20, cpuPct: 7 }), /listener failed/);
  assert.equal(hud.stats().samplesIn, 2, 'the sample was recorded before the listener threw (render + push)');
  assert.equal(hud.read(20).cpuPct.value, 7);
  hud.destroy();
});

test('stats() reports samples in, frames, evictions, no-reader reads and ring size together', () => {
  const hud = createPerfHud({ ringCapacity: 2 });
  hud.read(0); // +2 no-reader reads (frame_ms, cpu_pct)
  hud.push({ atMs: 0, frameMs: 10, cpuPct: 10 });
  hud.onRender({ now: 10, dt: 10, frame: 0 });
  hud.push({ atMs: 20, frameMs: 30, cpuPct: 30 }); // evicts the first push
  const s = hud.stats();
  assert.equal(s.samplesIn, 3, '2 pushes + 1 render sample');
  assert.equal(s.framesRendered, 1);
  assert.equal(s.sampleEvents, 3);
  assert.equal(s.evicted, 1);
  assert.equal(s.ringSize, 2);
  assert.equal(s.noReaderYetReads, 2);
  assert.equal(s.listeners, 0);
  hud.destroy();
});
