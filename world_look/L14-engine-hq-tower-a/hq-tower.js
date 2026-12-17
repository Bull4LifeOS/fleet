/**
 * L14 look piece (seat a): the Engine HQ tower.
 *
 * A HQ tower built entirely in code on a planet of radius 1: a stepped octagonal
 * plinth, three stacked lead-floor drums with glowing bands, window slits and
 * additive fresnel shells, buttress columns, a crown deck with ten score ticks,
 * and a beacon whose height shows the score. A roster plaque beside the tower
 * names the three leads and their working state, and prints the score.
 *
 * API: `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`.
 * Data shape: `{ leads: [{ name: string, working: boolean }], score: 0..10 }`.
 *  - `leads[0..2]` map to the three floors from bottom to top; a missing entry
 *    is an idle empty floor and extra entries are ignored. A lead name is
 *    trimmed but never cut: the roster plaque shrinks its font to keep whole
 *    words (`fitPlaqueLabel`).
 *  - `score` is clamped to [0, 10]; a non-finite value becomes 0. The beacon
 *    height and the lit count of the crown's ten ticks follow `score`.
 *  - `update(dt)` returns true only while the settle or the motion hook still
 *    runs, so the app can rest at 0 frames. No global state, no network I/O;
 *    every visual comes from `setData(data)`.
 *
 * Placement: the piece sits at one point on a planet of radius 1, given by
 * `opts = { lat, lon, scale }` (plus `onInvalidate` and `lite` for parity),
 * oriented with its local +Y along the surface normal. It is about 0.116 across
 * at the base halo and never wider than its region.
 *
 * Recipe credits (MIT): three.js r186 primitives, InstancedMesh and
 * ShaderMaterial, per studies/world-a-a8-landmarks-code-r1.md §3 #1/#4 and §4
 * Recipes #1/#2, studies/world-a-a8-landmarks-code-r2.md §3 #1/#4 and §5;
 * emissive fresnel glow per studies/world-a-a5-ring-moons-beacons-r2.md §4
 * Recipes #2/#3; render-on-demand loop per
 * studies/world-a-a7-perf-lite-r1.md §2 Recipe 1 (same semantics as
 * world_lab/pieces/rest); warm golden key light per
 * studies/world-a-a2-atmosphere-light-r2.md §6 Recipe #2 and
 * studies/world-a-a9-showcase-refs-r1.md §4 Recipe #2. r186 tag published
 * 2026-09-24; study sources fetched 2026-12-16, read 2026-12-17.
 */
import {
  AdditiveBlending,
  BoxGeometry,
  CanvasTexture,
  CircleGeometry,
  Color,
  ConeGeometry,
  CylinderGeometry,
  DoubleSide,
  Group,
  InstancedMesh,
  LinearFilter,
  Matrix4,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  Quaternion,
  ShaderMaterial,
  SphereGeometry,
  Sprite,
  SpriteMaterial,
  SRGBColorSpace,
  TorusGeometry,
  Vector3,
} from 'three';

const DEG = Math.PI / 180;
const TAU = Math.PI * 2;

/** Number of lead floors stacked in the tower (bottom to top). */
export const LEAD_FLOORS = 3;

/** Highest score the beacon and the crown ticks show. */
export const SCORE_MAX = 10;

/** Ticks around the crown deck: one per score point. */
export const SCORE_TICKS = 10;

/** Window slits drawn around every floor drum. */
export const FLOOR_WINDOWS = 8;

const SETTLE_TIME = 0.75;

const PLINTH_LOW_R = 0.052;
const PLINTH_MID_R = 0.045;
const PLINTH_TOP_R = 0.039;
const FLOOR_Y = [0.0185, 0.0315, 0.0445];
const FLOOR_R = 0.029;
const FLOOR_H = 0.0085;
const WINDOW_R = 0.0286;
const CROWN_Y = 0.0498;
const TICK_R = 0.0308;
const TICK_Y = 0.0518;
const MAST_BASE = 0.0535;
const BEACON_MIN = 0.007;
const BEACON_MAX = 0.047;
const BEAM_MIN = 0.008;
const BEAM_MAX = 0.024;
const HALO_R = 0.058;
const PLAQUE_W = 512;
const PLAQUE_H = 160;

