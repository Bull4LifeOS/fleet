// Tests for piece camera-tour: a pure (tour, index, clock) state machine over saved presets.
// Time is a fake clock: the host feeds tick(ms) deltas (here directly, and once through the
// rest piece's manual clock); legs are camera-piece planFocus plans, frames counted per tick.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createCameraTour, DEFAULT_DWELL_MS, DEFAULT_FRAME_BUDGET } from '../pieces/camera-tour/camera-tour.mjs';
import { createPreset, createPresetForRegion, createPresetStore } from '../pieces/scene-presets/scene-presets.mjs';
import { createCameraState } from '../pieces/camera/camera.mjs';
import { layout } from '../pieces/layout/layout.mjs';
import { createManualClock } from '../pieces/rest/rest.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

function preset(name, i, cameraOverrides = {}) {
  return createPreset(name, {
    camera: {
      target: { x: i * 100, y: 0, z: i * 10 },
      azimuth: 0.1 * i,
      polar: 0.65,
      radius: 40 + i * 15,
      ...cameraOverrides,
    },
  });
}

function presetsABC() {
  return [preset('alpha', 0), preset('bravo', 1), preset('charlie', 2)];
}

function makeTour(presets, extra = {}) {
  return createCameraTour({
    presets,
    dwellMs: 1000,
    frameMs: 10,
    transitionFrames: 4,
    ...extra,
  });
}

/** Tick the fake clock one frame at a time until the tour settles into a dwell. */
function driveToDwell(tour, maxTicks = 10000) {
  let frames = 0;
  for (let i = 0; i < maxTicks; i++) {
    const s = tour.tick(10);
    frames += s.framesRendered;
    if (s.status === 'dwell') return { frames, state: s };
    assert.notEqual(s.status, 'empty', 'driveToDwell must not run into an empty tour');
  }
  throw new Error('tour never settled into a dwell');
}

test('construction lands instantly on the first preset and snapshots are frozen copies', () => {
  const [a, b] = presetsABC();
  const tour = makeTour([a, b]);
  const s = tour.state();
  assert.equal(s.status, 'dwell');
  assert.equal(s.name, 'alpha');
  assert.equal(s.index, 0);
  assert.deepEqual(s.camera, a.camera);
  assert.equal(s.dwellRemainingMs, 1000);
  assert.equal(s.paused, false);
  assert.deepEqual(s.visited, ['alpha']);
  assert.deepEqual(s.stops, ['alpha', 'bravo']);
  assert.ok(Object.isFrozen(s) && Object.isFrozen(s.camera) && Object.isFrozen(s.visited));
  assert.equal(DEFAULT_DWELL_MS, 2000);
  assert.equal(DEFAULT_FRAME_BUDGET, 30);
});

test('constructor copies preset data: later mutation of the input changes nothing', () => {
  const raw = JSON.parse(JSON.stringify(preset('alpha', 0)));
  const tour = makeTour([raw, preset('bravo', 1)]);
  raw.camera.radius = 9999;
  raw.camera.target.x = -5555;
  assert.equal(tour.state().camera.radius, 40);
  assert.equal(tour.state().camera.target.x, 0);
});

test('next/prev walk the playlist order exactly and stop at both ends by default', () => {
  const [a, b, c] = presetsABC();
  const tour = makeTour([a, b, c]);

  tour.next();
  assert.equal(tour.state().name, 'bravo');
  assert.equal(tour.state().status, 'transition');
  let r = driveToDwell(tour);
  assert.equal(r.frames, 4);
  assert.deepEqual(r.state.camera, b.camera);
  assert.deepEqual(r.state.visited, ['alpha', 'bravo']);

  tour.next();
  r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, c.camera);
  assert.equal(r.state.index, 2);

  // Stop rule at the far end: next() is a no-op, dwell untouched.
  tour.tick(400);
  const atEnd = tour.next();
  assert.equal(atEnd.status, 'dwell');
  assert.equal(atEnd.name, 'charlie');
  assert.equal(atEnd.dwellRemainingMs, 600);
  assert.equal(atEnd.changed, false);

  tour.prev();
  r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, b.camera);
  tour.prev();
  r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, a.camera);

  // Stop rule at the near end.
  tour.tick(400);
  const atStart = tour.prev();
  assert.equal(atStart.name, 'alpha');
  assert.equal(atStart.dwellRemainingMs, 600);
  assert.equal(atStart.changed, false);
  assert.deepEqual(tour.report().visited, ['alpha', 'bravo', 'charlie', 'bravo', 'alpha']);
});

