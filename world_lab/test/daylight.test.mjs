import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import { SCHEMA } from '../src/feed/contract.js';
import { ReplayBuffer } from '../pieces/replay/replay.js';
import { createRenderLoop, createManualClock } from '../pieces/rest/rest.js';
import {
  DAY_MS, HOUR_MS, SKY_KEYFRAMES,
  hourOfDay, light, lightForHour,
  createDaylightController, createDaylightRig,
} from '../pieces/daylight/daylight.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const MIDNIGHT_UTC = Date.UTC(2026, 11, 16, 0, 0, 0); // a 00:00:00 UTC clock reading
const atHour = (h) => MIDNIGHT_UTC + h * HOUR_MS;

function close(got, want, eps = 1e-9) {
  assert.ok(Math.abs(got - want) <= eps, `${got} ~= ${want}`);
}
function assertAllFinite(l) {
  for (const v of [l.hour, l.elevationRad, l.azimuthRad, l.dayFactor, l.sunIntensity, l.ambientIntensity,
    l.sunDirection.x, l.sunDirection.y, l.sunDirection.z, l.skyTint.r, l.skyTint.g, l.skyTint.b]) {
    assert.ok(Number.isFinite(v), `field is finite (${v})`);
  }
  assert.ok(Number.isInteger(l.sunColor) && l.sunColor >= 0 && l.sunColor <= 0xffffff);
  assert.ok(Number.isInteger(l.skyColor) && l.skyColor >= 0 && l.skyColor <= 0xffffff);
}
// A replay-shaped fake journal: range() like ReplayBuffer.range(), head moves by push().
function fakeJournal(fromMs, headMs) {
  const j = {
    fromMs, headMs,
    range() {
      return { from_at: new Date(j.fromMs).toISOString(), to_at: new Date(j.headMs).toISOString(), count: 0 };
    },
  };
  return j;
}

test('light(t) is deterministic and periodic over 24 h at 12 clock readings incl midnight and noon', () => {
  const readings = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22];
  assert.equal(readings.length, 12);
  for (const h of readings) {
    const t = atHour(h);
    const first = light(t);
    assert.deepEqual(light(t), first, `hour ${h}: same reading -> same light`);
    assert.deepEqual(light(t + DAY_MS), first, `hour ${h}: +24 h wraps to the same light`);
    assert.deepEqual(light(t + 7 * DAY_MS), first, `hour ${h}: +7 days wraps to the same light`);
    assert.deepEqual(lightForHour(h), first, `hour ${h}: hour core agrees with the epoch-ms reading`);
    assert.equal(first.hour, h);
    assertAllFinite(first);
  }
  assert.equal(lightForHour(0).phase, 'night', 'midnight reading included');
  assert.equal(lightForHour(12).phase, 'day', 'noon reading included');
});

test('scrubbing backward moves the light backward along the same curve (no hysteresis)', () => {
  // Pure curve: go forward to evening, then back; every reading matches the direct call.
  for (const h of [14, 18, 22, 9, 12, 0, 6, 9]) {
    assert.deepEqual(light(atHour(h)), lightForHour(h), `hour ${h} after scrubbing`);
  }
  // Through a real ReplayBuffer (empty deltas only advance the clock): the controller's seek
  // reads the journal the way the scrubber does, and returning to a time restores its light.
  const buffer = new ReplayBuffer(structuredClone(snap), { windowMs: DAY_MS * 2 });
  const baseMs = Date.parse(snap.at);
  for (let i = 1; i <= 24; i++) {
    buffer.push({ schema: SCHEMA, seq: i, at: new Date(baseMs + i * HOUR_MS).toISOString(), ops: [] });
  }
  const ctl = createDaylightController({ journal: buffer });
  const morning = baseMs + 3 * HOUR_MS; // 03:xx after the snapshot's 19:34 — still a kept time
  const firstLook = ctl.seek(morning).light;
  ctl.seek(baseMs + 20 * HOUR_MS);
  ctl.seek(baseMs + 23 * HOUR_MS);
  const backAgain = ctl.seek(morning).light;
  assert.deepEqual(backAgain, firstLook, 'seek(t), scrub away, back to t: identical light');
  assert.deepEqual(firstLook, light(morning));
  assert.deepEqual(firstLook, light(buffer.seek(morning)), 'light of the replayed state at t agrees');
  assert.equal(ctl.live, false, 'scrubbing back leaves LIVE');
  ctl.goLive();
  assert.equal(ctl.live, true);
  assert.deepEqual(ctl.light, light(buffer.range().to_at), 'LIVE follows the journal head');
  ctl.destroy();
});

