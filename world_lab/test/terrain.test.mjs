// Tests for piece terrain (world_lab/pieces/terrain/terrain.mjs): deterministic hex terrain per
// region from layout positions, region borders, and roads only between regions that share a row.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import {
  buildTerrain,
  createTerrainLayer,
  hexCountForUnitCount,
  HEXES_PER_UNIT,
  MIN_PATCH_HEXES,
  ROAD_WIDTH,
  TERRAIN_COLORS,
} from '../pieces/terrain/terrain.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const OPTS = { width: 1200, height: 800, seed: 7 };

const byId = (list) => new Map(list.map((x) => [x.id, x]));

/** Hexes of one region, in build order. */
const hexesOf = (terrain, regionId) => terrain.hexes.filter((h) => h.region === regionId);

/** Unit counts per region, counted straight from the snapshot (the test-side oracle). */
function unitCounts(snapshot) {
  const counts = new Map(snapshot.regions.map((r) => [r.id, 0]));
  for (const unit of snapshot.units) counts.set(unit.region, (counts.get(unit.region) ?? 0) + 1);
  return counts;
}

/**
 * The roads the snapshot itself implies, recomputed here independently of the piece:
 * a job joins its owner's unit region to the job's region, a quest joins its assignee's unit
 * region to the quest's region; a pair appears (once, canonically ordered) only when a row
 * actually crosses between two different regions.
 */
function expectedRoads(snapshot) {
  const unitRegion = new Map(snapshot.units.map((u) => [u.id, u.region]));
  const order = new Map(snapshot.regions.map((r, i) => [r.id, i]));
  const edges = new Map();
  const add = (personId, region, field) => {
    const home = unitRegion.get(personId);
    if (!home || !region || home === region) return;
    const [a, b] = order.get(home) < order.get(region) ? [home, region] : [region, home];
    const key = `${a} ${b}`;
    const edge = edges.get(key) ?? { a, b, jobs: 0, quests: 0 };
    edge[field] += 1;
    edges.set(key, edge);
  };
  for (const job of snapshot.jobs ?? []) add(job.owner, job.region, 'jobs');
  for (const quest of snapshot.quests ?? []) add(quest.assignee, quest.region, 'quests');
  return [...edges.values()]
    .map((e) => ({ ...e, shared: e.jobs + e.quests }))
    .sort((x, y) => (order.get(x.a) - order.get(y.a)) || (order.get(x.b) - order.get(y.b)));
}

/** Road geometry vertex count of a merged road mesh (6 vertices per road quad). */
const roadVertexCount = (layer) => (layer.roads ? layer.roads.geometry.getAttribute('position').count : 0);

test('same snapshot and seed give the same terrain twice', () => {
  assert.deepEqual(buildTerrain(snap, OPTS), buildTerrain(snap, OPTS));
  assert.deepEqual(
    buildTerrain(snap, { ...OPTS, seed: 'fixed-string' }),
    buildTerrain(snap, { ...OPTS, seed: 'fixed-string' }),
  );
});

test('a different seed changes elevations', () => {
  const a = buildTerrain(snap, { ...OPTS, seed: 1 });
  const b = buildTerrain(snap, { ...OPTS, seed: 2 });
  assert.ok(
    a.hexes.some((h, i) => h.height !== b.hexes[i].height || h.elevation !== b.hexes[i].elevation),
    'seed changed no elevation',
  );
});

