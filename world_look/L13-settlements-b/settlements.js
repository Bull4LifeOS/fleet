/**
 * L13 look piece: settlements.
 *
 * A village-scattered settlement built entirely in code: a walled town core (plaza,
 * ring road, hall, well, market stalls, a lantern pole) with, around it, one cluster
 * of small houses per agent of the region, a farm field in the gap between clusters,
 * and a watchtower on the town wall. Every house carries two windows; the windows of
 * a working agent's cluster are lit warm gold, the rest stay dark glass. Nothing here
 * is hub data, global state or network I/O: every visible number comes from
 * `setData(data)`, and the layout is a seeded scatter (no `Math.random`).
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 * Data shape: `{ agents: n, working: n }`.
 *
 * What the numbers look like on screen:
 *   agents  -> the number of house clusters around the core (HOUSES_PER_AGENT = 6
 *              houses each), plus one farm field and one watchtower per cluster;
 *   working -> the share of clusters whose windows are lit. `working` may be
 *              fractional: a part-lit cluster shows part of its windows alight.
 *              The plaza lantern pole burns brighter as that share grows.
 *
 * Placement: the piece sits at one point on a planet of radius 1, given by
 * `opts = { lat, lon, scale }`; it is about 0.11 across and never wider than 0.12.
 * Houses and windows turn to face the camera, so the still reads from any angle.
 */
