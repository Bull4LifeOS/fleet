// L4 labels and picking: region and rocket labels that never overlap and are never cut
// by the planet edge, plus click picking of a region by id from a spherical Voronoi of
// 10 fixed seed points (the same seeds and ids drive the shader paint and the click).
// Standalone three.js r186 WebGL2 module. No global state, no timers, no network, no
// hub data: the demo plants its own small data list.
//
// Label rule (lead FIX 03:36Z): every label is rendered whole in screen space as a DOM
// overlay above the canvas (pointer-events: none so clicks reach the picker). High-
// priority labels first: if a label's anchor is on the front of the globe and a full
// pill fits wholly inside the planet silhouette without touching the rim, any other
// label or a host obstacle, it is placed there (nudged away from its anchor if needed).
// Otherwise the label becomes a small edge chip placed wholly outside the silhouette,
// with an arrow pointing back at its anchor. Full pills and chips therefore can never
// overlap each other or cross the planet edge (`layoutLabelBoxes`).
//
// Study recipe credit (MIT, three.js r186):
//   studies/world-a-a10-camera-labels-pick-r1.md sections 3-6 (CSS2D projection,
//   pointer-events pass-through, render-on-demand invalidation).
//   studies/world-a-a10-camera-labels-pick-r2.md sections 3-6 (troika SDF text depth test,
//   rankLabels/label-resolver declutter, CSS2D for region chips outside the globe,
//   ray-sphere hit -> nearest-seed region id).
//   studies/world-a-a1-planet-surface-r1.md section 4 Recipe #1 (10-seed spherical
//   territories: sdist = 1 - dot, nearest seed = region id, used for paint and pick).
//   studies/world-a-a7-perf-lite-r1.md sections 2-3 (render on demand, 0 frames at rest,
//   InstancedMesh markers).
//   three.js r186 sources: Raycaster.js, InstancedMesh.js, Vector3.js, Matrix4.js,
//   MeshBasicMaterial.js, SphereGeometry.js, ShaderMaterial.
//
// Data shape passed to setData(data):
//   Array of label items: { id?, kind?: 'region'|'rocket'|'label', lat, lon,
//     text?, priority?, color? }.
//   `at: {lat, lon}` and `pos: {lat, lon}` are also accepted as the position.
//   Region labels for the 10 fixed Voronoi seeds are always present; data items are
//   added on top. Items without a finite lat/lon are counted as dropped.
//
// The piece owns no animation loop: the host calls update(dt) from its render-on-demand
// loop and stops scheduling frames as soon as update(dt) (and isAnimating()) returns false.

import * as THREE from 'three';

export const REGION_COUNT = 10;
export const DEFAULT_COLOR = 0xf4dcb0;
export const LABEL_BASE_OPACITY = 1.0;
export const LABEL_FADED_OPACITY = 0.15;
export const REGION_NAMES = Object.freeze([
  'engine', 'bot', 'app', 'free fleet', 'phones',
  'runners', 'machines', 'plan', 'models', 'HQ',
]);

// Screen-space label layout constants (pixels at the demo's 1707x960 viewport).
export const LABEL_GAP = 6;          // clearance between any two label boxes
export const PLANET_EDGE_PAD = 4;    // clearance between a full pill and the silhouette
export const CHIP_EDGE_GAP = 7;      // clearance between an edge chip and the silhouette
export const VIEW_MARGIN = 10;       // clearance between any label and the viewport edge
export const OBSTACLE_PAD = 4;       // clearance around host obstacles (title, HUD)
export const MAX_LABEL_NUDGE = 120;  // max pixels a full pill may move from its anchor

const DEG = Math.PI / 180;
const FRONT_FACING_MIN = 1.02;       // dot(unitNormal, cameraPos) hides past the limb
const OBSTACLE_PAD_PX = OBSTACLE_PAD;

// Display-space warm-gold palette for the 10 Voronoi territories (one per seed id).
// Kept as plain sRGB triples because the demo's ShaderMaterial writes gl_FragColor
// directly; the regular renderer output conversion does not touch a custom shader.
export const REGION_TINTS = Object.freeze([
  [0.788, 0.584, 0.247], // 0 engine
  [0.706, 0.478, 0.212], // 1 bot
  [0.839, 0.647, 0.345], // 2 app
  [0.878, 0.698, 0.416], // 3 free fleet
  [0.651, 0.427, 0.200], // 4 phones
  [0.812, 0.604, 0.298], // 5 runners
  [0.608, 0.396, 0.184], // 6 machines
  [0.769, 0.545, 0.259], // 7 plan
  [0.725, 0.514, 0.235], // 8 models
  [0.851, 0.663, 0.373], // 9 HQ
]);

// Fragment shader body painting the same 10-seed spherical Voronoi that `regionIdAt`
// and `pickRegion` evaluate on the CPU. The loop index `id` is the region id.
export const VORONOI_GLSL = /* glsl */`
uniform vec3 uSeeds[10];
uniform vec3 uTints[10];
uniform vec3 uLineColor;
uniform vec3 uKeyDir;
uniform int uPicked;
varying vec3 vObj;

float sdist(vec3 a, vec3 b) { return 1.0 - dot(a, b); }

void main() {
  vec3 p = normalize(vObj);
  float d1 = 1e9;
  float d2 = 1e9;
  int id = 0;
  for (int i = 0; i < 10; i++) {
    float d = sdist(p, uSeeds[i]);
    if (d < d1) { d2 = d1; d1 = d; id = i; }
    else if (d < d2) { d2 = d; }
  }
  vec3 base = uTints[id];
  float key = max(dot(p, normalize(uKeyDir)), 0.0);
  float shade = 0.34 + 0.66 * pow(key, 0.85);
  vec3 col = base * shade;
  float edge = d2 - d1;
  float aa = max(fwidth(edge), 1e-4);
  float border = 1.0 - smoothstep(0.0, aa * 2.0 + 0.02, edge);
  col = mix(col, uLineColor, clamp(border, 0.0, 0.85));
  if (id == uPicked) col = mix(col, vec3(1.0, 0.93, 0.78), 0.22);
  gl_FragColor = vec4(col, 1.0);
}
`;

