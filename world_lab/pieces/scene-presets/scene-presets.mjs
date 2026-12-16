// Saved scene presets for the world (row SL-X W-world-g30, 2026-12-16): named, shareable
// bookmarks of a scene view as pure data — camera state (in the landed camera piece's grammar),
// visible layers, label budget view, and scrub position (borrowed from replay/scrubbar) — with
// save/apply/list/delete over an in-memory store and a serialisable form.
//
// A preset is data, not a view: applying one is a single camera/layer set, never an animation
// loop of this piece's own. Movement between poses stays the camera piece's job (its eased
// focus plans); applyPreset lands through that piece's paths in one step (planFocus with
// steps:1, a camera controller's focus+step, or applyToCamera on a three camera).
//
// Validation is strict and refuse-never-clamp. The camera piece clamps the states it builds and
// the labels piece clamps its budget cap, which is right for live steering — but a shared
// bookmark that silently changed meaning on load would lie about the view it names. So preset
// data outside its bounds (zoom/polar/azimuth, label budget, scrub position, unknown region or
// layer, unknown fields) is refused with the dotted field path named, and a refused save, load
// or apply changes nothing: validation always completes before any store entry or host adapter
// is touched.
//
// Pure logic only: no three.js, no DOM, no clock. Vocabularies are borrowed, never copied:
// region ids from the contract, camera limits/grammar from the camera piece, the label cap from
// the labels piece, layer ids naming the scene's mounted groups.
import { REGION_IDS } from '../../src/feed/contract.js';
import {
  DEFAULT_AZIMUTH,
  DEFAULT_LIMITS,
  DEFAULT_POLAR,
  applyToCamera,
  createCameraState,
  normalizeLimits,
  planFocus,
  poseForRegion,
} from '../camera/camera.mjs';
import { MAX_LABELS } from '../labels/labels.mjs';

/** The stored preset shape version. Data with any other version is refused, naming `version`. */
export const PRESET_VERSION = 1;

/** The store envelope format tag written by a store's serialize() and required by its load(). */
export const PRESET_FORMAT = 'scene-presets/1';

/**
 * The scene layers a preset toggles, in canonical order: the four groups the scene piece mounts
 * and a host shows/hides through their plain `visible` flag (pieces/scene/scene.mjs `groups`).
 */
export const LAYER_IDS = Object.freeze(['regions', 'units', 'fires', 'quests']);

const PRESET_KEYS = Object.freeze(['version', 'name', 'region', 'camera', 'layers', 'labels', 'scrub']);
const CAMERA_KEYS = Object.freeze(['target', 'azimuth', 'polar', 'radius']);
const TARGET_KEYS = Object.freeze(['x', 'y', 'z']);
const LABELS_KEYS = Object.freeze(['max']);
const SCRUB_KEYS = Object.freeze(['live', 'tMs']);
const VIEW_KEYS = Object.freeze(['region', 'camera', 'layers', 'labels', 'scrub']);
const REGION_VIEW_KEYS = Object.freeze(['azimuth', 'polar', 'layers', 'labels', 'scrub']);

// --- validation helpers (sibling idiom: TypeError for type/shape, RangeError for range) ----------

function finiteNumber(value, name) {
  if (typeof value !== 'number' || !Number.isFinite(value)) {
    throw new TypeError(`${name} must be a finite number`);
  }
  // -0 serialises to 0 in JSON, so a stored -0 would not round-trip under Object.is; normalise.
  return value === 0 ? 0 : value;
}

function isPlainObject(v) {
  return v !== null && typeof v === 'object' && !Array.isArray(v);
}

/** Refuse any key of `obj` outside `allowed`, naming the full dotted path of the offender. */
function refuseUnknownKeys(obj, allowed, path) {
  for (const k of Object.keys(obj)) {
    if (!allowed.includes(k)) throw new TypeError(`${path ? `${path}.` : ''}${k}: unknown field`);
  }
}

/** Validate a configured id list (regions/layers options), defaulting to the borrowed vocabulary. */
function idList(value, name, fallback) {
  if (value === undefined) return Object.freeze([...fallback]);
  if (!Array.isArray(value)) throw new TypeError(`${name} must be an array of strings`);
  if (value.length === 0) throw new RangeError(`${name} must name at least one id`);
  const seen = new Set();
  value.forEach((v, i) => {
    if (typeof v !== 'string' || v === '') throw new TypeError(`${name}[${i}] must be a non-empty string`);
    if (seen.has(v)) throw new RangeError(`${name} duplicates id ${JSON.stringify(v)}`);
    seen.add(v);
  });
  return Object.freeze([...value]);
}