const STONE = 0x372a1c;
const BRONZE = 0x6b4c28;
const GOLD = 0xf5c870;
const DRUM_DARK = 0x2e2a24;
const WINDOW_DIM = 0x3a2412;
const HALO_COLOR = new Color(0xf5c870);
const BEAM_COLOR = new Color(0xffd9a0);

/** Warm accent per floor (bottom, middle, top), keyed while its lead works. */
export const FLOOR_ACCENTS = [0xffc766, 0xffa23e, 0xffe3ad];

function clamp(n, lo, hi) {
  return Math.max(lo, Math.min(hi, n));
}

/**
 * Parse the engine HQ row into the shape the tower draws.
 *
 * The first three entries of `leads` map to the three floors; missing entries
 * become idle empty floors and extra entries are ignored. A lead name is trimmed
 * but never cut: the plaque shrinks its font to keep the whole name (see
 * `fitPlaqueLabel`). `score` is clamped to [0, SCORE_MAX] and non-finite values
 * become 0. Also returns the count of working leads, the score fraction, and how
 * many crown ticks light up.
 */
export function parseHQ(data) {
  const row = data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  const rawLeads = Array.isArray(row.leads) ? row.leads : [];
  const leads = [];
  for (let i = 0; i < LEAD_FLOORS; i++) {
    const entry = rawLeads[i];
    const name = entry && typeof entry === 'object' && typeof entry.name === 'string'
      ? entry.name.trim()
      : '';
    const working = Boolean(entry && typeof entry === 'object' && entry.working);
    leads.push({ name, working });
  }
  const scoreRaw = row.score;
  const scoreNum = scoreRaw === null || scoreRaw === undefined || scoreRaw === '' ? 0 : Number(scoreRaw);
  const score = Number.isFinite(scoreNum) ? clamp(scoreNum, 0, SCORE_MAX) : 0;
  const scoreNorm = score / SCORE_MAX;
  const litTicks = Math.round(score);
  return {
    leads,
    workingCount: leads.filter((l) => l.working).length,
    score,
    scoreNorm,
    litTicks,
  };
}

