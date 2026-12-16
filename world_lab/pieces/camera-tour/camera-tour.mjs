// Camera tour: an ordered playlist over saved scene presets, played as a pure state machine.
//
// What it does: given an explicit playlist of preset names (the scene-presets piece's shapes,
// keyed by `name`), the tour dwells on each stop for a stated per-stop dwell, then walks to the
// next stop through a camera-piece `planFocus` leg. It owns no renderer, timer or clock of its
// own: the host feeds elapsed time in through `tick(ms)` (a fake clock in tests) and reads the
// current camera pose from each snapshot. Pausing freezes everything — a paused tick renders
// 0 frames and discards its milliseconds, so resume continues the exact remainder with no jump.
//
// Rules (stated here, tested in test/camera-tour.test.mjs):
// - Order is the caller's playlist order, never a store's sorted listing. next/prev walk it
//   exactly; at either end they wrap when `wrap:true` and are no-ops when it is false (default).
// - Each transition leg renders exactly `transitionFrames` frames (default: the frame budget,
//   30 — the camera piece's DEFAULT_FOCUS_STEPS), never more; configuring a leg above
//   `frameBudget` is refused. The budget is per transition, not per tour.
// - A preset is deleted when the live resolver returns undefined/null for its name (or
//   `removePreset` marked it). A walk that attempts a deleted preset skips it and names it in
//   `report().skipped`; if no playlist preset survives any more the tour reports `empty`
//   (current null, camera retained at the last pose) and never throws. A leg already flying
//   to a preset deleted mid-leg still lands on its snapshot; the deletion takes effect at the
//   next attempt that would visit it again. The initial placement from `startName` wraps the
//   same way — it attempts the named stop, then the stops after it, then the stops before it —
//   so a deleted start stop lands on the first surviving stop and only an all-deleted playlist
//   reports `empty`.
// - `goto(name)` to a name outside the playlist is a RangeError naming it, state untouched;
//   to a deleted playlist preset it records the skip and stays.
import { planFocus, clampState, createCameraState, normalizeLimits, DEFAULT_FOCUS_STEPS } from '../camera/camera.mjs';
import { parsePreset } from '../scene-presets/scene-presets.mjs';

/** Default per-stop dwell in ms, for stops without their own `dwellMs`. */
export const DEFAULT_DWELL_MS = 2000;
/** Default per-transition frame budget: the camera piece's 30-step (~0.5 s at 60 fps) focus. */
export const DEFAULT_FRAME_BUDGET = DEFAULT_FOCUS_STEPS;
/** Default simulated ms per transition frame (60 fps). */
export const DEFAULT_FRAME_MS = 1000 / 60;

const OPTION_KEYS = ['presets', 'dwellMs', 'frameBudget', 'transitionFrames', 'frameMs', 'wrap', 'autoplay', 'limits', 'store', 'resolvePreset', 'startName'];
const ENTRY_PRESET_KEYS = ['version', 'name', 'region', 'camera', 'layers', 'labels', 'scrub'];

function isPlainObject(v) {
  return v !== null && typeof v === 'object' && !Array.isArray(v);
}

function refuseUnknownKeys(obj, allowed, where) {
  for (const key of Object.keys(obj)) {
    if (!allowed.includes(key)) throw new TypeError(`${where}.${key}: unknown key`);
  }
}

function msOption(value, field, { allowZero = true } = {}) {
  if (typeof value !== 'number') throw new TypeError(`${field} must be a number`);
  if (!Number.isFinite(value) || value < 0 || (!allowZero && value === 0)) {
    throw new RangeError(`${field} must be a ${allowZero ? 'non-negative' : 'positive'} finite number`);
  }
  return value;
}

function intOption(value, field) {
  if (typeof value !== 'number') throw new TypeError(`${field} must be a number`);
  if (!Number.isInteger(value) || value < 1) throw new RangeError(`${field} must be an integer >= 1`);
  return value;
}

function boolOption(value, field) {
  if (typeof value !== 'boolean') throw new TypeError(`${field} must be a boolean`);
  return value;
}

function nameOption(value, field) {
  if (typeof value !== 'string' || value.trim() === '') {
    throw new TypeError(`${field} must be a non-empty preset name`);
  }
  return value;
}

