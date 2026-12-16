// Tests for piece weather (world_lab/pieces/weather/weather.mjs): per-region load/heat overlay data
// (cloud density = load, tint = heat, thresholds in one table, source+age on every value, a missing
// reading shown as "no reading" and never as a zero) and its three.js layer (one puff InstancedMesh
// plus a tint plane plus no-reading rings, 0 frames at rest through pieces/rest).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import {
  THRESHOLDS, HEAT_COLORS, PUFFS_PER_MACHINE, NO_READING,
  provenanceOf, machineWeather, loadBand, heatBand, ramBand,
  regionWeather, weatherByRegion, createWeatherOverlay,
} from '../pieces/weather/weather.mjs';
import { createRenderLoop, createManualClock } from '../pieces/rest/rest.js';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const weatherSrc = readFileSync(new URL('../pieces/weather/weather.mjs', import.meta.url), 'utf8');

function machine(id, over = {}) {
  return {
    id, region: 'R7', kind: 'box', state: 'GREEN', cpu_pct: 60, ram_free_gb: 5,
    ram_total_gb: 10, disk_free_gb: 50, gpu_pct: 30, why: '', ...over,
  };
}
function fakeSnap(machines, over = {}) {
  return {
    schema: 'b4l-world/1', at: '2026-12-16T12:00:00Z',
    sources: { machines: { name: 'machines feed', at: '2026-12-16T11:00:00Z' } },
    regions: snap.regions, units: [], jobs: [], meters: [], quests: [], machines, ...over,
  };
}
const close = (got, want, msg) => assert.ok(Math.abs(got - want) < 1e-9, `${msg}: got ${got}, want ${want}`);
const scaleAt = (mesh, i) => { const m = new THREE.Matrix4(); mesh.getMatrixAt(i, m); return [m.elements[0], m.elements[5], m.elements[10]]; };
const translationAt = (mesh, i) => { const m = new THREE.Matrix4(); mesh.getMatrixAt(i, m); return [m.elements[12], m.elements[13], m.elements[14]]; };
function assertColorAt(mesh, i, hex, msg) {
  const c = new THREE.Color(); mesh.getColorAt(i, c);
  const want = new THREE.Color(hex);
  for (const [k, got] of [[0, c.r], [1, c.g], [2, c.b]]) {
    assert.ok(Math.abs(got - [want.r, want.g, want.b][k]) < 1e-6, `${msg} color[${k}]`);
  }
}
function clearRanges(ov) {
  ov.mesh.instanceMatrix.clearUpdateRanges();
  if (ov.mesh.instanceColor) ov.mesh.instanceColor.clearUpdateRanges();
  ov.markerMesh.instanceMatrix.clearUpdateRanges();
}
function visiblePuffs(ov, machineIndex) {
  let n = 0;
  for (let p = 0; p < PUFFS_PER_MACHINE; p += 1) {
    if (scaleAt(ov.mesh, machineIndex * PUFFS_PER_MACHINE + p)[0] > 0) n += 1;
  }
  return n;
}
const RECT = { x: 0, y: 0, w: 200, h: 100 };

