// PerfHud: the world's performance HUD counters (G-17).
// Frames rendered (rendered-at-rest = 0 is its own proof), mean frame time, and CPU% per
// piece/scene label, each number carrying the source (the counter that produced it) and its
// age. Values come from a bounded ring of samples fed by the scene: frame samples arrive
// from the rest loop's render callback, CPU samples are pushed by whatever reader the host
// scene has. The HUD owns no timer and no frame scheduler of its own — it updates on sample
// events only, so at rest it adds 0 renders, exactly the rest piece's discipline
// (world_lab/pieces/rest/rest.js). A metric with no contributing sample in the ring reads
// 'no reader yet' and is counted, never faked with a 0 that looks measured. Headless: time
// is always passed in or injected, nothing here reads a wall clock.

const isFn = (v) => typeof v === 'function';

/** The label a metric with no contributing sample carries instead of a value. */
export const NO_READER_YET = 'no reader yet';

const DEFAULT_SOURCE = { frameMs: 'rest-loop', cpuPct: 'scene', frames: 'perf-hud' };

// Age buckets mirror the hud text layer (world_lab/pieces/hud/format.js ageLabel):
// 'now' under a second, then whole s/m/h/d. Null age (no contributing sample) is 'unknown'.
function ageText(ageMs) {
  if (ageMs === null) return 'unknown';
  if (ageMs < 1000) return 'now';
  const s = Math.floor(ageMs / 1000);
  if (s < 60) return `${s}s`;
  const m = Math.floor(s / 60);
  if (m < 60) return `${m}m`;
  const h = Math.floor(m / 60);
  if (h < 24) return `${h}h`;
  return `${Math.floor(h / 24)}d`;
}

// One decimal place at most, trailing '.0' dropped ('16.7', '20') — same shape as hud trimNum.
function fmtNum(v) {
  return String(Math.round(v * 10) / 10);
}

function checkLabelSource(label, source) {
  if (label !== undefined && (typeof label !== 'string' || label === '')) {
    throw new TypeError(`label must be a non-empty string (${label})`);
  }
  if (source !== undefined && (typeof source !== 'string' || source === '')) {
    throw new TypeError(`source must be a non-empty string (${source})`);
  }
}

/**
 * The perf HUD: a bounded ring of frame/CPU samples plus per-label readings.
 *
 * @param {object} [opts]
 * @param {number} [opts.ringCapacity=240] Samples retained in the ring; older ones are
 *   evicted (and counted) so every window is the last `ringCapacity` samples across labels.
 * @param {number} [opts.staleAfterMs=2000] A reading whose age is strictly greater than
 *   this is marked stale — stated here, never silently presented as live.
 * @param {string} [opts.defaultLabel='scene'] Label used when a sample/render/read gives none.
 * @param {()=>number} [opts.now] Clock (ms) used by read()/lines() when no time is passed.
 * @returns the hud (see README for the full API)
 */