/**
 * Normalise the caller's playlist into ordered `{name, dwellMs}` entries and collect any
 * preset objects handed in directly (parsed copies) into `internal`.
 * Entry forms: a preset name string; a full preset object (scene-presets shape); or a
 * wrapper `{name, dwellMs}` / `{preset, dwellMs}` — dwell lives on the wrapper because
 * preset data itself refuses unknown keys.
 */
function parseEntries(presets, defaultDwellMs, presetOptions, internal) {
  const entries = [];
  const seen = new Set();
  presets.forEach((entry, i) => {
    const field = `presets[${i}]`;
    let name;
    let dwellMs = defaultDwellMs;
    if (typeof entry === 'string') {
      name = nameOption(entry, field);
    } else if (isPlainObject(entry)) {
      refuseUnknownKeys(entry, [...ENTRY_PRESET_KEYS, 'dwellMs', 'preset'], field);
      if (entry.dwellMs !== undefined) dwellMs = msOption(entry.dwellMs, `${field}.dwellMs`);
      if ('preset' in entry) {
        if ('name' in entry) throw new TypeError(`${field}: pass either preset or name, not both`);
        const parsed = parsePreset(entry.preset, presetOptions);
        name = parsed.name;
        internal.set(name, parsed);
      } else if ('camera' in entry || 'version' in entry) {
        const { dwellMs: _own, ...presetData } = entry;
        const parsed = parsePreset(presetData, presetOptions);
        name = parsed.name;
        internal.set(name, parsed);
      } else if ('name' in entry) {
        name = nameOption(entry.name, `${field}.name`);
      } else {
        throw new TypeError(`${field} must be a preset name, a preset object, or {name|preset, dwellMs}`);
      }
    } else {
      throw new TypeError(`${field} must be a preset name, a preset object, or {name|preset, dwellMs}`);
    }
    if (seen.has(name)) throw new RangeError(`presets: duplicate name ${JSON.stringify(name)}`);
    seen.add(name);
    entries.push({ name, dwellMs });
  });
  return entries;
}

function samePose(a, b) {
  return a.target.x === b.target.x && a.target.y === b.target.y && a.target.z === b.target.z
    && a.azimuth === b.azimuth && a.polar === b.polar && a.radius === b.radius;
}

/**
 * Create a camera tour. Options:
 *   presets         (required) ordered playlist entries (see parseEntries)
 *   dwellMs         default per-stop dwell (2000); frameBudget default 30;
 *   transitionFrames frames per leg (default = frameBudget, must be <= frameBudget);
 *   frameMs         simulated ms per transition frame (1000/60);
 *   wrap            loop at the ends instead of stopping (false);
 *   autoplay        start playing immediately (true; false starts paused);
 *   limits          camera limits forwarded to validation and planFocus;
 *   store           a preset store ({get(name)}) as the live resolver — mutually
 *                   exclusive with resolvePreset;
 *   resolvePreset   fn(name) -> preset object | undefined/null (deleted);
 *   startName       playlist name to start on instead of the first entry; when that stop is
 *                   deleted, placement wraps to the first surviving stop.
 * With neither store nor resolvePreset, preset objects handed in at construction are the
 * source (copied); name strings then resolve to nothing and the tour reports empty.
 * @returns a frozen tour handle {tick, pause, resume, next, prev, goto, removePreset, state, report}
 */
