// Minimap view: a second, top-down orthographic render of the caller's scene
// into the caller's small minimap canvas/renderer, drawn only on change.
//
// The three.js module is injected (the units piece's pattern) and the scene
// and renderer are passed in by the host: this piece owns no WebGL context of
// its own and never copies scene geometry. `renderer.render(scene, camera)`
// runs against the identical scene object the main view draws, through this
// piece's own OrthographicCamera. The camera-frame rectangle lives in a
// separate annotation scene rendered second into the same pass (with
// autoClear held off so it does not erase the scene pass) — the shared scene
// is never mutated, so the main view can never show the rectangle.
//
// Drawing is driven by the pure change tracker (minimap.mjs): a scene-version
// change, a camera-frame change, a resize or an explicit invalidate() marks
// dirty, and flush() renders at most once per dirty period — nothing at rest.
// A host may bind a rest-loop (`loop` option, duck-typed {invalidate}) whose
// render callback calls flush(); every dirty-raising call then also
// invalidates that loop, and the loop's own coalescing means any number of
// changes before its frame draw exactly once.
import {
  makeProjection,
  focusFromClick,
  sameFrame,
  createChangeTracker,
} from './minimap.mjs';

const isFn = (v) => typeof v === 'function';

function finiteNumber(value, name) {
  if (typeof value !== 'number' || !Number.isFinite(value)) {
    throw new TypeError(`${name} must be a finite number`);
  }
  return value;
}

/**
 * Create the minimap view.
 *
 * @param {object} THREE the three module (only the pinned 0.186.1 surface used:
 *   OrthographicCamera, Scene, BufferGeometry, BufferAttribute, LineLoop,
 *   LineBasicMaterial), injected like the units piece so tests run headless.
 * @param {object} opts
 * @param {object} opts.scene the host's scene — rendered as-is, never cloned.
 * @param {object} opts.renderer the host's minimap renderer (its own small
 *   canvas, sized by the host to `size`); only `render(scene, camera)` and
 *   the `autoClear` flag are used.
 * @param {object} opts.bounds world bounds {minX, maxX, minZ, maxZ} (see boundsOf).
 * @param {{width:number, height:number}} opts.size minimap canvas size in pixels.
 * @param {number} [opts.padding=0] pixel inset of the usable area (see makeProjection).
 * @param {number} [opts.frameLift] height of the frame rectangle above the
 *   ground plane; defaults to max(0.5, 1% of the larger world span).
 * @param {(target:{x:number,z:number})=>void} [opts.onFocus] called with the
 *   clamped focus target for every accepted click (see focusAt/bindClick).
 * @param {{invalidate:Function}} [opts.loop] an optional rest render loop:
 *   dirty-raising calls also call loop.invalidate(); the loop's render
 *   callback is expected to call view.flush().
 */
