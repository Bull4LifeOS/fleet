// L3 rockets: stylized rockets on glowing great-circle arcs and trails between
// regions of a planet, plus an upright docked state for an agent that waits.
// Standalone three.js r186 WebGL2 module. No global state, no timers, no network.
//
// Study recipe credit (MIT, three.js r186):
//   studies/world-a-a4-rockets-trails-r1.md section 4 (Recipes 1-3), section 5, section 6:
//   InstancedMesh LatheGeometry rocket fleet, quaternion great-circle slerp arc lifted
//   above the sphere, RawShaderMaterial instanced fading-trail billboards, and
//   Raycaster instanceId (picking hook kept for the host's click layer).
//   studies/world-a-a7-perf-lite-r1.md sections 2-3: render on demand, 0 frames at rest,
//   pixel ratio capped by the host, no per-frame geometry rebuilds.
//   three.js r186 sources: InstancedMesh.js, LatheGeometry.js, Quaternion.js, Vector3.js,
//   ShaderMaterial.js, examples/webgl_instancing_performance.html,
//   examples/webgl_buffergeometry_instancing_billboards.html, examples/webgl_shader.html.
//
// Data shape passed to setData(data):
//   Flight: { id?, from: {lat, lon}, to: {lat, lon}, color?, duration?, delay? }
//   Docked: { id?, docked: true, at: {lat, lon}, color? }
//           (also accepted: state: 'docked', or dock: {lat, lon})
//   lat and lon are degrees, lat in [-90, 90], lon in [-180, 180] (any span is wrapped
//   by the great-circle math). color is a 24-bit number or a CSS colour string.
//   At most MAX_ROCKETS (60) valid items are rendered at once; extra valid items are
//   counted as overflow, malformed items as rejected.
//
// The piece owns no animation loop: the host calls update(dt) from its render-on-demand
// loop, and stops scheduling frames as soon as update(dt) (and isAnimating()) returns false.

import * as THREE from 'three';

export const MAX_ROCKETS = 60;
export const DEFAULT_COLOR = 0xffb347;
export const DEFAULT_DURATION = 9;
export const ARC_SAMPLES = 48;
export const TRAIL_SAMPLES = 14;
export const ROCKET_CENTER_Y = 0.31;

const DEG = Math.PI / 180;
const EPS = 1e-5;
const WARM_WHITE = new THREE.Color(1, 0.95, 0.82);

function isFiniteNumber(value) {
  return typeof value === 'number' && Number.isFinite(value);
}

function clamp(value, lo, hi) {
  return value < lo ? lo : value > hi ? hi : value;
}

/** Convert lat/lon degrees to a unit surface normal (+Y up, lon 0 on +X). */
export function latLonToUnit(lat, lon, out = new THREE.Vector3()) {
  const la = lat * DEG;
  const lo = lon * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/** Parse a {lat, lon} object; returns null when either value is not finite. */
export function parseLatLon(point) {
  if (!point || typeof point !== 'object') return null;
  const lat = Number(point.lat);
  const lon = Number(point.lon);
  if (!Number.isFinite(lat) || !Number.isFinite(lon)) return null;
  return { lat: clamp(lat, -90, 90), lon };
}

/** True when two lat/lon points name the same spot (wrapping longitude). */
export function samePoint(a, b) {
  if (!a || !b) return false;
  const dLon = (((a.lon - b.lon) % 360) + 540) % 360 - 180;
  return Math.abs(a.lat - b.lat) < EPS && Math.abs(dLon) < EPS;
}

/** Parse a colour from a 24-bit number or CSS string, falling back to the warm default. */
export function parseColor(value, fallback = DEFAULT_COLOR, out = new THREE.Color()) {
  try {
    if (isFiniteNumber(value)) {
      out.setHex(Math.trunc(value));
    } else if (typeof value === 'string' && value.trim()) {
      out.setRGB(NaN, NaN, NaN);
      out.set(value.trim());
    } else {
      out.setHex(fallback);
    }
  } catch {
    out.setHex(fallback);
  }
  if (!Number.isFinite(out.r) || !Number.isFinite(out.g) || !Number.isFinite(out.b)) {
    out.setHex(fallback);
  }
  return out;
}

/**
 * Unit direction on the shortest great circle from unit vector from to unit vector to
 * at progress t in [0, 1] (quaternion rotation on the cross-product axis; a stable
 * perpendicular axis is chosen for identical or antipodal points).
 */
export function greatCirclePoint(from, to, t, out = new THREE.Vector3()) {
  const tt = clamp(Number.isFinite(t) ? t : 0, 0, 1);
  if (tt <= 0) return out.copy(from);
  if (tt >= 1) return out.copy(to);
  const dot = clamp(from.dot(to), -1, 1);
  if (dot > 1 - 1e-12) return out.copy(from);
  const axis = new THREE.Vector3().crossVectors(from, to);
  if (axis.lengthSq() < 1e-12) {
    const ref = Math.abs(from.y) < 0.9 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0);
    axis.crossVectors(from, ref);
  }
  axis.normalize();
  const angle = Math.acos(dot);
  const q = new THREE.Quaternion().setFromAxisAngle(axis, angle * tt);
  return out.copy(from).applyQuaternion(q).normalize();
}

