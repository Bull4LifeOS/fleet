// Piece terrain: the ground the units stand on — seeded hex terrain per region, the region
// borders, and roads between regions that share work. The NEXT level over pieces/layout (which
// supplies the region rects and unit positions this piece builds on; see README "What it builds on").
//
// Sizing rule (the brief's test): a region's hex count is derived from its unit count,
// `hexCountForUnitCount(n) = max(MIN_PATCH_HEXES, n * HEXES_PER_UNIT)`. The floor is what gives a
// region holding no units (jobs/meters/quests only, e.g. R1/R7/R8/R9 in the snapshot) a patch at
// all: centre hex plus its six neighbours. Hex size starts at DEFAULT_HEX_RADIUS and shrinks per
// region (by 0.85 steps) only until the region's rect can fit the desired count inside its borders.
//
// Roads: a job joins its owner's unit region to the job's own region; a quest joins its
// assignee's unit region to the quest's region. A road exists between two regions only when at
// least one such row crosses between them, and its weight counts those rows. Rows with an empty
// or unknown owner/assignee, or rows whose person already sits in the row's region, draw no road.
//
// Determinism: layout rects are seeded-deterministic upstream, hex centres are a fixed lattice
// sorted centre-out, and elevations come from a seeded integer hash (FNV-1a + mulberry, the
// layout piece's convention) — same snapshot + seed = same terrain on every engine, no Math.random.
//
// Rendering: createTerrainLayer builds buffers only (no renderer, no loop — the host scene owns
// scheduling through pieces/rest and calls invalidate() on change, so at rest this piece draws
// nothing). One InstancedMesh for every hex, one merged Mesh for every road, one LineSegments
// for every border: at most 3 draw calls.
import { layout } from '../layout/layout.mjs';

/** Hexes of ground per unit standing in a region. */
export const HEXES_PER_UNIT = 3;
/** Smallest patch: a centre hex and its six neighbours, so a unit-less region still has ground. */
export const MIN_PATCH_HEXES = 7;
/** Starting hex radius (canvas units); a region shrinks from here only until its patch fits. */
export const DEFAULT_HEX_RADIUS = 28;
/** Ground colours by elevation band. Frozen: the Suite port reads the same values. */
export const TERRAIN_COLORS = Object.freeze({
  low: 0x6f9e4f,
  mid: 0xb5a642,
  high: 0x8d8378,
});
/** Base width of a road ribbon, in canvas units; wider roads carry more shared rows. */
export const ROAD_WIDTH = 4;

const BASE_HEIGHT = 0.5;
const HEIGHT_RANGE = 7.5;
// Hex prisms in the mesh are scaled by this so neighbouring tiles read as separate ground.
const HEX_GAP_SCALE = 0.96;
// Road ribbons float this far above the hex tops at their ends, so they never z-fight a tile.
const ROAD_LIFT = 0.25;
// Borders draw at ground level: the rect outline the hexes sit inside.
const BORDER_Y = 0.05;
const BORDER_COLOR = 0x2b2f36;
const ROAD_COLOR_LOW = 0xd8c58a;
const ROAD_COLOR_HIGH = 0xb46a32;
// Refuse an absurd patch instead of generating hexes without bound (the layout piece's slot cap,
// at this piece's scale).
const MAX_PATCH_HEXES = 1_000_000;
// Cap on lattice points generated for one region before centre-out selection (the layout piece's
// slot-generation cap): a tiny hexRadius on a normal canvas would otherwise generate unbounded
// points before the patch cap above ever applies, so the estimate is refused first.
const MAX_LATTICE_POINTS = 4_000_000;

/**
 * Hexes of ground for a region holding `unitCount` units:
 * `max(MIN_PATCH_HEXES, unitCount * HEXES_PER_UNIT)`. Pure, exported for benches and tests.
 * @param {number} unitCount a non-negative integer
 * @returns {number} the patch size
 */