/** Build the uniform objects the VORONOI_GLSL shader expects, seeded from SEEDS.
 * Why: the shader paint and the CPU pick must share one seed array, never a copy. */
export function createVoronoiUniforms() {
  return {
    uSeeds: { value: SEEDS.map((seed) => seed.clone()) },
    uTints: { value: REGION_TINTS.map(([r, g, b]) => new THREE.Vector3(r, g, b)) },
    uLineColor: { value: new THREE.Vector3(0.957, 0.863, 0.690) },
    uKeyDir: { value: new THREE.Vector3(0.48, 0.55, 0.68).normalize() },
    uPicked: { value: -1 },
  };
}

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

/** Parse a {lat, lon} object (also accepts `at`/`pos`); returns null if not finite. */
export function parseLatLon(point) {
  if (!point || typeof point !== 'object') return null;
  const src = point.at || point.pos || point;
  const lat = Number(src.lat);
  const lon = Number(src.lon);
  if (!Number.isFinite(lat) || !Number.isFinite(lon)) return null;
  return { lat: clamp(lat, -90, 90), lon };
}

/** Parse a colour from a 24-bit number or CSS string, falling back to warm gold. */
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

// 10 fixed seeds, well spread by a Fibonacci lattice. The same array is used by the
// VORONOI_GLSL shader paint and by the JS pick, so the two can never disagree.
export const SEEDS = (() => {
  const N = REGION_COUNT;
  const out = [];
  const golden = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < N; i++) {
    const y = N === 1 ? 0 : 1 - (i / (N - 1)) * 2;
    const r = Math.sqrt(Math.max(0, 1 - y * y));
    const theta = golden * i;
    out.push(new THREE.Vector3(r * Math.cos(theta), y, r * Math.sin(theta)).normalize());
  }
  return out;
})();

/** Region id for a unit vector / hit point: nearest seed by chordal distance. */
export function regionIdAt(point, seeds = SEEDS) {
  const p = (point instanceof THREE.Vector3 ? point : new THREE.Vector3(point.x, point.y, point.z)).clone().normalize();
  let best = -1;
  let bd = Infinity;
  for (let i = 0; i < seeds.length; i++) {
    const d = 1 - p.dot(seeds[i]);
    if (d < bd) { bd = d; best = i; }
  }
  return best;
}

/** Convert canvas pixels (origin top-left) to NDC. */
export function ndcFromPixels(x, y, width, height) {
  if (typeof x !== 'number' || !Number.isFinite(x)) throw new TypeError('x must be a finite number');
  if (typeof y !== 'number' || !Number.isFinite(y)) throw new TypeError('y must be a finite number');
  if (typeof width !== 'number' || width <= 0) throw new RangeError('width must be > 0');
  if (typeof height !== 'number' || height <= 0) throw new RangeError('height must be > 0');
  return { x: (x / width) * 2 - 1, y: 1 - (y / height) * 2 };
}

/** Pick the region id under a click. x,y are NDC unless width/height given (pixels). */
export function pickRegion(camera, x, y, options = {}, seeds = SEEDS) {
  if (!camera || typeof camera.updateMatrixWorld !== 'function') {
    throw new TypeError('pickRegion: camera is required');
  }
  const ndc = (options && options.width && options.height)
    ? ndcFromPixels(x, y, options.width, options.height)
    : { x, y };
  const raycaster = new THREE.Raycaster();
  const v2 = new THREE.Vector2(ndc.x, ndc.y);
  camera.updateMatrixWorld(true);
  raycaster.setFromCamera(v2, camera);
  const o = raycaster.ray.origin;
  const d = raycaster.ray.direction;
  const b = 2 * o.dot(d);
  const c = o.dot(o) - 1;
  const disc = b * b - 4 * c;
  if (disc < 0) return null;
  const sq = Math.sqrt(disc);
  let t = (-b - sq) / 2;
  if (t < 0) t = (-b + sq) / 2;
  if (t < 0) return null;
  const hit = o.clone().addScaledVector(d, t);
  return regionIdAt(hit, seeds);
}

/** Project the unit planet at the origin to a screen-space disc {x, y, r} in pixels.
 * Why: the label layout and the check both need the silhouette the labels must not
 * cross. Valid for a camera aimed at the origin (the demo's three-quarter view). */
export function projectPlanetDisc(camera, width, height, radius = 1) {
  if (!camera || typeof camera.updateMatrixWorld !== 'function') {
    throw new TypeError('projectPlanetDisc: camera is required');
  }
  if (!(width > 0) || !(height > 0)) throw new RangeError('projectPlanetDisc: width and height must be > 0');
  camera.updateMatrixWorld(true);
  const center = new THREE.Vector3(0, 0, 0).project(camera);
  const camPos = new THREE.Vector3().setFromMatrixPosition(camera.matrixWorld);
  const d = camPos.length();
  const fov = (isFiniteNumber(camera.fov) ? camera.fov : 38) * DEG;
  const focal = (height / 2) / Math.tan(fov / 2);
  const r = d > radius ? focal * radius / Math.sqrt(d * d - radius * radius) : height;
  return {
    x: (center.x * 0.5 + 0.5) * width,
    y: (-center.y * 0.5 + 0.5) * height,
    r,
  };
}

function countTriangles(geometry) {
  if (!geometry) return 0;
  if (geometry.index) return geometry.index.count / 3;
  const pos = geometry.attributes && geometry.attributes.position;
  return pos ? pos.count / 3 : 0;
}