test('wrap mode loops at both ends instead of stopping', () => {
  const [a, b] = presetsABC();
  const tour = makeTour([a, b], { wrap: true });

  tour.prev(); // wraps backwards to bravo
  let r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, b.camera);
  assert.equal(tour.report().wraps, 1);

  tour.next(); // wraps forwards back to alpha
  r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, a.camera);
  assert.equal(tour.report().wraps, 2);
  assert.deepEqual(r.state.visited, ['alpha', 'bravo', 'alpha']);
});

test('goto lands exactly on the named preset camera state', () => {
  const [a, b, c] = presetsABC();
  const tour = makeTour([a, b, c]);
  tour.goto('charlie');
  assert.equal(tour.state().name, 'charlie');
  assert.equal(tour.state().status, 'transition');
  const r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, c.camera);
  assert.equal(r.state.transitions, 1);

  // goto the stop we already dwell on is a no-op (dwell not reset).
  tour.tick(250);
  const again = tour.goto('charlie');
  assert.equal(again.status, 'dwell');
  assert.equal(again.dwellRemainingMs, 750);
  assert.equal(again.changed, false);
});

test('goto a preset already at the current pose lands instantly with 0 frames', () => {
  const a = preset('alpha', 0);
  const samePose = createPreset('alpha-copy', {
    camera: { target: { x: 0, y: 0, z: 0 }, azimuth: 0, polar: 0.65, radius: 40 },
  });
  const tour = makeTour([a, samePose]);
  const s = tour.goto('alpha-copy');
  assert.equal(s.status, 'dwell');
  assert.equal(s.name, 'alpha-copy');
  assert.equal(s.framesRendered, 0);
  assert.deepEqual(s.camera, samePose.camera);
  assert.equal(tour.report().transitions, 1);
  assert.equal(tour.report().frames, 0);
});

test('manual navigation mid-transition replans from the interpolated pose', () => {
  const [a, b, c] = presetsABC();
  const tour = makeTour([a, b, c]);
  tour.next();
  tour.tick(10);
  tour.tick(10);
  const mid = tour.state();
  assert.equal(mid.name, 'bravo');
  assert.equal(mid.framesIntoTransition, 2);
  assert.notDeepEqual(mid.camera, a.camera);
  assert.notDeepEqual(mid.camera, b.camera);

  const replan = tour.goto('charlie');
  assert.equal(replan.name, 'charlie');
  assert.equal(replan.framesIntoTransition, 0);
  assert.deepEqual(replan.camera, mid.camera, 'replan starts where the cancelled leg stood');
  assert.equal(tour.report().transitions, 0, 'the cancelled leg does not count');

  const r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, c.camera);
  assert.equal(tour.report().transitions, 1);
  assert.equal(tour.report().maxTransitionFrames, 4);
});

test('each transition respects the frame budget and renders 0 frames while paused', () => {
  const tour = makeTour(presetsABC(), { transitionFrames: 30, frameBudget: 30 });
  tour.next();
  const r = driveToDwell(tour);
  assert.equal(r.frames, 30, 'a full-budget leg renders exactly the budget, never more');
  assert.ok(r.frames <= DEFAULT_FRAME_BUDGET);
  assert.equal(tour.report().maxTransitionFrames, 30);
  assert.equal(tour.report().frames, 30);

  tour.pause();
  const frozen = tour.tick(100000);
  assert.equal(frozen.framesRendered, 0, 'paused ticks render nothing');
  assert.equal(frozen.changed, false);
  assert.equal(tour.report().frames, 30);
  tour.resume();

  // A leg configured above the budget is refused at construction.
  assert.throws(
    () => makeTour(presetsABC(), { transitionFrames: 31, frameBudget: 30 }),
    /transitionFrames/,
  );
});

