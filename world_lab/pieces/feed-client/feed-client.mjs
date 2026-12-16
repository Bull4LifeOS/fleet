// The world's live feed client (piece feed-client, row t_261215234651cb342a).
// Connects to the feed server (`pieces/feed/server.mjs`) over Server-Sent Events carried by `fetch`, takes the
// snapshot frame that arrives on connect, then applies each contract delta with the engine's own
// `src/feed/apply.js`. The stream is parsed here (WHATWG SSE line rules) rather than with `EventSource`:
// EventSource allows no custom headers, is missing in some WebViews, and hides the chunk boundaries this
// client must survive — a Tauri WebView and node 22 both give a fetch `ReadableStream` instead, and a chunk
// may split anything (a line, a CRLF pair, a multi-byte character).
//
// Discipline, never invention: before the first snapshot the state is null. A delta is applied only when it
// chains exactly (seq = held + 1); a duplicate seq is a replay and is dropped; a gap, a delta apply.js
// refuses, bad JSON, a delta before any snapshot, or an invalid snapshot frame all leave the held state
// untouched and run exactly one resync (fresh snapshot, then reconnect `?since=<its seq>`). A dead server
// is reconnected with growing, capped backoff that resets only on real progress.
import { validateSnapshot } from '../../src/feed/contract.js';
import { applyDelta } from '../../src/feed/apply.js';

/**
 * A pure, chunk-fed WHATWG Server-Sent Events parser. Feed decoded text in any chunking; get back the
 * events a blank line completed. Lines end CRLF, LF or CR (a trailing CR is deferred until the next chunk
 * proves it is not CRLF); `:` lines are comments; exactly one leading space is stripped from a value;
 * multi-line `data:` joins with '\n' and one trailing '\n' is removed at dispatch; a block with no `data:`
 * line dispatches nothing (but an `id:`-only block still commits the id checkpoint); `retry:` with an
 * all-digits value is recorded on `.retryMs`; EOF via `flush()` discards any partial line or block.
 * @param {{maxBufferChars?: number}} [opts] cap on one unterminated line/block, so a broken peer cannot
 *   grow a WebView's memory without bound (default 1M chars — far above any contract frame).
 */
export function createSseParser({ maxBufferChars = 1048576 } = {}) {
  if (!Number.isFinite(maxBufferChars) || maxBufferChars <= 0) {
    throw new RangeError(`createSseParser maxBufferChars must be a positive number, got ${maxBufferChars}`);
  }
  let buf = '';
  let dataBuf = '';
  let eventBuf = '';
  let idBuf = '';
  let lastEventId = '';
  let retryMs = null;
  let bomChecked = false;

  function processLine(line, out) {
    if (line === '') {
      lastEventId = idBuf;
      if (dataBuf === '') { eventBuf = ''; return; }
      const data = dataBuf.endsWith('\n') ? dataBuf.slice(0, -1) : dataBuf;
      out.push({ event: eventBuf || 'message', data, id: lastEventId });
      dataBuf = '';
      eventBuf = '';
      return;
    }
    if (line.startsWith(':')) return; // comment / heartbeat
    let field;
    let value;
    const idx = line.indexOf(':');
    if (idx === -1) { field = line; value = ''; }
    else {
      field = line.slice(0, idx);
      value = line.slice(idx + 1);
      if (value.startsWith(' ')) value = value.slice(1);
    }
    if (field === 'data') dataBuf += `${value}\n`;
    else if (field === 'event') eventBuf = value;
    else if (field === 'id') { if (!value.includes('\u0000')) idBuf = value; }
    else if (field === 'retry') { if (/^[0-9]+$/.test(value)) retryMs = Number(value); }
    // unknown fields are ignored by design (forward compatibility)
  }

  function extract(final) {
    const out = [];
    for (;;) {
      const m = /[\r\n]/.exec(buf);
      if (!m) break;
      const i = m.index;
      if (buf[i] === '\r' && i === buf.length - 1 && !final) break; // may yet become CRLF
      const line = buf.slice(0, i);
      buf = buf.slice(buf[i] === '\r' && buf[i + 1] === '\n' ? i + 2 : i + 1);
      processLine(line, out);
    }
    return out;
  }

  return {
    get retryMs() { return retryMs; },
    get lastEventId() { return lastEventId; },
    /** Feed one decoded chunk; returns the events completed by blank lines within it. */
    push(text) {
      if (typeof text !== 'string') throw new TypeError(`sse parser push expects a string, got ${typeof text}`);
      if (!bomChecked && text.length > 0) {
        bomChecked = true;
        if (text.charCodeAt(0) === 0xFEFF) text = text.slice(1);
      }
      buf += text;
      const out = extract(false);
      // The cap bounds what is still unterminated (a partial line, or a block with no blank line yet);
      // complete lines in an oversized chunk are processed above and never refused for their size.
      if (buf.length > maxBufferChars || dataBuf.length > maxBufferChars) {
        buf = '';
        dataBuf = '';
        eventBuf = '';
        throw new Error(`sse buffer exceeds ${maxBufferChars} chars`);
      }
      return out;
    },
    /** End of stream: a trailing CR is a terminator; any partial line/block is discarded, never dispatched. */
    flush() {
      const out = extract(true);
      buf = '';
      dataBuf = '';
      eventBuf = '';
      return out;
    },
    /** Back to the initial state (a reused parser after flush()). */
    reset() {
      buf = '';
      dataBuf = '';
      eventBuf = '';
      idBuf = '';
      lastEventId = '';
      retryMs = null;
      bomChecked = false;
    },
  };
}

