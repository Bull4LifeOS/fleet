// RenderLoop: the world's render-on-demand controller (the loop every scene uses).
// It draws nothing at rest: a frame is scheduled only by invalidate() (a delta, a hover, a camera
// move) or by an animation in progress, and at most one frame is ever pending, so any number of
// invalidations before a frame coalesce into a single render. While the document is hidden or the
// canvas is off screen it renders nothing at all and keeps the invalidated work; the moment it is
// visible again it schedules exactly one catch-up frame. The frame source and the visibility sources
// are injected, so tests and the bench drive it headless with createManualClock below; real scenes
// use browserEnv(). No I/O, no timers of its own: time comes from the frame callback's timestamp.

const isFn = (v) => typeof v === 'function';

/**
 * The render loop.
 *
 * @param {object} opts
 * @param {(info:{now:number,dt:number,frame:number,animating:boolean}) => (boolean|void)} opts.render
 *   Draws one frame. Return true to keep animating (another frame follows, and survives a
 *   hide or off-screen block as the catch-up frame); return nothing/false
 *   when settled, unless the animating flag is still set. `dt` is milliseconds since the previous
 *   frame (0 on the first frame of a run, after an idle gap, and after hidden/off-screen, so a
 *   catch-up frame never jumps by the whole hidden stretch), clamped to maxDeltaMs. `frame` is the
 *   0-based index of this frame (= frames already rendered).
 * @param {(cb:(now:number)=>void)=>*} [opts.requestFrame] One-shot frame scheduler (rAF); defaults
 *   to the global requestAnimationFrame when the host has one.
 * @param {(id:*)=>void} [opts.cancelFrame] Cancels a scheduled frame; defaults likewise.
 * @param {()=>boolean} [opts.isHidden] Live poll for document-hidden (defence in depth; the event
 *   below is the real signal).
 * @param {(cb:(hidden?:boolean)=>void)=>*} [opts.onVisibilityChange] Registers a visibility
 *   listener; must return an unsubscribe function (or nothing).
 * @param {()=>boolean} [opts.isOnScreen] Live poll for canvas-on-screen.
 * @param {(cb:(onScreen?:boolean)=>void)=>*} [opts.onIntersectionChange] As above for intersection.
 * @param {number} [opts.maxDeltaMs=100] Upper bound for dt.
 */