/**
 * Resolve the validation options {limits, regions, layers, scrubBounds} shared by every entry
 * point: camera-piece limits (default DEFAULT_LIMITS), contract region ids, scene layer ids,
 * and optional scrub bounds {minMs, maxMs} a timed scrub position must fall inside.
 */
function resolveConfig(options) {
  const opts = options ?? {};
  if (!isPlainObject(opts)) throw new TypeError('options must be an object {limits, regions, layers, scrubBounds}');
  refuseUnknownKeys(opts, ['limits', 'regions', 'layers', 'scrubBounds'], 'options');
  const limits = normalizeLimits(opts.limits);
  const regions = idList(opts.regions, 'regions', REGION_IDS);
  const layers = idList(opts.layers, 'layers', LAYER_IDS);
  let scrubBounds = null;
  if (opts.scrubBounds !== undefined && opts.scrubBounds !== null) {
    const b = opts.scrubBounds;
    if (!isPlainObject(b)) throw new TypeError('scrubBounds must be an object {minMs, maxMs}');
    refuseUnknownKeys(b, ['minMs', 'maxMs'], 'scrubBounds');
    const minMs = finiteNumber(b.minMs, 'scrubBounds.minMs');
    const maxMs = finiteNumber(b.maxMs, 'scrubBounds.maxMs');
    if (minMs > maxMs) throw new RangeError('scrubBounds.minMs must be <= scrubBounds.maxMs');
    scrubBounds = Object.freeze({ minMs, maxMs });
  }
  return {
    limits,
    regions,
    regionSet: new Set(regions),
    layers,
    layerSet: new Set(layers),
    scrubBounds,
  };
}

/** The options object a resolved config hands back to parsePreset-shaped entry points. */
function configOptions(cfg) {
  return { limits: cfg.limits, regions: [...cfg.regions], layers: [...cfg.layers], scrubBounds: cfg.scrubBounds };
}

function parseName(name) {
  if (typeof name !== 'string') throw new TypeError('name must be a string');
  if (name.trim() === '') throw new RangeError('name must be a non-empty name');
  return name;
}

function nameKey(name) {
  if (typeof name !== 'string') throw new TypeError('name must be a string');
  return name;
}

function parseRegion(region, cfg) {
  if (region === null) return null;
  if (typeof region !== 'string') throw new TypeError('region must be a region id string or null');
  if (!cfg.regionSet.has(region)) {
    throw new RangeError(`region: unknown region ${JSON.stringify(region)} (known: ${cfg.regions.join(', ')})`);
  }
  return region;
}

function parseCamera(camera, cfg) {
  if (!isPlainObject(camera)) throw new TypeError('camera must be an object {target, azimuth, polar, radius}');
  refuseUnknownKeys(camera, CAMERA_KEYS, 'camera');
  if (!isPlainObject(camera.target)) throw new TypeError('camera.target must be an {x, y, z} point');
  refuseUnknownKeys(camera.target, TARGET_KEYS, 'camera.target');
  const target = {
    x: finiteNumber(camera.target.x, 'camera.target.x'),
    y: finiteNumber(camera.target.y, 'camera.target.y'),
    z: finiteNumber(camera.target.z, 'camera.target.z'),
  };
  const azimuth = finiteNumber(camera.azimuth, 'camera.azimuth');
  // The camera piece wraps azimuth into [-pi, pi) when it builds a state, so a saved state is
  // always in range; out-of-range data is refused rather than silently re-wrapped.
  if (azimuth < -Math.PI || azimuth >= Math.PI) {
    throw new RangeError(`camera.azimuth must be in [-pi, pi), got ${azimuth}`);
  }
  const polar = finiteNumber(camera.polar, 'camera.polar');
  if (polar < cfg.limits.minPolar || polar > cfg.limits.maxPolar) {
    throw new RangeError(`camera.polar must be between ${cfg.limits.minPolar} and ${cfg.limits.maxPolar}, got ${polar}`);
  }
  const radius = finiteNumber(camera.radius, 'camera.radius');
  if (radius < cfg.limits.minRadius || radius > cfg.limits.maxRadius) {
    throw new RangeError(
      `camera.radius must be between ${cfg.limits.minRadius} and ${cfg.limits.maxRadius} (zoom bounds), got ${radius}`,
    );
  }
  const b = cfg.limits.bounds;
  if (b) {
    if (target.x < b.minX || target.x > b.maxX) {
      throw new RangeError(`camera.target.x must be within bounds [${b.minX}, ${b.maxX}], got ${target.x}`);
    }
    if (target.z < b.minZ || target.z > b.maxZ) {
      throw new RangeError(`camera.target.z must be within bounds [${b.minZ}, ${b.maxZ}], got ${target.z}`);
    }
  }
  return { target, azimuth, polar, radius };
}

