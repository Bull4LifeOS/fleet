import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { SCHEMA } from '../src/feed/contract.js';
import { ReplayBuffer } from '../pieces/replay/replay.js';
import {
  SCRUB_WINDOW_MS,
  windowBounds,
  fractionToTime,
  timeToFraction,
  clusterTicks,
  createScrubModel,
  createScrubbar,
} from '../pieces/scrubbar/scrubbar.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const BASE = Date.parse('2026-12-15T20:00:00Z');
const HOUR = 3600_000;

// Minimal fake document: just enough DOM for the plain-DOM widget, no library.
class FakeEl {
  constructor(tag) {
    this.tagName = tag.toUpperCase();
    this.children = [];
    this.style = {};
    this.attrs = {};
    this.listeners = {};
    this.className = '';
    this.textContent = '';
    this.parent = null;
    this._rect = { left: 0, width: 100 };
  }
  appendChild(child) {
    child.parent = this;
    this.children.push(child);
    return child;
  }
  removeChild(child) {
    this.children = this.children.filter((c) => c !== child);
    child.parent = null;
    return child;
  }
  get firstChild() {
    return this.children[0] ?? null;
  }
  setAttribute(name, value) {
    this.attrs[name] = String(value);
  }
  getAttribute(name) {
    return this.attrs[name] ?? null;
  }
  addEventListener(type, fn) {
    (this.listeners[type] ??= []).push(fn);
  }
  removeEventListener(type, fn) {
    this.listeners[type] = (this.listeners[type] ?? []).filter((f) => f !== fn);
  }
  dispatch(type, event = {}) {
    for (const fn of [...(this.listeners[type] ?? [])]) fn(event);
  }
  getBoundingClientRect() {
    return this._rect;
  }
  remove() {
    if (this.parent) this.parent.removeChild(this);
  }
}
const fakeDocument = () => ({ createElement: (tag) => new FakeEl(tag) });

function findByClass(el, cls) {
  if (el.className.split(' ').includes(cls)) return el;
  for (const child of el.children) {
    const found = findByClass(child, cls);
    if (found) return found;
  }
  return null;
}

test('the scrub window is the last hour ending at the newest delta time', () => {
  assert.equal(SCRUB_WINDOW_MS, HOUR);
  assert.deepEqual(windowBounds([BASE, BASE + HOUR]), { minMs: BASE, maxMs: BASE + HOUR });
  assert.deepEqual(windowBounds([BASE, BASE + 60_000]), { minMs: BASE + 60_000 - HOUR, maxMs: BASE + 60_000 });
  assert.deepEqual(windowBounds([BASE, BASE + 60_000], 30_000), { minMs: BASE + 30_000, maxMs: BASE + 60_000 });
  assert.deepEqual(windowBounds([BASE], Infinity), { minMs: BASE, maxMs: BASE });
  assert.deepEqual(windowBounds([]), { minMs: 0, maxMs: 0 });
});

test('windowBounds refuses unsorted or unreadable times', () => {
  assert.throws(() => windowBounds([BASE + 1000, BASE]), RangeError);
  assert.throws(() => windowBounds([BASE, Number.NaN]), TypeError);
  assert.throws(() => windowBounds('nope'), TypeError);
  assert.throws(() => windowBounds([BASE], 0), RangeError);
  assert.throws(() => windowBounds([BASE], -1), RangeError);
});

test('windowBounds refuses sparse-array holes as unreadable times', () => {
  // A hole is not an explicit undefined: Array.prototype.map skips holes, so a
  // checkTimes built on map never hands a hole to parseTime and windowBounds
  // would derive bounds from undefined (minMs NaN, maxMs undefined). Holes at
  // every position must reject exactly like any other unreadable time.
  assert.throws(() => windowBounds(new Array(1)), TypeError);
  assert.throws(() => windowBounds([, BASE]), TypeError);
  assert.throws(() => windowBounds([BASE, , BASE + HOUR]), TypeError);
  assert.throws(() => windowBounds([BASE, BASE + HOUR, ,]), TypeError);
});

test('fraction and time convert both ways and clamp at the ends', () => {
  assert.equal(fractionToTime(0.5, 0, 1000), 500);
  assert.equal(fractionToTime(-1, 0, 1000), 0);
  assert.equal(fractionToTime(2, 0, 1000), 1000);
  assert.equal(fractionToTime(0.5, 700, 700), 700);
  assert.equal(timeToFraction(500, 0, 1000), 0.5);
  assert.equal(timeToFraction(-5, 0, 1000), 0);
  assert.equal(timeToFraction(5000, 0, 1000), 1);
  assert.equal(timeToFraction(500, 700, 700), 0);
  assert.equal(fractionToTime(timeToFraction(250, 0, 1000), 0, 1000), 250);
  assert.throws(() => fractionToTime(Number.NaN, 0, 1), TypeError);
  assert.throws(() => timeToFraction('soon', 0, 1), TypeError);
});