export function hexCountForUnitCount(unitCount) {
  if (!Number.isInteger(unitCount) || unitCount < 0) {
    throw new TypeError(`terrain: unit count must be a non-negative integer, got ${unitCount}`);
  }
  return Math.max(MIN_PATCH_HEXES, unitCount * HEXES_PER_UNIT);
}

/** Elevation band of an elevation in [0, 1): drives both the named kind and its colour. */
function kindForElevation(elevation) {
  if (elevation < 0.35) return 'low';
  if (elevation < 0.7) return 'mid';
  return 'high';
}

/**
 * One elevation in [0, 1) from (seed, region, row, col), hashed with FNV-1a and a mulberry
 * finaliser over integers only — identical on every engine (the layout piece's jitter convention).
 */
function elevationAt(seedText, regionId, row, col) {
  let hash = 0x811c9dc5;
  const text = `${seedText}${regionId}${row}${col}`;
  for (let i = 0; i < text.length; i += 1) {
    hash ^= text.charCodeAt(i);
    hash = Math.imul(hash, 0x01000193);
  }
  hash = Math.imul(hash ^ (hash >>> 15), hash | 1);
  hash ^= hash + Math.imul(hash ^ (hash >>> 7), hash | 61);
  hash ^= hash >>> 14;
  return (hash >>> 0) / 4294967296;
}

/**
 * Hex centres of a rect at a given radius: a pointy-top lattice (columns sqrt(3)*radius apart,
 * rows 1.5*radius apart, alternate rows offset half a column), centres inset one radius from
 * every border so a whole hex prism sits inside the rect. Depends on the rect and radius only.
 */
function latticePoints(rect, radius) {
  const x0 = rect.x + radius;
  const x1 = rect.x + rect.w - radius;
  const y0 = rect.y + radius;
  const y1 = rect.y + rect.h - radius;
  if (x1 < x0 || y1 < y0) return [];
  const spacingX = Math.sqrt(3) * radius;
  const spacingY = 1.5 * radius;
  const points = [];
  let row = 0;
  for (let cy = y0; cy <= y1 + 1e-9; cy += spacingY, row += 1) {
    const offset = row % 2 === 1 ? spacingX / 2 : 0;
    let col = 0;
    for (let cx = x0 + offset; cx <= x1 + 1e-9; cx += spacingX, col += 1) {
      points.push({ row, col, x: cx, y: cy });
    }
  }
  return points;
}

/**
 * How many lattice points a rect holds at a radius, computed arithmetically (rows of the
 * pointy-top lattice, even/odd column counts) so an absurd lattice is refused before it is
 * generated rather than after.
 */
function latticeEstimate(rect, radius) {
  const x0 = rect.x + radius;
  const x1 = rect.x + rect.w - radius;
  const y0 = rect.y + radius;
  const y1 = rect.y + rect.h - radius;
  if (x1 < x0 || y1 < y0) return 0;
  const spacingX = Math.sqrt(3) * radius;
  const spacingY = 1.5 * radius;
  const rows = Math.floor((y1 - y0) / spacingY + 1e-9) + 1;
  const evenCols = Math.floor((x1 - x0) / spacingX + 1e-9) + 1;
  const oddCols = x0 + spacingX / 2 <= x1
    ? Math.floor((x1 - (x0 + spacingX / 2)) / spacingX + 1e-9) + 1
    : 0;
  return Math.ceil(rows / 2) * evenCols + Math.floor(rows / 2) * oddCols;
}

/**
 * The patch of one region: centre-out lattice points (nearest the rect centre first, ties by
 * row then col — the layout piece's slot order), shrunk from the cap radius by 0.85 steps until
 * the rect fits `desired` hexes. Throws rather than overflowing into a neighbouring region,
 * and throws before generating a lattice over MAX_LATTICE_POINTS.
 */