function parseLayers(layers, cfg) {
  if (!isPlainObject(layers)) throw new TypeError('layers must be an object keyed by layer id');
  for (const k of Object.keys(layers)) {
    if (!cfg.layerSet.has(k)) {
      throw new RangeError(`layers.${k}: unknown layer ${JSON.stringify(k)} (known: ${cfg.layers.join(', ')})`);
    }
  }
  const out = {};
  for (const id of cfg.layers) {
    if (!Object.hasOwn(layers, id)) throw new TypeError(`layers.${id}: missing layer visibility`);
    if (typeof layers[id] !== 'boolean') throw new TypeError(`layers.${id} must be a boolean`);
    out[id] = layers[id];
  }
  return out;
}

function parseLabels(labels) {
  if (!isPlainObject(labels)) throw new TypeError('labels must be an object {max}');
  refuseUnknownKeys(labels, LABELS_KEYS, 'labels');
  const max = labels.max;
  if (typeof max !== 'number' || !Number.isFinite(max)) throw new TypeError('labels.max must be a finite number');
  if (!Number.isInteger(max)) throw new TypeError('labels.max must be an integer');
  if (max < 0 || max > MAX_LABELS) throw new RangeError(`labels.max must be between 0 and ${MAX_LABELS}, got ${max}`);
  return { max: max === 0 ? 0 : max };
}

function parseScrub(scrub, cfg) {
  if (scrub === null) return null;
  if (!isPlainObject(scrub)) throw new TypeError('scrub must be null or an object {live, tMs}');
  refuseUnknownKeys(scrub, SCRUB_KEYS, 'scrub');
  if (typeof scrub.live !== 'boolean') throw new TypeError('scrub.live must be a boolean');
  if (!Object.hasOwn(scrub, 'tMs')) throw new TypeError('scrub.tMs is required');
  if (scrub.live) {
    if (scrub.tMs !== null) throw new RangeError('scrub.tMs must be null when scrub.live is true');
    return { live: true, tMs: null };
  }
  const tMs = scrub.tMs;
  if (typeof tMs !== 'number' || !Number.isFinite(tMs)) throw new TypeError('scrub.tMs must be a finite number');
  if (!Number.isInteger(tMs)) throw new TypeError('scrub.tMs must be an integer (epoch ms)');
  if (tMs < 0) throw new RangeError(`scrub.tMs must be >= 0, got ${tMs}`);
  if (cfg.scrubBounds && (tMs < cfg.scrubBounds.minMs || tMs > cfg.scrubBounds.maxMs)) {
    throw new RangeError(`scrub.tMs ${tMs} is outside scrubBounds [${cfg.scrubBounds.minMs}, ${cfg.scrubBounds.maxMs}]`);
  }
  return { live: false, tMs: tMs === 0 ? 0 : tMs };
}

function freezePreset(p) {
  Object.freeze(p.camera.target);
  Object.freeze(p.camera);
  Object.freeze(p.layers);
  Object.freeze(p.labels);
  if (p.scrub) Object.freeze(p.scrub);
  return Object.freeze(p);
}

/**
 * Validate complete stored preset data and return a frozen deep copy in canonical key order.
 * This is the deserialise-side gate: anything loaded from JSON (or handed to a store) goes
 * through here. Every refusal names the dotted field path; nothing is clamped or defaulted.
 * @param {object} data `{version, name, region, camera, layers, labels, scrub}`
 * @param {object} [options] `{limits, regions, layers, scrubBounds}` (see resolveConfig)
 * @returns {object} the validated frozen preset
 */
export function parsePreset(data, options) {
  const cfg = resolveConfig(options);
  if (!isPlainObject(data)) throw new TypeError('preset must be an object');
  refuseUnknownKeys(data, PRESET_KEYS, '');
  if (data.version !== PRESET_VERSION) {
    throw new RangeError(`version must be ${PRESET_VERSION}, got ${JSON.stringify(data.version)}`);
  }
  return freezePreset({
    version: PRESET_VERSION,
    name: parseName(data.name),
    region: parseRegion(data.region, cfg),
    camera: parseCamera(data.camera, cfg),
    layers: parseLayers(data.layers, cfg),
    labels: parseLabels(data.labels),
    scrub: parseScrub(data.scrub, cfg),
  });
}