export function createRenderLoop(opts = {}) {
  const { render, maxDeltaMs = 100 } = opts;
  if (!isFn(render)) throw new TypeError('render must be a function');

  let requestFrame = opts.requestFrame;
  if (requestFrame === undefined || requestFrame === null) {
    requestFrame = isFn(globalThis.requestAnimationFrame)
      ? (cb) => globalThis.requestAnimationFrame(cb)
      : undefined;
  }
  if (!isFn(requestFrame)) {
    throw new TypeError('requestFrame is required: this host has no requestAnimationFrame');
  }
  let cancelFrame = opts.cancelFrame;
  if (cancelFrame === undefined || cancelFrame === null) {
    cancelFrame = isFn(globalThis.cancelAnimationFrame)
      ? (id) => globalThis.cancelAnimationFrame(id)
      : () => {};
  }
  if (!isFn(cancelFrame)) throw new TypeError('cancelFrame must be a function');
  if (typeof maxDeltaMs !== 'number' || !Number.isFinite(maxDeltaMs) || maxDeltaMs <= 0) {
    throw new RangeError(`maxDeltaMs must be a positive finite number (${maxDeltaMs})`);
  }
  for (const name of ['isHidden', 'isOnScreen', 'onVisibilityChange', 'onIntersectionChange']) {
    if (opts[name] !== undefined && !isFn(opts[name])) throw new TypeError(`${name} must be a function`);
  }

  let destroyed = false;
  let rafId = null; // the pending frame's id; null (never 0) means none pending
  let dirty = false; // work waiting to be drawn
  let animating = false; // a finite animation is running: keep framing until cleared/settled
  let continuing = false; // the last render returned true: it asked for another frame
  let hidden = opts.isHidden ? !!opts.isHidden() : false;
  let onScreen = opts.isOnScreen ? !!opts.isOnScreen() : true;
  let lastTime = null; // timestamp of the last frame; null => next dt is 0
  let frames = 0;
  let invalidations = 0;
  let coalesced = 0;

  const blockedNow = () =>
    hidden || !onScreen || (opts.isHidden ? !!opts.isHidden() : false) || (opts.isOnScreen ? !opts.isOnScreen() : false);

  function schedule() {
    if (destroyed || rafId !== null || blockedNow()) return false;
    rafId = requestFrame(tick);
    return true;
  }

  function maybeSchedule() {
    if (!dirty && !animating && !continuing) return false;
    return schedule();
  }

  function cancelPending() {
    if (rafId !== null) {
      cancelFrame(rafId);
      rafId = null;
    }
  }

  // Visibility/intersection transitions are the single funnel: env events and the manual
  // setHidden/setOnScreen (headless harnesses) both land here. Blocking cancels any pending
  // frame but keeps dirty/animating and a render's requested next frame, so the work survives
  // as one catch-up frame on return.
  function applyHidden(next) {
    if (destroyed) return;
    next = !!next;
    if (next === hidden) return;
    hidden = next;
    if (hidden) cancelPending();
    else { lastTime = null; maybeSchedule(); }
  }

  function applyOnScreen(next) {
    if (destroyed) return;
    next = !!next;
    if (next === onScreen) return;
    onScreen = next;
    if (!onScreen) cancelPending();
    else { lastTime = null; maybeSchedule(); }
  }

  function tick(now) {
    rafId = null; // first: an invalidate during render must be able to schedule the next frame
    if (destroyed) return;
    if (blockedNow()) {
      // Raced with a hide/off-screen the event has not delivered yet: keep the work, draw
      // nothing, and sync the internal flags from the live polls so the late event (or a
      // manual setHidden) still sees a real visible transition and schedules the catch-up.
      if (opts.isHidden) hidden = !!opts.isHidden();
      if (opts.isOnScreen) onScreen = !!opts.isOnScreen();
      dirty = true;
      return;
    }
    const dt = lastTime === null ? 0 : Math.min(Math.max(now - lastTime, 0), maxDeltaMs);
    lastTime = now;
    dirty = false; // consumed before render, so invalidations during render are not lost
    let result;
    try {
      result = render({ now, dt, frame: frames, animating });
    } catch (err) {
      // A failed draw stops the loop (no silent retry); dirty work set during the failed
      // render survives for the next invalidate/show, but the requested next frame does not.
      // frames counts only successful draws.
      animating = false;
      continuing = false;
      lastTime = null;
      throw err;
    }
    frames += 1;
    if (destroyed) return; // render called destroy(): nothing more is scheduled
    continuing = result === true; // remember the request: a block must not strand the animation
    const wantsMore = continuing || animating || dirty;
    if (wantsMore) {
      schedule(); // no-op if render already scheduled via invalidate(); blockedNow checked inside
    } else {
      lastTime = null; // idle: the next run starts with dt 0, not with the whole idle gap
    }
  }

  const unsubs = [];
  if (opts.onVisibilityChange) {
    const unsub = opts.onVisibilityChange((v) => applyHidden(v === undefined ? (opts.isHidden ? opts.isHidden() : false) : v));
    if (isFn(unsub)) unsubs.push(unsub);
  }
  if (opts.onIntersectionChange) {
    const unsub = opts.onIntersectionChange((v) => applyOnScreen(v === undefined ? (opts.isOnScreen ? opts.isOnScreen() : true) : v));
    if (isFn(unsub)) unsubs.push(unsub);
  }

  return {
    get framesRendered() { return frames; },
    get pending() { return rafId !== null; },
    get dirty() { return dirty; },
    get animating() { return animating; },
    get hidden() { return hidden; },
    get onScreen() { return onScreen; },
    get destroyed() { return destroyed; },
    stats() { return { framesRendered: frames, invalidations, coalesced }; },

    // A delta, hover or camera move: mark dirty and schedule the one frame that draws it.
    // While hidden/off-screen this only records the work (renders nothing, schedules nothing).
    // Returns false after destroy, true when the invalidation was accepted.
    invalidate() {
      if (destroyed) return false;
      const already = dirty || rafId !== null;
      dirty = true;
      invalidations += 1;
      if (already) coalesced += 1;
      maybeSchedule();
      return true;
    },

    // A finite animation (tween, damped camera): turns continuous framing on/off. Turning it on
    // schedules a frame even without an invalidate; turning it off cancels a pending frame
    // unless dirty work is waiting to be drawn once. A loop also stops when render settles
    // (returns non-true with the flag off) — see the render contract above.
    setAnimating(next) {
      if (destroyed) return;
      animating = !!next;
      if (animating) {
        dirty = true;
        maybeSchedule();
      } else {
        // An explicit stop ends the animation whichever spelling it used: a recorded
        // next-frame request is dropped with it, so nothing chases a cancelled tween.
        continuing = false;
        if (rafId !== null && !dirty) {
          cancelPending();
        }
      }
    },

    // Manual visibility signals for headless harnesses; browser scenes get these from browserEnv.
    setHidden(next) { applyHidden(next); },
    setOnScreen(next) { applyOnScreen(next); },

    // Cancels any pending frame, unsubscribes every env listener, and turns all later calls
    // into no-ops. Idempotent.
    destroy() {
      if (destroyed) return;
      destroyed = true;
      cancelPending();
      dirty = false;
      animating = false;
      continuing = false;
      for (const unsub of unsubs.splice(0)) {
        try { unsub(); } catch { /* an unsubscribe that throws must not stop the others */ }
      }
    },
  };
}