/**
 * Build one low-poly rocket geometry: a LatheGeometry nose/fuselage plus four
 * swept fins merged into a single non-indexed BufferGeometry, so the whole fleet
 * is one InstancedMesh draw call. Local +Y is the nose direction; the geometry is
 * centred on the origin so it can rotate around its own middle along the flight tangent.
 */
export function buildRocketGeometry(segments = 12) {
  const seg = Number.isInteger(segments) && segments >= 3 ? segments : 12;
  const profile = [
    new THREE.Vector2(0.000, 0.000),
    new THREE.Vector2(0.044, 0.018),
    new THREE.Vector2(0.052, 0.060),
    new THREE.Vector2(0.064, 0.120),
    new THREE.Vector2(0.064, 0.330),
    new THREE.Vector2(0.054, 0.420),
    new THREE.Vector2(0.036, 0.510),
    new THREE.Vector2(0.000, 0.620),
  ];
  const lathe = new THREE.LatheGeometry(profile, seg);
  lathe.translate(0, -ROCKET_CENTER_Y, 0);
  const body = lathe.toNonIndexed();
  lathe.dispose();

  const finPositions = [];
  const finThickness = 0.012;
  const finProfile = [
    [0.062, -0.060],
    [0.062, -0.270],
    [0.158, -0.292],
  ];
  for (let f = 0; f < 4; f += 1) {
    const a = (45 + f * 90) * DEG;
    const rx = Math.cos(a);
    const rz = Math.sin(a);
    const tx = -Math.sin(a);
    const tz = Math.cos(a);
    const plus = finProfile.map(([r, y]) => [
      rx * r + tx * finThickness * 0.5,
      y,
      rz * r + tz * finThickness * 0.5,
    ]);
    const minus = finProfile.map(([r, y]) => [
      rx * r - tx * finThickness * 0.5,
      y,
      rz * r - tz * finThickness * 0.5,
    ]);
    const pushTri = (p0, p1, p2) => {
      finPositions.push(p0[0], p0[1], p0[2], p1[0], p1[1], p1[2], p2[0], p2[1], p2[2]);
    };
    pushTri(plus[0], plus[1], plus[2]);
    pushTri(minus[0], minus[2], minus[1]);
    for (let e = 0; e < 3; e += 1) {
      const n = (e + 1) % 3;
      pushTri(plus[e], minus[e], minus[n]);
      pushTri(plus[e], minus[n], plus[n]);
    }
  }
  const fins = new THREE.BufferGeometry();
  fins.setAttribute('position', new THREE.Float32BufferAttribute(finPositions, 3));
  fins.computeVertexNormals();

  const bPos = body.attributes.position.array;
  const bNor = body.attributes.normal.array;
  const fPos = fins.attributes.position.array;
  const fNor = fins.attributes.normal.array;
  const positions = new Float32Array(bPos.length + fPos.length);
  const normals = new Float32Array(bNor.length + fNor.length);
  positions.set(bPos, 0);
  positions.set(fPos, bPos.length);
  normals.set(bNor, 0);
  normals.set(fNor, bNor.length);
  body.dispose();
  fins.dispose();

  const merged = new THREE.BufferGeometry();
  merged.setAttribute('position', new THREE.BufferAttribute(positions, 3));
  merged.setAttribute('normal', new THREE.BufferAttribute(normals, 3));
  merged.computeBoundingSphere();
  return merged;
}

/**
 * Precompute great-circle samples between two surface points, lifted by a
 * sin(pi*t) altitude arch. Handles same-point and antipodal endpoints safely.
 */
function buildArc(rocket, radius, baseAltitude, archAltitude, sampleCount) {
  const fromU = latLonToUnit(rocket.from.lat, rocket.from.lon);
  const toU = latLonToUnit(rocket.to.lat, rocket.to.lon);
  const dot = clamp(fromU.dot(toU), -1, 1);
  const angle = Math.acos(dot);
  if (angle < 1e-4) return null;

  const pts = [];
  const count = sampleCount;
  for (let k = 0; k <= count; k += 1) {
    const t = k / count;
    const dir = greatCirclePoint(fromU, toU, t, new THREE.Vector3());
    const alt = baseAltitude + archAltitude * Math.sin(Math.PI * t);
    pts.push(dir.multiplyScalar(radius * (1 + alt)));
  }
  const tans = [];
  for (let k = 0; k <= count; k += 1) {
    const a = pts[Math.max(0, k - 1)];
    const b = pts[Math.min(count, k + 1)];
    const tangent = new THREE.Vector3().subVectors(b, a);
    if (tangent.lengthSq() < 1e-12) tangent.set(0, 1, 0);
    else tangent.normalize();
    tans.push(tangent);
  }
  let arcLength = 0;
  for (let k = 1; k <= count; k += 1) arcLength += pts[k].distanceTo(pts[k - 1]);
  return { pts, tans, arcLength, count };
}

/** Sample a precomputed arc at progress t in [0, 1] (position and unit tangent). */
function sampleArc(arc, t, outPos, outTan) {
  const tt = clamp(t, 0, 1);
  const f = tt * arc.count;
  const i = Math.min(arc.count - 1, Math.floor(f));
  const a = f - i;
  outPos.lerpVectors(arc.pts[i], arc.pts[i + 1], a);
  outTan.lerpVectors(arc.tans[i], arc.tans[i + 1], a);
  if (outTan.lengthSq() < 1e-12) outTan.set(0, 1, 0);
  else outTan.normalize();
}

