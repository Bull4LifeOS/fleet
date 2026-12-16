// Picking for the world piece: click a unit on the instanced layer.
//
// Two pickers over the same layout, contractually identical answers:
// - `pick` / `pickHit`: three's Raycaster against the InstancedMesh (nearest `instanceId` wins).
// - `makePicker`: a 2D grid over unit positions (XZ cells, each unit registered in every cell its
//   box footprint overlaps) with an exact ray-vs-box slab test per candidate and an early exit once
//   the ray has passed the best hit. It mirrors the axis-aligned translation-only boxes that
//   `buildInstancedMesh` creates, so the candidate test is cheap arithmetic instead of three's
//   per-instance matrix work plus per-triangle Mesh.raycast.
//
// Screen points are NDC (x, y in [-1, 1], y up) — what `Raycaster.setFromCamera` takes — unless
// `{ width, height }` is passed, in which case they are canvas pixels (origin top-left). Both
// pickers accept the same point for the same camera, and both return the unit id or null.
import {
  BoxGeometry,
  InstancedMesh,
  Matrix4,
  MeshBasicMaterial,
  PerspectiveCamera,
  Raycaster,
  Vector2,
  Vector3,
} from 'three';

const _raycaster = new Raycaster();
const _ndc = new Vector2();
const _matrix = new Matrix4();
const _vec = new Vector3();

// --- validation helpers (internal) -------------------------------------------------------------

function finiteNumber(value, name) {
  if (typeof value !== 'number' || !Number.isFinite(value)) {
    throw new TypeError(`${name} must be a finite number`);
  }
  return value;
}

function positiveNumber(value, name) {
  finiteNumber(value, name);
  if (value <= 0) throw new RangeError(`${name} must be > 0`);
  return value;
}

/** Near/far ray range from options, falling back to the given defaults. */
function rangeFrom(options, defaults = {}) {
  const near = options?.near ?? defaults.near ?? 0;
  const far = options?.far ?? defaults.far ?? Infinity;
  if (typeof near !== 'number' || Number.isNaN(near) || near < 0) {
    throw new RangeError('near must be a number >= 0');
  }
  if (typeof far !== 'number' || Number.isNaN(far) || far < near) {
    throw new RangeError('far must be a number >= near');
  }
  return { near, far };
}

/**
 * Validate `[{id, x, y, z}]` positions into parallel arrays. `y`/`z` default to 0 (ground-plane
 * layouts usually give only x/z); ids must be unique non-empty strings because the pickers return
 * them as the answer.
 */
function parsePositions(positions) {
  if (!Array.isArray(positions)) throw new TypeError('positions must be an array of {id, x, y, z}');
  const n = positions.length;
  const ids = new Array(n);
  const xs = new Float64Array(n);
  const ys = new Float64Array(n);
  const zs = new Float64Array(n);
  const seen = new Set();
  for (let i = 0; i < n; i += 1) {
    const p = positions[i];
    if (!p || typeof p !== 'object') throw new TypeError(`positions[${i}] must be an object {id, x, y, z}`);
    if (typeof p.id !== 'string' || p.id.length === 0) {
      throw new TypeError(`positions[${i}].id must be a non-empty string`);
    }
    if (seen.has(p.id)) throw new RangeError(`duplicate position id: ${p.id}`);
    seen.add(p.id);
    ids[i] = p.id;
    xs[i] = finiteNumber(p.x, `positions[${i}].x`);
    ys[i] = p.y === undefined ? 0 : finiteNumber(p.y, `positions[${i}].y`);
    zs[i] = p.z === undefined ? 0 : finiteNumber(p.z, `positions[${i}].z`);
  }
  return { ids, xs, ys, zs, n };
}

/** Validate bare `{x, y, z}` points (no id needed, e.g. for camera framing). */
function parsePoints(points) {
  if (!Array.isArray(points)) throw new TypeError('points must be an array of {x, y, z}');
  return points.map((p, i) => {
    if (!p || typeof p !== 'object') throw new TypeError(`points[${i}] must be an object {x, y, z}`);
    return {
      x: finiteNumber(p.x, `points[${i}].x`),
      y: p.y === undefined ? 0 : finiteNumber(p.y, `points[${i}].y`),
      z: p.z === undefined ? 0 : finiteNumber(p.z, `points[${i}].z`),
    };
  });
}

