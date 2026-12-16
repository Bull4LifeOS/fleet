// Daylight: the scene's light (sun angle and intensity, sky tint) as a pure function of the
// replay journal's clock. Scrubbing the journal (replay.seek(t), ../replay/replay.js) moves the
// light along one fixed 24 h curve; at LIVE the light follows the journal head; when the clock
// does not move nothing is emitted and no frame is invalidated, so at rest the world draws 0
// frames (decision 8: render on change, one journal).
//
// This module imports nothing and owns no clock of its own: every function takes the caller's
// clock reading. The sun is a stylized equinox arc (sunrise 06:00, sunset 18:00, noon elevation
// 60 degrees), not an ephemeris — the feed carries no latitude, longitude or timezone
// (../../src/feed/contract.js), so the piece invents none; utcOffsetMinutes is the caller's
// option. Clock input follows DONE WHEN 4 of its row rather than the house refuse-loudly idiom:
// a NaN, infinite or unparseable reading sanitizes to the epoch (hour 0, midnight UTC) and
// finite times wrap periodically over 24 h, so the output can never contain a NaN angle.
//
// createDaylightController is the journal-facing half: it extends replay from the outside
// (ReplayBuffer.seek/at/range keep their exact behaviour and errors). LIVE reads the journal
// head (range().to_at, else at(seq).at); seek(t) clamps into the journal's kept window the way
// the scrubber expects, emits the new light once, and invalidates an injected rest loop once.
// The host owns every timer and calls update() when the journal moves.
//
// createDaylightRig is the optional three.js applicator (injected THREE, the weather/terrain
// rig idiom): a DirectionalLight sun, a HemisphereLight ambient and one reused sky Color the
// host can assign as scene.background. Lights are plain objects, so tests drive it headless
// with no renderer and no GPU. Note the current scene pieces use unlit materials; until a host
// swaps materials for lit ones, skyColor is the visible half and the intensities are the
// numbers a lit material will read.

/** Milliseconds in one hour of stream time. */
export const HOUR_MS = 60 * 60 * 1000;
/** Milliseconds in one full day: the period of light(t). */
export const DAY_MS = 24 * HOUR_MS;
/** Noon sun elevation of the stylized arc (60 degrees). */
export const MAX_ELEVATION_RAD = Math.PI / 3;
/** Sun intensity at noon; every other reading scales down from it by dayFactor. */
export const PEAK_SUN_INTENSITY = 3;
/** Half-width of the twilight band around the horizon (12 degrees of elevation). */
export const TWILIGHT_BAND_RAD = Math.PI / 15;
/** Sun colour at the horizon (low orange) and at noon (warm white). */
export const SUN_COLOR_LOW = 0xff9540;
export const SUN_COLOR_HIGH = 0xfff2df;
/**
 * Sky tint keyframes by hour of day, symmetric about noon and closed at 24 (= 0), so the
 * piecewise-linear tint is continuous across midnight.
 */
export const SKY_KEYFRAMES = Object.freeze([
  { hour: 0, color: 0x0a0f24 },
  { hour: 5, color: 0x0a0f24 },
  { hour: 6, color: 0x3d4a7a },
  { hour: 7, color: 0xf2a65a },
  { hour: 9, color: 0xa8c8e8 },
  { hour: 12, color: 0x87bfe8 },
  { hour: 15, color: 0xa8c8e8 },
  { hour: 17, color: 0xf2a65a },
  { hour: 18, color: 0x3d4a7a },
  { hour: 19, color: 0x0a0f24 },
  { hour: 24, color: 0x0a0f24 },
].map((k) => Object.freeze(k)));

const TWO_PI = Math.PI * 2;
const clamp01 = (v) => Math.min(1, Math.max(0, v));

/** Wrap a finite hour count onto [0, 24). The inner modulo keeps -0 and exact days at 0. */
function wrap24(h) {
  return ((h % 24) + 24) % 24;
}