/** Build an upright pose on the surface (local +Y = surface normal). */
function computeDockPose(at, radius, worldScale, lift, outPos, outQuat) {
  const n = latLonToUnit(at.lat, at.lon, new THREE.Vector3());
  outPos.copy(n).multiplyScalar(radius + ROCKET_CENTER_Y * worldScale + lift);
  const ref = Math.abs(n.y) < 0.9 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0);
  const z = ref.addScaledVector(n, -ref.dot(n)).normalize();
  const x = new THREE.Vector3().crossVectors(n, z).normalize();
  const m = new THREE.Matrix4().makeBasis(x, n, z);
  outQuat.setFromRotationMatrix(m);
}

/** Build a flight pose: position on the arc, local +Y along the tangent, +Z outward. */
function computeFlightPose(arc, t, outPos, outTan, outQuat, scratch) {
  sampleArc(arc, t, outPos, outTan);
  scratch.radial.copy(outPos).normalize();
  scratch.outward.copy(scratch.radial).addScaledVector(outTan, -scratch.radial.dot(outTan));
  if (scratch.outward.lengthSq() < 1e-8) scratch.outward.copy(scratch.radial);
  scratch.outward.normalize();
  scratch.x.crossVectors(outTan, scratch.outward);
  if (scratch.x.lengthSq() < 1e-8) {
    scratch.x.crossVectors(outTan, scratch.radial);
    if (scratch.x.lengthSq() < 1e-8) scratch.x.set(1, 0, 0);
  }
  scratch.x.normalize();
  scratch.z.crossVectors(scratch.x, outTan).normalize();
  scratch.basis.makeBasis(scratch.x, outTan, scratch.z);
  outQuat.setFromRotationMatrix(scratch.basis);
}

const TRAIL_VERTEX = /* glsl */ `
attribute vec3 aPos;
attribute vec3 aDir;
attribute vec3 aColor;
attribute vec4 aParams; // x width, y length, z alpha, w heat
uniform float uDirScale;
varying vec2 vUv;
varying vec3 vColor;
varying float vAlpha;
varying float vHeat;
void main() {
  vUv = position.xy + 0.5;
  vColor = aColor;
  vAlpha = aParams.z;
  vHeat = aParams.w;
  vec4 mvC = modelViewMatrix * vec4(aPos, 1.0);
  vec4 clipC = projectionMatrix * mvC;
  vec4 mvA = modelViewMatrix * vec4(aPos + aDir * uDirScale, 1.0);
  vec4 clipA = projectionMatrix * mvA;
  vec2 ndcC = clipC.xy / max(abs(clipC.w), 1e-4);
  vec2 ndcA = clipA.xy / max(abs(clipA.w), 1e-4);
  float aspect = projectionMatrix[1][1] / projectionMatrix[0][0];
  vec2 dir = ndcA - ndcC;
  dir.x *= aspect;
  float dl = length(dir);
  dir = dl > 1e-6 ? dir / dl : vec2(0.0, 1.0);
  vec2 perp = vec2(-dir.y, dir.x);
  vec2 units = dir * position.y * aParams.y + perp * position.x * aParams.x;
  clipC.xy += units * projectionMatrix[1][1] * vec2(1.0 / aspect, 1.0);
  gl_Position = clipC;
}
`;

const TRAIL_FRAGMENT = /* glsl */ `
varying vec2 vUv;
varying vec3 vColor;
varying float vAlpha;
varying float vHeat;
void main() {
  float x = abs(vUv.x * 2.0 - 1.0);
  float y = abs(vUv.y * 2.0 - 1.0);
  float across = 1.0 - smoothstep(0.0, 1.0, x);
  float along = 1.0 - smoothstep(0.0, 1.0, y);
  float falloff = across * across * along;
  float core = across * across * across * along;
  vec3 col = vColor * (1.0 + vHeat * 1.6) + vec3(vHeat * 0.35);
  gl_FragColor = vec4(col, vAlpha * (falloff * 0.55 + core * 0.75));
  #include <colorspace_fragment>
}
`;

const ARC_VERTEX = /* glsl */ `
attribute vec3 aTangent;
attribute vec3 aColor;
attribute float aSide;
attribute float aT;
attribute float aArcT;
attribute float aAlpha;
uniform float uArcWidth;
uniform float uDirScale;
varying float vSide;
varying float vT;
varying float vArcT;
varying float vAlpha;
varying vec3 vColor;
void main() {
  vSide = aSide;
  vT = aT;
  vArcT = aArcT;
  vAlpha = aAlpha;
  vColor = aColor;
  vec4 mvC = modelViewMatrix * vec4(position, 1.0);
  vec4 clipC = projectionMatrix * mvC;
  vec4 mvA = modelViewMatrix * vec4(position + aTangent * uDirScale, 1.0);
  vec4 clipA = projectionMatrix * mvA;
  vec2 ndcC = clipC.xy / max(abs(clipC.w), 1e-4);
  vec2 ndcA = clipA.xy / max(abs(clipA.w), 1e-4);
  float aspect = projectionMatrix[1][1] / projectionMatrix[0][0];
  vec2 dir = ndcA - ndcC;
  dir.x *= aspect;
  float dl = length(dir);
  dir = dl > 1e-6 ? dir / dl : vec2(0.0, 1.0);
  vec2 perp = vec2(-dir.y, dir.x);
  clipC.xy += perp * aSide * uArcWidth * projectionMatrix[1][1] * vec2(1.0 / aspect, 1.0);
  gl_Position = clipC;
}
`;