test('clusterTicks keeps dense one-minute buckets and drops singletons', () => {
  const times = [0, 10_000, 20_000, 65_000, 120_000, 125_000, 180_000, 300_000, 305_000, 310_000];
  const ticks = clusterTicks(times, { minMs: 0, maxMs: 600_000 });
  assert.deepEqual(ticks, [
    { startMs: 0, endMs: 60_000, count: 3, peakCount: 3, centerMs: 30_000, fraction: 0.05 },
    { startMs: 120_000, endMs: 180_000, count: 2, peakCount: 2, centerMs: 150_000, fraction: 0.25 },
    { startMs: 300_000, endMs: 360_000, count: 3, peakCount: 3, centerMs: 330_000, fraction: 0.55 },
  ]);
});

test('clusterTicks merges adjacent dense buckets into one tick', () => {
  const ticks = clusterTicks([0, 1000, 61_000, 62_000], { minMs: 0, maxMs: 600_000 });
  assert.deepEqual(ticks, [
    { startMs: 0, endMs: 120_000, count: 4, peakCount: 2, centerMs: 60_000, fraction: 0.1 },
  ]);
});

test('clusterTicks defaults to the last-hour window and refuses bad input', () => {
  const ticks = clusterTicks([BASE, BASE + 1000, BASE + HOUR]);
  assert.deepEqual(ticks, [
    { startMs: BASE, endMs: BASE + 60_000, count: 2, peakCount: 2, centerMs: BASE + 30_000, fraction: 30_000 / HOUR },
  ]);
  assert.deepEqual(clusterTicks([], { minMs: 0, maxMs: 1000 }), []);
  assert.throws(() => clusterTicks([2000, 1000]), RangeError);
  assert.throws(() => clusterTicks([1000], { bucketMs: 0 }), RangeError);
  assert.throws(() => clusterTicks([1000], { minCount: 0 }), RangeError);
  assert.throws(() => clusterTicks([1000], { minCount: 1.5 }), RangeError);
});

test('model seek math clamps, reports fraction, and emits one view per seek', () => {
  const seen = [];
  const model = createScrubModel({
    times: [BASE, BASE + 60_000, BASE + HOUR],
    onView: (view) => seen.push(view),
  });
  assert.equal(model.state().live, true);
  assert.equal(model.state().tMs, BASE + HOUR);

  const mid = model.seekFraction(0.5);
  assert.equal(mid.tMs, BASE + HOUR / 2);
  assert.equal(mid.fraction, 0.5);
  assert.equal(mid.live, false);
  assert.equal(mid.snapshot, null);
  assert.equal(mid.seq, null);
  assert.equal(mid.atMs, mid.tMs);
  assert.equal(seen.length, 1);
  assert.equal(seen[0], mid);

  assert.equal(model.seekTime(BASE - 999).tMs, BASE);
  assert.equal(model.state().fraction, 0);
  const end = model.seekTime(BASE + HOUR + 999);
  assert.equal(end.tMs, BASE + HOUR);
  assert.equal(end.live, true, 'seeking to the newest time is live again');

  const byPosition = model.seekPosition(150, 100, 200);
  assert.equal(byPosition.fraction, 0.25);
  assert.equal(byPosition.tMs, BASE + HOUR / 4);
  assert.equal(model.seekPosition(0, 100, 200).fraction, 0);
  assert.throws(() => model.seekPosition(150, 100, 0), RangeError);
  assert.throws(() => model.seekFraction(Number.NaN), TypeError);
});

test('model seek floors through a real ReplayBuffer between deltas', () => {
  const unit = snap.units[0];
  const at = (ms) => new Date(BASE + ms).toISOString();
  // The buffer base is the snapshot itself, so rebuild it on BASE-aligned times.
  const aligned = new ReplayBuffer({ ...structuredClone(snap), at: at(0) });
  for (let seq = 1; seq <= 3; seq++) {
    aligned.push({
      schema: SCHEMA, at: at(seq * 1000), seq,
      ops: [{ op: 'upsert', coll: 'units', id: unit.id, value: { alive: seq % 2 ? 'stopped' : 'working' } }],
    });
  }
  const seen = [];
  const model = createScrubModel({
    replay: aligned,
    times: [BASE, BASE + 1000, BASE + 2000, BASE + 3000],
    onView: (view) => seen.push(view),
  });
  const between = model.seekTime(BASE + 1500);
  assert.equal(between.snapshot.seq, 1, 'a time between deltas shows the earlier state');
  assert.equal(between.atMs, BASE + 1000);
  assert.equal(between.seq, 1);
  assert.equal(between.live, false);
  const atShared = model.seekTime(BASE + 2000);
  assert.equal(atShared.snapshot.seq, 2);
  assert.equal(seen.length, 2);
});