/**
 * The reconnect delay for a 0-based attempt: `min(maxMs, baseMs * factor**attempt)`, optionally jittered
 * by up to ±`jitterRatio` (clamped to the cap). Pure and validated, so the curve a test asserts is the
 * curve the client sleeps.
 */
export function backoffDelay(attempt, { baseMs = 1000, maxMs = 30000, factor = 2, jitterRatio = 0, randomImpl = Math.random } = {}) {
  if (!Number.isInteger(attempt) || attempt < 0) throw new RangeError(`backoffDelay attempt must be a non-negative integer, got ${attempt}`);
  if (!Number.isFinite(baseMs) || baseMs <= 0) throw new RangeError(`backoffDelay baseMs must be > 0, got ${baseMs}`);
  if (!Number.isFinite(maxMs) || maxMs < baseMs) throw new RangeError(`backoffDelay maxMs must be >= baseMs (${baseMs}), got ${maxMs}`);
  if (!Number.isFinite(factor) || factor < 1) throw new RangeError(`backoffDelay factor must be >= 1, got ${factor}`);
  if (!Number.isFinite(jitterRatio) || jitterRatio < 0 || jitterRatio > 1) throw new RangeError(`backoffDelay jitterRatio must be in [0, 1], got ${jitterRatio}`);
  if (typeof randomImpl !== 'function') throw new TypeError('backoffDelay randomImpl must be a function');
  const capped = Math.min(maxMs, baseMs * Math.pow(factor, attempt));
  if (jitterRatio === 0) return capped;
  const r = randomImpl();
  if (typeof r !== 'number' || Number.isNaN(r)) throw new TypeError(`backoffDelay randomImpl must return a number, got ${r}`);
  const unit = Math.min(1, Math.max(0, r));
  return Math.min(maxMs, Math.round(capped * (1 - jitterRatio + 2 * jitterRatio * unit)));
}

/** Milliseconds for an HTTP `Retry-After` header (delta-seconds or HTTP-date), or null when unusable. */
export function parseRetryAfterMs(value, nowMs = Date.now()) {
  if (value === null || value === undefined) return null;
  const s = String(value).trim();
  if (s === '') return null;
  if (/^[0-9]+$/.test(s)) return Number(s) * 1000;
  const t = Date.parse(s);
  if (Number.isNaN(t)) return null;
  return Math.max(0, t - nowMs);
}

