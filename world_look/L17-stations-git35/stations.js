// L17 The Stations — one station per machine with three glowing gauge columns
// (CPU, GPU, RAM) and a status beacon. Standalone three.js r186 module:
//   addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }
// update() returns true only while the gauges/beacons are still settling, so
// the host app can rest at 0 frames. No global state, no network, no hub data.
import * as THREE from 'three';

const DEG = Math.PI / 180;
// Diameter at opts.scale = 1 is 0.10 planet radii (inside the 0.05-0.12 band);
// the local pad has unit radius, so group scale is half the target diameter.
const BASE_FOOTPRINT = 0.05;

// Local pad/station dimensions (local units; the group is scaled by footprint).
const PAD_TOP = 0.13;
const ST_BASE_H = 0.09;
const COL_BOTTOM = ST_BASE_H;
const COL_H = 0.44;
const PYLON_BOTTOM = ST_BASE_H;
const PYLON_H = 0.58;
const BEACON_Y = 0.70;
const PYLON_Z = -0.075;
const COL_X = [-0.095, 0, 0.095];
const COL_Z = 0;
const TICK_FRACTIONS = [0.25, 0.5, 0.75];

const METRIC_HEX = [0xff9a3c, 0x3fc8ff, 0x7df08a]; // CPU, GPU, RAM
const METRIC_CSS = ['#ffb15c', '#62d6ff', '#96f7a2'];
const DOWN_HEX = 0x1c222a;
const OK_BEACON_HEX = 0xa6ffdc;
const DOWN_BEACON_HEX = 0xff2a22;
const BASE_OK_HEX = 0x3a4553;
const BASE_DOWN_HEX = 0x24282d;
const RING_OK_HEX = 0xffb055;
const RING_DOWN_HEX = 0x8a2118;
const PYLON_OK_HEX = 0x556170;
const PYLON_DOWN_HEX = 0x2e3238;
const GLASS_OK_HEX = 0xcfeaff;
const GLASS_DOWN_HEX = 0x3a4048;

const CELL_W = 512;
const CELL_H = 160;
const PLATE_W = 0.30;
const PLATE_H = 0.094;

function clamp01(v) {
  const n = Number(v);
  if (!Number.isFinite(n)) return 0;
  return Math.max(0, Math.min(1, n));
}

// Deterministic ring layout: one station per machine, facing outward. A single
// front station sits at +Z so a three-quarter camera sees its console.
function layoutStations(n) {
  if (n <= 0) return [];
  if (n === 1) return [{ x: 0, z: 0, yaw: 0, s: 1 }];
  const rings = [];
  if (n <= 6) {
    rings.push({ radius: n <= 2 ? 0.30 : 0.47, count: n, start: 0 });
  } else if (n <= 9) {
    rings.push({ radius: 0.60, count: n, start: 0 });
  } else if (n <= 16) {
    const outer = n - 4;
    rings.push({ radius: 0.33, count: 4, start: 0 });
    rings.push({ radius: 0.68, count: outer, start: Math.PI / outer });
  } else {
    const outer = n - 4;
    rings.push({ radius: 0.31, count: 4, start: 0 });
    rings.push({ radius: 0.68, count: outer, start: Math.PI / outer });
  }
  const scale = n <= 6 ? 1 : (n <= 9 ? 0.94 : (n <= 16 ? 0.78 : Math.max(0.42, 0.78 * Math.sqrt(16 / n))));
  const out = [];
  for (const ring of rings) {
    for (let i = 0; i < ring.count; i++) {
      const a = ring.start + (i / ring.count) * Math.PI * 2;
      out.push({
        x: Math.sin(a) * ring.radius,
        z: Math.cos(a) * ring.radius,
        yaw: a,
        s: scale,
      });
    }
  }
  return out;
}

function latLonToNormal(latDeg, lonDeg) {
  const lat = (Number.isFinite(Number(latDeg)) ? Number(latDeg) : 0) * DEG;
  const lon = (Number.isFinite(Number(lonDeg)) ? Number(lonDeg) : 0) * DEG;
  return new THREE.Vector3(
    Math.cos(lat) * Math.cos(lon),
    Math.sin(lat),
    Math.cos(lat) * Math.sin(lon),
  ).normalize();
}