/** Convert lat/lon (degrees) to a unit vector on the sphere (Y up, matches L3/L7). */
export function latLonToUnit(lat, lon, out = new Vector3()) {
  const la = (Number(lat) || 0) * DEG;
  const lo = (Number(lon) || 0) * DEG;
  const cl = Math.cos(la);
  return out.set(cl * Math.cos(lo), Math.sin(la), cl * Math.sin(lo));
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

const GLOW_VERTEX = `
  varying vec3 vNormalW;
  varying vec3 vViewDir;
  void main() {
    vec4 mv = modelViewMatrix * vec4(position, 1.0);
    vNormalW = normalize(normalMatrix * normal);
    vViewDir = normalize(-mv.xyz);
    gl_Position = projectionMatrix * mv;
  }
`;

const GLOW_FRAGMENT = `
  uniform vec3 uColor;
  uniform float uOpacity;
  uniform float uPower;
  varying vec3 vNormalW;
  varying vec3 vViewDir;
  void main() {
    float rim = pow(1.0 - abs(dot(normalize(vNormalW), normalize(vViewDir))), uPower);
    float a = clamp(rim * uOpacity, 0.0, 1.0);
    gl_FragColor = vec4(uColor * a, a);
  }
`;

const HALO_VERTEX = `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const HALO_FRAGMENT = `
  uniform vec3 uColor;
  uniform float uOpacity;
  varying vec2 vUv;
  void main() {
    float d = length(vUv - 0.5) * 2.0;
    float a = pow(max(1.0 - d, 0.0), 2.4) * uOpacity;
    gl_FragColor = vec4(uColor * a, a);
  }
`;

const BEAM_VERTEX = `
  varying vec2 vUv;
  varying vec3 vNormalW;
  varying vec3 vViewDir;
  void main() {
    vUv = uv;
    vec4 mv = modelViewMatrix * vec4(position, 1.0);
    vNormalW = normalize(normalMatrix * normal);
    vViewDir = normalize(-mv.xyz);
    gl_Position = projectionMatrix * mv;
  }
`;

const BEAM_FRAGMENT = `
  uniform vec3 uColor;
  uniform float uOpacity;
  varying vec2 vUv;
  varying vec3 vNormalW;
  varying vec3 vViewDir;
  void main() {
    float rim = pow(1.0 - abs(dot(normalize(vNormalW), normalize(vViewDir))), 1.6);
    float fall = pow(1.0 - vUv.y, 1.7);
    float a = clamp(fall * uOpacity * (0.4 + 0.6 * rim), 0.0, 1.0);
    gl_FragColor = vec4(uColor * a, a);
  }
`;

/** Additive fresnel glow shell (floor shells and the beacon orb). */
function makeGlowMaterial(color, opacity, power = 2.0) {
  return new ShaderMaterial({
    uniforms: {
      uColor: { value: new Color(color) },
      uOpacity: { value: opacity },
      uPower: { value: power },
    },
    vertexShader: GLOW_VERTEX,
    fragmentShader: GLOW_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
    side: DoubleSide,
  });
}

function countGeometryTriangles(geometry) {
  if (!geometry || !geometry.attributes || !geometry.attributes.position) return 0;
  if (geometry.index) return geometry.index.count / 3;
  return geometry.attributes.position.count / 3;
}

function easeOutCubic(t) {
  const c = clamp(t, 0, 1);
  return 1 - Math.pow(1 - c, 3);
}

/** Wider monospace advance (em) across the plaque fonts, so the fit is safe. */
const MONO_ADVANCE = 0.62;

/** Left edge of a plaque name row and the width left for the name text. */
const PLAQUE_NAME_X = 46;
const PLAQUE_NAME_MAX_W = PLAQUE_W - PLAQUE_NAME_X - 16;

/**
 * Fit one lead name onto the roster plaque without ever splitting a word.
 *
 * Shrinks the font from 26px down to 8px (pure monospace-advance math, no canvas
 * needed); a name that still does not fit is cut at the last whole word and
 * marked with an ellipsis. Returns `{ label, size }` for the plaque to draw, so
 * every word on screen stays whole (the brief's R3). Exported for check.mjs.
 */
export function fitPlaqueLabel(name, maxWidth = PLAQUE_NAME_MAX_W) {
  const text = typeof name === 'string' ? name.trim() : '';
  if (!text) return { label: '', size: 26 };
  for (let size = 26; size >= 8; size--) {
    if (text.length * size * MONO_ADVANCE <= maxWidth) return { label: text, size };
  }
  const budget = Math.max(1, Math.floor(maxWidth / (8 * MONO_ADVANCE)) - 1);
  let cut = text.slice(0, budget).replace(/\s+$/, '');
  const lastSpace = cut.lastIndexOf(' ');
  if (lastSpace > 0) cut = cut.slice(0, lastSpace);
  return { label: `${cut}…`, size: 8 };
}

function roundRectPath(ctx, x, y, w, h, r) {
  const rr = Math.min(r, w / 2, h / 2);
  ctx.beginPath();
  ctx.moveTo(x + rr, y);
  ctx.lineTo(x + w - rr, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + rr);
  ctx.lineTo(x + w, y + h - rr);
  ctx.lineTo(x, y + h - rr);
  ctx.lineTo(x, y + h - rr);
  ctx.lineTo(x, y + h);
  ctx.closePath();
}

/**
 * Build one L14 Engine HQ tower. `opts` may carry `lat`, `lon`, `scale`,
 * `onInvalidate` and `lite` (accepted for API parity; the piece is already light).
 */
export function addPiece(scene, camera, opts = {}) {
  if (!scene) throw new Error('addPiece: scene is required');
  if (!camera) throw new Error('addPiece: camera is required');
  const options = opts || {};
  const onInvalidate = typeof options.onInvalidate === 'function' ? options.onInvalidate : null;
  const lat = Number.isFinite(Number(options.lat)) ? Number(options.lat) : 18;
  const lon = Number.isFinite(Number(options.lon)) ? Number(options.lon) : 52;
  const scale = Number.isFinite(Number(options.scale)) ? clamp(Number(options.scale), 0.2, 5) : 1;

  const root = new Group();
  root.name = 'l14-engine-hq-tower';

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
    hq: parseHQ(null),
    from: { score: 0, glow: [0, 0, 0], litTicks: 0 },
    to: { score: 0, glow: [0, 0, 0], litTicks: 0 },
    display: { score: 0, glow: [0, 0, 0], litTicks: 0 },
    pulse: 1,
    raw: 0,
    accepted: 0,
    dropped: 0,
    ignored: 0,
  };

  // --- base plinth ---------------------------------------------------------
  const stoneMat = new MeshStandardMaterial({ color: STONE, roughness: 0.9, metalness: 0.03 });
  const bronzeMat = new MeshStandardMaterial({ color: BRONZE, roughness: 0.55, metalness: 0.45 });
  const goldMat = new MeshStandardMaterial({ color: GOLD, roughness: 0.3, metalness: 0.6 });

  const low = new Mesh(new CylinderGeometry(PLINTH_LOW_R, PLINTH_LOW_R + 0.006, 0.005, 12), stoneMat);
  low.name = 'l14-plinth-low';
  low.position.y = 0.0025;
  root.add(low);

  const mid = new Mesh(new CylinderGeometry(PLINTH_MID_R, PLINTH_LOW_R, 0.0042, 12), stoneMat);
  mid.name = 'l14-plinth-mid';
  mid.position.y = 0.0071;
  root.add(mid);

  const top = new Mesh(new CylinderGeometry(PLINTH_TOP_R, PLINTH_MID_R, 0.0038, 12), bronzeMat);
  top.name = 'l14-plinth-top';
  top.position.y = 0.0106;
  root.add(top);

  const trim = new Mesh(new TorusGeometry(PLINTH_TOP_R + 0.0004, 0.0015, 6, 40), goldMat);
  trim.name = 'l14-plinth-trim';
  trim.rotation.x = Math.PI / 2;
  trim.position.y = 0.0125;
  root.add(trim);

  // --- tower core and buttresses -------------------------------------------
  const core = new Mesh(new CylinderGeometry(0.0155, 0.019, 0.044, 10), stoneMat);
  core.name = 'l14-core';
  core.position.y = 0.034;
  root.add(core);

  const buttressGeo = new BoxGeometry(0.0028, 1, 0.0028);
  const buttresses = new InstancedMesh(buttressGeo, bronzeMat, 8);
  buttresses.name = 'l14-buttresses';
  const dummy = new Object3D();
  const matrix = new Matrix4();
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * TAU + Math.PI / 8;
    dummy.position.set(Math.cos(a) * 0.0342, 0.0325, Math.sin(a) * 0.0342);
    dummy.scale.set(1, 0.045, 1);
    dummy.rotation.y = -a;
    dummy.updateMatrix();
    buttresses.setMatrixAt(i, dummy.matrix);
  }
  buttresses.instanceMatrix.needsUpdate = true;
  root.add(buttresses);

  // --- three lead floors: drum, band, fresnel shell, windows -----------------
  const drumMat = new MeshStandardMaterial({ color: DRUM_DARK, roughness: 0.72, metalness: 0.25 });
  const accentColors = FLOOR_ACCENTS.map((hex) => new Color(hex));
  const floorVisuals = [];
  const windowColors = [];
  for (let i = 0; i < LEAD_FLOORS; i++) {
    const y = FLOOR_Y[i];
    const drum = new Mesh(new CylinderGeometry(FLOOR_R, FLOOR_R, FLOOR_H, 16), drumMat);
    drum.name = `l14-floor-drum-${i}`;
    drum.position.y = y;
    root.add(drum);

    const bandMat = new MeshStandardMaterial({
      color: accentColors[i].clone().multiplyScalar(0.5),
      emissive: accentColors[i].clone(),
      emissiveIntensity: 0.05,
      roughness: 0.4,
      metalness: 0.3,
    });
    const band = new Mesh(new TorusGeometry(FLOOR_R + 0.0002, 0.0018, 6, 32), bandMat);
    band.name = `l14-floor-band-${i}`;
    band.rotation.x = Math.PI / 2;
    band.position.y = y + FLOOR_H / 2 - 0.001;
    root.add(band);

    const shellMat = makeGlowMaterial(accentColors[i].getHex(), 0.12, 2.2);
    const shell = new Mesh(
      new CylinderGeometry(FLOOR_R + 0.0016, FLOOR_R + 0.0016, FLOOR_H + 0.004, 16, 1, true),
      shellMat,
    );
    shell.name = `l14-floor-shell-${i}`;
    shell.position.y = y;
    root.add(shell);

    // Window slits: one InstancedMesh for all three floors.
    for (let j = 0; j < FLOOR_WINDOWS; j++) {
      const a = (j / FLOOR_WINDOWS) * TAU + (i % 2) * (TAU / (FLOOR_WINDOWS * 2));
      dummy.position.set(Math.cos(a) * WINDOW_R, y, Math.sin(a) * WINDOW_R);
      dummy.scale.set(1, 1, 1);
      dummy.rotation.y = Math.PI / 2 - a;
      dummy.updateMatrix();
      matrix.copy(dummy.matrix);
      windowColors.push({ floor: i, color: accentColors[i].clone(), matrix });
    }
    floorVisuals.push({ bandMat, shellMat, shell, band, y });
  }

  const windows = new InstancedMesh(
    new BoxGeometry(0.0044, 0.0058, 0.0016),
    new MeshBasicMaterial({ toneMapped: false }),
    windowColors.length,
  );
  windows.name = 'l14-floor-windows';
  windowColors.forEach((w, index) => windows.setMatrixAt(index, w.matrix));
  windows.instanceMatrix.needsUpdate = true;
  root.add(windows);

  // --- crown deck with ten score ticks ---------------------------------------
  const deck = new Mesh(new CylinderGeometry(0.034, 0.034, 0.0024, 16), stoneMat);
  deck.name = 'l14-crown-deck';
  deck.position.y = CROWN_Y;
  root.add(deck);

  const rim = new Mesh(new TorusGeometry(0.0344, 0.0012, 6, 36), goldMat);
  rim.name = 'l14-crown-rim';
  rim.rotation.x = Math.PI / 2;
  rim.position.y = CROWN_Y + 0.0018;
  root.add(rim);

  const tickGeo = new BoxGeometry(0.0032, 0.0032, 0.0032);
  const tickMat = new MeshBasicMaterial({ toneMapped: false });
  const ticks = new InstancedMesh(tickGeo, tickMat, SCORE_TICKS);
  ticks.name = 'l14-score-ticks';
  for (let i = 0; i < SCORE_TICKS; i++) {
    const a = (i / SCORE_TICKS) * TAU;
    dummy.position.set(Math.cos(a) * TICK_R, TICK_Y, Math.sin(a) * TICK_R);
    dummy.scale.set(1, 1, 1);
    dummy.rotation.set(0, -a, 0);
    dummy.updateMatrix();
    ticks.setMatrixAt(i, dummy.matrix);
    ticks.setColorAt(i, new Color(WINDOW_DIM));
  }
  ticks.instanceMatrix.needsUpdate = true;
  if (ticks.instanceColor) ticks.instanceColor.needsUpdate = true;
  root.add(ticks);

  // --- beacon: mast, height = score ------------------------------------------
  const mastGeo = new CylinderGeometry(0.0016, 0.0022, 1, 8);
  const mast = new Mesh(mastGeo, goldMat);
  mast.name = 'l14-beacon-mast';
  root.add(mast);

  const beamMat = makeGlowMaterial(BEAM_COLOR.getHex(), 0.9, 1.6);
  beamMat.fragmentShader = BEAM_FRAGMENT;
  beamMat.vertexShader = BEAM_VERTEX;
  beamMat.uniforms.uPower = { value: 1.6 };
  const beam = new Mesh(new ConeGeometry(0.0038, 1, 12, 1, true), beamMat);
  beam.name = 'l14-beacon-beam';
  root.add(beam);

  const orbMat = makeGlowMaterial(0xfff0d0, 1.0, 1.9);
  const orb = new Mesh(new SphereGeometry(0.0034, 12, 8), orbMat);
  orb.name = 'l14-beacon-orb';
  root.add(orb);

  // --- base halo --------------------------------------------------------------
  const haloMat = new ShaderMaterial({
    uniforms: {
      uColor: { value: HALO_COLOR.clone() },
      uOpacity: { value: 0.25 },
    },
    vertexShader: HALO_VERTEX,
    fragmentShader: HALO_FRAGMENT,
    blending: AdditiveBlending,
    transparent: true,
    depthWrite: false,
  });
  const halo = new Mesh(new CircleGeometry(HALO_R, 40), haloMat);
  halo.name = 'l14-base-halo';
  halo.rotation.x = -Math.PI / 2;
  halo.position.y = 0.0007;
  root.add(halo);

  // --- roster plaque ------------------------------------------------------------
  const plaqueCanvas = document.createElement('canvas');
  plaqueCanvas.width = PLAQUE_W;
  plaqueCanvas.height = PLAQUE_H;
  const plaqueCtx = plaqueCanvas.getContext('2d');
  const plaqueTex = new CanvasTexture(plaqueCanvas);
  plaqueTex.colorSpace = SRGBColorSpace;
  plaqueTex.minFilter = LinearFilter;
  plaqueTex.magFilter = LinearFilter;
  const plaque = new Sprite(new SpriteMaterial({ map: plaqueTex, transparent: true, depthWrite: false }));
  plaque.name = 'l14-roster-plaque';
  plaque.scale.set(0.058, 0.0181, 1);
  plaque.position.set(0.056, 0.045, 0);
  root.add(plaque);

  const accentLinear = accentColors;

  /** Redraw the roster plaque in code: header score plus one row per lead. */
  function drawPlaque(hq) {
    const ctx = plaqueCtx;
    ctx.clearRect(0, 0, PLAQUE_W, PLAQUE_H);
    ctx.fillStyle = 'rgba(8, 10, 16, 0.72)';
    ctx.fillRect(0, 0, PLAQUE_W, PLAQUE_H);
    ctx.strokeStyle = 'rgba(245, 200, 112, 0.55)';
    ctx.lineWidth = 4;
    ctx.strokeRect(2, 2, PLAQUE_W - 4, PLAQUE_H - 4);
    ctx.textBaseline = 'middle';
    ctx.fillStyle = '#ffe9c0';
    ctx.font = '700 34px ui-monospace, Menlo, Consolas, monospace';
    ctx.fillText(`ENGINE HQ  SCORE ${hq.score.toFixed(1)}`, 22, 40);
    for (let i = 0; i < LEAD_FLOORS; i++) {
      const lead = hq.leads[i];
      const rowY = 88 + i * 26;
      // Whole words only: the font shrinks before any name is shortened.
      const fitted = fitPlaqueLabel(lead.name || `floor ${i + 1}`);
      ctx.font = `600 ${fitted.size}px ui-monospace, Menlo, Consolas, monospace`;
      const css = accentLinear[i].getStyle();
      ctx.fillStyle = lead.working ? css : 'rgba(120, 100, 74, 0.9)';
      ctx.beginPath();
      ctx.arc(28, rowY, 7, 0, TAU);
      ctx.fill();
      ctx.fillStyle = lead.working ? '#ffe9c0' : 'rgba(190, 172, 138, 0.75)';
      ctx.fillText(`${fitted.label}  ${lead.working ? 'ON' : 'OFF'}`, PLAQUE_NAME_X, rowY);
    }
    plaqueTex.needsUpdate = true;
  }

  /** Push one settled frame of the tower visuals (score, floors, ticks, pulse). */
  function applyVisual(display, pulse) {
    const { score, glow, litTicks } = display;
    const scoreNorm = clamp(score / SCORE_MAX, 0, 1);

    const beaconH = BEACON_MIN + (BEACON_MAX - BEACON_MIN) * scoreNorm;
    const beamH = BEAM_MIN + (BEAM_MAX - BEAM_MIN) * scoreNorm;
    mast.scale.y = beaconH;
    mast.position.y = MAST_BASE + beaconH / 2;
    beam.scale.y = beamH;
    beam.position.y = MAST_BASE + beaconH + beamH / 2;
    orb.position.y = MAST_BASE + beaconH + beamH;
    beamMat.uniforms.uOpacity.value = (0.55 + 0.45 * scoreNorm) * pulse;
    orbMat.uniforms.uOpacity.value = (0.85 + 0.35 * scoreNorm) * pulse;

    for (let i = 0; i < LEAD_FLOORS; i++) {
      const g = clamp(glow[i], 0, 1);
      floorVisuals[i].bandMat.emissiveIntensity = 0.04 + 1.5 * g;
      floorVisuals[i].shellMat.uniforms.uOpacity.value = (0.1 + 0.85 * g) * (0.92 + 0.08 * pulse);
    }

    const windowColor = new Color();
    for (let index = 0; index < windowColors.length; index++) {
      const w = windowColors[index];
      const g = clamp(glow[w.floor], 0, 1);
      windowColor.copy(w.color).multiplyScalar(g > 0.5 ? 1.55 : 0.16);
      windows.setColorAt(index, windowColor);
    }
    if (windows.instanceColor) windows.instanceColor.needsUpdate = true;

    const tickColor = new Color();
    for (let i = 0; i < SCORE_TICKS; i++) {
      tickColor.set(i < litTicks ? 0xffd27a : WINDOW_DIM).multiplyScalar(i < litTicks ? 1.5 : 1);
      ticks.setColorAt(i, tickColor);
    }
    if (ticks.instanceColor) ticks.instanceColor.needsUpdate = true;

    const avgGlow = (glow[0] + glow[1] + glow[2]) / LEAD_FLOORS;
    haloMat.uniforms.uOpacity.value = (0.2 + 0.35 * avgGlow + 0.12 * scoreNorm) * (0.94 + 0.06 * pulse);
  }

  /** Blend the display state toward the parsed target over SETTLE_TIME. */
  function applySettle(t) {
    const e = easeOutCubic(t);
    const display = state.display;
    display.score = state.from.score + (state.to.score - state.from.score) * e;
    display.litTicks = Math.round(state.from.litTicks + (state.to.litTicks - state.from.litTicks) * e);
    for (let i = 0; i < LEAD_FLOORS; i++) {
      display.glow[i] = state.from.glow[i] + (state.to.glow[i] - state.from.glow[i]) * e;
    }
    applyVisual(display, state.pulse);
  }

  function captureTarget(hq) {
    state.to.score = hq.score;
    state.to.litTicks = hq.litTicks;
    for (let i = 0; i < LEAD_FLOORS; i++) state.to.glow[i] = hq.leads[i].working ? 1 : 0;
  }

  function captureFrom() {
    state.from.score = state.display.score;
    state.from.litTicks = state.display.litTicks;
    for (let i = 0; i < LEAD_FLOORS; i++) state.from.glow[i] = state.display.glow[i];
  }

  function applyHQ(hq) {
    state.hq = hq;
    captureTarget(hq);
    captureFrom();
    drawPlaque(hq);
    applySettle(1);
  }

  function setData(data) {
    if (state.destroyed) return;
    const isRow = data && typeof data === 'object' && !Array.isArray(data);
    state.raw = isRow ? 1 : 0;
    state.accepted = isRow ? 1 : 0;
    state.dropped = isRow ? 0 : 1;
    state.ignored = isRow && Array.isArray(data.leads) && data.leads.length > LEAD_FLOORS
      ? data.leads.length - LEAD_FLOORS
      : 0;
    const hq = parseHQ(data);
    state.motionLeft = Math.max(state.motionLeft, SETTLE_TIME);
    state.time = 0;
    captureFrom();
    captureTarget(hq);
    drawPlaque(hq);
    applySettle(0);
    state.hq = hq;
    if (onInvalidate) onInvalidate();
  }

  function update(dt) {
    if (state.destroyed) return false;
    const step = Number.isFinite(dt) && dt > 0 ? Math.min(dt, 0.1) : 0;
    const active = state.motion || state.motionLeft > 0;
    if (active) {
      state.time += step;
      const env = state.motion ? 1 : clamp(state.motionLeft / SETTLE_TIME, 0, 1);
      state.pulse = 1 + 0.16 * Math.sin(state.time * 3.4) * env;
      if (state.motionLeft > 0) {
        state.motionLeft = Math.max(0, state.motionLeft - step);
        applySettle(1 - state.motionLeft / SETTLE_TIME);
      }
    }
    if (!state.motion && state.motionLeft === 0 && active) {
      state.pulse = 1;
      applySettle(1);
    }
    return state.motion || state.motionLeft > 0;
  }

  function setMotion(on) {
    if (state.destroyed) return false;
    state.motion = Boolean(on);
    if (state.motion) {
      state.motionLeft = 0;
    } else if (state.motionLeft === 0) {
      state.motionLeft = 0.2;
    }
    if (onInvalidate) onInvalidate();
    return state.motion;
  }

  function setLite(flag) {
    if (state.destroyed) return state.lite;
    state.lite = Boolean(flag);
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
      const base = countGeometryTriangles(obj.geometry);
      triangles += base * (obj.isInstancedMesh ? obj.count : 1);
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
    const hq = state.hq;
    return {
      leads: hq.leads.map((l) => ({ name: l.name, working: l.working })),
      workingCount: hq.workingCount,
      score: hq.score,
      scoreNorm: hq.scoreNorm,
      litTicks: hq.litTicks,
      displayScore: Number(state.display.score.toFixed(3)),
      displayLitTicks: state.display.litTicks,
      floorsWorking: hq.leads.map((l) => l.working),
      motion: state.motion,
      motionLeft: state.motionLeft,
      time: state.time,
      triangles: countTriangles(),
      drawCalls: countDrawCalls(),
      accepted: state.accepted,
      dropped: state.dropped,
      ignored: state.ignored,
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

  applyHQ(parseHQ(null));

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