function boxSizeFrom(options) {
  return options?.size === undefined ? 1 : positiveNumber(options.size, 'size');
}

/**
 * Refresh `node`'s world matrix through its whole ancestor chain, root first. three composes a
 * node's matrixWorld from its parent's matrixWorld, so refreshing only the node itself leaves the
 * ancestor's stale pose in the result: a mesh under a moved group is then tested where the group
 * used to have it (its un-grouped local position), and a headless click aimed at the group's new
 * spot misses or picks the wrong unit. There is no render loop headless, so the picker walks the
 * chain itself instead of relying on one.
 */
function refreshWorldChain(node) {
  const chain = [];
  for (let cur = node; cur; cur = cur.parent) chain.push(cur);
  for (let i = chain.length - 1; i >= 0; i -= 1) chain[i].updateMatrixWorld(true);
}

/** Resolve a click point to NDC, converting canvas pixels when the caller gave a canvas size. */
function resolveNdc(x, y, options) {
  finiteNumber(x, 'x');
  finiteNumber(y, 'y');
  if (options?.width !== undefined || options?.height !== undefined) {
    return ndcFromPixels(x, y, positiveNumber(options.width, 'width'), positiveNumber(options.height, 'height'));
  }
  return { x, y };
}

/** Find the InstancedMesh to pick against: a tagged one (from buildInstancedMesh) wins over any other. */
function findInstancedMesh(root) {
  if (!root || (typeof root !== 'object' && typeof root !== 'function')) {
    throw new TypeError('pick: scene must be a Scene, group or InstancedMesh');
  }
  if (root.isInstancedMesh) return root;
  if (typeof root.traverse !== 'function') {
    throw new TypeError('pick: scene must be a Scene, group or InstancedMesh');
  }
  let fallback = null;
  let tagged = null;
  root.traverse((obj) => {
    if (!obj.isInstancedMesh) return;
    if (obj.userData?.picking) {
      if (!tagged) tagged = obj;
    } else if (!fallback) {
      fallback = obj;
    }
  });
  const mesh = tagged ?? fallback;
  if (!mesh) throw new TypeError('pick: scene contains no InstancedMesh to pick against');
  return mesh;
}

// --- exported helpers --------------------------------------------------------------------------

/**
 * Convert canvas pixel coordinates (origin top-left, y down) to NDC (origin centre, y up).
 * The Suite's click handler has pixels and the canvas size; three's raycaster wants NDC.
 */
export function ndcFromPixels(x, y, width, height) {
  finiteNumber(x, 'x');
  finiteNumber(y, 'y');
  positiveNumber(width, 'width');
  positiveNumber(height, 'height');
  return { x: (x / width) * 2 - 1, y: 1 - (y / height) * 2 };
}

/**
 * Lay units out on a centred square ground grid: sorted by id (so the layout does not depend on
 * feed order), spacing 2 by default, one unit per cell. The contract carries no positions, so the
 * piece owns this layout — every consumer of `layoutForUnits` picks the same units the same way.
 */
export function layoutForUnits(units, options = {}) {
  if (!Array.isArray(units)) throw new TypeError('units must be an array of {id}');
  const spacing = options.spacing === undefined ? 2 : positiveNumber(options.spacing, 'spacing');
  const seen = new Set();
  for (let i = 0; i < units.length; i += 1) {
    const id = units[i]?.id;
    if (typeof id !== 'string' || id.length === 0) throw new TypeError(`units[${i}].id must be a non-empty string`);
    if (seen.has(id)) throw new RangeError(`duplicate unit id: ${id}`);
    seen.add(id);
  }
  const n = units.length;
  if (n === 0) return [];
  const cols = options.cols === undefined ? Math.ceil(Math.sqrt(n)) : options.cols;
  if (!Number.isInteger(cols) || cols < 1) throw new RangeError('cols must be an integer >= 1');
  const rows = Math.ceil(n / cols);
  const offX = ((cols - 1) * spacing) / 2;
  const offZ = ((rows - 1) * spacing) / 2;
  return [...units]
    .sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0))
    .map((u, i) => ({
      id: u.id,
      x: (i % cols) * spacing - offX,
      y: 0,
      z: Math.floor(i / cols) * spacing - offZ,
    }));
}

