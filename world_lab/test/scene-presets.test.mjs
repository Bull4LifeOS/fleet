import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import {
  LAYER_IDS,
  PRESET_FORMAT,
  PRESET_VERSION,
  applyPreset,
  createPreset,
  createPresetForRegion,
  createPresetStore,
  deserializePreset,
  parsePreset,
  serializePreset,
} from '../pieces/scene-presets/scene-presets.mjs';
import {
  applyToCamera,
  cameraPosition,
  createCameraController,
  createCameraState,
} from '../pieces/camera/camera.mjs';
import { layout } from '../pieces/layout/layout.mjs';
import { createScrubModel } from '../pieces/scrubbar/scrubbar.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const clone = (v) => JSON.parse(JSON.stringify(v));

function validView() {
  return {
    region: 'R3',
    camera: { target: { x: 12.5, y: 0, z: -40.25 }, azimuth: 0.75, polar: 0.9, radius: 250 },
    layers: { regions: true, units: true, fires: false, quests: true },
    labels: { max: 17 },
    scrub: { live: false, tMs: 1765831234567 },
  };
}

function validPreset(name = 'alpha') {
  return createPreset(name, validView());
}

// Assert a throw of the given class whose message names the field path.
function throwsField(fn, ErrClass, fieldRe) {
  assert.throws(fn, (e) => e instanceof ErrClass && fieldRe.test(e.message), `expected ${ErrClass.name} naming ${fieldRe}`);
}

test('createPreset defaults region, layers, labels and scrub, and freezes deep', () => {
  const p = createPreset('bare', { camera: validView().camera });
  assert.equal(p.version, PRESET_VERSION);
  assert.equal(p.region, null);
  assert.deepEqual(p.layers, { regions: true, units: true, fires: true, quests: true });
  assert.deepEqual(p.labels, { max: 40 });
  assert.equal(p.scrub, null);
  assert.ok(Object.isFrozen(p) && Object.isFrozen(p.camera) && Object.isFrozen(p.camera.target)
    && Object.isFrozen(p.layers) && Object.isFrozen(p.labels));
  assert.throws(() => { p.layers.units = false; }, TypeError);
  // the input view is never aliased or mutated
  const view = validView();
  const before = clone(view);
  const q = createPreset('q', view);
  view.camera.radius = 999;
  view.layers.units = false;
  assert.equal(q.camera.radius, 250);
  assert.equal(q.layers.units, true);
  view.camera.radius = before.camera.radius;
  view.layers.units = before.layers.units;
  assert.deepEqual(view, before);
});

test('save/apply round-trips exactly: camera, layers, labels and scrub identical', () => {
  const store = createPresetStore();
  const view = validView();
  const saved = store.saveView('alpha', view);
  assert.deepEqual(saved.camera, view.camera);
  assert.deepEqual(saved.layers, view.layers);
  assert.deepEqual(saved.labels, view.labels);
  assert.deepEqual(saved.scrub, view.scrub);
  assert.equal(saved.region, 'R3');

  const resolved = store.apply('alpha');
  assert.deepEqual(resolved.camera, view.camera);
  assert.deepEqual(resolved.layers, view.layers);
  assert.deepEqual(resolved.labels, view.labels);
  assert.deepEqual(resolved.scrub, view.scrub);
  assert.equal(resolved.region, 'R3');
  assert.equal(resolved.name, 'alpha');

  // through the bare preset, from a different live camera state
  const from = createCameraState({ target: { x: -800, y: 2, z: 640 }, azimuth: -2.4, polar: 0.2, radius: 9000 });
  const resolved2 = applyPreset(saved, from);
  assert.deepEqual(resolved2.camera, view.camera);
  assert.deepEqual(resolved2.layers, view.layers);
  assert.deepEqual(resolved2.scrub, view.scrub);
});