function patchForRegion(rect, desired, capRadius) {
  if (desired > MAX_PATCH_HEXES) {
    throw new Error(
      `terrain: region ${rect.id} needs ${desired} hexes, over the ${MAX_PATCH_HEXES} patch cap; `
      + 'shrink its unit count or split the region',
    );
  }
  const pointsAt = (r) => {
    const estimate = latticeEstimate(rect, r);
    if (estimate > MAX_LATTICE_POINTS) {
      throw new Error(
        `terrain: region ${rect.id} hex lattice at radius ${r} would hold ~${estimate} points, `
        + `over the ${MAX_LATTICE_POINTS} lattice cap; enlarge hexRadius or shrink the canvas`,
      );
    }
    return latticePoints(rect, r);
  };
  let radius = capRadius;
  let points = pointsAt(radius);
  for (let guard = 0; points.length < desired && guard < 80; guard += 1) {
    radius *= 0.85;
    points = pointsAt(radius);
  }
  if (points.length < desired) {
    throw new Error(
      `terrain: region ${rect.id} needs ${desired} hexes but its rect fits ${points.length} `
      + `at hex radius ${radius}; enlarge the canvas`,
    );
  }
  const centreX = rect.x + rect.w / 2;
  const centreY = rect.y + rect.h / 2;
  points.sort((a, b) => {
    const da = (a.x - centreX) ** 2 + (a.y - centreY) ** 2;
    const db = (b.x - centreX) ** 2 + (b.y - centreY) ** 2;
    return (da - db) || (a.row - b.row) || (a.col - b.col);
  });
  return { radius, points: points.slice(0, desired) };
}

/** A counted collection of the snapshot; missing means empty, present-but-not-an-array is refused. */
function collectionOf(snapshot, coll) {
  const records = snapshot?.[coll];
  if (records === undefined) return [];
  if (!Array.isArray(records)) throw new TypeError(`terrain: snapshot.${coll} must be an array`);
  return records;
}

/** Positive finite option or a refusal naming it, so a bad canvas/radius is never built by guesswork. */
function positiveOption(name, value) {
  if (typeof value !== 'number' || !Number.isFinite(value) || value <= 0) {
    throw new TypeError(`terrain: ${name} must be a positive number, got ${value}`);
  }
  return value;
}

/** Height of the hex nearest a 2D point in one region's patch (the road end's ground level). */
function nearestHexHeight(hexes, x, y) {
  let best = Infinity;
  let height = BASE_HEIGHT;
  for (const hex of hexes) {
    const d = (hex.x - x) ** 2 + (hex.y - y) ** 2;
    if (d < best) {
      best = d;
      height = hex.height;
    }
  }
  return height;
}

/**
 * Build the terrain of a snapshot. Pure: plain data in, plain data out, no DOM, no three.
 *
 * @param {object} snapshot a contract Snapshot (units required; jobs/quests default to empty)
 * @param {object} [options] `{width = 1200, height = 800, seed = 0, hexRadius = DEFAULT_HEX_RADIUS,
 *   unitRadius}` — width/height/seed/unitRadius are forwarded to pieces/layout (unitRadius is
 *   layout's `radius`); hexRadius caps the starting hex size before per-region shrink-to-fit.
 * @returns {{width: number, height: number, seed: *, regions: object[], hexes: object[],
 *   roads: object[], borders: object[]}}
 *   regions: one per layout region, in layout order — the layout rect plus `units` (unit count),
 *     `hexes`/`hexCount` (patch size, from the unit count), `hexRadius` (the fitted radius) and
 *     `centre` (the patch centre, mean of its hex centres). hexes: `{id, region, x, y, row, col,
 *     radius, elevation, height, kind}` in region order, centre-out within a region. roads:
 *     `{a, b, shared, jobs, quests, from, to, heightFrom, heightTo}` sorted by region order, only
 *     for region pairs a row actually crosses. borders: four `{region, x1, y1, x2, y2}` edges
 *     per region, matching its rect.
 */