/**
 * Build a stored preset from a live view `{camera, region?, layers?, labels?, scrub?}`.
 * Defaults: region null, every layer visible, labels {max: MAX_LABELS}, scrub null. The result
 * is validated by parsePreset, so a camera outside the configured limits is refused here —
 * save states the camera piece already clamped, never a raw pose it would have to move.
 * @param {string} name the preset's store key
 * @param {object} view the live view to bookmark; `camera` is required
 * @param {object} [options] validation options
 * @returns {object} the validated frozen preset
 */
export function createPreset(name, view, options) {
  const cfg = resolveConfig(options);
  if (!isPlainObject(view)) throw new TypeError('view must be an object {camera, region?, layers?, labels?, scrub?}');
  refuseUnknownKeys(view, VIEW_KEYS, '');
  if (view.camera === undefined) throw new TypeError('camera is required');
  const allVisible = {};
  for (const id of cfg.layers) allVisible[id] = true;
  return parsePreset({
    version: PRESET_VERSION,
    name,
    region: view.region === undefined ? null : view.region,
    camera: view.camera,
    layers: view.layers === undefined ? allVisible : view.layers,
    labels: view.labels === undefined ? { max: MAX_LABELS } : view.labels,
    scrub: view.scrub === undefined ? null : view.scrub,
  }, configOptions(cfg));
}

/**
 * Build a preset focused on a region: the camera is the camera piece's poseForRegion pose over
 * `rects` (a layout-rect collection: array, Map or object), with `view.azimuth`/`view.polar`
 * (defaults the camera piece's 0 / 0.65) and the usual createPreset defaults for layers, labels
 * and scrub. The pose is validated strict like any preset data — a fitted radius outside the
 * configured zoom bounds is refused naming camera.radius, not clamped.
 * @param {string} name the preset's store key
 * @param {string} regionId a configured region id, recorded as the preset's region
 * @param {object|Map|Array} rects layout rects to resolve the region through
 * @param {object} [view] `{azimuth?, polar?, layers?, labels?, scrub?}`
 * @param {object} [options] validation options
 * @returns {object} the validated frozen preset
 */
export function createPresetForRegion(name, regionId, rects, view = {}, options) {
  const cfg = resolveConfig(options);
  if (typeof regionId !== 'string') throw new TypeError('region must be a region id string');
  if (!cfg.regionSet.has(regionId)) {
    throw new RangeError(`region: unknown region ${JSON.stringify(regionId)} (known: ${cfg.regions.join(', ')})`);
  }
  const v = view ?? {};
  if (!isPlainObject(v)) throw new TypeError('view must be an object {azimuth?, polar?, layers?, labels?, scrub?}');
  refuseUnknownKeys(v, REGION_VIEW_KEYS, '');
  const pose = poseForRegion(regionId, { regions: rects });
  return createPreset(name, {
    region: regionId,
    camera: {
      target: pose.target,
      azimuth: v.azimuth === undefined ? DEFAULT_AZIMUTH : v.azimuth,
      polar: v.polar === undefined ? DEFAULT_POLAR : v.polar,
      radius: pose.radius,
    },
    layers: v.layers,
    labels: v.labels,
    scrub: v.scrub,
  }, configOptions(cfg));
}

/**
 * The canonical JSON form of a preset: the validated preset, stringified. Key order is the
 * canonical order parsePreset builds, so equal presets serialise byte-identically.
 * @param {object} preset complete stored preset data
 * @param {object} [options] validation options
 * @returns {string} JSON text
 */
export function serializePreset(preset, options) {
  return JSON.stringify(parsePreset(preset, options));
}

/**
 * A validated frozen preset from a JSON string or a plain object (copied, never aliased).
 * Unparseable JSON is a TypeError naming `preset`; invalid data is refused by parsePreset.
 * @param {string|object} input JSON text or preset data
 * @param {object} [options] validation options
 * @returns {object} the validated frozen preset
 */
export function deserializePreset(input, options) {
  if (typeof input === 'string') {
    let parsed;
    try {
      parsed = JSON.parse(input);
    } catch (err) {
      throw new TypeError(`preset: invalid JSON (${err.message})`);
    }
    return parsePreset(parsed, options);
  }
  return parsePreset(input, options);
}