/**
 * A deterministic fake requestAnimationFrame for tests, the bench and headless runs.
 * Callbacks queued during a frame run on the NEXT frame (as in a browser); runFrame advances
 * the clock by frameMs and fires what is queued, advance(ms) moves time without firing
 * (an idle or hidden stretch), and runUntilIdle(maxFrames) frames until nothing is pending
 * and refuses to spin forever on an animation that never settles.
 */
export function createManualClock({ frameMs = 1000 / 60 } = {}) {
  if (typeof frameMs !== 'number' || !Number.isFinite(frameMs) || frameMs <= 0) {
    throw new RangeError(`frameMs must be a positive finite number (${frameMs})`);
  }
  let now = 0;
  let nextId = 1;
  const queue = new Map(); // id -> callback, insertion-ordered

  const clock = {
    get now() { return now; },
    get pending() { return queue.size; },
    requestFrame(cb) {
      if (!isFn(cb)) throw new TypeError('frame callback must be a function');
      const id = nextId++;
      queue.set(id, cb);
      return id;
    },
    cancelFrame(id) { queue.delete(id); },
    runFrame() {
      if (queue.size === 0) return 0;
      now += frameMs;
      const due = [...queue.values()];
      queue.clear(); // callbacks scheduled by `due` land in the next frame
      for (const cb of due) cb(now);
      return due.length;
    },
    advance(ms) {
      if (typeof ms !== 'number' || !Number.isFinite(ms) || ms < 0) {
        throw new RangeError(`advance ms must be a non-negative finite number (${ms})`);
      }
      now += ms;
      return now;
    },
    runUntilIdle(maxFrames = 10000) {
      if (!Number.isInteger(maxFrames) || maxFrames <= 0) {
        throw new RangeError(`maxFrames must be a positive integer (${maxFrames})`);
      }
      let ran = 0;
      while (queue.size > 0) {
        if (ran >= maxFrames) throw new Error(`frames did not settle within ${maxFrames} frames`);
        ran += clock.runFrame();
      }
      return ran;
    },
  };
  return clock;
}

/**
 * The env for a real browser/Tauri webview: rAF from `window`, hidden from
 * `document.visibilityState`, on-screen from an IntersectionObserver on `element`.
 * With no element there is no intersection gate (always on screen); an element with no
 * IntersectionObserver available is refused rather than silently ungated. Spread the
 * result into createRenderLoop. Note: whether a minimized/occluded webview reports
 * visibilitychange identically on every platform is unverified — the loop gates on
 * both signals, so either one alone stops rendering.
 */
export function browserEnv({ document: doc = globalThis.document, window: win = globalThis, element = null, IntersectionObserver: IO = globalThis.IntersectionObserver } = {}) {
  const env = {};
  if (win && isFn(win.requestAnimationFrame)) {
    env.requestFrame = (cb) => win.requestAnimationFrame(cb);
    // A host with rAF but no cancel (rare): degrade to a no-op; the loop's destroyed/blocked
    // checks make a stale queued callback harmless.
    env.cancelFrame = isFn(win.cancelAnimationFrame) ? (id) => win.cancelAnimationFrame(id) : () => {};
  }
  env.isHidden = doc ? () => doc.visibilityState === 'hidden' : () => false;
  if (doc && isFn(doc.addEventListener)) {
    env.onVisibilityChange = (cb) => {
      const handler = () => cb(doc.visibilityState === 'hidden');
      doc.addEventListener('visibilitychange', handler);
      return () => doc.removeEventListener('visibilitychange', handler);
    };
  }

  let onScreenNow = true; // optimistic until the observer's first callback says otherwise
  env.isOnScreen = () => onScreenNow;
  if (element !== null && element !== undefined) {
    if (!isFn(IO)) throw new TypeError('element given but IntersectionObserver is unavailable');
    env.onIntersectionChange = (cb) => {
      const io = new IO((entries) => {
        for (const entry of entries) {
          onScreenNow = !!entry.isIntersecting;
          cb(onScreenNow);
        }
      }, { threshold: 0 });
      io.observe(element);
      return () => io.disconnect();
    };
  }
  return env;
}