export function buildTerrain(snapshot, options = {}) {
  if (!snapshot || typeof snapshot !== 'object') throw new TypeError('terrain: snapshot must be an object');
  const opts = options ?? {};
  const width = positiveOption('width', opts.width ?? 1200);
  const height = positiveOption('height', opts.height ?? 800);
  const capRadius = positiveOption('hexRadius', opts.hexRadius ?? DEFAULT_HEX_RADIUS);
  const seed = opts.seed ?? 0;
  const seedText = String(seed);

  // Region rects + validated region membership come from the layout piece — never re-derived here.
  const placed = layout(snapshot, { width, height, seed, radius: opts.unitRadius });
  const jobs = collectionOf(snapshot, 'jobs');
  const quests = collectionOf(snapshot, 'quests');

  const unitCounts = new Map(placed.regions.map((r) => [r.id, 0]));
  for (const unit of snapshot.units) unitCounts.set(unit.region, unitCounts.get(unit.region) + 1);

  const regions = [];
  const hexes = [];
  const borders = [];
  const hexesByRegion = new Map();
  for (const rect of placed.regions) {
    const units = unitCounts.get(rect.id);
    const desired = hexCountForUnitCount(units);
    const { radius, points } = patchForRegion(rect, desired, capRadius);
    const patch = points.map((point, index) => {
      const elevation = elevationAt(seedText, rect.id, point.row, point.col);
      return {
        id: `${rect.id}:${index}`,
        region: rect.id,
        x: point.x,
        y: point.y,
        row: point.row,
        col: point.col,
        radius,
        elevation,
        height: BASE_HEIGHT + elevation * HEIGHT_RANGE,
        kind: kindForElevation(elevation),
      };
    });
    hexes.push(...patch);
    hexesByRegion.set(rect.id, patch);
    const centre = {
      x: patch.reduce((sum, h) => sum + h.x, 0) / patch.length,
      y: patch.reduce((sum, h) => sum + h.y, 0) / patch.length,
    };
    regions.push({
      ...rect,
      units,
      hexes: patch.length,
      hexCount: patch.length,
      hexRadius: radius,
      centre,
    });
    const corners = [
      [rect.x, rect.y],
      [rect.x + rect.w, rect.y],
      [rect.x + rect.w, rect.y + rect.h],
      [rect.x, rect.y + rect.h],
    ];
    for (let i = 0; i < corners.length; i += 1) {
      const [x1, y1] = corners[i];
      const [x2, y2] = corners[(i + 1) % corners.length];
      borders.push({ region: rect.id, x1, y1, x2, y2 });
    }
  }

  // Roads: join each row's person (job owner / quest assignee) to the row's own region.
  const order = new Map(regions.map((r, i) => [r.id, i]));
  const centreOf = new Map(regions.map((r) => [r.id, r.centre]));
  const unitRegion = new Map(snapshot.units.map((u) => [u.id, u.region]));
  const edges = new Map();
  const addRow = (personId, region, field) => {
    if (typeof personId !== 'string' || personId === '') return;
    const home = unitRegion.get(personId);
    if (!home || !order.has(home) || !order.has(region) || home === region) return;
    const [a, b] = order.get(home) < order.get(region) ? [home, region] : [region, home];
    const key = `${a} ${b}`;
    const edge = edges.get(key) ?? { a, b, jobs: 0, quests: 0 };
    edge[field] += 1;
    edges.set(key, edge);
  };
  for (const job of jobs) addRow(job?.owner, job?.region, 'jobs');
  for (const quest of quests) addRow(quest?.assignee, quest?.region, 'quests');
  const roads = [...edges.values()]
    .sort((x, y) => (order.get(x.a) - order.get(y.a)) || (order.get(x.b) - order.get(y.b)))
    .map((edge) => ({
      ...edge,
      shared: edge.jobs + edge.quests,
      from: { ...centreOf.get(edge.a) },
      to: { ...centreOf.get(edge.b) },
      heightFrom: nearestHexHeight(hexesByRegion.get(edge.a), centreOf.get(edge.a).x, centreOf.get(edge.a).y),
      heightTo: nearestHexHeight(hexesByRegion.get(edge.b), centreOf.get(edge.b).x, centreOf.get(edge.b).y),
    }));

  return { width, height, seed, regions, hexes, roads, borders };
}