/** Wrap an angle onto [0, 2*pi). */
function wrap2pi(a) {
  return ((a % TWO_PI) + TWO_PI) % TWO_PI;
}

/**
 * Read a clock reading as epoch ms without ever refusing: a finite number is itself, a Date its
 * time, a string its parsed time, an {atMs} or {at} journal state (a replay snapshot or delta)
 * its label. Anything else — NaN, an infinity, junk, null — sanitizes to 0 (the epoch, midnight
 * UTC), per this piece's clamp rule.
 */
function sanitizeClockMs(t, depth = 0) {
  if (typeof t === 'number') return Number.isFinite(t) ? t : 0;
  if (t instanceof Date) {
    const ms = t.getTime();
    return Number.isFinite(ms) ? ms : 0;
  }
  if (typeof t === 'string') {
    const ms = Date.parse(t);
    return Number.isFinite(ms) ? ms : 0;
  }
  if (t && typeof t === 'object' && depth < 4) {
    // Depth-limited and guarded: a circular {at: self} or a throwing getter reads as junk,
    // never as a thrown error — the clamp rule is absolute for clock input.
    try {
      if ('atMs' in t) return sanitizeClockMs(t.atMs, depth + 1);
      if ('at' in t) return sanitizeClockMs(t.at, depth + 1);
    } catch {
      return 0;
    }
  }
  return 0;
}

/** Strict epoch-ms read for journal heads/bounds: NaN when the value names no time. */
function strictClockMs(t, depth = 0) {
  if (typeof t === 'number') return Number.isFinite(t) ? t : Number.NaN;
  if (t instanceof Date) return t.getTime();
  if (typeof t === 'string') return Date.parse(t);
  if (t && typeof t === 'object' && depth < 4) {
    try {
      if ('atMs' in t) return strictClockMs(t.atMs, depth + 1);
      if ('at' in t) return strictClockMs(t.at, depth + 1);
    } catch {
      return Number.NaN;
    }
  }
  return Number.NaN;
}

/** utcOffsetMinutes option read: a finite offset wrapped onto a day, anything else 0. */
function offsetMinutesOf(opts) {
  const m = opts?.utcOffsetMinutes;
  if (typeof m !== 'number' || !Number.isFinite(m)) return 0;
  return ((m % 1440) + 1440) % 1440;
}

/**
 * Hour of day in [0, 24) for a clock reading (epoch ms | Date | ISO string | {at} | {atMs}),
 * in UTC unless opts.utcOffsetMinutes shifts it. Junk input reads as hour 0.
 * @param {*} t the replay clock reading
 * @param {{utcOffsetMinutes?: number}} [opts]
 * @returns {number} hour in [0, 24)
 */
export function hourOfDay(t, opts) {
  return wrap24(sanitizeClockMs(t) / HOUR_MS + offsetMinutesOf(opts) / 60);
}

/** One RGB channel of a hex colour. */
function channel(hex, shift) {
  return (hex >> shift) & 0xff;
}

/** Linear interpolation between two hex colours, rounded per channel. */
function lerpHex(a, b, f) {
  const r = Math.round(channel(a, 16) + (channel(b, 16) - channel(a, 16)) * f);
  const g = Math.round(channel(a, 8) + (channel(b, 8) - channel(a, 8)) * f);
  const bl = Math.round(channel(a, 0) + (channel(b, 0) - channel(a, 0)) * f);
  return (r << 16) | (g << 8) | bl;
}

/** Sky tint at an hour in [0, 24): piecewise-linear over SKY_KEYFRAMES (the 24 knot closes it). */
function skyColorAt(hour) {
  for (let i = 0; i < SKY_KEYFRAMES.length - 1; i++) {
    const a = SKY_KEYFRAMES[i];
    const b = SKY_KEYFRAMES[i + 1];
    if (hour >= a.hour && hour <= b.hour) {
      const span = b.hour - a.hour;
      return span === 0 ? a.color : lerpHex(a.color, b.color, (hour - a.hour) / span);
    }
  }
  return SKY_KEYFRAMES[0].color;
}

