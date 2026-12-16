// The move panel DOM view: renders one panel (move, preview text or hard-line refusal, confirm
// button, audit line) into a host element. The document and the frame scheduler are injected, so
// tests and the bench drive it headless with a fake document and a manual scheduler (the `rest`
// piece precedent); a Suite port copies this file and supplies the real document.
//
// At rest this view draws nothing: `update()` only records the newest panel and schedules one
// frame; repeated updates coalesce into that single frame, and the frame renders synchronously.
// With no pending update no frame is ever scheduled. All move text and preview text reach the DOM
// through `textContent` only, never as markup, and the confirm button exists only when the panel
// says `canConfirm`; clicking it merely reports the panel to the host's `onConfirm` — this view
// runs nothing and changes no panel state itself.

const isFn = (v) => typeof v === 'function';

function checkHost(doc, container) {
  if (!doc || typeof doc.createElement !== 'function') {
    throw new TypeError('a document with createElement is required');
  }
  if (!container || typeof container !== 'object' || typeof container.appendChild !== 'function') {
    throw new TypeError('a container element is required');
  }
}

function checkConfirm(opts) {
  if (opts.onConfirm !== undefined && !isFn(opts.onConfirm)) {
    throw new TypeError('onConfirm must be a function');
  }
}

/**
 * Render one panel into a container, synchronously, replacing whatever was there. A refused panel
 * renders its refusal reason and no preview element; a `canConfirm` panel — and only one — renders
 * a Confirm button whose click calls `opts.onConfirm(panel)` when the host supplied one.
 * @param {object} doc document-like object with createElement
 * @param {object} container element-like object accepting appendChild (and textContent clearing)
 * @param {object|null} panel a panel from panel.mjs (null renders an empty placeholder)
 * @param {{onConfirm?: (panel: object) => void}} [opts]
 * @returns {object} the rendered root section element
 * @throws {TypeError} when the document, container or callback is unusable
 */
export function renderMovePanel(doc, container, panel, opts = {}) {
  checkHost(doc, container);
  const o = opts && typeof opts === 'object' ? opts : {};
  checkConfirm(o);
  const p = panel && typeof panel === 'object' ? panel : null;

  container.textContent = '';
  const root = doc.createElement('section');
  root.className = 'movepanel';
  root.setAttribute('data-move', p ? String(p.id ?? '-') : '-');
  root.setAttribute('data-state', p ? String(p.state ?? 'refused') : 'empty');

  if (!p) {
    const empty = doc.createElement('p');
    empty.className = 'movepanel-empty';
    empty.textContent = 'no move selected';
    root.appendChild(empty);
    container.appendChild(root);
    return root;
  }

  const title = doc.createElement('h2');
  title.className = 'movepanel-title';
  title.textContent = String(p.id ?? '-');
  root.appendChild(title);

  const meta = doc.createElement('p');
  meta.className = 'movepanel-meta';
  meta.textContent = `${p.tool ?? '-'} · ${p.region ?? '-'}${p.undo ? ` · undo ${p.undo}` : ''}`;
  root.appendChild(meta);

  if (p.state === 'refused' || p.refusal) {
    const refusalEl = doc.createElement('p');
    refusalEl.className = 'movepanel-refusal';
    refusalEl.setAttribute('data-line', p.refusal && p.refusal.line ? String(p.refusal.line) : '-');
    refusalEl.setAttribute('data-code', p.refusal && p.refusal.code ? String(p.refusal.code) : '-');
    refusalEl.textContent = p.refusal && typeof p.refusal.reason === 'string' ? p.refusal.reason : '-';
    root.appendChild(refusalEl);
  } else {
    const pre = doc.createElement('pre');
    pre.className = 'movepanel-preview';
    pre.textContent = typeof p.previewText === 'string' && p.previewText !== '' ? p.previewText : '-';
    root.appendChild(pre);
  }

  if (p.canConfirm === true) {
    const button = doc.createElement('button');
    button.className = 'movepanel-confirm';
    button.type = 'button';
    button.textContent = 'Confirm';
    const handler = () => { if (isFn(o.onConfirm)) o.onConfirm(p); };
    if (isFn(button.addEventListener)) button.addEventListener('click', handler);
    else button.onclick = handler;
    root.appendChild(button);
  }

  const audit = doc.createElement('p');
  audit.className = 'movepanel-audit';
  audit.textContent = typeof p.audit === 'string' && p.audit !== '' ? p.audit : '-';
  root.appendChild(audit);

  container.appendChild(root);
  return root;
}

/**
 * A live panel view: `update(panel)` records the newest panel and schedules exactly one frame
 * (further updates coalesce); the frame renders that panel. Nothing is scheduled at rest, and
 * `destroy()` cancels any pending frame. The scheduler is injected (`requestFrame`/`cancelFrame`),
 * defaulting to the host's global frame functions when it has them.
 * @param {object} opts
 * @param {object} opts.document document-like object with createElement
 * @param {object} opts.container element-like object accepting appendChild
 * @param {(cb: () => void) => *} [opts.requestFrame] one-shot frame scheduler
 * @param {(id: *) => void} [opts.cancelFrame] cancels a scheduled frame
 * @param {(panel: object) => void} [opts.onConfirm] host callback for the confirm button
 * @returns {{update: (panel: object|null) => boolean, destroy: () => void, stats: () => object}}
 * @throws {TypeError} when the document, container or a callback is unusable
 */
export function createMovePanelView(opts = {}) {
  const o = opts && typeof opts === 'object' ? opts : {};
  checkHost(o.document, o.container);
  checkConfirm(o);
  let requestFrame = o.requestFrame;
  if (requestFrame === undefined || requestFrame === null) {
    requestFrame = isFn(globalThis.requestAnimationFrame)
      ? (cb) => globalThis.requestAnimationFrame(cb)
      : undefined;
  }
  if (!isFn(requestFrame)) throw new TypeError('requestFrame is required: this host has no frame scheduler');
  let cancelFrame = o.cancelFrame;
  if (cancelFrame === undefined || cancelFrame === null) {
    cancelFrame = isFn(globalThis.cancelAnimationFrame)
      ? (id) => globalThis.cancelAnimationFrame(id)
      : () => {};
  }
  if (!isFn(cancelFrame)) throw new TypeError('cancelFrame must be a function');

  let pending = null;
  let scheduled = false;
  let rafId = null;
  let destroyed = false;
  let renders = 0;
  let framesScheduled = 0;

  const tick = () => {
    scheduled = false;
    rafId = null;
    if (destroyed) return;
    const panel = pending;
    pending = null;
    renderMovePanel(o.document, o.container, panel, { onConfirm: o.onConfirm });
    renders += 1;
  };

  return Object.freeze({
    update(panel) {
      if (destroyed) return false;
      pending = panel && typeof panel === 'object' ? panel : null;
      if (!scheduled) {
        scheduled = true;
        rafId = requestFrame(tick);
        framesScheduled += 1;
      }
      return true;
    },
    destroy() {
      if (destroyed) return;
      destroyed = true;
      if (scheduled) cancelFrame(rafId);
      scheduled = false;
      rafId = null;
      pending = null;
    },
    stats() {
      return Object.freeze({ renders, framesScheduled, pending: scheduled });
    },
  });
}
