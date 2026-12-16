// The move panel model: one move, its preview text, its hard-line refusal state, its confirm state
// and its audit line — the Argo-style preview/confirm/audit beat before any command runs.
//
// This module imports the moves registry (`../moves/moves.mjs`) and never re-implements it: the
// preview text is that piece's own dry-run rendering (or the caller's dry-run text, shown verbatim
// as given), and every refusal is that piece's `refusal(id, args)` result, shown with its fixed
// display-safe reason. A refused move shows no preview text at all, even when the caller supplied
// some: the hard lines (money, key values, the live bot, a new public post or account) win first.
// The panel retains no caller args, so a planted value cannot leak into the panel, the audit line
// or the DOM. Nothing here runs a command; confirming a panel only changes its state and audit.
//
// The destructive subset is derived here because the registry has no `destructive` field (see
// README, CONTRACT ASK): the moves that stop or integrate work irreversibly — `b4l_run.cancel`
// (a stopped run does not resume), `land` (a branch integrated into the board does not unland),
// `agent.restart` (a restarted seat loses its in-flight turn). Every other previewable move has a
// registered undo or a plain inverse move (pause/wake, on/off, resume, submit/cancel's counterpart
// submit, re-routing a row, pacing again) and therefore never asks for a confirm.
import { moves, preview, refusal } from '../moves/moves.mjs';

/** The four hard lines, in the moves piece's naming: money, a key value, the live bot, a public post. */
export const HARD_LINES = Object.freeze(['money', 'key_value', 'live_bot', 'public_post']);

/** The destructive subset: irreversible moves that ask for a confirm before they may proceed. */
export const DESTRUCTIVE_MOVES = Object.freeze(['agent.restart', 'b4l_run.cancel', 'land']);

const byIdMap = new Map(moves.map((m) => [m.id, m]));

// A clock or actor is shown exactly as the host gave it; blank or absent reads as '-', never invented.
const shown = (v) => (typeof v === 'string' && v.trim() !== '' ? v : '-');

// The audit line is one line by construction: control characters in any field (a caller-supplied
// multi-line dry-run text, say) collapse to single spaces, while the panel's preview text itself
// stays verbatim. Moves-rendered previews contain no control characters (the registry refuses
// them), so this only ever bites caller-supplied text.
const oneLine = (v) => String(v).replace(/[\u0000-\u001f\u007f]+/g, ' ');

/**
 * Whether a move id sits in the destructive subset. Unknown ids and non-strings are not destructive.
 * @param {unknown} id candidate move id
 * @returns {boolean}
 */
export function isDestructive(id) {
  return typeof id === 'string' && DESTRUCTIVE_MOVES.includes(id);
}

/**
 * The one-line audit record of a panel: `[<at>] <actor> <id> <state>: <detail>`, where detail is
 * the preview text, or the refusal reason for a refused panel (fixed text, never a planted value).
 * Control characters in any field collapse to spaces so the record stays one line. A non-object
 * panel audits as the empty string.
 * @param {object|null} panel a panel from previewPanel/confirmPanel
 * @returns {string}
 */
export function auditLine(panel) {
  if (!panel || typeof panel !== 'object') return '';
  const detail = panel.state === 'refused'
    ? (panel.refusal && typeof panel.refusal.reason === 'string' ? panel.refusal.reason : '-')
    : (typeof panel.previewText === 'string' && panel.previewText !== '' ? panel.previewText : '-');
  return `[${oneLine(shown(panel.at))}] ${oneLine(shown(panel.actor))} ${oneLine(panel.id ?? '-')} ${oneLine(panel.state ?? 'refused')}: ${oneLine(detail)}`;
}

// Assemble and freeze a panel from its fields, computing the audit line last so it always matches.
function freezePanel(fields) {
  const refusalCopy = fields.refusal ? Object.freeze({ ...fields.refusal }) : null;
  const panel = { ...fields, refusal: refusalCopy };
  return Object.freeze({ ...panel, audit: auditLine(panel) });
}