test('at LIVE with a frozen head clock the light renders 0 frames over a scripted idle window; one tick renders then stops', () => {
  const clock = createManualClock({ frameMs: 20 });
  let headMs = atHour(8);
  const drawn = [];
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame,
    cancelFrame: clock.cancelFrame,
    render: () => { drawn.push(ctl.light); },
  });
  const ctl = createDaylightController({ journal: () => headMs, renderLoop: loop });
  ctl.goLive();
  assert.equal(clock.runUntilIdle(), 1, 'the first LIVE light draws exactly one frame');
  assert.equal(loop.framesRendered, 1);
  // Scripted 60 s idle window: fake timers advance, the head clock is frozen, the host polls
  // update() once per second as a live scene would — nothing changes, nothing renders.
  let idleFrames = 0;
  for (let s = 0; s < 60; s++) {
    clock.advance(1000);
    assert.equal(ctl.update().changed, false, `second ${s + 1}: frozen head, no change`);
    idleFrames += clock.runFrame();
  }
  assert.equal(idleFrames, 0, '0 frames over the idle window');
  assert.equal(loop.framesRendered, 1);
  assert.equal(loop.pending, false);
  // One clock tick: the head moves an hour, update() invalidates once, the loop draws it, stops.
  headMs += HOUR_MS;
  assert.equal(ctl.update().changed, true, 'one tick changes the light');
  assert.equal(clock.runUntilIdle(), 1, 'one tick renders its frames then stops');
  assert.equal(loop.framesRendered, 2);
  assert.equal(loop.stats().invalidations, 2, 'exactly one invalidation per emitted light (no coalesced extras)');
  assert.equal(drawn.at(-1).hour, 9);
  clock.advance(60000);
  assert.equal(clock.runFrame(), 0, 'settled: silence again');
  assert.equal(ctl.update().changed, false);
  assert.equal(clock.runFrame(), 0);
  ctl.destroy();
  loop.destroy();
});

test('NaN and out-of-range clock input clamps to a valid light, never throws, never emits NaN', () => {
  const midnight = light(0);
  for (const junk of [Number.NaN, Infinity, -Infinity, undefined, null, 'not a time', {}, [], true, new Date(Number.NaN)]) {
    let got;
    assert.doesNotThrow(() => { got = light(junk); }, `input (${String(junk)}) must not throw`);
    assert.deepEqual(got, midnight, `input (${String(junk)}) clamps to the midnight light`);
    assertAllFinite(got);
  }
  for (const wild of [1e15, -1e15, Number.MAX_SAFE_INTEGER, -Number.MAX_SAFE_INTEGER, 0.5, -0.5]) {
    assertAllFinite(light(wild));
    assertAllFinite(lightForHour(wild));
  }
  assert.equal(hourOfDay(-HOUR_MS), 23, 'negative times wrap onto the circle, never below 0');
  assert.deepEqual(lightForHour(-1), lightForHour(23));
  assert.deepEqual(lightForHour(25), lightForHour(1));
  assert.ok(hourOfDay(Number.NaN) >= 0 && hourOfDay(Number.NaN) < 24);
  // Controller seeks clamp the same way instead of throwing RangeError like seek() does.
  const j = fakeJournal(atHour(2), atHour(10));
  const ctl = createDaylightController({ journal: j });
  assert.doesNotThrow(() => ctl.seek(Number.NaN));
  assert.equal(ctl.light.hour, 2, 'junk seek clamps to the oldest kept time');
  ctl.seek(atHour(2) - 10 * DAY_MS);
  assert.equal(ctl.light.hour, 2, 'seek before the window clamps to its edge');
  ctl.seek(atHour(2) + 10 * DAY_MS);
  assert.equal(ctl.light.hour, 10, 'seek after the head clamps to the head');
  assert.equal(ctl.live, true, 'clamped to the head means LIVE');
  ctl.destroy();
});