function roundedRect(ctx, x, y, w, h, r) {
  const rr = Math.min(r, w / 2, h / 2);
  ctx.beginPath();
  ctx.moveTo(x + rr, y);
  ctx.lineTo(x + w - rr, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + rr);
  ctx.lineTo(x + w, y + h - rr);
  ctx.quadraticCurveTo(x + w, y + h, x + w - rr, y + h);
  ctx.lineTo(x + rr, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - rr);
  ctx.lineTo(x, y + rr);
  ctx.quadraticCurveTo(x, y, x + rr, y);
  ctx.closePath();
}

export function addPiece(scene, camera, opts = {}) {
  const lat = opts && opts.lat !== undefined ? opts.lat : 0;
  const lon = opts && opts.lon !== undefined ? opts.lon : 0;
  const scaleOpt = opts && Number.isFinite(Number(opts.scale)) ? Number(opts.scale) : 1;
  const scale = BASE_FOOTPRINT * Math.max(0.001, scaleOpt);

  const group = new THREE.Group();
  group.name = 'L17-stations';
  const normal = latLonToNormal(lat, lon);
  group.position.copy(normal).multiplyScalar(1.0);
  const up = new THREE.Vector3(0, 1, 0);
  if (Math.abs(normal.dot(up)) > 0.999) {
    up.set(1, 0, 0);
  }
  group.quaternion.setFromUnitVectors(up, normal);
  group.scale.setScalar(scale);
  if (scene && typeof scene.add === 'function') scene.add(group);

  const geometries = new Set();
  const materials = new Set();
  const keepGeo = (g) => { geometries.add(g); return g; };
  const keepMat = (m) => { materials.add(m); return m; };

  // --- shared geometry (built once, disposed with the piece) ---------------
  const geos = {
    padFoot: keepGeo(new THREE.CylinderGeometry(0.78, 0.60, 0.10, 8)),
    padBase: keepGeo(new THREE.CylinderGeometry(0.98, 1.0, 0.07, 8)),
    padDeck: keepGeo(new THREE.CylinderGeometry(0.90, 0.96, 0.06, 8)),
    padRing: keepGeo(new THREE.RingGeometry(0.80, 0.86, 8, 1).rotateX(-Math.PI / 2)),
    padBand: keepGeo(new THREE.TorusGeometry(0.955, 0.022, 4, 8).rotateX(Math.PI / 2)),
    stationBase: keepGeo(new THREE.CylinderGeometry(0.17, 0.20, ST_BASE_H, 8)),
    stationRing: keepGeo(new THREE.TorusGeometry(0.205, 0.012, 4, 8).rotateX(Math.PI / 2)),
    pylon: keepGeo(new THREE.CylinderGeometry(0.010, 0.026, 1, 6)),
    beacon: keepGeo(new THREE.SphereGeometry(0.042, 10, 8)),
    beaconHalo: keepGeo(new THREE.SphereGeometry(0.095, 10, 8)),
    glass: keepGeo(new THREE.CylinderGeometry(0.038, 0.038, 1, 10, 1, true)),
    fill: keepGeo(new THREE.CylinderGeometry(0.027, 0.027, 1, 8)),
    halo: keepGeo(new THREE.CylinderGeometry(0.055, 0.055, 1, 8)),
    bead: keepGeo(new THREE.SphereGeometry(0.036, 8, 6)),
    tick: keepGeo(new THREE.TorusGeometry(0.041, 0.004, 3, 10).rotateX(Math.PI / 2)),
  };

  // --- shared materials ----------------------------------------------------
  const mats = {
    padMetal: keepMat(new THREE.MeshStandardMaterial({ color: 0x252b35, metalness: 0.8, roughness: 0.38 })),
    deckMetal: keepMat(new THREE.MeshStandardMaterial({ color: 0x303845, metalness: 0.75, roughness: 0.32 })),
    brass: keepMat(new THREE.MeshStandardMaterial({ color: 0x9a743a, metalness: 0.9, roughness: 0.25 })),
    padGlow: keepMat(new THREE.MeshBasicMaterial({ color: 0xffc36b, toneMapped: false })),
    stationBase: keepMat(new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 0.75, roughness: 0.35 })),
    stationRing: keepMat(new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false })),
    pylon: keepMat(new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 0.85, roughness: 0.30 })),
    tick: keepMat(new THREE.MeshStandardMaterial({ color: 0x1a1f26, metalness: 0.7, roughness: 0.4 })),
    glass: keepMat(new THREE.MeshStandardMaterial({
      color: 0xffffff, transparent: true, opacity: 0.17, roughness: 0.05,
      metalness: 0.2, depthWrite: false, side: THREE.DoubleSide,
    })),
    fill: keepMat(new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false })),
    halo: keepMat(new THREE.MeshBasicMaterial({
      color: 0xffffff, transparent: true, opacity: 0.20,
      blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false,
    })),
    bead: keepMat(new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false })),
    beacon: keepMat(new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false })),
    beaconHalo: keepMat(new THREE.MeshBasicMaterial({
      color: 0xffffff, transparent: true, opacity: 0.32,
      blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false,
    })),
  };

  // --- fixed pad (one draw call per part) ----------------------------------
  const padParts = [
    [geos.padFoot, mats.padMetal, 0, -0.03, 0],
    [geos.padBase, mats.padMetal, 0, 0.035, 0],
    [geos.padDeck, mats.deckMetal, 0, 0.10, 0],
    [geos.padRing, mats.padGlow, 0, PAD_TOP + 0.003, 0],
    [geos.padBand, mats.brass, 0, 0.10, 0],
  ];
  for (const [geo, mat, x, y, z] of padParts) {
    const mesh = new THREE.Mesh(geo, mat);
    mesh.position.set(x, y, z);
    mesh.frustumCulled = false;
    group.add(mesh);
  }

  // --- per-machine layer (rebuilt only when the machine count changes) -----
  const stationLayer = new THREE.Group();
  stationLayer.name = 'stations';
  group.add(stationLayer);
  let meshes = {};
  let nameMesh = null;
  let nameMat = null;
  let nameGeo = null;
  let atlasCanvas = null;
  let atlasCtx = null;
  let atlasTexture = null;
  let atlasCols = 1;
  let atlasRows = 1;

  let targets = [];
  let current = [];
  let okFlags = [];
  let names = [];
  let layout = [];
  let stationMats = [];
  let pulse = 1;
  let animClock = 0;
  let disposed = false;

  // scratch objects kept inside this piece instance (no shared global state)
  const _pos = new THREE.Vector3();
  const _quat = new THREE.Quaternion();
  const _scale = new THREE.Vector3();
  const _euler = new THREE.Euler();
  const _local = new THREE.Matrix4();
  const _world = new THREE.Matrix4();
  const _color = new THREE.Color();
  const _metric = METRIC_HEX.map((h) => new THREE.Color(h));
  const _down = new THREE.Color(DOWN_HEX);
  const _okBeacon = new THREE.Color(OK_BEACON_HEX);
  const _downBeacon = new THREE.Color(DOWN_BEACON_HEX);
  const _baseOk = new THREE.Color(BASE_OK_HEX);
  const _baseDown = new THREE.Color(BASE_DOWN_HEX);
  const _ringOk = new THREE.Color(RING_OK_HEX);
  const _ringDown = new THREE.Color(RING_DOWN_HEX);
  const _pylonOk = new THREE.Color(PYLON_OK_HEX);
  const _pylonDown = new THREE.Color(PYLON_DOWN_HEX);
  const _glassOk = new THREE.Color(GLASS_OK_HEX);
  const _glassDown = new THREE.Color(GLASS_DOWN_HEX);

  function localMatrix(px, py, pz, sx, sy, sz, rx = 0, ry = 0, rz = 0) {
    _pos.set(px, py, pz);
    _scale.set(sx, sy, sz);
    _euler.set(rx, ry, rz);
    _quat.setFromEuler(_euler);
    return _local.compose(_pos, _quat, _scale);
  }

  function clearStationLayer() {
    for (const child of stationLayer.children.slice()) {
      stationLayer.remove(child);
      if (child.isInstancedMesh && typeof child.dispose === 'function') child.dispose();
    }
    meshes = {};
    if (nameMesh) {
      group.remove(nameMesh);
      nameMesh = null;
    }
    if (nameMat) {
      nameMat.dispose();
      nameMat = null;
    }
    if (nameGeo) {
      nameGeo.dispose();
      nameGeo = null;
    }
    if (atlasTexture) {
      atlasTexture.dispose();
      atlasTexture = null;
    }
    atlasCanvas = null;
    atlasCtx = null;
  }

  function makeInstanced(geo, mat, count, dynamic = false) {
    if (count <= 0) return null;
    const mesh = new THREE.InstancedMesh(geo, mat, count);
    mesh.frustumCulled = false;
    mesh.matrixAutoUpdate = false;
    if (dynamic) mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    stationLayer.add(mesh);
    return mesh;
  }

  function buildStationMeshes(n) {
    meshes = {
      base: makeInstanced(geos.stationBase, mats.stationBase, n),
      ring: makeInstanced(geos.stationRing, mats.stationRing, n),
      pylon: makeInstanced(geos.pylon, mats.pylon, n),
      beacon: makeInstanced(geos.beacon, mats.beacon, n, true),
      beaconHalo: makeInstanced(geos.beaconHalo, mats.beaconHalo, n, true),
      glass: makeInstanced(geos.glass, mats.glass, n * 3),
      fill: makeInstanced(geos.fill, mats.fill, n * 3, true),
      halo: makeInstanced(geos.halo, mats.halo, n * 3, true),
      bead: makeInstanced(geos.bead, mats.bead, n * 3, true),
      ticks: makeInstanced(geos.tick, mats.tick, n * 9),
    };
    if (n <= 0) return;
    // Nameplate atlas: two cells per row, one cell per station.
    atlasCols = n <= 2 ? 1 : 2;
    atlasRows = Math.max(1, Math.ceil(n / atlasCols));
    atlasCanvas = document.createElement('canvas');
    atlasCanvas.width = atlasCols * CELL_W;
    atlasCanvas.height = atlasRows * CELL_H;
    atlasCtx = atlasCanvas.getContext('2d');
    atlasTexture = new THREE.CanvasTexture(atlasCanvas);
    atlasTexture.colorSpace = THREE.SRGBColorSpace;
    atlasTexture.anisotropy = 4;
    atlasTexture.minFilter = THREE.LinearMipmapLinearFilter;
    atlasTexture.magFilter = THREE.LinearFilter;
    nameMat = new THREE.MeshBasicMaterial({
      map: atlasTexture, transparent: true, depthWrite: false, toneMapped: false,
    });
    nameGeo = new THREE.BufferGeometry();
    nameMesh = new THREE.Mesh(nameGeo, nameMat);
    nameMesh.frustumCulled = false;
    nameMesh.renderOrder = 3;
    group.add(nameMesh);
  }

  function drawAtlas() {
    if (!atlasCtx || !atlasCanvas) return;
    const ctx = atlasCtx;
    ctx.clearRect(0, 0, atlasCanvas.width, atlasCanvas.height);
    ctx.textBaseline = 'alphabetic';
    for (let i = 0; i < targets.length; i++) {
      const col = i % atlasCols;
      const row = Math.floor(i / atlasCols);
      const x = col * CELL_W;
      const y = row * CELL_H;
      const ok = okFlags[i];
      const status = ok ? '#7dffb0' : '#ff4a42';
      roundedRect(ctx, x + 8, y + 8, CELL_W - 16, CELL_H - 16, 18);
      ctx.fillStyle = 'rgba(8,14,22,0.90)';
      ctx.fill();
      ctx.lineWidth = 4;
      ctx.strokeStyle = ok ? 'rgba(255,193,107,0.85)' : 'rgba(255,74,66,0.95)';
      ctx.stroke();
      // status accent bar
      ctx.fillStyle = status;
      roundedRect(ctx, x + 18, y + 26, 8, CELL_H - 52, 4);
      ctx.fill();
      // name
      ctx.fillStyle = '#fff0d2';
      ctx.font = 'bold 46px system-ui, sans-serif';
      ctx.fillText(names[i], x + 42, y + 62, CELL_W - 170);
      // status tag
      ctx.font = '700 22px system-ui, sans-serif';
      ctx.fillStyle = status;
      ctx.textAlign = 'right';
      ctx.fillText(ok ? 'ONLINE' : 'OFFLINE', x + CELL_W - 28, y + 54);
      ctx.textAlign = 'left';
      // metric readout (values from the data, shown as percent)
      const vals = targets[i].map((v) => `${Math.round(clamp01(v) * 100)}%`);
      const labels = ['CPU', 'GPU', 'RAM'];
      let tx = x + 42;
      ctx.font = '600 32px system-ui, sans-serif';
      for (let m = 0; m < 3; m++) {
        ctx.fillStyle = ok ? METRIC_CSS[m] : 'rgba(150,160,172,0.75)';
        const label = `${labels[m]} `;
        ctx.fillText(label, tx, y + 116);
        tx += ctx.measureText(label).width;
        ctx.fillStyle = ok ? '#e8f1fa' : 'rgba(160,168,178,0.75)';
        ctx.fillText(vals[m], tx, y + 116);
        tx += ctx.measureText(vals[m]).width + 22;
      }
      ctx.textAlign = 'left';
    }
    if (atlasTexture) atlasTexture.needsUpdate = true;
  }

  function rebuildNameGeometry() {
    if (!nameGeo || targets.length === 0) return;
    const positions = [];
    const uvs = [];
    const indices = [];
    for (let i = 0; i < targets.length; i++) {
      const st = layout[i];
      _pos.set(st.x, PAD_TOP, st.z);
      _euler.set(0, st.yaw, 0);
      _quat.setFromEuler(_euler);
      _scale.set(st.s, st.s, st.s);
      const stationMat = new THREE.Matrix4().compose(_pos, _quat, _scale);
      _pos.set(0, 0.225, 0.155);
      _euler.set(-0.5, 0, 0);
      _quat.setFromEuler(_euler);
      _scale.set(1, 1, 1);
      const plateMat = new THREE.Matrix4().compose(_pos, _quat, _scale);
      const m = new THREE.Matrix4().multiplyMatrices(stationMat, plateMat);
      const col = i % atlasCols;
      const row = Math.floor(i / atlasCols);
      const u0 = col / atlasCols;
      const u1 = (col + 1) / atlasCols;
      const vTop = 1 - row / atlasRows;
      const vBottom = 1 - (row + 1) / atlasRows;
      const hw = PLATE_W / 2;
      const hh = PLATE_H / 2;
      const corners = [
        [-hw, -hh, 0, u0, vBottom],
        [hw, -hh, 0, u1, vBottom],
        [hw, hh, 0, u1, vTop],
        [-hw, hh, 0, u0, vTop],
      ];
      const base = positions.length / 3;
      for (const [cx, cy, cz, u, v] of corners) {
        _pos.set(cx, cy, cz).applyMatrix4(m);
        positions.push(_pos.x, _pos.y, _pos.z);
        uvs.push(u, v);
      }
      indices.push(base, base + 1, base + 2, base, base + 2, base + 3);
    }
    nameGeo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    nameGeo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
    nameGeo.setIndex(indices);
    nameGeo.computeVertexNormals();
    nameGeo.computeBoundingSphere();
  }

  function setMatrixWorld(mesh, index, stationMat, px, py, pz, sx, sy, sz, rx = 0, ry = 0, rz = 0) {
    localMatrix(px, py, pz, sx, sy, sz, rx, ry, rz);
    _world.multiplyMatrices(stationMat, _local);
    mesh.setMatrixAt(index, _world);
  }

  function updateStaticInstances() {
    const n = targets.length;
    stationMats = new Array(n);
    for (let i = 0; i < n; i++) {
      const st = layout[i];
      _pos.set(st.x, PAD_TOP, st.z);
      _euler.set(0, st.yaw, 0);
      _quat.setFromEuler(_euler);
      _scale.set(st.s, st.s, st.s);
      stationMats[i] = new THREE.Matrix4().compose(_pos, _quat, _scale);
    }
    if (n === 0) return;
    for (let i = 0; i < n; i++) {
      const sm = stationMats[i];
      const ok = okFlags[i];
      if (meshes.base) {
        setMatrixWorld(meshes.base, i, sm, 0, ST_BASE_H / 2, 0, 1, 1, 1);
        meshes.base.setColorAt(i, ok ? _baseOk : _baseDown);
      }
      if (meshes.ring) {
        setMatrixWorld(meshes.ring, i, sm, 0, 0.008, 0, 1, 1, 1);
        meshes.ring.setColorAt(i, ok ? _ringOk : _ringDown);
      }
      if (meshes.pylon) {
        setMatrixWorld(meshes.pylon, i, sm, 0, PYLON_BOTTOM + PYLON_H / 2, PYLON_Z, 1, PYLON_H, 1);
        meshes.pylon.setColorAt(i, ok ? _pylonOk : _pylonDown);
      }
      for (let m = 0; m < 3; m++) {
        const ci = i * 3 + m;
        if (meshes.glass) {
          setMatrixWorld(meshes.glass, ci, sm, COL_X[m], COL_BOTTOM + COL_H / 2, COL_Z, 1, COL_H, 1);
          meshes.glass.setColorAt(ci, ok ? _glassOk : _glassDown);
        }
        if (meshes.ticks) {
          for (let t = 0; t < TICK_FRACTIONS.length; t++) {
            const ti = ci * TICK_FRACTIONS.length + t;
            setMatrixWorld(meshes.ticks, ti, sm, COL_X[m], COL_BOTTOM + COL_H * TICK_FRACTIONS[t], COL_Z, 1, 1, 1);
          }
        }
      }
    }
    for (const key of ['base', 'ring', 'pylon', 'glass', 'ticks']) {
      const mesh = meshes[key];
      if (!mesh) continue;
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    }
  }

  function updateDynamicVisuals(pulseNow) {
    const n = targets.length;
    if (n === 0) return;
    for (let i = 0; i < n; i++) {
      const sm = stationMats[i];
      const ok = okFlags[i];
      for (let m = 0; m < 3; m++) {
        const ci = i * 3 + m;
        const level = clamp01(current[i][m]);
        const h = Math.max(0.001, COL_H * level);
        const shimmer = ok ? (0.55 + 0.45 * Math.sin(animClock * 14 + i * 1.7 + m * 2.1)) : 0;
        const brightness = ok ? 0.95 + 0.28 * pulseNow * shimmer : 1;
        _color.copy(ok ? _metric[m] : _down).multiplyScalar(brightness);
        if (meshes.fill) {
          setMatrixWorld(meshes.fill, ci, sm, COL_X[m], COL_BOTTOM + h / 2, COL_Z, 1, h, 1);
          meshes.fill.setColorAt(ci, _color);
        }
        if (meshes.halo) {
          if (ok) {
            setMatrixWorld(meshes.halo, ci, sm, COL_X[m], COL_BOTTOM + h / 2, COL_Z, 1, h, 1);
            _color.copy(_metric[m]).multiplyScalar(0.55 + 0.3 * pulseNow * shimmer);
          } else {
            setMatrixWorld(meshes.halo, ci, sm, COL_X[m], COL_BOTTOM + 0.001, COL_Z, 0.0001, 0.0001, 0.0001);
            _color.setRGB(0, 0, 0);
          }
          meshes.halo.setColorAt(ci, _color);
        }
        if (meshes.bead) {
          const beadScale = ok ? 0.88 + 0.14 * pulseNow * shimmer : 0.62;
          setMatrixWorld(meshes.bead, ci, sm, COL_X[m], COL_BOTTOM + h + 0.010, COL_Z, beadScale, beadScale, beadScale);
          _color.copy(ok ? _metric[m] : _down).multiplyScalar(ok ? 1.05 + 0.2 * pulseNow : 1);
          meshes.bead.setColorAt(ci, _color);
        }
      }
      const wave = 0.5 + 0.5 * Math.sin(animClock * 10 + i * 0.9);
      if (meshes.beacon) {
        const bs = ok ? 0.82 + 0.12 * pulseNow * wave : 1.25 + 0.45 * pulseNow * wave;
        setMatrixWorld(meshes.beacon, i, sm, 0, BEACON_Y, PYLON_Z, bs, bs, bs);
        _color.copy(ok ? _okBeacon : _downBeacon).multiplyScalar(ok ? 1 : 1 + 0.18 * pulseNow * wave);
        meshes.beacon.setColorAt(i, _color);
      }
      if (meshes.beaconHalo) {
        const hs = ok ? 0.82 + 0.22 * pulseNow * wave : 1.1 + 0.65 * pulseNow * wave;
        setMatrixWorld(meshes.beaconHalo, i, sm, 0, BEACON_Y, PYLON_Z, hs, hs, hs);
        _color.copy(ok ? _okBeacon : _downBeacon).multiplyScalar(ok ? 0.50 : 0.80);
        meshes.beaconHalo.setColorAt(i, _color);
      }
    }
    for (const key of ['beacon', 'beaconHalo', 'fill', 'halo', 'bead']) {
      const mesh = meshes[key];
      if (!mesh) continue;
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    }
  }

  function setData(data) {
    if (disposed) return;
    const list = Array.isArray(data) ? data : [];
    const n = list.length;
    const countChanged = n !== targets.length;
    const nextTargets = [];
    const nextOk = [];
    const nextNames = [];
    for (let i = 0; i < n; i++) {
      const row = list[i] || {};
      nextTargets.push([clamp01(row.cpu), clamp01(row.gpu), clamp01(row.ram)]);
      nextOk.push(row.ok !== false);
      const rawName = typeof row.name === 'string' && row.name.trim() ? row.name.trim() : `machine-${i + 1}`;
      nextNames.push(rawName.slice(0, 24));
    }
    targets = nextTargets;
    okFlags = nextOk;
    names = nextNames;
    layout = layoutStations(n);
    if (countChanged) {
      current = targets.map(() => [0, 0, 0]);
      clearStationLayer();
      buildStationMeshes(n);
    } else if (current.length !== n) {
      current = targets.map(() => [0, 0, 0]);
    }
    updateStaticInstances();
    rebuildNameGeometry();
    drawAtlas();
    pulse = 1;
    animClock = 0;
    updateDynamicVisuals(pulse);
  }

  function update(dt) {
    if (disposed || targets.length === 0) return false;
    const step = Number.isFinite(Number(dt)) ? Math.min(Math.max(Number(dt), 0), 0.1) : 0.016;
    const wasPulsing = pulse > 0;
    if (wasPulsing) {
      animClock += step;
      pulse = Math.max(0, 1 - animClock / 2.4);
    }
    let levelsChanged = false;
    const k = 1 - Math.exp(-step * 7.5);
    for (let i = 0; i < targets.length; i++) {
      for (let m = 0; m < 3; m++) {
        const target = targets[i][m];
        const cur = current[i][m];
        const diff = target - cur;
        if (Math.abs(diff) > 0.0015) {
          let next = cur + diff * k;
          if (Math.abs(target - next) < 0.0015) next = target;
          current[i][m] = next;
          levelsChanged = true;
        }
      }
    }
    if (levelsChanged || wasPulsing) {
      updateDynamicVisuals(pulse);
      return true;
    }
    return false;
  }

  function dispose() {
    if (disposed) return;
    disposed = true;
    clearStationLayer();
    for (const mesh of stationLayer.children.slice()) stationLayer.remove(mesh);
    if (group.parent) group.parent.remove(group);
    for (const g of geometries) g.dispose();
    for (const m of materials) m.dispose();
    geometries.clear();
    materials.clear();
  }

  return { setData, update, dispose };
}