test('LIVE resets the cursor to the newest state and re-emits it', () => {
  const seen = [];
  const model = createScrubModel({
    times: [BASE, BASE + HOUR],
    onView: (view) => seen.push(view),
  });
  model.seekTime(BASE);
  assert.equal(model.state().live, false);
  const live = model.goLive();
  assert.equal(live.live, true);
  assert.equal(live.tMs, BASE + HOUR);
  assert.equal(live.fraction, 1);
  assert.equal(model.state().live, true);
  assert.equal(seen.at(-1), live);
  assert.equal(seen.length, 2);
});

test('keyboard seeks step, jump home and end, and L returns to live', () => {
  const seen = [];
  const model = createScrubModel({
    times: [BASE, BASE + HOUR],
    stepMs: 5000,
    onView: (view) => seen.push(view),
  });
  const left = model.handleKey('ArrowLeft');
  assert.equal(left.tMs, BASE + HOUR - 5000);
  assert.equal(left.live, false);
  assert.equal(model.handleKey('ArrowRight').live, true);
  assert.equal(model.handleKey('ArrowRight').tMs, BASE + HOUR);
  assert.equal(model.handleKey('Home').tMs, BASE);
  assert.equal(model.handleKey('End').live, true);
  model.handleKey('Home');
  assert.equal(model.handleKey('l').live, true);
  assert.equal(model.handleKey('PageDown').tMs, BASE + HOUR - 60_000);
  assert.equal(model.handleKey('PageUp').tMs, BASE + HOUR);
  const before = seen.length;
  assert.equal(model.handleKey('x'), null);
  assert.equal(model.handleKey('Tab'), null);
  assert.equal(seen.length, before, 'unhandled keys emit nothing');
});

test('setTimes slides the last-hour window and clamps the cursor, staying live when live', () => {
  const model = createScrubModel({ times: [BASE, BASE + HOUR] });
  model.seekTime(BASE);
  model.setTimes([BASE + HOUR, BASE + 2 * HOUR]);
  assert.equal(model.state().tMs, BASE + HOUR, 'cursor clamped up to the new window edge');
  assert.equal(model.state().fraction, 0);
  assert.equal(model.state().live, false);
  model.goLive();
  model.setTimes([BASE + 2 * HOUR, BASE + 3 * HOUR]);
  assert.equal(model.state().tMs, BASE + 3 * HOUR);
  assert.equal(model.state().live, true, 'a live cursor follows the newest delta');
  assert.throws(() => model.setTimes([BASE + 10, BASE]), RangeError);
});

test('a replay range bounds the model even when its window is narrower than the track', () => {
  const replay = {
    range: () => ({ from_at: new Date(BASE).toISOString(), to_at: new Date(BASE + HOUR).toISOString(), count: 9 }),
    seek: (t) => ({ at: new Date(t).toISOString(), seq: 7 }),
  };
  const model = createScrubModel({ replay, windowMs: HOUR / 2 });
  const view = model.seekTime(BASE);
  assert.equal(view.tMs, BASE + HOUR / 2, 'clamped to the track window inside the replay range');
  assert.equal(view.seq, 7);
  assert.equal(view.fraction, 0);
});

test('seekFraction re-reads a slid replay range before mapping the fraction', () => {
  let fromMs = BASE;
  let toMs = BASE + HOUR;
  const replay = {
    range: () => ({ from_at: new Date(fromMs).toISOString(), to_at: new Date(toMs).toISOString(), count: 3 }),
    seek: (t) => ({ at: new Date(t).toISOString(), seq: 3 }),
  };
  const model = createScrubModel({ replay });
  fromMs = BASE + HOUR;
  toMs = BASE + 2 * HOUR;
  const view = model.seekFraction(0.5);
  assert.equal(view.tMs, BASE + HOUR + HOUR / 2, 'fraction maps over the slid window, not the cached one');
  assert.equal(view.fraction, 0.5);
});

test('the model refuses bad options and seeking with no times at all', () => {
  assert.throws(() => createScrubModel({ onView: 'nope' }), TypeError);
  assert.throws(() => createScrubModel({ replay: {} }), TypeError);
  assert.throws(() => createScrubModel({ windowMs: 0 }), RangeError);
  assert.throws(() => createScrubModel({ stepMs: -1 }), RangeError);
  const empty = createScrubModel();
  assert.throws(() => empty.seekTime(BASE), RangeError);
  assert.throws(() => empty.goLive(), RangeError);
});

