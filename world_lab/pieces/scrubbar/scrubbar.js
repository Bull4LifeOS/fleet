// Scrubbar: the replay scrub widget for the world (a plain-DOM bar over the last hour of deltas).
// The pure model here owns the cursor: the last-hour window, fraction/time/position math, tick
// clustering, keyboard steps and the live flag. Every seek clamps into the kept range, calls the
// attached replay store's seek when there is one (pieces/replay), and emits exactly one view state
// {live, tMs, fraction, atMs, seq, snapshot} to the owner. The DOM adapter below is a thin view over
// the model: a track, cluster ticks, a handle, a time label and a LIVE button. It schedules nothing
// and owns no timers: a draw happens only when input arrives (drag, key, LIVE click, or an explicit
// seek/refresh call from the owner). Pure logic first, so tests drive the model headless in Node and
// the markup ports to Svelte as a copy.

/** Default track length: the last hour of stream time. */
export const SCRUB_WINDOW_MS = 3600_000;

const PAGE_MS = 60_000;
const KEY_STEP_MS = 5000;

/**
 * Read a time in any of the forms a caller may hand us (epoch ms, a Date, an ISO string) as epoch ms.
 * Throws TypeError when the value names no time: a scrubber cannot clamp what it cannot read.
 * @param {unknown} t the time to read
 * @param {string} what whose time it is, for the refusal message
 * @returns {number} epoch milliseconds
 */
function parseTime(t, what) {
  const ms = typeof t === 'number' ? t
    : t instanceof Date ? t.getTime()
    : typeof t === 'string' ? Date.parse(t)
    : Number.NaN;
  if (!Number.isFinite(ms)) throw new TypeError(`${what} is not a time (${t})`);
  return ms;
}

/** A window length must be a positive number of milliseconds; Infinity means the whole kept span. */
function checkWindowMs(windowMs) {
  if (!(typeof windowMs === 'number' && windowMs > 0)) {
    throw new RangeError(`windowMs must be a positive number of milliseconds (${windowMs})`);
  }
  return windowMs;
}

/**
 * Validate delta times and copy them out as epoch ms, non-decreasing.
 * Times may be epoch ms numbers, Dates or ISO strings; anything unreadable is a TypeError and any
 * step backwards is a RangeError, because a track that runs backwards cannot be scrubbed honestly.
 * @param {unknown} times candidate delta times
 * @param {string} [what] whose times they are, for refusal messages
 * @returns {number[]} a fresh array of epoch ms
 */
function checkTimes(times, what = 'times') {
  if (!Array.isArray(times)) throw new TypeError(`${what} must be an array of times`);
  const out = Array.from(times, (t, i) => parseTime(t, `${what}[${i}]`));
  for (let i = 1; i < out.length; i++) {
    if (out[i] < out[i - 1]) {
      throw new RangeError(`${what} must not go backwards (${new Date(out[i - 1]).toISOString()} then ${new Date(out[i]).toISOString()})`);
    }
  }
  return out;
}

/**
 * The last-hour window ending at the newest delta time.
 * The left edge is newest minus windowMs even when the first kept delta is later (seeking there
 * shows the base state, exactly as the replay store floors it); with an Infinity window the left
 * edge is the first kept time. Empty input spans nothing and reports the zero span.
 * @param {Array<number|Date|string>} times delta times, non-decreasing
 * @param {number} [windowMs=SCRUB_WINDOW_MS] track length in ms (Infinity keeps the whole span)
 * @returns {{minMs:number, maxMs:number}} the track bounds in epoch ms
 */
export function windowBounds(times, windowMs = SCRUB_WINDOW_MS) {
  checkWindowMs(windowMs);
  const list = checkTimes(times);
  if (list.length === 0) return { minMs: 0, maxMs: 0 };
  const maxMs = list[list.length - 1];
  const minMs = windowMs === Infinity ? list[0] : maxMs - windowMs;
  return { minMs, maxMs };
}