/**
 * Build the three.js layer over terrain data from buildTerrain. Buffers only: no renderer is
 * created or called, and nothing here schedules a frame — the caller adds the meshes to its
 * scene (or passes `options.scene` to have them added) and redraws on change via pieces/rest.
 *
 * @param {object} THREE the three.js module object (injected so tests and the Suite supply the
 *   same pinned build; only InstancedMesh/Mesh/CylinderGeometry/BufferGeometry/
 *   Float32BufferAttribute/MeshBasicMaterial/LineBasicMaterial/LineSegments/Matrix4/Vector3/
 *   Quaternion/Color are used, plus THREE.DoubleSide when present)
 * @param {object} terrain data from buildTerrain ({hexes, roads, borders})
 * @param {object} [options] `{scene, roadWidth = ROAD_WIDTH}` — when `scene` is given it must
 *   have an `add` method and receives every built object.
 * @returns {{mesh: object|null, roads: object|null, borders: object|null, objects: object[],
 *   count: number, drawCalls: number, dispose: Function}} `mesh` is the one InstancedMesh holding
 *   every hex (null when there are none), `roads` the one merged ribbon mesh (null when there are
 *   no roads), `borders` the one LineSegments (null when there are no borders). `drawCalls` is
 *   the number of renderable objects built (each is a single draw call). 2D (x, y) terrain
 *   coordinates map to 3D (x, height, y).
 */