test('dwell expiry auto-advances through the playlist and finishes done at the last stop', () => {
  const tour = makeTour(presetsABC(), { dwellMs: 100 });
  let guard = 0;
  while (tour.state().status !== 'done' && guard++ < 10000) tour.tick(10);
  const rep = tour.report();
  assert.equal(rep.status, 'done');
  assert.equal(rep.done, true);
  assert.deepEqual(rep.visited, ['alpha', 'bravo', 'charlie']);
  assert.equal(rep.transitions, 2);
  assert.equal(rep.frames, 8);
  // At rest after done: ticks render nothing, ever.
  assert.equal(tour.tick(100000).framesRendered, 0);
  // Manual prev revives a finished tour.
  tour.prev();
  assert.equal(tour.state().status, 'transition');
  const r = driveToDwell(tour);
  assert.equal(r.state.name, 'bravo');
});

test('per-stop dwell overrides the tour default', () => {
  const [a, b, c] = presetsABC();
  const tour = makeTour([{ preset: a, dwellMs: 500 }, { preset: b, dwellMs: 100 }, c], { dwellMs: 1000 });
  assert.equal(tour.state().dwellRemainingMs, 500);
  tour.tick(500); // alpha dwell expires -> transition to bravo
  assert.equal(tour.state().status, 'transition');
  assert.equal(tour.state().name, 'bravo');
  let r = driveToDwell(tour);
  assert.equal(r.state.dwellRemainingMs, 100);
  tour.tick(100); // bravo dwell expires -> charlie, on the tour-default dwell after landing
  r = driveToDwell(tour);
  assert.equal(r.state.name, 'charlie');
  assert.equal(r.state.dwellRemainingMs, 1000);
});

test('pause freezes the dwell countdown and resume continues the remainder', () => {
  const tour = makeTour(presetsABC(), { dwellMs: 1000 });
  tour.tick(400);
  assert.equal(tour.state().dwellRemainingMs, 600);

  tour.pause();
  tour.pause(); // idempotent
  const during = tour.tick(100000);
  assert.equal(during.framesRendered, 0);
  assert.equal(during.name, 'alpha');
  assert.equal(during.dwellRemainingMs, 600, 'paused time does not count down the dwell');

  tour.resume();
  tour.resume(); // idempotent
  tour.tick(599);
  assert.equal(tour.state().name, 'alpha');
  assert.equal(tour.state().status, 'dwell');
  tour.tick(1); // the remainder runs out exactly here
  assert.equal(tour.state().status, 'transition');
  assert.equal(tour.state().name, 'bravo');
});

test('pause also freezes a transition; manual navigation while paused renders 0 frames', () => {
  const [a, b] = presetsABC();
  const tour = makeTour([a, b]);
  tour.next();
  tour.tick(10);
  tour.pause();
  assert.equal(tour.tick(100000).framesRendered, 0);
  assert.equal(tour.state().framesIntoTransition, 1);
  tour.resume();
  const r = driveToDwell(tour);
  assert.equal(r.frames, 3, 'only the remaining frames render after resume');
  assert.deepEqual(r.state.camera, b.camera);

  tour.pause();
  tour.prev(); // re-aims while paused, renders nothing
  assert.equal(tour.state().status, 'transition');
  assert.equal(tour.tick(100000).framesRendered, 0);
  assert.deepEqual(tour.state().camera, b.camera);
  tour.resume();
  assert.deepEqual(driveToDwell(tour).state.camera, a.camera);
});

test('autoplay:false starts paused at the first stop', () => {
  const tour = makeTour(presetsABC(), { autoplay: false, dwellMs: 100 });
  assert.equal(tour.state().paused, true);
  assert.equal(tour.tick(100000).framesRendered, 0);
  assert.equal(tour.state().name, 'alpha');
  tour.resume();
  tour.tick(100);
  assert.equal(tour.state().name, 'bravo');
});