test('every region has a patch of hexes inside its own rect', () => {
  const terrain = buildTerrain(snap, OPTS);
  assert.equal(terrain.regions.length, snap.regions.length);
  for (const region of terrain.regions) {
    const hexes = hexesOf(terrain, region.id);
    assert.ok(hexes.length >= MIN_PATCH_HEXES, `${region.id} patch smaller than the minimum`);
    assert.equal(region.hexes, hexes.length, `${region.id} region hex count disagrees with the hex list`);
    for (const hex of hexes) {
      assert.ok(hex.x >= region.x && hex.x <= region.x + region.w, `${hex.id} centre escapes ${region.id} in x`);
      assert.ok(hex.y >= region.y && hex.y <= region.y + region.h, `${hex.id} centre escapes ${region.id} in y`);
      // the whole pointy-top hex (half-extents sqrt(3)/2*r in x, r in y) stays inside the rect
      assert.ok(hex.x - (Math.sqrt(3) / 2) * hex.radius >= region.x - 1e-9, `${hex.id} hex escapes ${region.id} in x`);
      assert.ok(hex.x + (Math.sqrt(3) / 2) * hex.radius <= region.x + region.w + 1e-9, `${hex.id} hex escapes ${region.id} in x`);
      assert.ok(hex.y - hex.radius >= region.y - 1e-9, `${hex.id} hex escapes ${region.id} in y`);
      assert.ok(hex.y + hex.radius <= region.y + region.h + 1e-9, `${hex.id} hex escapes ${region.id} in y`);
      assert.equal(hex.radius, region.hexRadius, `${hex.id} radius disagrees with its region`);
      assert.ok(hex.radius > 0 && Number.isFinite(hex.height), `${hex.id} has no size or height`);
      assert.ok(hex.elevation >= 0 && hex.elevation < 1, `${hex.id} elevation outside [0, 1)`);
      assert.ok(Object.hasOwn(TERRAIN_COLORS, hex.kind), `${hex.id} kind ${hex.kind} has no colour`);
    }
  }
});

test('hex count per region is derived from its unit count', () => {
  const terrain = buildTerrain(snap, OPTS);
  const counts = unitCounts(snap);
  for (const region of terrain.regions) {
    assert.equal(region.units, counts.get(region.id), `${region.id} unit count`);
    assert.equal(region.hexes, hexCountForUnitCount(counts.get(region.id)), `${region.id} hex count`);
  }
  // the formula itself, at hand-picked counts including the zero-unit floor
  assert.equal(hexCountForUnitCount(0), MIN_PATCH_HEXES);
  assert.equal(hexCountForUnitCount(1), MIN_PATCH_HEXES);
  assert.equal(hexCountForUnitCount(3), 3 * HEXES_PER_UNIT);
  assert.equal(hexCountForUnitCount(20), 20 * HEXES_PER_UNIT);
  assert.equal(hexCountForUnitCount(50), 50 * HEXES_PER_UNIT);
  let previous = -1;
  for (let n = 0; n <= 60; n += 1) {
    const count = hexCountForUnitCount(n);
    assert.ok(count >= previous, `hex count fell at ${n} units`);
    previous = count;
  }
});

test('roads exist only between regions that share a row, with exact weights', () => {
  const terrain = buildTerrain(snap, OPTS);
  const expected = expectedRoads(snap);
  assert.ok(expected.length > 0, 'the real snapshot must imply some roads (oracle sanity)');
  assert.deepEqual(
    terrain.roads.map(({ a, b, shared, jobs, quests }) => ({ a, b, shared, jobs, quests })),
    expected,
  );
  const regionsById = byId(terrain.regions);
  for (const road of terrain.roads) {
    assert.notEqual(road.a, road.b, 'a road joins a region to itself');
    for (const [point, regionId] of [[road.from, road.a], [road.to, road.b]]) {
      const rect = regionsById.get(regionId);
      assert.ok(point.x >= rect.x && point.x <= rect.x + rect.w, `road end outside ${regionId} in x`);
      assert.ok(point.y >= rect.y && point.y <= rect.y + rect.h, `road end outside ${regionId} in y`);
    }
    assert.ok(Number.isFinite(road.heightFrom) && Number.isFinite(road.heightTo), 'road end has no height');
  }
});

