// The CSS2D label layer (row SL-X W-world-g06): shows only the ranked set from labels.mjs, and updates
// only when that set changes or a camera move ends.
//
// three's CSS2DRenderer positions DOM elements by projecting their CSS2DObject every render, so this
// layer never runs a loop of its own: it creates/removes/moves label objects exactly when the ranked
// set changes, and `render(camera)` is the one explicit hand-off the world's rest loop (pieces/rest)
// calls when it draws. Constructing the three classes is the caller's job - the Suite imports
// CSS2DRenderer/CSS2DObject from 'three/addons/renderers/CSS2DRenderer.js' and passes them in - which
// keeps this module importable (and testable with fakes) where no DOM exists. No requestAnimationFrame.
import { MAX_LABELS, candidatesFrom, rankLabels } from './labels.mjs';

/**
 * Create the CSS2D label layer over a container element and a scene.
 * @param {object} options
 * @param {Function} options.CSS2DObject constructor `(element) => object` with a settable `position`
 * @param {Function} options.CSS2DRenderer constructor `() => {domElement, setSize, render}`
 * @param {object} options.container DOM node the renderer's domElement is appended to
 * @param {object} options.scene three scene (or any `{add, remove}`) the label objects join
 * @param {Function} [options.createElement] element factory (default: the global document's)
 * @param {number} [options.width] renderer width (default 800)
 * @param {number} [options.height] renderer height (default 600)
 * @param {object} [options.rankOptions] default options for rankLabels (max, labelW, gap, ...)
 * @returns the layer: `{setLabels, setCandidates, setWorld, onCameraMoveEnd, render, setSize, visible,
 *   objects, stats, clear, destroy, domElement}`
 */