test('the widget builds a track, cluster ticks, a time label, and a LIVE button', () => {
  const doc = fakeDocument();
  const widget = createScrubbar({
    document: doc,
    times: [BASE, BASE + 60_000, BASE + 61_000, BASE + HOUR],
  });
  assert.equal(widget.element.className, 'scrubbar');
  assert.equal(widget.track.className, 'scrubbar-track');
  assert.equal(widget.track.getAttribute('role'), 'slider');
  assert.equal(widget.liveButton.textContent, 'LIVE');
  const ticksWrap = findByClass(widget.element, 'scrubbar-ticks');
  assert.equal(ticksWrap.children.length, 1);
  assert.equal(ticksWrap.children[0].className, 'scrubbar-tick');
  assert.equal(ticksWrap.children[0].style.left, '2.5%');
  assert.equal(widget.stats().draws, 1, 'one initial draw');
  assert.equal(widget.model.state().live, true);
  widget.destroy();
});

test('widget drag seeks on pointer input and draws only on input', () => {
  const seen = [];
  const widget = createScrubbar({
    document: fakeDocument(),
    times: [BASE, BASE + HOUR],
    onView: (view) => seen.push(view),
  });
  widget.track._rect = { left: 100, width: 200 };
  const drawsAtStart = widget.stats().draws;

  widget.track.dispatch('pointermove', { clientX: 200 });
  assert.equal(widget.stats().draws, drawsAtStart, 'no drag in progress draws nothing');
  assert.equal(seen.length, 0);

  widget.track.dispatch('pointerdown', { clientX: 200 });
  assert.equal(seen.length, 1);
  assert.equal(widget.model.state().fraction, 0.5);
  assert.equal(widget.model.state().tMs, BASE + HOUR / 2);
  assert.equal(widget.stats().draws, drawsAtStart + 1);
  const handle = findByClass(widget.element, 'scrubbar-handle');
  assert.equal(handle.style.left, '50%');

  widget.track.dispatch('pointermove', { clientX: 300 });
  assert.equal(widget.model.state().live, true);
  assert.equal(widget.stats().draws, drawsAtStart + 2);

  widget.track.dispatch('pointerup', { clientX: 300 });
  const drawsAfterUp = widget.stats().draws;
  widget.track.dispatch('pointermove', { clientX: 100 });
  assert.equal(widget.stats().draws, drawsAfterUp, 'moves after pointerup draw nothing');
  assert.equal(widget.model.state().live, true);
  widget.destroy();
});

test('widget keys seek and the LIVE button resets to live', () => {
  const seen = [];
  const widget = createScrubbar({
    document: fakeDocument(),
    times: [BASE, BASE + HOUR],
    stepMs: 5000,
    onView: (view) => seen.push(view),
  });
  widget.track.dispatch('keydown', { key: 'ArrowLeft', preventDefault() {} });
  assert.equal(widget.model.state().live, false);
  assert.equal(widget.model.state().tMs, BASE + HOUR - 5000);
  assert.equal(seen.length, 1);
  const draws = widget.stats().draws;
  widget.track.dispatch('keydown', { key: 'x', preventDefault() {} });
  assert.equal(widget.stats().draws, draws, 'unhandled keys draw nothing');
  widget.liveButton.dispatch('click', {});
  assert.equal(widget.model.state().live, true);
  assert.equal(widget.model.state().tMs, BASE + HOUR);
  assert.equal(seen.at(-1).live, true);
  widget.destroy();
});

test('widget destroy unsubscribes: later input draws and emits nothing', () => {
  const seen = [];
  const widget = createScrubbar({
    document: fakeDocument(),
    times: [BASE, BASE + HOUR],
    onView: (view) => seen.push(view),
  });
  widget.destroy();
  widget.destroy();
  const draws = widget.stats().draws;
  widget.track.dispatch('pointerdown', { clientX: 50 });
  widget.track.dispatch('keydown', { key: 'Home', preventDefault() {} });
  widget.liveButton.dispatch('click', {});
  assert.equal(widget.stats().draws, draws);
  assert.equal(seen.length, 0);
});

test('the widget refuses to build without a document factory', () => {
  assert.throws(() => createScrubbar({ document: null }), TypeError);
  assert.throws(() => createScrubbar({ document: {} }), TypeError);
  assert.throws(() => createScrubbar(), TypeError);
});

test('the scrubbar source schedules no frame loop and no timers (draws only on input)', () => {
  const source = readFileSync(new URL('../pieces/scrubbar/scrubbar.js', import.meta.url), 'utf8');
  assert.doesNotMatch(source, /requestAnimationFrame|setInterval|setTimeout|setAnimationLoop/);
});