test('exact anchors: midnight, noon, horizon crossings, noon symmetry, unit sun direction', () => {
  const noon = lightForHour(12);
  close(noon.elevationRad, Math.PI / 3);
  close(noon.azimuthRad, Math.PI);
  assert.equal(noon.sunIntensity, 3);
  assert.equal(noon.dayFactor, 1);
  assert.equal(noon.sunColor, 0xfff2df);
  assert.equal(noon.skyColor, 0x87bfe8);
  close(noon.sunDirection.y, Math.sqrt(3) / 2);
  close(noon.sunDirection.z, 0.5);
  assert.equal(noon.isDay, true);

  const midnight = lightForHour(0);
  close(midnight.elevationRad, -Math.PI / 3);
  assert.equal(midnight.sunIntensity, 0);
  assert.equal(midnight.skyColor, 0x0a0f24);
  assert.equal(midnight.ambientIntensity, 0.2);
  assert.equal(midnight.isDay, false);

  const dawn = lightForHour(6); // sunrise: due east on the horizon
  close(dawn.elevationRad, 0);
  close(dawn.sunDirection.x, 1);
  close(dawn.sunDirection.y, 0);
  assert.equal(dawn.phase, 'dawn');
  assert.equal(dawn.sunIntensity, 0, 'exactly on the horizon the sun contributes nothing');
  assert.equal(dawn.isDay, false);
  close(dawn.ambientIntensity, 0.6, 1e-12);

  const dusk = lightForHour(18); // sunset: due west
  close(dusk.sunDirection.x, -1);
  assert.equal(dusk.phase, 'dusk');

  close(lightForHour(8).sunIntensity, Math.sqrt(3), 1e-12);

  for (const d of [1, 2.5, 5.5]) {
    const a = lightForHour(12 - d);
    const b = lightForHour(12 + d);
    close(a.elevationRad, b.elevationRad);
    close(a.sunIntensity, b.sunIntensity);
    assert.equal(a.skyColor, b.skyColor, `sky is symmetric about noon at ±${d} h`);
  }
  for (const h of [0, 3.3, 6, 9.7, 12, 15.2, 18, 21.9]) {
    const { x, y, z } = lightForHour(h).sunDirection;
    close(Math.hypot(x, y, z), 1, 1e-12);
  }
});

test('clock input forms (epoch ms, Date, ISO, journal state) agree; utc offset shifts the day', () => {
  const ms = atHour(8);
  const iso = new Date(ms).toISOString();
  const want = light(ms);
  assert.deepEqual(light(new Date(ms)), want);
  assert.deepEqual(light(iso), want);
  assert.deepEqual(light({ at: iso }), want, 'a replay snapshot/delta state reads by its at');
  assert.deepEqual(light({ atMs: ms }), want);
  assert.deepEqual(hourOfDay(ms), 8);
  assert.equal(light(ms, { utcOffsetMinutes: 60 }).hour, 9);
  assert.deepEqual(light(ms, { utcOffsetMinutes: 60 }), light(ms + HOUR_MS));
  assert.deepEqual(light(ms, { utcOffsetMinutes: 24 * 60 }), want, 'offset wraps over a day');
  assert.deepEqual(light(ms, { utcOffsetMinutes: Number.NaN }), want, 'garbage offset sanitizes to 0');
  assert.deepEqual(light(ms, { utcOffsetMinutes: Infinity }), want);
});

test('controller clamps seeks to the journal window, follows the head at LIVE, and destroy stops it', () => {
  const j = fakeJournal(atHour(4), atHour(16));
  const seen = [];
  const ctl = createDaylightController({ journal: j, onLight: (l) => seen.push(l.hour) });
  assert.equal(ctl.light, null, 'nothing emitted before the first update');
  assert.equal(ctl.update().changed, true, 'first update emits the head light');
  assert.deepEqual(seen, [16], 'LIVE starts at the head');
  assert.equal(ctl.update().changed, false, 'same head again: no re-emit');
  assert.deepEqual(seen, [16]);
  ctl.seek(atHour(30)); // past the head
  assert.deepEqual(seen, [16], 'clamped to the current head light: still no new emit');
  j.headMs = atHour(20); // journal advances while clamped at the old head
  ctl.seek(atHour(30));
  assert.deepEqual(seen, [16, 20], 'seek past the (new) head clamps to it and emits');
  assert.equal(ctl.live, true);
  ctl.seek(atHour(7));
  assert.equal(ctl.live, false);
  assert.deepEqual(seen, [16, 20, 7]);
  j.headMs = atHour(23);
  assert.equal(ctl.update().changed, false, 'scrubbed controller does not follow the head on update()');
  ctl.goLive();
  assert.deepEqual(seen, [16, 20, 7, 23], 'goLive jumps to the new head');
  assert.equal(ctl.stats().framesRendered, 4);
  ctl.destroy();
  ctl.update();
  ctl.seek(atHour(1));
  assert.deepEqual(seen, [16, 20, 7, 23], 'destroyed: no further emits');
  // A throwing onLight still invalidates exactly once (the light changed; it will not re-emit).
  const clock2 = createManualClock({ frameMs: 20 });
  const loop2 = createRenderLoop({ requestFrame: clock2.requestFrame, cancelFrame: clock2.cancelFrame, render: () => {} });
  const ctl2 = createDaylightController({
    journal: fakeJournal(atHour(4), atHour(9)),
    renderLoop: loop2,
    onLight: () => { throw new Error('host bug'); },
  });
  assert.throws(() => ctl2.update(), /host bug/);
  assert.equal(loop2.pending, true, 'invalidation survived the throwing callback');
  assert.equal(ctl2.update().changed, false, 'the changed light is not re-emitted afterwards');
  ctl2.destroy();
  loop2.destroy();
  assert.throws(() => createDaylightController({ onLight: 3 }), TypeError);
  assert.throws(() => createDaylightController({ renderLoop: {} }), TypeError);
});

