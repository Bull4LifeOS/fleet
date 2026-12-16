# W-hunt-world-a6: rank the best safe commands for engine's game world

Row `t_261215234647c1d072` (SL-X W-hunt-world-a6, area A6 SAFE COMMANDS). Runner hunt,
written 2026-12-16. A desktop seat hunts the same area in parallel; this report is
worked on its own and installs nothing. Rank only: a later build row installs.

## STUDY note (FIRST-GO, five parts)

- **ASKS:** Rank the best ways for a UI to issue real commands to a live system safely
  — command pattern, audit log, undo, dry-run previews, confirm steps only for money,
  secrets and a live trading process, rate limits — and how ops tools (Kubernetes
  dashboards, Backstage, Rundeck, Temporal UI) and RTS command queues do it. Deliverable:
  `studies/hunt-world-a6-runner.md` with 5-10 candidates ranked (name, link, license,
  cost, last release date, maturity signal, fit to a Tauri 2 + Svelte 5 + three.js r186
  desktop app on a Windows laptop), ONE recommended pick with 3-5 lines of evidence, and
  every link opened with its HTTP status. Free things only; a paid tool is named as paid.
- **BEST:** First read what this repo already holds (three reader sub-agents, 2026-12-16):
  no prior `hunt-world-*` report exists; the format follows the dated topical studies
  (e.g. `studies/machine-queue-schedulers-1210.md`). The kit names
  `tools/test_study_door.py` for this note's check; measured in this checkout
  2026-12-16 it is absent (`tools/` holds only `study_freshness_check.py`), the same
  absence recorded in `world_lab/pieces/moves/README.md:9-13` — so per that precedent the
  note ships inside this deliverable and the operative check is the row CHECK
  (`python3 -m pytest -q`). No claim is made that the named door test passes.
- **DATA:** Prior work read first: the world contract (`world_lab/README.md:7-8` every move
  is a real command with a preview, an audit line and a refusal for the four hard lines;
  `:12-13` the Suite stack is Tauri 2, Svelte 5.57, Vite 7, three.js 0.186) and the moves
  prototype (`world_lab/pieces/moves/README.md:1-5` registry with preview and hard-line
  refusals, no execution; `:77-91` entry shape `{id, region, tool, args, schema, preview,
  undo, hardLine}` and the fixed gate order; `:109-127` undo pairings; `:170-173` the audit
  line deferred to a future executor). Gap researched on the web 2026-12-16: 6 distinct
  searches (see "Searches made") and every candidate link fetched in this run. Freshness
  window for vendor/API subjects is since 2026-10-16; release dates older than that are
  dated and listed under History. Metadata (stars, license, releases) was read live from
  the GitHub API on 2026-12-16, not from memory.
- **PLAN:** (1) Define fit criteria for the one target: a single-user desktop app on a
  Windows laptop, no server to run. (2) Fetch each candidate's repo/docs and record license,
  cost, last release and maturity. (3) Rank by fit; name exactly one pick. (4) Verify:
  candidate count, every file link present in the opened-links appendix with a measured
  status, `python3 -m pytest -q` green, no edit outside this file.
- **DONE-10/10:** (1) 10 candidates ranked, each with link, license, cost (paid named),
  last release date, maturity signal and fit — "Ranked candidates". (2) One recommended
  pick with 5 evidence lines — "Recommended pick". (3) Every link in this file fetched in
  this run and listed with HTTP status — "Links opened". (4) At least 4 distinct web
  searches — 6 made, listed under "Searches made". (5) `python3 -m pytest -q` passes with
  no edit outside FILES — "CHECK".

## Question

How should engine's game world issue REAL commands (submit/cancel a run, wake or pause an
agent, pace a GPU loop, land a row) from a Tauri 2 + Svelte 5 + three.js r186 desktop UI
on a Windows laptop, safely: preview before execute, an audit line per command, undo where
the world allows it, a confirm step only for money / secrets / the live trading process,
and a rate limit so a stuck UI cannot spam the live system?