// --- apply ----------------------------------------------------------------------------------------

function cameraStatesEqual(a, b) {
  return a && b && a.target && b.target
    && a.target.x === b.target.x && a.target.y === b.target.y && a.target.z === b.target.z
    && a.azimuth === b.azimuth && a.polar === b.polar && a.radius === b.radius;
}

/** True when two normalized limit records differ in any field a clamp could act on. */
function limitsDiffer(a, b) {
  if (a.minRadius !== b.minRadius || a.maxRadius !== b.maxRadius
    || a.minPolar !== b.minPolar || a.maxPolar !== b.maxPolar) return true;
  if (a.bounds === null || b.bounds === null) return a.bounds !== b.bounds;
  return a.bounds.minX !== b.bounds.minX || a.bounds.maxX !== b.bounds.maxX
    || a.bounds.minZ !== b.bounds.minZ || a.bounds.maxZ !== b.bounds.maxZ;
}

/** The first dotted camera field on which an actual pose differs from the expected preset pose. */
function firstDiffField(actual, expected) {
  if (!actual.target || !expected.target) return 'target';
  for (const k of ['x', 'y', 'z']) if (actual.target[k] !== expected.target[k]) return `target.${k}`;
  for (const k of ['azimuth', 'polar', 'radius']) if (actual[k] !== expected[k]) return k;
  return 'target';
}

function isCameraStateLike(v) {
  return isPlainObject(v) && isPlainObject(v.target)
    && 'azimuth' in v && 'polar' in v && 'radius' in v;
}

/** Bounds a scrub adapter can report ({minMs, maxMs}), from bounds()/state()/range(), or null. */
function scrubBoundsOf(adapter) {
  const check = (b, where) => {
    if (!isPlainObject(b) || typeof b.minMs !== 'number' || !Number.isFinite(b.minMs)
      || typeof b.maxMs !== 'number' || !Number.isFinite(b.maxMs) || b.minMs > b.maxMs) {
      throw new TypeError(`scrub.${where} must give finite bounds {minMs, maxMs}`);
    }
    return { minMs: b.minMs, maxMs: b.maxMs };
  };
  if (typeof adapter.bounds === 'function') return check(adapter.bounds(), 'bounds()');
  if (typeof adapter.state === 'function') {
    const s = adapter.state();
    if (isPlainObject(s) && 'minMs' in s && 'maxMs' in s) return check(s, 'state()');
  }
  if (typeof adapter.range === 'function') {
    const r = adapter.range();
    const minMs = r ? Date.parse(r.from_at) : Number.NaN;
    const maxMs = r ? Date.parse(r.to_at) : Number.NaN;
    if (!Number.isFinite(minMs) || !Number.isFinite(maxMs) || minMs > maxMs) {
      throw new TypeError('scrub.range() must give parseable from_at/to_at bounds');
    }
    return { minMs, maxMs };
  }
  return null;
}

/**
 * Resolve a preset against a host environment and apply it in one camera/layer set.
 *
 * The preset is fully validated first, then every supplied adapter is shape-checked, then —
 * only then — anything moves, so a refused preset or a malformed adapter changes nothing.
 * `env` may be omitted/null (pure resolve: the camera is built with the camera piece's
 * createCameraState), a bare camera state (treated as `{currentState}`, landed through
 * planFocus with steps:1), or an object carrying duck-typed adapters:
 * `{currentState?, cameraController?, camera?, groups?, scrub?, setLabelBudget?, invalidate?}`.
 * A cameraController must expose its landed `.state` and accept `focus(pose, {steps, limits})`
 * like the camera piece's controller; it is driven focus+one step under the apply limits, and
 * a controller whose own limits differ is refused before it moves. A three camera is posed via
 * applyToCamera; groups (object or Map keyed by layer id) have `visible` set per layer; a scrub
 * model is seeked (goLive for a live preset, or a seek to its newest bound); setLabelBudget(max)
 * fires when supplied. Adapters apply in a fixed order — scrub first (its bounds are re-read
 * and its landing verified before anything else moves), then camera, groups, label budget, and
 * a final invalidate() when at least one adapter was applied. Other env keys are ignored, so a
 * host may pass a larger handle carrying these adapters. Errors an adapter itself throws
 * mid-apply propagate — preset validation, not host rollback, is the atomicity promised.
 *
 * @param {object} presetData complete stored preset data
 * @param {object} [env] host adapters as described above
 * @param {object} [options] validation options
 * @returns {object} the resolved frozen view {name, region, camera, layers, labels, scrub};
 *   `camera` is a new frozen camera state exactly on the preset pose
 */