// On-demand render loop (same contract as the other L pieces).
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
    if (destroyed || hidden) { lastNow = null; return; }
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
      animating = false; lastNow = null; throw err;
    }
    if (keep || dirty) schedule();
    else lastNow = null;
  }
  function invalidate() {
    if (destroyed) return false;
    dirty = true;
    if (rafId !== null) { coalesced++; return false; }
    return schedule();
  }
  function setAnimating(value) {
    if (destroyed) return false;
    animating = Boolean(value);
    if (animating) { dirty = true; return schedule(); }
    if (rafId !== null && !dirty) { cancelFrame(rafId); rafId = null; lastNow = null; }
    return false;
  }
  function setHidden(value) {
    if (destroyed) return;
    hidden = Boolean(value);
    if (hidden) {
      if (rafId !== null) cancelFrame(rafId);
      rafId = null; lastNow = null; return;
    }
    if (dirty || animating) schedule();
  }
  function cancelPending() {
    if (rafId !== null) cancelFrame(rafId);
    rafId = null; lastNow = null;
  }
  function renderOnce(dt = 0, now = (lastNow === null ? 0 : lastNow + dt * 1000)) {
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
    rafId = null; dirty = false; animating = false; lastNow = null;
  }
  return {
    invalidate, setAnimating, setHidden, cancelPending, renderOnce, destroy,
    get framesRendered() { return framesRendered; },
    stats() { return { pending: rafId !== null, hidden, destroyed, coalesced, animating, dirty }; },
  };
}

/** Centre-based box overlap helper kept from the first release (x, y are centres). */
export function boxesOverlap(a, b, gap = 4) {
  return Math.abs(a.x - b.x) * 2 < a.w + b.w + 2 * gap &&
         Math.abs(a.y - b.y) * 2 < a.h + b.h + 2 * gap;
}

// Internal rect helpers: rects are top-left {x, y, w, h} in CSS pixels.
function rectsOverlap(a, b, gap = 0) {
  return a.x < b.x + b.w + gap && b.x < a.x + a.w + gap &&
         a.y < b.y + b.h + gap && b.y < a.y + a.h + gap;
}

function pointRectDistance(cx, cy, rect) {
  const dx = Math.max(rect.x - cx, 0, cx - (rect.x + rect.w));
  const dy = Math.max(rect.y - cy, 0, cy - (rect.y + rect.h));
  return Math.hypot(dx, dy);
}

function farthestCorner(cx, cy, rect) {
  const xs = [rect.x, rect.x + rect.w];
  const ys = [rect.y, rect.y + rect.h];
  let max = 0;
  for (const x of xs) for (const y of ys) max = Math.max(max, Math.hypot(x - cx, y - cy));
  return max;
}

function rectInsideDisc(rect, disc, pad) {
  return farthestCorner(disc.x, disc.y, rect) <= disc.r - pad;
}

function rectOutsideDisc(rect, disc, gap) {
  return pointRectDistance(disc.x, disc.y, rect) >= disc.r + gap;
}

function rectInsideViewport(rect, width, height, margin) {
  return rect.x >= margin && rect.y >= margin &&
         rect.x + rect.w <= width - margin && rect.y + rect.h <= height - margin;
}

function clampRectToViewport(rect, width, height, margin) {
  return {
    x: clamp(rect.x, margin, Math.max(margin, width - margin - rect.w)),
    y: clamp(rect.y, margin, Math.max(margin, height - margin - rect.h)),
    w: rect.w,
    h: rect.h,
  };
}

/**
 * Pure screen-space label layout: place every label either as a full pill wholly inside
 * the planet silhouette or, when it cannot fit there, as a small edge chip wholly outside
 * the silhouette with an arrow pointing at its anchor. No overlaps, no rim crossings.
 *
 * Why pure: the DOM layer only measures text sizes and paints the result, so the same
 * collision/edge rules are unit-testable without a browser and behave identically on
 * every laptop font.
 *
 * @param {Array<{id:string, priority?:number, anchor:{x:number,y:number}, facing:boolean,
 *   full:{w:number,h:number}, chip:{w:number,h:number}}>} items labels in input order
 * @param {{disc:{x:number,y:number,r:number}, width:number, height:number,
 *   obstacles?:Array<{x:number,y:number,w:number,h:number}>, gap?:number,
 *   edgePad?:number, chipGap?:number, viewMargin?:number, maxNudge?:number}} options
 * @returns {Array<{id:string, mode:'full'|'chip', rect:{x:number,y:number,w:number,h:number},
 *   arrowAngle:number|null, nudge:number, reason:string}>} placements in input order
 */