## Ranking criteria (fit)

Ranked for THIS app, not in the abstract: (a) runs inside the existing desktop app with no
extra server, service or cluster process on the laptop; (b) gives a dry-run/preview that
cannot mutate; (c) undo semantics match real commands (inverse move or selective undo,
not a whole-state snapshot); (d) an audit trail of what was issued; (e) a confirm tier for
the dangerous classes only; (f) free (paid named as paid); (g) fresh release and a real
maturity signal. A candidate that fails (a) can still rank as a pattern source, marked as
such, because the brief asks how ops tools do it — but pattern-only ranks below anything
embeddable.

## Ranked candidates

| Rank | Candidate | Cost | Last release (measured 2026-12-16) | Maturity | Fit in one line |
|---|---|---|---|---|---|
| 1 | Tauri 2 commands + capabilities | Free | tauri-v2.13.1, 2026-12-12 | 113,684 stars | The issuance gate the app already has; adopt |
| 2 | Yjs UndoManager | Free | v13.6.33, 2026-09-23 (History) | 23,189 stars | Real selective undo, but only inside a Y.Doc |
| 3 | Zundo (zustand undo middleware) | Free | v2.3.0, 2024-11-17 (History) | 903 stars | Working undo, wrong state library for Svelte 5 |
| 4 | Automerge | Free | js/automerge-3.5.0, 2026-09-16 (History) | 6,796 stars | CRDT history by heads; v3 has no undo API |
| 5 | Temporal (self-hosted + UI) | Free self-hosted; Cloud paid | server v1.32.3, 2026-12-07 | 25,092 stars | Best event-history/reset pattern; needs a server |
| 6 | Kubernetes API + Dashboard | Free | v1.37.4, 2026-12-09 | 127,714 stars | Gold-standard dry-run + audit; pattern only |
| 7 | Argo CD | Free | v3.6.7, 2026-12-15 | 24,822 stars | Confirm-gate pattern for destructive ops; pattern only |
| 8 | OpenRA | Free | release-20250330, 2025-03-30 (History) | 17,975 stars | RTS production-queue UX reference; GPL code |
| 9 | Backstage | Free (OSS core) | v1.58.0, 2026-12-15 | 35,055 stars | Permissions-policy pattern; a portal, not a desktop lib |
| 10 | Rundeck | Free OSS; enterprise paid | v6.4.0, 2026-12-09 | 6,396 stars | Job-run audit/queue pattern; needs its server |

### 1. Tauri 2 commands + capabilities (RECOMMENDED)

- Links: https://github.com/tauri-apps/tauri ·
  https://v2.tauri.app/develop/calling-rust/ ·
  https://v2.tauri.app/security/capabilities/
- License: Apache-2.0 (GitHub API license field, read 2026-12-16). Cost: free.
- Last release: `tauri-v2.13.1` published 2026-12-12. Maturity: 113,684 stars,
  4,295 forks, pushed 2026-12-16 (all GitHub API, 2026-12-16).
- Safe-command evidence: the frontend reaches Rust only through registered
  `#[tauri::command]` functions invoked by `invoke(name, args)` from one
  `generate_handler!` list (calling-rust page, last updated 2026-12-09); capabilities
  "define which permissions are granted or denied for which windows or webviews",
  can be platform-scoped (including `windows`), and by default the API is reachable
  only by bundled app code (capabilities page, last updated 2026-11-05).
- Fit: this IS the target stack (`world_lab/README.md:12-13`). No new process on the
  laptop. The Rust handler is the one place to add the audit line, the confirm tier
  and a per-command rate limit. It supplies the gate and the permission boundary; the
  preview/undo/hard-line semantics come from the moves registry ported beside it.

### 2. Yjs UndoManager

- Links: https://github.com/yjs/yjs · https://docs.yjs.dev/api/undo-manager
- License: MIT (the repo LICENSE file's title is "The MIT License (MIT)", read
  2026-12-16; the GitHub API reports NOASSERTION, so the file itself was fetched).
  Cost: free; the README also offers an optional paid support contract.