test('thresholds live in one named table and band every value at its boundary', () => {
  assert.deepEqual(THRESHOLDS.load_pct.map((b) => b.band), ['calm', 'busy', 'heavy', 'saturated']);
  assert.deepEqual(THRESHOLDS.heat_c.map((b) => b.band), ['cool', 'warm', 'hot', 'critical']);
  assert.deepEqual(THRESHOLDS.load_pct.map((b) => b.below), [30, 60, 85, Infinity]);
  assert.deepEqual(THRESHOLDS.heat_c.map((b) => b.below), [55, 70, 85, Infinity]);
  assert.equal(loadBand(0), 'calm');
  assert.equal(loadBand(29.9), 'calm');
  assert.equal(loadBand(30), 'busy');
  assert.equal(loadBand(59.9), 'busy');
  assert.equal(loadBand(60), 'heavy');
  assert.equal(loadBand(85), 'saturated');
  assert.equal(loadBand(150), 'saturated');
  assert.equal(loadBand(-5), 'calm');
  assert.equal(loadBand(null), NO_READING);
  assert.equal(loadBand(undefined), NO_READING);
  assert.equal(loadBand(NaN), NO_READING);
  assert.equal(loadBand('60'), NO_READING, 'a string is not a reading');
  assert.equal(heatBand(54), 'cool');
  assert.equal(heatBand(55), 'warm');
  assert.equal(heatBand(70), 'hot');
  assert.equal(heatBand(85), 'critical');
  assert.equal(heatBand(null), NO_READING);
  assert.equal(ramBand(0), 'comfortable');
  assert.equal(ramBand(70), 'pressured');
  assert.equal(ramBand(85), 'critical');
  assert.equal(ramBand(null), NO_READING);
  assert.ok(Object.isFrozen(THRESHOLDS) && Object.isFrozen(THRESHOLDS.load_pct), 'the table is frozen');
  assert.ok(Object.isFrozen(HEAT_COLORS));
});

test('a complete machine reading carries load, heat tint and provenance', () => {
  const prov = provenanceOf(fakeSnap([]));
  const w = machineWeather(machine('m1', { temp_c: 62 }), prov);
  close(w.ram_used_pct, 50, 'ram used');
  close(w.load_pct, (60 + 30 + 50) / 3, 'load is the mean of present cpu/gpu/ram-used');
  assert.equal(w.load_band, 'busy');
  close(w.cloud_density, w.load_pct / 100, 'cloud density');
  assert.equal(w.cloud_puffs, 3, 'round(0.467*6) puffs');
  assert.equal(w.heat_c, 62);
  assert.equal(w.heat_band, 'warm');
  assert.equal(w.tint, HEAT_COLORS.warm);
  assert.equal(w.reading, 'complete');
  assert.deepEqual(w.missing, []);
  assert.equal(w.source, 'machines feed');
  assert.equal(w.at, '2026-12-16T11:00:00Z');
  assert.equal(w.age_s, 3600);
  assert.equal(w.no_reading, false);
  assert.equal(w.cpu_pct, 60);
  assert.equal(w.gpu_pct, 30);
});

test('a missing load is a visible no-reading state, never a zero', () => {
  const prov = provenanceOf(fakeSnap([]));
  const w = machineWeather(machine('ghost', {
    cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null, temp_c: 70,
  }), prov);
  assert.equal(w.load_pct, null);
  assert.equal(w.load_band, NO_READING);
  assert.equal(w.cloud_density, null);
  assert.equal(w.cloud_puffs, null, 'no density means no puff count, not zero puffs');
  assert.equal(w.no_reading, true);
  assert.equal(w.reading, NO_READING);
  assert.equal(w.label, 'no reading');
  assert.ok(w.missing.includes('cpu_pct') && w.missing.includes('gpu_pct') && w.missing.includes('ram_used_pct'));
  assert.equal(w.heat_c, 70, 'heat is still a real reading on its own');
  assert.equal(w.tint, HEAT_COLORS.hot);
  const zero = machineWeather(machine('idle', {
    cpu_pct: 0, gpu_pct: 0, ram_free_gb: 10, ram_total_gb: 10,
  }), prov);
  assert.equal(zero.load_pct, 0, 'a reported zero is a real zero');
  assert.equal(zero.cloud_density, 0);
  assert.equal(zero.cloud_puffs, 0);
  assert.equal(zero.no_reading, false);
  assert.equal(zero.load_band, 'calm');
});