test('no shared row means no road (minimal snapshots)', () => {
  const base = {
    regions: snap.regions,
    units: [
      { id: 'u1', region: 'R4' },
      { id: 'u2', region: 'R4' },
    ],
    jobs: [{ id: 'j1', region: 'R4', owner: 'u1' }],
    quests: [{ id: 'q1', region: 'R4', assignee: '' }],
  };
  assert.deepEqual(buildTerrain(base, OPTS).roads, [], 'same-region rows must not draw a road');
  const crossed = {
    ...base,
    jobs: [{ id: 'j1', region: 'R8', owner: 'u1' }],
    quests: [{ id: 'q1', region: 'R8', assignee: 'u2' }],
  };
  const roads = buildTerrain(crossed, OPTS).roads;
  assert.equal(roads.length, 1);
  assert.deepEqual(
    roads.map(({ a, b, shared, jobs, quests }) => ({ a, b, shared, jobs, quests })),
    [{ a: 'R4', b: 'R8', shared: 2, jobs: 1, quests: 1 }],
  );
});

test('every region has a border: four edges matching its layout rect', () => {
  const terrain = buildTerrain(snap, OPTS);
  const regionsById = byId(terrain.regions);
  assert.equal(terrain.borders.length, terrain.regions.length * 4);
  for (const region of terrain.regions) {
    const edges = terrain.borders.filter((e) => e.region === region.id);
    assert.equal(edges.length, 4, `${region.id} border edge count`);
    const rect = regionsById.get(region.id);
    for (const edge of edges) {
      assert.ok(edge.x1 >= rect.x - 1e-9 && edge.x2 <= rect.x + rect.w + 1e-9, `${region.id} border escapes in x`);
      assert.ok(edge.y1 >= rect.y - 1e-9 && edge.y2 <= rect.y + rect.h + 1e-9, `${region.id} border escapes in y`);
    }
    // the four corners of the rect appear among the edge endpoints, so the border closes
    const corners = new Set(edges.flatMap((e) => [`${e.x1},${e.y1}`, `${e.x2},${e.y2}`]));
    for (const [cx, cy] of [
      [rect.x, rect.y], [rect.x + rect.w, rect.y],
      [rect.x, rect.y + rect.h], [rect.x + rect.w, rect.y + rect.h],
    ]) {
      assert.ok(corners.has(`${cx},${cy}`), `${region.id} border missing corner ${cx},${cy}`);
    }
  }
});

test('a minimal snapshot without jobs or quests still builds terrain', () => {
  const terrain = buildTerrain({ units: [{ id: 'a', region: 'R4' }, { id: 'b', region: 'R4' }] }, OPTS);
  assert.deepEqual(terrain.regions.map((r) => r.id), snap.regions.map((r) => r.id));
  assert.deepEqual(terrain.roads, []);
  assert.ok(terrain.hexes.length > 0);
});

test('invalid inputs throw instead of building by guesswork', () => {
  assert.throws(() => hexCountForUnitCount(-1), /unit count/);
  assert.throws(() => hexCountForUnitCount(2.5), /unit count/);
  assert.throws(() => hexCountForUnitCount('three'), /unit count/);
  assert.throws(() => buildTerrain({ units: [{ id: 'x', region: 'R99' }] }, OPTS), /unknown region R99/);
  assert.throws(() => buildTerrain(snap, { width: 0, height: 800 }), /width/);
  assert.throws(() => buildTerrain(snap, { ...OPTS, hexRadius: 0 }), /hexRadius/);
  assert.throws(() => buildTerrain(snap, { ...OPTS, hexRadius: 0.001 }), /lattice/);
  assert.throws(() => buildTerrain({ units: [], jobs: {} }, OPTS), /jobs must be an array/);
  assert.throws(() => createTerrainLayer(null, buildTerrain(snap, OPTS)), /THREE\.InstancedMesh is required/);
  assert.throws(() => createTerrainLayer(THREE, null), /terrain must be an object/);
});