test('serialise/deserialise round-trips exactly, standalone and through the store envelope', () => {
  const preset = validPreset('alpha');
  const text = serializePreset(preset);
  assert.equal(typeof text, 'string');
  assert.deepEqual(deserializePreset(text), preset);
  assert.deepEqual(JSON.parse(text), clone(preset));

  // an object input is copied, not aliased
  const obj = clone(preset);
  const copy = deserializePreset(obj);
  obj.camera.radius = 1;
  obj.layers.fires = true;
  assert.equal(copy.camera.radius, 250);
  assert.equal(copy.layers.fires, false);

  const store = createPresetStore();
  store.save(preset);
  store.saveView('beta', { ...validView(), region: null, scrub: { live: true, tMs: null } });
  const envelope = store.serialize();
  const restored = createPresetStore();
  assert.deepEqual(restored.load(envelope), ['alpha', 'beta']);
  assert.deepEqual(restored.get('alpha'), preset);
  assert.deepEqual(restored.get('beta').scrub, { live: true, tMs: null });
  assert.equal(restored.serialize(), envelope);
});

test('invalid-field plants are refused with the field named and nothing partially applies', () => {
  const base = validPreset('alpha');
  const plants = [
    ['unknown region', (p) => { p.region = 'R99'; }, RangeError, /region/],
    ['region wrong type', (p) => { p.region = 3; }, TypeError, /region/],
    ['zoom above max', (p) => { p.camera.radius = 10001; }, RangeError, /camera\.radius/],
    ['zoom below min', (p) => { p.camera.radius = 0.5; }, RangeError, /camera\.radius/],
    ['zoom NaN', (p) => { p.camera.radius = Number.NaN; }, TypeError, /camera\.radius/],
    ['polar above max', (p) => { p.camera.polar = 1.41; }, RangeError, /camera\.polar/],
    ['polar below min', (p) => { p.camera.polar = 0.1; }, RangeError, /camera\.polar/],
    ['azimuth at pi', (p) => { p.camera.azimuth = Math.PI; }, RangeError, /camera\.azimuth/],
    ['azimuth unwrapped', (p) => { p.camera.azimuth = -4; }, RangeError, /camera\.azimuth/],
    ['target coord missing', (p) => { delete p.camera.target.x; }, TypeError, /camera\.target\.x/],
    ['target coord string', (p) => { p.camera.target.z = 'low'; }, TypeError, /camera\.target\.z/],
    ['unknown layer', (p) => { p.layers.weather = true; }, RangeError, /layers\.weather/],
    ['layer not boolean', (p) => { p.layers.units = 'yes'; }, TypeError, /layers\.units/],
    ['layer missing', (p) => { delete p.layers.fires; }, TypeError, /layers\.fires/],
    ['label max above budget', (p) => { p.labels.max = 41; }, RangeError, /labels\.max/],
    ['label max negative', (p) => { p.labels.max = -1; }, RangeError, /labels\.max/],
    ['label max fractional', (p) => { p.labels.max = 2.5; }, TypeError, /labels\.max/],
    ['scrub live with tMs', (p) => { p.scrub = { live: true, tMs: 5 }; }, RangeError, /scrub\.tMs/],
    ['scrub negative tMs', (p) => { p.scrub = { live: false, tMs: -5 }; }, RangeError, /scrub\.tMs/],
    ['scrub string tMs', (p) => { p.scrub = { live: false, tMs: 'now' }; }, TypeError, /scrub\.tMs/],
    ['scrub live not boolean', (p) => { p.scrub = { live: 'yes', tMs: null }; }, TypeError, /scrub\.live/],
    ['scrub tMs missing', (p) => { p.scrub = { live: false }; }, TypeError, /scrub\.tMs/],
    ['scrub unknown key', (p) => { p.scrub = { live: false, tMs: 5, fraction: 0.5 }; }, TypeError, /scrub\.fraction/],
    ['bad version', (p) => { p.version = 2; }, RangeError, /version/],
    ['empty name', (p) => { p.name = ''; }, RangeError, /name/],
    ['blank name', (p) => { p.name = '   '; }, RangeError, /name/],
    ['unknown top-level field', (p) => { p.zoom = 1; }, TypeError, /zoom/],
    ['unknown camera field', (p) => { p.camera.fov = 50; }, TypeError, /camera\.fov/],
    ['unknown target field', (p) => { p.camera.target.w = 1; }, TypeError, /camera\.target\.w/],
    ['unknown labels field', (p) => { p.labels.weight = 1; }, TypeError, /labels\.weight/],
  ];
  for (const [label, mutate, ErrClass, fieldRe] of plants) {
    const data = clone(base);
    mutate(data);
    throwsField(() => parsePreset(data), ErrClass, fieldRe);
    // via the store: refused, and the previously stored preset is untouched
    const store = createPresetStore();
    store.save(base);
    throwsField(() => store.save(data), ErrClass, fieldRe);
    assert.deepEqual(store.get('alpha'), base, `${label}: refused save must leave the store untouched`);
  }

  // nothing partially applies to a live host env: every adapter counter stays at zero
  // and group visibility / controller state are byte-identical after each refused apply.
  const countingEnv = () => {
    let focusCalls = 0;
    let seekCalls = 0;
    let labelCalls = 0;
    let invalidateCalls = 0;
    const baseController = createCameraController(createCameraState({ radius: 500 }));
    const controller = {
      get state() { return baseController.state; },
      focus(...a) { focusCalls += 1; return baseController.focus(...a); },
      step(...a) { return baseController.step(...a); },
    };
    const groups = { regions: { visible: true }, units: { visible: false }, fires: { visible: true }, quests: { visible: false } };
    const env = {
      cameraController: controller,
      groups,
      scrub: { seekTime() { seekCalls += 1; }, goLive() { seekCalls += 1; } },
      setLabelBudget() { labelCalls += 1; },
      invalidate() { invalidateCalls += 1; },
    };
    return { env, groups, counts: () => ({ focusCalls, seekCalls, labelCalls, invalidateCalls }), controller };
  };
  for (const [label, mutate, , fieldRe] of plants) {
    const data = clone(base);
    mutate(data);
    const { env, groups, counts, controller } = countingEnv();
    const stateBefore = controller.state;
    const groupsBefore = clone(groups);
    throwsField(() => applyPreset(data, env), Error, fieldRe);
    assert.deepEqual(counts(), { focusCalls: 0, seekCalls: 0, labelCalls: 0, invalidateCalls: 0 }, `${label}: no adapter may fire`);
    assert.deepEqual(groups, groupsBefore, `${label}: groups unchanged`);
    assert.deepEqual(controller.state, stateBefore, `${label}: camera unchanged`);
  }

  // out-of-bounds scrub against explicit bounds, and against the env scrub model's own bounds
  const bounded = clone(base);
  throwsField(() => applyPreset(bounded, null, { scrubBounds: { minMs: 0, maxMs: 1000 } }), RangeError, /scrub\.tMs/);
  const tMax = 1765831234567;
  const model = createScrubModel({ times: [tMax - 30000, tMax] });
  const preset = clone(validPreset('timed'));
  preset.scrub = { live: false, tMs: tMax - 7200000 }; // two hours back: outside the model's hour window
  throwsField(() => applyPreset(preset, { scrub: model }, {}), RangeError, /scrub\.tMs/);
});