test('a partial reading uses the present components only and names the missing ones', () => {
  const prov = provenanceOf(fakeSnap([]));
  const w = machineWeather(machine('p1', { gpu_pct: null, ram_free_gb: null, ram_total_gb: null }), prov);
  close(w.load_pct, 60, 'cpu alone');
  assert.equal(w.load_band, 'heavy');
  assert.equal(w.reading, 'partial');
  assert.deepEqual(w.missing, ['gpu_pct', 'ram_used_pct', 'heat_c']);
  assert.equal(w.heat_c, null);
  assert.equal(w.heat_band, NO_READING);
  assert.equal(w.tint, HEAT_COLORS[NO_READING]);
  const clamped = machineWeather(machine('c1', { cpu_pct: 150, gpu_pct: -20, ram_free_gb: 99, ram_total_gb: 10 }), prov);
  close(clamped.load_pct, (100 + 0 + 0) / 3, 'components clamp to 0-100');
  const noRamTotal = machineWeather(machine('c2', { ram_total_gb: 0 }), prov);
  assert.equal(noRamTotal.ram_used_pct, null, 'a zero total is no ram reading');
  assert.ok(noRamTotal.missing.includes('ram_used_pct'));
});

test('heat is read only from a finite numeric temperature field', () => {
  const prov = provenanceOf(fakeSnap([]));
  for (const [field, val] of [['temp_c', 66], ['heat_c', 66], ['gpu_temp_c', 66], ['temperature_c', 66]]) {
    assert.equal(machineWeather(machine('h', { [field]: val }), prov).heat_c, 66, field);
  }
  for (const bad of ['66', NaN, Infinity, null, undefined, true]) {
    const w = machineWeather(machine('h', { temp_c: bad }), prov);
    assert.equal(w.heat_c, null, `bad heat ${String(bad)}`);
    assert.equal(w.heat_band, NO_READING);
  }
  const noMachine = machineWeather(null, prov);
  assert.equal(noMachine.no_reading, true);
  assert.equal(noMachine.id, null);
});

test('source and age pass through, and are never invented when absent', () => {
  const p = provenanceOf(snap);
  assert.equal(p.source, 'machines feed');
  assert.equal(p.at, snap.sources.machines.at);
  assert.equal(p.age_s, (Date.parse(snap.at) - Date.parse(snap.sources.machines.at)) / 1000);
  assert.deepEqual(provenanceOf(fakeSnap([], { sources: {} })), { source: 'missing-source', at: '', age_s: null });
  assert.deepEqual(provenanceOf(fakeSnap([], { sources: { machines: { name: '', at: '' } } })),
    { source: 'missing-source', at: '', age_s: null });
  const unnamed = provenanceOf(fakeSnap([], { sources: { machines: { name: '', at: '2026-12-16T11:00:00Z' } } }));
  assert.equal(unnamed.source, 'missing-source');
  assert.equal(unnamed.at, '2026-12-16T11:00:00Z', 'a real at string is still copied');
  assert.equal(unnamed.age_s, null, 'age needs both times');
  const noSnapAt = provenanceOf(fakeSnap([], { at: undefined }));
  assert.equal(noSnapAt.source, 'machines feed');
  assert.equal(noSnapAt.age_s, null);
  const future = provenanceOf(fakeSnap([], { at: '2026-12-16T10:00:00Z' }));
  assert.equal(future.age_s, 0, 'age clamps at zero, never negative');
  const w = machineWeather(machine('m'), provenanceOf(fakeSnap([], { sources: {} })));
  assert.equal(w.source, 'missing-source');
  assert.equal(w.age_s, null);
});

test('regionWeather aggregates R7 on the real snapshot with counts that add up', () => {
  const r = regionWeather(snap);
  assert.equal(r.region, 'R7');
  assert.equal(r.machines.length, 5);
  assert.equal(r.machines_total, 5);
  assert.equal(r.machines_reporting_load, 4);
  assert.deepEqual(r.no_reading_machines, ['runners_5']);
  assert.equal(r.heat_c, null, 'no machine in the cut carries a temperature');
  assert.equal(r.heat_band, NO_READING);
  assert.equal(r.tint, HEAT_COLORS[NO_READING]);
  assert.equal(r.source, 'machines feed');
  assert.equal(r.age_s, (Date.parse(snap.at) - Date.parse(snap.sources.machines.at)) / 1000);
  const loads = snap.machines.filter((m) => m.cpu_pct !== null).map((m) => {
    const parts = [m.cpu_pct, m.gpu_pct, 100 * (1 - m.ram_free_gb / m.ram_total_gb)]
      .filter((v) => typeof v === 'number' && Number.isFinite(v));
    return parts.reduce((a, b) => a + b, 0) / parts.length;
  });
  close(r.load_pct, loads.reduce((a, b) => a + b, 0) / loads.length, 'region load is the mean of machine loads');
  close(r.cloud_density, r.load_pct / 100, 'region density');
  assert.ok(r.load_band !== NO_READING);
  const runners = r.machines.find((m) => m.id === 'runners_5');
  assert.equal(runners.label, 'no reading');
  assert.equal(runners.cloud_puffs, null);
  for (const m of r.machines) {
    assert.equal(m.source, r.source);
    assert.equal(m.at, r.at);
    assert.equal(m.age_s, r.age_s);
  }
});