- Last release: v13.6.33, 2026-09-23 (History: outside the 60-day window; pushed
  2026-12-14). Maturity: 23,189 stars, 839 forks.
- Safe-command evidence: `Y.UndoManager` is a built-in selective undo/redo manager —
  scope it to shared types, optionally restrict `trackedOrigins`, and each capture
  beyond a 500 ms merge window becomes its own stack item with `stopCapturing()` to
  force a boundary (docs fetched 2026-12-16).
- Fit: the only embeddable candidate with true command-grade undo (undo one actor's
  operation, keep others). Ranked below Tauri because it only undoes mutations inside
  a Y.Doc: adopting it means moving world state into shared types, and it gives no
  audit log, no dry-run and no confirm tier for real fleet commands.

### 3. Zundo

- Link: https://github.com/charkour/zundo
- License: MIT. Cost: free.
- Last release: v2.3.0, 2024-11-17 (History). Maturity: 903 stars, 31 forks, pushed
  2026-01-30 (GitHub API, 2026-12-16).
- Safe-command evidence: undo/redo middleware for zustand; "first create a vanilla
  store with temporal middleware… your store also tracks past states" (repo README,
  fetched 2026-12-16).
- Fit: a working undo stack in plain JS, and a vanilla zustand store can be driven
  without React. Ranked third because the Suite state is Svelte 5 runes, not zustand —
  adopting it means a second state system — and its snapshot-stack undo records whole
  states, which is the wrong shape for a three.js world ticking every frame. No audit,
  preview or confirm support.

### 4. Automerge

- Links: https://github.com/automerge/automerge · https://automerge.org/
- License: MIT. Cost: free.
- Last release: `js/automerge-3.5.0`, 2026-09-16 (History). Maturity: 6,796 stars,
  287 forks, pushed 2026-12-15 (GitHub API, 2026-12-16).
- Safe-command evidence: each change can carry a `message`, and the v3.5.0 type
  declarations expose history by heads (`getHistory`, `getChangesSince`) — but a
  word search of `implementation.d.ts` and `index.d.ts` for "undo" on 2026-12-16
  returned zero hits: v3 has NO undo API. Undo would be hand-built from saved heads.
- Fit: strong CRDT with change messages (audit-adjacent), but for a single-user
  desktop world the sync machinery buys nothing, and the undo feature this area needs
  is absent in the current version. Ranked below Zundo, which at least ships undo.

### 5. Temporal (self-hosted server + Web UI) — Cloud is paid

- Links: https://github.com/temporalio/temporal · https://github.com/temporalio/ui ·
  https://docs.temporal.io/web-ui · https://temporal.io/pricing
- License: MIT (server and UI repos). Cost: free self-hosted; **Temporal Cloud is
  paid — pay-as-you-go from $50 per million actions, with $150 of credits for 90 days
  in the free tier** (pricing page, fetched 2026-12-16).
- Last release: server v1.32.3, 2026-12-07 (25,092 stars, 2,217 forks); UI v2.60.1,
  2026-12-10 (454 stars, 213 forks). Maturity: high on the server side.
- Safe-command evidence: the Web UI requests Cancellation, send a Signal or Update, or
  Reset and Terminate directly from a workflow page, and the full Event History can be
  downloaded as JSON (web-ui docs, last updated 2026-11-05, fetched 2026-12-16). That
  is the audit-log + undo-by-reset pattern in production form.
- Fit: best reference design for "every command is an inspectable, resettable event",
  and the per-action pricing is itself an economic rate limit. Ranked fifth because it
  needs a Temporal server (+ workers) running beside the desktop app — a second
  system to install and babysit on the laptop for one user's clicks.

### 6. Kubernetes API + Dashboard

- Links: https://github.com/kubernetes/kubernetes ·
  https://kubernetes.io/docs/reference/using-api/api-concepts/ ·
  https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/ ·
  https://kubernetes.io/docs/tasks/access-application-cluster/web-ui-dashboard/
