// Weather: the machines region (R7) at a glance — cloud density = load, tint = heat.
//
// Pure logic first: `machineWeather` / `regionWeather` turn a contract Machine (src/feed/contract.js)
// into a reading where every number carries its source and age, thresholds live in the one frozen
// THRESHOLDS table, and a missing value is a visible "no reading" state (load_band/cloud_density/
// cloud_puffs are null), never a zero — a reported 0% is a real calm reading and stays 0.
//
// The three.js part (`createWeatherOverlay`) follows pieces/units: THREE is injected (no import, so
// tests and the Suite supply the same pinned build), there is one puff InstancedMesh for every
// machine plus one flat tint plane over the region rect plus one ring InstancedMesh that shows only
// for a machine with no load reading. It owns no render loop: `update()` writes only changed
// instances and, when a render loop is supplied, invalidates it once — at rest nothing is scheduled
// (pieces/rest draws 0 frames). Positions come from the caller's layout rect (pieces/layout), never
// from the contract, which carries no position or temperature field (see README CONTRACT ASK).
import { REGIONS } from '../../src/feed/contract.js';

/** Band name for a value no feed reported. It is a state, never the number 0. */
export const NO_READING = 'no-reading';

/**
 * The one threshold table (frozen: the Suite port reads the same values). Each band's `below` is the
 * exclusive upper bound of the band on that metric, so a value exactly on a boundary falls in the
 * harder band. Load and RAM metrics are percentages 0-100; heat is degrees C.
 */
export const THRESHOLDS = Object.freeze({
  load_pct: Object.freeze([
    Object.freeze({ band: 'calm', below: 30 }),
    Object.freeze({ band: 'busy', below: 60 }),
    Object.freeze({ band: 'heavy', below: 85 }),
    Object.freeze({ band: 'saturated', below: Infinity }),
  ]),
  heat_c: Object.freeze([
    Object.freeze({ band: 'cool', below: 55 }),
    Object.freeze({ band: 'warm', below: 70 }),
    Object.freeze({ band: 'hot', below: 85 }),
    Object.freeze({ band: 'critical', below: Infinity }),
  ]),
  ram_used_pct: Object.freeze([
    Object.freeze({ band: 'comfortable', below: 70 }),
    Object.freeze({ band: 'pressured', below: 85 }),
    Object.freeze({ band: 'critical', below: Infinity }),
  ]),
});

/** Puffs allocated per machine; a machine's visible count is its cloud density made countable. */
export const PUFFS_PER_MACHINE = 6;

/** The tint each heat band draws in (plus grey for "no reading"). Frozen for the Suite port. */
export const HEAT_COLORS = Object.freeze({
  cool: 0x6ec1e4,
  warm: 0xf5b942,
  hot: 0xff7a3d,
  critical: 0xe5484d,
  [NO_READING]: 0x8a8f98,
});

// Temperature field names a feed may carry, most explicit first. The contract Machine has none of
// them today (CONTRACT ASK in the README); until it does, heat is "no reading" on the real snapshot.
const HEAT_FIELDS = ['heat_c', 'temp_c', 'gpu_temp_c', 'temperature_c'];

const finiteOrNull = (v) => (typeof v === 'number' && Number.isFinite(v) ? v : null);
const clampPct = (v) => Math.min(100, Math.max(0, v));

/** The band of `value` in a THRESHOLDS table, or NO_READING when the value is not a finite number. */
function bandIn(value, bands) {
  const v = finiteOrNull(value);
  if (v === null) return NO_READING;
  for (const b of bands) if (v < b.below) return b.band;
  return bands[bands.length - 1].band;
}

/** Load band ('calm'|'busy'|'heavy'|'saturated') for a 0-100 load, else NO_READING. */
export function loadBand(loadPct) { return bandIn(loadPct, THRESHOLDS.load_pct); }

/** Heat band ('cool'|'warm'|'hot'|'critical') for a temperature in C, else NO_READING. */
export function heatBand(heatC) { return bandIn(heatC, THRESHOLDS.heat_c); }

/** RAM-pressure band for a 0-100 RAM-used percentage, else NO_READING. */
export function ramBand(ramUsedPct) { return bandIn(ramUsedPct, THRESHOLDS.ram_used_pct); }