test('regionWeather takes the hottest machine heat and refuses an unknown region', () => {
  const s = fakeSnap([
    machine('a', { temp_c: 50 }),
    machine('b', { temp_c: 88 }),
    machine('c', { cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null }),
    { ...machine('other'), id: 'elsewhere', region: 'R6' },
  ]);
  const r = regionWeather(s);
  assert.equal(r.machines_total, 3, 'only R7 machines');
  assert.equal(r.heat_c, 88, 'tint follows the hottest machine');
  assert.equal(r.heat_band, 'critical');
  assert.equal(r.tint, HEAT_COLORS.critical);
  assert.equal(r.machines_reporting_heat, 2);
  assert.deepEqual(r.no_reading_machines, ['c']);
  assert.throws(() => regionWeather(s, 'R99'), /unknown region R99/);
  const byRegion = weatherByRegion(s);
  assert.deepEqual(byRegion.map((x) => x.region), ['R6', 'R7']);
  assert.deepEqual(weatherByRegion(fakeSnap([])), []);
});

test('pure functions never mutate the snapshot', () => {
  const before = JSON.stringify(snap);
  regionWeather(snap);
  weatherByRegion(snap);
  machineWeather(snap.machines[0], provenanceOf(snap));
  assert.equal(JSON.stringify(snap), before);
});

test('the three layer builds puffs, tint and no-reading rings over the rect', () => {
  const ov = createWeatherOverlay(THREE, snap, { rect: RECT });
  assert.equal(ov.machineCount, 5);
  assert.equal(ov.mesh.count, 5 * PUFFS_PER_MACHINE);
  assert.equal(ov.markerMesh.count, 5);
  assert.equal(ov.ids().length, 5);
  assert.equal(ov.tintMesh.visible, true);
  // Tint plane spans the rect, rotated flat, at the rect centre.
  assert.deepEqual([ov.tintMesh.position.x, ov.tintMesh.position.z], [100, 50]);
  assert.deepEqual([ov.tintMesh.scale.x, ov.tintMesh.scale.z], [200, 100]);
  const tintColor = new THREE.Color(HEAT_COLORS[NO_READING]);
  assert.ok(Math.abs(ov.tintMesh.material.color.r - tintColor.r) < 1e-6, 'real snapshot has no heat: grey tint');
  // Density made visible: desktop (heavy) shows more puffs than phones_4 (busy-low).
  const idx = Object.fromEntries(ov.ids().map((id, i) => [id, i]));
  assert.ok(visiblePuffs(ov, idx.desktop) > visiblePuffs(ov, idx.phones_4));
  assert.equal(visiblePuffs(ov, idx.runners_5), 1, 'no-reading shows one ghost puff, not zero evidence');
  assert.ok(scaleAt(ov.markerMesh, idx.runners_5)[0] > 0, 'no-reading ring is visible');
  for (const id of ov.ids()) {
    if (id === 'runners_5') continue;
    assert.equal(scaleAt(ov.markerMesh, idx[id])[0], 0, `${id} has a reading: no ring`);
  }
  // All puffs sit inside the rect (centres), above the ground.
  for (let i = 0; i < ov.mesh.count; i += 1) {
    const [x, y, z] = translationAt(ov.mesh, i);
    assert.ok(x >= -1e-6 && x <= 200 + 1e-6 && z >= -1e-6 && z <= 100 + 1e-6, `puff ${i} outside rect`);
    assert.ok(y > 0, `puff ${i} altitude`);
  }
  assert.equal(ov.idAt(idx.desktop * PUFFS_PER_MACHINE), 'desktop');
  assert.equal(ov.idAt(-1), null);
  assert.equal(ov.idAt(ov.mesh.count), null);
  assert.equal(ov.indexOfId('runners_5'), idx.runners_5);
  assert.equal(ov.indexOfId('nope'), -1);
  assert.equal(ov.weather().region, 'R7');
  assert.equal(ov.weather().machines.length, 5);
  clearRanges(ov);
  assert.deepEqual(ov.mesh.instanceMatrix.updateRanges, [], 'construction registers no partial update');
});