/** Day phase name for an hour: night before dawn and after dusk, dawn/dusk shoulder hours. */
function phaseAt(hour) {
  if (hour >= 5 && hour < 7) return 'dawn';
  if (hour >= 7 && hour < 17) return 'day';
  if (hour >= 17 && hour < 19) return 'dusk';
  return 'night';
}

/**
 * The light for an hour of day (any finite real, wrapped onto [0, 24); NaN and junk read as
 * midnight). Pure and deterministic: same hour, same frozen light.
 *
 * Model: hour angle phi = pi*(h-12)/12; elevation (pi/3)*cos(phi) so the sun crosses the
 * horizon at 06:00/18:00 and peaks at 60 degrees at noon; compass azimuth pi+phi wrapped
 * (0=N, pi/2=E at sunrise, pi=S at noon, 3pi/2=W at sunset); direction toward the sun
 * (cos(eps)*sin(az), sin(eps), -cos(eps)*cos(az)) in a +x east / +z south world. Intensity
 * scales with how high the sun stands (0 at and below the horizon); ambient light never dies
 * (a 0.20 night floor plus a twilight bump at the horizon) so night is dark, not black.
 *
 * @param {*} h hour of day, or junk (reads as 0)
 * @param {{utcOffsetMinutes?: number}} [opts]
 * @returns {Readonly<object>} frozen light: hour, phase, elevationRad, azimuthRad,
 *   sunDirection {x,y,z} (unit, toward the sun), dayFactor, sunIntensity, ambientIntensity,
 *   sunColor, skyColor (hex ints), skyTint {r,g,b} (0..255 ints), isDay
 */
export function lightForHour(h, opts) {
  const hour = wrap24((typeof h === 'number' && Number.isFinite(h) ? h : 0) + offsetMinutesOf(opts) / 60);
  const phi = (Math.PI * (hour - 12)) / 12;
  // cos(±pi/2) is ~6e-17, not 0: snap elevations within float noise of the horizon to exactly
  // 0, so 06:00/18:00 read intensity 0 / isDay false instead of a microscopic positive sun.
  const rawElevation = MAX_ELEVATION_RAD * Math.cos(phi);
  const elevationRad = Math.abs(rawElevation) < 1e-12 ? 0 : rawElevation;
  const azimuthRad = wrap2pi(Math.PI + phi);
  const cosEl = Math.cos(elevationRad);
  const sunDirection = Object.freeze({
    x: cosEl * Math.sin(azimuthRad),
    y: Math.sin(elevationRad),
    z: -cosEl * Math.cos(azimuthRad),
  });
  const dayFactor = clamp01(Math.sin(elevationRad) / Math.sin(MAX_ELEVATION_RAD));
  const twilight = clamp01(1 - Math.abs(elevationRad) / TWILIGHT_BAND_RAD);
  const skyColor = skyColorAt(hour);
  return Object.freeze({
    hour,
    phase: phaseAt(hour),
    elevationRad,
    azimuthRad,
    sunDirection,
    dayFactor,
    sunIntensity: PEAK_SUN_INTENSITY * dayFactor,
    ambientIntensity: 0.2 + 0.4 * twilight + 0.25 * dayFactor,
    sunColor: lerpHex(SUN_COLOR_LOW, SUN_COLOR_HIGH, dayFactor),
    skyColor,
    skyTint: Object.freeze({
      r: channel(skyColor, 16),
      g: channel(skyColor, 8),
      b: channel(skyColor, 0),
    }),
    isDay: elevationRad > 0,
  });
}

/**
 * The light for a replay clock reading: epoch ms, a Date, an ISO string, or a journal state
 * ({at} snapshot/delta, {atMs}) — the same forms replay.seek(t) accepts, read without ever
 * throwing. Periodic over 24 h: light(t) deep-equals light(t + DAY_MS).
 * @param {*} t the clock reading; junk reads as midnight UTC
 * @param {{utcOffsetMinutes?: number}} [opts]
 * @returns {Readonly<object>} the frozen light from lightForHour
 */