test('createDaylightRig applies the light to real three.js lights with no renderer', () => {
  const rig = createDaylightRig(THREE);
  const noon = lightForHour(12);
  rig.update(noon);
  assert.equal(rig.sun.intensity, 3);
  assert.equal(rig.sun.visible, true);
  assert.ok(rig.sun.position.y > 0, 'noon sun sits above the horizon');
  close(rig.sun.position.length(), 100, 1e-9);
  assert.equal(rig.sun.color.getHex(), noon.sunColor);
  assert.equal(rig.hemisphere.intensity, noon.ambientIntensity);
  assert.equal(rig.hemisphere.color.getHex(), noon.skyColor);
  assert.equal(rig.sky.getHex(), noon.skyColor, 'host can assign rig.sky as the scene background');

  rig.update(lightForHour(6)); // sunrise: due east, on the horizon
  close(rig.sun.position.x, 100, 1e-9);
  close(rig.sun.position.y, 0, 1e-9);
  assert.equal(rig.sun.visible, false, 'sunrise instant: intensity 0, hidden');

  rig.update(lightForHour(0));
  assert.equal(rig.sun.intensity, 0);
  assert.equal(rig.sun.visible, false, 'a below-horizon sun never shines (hidden, not wrapped)');

  assert.throws(() => rig.update(null), TypeError);
  assert.throws(() => rig.update({ hour: Number.NaN }), TypeError);
  assert.throws(() => createDaylightRig(null), TypeError);
  assert.throws(() => createDaylightRig({}), TypeError);
});

test('light results are frozen and the module owns no clock, timer or randomness', () => {
  const l = light(0);
  assert.ok(Object.isFrozen(l));
  assert.ok(Object.isFrozen(l.sunDirection));
  assert.ok(Object.isFrozen(l.skyTint));
  assert.ok(Object.isFrozen(SKY_KEYFRAMES));
  assert.ok(Object.isFrozen(SKY_KEYFRAMES[0]));
  assert.equal(DAY_MS, 24 * HOUR_MS);
  const src = readFileSync(new URL('../pieces/daylight/daylight.mjs', import.meta.url), 'utf8');
  for (const banned of ['Date.now', 'Math.random', 'requestAnimationFrame', 'setInterval', 'setTimeout']) {
    assert.ok(!src.includes(banned), `daylight.mjs must not contain ${banned}`);
  }
});