test('heat tints puffs and the region plane; load sets only the puff count', () => {
  const s = fakeSnap([machine('hot1', { temp_c: 72, cpu_pct: 100, gpu_pct: 100, ram_free_gb: 0, ram_total_gb: 10 })]);
  const ov = createWeatherOverlay(THREE, s, { rect: RECT });
  assertColorAt(ov.mesh, 0, HEAT_COLORS.hot, 'hot puff');
  const want = new THREE.Color(HEAT_COLORS.hot);
  assert.ok(Math.abs(ov.tintMesh.material.color.r - want.r) < 1e-6, 'tint plane follows heat');
  assert.equal(visiblePuffs(ov, 0), PUFFS_PER_MACHINE, 'saturated-ish load fills every puff slot');
  const cool = createWeatherOverlay(THREE, fakeSnap([machine('cool1', { temp_c: 40, cpu_pct: 10, gpu_pct: 10, ram_free_gb: 9, ram_total_gb: 10 })]), { rect: RECT });
  assertColorAt(cool.mesh, 0, HEAT_COLORS.cool, 'cool puff');
  assert.equal(visiblePuffs(cool, 0), 1, 'low but present load still shows one puff');
});

test('update rewrites only the changed machine instances and reports them', () => {
  const ov = createWeatherOverlay(THREE, snap, { rect: RECT });
  clearRanges(ov);
  assert.deepEqual(ov.update(snap), [], 'identical snapshot: nothing changed');
  assert.deepEqual(ov.mesh.instanceMatrix.updateRanges, []);
  const changedSnap = {
    ...snap,
    machines: snap.machines.map((m) => (m.id === 'laptop' ? { ...m, cpu_pct: 5, temp_c: 90 } : m)),
  };
  assert.deepEqual(ov.update(changedSnap), ['laptop']);
  const idx = ov.indexOfId('laptop');
  assert.deepEqual(ov.mesh.instanceMatrix.updateRanges, [{ start: idx * PUFFS_PER_MACHINE * 16, count: PUFFS_PER_MACHINE * 16 }]);
  assert.deepEqual(ov.mesh.instanceColor.updateRanges, [{ start: idx * PUFFS_PER_MACHINE * 3, count: PUFFS_PER_MACHINE * 3 }]);
  assertColorAt(ov.mesh, idx * PUFFS_PER_MACHINE, HEAT_COLORS.critical, 'new heat tint');
  assert.equal(ov.weather().heat_c, 90);
  assert.equal(ov.weather().heat_band, 'critical');
  // A no-reading machine gaining a reading loses its ring and ghost.
  clearRanges(ov);
  const fixed = {
    ...changedSnap,
    machines: changedSnap.machines.map((m) => (m.id === 'runners_5' ? { ...m, cpu_pct: 50 } : m)),
  };
  assert.deepEqual(ov.update(fixed), ['runners_5']);
  const rIdx = ov.indexOfId('runners_5');
  assert.equal(scaleAt(ov.markerMesh, rIdx)[0], 0);
  assert.ok(visiblePuffs(ov, rIdx) >= 1);
});