test('the three layer is one InstancedMesh for all hexes plus merged roads and borders', () => {
  const terrain = buildTerrain(snap, OPTS);
  const layer = createTerrainLayer(THREE, terrain);
  assert.equal(layer.count, terrain.hexes.length);
  assert.equal(layer.mesh.count, terrain.hexes.length, 'one InstancedMesh holds every hex');
  assert.ok(layer.mesh.isInstancedMesh);
  assert.equal(roadVertexCount(layer), terrain.roads.length * 6, 'roads are one merged geometry');
  assert.ok(layer.roads.isMesh);
  assert.ok(layer.borders.isLineSegments);
  assert.equal(layer.borders.geometry.getAttribute('position').count, terrain.borders.length * 2);
  assert.ok(layer.drawCalls >= 1 && layer.drawCalls <= 3, `draw calls ${layer.drawCalls} outside 1-3`);
  // scene traversal agrees with the claimed draw-call count (one call per renderable object)
  const scene = new THREE.Scene();
  scene.add(layer.mesh, layer.roads, layer.borders);
  let renderables = 0;
  scene.traverse((obj) => { if (obj.isMesh || obj.isLine) renderables += 1; });
  assert.equal(renderables, layer.drawCalls);
  // every hex instance carries a finite matrix (written, not left zeroed)
  const matrix = new THREE.Matrix4();
  for (let i = 0; i < layer.count; i += 1) {
    layer.mesh.getMatrixAt(i, matrix);
    assert.ok(matrix.elements.every(Number.isFinite), `hex ${i} matrix not finite`);
  }
  layer.dispose();
  layer.dispose(); // a second dispose is a no-op, never a throw
});

test('hex geometry is a hexagonal prism (wider in one axis than the other)', () => {
  const terrain = buildTerrain(snap, OPTS);
  const layer = createTerrainLayer(THREE, terrain);
  layer.mesh.geometry.computeBoundingBox();
  const size = new THREE.Vector3();
  layer.mesh.geometry.boundingBox.getSize(size);
  assert.ok(size.z > size.x, `prism bounding box ${size.x}x${size.z} is not pointy-top`);
  layer.dispose();
});

test('building the layer schedules no frame and owns no loop (nothing draws at rest)', async () => {
  const terrain = buildTerrain(snap, OPTS);
  const scheduled = [];
  const originalRaf = globalThis.requestAnimationFrame;
  globalThis.requestAnimationFrame = (cb) => { scheduled.push(cb); return scheduled.length; };
  try {
    const layer = createTerrainLayer(THREE, terrain);
    assert.equal(typeof layer.tick, 'undefined', 'terrain must not own a render loop');
    assert.equal(typeof layer.render, 'undefined', 'terrain must not render by itself');
    layer.dispose();
    // give anything asynchronously scheduled a macrotask to reveal itself
    await new Promise((resolve) => { setTimeout(resolve, 0); });
  } finally {
    if (originalRaf === undefined) delete globalThis.requestAnimationFrame;
    else globalThis.requestAnimationFrame = originalRaf;
  }
  assert.equal(scheduled.length, 0, 'construction scheduled a frame');
});

test('an empty terrain builds an empty layer and roadWidth sizes the ribbons', () => {
  const empty = createTerrainLayer(THREE, { hexes: [], roads: [], borders: [] });
  assert.equal(empty.mesh, null);
  assert.equal(empty.roads, null);
  assert.equal(empty.borders, null);
  assert.equal(empty.count, 0);
  assert.equal(empty.drawCalls, 0);
  empty.dispose();

  const terrain = buildTerrain(snap, OPTS);
  const narrow = createTerrainLayer(THREE, terrain, { roadWidth: 1 });
  const wide = createTerrainLayer(THREE, terrain, { roadWidth: 12 });
  const span = (layer) => {
    const pos = layer.roads.geometry.getAttribute('position');
    let minX = Infinity;
    let maxX = -Infinity;
    for (let i = 0; i < pos.count; i += 1) {
      minX = Math.min(minX, pos.getX(i));
      maxX = Math.max(maxX, pos.getX(i));
    }
    return maxX - minX;
  };
  assert.ok(span(wide) > span(narrow), 'a wider roadWidth must widen the ribbons');
  assert.throws(() => createTerrainLayer(THREE, terrain, { roadWidth: 0 }), /roadWidth/);
  narrow.dispose();
  wide.dispose();
});