/** Visible puffs for a cloud density: 0 stays 0 (clear sky is a real reading), any positive density shows at least one. */
function puffsForDensity(density, perMachine = PUFFS_PER_MACHINE) {
  if (density === null) return null;
  if (density <= 0) return 0;
  return Math.max(1, Math.min(perMachine, Math.round(density * perMachine)));
}

/**
 * Provenance of the machines collection: `{source, at, age_s}` copied from `snapshot.sources.machines`
 * only when it names both a source and a read time; otherwise source is 'missing-source' and age_s is
 * null — a time is never invented. `age_s` is snapshot.at minus the source time, clamped at 0, and
 * null unless the entry is named and both times parse.
 */
export function provenanceOf(snapshot) {
  const e = snapshot?.sources?.machines;
  const named = typeof e?.name === 'string' && e.name !== '' && typeof e?.at === 'string' && e.at !== '';
  const at = typeof e?.at === 'string' ? e.at : '';
  let age_s = null;
  const readMs = Date.parse(at);
  const snapMs = Date.parse(snapshot?.at ?? '');
  if (named && !Number.isNaN(readMs) && !Number.isNaN(snapMs)) age_s = Math.max(0, (snapMs - readMs) / 1000);
  return { source: named ? e.name : 'missing-source', at, age_s };
}

/**
 * One machine's weather reading. Load is the mean of the present components among cpu_pct, gpu_pct
 * and ram_used_pct (ram_free_gb/ram_total_gb), each clamped to 0-100; heat is the first finite
 * numeric temperature field present. Missing components are named in `missing`, never averaged as
 * zero. When no load component exists the reading is NO_READING: load_pct, cloud_density and
 * cloud_puffs are null and label is 'no reading'.
 *
 * @param {object|null} machine a contract Machine (only telemetry fields are read)
 * @param {{source:string, at:string, age_s:number|null}} [provenance] from provenanceOf()
 */
export function machineWeather(machine, provenance = {}) {
  const { source = 'missing-source', at = '', age_s = null } = provenance ?? {};
  const cpu = machine && finiteOrNull(machine.cpu_pct) !== null ? clampPct(machine.cpu_pct) : null;
  const gpu = machine && finiteOrNull(machine.gpu_pct) !== null ? clampPct(machine.gpu_pct) : null;
  let ramUsed = null;
  if (machine && finiteOrNull(machine.ram_free_gb) !== null && finiteOrNull(machine.ram_total_gb) !== null && machine.ram_total_gb > 0) {
    ramUsed = clampPct(100 * (1 - machine.ram_free_gb / machine.ram_total_gb));
  }
  let heat = null;
  if (machine) {
    for (const field of HEAT_FIELDS) {
      const v = finiteOrNull(machine[field]);
      if (v !== null) { heat = v; break; }
    }
  }
  const parts = [cpu, gpu, ramUsed].filter((v) => v !== null);
  const load = parts.length > 0 ? parts.reduce((a, b) => a + b, 0) / parts.length : null;
  const missing = [];
  if (cpu === null) missing.push('cpu_pct');
  if (gpu === null) missing.push('gpu_pct');
  if (ramUsed === null) missing.push('ram_used_pct');
  if (heat === null) missing.push('heat_c');
  const noReading = load === null;
  const hBand = heatBand(heat);
  return {
    id: typeof machine?.id === 'string' ? machine.id : null,
    region: typeof machine?.region === 'string' ? machine.region : null,
    state: typeof machine?.state === 'string' ? machine.state : null,
    cpu_pct: cpu,
    gpu_pct: gpu,
    ram_used_pct: ramUsed,
    ram_band: ramBand(ramUsed),
    load_pct: load,
    load_band: loadBand(load),
    cloud_density: load === null ? null : load / 100,
    cloud_puffs: puffsForDensity(load === null ? null : load / 100),
    heat_c: heat,
    heat_band: hBand,
    tint: HEAT_COLORS[hBand],
    reading: noReading ? NO_READING : (missing.length === 0 ? 'complete' : 'partial'),
    no_reading: noReading,
    label: noReading ? 'no reading' : `${loadBand(load)}, ${hBand}`,
    missing,
    source,
    at,
    age_s,
  };
}

/** Machines of one region in snapshot order; a missing machines list reads as empty. */
function machinesOf(snapshot, regionId) {
  const all = Array.isArray(snapshot?.machines) ? snapshot.machines : [];
  return all.filter((m) => m?.region === regionId);
}