test('applying from a different camera state lands exactly via the camera piece (no drift, no NaN)', () => {
  const preset = validPreset('alpha');
  const other = createCameraState({ target: { x: 999, y: 7, z: -999 }, azimuth: -2.9, polar: 0.16, radius: 9000 });

  // stateless plan path: planFocus with steps 1
  const viaPlan = applyPreset(preset, { currentState: other });
  assert.deepEqual(viaPlan.camera, preset.camera);
  for (const v of [viaPlan.camera.target.x, viaPlan.camera.target.y, viaPlan.camera.target.z,
    viaPlan.camera.azimuth, viaPlan.camera.polar, viaPlan.camera.radius]) {
    assert.ok(Number.isFinite(v), 'landed camera must be finite');
  }

  // controller path: focus + one step
  const controller = createCameraController(other);
  const viaController = applyPreset(preset, { cameraController: controller });
  assert.deepEqual(controller.state, preset.camera);
  assert.deepEqual(viaController.camera, preset.camera);

  // three.js path: applyToCamera poses a real PerspectiveCamera on the preset orbit
  const cam = new THREE.PerspectiveCamera(50, 1, 0.1, 10000);
  applyPreset(preset, { camera: cam, currentState: other });
  const expected = cameraPosition(preset.camera);
  assert.equal(cam.position.x, expected.x);
  assert.equal(cam.position.y, expected.y);
  assert.equal(cam.position.z, expected.z);
  assert.ok(Number.isFinite(cam.position.x + cam.position.y + cam.position.z));
  assert.equal(cam.near, Math.max(0.05, preset.camera.radius * 0.01));
  assert.equal(cam.far, preset.camera.radius * 20 + 10);
  // and a camera posed by applyToCamera agrees with the lookAt target
  const lookTarget = new THREE.Vector3();
  cam.getWorldDirection(lookTarget);
  assert.ok(Number.isFinite(lookTarget.x + lookTarget.y + lookTarget.z));

  // applying again from the landed state is a fixed point (no drift)
  const again = applyPreset(preset, { currentState: viaPlan.camera });
  assert.deepEqual(again.camera, preset.camera);
});