export function createTerrainLayer(THREE, terrain, options = {}) {
  for (const key of ['InstancedMesh', 'Mesh', 'CylinderGeometry', 'BufferGeometry', 'Float32BufferAttribute',
    'MeshBasicMaterial', 'LineBasicMaterial', 'LineSegments', 'Matrix4', 'Vector3', 'Quaternion', 'Color']) {
    if (!THREE || typeof THREE[key] !== 'function') {
      throw new TypeError(`createTerrainLayer: THREE.${key} is required`);
    }
  }
  if (!terrain || typeof terrain !== 'object') throw new TypeError('createTerrainLayer: terrain must be an object');
  for (const field of ['hexes', 'roads', 'borders']) {
    if (!Array.isArray(terrain[field])) {
      throw new TypeError(`createTerrainLayer: terrain.${field} must be an array`);
    }
  }
  const opts = options ?? {};
  const scene = opts.scene ?? null;
  if (scene !== null && (typeof scene !== 'object' || typeof scene.add !== 'function')) {
    throw new TypeError('createTerrainLayer: scene.add is required when a scene is passed');
  }
  const roadWidth = positiveOption('roadWidth', opts.roadWidth ?? ROAD_WIDTH);

  const objects = [];

  // Hexes: one InstancedMesh. A unit-height, unit-radius hexagonal prism (6 radial segments,
  // a vertex toward +z — pointy-top, matching the lattice) scaled per instance.
  let mesh = null;
  if (terrain.hexes.length > 0) {
    const geometry = new THREE.CylinderGeometry(1, 1, 1, 6);
    // White so instanceColor shows the authored terrain colour unmultiplied.
    const material = new THREE.MeshBasicMaterial({ color: 0xffffff });
    mesh = new THREE.InstancedMesh(geometry, material, terrain.hexes.length);
    const _m = new THREE.Matrix4();
    const _p = new THREE.Vector3();
    const _q = new THREE.Quaternion();
    const _s = new THREE.Vector3();
    const _c = new THREE.Color();
    terrain.hexes.forEach((hex, i) => {
      const flat = hex.radius * HEX_GAP_SCALE;
      _p.set(hex.x, hex.height / 2, hex.y);
      _q.identity();
      _s.set(flat, hex.height, flat);
      _m.compose(_p, _q, _s);
      mesh.setMatrixAt(i, _m);
      _c.setHex(Object.hasOwn(TERRAIN_COLORS, hex.kind) ? TERRAIN_COLORS[hex.kind] : TERRAIN_COLORS.mid);
      mesh.setColorAt(i, _c);
    });
    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    if (typeof mesh.computeBoundingSphere === 'function') mesh.computeBoundingSphere();
    objects.push(mesh);
  }

  // Roads: one merged ribbon BufferGeometry — a quad per road, vertex-coloured by shared weight.
  let roadsMesh = null;
  if (terrain.roads.length > 0) {
    // The heaviest shared count folds in a loop rather than as Math.max arguments: spreading one
    // argument per road hits the engine's call-argument limit with a RangeError past ~125k-200k
    // roads (phone-review row t_261216081230920b48), which killed the whole layer on a world with
    // about a million roads. The loop keeps the old fold's order and coercion (start at 1, then
    // Math.max with every road's count), so the normalisation is unchanged at any road count.
    let maxShared = 1;
    for (const road of terrain.roads) maxShared = Math.max(maxShared, road.shared || 0);
    const low = new THREE.Color(ROAD_COLOR_LOW);
    const high = new THREE.Color(ROAD_COLOR_HIGH);
    const positions = [];
    const colors = [];
    for (const road of terrain.roads) {
      const dx = road.to.x - road.from.x;
      const dz = road.to.y - road.from.y;
      const length = Math.hypot(dx, dz);
      if (length === 0) continue;
      const t = Math.min(1, Math.max(0, (road.shared || 0) / maxShared));
      const half = (roadWidth * (0.6 + 0.4 * t)) / 2;
      const px = (-dz / length) * half;
      const pz = (dx / length) * half;
      const y1 = road.heightFrom + ROAD_LIFT;
      const y2 = road.heightTo + ROAD_LIFT;
      const a = [road.from.x + px, y1, road.from.y + pz];
      const b = [road.from.x - px, y1, road.from.y - pz];
      const c = [road.to.x - px, y2, road.to.y - pz];
      const d = [road.to.x + px, y2, road.to.y + pz];
      const _c = low.clone().lerp(high, t);
      for (const vertex of [a, b, c, a, c, d]) {
        positions.push(...vertex);
        colors.push(_c.r, _c.g, _c.b);
      }
    }
    if (positions.length > 0) {
      const geometry = new THREE.BufferGeometry();
      geometry.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
      geometry.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
      geometry.computeVertexNormals();
      geometry.computeBoundingSphere();
      const material = new THREE.MeshBasicMaterial({
        vertexColors: true,
        side: typeof THREE.DoubleSide === 'number' ? THREE.DoubleSide : undefined,
      });
      roadsMesh = new THREE.Mesh(geometry, material);
      objects.push(roadsMesh);
    }
  }

  // Borders: one LineSegments at ground level, two vertices per rect edge.
  let bordersMesh = null;
  if (terrain.borders.length > 0) {
    const positions = [];
    for (const edge of terrain.borders) {
      positions.push(edge.x1, BORDER_Y, edge.y1, edge.x2, BORDER_Y, edge.y2);
    }
    const geometry = new THREE.BufferGeometry();
    geometry.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    geometry.computeBoundingSphere();
    bordersMesh = new THREE.LineSegments(
      geometry,
      new THREE.LineBasicMaterial({ color: BORDER_COLOR, transparent: true, opacity: 0.6 }),
    );
    objects.push(bordersMesh);
  }

  if (scene) scene.add(...objects);

  let disposed = false;
  /** Release the geometries/materials this layer built. Idempotent; the meshes stay built. */
  function dispose() {
    if (disposed) return;
    disposed = true;
    for (const obj of objects) {
      if (typeof obj.dispose === 'function') obj.dispose();
      obj.geometry?.dispose?.();
      const materials = Array.isArray(obj.material) ? obj.material : [obj.material];
      for (const material of materials) material?.dispose?.();
    }
  }

  return {
    mesh,
    roads: roadsMesh,
    borders: bordersMesh,
    objects,
    get count() { return terrain.hexes.length; },
    get drawCalls() { return objects.length; },
    dispose,
  };
}