/**
 * The weather of one region (default R7, the machines region): its machine readings plus an
 * aggregate — load is the mean of the reporting machines' loads, heat is the hottest reporting
 * machine (the tint must show the worst heat at a glance), either is null (NO_READING band) when no
 * machine reported it. Throws on a region id outside the contract's ten.
 */
export function regionWeather(snapshot, regionId = 'R7') {
  if (!REGIONS.some((r) => r.id === regionId)) throw new Error(`unknown region ${regionId}`);
  const provenance = provenanceOf(snapshot);
  const readings = machinesOf(snapshot, regionId).map((m) => machineWeather(m, provenance));
  const loads = readings.filter((r) => r.load_pct !== null).map((r) => r.load_pct);
  const heats = readings.filter((r) => r.heat_c !== null).map((r) => r.heat_c);
  const load = loads.length > 0 ? loads.reduce((a, b) => a + b, 0) / loads.length : null;
  const heat = heats.length > 0 ? Math.max(...heats) : null;
  const hBand = heatBand(heat);
  return {
    region: regionId,
    machines: readings,
    machines_total: readings.length,
    machines_reporting_load: loads.length,
    machines_reporting_heat: heats.length,
    no_reading_machines: readings.filter((r) => r.no_reading).map((r) => r.id),
    load_pct: load,
    load_band: loadBand(load),
    cloud_density: load === null ? null : load / 100,
    heat_c: heat,
    heat_band: hBand,
    tint: HEAT_COLORS[hBand],
    source: provenance.source,
    at: provenance.at,
    age_s: provenance.age_s,
  };
}

/** Weather for every region that has at least one machine, in contract region order. */
export function weatherByRegion(snapshot) {
  return REGIONS
    .map((r) => r.id)
    .filter((id) => machinesOf(snapshot, id).length > 0)
    .map((id) => regionWeather(snapshot, id));
}

// --- The three.js overlay ---------------------------------------------------------------

/** One jitter coordinate in [-1, 1) from a seeded FNV-1a hash (integer ops only, engine-stable). */
function jitter01(seedText, machineId, puff, salt) {
  let hash = 0x811c9dc5;
  const text = `${seedText}${machineId}${puff}${salt}`;
  for (let i = 0; i < text.length; i += 1) {
    hash ^= text.charCodeAt(i);
    hash = Math.imul(hash, 0x01000193);
  }
  hash = Math.imul(hash ^ (hash >>> 15), hash | 1);
  hash ^= hash + Math.imul(hash ^ (hash >>> 7), hash | 61);
  hash ^= hash >>> 14;
  return ((hash >>> 0) / 4294967296) * 2 - 1;
}

/** The visual signature of a reading; an update reports a machine only when this changes. */
function signature(reading) {
  return [reading.load_pct, reading.heat_c, reading.cloud_puffs, reading.tint, reading.no_reading].join('|');
}

/**
 * Build the weather overlay for one region over a layout rect.
 *
 * @param {object} THREE the three.js module object (injected; the Suite supplies its pinned build)
 * @param {object} snapshot a contract Snapshot (its R7-age machines are the initial weather)
 * @param {object} options
 * @param {{x:number,y:number,w:number,h:number}} options.rect the region rect from pieces/layout,
 *   in layout canvas coordinates
 * @param {{width:number,height:number}} [options.canvas] the canvas the rect was laid out on; when
 *   given, world position is (rect - canvas/2) * scale, matching a centred ground scene
 * @param {string} [options.regionId='R7'] the region whose machines this overlay shows
 * @param {number} [options.puffsPerMachine=PUFFS_PER_MACHINE] puff instances allocated per machine
 * @param {number} [options.altitude] puff altitude in world units (default: 18% of the rect's
 *   smaller scaled side, so the overlay scales with its rect)
 * @param {number} [options.scale=1] world units per layout canvas unit
 * @param {number|string} [options.seed=0] puff jitter seed (same seed, same puffs)
 * @param {{invalidate:Function}} [options.renderLoop] e.g. a pieces/rest loop; invalidated once per
 *   update that changes anything, never at rest
 * @returns {{group:object, mesh:object, tintMesh:object, markerMesh:object, machineCount:number,
 *   capacity:number, update:Function, weather:Function, readings:Function, machine:Function,
 *   ids:Function, idAt:Function, indexOfId:Function, destroy:Function}}
 */
