/**
 * L16 look piece: the Crystal city.
 *
 * Standalone three.js r186 (WebGL2) module. It carries no global state, does no
 * network I/O and knows no hub data: every facet comes from `setData(data)`.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 *
 * Data shape (see README): rows `{ page, ageMin, limitMin }`. Each valid row owns one
 * crystal shard and its one broad front facet. A facet glows while its page is fresh
 * (`ageMin < limitMin`) and dims with procedural cracks once stale (`ageMin >= limitMin`).
 * Non-object rows are ignored; objects with a missing page name or non-finite / non-positive
 * limits are dropped. `update(dt)` returns true only while settling or moving.
 */
import {
  AdditiveBlending,
  BufferGeometry,
  Color,
  Euler,
  Float32BufferAttribute,
  Group,
  InstancedBufferAttribute,
  InstancedMesh,
  Matrix4,
  Mesh,
  MeshBasicMaterial,
  Quaternion,
  ShaderMaterial,
  TorusGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const SETTLE_SECONDS = 0.85;
const CLUSTER_SCALE = 0.05;

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

/** Parse a {lat, lon} point; returns null when either value is not finite. */
export function parseLatLon(point) {
  if (!point || typeof point !== 'object') return null;
  const lat = Number(point.lat);
  const lon = Number(point.lon);
  if (!Number.isFinite(lat) || !Number.isFinite(lon)) return null;
  return { lat: clamp(lat, -90, 90), lon };
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches L1/L7). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
}

/**
 * Validate and classify page rows. Fresh is `ageMin < limitMin`; a row at or past its
 * limit is stale and gets a crack strength from 0.55 (at the limit) to 1.0 (twice over).
 */
export function normalizePageRows(data) {
  const list = Array.isArray(data) ? data : [];
  const result = { rows: [], raw: list.length, accepted: 0, dropped: 0, ignored: 0 };
  for (const row of list) {
    if (!row || typeof row !== 'object') {
      result.ignored += 1;
      continue;
    }
    let page = '';
    if (typeof row.page === 'string') page = row.page.trim();
    else if (typeof row.page === 'number' && Number.isFinite(row.page)) page = String(row.page);
    const age = Number(row.ageMin);
    const limit = Number(row.limitMin);
    if (!page || !Number.isFinite(age) || !Number.isFinite(limit) || limit <= 0) {
      result.dropped += 1;
      continue;
    }
    const ageMin = Math.max(0, age);
    const fresh = ageMin < limit;
    const over = fresh ? 0 : clamp((ageMin - limit) / limit, 0, 1);
    const crack = fresh ? 0 : 0.55 + 0.45 * over;
    result.rows.push({ page, ageMin, limitMin: limit, fresh, crack, ratio: ageMin / limit });
    result.accepted += 1;
  }
  return result;
}

