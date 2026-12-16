// The three.js face of roadflow: one InstancedMesh of spheres, one per live pulse, placed on
// its road by flow.positionAt. Mirrors the units piece pattern: THREE is injected (the Suite
// supplies the same pinned build), building/reading the buffers needs no renderer or GPU, and
// the caller owns the scene and the render loop — this layer schedules nothing, so at rest it
// draws mesh.count === 0 instances and the world draws nothing. A merged pulse reads bigger:
// its sphere scales by pulseScaleForCount(count) so a road carrying a storm is visibly heavier.
import { pulseScaleForCount } from './roadflow.mjs';

/** Default merged-pulse colour (a bright flow cyan). */
export const DEFAULT_COLOR = 0x7fd4ff;
/** Default live-pulse capacity of the instanced buffer. */
export const DEFAULT_CAPACITY = 256;

/**
 * Build the pulse layer over a road flow.
 *
 * @param {object} THREE the three.js module object (injected so tests and the Suite supply the
 *   same pinned build; only InstancedMesh/SphereGeometry/MeshBasicMaterial/Matrix4/Vector3/
 *   Quaternion are used)
 * @param {object} flow a flow from createRoadFlow (tick/positionAt/pulseScaleForCount surface)
 * @param {object} [options]
 * @param {number} [options.capacity=256] max live pulses drawn; exceeding it throws RangeError
 * @param {number} [options.radius=0.5] base sphere radius (unit sphere scaled by radius*count-scale)
 * @param {number} [options.color=0x7fd4ff] pulse colour
 * @param {Function} [options.toVector3] map a flow {x,y} to a THREE.Vector3; default keeps the
 *   layout canvas plane (x, y, 0). A Suite ground-plane scene passes e.g. (p) => new Vector3(p.x, 0, p.y).
 * @param {object} [options.scene] when given (anything with an `add` method), the mesh is added
 *   to it at construction — the scene-passed-in form; omit it and add `mesh` yourself.
 * @returns {{mesh: object, sync: Function, dispose: Function}} sync(atMs) draws the live pulses
 *   at atMs and returns how many instances it drew (0 at rest); dispose releases GL resources.
 *   sync advances the flow clock via tick first (even when it then refuses on capacity), and
 *   sync after dispose throws.
 */
export function createRoadPulseLayer(THREE, flow, options = {}) {
  for (const key of ['InstancedMesh', 'SphereGeometry', 'MeshBasicMaterial', 'Matrix4', 'Vector3', 'Quaternion']) {
    if (!THREE || typeof THREE[key] !== 'function') {
      throw new TypeError(`createRoadPulseLayer: THREE.${key} is required`);
    }
  }
  if (!flow || typeof flow.tick !== 'function' || typeof flow.positionAt !== 'function') {
    throw new TypeError('createRoadPulseLayer: flow must be a roadflow flow (tick/positionAt)');
  }
  if (!options || typeof options !== 'object' || Array.isArray(options)) throw new TypeError('createRoadPulseLayer: options must be an object');
  const capacity = options.capacity === undefined ? DEFAULT_CAPACITY : options.capacity;
  const radius = options.radius === undefined ? 0.5 : options.radius;
  const color = options.color === undefined ? DEFAULT_COLOR : options.color;
  const toVector3 = options.toVector3 === undefined
    ? (p) => new THREE.Vector3(p.x, p.y, 0)
    : options.toVector3;
  if (!Number.isInteger(capacity) || capacity < 1) throw new TypeError('createRoadPulseLayer: capacity must be a positive integer');
  if (typeof radius !== 'number' || !Number.isFinite(radius) || radius <= 0) throw new TypeError('createRoadPulseLayer: radius must be a finite number > 0');
  if (typeof toVector3 !== 'function') throw new TypeError('createRoadPulseLayer: toVector3 must be a function');
  const scene = options.scene === undefined ? null : options.scene;
  if (scene !== null && (typeof scene !== 'object' || typeof scene.add !== 'function')) {
    throw new TypeError('createRoadPulseLayer: options.scene must have an add method');
  }

  const geometry = new THREE.SphereGeometry(1, 12, 8); // unit sphere; per-instance scale carries radius
  const material = new THREE.MeshBasicMaterial({ color });
  const mesh = new THREE.InstancedMesh(geometry, material, capacity);
  mesh.count = 0;
  if (scene) scene.add(mesh);
  mesh.frustumCulled = false; // instances move every frame; never cull by the base geometry bounds
  if (mesh.instanceMatrix && typeof mesh.instanceMatrix.setUsage === 'function' && THREE.DynamicDrawUsage) {
    mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  }

  const matrix = new THREE.Matrix4();
  const quaternion = new THREE.Quaternion();
  const scaleVec = new THREE.Vector3();
  let disposed = false;

  function sync(atMs) {
    if (disposed) throw new Error('createRoadPulseLayer: sync on a disposed layer');
    const live = flow.tick(atMs);
    if (live.length > capacity) {
      throw new RangeError(`createRoadPulseLayer: ${live.length} live pulses exceed capacity ${capacity}`);
    }
    for (let i = 0; i < live.length; i += 1) {
      const at = flow.positionAt(live[i], atMs);
      if (!at) throw new TypeError('createRoadPulseLayer: flow needs positions to draw pulses (pass positions to createRoadFlow)');
      const s = radius * pulseScaleForCount(live[i].count);
      scaleVec.set(s, s, s);
      matrix.compose(toVector3(at), quaternion, scaleVec);
      mesh.setMatrixAt(i, matrix);
    }
    mesh.count = live.length;
    if (mesh.instanceMatrix) mesh.instanceMatrix.needsUpdate = true;
    return live.length;
  }

  function dispose() {
    if (disposed) return;
    disposed = true;
    geometry.dispose();
    material.dispose();
    if (typeof mesh.dispose === 'function') mesh.dispose();
  }

  return { mesh, sync, dispose };
}