/** A setTimeout that rejects promptly when the client closes, so close() never waits out a backoff. */
function abortableSleep(ms, signal) {
  return new Promise((resolve, reject) => {
    if (signal?.aborted) { reject(new Error('feed client closed')); return; }
    const onAbort = () => { clearTimeout(timer); reject(new Error('feed client closed')); };
    const timer = setTimeout(() => { signal?.removeEventListener('abort', onAbort); resolve(); }, ms);
    signal?.addEventListener('abort', onAbort, { once: true });
  });
}

const CALLBACKS = ['onState', 'onSnapshot', 'onDelta', 'onResync', 'onReconnect', 'onError', 'onEvent'];

/**
 * Create a feed client. See the piece README for the full option list and rules.
 * @param {object} options
 * @returns a client with start/close/getState/waitForSeq/ready/done/stats/closed
 */
export function createFeedClient(options = {}) {
  const {
    baseUrl,
    eventsUrl,
    snapshotUrl,
    eventsPath = '/events',
    snapshotPath = '/snapshot',
    fetchImpl = (...args) => globalThis.fetch(...args),
    backoffBaseMs = 1000,
    backoffMaxMs = 30000,
    backoffFactor = 2,
    jitterRatio = 0,
    randomImpl = Math.random,
    sleepImpl = abortableSleep,
  } = options;
  if (baseUrl !== undefined && eventsUrl !== undefined) {
    throw new TypeError('createFeedClient: pass baseUrl or eventsUrl, not both');
  }
  if (baseUrl === undefined && eventsUrl === undefined) {
    throw new TypeError('createFeedClient: pass baseUrl (origin) or eventsUrl (full stream URL)');
  }
  for (const [name, v] of [['baseUrl', baseUrl], ['eventsUrl', eventsUrl], ['snapshotUrl', snapshotUrl]]) {
    if (v !== undefined && (typeof v !== 'string' || v.trim() === '')) {
      throw new TypeError(`createFeedClient ${name} must be a non-empty string`);
    }
  }
  for (const [name, v] of [['eventsPath', eventsPath], ['snapshotPath', snapshotPath]]) {
    if (typeof v !== 'string' || v.trim() === '') throw new TypeError(`createFeedClient ${name} must be a non-empty string`);
  }
  if (typeof fetchImpl !== 'function') throw new TypeError('createFeedClient fetchImpl must be a function');
  if (typeof sleepImpl !== 'function') throw new TypeError('createFeedClient sleepImpl must be a function');
  for (const name of CALLBACKS) {
    if (options[name] !== undefined && typeof options[name] !== 'function') {
      throw new TypeError(`createFeedClient ${name} must be a function`);
    }
  }
  // Validate the backoff curve eagerly (attempt 0 is the cheapest full check).
  backoffDelay(0, { baseMs: backoffBaseMs, maxMs: backoffMaxMs, factor: backoffFactor, jitterRatio, randomImpl });

  const withSlash = (p) => (p.startsWith('/') ? p : `/${p}`);
  const origin = baseUrl !== undefined ? baseUrl.replace(/\/+$/, '') : null;
  const eventsBase = eventsUrl ?? `${origin}${withSlash(String(eventsPath))}`;
  const snapshotEndpoint = snapshotUrl ?? (origin !== null ? `${origin}${withSlash(String(snapshotPath))}` : null);

  const stats = {
    connections: 0,
    snapshots: 0,
    snapshotFetches: 0,
    deltasApplied: 0,
    duplicatesDropped: 0,
    resyncs: 0,
    reconnects: 0,
  };

  let state = null;
  let started = false;
  let closedFlag = false;
  let terminal = false;
  let attempt = 0;
  let forceSnapshotNext = false;
  let pendingResyncReason = null;
  let serverRetryMs = null;
  let currentAttempt = null; // {ac, reason} of the in-flight fetch/read
  let loopPromise = null;
  let closePromise = null;

  const controller = new AbortController();

  let readyResolveFn;
  let readyRejectFn;
  let readySettled = false;
  const ready = new Promise((resolve, reject) => { readyResolveFn = resolve; readyRejectFn = reject; });
  ready.catch(() => {}); // a client nobody awaits must not surface as an unhandled rejection
  let doneResolveFn;
  const done = new Promise((resolve) => { doneResolveFn = resolve; });

  const waiters = new Set();
  function rejectWaiters(err) {
    for (const w of [...waiters]) {
      waiters.delete(w);
      if (w.timer) clearTimeout(w.timer);
      w.reject(err);
    }
  }
  function settleWaiters() {
    if (!state) return;
    for (const w of [...waiters]) {
      if ((state.seq ?? 0) >= w.seq) {
        waiters.delete(w);
        if (w.timer) clearTimeout(w.timer);
        w.resolve(state);
      }
    }
  }
  function settleReady() {
    if (!readySettled && state) {
      readySettled = true;
      readyResolveFn(state);
    }
  }
  function failReady(err) {
    if (!readySettled) {
      readySettled = true;
      readyRejectFn(err);
    }
  }

  function safeCall(fn, ...args) {
    if (typeof fn !== 'function') return;
    try {
      fn(...args);
    } catch (e) {
      if (fn !== options.onError && typeof options.onError === 'function') {
        try { options.onError(e, { reason: 'callback' }); } catch { /* a throwing onError is swallowed */ }
      }
    }
  }

  function installSnapshot(raw, source, { report = true } = {}) {
    const fail = (message) => {
      pendingResyncReason = { kind: 'bad-snapshot', message };
      if (report) safeCall(options.onError, new Error(`feed snapshot invalid: ${message}`), { reason: 'bad-snapshot' });
      return false;
    };
    if (!raw || typeof raw !== 'object') return fail('not an object');
    let errs;
    try {
      errs = validateSnapshot(raw);
    } catch (e) {
      // validateSnapshot itself can throw on a null record (it dereferences rec.id after reporting it);
      // a hostile/buggy peer must take the resync path, never escape as a transport error.
      return fail(e?.message ?? String(e));
    }
    if (errs.length) return fail(errs.join('; '));
    const seq = raw.seq ?? 0;
    if (!Number.isInteger(seq) || seq < 0) return fail(`seq ${JSON.stringify(raw.seq)} is not a non-negative integer`);
    const previousSeq = state ? (state.seq ?? 0) : null;
    // The gate above coalesced a nullish seq to 0, so the installed state must carry 0 too: an explicit `null`
    // is as absent as a missing key, and this state (with its seq) is handed to onSnapshot/onState as-is.
    state = raw.seq === null || raw.seq === undefined ? { ...raw, seq: 0 } : raw;
    stats.snapshots++;
    forceSnapshotNext = false; // a fresh baseline is installed: the forced-snapshot reconnect is served
    // Real progress restarts the backoff curve; re-installing the same or an older seq (a server re-sending
    // the snapshot it already gave us) does not — otherwise a no-progress loop could never back off.
    if (previousSeq === null || seq > previousSeq) attempt = 0;
    settleReady();
    settleWaiters();
    safeCall(options.onSnapshot, state);
    if (!closedFlag) safeCall(options.onState, state, { kind: source, seq: state.seq });
    return true;
  }

  async function fetchSnapshot() {
    const ac = new AbortController();
    const attemptObj = { ac, reason: null };
    currentAttempt = attemptObj;
    const unlink = linkAbort(ac);
    try {
      stats.snapshotFetches++;
      const res = await fetchImpl(snapshotEndpoint, { signal: ac.signal, headers: { accept: 'application/json' } });
      if (!res.ok) throw new Error(`feed snapshot http ${res.status}`);
      let data;
      try {
        data = await res.json();
      } catch (e) {
        throw new Error(`feed snapshot JSON: ${e?.message ?? e}`);
      }
      if (!installSnapshot(data, 'snapshot-fetch', { report: false })) {
        const message = pendingResyncReason?.message ?? 'unknown';
        pendingResyncReason = null;
        throw new Error(`feed snapshot invalid: ${message}`);
      }
      return true;
    } finally {
      unlink();
      if (currentAttempt === attemptObj) currentAttempt = null;
    }
  }

  function linkAbort(ac) {
    const onAbort = () => { try { ac.abort(); } catch { /* already aborted */ } };
    if (controller.signal.aborted) onAbort();
    else controller.signal.addEventListener('abort', onAbort, { once: true });
    return () => controller.signal.removeEventListener('abort', onAbort);
  }

  /** Handle one dispatched SSE event. Returns 'ok', 'resync', or 'closed' (a callback closed the client). */
  function handleEvent(ev) {
    safeCall(options.onEvent, ev);
    if (closedFlag) return 'closed';
    if (ev.event === 'snapshot') {
      let data;
      try {
        data = JSON.parse(ev.data);
      } catch (e) {
        pendingResyncReason = { kind: 'bad-snapshot', message: `snapshot JSON: ${e?.message ?? e}` };
        safeCall(options.onError, new Error(`feed snapshot invalid: ${pendingResyncReason.message}`), { reason: 'bad-snapshot' });
        return 'resync';
      }
      return installSnapshot(data, 'snapshot-frame') ? 'ok' : 'resync';
    }
    if (ev.event !== 'delta') return 'ok'; // unknown event types are ignored, never guessed at
    let delta;
    try {
      delta = JSON.parse(ev.data);
    } catch (e) {
      pendingResyncReason = { kind: 'refused', message: `delta JSON: ${e?.message ?? e}` };
      safeCall(options.onError, new Error(pendingResyncReason.message), { reason: 'refused' });
      return 'resync';
    }
    if (!state) {
      pendingResyncReason = { kind: 'no-state', message: 'delta arrived before any snapshot', seq: delta?.seq };
      return 'resync';
    }
    const held = state.seq ?? 0;
    if (typeof delta?.seq === 'number' && delta.seq <= held) {
      stats.duplicatesDropped++; // a ring replay overlapping the reconnect: dropped, never re-applied
      return 'ok';
    }
    if (delta?.seq !== held + 1) {
      pendingResyncReason = { kind: 'gap', message: `delta seq ${delta?.seq} after ${held}: ask for a fresh snapshot`, seq: delta?.seq };
      return 'resync';
    }
    let next;
    try {
      next = applyDelta(state, delta);
    } catch (e) {
      pendingResyncReason = { kind: 'refused', message: e?.message ?? String(e), seq: delta.seq };
      safeCall(options.onError, e, { reason: 'refused' });
      return 'resync';
    }
    state = next;
    stats.deltasApplied++;
    attempt = 0; // real progress
    forceSnapshotNext = false; // a chaining delta proves the stream is usable; no forced snapshot pending
    settleReady();
    settleWaiters();
    safeCall(options.onDelta, delta, state);
    if (closedFlag) return 'closed'; // a callback that closed the client stops the batch right here
    safeCall(options.onState, state, { kind: 'delta', seq: state.seq });
    return 'ok';
  }

  async function connectOnce() {
    // forceSnapshotNext is consumed only by an installed snapshot (or a chaining delta), never merely by
    // attempting the reconnect: if this attempt dies at transport level, the next one must still arrive
    // with no `since` so the server answers with a snapshot frame instead of a replayed gap.
    const since = forceSnapshotNext ? null : (state ? (state.seq ?? 0) : null);
    const sep = eventsBase.includes('?') ? '&' : '?';
    const url = since === null ? eventsBase : `${eventsBase}${sep}since=${since}`;
    const ac = new AbortController();
    const attemptObj = { ac, reason: null };
    currentAttempt = attemptObj;
    const unlink = linkAbort(ac);
    let reader = null;
    let parser = null;
    let outcome = 'eof';
    try {
      stats.connections++;
      const res = await fetchImpl(url, { signal: ac.signal, headers: { accept: 'text/event-stream' } });
      if (res.status === 204) { terminal = true; return 'terminal'; }
      if (!res.ok) {
        const retryAfterMs = parseRetryAfterMs(res.headers?.get?.('retry-after'));
        try { await res.body?.cancel?.(); } catch { /* body already gone */ }
        const err = new Error(`feed events http ${res.status}`);
        err.status = res.status;
        err.retryAfterMs = retryAfterMs;
        throw err;
      }
      const ct = res.headers?.get?.('content-type');
      if (ct && ct.split(';')[0].trim().toLowerCase() !== 'text/event-stream') {
        try { await res.body?.cancel?.(); } catch { /* body already gone */ }
        throw new TypeError(`feed events content-type ${ct} is not text/event-stream`);
      }
      if (!res.body || typeof res.body.getReader !== 'function') {
        throw new TypeError('feed events response has no readable body (getReader unsupported in this WebView)');
      }
      reader = res.body.getReader();
      parser = createSseParser();
      const decoder = new TextDecoder('utf-8'); // one per connection, always streamed (chunk splits are arbitrary)
      const process = (events) => {
        for (const ev of events) {
          if (closedFlag) return 'closed';
          const r = handleEvent(ev);
          if (r === 'resync') {
            attemptObj.reason = 'resync';
            try { ac.abort(); } catch { /* already aborted */ }
            return 'resync';
          }
          if (r === 'closed' || closedFlag) return 'closed';
        }
        return null;
      };
      for (;;) {
        if (closedFlag) { outcome = 'closed'; break; }
        let result;
        try {
          result = await reader.read();
        } catch (e) {
          if (attemptObj.reason === 'resync') { outcome = 'resync'; break; }
          if (closedFlag || controller.signal.aborted) { outcome = 'closed'; break; }
          throw e;
        }
        if (result.done) {
          if (closedFlag) { outcome = 'closed'; break; }
          if (attemptObj.reason === 'resync') { outcome = 'resync'; break; }
          outcome = 'eof';
          // Clean EOF: flush the decoder/parser so a block completed by the final bytes (e.g. a closing
          // CR) is still honoured; a partial line/block is discarded by the parser, never dispatched.
          const tail = decoder.decode();
          const flushed = [...(tail ? parser.push(tail) : []), ...parser.flush()];
          const flushedOutcome = process(flushed);
          if (flushedOutcome === 'resync' || flushedOutcome === 'closed') outcome = flushedOutcome;
          break;
        }
        const events = parser.push(decoder.decode(result.value, { stream: true }));
        const processed = events.length ? process(events) : null;
        if (processed === 'resync' || processed === 'closed') { outcome = processed; break; }
        if (parser.retryMs !== null) serverRetryMs = parser.retryMs;
      }
      return outcome;
    } finally {
      if (parser && parser.retryMs !== null) serverRetryMs = parser.retryMs;
      if (reader) {
        try { await reader.cancel(); } catch { /* stream already ended */ }
        try { reader.releaseLock(); } catch { /* lock already released */ }
      }
      unlink();
      if (currentAttempt === attemptObj) currentAttempt = null;
    }
  }

  async function run() {
    try {
      while (!closedFlag && !terminal) {
        let outcome;
        let retryAfterMs = null;
        try {
          outcome = await connectOnce();
        } catch (e) {
          outcome = 'error';
          retryAfterMs = e?.retryAfterMs ?? null;
          if (closedFlag) break;
          safeCall(options.onError, e, { reason: 'error' });
        }
        if (closedFlag || terminal) break;
        if (outcome === 'closed') break;
        if (outcome === 'resync') {
          const reason = pendingResyncReason ?? { kind: 'refused', message: 'resync requested' };
          pendingResyncReason = null;
          const seqBeforeResync = state ? (state.seq ?? 0) : null;
          stats.resyncs++; // exactly one per aborted stream: the rest of the stream is never read
          safeCall(options.onResync, { seq: seqBeforeResync, reason });
          if (closedFlag) break; // a callback closed the client: no snapshot fetch, no reconnect
          let fetched = false;
          if (snapshotEndpoint) {
            try {
              fetched = await fetchSnapshot();
            } catch (e) {
              if (closedFlag) break;
              safeCall(options.onError, e, { reason: 'resync' });
            }
          }
          if (closedFlag) break;
          const resyncMadeProgress = fetched && (seqBeforeResync === null || (state?.seq ?? 0) > seqBeforeResync);
          if (resyncMadeProgress) continue; // immediate reconnect at ?since=<fresh seq>
          if (!fetched) forceSnapshotNext = true; // no snapshot to be had: the server must answer with a snapshot frame
          // A fetched snapshot at the very seq we already held changed nothing: back off (growing,
          // capped) instead of spinning fetch/reconnect at full speed against a stuck server.
          outcome = 'resync-failed';
        }
        const base = serverRetryMs !== null && serverRetryMs > 0
          ? Math.min(serverRetryMs, backoffMaxMs)
          : backoffBaseMs;
        let delay;
        try {
          delay = backoffDelay(attempt, {
            baseMs: base, maxMs: backoffMaxMs, factor: backoffFactor, jitterRatio, randomImpl,
          });
        } catch (e) {
          // A stateful randomImpl that turns bad must not kill the loop: report it and sleep the
          // unjittered curve instead.
          safeCall(options.onError, e, { reason: 'backoff' });
          delay = backoffDelay(attempt, {
            baseMs: base, maxMs: backoffMaxMs, factor: backoffFactor, jitterRatio: 0,
          });
        }
        if (retryAfterMs !== null) delay = Math.min(backoffMaxMs, Math.max(delay, retryAfterMs));
        stats.reconnects++;
        safeCall(options.onReconnect, { attempt, delayMs: delay, reason: outcome });
        attempt++;
        try {
          await sleepImpl(delay, controller.signal);
        } catch (e) {
          if (closedFlag) break;
          safeCall(options.onError, e, { reason: 'sleep' });
        }
      }
    } finally {
      const err = closedFlag
        ? new Error('feed client closed')
        : new Error('feed client stopped before the first snapshot');
      failReady(err);
      rejectWaiters(err);
      doneResolveFn();
    }
  }

  const client = {
    /** Live counters (see README for exact meanings); read them, do not write them. */
    stats,
    /** Resolves with the first installed snapshot; rejects if the client stops before that. */
    ready,
    /** Resolves when the connection loop has ended (close() or a terminal 204). */
    done,
    get closed() { return closedFlag; },
    get seq() { return state ? (state.seq ?? 0) : null; },
    /** Begin connecting. Idempotent while running; throws after close(). */
    start() {
      if (closedFlag) throw new Error('feed client closed');
      if (started) return client;
      started = true;
      loopPromise = run().catch((e) => {
        safeCall(options.onError, e, { reason: 'loop' });
      });
      return client;
    },
    /** Abort the in-flight fetch/read/sleep and never reconnect. Idempotent; resolves when the loop ends. */
    close() {
      if (closePromise) return closePromise;
      closedFlag = true;
      try { controller.abort(); } catch { /* already aborted */ }
      try { currentAttempt?.ac.abort(); } catch { /* already aborted */ }
      const err = new Error('feed client closed');
      failReady(err);
      rejectWaiters(err);
      closePromise = (async () => {
        if (loopPromise) { try { await loopPromise; } catch { /* run() never rejects by construction */ } }
        else doneResolveFn();
      })();
      return closePromise;
    },
    /** The current snapshot (with `seq`), or null before the first snapshot. Treat as read-only. */
    getState() { return state; },
    /**
     * Resolve with the state once `state.seq >= seq` (immediately if already there).
     * @param {number} seq non-negative integer
     * @param {number} [timeoutMs=10000] reject after this long (`Infinity` waits until close)
     */
    waitForSeq(seq, timeoutMs = 10000) {
      if (!Number.isInteger(seq) || seq < 0) throw new RangeError(`waitForSeq seq must be a non-negative integer, got ${seq}`);
      if (state && (state.seq ?? 0) >= seq) return Promise.resolve(state);
      if (closedFlag) return Promise.reject(new Error('feed client closed'));
      if (terminal) return Promise.reject(new Error('feed client stopped'));
      return new Promise((resolve, reject) => {
        const w = { seq, resolve, reject, timer: null };
        if (timeoutMs !== Infinity) {
          w.timer = setTimeout(() => {
            waiters.delete(w);
            reject(new Error(`waitForSeq(${seq}) timed out after ${timeoutMs}ms at seq ${state ? (state.seq ?? 0) : 'none'}`));
          }, timeoutMs);
        }
        waiters.add(w);
      });
    },
  };
  return client;
}