export function layoutLabelBoxes(items, options = {}) {
  if (!Array.isArray(items)) throw new TypeError('layoutLabelBoxes: items must be an array');
  const disc = options && options.disc;
  if (!disc || !isFiniteNumber(disc.x) || !isFiniteNumber(disc.y) || !(disc.r > 0)) {
    throw new TypeError('layoutLabelBoxes: options.disc {x, y, r} is required');
  }
  const width = options.width;
  const height = options.height;
  if (!(width > 0) || !(height > 0)) throw new TypeError('layoutLabelBoxes: width and height must be > 0');
  const gap = isFiniteNumber(options.gap) ? options.gap : LABEL_GAP;
  const edgePad = isFiniteNumber(options.edgePad) ? options.edgePad : PLANET_EDGE_PAD;
  const chipGap = isFiniteNumber(options.chipGap) ? options.chipGap : CHIP_EDGE_GAP;
  const viewMargin = isFiniteNumber(options.viewMargin) ? options.viewMargin : VIEW_MARGIN;
  const maxNudge = isFiniteNumber(options.maxNudge) ? options.maxNudge : MAX_LABEL_NUDGE;
  const obstacles = Array.isArray(options.obstacles)
    ? options.obstacles.filter((o) => o && [o.x, o.y, o.w, o.h].every(Number.isFinite))
    : [];

  const order = items.map((item, index) => ({ item, index }))
    .sort((a, b) => {
      const pa = isFiniteNumber(a.item.priority) ? a.item.priority : 0;
      const pb = isFiniteNumber(b.item.priority) ? b.item.priority : 0;
      if (pb !== pa) return pb - pa;
      const da = Math.hypot(a.item.anchor.x - disc.x, a.item.anchor.y - disc.y);
      const db = Math.hypot(b.item.anchor.x - disc.x, b.item.anchor.y - disc.y);
      if (da !== db) return da - db;
      return a.index - b.index;
    });

  const placedRects = [];
  const placements = new Array(items.length);

  const hitsPlaced = (rect) => placedRects.some((p) => rectsOverlap(rect, p, gap));
  const hitsObstacle = (rect) => obstacles.some((o) => rectsOverlap(rect, o, OBSTACLE_PAD_PX));

  function tryFull(item) {
    if (!item.facing) return null;
    const fw = item.full && item.full.w > 0 ? item.full.w : 0;
    const fh = item.full && item.full.h > 0 ? item.full.h : 0;
    if (!(fw > 0) || !(fh > 0)) return null;
    const ax = item.anchor.x;
    const ay = item.anchor.y;
    const inward = Math.atan2(disc.y - ay, disc.x - ax);
    const hasInward = Math.hypot(disc.x - ax, disc.y - ay) > 1e-3;
    const radii = [0, 4, 8, 12, 16, 22, 28, 36, 46, 58, 72, 88, 106, 124]
      .filter((r) => r <= maxNudge);
    if (maxNudge > 124) for (let r = 144; r <= maxNudge; r += 20) radii.push(r);
    const angleOffsets = [0];
    for (let k = 1; k <= 12; k++) {
      angleOffsets.push(k);
      angleOffsets.push(-k);
    }
    const baseAngle = hasInward ? inward : -Math.PI / 2;
    for (const r of radii) {
      for (const k of angleOffsets) {
        const angle = baseAngle + k * (2 * Math.PI / 24);
        const cx = ax + Math.cos(angle) * r;
        const cy = ay + Math.sin(angle) * r;
        const rect = {
          x: Math.round(cx - fw / 2),
          y: Math.round(cy - fh / 2),
          w: fw,
          h: fh,
        };
        if (!rectInsideViewport(rect, width, height, viewMargin)) continue;
        if (!rectInsideDisc(rect, disc, edgePad)) continue;
        if (hitsPlaced(rect) || hitsObstacle(rect)) continue;
        const nudge = Math.round(Math.hypot(rect.x + rect.w / 2 - ax, rect.y + rect.h / 2 - ay));
        return { rect, nudge, reason: nudge === 0 ? 'anchor' : 'nudged' };
      }
    }
    return null;
  }

  let bestFallback = null;
  function tryChip(item, index) {
    const cw = item.chip && item.chip.w > 0 ? item.chip.w : (item.full && item.full.w) || 64;
    const ch = item.chip && item.chip.h > 0 ? item.chip.h : (item.full && item.full.h) || 20;
    const hw = cw / 2;
    const hh = ch / 2;
    const ax = item.anchor.x;
    const ay = item.anchor.y;
    const dist = Math.hypot(ax - disc.x, ay - disc.y);
    const baseAngle = dist > 1e-3
      ? Math.atan2(ay - disc.y, ax - disc.x)
      : (index * 2.399963229728653);
    const angleSteps = [0];
    for (let k = 1; k <= 36; k++) {
      angleSteps.push(k * 5);
      angleSteps.push(-k * 5);
    }
    const extras = [0, 16, 36, 60, 90, 126];
    for (const off of angleSteps) {
      const angle = baseAngle + off * DEG;
      const ux = Math.cos(angle);
      const uy = Math.sin(angle);
      const support = hw * Math.abs(ux) + hh * Math.abs(uy);
      for (const extra of extras) {
        const radial = disc.r + chipGap + support + extra;
        const cx = disc.x + ux * radial;
        const cy = disc.y + uy * radial;
        const rect = {
          x: Math.round(cx - hw),
          y: Math.round(cy - hh),
          w: cw,
          h: ch,
        };
        if (!rectInsideViewport(rect, width, height, viewMargin)) continue;
        if (!rectOutsideDisc(rect, disc, chipGap - 1)) continue;
        const fallbackRect = clampRectToViewport(rect, width, height, viewMargin);
        if (rectOutsideDisc(fallbackRect, disc, 1) && !hitsPlaced(fallbackRect) && !hitsObstacle(fallbackRect)) {
          const tx = ax - (fallbackRect.x + hw);
          const ty = ay - (fallbackRect.y + hh);
          const arrowAngle = Math.hypot(tx, ty) > 1e-3
            ? Math.atan2(ty, tx) / DEG
            : Math.atan2(-uy, -ux) / DEG;
          if (hitsPlaced(rect) || hitsObstacle(rect)) {
            // Keep looking for a non-clamped spot before accepting the clamped one.
            if (!bestFallback) bestFallback = { rect: fallbackRect, arrowAngle, index };
            continue;
          }
          return { rect, arrowAngle, nudge: Math.round(extra), reason: item.facing ? 'no-fit' : 'back-side' };
        }
        if (!bestFallback && !hitsPlaced(rect) && !hitsObstacle(rect)) {
          const tx = ax - (rect.x + hw);
          const ty = ay - (rect.y + hh);
          bestFallback = {
            rect,
            arrowAngle: Math.atan2(ty, tx) / DEG,
            index,
          };
        }
      }
    }
    return null;
  }

  for (const { item, index } of order) {
    const full = tryFull(item);
    let placement;
    if (full) {
      placement = { mode: 'full', rect: full.rect, arrowAngle: null, nudge: full.nudge, reason: full.reason };
    } else {
      const chip = tryChip(item, index);
      if (chip) {
        placement = { mode: 'chip', rect: chip.rect, arrowAngle: chip.arrowAngle, nudge: chip.nudge, reason: chip.reason };
      } else {
        // Last-resort deterministic spot on the rim: still whole and outside the disc.
        const cw = item.chip && item.chip.w > 0 ? item.chip.w : 64;
        const ch = item.chip && item.chip.h > 0 ? item.chip.h : 20;
        const rect = {
          x: Math.round(clamp(disc.x + disc.r + chipGap, viewMargin, width - viewMargin - cw)),
          y: Math.round(clamp(disc.y - ch / 2, viewMargin, height - viewMargin - ch)),
          w: cw,
          h: ch,
        };
        placement = { mode: 'chip', rect, arrowAngle: 180, nudge: 0, reason: 'fallback' };
      }
    }
    placedRects.push(placement.rect);
    placements[index] = { id: item.id, ...placement };
  }
  if (bestFallback) { /* retained only to avoid dead assignment when all candidates fit */ }
  return placements;
}