test('delete removes exactly that preset; listing is sorted by name; duplicate-name save overwrites atomically', () => {
  const store = createPresetStore();
  store.saveView('zeta', validView());
  store.saveView('Alpha', validView());
  store.saveView('mid', validView());
  assert.deepEqual(store.list(), ['Alpha', 'mid', 'zeta']);
  assert.equal(store.size, 3);

  assert.equal(store.delete('mid'), true);
  assert.equal(store.get('mid'), undefined);
  assert.equal(store.has('mid'), false);
  assert.deepEqual(store.list(), ['Alpha', 'zeta']);
  assert.ok(store.get('Alpha') && store.get('zeta'), 'neighbours survive a delete');
  assert.equal(store.has('Alpha'), true);
  assert.equal(store.delete('mid'), false);
  assert.equal(store.size, 2);

  // duplicate-name save overwrites — but only after the new preset fully validates
  const replacement = validPreset('zeta');
  const changed = clone(replacement);
  changed.camera.radius = 777;
  changed.layers.fires = true;
  changed.scrub = null;
  store.save(changed);
  assert.equal(store.size, 2, 'overwrite does not grow the store');
  assert.equal(store.get('zeta').camera.radius, 777);
  assert.equal(store.get('zeta').layers.fires, true);
  assert.equal(store.get('zeta').scrub, null);

  const invalid = clone(store.get('zeta'));
  invalid.camera.radius = 99999;
  throwsField(() => store.save(invalid), RangeError, /camera\.radius/);
  assert.equal(store.get('zeta').camera.radius, 777, 'refused overwrite leaves the previous preset intact');

  throwsField(() => store.apply('no-such-preset'), RangeError, /name/);
  throwsField(() => store.get(42), TypeError, /name/);
  throwsField(() => store.delete(null), TypeError, /name/);
});

test('createPresetForRegion derives the camera through poseForRegion over real layout rects', () => {
  const laid = layout(snap);
  assert.equal(laid.regions.length, 10);
  const rect = laid.regions.find((r) => r.id === 'R5');
  const preset = createPresetForRegion('phones', 'R5', laid.regions, { azimuth: 0.3, polar: 0.8 });
  assert.equal(preset.region, 'R5');
  assert.equal(preset.camera.target.x, rect.x + rect.w / 2);
  assert.equal(preset.camera.target.z, rect.y + rect.h / 2);
  assert.equal(preset.camera.target.y, 0);
  assert.equal(preset.camera.azimuth, 0.3);
  assert.equal(preset.camera.polar, 0.8);
  assert.ok(preset.camera.radius >= 1 && preset.camera.radius <= 10000);

  throwsField(() => createPresetForRegion('x', 'R99', laid.regions), RangeError, /region/);
  throwsField(() => createPresetForRegion('x', 5, laid.regions), TypeError, /region/);
  throwsField(() => createPresetForRegion('x', 'R5', undefined), Error, /region/);
});