- License: Apache-2.0. Cost: free.
- Last release: v1.37.4, 2026-12-09. Maturity: 127,714 stars, 44,948 forks.
- Safe-command evidence: dry-run mode runs a modifying request through admission and
  validation, and "Kubernetes guarantees that dry-run requests will not be persisted
  in storage or have any other side effects" (api-concepts, fetched 2026-12-16).
  Auditing provides "a security-relevant, chronological set of records documenting
  the sequence of actions in a cluster" with log/webhook backends and a webhook
  throttle (`--audit-webhook-batch-throttle-qps`, default 10), fetched 2026-12-16.
  The Dashboard UI is a Helm-deployed cluster add-on, not deployed by default.
- Fit: the pattern gold standard for preview-without-persist and for audit levels —
  copy the semantics, not the platform. Running a cluster under a desktop game UI is
  not a fit; hence pattern-only at rank 6 despite the highest maturity.

### 7. Argo CD

- Links: https://github.com/argoproj/argo-cd ·
  https://argo-cd.readthedocs.io/en/stable/user-guide/sync-options/
- License: Apache-2.0. Cost: free.
- Last release: v3.6.7, 2026-12-15. Maturity: 24,822 stars, 8,156 forks.
- Safe-command evidence: `Prune=confirm` and `Delete=confirm` sync options require
  manual confirmation before pruning/deleting critical resources such as Namespaces;
  the sync stays in Syncing state with a "Confirm Pruning" button until confirmed
  (sync-options docs, fetched 2026-12-16). Everything else syncs without a click.
- Fit: exactly the brief's confirm rule — confirmation only on the destructive class,
  never on routine commands. Pattern only: Argo CD is a GitOps controller for a
  cluster; nothing of it embeds in a Tauri app.

### 8. OpenRA

- Links: https://github.com/OpenRA/OpenRA ·
  https://github.com/OpenRA/OpenRA/wiki/Hotkeys
- License: GPL-3.0. Cost: free.
- Last release: release-20250330, 2025-03-30 (History; pushed 2026-11-22).
  Maturity: 17,975 stars, 3,147 forks.
- Safe-command evidence: the production queue is first-class UI — "Queue 5 units:
  Shift + left-click icon; Cancel 5 units: Shift + right-click icon; Cancel one unit
  without stopping production: middle-mousebutton-click icon" (hotkeys wiki, fetched
  2026-12-16). Queued orders are visible, reorderable by cancellation, and nothing
  executes silently.
- Fit: the RTS reference for how a queued command list should FEEL in the world UI —
  preview the queue, shift-queue more, cancel before execution. Pattern only, and
  GPL-3.0 code must not be copied into the Suite; borrow the interaction, not the code.

### 9. Backstage

- Links: https://github.com/backstage/backstage ·
  https://backstage.io/docs/permissions/overview/
- License: Apache-2.0. Cost: free OSS core, self-hosted.
- Last release: v1.58.0, 2026-12-15. Maturity: 35,055 stars, 7,848 forks.
- Safe-command evidence: the permissions framework authorizes "specific data, APIs,
  or interface actions" through a policy (RBAC, ABAC or code) consulted before a
  plugin backend acts. Explicit caveat in the same docs: "By default, Backstage
  endpoints are not protected, and all actions are available to anyone" — the gate
  exists only once configured (overview, stable v1.58.0, fetched 2026-12-16).
- Fit: a useful policy-shape reference (declare the action, decide in one policy
  place), and a warning that a permissions system nobody switches on protects
  nothing. As a whole portal framework it is far too heavy for a desktop app.

### 10. Rundeck

- Links: https://github.com/rundeck/rundeck ·
  https://docs.rundeck.com/docs/manual/08-activity.html
- License: Apache-2.0 (OSS edition). Cost: free self-hosted; **commercial editions
  are paid** — the Activity docs label queued-job support "Job Queue (Commercial)"
  (fetched 2026-12-16).