test('a preset deleted mid-tour is skipped and named in the report', () => {
  const store = createPresetStore();
  for (const p of presetsABC()) store.save(p);
  store.save(preset('delta', 3));
  const tour = makeTour(['alpha', 'bravo', 'charlie', 'delta'], { store, dwellMs: 100 });

  assert.equal(store.delete('bravo'), true, 'preset deleted from the backing store mid-tour');
  tour.tick(100); // alpha dwell expires: bravo is attempted, found deleted, skipped
  assert.equal(tour.state().name, 'charlie');
  const r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, preset('charlie', 2).camera);
  const rep = tour.report();
  assert.deepEqual(rep.skipped, ['bravo']);
  assert.deepEqual(rep.visited, ['alpha', 'charlie']);

  tour.goto('delta');
  assert.deepEqual(driveToDwell(tour).state.camera, preset('delta', 3).camera);

  // Deleting everything left: the next expiry reports empty, naming every deleted stop.
  store.delete('alpha');
  store.delete('charlie');
  store.delete('delta');
  const s = tour.tick(100000);
  assert.equal(s.status, 'empty');
  assert.equal(s.name, null);
  assert.equal(s.index, -1);
  const rep2 = tour.report();
  assert.equal(rep2.empty, true);
  assert.deepEqual(rep2.skipped, ['bravo', 'alpha', 'charlie', 'delta']);
  // Never throws, never renders, navigation is a harmless no-op.
  assert.equal(tour.tick(1000).framesRendered, 0);
  assert.equal(tour.next().status, 'empty');
  assert.equal(tour.prev().status, 'empty');
});

test('an all-deleted tour reports empty at construction and never throws', () => {
  const store = createPresetStore();
  const tour = makeTour(['ghost-a', 'ghost-b'], { store });
  const s = tour.state();
  assert.equal(s.status, 'empty');
  assert.equal(s.name, null);
  assert.equal(s.index, -1);
  assert.deepEqual(s.camera, createCameraState({}), 'camera rests on the default pose');
  assert.deepEqual(tour.report().skipped, ['ghost-a', 'ghost-b']);
  assert.equal(tour.tick(5000).framesRendered, 0);
  assert.equal(tour.next().status, 'empty');

  const noStops = makeTour([]);
  assert.equal(noStops.state().status, 'empty');
  assert.deepEqual(noStops.report().skipped, []);
});

test('startName lands on the named stop at construction', () => {
  const store = createPresetStore();
  for (const p of presetsABC()) store.save(p);
  const tour = makeTour(['alpha', 'bravo', 'charlie'], { store, startName: 'bravo' });
  const s = tour.state();
  assert.equal(s.status, 'dwell');
  assert.equal(s.name, 'bravo');
  assert.equal(s.index, 1);
  assert.deepEqual(s.camera, preset('bravo', 1).camera);
  assert.deepEqual(s.visited, ['bravo']);
  assert.deepEqual(tour.report().skipped, []);
});

test('startName naming a deleted stop at the playlist end lands on a surviving earlier stop', () => {
  const store = createPresetStore();
  for (const p of presetsABC()) store.save(p);
  store.delete('charlie');
  const tour = makeTour(['alpha', 'bravo', 'charlie'], { store, startName: 'charlie' });
  const s = tour.state();
  assert.equal(s.status, 'dwell');
  assert.equal(s.name, 'alpha');
  assert.equal(s.index, 0);
  assert.deepEqual(s.camera, preset('alpha', 0).camera);
  assert.deepEqual(s.visited, ['alpha']);
  assert.deepEqual(tour.report().skipped, ['charlie']);
  // The tour keeps playing from the stop it landed on and never reports empty.
  tour.tick(1000); // alpha dwell expires: the walk heads for bravo
  assert.equal(tour.state().name, 'bravo');
  assert.deepEqual(driveToDwell(tour).state.camera, preset('bravo', 1).camera);
});

test('startName naming a deleted mid-playlist stop wraps to the first surviving stop', () => {
  const store = createPresetStore();
  store.save(preset('alpha', 0));
  store.save(preset('bravo', 1));
  store.save(preset('charlie', 2));
  store.save(preset('delta', 3));
  store.delete('bravo');
  store.delete('charlie');
  store.delete('delta');
  const tour = makeTour(['alpha', 'bravo', 'charlie', 'delta'], { store, startName: 'bravo' });
  const s = tour.state();
  assert.equal(s.status, 'dwell');
  assert.equal(s.name, 'alpha');
  assert.equal(s.index, 0);
  assert.deepEqual(s.camera, preset('alpha', 0).camera);
  assert.deepEqual(tour.report().skipped, ['bravo', 'charlie', 'delta']);
});