test('applyPreset drives groups, label budget, scrub model and invalidate exactly once each', () => {
  const preset = validPreset('alpha');
  const groups = new Map(LAYER_IDS.map((id) => [id, { visible: !preset.layers[id] }]));
  let budget = null;
  let invalidations = 0;
  const tMax = 1765831234567;
  const views = [];
  // a preset timed inside the model's last-hour window
  const timed = clone(preset);
  timed.scrub = { live: false, tMs: tMax - 60000 };
  const model = createScrubModel({ times: [tMax - 120000, tMax], onView: (v) => views.push(v) });
  const resolved = applyPreset(timed, {
    groups,
    scrub: model,
    setLabelBudget: (max) => { budget = max; },
    invalidate: () => { invalidations += 1; },
  });
  for (const id of LAYER_IDS) assert.equal(groups.get(id).visible, preset.layers[id], `group ${id}`);
  assert.equal(budget, 17);
  assert.equal(invalidations, 1);
  assert.equal(model.state().tMs, tMax - 60000);
  assert.equal(model.state().live, false);
  assert.equal(views.length, 1, 'the timed seek emits exactly one view');
  assert.deepEqual(resolved.layers, preset.layers);

  // live preset goes live on the model
  const live = clone(preset);
  live.scrub = { live: true, tMs: null };
  applyPreset(live, { scrub: model });
  assert.equal(model.state().live, true);
  assert.equal(model.state().tMs, tMax);
  assert.equal(views.length, 2, 'going live emits exactly one more view');

  // plain-object groups (not just a Map) take the same visibility set
  const plain = { regions: { visible: false }, units: { visible: false }, fires: { visible: true }, quests: { visible: false } };
  applyPreset(preset, { groups: plain });
  for (const id of LAYER_IDS) assert.equal(plain[id].visible, preset.layers[id], `plain group ${id}`);

  // a missing group refuses before anything moves
  const partial = { regions: { visible: true } };
  let fired = 0;
  throwsField(() => applyPreset(preset, { groups: partial, setLabelBudget: () => { fired += 1; } }), Error, /layers\.(units|fires|quests)/);
  assert.equal(fired, 0);
  assert.equal(partial.regions.visible, true);
});

test('store load is atomic: bad envelopes refuse naming the field and leave contents intact', () => {
  const store = createPresetStore();
  store.save(validPreset('keep'));
  const bad = JSON.parse(store.serialize());
  bad.presets[0].camera.radius = 0.01;
  throwsField(() => store.load(bad), RangeError, /camera\.radius/);
  assert.deepEqual(store.list(), ['keep']);
  assert.deepEqual(store.get('keep'), validPreset('keep'));

  const dup = JSON.parse(store.serialize());
  dup.presets.push(clone(dup.presets[0]));
  throwsField(() => store.load(dup), RangeError, /name/);
  assert.deepEqual(store.list(), ['keep']);

  throwsField(() => store.load({ format: 'other/9', presets: [] }), RangeError, /format/);
  throwsField(() => store.load('not json at all'), TypeError, /invalid JSON/);
  throwsField(() => deserializePreset('{broken'), TypeError, /preset/);
  assert.deepEqual(store.list(), ['keep']);
});

test('custom limits, regions and layers re-target validation; target bounds are refused, not clamped', () => {
  const preset = validPreset('alpha');
  const small = { limits: { minRadius: 50, maxRadius: 100 } };
  throwsField(() => parsePreset(preset, small), RangeError, /camera\.radius/);
  const shrunk = clone(preset);
  shrunk.camera.radius = 80;
  assert.equal(parsePreset(shrunk, small).camera.radius, 80);

  throwsField(
    () => parsePreset(preset, { regions: ['RX'] }),
    RangeError, /region/,
  );
  const rx = clone(preset);
  rx.region = 'RX';
  assert.equal(parsePreset(rx, { regions: ['RX'] }).region, 'RX');

  const twoLayers = clone(preset);
  twoLayers.layers = { units: true, fires: false };
  assert.deepEqual(parsePreset(twoLayers, { layers: ['units', 'fires'] }).layers, { units: true, fires: false });

  const bounded = { limits: { bounds: { minX: -10, maxX: 10, minZ: -10, maxZ: 10 } } };
  throwsField(() => parsePreset(preset, bounded), RangeError, /camera\.target\.x/);
});