- Last release: v6.4.0, 2026-12-09. Maturity: 6,396 stars, 993 forks.
- Safe-command evidence: the Activity page is the stored execution history for
  commands and jobs, filterable by time and status (QUEUED/RUNNING/SUCCEEDED/ABORTED),
  and job queuing runs one execution at a time in creation order (activity docs,
  fetched 2026-12-16).
- Fit: a job-runner pattern worth copying at small scale (one-at-a-time queue,
  visible history), but it is a server product for operations teams. Last because the
  world needs in-app commands, not a runbook service, and its best features sit in
  the paid edition.

## Pattern map (what to copy from whom)

| Need | Best source found | Copies as |
|---|---|---|
| Dry-run / preview that cannot mutate | Kubernetes dry-run guarantee (rank 6) | `preview(id, args)` renders the exact line, executes nothing — already the moves shape |
| Audit log | Kubernetes audit levels (6); Temporal downloadable Event History (5); Rundeck Activity (10) | One append-only JSONL line per issued/refused command, written by the Rust executor |
| Undo | Moves inverse-id pairing (internal); Yjs selective undo (2); Temporal Reset (5) | `undo` field per move; snapshot libraries (3, 4) are the wrong shape here |
| Confirm only dangerous classes | Argo CD `Prune=confirm` (7) | Confirm step only for money / secrets / live trading process; routine moves never prompt |
| Permissions gate | Tauri capabilities (1); Backstage policy caveat (9) | Deny-by-default capability per window, switched on from day one |
| Command queue UX | OpenRA shift-queue/cancel (8); Rundeck one-at-a-time queue (10) | Visible queue in the world UI; cancel before execution |
| Rate limit | Kubernetes audit-webhook throttle qps (6); Temporal per-action pricing (5) | Per-command throttle in the Rust handler — no ranked candidate ships one for a desktop frontend; this layer is own code in the later build |

## Recommended pick

**Pick: Tauri 2 commands + capabilities as the only issuance gate, with the moves
registry pattern (preview / undo / hardLine) ported beside it and a Rust-side executor
that writes the audit line, enforces the confirm tier and throttles per command.**
Evidence:

- It is the stack already chosen for the Suite — Tauri 2, Svelte 5.57, three.js 0.186
  (`world_lab/README.md:12-13`) — so the gate adds no server, service or cluster
  process on the Windows laptop, unlike ranks 5-10.
- Capabilities grant or deny permissions per window/webview and can be scoped to the
  `windows` platform, with the API reachable only by bundled code by default
  (capabilities page, last updated 2026-11-05; calling-rust page last updated
  2026-12-09) — a deny-by-default boundary at exactly the UI-to-system seam.
- The semantics already exist and are tested: the moves prototype previews exact
  command lines, refuses the four hard lines before rendering, pairs undo inverses,
  and executes nothing (`world_lab/pieces/moves/README.md:65-91,109-134`); only the
  audit line is deferred to the executor (`:170-173`).
- Every embeddable alternative forces a state-model migration and still lacks the
  other layers: Yjs undo lives only inside a Y.Doc (rank 2), Zundo needs a zustand
  store in a Svelte app (rank 3), Automerge v3.5.0 ships no undo API at all (rank 4),
  and none of ranks 2-4 supplies preview, audit, confirm or rate limiting.
- Maturity inside the freshness window: `tauri-v2.13.1` released 2026-12-12, repo
  pushed 2026-12-16, 113,684 stars (GitHub API, read 2026-12-16).

What the later build does with the pick (this row installs nothing): port the frozen
moves registry into the Suite frontend; add one `#[tauri::command]` per move behind a
single capability; make the Rust executor append one JSONL audit line per
preview/issue/refusal, run argv arrays with no shell, confirm only the money /
secrets / live-trading tier, and throttle per move. Borrow the dry-run guarantee
wording from rank 6 and the confirm-only-the-destructive-class rule from rank 7.

## Searches made

The dedicated web-search tool returned "Web search cancelled" on every attempt in this
run (2026-12-16), so searches were run by fetching search-result pages directly.
Six distinct searches:

1. `Tauri 2 commands capabilities permissions documentation` — DuckDuckGo HTML, HTTP 200.
2. `Yjs UndoManager automerge undoableChange javascript undo` — DuckDuckGo HTML, HTTP 200.
3. `Kubernetes dryRun audit log api concepts documentation` — DuckDuckGo HTML, HTTP 200.
4. `Temporal UI workflow reset signal event history documentation` — DuckDuckGo HTML,
   HTTP 202 (bot challenge page); evidence for this candidate was taken from the
   official docs fetch instead.
5. `Automerge undoableChange javascript undo documentation` — Bing, HTTP 200
   (16,500 results shown).
6. `Rundeck activity execution history audit documentation` — Bing, HTTP 200
   (22,300 results shown).

## History (deciding releases outside the freshness window)

Freshness window for vendor/API subjects: sources since 2026-10-16. These release
dates fall outside it and are stated as measured, with maintenance shown by the
2026-12-16 push dates:

- Yjs v13.6.33, 2026-09-23 (pushed 2026-12-14).
- Automerge js/automerge-3.5.0, 2026-09-16 (pushed 2026-12-15).
- Zundo v2.3.0, 2024-11-17 (pushed 2026-01-30) — the oldest release in the ranking,
  one reason it sits at rank 3 despite shipping working undo.
- OpenRA release-20250330, 2025-03-30 (pushed 2026-11-22).

Everything else deciding this ranking (Tauri v2.13.1 2026-12-12, Temporal server
v1.32.3 2026-12-07, Kubernetes v1.37.4 2026-12-09, Argo CD v3.6.7 2026-12-15,
Backstage v1.58.0 2026-12-15, Rundeck v6.4.0 2026-12-09, and all GitHub API reads)
falls inside the window.

## Sources

Every source below was fetched in this run on 2026-12-16; URLs and HTTP statuses are
listed in full under "Links opened". Release dates and push dates quoted per candidate
were read from the GitHub API on 2026-12-16.

- Tauri 2 commands guide and capabilities docs — accessed 2026-12-16.
- Tauri, Yjs, Zundo, Automerge, Temporal, Kubernetes, Argo CD, OpenRA, Backstage and
  Rundeck repositories and latest releases (GitHub API) — accessed 2026-12-16.
- Yjs UndoManager docs and Yjs LICENSE file — accessed 2026-12-16.
- Automerge 3.5.0 type declarations (undo-API check) — accessed 2026-12-16.
- Temporal Web UI docs and Temporal pricing page — accessed 2026-12-16.
- Kubernetes API concepts, audit and Dashboard docs — accessed 2026-12-16.
- Argo CD sync-options docs — accessed 2026-12-16.
- Backstage permissions overview — accessed 2026-12-16.
- Rundeck Activity docs — accessed 2026-12-16.
- OpenRA hotkeys wiki — accessed 2026-12-16.
- DuckDuckGo HTML and Bing search-result pages (6 searches) — accessed 2026-12-16.
- Internal prior work: `world_lab/README.md`, `world_lab/pieces/moves/README.md` —
  read in this checkout, 2026-12-16.

## Links opened (every link fetched in this run, with HTTP status)

Status measured in this run on 2026-12-16. Navigation/chrome hrefs inside fetched
pages are not listed; every URL deliberately fetched for evidence is. The GitHub API
reads supplied stars, forks, license fields, push dates and release dates.

Candidate and docs pages (29 links, all HTTP 200):