/**
 * A perspective camera above the points' centre, tilted slightly off vertical (a strategy-game
 * view, and never parallel to the default up vector), framed so every point lies inside the view.
 */
export function cameraFor(points, options = {}) {
  const pts = parsePoints(points);
  const fov = options.fov === undefined ? 50 : finiteNumber(options.fov, 'fov');
  if (fov <= 0 || fov >= 180) throw new RangeError('fov must be between 0 and 180 degrees');
  const aspect = options.aspect === undefined ? 1 : positiveNumber(options.aspect, 'aspect');
  const margin = options.margin === undefined ? 1.15 : positiveNumber(options.margin, 'margin');
  const tilt = options.tilt === undefined ? 0.21 : finiteNumber(options.tilt, 'tilt');
  if (Math.abs(tilt) < 0.01) throw new RangeError('tilt must be at least 0.01 rad off vertical');
  let cx = 0;
  let cy = 0;
  let cz = 0;
  let radius = 1;
  if (pts.length > 0) {
    let minX = Infinity, minY = Infinity, minZ = Infinity;
    let maxX = -Infinity, maxY = -Infinity, maxZ = -Infinity;
    for (const p of pts) {
      minX = Math.min(minX, p.x); maxX = Math.max(maxX, p.x);
      minY = Math.min(minY, p.y); maxY = Math.max(maxY, p.y);
      minZ = Math.min(minZ, p.z); maxZ = Math.max(maxZ, p.z);
    }
    cx = (minX + maxX) / 2;
    cy = (minY + maxY) / 2;
    cz = (minZ + maxZ) / 2;
    radius = Math.max(1, Math.hypot(maxX - minX, maxY - minY, maxZ - minZ) / 2 + 1);
  }
  // Distance at which the bounding sphere fits the tighter of the vertical/horizontal half-FOVs.
  const halfV = (fov * Math.PI) / 360;
  const halfH = Math.atan(Math.tan(halfV) * aspect);
  const distance = (radius / Math.sin(Math.min(halfV, halfH))) * margin;
  const camera = new PerspectiveCamera(
    fov,
    aspect,
    Math.max(0.05, distance * 0.01),
    distance * 5 + radius * 4 + 10,
  );
  camera.position.set(cx, cy + Math.cos(tilt) * distance, cz + Math.sin(tilt) * distance);
  camera.lookAt(cx, cy, cz);
  camera.updateProjectionMatrix();
  camera.updateMatrixWorld(true);
  return camera;
}

/** The NDC screen point a world position projects to — how tests and benches aim clicks at units. */
export function screenPointFor(camera, position) {
  if (!camera || typeof camera.updateMatrixWorld !== 'function') {
    throw new TypeError('screenPointFor: camera is required');
  }
  const p = parsePoints([position])[0];
  camera.updateMatrixWorld(true);
  _vec.set(p.x, p.y, p.z);
  const projected = _vec.project(camera);
  return { x: projected.x, y: projected.y };
}

/**
 * One InstancedMesh of unit boxes over the positions, in the given order, with the ids stored on
 * `userData.ids` so picking can answer a unit id instead of a bare instance number. Matrices are
 * written for every instance (the buffer starts zero-filled), flagged for upload, and the bounding
 * sphere/box are computed — three needs both current for raycasting and culling to be correct.
 * `options.geometry`/`options.material` override the default unit box / basic material.
 */
export function buildInstancedMesh(positions, options = {}) {
  const parsed = parsePositions(positions);
  const size = boxSizeFrom(options);
  const geometry = options.geometry ?? new BoxGeometry(size, size, size);
  const material = options.material ?? new MeshBasicMaterial();
  const mesh = new InstancedMesh(geometry, material, parsed.n);
  for (let i = 0; i < parsed.n; i += 1) {
    mesh.setMatrixAt(i, _matrix.makeTranslation(parsed.xs[i], parsed.ys[i], parsed.zs[i]));
  }
  mesh.instanceMatrix.needsUpdate = true;
  if (parsed.n > 0) {
    mesh.computeBoundingSphere();
    mesh.computeBoundingBox();
  }
  mesh.userData.picking = true;
  mesh.userData.ids = [...parsed.ids];
  mesh.userData.size = size;
  mesh.updateMatrixWorld(true);
  return mesh;
}