test('real snapshot: one preset per region stores, serialises and lands on its rect centre', () => {
  const laid = layout(snap);
  const store = createPresetStore();
  laid.regions.forEach((rect, i) => {
    const view = validView();
    view.region = rect.id;
    view.scrub = i % 2 === 0 ? { live: true, tMs: null } : null;
    view.labels = { max: i * 4 };
    store.save(createPresetForRegion(`region-${String(i + 1).padStart(2, '0')}`, rect.id, laid.regions, {
      azimuth: 0.1 * i, polar: 0.65, layers: view.layers, labels: view.labels, scrub: view.scrub,
    }));
  });
  assert.equal(store.size, 10);
  assert.deepEqual(store.list(), [...store.list()].sort());

  const restored = createPresetStore();
  restored.load(store.serialize());
  for (const rect of laid.regions) {
    const idx = laid.regions.indexOf(rect);
    const name = `region-${String(idx + 1).padStart(2, '0')}`;
    const preset = restored.get(name);
    const resolved = restored.apply(name, { currentState: createCameraState() });
    assert.deepEqual(resolved.camera, preset.camera);
    assert.equal(resolved.camera.target.x, rect.x + rect.w / 2);
    assert.equal(resolved.camera.target.z, rect.y + rect.h / 2);
    assert.equal(resolved.labels.max, idx * 4);
  }
});

test('parsePreset never mutates or aliases its input', () => {
  const data = clone(validPreset('alpha'));
  const before = clone(data);
  const parsed = parsePreset(data);
  assert.deepEqual(data, before);
  data.camera.target.x = 424242;
  data.layers.regions = false;
  data.scrub.tMs = 1;
  assert.equal(parsed.camera.target.x, 12.5);
  assert.equal(parsed.layers.regions, true);
  assert.equal(parsed.scrub.tMs, 1765831234567);
  assert.ok(Object.isFrozen(parsed.scrub) && Object.isFrozen(parsed.camera.target));
});

test('negative zero is normalised so serialised presets round-trip under Object.is', () => {
  const data = clone(validPreset('alpha'));
  data.camera.azimuth = -0;
  data.camera.target.x = -0;
  data.labels.max = -0;
  data.scrub = { live: false, tMs: -0 };
  const parsed = parsePreset(data);
  for (const v of [parsed.camera.azimuth, parsed.camera.target.x, parsed.labels.max, parsed.scrub.tMs]) {
    assert.ok(Object.is(v, 0) && !Object.is(v, -0), 'stored -0 must become +0');
  }
  assert.deepEqual(deserializePreset(serializePreset(parsed)), parsed);
});

test('a controller under different limits is refused before it moves; matching limits land', () => {
  const preset = validPreset('alpha'); // radius 250
  const other = createCameraState({ radius: 500 });
  const narrow = createCameraController(other, { limits: { maxRadius: 100 } });
  const before = narrow.state;
  throwsField(() => applyPreset(preset, { cameraController: narrow }), RangeError, /limits/);
  assert.deepEqual(narrow.state, before, 'mismatched-limits controller must not move');

  const small = clone(preset);
  small.camera.radius = 80;
  const narrow2 = createCameraController(other, { limits: { maxRadius: 100 } });
  const resolved = applyPreset(small, { cameraController: narrow2 }, { limits: { maxRadius: 100 } });
  assert.deepEqual(narrow2.state, small.camera);
  assert.deepEqual(resolved.camera, small.camera);
});

test('controller and three camera adapters together both land on the preset', () => {
  const preset = validPreset('alpha');
  const controller = createCameraController(createCameraState({ radius: 900 }));
  const cam = new THREE.PerspectiveCamera(50, 1, 0.1, 10000);
  applyPreset(preset, { cameraController: controller, camera: cam });
  assert.deepEqual(controller.state, preset.camera);
  const expected = cameraPosition(preset.camera);
  assert.equal(cam.position.x, expected.x);
  assert.equal(cam.position.y, expected.y);
  assert.equal(cam.position.z, expected.z);
});