/**
 * Build the panel for one move selection. The caller may pass its tool's dry-run text as
 * `previewText`, shown verbatim; without it the text is the moves piece's own `preview(id, args)`.
 * Any refusal from the moves piece (hard line, schema, unknown move) yields a `refused` panel
 * with no preview text. A previewed destructive move is `confirm-required` and may confirm; every
 * other previewed move is `preview`. Caller args are read, never retained or mutated.
 * @param {{id?: unknown, args?: object, previewText?: string, at?: string, actor?: string}} [selection]
 * @returns {object} a frozen panel {id, region, tool, undo, hardLine, state, previewText, refusal,
 *   destructive, canConfirm, at, actor, audit}
 */
export function previewPanel(selection = {}) {
  const sel = selection && typeof selection === 'object' ? selection : {};
  const id = sel.id == null ? '-' : String(sel.id);
  const move = byIdMap.get(id);
  const at = shown(sel.at);
  const actor = shown(sel.actor);
  const base = {
    id,
    region: move ? move.region : null,
    tool: move ? move.tool : null,
    undo: move ? move.undo : null,
    at,
    actor,
  };
  const verdict = refusal(id, sel.args);
  // A caller-supplied dry-run text is shown as given only when the moves piece lets the move preview.
  const supplied = typeof sel.previewText === 'string' && sel.previewText.length > 0 ? sel.previewText : null;
  const text = verdict === null ? (supplied ?? preview(id, sel.args)) : null;
  if (verdict !== null || text === null) {
    // text === null with no verdict would mean the moves piece's parity broke; refuse, never invent.
    const r = verdict ?? { code: 'invalid_args', line: null, reason: 'args must be an object of named values' };
    return freezePanel({
      ...base, hardLine: r.line ?? null, state: 'refused', previewText: null, refusal: r,
      destructive: false, canConfirm: false,
    });
  }
  const destructive = isDestructive(id);
  return freezePanel({
    ...base,
    hardLine: move ? move.hardLine : null,
    state: destructive ? 'confirm-required' : 'preview',
    previewText: text,
    refusal: null,
    destructive,
    canConfirm: destructive,
  });
}

/**
 * Confirm a panel that awaits it: returns a new `confirmed` panel with a fresh audit line (the
 * host's `at`/`actor` when given, the panel's own otherwise). Confirming anything else — a plain
 * preview, a refusal, an already-confirmed panel — is a no-op returning the same panel, so confirm
 * exists only for the destructive subset. Non-object input returns null. Nothing is run.
 * @param {object|null} panel a panel from previewPanel
 * @param {{at?: string, actor?: string}} [opts] host clock/actor for the confirmed audit line
 * @returns {object|null}
 */
export function confirmPanel(panel, opts = {}) {
  if (!panel || typeof panel !== 'object') return null;
  if (panel.state !== 'confirm-required') return panel;
  const o = opts && typeof opts === 'object' ? opts : {};
  const at = typeof o.at === 'string' && o.at.trim() !== '' ? o.at : panel.at;
  const actor = typeof o.actor === 'string' && o.actor.trim() !== '' ? o.actor : panel.actor;
  return freezePanel({ ...panel, state: 'confirmed', canConfirm: false, at, actor });
}

/**
 * One panel per registered move, in registry order, for a list view. `argsById` maps move id to
 * its args (a missing entry previews with no args and refuses on the schema); unknown ids in the
 * map are ignored, and a non-object map previews every move with no args. An entry that cannot
 * be read — a throwing getter in the map, or one inside the move's own args — reads as a missing
 * entry: that move previews with no args, never an error out of this function. Never throws.
 * @param {Object<string, object>} [argsById]
 * @returns {object[]} frozen panels, one per move in `moves`
 */
export function panelRows(argsById = {}) {
  const given = argsById && typeof argsById === 'object' ? argsById : {};
  // Reading a caller's entry, or the args it holds, can run a throwing getter; a row that cannot
  // be built with its caller args is rebuilt with none — a path that reads only the frozen
  // registry and therefore cannot throw again — so one unreadable entry costs its own row's args
  // and nothing else.
  const row = (m) => {
    try {
      return previewPanel({ id: m.id, args: given[m.id] });
    } catch {
      return previewPanel({ id: m.id });
    }
  };
  return Object.freeze(moves.map(row));
}