export function light(t, opts) {
  return lightForHour(hourOfDay(t, opts));
}

/** Field-wise equality of two lights (same clock reading -> identical numbers, by determinism). */
function sameLight(a, b) {
  return a.hour === b.hour
    && a.elevationRad === b.elevationRad
    && a.azimuthRad === b.azimuthRad
    && a.dayFactor === b.dayFactor
    && a.sunIntensity === b.sunIntensity
    && a.ambientIntensity === b.ambientIntensity
    && a.sunColor === b.sunColor
    && a.skyColor === b.skyColor;
}

/**
 * The journal-facing controller: turns clock readings into emitted lights, one emit (and one
 * render-loop invalidation) per changed light, nothing at all while the clock is frozen.
 *
 * Sources, in precedence order for a LIVE update: an explicit seek/update time, else the
 * journal (a replay-shaped {range(), at(seq), seq}, kept window and all), else a clock
 * (a function returning a reading, or a fixed reading), else the last seeked time.
 * At LIVE the journal head is the clock (range().to_at, else at(seq).at); seek(t) clamps
 * into the journal's kept window — junk to its oldest edge, the future to its head — and
 * leaves LIVE unless it clamps onto the head, mirroring the scrubber's cursor.
 *
 * @param {object} [opts]
 * @param {*} [opts.journal] replay-shaped source of clock readings and the kept window
 * @param {(*|function(): *)} [opts.clock] fixed reading or a function returning one
 * @param {function(object): void} [opts.onLight] called once per changed light, before invalidate
 * @param {{invalidate: function(): *}} [opts.renderLoop] a rest loop invalidated once per change
 * @param {number} [opts.utcOffsetMinutes=0] day-phase shift; garbage sanitizes to 0
 */