test('malformed host adapters are refused before anything moves', () => {
  const preset = validPreset('alpha');
  const goodGroups = () => ({
    regions: { visible: true }, units: { visible: true }, fires: { visible: true }, quests: { visible: true },
  });

  // frozen group
  const frozenGroups = goodGroups();
  frozenGroups.units = Object.freeze({ visible: true });
  let fired = 0;
  throwsField(
    () => applyPreset(preset, { groups: frozenGroups, setLabelBudget: () => { fired += 1; } }),
    TypeError, /layers\.units/,
  );
  assert.equal(fired, 0);

  // non-writable visible
  const stuck = goodGroups();
  const g = {};
  Object.defineProperty(g, 'visible', { value: true, writable: false });
  stuck.fires = g;
  throwsField(() => applyPreset(preset, { groups: stuck }), TypeError, /layers\.fires/);

  // frozen three camera
  const cam = new THREE.PerspectiveCamera(50, 1, 0.1, 10000);
  Object.freeze(cam);
  throwsField(() => applyPreset(preset, { camera: cam }), TypeError, /camera/);

  // controller without a readable landed state: refused before focus is ever called
  let focusCalls = 0;
  const stateless = { focus() { focusCalls += 1; }, step() { return undefined; } };
  throwsField(() => applyPreset(preset, { cameraController: stateless }), TypeError, /cameraController/);
  assert.equal(focusCalls, 0);

  // controller whose reported state never lands on the preset: detected, groups untouched
  const groups = goodGroups();
  const staleState = createCameraState({ radius: 111 });
  const stale = { state: staleState, focus() { focusCalls += 1; }, step() { return staleState; } };
  throwsField(() => applyPreset(preset, { cameraController: stale, groups }), Error, /camera\.target\.x/);
  assert.deepEqual(groups, goodGroups(), 'a detected mis-landing must not reach the groups');

  // a bare camera state that also carries adapters is ambiguous, never silently half-applied
  const ambiguous = { ...createCameraState(), groups: goodGroups() };
  throwsField(() => applyPreset(preset, ambiguous), TypeError, /env/);

  // frozen camera position, and a getter-only visible (no setter to assign through)
  const frozenPos = new THREE.PerspectiveCamera(50, 1, 0.1, 10000);
  Object.freeze(frozenPos.position);
  throwsField(() => applyPreset(preset, { camera: frozenPos }), TypeError, /camera\.position/);
  const getterOnly = goodGroups();
  const gg = {};
  Object.defineProperty(gg, 'visible', { get: () => true });
  getterOnly.quests = gg;
  throwsField(() => applyPreset(preset, { groups: getterOnly }), TypeError, /layers\.quests/);
});

test('scrub lands first by design: a later adapter failure leaves it moved but groups untouched', () => {
  // Documented residual of the fixed adapter order: scrub bounds/seek are verified before the
  // camera, so a host adapter failing afterwards cannot un-seek it — but it also cannot have
  // moved the groups, and invalidate never fires for the half-applied set.
  const preset = validPreset('alpha');
  const sought = [];
  let invalidations = 0;
  const groups = {
    regions: { visible: true }, units: { visible: true }, fires: { visible: true }, quests: { visible: true },
  };
  const staleState = createCameraState({ radius: 111 });
  const stale = { state: staleState, focus() {}, step() { return staleState; } };
  throwsField(
    () => applyPreset(preset, {
      scrub: { bounds: () => ({ minMs: 0, maxMs: 9999999999999 }), seekTime: (ms) => sought.push(ms) },
      cameraController: stale,
      groups,
      invalidate: () => { invalidations += 1; },
    }),
    Error, /camera\./,
  );
  assert.deepEqual(sought, [preset.scrub.tMs], 'the scrub seek already landed (scrub applies first)');
  assert.deepEqual(groups, {
    regions: { visible: true }, units: { visible: true }, fires: { visible: true }, quests: { visible: true },
  });
  assert.equal(invalidations, 0);

  // real three.js groups take the visibility set the same way plain fakes do
  const realGroups = {
    regions: new THREE.Group(), units: new THREE.Group(), fires: new THREE.Group(), quests: new THREE.Group(),
  };
  applyPreset(preset, { groups: realGroups });
  for (const id of LAYER_IDS) assert.equal(realGroups[id].visible, preset.layers[id], `three group ${id}`);
});