test('controller clamps to the seekable window after eviction and reads every promised source form', () => {
  // Eviction gap: with a 2 h window the folded base (range().from_at) sits before replay's
  // seekable edge (newest - window). The controller must clamp to the seekable edge, not the
  // base, or it would emit light for times seek() refuses.
  const baseMs = Date.parse(snap.at);
  const buffer = new ReplayBuffer(structuredClone(snap), { windowMs: 2 * HOUR_MS });
  for (let i = 1; i <= 6; i++) {
    buffer.push({ schema: SCHEMA, seq: i, at: new Date(baseMs + i * HOUR_MS).toISOString(), ops: [] });
  }
  assert.throws(() => buffer.seek(baseMs), RangeError, 'premise: the base time is no longer seekable');
  const ctl = createDaylightController({ journal: buffer });
  ctl.seek(baseMs);
  close(ctl.light.hour, hourOfDay(baseMs + 4 * HOUR_MS), 1e-9);
  assert.notEqual(ctl.light.hour, hourOfDay(baseMs), 'clamped to the seekable edge, not the folded base');
  ctl.destroy();

  // Source forms: a fixed Date journal, an {at} journal, the clock option (and its fallback
  // when a journal is unreadable), a throwing clock function, and seek-to-head staying LIVE.
  const fixed = createDaylightController({ journal: new Date(atHour(9)) });
  assert.equal(fixed.update().light.hour, 9);
  fixed.destroy();
  const byState = createDaylightController({ journal: { at: new Date(atHour(15)).toISOString() } });
  assert.equal(byState.update().light.hour, 15);
  byState.destroy();
  let clockMs = atHour(3);
  const byClock = createDaylightController({ clock: () => clockMs });
  assert.equal(byClock.update().light.hour, 3);
  clockMs = atHour(21);
  assert.equal(byClock.update().light.hour, 21, 'clock function re-read on update');
  byClock.seek(atHour(21));
  assert.equal(byClock.live, true, 'seeking exactly to the current head stays LIVE');
  byClock.seek(undefined); // an explicit scrub to junk: clamps to 0 (epoch), sanitized
  assert.equal(byClock.light.hour, 0);
  byClock.destroy();
  const fall = createDaylightController({ journal: {}, clock: () => atHour(7) });
  assert.equal(fall.update().light.hour, 7, 'unreadable journal falls back to clock');
  fall.destroy();
  const broken = createDaylightController({ clock: () => { throw new Error('host clock bug'); } });
  assert.equal(broken.update().light.hour, 0, 'a throwing clock reads as junk (epoch), never throws');
  broken.destroy();

  // Controller utc offset shifts the emitted light.
  const shifted = createDaylightController({ clock: () => atHour(8), utcOffsetMinutes: 60 });
  assert.equal(shifted.update().light.hour, 9);
  shifted.destroy();

  // Circular / hostile clock objects sanitize instead of throwing or recursing forever.
  const circular = { at: null };
  circular.at = circular;
  assert.deepEqual(light(circular), light(0));
  const hostile = {};
  Object.defineProperty(hostile, 'at', { get() { throw new Error('nope'); } });
  assert.deepEqual(light(hostile), light(0));
});

test('journalBounds terminates for a fractional seekable window of width between 1 and 2 ms', () => {
  // Regression: with 1 < hi - lo < 2 the old midpoint bad + floor((good-bad)/2) equals bad,
  // so the binary search in journalBounds() never advances and hangs forever. The fake's
  // circuit breaker answers a repeated probe as seekable, converting that hang into a
  // wrong edge this test can fail on; correct code never probes the same point twice
  // (the search probes lo, hi, then strictly interior midpoints).
  function fractionalJournal(lo, hi, threshold) {
    const probed = [];
    let repeatedProbe = false;
    return {
      seq: 0,
      get repeatedProbe() { return repeatedProbe; },
      get probeCount() { return probed.length; },
      range() { return { from_at: lo, to_at: hi, count: 0 }; },
      seek(t) {
        if (probed.includes(t)) { repeatedProbe = true; return {}; }
        probed.push(t);
        if (t >= threshold) return {};
        throw new RangeError(`seek time ${t} outside kept range [${threshold}, ${hi}]`);
      },
    };
  }
  const lo = atHour(2);
  // [hi, first seekable]: width 1.5 with only hi seekable; width 1.5 seekable from lo+1;
  // width 2.5 collapsing to 1.5 mid-search with only hi seekable.
  for (const [hi, expectedEdge] of [[lo + 1.5, lo + 1.5], [lo + 1.5, lo + 1], [lo + 2.5, lo + 2.5]]) {
    const journal = fractionalJournal(lo, hi, expectedEdge);
    const ctl = createDaylightController({ journal });
    ctl.seek(lo);
    assert.equal(journal.repeatedProbe, false,
      `width ${hi - lo} ms: no probe repeats (a repeat is the hang: mid == bad)`);
    close(ctl.light.hour, hourOfDay(expectedEdge), 1e-9);
    assert.ok(Math.abs(ctl.light.hour - hourOfDay(expectedEdge)) <= 1e-9,
      `width ${hi - lo} ms: seek clamps to the first seekable edge ${expectedEdge}`);
    assert.ok(journal.probeCount <= 8, `width ${hi - lo} ms: terminates in a few probes (${journal.probeCount})`);
    ctl.destroy();
  }
});