test('update appends and removes machines with stable mesh identity', () => {
  const ov = createWeatherOverlay(THREE, snap, { rect: RECT });
  const meshBefore = ov.mesh;
  const added = { ...snap, machines: [...snap.machines, machine('extra', { temp_c: 80 })] };
  const changed = ov.update(added);
  assert.ok(changed.includes('extra'));
  assert.equal(ov.mesh, meshBefore, 'mesh identity survives growth');
  assert.equal(ov.machineCount, 6);
  assert.equal(ov.mesh.count, 6 * PUFFS_PER_MACHINE);
  assert.equal(ov.ids().at(-1), 'extra');
  const removed = { ...added, machines: added.machines.filter((m) => m.id !== 'box') };
  const changed2 = ov.update(removed);
  assert.ok(changed2.includes('box'));
  assert.equal(ov.machineCount, 5);
  assert.ok(!ov.ids().includes('box'));
  assert.equal(ov.mesh.count, 5 * PUFFS_PER_MACHINE);
});

test('the layer draws 0 frames at rest and one frame per change through pieces/rest', () => {
  const clock = createManualClock();
  let renders = 0;
  const loop = createRenderLoop({
    render: () => { renders += 1; },
    requestFrame: clock.requestFrame, cancelFrame: clock.cancelFrame,
  });
  const ov = createWeatherOverlay(THREE, snap, { rect: RECT, renderLoop: loop });
  for (let i = 0; i < 60; i += 1) { clock.advance(1000); assert.equal(clock.runFrame(), 0); }
  assert.equal(renders, 0, 'idle: nothing scheduled');
  assert.equal(loop.framesRendered, 0);
  assert.deepEqual(ov.update(snap), []);
  assert.equal(clock.runFrame(), 0, 'a no-change update schedules nothing');
  const changedSnap = {
    ...snap,
    machines: snap.machines.map((m) => (m.id === 'desktop' ? { ...m, cpu_pct: 10 } : m)),
  };
  assert.deepEqual(ov.update(changedSnap), ['desktop']);
  assert.equal(clock.runUntilIdle(), 1, 'one change, one frame');
  assert.equal(renders, 1);
  for (let i = 0; i < 60; i += 1) { clock.advance(1000); assert.equal(clock.runFrame(), 0); }
  assert.equal(renders, 1, 'back at rest: silence');
  loop.destroy();
});

test('destroy disposes owned geometry and materials once, then refuses updates', () => {
  const ov = createWeatherOverlay(THREE, snap, { rect: RECT });
  let puffDisposes = 0;
  let tintDisposes = 0;
  ov.mesh.geometry.addEventListener('dispose', () => { puffDisposes += 1; });
  ov.tintMesh.geometry.addEventListener('dispose', () => { tintDisposes += 1; });
  ov.destroy();
  ov.destroy();
  assert.equal(puffDisposes, 1);
  assert.equal(tintDisposes, 1);
  assert.throws(() => ov.update(snap), /destroyed/);
});

test('invalid inputs are refused naming the cause, and inputs are never mutated', () => {
  assert.throws(() => createWeatherOverlay(null, snap, { rect: RECT }), /THREE\.InstancedMesh/);
  assert.throws(() => createWeatherOverlay({}, snap, { rect: RECT }), /THREE\.InstancedMesh/);
  assert.throws(() => createWeatherOverlay(THREE, null, { rect: RECT }), /snapshot/);
  assert.throws(() => createWeatherOverlay(THREE, { machines: 'x' }, { rect: RECT }), /machines/);
  assert.throws(() => createWeatherOverlay(THREE, snap, {}), /rect/);
  assert.throws(() => createWeatherOverlay(THREE, snap, { rect: { x: 0, y: 0, w: 0, h: 10 } }), /rect/);
  assert.throws(() => createWeatherOverlay(THREE, fakeSnap([machine('a'), machine('a')]), { rect: RECT }), /duplicate machine id/);
  assert.throws(() => createWeatherOverlay(THREE, fakeSnap([{ region: 'R7', cpu_pct: 1 }]), { rect: RECT }), /id/);
  const before = JSON.stringify(snap);
  const ov = createWeatherOverlay(THREE, snap, { rect: RECT });
  ov.update(snap);
  assert.equal(JSON.stringify(snap), before);
  assert.ok(!weatherSrc.includes('requestAnimationFrame'), 'the piece owns no rAF loop');
  assert.ok(!weatherSrc.includes('setAnimationLoop'), 'the piece owns no rAF loop');
  assert.ok(!weatherSrc.includes('Math.random'), 'placement is deterministic');
});