test('a startName whose whole playlist is deleted still reports empty with every name skipped', () => {
  const store = createPresetStore();
  const tour = makeTour(['alpha', 'bravo'], { store, startName: 'bravo' });
  const s = tour.state();
  assert.equal(s.status, 'empty');
  assert.equal(s.name, null);
  assert.equal(s.index, -1);
  // Skipped names stay in encounter order: the named start is attempted first, then the wrap.
  assert.deepEqual(tour.report().skipped, ['bravo', 'alpha']);
  assert.equal(tour.tick(5000).framesRendered, 0);
  assert.equal(tour.next().status, 'empty');
});

test('startName absent from a non-empty playlist is refused with RangeError before placement', () => {
  // The wrapped placement scan can only run with a numeric startIndex: the constructor
  // refuses an absent startName against indexByName first, so it never computes NaN or
  // dereferences entries[NaN] as a TypeError.
  const byName = new Map([['alpha', preset('alpha', 0)], ['bravo', preset('bravo', 1)]]);
  let resolverCalls = 0;
  let caught;
  try {
    createCameraTour({
      presets: ['alpha', 'bravo'],
      startName: 'ghost',
      resolvePreset: (name) => {
        resolverCalls += 1;
        return byName.get(name);
      },
    });
  } catch (err) {
    caught = err;
  }
  assert.ok(caught instanceof RangeError, 'absent startName is a RangeError, not a TypeError from NaN indexing');
  assert.ok(!(caught instanceof TypeError));
  assert.match(caught.message, /startName: "ghost" is not in the tour playlist/);
  assert.equal(resolverCalls, 0, 'placement never runs when startName is absent');

  const store = createPresetStore();
  store.save(preset('alpha', 0));
  assert.throws(
    () => makeTour(['alpha'], { store, startName: 'ghost' }),
    (err) => err instanceof RangeError && /startName: "ghost" is not in the tour playlist/.test(err.message),
  );
});

test('goto a deleted playlist preset records it skipped and stays; goto an unknown name throws untouched', () => {
  const store = createPresetStore();
  for (const p of presetsABC()) store.save(p);
  const tour = makeTour(['alpha', 'bravo', 'charlie'], { store });
  store.delete('bravo');

  const s = tour.goto('bravo');
  assert.equal(s.name, 'alpha');
  assert.equal(s.status, 'dwell');
  assert.deepEqual(tour.report().skipped, ['bravo']);

  const before = tour.state();
  assert.throws(() => tour.goto('not-in-tour'), /not-in-tour/);
  const after = tour.state();
  assert.equal(after.name, before.name);
  assert.equal(after.dwellRemainingMs, before.dwellRemainingMs);
  assert.equal(after.status, before.status);
});

test('removePreset marks a stop deleted; a leg already flying to it still lands, later visits skip it', () => {
  const [a, b, c] = presetsABC();
  const tour = makeTour([a, b, c], { dwellMs: 100 });
  assert.equal(tour.removePreset('bravo'), true);
  assert.equal(tour.removePreset('bravo'), false, 'second removal reports false');
  assert.throws(() => tour.removePreset('nope'), /nope/);

  tour.tick(100); // attempts bravo -> skipped, heads to charlie
  assert.equal(tour.state().name, 'charlie');
  assert.deepEqual(tour.report().skipped, ['bravo']);
  driveToDwell(tour);

  // Mid-leg deletion: the snapshot leg lands, then the stop is skipped on the way back.
  const tour2 = makeTour([a, b, c]);
  tour2.next();
  tour2.tick(10);
  tour2.removePreset('bravo');
  const landed = driveToDwell(tour2);
  assert.deepEqual(landed.state.camera, b.camera);
  tour2.next();
  driveToDwell(tour2); // charlie
  tour2.prev(); // bravo deleted -> skipped, back to alpha
  const back = driveToDwell(tour2);
  assert.deepEqual(back.state.camera, a.camera);
  assert.deepEqual(tour2.report().skipped, ['bravo']);
});

