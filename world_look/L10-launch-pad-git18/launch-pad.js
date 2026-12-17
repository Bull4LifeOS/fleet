/**
 * L10 look piece: the launch pad — a raised hex pad, a lit ring, a lattice
 * gantry tower, and N docking slots that light when filled.
 *
 * Standalone three.js r186 (WebGL2) module. No global state, no network I/O,
 * no hub data: every shown number comes from `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`
 * plus `getStats()`. `opts` is `{ lat, lon, scale }` (degrees, default 0; scale
 * default 1): the piece is placed at that point on a unit-radius sphere, stands
 * along the surface normal, and is about 0.10 planet radii across times scale.
 *
 * Data shape (see README): `{ slots, filled, red }`.
 *   slots  total docking slots (integer, 0..MAX_SLOTS)
 *   filled occupied/lit slots (integer, 0..slots)
 *   red    red/fault slots among the filled ones (integer, 0..filled)
 * Filled slots light gold, red slots blink red only while awake (a 2.4 s
 * window opened by setData when red > 0) and then hold steady dim red so
 * update(dt) returns false and the app can rest at 0 frames.
 */
import {
  AdditiveBlending,
  BoxGeometry,
  Color,
  CylinderGeometry,
  Group,
  InstancedMesh,
  Matrix4,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  PlaneGeometry,
  Quaternion,
  ShaderMaterial,
  SphereGeometry,
  TorusGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;
const UP = new Vector3(0, 1, 0);

/** Hard memory guard for the instanced slot buffers (one slot is ~3 instances). */
const MAX_SLOTS = 256;
const RING_SEGMENTS = 48;
const BLINK_SECONDS = 2.4;
const BLINK_HZ = 1.25;
const REST_BLINK = 0.55;

// Local pad dimensions in planet radii (scale = 1): about 0.10 across.
const PAD_BASE_R = 0.050;
const PAD_BASE_H = 0.006;
const PAD_BASE_BOTTOM = 0.0015;
const PAD_DECK_R = 0.0435;
const PAD_DECK_H = 0.004;
const PAD_TOP = PAD_BASE_BOTTOM + PAD_BASE_H + PAD_DECK_H; // 0.0115
const RING_R = 0.039;
const RING_Y = PAD_TOP + 0.0007;
const SLOT_RING_R = 0.0265;
const GANTRY_X = -0.036;
const GANTRY_Z = -0.036;
const GANTRY_HALF = 0.0075;
const GANTRY_TOP = 0.070;
const MAST_TOP = 0.0815;

const COL_UNLIT = new Color(0x141c27);
const COL_GOLD = new Color(0xffc766);
const COL_RED = new Color(0xff3b28);
const COL_EMPTY = new Color(0x1a2330);
const COL_HALO_GOLD = new Color(0xffa63c);
const COL_HALO_RED = new Color(0xff3a26);
const COL_RING_HALO_GOLD = new Color(0xffb552);
const COL_RING_HALO_RED = new Color(0xff4a2e);
const COL_GLOW_GOLD = new Color(0xffa246);
const COL_GLOW_RED = new Color(0xff3a26);
const COL_BEACON = new Color(0xffe2b0);

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

function finiteNumber(value) {
  if (value === null || value === undefined || value === '') return 0;
  const n = Number(value);
  return Number.isFinite(n) ? n : 0;
}

/**
 * Convert lat/lon in degrees to a unit vector on the sphere (Y up).
 * Same convention as the sibling world_look pieces.
 */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number.isFinite(Number(lat)) ? Number(lat) : 0) * DEG;
  const lo = (Number.isFinite(Number(lon)) ? Number(lon) : 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Sanitize a `{ slots, filled, red }` row. Missing or non-finite fields are 0;
 * counts are floored and clamped to `0..MAX_SLOTS`, `filled <= slots`, and
 * `red <= filled` so the render states are always well-defined.
 */
export function parsePadData(data) {
  const src = data && typeof data === 'object' ? data : {};
  const slots = clamp(Math.floor(finiteNumber(src.slots)), 0, MAX_SLOTS);
  const filled = clamp(Math.floor(finiteNumber(src.filled)), 0, slots);
  const red = clamp(Math.floor(finiteNumber(src.red)), 0, filled);
  return { slots, filled, red };
}

function countTriangles(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  const position = geometry.attributes.position;
  return geometry.index ? geometry.index.count / 3 : position.count / 3;
}

/** Build one box instance matrix from a center, full size, and optional Y rotation. */
function boxMatrix(center, size, out, rotY = 0) {
  const pos = new Vector3(center[0], center[1], center[2]);
  const quat = new Quaternion().setFromAxisAngle(UP, rotY);
  const scale = new Vector3(size[0], size[1], size[2]);
  return out.compose(pos, quat, scale);
}

/** Build one box instance matrix spanning from point a to point b with square section t. */
function strutMatrix(a, b, t, out) {
  const va = new Vector3(a[0], a[1], a[2]);
  const vb = new Vector3(b[0], b[1], b[2]);
  const dir = vb.clone().sub(va);
  const len = dir.length();
  const mid = va.clone().add(vb).multiplyScalar(0.5);
  const quat = new Quaternion().setFromUnitVectors(UP, dir.normalize());
  const scale = new Vector3(t, len, t);
  return out.compose(mid, quat, scale);
}

function makeSlotAngle(i, count) {
  return (i / Math.max(count, 1)) * TAU - Math.PI / 2;
}

function makeSlotRadius(i, count) {
  const angle = makeSlotAngle(i, count);
  return { angle, x: Math.cos(angle) * SLOT_RING_R, z: Math.sin(angle) * SLOT_RING_R };
}

function makeGroundGlow() {
  return new ShaderMaterial({
    transparent: true,
    depthWrite: false,
    blending: AdditiveBlending,
    uniforms: {
      uColor: { value: new Color(0xffa246) },
      uIntensity: { value: 0 },
    },
    vertexShader: `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: `
      uniform vec3 uColor;
      uniform float uIntensity;
      varying vec2 vUv;
      void main() {
        float d = length(vUv - 0.5) * 2.0;
        float a = smoothstep(1.0, 0.0, d);
        a = a * a * 0.6 * uIntensity;
        gl_FragColor = vec4(uColor * a, a);
      }
    `,
  });
}

/**
 * Build the launch pad piece and attach its root group to the scene.
 * Returns `{ setData, update, dispose, getStats }`.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') {
    throw new TypeError('addPiece: scene with add() is required');
  }
  const lat = Number.isFinite(Number(opts.lat)) ? Number(opts.lat) : 0;
  const lon = Number.isFinite(Number(opts.lon)) ? Number(opts.lon) : 0;
  const scaleRaw = Number(opts.scale);
  const scale = Number.isFinite(scaleRaw) && scaleRaw > 0 ? scaleRaw : 1;
  const radiusRaw = Number(opts.radius);
  const radius = Number.isFinite(radiusRaw) && radiusRaw > 0 ? radiusRaw : 1;

  const normal = latLonToUnit(lat, lon);
  const root = new Group();
  root.name = 'L10-launch-pad';
  root.position.copy(normal).multiplyScalar(radius);
  root.quaternion.setFromUnitVectors(UP, normal);
  root.scale.setScalar(scale);

  // Owned geometry/material sets so dispose() frees everything exactly once.
  const geometries = [];
  const materials = [];
  const track = (geo, mat) => {
    if (geo) geometries.push(geo);
    if (mat) materials.push(mat);
    return mat !== undefined && mat !== null ? mat : geo;
  };

  // ---- Raised hex pad -----------------------------------------------------
  const baseGeo = track(new CylinderGeometry(PAD_BASE_R, PAD_BASE_R * 1.035, PAD_BASE_H, 6));
  const baseMat = track(null, new MeshStandardMaterial({ color: 0x2a3440, metalness: 0.55, roughness: 0.48 }));
  const base = new Mesh(baseGeo, baseMat);
  base.position.y = PAD_BASE_BOTTOM + PAD_BASE_H / 2;
  root.add(base);

  const deckGeo = track(new CylinderGeometry(PAD_DECK_R, PAD_DECK_R, PAD_DECK_H, 6));
  const deckMat = track(null, new MeshStandardMaterial({ color: 0x4d5b6c, metalness: 0.62, roughness: 0.38 }));
  const deck = new Mesh(deckGeo, deckMat);
  deck.position.y = PAD_BASE_BOTTOM + PAD_BASE_H + PAD_DECK_H / 2;
  root.add(deck);

  const centerGeo = track(new CylinderGeometry(0.0105, 0.0115, 0.0012, 6));
  const centerMat = track(null, new MeshStandardMaterial({
    color: 0x1b2530, emissive: 0xffb347, emissiveIntensity: 0.2, metalness: 0.4, roughness: 0.5,
  }));
  const centerMark = new Mesh(centerGeo, centerMat);
  centerMark.position.y = PAD_TOP + 0.0006;
  root.add(centerMark);

  // ---- Lit ring: dark track, 48 instanced segments, additive halo --------
  const trackGeo = track(new TorusGeometry(RING_R, 0.0016, 6, 64));
  const trackMat = track(null, new MeshStandardMaterial({ color: 0x1d2733, metalness: 0.5, roughness: 0.5 }));
  const trackMesh = new Mesh(trackGeo, trackMat);
  trackMesh.rotation.x = Math.PI / 2;
  trackMesh.position.y = PAD_TOP + 0.0004;
  root.add(trackMesh);

  const segGeo = track(new BoxGeometry(1, 1, 1));
  const segMat = track(null, new MeshBasicMaterial({ toneMapped: false }));
  const ringSegs = new InstancedMesh(segGeo, segMat, RING_SEGMENTS);
  ringSegs.frustumCulled = false;
  const segLen = (TAU * RING_R / RING_SEGMENTS) * 0.78;
  {
    const dummy = new Object3D();
    for (let i = 0; i < RING_SEGMENTS; i++) {
      const a = (i / RING_SEGMENTS) * TAU;
      dummy.position.set(Math.cos(a) * RING_R, RING_Y, Math.sin(a) * RING_R);
      dummy.rotation.set(0, -a - Math.PI / 2, 0);
      dummy.scale.set(segLen, 0.0015, 0.0019);
      dummy.updateMatrix();
      ringSegs.setMatrixAt(i, dummy.matrix);
      ringSegs.setColorAt(i, COL_UNLIT);
    }
    ringSegs.instanceMatrix.needsUpdate = true;
    ringSegs.instanceColor.needsUpdate = true;
  }
  root.add(ringSegs);

  const ringHaloGeo = track(new TorusGeometry(RING_R, 0.0034, 8, 64));
  const ringHaloMat = track(null, new MeshBasicMaterial({
    color: 0xffb552, transparent: true, opacity: 0.2, blending: AdditiveBlending,
    depthWrite: false, toneMapped: false,
  }));
  const ringHalo = new Mesh(ringHaloGeo, ringHaloMat);
  ringHalo.rotation.x = Math.PI / 2;
  ringHalo.position.y = RING_Y;
  root.add(ringHalo);

  // ---- Ground glow under/around the pad (additive, shader radial falloff) -
  const glowGeo = track(new PlaneGeometry(0.17, 0.17));
  const glowMat = track(null, makeGroundGlow());
  const groundGlow = new Mesh(glowGeo, glowMat);
  groundGlow.rotation.x = -Math.PI / 2;
  groundGlow.position.y = 0.0038;
  root.add(groundGlow);

  // ---- Docking slots: instanced socket base + lamp + additive halo --------
  const slotBaseGeo = track(new CylinderGeometry(1, 1.08, 1, 6));
  const slotBaseMat = track(null, new MeshStandardMaterial({ color: 0x303a46, metalness: 0.6, roughness: 0.42 }));
  const slotBaseMesh = new InstancedMesh(slotBaseGeo, slotBaseMat, MAX_SLOTS);
  slotBaseMesh.count = 0;
  slotBaseMesh.frustumCulled = false;
  root.add(slotBaseMesh);

  const lampGeo = track(new SphereGeometry(1, 8, 6));
  const lampMat = track(null, new MeshBasicMaterial({ toneMapped: false }));
  const lampMesh = new InstancedMesh(lampGeo, lampMat, MAX_SLOTS);
  lampMesh.count = 0;
  lampMesh.frustumCulled = false;
  root.add(lampMesh);

  const haloGeo = track(new SphereGeometry(1, 8, 6));
  const haloMat = track(null, new MeshBasicMaterial({
    transparent: true, opacity: 1, blending: AdditiveBlending,
    depthWrite: false, toneMapped: false,
  }));
  const haloMesh = new InstancedMesh(haloGeo, haloMat, MAX_SLOTS);
  haloMesh.count = 0;
  haloMesh.frustumCulled = false;
  root.add(haloMesh);

  // ---- Gantry: one InstancedMesh of box struts, platform, arm, claw -------
  const strutList = [];
  const pushStrut = (a, b, t) => strutList.push({ kind: 'strut', a, b, t });
  const pushBox = (center, size) => strutList.push({ kind: 'box', center, size });

  // Tower legs.
  const corners = [
    [GANTRY_X - GANTRY_HALF, GANTRY_Z - GANTRY_HALF],
    [GANTRY_X + GANTRY_HALF, GANTRY_Z - GANTRY_HALF],
    [GANTRY_X - GANTRY_HALF, GANTRY_Z + GANTRY_HALF],
    [GANTRY_X + GANTRY_HALF, GANTRY_Z + GANTRY_HALF],
  ];
  for (const [cx, cz] of corners) pushStrut([cx, 0.0, cz], [cx, GANTRY_TOP, cz], 0.0021);

  // Horizontal rings and diagonal cross-braces on the four faces.
  const levels = [0.014, 0.028, 0.042, 0.056, GANTRY_TOP];
  for (const y of levels) {
    pushStrut([GANTRY_X - GANTRY_HALF, y, GANTRY_Z - GANTRY_HALF], [GANTRY_X + GANTRY_HALF, y, GANTRY_Z - GANTRY_HALF], 0.0014);
    pushStrut([GANTRY_X - GANTRY_HALF, y, GANTRY_Z + GANTRY_HALF], [GANTRY_X + GANTRY_HALF, y, GANTRY_Z + GANTRY_HALF], 0.0014);
    pushStrut([GANTRY_X - GANTRY_HALF, y, GANTRY_Z - GANTRY_HALF], [GANTRY_X - GANTRY_HALF, y, GANTRY_Z + GANTRY_HALF], 0.0014);
    pushStrut([GANTRY_X + GANTRY_HALF, y, GANTRY_Z - GANTRY_HALF], [GANTRY_X + GANTRY_HALF, y, GANTRY_Z + GANTRY_HALF], 0.0014);
  }
  const bays = [[0.002, 0.014], [0.014, 0.028], [0.028, 0.042], [0.042, 0.056]];
  const faces = [
    [[GANTRY_X - GANTRY_HALF, GANTRY_Z - GANTRY_HALF], [GANTRY_X + GANTRY_HALF, GANTRY_Z - GANTRY_HALF]],
    [[GANTRY_X + GANTRY_HALF, GANTRY_Z - GANTRY_HALF], [GANTRY_X + GANTRY_HALF, GANTRY_Z + GANTRY_HALF]],
    [[GANTRY_X + GANTRY_HALF, GANTRY_Z + GANTRY_HALF], [GANTRY_X - GANTRY_HALF, GANTRY_Z + GANTRY_HALF]],
    [[GANTRY_X - GANTRY_HALF, GANTRY_Z + GANTRY_HALF], [GANTRY_X - GANTRY_HALF, GANTRY_Z - GANTRY_HALF]],
  ];
  for (let f = 0; f < faces.length; f++) {
    const [p, q] = faces[f];
    for (let b = 0; b < bays.length; b++) {
      const [y0, y1] = bays[b];
      const flip = (f + b) % 2 === 0;
      const from = flip ? [p[0], y0, p[1]] : [q[0], y0, q[1]];
      const to = flip ? [q[0], y1, q[1]] : [p[0], y1, p[1]];
      pushStrut(from, to, 0.0011);
    }
  }

  // Top platform and antenna mast.
  pushBox([GANTRY_X, GANTRY_TOP + 0.0012, GANTRY_Z], [0.019, 0.0024, 0.019]);
  pushStrut([GANTRY_X + 0.004, GANTRY_TOP + 0.0024, GANTRY_Z + 0.004], [GANTRY_X + 0.004, MAST_TOP, GANTRY_Z + 0.004], 0.0011);

  // Crane arm reaching over the pad, tie strut, cable, hub and three claw prongs.
  const armTip = [-0.004, 0.0675, -0.004];
  pushStrut([GANTRY_X, GANTRY_TOP + 0.0034, GANTRY_Z], armTip, 0.0034);
  pushStrut([GANTRY_X, 0.058, GANTRY_Z], [-0.02, 0.0705, -0.02], 0.0018);
  pushStrut(armTip, [-0.004, 0.038, -0.004], 0.0009);
  pushBox([-0.004, 0.0375, -0.004], [0.003, 0.0024, 0.003]);
  for (let k = 0; k < 3; k++) {
    const a = (k / 3) * TAU + Math.PI / 6;
    const cx = Math.cos(a);
    const cz = Math.sin(a);
    pushStrut(
      [-0.004 + cx * 0.0014, 0.0364, -0.004 + cz * 0.0014],
      [-0.004 + cx * 0.0046, 0.0316, -0.004 + cz * 0.0046],
      0.0009,
    );
  }

  // Deck ribs and six buttress legs holding the raised pad on the sphere.
  for (let k = 0; k < 6; k++) {
    const a = (k / 6) * TAU + Math.PI / 6;
    const cx = Math.cos(a);
    const cz = Math.sin(a);
    pushStrut([cx * 0.012, PAD_TOP + 0.0006, cz * 0.012], [cx * 0.0375, PAD_TOP + 0.0006, cz * 0.0375], 0.0014);
    pushStrut([cx * 0.056, 0.0, cz * 0.056], [cx * 0.048, 0.0042, cz * 0.048], 0.0022);
  }

  const frameGeo = track(new BoxGeometry(1, 1, 1));
  const frameMat = track(null, new MeshStandardMaterial({ color: 0x5a6675, metalness: 0.68, roughness: 0.36 }));
  const frameMesh = new InstancedMesh(frameGeo, frameMat, strutList.length);
  frameMesh.frustumCulled = false;
  {
    const out = new Matrix4();
    for (let i = 0; i < strutList.length; i++) {
      const item = strutList[i];
      if (item.kind === 'strut') strutMatrix(item.a, item.b, item.t, out);
      else boxMatrix(item.center, item.size, out);
      frameMesh.setMatrixAt(i, out);
    }
    frameMesh.instanceMatrix.needsUpdate = true;
  }
  root.add(frameMesh);

  // Gantry beacon on top of the mast.
  const beaconGeo = track(new SphereGeometry(0.0034, 10, 8));
  const beaconMat = track(null, new MeshBasicMaterial({ color: 0xffe2b0, toneMapped: false }));
  const beacon = new Mesh(beaconGeo, beaconMat);
  beacon.position.set(GANTRY_X + 0.004, MAST_TOP + 0.003, GANTRY_Z + 0.004);
  root.add(beacon);

  scene.add(root);

  // ---- State and rendering helpers ---------------------------------------
  let state = { slots: 0, filled: 0, red: 0 };
  let slotSize = 0.0042;
  let awakeLeft = 0;
  let phase = 0;
  let destroyed = false;

  const tmpColor = new Color();
  const tmpColor2 = new Color();
  const slotDummy = new Object3D();

  function rebuildSlotMatrices(count) {
    slotBaseMesh.count = count;
    lampMesh.count = count;
    haloMesh.count = count;
    if (count <= 0) return;
    const spacing = 2 * SLOT_RING_R * Math.sin(Math.PI / Math.max(count, 3));
    slotSize = clamp(spacing * 0.38, 0.0014, 0.0042);
    for (let i = 0; i < count; i++) {
      const { angle, x, z } = makeSlotRadius(i, count);
      // Socket base: low hex plate.
      slotDummy.position.set(x, PAD_TOP + 0.0011, z);
      slotDummy.rotation.set(0, -angle, 0);
      slotDummy.scale.set(slotSize, 0.0022, slotSize);
      slotDummy.updateMatrix();
      slotBaseMesh.setMatrixAt(i, slotDummy.matrix);
      // Lamp: glowing dome in the socket.
      slotDummy.position.set(x, PAD_TOP + 0.0034, z);
      slotDummy.rotation.set(0, 0, 0);
      slotDummy.scale.setScalar(slotSize * 0.62);
      slotDummy.updateMatrix();
      lampMesh.setMatrixAt(i, slotDummy.matrix);
      // Additive halo around the lamp.
      slotDummy.scale.setScalar(slotSize * 1.55);
      slotDummy.updateMatrix();
      haloMesh.setMatrixAt(i, slotDummy.matrix);
    }
    slotBaseMesh.instanceMatrix.needsUpdate = true;
    lampMesh.instanceMatrix.needsUpdate = true;
    haloMesh.instanceMatrix.needsUpdate = true;
  }

  function slotKind(index) {
    const { filled, red } = state;
    if (index >= filled) return 'empty';
    return index >= filled - red ? 'red' : 'gold';
  }

  function applyColors(blink) {
    const { slots, filled, red } = state;
    const fillRatio = slots > 0 ? filled / slots : 0;
    const redRatio = filled > 0 ? red / filled : 0;

    // Ring segments: lit share = filled/slots; last red share of the lit arc is red.
    const litCount = Math.round(fillRatio * RING_SEGMENTS);
    const redCount = Math.round(redRatio * litCount);
    for (let i = 0; i < RING_SEGMENTS; i++) {
      if (i >= litCount) {
        tmpColor.copy(COL_UNLIT);
      } else if (i >= litCount - redCount) {
        tmpColor.copy(COL_RED).multiplyScalar(0.38 + 0.62 * blink);
      } else {
        tmpColor.copy(COL_GOLD);
      }
      ringSegs.setColorAt(i, tmpColor);
    }
    ringSegs.instanceColor.needsUpdate = true;

    // Docking slot lamps and halos.
    for (let i = 0; i < slots; i++) {
      const kind = slotKind(i);
      if (kind === 'gold') {
        lampMesh.setColorAt(i, tmpColor.copy(COL_GOLD));
        haloMesh.setColorAt(i, tmpColor2.copy(COL_HALO_GOLD).multiplyScalar(0.42));
      } else if (kind === 'red') {
        const level = 0.28 + 0.72 * blink;
        lampMesh.setColorAt(i, tmpColor.copy(COL_RED).multiplyScalar(level));
        haloMesh.setColorAt(i, tmpColor2.copy(COL_HALO_RED).multiplyScalar(0.28 + 0.62 * blink));
      } else {
        lampMesh.setColorAt(i, tmpColor.copy(COL_EMPTY));
        haloMesh.setColorAt(i, tmpColor2.setRGB(0, 0, 0));
      }
    }
    if (lampMesh.instanceColor) lampMesh.instanceColor.needsUpdate = true;
    if (haloMesh.instanceColor) haloMesh.instanceColor.needsUpdate = true;

    // Ring halo, ground glow, center mark and gantry beacon.
    const redMix = redRatio * 0.7;
    tmpColor.copy(COL_RING_HALO_GOLD).lerp(COL_RING_HALO_RED, redMix);
    ringHaloMat.color.copy(tmpColor);
    ringHaloMat.opacity = 0.14 + 0.34 * fillRatio + 0.1 * (blink - 0.5) * (red > 0 ? 1 : 0);

    tmpColor.copy(COL_GLOW_GOLD).lerp(COL_GLOW_RED, redMix);
    glowMat.uniforms.uColor.value.copy(tmpColor);
    glowMat.uniforms.uIntensity.value = 0.25 + 0.85 * fillRatio;

    centerMat.emissiveIntensity = 0.18 + 0.9 * fillRatio;
    beaconMat.color.copy(COL_BEACON).multiplyScalar(0.55 + 0.45 * blink);
  }

  function setData(data) {
    if (destroyed) return;
    const next = parsePadData(data);
    const slotsChanged = next.slots !== state.slots;
    state = next;
    if (slotsChanged) rebuildSlotMatrices(state.slots);
    if (state.red > 0) {
      awakeLeft = BLINK_SECONDS;
      phase = 0;
      applyColors(0.5 + 0.5 * Math.sin(phase * TAU));
    } else {
      awakeLeft = 0;
      applyColors(1);
    }
    if (slotsChanged || state.slots > 0) {
      // Ensure instance colors exist after count changes.
      if (lampMesh.instanceColor) lampMesh.instanceColor.needsUpdate = true;
      if (haloMesh.instanceColor) haloMesh.instanceColor.needsUpdate = true;
    }
  }

  function update(dt) {
    if (destroyed) return false;
    if (awakeLeft <= 0) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.25) : 0;
    phase += step * BLINK_HZ;
    awakeLeft = Math.max(0, awakeLeft - step);
    if (awakeLeft <= 0) {
      applyColors(REST_BLINK);
      return false;
    }
    applyColors(0.5 + 0.5 * Math.sin(phase * TAU));
    return true;
  }

  function getStats() {
    let triangles = 0;
    let drawCalls = 0;
    if (!destroyed) {
      root.traverse((obj) => {
        if (!obj.isMesh) return;
        const instances = obj.isInstancedMesh ? obj.count : 1;
        if (instances <= 0) return;
        drawCalls += 1;
        triangles += countTriangles(obj.geometry) * instances;
      });
    }
    return {
      slots: state.slots,
      filled: state.filled,
      red: state.red,
      awake: !destroyed && awakeLeft > 0,
      awakeLeft,
      triangles: Math.round(triangles),
      drawCalls,
      destroyed,
    };
  }

  function dispose() {
    if (destroyed) return;
    destroyed = true;
    if (root.parent) root.parent.remove(root);
    for (const geo of geometries) geo.dispose();
    for (const mat of materials) mat.dispose();
    geometries.length = 0;
    materials.length = 0;
    root.clear();
    state = { slots: 0, filled: 0, red: 0 };
    awakeLeft = 0;
  }

  // Start with no slots shown; the caller pushes live numbers with setData().
  applyColors(1);

  return { setData, update, dispose, getStats };
}