export function applyPreset(presetData, env, options) {
  const cfg = resolveConfig(options);
  const preset = parsePreset(presetData, configOptions(cfg));

  let host;
  if (env === undefined || env === null) host = {};
  else if (typeof env !== 'object' && typeof env !== 'function') throw new TypeError('env must be an object of host adapters');
  else if (isCameraStateLike(env)) {
    const adapterKeys = ['currentState', 'cameraController', 'camera', 'groups', 'scrub', 'setLabelBudget', 'invalidate'];
    if (adapterKeys.some((k) => k in env)) {
      throw new TypeError('env: a bare camera state cannot also carry host adapters; pass {currentState, ...adapters} instead');
    }
    host = { currentState: env };
  } else host = env;

  // --- validate every adapter before the first side effect -------------------------------------
  const controller = host.cameraController ?? null;
  if (controller !== null && (typeof controller !== 'object' && typeof controller !== 'function')) {
    throw new TypeError('cameraController must be an object with focus() and step()');
  }
  if (controller && (typeof controller.focus !== 'function' || typeof controller.step !== 'function')) {
    throw new TypeError('cameraController must have focus() and step() methods');
  }
  if (controller) {
    // The landed pose must be readable back (the camera piece controller exposes .state), and
    // the controller must operate under the same limits this apply validated against: the
    // camera piece clamps focus goals to a controller's own limits, which would silently move
    // the landing — so mismatched limits are refused here, before anything moves.
    if (!('state' in controller)) {
      throw new TypeError('cameraController must expose its landed state as .state (as the camera piece controller does)');
    }
    if ('limits' in controller && controller.limits !== undefined) {
      let controllerLimits;
      try {
        controllerLimits = normalizeLimits(controller.limits);
      } catch (err) {
        throw new TypeError(`cameraController.limits: ${err.message}`);
      }
      if (limitsDiffer(controllerLimits, cfg.limits)) {
        throw new RangeError(
          'cameraController.limits: controller limits differ from the apply limits; refusing to land through a clamped goal',
        );
      }
    }
  }

  const camera = host.camera ?? null;
  if (camera !== null) {
    const ok = camera && typeof camera === 'object'
      && camera.position && typeof camera.position.set === 'function'
      && typeof camera.lookAt === 'function' && typeof camera.updateMatrixWorld === 'function';
    if (!ok) throw new TypeError('camera must have position.set, lookAt and updateMatrixWorld');
    if (Object.isFrozen(camera)) throw new TypeError('camera: frozen camera adapter cannot be posed');
    if (camera.position && Object.isFrozen(camera.position)) {
      throw new TypeError('camera.position: frozen camera position cannot be set');
    }
  }

  let groupMap = null;
  if (host.groups !== undefined && host.groups !== null) {
    if (host.groups instanceof Map) groupMap = host.groups;
    else if (isPlainObject(host.groups)) groupMap = new Map(Object.entries(host.groups));
    else throw new TypeError('groups must be an object or a Map keyed by layer id');
    for (const id of cfg.layers) {
      const g = groupMap.get(id);
      if (g === undefined) throw new RangeError(`layers.${id}: no group for layer ${JSON.stringify(id)} in env.groups`);
      if (!g || typeof g !== 'object') throw new TypeError(`layers.${id}: group must be an object with a visible flag`);
      if (typeof g.visible !== 'boolean') throw new TypeError(`layers.${id}: group.visible must be a boolean`);
      if (Object.isFrozen(g)) throw new TypeError(`layers.${id}: group is frozen, cannot set visible`);
      // A getter-only or non-writable visible would throw at assignment time, mid-apply.
      let desc;
      let obj = g;
      while (obj && !desc) {
        desc = Object.getOwnPropertyDescriptor(obj, 'visible');
        obj = Object.getPrototypeOf(obj);
      }
      const writable = desc && ('value' in desc ? desc.writable : typeof desc.set === 'function');
      if (desc && !writable) throw new TypeError(`layers.${id}: group.visible is not writable`);
    }
  }

  const scrubAdapter = host.scrub ?? null;
  let scrubAction = null;
  let scrubBounds = null;
  if (preset.scrub && scrubAdapter !== null) {
    if (typeof scrubAdapter !== 'object' && typeof scrubAdapter !== 'function') {
      throw new TypeError('scrub adapter must be an object with seekTime()/goLive()');
    }
    scrubBounds = scrubBoundsOf(scrubAdapter);
    const seek = typeof scrubAdapter.seekTime === 'function' ? 'seekTime'
      : typeof scrubAdapter.seek === 'function' ? 'seek' : null;
    if (preset.scrub.live) {
      if (typeof scrubAdapter.goLive === 'function') scrubAction = 'goLive';
      else if (seek && scrubBounds) scrubAction = seek;
      else throw new TypeError('scrub.live: scrub adapter needs goLive() (or a seek with readable bounds)');
    } else {
      if (!seek) throw new TypeError('scrub.tMs: scrub adapter needs seekTime(tMs)');
      scrubAction = seek;
      if (scrubBounds && (preset.scrub.tMs < scrubBounds.minMs || preset.scrub.tMs > scrubBounds.maxMs)) {
        throw new RangeError(
          `scrub.tMs ${preset.scrub.tMs} is outside the scrub bounds [${scrubBounds.minMs}, ${scrubBounds.maxMs}]`,
        );
      }
    }
  }

  const setLabelBudget = host.setLabelBudget ?? null;
  if (setLabelBudget !== null && typeof setLabelBudget !== 'function') {
    throw new TypeError('setLabelBudget must be a function');
  }
  const invalidate = host.invalidate ?? null;
  if (invalidate !== null && typeof invalidate !== 'function') {
    throw new TypeError('invalidate must be a function');
  }

  // --- resolve the camera through the camera piece, still before any side effect ---------------
  const fromState = host.currentState ?? (controller ? controller.state : undefined) ?? null;
  const resolvedCamera = fromState !== null
    ? planFocus(fromState, preset.camera, { steps: 1, limits: cfg.limits }).at(1)
    : createCameraState({
      target: preset.camera.target,
      azimuth: preset.camera.azimuth,
      polar: preset.camera.polar,
      radius: preset.camera.radius,
      limits: cfg.limits,
    });

  const resolved = Object.freeze({
    name: preset.name,
    region: preset.region,
    camera: resolvedCamera,
    layers: Object.freeze({ ...preset.layers }),
    labels: Object.freeze({ ...preset.labels }),
    scrub: preset.scrub ? Object.freeze({ ...preset.scrub }) : null,
  });

  // --- apply: one set, adapters in a fixed order. Scrub goes first: its bounds can slide
  // (a replay window, a scrubber setTimes) and its seek can throw on a model with nothing
  // kept, so it is re-read, re-checked and verified before the camera or groups move. -------
  let appliedAny = false;
  if (scrubAdapter && preset.scrub) {
    scrubBounds = scrubBoundsOf(scrubAdapter);
    if (!preset.scrub.live && scrubBounds && (preset.scrub.tMs < scrubBounds.minMs || preset.scrub.tMs > scrubBounds.maxMs)) {
      throw new RangeError(
        `scrub.tMs ${preset.scrub.tMs} is outside the scrub bounds [${scrubBounds.minMs}, ${scrubBounds.maxMs}]`,
      );
    }
    if (scrubAction === 'goLive') scrubAdapter.goLive();
    else if (scrubAction === 'seekTime' || scrubAction === 'seek') {
      if (preset.scrub.live && !scrubBounds) {
        throw new TypeError('scrub.live: scrub adapter needs goLive() (or a seek with readable bounds)');
      }
      scrubAdapter[scrubAction](preset.scrub.live ? scrubBounds.maxMs : preset.scrub.tMs);
    }
    if (typeof scrubAdapter.state === 'function') {
      const st = scrubAdapter.state();
      if (preset.scrub.live) {
        if (st && typeof st.live === 'boolean' && st.live !== true) {
          throw new Error('scrub.live: scrub did not land live on the newest kept time');
        }
      } else if (st && typeof st.tMs === 'number' && st.tMs !== preset.scrub.tMs) {
        throw new Error(`scrub.tMs: scrub landed on ${st.tMs}, not the preset ${preset.scrub.tMs}`);
      }
    }
    appliedAny = true;
  }
  if (controller) {
    controller.focus(preset.camera, { steps: 1, limits: cfg.limits });
    const landed = controller.step();
    const actual = controller.state ?? landed;
    if (!actual) {
      throw new Error('cameraController: step() landed nowhere verifiable (no .state and no returned pose)');
    }
    if (!cameraStatesEqual(actual, preset.camera)) {
      throw new Error(`camera.${firstDiffField(actual, preset.camera)}: controller landed off the preset pose`);
    }
    appliedAny = true;
  }
  if (camera) {
    applyToCamera(resolvedCamera, camera);
    appliedAny = true;
  }
  if (groupMap) {
    for (const id of cfg.layers) groupMap.get(id).visible = preset.layers[id];
    appliedAny = true;
  }
  if (setLabelBudget) {
    setLabelBudget(preset.labels.max);
    appliedAny = true;
  }
  if (invalidate && appliedAny) invalidate();

  return resolved;
}