test('invalid configuration is refused with the field named', () => {
  const good = presetsABC();
  const plants = [
    ['missing presets', () => createCameraTour({}), /presets/],
    ['presets not an array', () => createCameraTour({ presets: 'alpha' }), /presets/],
    ['duplicate names', () => makeTour([good[0], good[0]]), /duplicate/],
    ['negative dwellMs', () => makeTour(good, { dwellMs: -1 }), /dwellMs/],
    ['zero frameMs', () => makeTour(good, { frameMs: 0 }), /frameMs/],
    ['frameBudget zero', () => makeTour(good, { frameBudget: 0 }), /frameBudget/],
    ['fractional transitionFrames', () => makeTour(good, { transitionFrames: 2.5 }), /transitionFrames/],
    ['non-boolean wrap', () => makeTour(good, { wrap: 'yes' }), /wrap/],
    ['store and resolvePreset together', () => makeTour(['alpha'], { store: createPresetStore(), resolvePreset: () => undefined }), /mutually exclusive/],
    ['unknown option key', () => makeTour(good, { bogusOption: 1 }), /bogusOption/],
    ['unknown wrapper key', () => makeTour([{ name: 'alpha', bogus: 1 }], { store: createPresetStore() }), /bogus/],
    ['negative entry dwellMs', () => makeTour([{ preset: good[0], dwellMs: -5 }]), /dwellMs/],
    ['startName not in playlist', () => makeTour(good, { startName: 'zzz' }), /startName/],
  ];
  for (const [label, fn, re] of plants) {
    assert.throws(fn, re, `plant refused: ${label}`);
  }

  const rawBad = JSON.parse(JSON.stringify(good[0]));
  rawBad.camera.radius = 99999;
  assert.throws(() => makeTour([rawBad]), /camera\.radius/, 'invalid preset refused naming its field');

  const tour = makeTour(good);
  assert.throws(() => tour.tick(-1), /ms/);
  assert.throws(() => tour.tick(Number.NaN), /ms/);
  assert.throws(() => tour.tick('10'), /ms/);
});

test('a resolver returning an invalid preset throws naming the field, not a silent skip', () => {
  const bad = JSON.parse(JSON.stringify(preset('bravo', 1)));
  bad.camera.polar = 9;
  const byName = new Map([['alpha', preset('alpha', 0)], ['bravo', bad]]);
  const tour = makeTour(['alpha', 'bravo'], { resolvePreset: (n) => byName.get(n) });
  assert.throws(() => tour.next(), /camera\.polar/);
  assert.equal(tour.state().name, 'alpha', 'state untouched by the refused preset');
});

test('fake manual-clock deltas drive the tour frame by frame to done, then rest', () => {
  const clock = createManualClock({ frameMs: 10 });
  const tour = makeTour(presetsABC(), { dwellMs: 30, transitionFrames: 3 });
  let frames = 0;
  let guard = 0;
  while (tour.state().status !== 'done' && guard++ < 10000) {
    clock.advance(10); // fake clock: one frame of elapsed time, no real timers
    frames += tour.tick(10).framesRendered;
  }
  assert.equal(clock.now, guard * 10);
  assert.equal(frames, 6, 'two legs of three frames each');
  assert.equal(tour.report().transitions, 2);
  clock.advance(60000);
  assert.equal(clock.runFrame(), 0, 'nothing pending on the clock at rest');
  assert.equal(tour.tick(10).framesRendered, 0);
});

test('a tour over the real snapshot regions lands exactly on each region preset pose', () => {
  const laid = layout(snap);
  assert.equal(laid.regions.length, 10);
  const tourPresets = laid.regions.map((rect) => createPresetForRegion(
    `tour-${rect.id.toLowerCase()}`, rect.id, laid.regions, { azimuth: 0.2, polar: 0.65 },
  ));
  const tour = makeTour(tourPresets);
  assert.deepEqual(tour.state().camera, tourPresets[0].camera);
  tour.goto('tour-r10');
  const r = driveToDwell(tour);
  assert.deepEqual(r.state.camera, tourPresets[9].camera);
  assert.equal(r.state.index, 9);
  assert.equal(tour.report().stops, 10);
});