// --- raycast picker ----------------------------------------------------------------------------

/**
 * The nearest hit under a click point: `{ id, instanceId, distance, point }`, or null.
 * `id` is the unit id when the mesh carries ids (see buildInstancedMesh), else the numeric
 * instanceId. There is no render loop headless, so the camera's world matrix is refreshed here and
 * the mesh's is refreshed through its whole ancestor chain — a stale matrixWorld would silently
 * pick against last frame's pose, and refreshing the mesh node alone would pick a unit under a
 * moved group at the group's old pose instead of its own.
 */
export function pickHit(scene, camera, x, y, options = {}) {
  if (!camera || typeof camera.updateMatrixWorld !== 'function') {
    throw new TypeError('pick: camera is required');
  }
  const mesh = findInstancedMesh(scene);
  const ndc = resolveNdc(x, y, options);
  const { near, far } = rangeFrom(options);
  _raycaster.near = near;
  _raycaster.far = far;
  _ndc.set(ndc.x, ndc.y);
  camera.updateMatrixWorld(true);
  refreshWorldChain(mesh);
  _raycaster.setFromCamera(_ndc, camera);
  const hits = _raycaster.intersectObject(mesh, false);
  if (hits.length === 0) return null;
  const hit = hits[0];
  const ids = mesh.userData?.ids;
  return {
    id: Array.isArray(ids) ? ids[hit.instanceId] : hit.instanceId,
    instanceId: hit.instanceId,
    distance: hit.distance,
    point: { x: hit.point.x, y: hit.point.y, z: hit.point.z },
  };
}

/** The unit id under a click point, or null when the click hits no unit. See pickHit. */
export function pick(scene, camera, x, y, options = {}) {
  const hit = pickHit(scene, camera, x, y, options);
  return hit ? hit.id : null;
}

// --- fast grid picker --------------------------------------------------------------------------

/**
 * Build the fast picker over `[{id, x, y, z}]` positions.
 *
 * A 2D grid over the XZ ground plane: each unit is registered in every cell its box footprint
 * (centre ± size/2) overlaps, so a ray only tests the boxes of the cells it actually crosses.
 * Candidates get the exact ray-vs-box slab test the box geometry would produce, and the walk
 * stops once the next cell boundary lies past the best hit — the answer is the same nearest id
 * the raycast returns, at a cost that grows with cells crossed, not with unit count.
 *
 * Options: `size` (box size the slab test replicates, default 1 — must match the InstancedMesh
 * geometry), `cellSize` (default: sized from layout density, at least half a box), `near`/`far`
 * (default ray range, overridable per click).
 *
 * Returns `{ pick(camera, x, y, options?), pickRay(origin, direction), size, ids, cellSize, boxSize }`
 * where `size` is the unit count. `pickRay` takes plain `{x, y, z}` vectors (direction need not be
 * normalised) and returns `{ id, distance }` or null; it exists for benches and non-camera rays.
 * The picker copies the positions: later edits to the caller's array do not move its units.
 */