export function createCss2dLabels(options = {}) {
  const {
    CSS2DObject, CSS2DRenderer, container, scene,
    width = 800, height = 600, rankOptions = {},
  } = options ?? {};
  if (typeof CSS2DObject !== 'function') throw new TypeError('labels: CSS2DObject constructor is required');
  if (typeof CSS2DRenderer !== 'function') throw new TypeError('labels: CSS2DRenderer constructor is required');
  if (!container || typeof container.appendChild !== 'function') {
    throw new TypeError('labels: a container with appendChild is required');
  }
  if (!scene || typeof scene.add !== 'function' || typeof scene.remove !== 'function') {
    throw new TypeError('labels: a scene with add/remove is required');
  }
  if (!(width > 0) || !(height > 0)) throw new TypeError('labels: width and height must be positive');
  const createElement = options.createElement
    ?? (typeof document !== 'undefined' ? (t) => document.createElement(t) : null);
  if (typeof createElement !== 'function') {
    throw new TypeError('labels: no DOM available; pass createElement');
  }

  const renderer = new CSS2DRenderer();
  if (!renderer.domElement || typeof renderer.setSize !== 'function' || typeof renderer.render !== 'function') {
    throw new TypeError('labels: CSS2DRenderer instance needs domElement, setSize and render');
  }
  renderer.setSize(width, height);
  if (renderer.domElement.style) {
    renderer.domElement.style.pointerEvents = 'none';
    renderer.domElement.style.position = 'absolute';
    renderer.domElement.style.top = '0';
    renderer.domElement.style.left = '0';
  }
  container.appendChild(renderer.domElement);

  /** @type {Map<string, {object: object, key: string}>} label id -> its CSS2DObject and fingerprint */
  const live = new Map();
  let destroyed = false;
  const counters = { updates: 0, created: 0, removed: 0, renders: 0 };
  let source = null; // {kind:'candidates', candidates, options} | {kind:'world', snapshot, layoutResult, options}

  const fingerprint = (l) => [l.id, l.text, Math.round(l.x * 1000), Math.round(l.y * 1000), l.w, l.h].join('|');

  function setPosition(obj, l) {
    if (obj.position && typeof obj.position.set === 'function') obj.position.set(l.x, l.y, 0);
    else if (obj.position) { obj.position.x = l.x; obj.position.y = l.y; obj.position.z = 0; }
    else obj.position = { x: l.x, y: l.y, z: 0 };
  }

  /**
   * Show exactly `ranked` (already ranked by rankLabels, or a plain list of {id,text,x,y} - plain lists
   * are capped at the label budget by rankLabels only via setCandidates; setLabels trusts its input but
   * still refuses more than the budget). Unchanged labels keep their object; a changed text/position
   * reuses the object. Returns how many labels were created or removed (0 when nothing changed).
   * @param {object[]} ranked
   * @returns {number} created + removed
   */
  function setLabels(ranked) {
    if (destroyed) throw new Error('labels: layer is destroyed');
    if (!Array.isArray(ranked)) throw new TypeError('labels: setLabels needs an array');
    if (ranked.length > MAX_LABELS) throw new TypeError(`labels: at most ${MAX_LABELS} labels may be shown`);
    const wanted = new Map();
    for (const l of ranked) {
      if (!l || typeof l.id !== 'string' || !Number.isFinite(l.x) || !Number.isFinite(l.y)) {
        throw new TypeError('labels: every label needs a string id and finite x/y');
      }
      if (wanted.has(l.id)) throw new TypeError(`labels: duplicate label id ${l.id}`);
      wanted.set(l.id, l);
    }
    let changed = 0;
    for (const [id, entry] of [...live]) {
      if (!wanted.has(id)) {
        scene.remove(entry.object);
        live.delete(id);
        counters.removed += 1;
        changed += 1;
      }
    }
    for (const l of ranked) {
      const text = typeof l.text === 'string' && l.text !== '' ? l.text : l.id;
      const key = fingerprint({ ...l, text });
      const existing = live.get(l.id);
      if (existing) {
        if (existing.key !== key) {
          existing.object.element.textContent = text;
          setPosition(existing.object, l);
          existing.key = key;
          changed += 1;
        }
        continue;
      }
      const element = createElement('div');
      element.className = 'world-label';
      element.textContent = text;
      const object = new CSS2DObject(element);
      setPosition(object, l);
      scene.add(object);
      live.set(l.id, { object, key });
      counters.created += 1;
      changed += 1;
    }
    if (changed > 0) counters.updates += 1;
    return changed;
  }

  /**
   * Rank `candidates` (labels.mjs) and show the survivors. The candidates are kept so a later camera
   * move end can re-rank them against the new focus.
   * @param {object[]} candidates
   * @param {object} [options] rankLabels options, merged over the layer defaults
   * @returns {number} created + removed
   */
  function setCandidates(candidates, options = {}) {
    const merged = { ...rankOptions, ...options };
    source = { kind: 'candidates', candidates, options: merged };
    return setLabels(rankLabels(candidates, merged));
  }

  /**
   * Build candidates from a snapshot + its layout, rank them, and show the survivors.
   * @param {object} snapshot contract Snapshot
   * @param {object} layoutResult layout(snapshot) output
   * @param {object} [options] rankLabels options
   * @returns {number} created + removed
   */
  function setWorld(snapshot, layoutResult, options = {}) {
    const merged = { ...rankOptions, ...options };
    source = { kind: 'world', snapshot, layoutResult, options: merged };
    return setLabels(rankLabels(candidatesFrom(snapshot, layoutResult), merged));
  }

  /**
   * A camera move has ended: re-rank the stored candidates against the new focus/camera point and
   * update the DOM only if the ranked set actually changed. Before any setCandidates/setWorld this
   * is a no-op returning 0. This - never a per-frame loop - is the layer's update trigger.
   * @param {object} [camera] focus point `{x, y}` (or `{x, z}` ground point)
   * @returns {number} created + removed
   */
  function onCameraMoveEnd(camera) {
    if (destroyed || !source) return 0;
    const merged = { ...source.options };
    if (camera !== undefined) { merged.focus = camera; source.options.focus = camera; }
    if (source.kind === 'candidates') return setLabels(rankLabels(source.candidates, merged));
    return setLabels(rankLabels(candidatesFrom(source.snapshot, source.layoutResult), merged));
  }

  /**
   * Hand one explicit render to the CSS2D renderer (the world's rest loop calls this when it draws).
   * @param {object} [camera] three camera; required by a real CSS2DRenderer
   * @returns {number} total renders so far
   */
  function render(camera) {
    if (destroyed) throw new Error('labels: layer is destroyed');
    renderer.render(scene, camera);
    counters.renders += 1;
    return counters.renders;
  }

  return {
    setLabels,
    setCandidates,
    setWorld,
    onCameraMoveEnd,
    render,
    /** Resize the CSS2D renderer (the caller owns the canvas next to it). */
    setSize(w, h) {
      if (!(w > 0) || !(h > 0)) throw new TypeError('labels: width and height must be positive');
      renderer.setSize(w, h);
    },
    /** The ids currently shown, best-label creation order aside - callers compare as sets. */
    visible: () => [...live.keys()],
    /** The live CSS2DObjects, in the order they were created. */
    objects: () => [...live.values()].map((e) => e.object),
    /** `{updates, created, removed, renders}` - updates counts setLabels calls that changed anything. */
    stats: () => ({ ...counters }),
    /** Remove every label object from the scene (the layer stays usable). */
    clear() {
      for (const entry of live.values()) scene.remove(entry.object);
      counters.removed += live.size;
      live.clear();
      source = null;
    },
    /** Remove every label and detach the renderer's DOM node. The layer is unusable afterwards. */
    destroy() {
      if (destroyed) return;
      for (const entry of live.values()) scene.remove(entry.object);
      live.clear();
      if (typeof container.removeChild === 'function') container.removeChild(renderer.domElement);
      destroyed = true;
    },
    /** The renderer's DOM node (already appended to the container). */
    domElement: renderer.domElement,
  };
}
