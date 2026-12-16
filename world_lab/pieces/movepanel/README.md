# piece: movepanel — the preview panel for moves (preview, confirm, audit; runs nothing)

Every move shows its preview before it runs (Argo-style: preview, confirm, audit):
the move, its preview text as given by the tool's own dry run, the hard-line refusal
state for the four hard lines (money, key values, the live bot, a new public post or
account), a confirm step only for the destructive subset, and the audit line after.
This piece renders that panel as a pure model plus an injected-document DOM view;
it never runs a command — there is no launcher here at all.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

- **ASKS:** Build `world_lab/pieces/movepanel/` + `world_lab/test/movepanel.test.mjs`:
  a panel model and a DOM view over the `pieces/moves` registry showing the move, its
  preview text (from the tool's own dry-run output as given), the hard-line refusal
  state (money, key values, the live bot, a public post), confirm only for the
  destructive subset, and the audit line after. No command is ever run. Bench renders
  50 previews. Tests pin: refusals for the four hard lines, confirm only when
  destructive, the audit line format. Nothing else changes.
- **BEST:** Reuse `pieces/moves` as the only source of truth — `moves` (registry),
  `preview(id, args)` (the dry-run text) and `refusal(id, args)` (the display-safe
  `{code, line, reason}`) are imported, never re-implemented; the hard-line wordlists
  and schema stay private to that piece (`pieces/moves/moves.mjs:15-101,166-232`).
  Panel shape follows the `inventory-r1` precedent (`panelData` + `renderText`,
  pure model separate from any view); the DOM view follows the `rest` precedent
  (injected document/scheduler, work only on a pending change, 0 frames at rest);
  bench/GATES/README shape follows `pieces/moves` and `pieces/rest`. Audit-line and
  destructive-subset formats have no precedent in the repo (measured below), so this
  piece defines them narrowly and asks engine to confirm them in the contract.
- **DATA:** Measured 2026-12-16 in this checkout: `pieces/moves/moves.mjs` exports
  exactly `moves` (17 frozen entries `{id, region, tool, args, schema, preview, undo,
  hardLine}`), `preview` and `refusal`; there is no `kind`/`label`/`destructive` field
  and no confirm or audit function anywhere in `world_lab/` outside the README promise
  (`world_lab/README.md:7-8`). The four hard lines are `money`, `key_value`, `live_bot`,
  `public_post` with fixed reasons in `moves.mjs:15-20`; `cc.publish` is intrinsically
  refused and region R2 refuses as `live_bot`. Snapshot ids for bench/tests come from
  the real snapshot as in `pieces/moves/bench.mjs:12-17` (first quest, first R4 seat,
  first R5 phone, first machine, first R3 job). Environment: node v22.23.5, packages
  only from `world_lab/package.json` (no new package is needed).
- **PLAN:** TDD, tests first, each watched red. (1) Pure model `panel.mjs`: import
  `moves`/`preview`/`refusal`; `previewPanel({id, args, previewText, at, actor})`
  returns a frozen panel `{id, region, tool, undo, hardLine, state, previewText,
  refusal, destructive, canConfirm, at, actor, audit}` — refused (any `refusal()`
  result, hard lines first) shows no preview text even when the caller supplies one;
  otherwise the preview text is the caller's dry-run text verbatim when given, else
  `preview(id, args)` exactly as the moves piece renders it. Destructive subset (no
  `destructive` field exists upstream, so derived here and CONTRACT-ASKed):
  `b4l_run.cancel`, `land`, `agent.restart` — the moves that stop or integrate work
  irreversibly; everything with a registered undo or a plain inverse move does not
  confirm. (2) `confirmPanel(panel, {at, actor})` is a no-op returning the same panel
  unless state is `confirm-required`; then it returns a confirmed panel with a fresh
  audit line. `auditLine(panel)` format: `[<at>] <actor> <id> <state>: <detail>`
  (detail is the preview text, or the refusal reason when refused). (3) DOM view
  `view.mjs`: injected `document`/`container`/`requestFrame`; `update()` coalesces
  into one scheduled frame and renders only then — at rest nothing is scheduled;
  text goes through `textContent` only, the confirm button exists only when
  `canConfirm`, and a click only calls the host's `onConfirm(panel)`. (4) Bench:
  render 50 previews through the view on a manual scheduler plus the four hard-line
  plants, one JSON line, guard throws on drift. (5) README numbers + GATES.
- **DONE-10/10:** (1) four hard lines refused before any preview, supplied dry-run
  text never shown for a refused move, no planted value echoed in panel or audit —
  tests + G1. (2) confirm only for the destructive subset (cancel/land/restart);
  `confirmPanel` no-ops otherwise — tests + G2. (3) audit line format pinned exactly
  for preview/confirm-required/refused/confirmed — tests + G3. (4) DOM view renders
  move/preview/audit, confirm button only when `canConfirm`, click calls host only,
  0 frames at rest — tests + G5/G6. (5) bench renders 50 previews, one JSON line —
  G7. (6) full node suite + pytest green, no edit outside FILES — G8-G11.

## API

`world_lab/pieces/movepanel/panel.mjs` (pure model: no I/O, no DOM, imports only the moves piece):

```js
import {
  HARD_LINES, DESTRUCTIVE_MOVES, isDestructive, previewPanel, confirmPanel, panelRows, auditLine,
} from './panel.mjs';
import { renderMovePanel, createMovePanelView } from './view.mjs';

previewPanel({id, args, previewText, at, actor}) // -> frozen panel (below)
confirmPanel(panel, {at, actor})                // -> confirmed panel, or the same panel unchanged
panelRows(argsById)                             // -> one frozen panel per registered move, registry order
auditLine(panel)                                // -> '[<at>] <actor> <id> <state>: <detail>'
isDestructive(id)                               // -> boolean (unknown/non-string: false)
renderMovePanel(doc, container, panel, {onConfirm})        // one synchronous render, returns the root <section>
createMovePanelView({document, container, requestFrame, cancelFrame, onConfirm})
  // -> {update(panel), destroy(), stats()} rendering only on scheduled frames (0 at rest)
```

A panel is `{id, region, tool, undo, hardLine, state, previewText, refusal, destructive,
canConfirm, at, actor, audit}`. `state` is one of `refused`, `preview`, `confirm-required`,
`confirmed`. The flow is the brief's three beats: `previewPanel` shows the move and its preview
text — the caller's dry-run text verbatim when `previewText` is given, otherwise the moves
piece's own `preview(id, args)` exactly as rendered there. Any `refusal(id, args)` result from
the moves piece makes a `refused` panel: no preview text (a supplied dry-run text is never shown
for a refused move), `canConfirm` false, and the fixed display-safe reason in `refusal`/`audit`.
A previewed move in the destructive subset (`DESTRUCTIVE_MOVES` = `agent.restart`,
`b4l_run.cancel`, `land` — see STUDY) is `confirm-required` with `canConfirm` true; all other
previewed moves are `preview`. `confirmPanel` returns a `confirmed` panel only from
`confirm-required` (fresh audit line, host `at`/`actor` when given); on any other panel it is a
no-op returning the same panel, so confirm exists only for the destructive subset. The panel
never retains caller `args`, so a planted value (payment text, a key-shaped arg) cannot leak into
the panel, the audit line or the DOM. `at`/`actor` are shown as the host gave them; blank or
absent reads `-`, never an invented clock or identity. The audit line is one line by
construction: control characters in any field (a caller-supplied multi-line dry-run text)
collapse to spaces in the audit only — the panel's preview text itself stays verbatim.

The DOM view renders the title (move id), a meta line (`tool · region · undo <id>`), then either
the preview in a `<pre class="movepanel-preview">` or the refusal reason in
`<p class="movepanel-refusal" data-line data-code>`, then — only when `canConfirm` — a
`<button class="movepanel-confirm">Confirm</button>`, then the audit line. All text goes through
`textContent`, never markup. A click only calls the host's `onConfirm(panel)`; the view runs
nothing and mutates no panel. `createMovePanelView` schedules a frame only from `update()`
(repeated updates coalesce into one frame) and `destroy()` cancels a pending frame, so at rest
the scheduler is empty and nothing draws.

Execution: none. Neither module imports a process launcher (the test source-scans both files);
a future executor consumes the confirmed panel's `previewText` as argv, per the moves piece.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/movepanel/bench.mjs`)

```
{"piece":"movepanel","previews":50,"renders":50,"frames_scheduled":50,"frames_at_rest":0,"refusals":6,"moves":17,"ms":9,"ms_per_preview":0.1801}
```

One pass renders 50 previews — cycling the 16 renderable moves with args from the real snapshot
through `previewPanel` and the DOM view on a manual scheduler — plus a 6-plant pass (payment, key
value, bot restart, order, publish, new account) refused 6/6 with no planted value reaching the
DOM. `frames_at_rest` is measured after draining: the scheduler runs 0 further frames and stays
empty. The bench guard throws rather than print if a clean preview does not render, a plant
previews, a planted value reaches the DOM, or counts drift. Timing fields vary per run.

## Tests

`world_lab/test/movepanel.test.mjs` (node:test, real snapshot at module top, hand-rolled fake
document and manual scheduler — no DOM library exists in this repo): the move and preview shown
exactly as the moves piece renders them; caller dry-run text verbatim, never for a refused move;
all four hard lines refused before any preview with no planted value echoed in panel or audit;
confirm only for the destructive subset (exact set pinned, every entry registered and previewable)
with `confirmPanel` no-op semantics; the audit line format pinned exactly for preview,
confirm-required, refused and confirmed; unknown/bad/missing args; `panelRows` over the whole
registry; non-mutation of frozen caller args; the DOM view's confirm button present only for a
destructive preview, preview element absent when refused, click reporting to the host only;
0 frames scheduled at rest with update coalescing and destroy cancelling; injected-host
validation; and the no-launcher source scan.

## CONTRACT ASK

1. Confirm the destructive subset and promote it to the registry: this piece derives
   `DESTRUCTIVE_MOVES` (`agent.restart`, `b4l_run.cancel`, `land`) because `pieces/moves` entries
   carry no `destructive` field. Engine should confirm or correct the set and add a `destructive`
   flag to the moves `def()` (with the `Move` typedef from the moves piece's CONTRACT ASK 1), so
   the panel's confirm rule reads the registry instead of its own list.
2. Confirm the audit line shape: no audit format exists upstream (`world_lab/README.md:7-8`
   promises one; the moves piece's CONTRACT ASK 3 defers `audit(id, args)` to a future executor).
   This piece pins `[<at>] <actor> <id> <state>: <detail>` (detail = preview text, or the refusal
   reason when refused) with the host supplying `at`/`actor`. Engine should confirm the field
   order/names, or publish the contract-level `audit(...)` this panel should emit instead.
3. The panel model imports `moves`/`preview`/`refusal` across pieces (`../moves/moves.mjs`) —
   the first cross-piece import in world_lab. If engine prefers pieces to depend only on
   `src/feed/contract.js`, the moves shapes should land in the contract (moves CONTRACT ASK 1)
   and this import should move there.
4. No `previewText` channel exists in the moves registry: a tool's own dry-run output reaches
   this panel either as `preview(id, args)` (moves-rendered) or as a caller-supplied verbatim
   string. If engine wants dry-run output as a first-class moves field, the contract should say
   where it lives and which door wins when both are present (here the refusal gate always wins).