import {
  AdditiveBlending,
  BoxGeometry,
  BufferGeometry,
  Color,
  ConeGeometry,
  CylinderGeometry,
  DoubleSide,
  Float32BufferAttribute,
  Group,
  InstancedBufferAttribute,
  InstancedMesh,
  Mesh,
  MeshStandardMaterial,
  OctahedronGeometry,
  Object3D,
  PlaneGeometry,
  Quaternion,
  ShaderMaterial,
  TorusGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;

/** Houses per agent of the region. */
export const HOUSES_PER_AGENT = 6;
/** Windows on the front face of one house. */
export const WINDOWS_PER_HOUSE = 2;
/** Largest agent count the demo plants; the meshes are sized for it. */
export const MAX_AGENTS = 28;
/** Seconds the "lights coming on" sweep runs after a data change. */
export const SETTLE_TIME = 0.9;

/** Radius of the paved town plaza. */
const CORE_RADIUS = 0.0155;
/** Radius of the ring road around the plaza. */
const RING_ROAD_R = 0.0192;
/** Radius of the town wall (the piece's outer edge). */
const WALL_R = 0.0558;
/** Radius of the grass clearing the settlement sits on. */
const CLEARING_R = 0.065;
/** Most radial lanes from the plaza out to the wall gates. */
const LANES_MAX = 8;
/** Cluster-centre ring: inner edge (next to the plaza) and outer edge. */
const SPREAD_MIN = 0.0285;
const SPREAD_MAX = 0.0465;
/** Radius of the house ring inside one cluster. */
const CLUSTER_R = 0.0044;

const HOUSE_W = 0.0027;
const HOUSE_H = 0.0029;
const HOUSE_D = 0.0030;
const ROOF_H = 0.0018;
const CHIMNEY_H = 0.0014;
const WINDOW_W = 0.00075;
const WINDOW_H = 0.00095;
const GLOW_SCALE = 3.6;
const TOWER_H = 0.0125;
const STALLS_MAX = 6;

/** Wall plaster tints (one InstancedMesh each, so one draw call per tint). */
const WALL_TINTS = [0xd9c6a3, 0xc79a6a, 0xa9a294];
/** Roof tints. */
const ROOF_TINTS = [0x9d4a30, 0x5b4640];
/** Warm golden key-art light, shared with the demo page. */
const LIT_WINDOW = new Color(0xffd489);
const DARK_WINDOW = new Color(0x241d18);
const GLOW_COLOR = new Color(0xffb347);
const GRASS_COLOR = 0x6d7a42;

const WINDOW_VERTEX = `
  attribute float aLit;
  attribute float aDelay;
  uniform float uFade;
  varying float vMix;
  varying float vPhase;
  void main() {
    float on = clamp(uFade * 1.35 - aDelay, 0.0, 1.0);
    vMix = mix(0.075, 1.0, on * clamp(aLit, 0.0, 1.0));
    vPhase = aDelay * 17.0;
    // The same shader draws the instanced windows and the single plaza lantern,
    // so the instance matrix is optional here.
    #ifdef USE_INSTANCING
      mat4 iMatrix = instanceMatrix;
    #else
      mat4 iMatrix = mat4(1.0);
    #endif
    vec4 mv = modelViewMatrix * iMatrix * vec4(position, 1.0);
    gl_Position = projectionMatrix * mv;
  }
`;

const WINDOW_FRAGMENT = `
  uniform vec3 uDark;
  uniform vec3 uLit;
  uniform float uTime;
  uniform float uBreathe;
  varying float vMix;
  varying float vPhase;
  void main() {
    vec3 col = mix(uDark, uLit, clamp(vMix, 0.0, 1.0));
    float flicker = 1.0 + uBreathe * 0.14 * sin(uTime * 2.6 + vPhase);
    gl_FragColor = vec4(col * flicker, 1.0);
  }
`;

const GLOW_FRAGMENT = `
  uniform vec3 uColor;
  uniform float uStrength;
  uniform float uTime;
  uniform float uBreathe;
  varying float vMix;
  varying float vPhase;
  void main() {
    float lit = clamp(vMix, 0.0, 1.0);
    float flicker = 1.0 + uBreathe * 0.14 * sin(uTime * 2.6 + vPhase);
    gl_FragColor = vec4(uColor * lit * lit * uStrength * flicker, 1.0);
  }
`;

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

/** Small deterministic PRNG (mulberry32): the scatter seed, never Math.random. */
function mulberry32(seed) {
  let a = seed >>> 0;
  return function next() {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Rotate a point on the local ground plane by `yaw` radians about local +Y. */
function turn(x, z, yaw) {
  const c = Math.cos(yaw);
  const s = Math.sin(yaw);
  return [x * c + z * s, -x * s + z * c];
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches L3/L7). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Parse the region row into the numbers the settlement draws.
 *
 * `agents` is clamped to [0, MAX_AGENTS] and rounded to a whole cluster count;
 * `working` is clamped to [0, agents] and may stay fractional, so `whole` is the
 * number of fully lit clusters and `partial` the lit share of the next one.
 * `houses` is agents * HOUSES_PER_AGENT, `windows` is houses * WINDOWS_PER_HOUSE,
 * `litWindows` counts the alight ones, and `share` is working/agents.
 */
export function parseSettlement(data) {
  const row = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  const num = (v) => {
    const n = v === null || v === undefined || v === '' ? 0 : Number(v);
    return Number.isFinite(n) ? n : 0;
  };
  const agents = clamp(Math.round(num(row.agents)), 0, MAX_AGENTS);
  const working = clamp(num(row.working), 0, agents);
  const whole = Math.floor(working);
  const partial = working - whole;
  const houses = agents * HOUSES_PER_AGENT;
  const windows = houses * WINDOWS_PER_HOUSE;
  const litWindows = Math.round(working * HOUSES_PER_AGENT * WINDOWS_PER_HOUSE);
  const share = agents > 0 ? clamp(working / agents, 0, 1) : 0;
  return {
    agents,
    working,
    whole,
    partial,
    houses,
    windows,
    litWindows,
    darkWindows: windows - litWindows,
    share,
    farms: agents,
    towers: agents,
    stalls: Math.min(agents, STALLS_MAX),
  };
}

/**
 * Scatter one settlement on the local ground plane and return every placement.
 *
 * The cluster centres follow a golden-angle (Vogel) spiral between SPREAD_MIN and
 * SPREAD_MAX so the village spreads as `agents` grows, each jittered by the seeded
 * PRNG. Each cluster owns HOUSES_PER_AGENT houses on a small ring, one window pair
 * per house on the face turned toward `bias` (the camera direction in local
 * space), one farm field in the angular gap toward the next cluster, and one
 * watchtower on the town wall. Pure function: same input, same layout.
 */
export function layoutSettlement(data, seed = 0x5eed137, bias = [1, 0]) {
  const s = parseSettlement(data);
  const rng = mulberry32(seed);
  const biasLen = Math.hypot(bias[0], bias[1]) || 1;
  const bX = bias[0] / biasLen;
  const bZ = bias[1] / biasLen;
  const faceYaw = Math.atan2(bX, bZ);

  const clusters = [];
  const houses = [];
  const windows = [];
  const farms = [];
  const towers = [];

  const angleOf = (i) => i * 2.399963229728653 + (rng() - 0.5) * 0.5;
  for (let i = 0; i < s.agents; i++) {
    const t = (i + 0.6) / Math.max(1, s.agents);
    const radius = SPREAD_MIN + (SPREAD_MAX - SPREAD_MIN) * Math.sqrt(t) + (rng() - 0.5) * 0.002;
    const angle = angleOf(i);
    const cx = Math.cos(angle) * radius;
    const cz = Math.sin(angle) * radius;
    const lit = clamp(s.whole - i, 0, 1) + (i === s.whole ? s.partial : 0);
    clusters.push({ x: cx, z: cz, angle, radius, lit: clamp(lit, 0, 1) });

    // Houses on a small ring, each turned (mostly) toward the camera.
    for (let k = 0; k < HOUSES_PER_AGENT; k++) {
      const ha = angle + (k * TAU) / HOUSES_PER_AGENT + (rng() - 0.5) * 0.35;
      const hr = CLUSTER_R * (0.82 + rng() * 0.36);
      const hx = cx + Math.cos(ha) * hr;
      const hz = cz + Math.sin(ha) * hr;
      const yaw = faceYaw + (rng() - 0.5) * 1.1;
      const scale = 0.88 + rng() * 0.3;
      const tint = Math.floor(rng() * WALL_TINTS.length) % WALL_TINTS.length;
      const roofTint = Math.floor(rng() * ROOF_TINTS.length) % ROOF_TINTS.length;
      houses.push({ x: hx, z: hz, yaw, scale, tint, roofTint, delay: rng() });

      for (let w = 0; w < WINDOWS_PER_HOUSE; w++) {
        const side = w === 0 ? -1 : 1;
        const off = side * HOUSE_W * 0.27;
        const [wx, wz] = turn(off, HOUSE_D / 2 + 0.00006, yaw);
        windows.push({
          x: hx + wx,
          z: hz + wz,
          yaw,
          lit,
          delay: rng(),
        });
      }
    }

    // Farm field in the gap toward the next cluster.
    const nextAngle = s.agents > 1 ? angleOf((i + 1) % s.agents) : angle + 0.6;
    const mid = angle + (((nextAngle - angle + Math.PI * 3) % TAU) - Math.PI) * 0.5;
    const fr = radius * 0.94 + 0.0042;
    farms.push({
      x: Math.cos(mid) * fr,
      z: Math.sin(mid) * fr,
      yaw: mid + Math.PI / 2 + (rng() - 0.5) * 0.25,
      w: 0.0062 + rng() * 0.0016,
      d: 0.0048 + rng() * 0.0014,
      delay: rng(),
    });

    // Watchtower on the town wall at the cluster's angle.
    towers.push({
      x: Math.cos(angle) * (SPREAD_MAX + 0.0072),
      z: Math.sin(angle) * (SPREAD_MAX + 0.0072),
      lit,
      delay: rng(),
    });
  }

  const stalls = [];
  for (let i = 0; i < s.stalls; i++) {
    const a = (i * TAU) / Math.max(1, s.stalls) + 0.2;
    const r = CORE_RADIUS * 0.72;
    stalls.push({ x: Math.cos(a) * r, z: Math.sin(a) * r, yaw: a + Math.PI / 2 });
  }

  // Radial lanes from the ring road out to the wall gates: the road count grows
  // with the population, so a viewer reads the size from the lanes too.
  const lanes = [];
  const laneCount = clamp(4 + Math.floor(s.agents / 5), 4, LANES_MAX);
  for (let i = 0; i < laneCount; i++) {
    const a = (i * TAU) / laneCount + 0.15;
    lanes.push({ angle: a, radius: (RING_ROAD_R + WALL_R) / 2 });
  }

  // A ring of trees on the clearing's rim, one per cluster.
  const trees = [];
  for (let i = 0; i < s.agents; i++) {
    const a = angleOf(i) + 0.5;
    const r = WALL_R + 0.0075;
    trees.push({
      x: Math.cos(a) * r,
      z: Math.sin(a) * r,
      scale: 0.75 + rng() * 0.55,
      yaw: rng() * TAU,
      delay: rng(),
    });
  }

  return {
    ...s,
    clusters,
    houses,
    windows,
    farms,
    towers,
    stalls,
    lanes,
    trees,
    faceYaw,
    core: { plazaR: CORE_RADIUS, ringR: RING_ROAD_R, wallR: WALL_R, clearingR: CLEARING_R },
  };
}

/** Gable roof: a triangular prism, flat shaded, 8 triangles. */
function gableGeometry(hw, hd, h) {
  const pos = [];
  const nor = [];
  const tri = (a, b, c) => {
    const ab = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
    const ac = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
    let nx = ab[1] * ac[2] - ab[2] * ac[1];
    let ny = ab[2] * ac[0] - ab[0] * ac[2];
    let nz = ab[0] * ac[1] - ab[1] * ac[0];
    const len = Math.hypot(nx, ny, nz) || 1;
    nx /= len;
    ny /= len;
    nz /= len;
    pos.push(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2]);
    nor.push(nx, ny, nz, nx, ny, nz, nx, ny, nz);
  };
  const quad = (a, b, c, d) => { tri(a, b, c); tri(a, c, d); };
  const A = [-hw, 0, -hd];
  const B = [hw, 0, -hd];
  const C = [hw, 0, hd];
  const D = [-hw, 0, hd];
  const E = [0, h, -hd];
  const F = [0, h, hd];
  quad(A, B, C, D); // underside
  tri(A, B, E); // gable, -z
  tri(D, C, F); // gable, +z
  quad(A, E, F, D); // slope, -x
  quad(B, C, F, E); // slope, +x
  const geo = new BufferGeometry();
  geo.setAttribute('position', new Float32BufferAttribute(pos, 3));
  geo.setAttribute('normal', new Float32BufferAttribute(nor, 3));
  geo.computeBoundingSphere();
  return geo;
}

/** Triangles a geometry draws (indexed or not). */
function trianglesOf(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  if (geometry.index) return geometry.index.count / 3;
  return geometry.attributes.position.count / 3;
}

/** Render-on-demand loop controller (same semantics as world_lab/pieces/rest). */
export function createOnDemandLoop(opts = {}) {
  const render = opts.render;
  if (typeof render !== 'function') throw new TypeError('createOnDemandLoop: render must be a function');
  const maxDeltaMs = Number.isFinite(opts.maxDeltaMs) ? opts.maxDeltaMs : 100;
  const requestFrame = opts.requestFrame || ((cb) => requestAnimationFrame(cb));
  const cancelFrame = opts.cancelFrame || ((id) => cancelAnimationFrame(id));

  let rafId = null;
  let dirty = false;
  let animating = false;
  let hidden = false;
  let destroyed = false;
  let framesRendered = 0;
  let lastNow = null;
  let coalesced = 0;

  function schedule() {
    if (destroyed || hidden || rafId !== null) return false;
    rafId = requestFrame(tick);
    return true;
  }

  function tick(now) {
    rafId = null;
    if (destroyed || hidden) {
      lastNow = null;
      return;
    }
    const dt = lastNow === null ? 0 : Math.min(Math.max(0, (now - lastNow) / 1000), maxDeltaMs / 1000);
    lastNow = now;
    dirty = false;
    framesRendered++;
    let keep;
    try {
      keep = render({ now, dt, frame: framesRendered - 1 }) === true || animating;
    } catch (err) {
      animating = false;
      lastNow = null;
      throw err;
    }
    if (keep || dirty) schedule();
    else lastNow = null;
  }

  function invalidate() {
    if (destroyed) return false;
    dirty = true;
    if (rafId !== null) {
      coalesced++;
      return false;
    }
    return schedule();
  }

  function setAnimating(value) {
    if (destroyed) return false;
    animating = Boolean(value);
    if (animating) {
      dirty = true;
      return schedule();
    }
    if (rafId !== null && !dirty) {
      cancelFrame(rafId);
      rafId = null;
      lastNow = null;
    }
    return false;
  }

  function setHidden(value) {
    if (destroyed) return;
    hidden = Boolean(value);
    if (hidden) {
      if (rafId !== null) cancelFrame(rafId);
      rafId = null;
      lastNow = null;
      return;
    }
    if (dirty || animating) schedule();
  }

  function cancelPending() {
    if (rafId !== null) cancelFrame(rafId);
    rafId = null;
    lastNow = null;
  }

  function renderOnce(dt = 0, now = lastNow === null ? 0 : lastNow + dt * 1000) {
    if (destroyed) return { result: undefined, frame: framesRendered };
    dirty = false;
    const frame = framesRendered;
    framesRendered++;
    lastNow = now;
    const result = render({ now, dt, frame });
    return { result, frame };
  }

  function destroy() {
    if (destroyed) return;
    destroyed = true;
    if (rafId !== null) cancelFrame(rafId);
    rafId = null;
    dirty = false;
    animating = false;
    lastNow = null;
  }

  return {
    invalidate,
    setAnimating,
    setHidden,
    cancelPending,
    renderOnce,
    destroy,
    get framesRendered() { return framesRendered; },
    stats() { return { pending: rafId !== null, hidden, destroyed, coalesced, animating, dirty }; },
  };
}

/**
 * Build one L13 settlement. `opts` may carry `lat`, `lon`, `scale`, `lite` and
 * `onInvalidate` (the demo's render-on-demand loop callback). The piece places
 * itself at `normal * 1.0005` and orients local +Y along that normal.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const lat = Number.isFinite(Number(options.lat)) ? Number(options.lat) : 18;
  const lon = Number.isFinite(Number(options.lon)) ? Number(options.lon) : 52;
  const scale = Number.isFinite(Number(options.scale)) ? clamp(Number(options.scale), 0.2, 5) : 1;
  const seed = Number.isFinite(Number(options.seed)) ? Number(options.seed) : 0x5eed137;

  const root = new Group();
  root.name = 'l13-settlements';

  const normal = latLonToUnit(lat, lon);
  root.position.copy(normal).multiplyScalar(1.0005);
  const up = new Vector3(0, 1, 0);
  if (normal.y < -0.999) {
    root.quaternion.setFromAxisAngle(new Vector3(1, 0, 0), Math.PI);
  } else {
    root.quaternion.copy(new Quaternion().setFromUnitVectors(up, normal));
  }
  root.scale.setScalar(scale);
  scene.add(root);

  const state = {
    destroyed: false,
    lite: Boolean(options.lite),
    motion: false,
    motionLeft: 0,
    time: 0,
    layout: layoutSettlement({ agents: 0, working: 0 }, seed),
    raw: 0,
    accepted: 0,
    dropped: 0,
  };

  // Which way the camera looks from, in the piece's own ground plane: houses and
  // windows turn toward it so the still reads from any angle.
  function cameraBias() {
    if (!camera || !camera.position) return [1, 0];
    const local = root.worldToLocal(new Vector3().copy(camera.position));
    const len = Math.hypot(local.x, local.z);
    if (!(len > 1e-6)) return [1, 0];
    return [local.x / len, local.z / len];
  }

  // --- ground: the grass clearing the settlement stands on -----------------
  const clearingGeo = new CylinderGeometry(CLEARING_R, CLEARING_R * 0.995, 0.0004, 44);
  clearingGeo.translate(0, 0.0002, 0);
  const clearingMat = new MeshStandardMaterial({ color: GRASS_COLOR, roughness: 0.96, metalness: 0.0, flatShading: true });
  const clearing = new Mesh(clearingGeo, clearingMat);
  clearing.name = 'l13-clearing';
  root.add(clearing);

  // --- town core ------------------------------------------------------------
  const stoneMat = new MeshStandardMaterial({ color: 0x9a8a72, roughness: 0.92, metalness: 0.02, flatShading: true });
  const plazaGeo = new CylinderGeometry(CORE_RADIUS, CORE_RADIUS, 0.0007, 28);
  plazaGeo.translate(0, 0.00035, 0);
  const plaza = new Mesh(plazaGeo, stoneMat);
  plaza.name = 'l13-plaza';
  root.add(plaza);

  const roadGeo = new TorusGeometry(RING_ROAD_R, 0.0011, 6, 34);
  roadGeo.rotateX(Math.PI / 2);
  roadGeo.translate(0, 0.0004, 0);
  const roadMat = new MeshStandardMaterial({ color: 0x6b5c4a, roughness: 0.95, metalness: 0.0, flatShading: true });
  const ringRoad = new Mesh(roadGeo, roadMat);
  ringRoad.name = 'l13-ring-road';
  root.add(ringRoad);

  const wallGeo = new TorusGeometry(WALL_R, 0.00085, 5, 52);
  wallGeo.rotateX(Math.PI / 2);
  wallGeo.translate(0, 0.0005, 0);
  const wallMat = new MeshStandardMaterial({ color: 0x8d8478, roughness: 0.94, metalness: 0.0, flatShading: true });
  const townWall = new Mesh(wallGeo, wallMat);
  townWall.name = 'l13-town-wall';
  root.add(townWall);

  // The hall: a box, a gable roof, a chimney and four corner posts.
  const hallGeo = new BoxGeometry(0.0092, 0.0082, 0.0066);
  hallGeo.translate(0, 0.0041, 0);
  const hall = new Mesh(hallGeo, stoneMat);
  hall.name = 'l13-hall';
  root.add(hall);

  const hallRoofGeo = gableGeometry(0.0056, 0.0043, 0.0030);
  hallRoofGeo.translate(0, 0.0082, 0);
  const hallRoof = new Mesh(hallRoofGeo, stoneMat);
  hallRoof.name = 'l13-hall-roof';
  root.add(hallRoof);

  const postGeo = new CylinderGeometry(0.00042, 0.0005, 0.0055, 5);
  postGeo.translate(0, 0.00275, 0);
  const posts = new InstancedMesh(postGeo, stoneMat, 4);
  posts.name = 'l13-hall-posts';
  root.add(posts);
  {
    const d = new Object3D();
    const corners = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
    for (let i = 0; i < 4; i++) {
      d.position.set(corners[i][0] * 0.0046, 0, corners[i][1] * 0.0032);
      d.rotation.set(0, 0, 0);
      d.scale.set(1, 1, 1);
      d.updateMatrix();
      posts.setMatrixAt(i, d.matrix);
    }
    posts.instanceMatrix.needsUpdate = true;
  }

  const wellGeo = new CylinderGeometry(0.0013, 0.0014, 0.0009, 10);
  wellGeo.translate(0, 0.00045, 0);
  const well = new Mesh(wellGeo, stoneMat);
  well.name = 'l13-well';
  well.position.set(0.0052, 0, -0.0042);
  root.add(well);

  // Plaza lantern pole: the taller it burns, the more of the fleet is awake.
  const poleGeo = new CylinderGeometry(0.00035, 0.0005, 0.0125, 6);
  poleGeo.translate(0, 0.00625, 0);
  const poleMat = new MeshStandardMaterial({ color: 0x4a3b2c, roughness: 0.9, metalness: 0.05, flatShading: true });
  const lanternPole = new Mesh(poleGeo, poleMat);
  lanternPole.name = 'l13-lantern-pole';
  lanternPole.position.set(-0.0058, 0, 0.0046);
  root.add(lanternPole);

  const lanternMat = new ShaderMaterial({
    uniforms: {
      uDark: { value: DARK_WINDOW.clone() },
      uLit: { value: LIT_WINDOW.clone() },
      uTime: { value: 0 },
      uBreathe: { value: 0 },
      uFade: { value: 1 },
      uStrength: { value: 0.85 },
    },
    vertexShader: WINDOW_VERTEX,
    fragmentShader: GLOW_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
  const lanternGeo = new OctahedronGeometry(0.0013);
  const lantern = new Mesh(lanternGeo, lanternMat);
  lantern.name = 'l13-lantern';
  lantern.position.set(-0.0058, 0.0132, 0.0046);
  lantern.renderOrder = 2;
  root.add(lantern);

  // Market stalls around the plaza: the square grows with the population.
  const stallGeo = new BoxGeometry(0.0026, 0.0016, 0.0022);
  stallGeo.translate(0, 0.0008, 0);
  const stallMat = new MeshStandardMaterial({ color: 0x8a6a44, roughness: 0.88, metalness: 0.0, flatShading: true });
  const stallsMesh = new InstancedMesh(stallGeo, stallMat, STALLS_MAX);
  stallsMesh.name = 'l13-market-stalls';
  root.add(stallsMesh);

  const awningGeo = new ConeGeometry(0.0021, 0.0011, 4);
  awningGeo.rotateY(Math.PI / 4);
  awningGeo.translate(0, 0.00215, 0);
  const awningMat = new MeshStandardMaterial({ color: 0xb85c3c, roughness: 0.85, metalness: 0.0, flatShading: true });
  const awnings = new InstancedMesh(awningGeo, awningMat, STALLS_MAX);
  awnings.name = 'l13-stall-awnings';
  root.add(awnings);

  // --- houses: one InstancedMesh per tint, one draw call each ---------------
  const bodyGeo = new BoxGeometry(HOUSE_W, HOUSE_H, HOUSE_D);
  bodyGeo.translate(0, HOUSE_H / 2, 0);
  const roofGeo = gableGeometry(HOUSE_W * 0.78, HOUSE_D * 0.62, ROOF_H);
  roofGeo.translate(0, HOUSE_H, 0);
  const chimneyGeo = new BoxGeometry(0.00055, CHIMNEY_H, 0.00055);
  chimneyGeo.translate(HOUSE_W * 0.3, HOUSE_H + ROOF_H * 0.55, 0);

  const wallMeshes = WALL_TINTS.map((tint, i) => {
    const mat = new MeshStandardMaterial({ color: tint, roughness: 0.86, metalness: 0.0, flatShading: true });
    const mesh = new InstancedMesh(bodyGeo, mat, MAX_AGENTS * HOUSES_PER_AGENT);
    mesh.name = `l13-house-walls-${i}`;
    mesh.frustumCulled = false;
    root.add(mesh);
    return mesh;
  });
  const roofMeshes = ROOF_TINTS.map((tint, i) => {
    const mat = new MeshStandardMaterial({ color: tint, roughness: 0.9, metalness: 0.0, flatShading: true });
    const mesh = new InstancedMesh(roofGeo, mat, MAX_AGENTS * HOUSES_PER_AGENT);
    mesh.name = `l13-house-roofs-${i}`;
    mesh.frustumCulled = false;
    root.add(mesh);
    return mesh;
  });
  const chimneyMesh = new InstancedMesh(chimneyGeo, stoneMat, MAX_AGENTS * HOUSES_PER_AGENT);
  chimneyMesh.name = 'l13-house-chimneys';
  chimneyMesh.frustumCulled = false;
  root.add(chimneyMesh);

  // --- windows: lit and dark in one mesh, the shader picks per instance -----
  const maxWindows = MAX_AGENTS * HOUSES_PER_AGENT * WINDOWS_PER_HOUSE;
  const windowGeo = new PlaneGeometry(WINDOW_W, WINDOW_H);
  const windowMat = new ShaderMaterial({
    uniforms: {
      uDark: { value: DARK_WINDOW.clone() },
      uLit: { value: LIT_WINDOW.clone() },
      uTime: { value: 0 },
      uBreathe: { value: 0 },
      uFade: { value: 1 },
    },
    vertexShader: WINDOW_VERTEX,
    fragmentShader: WINDOW_FRAGMENT,
  });
  const windowsMesh = new InstancedMesh(windowGeo, windowMat, maxWindows);
  windowsMesh.name = 'l13-windows';
  windowsMesh.frustumCulled = false;
  const litAttr = new Float32Array(maxWindows);
  const delayAttr = new Float32Array(maxWindows);
  windowGeo.setAttribute('aLit', new InstancedBufferAttribute(litAttr, 1));
  windowGeo.setAttribute('aDelay', new InstancedBufferAttribute(delayAttr, 1));
  root.add(windowsMesh);

  const glowGeo = new PlaneGeometry(WINDOW_W * GLOW_SCALE, WINDOW_H * GLOW_SCALE);
  const glowMat = new ShaderMaterial({
    uniforms: {
      uDark: { value: DARK_WINDOW.clone() },
      uLit: { value: LIT_WINDOW.clone() },
      uColor: { value: GLOW_COLOR.clone() },
      uStrength: { value: 0.5 },
      uTime: { value: 0 },
      uBreathe: { value: 0 },
      uFade: { value: 1 },
    },
    vertexShader: WINDOW_VERTEX,
    fragmentShader: GLOW_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
  const glowMesh = new InstancedMesh(glowGeo, glowMat, maxWindows);
  glowMesh.name = 'l13-window-glow';
  glowMesh.frustumCulled = false;
  glowMesh.renderOrder = 3;
  glowGeo.setAttribute('aLit', new InstancedBufferAttribute(new Float32Array(maxWindows), 1));
  glowGeo.setAttribute('aDelay', new InstancedBufferAttribute(new Float32Array(maxWindows), 1));
  root.add(glowMesh);

  // --- farms, watchtowers, beacons -----------------------------------------
  const farmGeo = new BoxGeometry(1, 0.00035, 1);
  farmGeo.translate(0, 0.00018, 0);
  const farmMat = new MeshStandardMaterial({ color: 0x7f8f47, roughness: 0.97, metalness: 0.0, flatShading: true });
  const farmsMesh = new InstancedMesh(farmGeo, farmMat, MAX_AGENTS);
  farmsMesh.name = 'l13-farm-fields';
  farmsMesh.frustumCulled = false;
  root.add(farmsMesh);

  const towerGeo = new CylinderGeometry(0.0013, 0.0019, TOWER_H, 6);
  towerGeo.translate(0, TOWER_H / 2, 0);
  const towerMat = new MeshStandardMaterial({ color: 0x8a8175, roughness: 0.93, metalness: 0.0, flatShading: true });
  const towersMesh = new InstancedMesh(towerGeo, towerMat, MAX_AGENTS);
  towersMesh.name = 'l13-watchtowers';
  towersMesh.frustumCulled = false;
  root.add(towersMesh);

  const beaconGeo = new OctahedronGeometry(0.0011);
  beaconGeo.translate(0, TOWER_H, 0);
  const beaconMat = new ShaderMaterial({
    uniforms: {
      uDark: { value: DARK_WINDOW.clone() },
      uLit: { value: LIT_WINDOW.clone() },
      uTime: { value: 0 },
      uBreathe: { value: 0 },
      uFade: { value: 1 },
      uStrength: { value: 0.9 },
    },
    vertexShader: WINDOW_VERTEX,
    fragmentShader: GLOW_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
  const beaconsMesh = new InstancedMesh(beaconGeo, beaconMat, MAX_AGENTS);
  beaconsMesh.name = 'l13-tower-beacons';
  beaconsMesh.frustumCulled = false;
  beaconsMesh.renderOrder = 2;
  beaconGeo.setAttribute('aLit', new InstancedBufferAttribute(new Float32Array(MAX_AGENTS), 1));
  beaconGeo.setAttribute('aDelay', new InstancedBufferAttribute(new Float32Array(MAX_AGENTS), 1));
  root.add(beaconsMesh);

  const dummy = new Object3D();

  // --- radial lanes and the tree ring -------------------------------------
  // One lane strip per radial road; the road count grows with the population,
  // so the viewer reads the size of the town from the lanes too. The geometry
  // already spans the annulus from the ring road to the wall, so one instance
  // is a plain rotation at the lane's angle.
  const laneLen = WALL_R - RING_ROAD_R;
  const laneGeo = new BoxGeometry(0.0015, 0.00005, laneLen);
  laneGeo.translate(0, 0.00042, RING_ROAD_R + laneLen / 2);
  const lanesMesh = new InstancedMesh(laneGeo, roadMat, LANES_MAX);
  lanesMesh.name = 'l13-lanes';
  lanesMesh.frustumCulled = false;
  root.add(lanesMesh);

  // A tree on the clearing's rim for every cluster, trunk and canopy each in
  // one InstancedMesh: the green ring marks where the settlement ends.
  const trunkGeo = new CylinderGeometry(0.00022, 0.0003, 0.0018, 5);
  trunkGeo.translate(0, 0.0009, 0);
  const trunkMat = new MeshStandardMaterial({ color: 0x4a3b2c, roughness: 0.9, metalness: 0.05, flatShading: true });
  const trunksMesh = new InstancedMesh(trunkGeo, trunkMat, MAX_AGENTS);
  trunksMesh.name = 'l13-tree-trunks';
  trunksMesh.frustumCulled = false;
  root.add(trunksMesh);

  const canopyGeo = new ConeGeometry(0.0015, 0.0026, 6);
  canopyGeo.translate(0, 0.0031, 0);
  const canopyMat = new MeshStandardMaterial({ color: 0x4c6b32, roughness: 0.92, metalness: 0.0, flatShading: true });
  const canopiesMesh = new InstancedMesh(canopyGeo, canopyMat, MAX_AGENTS);
  canopiesMesh.name = 'l13-tree-canopies';
  canopiesMesh.frustumCulled = false;
  root.add(canopiesMesh);

  /** Write one instance matrix (position, yaw, uniform scale) at `index`. */
  function place(mesh, index, x, y, z, yaw, scale = 1) {
    dummy.position.set(x, y, z);
    dummy.rotation.set(0, yaw, 0);
    dummy.scale.set(scale, scale, scale);
    dummy.updateMatrix();
    mesh.setMatrixAt(index, dummy.matrix);
  }

  /** Write the per-instance lit/delay pair on a window-family mesh. */
  function writeLit(mesh, index, lit, delay) {
    const attr = mesh.geometry.getAttribute('aLit');
    const del = mesh.geometry.getAttribute('aDelay');
    attr.setX(index, lit);
    del.setX(index, delay);
    attr.needsUpdate = true;
    del.needsUpdate = true;
  }

  /** Push a layout into every mesh: matrices, counts and lit attributes. */
  function applyLayout(layout) {
    const wallCounts = new Array(WALL_TINTS.length).fill(0);
    const roofCounts = new Array(ROOF_TINTS.length).fill(0);
    let chimneyIndex = 0;
    let windowIndex = 0;
    let glowIndex = 0;
    let farmIndex = 0;
    let towerIndex = 0;
    let stallIndex = 0;
    let laneIndex = 0;
    let treeIndex = 0;

    for (const house of layout.houses) {
      const scale = house.scale;
      place(wallMeshes[house.tint], wallCounts[house.tint]++, house.x, 0, house.z, house.yaw, scale);
      place(roofMeshes[house.roofTint], roofCounts[house.roofTint]++, house.x, 0, house.z, house.yaw, scale);
      place(chimneyMesh, chimneyIndex++, house.x, 0, house.z, house.yaw, scale);
      for (let w = 0; w < WINDOWS_PER_HOUSE; w++) {
        const win = layout.windows[windowIndex];
        place(windowsMesh, windowIndex, win.x, HOUSE_H * 0.52, win.z, win.yaw);
        writeLit(windowsMesh, windowIndex, win.lit, win.delay);
        place(glowMesh, glowIndex, win.x, HOUSE_H * 0.52, win.z, win.yaw);
        writeLit(glowMesh, glowIndex, win.lit, win.delay);
        windowIndex++;
        glowIndex++;
      }
    }
    for (let i = 0; i < WALL_TINTS.length; i++) {
      wallMeshes[i].count = wallCounts[i];
      wallMeshes[i].instanceMatrix.needsUpdate = true;
    }
    for (let i = 0; i < ROOF_TINTS.length; i++) {
      roofMeshes[i].count = roofCounts[i];
      roofMeshes[i].instanceMatrix.needsUpdate = true;
    }
    chimneyMesh.count = chimneyIndex;
    chimneyMesh.instanceMatrix.needsUpdate = true;
    windowsMesh.count = windowIndex;
    windowsMesh.instanceMatrix.needsUpdate = true;
    glowMesh.count = glowIndex;
    glowMesh.instanceMatrix.needsUpdate = true;

    for (const farm of layout.farms) {
      place(farmsMesh, farmIndex++, farm.x, 0, farm.z, farm.yaw, 1);
      dummy.scale.set(farm.w, 1, farm.d);
      dummy.updateMatrix();
      farmsMesh.setMatrixAt(farmIndex - 1, dummy.matrix);
    }
    farmsMesh.count = farmIndex;
    farmsMesh.instanceMatrix.needsUpdate = true;

    for (const tower of layout.towers) {
      place(towersMesh, towerIndex++, tower.x, 0, tower.z, 0);
      place(beaconsMesh, towerIndex - 1, tower.x, 0, tower.z, 0);
      writeLit(beaconsMesh, towerIndex - 1, tower.lit, tower.delay);
    }
    towersMesh.count = towerIndex;
    towersMesh.instanceMatrix.needsUpdate = true;
    beaconsMesh.count = towerIndex;
    beaconsMesh.instanceMatrix.needsUpdate = true;

    for (const stall of layout.stalls) {
      place(stallsMesh, stallIndex, stall.x, 0, stall.z, stall.yaw);
      place(awnings, stallIndex, stall.x, 0, stall.z, stall.yaw);
      stallIndex++;
    }
    stallsMesh.count = stallIndex;
    stallsMesh.instanceMatrix.needsUpdate = true;
    awnings.count = stallIndex;
    awnings.instanceMatrix.needsUpdate = true;

    for (const lane of layout.lanes) place(lanesMesh, laneIndex++, 0, 0, 0, lane.angle);
    lanesMesh.count = laneIndex;
    lanesMesh.instanceMatrix.needsUpdate = true;

    for (const tree of layout.trees) {
      place(trunksMesh, treeIndex, tree.x, 0, tree.z, tree.yaw);
      place(canopiesMesh, treeIndex, tree.x, 0, tree.z, 0, tree.scale);
      treeIndex++;
    }
    trunksMesh.count = treeIndex;
    trunksMesh.instanceMatrix.needsUpdate = true;
    canopiesMesh.count = treeIndex;
    canopiesMesh.instanceMatrix.needsUpdate = true;
  }

  /** Every animated uniform, from the sweep and the breathing cue. */
  function applyMotion() {
    const moving = state.motion || state.motionLeft > 0;
    const fade = state.motion ? 1 : state.motionLeft / SETTLE_TIME;
    const breathe = state.motion ? 1 : 0;
    const time = state.time;
    for (const mesh of [windowsMesh, glowMesh, beaconsMesh]) {
      mesh.material.uniforms.uTime.value = time;
      mesh.material.uniforms.uFade.value = moving ? clamp(fade, 0, 1) : 1;
      mesh.material.uniforms.uBreathe.value = breathe;
    }
    lanternMat.uniforms.uTime.value = time;
    lanternMat.uniforms.uFade.value = moving ? clamp(fade, 0, 1) : 1;
    lanternMat.uniforms.uBreathe.value = breathe;
    // The plaza lantern burns as brightly as the awake share of the fleet.
    const share = state.layout.share;
    lanternMat.uniforms.uStrength.value = 0.35 + 0.75 * share;
    lantern.visible = state.layout.agents > 0;
    lanternPole.visible = state.layout.agents > 0;
  }

  function setData(data) {
    if (state.destroyed) return;
    state.raw = data && typeof data === 'object' ? 1 : 0;
    state.accepted = state.raw;
    state.dropped = state.raw ? 0 : 1;
    state.layout = layoutSettlement(data, seed, cameraBias());
    state.motionLeft = Math.max(state.motionLeft, SETTLE_TIME);
    state.time = 0;
    applyLayout(state.layout);
    applyMotion();
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      state.time += step;
      if (!state.motion) state.motionLeft = Math.max(0, state.motionLeft - step);
      applyMotion();
    }
    return state.motion || state.motionLeft > 0;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (!state.motion) state.motionLeft = Math.max(state.motionLeft, 0.3);
    if (onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return state.lite;
    state.lite = Boolean(flag);
    glowMesh.visible = !state.lite;
    if (onInvalidate) onInvalidate();
    return state.lite;
  }

  function getLite() {
    return state.lite;
  }

  function invalidate() {
    if (state.destroyed) return;
    if (onInvalidate) onInvalidate();
  }

  function countTriangles() {
    let triangles = 0;
    root.traverse((obj) => {
      if (!obj.isMesh) return;
      triangles += trianglesOf(obj.geometry) * (obj.isInstancedMesh ? obj.count : 1);
    });
    return Math.round(triangles);
  }

  function countDrawCalls() {
    let calls = 0;
    root.traverse((obj) => {
      if ((obj.isMesh || obj.isSprite) && obj.visible) calls += 1;
    });
    return calls;
  }

  function getStats() {
    const layout = state.layout;
    return {
      agents: layout.agents,
      working: layout.working,
      share: layout.share,
      houses: layout.houses.length,
      windows: layout.windows.length,
      litWindows: layout.litWindows,
      darkWindows: layout.darkWindows,
      farms: layout.farms.length,
      towers: layout.towers.length,
      clusters: layout.clusters.length,
      stalls: layout.stalls.length,
      motion: state.motion,
      motionLeft: state.motionLeft,
      time: state.time,
      triangles: countTriangles(),
      drawCalls: countDrawCalls(),
      accepted: state.accepted,
      dropped: state.dropped,
      ignored: state.raw ? 0 : 1,
      lite: state.lite,
      destroyed: state.destroyed,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    if (root.parent) root.parent.remove(root);
    const geometries = new Set();
    const materials = new Set();
    root.traverse((obj) => {
      if (obj.isInstancedMesh && typeof obj.dispose === 'function') obj.dispose();
      if (obj.geometry) geometries.add(obj.geometry);
      if (obj.material) {
        if (Array.isArray(obj.material)) for (const m of obj.material) materials.add(m);
        else materials.add(obj.material);
      }
    });
    for (const material of materials) {
      if (material.map && typeof material.map.dispose === 'function') material.map.dispose();
      if (typeof material.dispose === 'function') material.dispose();
    }
    for (const geometry of geometries) {
      if (typeof geometry.dispose === 'function') geometry.dispose();
    }
  }

  applyLayout(state.layout);
  applyMotion();

  return {
    setData,
    update,
    dispose,
    setMotion,
    setLite,
    getLite,
    invalidate,
    getStats,
  };
}