export function createMinimapView(THREE, opts = {}) {
  if (!THREE || typeof THREE !== 'object') throw new TypeError('createMinimapView: THREE module is required');
  for (const key of ['OrthographicCamera', 'Scene', 'BufferGeometry', 'BufferAttribute', 'LineLoop', 'LineBasicMaterial']) {
    if (!isFn(THREE[key])) throw new TypeError(`createMinimapView: THREE.${key} must be a constructor`);
  }
  const { scene, renderer } = opts;
  if (!scene || typeof scene !== 'object') throw new TypeError('createMinimapView: scene is required');
  if (!renderer || typeof renderer !== 'object' || !isFn(renderer.render)) {
    throw new TypeError('createMinimapView: renderer.render must be a function');
  }
  if (opts.onFocus !== undefined && !isFn(opts.onFocus)) throw new TypeError('createMinimapView: onFocus must be a function');
  if (opts.loop !== undefined && (!opts.loop || typeof opts.loop !== 'object' || !isFn(opts.loop.invalidate))) {
    throw new TypeError('createMinimapView: loop.invalidate must be a function');
  }
  const loop = opts.loop ?? null;
  const onFocus = opts.onFocus ?? null;

  const padding = opts.padding ?? 0;
  let projection = makeProjection(opts.bounds, opts.size, { padding });
  const bounds = projection.bounds;

  const span = Math.max(bounds.maxX - bounds.minX, bounds.maxZ - bounds.minZ, 1);
  const frameLift = opts.frameLift === undefined
    ? Math.max(0.5, span * 0.01)
    : finiteNumber(opts.frameLift, 'frameLift');
  if (frameLift < 0) throw new RangeError('frameLift must be >= 0');

  // The orthographic camera is derived from the pure projection's scale, so
  // its frustum shows exactly the world extent the pixel math assumes
  // (letterbox included): a world point projects to the same pixel in the
  // render and in worldToMinimap — a test pins this against real three.
  const cx = (bounds.minX + bounds.maxX) / 2;
  const cz = (bounds.minZ + bounds.maxZ) / 2;
  const distance = span + 10;
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, distance + span * 2 + 100);
  // Straight-down view: the default up (0,1,0) is parallel to the view
  // direction, so up is -Z before lookAt — north at the top, as in the
  // pure math where minZ is the top pixel row.
  camera.up.set(0, 0, -1);
  camera.position.set(cx, distance, cz);
  camera.lookAt(cx, 0, cz);
  camera.updateMatrixWorld(true);

  function frameCameraFrustum() {
    const halfW = projection.width / (2 * projection.scale);
    const halfH = projection.height / (2 * projection.scale);
    camera.left = -halfW;
    camera.right = halfW;
    camera.top = halfH;
    camera.bottom = -halfH;
    camera.updateProjectionMatrix();
    camera.updateMatrixWorld(true);
  }
  frameCameraFrustum();

  // The frame rectangle: a LineLoop in its own annotation scene, so the
  // shared scene stays clean. frustumCulled is off because the geometry is
  // rewritten in place as the frame moves.
  const frameScene = new THREE.Scene();
  const frameGeometry = new THREE.BufferGeometry();
  const positions = new THREE.BufferAttribute(new Float32Array(12), 3);
  frameGeometry.setAttribute('position', positions);
  const frameLine = new THREE.LineLoop(
    frameGeometry,
    new THREE.LineBasicMaterial({ color: 0xffffff }),
  );
  frameLine.visible = false;
  frameLine.frustumCulled = false;
  frameScene.add(frameLine);

  const tracker = createChangeTracker();
  let renders = 0;

  function notifyLoop() { if (loop) loop.invalidate(); }

  function syncFrameLine() {
    const f = tracker.frame;
    frameLine.visible = f !== null;
    if (f === null) return;
    positions.setXYZ(0, f.minX, frameLift, f.minZ);
    positions.setXYZ(1, f.maxX, frameLift, f.minZ);
    positions.setXYZ(2, f.maxX, frameLift, f.maxZ);
    positions.setXYZ(3, f.minX, frameLift, f.maxZ);
    positions.needsUpdate = true;
  }

  function applyFrame(frame) {
    const changed = tracker.setCameraFrame(frame);
    if (changed) syncFrameLine();
    return changed;
  }

  function focusAt(px, py) {
    const target = focusFromClick(projection, { px, py });
    if (onFocus) onFocus({ ...target });
    return target;
  }

  return {
    get camera() { return camera; },
    get scene() { return scene; },
    get frameScene() { return frameScene; },
    get frameLine() { return frameLine; },
    get projection() { return { ...projection, bounds: { ...projection.bounds } }; },
    get frame() { return tracker.frame; },
    get sceneVersion() { return tracker.sceneVersion; },
    get dirty() { return tracker.dirty; },
    get renders() { return renders; },
    stats() { return { renders, ...tracker.stats() }; },

    /** Record a scene version (snapshot identity or seq); true only on change. */
    setSceneVersion(version) {
      const changed = tracker.setSceneVersion(version);
      if (changed) notifyLoop();
      return changed;
    },

    /** Record the main camera's world frame (or null); true only on change. */
    setCameraFrame(frame) {
      const changed = applyFrame(frame);
      if (changed) notifyLoop();
      return changed;
    },

    /** Apply sceneVersion and/or cameraFrame parts; true when anything changed. */
    update(parts = {}) {
      const before = tracker.frame;
      const changed = tracker.update(parts);
      if (changed) {
        if (!sameFrame(before, tracker.frame)) syncFrameLine();
        notifyLoop();
      }
      return changed;
    },

    /** Force one redraw (a resize or a host-side restyle). */
    invalidate() {
      tracker.invalidate();
      notifyLoop();
      return true;
    },

    /**
     * Draw once if anything changed since the last draw; returns false (and
     * touches nothing) at rest. The dirty flag is consumed before rendering,
     * so a change raised during the render queues the next one instead of
     * being lost. The scene pass renders the caller's scene unchanged; the
     * frame rectangle, when a frame is set, renders second with autoClear
     * held off and restored, so both passes share one minimap frame.
     */
    flush() {
      if (!tracker.consume()) return false;
      renderer.render(scene, camera);
      if (frameLine.visible) {
        const previousAutoClear = renderer.autoClear;
        renderer.autoClear = false;
        try {
          renderer.render(frameScene, camera);
        } finally {
          renderer.autoClear = previousAutoClear;
        }
      }
      renders += 1;
      return true;
    },

    /**
     * The focus target for a minimap pixel {px, py} click: clamped into the
     * world bounds, reported to onFocus, and returned. A click alone does
     * not redraw the minimap — the host moves its main camera and reports
     * the new frame via setCameraFrame, which is what dirties the view.
     */
    focusAt,

    /**
     * Bind minimap clicks on a duck-typed element (a real canvas element in
     * the browser): client coordinates are mapped through the element's
     * bounding rect into canvas pixels (CSS size may differ from canvas
     * size — the rect ratio scales them) and answered via focusAt. Returns
     * the detach function.
     */
    bindClick(element) {
      if (!element || typeof element !== 'object'
        || !isFn(element.addEventListener) || !isFn(element.removeEventListener)
        || !isFn(element.getBoundingClientRect)) {
        throw new TypeError('bindClick: element needs addEventListener, removeEventListener and getBoundingClientRect');
      }
      const handler = (event) => {
        const rect = element.getBoundingClientRect();
        if (!rect || !(rect.width > 0) || !(rect.height > 0)) return;
        const px = (event.clientX - rect.left) * (projection.width / rect.width);
        const py = (event.clientY - rect.top) * (projection.height / rect.height);
        focusAt(px, py);
      };
      element.addEventListener('click', handler);
      return () => element.removeEventListener('click', handler);
    },

    /**
     * Resize the minimap canvas: rebuilds the projection and the camera
     * frustum from the same bounds (the host resizes its renderer to match)
     * and marks the view dirty for one redraw.
     */
    resize(size) {
      projection = makeProjection(bounds, size, { padding });
      frameCameraFrustum();
      tracker.invalidate();
      notifyLoop();
      return { ...projection, bounds: { ...projection.bounds } };
    },
  };
}