test('canvas-centred placement follows the layout canvas transform', () => {
  const ov = createWeatherOverlay(THREE, snap, {
    rect: { x: 100, y: 50, w: 200, h: 100 }, canvas: { width: 1200, height: 800 },
  });
  // Rect centre (200,100) lands at world (-400,-300) in a centred 1200x800 canvas.
  assert.deepEqual([ov.tintMesh.position.x, ov.tintMesh.position.z], [-400, -300]);
  const [x, , z] = translationAt(ov.mesh, 0);
  assert.ok(x >= -500 && x <= -300 && z >= -350 && z <= -250, 'puffs inside the centred rect');
});

test('a pure reorder still counts as changed and invalidates the loop once', () => {
  let invalidations = 0;
  const ov = createWeatherOverlay(THREE, snap, { rect: RECT, renderLoop: { invalidate: () => { invalidations += 1; } } });
  const reordered = { ...snap, machines: [...snap.machines].reverse() };
  const changed = ov.update(reordered);
  assert.ok(changed.length > 0, 'reorder rewrites positions even when values are unchanged');
  assert.deepEqual(ov.ids(), reordered.machines.map((m) => m.id));
  assert.equal(invalidations, 1);
  assert.deepEqual(ov.update(reordered), [], 'same order again: nothing changed');
  assert.equal(invalidations, 1);
});

test('puffsPerMachine is honoured at 2 and 12 with puffs inside the rect', () => {
  const ov2 = createWeatherOverlay(THREE, snap, { rect: RECT, puffsPerMachine: 2 });
  assert.equal(ov2.mesh.count, 5 * 2);
  assert.equal(ov2.idAt(1), snap.machines[0].id);
  const ov12 = createWeatherOverlay(THREE, snap, { rect: RECT, puffsPerMachine: 12 });
  assert.equal(ov12.mesh.count, 5 * 12);
  for (let i = 0; i < ov12.mesh.count; i += 1) {
    const [x, , z] = translationAt(ov12.mesh, i);
    assert.ok(x >= RECT.x - 1e-6 && x <= RECT.x + RECT.w + 1e-6 && z >= 0 - 1e-6 && z <= RECT.h + 1e-6, `puff ${i} outside rect at x=${x} z=${z}`);
  }
  const ov64 = createWeatherOverlay(THREE, snap, { rect: RECT, puffsPerMachine: 64 });
  for (let i = 0; i < ov64.mesh.count; i += 1) {
    const [x, , z] = translationAt(ov64.mesh, i);
    assert.ok(x >= RECT.x - 1e-6 && x <= RECT.x + RECT.w + 1e-6 && z >= 0 - 1e-6 && z <= RECT.h + 1e-6, `64-puff ${i} outside rect at x=${x} z=${z}`);
  }
  const saturated = createWeatherOverlay(THREE, fakeSnap([machine('full', { cpu_pct: 100, gpu_pct: 100, ram_free_gb: 0 })]), { rect: RECT, puffsPerMachine: 12 });
  let visible = 0;
  for (let p = 0; p < 12; p += 1) if (scaleAt(saturated.mesh, p)[0] > 0) visible += 1;
  assert.equal(visible, 12, '100% load fills a 12-puff machine');
});