test('an optional scene passed in receives the meshes', () => {
  const terrain = buildTerrain(snap, OPTS);
  const scene = new THREE.Scene();
  const layer = createTerrainLayer(THREE, terrain, { scene });
  const children = new Set(scene.children);
  assert.ok(children.has(layer.mesh), 'scene did not receive the hex mesh');
  assert.ok(children.has(layer.borders), 'scene did not receive the borders');
  if (layer.roads) assert.ok(children.has(layer.roads), 'scene did not receive the roads');
  assert.throws(() => createTerrainLayer(THREE, terrain, { scene: {} }), /scene\.add is required/);
  layer.dispose();
});

test('a road count past the argument limit builds ribbons instead of a RangeError', () => {
  // Phone-review defect (row t_261216081230920b48): the road-weight normaliser spread every
  // road's shared count as function arguments — Math.max(...roads.map((r) => r.shared || 0), 1)
  // — so past the engine's call-argument limit (measured at ~125k-200k roads on node v22.23.5)
  // createTerrainLayer threw a RangeError before it built a single buffer. A world heavier than
  // the snapshot's 18 roads must still build its ribbons, normalised by the true heaviest count.
  const ROADS = 500_000; // past the measured spread band; the million-road case reproduces too
  const HEAVY = 4242; // the unique heaviest shared count, carried by road 0
  // Every road shares these two endpoints, which keeps a half-million-road synthetic world's
  // memory bounded; each road is still a non-degenerate segment, so each one draws its quad.
  const from = { x: 0, y: 0 };
  const to = { x: 900, y: 600 };
  const roads = new Array(ROADS);
  for (let i = 0; i < ROADS; i += 1) {
    roads[i] = { shared: i === 0 ? HEAVY : (i % 500) + 1, from, to, heightFrom: 1, heightTo: 2 };
  }
  const hexes = [{ x: from.x, y: from.y, radius: 4, height: 1, kind: 'mid' }];
  let layer;
  assert.doesNotThrow(() => { layer = createTerrainLayer(THREE, { hexes, roads, borders: [] }); });
  assert.ok(layer.roads, 'past the argument limit the merged roads mesh is still built');
  const pos = layer.roads.geometry.getAttribute('position');
  assert.equal(pos.count, ROADS * 6, 'one quad per road in the merged ribbon geometry');
  // Ribbon width of road i: the distance between its first two vertices (a and b), which sit
  // `half` either side of the road's start point.
  const widthOf = (i) => Math.hypot(
    pos.getX(6 * i) - pos.getX(6 * i + 1),
    pos.getZ(6 * i) - pos.getZ(6 * i + 1),
  );
  const heaviest = widthOf(0);
  assert.ok(
    Math.abs(heaviest - ROAD_WIDTH) < 1e-6,
    `the heaviest ribbon is ${heaviest} wide, not roadWidth ${ROAD_WIDTH}`,
  );
  const light = widthOf(1); // road 1's own shared count, a small fraction of HEAVY
  const expected = ROAD_WIDTH * (0.6 + 0.4 * (roads[1].shared / HEAVY));
  assert.ok(
    Math.abs(light - expected) < 1e-6,
    `road 1's ribbon is ${light} wide, not the normalised ${expected}`,
  );
  assert.ok(light < heaviest, 'the heaviest road does not get the widest ribbon');
  layer.dispose();
});