export function createDaylightController(opts = {}) {
  const { utcOffsetMinutes = 0 } = opts ?? {};
  let { journal, clock, onLight, renderLoop } = opts ?? {};
  if (onLight !== undefined && typeof onLight !== 'function') throw new TypeError('onLight must be a function');
  if (renderLoop !== undefined && (typeof renderLoop?.invalidate !== 'function')) {
    throw new TypeError('renderLoop must have an invalidate() method');
  }
  const offset = { utcOffsetMinutes };

  let destroyed = false;
  let live = true;
  let scrubMs = 0; // last seeked (clamped, sanitized) clock reading
  let current = null; // last emitted light
  let frames = 0; // lights emitted (one frame of work each)
  let updates = 0; // update/seek/goLive calls that ran

  let edgeCacheKey = null; // `${from}|${to}|${seq}` the cached seekable edge belongs to
  let edgeCacheEdge = null;

  /** Does journal.seek(t) answer (not throw)? The predicate is monotonic in t for replay. */
  function seekable(tMs) {
    try {
      journal.seek(tMs);
      return true;
    } catch {
      return false;
    }
  }

  /**
   * Seekable window [edgeMs, toMs] of a replay-shaped journal, or null when it has no range().
   * range().from_at is the folded base, but replay.seek's edge is max(base, newest-windowMs) —
   * after eviction the seekable edge sits past from_at, so a journal with seek() probes for the
   * first seekable millisecond (binary search, cached per journal state) and clamps to that.
   * Journals without seek() clamp to their range() window as-is.
   */
  function journalBounds() {
    if (!journal || typeof journal !== 'object' || typeof journal.range !== 'function') return null;
    try {
      const r = journal.range();
      const from = strictClockMs(r?.from_at);
      const to = strictClockMs(r?.to_at);
      if (!Number.isFinite(from) || !Number.isFinite(to)) return null;
      const lo = Math.min(from, to);
      const hi = Math.max(from, to);
      if (typeof journal.seek !== 'function') return [lo, hi];
      const key = `${lo}|${hi}|${journal.seq}`;
      if (edgeCacheKey === key) return [edgeCacheEdge, hi];
      let edge = lo;
      if (!seekable(lo)) {
        if (seekable(hi)) {
          let bad = lo;
          let good = hi;
          while (good - bad > 1) {
            // At least a 1 ms step: for a fractional width in (1, 2) the plain floor step
            // is 0, so mid would equal bad and the search would never advance.
            const mid = bad + Math.max(1, Math.floor((good - bad) / 2));
            if (seekable(mid)) good = mid;
            else bad = mid;
          }
          edge = good;
        } else {
          edge = hi;
        }
      }
      edgeCacheKey = key;
      edgeCacheEdge = edge;
      return [edge, hi];
    } catch {
      return null;
    }
  }

  /** Call a host clock function without letting its throw break the clamp rule. NaN on throw. */
  function callClock(fn) {
    try {
      return strictClockMs(fn());
    } catch {
      return Number.NaN;
    }
  }

  /**
   * Journal head in epoch ms (range().to_at, else at(seq).at, else as a fixed reading:
   * number | Date | ISO | {at}/{atMs} | a function returning one), or NaN when unreadable.
   */
  function journalHeadMs() {
    if (typeof journal === 'function') return callClock(journal);
    if (!journal || typeof journal !== 'object') return strictClockMs(journal);
    const bounds = journalBounds();
    if (bounds) return bounds[1];
    try {
      if (typeof journal.at === 'function' && Number.isInteger(journal.seq)) {
        return strictClockMs(journal.at(journal.seq)?.at);
      }
    } catch {
      return Number.NaN;
    }
    return strictClockMs(journal);
  }

  /** LIVE head from journal, falling back to clock, or NaN when neither reads. */
  function liveHeadMs() {
    if (journal !== undefined && journal !== null) {
      const head = journalHeadMs();
      if (Number.isFinite(head)) return head;
    }
    if (clock !== undefined) {
      return typeof clock === 'function' ? callClock(clock) : strictClockMs(clock);
    }
    return Number.NaN;
  }

  /** Current source clock in epoch ms: LIVE follows the journal/clock, scrubbed uses scrubMs. */
  function sourceMs() {
    if (!live) return scrubMs;
    const head = liveHeadMs();
    return Number.isFinite(head) ? head : scrubMs;
  }

  function clamped(tMs) {
    const bounds = journalBounds();
    if (!bounds) {
      const head = liveHeadMs();
      return { ms: tMs, atHead: Number.isFinite(head) && tMs === head };
    }
    const ms = Math.min(bounds[1], Math.max(bounds[0], tMs));
    return { ms, atHead: ms >= bounds[1] };
  }

  function emit(tMs) {
    const next = light(tMs, offset);
    const changed = current === null || !sameLight(current, next);
    if (changed) {
      current = next;
      frames += 1;
      // The invalidation lands even when onLight throws: the light already changed, and a
      // later update() at the same clock would correctly report no change and never re-emit.
      try { if (onLight) onLight(next); } finally { if (renderLoop) renderLoop.invalidate(); }
    }
    return Object.freeze({ light: current, changed, frames: changed ? 1 : 0 });
  }

  /**
   * Re-read the source clock and emit if the light changed. With an explicit t this is a
   * seek (clamped into the journal window, LIVE left unless clamped onto the head).
   * @param {*} [t] optional clock reading to scrub to
   * @returns {Readonly<{light: object|null, changed: boolean, frames: number}>}
   */
  function update(...args) {
    if (destroyed) return Object.freeze({ light: current, changed: false, frames: 0 });
    updates += 1;
    // args.length (not t !== undefined) decides: seek(undefined) is a scrub to junk (clamped),
    // while update() with no argument re-reads the source.
    if (args.length > 0) {
      const c = clamped(sanitizeClockMs(args[0]));
      scrubMs = c.ms;
      live = c.atHead;
    }
    return emit(sourceMs());
  }

  /** Scrub to a clock reading (clamped to the journal's kept window); emits if changed. */
  function seek(t) {
    return update(t);
  }

  /** Follow the journal head again; emits if the head light differs from the scrubbed one. */
  function goLive() {
    if (destroyed) return Object.freeze({ light: current, changed: false, frames: 0 });
    live = true;
    return update();
  }

  return {
    get light() { return current; },
    get live() { return live; },
    get destroyed() { return destroyed; },
    get framesRendered() { return frames; },
    stats() { return { framesRendered: frames, updates, live }; },
    update,
    seek,
    goLive,
    /** Stop emitting and drop the journal/clock/callback/loop references. Idempotent. */
    destroy() {
      if (destroyed) return;
      destroyed = true;
      journal = null;
      clock = null;
      onLight = null;
      renderLoop = null;
    },
  };
}