/**
 * Map a track fraction (0 at the left edge, 1 at the right) to a time, clamped into the span.
 * A degenerate span (minMs = maxMs) maps every fraction to that single time.
 * @param {number} fraction position along the track
 * @param {number} minMs left edge in epoch ms
 * @param {number} maxMs right edge in epoch ms
 * @returns {number} epoch ms
 */
export function fractionToTime(fraction, minMs, maxMs) {
  const f = parseTime(fraction, 'fraction');
  const lo = parseTime(minMs, 'minMs');
  const hi = parseTime(maxMs, 'maxMs');
  if (hi <= lo) return lo;
  return lo + Math.min(1, Math.max(0, f)) * (hi - lo);
}

/**
 * Map a time to its track fraction (0 at the left edge, 1 at the right), clamped into the span.
 * A degenerate span maps every time to fraction 0.
 * @param {number} tMs the time to place
 * @param {number} minMs left edge in epoch ms
 * @param {number} maxMs right edge in epoch ms
 * @returns {number} a fraction in [0, 1]
 */
export function timeToFraction(tMs, minMs, maxMs) {
  const t = parseTime(tMs, 'tMs');
  const lo = parseTime(minMs, 'minMs');
  const hi = parseTime(maxMs, 'maxMs');
  if (hi <= lo) return 0;
  return Math.min(1, Math.max(0, (t - lo) / (hi - lo)));
}

/**
 * Tick marks where deltas cluster: one-minute buckets (from the left edge) holding at least
 * minCount deltas, with neighbouring dense buckets merged into a single tick. Singleton buckets
 * are dropped, so a tick always marks a burst worth scrubbing to. Each tick reports its span, its
 * total and peak bucket counts, its centre time and centre fraction for placing the mark.
 * @param {Array<number|Date|string>} times delta times, non-decreasing
 * @param {object} [opts]
 * @param {number} [opts.minMs] left edge; defaults to the last-hour window over times
 * @param {number} [opts.maxMs] right edge; defaults with minMs
 * @param {number} [opts.bucketMs=60000] bucket length in ms
 * @param {number} [opts.minCount=2] minimum deltas in a bucket for it to count as dense
 * @returns {Array<{startMs:number,endMs:number,count:number,peakCount:number,centerMs:number,fraction:number}>}
 */
export function clusterTicks(times, opts = {}) {
  const { bucketMs = 60_000, minCount = 2 } = opts;
  if (!(typeof bucketMs === 'number' && Number.isFinite(bucketMs) && bucketMs > 0)) {
    throw new RangeError(`bucketMs must be a positive number of milliseconds (${bucketMs})`);
  }
  if (!(Number.isInteger(minCount) && minCount >= 1)) {
    throw new RangeError(`minCount must be a positive integer (${minCount})`);
  }
  const list = checkTimes(times);
  const fallback = windowBounds(list);
  const minMs = opts.minMs === undefined ? fallback.minMs : parseTime(opts.minMs, 'minMs');
  const maxMs = opts.maxMs === undefined ? fallback.maxMs : parseTime(opts.maxMs, 'maxMs');

  const counts = new Map();
  for (const t of list) {
    if (t < minMs || t > maxMs) continue;
    const idx = Math.floor((t - minMs) / bucketMs);
    counts.set(idx, (counts.get(idx) ?? 0) + 1);
  }

  const ticks = [];
  let current = null;
  for (const idx of [...counts.keys()].sort((a, b) => a - b)) {
    const count = counts.get(idx);
    if (count < minCount) {
      current = null;
      continue;
    }
    if (current && idx === current.lastIdx + 1) {
      current.lastIdx = idx;
      current.count += count;
      current.peakCount = Math.max(current.peakCount, count);
    } else {
      current = { firstIdx: idx, lastIdx: idx, count, peakCount: count };
      ticks.push(current);
    }
  }
  return ticks.map(({ firstIdx, lastIdx, count, peakCount }) => {
    const startMs = minMs + firstIdx * bucketMs;
    const endMs = minMs + (lastIdx + 1) * bucketMs;
    const centerMs = (startMs + endMs) / 2;
    return { startMs, endMs, count, peakCount, centerMs, fraction: timeToFraction(centerMs, minMs, maxMs) };
  });
}