test('scrub adapters: range()/seek shapes land; slid bounds and an empty model refuse before other adapters move', () => {
  const t = 1765831234567;
  const timed = clone(validPreset('timed'));
  timed.scrub = { live: false, tMs: t };

  // replay-shaped adapter: range() bounds + seek()
  const sought = [];
  const ranged = {
    range: () => ({ from_at: new Date(t - 10000).toISOString(), to_at: new Date(t + 10000).toISOString() }),
    seek: (ms) => sought.push(ms),
  };
  applyPreset(timed, { scrub: ranged });
  assert.deepEqual(sought, [t]);

  // a live preset through a seek-only adapter lands on its newest bound
  const livePreset = clone(validPreset('live'));
  livePreset.scrub = { live: true, tMs: null };
  const liveSought = [];
  applyPreset(livePreset, {
    scrub: { bounds: () => ({ minMs: 100, maxMs: 500 }), seek: (ms) => liveSought.push(ms) },
  });
  assert.deepEqual(liveSought, [500]);

  // bounds that slide between validation and the seek itself: refused with nothing else moved
  let boundsCalls = 0;
  const slid = [];
  const groups = { regions: { visible: false }, units: { visible: false }, fires: { visible: false }, quests: { visible: false } };
  const sliding = {
    bounds() {
      boundsCalls += 1;
      return boundsCalls === 1
        ? { minMs: t - 1000, maxMs: t + 1000 }
        : { minMs: 0, maxMs: 10 };
    },
    seekTime: (ms) => slid.push(ms),
  };
  throwsField(() => applyPreset(timed, { scrub: sliding, groups }), RangeError, /scrub\.tMs/);
  assert.deepEqual(slid, []);
  assert.deepEqual(groups, { regions: { visible: false }, units: { visible: false }, fires: { visible: false }, quests: { visible: false } });

  // an empty scrub model cannot go live: refused by its own goLive before groups move
  const empty = createScrubModel({ times: [] });
  const groups2 = { regions: { visible: true }, units: { visible: true }, fires: { visible: true }, quests: { visible: true } };
  throwsField(() => applyPreset(livePreset, { scrub: empty, groups: groups2 }), RangeError, /cannot go live/);
  assert.deepEqual(groups2, { regions: { visible: true }, units: { visible: true }, fires: { visible: true }, quests: { visible: true } });
});

test('config validation, view validation and format constants are pinned', () => {
  const preset = validPreset('alpha');
  assert.equal(PRESET_FORMAT, 'scene-presets/1');
  assert.deepEqual([...LAYER_IDS], ['regions', 'units', 'fires', 'quests']);
  throwsField(() => parsePreset(preset, { regions: 'R1' }), TypeError, /regions/);
  throwsField(() => parsePreset(preset, { regions: ['R1', 'R1'] }), RangeError, /regions/);
  throwsField(() => parsePreset(preset, { layers: [] }), RangeError, /layers/);
  throwsField(() => parsePreset(preset, { scrubBounds: { minMs: 9, maxMs: 1 } }), RangeError, /scrubBounds/);
  throwsField(() => parsePreset(preset, { scrubBound: { minMs: 0, maxMs: 1 } }), TypeError, /options\.scrubBound/);
  throwsField(() => createPreset('x', {}), TypeError, /camera/);
  throwsField(() => createPreset('x', { camera: validView().camera, bogus: 1 }), TypeError, /bogus/);
  throwsField(() => createPresetForRegion('x', 'R1', [], { bogus: 1 }), TypeError, /bogus/);
});

test('a custom-config store holds its presets under its options; per-apply options merge over them', () => {
  const store = createPresetStore({ limits: { maxRadius: 100 } });
  throwsField(() => store.saveView('big', validView()), RangeError, /camera\.radius/);
  const view = validView();
  view.camera.radius = 80;
  store.saveView('small', view);
  assert.equal(store.size, 1);
  // a per-apply override re-targets validation for that apply only
  throwsField(() => store.apply('small', null, { limits: { maxRadius: 10 } }), RangeError, /camera\.radius/);
  assert.equal(store.get('small').camera.radius, 80, 'the stored preset is untouched by a refused apply');
  const resolved = store.apply('small');
  assert.equal(resolved.camera.radius, 80);
});
