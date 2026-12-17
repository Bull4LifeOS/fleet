/**
 * L10 look piece: the launch pad.
 *
 * A raised hexagonal pad with a lit ring, a code-built lattice gantry with a boom arm
 * and top beacon, and N docking slots around the apron. Built entirely from three.js
 * r186 primitives with InstancedMesh batches for every repeated part.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`
 * plus `setMotion(on)` and `getStats()` for the host/demo.
 * Data shape: `{ slots: n, filled: n, red: n }`.
 *   - Slots 0..filled-1 light warm gold (filled).
 *   - Slots 0..red-1 show red; when red > filled, the extra red slots count as marked.
 *   - Red slots blink ONLY while the piece is awake (a settle after setData, or while
 *     setMotion(true) holds it awake). At rest they hold a steady red and update()
 *     returns false so a render-on-demand host draws 0 frames.
 *
 * Placement: the piece sits at one point on a planet of radius 1, given by
 * `opts = { lat, lon, scale }`; local +Y is the outward normal and local +Z is the
 * tangent toward the camera. At scale 1 the piece is about 0.105 across and 0.075 tall,
 * inside the 0.05-0.12 budget and never wider than its region.
 * No global state, no network, no hub data: every visual comes from setData(data).
 */
import {
  AdditiveBlending,
  BoxGeometry,
  Color,
  CylinderGeometry,
  DoubleSide,
  Group,
  InstancedMesh,
  Matrix4,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  Quaternion,
  RingGeometry,
  ShaderMaterial,
  SphereGeometry,
  TorusGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;

/** Seconds a data change keeps the piece awake (settle window) before it rests. */
export const SETTLE_TIME = 1.8;

const DEFAULT_SCALE = 1;
const MIN_SCALE = 0.2;
const MAX_SCALE = 5;

// Pad dimensions in local units (planet radius 1). The whole piece stays under 0.12.
const APRON_RADIUS = 0.049;
const APRON_HEIGHT = 0.005;
const PAD_LOWER_RADIUS = 0.037;
const PAD_LOWER_HEIGHT = 0.0075;
const PAD_UPPER_RADIUS = 0.0335;
const PAD_UPPER_HEIGHT = 0.003;
const PAD_TOP_Y = APRON_HEIGHT + PAD_LOWER_HEIGHT + PAD_UPPER_HEIGHT;
const RING_RADIUS = 0.0368;
const RING_Y = 0.0148;
const SLOT_RADIUS = 0.0422;
const SLOT_ARC = (125 * DEG);
const GANTRY_HALF = 0.0042;
const GANTRY_TOP = 0.064;
const BOOM_Y = 0.056;
const BOOM_LEN = 0.036; // local +Z from the tower centre toward the pad centre
const GANTRY_RADIUS = 0.049; // tower centre sits on the apron rim
const GANTRY_ANGLE = -135 * DEG; // back-left, clear of the front slot arc
const BEACON_Y = 0.0715;
const BEACON_RADIUS = 0.0026;

const BLINK_OMEGA = 10.5; // rad/s: ~1.67 Hz red alert blink while awake
const SLEEP_RED = 0.82; // steady red brightness at rest so the count stays readable

const COLOR_TIER_APRON = 0x3b3229;
const COLOR_TIER_LOWER = 0x5a4a3a;
const COLOR_TIER_UPPER = 0x6e5a45;
const COLOR_TRIM = 0xd9a54f;
const COLOR_DECK_MARK = 0xf2d9a4;
const COLOR_HOUSING = 0x40352c;
const COLOR_EMPTY = 0x16222e;
const COLOR_FILLED = 0xffb54a;
const COLOR_RED = 0xff2e1f;
const COLOR_BEACON = 0xffb24a;
const COLOR_BEACON_GLASS = 0xffd9a0;
const COLOR_LIT_RING = 0xffbf55;
const COLOR_HALO = 0xffb347;

const HALO_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const HALO_FRAGMENT = `
  uniform float uTime;
  uniform vec3 uColor;
  uniform float uLevel;
  varying vec2 vUv;
  void main() {
    vec2 p = vUv - 0.5;
    float d = length(p) * 2.0;
    float band = smoothstep(0.62, 0.74, d) * (1.0 - smoothstep(0.90, 1.0, d));
    float ang = atan(p.y, p.x);
    float sweep = 0.74 + 0.26 * sin(ang * 3.0 - uTime * 2.6);
    float pulse = 0.86 + 0.14 * sin(uTime * 3.4);
    float glow = band * sweep * pulse * uLevel;
    vec3 rgb = uColor * (0.55 + 0.90 * sweep * pulse);
    gl_FragColor = vec4(rgb, glow);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

function toCount(value) {
  const n = Number(value);
  if (!Number.isFinite(n) || n <= 0) return 0;
  return Math.floor(n);
}

/**
 * Parse `{slots, filled, red}` into non-negative integer counts.
 *
 * Slots are the total docking bays; `filled` is clamped to slots; `red` is clamped to
 * slots and overrides filled on the first red bays; `empty` is slots - max(filled, red).
 */
export function parsePadData(data) {
  const row = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  const slots = toCount(row.slots);
  const filled = Math.min(toCount(row.filled), slots);
  const red = Math.min(toCount(row.red), slots);
  return { slots, filled, red, empty: Math.max(0, slots - Math.max(filled, red)) };
}

/**
 * State of slot `index` for parsed data: 'red' on the first `red` slots, 'filled' on
 * the first `filled` slots after those, otherwise 'empty'. Out-of-range is 'empty'.
 */
export function slotState(index, parsed) {
  const n = Math.floor(Number(index));
  if (!Number.isFinite(n) || n < 0 || !parsed || n >= parsed.slots) return 'empty';
  if (n < parsed.red) return 'red';
  if (n < parsed.filled) return 'filled';
  return 'empty';
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, lon 0 = +X). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/** Render-on-demand loop controller matching world_lab/pieces/rest/rest.js semantics. */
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
    const frame = framesRendered;
    framesRendered++;
    let keep;
    try {
      const result = render({ now, dt, frame });
      keep = result === true || animating;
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

/** Compute the red blink multiplier for awake time in seconds (0.22 trough .. 1.22 peak). */
function blinkFactor(time) {
  return 0.22 + 1.0 * (0.5 + 0.5 * Math.sin(time * BLINK_OMEGA));
}

/**
 * Add the L10 launch pad to `scene`.
 *
 * @param {object} scene three.js Scene (the root group is added to it)
 * @param {object} [camera] optional camera; its tangent direction faces the front slots
 * @param {object} [opts] `{lat, lon, scale, onInvalidate}`; scale defaults to 1
 * @returns {{setData:Function, update:Function, dispose:Function, setMotion:Function, getStats:Function}}
 */
export function addPiece(scene, camera, opts = {}) {
  const options = opts && typeof opts === 'object' ? opts : {};
  const lat = Number.isFinite(Number(options.lat)) ? Number(options.lat) : 18;
  const lon = Number.isFinite(Number(options.lon)) ? Number(options.lon) : 52;
  const rawScale = Number(options.scale);
  const scale = Number.isFinite(rawScale) ? clamp(rawScale, MIN_SCALE, MAX_SCALE) : DEFAULT_SCALE;
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;

  const parsed0 = parsePadData(null);
  const state = {
    data: parsed0,
    builtSlots: 0,
    awakeLeft: 0,
    forcedMotion: false,
    time: 0,
    redBlink: SLEEP_RED,
    triangles: 0,
    drawCalls: 0,
    destroyed: false,
    lat,
    lon,
    scale,
  };

  const root = new Group();
  root.name = 'l10-launch-pad';

  // Placement: +Y = outward planet normal, +Z = tangent toward the camera.
  const normal = latLonToUnit(lat, lon);
  let forward = null;
  if (camera && camera.position) {
    const toCam = camera.position.clone().sub(normal);
    const tangent = toCam.sub(normal.clone().multiplyScalar(toCam.dot(normal)));
    if (tangent.lengthSq() > 1e-8) forward = tangent.normalize();
  }
  if (!forward) {
    const lonR = lon * DEG;
    forward = new Vector3(-Math.sin(lonR), 0, Math.cos(lonR));
    forward.sub(normal.clone().multiplyScalar(forward.dot(normal)));
    if (forward.lengthSq() < 1e-8) forward = new Vector3(1, 0, 0);
    forward.normalize();
  }
  const right = new Vector3().crossVectors(normal, forward).normalize();
  const basis = new Matrix4().makeBasis(right, normal, forward);
  const orientation = new Quaternion().setFromRotationMatrix(basis);
  root.position.copy(normal).multiplyScalar(1.0005);
  root.quaternion.copy(orientation);
  root.scale.setScalar(scale);
  scene.add(root);

  // Shared scratch objects for matrix composition (build-time only, closure-local).
  const upAxis = new Vector3(0, 1, 0);
  const tmpFrom = new Vector3();
  const tmpTo = new Vector3();
  const tmpDir = new Vector3();
  const tmpMid = new Vector3();
  const tmpQuat = new Quaternion();
  const tmpScale = new Vector3();
  const tmpMat = new Matrix4();
  const tmpObj = new Object3D();
  const tmpColor = new Color();

  function boxMatrix(x, y, z, sx, sy, sz, rotY = 0) {
    tmpObj.position.set(x, y, z);
    tmpObj.quaternion.setFromAxisAngle(upAxis, rotY);
    tmpObj.scale.set(sx, sy, sz);
    tmpObj.updateMatrix();
    return tmpObj.matrix.clone();
  }

  function beamMatrix(ax, ay, az, bx, by, bz, thickness) {
    tmpFrom.set(ax, ay, az);
    tmpTo.set(bx, by, bz);
    tmpDir.subVectors(tmpTo, tmpFrom);
    const len = tmpDir.length();
    tmpMid.addVectors(tmpFrom, tmpTo).multiplyScalar(0.5);
    if (len < 1e-9) tmpQuat.identity();
    else {
      tmpDir.multiplyScalar(1 / len);
      tmpQuat.setFromUnitVectors(upAxis, tmpDir);
    }
    tmpScale.set(thickness, len, thickness);
    tmpMat.compose(tmpMid, tmpQuat, tmpScale);
    return tmpMat.clone();
  }

  function makeInstanced(geometry, material, matrices, name, colors = null, parent = root) {
    const mesh = new InstancedMesh(geometry, material, matrices.length);
    mesh.name = name;
    for (let i = 0; i < matrices.length; i++) mesh.setMatrixAt(i, matrices[i]);
    if (colors) {
      for (let i = 0; i < colors.length; i++) mesh.setColorAt(i, colors[i]);
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    }
    mesh.instanceMatrix.needsUpdate = true;
    if (typeof mesh.computeBoundingSphere === 'function') mesh.computeBoundingSphere();
    parent.add(mesh);
    return mesh;
  }

  // Shared unit box for every beam, mark, trim bar, housing and slot light.
  const unitBox = new BoxGeometry(1, 1, 1);
  const hexGeometry = new CylinderGeometry(1, 1, 1, 6);

  // --- Raised hexagonal pad: three stacked hex tiers (1 instanced draw call). ---
  const tierMatrices = [];
  const tierColors = [];
  const tierDefs = [
    { r: APRON_RADIUS, h: APRON_HEIGHT, y: APRON_HEIGHT / 2, color: COLOR_TIER_APRON },
    {
      r: PAD_LOWER_RADIUS, h: PAD_LOWER_HEIGHT,
      y: APRON_HEIGHT + PAD_LOWER_HEIGHT / 2, color: COLOR_TIER_LOWER,
    },
    {
      r: PAD_UPPER_RADIUS, h: PAD_UPPER_HEIGHT,
      y: APRON_HEIGHT + PAD_LOWER_HEIGHT + PAD_UPPER_HEIGHT / 2, color: COLOR_TIER_UPPER,
    },
  ];
  for (const tier of tierDefs) {
    const m = new Matrix4().compose(
      new Vector3(0, tier.y, 0),
      new Quaternion().setFromAxisAngle(upAxis, Math.PI / 6),
      new Vector3(tier.r, tier.h, tier.r)
    );
    tierMatrices.push(m);
    tierColors.push(new Color(tier.color));
  }
  const tierMat = new MeshStandardMaterial({
    color: 0xffffff, roughness: 0.62, metalness: 0.3,
    emissive: 0x140d06, emissiveIntensity: 0.35,
  });
  makeInstanced(hexGeometry, tierMat, tierMatrices, 'hex-pad-tiers', tierColors);

  // --- Hex trim bars on the pad top edge and the apron rim (1 draw call). ---
  const trimMatrices = [];
  const trimDefs = [
    { radius: PAD_UPPER_RADIUS, y: PAD_TOP_Y + 0.0004 },
    { radius: APRON_RADIUS, y: APRON_HEIGHT + 0.0004 },
  ];
  for (const def of trimDefs) {
    const sideRadius = def.radius * Math.cos(30 * DEG);
    for (let k = 0; k < 6; k++) {
      const a = k * 60 * DEG;
      const sx = Math.sin(a) * sideRadius;
      const sz = Math.cos(a) * sideRadius;
      trimMatrices.push(boxMatrix(sx, def.y, sz, def.radius * 0.96, 0.0009, 0.0014, a));
    }
  }
  const trimMat = new MeshStandardMaterial({
    color: COLOR_TRIM, roughness: 0.38, metalness: 0.55,
    emissive: 0x3a2308, emissiveIntensity: 0.55,
  });
  makeInstanced(unitBox, trimMat, trimMatrices, 'hex-trim');

  // --- Deck markings: landing H and centre circle (2 draw calls). ---
  const markMatrices = [
    boxMatrix(-0.0034, PAD_TOP_Y + 0.00035, 0, 0.0022, 0.0007, 0.013),
    boxMatrix(0.0034, PAD_TOP_Y + 0.00035, 0, 0.0022, 0.0007, 0.013),
    boxMatrix(0, PAD_TOP_Y + 0.00035, 0, 0.009, 0.0007, 0.0022),
  ];
  const markMat = new MeshStandardMaterial({
    color: COLOR_DECK_MARK, roughness: 0.55, metalness: 0.1,
    emissive: 0x4a3414, emissiveIntensity: 0.7,
  });
  makeInstanced(unitBox, markMat, markMatrices, 'deck-h-mark');

  const deckCircleGeo = new TorusGeometry(0.0175, 0.0008, 5, 32);
  const deckCircleMat = new MeshBasicMaterial({ color: 0xcf9a4c, toneMapped: false });
  const deckCircle = new Mesh(deckCircleGeo, deckCircleMat);
  deckCircle.name = 'deck-centre-ring';
  deckCircle.rotation.x = -Math.PI / 2;
  deckCircle.position.y = PAD_TOP_Y + 0.0005;
  root.add(deckCircle);

  // --- Lit ring around the raised pad: solid torus + additive halo shader. ---
  const litRingGeo = new TorusGeometry(RING_RADIUS, 0.0016, 6, 48);
  const litRingMat = new MeshBasicMaterial({ color: COLOR_LIT_RING, toneMapped: false });
  const litRing = new Mesh(litRingGeo, litRingMat);
  litRing.name = 'lit-ring';
  litRing.rotation.x = -Math.PI / 2;
  litRing.position.y = RING_Y;
  root.add(litRing);

  const haloUniforms = {
    uTime: { value: 0 },
    uColor: { value: new Color(COLOR_HALO) },
    uLevel: { value: 0.78 },
  };
  const haloGeo = new RingGeometry(0.0345, 0.0500, 64, 1);
  const haloMat = new ShaderMaterial({
    uniforms: haloUniforms,
    vertexShader: HALO_VERTEX,
    fragmentShader: HALO_FRAGMENT,
    transparent: true,
    depthWrite: false,
    blending: AdditiveBlending,
    side: DoubleSide,
  });
  const halo = new Mesh(haloGeo, haloMat);
  halo.name = 'lit-ring-halo';
  halo.rotation.x = -Math.PI / 2;
  halo.position.y = APRON_HEIGHT + 0.0006;
  halo.renderOrder = 2;
  root.add(halo);

  // --- Code-built lattice gantry tower with boom arm, hoist, lamps and beacon. ---
  // The tower is built in local coordinates around (0, 0, 0) with its boom along +Z;
  // the group is set on the apron's back-left rim and rotated so the boom reaches
  // diagonally over the pad, clear of the front docking-slot arc.
  const gantryGroup = new Group();
  gantryGroup.name = 'gantry';
  gantryGroup.position.set(
    Math.sin(GANTRY_ANGLE) * GANTRY_RADIUS,
    0,
    Math.cos(GANTRY_ANGLE) * GANTRY_RADIUS
  );
  gantryGroup.rotation.y = GANTRY_ANGLE + Math.PI;
  root.add(gantryGroup);

  const physicalBeams = [];
  const lampMatrices = [];

  // Four vertical legs.
  for (const sx of [-1, 1]) {
    for (const sz of [-1, 1]) {
      const x = sx * GANTRY_HALF;
      const z = sz * GANTRY_HALF;
      physicalBeams.push(beamMatrix(x, 0, z, x, GANTRY_TOP, z, 0.0016));
    }
  }

  // Horizontal frame rings.
  const frameLevels = [0.010, 0.023, 0.036, 0.049, 0.060];
  for (const y of frameLevels) {
    const zFront = GANTRY_HALF;
    const zBack = -GANTRY_HALF;
    const xLeft = -GANTRY_HALF;
    const xRight = GANTRY_HALF;
    physicalBeams.push(beamMatrix(xLeft, y, zFront, xRight, y, zFront, 0.0011));
    physicalBeams.push(beamMatrix(xLeft, y, zBack, xRight, y, zBack, 0.0011));
    physicalBeams.push(beamMatrix(xLeft, y, zFront, xLeft, y, zBack, 0.0011));
    physicalBeams.push(beamMatrix(xRight, y, zFront, xRight, y, zBack, 0.0011));
  }

  // Cross-bracing on the front/back and side faces, one diagonal per bay.
  for (let bay = 0; bay < frameLevels.length - 1; bay++) {
    const y0 = frameLevels[bay];
    const y1 = frameLevels[bay + 1];
    const flip = bay % 2 === 0;
    const zFront = GANTRY_HALF;
    const zBack = -GANTRY_HALF;
    const xLeft = -GANTRY_HALF;
    const xRight = GANTRY_HALF;
    if (flip) {
      physicalBeams.push(beamMatrix(xLeft, y0, zFront, xRight, y1, zFront, 0.0009));
      physicalBeams.push(beamMatrix(xRight, y0, zBack, xLeft, y1, zBack, 0.0009));
      physicalBeams.push(beamMatrix(xLeft, y0, zFront, xLeft, y1, zBack, 0.0009));
      physicalBeams.push(beamMatrix(xRight, y0, zBack, xRight, y1, zFront, 0.0009));
    } else {
      physicalBeams.push(beamMatrix(xRight, y0, zFront, xLeft, y1, zFront, 0.0009));
      physicalBeams.push(beamMatrix(xLeft, y0, zBack, xRight, y1, zBack, 0.0009));
      physicalBeams.push(beamMatrix(xLeft, y0, zBack, xLeft, y1, zFront, 0.0009));
      physicalBeams.push(beamMatrix(xRight, y0, zFront, xRight, y1, zBack, 0.0009));
    }
  }

  // Top platform and service mast.
  physicalBeams.push(boxMatrix(0, GANTRY_TOP + 0.0008, 0, 0.0115, 0.0016, 0.0115));
  physicalBeams.push(beamMatrix(0, GANTRY_TOP + 0.0016, 0, 0, BEACON_Y - BEACON_RADIUS, 0, 0.0012));

  // Boom arm reaching over the pad, diagonal tie and hoist cable with hook cradle.
  physicalBeams.push(beamMatrix(0, BOOM_Y, GANTRY_HALF, 0, BOOM_Y, BOOM_LEN, 0.0018));
  physicalBeams.push(beamMatrix(0, GANTRY_TOP + 0.004, 0, 0, BOOM_Y + 0.002, BOOM_LEN - 0.004, 0.0012));
  physicalBeams.push(beamMatrix(0, BOOM_Y, BOOM_LEN, 0, 0.028, BOOM_LEN, 0.0007));
  physicalBeams.push(boxMatrix(0, 0.0255, BOOM_LEN, 0.0048, 0.0030, 0.0048));
  physicalBeams.push(boxMatrix(0, BOOM_Y + 0.0015, BOOM_LEN, 0.0034, 0.0020, 0.0034));

  const gantryMat = new MeshStandardMaterial({
    color: 0x806a4f, roughness: 0.5, metalness: 0.35,
    emissive: 0x24180a, emissiveIntensity: 0.45,
  });
  makeInstanced(unitBox, gantryMat, physicalBeams, 'gantry-beams', null, gantryGroup);

  // Floodlamps and work lights on the tower face toward the pad.
  const lampFaceZ = GANTRY_HALF + 0.0007;
  lampMatrices.push(boxMatrix(-0.0032, 0.055, lampFaceZ, 0.0024, 0.0019, 0.0013));
  lampMatrices.push(boxMatrix(0.0032, 0.055, lampFaceZ, 0.0024, 0.0019, 0.0013));
  lampMatrices.push(boxMatrix(-0.0032, 0.030, lampFaceZ, 0.0015, 0.0013, 0.0010));
  lampMatrices.push(boxMatrix(0.0032, 0.030, lampFaceZ, 0.0015, 0.0013, 0.0010));
  const lampMat = new MeshBasicMaterial({ color: COLOR_BEACON_GLASS, toneMapped: false });
  makeInstanced(unitBox, lampMat, lampMatrices, 'gantry-lamps', null, gantryGroup);

  // Gantry top beacon (1 draw call; pulses only while awake).
  const beaconGeo = new SphereGeometry(BEACON_RADIUS, 12, 8);
  const beaconMat = new MeshBasicMaterial({ color: COLOR_BEACON, toneMapped: false });
  const beacon = new Mesh(beaconGeo, beaconMat);
  beacon.name = 'gantry-beacon';
  beacon.position.set(0, BEACON_Y, 0);
  gantryGroup.add(beacon);

  // --- Docking slots around the apron front arc (housings + lights = 2 draw calls). ---
  const slotGroup = new Group();
  slotGroup.name = 'docking-slots';
  root.add(slotGroup);
  const housingMat = new MeshStandardMaterial({
    color: COLOR_HOUSING, roughness: 0.55, metalness: 0.35,
  });
  const slotLightMat = new MeshBasicMaterial({ color: 0xffffff, toneMapped: false });
  let slotHousings = null;
  let slotLights = null;

  const colEmpty = new Color(COLOR_EMPTY);
  const colFilled = new Color(COLOR_FILLED).multiplyScalar(1.12);
  const colRed = new Color(COLOR_RED);
  const colBeacon = new Color(COLOR_BEACON);

  function refreshSlotColors(redFactor) {
    if (!slotLights) return;
    const count = state.data.slots;
    for (let i = 0; i < count; i++) {
      const s = slotState(i, state.data);
      if (s === 'red') tmpColor.copy(colRed).multiplyScalar(redFactor);
      else if (s === 'filled') tmpColor.copy(colFilled);
      else tmpColor.copy(colEmpty);
      slotLights.setColorAt(i, tmpColor);
      slotLights.setColorAt(count + i, tmpColor);
    }
    if (slotLights.instanceColor) slotLights.instanceColor.needsUpdate = true;
    state.redBlink = redFactor;
  }

  function refreshMotionVisuals(redFactor, awake) {
    refreshSlotColors(redFactor);
    haloUniforms.uTime.value = state.time;
    haloUniforms.uLevel.value = awake ? (0.70 + 0.16 * (0.5 + 0.5 * Math.sin(state.time * 3.4))) : 0.72;
    const beaconFactor = awake
      ? 0.35 + 0.95 * (0.5 + 0.5 * Math.sin(state.time * BLINK_OMEGA + 1.1))
      : 0.88;
    beaconMat.color.copy(colBeacon).multiplyScalar(beaconFactor);
  }

  function updateCounts() {
    let triangles = 0;
    let drawCalls = 0;
    root.traverse((obj) => {
      if (!obj.isMesh || !obj.visible) return;
      const geo = obj.geometry;
      if (!geo) return;
      const tri = geo.index ? geo.index.count / 3 : (geo.attributes.position ? geo.attributes.position.count / 3 : 0);
      const instances = obj.isInstancedMesh ? obj.count : 1;
      triangles += tri * instances;
      drawCalls += 1;
    });
    state.triangles = Math.round(triangles);
    state.drawCalls = drawCalls;
  }

  function disposeSlotMeshes() {
    if (slotHousings) {
      slotGroup.remove(slotHousings);
      slotHousings.dispose();
      slotHousings = null;
    }
    if (slotLights) {
      slotGroup.remove(slotLights);
      slotLights.dispose();
      slotLights = null;
    }
  }

  function rebuildSlots(parsed) {
    disposeSlotMeshes();
    const count = parsed.slots;
    state.builtSlots = count;
    if (count <= 0) {
      updateCounts();
      return;
    }
    const arcSpan = 2 * SLOT_ARC;
    const spacing = (arcSpan * SLOT_RADIUS) / count;
    const slotW = Math.min(0.0105, Math.max(0.0005, spacing * 0.56));
    const housingMatrices = new Array(count);
    const lightMatrices = new Array(count * 2);
    for (let i = 0; i < count; i++) {
      const a = -SLOT_ARC + ((i + 0.5) / count) * arcSpan;
      const sa = Math.sin(a);
      const ca = Math.cos(a);
      const x = sa * SLOT_RADIUS;
      const z = ca * SLOT_RADIUS;
      housingMatrices[i] = boxMatrix(x, APRON_HEIGHT + 0.0016, z, slotW, 0.0032, 0.0075, a);
      // Glow pad laid on top of the housing.
      lightMatrices[i] = boxMatrix(x, APRON_HEIGHT + 0.0038, z, slotW * 0.74, 0.0012, 0.0046, a);
      // Tall indicator bar at the outer lip of the bay.
      const postR = SLOT_RADIUS + 0.0032;
      lightMatrices[count + i] = boxMatrix(sa * postR, APRON_HEIGHT + 0.0058, ca * postR, 0.0022, 0.0096, 0.0022, a);
    }
    slotHousings = makeInstanced(unitBox, housingMat, housingMatrices, 'slot-housings', null, slotGroup);
    slotLights = makeInstanced(unitBox, slotLightMat, lightMatrices, 'slot-lights', null, slotGroup);
    refreshSlotColors(SLEEP_RED);
    updateCounts();
  }

  function setData(data) {
    if (state.destroyed) return;
    const parsed = parsePadData(data);
    state.data = parsed;
    if (parsed.slots !== state.builtSlots) rebuildSlots(parsed);
    const awake = state.forcedMotion || state.awakeLeft > 0;
    refreshMotionVisuals(awake ? blinkFactor(state.time) : SLEEP_RED, awake);
    state.awakeLeft = SETTLE_TIME;
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Math.min(Math.max(Number(dt) || 0, 0), 0.1);
    const awakeNow = state.forcedMotion || state.awakeLeft > 0;
    if (!awakeNow) return false;
    state.time += step;
    if (state.awakeLeft > 0) state.awakeLeft = Math.max(0, state.awakeLeft - step);
    const stillAwake = state.forcedMotion || state.awakeLeft > 0;
    refreshMotionVisuals(stillAwake ? blinkFactor(state.time) : SLEEP_RED, stillAwake);
    return stillAwake;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.forcedMotion = Boolean(on);
    if (state.forcedMotion) {
      if (onInvalidate) onInvalidate();
      return true;
    }
    const awake = state.awakeLeft > 0;
    if (!awake) refreshMotionVisuals(SLEEP_RED, false);
    return awake;
  }

  function getStats() {
    const awake = state.forcedMotion || state.awakeLeft > 0;
    return {
      slots: state.data.slots,
      filled: state.data.filled,
      red: state.data.red,
      empty: state.data.empty,
      awake,
      motion: awake,
      motionLeft: state.awakeLeft,
      awakeLeft: state.awakeLeft,
      forcedMotion: state.forcedMotion,
      time: state.time,
      redBlink: state.redBlink,
      triangles: state.triangles,
      drawCalls: state.drawCalls,
      destroyed: state.destroyed,
      lat: state.lat,
      lon: state.lon,
      scale: state.scale,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    state.forcedMotion = false;
    state.awakeLeft = 0;
    const geometries = new Set();
    const materials = new Set();
    root.traverse((obj) => {
      if (!obj.isMesh) return;
      if (obj.geometry) geometries.add(obj.geometry);
      if (obj.material) {
        if (Array.isArray(obj.material)) for (const m of obj.material) materials.add(m);
        else materials.add(obj.material);
      }
      if (obj.isInstancedMesh) obj.dispose();
    });
    for (const geo of geometries) geo.dispose();
    for (const mat of materials) mat.dispose();
    if (root.parent) root.parent.remove(root);
    root.clear();
    slotHousings = null;
    slotLights = null;
  }

  // Initial build with zero slots; the first setData paints the real data.
  rebuildSlots(parsed0);

  return { setData, update, dispose, setMotion, getStats };
}