/**
 * The scrub cursor model: delta times, track bounds, cursor time and the live flag over them.
 * Seeks clamp into the bounds, ask the attached replay store for the state at the clamped time
 * when there is one, and emit one view per seek through onView. Nothing here schedules work: the
 * owner calls a seek method (directly, or through the DOM widget's input handlers) and gets a view.
 *
 * @param {object} [opts]
 * @param {Array<number|Date|string>} [opts.times] delta times inside the track window
 * @param {object} [opts.replay] a replay store with seek(t) and range(); bounds then follow its
 *   range (from_at/to_at) intersected with the track window, so a seek never asks outside the
 *   kept range, and its window edge is never guessed from the track alone
 * @param {number} [opts.windowMs=SCRUB_WINDOW_MS] track length in ms
 * @param {(view:object)=>void} [opts.onView] called once per seek with the emitted view state
 * @param {number} [opts.stepMs=5000] arrow-key step in ms
 * @param {number} [opts.pageMs=60000] Page-key step in ms
 */
export function createScrubModel(opts = {}) {
  const {
    replay = null,
    windowMs = SCRUB_WINDOW_MS,
    onView = null,
    stepMs = KEY_STEP_MS,
    pageMs = PAGE_MS,
  } = opts;
  checkWindowMs(windowMs);
  if (onView !== null && typeof onView !== 'function') throw new TypeError('onView must be a function');
  if (replay !== null && (typeof replay !== 'object' || typeof replay.seek !== 'function')) {
    throw new TypeError('replay must be a store with a seek(t) method');
  }
  if (!(typeof stepMs === 'number' && Number.isFinite(stepMs) && stepMs > 0)) {
    throw new RangeError(`stepMs must be a positive finite number (${stepMs})`);
  }
  if (!(typeof pageMs === 'number' && Number.isFinite(pageMs) && pageMs > 0)) {
    throw new RangeError(`pageMs must be a positive finite number (${pageMs})`);
  }

  let deltaTimes = checkTimes(opts.times ?? []);
  let bounds = computeBounds();
  let live = true;
  let tMs = bounds.maxMs;
  let lastView = null;

  /** Track bounds right now: the replay range when attached, else the window over the delta times. */
  function computeBounds() {
    if (replay && typeof replay.range === 'function') {
      const range = replay.range();
      const fromMs = parseTime(range.from_at, 'replay range from_at');
      const toMs = parseTime(range.to_at, 'replay range to_at');
      const minMs = windowMs === Infinity ? fromMs : Math.max(fromMs, toMs - windowMs);
      return { minMs, maxMs: toMs };
    }
    return windowBounds(deltaTimes, windowMs);
  }

  const hasPosition = () => deltaTimes.length > 0 || replay !== null;

  function refreshBounds() {
    bounds = computeBounds();
    return bounds;
  }

  /** Ask the replay store for the state at a clamped time, re-clamping once if its window slid. */
  function replaySeek(clamped) {
    try {
      return replay.seek(clamped);
    } catch (err) {
      if (!(err instanceof RangeError)) throw err;
      refreshBounds();
      const retry = Math.min(bounds.maxMs, Math.max(bounds.minMs, clamped));
      tMs = retry;
      live = retry >= bounds.maxMs;
      return replay.seek(retry);
    }
  }

  function emit(snapshot, at) {
    let atMs = at;
    if (snapshot && snapshot.at !== undefined) {
      try { atMs = parseTime(snapshot.at, 'snapshot at'); } catch { atMs = at; }
    }
    const view = {
      live,
      tMs: at,
      fraction: timeToFraction(at, bounds.minMs, bounds.maxMs),
      atMs,
      seq: snapshot?.seq ?? null,
      snapshot: snapshot ?? null,
    };
    lastView = view;
    if (onView) onView(view);
    return view;
  }

  /**
   * Seek to a time (epoch ms, Date or ISO string), clamped into the track bounds. Seeking to the
   * newest time makes the cursor live again; any earlier time makes it not live.
   * @returns {object} the emitted view state
   */
  function seekTime(t) {
    if (!hasPosition()) throw new RangeError('cannot seek: the scrubber has no delta times and no replay store');
    const target = parseTime(t, 'seek time');
    refreshBounds();
    const clamped = Math.min(bounds.maxMs, Math.max(bounds.minMs, target));
    tMs = clamped;
    live = clamped >= bounds.maxMs;
    const snapshot = replay ? replaySeek(clamped) : null;
    return emit(snapshot, tMs);
  }

  /** Seek to a track fraction (0 left edge, 1 right edge), clamped. @returns {object} the view */
  function seekFraction(fraction) {
    refreshBounds();
    const t = fractionToTime(fraction, bounds.minMs, bounds.maxMs);
    return seekTime(t);
  }

  /**
   * Seek from a pointer position: clientX over a track whose box starts at left with the given
   * width maps linearly onto the track bounds, clamped at both ends.
   * @returns {object} the emitted view state
   */
  function seekPosition(clientX, left, width) {
    const x = parseTime(clientX, 'clientX');
    const edge = parseTime(left, 'track left');
    if (!(typeof width === 'number' && Number.isFinite(width) && width > 0)) {
      throw new RangeError(`track width must be a positive finite number (${width})`);
    }
    return seekFraction((x - edge) / width);
  }

  /** Jump to the newest kept time and go live. @returns {object} the emitted view state */
  function goLive() {
    if (!hasPosition()) throw new RangeError('cannot go live: the scrubber has no delta times and no replay store');
    refreshBounds();
    tMs = bounds.maxMs;
    live = true;
    const snapshot = replay ? replaySeek(tMs) : null;
    return emit(snapshot, tMs);
  }

  /** Move the cursor by a signed step in ms, clamped. @returns {object} the emitted view state */
  function nudge(step) {
    const delta = parseTime(step, 'step');
    return seekTime(tMs + delta);
  }

  /**
   * One keyboard step: arrows move by stepMs, Page keys by pageMs, Home jumps to the left edge,
   * End and L go live. Unhandled keys return null and emit nothing.
   * @param {string} key the key name from a keyboard event
   * @returns {object|null} the emitted view state, or null when the key is not a scrub key
   */
  function handleKey(key) {
    if (!hasPosition()) return null;
    switch (key) {
      case 'ArrowLeft': case 'ArrowDown': return nudge(-stepMs);
      case 'ArrowRight': case 'ArrowUp': return nudge(stepMs);
      case 'PageDown': return nudge(-pageMs);
      case 'PageUp': return nudge(pageMs);
      case 'Home': return seekTime(bounds.minMs);
      case 'End': return goLive();
      case 'l': case 'L': return goLive();
      default: return null;
    }
  }

  /**
   * Replace the delta times (the owner feeds these as new deltas arrive) and re-derive the bounds.
   * The cursor clamps into the new window; a live cursor follows the newest time. Emits nothing on
   * its own: the next seek (or the widget's refresh render) is the input that draws.
   * @param {Array<number|Date|string>} [times] new delta times; omit to re-read a replay range
   * @returns {object} the cursor state after the update
   */
  function setTimes(times) {
    if (times !== undefined) deltaTimes = checkTimes(times);
    refreshBounds();
    if (live) {
      tMs = bounds.maxMs;
    } else {
      tMs = Math.min(bounds.maxMs, Math.max(bounds.minMs, tMs));
    }
    lastView = null;
    return state();
  }

  /** Cluster ticks over the current delta times and bounds. @returns {Array<object>} */
  function ticks(tickOpts = {}) {
    refreshBounds();
    return clusterTicks(deltaTimes, { minMs: bounds.minMs, maxMs: bounds.maxMs, ...tickOpts });
  }

  /** The cursor state {live, tMs, atMs, fraction, minMs, maxMs, seq} without emitting anything. */
  function state() {
    return {
      live,
      tMs,
      atMs: lastView ? lastView.atMs : tMs,
      fraction: timeToFraction(tMs, bounds.minMs, bounds.maxMs),
      minMs: bounds.minMs,
      maxMs: bounds.maxMs,
      seq: lastView ? lastView.seq : null,
    };
  }

  return {
    seekTime,
    seekFraction,
    seekPosition,
    goLive,
    nudge,
    handleKey,
    setTimes,
    ticks,
    state,
    /** Current track bounds {minMs, maxMs}, re-read when a replay store is attached. */
    bounds() {
      return { ...refreshBounds() };
    },
  };
}