const ARC_FRAGMENT = /* glsl */ `
varying float vSide;
varying float vT;
varying float vArcT;
varying float vAlpha;
varying vec3 vColor;
void main() {
  float edge = 1.0 - abs(vSide);
  float body = smoothstep(0.0, 0.85, edge);
  float core = smoothstep(0.55, 1.0, edge);
  float passed = 1.0 - smoothstep(vArcT - 0.06, vArcT + 0.025, vT);
  float ends = smoothstep(0.0, 0.03, vT) * (1.0 - smoothstep(0.97, 1.0, vT));
  float alpha = (0.18 + 0.62 * passed) * body + core * (0.12 + 0.42 * passed);
  gl_FragColor = vec4(vColor * (0.9 + 0.8 * passed + 0.5 * core), alpha * vAlpha * ends);
  #include <colorspace_fragment>
}
`;

/**
 * Add the L3 rockets piece to a scene.
 * scene is the host THREE.Scene or Group; camera is kept for parity with other pieces
 * (picking is the host click layer's job through the body mesh name and instance ids).
 * opts: planetRadius, defaultColor, duration, baseAltitude, archAltitude, arcSamples,
 * arcWidth, trailSamples, trailSeconds, trailWidth, flareWidth, flareLength,
 * rocketScale, dockedScale, arrivalFade, dockedDim.
 * Returns { setData, update, dispose, isAnimating, stats }.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene || typeof scene.add !== 'function') {
    throw new TypeError('addPiece(scene, camera, opts): scene must be a THREE.Scene or Group');
  }
  const planetRadius = isFiniteNumber(opts.planetRadius) && opts.planetRadius > 0 ? opts.planetRadius : 10;
  const planetScale = planetRadius / 10;
  const defaultColor = opts.defaultColor ?? DEFAULT_COLOR;
  const defaultDuration = isFiniteNumber(opts.duration) && opts.duration > 0 ? opts.duration : DEFAULT_DURATION;
  const baseAltitude = isFiniteNumber(opts.baseAltitude) ? opts.baseAltitude : 0.035;
  const archAltitude = isFiniteNumber(opts.archAltitude) ? opts.archAltitude : 0.14;
  const arcSamples = Number.isInteger(opts.arcSamples) && opts.arcSamples >= 8 ? opts.arcSamples : ARC_SAMPLES;
  const arcWidth = isFiniteNumber(opts.arcWidth) ? opts.arcWidth : 0.05;
  const trailSamples = Number.isInteger(opts.trailSamples) && opts.trailSamples >= 2 ? opts.trailSamples : TRAIL_SAMPLES;
  const trailSeconds = isFiniteNumber(opts.trailSeconds) ? opts.trailSeconds : 1.4;
  const trailWidth = isFiniteNumber(opts.trailWidth) ? opts.trailWidth : 0.11;
  const flareWidth = isFiniteNumber(opts.flareWidth) ? opts.flareWidth : 0.3;
  const flareLength = isFiniteNumber(opts.flareLength) ? opts.flareLength : 0.78;
  const rocketScale = isFiniteNumber(opts.rocketScale) && opts.rocketScale > 0 ? opts.rocketScale : 1;
  const dockedScale = isFiniteNumber(opts.dockedScale) && opts.dockedScale > 0 ? opts.dockedScale : 0.82;
  const arrivalFade = isFiniteNumber(opts.arrivalFade) && opts.arrivalFade >= 0 ? opts.arrivalFade : 0.8;
  const dockedDim = isFiniteNumber(opts.dockedDim) ? opts.dockedDim : 0.58;
  const flightScale = rocketScale * planetScale;
  const dockWorldScale = dockedScale * planetScale;
  const lift = 0.012 * planetScale;
  const dirScale = Math.max(0.05, planetRadius * 0.005);
  void camera;

  const group = new THREE.Group();
  group.name = 'L3-rockets';
  scene.add(group);

  // --- Shared rocket body geometry + InstancedMesh (1 draw call) ---
  const bodyGeometry = buildRocketGeometry();
  const bodyMaterial = new THREE.MeshStandardMaterial({
    color: 0xffffff,
    roughness: 0.38,
    metalness: 0.08,
    emissive: 0x2a1404,
    emissiveIntensity: 0.6,
    side: THREE.DoubleSide,
  });
  const bodyMesh = new THREE.InstancedMesh(bodyGeometry, bodyMaterial, MAX_ROCKETS);
  bodyMesh.name = 'L3-rocket-bodies';
  bodyMesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  bodyMesh.frustumCulled = false;
  bodyMesh.count = 0;
  bodyMesh.visible = false;
  group.add(bodyMesh);

  // --- Arc ribbon geometry (1 draw call, rebuilt on setData, progress updated per frame) ---
  const arcGeometry = new THREE.BufferGeometry();
  const arcMaterial = new THREE.ShaderMaterial({
    uniforms: {
      uArcWidth: { value: arcWidth * planetScale },
      uDirScale: { value: dirScale },
    },
    vertexShader: ARC_VERTEX,
    fragmentShader: ARC_FRAGMENT,
    transparent: true,
    depthWrite: false,
    depthTest: true,
    blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
  });
  const arcMesh = new THREE.Mesh(arcGeometry, arcMaterial);
  arcMesh.name = 'L3-rocket-arcs';
  arcMesh.frustumCulled = false;
  arcMesh.visible = false;
  arcMesh.renderOrder = 2;
  group.add(arcMesh);

  // --- Trail + head-flare billboards (1 draw call, instanced additive quads) ---
  const trailGeometry = new THREE.InstancedBufferGeometry();
  trailGeometry.setAttribute('position', new THREE.Float32BufferAttribute([
    -0.5, -0.5, 0,
    0.5, -0.5, 0,
    -0.5, 0.5, 0,
    0.5, 0.5, 0,
  ], 3));
  trailGeometry.setIndex([0, 1, 2, 2, 1, 3]);
  const trailCapacity = MAX_ROCKETS * (trailSamples + 2);
  const trailPos = new Float32Array(trailCapacity * 3);
  const trailDir = new Float32Array(trailCapacity * 3);
  const trailColor = new Float32Array(trailCapacity * 3);
  const trailParams = new Float32Array(trailCapacity * 4);
  const trailPosAttr = new THREE.InstancedBufferAttribute(trailPos, 3).setUsage(THREE.DynamicDrawUsage);
  const trailDirAttr = new THREE.InstancedBufferAttribute(trailDir, 3).setUsage(THREE.DynamicDrawUsage);
  const trailColorAttr = new THREE.InstancedBufferAttribute(trailColor, 3).setUsage(THREE.DynamicDrawUsage);
  const trailParamsAttr = new THREE.InstancedBufferAttribute(trailParams, 4).setUsage(THREE.DynamicDrawUsage);
  trailGeometry.setAttribute('aPos', trailPosAttr);
  trailGeometry.setAttribute('aDir', trailDirAttr);
  trailGeometry.setAttribute('aColor', trailColorAttr);
  trailGeometry.setAttribute('aParams', trailParamsAttr);
  trailGeometry.instanceCount = 0;
  const trailMaterial = new THREE.ShaderMaterial({
    uniforms: { uDirScale: { value: dirScale } },
    vertexShader: TRAIL_VERTEX,
    fragmentShader: TRAIL_FRAGMENT,
    transparent: true,
    depthWrite: false,
    depthTest: true,
    blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
  });
  const trailMesh = new THREE.Mesh(trailGeometry, trailMaterial);
  trailMesh.name = 'L3-rocket-trails';
  trailMesh.frustumCulled = false;
  trailMesh.visible = false;
  trailMesh.renderOrder = 3;
  group.add(trailMesh);

  // --- Per-instance scratch (no per-frame allocations) ---
  const matrix = new THREE.Matrix4();
  const scaleVec = new THREE.Vector3();
  const sColor = new THREE.Color();
  const sPos = new THREE.Vector3();
  const sQuat = new THREE.Quaternion();
  const sTan = new THREE.Vector3();
  const sTrailPos = new THREE.Vector3();
  const sTrailTan = new THREE.Vector3();
  const sHeadPos = new THREE.Vector3();
  const flightScratch = {
    radial: new THREE.Vector3(),
    outward: new THREE.Vector3(),
    x: new THREE.Vector3(),
    z: new THREE.Vector3(),
    basis: new THREE.Matrix4(),
  };

  const rockets = [];
  const arcs = [];
  let arcVertexData = null;
  let arcArcT = null;
  let arcAlpha = null;
  let arcVertCount = 0;
  let disposed = false;
  let rejected = 0;
  let overflow = 0;

  function clearArcGeometry() {
    if (arcGeometry.index) arcGeometry.setIndex(null);
    for (const name of Object.keys(arcGeometry.attributes)) arcGeometry.deleteAttribute(name);
    arcVertexData = null;
    arcArcT = null;
    arcAlpha = null;
    arcVertCount = 0;
  }

  function rebuildArcGeometry() {
    arcs.length = 0;
    for (const r of rockets) {
      if (r.kind !== 'flight' || !r.arc) continue;
      r.arcIndex = arcs.length;
      arcs.push(r);
    }
    clearArcGeometry();
    if (!arcs.length) {
      arcMesh.visible = false;
      return;
    }
    const vertsPerArc = (arcSamples + 1) * 2;
    const totalVerts = arcs.length * vertsPerArc;
    arcVertCount = totalVerts;
    const positions = new Float32Array(totalVerts * 3);
    const tangents = new Float32Array(totalVerts * 3);
    const colors = new Float32Array(totalVerts * 3);
    const sides = new Float32Array(totalVerts);
    const ts = new Float32Array(totalVerts);
    arcArcT = new Float32Array(totalVerts);
    arcAlpha = new Float32Array(totalVerts);
    const indices = new Uint32Array(arcs.length * arcSamples * 6);
    let v = 0;
    let ii = 0;
    arcs.forEach((r, ai) => {
      const arc = r.arc;
      const base = ai * vertsPerArc;
      for (let k = 0; k <= arcSamples; k += 1) {
        const p = arc.pts[k];
        const tan = arc.tans[k];
        for (let side = 0; side < 2; side += 1) {
          const vi = v * 3;
          positions[vi] = p.x;
          positions[vi + 1] = p.y;
          positions[vi + 2] = p.z;
          tangents[vi] = tan.x;
          tangents[vi + 1] = tan.y;
          tangents[vi + 2] = tan.z;
          colors[vi] = r.color.r;
          colors[vi + 1] = r.color.g;
          colors[vi + 2] = r.color.b;
          sides[v] = side === 0 ? -1 : 1;
          ts[v] = k / arcSamples;
          v += 1;
        }
        if (k < arcSamples) {
          const a0 = base + k * 2;
          const a1 = a0 + 1;
          const b0 = a0 + 2;
          const b1 = a0 + 3;
          indices[ii] = a0;
          indices[ii + 1] = a1;
          indices[ii + 2] = b1;
          indices[ii + 3] = a0;
          indices[ii + 4] = b1;
          indices[ii + 5] = b0;
          ii += 6;
        }
      }
    });
    arcVertexData = true;
    arcGeometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    arcGeometry.setAttribute('aTangent', new THREE.BufferAttribute(tangents, 3));
    arcGeometry.setAttribute('aColor', new THREE.BufferAttribute(colors, 3));
    arcGeometry.setAttribute('aSide', new THREE.BufferAttribute(sides, 1));
    arcGeometry.setAttribute('aT', new THREE.BufferAttribute(ts, 1));
    arcGeometry.setAttribute('aArcT', new THREE.BufferAttribute(arcArcT, 1).setUsage(THREE.DynamicDrawUsage));
    arcGeometry.setAttribute('aAlpha', new THREE.BufferAttribute(arcAlpha, 1).setUsage(THREE.DynamicDrawUsage));
    arcGeometry.setIndex(new THREE.BufferAttribute(indices, 1));
    arcGeometry.computeBoundingSphere();
  }

  function writeTrailInstance(index, p, tan, color, width, length, alpha, heat) {
    const i3 = index * 3;
    trailPos[i3] = p.x;
    trailPos[i3 + 1] = p.y;
    trailPos[i3 + 2] = p.z;
    trailDir[i3] = tan.x;
    trailDir[i3 + 1] = tan.y;
    trailDir[i3 + 2] = tan.z;
    trailColor[i3] = color.r;
    trailColor[i3 + 1] = color.g;
    trailColor[i3 + 2] = color.b;
    const i4 = index * 4;
    trailParams[i4] = width;
    trailParams[i4 + 1] = length;
    trailParams[i4 + 2] = alpha;
    trailParams[i4 + 3] = heat;
  }

  function makeDocked(id, color, at, pos, quat) {
    return {
      id,
      kind: 'docked',
      color,
      flareColor: color.clone().lerp(WARM_WHITE, 0.55),
      at,
      from: at,
      to: at,
      elapsed: 0,
      delay: 0,
      duration: 1,
      t: 1,
      arrived: false,
      arrivalAge: 0,
      arc: null,
      arcIndex: -1,
      flyingPose: false,
      dockPos: pos,
      dockQuat: quat,
      launchPos: pos.clone(),
      launchQuat: quat.clone(),
      curPos: pos.clone(),
      curTan: new THREE.Vector3(0, 1, 0),
    };
  }

  function updateVisuals(dt) {
    if (disposed) return false;

    // Advance flight state.
    for (const r of rockets) {
      if (r.kind !== 'flight') continue;
      if (!r.arrived) {
        r.elapsed += dt;
        const rawT = (r.elapsed - r.delay) / r.duration;
        if (rawT >= 1) {
          r.t = 1;
          r.arrived = true;
          r.arrivalAge = Math.max(0, r.elapsed - r.delay - r.duration);
        } else {
          r.t = Math.max(0, rawT);
        }
      } else {
        r.arrivalAge += dt;
      }
      if (r.arrived && r.arrivalAge >= arrivalFade) {
        r.kind = 'docked';
        r.at = r.to;
        r.t = 1;
        r.arrived = false;
        r.arrivalAge = 0;
        r.flyingPose = false;
        r.curPos.copy(r.dockPos);
        r.curTan.set(0, 1, 0);
      }
    }

    // Rocket bodies: docked + waiting + flying in one InstancedMesh.
    bodyMesh.count = rockets.length;
    bodyMesh.visible = rockets.length > 0;
    for (let i = 0; i < rockets.length; i += 1) {
      const r = rockets[i];
      if (r.kind === 'flight') {
        if (!r.arrived && r.elapsed <= r.delay + 1e-9) {
          sPos.copy(r.launchPos);
          sQuat.copy(r.launchQuat);
          scaleVec.set(dockWorldScale, dockWorldScale, dockWorldScale);
          sColor.copy(r.color);
          r.flyingPose = false;
          r.curPos.copy(sPos);
          r.curTan.set(0, 1, 0);
        } else {
          computeFlightPose(r.arc, r.t, sPos, sTan, sQuat, flightScratch);
          scaleVec.set(flightScale, flightScale, flightScale);
          sColor.copy(r.color);
          r.flyingPose = true;
          r.curPos.copy(sPos);
          r.curTan.copy(sTan);
        }
      } else {
        sPos.copy(r.dockPos);
        sQuat.copy(r.dockQuat);
        scaleVec.set(dockWorldScale, dockWorldScale, dockWorldScale);
        sColor.copy(r.color).multiplyScalar(dockedDim);
        r.flyingPose = false;
      }
      matrix.compose(sPos, sQuat, scaleVec);
      bodyMesh.setMatrixAt(i, matrix);
      bodyMesh.setColorAt(i, sColor);
    }
    bodyMesh.instanceMatrix.needsUpdate = true;
    if (bodyMesh.instanceColor) bodyMesh.instanceColor.needsUpdate = true;

    // Arcs: bright on the flown part, faint on the path ahead, fade after arrival.
    if (arcVertexData) {
      const vertsPerArc = (arcSamples + 1) * 2;
      let anyArcVisible = false;
      arcs.forEach((r, ai) => {
        let t = 1;
        let a = 0;
        if (r.kind === 'flight') {
          if (!r.arrived) {
            t = r.t;
            a = 1;
          } else {
            t = 1;
            a = arrivalFade > 0 ? Math.max(0, 1 - r.arrivalAge / arrivalFade) : 0;
          }
        }
        if (a > 0.002) anyArcVisible = true;
        const start = ai * vertsPerArc;
        for (let k = 0; k < vertsPerArc; k += 1) {
          arcArcT[start + k] = t;
          arcAlpha[start + k] = a;
        }
      });
      arcGeometry.attributes.aArcT.needsUpdate = true;
      arcGeometry.attributes.aAlpha.needsUpdate = true;
      arcMesh.visible = anyArcVisible;
    } else {
      arcMesh.visible = false;
    }

    // Trails + head flares for flying rockets only.
    let count = 0;
    for (const r of rockets) {
      if (r.kind !== 'flight' || !r.flyingPose) continue;
      const fade = r.arrived ? (arrivalFade > 0 ? Math.max(0, 1 - r.arrivalAge / arrivalFade) : 0) : 1;
      if (fade <= 0.001) continue;
      if (r.t <= 1e-4) {
        sampleArc(r.arc, 0, sTrailPos, sTrailTan);
        sHeadPos.copy(sTrailPos).addScaledVector(sTrailTan, -0.30 * flightScale);
        if (count < trailCapacity) {
          writeTrailInstance(
            count,
            sHeadPos,
            sTrailTan,
            r.flareColor,
            flareWidth * flightScale,
            flareLength * flightScale,
            0.75 * fade,
            1,
          );
          count += 1;
        }
        continue;
      }
      const spanT = Math.min(0.45, trailSeconds / Math.max(r.duration, 1e-3));
      const tStart = Math.max(0, r.t - spanT);
      const actualSpan = r.t - tStart;
      const segLen = actualSpan > 0 ? (actualSpan * r.arc.arcLength) / (trailSamples - 1) : 0.1;
      const headFactor = actualSpan > 1e-4 ? Math.min(1, (actualSpan / spanT) * 2.2) : 0;
      for (let k = 0; k < trailSamples; k += 1) {
        const ageFrac = k / (trailSamples - 1);
        const tt = r.t - actualSpan * ageFrac;
        sampleArc(r.arc, tt, sTrailPos, sTrailTan);
        const alpha = fade * headFactor * Math.pow(1 - ageFrac, 1.55) * 0.9;
        if (alpha <= 0.004) continue;
        const width = (trailWidth * (1 - 0.62 * ageFrac) + 0.014) * flightScale;
        const length = Math.max(0.05 * planetScale, segLen * 2.1);
        if (count >= trailCapacity) break;
        writeTrailInstance(count, sTrailPos, sTrailTan, r.color, width, length, alpha, 0);
        count += 1;
      }
      sampleArc(r.arc, r.t, sTrailPos, sTrailTan);
      sHeadPos.copy(sTrailPos).addScaledVector(sTrailTan, -0.30 * flightScale);
      if (count < trailCapacity) {
        writeTrailInstance(
          count,
          sHeadPos,
          sTrailTan,
          r.flareColor,
          flareWidth * flightScale,
          flareLength * flightScale,
          0.95 * fade,
          1,
        );
        count += 1;
      }
    }
    trailGeometry.instanceCount = count;
    trailMesh.visible = count > 0;
    if (count > 0) {
      trailPosAttr.needsUpdate = true;
      trailDirAttr.needsUpdate = true;
      trailColorAttr.needsUpdate = true;
      trailParamsAttr.needsUpdate = true;
    }
    return true;
  }

  /**
   * Replace the fleet data. Flights keep their progress by id when their endpoints
   * are unchanged; malformed items are skipped and counted; valid items beyond
   * MAX_ROCKETS are ignored and counted as overflow.
   */
  function setData(data) {
    if (disposed) return;
    const list = Array.isArray(data) ? data : [];
    const prev = new Map();
    for (const r of rockets) if (r.id != null) prev.set(r.id, r);

    rockets.length = 0;
    rejected = 0;
    overflow = 0;
    for (let i = 0; i < list.length; i += 1) {
      const raw = list[i];
      if (!raw || typeof raw !== 'object') {
        rejected += 1;
        continue;
      }
      const id = raw.id != null ? String(raw.id) : `#${i}`;
      const color = parseColor(raw.color, defaultColor, new THREE.Color());
      const dockedRequested =
        raw.docked === true || raw.state === 'docked' || (raw.dock != null && raw.to == null);

      if (dockedRequested) {
        const at = parseLatLon(raw.at ?? raw.from ?? raw.dock);
        if (!at) {
          rejected += 1;
          continue;
        }
        if (rockets.length >= MAX_ROCKETS) {
          overflow += 1;
          continue;
        }
        const pos = new THREE.Vector3();
        const quat = new THREE.Quaternion();
        computeDockPose(at, planetRadius, dockWorldScale, lift, pos, quat);
        rockets.push(makeDocked(id, color, at, pos, quat));
        continue;
      }

      const from = parseLatLon(raw.from);
      const to = parseLatLon(raw.to);
      if (!from || !to) {
        rejected += 1;
        continue;
      }
      if (rockets.length >= MAX_ROCKETS) {
        overflow += 1;
        continue;
      }
      if (samePoint(from, to)) {
        const pos = new THREE.Vector3();
        const quat = new THREE.Quaternion();
        computeDockPose(from, planetRadius, dockWorldScale, lift, pos, quat);
        rockets.push(makeDocked(id, color, from, pos, quat));
        continue;
      }
      const duration = isFiniteNumber(raw.duration) && raw.duration > 0 ? Math.max(0.1, raw.duration) : defaultDuration;
      const delay = isFiniteNumber(raw.delay) && raw.delay > 0 ? raw.delay : 0;
      const arc = buildArc({ from, to }, planetRadius, baseAltitude, archAltitude, arcSamples);
      if (!arc) {
        const pos = new THREE.Vector3();
        const quat = new THREE.Quaternion();
        computeDockPose(from, planetRadius, dockWorldScale, lift, pos, quat);
        rockets.push(makeDocked(id, color, from, pos, quat));
        continue;
      }
      const launchPos = new THREE.Vector3();
      const launchQuat = new THREE.Quaternion();
      const dockPos = new THREE.Vector3();
      const dockQuat = new THREE.Quaternion();
      computeDockPose(from, planetRadius, dockWorldScale, lift, launchPos, launchQuat);
      computeDockPose(to, planetRadius, dockWorldScale, lift, dockPos, dockQuat);
      const r = {
        id,
        kind: 'flight',
        color,
        flareColor: color.clone().lerp(WARM_WHITE, 0.55),
        from,
        to,
        elapsed: 0,
        delay,
        duration,
        t: 0,
        arrived: false,
        arrivalAge: 0,
        arc,
        arcIndex: -1,
        flyingPose: false,
        dockPos,
        dockQuat,
        launchPos,
        launchQuat,
        curPos: launchPos.clone(),
        curTan: new THREE.Vector3(0, 1, 0),
      };
      const older = prev.get(id);
      if (older && older.kind === 'flight' && samePoint(older.from, from) && samePoint(older.to, to)) {
        r.elapsed = older.elapsed;
        r.arrived = older.arrived;
        r.arrivalAge = older.arrivalAge;
        r.t = older.t;
      }
      rockets.push(r);
    }

    rebuildArcGeometry();
    updateVisuals(0);
  }

  /**
   * Advance the piece by dt seconds and rewrite GPU buffers only while something
   * moves. Returns true while any flight is still waiting, flying or arriving.
   * Call it from the host render loop; the piece owns no rAF/timer.
   */
  function update(dt) {
    if (disposed) return false;
    if (!isAnimating()) return false;
    const step = isFiniteNumber(dt) && dt > 0 ? dt : 0;
    if (step > 0) updateVisuals(step);
    return isAnimating();
  }

  /** True while any flight still needs frames; false when all rockets are docked. */
  function isAnimating() {
    if (disposed) return false;
    return rockets.some((r) => r.kind === 'flight');
  }

  /** Read-only counters for tests, the demo HUD and the README measurements. */
  function stats() {
    let flying = 0;
    let docked = 0;
    for (const r of rockets) {
      if (r.kind === 'flight') flying += 1;
      else docked += 1;
    }
    const bodyTris = bodyGeometry.attributes.position.count / 3;
    let drawCalls = 0;
    let triangles = 0;
    if (bodyMesh.visible && bodyMesh.count > 0) {
      drawCalls += 1;
      triangles += bodyMesh.count * bodyTris;
    }
    if (arcMesh.visible && arcGeometry.index) {
      drawCalls += 1;
      triangles += arcGeometry.index.count / 3;
    }
    if (trailMesh.visible && trailGeometry.instanceCount > 0) {
      drawCalls += 1;
      triangles += trailGeometry.instanceCount * 2;
    }
    return {
      total: rockets.length,
      flying,
      docked,
      rejected,
      overflow,
      maxRockets: MAX_ROCKETS,
      drawCalls,
      triangles,
      arcSamples,
      animating: isAnimating(),
    };
  }

  /** Remove every owned object and GPU resource; caller keeps scene and camera. */
  function dispose() {
    if (disposed) return;
    disposed = true;
    scene.remove(group);
    if (typeof bodyMesh.dispose === 'function') bodyMesh.dispose();
    bodyGeometry.dispose();
    bodyMaterial.dispose();
    clearArcGeometry();
    arcGeometry.dispose();
    arcMaterial.dispose();
    trailGeometry.dispose();
    trailMaterial.dispose();
    rockets.length = 0;
    arcs.length = 0;
  }

  return { setData, update, dispose, isAnimating, stats };
}