export function createWeatherOverlay(THREE, snapshot, options = {}) {
  for (const key of ['InstancedMesh', 'InstancedBufferAttribute', 'SphereGeometry', 'PlaneGeometry', 'TorusGeometry', 'MeshBasicMaterial', 'Matrix4', 'Vector3', 'Quaternion', 'Color', 'Group', 'Mesh']) {
    if (!THREE || typeof THREE[key] !== 'function') {
      throw new TypeError(`createWeatherOverlay: THREE.${key} is required`);
    }
  }
  if (!snapshot || typeof snapshot !== 'object') throw new TypeError('createWeatherOverlay: snapshot must be an object');
  if (snapshot.machines !== undefined && !Array.isArray(snapshot.machines)) {
    throw new TypeError('createWeatherOverlay: snapshot.machines must be an array');
  }
  const opts = options ?? {};
  const rect = opts.rect;
  if (!rect || typeof rect !== 'object'
    || ![rect.x, rect.y, rect.w, rect.h].every((v) => typeof v === 'number' && Number.isFinite(v))
    || rect.w <= 0 || rect.h <= 0) {
    throw new TypeError('createWeatherOverlay: rect needs finite x/y and positive w/h (the region rect from pieces/layout)');
  }
  const regionId = opts.regionId ?? 'R7';
  if (!REGIONS.some((r) => r.id === regionId)) throw new Error(`unknown region ${regionId}`);
  const puffsPerMachine = opts.puffsPerMachine ?? PUFFS_PER_MACHINE;
  if (!Number.isInteger(puffsPerMachine) || puffsPerMachine < 1 || puffsPerMachine > 64) {
    throw new RangeError('createWeatherOverlay: puffsPerMachine must be an integer between 1 and 64');
  }
  const scale = opts.scale ?? 1;
  if (typeof scale !== 'number' || !Number.isFinite(scale) || scale <= 0) {
    throw new RangeError('createWeatherOverlay: scale must be a positive finite number');
  }
  let canvas = null;
  if (opts.canvas !== undefined && opts.canvas !== null) {
    const { width, height } = opts.canvas;
    if (!(typeof width === 'number' && Number.isFinite(width) && width > 0)
      || !(typeof height === 'number' && Number.isFinite(height) && height > 0)) {
      throw new TypeError('createWeatherOverlay: canvas needs positive finite width/height');
    }
    canvas = { width, height };
  }
  const altitude = opts.altitude ?? Math.min(rect.w, rect.h) * 0.18 * scale;
  if (typeof altitude !== 'number' || !Number.isFinite(altitude) || altitude < 0) {
    throw new RangeError('createWeatherOverlay: altitude must be a non-negative finite number');
  }
  const renderLoop = opts.renderLoop ?? null;
  if (renderLoop !== null && (typeof renderLoop !== 'object' || typeof renderLoop.invalidate !== 'function')) {
    throw new TypeError('createWeatherOverlay: renderLoop must have an invalidate() function');
  }
  const seedText = String(opts.seed ?? 0);

  // World transform: layout canvas coordinates -> ground XZ (y is up, as in pieces/units).
  const toWorldX = (cx) => ((canvas ? cx - canvas.width / 2 : cx) * scale);
  const toWorldZ = (cy) => ((canvas ? cy - canvas.height / 2 : cy) * scale);
  const rectW = rect.w * scale;
  const rectH = rect.h * scale;
  const rectCx = toWorldX(rect.x + rect.w / 2);
  const rectCz = toWorldZ(rect.y + rect.h / 2);

  /** Validate + clone a snapshot's machines for this region, before anything is mutated. */
  function recordsOf(snap) {
    if (!snap || typeof snap !== 'object') throw new TypeError('createWeatherOverlay: snapshot must be an object');
    if (snap.machines !== undefined && !Array.isArray(snap.machines)) {
      throw new TypeError('createWeatherOverlay: snapshot.machines must be an array');
    }
    const entries = (snap.machines ?? [])
      .map((m, i) => ({ m, i }))
      .filter(({ m }) => m?.region === regionId);
    const seen = new Set();
    for (const { m, i } of entries) {
      if (!m || typeof m !== 'object' || typeof m.id !== 'string' || m.id.length === 0) {
        throw new TypeError(`createWeatherOverlay: machines[${i}] needs a non-empty string id`);
      }
      if (seen.has(m.id)) throw new Error(`createWeatherOverlay: duplicate machine id ${JSON.stringify(m.id)}`);
      seen.add(m.id);
    }
    return entries.map(({ m }) => ({ ...m }));
  }

  let records = recordsOf(snapshot);
  const indexById = new Map(records.map((r, i) => [r.id, i]));
  let current = regionWeather({ ...snapshot, machines: records }, regionId);
  let destroyed = false;

  const group = new THREE.Group();
  let machineCapacity = 0;
  let mesh = null;
  let markerMesh = null;

  const tintGeometry = new THREE.PlaneGeometry(1, 1);
  tintGeometry.rotateX(-Math.PI / 2); // flat on the ground, as the units ring lies in XZ
  const tintMaterial = new THREE.MeshBasicMaterial({ color: HEAT_COLORS[NO_READING], transparent: true, opacity: 0.3, depthWrite: false });
  const tintMesh = new THREE.Mesh(tintGeometry, tintMaterial);
  tintMesh.position.set(rectCx, 0.01 * scale, rectCz);
  tintMesh.scale.set(rectW, 1, rectH);
  tintMesh.frustumCulled = false;
  tintMesh.renderOrder = 1;
  group.add(tintMesh);

  const _m = new THREE.Matrix4();
  const _p = new THREE.Vector3();
  const _q = new THREE.Quaternion();
  const _s = new THREE.Vector3();
  const _c = new THREE.Color();

  function makeMeshes(cap) {
    const puffs = new THREE.InstancedMesh(
      new THREE.SphereGeometry(1, 12, 9),
      new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.85, depthWrite: false }),
      cap * puffsPerMachine,
    );
    const ringGeometry = new THREE.TorusGeometry(1, 0.14, 8, 28);
    ringGeometry.rotateX(Math.PI / 2);
    const markers = new THREE.InstancedMesh(
      ringGeometry,
      new THREE.MeshBasicMaterial({ color: HEAT_COLORS[NO_READING] }),
      cap,
    );
    puffs.count = records.length * puffsPerMachine;
    markers.count = records.length;
    puffs.frustumCulled = false;
    markers.frustumCulled = false;
    puffs.renderOrder = 2;
    markers.renderOrder = 3;
    return [puffs, markers];
  }

  /** Grow instance capacity (doubling) under the same mesh objects, like pieces/units. */
  function ensureCapacity(neededMachines, copyMachines) {
    if (machineCapacity >= neededMachines) return;
    const newCapacity = Math.max(neededMachines, machineCapacity * 2, 1);
    const newPuffMatrix = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * puffsPerMachine * 16), 16);
    const newPuffColor = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * puffsPerMachine * 3).fill(1), 3);
    const newMarkerMatrix = new THREE.InstancedBufferAttribute(new Float32Array(newCapacity * 16), 16);
    if (copyMachines > 0) {
      const puffFloats = copyMachines * puffsPerMachine * 16;
      const colorFloats = copyMachines * puffsPerMachine * 3;
      newPuffMatrix.array.set(mesh.instanceMatrix.array.subarray(0, puffFloats));
      if (mesh.instanceColor) newPuffColor.array.set(mesh.instanceColor.array.subarray(0, colorFloats));
      newMarkerMatrix.array.set(markerMesh.instanceMatrix.array.subarray(0, copyMachines * 16));
    }
    mesh.instanceMatrix = newPuffMatrix;
    mesh.instanceColor = newPuffColor;
    markerMesh.instanceMatrix = newMarkerMatrix;
    machineCapacity = newCapacity;
  }

  function addRange(attr, start, count) {
    if (!attr.updateRanges.some((r) => r.start === start && r.count === count)) attr.addUpdateRange(start, count);
    attr.needsUpdate = true;
  }
  function pruneRanges(attr, liveFloats) {
    for (let i = attr.updateRanges.length - 1; i >= 0; i -= 1) {
      if (attr.updateRanges[i].start >= liveFloats) attr.updateRanges.splice(i, 1);
    }
  }

  /** Machine `index`'s cell inside the rect: a near-square grid, snapshot order, centre + size. */
  function cellOf(index, total) {
    const cols = Math.max(1, Math.ceil(Math.sqrt(total)));
    const rows = Math.max(1, Math.ceil(total / cols));
    const cellW = rectW / cols;
    const cellH = rectH / rows;
    const col = index % cols;
    const row = Math.floor(index / cols);
    return {
      cx: rectCx - rectW / 2 + cellW * (col + 0.5),
      cz: rectCz - rectH / 2 + cellH * (row + 0.5),
      cellW,
      cellH,
    };
  }

  /** Write every puff + marker of machine `i` from its current reading; optionally range them. */
  function writeMachine(i, register) {
    const reading = current.machines[i];
    const { cx, cz, cellW, cellH } = cellOf(i, records.length);
    const base = Math.min(cellW, cellH) * 0.16;
    const density = reading.cloud_density;
    const puffScale = base * (reading.no_reading ? 0.8 : 0.7 + 0.5 * (density ?? 0));
    // The ghost puff is always grey: it marks "no load reading", whatever heat the machine reports.
    _c.setHex(reading.no_reading ? HEAT_COLORS[NO_READING] : reading.tint);
    const visibleCount = reading.no_reading ? 1 : (puffsForDensity(density, puffsPerMachine) ?? 0);
    const subCols = Math.max(1, Math.ceil(Math.sqrt(puffsPerMachine)));
    const subRows = Math.max(1, Math.ceil(puffsPerMachine / subCols));
    for (let p = 0; p < puffsPerMachine; p += 1) {
      const inst = i * puffsPerMachine + p;
      const visible = p < visibleCount;
      let px = cx;
      let pz = cz;
      if (!reading.no_reading) {
        const sc = p % subCols;
        const sr = Math.floor(p / subCols);
        // Normalised subgrid positions spread over the middle 80% of the cell at any puff count,
        // so centres stay inside the cell (hence the rect) from 1 to 64 puffs per machine.
        px += ((sc + 0.5) / subCols - 0.5) * cellW * 0.8 + jitter01(seedText, reading.id, p, 'x') * cellW * 0.05;
        pz += ((sr + 0.5) / subRows - 0.5) * cellH * 0.8 + jitter01(seedText, reading.id, p, 'z') * cellH * 0.05;
      }
      const s = visible ? puffScale : 0;
      _p.set(px, altitude + (visible ? jitter01(seedText, reading.id, p, 'y') * altitude * 0.08 : 0), pz);
      _q.identity();
      _s.set(s, s * 0.55, s);
      _m.compose(_p, _q, _s);
      mesh.setMatrixAt(inst, _m);
      mesh.setColorAt(inst, _c);
    }
    const ringScale = reading.no_reading ? Math.min(cellW, cellH) * 0.24 : 0;
    _p.set(cx, altitude * 0.35, cz);
    _s.set(ringScale, ringScale, ringScale);
    _m.compose(_p, _q, _s);
    markerMesh.setMatrixAt(i, _m);
    if (register) {
      addRange(mesh.instanceMatrix, i * puffsPerMachine * 16, puffsPerMachine * 16);
      addRange(mesh.instanceColor, i * puffsPerMachine * 3, puffsPerMachine * 3);
      addRange(markerMesh.instanceMatrix, i * 16, 16);
    }
  }

  function applyTint() {
    tintMaterial.color.setHex(current.tint);
    tintMesh.visible = records.length > 0;
  }

  machineCapacity = records.length;
  [mesh, markerMesh] = makeMeshes(machineCapacity);
  group.add(mesh);
  group.add(markerMesh);
  records.forEach((_, i) => writeMachine(i, false));
  applyTint();

  /**
   * Move the overlay to a new snapshot: recompute readings; on the same id sequence rewrite only
   * machines whose visual signature (load, heat, puff count, tint, no-reading) changed — a
   * provenance-only refresh (new source age, same telemetry) updates `weather()` but rewrites and
   * schedules nothing. When the id sequence changes (append, remove, reorder) every live instance
   * is rewritten, since cells depend on count and order. Returns the rewritten machine ids (added
   * and removed included). A refused snapshot (non-array machines, duplicate/missing id) mutates
   * nothing. Invalidates the render loop once when anything was rewritten.
   */
  function update(nextSnapshot) {
    if (destroyed) throw new Error('createWeatherOverlay: destroyed');
    const nextRecords = recordsOf(nextSnapshot); // validates before any mutation
    const nextWeather = regionWeather({ ...nextSnapshot, machines: nextRecords }, regionId);
    const oldById = new Map(current.machines.map((r) => [r.id, r]));
    const changed = [];
    const sameSequence = nextRecords.length === records.length
      && nextRecords.every((r, i) => r.id === records[i].id);
    if (sameSequence) {
      current = nextWeather;
      records = nextRecords;
      indexById.clear();
      records.forEach((r, i) => indexById.set(r.id, i));
      nextWeather.machines.forEach((reading, i) => {
        if (signature(reading) !== signature(oldById.get(reading.id))) {
          writeMachine(i, true);
          changed.push(reading.id);
        }
      });
    } else {
      const removed = records.filter((r) => !nextRecords.some((n) => n.id === r.id)).map((r) => r.id);
      const added = nextRecords.filter((n) => !indexById.has(n.id)).map((n) => n.id);
      ensureCapacity(nextRecords.length, records.length);
      records = nextRecords;
      current = nextWeather;
      indexById.clear();
      records.forEach((r, i) => indexById.set(r.id, i));
      mesh.count = records.length * puffsPerMachine;
      markerMesh.count = records.length;
      pruneRanges(mesh.instanceMatrix, records.length * puffsPerMachine * 16);
      if (mesh.instanceColor) pruneRanges(mesh.instanceColor, records.length * puffsPerMachine * 3);
      pruneRanges(markerMesh.instanceMatrix, records.length * 16);
      records.forEach((_, i) => writeMachine(i, true));
      // A sequence change moves instances (cells depend on the machine count and order), so every
      // live machine was rewritten — including a pure reorder whose values did not change.
      for (const reading of nextWeather.machines) changed.push(reading.id);
      changed.push(...removed.filter((id) => !changed.includes(id)));
      void added;
    }
    applyTint();
    if (changed.length > 0 && renderLoop) renderLoop.invalidate();
    return changed;
  }

  /** A copy of the current region weather (see regionWeather). */
  function weather() {
    return {
      ...current,
      machines: current.machines.map((m) => ({ ...m, missing: [...m.missing] })),
      no_reading_machines: [...current.no_reading_machines],
    };
  }

  /** Current machine readings, fresh copies. */
  function readings() { return weather().machines; }

  /** A copy of the stored machine record for `id`, or undefined when not in this region. */
  function machine(id) {
    const i = indexById.get(id);
    return i === undefined ? undefined : { ...records[i] };
  }

  /** Live machine ids in instance order (a copy). */
  function ids() { return records.map((r) => r.id); }

  /** The machine id owning puff instance `instanceId`, or null outside the live puffs. */
  function idAt(instanceId) {
    if (!Number.isInteger(instanceId) || instanceId < 0 || instanceId >= records.length * puffsPerMachine) return null;
    return records[Math.floor(instanceId / puffsPerMachine)].id;
  }

  /** The live machine index of `id`, or -1. */
  function indexOfId(id) {
    const i = indexById.get(id);
    return i === undefined ? -1 : i;
  }

  /** Dispose every owned geometry/material/mesh exactly once; later calls are no-ops. */
  function destroy() {
    if (destroyed) return;
    destroyed = true;
    // Each dispose is isolated: one throwing resource must not strand the rest (the pieces/rest
    // unsubscribe pattern). The flag is already set, so destroy stays idempotent either way.
    const tryDispose = (resource) => {
      if (!resource || typeof resource.dispose !== 'function') return;
      try { resource.dispose(); } catch { /* keep disposing the rest */ }
    };
    for (const m of [mesh, markerMesh]) tryDispose(m);
    for (const resource of [mesh?.geometry, mesh?.material, markerMesh?.geometry, markerMesh?.material, tintGeometry, tintMaterial]) {
      tryDispose(resource);
    }
    group.clear?.();
  }

  return {
    group,
    get mesh() { return mesh; },
    get tintMesh() { return tintMesh; },
    get markerMesh() { return markerMesh; },
    get machineCount() { return records.length; },
    get capacity() { return machineCapacity; },
    update,
    weather,
    readings,
    machine,
    ids,
    idAt,
    indexOfId,
    destroy,
  };
}