// --- the in-memory store ---------------------------------------------------------------------------

/**
 * An in-memory preset store keyed by name. Duplicate-name saves overwrite atomically: the
 * incoming preset is fully validated before the stored entry is touched, so a refused save
 * leaves the previous preset intact. Listing is sorted by name (code-unit order).
 * @param {object} [options] validation options the store holds its presets under by default;
 *   a store.apply call's own options merge over these for that one apply
 * @returns {object} {save, saveView, get, has, delete, list, apply, serialize, load, size}
 */
export function createPresetStore(options) {
  const cfg = resolveConfig(options);
  const storeOptions = configOptions(cfg);
  const byName = new Map();

  const store = {
    /**
     * Validate and store a complete preset (see parsePreset). A duplicate name overwrites the
     * stored entry atomically, after validation. Returns the stored frozen preset.
     * @param {object} presetData complete stored preset data
     */
    save(presetData) {
      const parsed = parsePreset(presetData, storeOptions);
      byName.set(parsed.name, parsed);
      return parsed;
    },

    /** Build a preset from a live view (createPreset) and store it. Returns the stored preset. */
    saveView(name, view) {
      return store.save(createPreset(name, view, storeOptions));
    },

    /** The stored frozen preset under `name`, or undefined when there is none. */
    get(name) {
      return byName.get(nameKey(name));
    },

    /** True iff a preset is stored under `name`. */
    has(name) {
      return byName.has(nameKey(name));
    },

    /** Remove exactly the preset under `name`; true iff one was there. */
    delete(name) {
      return byName.delete(nameKey(name));
    },

    /** Stored preset names, sorted ascending (code-unit order, locale-independent). */
    list() {
      return [...byName.keys()].sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
    },

    /**
     * Apply the preset stored under `name` (see applyPreset). `applyOptions` merge over the
     * store's options for this one apply (they can re-target validation, never rewrite the
     * stored preset). An unknown name is a RangeError naming `name` and nothing is applied.
     */
    apply(name, env, applyOptions) {
      const key = nameKey(name);
      const preset = byName.get(key);
      if (!preset) throw new RangeError(`name: unknown preset ${JSON.stringify(key)}`);
      return applyPreset(preset, env, { ...storeOptions, ...(applyOptions ?? {}) });
    },

    /** The whole store as `{"format":"scene-presets/1","presets":[...]}` in list() order. */
    serialize() {
      return JSON.stringify({ format: PRESET_FORMAT, presets: store.list().map((n) => byName.get(n)) });
    },

    /**
     * Replace the whole store from a serialize() envelope (string or object), atomically:
     * every preset is validated and duplicate names refused before anything is swapped, so a
     * refused load leaves the current contents intact. Returns list().
     */
    load(input) {
      let data = input;
      if (typeof input === 'string') {
        try {
          data = JSON.parse(input);
        } catch (err) {
          throw new TypeError(`presets: invalid JSON (${err.message})`);
        }
      }
      if (!isPlainObject(data)) throw new TypeError('presets: store envelope must be an object {format, presets}');
      refuseUnknownKeys(data, ['format', 'presets'], 'presets');
      if (data.format !== PRESET_FORMAT) {
        throw new RangeError(`format: expected ${JSON.stringify(PRESET_FORMAT)}, got ${JSON.stringify(data.format)}`);
      }
      if (!Array.isArray(data.presets)) throw new TypeError('presets must be an array');
      const parsed = data.presets.map((p) => parsePreset(p, storeOptions));
      const seen = new Set();
      for (const p of parsed) {
        if (seen.has(p.name)) throw new RangeError(`name: duplicate preset ${JSON.stringify(p.name)} in load envelope`);
        seen.add(p.name);
      }
      byName.clear();
      for (const p of parsed) byName.set(p.name, p);
      return store.list();
    },

    /** Number of stored presets. */
    get size() {
      return byName.size;
    },
  };
  return store;
}