/**
 * The plain-DOM scrub widget: a track holding cluster tick marks, a fill and a handle, a time
 * label beside it, and a LIVE button. Pointer drag and keyboard input on the track drive the
 * model; every input renders once and nothing renders between inputs. The document is injected
 * (a real document in the browser, a small fake in tests), so there is no DOM library and no
 * global reach: this factory touches only the elements it creates.
 *
 * @param {object} opts
 * @param {object} opts.document a document (or document-shaped fake) with createElement
 * @param {Array<number|Date|string>} [opts.times] delta times inside the track window
 * @param {object} [opts.replay] a replay store with seek(t) and range(); seeks call it
 * @param {number} [opts.windowMs] track length in ms (default the last hour)
 * @param {(view:object)=>void} [opts.onView] called once per seek with the emitted view state
 * @param {number} [opts.stepMs] arrow-key step in ms
 * @param {number} [opts.pageMs] Page-key step in ms
 * @returns {{element:object, track:object, liveButton:object, model:object,
 *   seekTime:Function, seekFraction:Function, goLive:Function, refresh:Function,
 *   render:Function, destroy:Function, stats:Function}}
 */
export function createScrubbar(opts = {}) {
  const doc = opts.document;
  if (!doc || typeof doc.createElement !== 'function') {
    throw new TypeError('document with createElement is required');
  }
  const model = createScrubModel({
    times: opts.times,
    replay: opts.replay ?? null,
    windowMs: opts.windowMs,
    onView: opts.onView ?? null,
    stepMs: opts.stepMs,
    pageMs: opts.pageMs,
  });

  const root = doc.createElement('div');
  root.className = 'scrubbar';
  const track = doc.createElement('div');
  track.className = 'scrubbar-track';
  track.setAttribute('role', 'slider');
  track.setAttribute('tabindex', '0');
  track.setAttribute('aria-label', 'Replay scrub bar');
  track.setAttribute('aria-valuemin', '0');
  track.setAttribute('aria-valuemax', '1000');
  const ticksWrap = doc.createElement('div');
  ticksWrap.className = 'scrubbar-ticks';
  const fill = doc.createElement('div');
  fill.className = 'scrubbar-fill';
  const handle = doc.createElement('div');
  handle.className = 'scrubbar-handle';
  track.appendChild(ticksWrap);
  track.appendChild(fill);
  track.appendChild(handle);

  const label = doc.createElement('div');
  label.className = 'scrubbar-time';
  const liveButton = doc.createElement('button');
  liveButton.className = 'scrubbar-live';
  liveButton.textContent = 'LIVE';
  liveButton.setAttribute('type', 'button');

  root.appendChild(track);
  root.appendChild(label);
  root.appendChild(liveButton);

  let draws = 0;
  let dragging = false;
  let destroyed = false;
  let clusters = [];

  /** Rebuild the tick marks from the model's current clusters. Called on creation and refresh. */
  function renderTicks() {
    while (ticksWrap.firstChild) ticksWrap.removeChild(ticksWrap.firstChild);
    clusters = model.ticks();
    const span = model.state();
    const widthMs = span.maxMs - span.minMs;
    for (const tick of clusters) {
      const el = doc.createElement('div');
      el.className = 'scrubbar-tick';
      el.style.left = `${tick.fraction * 100}%`;
      if (widthMs > 0) el.style.width = `${((tick.endMs - tick.startMs) / widthMs) * 100}%`;
      el.setAttribute('data-count', String(tick.count));
      el.setAttribute('title', new Date(tick.centerMs).toISOString());
      ticksWrap.appendChild(el);
    }
  }

  /** Draw the current cursor once. Only ever called from input handlers and explicit seeks. */
  function render() {
    draws += 1;
    const s = model.state();
    const pct = s.fraction * 100;
    fill.style.width = `${pct}%`;
    handle.style.left = `${pct}%`;
    label.textContent = new Date(s.atMs).toISOString();
    track.setAttribute('aria-valuenow', String(Math.round(s.fraction * 1000)));
    track.setAttribute('aria-valuetext', label.textContent);
    liveButton.className = s.live ? 'scrubbar-live is-live' : 'scrubbar-live';
    liveButton.setAttribute('aria-pressed', String(s.live));
  }

  function trackRect() {
    if (typeof track.getBoundingClientRect === 'function') return track.getBoundingClientRect();
    return { left: 0, width: 100 };
  }

  /** Seek from a pointer event's clientX over the track box; false when the box has no width. */
  function seekFromPointer(event) {
    if (!event || typeof event.clientX !== 'number') return false;
    const rect = trackRect();
    if (!(rect.width > 0)) return false;
    model.seekPosition(event.clientX, rect.left || 0, rect.width);
    return true;
  }

  function onPointerDown(event) {
    if (destroyed) return;
    dragging = true;
    if (seekFromPointer(event)) render();
    if (typeof track.setPointerCapture === 'function' && event && event.pointerId !== undefined) {
      try { track.setPointerCapture(event.pointerId); } catch { /* capture is a nicety, never the seek */ }
    }
  }
  function onPointerMove(event) {
    if (destroyed || !dragging) return;
    if (seekFromPointer(event)) render();
  }
  function endDrag() {
    dragging = false;
  }
  function onKeyDown(event) {
    if (destroyed || !event) return;
    const view = model.handleKey(event.key);
    if (view) {
      if (typeof event.preventDefault === 'function') event.preventDefault();
      render();
    }
  }
  function onLiveClick() {
    if (destroyed) return;
    model.goLive();
    render();
  }

  track.addEventListener('pointerdown', onPointerDown);
  track.addEventListener('pointermove', onPointerMove);
  track.addEventListener('pointerup', endDrag);
  track.addEventListener('pointercancel', endDrag);
  track.addEventListener('keydown', onKeyDown);
  liveButton.addEventListener('click', onLiveClick);

  renderTicks();
  render();

  return {
    element: root,
    root,
    track,
    liveButton,
    model,
    /** Seek to a time, render once, and return the emitted view. */
    seekTime(t) {
      const view = model.seekTime(t);
      render();
      return view;
    },
    /** Seek to a track fraction, render once, and return the emitted view. */
    seekFraction(fraction) {
      const view = model.seekFraction(fraction);
      render();
      return view;
    },
    /** Go live (newest time), render once, and return the emitted view. */
    goLive() {
      const view = model.goLive();
      render();
      return view;
    },
    /**
     * Feed new delta times in (call after the owner pushes deltas), rebuild the ticks, render once.
     * @param {Array<number|Date|string>} [times] new delta times; omit to re-read a replay range
     * @returns {object} the cursor state after the refresh
     */
    refresh(times) {
      const s = model.setTimes(times);
      renderTicks();
      render();
      return s;
    },
    /** Draw the current cursor once without seeking (an explicit owner input). */
    render,
    /** Unsubscribe every listener and detach the root; later input is a no-op. Idempotent. */
    destroy() {
      if (destroyed) return;
      destroyed = true;
      dragging = false;
      const off = (el, type, fn) => {
        if (el && typeof el.removeEventListener === 'function') el.removeEventListener(type, fn);
      };
      off(track, 'pointerdown', onPointerDown);
      off(track, 'pointermove', onPointerMove);
      off(track, 'pointerup', endDrag);
      off(track, 'pointercancel', endDrag);
      off(track, 'keydown', onKeyDown);
      off(liveButton, 'click', onLiveClick);
      if (root && typeof root.remove === 'function') {
        try { root.remove(); } catch { /* detaching is best-effort once unsubscribed */ }
      }
    },
    /** {draws, ticks}: how many times the widget has drawn and how many tick marks it shows. */
    stats() {
      return { draws, ticks: clusters.length };
    },
  };
}