test('a no-reading machine with heat still draws a grey ghost, not the heat tint', () => {
  const s = fakeSnap([machine('ghosthot', { cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null, temp_c: 72 })]);
  const ov = createWeatherOverlay(THREE, s, { rect: RECT });
  assert.equal(ov.weather().machines[0].tint, HEAT_COLORS.hot, 'the reading still carries its heat tint');
  assertColorAt(ov.mesh, 0, HEAT_COLORS[NO_READING], 'ghost puff');
  assert.ok(scaleAt(ov.markerMesh, 0)[0] > 0, 'ring shows');
  assert.equal(visiblePuffs(ov, 0), 1);
});

test('an empty machines region still builds a hidden tint and no instances', () => {
  const ov = createWeatherOverlay(THREE, fakeSnap([]), { rect: RECT });
  assert.equal(ov.machineCount, 0);
  assert.equal(ov.tintMesh.visible, false);
  assert.equal(ov.weather().load_pct, null);
  assert.deepEqual(ov.weather().no_reading_machines, []);
  assert.deepEqual(ov.update(fakeSnap([])), []);
  ov.destroy();
});

test('the puff-per-machine constant exports under its full spelling and sizes the default puffs', () => {
  // Regression (fix row t_2612160752335be5f4): the constant was exported misspelled
  // (PUFS_PER_MACHINE), so a caller importing PUFFS_PER_MACHINE failed to link. On the old piece
  // this whole file fails to load with the link error — that is the RED. The fix is the spelling
  // only: the value and the default-sizing path below are the frozen contract the Suite port reads.
  assert.equal(PUFFS_PER_MACHINE, 6, 'the frozen default the API, bench and README publish');
  assert.ok(Number.isInteger(PUFFS_PER_MACHINE) && PUFFS_PER_MACHINE >= 1 && PUFFS_PER_MACHINE <= 64);
  assert.ok(!weatherSrc.includes('PUFS_PER_MACHINE'), 'the misspelled export name is gone from the piece');
  // The default puff sizing reads the exported constant, never a hardcoded number.
  const prov = provenanceOf(fakeSnap([]));
  const w = machineWeather(machine('d1', { cpu_pct: 46.7, gpu_pct: 0, ram_free_gb: 10, ram_total_gb: 10 }), prov);
  assert.equal(w.cloud_puffs,
    Math.max(1, Math.min(PUFFS_PER_MACHINE, Math.round((w.load_pct / 100) * PUFFS_PER_MACHINE))),
    'cloud_puffs is round(density * PUFFS_PER_MACHINE), clamped to 1..PUFFS_PER_MACHINE');
  // The overlay default allocates and links puff instances through the same constant.
  const ov = createWeatherOverlay(THREE, snap, { rect: RECT });
  assert.equal(ov.mesh.count, 5 * PUFFS_PER_MACHINE);
  for (const [i, id] of ov.ids().entries()) {
    assert.equal(ov.idAt(i * PUFFS_PER_MACHINE), id, `first puff of ${id}`);
    assert.equal(ov.idAt(i * PUFFS_PER_MACHINE + PUFFS_PER_MACHINE - 1), id, `last puff of ${id}`);
  }
  assert.equal(ov.idAt(5 * PUFFS_PER_MACHINE), null);
  ov.destroy();
});

// Phone-review fix row t_261216110522a54d58: a phone seat named the quoted assertion above, claiming
// the identifier `weatherSrc` is undeclared so `node test/weather.test.mjs` crashes with
// `ReferenceError: weatherSrc is not defined` before the suite can verify the rename. Reproduced
// against the landed piece the claim is not real: the identifier resolves to a module-scope const
// (line 17 of this file) holding the piece source text — the same string the three source-scan
// assertions above already read. This test pins why the line is right: it is RED with the
// declaration removed (ReferenceError) and RED if the misspelled export name ever returns.
test('the quoted source-scan line is bound to a declared source string and keeps the misspelled export gone', () => {
  assert.equal(typeof weatherSrc, 'string', 'weatherSrc is a declared module-scope string, not an undeclared identifier');
  assert.ok(weatherSrc.includes('export const PUFFS_PER_MACHINE'), 'the declared string is the piece source with the full spelling');
  assert.ok(!weatherSrc.includes('PUFS_PER_MACHINE'), 'the misspelled export name is gone from the piece');
});