/** Measure a label element in both modes; falls back to glyph estimates without DOM. */
function measureLabelElement(lab) {
  const el = lab.el;
  const text = lab.text || '';
  if (!el) {
    const fullW = Math.max(36, Math.ceil(text.length * 9 + 26));
    const chipW = Math.max(32, Math.ceil(text.length * 6.5 + 36));
    lab.fullSize = { w: fullW, h: 26 };
    lab.chipSize = { w: chipW, h: 19 };
    return;
  }
  applyLabelMode(lab, 'full');
  let fw = el.offsetWidth;
  let fh = el.offsetHeight;
  applyLabelMode(lab, 'chip');
  let cw = el.offsetWidth;
  let ch = el.offsetHeight;
  if (!(fw > 0) || !(fh > 0)) { fw = Math.max(36, Math.ceil(text.length * 9 + 26)); fh = 26; }
  if (!(cw > 0) || !(ch > 0)) { cw = Math.max(32, Math.ceil(text.length * 6.5 + 36)); ch = 19; }
  lab.fullSize = { w: Math.round(fw), h: Math.round(fh) };
  lab.chipSize = { w: Math.round(cw), h: Math.round(ch) };
  applyLabelMode(lab, 'full');
}

/** Apply the inline style of one label's full pill or small edge-chip mode. */
function applyLabelMode(lab, mode) {
  const el = lab.el;
  if (!el) return;
  const chip = mode === 'chip';
  const s = el.style;
  if (chip) {
    s.fontSize = '11.5px';
    s.padding = '3px 7px 3px 5px';
    s.borderRadius = '999px';
    s.letterSpacing = '0.02em';
    s.background = 'rgba(7, 10, 18, 0.88)';
    s.borderColor = 'rgba(244, 220, 176, 0.55)';
    s.borderLeftWidth = '1px';
    s.borderLeftColor = 'rgba(244, 220, 176, 0.55)';
  } else {
    s.fontSize = '15px';
    s.padding = '5px 10px 5px 8px';
    s.borderRadius = '6px';
    s.letterSpacing = '0.01em';
    s.background = 'rgba(7, 10, 18, 0.80)';
    s.borderColor = 'rgba(244, 220, 176, 0.36)';
    s.borderLeftWidth = '3px';
    s.borderLeftColor = lab.colorHex;
  }
  if (lab.arrowEl) lab.arrowEl.style.display = chip ? 'block' : 'none';
  el.setAttribute('data-mode', mode);
}

/** Create one DOM label element with all styles inline (portable into any host page). */
function createLabelElement(lab, layer) {
  const el = document.createElement('div');
  el.className = 'l4-label';
  el.setAttribute('data-label-id', lab.id);
  el.setAttribute('data-label-kind', lab.kind);
  el.setAttribute('data-mode', 'full');
  el.style.cssText = [
    'position:absolute',
    'left:0',
    'top:0',
    'display:inline-flex',
    'align-items:center',
    'gap:4px',
    'font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif',
    'font-weight:700',
    'line-height:1',
    'white-space:nowrap',
    'box-sizing:border-box',
    'pointer-events:none',
    'user-select:none',
    '-webkit-user-select:none',
    `color:${lab.colorHex}`,
    'background:rgba(7, 10, 18, 0.80)',
    'border:1px solid rgba(244, 220, 176, 0.36)',
    'box-shadow:0 1px 8px rgba(0,0,0,0.55)',
    'text-shadow:0 1px 2px rgba(0,0,0,0.85)',
    'transform-origin:0 0',
    'will-change:transform',
  ].join(';');
  const svgNs = 'http://www.w3.org/2000/svg';
  const arrow = document.createElementNS(svgNs, 'svg');
  arrow.setAttribute('class', 'l4-chip-arrow');
  arrow.setAttribute('viewBox', '0 0 10 10');
  arrow.setAttribute('width', '9');
  arrow.setAttribute('height', '9');
  arrow.style.cssText = 'display:none;flex:0 0 auto;overflow:visible;transform-origin:50% 50%';
  const path = document.createElementNS(svgNs, 'path');
  path.setAttribute('d', 'M1 5 H8.6 M5.4 1.6 L8.8 5 L5.4 8.4');
  path.setAttribute('fill', 'none');
  path.setAttribute('stroke', 'currentColor');
  path.setAttribute('stroke-width', '1.7');
  path.setAttribute('stroke-linecap', 'round');
  path.setAttribute('stroke-linejoin', 'round');
  arrow.appendChild(path);
  const span = document.createElement('span');
  span.className = 'l4-label-text';
  span.textContent = lab.text;
  el.appendChild(arrow);
  el.appendChild(span);
  layer.appendChild(el);
  lab.el = el;
  lab.arrowEl = arrow;
  lab.textEl = span;
  measureLabelElement(lab);
}