export function createCameraTour(options = {}) {
  if (!isPlainObject(options)) throw new TypeError('options must be an object');
  refuseUnknownKeys(options, OPTION_KEYS, 'options');
  if (!Array.isArray(options.presets)) throw new TypeError('presets must be an array (the ordered playlist)');

  const defaultDwellMs = options.dwellMs === undefined ? DEFAULT_DWELL_MS : msOption(options.dwellMs, 'dwellMs');
  const frameBudget = options.frameBudget === undefined ? DEFAULT_FRAME_BUDGET : intOption(options.frameBudget, 'frameBudget');
  const transitionFrames = options.transitionFrames === undefined
    ? frameBudget
    : intOption(options.transitionFrames, 'transitionFrames');
  if (transitionFrames > frameBudget) {
    throw new RangeError(`transitionFrames must be <= frameBudget (${frameBudget}), got ${transitionFrames}`);
  }
  const frameMs = options.frameMs === undefined ? DEFAULT_FRAME_MS : msOption(options.frameMs, 'frameMs', { allowZero: false });
  const wrap = options.wrap === undefined ? false : boolOption(options.wrap, 'wrap');
  const autoplay = options.autoplay === undefined ? true : boolOption(options.autoplay, 'autoplay');
  const limits = normalizeLimits(options.limits);
  const presetOptions = { limits };

  if (options.store !== undefined && options.resolvePreset !== undefined) {
    throw new RangeError('options: store and resolvePreset are mutually exclusive (one live preset source)');
  }
  let storeGet = null;
  if (options.store !== undefined) {
    if (!options.store || (typeof options.store !== 'object' && typeof options.store !== 'function')
      || typeof options.store.get !== 'function') {
      throw new TypeError('store.get must be a function (a scene-presets store or equivalent)');
    }
    storeGet = (name) => options.store.get(name);
  }
  let resolveFn = null;
  if (options.resolvePreset !== undefined) {
    if (typeof options.resolvePreset !== 'function') throw new TypeError('resolvePreset must be a function');
    resolveFn = options.resolvePreset;
  }
  const startName = options.startName === undefined ? undefined : nameOption(options.startName, 'startName');

  const internal = new Map();
  const entries = parseEntries(options.presets, defaultDwellMs, presetOptions, internal);
  const indexByName = new Map(entries.map((e, i) => [e.name, i]));
  if (startName !== undefined && !indexByName.has(startName)) {
    throw new RangeError(`startName: ${JSON.stringify(startName)} is not in the tour playlist`);
  }

  // --- tour state (the machine is (entries, currentIndex, clock) plus counters) ---------------
  let status = 'empty'; // 'dwell' | 'transition' | 'done' | 'empty'
  let paused = !autoplay;
  let currentIndex = -1;
  let originIndex = -1;
  let camera = createCameraState({}, { limits });
  let dwellRemainingMs = 0;
  let plan = null;
  let legFrames = 0;
  let legSteps = 0;
  let carryMs = 0; // sub-frame remainder carried between ticks within one leg
  let transitions = 0;
  let totalFrames = 0;
  let wraps = 0;
  let maxTransitionFrames = 0;
  const visited = [];
  const skippedList = [];
  const skippedSet = new Set();
  const deletedNames = new Set();

  function recordSkipped(name) {
    if (!skippedSet.has(name)) {
      skippedSet.add(name);
      skippedList.push(name);
    }
  }

  /** Raw live lookup: undefined/null means the preset is deleted. */
  function resolveRaw(name) {
    if (deletedNames.has(name)) return undefined;
    if (resolveFn) return resolveFn(name);
    if (storeGet) return storeGet(name);
    return internal.get(name);
  }

  /** Validated preset for `name`, or null when deleted. Invalid data throws (field named). */
  function resolvePreset(name) {
    const raw = resolveRaw(name);
    if (raw === undefined || raw === null) return null;
    return parsePreset(raw, presetOptions);
  }

  function hasAnySurviving() {
    return entries.some((e) => {
      const raw = resolveRaw(e.name);
      return raw !== undefined && raw !== null;
    });
  }

  function candidateOrder(origin, dir) {
    const n = entries.length;
    const order = [];
    if (origin < 0) {
      if (dir > 0) for (let i = 0; i < n; i++) order.push(i);
      else for (let i = n - 1; i >= 0; i--) order.push(i);
      return order;
    }
    if (wrap) {
      for (let k = 1; k < n; k++) order.push((((origin + dir * k) % n) + n) % n);
    } else {
      for (let i = origin + dir; i >= 0 && i < n; i += dir) order.push(i);
    }
    return order;
  }

  /** Walk from `origin` in `dir`, skipping (and naming) deleted stops. Null when none survive. */
  function attemptWalk(origin, dir) {
    for (const idx of candidateOrder(origin, dir)) {
      const name = entries[idx].name;
      const parsed = resolvePreset(name);
      if (!parsed) {
        recordSkipped(name);
        continue;
      }
      const wrapped = wrap && origin >= 0 && (dir > 0 ? idx < origin : idx > origin);
      return { index: idx, preset: parsed, wrapped };
    }
    return null;
  }

  /** Land on stop `idx` instantly (construction placement and zero-distance legs). */
  function landAt(idx, pose) {
    currentIndex = idx;
    originIndex = -1;
    camera = pose;
    plan = null;
    legFrames = 0;
    legSteps = 0;
    carryMs = 0;
    status = 'dwell';
    dwellRemainingMs = entries[idx].dwellMs;
    visited.push(entries[idx].name);
  }

  /** Begin a leg to stop `idx`; returns 'instant' when the pose already matches. */
  function startLeg(idx, parsed) {
    const goal = clampState(parsed.camera, limits);
    if (samePose(camera, goal)) {
      transitions += 1;
      landAt(idx, goal);
      return 'instant';
    }
    if (plan) plan.cancel();
    plan = planFocus(camera, parsed.camera, { steps: transitionFrames, limits });
    originIndex = currentIndex;
    currentIndex = idx;
    legFrames = 0;
    legSteps = plan.steps;
    carryMs = 0;
    status = 'transition';
    camera = plan.at(0);
    return 'started';
  }

  function completeLeg() {
    transitions += 1;
    if (legFrames > maxTransitionFrames) maxTransitionFrames = legFrames;
    visited.push(entries[currentIndex].name);
    plan = null;
    legFrames = 0;
    legSteps = 0;
    carryMs = 0;
    originIndex = -1;
    status = 'dwell';
    dwellRemainingMs = entries[currentIndex].dwellMs;
  }

  /** Every playlist preset is deleted: report empty, keep the last landed pose, never throw. */
  function enterEmpty() {
    if (plan) plan.cancel();
    plan = null;
    legFrames = 0;
    legSteps = 0;
    carryMs = 0;
    originIndex = -1;
    currentIndex = -1;
    dwellRemainingMs = 0;
    status = 'empty';
    for (const e of entries) recordSkipped(e.name);
  }

  function snapshot(framesRendered = 0, changed = false) {
    const inTransition = status === 'transition';
    return Object.freeze({
      status,
      paused,
      wrap,
      index: currentIndex,
      name: currentIndex >= 0 ? entries[currentIndex].name : null,
      originIndex: inTransition ? originIndex : -1,
      originName: inTransition && originIndex >= 0 ? entries[originIndex].name : null,
      camera,
      dwellRemainingMs: status === 'dwell' ? dwellRemainingMs : 0,
      framesIntoTransition: inTransition ? legFrames : 0,
      transitionSteps: inTransition ? legSteps : 0,
      stops: Object.freeze(entries.map((e) => e.name)),
      visited: Object.freeze([...visited]),
      skipped: Object.freeze([...skippedList]),
      transitions,
      frames: totalFrames,
      wraps,
      framesRendered,
      changed,
    });
  }

  /** Shared next (dir=+1) / prev (dir=-1): replan from the current pose, 0 frames rendered. */
  function step(dir) {
    const origin = currentIndex;
    const found = entries.length > 0 ? attemptWalk(origin, dir) : null;
    if (!found) {
      if (entries.length > 0 && !hasAnySurviving()) enterEmpty();
      return snapshot(0, false);
    }
    if (found.wrapped) wraps += 1;
    startLeg(found.index, found.preset);
    return snapshot(0, true);
  }

  // --- initial placement: first surviving stop at or after the start, wrapping round the
  // playlist, instantly ----------------------------------------------------------------------
  // The scan attempts `startIndex`, then the stops after it, then the stops before it back to
  // `startIndex - 1` — exactly the walk's candidateOrder from an unset origin. A deleted start
  // stop (or a run of deleted stops after it) must not hide a surviving earlier stop, and only a
  // playlist with no surviving stop at all reports empty.
  const startIndex = startName === undefined ? 0 : indexByName.get(startName);
  let placed = false;
  for (let k = 0; k < entries.length; k++) {
    const i = (startIndex + k) % entries.length;
    const parsed = resolvePreset(entries[i].name);
    if (!parsed) {
      recordSkipped(entries[i].name);
      continue;
    }
    landAt(i, clampState(parsed.camera, limits));
    placed = true;
    break;
  }
  if (!placed) enterEmpty();

  const tour = {
    /**
     * Advance the fake clock by `ms` (the host's frame delta). Dwell countdown and transition
     * frames consume the time in order; leftover ms after a leg lands flows into the next
     * dwell within the same tick. Returns a snapshot whose `framesRendered` counts the leg
     * frames rendered by this tick (0 while paused, dwelling, done or empty).
     */
    tick(ms) {
      if (typeof ms !== 'number' || !Number.isFinite(ms) || ms < 0) {
        throw new RangeError(`ms must be a non-negative finite number, got ${String(ms)}`);
      }
      if (paused || status === 'done' || status === 'empty') return snapshot(0, false);

      let remaining = ms;
      let rendered = 0;
      let changed = false;
      // A tick may chain dwell-expiry -> leg -> dwell -> ...; cap the chain so a zero-dwell,
      // zero-distance cycle inside one tick cannot spin (each stop lands at most twice).
      const maxIterations = entries.length * 2 + 4;
      for (let guard = 0; guard < maxIterations; guard++) {
        if (status === 'dwell') {
          if (remaining < dwellRemainingMs) {
            dwellRemainingMs -= remaining;
            remaining = 0;
            break;
          }
          remaining -= dwellRemainingMs;
          dwellRemainingMs = 0;
          const found = attemptWalk(currentIndex, +1);
          if (!found) {
            if (!hasAnySurviving()) enterEmpty();
            else status = 'done';
            changed = true;
            break;
          }
          if (found.wrapped) wraps += 1;
          changed = true;
          if (startLeg(found.index, found.preset) === 'instant') continue;
          // fall through: consume `remaining` as transition time below
        }
        if (status === 'transition') {
          const accrued = carryMs + remaining;
          const due = Math.floor((accrued + 1e-9) / frameMs);
          const advance = Math.min(due, legSteps - legFrames);
          for (let i = 0; i < advance; i++) {
            camera = plan.next();
            legFrames += 1;
            rendered += 1;
            totalFrames += 1;
          }
          if (advance > 0) changed = true;
          if (legFrames < legSteps) {
            carryMs = Math.max(0, accrued - advance * frameMs);
            break;
          }
          const leftover = Math.max(0, accrued - advance * frameMs);
          completeLeg();
          changed = true;
          remaining = leftover;
          if (remaining === 0) break;
          continue;
        }
        break; // done / empty reached inside the loop
      }
      return snapshot(rendered, changed);
    },

    /** Freeze dwell countdown and any transition leg. Idempotent; renders nothing. */
    pause() {
      paused = true;
      return snapshot();
    },

    /** Continue exactly where paused froze; the paused stretch never counts. Idempotent. */
    resume() {
      paused = false;
      return snapshot();
    },

    /** Walk one stop forwards (skipping deleted), per the wrap/stop rule. */
    next() {
      return step(+1);
    },

    /** Walk one stop backwards (skipping deleted), per the wrap/stop rule. */
    prev() {
      return step(-1);
    },

    /**
     * Head for the named playlist stop from the current pose. Unknown names throw a
     * RangeError naming them (state untouched); a deleted preset is recorded skipped
     * and the tour stays where it is (an in-flight leg keeps flying).
     */
    goto(name) {
      const key = nameOption(name, 'name');
      const idx = indexByName.get(key);
      if (idx === undefined) throw new RangeError(`name: ${JSON.stringify(key)} is not in the tour playlist`);
      if (idx === currentIndex && status !== 'empty') return snapshot(0, false);
      const parsed = resolvePreset(key);
      if (!parsed) {
        recordSkipped(key);
        return snapshot(0, false);
      }
      startLeg(idx, parsed);
      return snapshot(0, true);
    },

    /**
     * Mark a playlist preset deleted (as if removed from its store): the next walk that
     * attempts it skips and names it. Returns true iff it was newly marked.
     */
    removePreset(name) {
      const key = nameOption(name, 'name');
      if (!indexByName.has(key)) throw new RangeError(`name: ${JSON.stringify(key)} is not in the tour playlist`);
      if (deletedNames.has(key)) return false;
      deletedNames.add(key);
      return true;
    },

    /** Frozen snapshot of the machine: status, current stop, camera pose, dwell, counters. */
    state() {
      return snapshot();
    },

    /** Tour report: playlist, visited/skipped names, transitions, frames, budget facts. */
    report() {
      const s = snapshot();
      return Object.freeze({
        status: s.status,
        paused,
        empty: status === 'empty',
        done: status === 'done',
        wrap,
        stops: entries.length,
        playlist: s.stops,
        current: s.name,
        index: s.index,
        visited: s.visited,
        skipped: s.skipped,
        transitions,
        frames: totalFrames,
        wraps,
        maxTransitionFrames,
        dwellRemainingMs: s.dwellRemainingMs,
        frameBudget,
        transitionFrames,
        frameMs,
        dwellMs: defaultDwellMs,
      });
    },
  };
  return Object.freeze(tour);
}