/** Validate a light object for the rig: a programmer error here is refused, never clamped. */
function validateLight(l) {
  if (!l || typeof l !== 'object') throw new TypeError('light must be an object (see light(t))');
  const dir = l.sunDirection;
  const nums = [l.elevationRad, l.azimuthRad, l.dayFactor, l.sunIntensity, l.ambientIntensity,
    dir?.x, dir?.y, dir?.z];
  if (nums.some((v) => typeof v !== 'number' || !Number.isFinite(v))) {
    throw new TypeError('light fields must be finite numbers (see light(t))');
  }
  if (l.sunIntensity < 0 || l.ambientIntensity < 0) throw new TypeError('light intensities must be >= 0');
  for (const c of [l.sunColor, l.skyColor]) {
    if (!Number.isInteger(c) || c < 0 || c > 0xffffff) throw new TypeError('light colours must be hex ints 0..0xffffff');
  }
  return l;
}

/**
 * A three.js light rig for the daylight curve (injected THREE, validated up front like the
 * weather/terrain rigs). update(lightValue) points the sun along lightValue.sunDirection at
 * opts.distance, sets intensities and colours, hides a below-horizon sun free (intensity 0
 * and invisible, so night never wraps the light up from underground), and sets the reused
 * sky Color (assign rig.sky as scene.background). No renderer is created or called.
 *
 * @param {object} THREE the three namespace (or its lights/Color constructors)
 * @param {{distance?: number}} [opts] sun distance from the origin (default 100)
 */
export function createDaylightRig(THREE, opts = {}) {
  const { distance = 100 } = opts ?? {};
  if (!THREE || typeof THREE !== 'object') throw new TypeError('THREE namespace is required');
  for (const key of ['DirectionalLight', 'HemisphereLight', 'Color']) {
    if (typeof THREE[key] !== 'function') throw new TypeError(`THREE.${key} is required`);
  }
  if (typeof distance !== 'number' || !Number.isFinite(distance) || distance <= 0) {
    throw new RangeError(`distance must be a positive finite number (${distance})`);
  }
  const sun = new THREE.DirectionalLight(0xffffff, 0);
  const hemisphere = new THREE.HemisphereLight(0x87bfe8, 0x1a2030, 0);
  const sky = new THREE.Color(0x87bfe8);

  const rig = {
    sun,
    hemisphere,
    sky,
    distance,
    /** Apply one light(t) value to the rig. Returns the rig. */
    update(l) {
      validateLight(l);
      sun.position.set(
        l.sunDirection.x * distance,
        l.sunDirection.y * distance,
        l.sunDirection.z * distance,
      );
      sun.intensity = l.sunIntensity;
      sun.color.setHex(l.sunColor);
      sun.visible = l.sunIntensity > 0;
      hemisphere.intensity = l.ambientIntensity;
      hemisphere.color.setHex(l.skyColor);
      sky.setHex(l.skyColor);
      return rig;
    },
  };
  return Object.freeze(rig);
}