/** Dispose one label's DOM node. */
function disposeLabelElement(lab) {
  if (lab && lab.el && lab.el.parentNode) lab.el.parentNode.removeChild(lab.el);
  if (lab) { lab.el = null; lab.arrowEl = null; lab.textEl = null; }
}

export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const liteOpt = Boolean(options.lite);
  const hasDocument = typeof document !== 'undefined' && typeof document.createElement === 'function';

  const root = new THREE.Group();
  root.name = 'l4-labels-picking';
  scene.add(root);

  // Label overlay layer: created fixed over the viewport unless the host supplies one.
  let layer = null;
  let ownsLayer = false;
  if (hasDocument) {
    const host = options.overlay && typeof options.overlay.appendChild === 'function' ? options.overlay : null;
    if (host) {
      layer = host;
    } else {
      layer = document.createElement('div');
      layer.className = 'l4-label-layer';
      layer.setAttribute('data-l4-labels', '1');
      layer.style.cssText = 'position:fixed;left:0;top:0;width:100vw;height:100vh;pointer-events:none;overflow:visible;z-index:5';
      document.body.appendChild(layer);
      ownsLayer = true;
    }
  }

  // Markers for the 10 region seeds plus every data label, drawn as one InstancedMesh.
  const markerGeo = new THREE.SphereGeometry(0.03, 8, 6);
  const markerMat = new THREE.MeshBasicMaterial({ color: 0xffffff });
  let markerMesh = null;
  let markerAnchors = [];
  let markerTriangles = countTriangles(markerGeo);

  const state = {
    scene, camera, destroyed: false,
    lite: liteOpt,
    motion: false,
    motionLeft: 0,
    time: 0,
    animTime: 0,
    labels: [],          // {id, kind, priority, text, colorHex, position, regionId?, ...}
    regionLabels: [],
    dataLabels: [],
    rawCount: 0,
    accepted: 0,
    dropped: 0,
    ignored: 0,
    labelCount: 0,
    fadedCount: 0,
    fullCount: 0,
    chipCount: 0,
    overlapCount: 0,
    edgeCrossCount: 0,
    outOfViewCount: 0,
    regionCount: REGION_COUNT,
    canvasW: (typeof window !== 'undefined' ? (window.innerWidth || 1707) : 1707),
    canvasH: (typeof window !== 'undefined' ? (window.innerHeight || 960) : 960),
    layoutDirty: true,
    obstacles: Array.isArray(options.obstacles) ? options.obstacles.slice() : [],
    lastCameraKey: '',
    disc: { x: 0, y: 0, r: 1 },
  };

  function cameraKey() {
    const m = camera.matrixWorld && camera.matrixWorld.elements;
    const p = camera.projectionMatrix && camera.projectionMatrix.elements;
    if (!m || !p) return '';
    let key = '';
    for (let i = 0; i < 16; i++) key += `${m[i].toFixed(4)},`;
    for (let i = 0; i < 16; i++) key += `${p[i].toFixed(4)},`;
    return key;
  }

  function getViewport() {
    let w = 0;
    let h = 0;
    if (layer && layer.clientWidth) { w = layer.clientWidth; h = layer.clientHeight; }
    if ((!w || !h) && typeof window !== 'undefined') {
      w = window.innerWidth || state.canvasW;
      h = window.innerHeight || state.canvasH;
    }
    state.canvasW = w || state.canvasW;
    state.canvasH = h || state.canvasH;
    return { w: state.canvasW, h: state.canvasH };
  }

  function resolveObstacles() {
    const rects = [];
    for (const entry of state.obstacles) {
      if (!entry) continue;
      if (typeof entry.getBoundingClientRect === 'function') {
        const r = entry.getBoundingClientRect();
        if (r.width > 0 && r.height > 0) rects.push({ x: r.x, y: r.y, w: r.width, h: r.height });
      } else if ([entry.x, entry.y, entry.w, entry.h].every(Number.isFinite)) {
        rects.push({ x: entry.x, y: entry.y, w: entry.w, h: entry.h });
      }
    }
    return rects;
  }

  function buildMarkerMesh() {
    if (markerMesh) {
      root.remove(markerMesh);
      if (typeof markerMesh.dispose === 'function') markerMesh.dispose();
      markerMesh = null;
    }
    const total = REGION_COUNT + state.dataLabels.length;
    markerAnchors = [];
    markerMesh = new THREE.InstancedMesh(markerGeo, markerMat, total);
    markerMesh.name = 'l4-markers';
    markerMesh.frustumCulled = false;
    const matrix = new THREE.Matrix4();
    const quat = new THREE.Quaternion();
    const color = new THREE.Color();
    for (let i = 0; i < total; i++) {
      const isRegion = i < REGION_COUNT;
      const lab = isRegion ? state.regionLabels[i] : state.dataLabels[i - REGION_COUNT];
      const baseScale = isRegion ? 0.9 : 1.0;
      matrix.compose(lab.position, quat, new THREE.Vector3(baseScale, baseScale, baseScale));
      markerMesh.setMatrixAt(i, matrix);
      parseColor(isRegion ? DEFAULT_COLOR : lab.color, DEFAULT_COLOR, color);
      markerMesh.setColorAt(i, color);
      markerAnchors.push({ position: lab.position.clone(), baseScale });
    }
    markerMesh.instanceMatrix.needsUpdate = true;
    if (markerMesh.instanceColor) markerMesh.instanceColor.needsUpdate = true;
    root.add(markerMesh);
  }

  function updateMarkerPulse() {
    if (!markerMesh) return;
    const amp = state.motion ? 1 : clamp(state.motionLeft / 0.2, 0, 1);
    const matrix = new THREE.Matrix4();
    const quat = new THREE.Quaternion();
    const scale = new THREE.Vector3();
    for (let i = 0; i < markerAnchors.length; i++) {
      const anchor = markerAnchors[i];
      const pulse = 1 + 0.24 * amp * Math.sin(state.animTime * 6 + i * 1.7);
      const s = anchor.baseScale * pulse;
      scale.set(s, s, s);
      matrix.compose(anchor.position, quat, scale);
      markerMesh.setMatrixAt(i, matrix);
    }
    markerMesh.instanceMatrix.needsUpdate = true;
  }

  // Region labels at the 10 seeds (always present).
  for (let i = 0; i < REGION_COUNT; i++) {
    const pos = SEEDS[i].clone().multiplyScalar(1.012);
    const color = parseColor(DEFAULT_COLOR, DEFAULT_COLOR);
    const label = {
      id: `region-${i}`,
      kind: 'region',
      priority: 10,
      text: REGION_NAMES[i],
      color: DEFAULT_COLOR,
      colorHex: '#' + color.getHexString(),
      position: pos,
      regionId: i,
      unit: SEEDS[i].clone(),
      baseOpacity: LABEL_BASE_OPACITY,
      mode: 'full',
      rect: null,
      arrowAngle: null,
      reason: 'anchor',
      nudge: 0,
      anchor: { x: 0, y: 0 },
      facing: false,
      fullSize: null,
      chipSize: null,
      el: null,
      arrowEl: null,
      textEl: null,
    };
    if (layer) createLabelElement(label, layer);
    else measureLabelElement(label);
    state.labels.push(label);
    state.regionLabels.push(label);
  }

  function clearDataLabels() {
    for (const lab of state.dataLabels) disposeLabelElement(lab);
    state.dataLabels = [];
    state.labels = state.labels.filter((l) => l.kind === 'region');
  }

  function makeDataLabel(item, index) {
    const parsed = parseLatLon(item);
    if (!parsed) return null;
    const unit = latLonToUnit(parsed.lat, parsed.lon);
    const pos = unit.clone().multiplyScalar(1.012);
    const text = String((item && (item.text || item.id || item.kind)) || 'label');
    const color = parseColor(item && item.color, DEFAULT_COLOR);
    const kind = (item && item.kind) || 'label';
    const priority = isFiniteNumber(item && item.priority)
      ? item.priority
      : (kind === 'rocket' ? 5 : (kind === 'region' ? 10 : 1));
    const label = {
      id: (item && item.id) || `${kind}-${index}`,
      kind,
      priority,
      text,
      color: item && item.color !== undefined ? item.color : DEFAULT_COLOR,
      colorHex: '#' + color.getHexString(),
      position: pos,
      unit,
      baseOpacity: LABEL_BASE_OPACITY,
      mode: 'full',
      rect: null,
      arrowAngle: null,
      reason: 'anchor',
      nudge: 0,
      anchor: { x: 0, y: 0 },
      facing: false,
      fullSize: null,
      chipSize: null,
      el: null,
      arrowEl: null,
      textEl: null,
    };
    if (layer) createLabelElement(label, layer);
    else measureLabelElement(label);
    return label;
  }

  function resolveLabels() {
    const { w, h } = getViewport();
    camera.updateMatrixWorld(true);
    const disc = projectPlanetDisc(camera, w, h, 1);
    state.disc = disc;
    const camPos = new THREE.Vector3().setFromMatrixPosition(camera.matrixWorld);
    const projected = new THREE.Vector3();
    const items = [];
    for (let i = 0; i < state.labels.length; i++) {
      const lab = state.labels[i];
      projected.copy(lab.unit).project(camera);
      const ax = (projected.x * 0.46 + 0.5) * w * 1.0;
      // Three's project puts NDC in [-1, 1]; the line above scales by 0.5 exactly:
      const sx = (projected.x * 0.5 + 0.5) * w;
      const sy = (-projected.y * 0.5 + 0.5) * h;
      lab.anchor = { x: sx, y: sy };
      lab.facing = lab.unit.dot(camPos) > FRONT_FACING_MIN;
      items.push({
        id: lab.id,
        index: i,
        priority: lab.priority,
        anchor: lab.anchor,
        facing: lab.facing,
        full: lab.fullSize || { w: 64, h: 26 },
        chip: lab.chipSize || { w: 56, h: 19 },
      });
      void ax;
    }
    const placements = layoutLabelBoxes(items, {
      disc,
      width: w,
      height: h,
      obstacles: resolveObstacles(),
    });
    let fullCount = 0;
    let chipCount = 0;
    let overlaps = 0;
    let edgeCross = 0;
    let outOfView = 0;
    for (let i = 0; i < placements.length; i++) {
      const lab = state.labels[i];
      const p = placements[i];
      lab.mode = p.mode;
      lab.rect = p.rect;
      lab.arrowAngle = p.arrowAngle;
      lab.reason = p.reason;
      lab.nudge = p.nudge;
      if (p.mode === 'full') fullCount += 1; else chipCount += 1;
      const minD = pointRectDistance(disc.x, disc.y, p.rect);
      const maxD = farthestCorner(disc.x, disc.y, p.rect);
      if (minD < disc.r - 0.01 && maxD > disc.r + 0.01) edgeCross += 1;
      if (!rectInsideViewport(p.rect, w, h, 0)) outOfView += 1;
      if (lab.el) {
        applyLabelMode(lab, p.mode);
        lab.el.style.transform = `translate(${p.rect.x}px, ${p.rect.y}px)`;
        if (lab.arrowEl && p.mode === 'chip' && Number.isFinite(p.arrowAngle)) {
          lab.arrowEl.style.transform = `rotate(${p.arrowAngle.toFixed(2)}deg)`;
        }
      }
    }
    for (let i = 0; i < placements.length; i++) {
      for (let j = i + 1; j < placements.length; j++) {
        if (rectsOverlap(placements[i].rect, placements[j].rect, 0)) overlaps += 1;
      }
    }
    state.fullCount = fullCount;
    state.chipCount = chipCount;
    state.overlapCount = overlaps;
    state.edgeCrossCount = edgeCross;
    state.outOfViewCount = outOfView;
    state.fadedCount = 0;
    state.labelCount = state.labels.length;
    state.lastCameraKey = cameraKey();
    state.layoutDirty = false;
  }

  function setData(data) {
    if (state.destroyed) return;
    clearDataLabels();
    state.rawCount = Array.isArray(data) ? data.length : 0;
    state.accepted = 0;
    state.dropped = 0;
    state.ignored = 0;
    const rows = Array.isArray(data) ? data : [];
    for (let i = 0; i < rows.length; i++) {
      const row = rows[i];
      if (!row || typeof row !== 'object') { state.dropped++; continue; }
      const label = makeDataLabel(row, state.dataLabels.length);
      if (!label) { state.dropped++; continue; }
      state.dataLabels.push(label);
      state.labels.push(label);
      state.accepted++;
    }
    state.labelCount = state.labels.length;
    state.motionLeft = Math.max(state.motionLeft, 0.4);
    buildMarkerMesh();
    resolveLabels();
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    if (state.motion) state.time += step;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      state.animTime += step;
      updateMarkerPulse();
    }
    const camKey = cameraKey();
    if (state.layoutDirty || camKey !== state.lastCameraKey) resolveLabels();
    if (!state.motion) state.motionLeft = Math.max(0, state.motionLeft - step);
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
    if (state.destroyed) return state.lite;
    state.lite = Boolean(flag);
    if (onInvalidate) onInvalidate();
    return state.lite;
  }
  function getLite() { return state.lite; }
  function invalidate() {
    state.layoutDirty = true;
    if (onInvalidate) onInvalidate();
  }

  function pickRegionHere(x, y, options = {}) {
    const opts = Object.assign({ width: state.canvasW, height: state.canvasH }, options || {});
    return pickRegion(camera, x, y, opts, SEEDS);
  }

  function isAnimating() { return Boolean(state.motion || state.motionLeft > 0); }

  function getLabels() {
    return state.labels.map((lab) => ({
      id: lab.id,
      text: lab.text,
      kind: lab.kind,
      regionId: lab.regionId !== undefined ? lab.regionId : null,
      priority: lab.priority,
      mode: lab.mode,
      reason: lab.reason,
      nudge: lab.nudge,
      arrowAngle: lab.arrowAngle,
      hasArrow: lab.mode === 'chip',
      anchor: { x: lab.anchor.x, y: lab.anchor.y },
      facing: lab.facing,
      rect: lab.rect ? { x: lab.rect.x, y: lab.rect.y, w: lab.rect.w, h: lab.rect.h } : null,
      opacity: LABEL_BASE_OPACITY,
    }));
  }

  function getStats() {
    const markerCount = markerAnchors.length;
    const triangles = markerTriangles * markerCount;
    const drawCalls = markerMesh ? 1 : 0;
    return {
      regionCount: state.regionCount,
      labelCount: state.labelCount,
      fullCount: state.fullCount,
      chipCount: state.chipCount,
      fadedCount: state.fadedCount,
      overlapCount: state.overlapCount,
      edgeCrossCount: state.edgeCrossCount,
      outOfViewCount: state.outOfViewCount,
      raw: state.rawCount,
      accepted: state.accepted,
      dropped: state.dropped,
      ignored: state.ignored,
      dataCount: state.dataLabels.length,
      triangles,
      drawCalls,
      motion: state.motion,
      time: state.time,
      motionLeft: state.motionLeft,
      lite: state.lite,
      destroyed: state.destroyed,
      seeds: SEEDS.length,
      disc: { x: state.disc.x, y: state.disc.y, r: state.disc.r },
    };
  }

  function onWindowResize() {
    state.layoutDirty = true;
    resolveLabels();
    if (onInvalidate) onInvalidate();
  }
  if (hasDocument && typeof window !== 'undefined') {
    window.addEventListener('resize', onWindowResize);
  }

  function dispose() {
    if (state.destroyed) return;
    state.destroyed = true;
    if (hasDocument && typeof window !== 'undefined') {
      window.removeEventListener('resize', onWindowResize);
    }
    for (const lab of state.labels) disposeLabelElement(lab);
    state.labels = [];
    state.regionLabels = [];
    state.dataLabels = [];
    if (markerMesh) {
      root.remove(markerMesh);
      if (typeof markerMesh.dispose === 'function') markerMesh.dispose();
      markerMesh = null;
    }
    markerAnchors = [];
    if (markerGeo) markerGeo.dispose();
    if (markerMat) markerMat.dispose();
    if (layer && ownsLayer && layer.parentNode) layer.parentNode.removeChild(layer);
    layer = null;
    if (root.parent) root.parent.remove(root);
  }

  buildMarkerMesh();
  resolveLabels();
  options.onLite?.(state.lite);
  return {
    setData, update, dispose,
    setMotion, setLite, getLite, invalidate, getStats, getLabels, isAnimating,
    pickRegion: pickRegionHere,
    regionIdAt: (point) => regionIdAt(point, SEEDS),
    seeds: SEEDS,
  };
}