- https://github.com/tauri-apps/tauri — 200
- https://v2.tauri.app/develop/calling-rust/ — 200
- https://v2.tauri.app/security/capabilities/ — 200
- https://github.com/yjs/yjs — 200
- https://docs.yjs.dev/api/undo-manager — 200
- https://github.com/charkour/zundo — 200
- https://github.com/automerge/automerge — 200
- https://automerge.org/ — 200
- https://github.com/temporalio/temporal — 200
- https://github.com/temporalio/ui — 200
- https://docs.temporal.io/web-ui — 200
- https://temporal.io/pricing — 200
- https://github.com/kubernetes/kubernetes — 200
- https://kubernetes.io/docs/reference/using-api/api-concepts/ — 200
- https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/ — 200
- https://kubernetes.io/docs/tasks/access-application-cluster/web-ui-dashboard/ — 200
- https://github.com/argoproj/argo-cd — 200
- https://argo-cd.readthedocs.io/en/stable/user-guide/sync-options/ — 200
- https://github.com/OpenRA/OpenRA — 200
- https://github.com/OpenRA/OpenRA/wiki/Hotkeys — 200
- https://github.com/backstage/backstage — 200
- https://backstage.io/docs/permissions/overview/ — 200
- https://github.com/rundeck/rundeck — 200
- https://docs.rundeck.com/docs/manual/08-activity.html — 200
- https://unpkg.com/@automerge/automerge/dist/implementation.d.ts — 200
- https://unpkg.com/@automerge/automerge/dist/index.d.ts — 200
- https://raw.githubusercontent.com/automerge/automerge/main/README.md — 200
- https://raw.githubusercontent.com/yjs/yjs/main/LICENSE — 200
- https://automerge.org/automerge/automerge/ — 200

GitHub API reads (24 links, all HTTP 200) — for each repo below, both the repo
endpoint and its `/releases/latest` endpoint returned 200:

- https://api.github.com/repos/tauri-apps/tauri (+ /releases/latest) — 200
- https://api.github.com/repos/yjs/yjs (+ /releases/latest) — 200
- https://api.github.com/repos/automerge/automerge (+ /releases/latest) — 200
- https://api.github.com/repos/temporalio/temporal (+ /releases/latest) — 200
- https://api.github.com/repos/temporalio/ui (+ /releases/latest) — 200
- https://api.github.com/repos/kubernetes/kubernetes (+ /releases/latest) — 200
- https://api.github.com/repos/argoproj/argo-cd (+ /releases/latest) — 200
- https://api.github.com/repos/backstage/backstage (+ /releases/latest) — 200
- https://api.github.com/repos/rundeck/rundeck (+ /releases/latest) — 200
- https://api.github.com/repos/OpenRA/OpenRA (+ /releases/latest) — 200
- https://api.github.com/repos/charkour/zundo (+ /releases/latest) — 200
- https://api.github.com/repos/yjs/yjs/license — 200
- https://api.github.com/repos/tauri-apps/tauri/releases?per_page=100 — 200

Search pages (6 links):

- https://html.duckduckgo.com/html/?q=Tauri+2+commands+capabilities+permissions+documentation — 200
- https://html.duckduckgo.com/html/?q=Yjs+UndoManager+automerge+undoableChange+javascript+undo — 200
- https://html.duckduckgo.com/html/?q=Kubernetes+dryRun+audit+log+api+concepts+documentation — 200
- https://html.duckduckgo.com/html/?q=Temporal+UI+workflow+reset+signal+event+history+documentation — 202
- https://www.bing.com/search?q=Automerge+undoableChange+javascript+undo+documentation — 200
- https://www.bing.com/search?q=Rundeck+activity+execution+history+audit+documentation — 200

Dead ends (fetched, not used as evidence):

- https://automerge.org/automerge/automerge/functions/undoableChange.html — 404
  (typedoc guess; the JS API docs live elsewhere, and the v3.5.0 type declarations
  fetched from unpkg above are the evidence used for rank 4).
- https://www.npmjs.com/package/@automerge/automerge — 403 (bot wall; evidence taken
  from the unpkg type declarations instead).

Total distinct links opened in this run: 61 (29 + 24 + 6 + 2).

## CHECK

`python3 -m pytest -q` — **6150 passed, 4 skipped, 868 xfailed, 2 warnings in
380.15s**, run 2026-12-16 in this worktree. Extra gate run the same day:
`python3 tools/study_freshness_check.py studies/hunt-world-a6-runner.md` —
`dated=14 oldest=2026-12-16 reference=2026-12-16`, exit 0.