export function makePicker(positions, options = {}) {
  const parsed = parsePositions(positions);
  const { ids, xs, ys, zs, n } = parsed;
  const boxSize = boxSizeFrom(options);
  const half = boxSize / 2;
  const defaults = rangeFrom(options);

  // Scene footprint bounds (all box footprints, for the XZ clip) and the grid.
  let minX = Infinity, minZ = Infinity, maxX = -Infinity, maxZ = -Infinity;
  for (let i = 0; i < n; i += 1) {
    minX = Math.min(minX, xs[i] - half); maxX = Math.max(maxX, xs[i] + half);
    minZ = Math.min(minZ, zs[i] - half); maxZ = Math.max(maxZ, zs[i] + half);
  }
  let cellSize;
  if (options.cellSize === undefined) {
    if (n === 0) {
      cellSize = boxSize;
    } else {
      const area = Math.max(0, (maxX - minX) * (maxZ - minZ));
      cellSize = Math.max(boxSize / 2, Math.sqrt(area / n) || boxSize);
    }
  } else {
    cellSize = positiveNumber(options.cellSize, 'cellSize');
  }

  const grid = new Map();
  for (let i = 0; i < n; i += 1) {
    const cx0 = Math.floor((xs[i] - half) / cellSize);
    const cx1 = Math.floor((xs[i] + half) / cellSize);
    const cz0 = Math.floor((zs[i] - half) / cellSize);
    const cz1 = Math.floor((zs[i] + half) / cellSize);
    for (let cx = cx0; cx <= cx1; cx += 1) {
      for (let cz = cz0; cz <= cz1; cz += 1) {
        const key = `${cx},${cz}`;
        let bucket = grid.get(key);
        if (!bucket) {
          bucket = [];
          grid.set(key, bucket);
        }
        bucket.push(i);
      }
    }
  }
  const maxCells = n === 0
    ? 0
    : Math.ceil((maxX - minX) / cellSize) + Math.ceil((maxZ - minZ) / cellSize) + 4;

  // Exact ray-vs-AABB slab test for unit i: entry t, or NaN on a miss. Ray must be normalised.
  function slab(i, ox, oy, oz, dx, dy, dz, near, far) {
    let tmin = -Infinity;
    let tmax = Infinity;
    let d = dx; let o = ox; let lo = xs[i] - half; let hi = xs[i] + half;
    if (Math.abs(d) < 1e-12) {
      if (o < lo || o > hi) return NaN;
    } else {
      let t1 = (lo - o) / d;
      let t2 = (hi - o) / d;
      if (t1 > t2) { const tmp = t1; t1 = t2; t2 = tmp; }
      if (t1 > tmin) tmin = t1;
      if (t2 < tmax) tmax = t2;
      if (tmax < tmin) return NaN;
    }
    d = dy; o = oy; lo = ys[i] - half; hi = ys[i] + half;
    if (Math.abs(d) < 1e-12) {
      if (o < lo || o > hi) return NaN;
    } else {
      let t1 = (lo - o) / d;
      let t2 = (hi - o) / d;
      if (t1 > t2) { const tmp = t1; t1 = t2; t2 = tmp; }
      if (t1 > tmin) tmin = t1;
      if (t2 < tmax) tmax = t2;
      if (tmax < tmin) return NaN;
    }
    d = dz; o = oz; lo = zs[i] - half; hi = zs[i] + half;
    if (Math.abs(d) < 1e-12) {
      if (o < lo || o > hi) return NaN;
    } else {
      let t1 = (lo - o) / d;
      let t2 = (hi - o) / d;
      if (t1 > t2) { const tmp = t1; t1 = t2; t2 = tmp; }
      if (t1 > tmin) tmin = t1;
      if (t2 < tmax) tmax = t2;
      if (tmax < tmin) return NaN;
    }
    if (tmax < 0 || tmax < near || tmin > far) return NaN;
    return tmin < 0 ? 0 : tmin;
  }

  // Walk the XZ cells the ray crosses (clipped to the footprint bounds), testing each candidate.
  function traceRay(ox, oy, oz, dx, dy, dz, near, far) {
    if (n === 0) return null;
    // Clip the ray's XZ projection to the scene footprint slab.
    let tEnter = -Infinity;
    let tExit = Infinity;
    if (Math.abs(dx) < 1e-12) {
      if (ox < minX || ox > maxX) return null;
    } else {
      let t1 = (minX - ox) / dx;
      let t2 = (maxX - ox) / dx;
      if (t1 > t2) { const tmp = t1; t1 = t2; t2 = tmp; }
      if (t1 > tEnter) tEnter = t1;
      if (t2 < tExit) tExit = t2;
      if (tExit < tEnter) return null;
    }
    if (Math.abs(dz) < 1e-12) {
      if (oz < minZ || oz > maxZ) return null;
    } else {
      let t1 = (minZ - oz) / dz;
      let t2 = (maxZ - oz) / dz;
      if (t1 > t2) { const tmp = t1; t1 = t2; t2 = tmp; }
      if (t1 > tEnter) tEnter = t1;
      if (t2 < tExit) tExit = t2;
      if (tExit < tEnter) return null;
    }
    const tStart = Math.max(tEnter, 0, near);
    if (tStart > tExit || tStart > far) return null;

    let cx = Math.floor((ox + dx * tStart) / cellSize);
    let cz = Math.floor((oz + dz * tStart) / cellSize);
    const stepX = dx > 0 ? 1 : dx < 0 ? -1 : 0;
    const stepZ = dz > 0 ? 1 : dz < 0 ? -1 : 0;
    const tDeltaX = stepX === 0 ? Infinity : Math.abs(cellSize / dx);
    const tDeltaZ = stepZ === 0 ? Infinity : Math.abs(cellSize / dz);
    let tMaxX = stepX > 0 ? ((cx + 1) * cellSize - ox) / dx
      : stepX < 0 ? (cx * cellSize - ox) / dx
        : Infinity;
    let tMaxZ = stepZ > 0 ? ((cz + 1) * cellSize - oz) / dz
      : stepZ < 0 ? (cz * cellSize - oz) / dz
        : Infinity;

    let best = -1;
    let bestT = Infinity;
    for (let iter = 0; iter <= maxCells; iter += 1) {
      const bucket = grid.get(`${cx},${cz}`);
      if (bucket) {
        for (let k = 0; k < bucket.length; k += 1) {
          const i = bucket[k];
          const t = slab(i, ox, oy, oz, dx, dy, dz, near, far);
          if (!Number.isNaN(t) && t < bestT) {
            bestT = t;
            best = i;
          }
        }
      }
      const nextT = Math.min(tMaxX, tMaxZ);
      if (nextT > tExit) break;
      if (best >= 0 && nextT > bestT) break;
      if (tMaxX < tMaxZ) {
        cx += stepX;
        tMaxX += tDeltaX;
      } else if (tMaxZ < tMaxX) {
        cz += stepZ;
        tMaxZ += tDeltaZ;
      } else {
        cx += stepX;
        cz += stepZ;
        tMaxX += tDeltaX;
        tMaxZ += tDeltaZ;
      }
    }
    return best >= 0 ? { id: ids[best], distance: bestT } : null;
  }

  function rayVector(v, name) {
    if (!v || typeof v !== 'object') throw new TypeError(`${name} must be an {x, y, z} vector`);
    return {
      x: finiteNumber(v.x, `${name}.x`),
      y: v.y === undefined ? 0 : finiteNumber(v.y, `${name}.y`),
      z: v.z === undefined ? 0 : finiteNumber(v.z, `${name}.z`),
    };
  }

  return {
    /**
     * The unit id under a click point for this camera, or null. The ray itself is built with
     * three's own setFromCamera (via the shared scratch raycaster), so both pickers cast
     * exactly the same ray; only the candidate search differs.
     */
    pick(camera, x, y, options = {}) {
      if (!camera || typeof camera.updateMatrixWorld !== 'function') {
        throw new TypeError('picker.pick: camera is required');
      }
      const ndc = resolveNdc(x, y, options);
      const { near, far } = rangeFrom(options, defaults);
      _ndc.set(ndc.x, ndc.y);
      camera.updateMatrixWorld(true);
      _raycaster.setFromCamera(_ndc, camera);
      const { origin, direction } = _raycaster.ray;
      const hit = traceRay(
        origin.x, origin.y, origin.z,
        direction.x, direction.y, direction.z,
        near, far,
      );
      return hit ? hit.id : null;
    },
    /** Pick along an explicit ray: `{ id, distance }` for the nearest unit, or null. */
    pickRay(origin, direction) {
      const o = rayVector(origin, 'origin');
      const d = rayVector(direction, 'direction');
      const len = Math.hypot(d.x, d.y, d.z);
      if (len === 0) return null;
      return traceRay(o.x, o.y, o.z, d.x / len, d.y / len, d.z / len, defaults.near, defaults.far);
    },
    size: n,
    ids: Object.freeze([...ids]),
    cellSize,
    boxSize,
  };
}