/** Render-on-demand loop controller (same semantics as world_lab/pieces/rest). */
export function createOnDemandLoop(opts = {}) {
  const render = opts.render;
  if (typeof render !== 'function') throw new TypeError('createOnDemandLoop: render must be a function');
  const maxDeltaMs = Number.isFinite(opts.maxDeltaMs) && opts.maxDeltaMs > 0 ? opts.maxDeltaMs : 100;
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
  let frameNo = 0;

  function schedule() {
    if (rafId !== null || destroyed || hidden) return false;
    rafId = requestFrame(tick);
    return true;
  }

  function tick(now) {
    rafId = null;
    if (destroyed || hidden) return;
    let dt = 0;
    if (lastNow !== null) dt = Math.min(Math.max(0, (now - lastNow) / 1000), maxDeltaMs / 1000);
    lastNow = now;
    dirty = false;
    const frame = frameNo++;
    const result = render({ now, dt, frame });
    framesRendered += 1;
    if (result === true || animating || dirty) {
      schedule();
    } else {
      lastNow = null;
    }
  }

  function invalidate() {
    if (destroyed) return false;
    dirty = true;
    if (rafId !== null) {
      coalesced += 1;
      return false;
    }
    return schedule();
  }

  function setAnimating(on) {
    if (destroyed) return false;
    animating = Boolean(on);
    if (animating) {
      dirty = true;
      return schedule();
    }
    if (rafId !== null && !dirty) {
      cancelFrame(rafId);
      rafId = null;
    }
    return animating;
  }

  function setHidden(on) {
    if (destroyed) return false;
    hidden = Boolean(on);
    if (hidden) {
      if (rafId !== null) {
        cancelFrame(rafId);
        rafId = null;
      }
    } else if (dirty || animating) {
      schedule();
    }
    return hidden;
  }

  function cancelPending() {
    if (rafId !== null) {
      cancelFrame(rafId);
      rafId = null;
    }
    lastNow = null;
    dirty = false;
  }

  function renderOnce(dt = 0, now = 0) {
    if (destroyed) return { result: false, frame: frameNo };
    const frame = frameNo++;
    const result = render({ now, dt, frame });
    framesRendered += 1;
    return { result, frame };
  }

  function destroy() {
    if (destroyed) return;
    destroyed = true;
    if (rafId !== null) {
      cancelFrame(rafId);
      rafId = null;
    }
    dirty = false;
    animating = false;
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

function hashString(text) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h >>> 0;
}

function makeRng(seed) {
  let t = (Math.trunc(Number(seed)) >>> 0) || 1;
  return () => {
    t = (t + 0x6d2b79f5) >>> 0;
    let r = Math.imul(t ^ (t >>> 15), 1 | t);
    r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
    return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
  };
}

function countTriangles(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  if (geometry.index) return geometry.index.count / 3;
  return geometry.attributes.position.count / 3;
}

function normalize3(v) {
  const len = Math.hypot(v[0], v[1], v[2]) || 1;
  return [v[0] / len, v[1] / len, v[2] / len];
}

function sub3(a, b) {
  return [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
}

function cross3(a, b) {
  return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
}

function dot3(a, b) {
  return a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
}

/** Build one crystal shard: five-sided prism + tip + broad front facet with UVs. */
function makeShardGeometry() {
  const positions = [];
  const normals = [];
  const facets = [];
  const uvs = [];
  const angles = [-50, 50, 130, 180, 230].map((d) => d * DEG);
  const rings = [
    { y: 0.0, r: 0.17 },
    { y: 0.92, r: 0.155 },
    { y: 1.16, r: 0.085 },
  ];
  const apex = [0, 1.52, 0];

  const ringPoint = (ring, k) => {
    const a = angles[k];
    return [Math.sin(a) * ring.r, ring.y, Math.cos(a) * ring.r];
  };

  function pushTri(a, b, c, facet, uvA, uvB, uvC, outward) {
    let n = normalize3(cross3(sub3(b, a), sub3(c, a)));
    if (outward && dot3(n, outward) < 0) {
      const tmp = b;
      b = c;
      c = tmp;
      const tmpUv = uvB;
      uvB = uvC;
      uvC = tmpUv;
      n = normalize3(cross3(sub3(b, a), sub3(c, a)));
    }
    for (const p of [a, b, c]) positions.push(p[0], p[1], p[2]);
    for (let i = 0; i < 3; i++) normals.push(n[0], n[1], n[2]);
    for (let i = 0; i < 3; i++) facets.push(facet);
    for (const uv of [uvA, uvB, uvC]) uvs.push(uv[0], uv[1]);
  }

  function outwardFor(points, axisY) {
    let cx = 0;
    let cy = 0;
    let cz = 0;
    for (const p of points) {
      cx += p[0];
      cy += p[1];
      cz += p[2];
    }
    const n = points.length;
    return [cx / n, cy / n - axisY, cz / n];
  }

  // Body sides between the three rings.
  for (let k = 0; k < angles.length; k++) {
    const next = (k + 1) % angles.length;
    for (let r = 0; r < rings.length - 1; r++) {
      const a = ringPoint(rings[r], k);
      const b = ringPoint(rings[r], next);
      const c = ringPoint(rings[r + 1], next);
      const d = ringPoint(rings[r + 1], k);
      const midY = (rings[r].y + rings[r + 1].y) / 2;
      const outward = outwardFor([a, b, c, d], midY);
      const zero = [0, 0];
      pushTri(a, b, c, 0, zero, zero, zero, outward);
      pushTri(a, c, d, 0, zero, zero, zero, outward);
    }
    // Tip triangle from the top ring to the apex.
    const a = ringPoint(rings[2], k);
    const b = ringPoint(rings[2], next);
    const outward = outwardFor([a, b, apex], 1.3);
    const zero = [0, 0];
    pushTri(a, b, apex, 0, zero, zero, zero, outward);
  }

  // Broad front facet plate: a slightly protruding elongated hexagon on the +Z face.
  const frontR = (y) => {
    if (y <= 0.92) return 0.17 + (0.155 - 0.17) * (y / 0.92);
    if (y <= 1.16) return 0.155 + (0.085 - 0.155) * ((y - 0.92) / (1.16 - 0.92));
    if (y <= 1.52) return 0.085 * (1 - (y - 1.16) / (1.52 - 1.16));
    return 0;
  };
  const facetPoint = (x, y) => [x, y, frontR(y) * Math.cos(50 * DEG) + 0.008];
  const facetUv = (p) => [p[0] / 0.11, (p[1] - 0.05) / 1.25];
  const boundary = [
    facetPoint(0, 0.05),
    facetPoint(0.106, 0.36),
    facetPoint(0.084, 0.86),
    facetPoint(0, 1.30),
    facetPoint(-0.084, 0.86),
    facetPoint(-0.106, 0.36),
  ];
  const centre = facetPoint(0, 0.64);
  const centreUv = facetUv(centre);
  for (let i = 0; i < boundary.length; i++) {
    const p = boundary[i];
    const q = boundary[(i + 1) % boundary.length];
    pushTri(centre, p, q, 1, centreUv, facetUv(p), facetUv(q), [0, 0, 1]);
  }

  const geometry = new BufferGeometry();
  geometry.setAttribute('position', new Float32BufferAttribute(positions, 3));
  geometry.setAttribute('normal', new Float32BufferAttribute(normals, 3));
  geometry.setAttribute('aFacet', new Float32BufferAttribute(facets, 1));
  geometry.setAttribute('uv', new Float32BufferAttribute(uvs, 2));
  geometry.computeBoundingSphere();
  return geometry;
}

/** Build the low faceted basalt plinth that grounds the crystal cluster. */
function makePlinthGeometry() {
  const positions = [];
  const normals = [];
  const sides = 6;
  const jitter = [1.0, 0.92, 1.04, 0.95, 1.02, 0.9];
  const rings = [
    { y: -0.2, r: 0.82 },
    { y: -0.09, r: 1.0 },
    { y: 0.02, r: 0.86 },
  ];
  const angles = Array.from({ length: sides }, (_, i) => (i / sides) * Math.PI * 2 + 0.35);
  const point = (ring, k) => {
    const r = ring.r * jitter[k];
    return [Math.cos(angles[k]) * r, ring.y, Math.sin(angles[k]) * r];
  };
  const pushTri = (a, b, c, outward) => {
    let n = normalize3(cross3(sub3(b, a), sub3(c, a)));
    if (outward && dot3(n, outward) < 0) {
      const tmp = b;
      b = c;
      c = tmp;
      n = normalize3(cross3(sub3(b, a), sub3(c, a)));
    }
    for (const p of [a, b, c]) positions.push(p[0], p[1], p[2]);
    for (let i = 0; i < 3; i++) normals.push(n[0], n[1], n[2]);
  };
  for (let k = 0; k < sides; k++) {
    const next = (k + 1) % sides;
    for (let r = 0; r < rings.length - 1; r++) {
      const a = point(rings[r], k);
      const b = point(rings[r], next);
      const c = point(rings[r + 1], next);
      const d = point(rings[r + 1], k);
      const outward = [(a[0] + c[0]) / 2, 0.0, (a[2] + c[2]) / 2];
      pushTri(a, b, c, outward);
      pushTri(a, c, d, outward);
    }
    // Top cap fan and bottom cap fan.
    const topA = point(rings[2], k);
    const topB = point(rings[2], next);
    pushTri([0, 0.02, 0], topA, topB, [0, 1, 0]);
    const botA = point(rings[0], k);
    const botB = point(rings[0], next);
    pushTri([0, -0.2, 0], botB, botA, [0, -1, 0]);
  }
  const geometry = new BufferGeometry();
  geometry.setAttribute('position', new Float32BufferAttribute(positions, 3));
  geometry.setAttribute('normal', new Float32BufferAttribute(normals, 3));
  geometry.computeBoundingSphere();
  return geometry;
}

const SHARD_VERTEX = `
  attribute float aFresh;
  attribute float aCrack;
  attribute float aSeed;
  attribute float aFacet;
  varying vec3 vNormalW;
  varying vec3 vWorldPos;
  varying vec3 vViewDirW;
  varying vec2 vFacetUv;
  varying float vFresh;
  varying float vCrack;
  varying float vSeed;
  varying float vFacet;
  void main() {
    vec4 world = modelMatrix * instanceMatrix * vec4(position, 1.0);
    vNormalW = normalize(mat3(modelMatrix) * mat3(instanceMatrix) * normal);
    vWorldPos = world.xyz;
    vViewDirW = normalize(cameraPosition - world.xyz);
    vFacetUv = uv;
    vFresh = aFresh;
    vCrack = aCrack;
    vSeed = aSeed;
    vFacet = aFacet;
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const SHARD_FRAGMENT = `
  uniform float uTime;
  uniform float uRise;
  uniform float uLite;
  uniform vec3 uKeyDir;
  uniform vec3 uKeyColor;
  uniform vec3 uRimColor;
  uniform vec3 uFreshColor;
  uniform vec3 uFreshCore;
  uniform vec3 uStaleColor;
  uniform vec3 uCrackColor;
  varying vec3 vNormalW;
  varying vec3 vWorldPos;
  varying vec3 vViewDirW;
  varying vec2 vFacetUv;
  varying float vFresh;
  varying float vCrack;
  varying float vSeed;
  varying float vFacet;

  float hash21(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
  }

  float crackLines(vec2 p, float seed, float lines) {
    float d = 1e9;
    for (int i = 0; i < 3; i++) {
      if (float(i) >= lines) break;
      float fi = float(i);
      float ang = mix(0.35, 2.75, hash21(vec2(seed * 7.1 + fi * 3.7, fi + 1.3)));
      vec2 dir = vec2(cos(ang), sin(ang));
      vec2 nrm = vec2(-dir.y, dir.x);
      float off = (hash21(vec2(seed * 11.3 + fi, 2.1 + fi * 5.0)) - 0.5) * 0.9;
      float t = dot(p, dir);
      float jag = 0.055 * sin(t * 13.0 + seed * 37.0 + fi * 2.3)
                + 0.028 * sin(t * 29.0 + seed * 19.0 + fi * 4.1);
      float ld = abs(dot(p, nrm) - off + jag);
      d = min(d, ld);
    }
    return d;
  }

  void main() {
    vec3 N = normalize(vNormalW);
    vec3 V = normalize(vViewDirW);
    vec3 L = normalize(uKeyDir);
    float diff = max(dot(N, L), 0.0);
    float wrap = diff * 0.7 + 0.3;
    float rim = pow(1.0 - max(dot(N, V), 0.0), 2.6);
    float pulse = 0.86 + 0.14 * sin(uTime * 2.4 + vSeed * 6.2831);
    float rise = clamp(uRise, 0.0, 1.0);
    vec3 col;

    if (vFacet > 0.5) {
      vec2 fp = vFacetUv;
      float core = pow(clamp(1.0 - length(vec2(fp.x * 0.78, (fp.y - 0.48) * 1.55)), 0.0, 1.0), 1.6);
      vec3 freshCol = mix(uFreshColor * 0.62, uFreshColor * 1.25, smoothstep(0.0, 1.0, fp.y));
      freshCol += uFreshCore * core * 0.85;
      float edge = smoothstep(0.78, 1.0, abs(fp.x)) * smoothstep(0.0, 0.18, fp.y) * smoothstep(1.0, 0.82, fp.y);
      freshCol += uFreshColor * edge * 0.45;

      vec3 staleCol = uStaleColor * (0.55 + 0.55 * wrap) * (0.75 + 0.25 * (1.0 - fp.y));
      staleCol += vec3(0.05, 0.04, 0.07) * rim;

      float lines = mix(2.0, 3.0, 1.0 - uLite);
      float cd = crackLines(fp * vec2(1.25, 1.0), vSeed, lines);
      float crackAmt = smoothstep(0.075, 0.012, cd) * vCrack * (0.35 + 0.65 * rise);
      float crackEdge = smoothstep(0.13, 0.055, cd) * vCrack * (0.35 + 0.65 * rise);

      float glow = vFresh * (0.35 + 0.65 * rise);
      col = mix(staleCol, freshCol * 1.15, glow);
      col += freshCol * glow * 0.55 * pulse;
      col += uFreshCore * core * glow * 0.35 * pulse;
      col *= 1.0 - 0.35 * crackEdge * (1.0 - glow * 0.5);
      col = mix(col, uCrackColor * (0.55 + 0.45 * pulse), crackAmt * 0.9);
      col *= 1.0 - 0.18 * vCrack * (1.0 - glow);
    } else {
      vec3 base = mix(vec3(0.085, 0.075, 0.12), vec3(0.055, 0.20, 0.29), vFresh);
      col = base * (0.38 + 0.95 * wrap);
      col += uKeyColor * pow(diff, 2.0) * 0.18;
      col += uRimColor * rim * (0.28 + 0.32 * vFresh);
      col += uFreshColor * vFresh * (0.10 + 0.14 * rise) * (0.4 + 0.6 * (1.0 - diff));
      col *= mix(1.0, 0.62, vCrack);
    }

    gl_FragColor = vec4(col, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

const PLINTH_VERTEX = `
  varying vec3 vNormalW;
  varying vec3 vWorldPos;
  varying vec3 vViewDirW;
  void main() {
    vec4 world = modelMatrix * vec4(position, 1.0);
    vNormalW = normalize(mat3(modelMatrix) * normal);
    vWorldPos = world.xyz;
    vViewDirW = normalize(cameraPosition - world.xyz);
    gl_Position = projectionMatrix * viewMatrix * world;
  }
`;

const PLINTH_FRAGMENT = `
  uniform float uTime;
  uniform float uRise;
  uniform float uFreshShare;
  uniform vec3 uKeyDir;
  uniform vec3 uKeyColor;
  uniform vec3 uRimColor;
  uniform vec3 uFreshColor;
  varying vec3 vNormalW;
  varying vec3 vWorldPos;
  varying vec3 vViewDirW;
  void main() {
    vec3 N = normalize(vNormalW);
    vec3 V = normalize(vViewDirW);
    vec3 L = normalize(uKeyDir);
    float diff = max(dot(N, L), 0.0);
    float rim = pow(1.0 - max(dot(N, V), 0.0), 2.2);
    vec3 rock = vec3(0.105, 0.082, 0.075);
    vec3 col = rock * (0.32 + 0.9 * diff);
    col += uKeyColor * pow(diff, 3.0) * 0.14;
    col += uRimColor * rim * 0.18;
    float pulse = 0.88 + 0.12 * sin(uTime * 1.8);
    col += uFreshColor * (0.05 + 0.12 * uFreshShare) * rim * (0.4 + 0.6 * uRise) * pulse;
    gl_FragColor = vec4(col, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }
`;

/**
 * Build one L16 piece at `opts.lat` / `opts.lon` on the unit planet. `opts.scale`
 * multiplies the cluster size (about 0.10 across at scale 1). `opts.onInvalidate` is
 * called after data or motion changes; `opts.lite` reduces crack lines from 3 to 2.
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const point = parseLatLon({ lat: options.lat === undefined ? 16 : options.lat, lon: options.lon === undefined ? 42 : options.lon });
  if (!point) throw new Error('addPiece: lat/lon must be finite');
  const scaleRaw = Number(options.scale);
  const scale = Number.isFinite(scaleRaw) && scaleRaw > 0 ? scaleRaw : 1;

  const root = new Group();
  root.name = 'l16-crystal-city';
  const spin = new Group();
  spin.name = 'l16-crystal-city-spin';
  root.add(spin);

  const normal = latLonToUnit(point.lat, point.lon);
  const surface = normal.clone();
  const viewDir = new Vector3().subVectors(camera.position, surface);
  const tangentFront = viewDir.clone().addScaledVector(normal, -viewDir.dot(normal));
  if (tangentFront.lengthSq() < 1e-8) {
    tangentFront.set(1, 0, 0).addScaledVector(normal, -normal.x);
    if (tangentFront.lengthSq() < 1e-8) tangentFront.set(0, 0, 1);
  }
  tangentFront.normalize();
  const xAxis = new Vector3().crossVectors(normal, tangentFront).normalize();
  const zAxis = new Vector3().crossVectors(xAxis, normal).normalize();
  const basis = new Matrix4().makeBasis(xAxis, normal, zAxis);
  root.quaternion.setFromRotationMatrix(basis);
  root.position.copy(normal).multiplyScalar(0.999);
  root.scale.setScalar(CLUSTER_SCALE * scale);
  scene.add(root);

  const localKey = new Vector3(0.45, 0.82, 0.55).normalize();
  const keyDir = localKey.clone().applyQuaternion(root.quaternion).normalize();

  const shardUniforms = {
    uTime: { value: 0 },
    uRise: { value: 0 },
    uLite: { value: options.lite ? 1 : 0 },
    uKeyDir: { value: keyDir },
    uKeyColor: { value: new Color(0xffd28a) },
    uRimColor: { value: new Color(0xffb85c) },
    uFreshColor: { value: new Color(0x66e6ff) },
    uFreshCore: { value: new Color(0xffd27a) },
    uStaleColor: { value: new Color(0x3a3348) },
    uCrackColor: { value: new Color(0xb9e8ff) },
  };
  const shardMaterial = new ShaderMaterial({
    uniforms: shardUniforms,
    vertexShader: SHARD_VERTEX,
    fragmentShader: SHARD_FRAGMENT,
  });

  const plinthUniforms = {
    uTime: { value: 0 },
    uRise: { value: 0 },
    uFreshShare: { value: 0 },
    uKeyDir: { value: keyDir },
    uKeyColor: { value: new Color(0xffd28a) },
    uRimColor: { value: new Color(0xffb85c) },
    uFreshColor: { value: new Color(0x66e6ff) },
  };
  const plinthGeometry = makePlinthGeometry();
  const plinthMaterial = new ShaderMaterial({
    uniforms: plinthUniforms,
    vertexShader: PLINTH_VERTEX,
    fragmentShader: PLINTH_FRAGMENT,
  });
  const plinth = new Mesh(plinthGeometry, plinthMaterial);
  plinth.name = 'l16-crystal-plinth';
  spin.add(plinth);

  const ringGeometry = new TorusGeometry(0.93, 0.022, 6, 48);
  ringGeometry.rotateX(Math.PI / 2);
  ringGeometry.translate(0, 0.03, 0);
  const ringMaterial = new MeshBasicMaterial({
    color: new Color(0x2a1f3d),
    transparent: true,
    opacity: 0.95,
    blending: AdditiveBlending,
    depthWrite: false,
  });
  const ring = new Mesh(ringGeometry, ringMaterial);
  ring.name = 'l16-crystal-ring';
  spin.add(ring);

  const shardTemplate = makeShardGeometry();
  const plinthTriangles = countTriangles(plinthGeometry);
  const ringTriangles = countTriangles(ringGeometry);
  const shardTriangles = countTriangles(shardTemplate);
  const staleRingColor = new Color(0x2a1f3d);
  const freshRingColor = new Color(0x6fe8ff);
  const tmpColor = new Color();

  const state = {
    scene,
    camera,
    destroyed: false,
    lite: Boolean(options.lite),
    motion: false,
    motionLeft: 0,
    time: 0,
    rows: [],
    crystalMesh: null,
    pageCount: 0,
    freshCount: 0,
    staleCount: 0,
    freshShare: 0,
    rawCount: 0,
    accepted: 0,
    dropped: 0,
    ignored: 0,
  };

  function clearCrystalMesh() {
    if (!state.crystalMesh) return;
    spin.remove(state.crystalMesh);
    state.crystalMesh.dispose();
    state.crystalMesh.geometry.dispose();
    state.crystalMesh = null;
  }

  function setData(data) {
    if (state.destroyed) return;
    const norm = normalizePageRows(data);
    state.rows = norm.rows;
    state.rawCount = norm.raw;
    state.accepted = norm.accepted;
    state.dropped = norm.dropped;
    state.ignored = norm.ignored;
    state.pageCount = norm.rows.length;
    state.freshCount = norm.rows.reduce((n, row) => n + (row.fresh ? 1 : 0), 0);
    state.staleCount = state.pageCount - state.freshCount;
    state.freshShare = state.pageCount > 0 ? state.freshCount / state.pageCount : 0;

    clearCrystalMesh();
    const count = norm.rows.length;
    if (count > 0) {
      const geometry = shardTemplate.clone();
      const freshAttr = new Float32Array(count);
      const crackAttr = new Float32Array(count);
      const seedAttr = new Float32Array(count);
      const mesh = new InstancedMesh(geometry, shardMaterial, count);
      mesh.name = 'l16-crystal-shards';
      mesh.frustumCulled = false;
      const golden = Math.PI * (3 - Math.sqrt(5));
      const dummy = new Matrix4();
      const pos = new Vector3();
      const quat = new Quaternion();
      const scl = new Vector3();
      const euler = new Euler();
      for (let i = 0; i < count; i++) {
        const row = norm.rows[i];
        const seed = hashString(row.page);
        const rnd = makeRng(seed ^ 0x9e3779b9);
        const t = count === 1 ? 0.2 : (i + 0.5) / count;
        const radius = Math.sqrt(t);
        const angle = i * golden + (rnd() - 0.5) * 0.45;
        pos.set(
          Math.cos(angle) * radius * 0.58,
          0.0,
          Math.sin(angle) * radius * 0.30 - 0.04,
        );
        const heightScale = 0.78 + 0.55 * (1 - t) + (rnd() - 0.5) * 0.22;
        const widthScale = 0.76 + 0.34 * rnd() - 0.12 * t;
        const yaw = (rnd() - 0.5) * 0.45;
        const tiltX = 0.10 + (rnd() - 0.5) * 0.18;
        const tiltZ = (rnd() - 0.5) * 0.16;
        euler.set(tiltX, yaw, tiltZ, 'YXZ');
        quat.setFromEuler(euler);
        scl.set(widthScale, heightScale, widthScale);
        dummy.compose(pos, quat, scl);
        mesh.setMatrixAt(i, dummy);
        freshAttr[i] = row.fresh ? 1 : 0;
        crackAttr[i] = row.crack;
        seedAttr[i] = (seed % 10000) / 10000;
      }
      mesh.instanceMatrix.needsUpdate = true;
      geometry.setAttribute('aFresh', new InstancedBufferAttribute(freshAttr, 1));
      geometry.setAttribute('aCrack', new InstancedBufferAttribute(crackAttr, 1));
      geometry.setAttribute('aSeed', new InstancedBufferAttribute(seedAttr, 1));
      spin.add(mesh);
      state.crystalMesh = mesh;
    }

    tmpColor.copy(staleRingColor).lerp(freshRingColor, state.freshShare);
    ringMaterial.color.copy(tmpColor);
    plinthUniforms.uFreshShare.value = state.freshShare;
    shardUniforms.uRise.value = 0;
    plinthUniforms.uRise.value = 0;
    state.motionLeft = SETTLE_SECONDS;
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    if (state.motion) state.time += step;
    if (state.motionLeft > 0) state.motionLeft = Math.max(0, state.motionLeft - step);
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      if (state.motion) spin.rotation.y += step * 0.55;
      const rise = 1 - clamp(state.motionLeft / SETTLE_SECONDS, 0, 1);
      shardUniforms.uRise.value = rise;
      plinthUniforms.uRise.value = rise;
      shardUniforms.uTime.value = state.time;
      plinthUniforms.uTime.value = state.time;
    }
    return state.motion || state.motionLeft > 0;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (state.motion) state.motionLeft = 0;
    else state.motionLeft = Math.max(state.motionLeft, 0.2);
    if (onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return false;
    state.lite = Boolean(flag);
    shardUniforms.uLite.value = state.lite ? 1 : 0;
    if (onInvalidate) onInvalidate();
    return state.lite;
  }

  function getLite() {
    return state.lite;
  }

  function invalidate() {
    if (state.destroyed) return false;
    if (onInvalidate) onInvalidate();
    return Boolean(onInvalidate);
  }

  function getStats() {
    if (state.destroyed) {
      return {
        pageCount: 0,
        freshCount: 0,
        staleCount: 0,
        freshShare: 0,
        raw: 0,
        accepted: 0,
        dropped: 0,
        ignored: 0,
        triangles: 0,
        drawCalls: 0,
        meshCount: 0,
        motion: false,
        time: state.time,
        motionLeft: 0,
        lite: state.lite,
        destroyed: true,
      };
    }
    const hasCrystal = Boolean(state.crystalMesh);
    const triangles = plinthTriangles + ringTriangles + (hasCrystal ? shardTriangles * state.pageCount : 0);
    const drawCalls = 2 + (hasCrystal ? 1 : 0);
    return {
      pageCount: state.pageCount,
      freshCount: state.freshCount,
      staleCount: state.staleCount,
      freshShare: state.freshShare,
      raw: state.rawCount,
      accepted: state.accepted,
      dropped: state.dropped,
      ignored: state.ignored,
      triangles,
      drawCalls,
      meshCount: drawCalls,
      motion: state.motion,
      time: state.time,
      motionLeft: state.motionLeft,
      lite: state.lite,
      destroyed: false,
    };
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    clearCrystalMesh();
    if (root.parent) root.parent.remove(root);
    plinthGeometry.dispose();
    plinthMaterial.dispose();
    ringGeometry.dispose();
    ringMaterial.dispose();
    shardTemplate.dispose();
    shardMaterial.dispose();
    state.rows = [];
    state.pageCount = 0;
    state.freshCount = 0;
    state.staleCount = 0;
    state.freshShare = 0;
    state.rawCount = 0;
    state.accepted = 0;
    state.dropped = 0;
    state.ignored = 0;
    state.motion = false;
    state.motionLeft = 0;
  }

  return { setData, update, dispose, setMotion, setLite, getLite, invalidate, getStats };
}