export function createPerfHud(opts = {}) {
  const { ringCapacity = 240, staleAfterMs = 2000, defaultLabel = 'scene' } = opts;
  if (!Number.isInteger(ringCapacity) || ringCapacity <= 0) {
    throw new RangeError(`ringCapacity must be a positive integer (${ringCapacity})`);
  }
  if (typeof staleAfterMs !== 'number' || !Number.isFinite(staleAfterMs) || staleAfterMs < 0) {
    throw new RangeError(`staleAfterMs must be a non-negative finite number (${staleAfterMs})`);
  }
  if (typeof defaultLabel !== 'string' || defaultLabel === '') {
    throw new TypeError(`defaultLabel must be a non-empty string (${defaultLabel})`);
  }
  const nowFn = opts.now;
  if (nowFn !== undefined && !isFn(nowFn)) throw new TypeError('now must be a function');

  let destroyed = false;
  // Circular ring: entries[head] is the oldest sample when size > 0.
  const entries = new Array(ringCapacity);
  let head = 0;
  let size = 0;
  let samplesIn = 0;
  let evicted = 0;
  let sampleEvents = 0;
  let noReaderYetReads = 0;
  let framesTotal = 0;
  const renderByLabel = new Map(); // label -> { count, atMs, source } (lifetime frames)
  const prevRenderAt = new Map(); // label -> now of the previous render (frame-time deltas)
  const knownLabels = new Set(); // labels ever seen, insertion-ordered, survives eviction
  const listeners = new Set();

  function ringPush(entry) {
    if (size < ringCapacity) {
      entries[(head + size) % ringCapacity] = entry;
      size += 1;
    } else {
      entries[head] = entry;
      head = (head + 1) % ringCapacity;
      evicted += 1;
    }
    samplesIn += 1;
  }

  function* ringEntries() {
    for (let i = 0; i < size; i++) yield entries[(head + i) % ringCapacity];
  }

  function notify(event) {
    sampleEvents += 1;
    for (const fn of [...listeners]) fn({ ...event });
  }

  function resolveNow(nowMs) {
    const v = nowMs !== undefined ? nowMs : (nowFn ? nowFn() : undefined);
    if (typeof v !== 'number') {
      throw new TypeError('nowMs must be a number: pass read(nowMs) or inject now()');
    }
    if (!Number.isFinite(v) || v < 0) {
      throw new RangeError(`nowMs must be a non-negative finite number (${v})`);
    }
    return v;
  }

  function metric(atMs, nowMs, base) {
    const ageMs = atMs === null ? null : Math.max(0, nowMs - atMs);
    return { ...base, atMs, ageMs, stale: ageMs !== null && ageMs > staleAfterMs };
  }

  function readLabel(nowMs, label) {
    let ringSamples = 0;
    const agg = {
      frameMs: { sum: 0, count: 0, firstAt: null, last: null },
      cpuPct: { sum: 0, count: 0, firstAt: null, last: null },
    };
    for (const e of ringEntries()) {
      if (e.label !== label) continue;
      ringSamples += 1;
      for (const field of ['frameMs', 'cpuPct']) {
        if (e[field] === null) continue;
        const a = agg[field];
        if (a.count === 0) a.firstAt = e.atMs;
        a.sum += e[field];
        a.count += 1;
        a.last = e;
      }
    }

    const readings = {};
    for (const field of ['frameMs', 'cpuPct']) {
      const a = agg[field];
      const window = {
        kind: 'ring', capacity: ringCapacity, samples: a.count,
        spanMs: a.count > 0 ? Math.max(0, a.last.atMs - a.firstAt) : 0,
      };
      if (a.count === 0) {
        noReaderYetReads += 1;
        readings[field] = metric(null, nowMs, {
          value: null, noReaderYet: true, source: DEFAULT_SOURCE[field], label, window,
        });
      } else {
        readings[field] = metric(a.last.atMs, nowMs, {
          value: a.sum / a.count, noReaderYet: false, source: a.last.source, label, window,
        });
      }
    }

    const rec = renderByLabel.get(label);
    const frames = metric(rec ? rec.atMs : null, nowMs, {
      value: framesTotalOf(label), noReaderYet: false,
      source: rec ? rec.source : DEFAULT_SOURCE.frames, label,
      window: { kind: 'lifetime', samples: framesTotalOf(label) },
    });

    return {
      label,
      atMs: nowMs,
      staleAfterMs,
      frames,
      frameMs: readings.frameMs,
      cpuPct: readings.cpuPct,
      ringSamples,
    };
  }

  function framesTotalOf(label) {
    const rec = renderByLabel.get(label);
    return rec ? rec.count : 0;
  }

  function recordRender(now, frameMs, label, source) {
    framesTotal += 1;
    const rec = renderByLabel.get(label) ?? { count: 0, atMs: null, source };
    rec.count += 1;
    rec.atMs = now;
    rec.source = source;
    renderByLabel.set(label, rec);
    ringPush({ atMs: now, frameMs, cpuPct: null, label, source });
    notify({ kind: 'render', atMs: now, label, ringSize: size, framesRendered: framesTotal });
  }

  const hud = {
    get destroyed() { return destroyed; },
    get ringCapacity() { return ringCapacity; },
    get staleAfterMs() { return staleAfterMs; },
    get defaultLabel() { return defaultLabel; },
    get framesRendered() { return framesTotal; },

    /**
     * Raw counters, fresh object each call. `framesByLabel` is lifetime renders per label
     * ever seen (eviction never reduces it); `noReaderYetReads` counts every read()/lines()
     * metric that found no contributing sample in the ring.
     */
    stats() {
      const framesByLabel = {};
      for (const label of knownLabels) framesByLabel[label] = framesTotalOf(label);
      return {
        samplesIn,
        framesRendered: framesTotal,
        framesByLabel,
        sampleEvents,
        evicted,
        noReaderYetReads,
        ringSize: size,
        listeners: listeners.size,
      };
    },

    /**
     * Record one scene-fed sample in the ring. Missing metrics (frameMs/cpuPct absent or
     * null) are recorded as null — never 0 — so they contribute nothing to that metric's
     * window. Returns false after destroy (records nothing), true when accepted.
     * @param {{atMs:number, frameMs?:number|null, cpuPct?:number|null, label?:string, source?:string}} sample
     */
    push(sample) {
      if (sample === null || typeof sample !== 'object' || Array.isArray(sample)) {
        throw new TypeError('sample must be an object { atMs, frameMs?, cpuPct?, label?, source? }');
      }
      const { atMs, label = defaultLabel, source = 'scene' } = sample;
      if (typeof atMs !== 'number') throw new TypeError(`sample.atMs must be a number (${atMs})`);
      if (!Number.isFinite(atMs) || atMs < 0) {
        throw new RangeError(`sample.atMs must be a non-negative finite number (${atMs})`);
      }
      checkLabelSource(sample.label, sample.source);
      const norm = {};
      for (const field of ['frameMs', 'cpuPct']) {
        const v = sample[field];
        if (v === undefined || v === null) { norm[field] = null; continue; }
        if (typeof v !== 'number') throw new TypeError(`sample.${field} must be a number (${v})`);
        if (!Number.isFinite(v) || v < 0) {
          throw new RangeError(`sample.${field} must be a non-negative finite number (${v})`);
        }
        norm[field] = v;
      }
      if (destroyed) return false;
      knownLabels.add(label);
      ringPush({ atMs, frameMs: norm.frameMs, cpuPct: norm.cpuPct, label, source });
      notify({ kind: 'sample', atMs, label, ringSize: size, framesRendered: framesTotal });
      return true;
    },

    /**
     * Count one actual render, as reported by the rest loop's render callback
     * ({now, dt, frame}). Frame time is the unclamped `now` delta from the previous render
     * of the same label; a run-start frame (dt 0 — first frame, after idle/hidden) is
     * counted but contributes no frame time, and a backwards clock contributes none either.
     * Returns false after destroy (records nothing), true when accepted.
     */
    onRender(info, { label = defaultLabel, source = 'rest-loop' } = {}) {
      if (info === null || typeof info !== 'object') {
        throw new TypeError('render info must be an object { now, dt?, frame? }');
      }
      if (typeof info.now !== 'number') throw new TypeError(`render info.now must be a number (${info.now})`);
      if (!Number.isFinite(info.now) || info.now < 0) {
        throw new RangeError(`render info.now must be a non-negative finite number (${info.now})`);
      }
      if (info.dt !== undefined && typeof info.dt !== 'number') {
        throw new TypeError(`render info.dt must be a number (${info.dt})`);
      }
      checkLabelSource(label, source);
      if (destroyed) return false;
      const prev = prevRenderAt.get(label);
      let frameMs = null;
      if (prev !== undefined && info.dt !== 0 && info.now >= prev) frameMs = info.now - prev;
      prevRenderAt.set(label, info.now);
      knownLabels.add(label);
      recordRender(info.now, frameMs, label, source);
      return true;
    },

    /**
     * Wrap a scene render function so the hud counts it only after it returns without
     * throwing — the same successful-draws-only rule the rest loop counts by. Pass no
     * render (null/undefined) for a counting-only callback. The wrapped callback returns
     * the render's own return value, so it drops into createRenderLoop unchanged.
     */
    wrapRender(render, { label = defaultLabel, source = 'rest-loop' } = {}) {
      if (render !== undefined && render !== null && !isFn(render)) {
        throw new TypeError('wrapRender render must be a function');
      }
      checkLabelSource(label, source);
      return (info) => {
        const result = render ? render(info) : undefined;
        hud.onRender(info, { label, source });
        return result;
      };
    },

    /**
     * The readings for one label at `nowMs` (or the injected now()): frames (lifetime
     * counter), frameMs and cpuPct (ring-window means), each with value, source, atMs,
     * ageMs, stale flag and the window it was computed over. A ring metric with no
     * contributing sample reads value null / noReaderYet true and increments the
     * no-reader-yet count — lines() reads through here, so it counts the same way.
     */
    read(nowMs, label = defaultLabel) {
      checkLabelSource(label, undefined);
      return readLabel(resolveNow(nowMs), label);
    },

    /**
     * One text line per metric, hud style: '<label> frame_ms 16.7 [src rest-loop, now old,
     * window 24/240 samples]' plus a trailing '[stale]' when past staleAfterMs. With no
     * label, every label ever seen gets its lines (the default label if none was seen).
     */
    lines(nowMs, label) {
      const at = resolveNow(nowMs);
      const labels = label === undefined ? (knownLabels.size ? [...knownLabels] : [defaultLabel]) : [label];
      checkLabelSource(label, undefined);
      const out = [];
      for (const lb of labels) {
        const r = readLabel(at, lb);
        for (const name of ['frames', 'frameMs', 'cpuPct']) {
          const m = r[name];
          const key = name === 'frameMs' ? 'frame_ms' : name === 'cpuPct' ? 'cpu_pct' : 'frames';
          const value = m.value === null ? NO_READER_YET : (name === 'frames' ? String(m.value) : fmtNum(m.value));
          const windowText = m.window.kind === 'ring' ? `, window ${m.window.samples}/${m.window.capacity} samples` : '';
          out.push(`${lb} ${key} ${value} [src ${m.source}, ${ageText(m.ageMs)} old${windowText}]${m.stale ? ' [stale]' : ''}`);
        }
      }
      return out;
    },

    /**
     * Register a sample-event listener, called synchronously on each accepted sample/render
     * with {kind, atMs, label, ringSize, framesRendered}. This is the ONLY way the hud
     * updates: no timer, no scheduler — at rest nobody is called. Returns an unsubscribe
     * function. A throwing listener propagates to the sample's caller (the sample is
     * already recorded) and skips the remaining listeners for that event.
     */
    subscribe(fn) {
      if (!isFn(fn)) throw new TypeError('listener must be a function');
      if (destroyed) return () => {};
      listeners.add(fn);
      return () => { listeners.delete(fn); };
    },

    /**
     * Stop recording and notifying: later valid push/onRender return false and record
     * nothing (invalid input still throws its validation error first), subscribers are
     * dropped, readings still answer from the retained ring. Idempotent. A wrapped render
     * after destroy still draws; the hud just stops counting it.
     */
    destroy() {
      if (destroyed) return;
      destroyed = true;
      listeners.clear();
    },
  };

  return hud;
}
