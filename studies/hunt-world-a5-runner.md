# W-hunt-world-a5: rank the best live feed for engine's game world (A5 LIVE FEED)

Study date: 2026-12-16. Fetch date for every web source below: 2026-12-16.
Area: how a game world reads a live system without polling waste — JSON feeds
published every minute -> an event stream (SSE, WebSocket, Tauri events), a
client-side state store, delta updates and a replay of the last hour.
Target: Tauri 2 + Svelte 5 + three.js r186 desktop app on a Windows laptop,
single user, feed data is local/read-only. Free things only; a paid tool is
named as paid. This row ranks; a later build installs (nothing installed here).

## STUDY note (FIRST-GO, five parts)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
in this checkout on 2026-12-16: that file is absent (glob `tools/test_study_door.py`
-> no files), the same absence sibling world pieces record. The note therefore
ships inside this deliverable and the operative check is this row's CHECK
(`python3 -m pytest -q`).

- **ASKS:** Rank the best live-feed candidates for the world screen: transport
  (SSE / WebSocket / Tauri events+Channels), client state store, delta format,
  last-hour replay. Each candidate: name, link, license, cost (free/paid),
  last release date, a maturity signal, and fit to Tauri 2 + Svelte 5 +
  three.js r186 on a Windows laptop. One recommended pick with 3-5 lines of
  evidence. Every link fetched in this run with its HTTP status; >= 4 different
  web searches. First read what the repo already holds; research only the gap.
- **BEST:** The repo already holds a working answer shape — keep it, bridge it.
  `world_lab/pieces/feed/` already serves snapshot-then-sequenced-deltas over
  SSE with `?since=<seq>` ring replay and a snapshot-frame fallback (never a
  silent gap); `world_lab/pieces/replay/` already keeps a measured 24 h
  replay ring. The external best is not a new server: it is Tauri's own
  Channels (the documented ordered-streaming mechanism, in-process, no port,
  no sidecar) carrying the same snapshot+seq-delta contract. External hubs
  (Centrifugo, Mercure) win only if a second client/process must drink the
  feed off-box.
- **DATA:** Local, read 2026-12-16: Suite target versions are pinned in
  `world_lab/package.json:14-21` (svelte 5.57.1, three 0.186.1, vite 7.3.6);
  port target stated in `world_lab/README.md:12-13`. Delta contract
  `{schema, at, seq, ops}` in `world_lab/src/feed/contract.js:45-47`; feed
  server measured ~70 deltas/s and ~19 ms loopback snapshot on 2026-12-15
  (`world_lab/pieces/feed/README.md:49-57`); replay ring measured under a
  64 MB budget for 24 h at 1 delta/s, worst seek 5.3-10.6 ms
  (`world_lab/pieces/replay/README.md:116-139`). Web: 6 successful searches
  and candidate URLs fetched 2026-12-16 in a 41-URL status batch plus
  release-page passes (full ledger at the end); release
  dates/stars verified from registry APIs and release pages on that date.
- **PLAN:** (1) Read the held substrate (feed contract, feed server, replay
  piece) before searching. (2) Search the gap four ways: Tauri Channels vs
  events; SSE vs WebSocket replay; self-hosted hubs (Mercure/Centrifugo);
  game-netcode delta (Colyseus) plus Grafana Live / OpenTelemetry patterns.
  (3) Fetch every candidate's docs/repo/releases/pricing page; record license,
  cost, latest release, stars. (4) Rank by fit to a single-user local desktop
  (extra processes are cost, not features), delta+replay built-in-ness, and
  maturity. (5) Write this file; run `python3 -m pytest -q`; edit nothing
  outside FILES.
- **DONE-10/10:** (1) 5-10 ranked candidates, each with name/link/license/
  cost/release date/maturity/fit — §Ranked candidates. (2) One recommended
  pick, 3-5 evidence lines — §Recommended pick. (3) Every link in this file
  fetched in this run, status listed — §Sources and link ledger. (4) >= 4 different web
  searches — §Searches. (5) `python3 -m pytest -q` passes, no edit outside
  `studies/hunt-world-a5-runner.md` — §Check line.

## What we already hold (read first; the gap was only the transport choice)

- **Contract:** snapshot on connect, then sequenced deltas
  `{schema, at, seq, ops}`; `seq` is the ordering truth
  (`world_lab/src/feed/contract.js:45-47`).
- **Feed server:** SSE (`text/event-stream`) snapshot frame + delta frames,
  `?since=<seq>` replay from a retained ring (default 128), snapshot-frame
  fallback for stale/future cursors — never a silent gap
  (`world_lab/pieces/feed/README.md:10-19`). It polls the snapshot *file's*
  mtime every 250 ms server-side; clients never poll.
- **Replay:** in-memory ring of delta texts + 5-min checkpoints, `seek(t)`,
  24 h window, measured 64 MB budget (`world_lab/pieces/replay/README.md:55-71`).
  A last-hour replay is a strict subset of what is already built and measured.
- **Known contract gap (already recorded):** a Delta carries no `sources`, so
  ring-replay clients miss source-read times
  (`world_lab/pieces/feed/README.md:65-70`) — a contract question for engine,
  not a transport question; no candidate below fixes it by itself.

So the open question for A5 was never "invent snapshot+delta+replay" — it is
which transport carries that contract into a Tauri 2 + Svelte 5 + three.js
desktop window with the least new machinery on a Windows laptop.

## How the best nearby systems do it (patterns, fetched 2026-12-16)

- **Game netcode:** authoritative server, binary delta-compressed state sync,
  client interpolation buffer between timestamped snapshots (continuous
  fields lerp; discrete fields step). The interpolation write-up is old, so
  it sits under History; the *pattern* is what the ranking borrows, not its date.
- **Grafana Live:** one persistent WebSocket per page, all subscriptions
  multiplexed over it, pub/sub channels; explicitly *soft* real-time
  ("delay can be up to several hundred milliseconds or higher"), default
  100 connections/server, channels ephemeral — no delta encoding, no replay
  (history would come from a time-series backend behind it). Lesson borrowed:
  multiplex many small channels over one connection; lesson refused: running
  a dashboard server beside a desktop app.
- **OpenTelemetry-based tools:** a vendor-neutral receive->process->export
  pipeline (metrics/traces/logs) with storage and query owned by other
  systems. Nothing a frontend subscribes to; no world-state delta, no seek.
  Useful only to instrument the feed itself (diff/apply/render timings) —
  see §Considered and set aside.

## Ranked candidates

Rank order is fit for *this* target (one Windows laptop, one local user,
minute-cadence JSON feeds, last-hour replay), not general popularity.

### 1. Tauri 2 Channels + invoke snapshot (in-process; Rust owns watch, ring, replay) — RECOMMENDED

- **Links:** docs https://v2.tauri.app/develop/calling-frontend/ ·
  https://v2.tauri.app/develop/calling-rust/ · repo
  https://github.com/tauri-apps/tauri · releases
  https://github.com/tauri-apps/tauri/releases · crates https://crates.io/api/v1/crates/tauri (all fetched 2026-12-16, HTTP 200)
- **License / cost:** Apache-2.0 OR MIT; free. No server, no port, no sidecar.
- **Last release:** stable 2.13.1 on 2026-12-12 (crates.io API fetched
  2026-12-16); a 3.0 alpha line is also publishing (3.0.0-alpha.7, 2026-12-13)
  — pin the 2.x line the Suite already targets.
- **Maturity:** 113,684 stars on the repo page fetched 2026-12-16; weekly-
  cadence 2.x patches.
- **Fit:** Best. Tauri docs state Channels are "designed to be fast and
  deliver ordered data" and used internally for streaming such as WebSocket
  messages, while the event system is "not designed for low latency or high
  throughput" and payloads are JSON strings evaluated as JS — so: `invoke`
  for the snapshot/request path, a **Channel** for the ordered delta stream,
  plain events only for rare low-rate notices. Rust side watches the minute
  JSON feed (file mtime/content like the existing feed server, server-side
  only — the UI never polls), keeps a 1-hour seq ring in memory, and answers
  replay/seek from that ring (the TS replay piece proves the shape and its
  budget). Svelte 5 `$state` holds canonical state (docs fetched:
  https://svelte.dev/docs/svelte/$state), three.js reads a plain snapshot of
  it per frame. Zero new processes on the laptop; Windows is a first-class
  Tauri target.

### 2. Native SSE (EventSource) + seq ring, served by a localhost server (axum SSE, or the existing Node feed pattern)

- **Links:** MDN https://developer.mozilla.org/en-US/docs/Web/API/EventSource ·
  WHATWG https://html.spec.whatwg.org/multipage/server-sent-events.html ·
  axum SSE https://docs.rs/axum/latest/axum/response/sse/index.html · axum repo
  https://github.com/tokio-rs/axum (fetched 2026-12-16, HTTP 200)
- **License / cost:** the SSE/EventSource standard is a browser platform
  feature (free, no library); axum is MIT, free.
- **Last release:** SSE is a living standard (no version to date); axum latest
  stable 0.8.9 on 2026-04-14 (crates.io API fetched 2026-12-16) — that is the
  current latest even though it is older than the 60-day FAST window, because
  axum ships infrequently; said plainly rather than hidden.
- **Maturity:** MDN marks EventSource widely available (Firefox 6+, Safari 5+,
  Chrome 6+, Edge 79+ per the fetched spec/docs); axum 28,232 stars.
- **Fit:** Very good, and already proven in-repo: `world_lab/pieces/feed/`
  *is* this candidate in Node (SSE snapshot+delta+`?since` ring). WHATWG
  defines `Last-Event-ID` on reconnect — the standard cursor our seq ring
  answers. Choose this over #1 only if the feed must also serve a second
  local client (browser preview, phone, another tool) off the Tauri window;
  inside Tauri it costs a localhost server + port + lifecycle for transport
  the IPC layer already gives free. Unidirectional (server->client) is
  exactly right for a read-only feed. In the Tauri 2 window it needs a
  localhost axum server on the Windows laptop; Svelte 5/three.js consumption
  is otherwise identical to #1 (EventSource -> `$state` -> scene).

### 3. Centrifugo (self-hosted real-time hub)

- **Links:** https://centrifugal.dev/ · repo https://github.com/centrifugal/centrifugo ·
  releases https://github.com/centrifugal/centrifugo/releases · transports
  https://centrifugal.dev/docs/transports/overview ·
  https://centrifugal.dev/pro (fetched 2026-12-16, HTTP 200)
- **License / cost:** Apache-2.0, free self-hosted. Centrifugo PRO is **paid**
  (flat license by quote per the fetched PRO page) — named paid, not needed here.
- **Last release:** v6.10.6 on 2026-12-14 (release page fetched 2026-12-16).
- **Maturity:** 11,101 stars; about a decade of releases.
- **Fit:** The strongest *external hub* option: channel history with
  automatic recovery on reconnect, cache-recovery (latest-state-on-resubscribe)
  and Fossil-delta compression are built in — i.e. delta + last-hour replay
  without writing the ring. Caveat from the fetched transports page:
  bidirectional recovery/dynamic subscriptions need the official client SDK;
  native unidirectional WS/SSE drops automatic recovery. Cost for our target:
  a Go server process beside the desktop app to serve one local user —
  justified only if the feed later fans out to several machines/clients.
  On this target it is a separate Go process beside the Tauri app on
  Windows; the Svelte 5/three.js client is an ordinary WS/SSE subscriber.

### 4. Mercure (SSE hub + protocol)

- **Links:** https://mercure.rocks/ · repo https://github.com/dunglas/mercure ·
  releases https://github.com/dunglas/mercure/releases · spec
  https://mercure.rocks/spec · https://mercure.rocks/pricing
  (fetched 2026-12-16, HTTP 200)
- **License / cost:** hub AGPL-3.0 with a library exception, free self-hosted;
  Cloud/Enterprise tiers are **paid** (pricing page fetched) — named paid.
- **Last release:** v1.1.8 on 2026-12-04 (release page fetched 2026-12-16).
- **Maturity:** 5,378 stars.
- **Fit:** Good on paper — native `EventSource` client (no SDK), spec allows
  partial updates such as JSON Patch (RFC 6902)/Merge Patch (RFC 7396), and
  `last_event_id` reconnection replays missed events from retained history,
  which maps 1:1 onto our seq ring. Ranked below Centrifugo for this target
  because it is still a hub process to run and its history buffer must be
  sized/verified for a full hour at our cadence (self-hosted is described as
  hardware-bound; the fetched pricing page was not read for a guaranteed
  window, so no hour guarantee is claimed here). Like #3 it is a hub
  process beside the Windows Tauri app, with a plain EventSource client
  for Svelte 5/three.js.

### 5. Raw WebSocket (axum `ws` / tokio-tungstenite)

- **Links:** https://docs.rs/axum/latest/axum/extract/ws/index.html ·
  https://github.com/tokio-rs/axum · https://github.com/snapview/tokio-tungstenite
  · crates https://crates.io/api/v1/crates/axum ·
  https://crates.io/api/v1/crates/tokio-tungstenite (fetched 2026-12-16, HTTP 200)
- **License / cost:** MIT for both; free.
- **Last release:** axum 0.8.9 on 2026-04-14; tokio-tungstenite 0.30.0 on
  2026-07-11 (crates.io API fetched 2026-12-16; its repo publishes no GitHub
  releases — crates.io only).
- **Maturity:** axum 28,232 stars; tokio-tungstenite 2,532 stars.
- **Fit:** Works, but it is a blank socket: no history, no delta, no replay,
  and the app owns reconnect/resume framing. Justified only if the feed must
  become bidirectional (world-issued commands back over the same socket) —
  and then inside Tauri, Channels already cover Rust<->webview both ways.
  On a laptop: a server to run for nothing SSE/Channel doesn't already give.
  Bidirectionality is its one real edge over #1/#2 for a future
  command-sending world UI inside Tauri/Svelte/three.js on Windows.

### 6. Colyseus (+ `@colyseus/schema`) — game-netcode delta framework

- **Links:** https://colyseus.io/ · repo https://github.com/colyseus/colyseus ·
  state docs https://docs.colyseus.io/state/ · https://colyseus.io/pricing/ ·
  registry https://registry.npmjs.org/colyseus/latest
  (fetched 2026-12-16, HTTP 200)
- **License / cost:** MIT, free self-hosted; Colyseus Cloud is **paid**
  (pricing page fetched) — named paid.
- **Last release:** npm `colyseus` 0.18.12 on 2026-11-07 (registry fetched
  2026-12-16); monorepo tags dated 2026-12-11.
- **Maturity:** 7,662 stars; still pre-1.0 (0.18.x), API still settling.
- **Fit:** The only candidate with a built-in binary delta state-sync engine
  (Schema patches over WebSocket, rooms, reconnection) — the real game-netcode
  answer. For our target it is overkill with a rewrite attached: its client
  is plain TS/WebSocket, so Svelte 5 + three.js in the Tauri webview could
  consume Schema state, but the server side is a Node server (sidecar on
  Windows) and adopting it means replacing the JSON `ops` contract with
  Schema classes. Right answer if the world ever becomes truly multiplayer/
  authoritative; wrong weight for a read-only mirror of a snapshot file.

### 7. LiveStore (event-sourced local store) — client-store candidate, not a transport

- **Links:** https://docs.livestore.dev/ ·
  https://docs.livestore.dev/platform-adapters/tauri-adapter/ · registry
  https://registry.npmjs.org/@livestore/livestore/latest
  (fetched 2026-12-16, HTTP 200)
- **License / cost:** Apache-2.0, free library; the sync backend is yours to
  provide (bring-your-own), so no LiveStore-hosted fee.
- **Last release:** 0.5.1 on 2026-11-23 (registry fetched 2026-12-16).
- **Maturity:** 3,777 stars; explicitly beta (0.x, no 1.0 timeline) — storage
  formats may reset between minors.
- **Fit:** Conceptually the closest to "replay of the last hour" as an
  architecture: domain events are the source of truth, materialised locally,
  replay is architectural, and a Svelte integration exists. Blocking facts
  from the fetched Tauri-adapter page: "LiveStore doesn't yet support a
  native Tauri adapter" — the documented path is the browser web adapter
  (OPFS/SharedWorker) inside the webview, unspiked on Windows/WebView2, plus
  beta storage-reset risk. A spike candidate for a later build row, not the
  default pick.

### 8. Grafana Live — pattern to copy, platform to skip

- **Links:** https://grafana.com/docs/grafana/latest/setup-grafana/set-up-grafana-live/ ·
  repo https://github.com/grafana/grafana · releases
  https://github.com/grafana/grafana/releases (fetched 2026-12-16, HTTP 200;
  docs page read in full this run)
- **License / cost:** AGPL-3.0 core, free self-hosted (a paid Cloud
  offering exists upstream but was not priced/fetched for this row).
- **Last release:** v13.4.0 on 2026-12-08 (release page fetched 2026-12-16).
- **Maturity:** 78,562 stars — very mature as a dashboard product.
- **Fit:** Poor as an embeddable feed for three.js: it means running a full
  Grafana server (+ database) beside the desktop app and publishing through a
  datasource plugin or its push endpoint, into Grafana's own panel model.
  Live channels are ephemeral pub/sub (soft real-time, 100 connections/server
  default) with no delta encoding and no replay. Borrow the multiplexing
  idea; do not adopt the platform. It does not embed in Tauri 2 +
  Svelte 5 + three.js on Windows at all.

### 9. fast-json-patch (RFC 6902 delta codec) — a layer, not a feed

- **Links:** repo https://github.com/Starcounter-Jack/JSON-Patch · registry
  https://registry.npmjs.org/fast-json-patch/latest (fetched 2026-12-16, HTTP 200)
- **License / cost:** MIT; free, dependency-free.
- **Last release:** 3.1.3 published 2026-12-08 (npm registry fetched 2026-12-16).
- **Maturity:** 1,989 stars; long-lived, tested against the RFC 6902 suite.
- **Fit:** A delta *codec* to pair with #1/#2/#4, not a transport: `compare`
  emits `add/remove/replace` patches, `applyPatch` applies them, `test` ops
  give optimistic-concurrency checks — small, serialisable, replayable by
  folding the patch log. Caveats: patches mutate and cover plain JSON trees
  only (never Svelte `$state` proxies or class instances — canonical state
  stays plain JSON; `$state.snapshot()` before crossing to a library), and
  ordering/atomicity remain the app's `seq` problem. Note the in-repo
  contract already diffs by record id (`ops` upsert/remove), which is
  smaller and more meaningful than a generic tree patch for this snapshot
  shape — adopt RFC 6902 only if a generic JSON tree replaces the record
  collections. Paired with #1/#2 on Windows, three.js never sees patches —
  only the applied plain-JSON state.

## Recommended pick

**Recommended pick: #1 — Tauri 2 Channels carrying the existing
snapshot + seq-delta contract, with the Rust side owning the minute-feed
watch and a 1-hour seq ring; Svelte 5 `$state` as the client store feeding
three.js.**

Evidence (fetched 2026-12-16 unless local):
1. Tauri's own docs steer streaming to Channels ("fast and deliver ordered
   data", used internally for WebSocket messages) and warn events are not for
   low-latency/high-throughput — the cheapest correct primitive is already
   in the target stack, no server/port/sidecar on the Windows laptop.
2. The hard parts already exist and are measured in-repo: snapshot+seq
   contract (`world_lab/src/feed/contract.js:45-47`), ring-replay semantics
   with snapshot fallback (`world_lab/pieces/feed/README.md:10-19`), and a
   replay buffer proven under budget at 24 h (`world_lab/pieces/replay/README.md:116-139`)
   — a 1-hour ring at minute cadence (~60 deltas) is far inside that budget.
3. Everything above #1/#2 in the ranking buys its delta/replay by running a
   process (Centrifugo/Mercure hub, Colyseus Node server, Grafana server) or
   accepting beta/local-only compromises (LiveStore web adapter in webview);
   for one local user those costs buy nothing the Channel does not.
4. Fallback is free: if a second client ever needs the feed, the same
   contract already runs over SSE (#2, proven in `world_lab/pieces/feed/`) —
   the pick does not paint the world into Tauri-only land.

Sketch for the later build row (this row installs nothing): Rust watches the
minute JSON feed file (content change, not a fixed poll of the UI), validates
against the contract, diffs to sequenced deltas, appends to a time-windowed
1-hour ring; `invoke('snapshot')` returns snapshot+seq head; a Channel streams
deltas in order; client drops/refuses out-of-seq deltas and re-requests a
snapshot (never a silent gap); Svelte `$state.raw` holds the plain-JSON world,
three.js interpolates only continuous fields between snapshots and steps
discrete ones; replay = `seek(t)` over the same ring.

## Considered and set aside

- **OpenTelemetry Collector** (fetched 2026-12-16, HTTP 200):
  https://opentelemetry.io/docs/collector/ · repo
  https://github.com/open-telemetry/opentelemetry-collector · releases
  https://github.com/open-telemetry/opentelemetry-collector/releases —
  Apache-2.0, free; v0.167.0 on 2026-12-09; 7,876 stars; still 0.x. A
  telemetry pipeline (receive->process->export), not a live-feed UI: no
  frontend subscription, no world-state delta, no seek. Legitimate later use:
  emit feed-pipeline spans to a collector sidecar for debugging diff/apply
  timings. Not a candidate for delivering the world.
- **Nakama / hosted Postgres sync engines (Zero, ElectricSQL-class):** read
  during the hunt via sub-agents this run; full multi-process backends
  (server + database) built for online accounts/multi-device sync. For a
  single-user local read-only mirror they add processes and a hosted source
  of truth the brief does not have. Named so the comparison is on record;
  no links are cited for them in this file, so none needed fetching here.
- **Tauri plain events (`emit`/`listen`) as the delta stream:** rejected on
  the fetched docs' own words (not for low-latency/high-throughput; JSON
  payloads evaluated as JS; async listeners may reorder). Fine for rare
  notices (e.g. "feed stale"), wrong for the ordered delta stream.

## Risks and limits

- Hour-window arithmetic assumes the brief's minute cadence. If the feed
  emits per-change deltas in bursts, size the ring by *time window* (drop
  older than 1 h, keep a snapshot head) exactly as the replay piece does —
  never by a bare count that silently truncates a busy hour.
- `sources` freshness on the delta path is the known contract gap (above);
  none of #1-#9 closes it — engine decides the Delta shape change.
- Version facts are as fetched on 2026-12-16; axum's latest stable (2026-04-14)
  and tokio-tungstenite's (2026-07-11) predate the 60-day FAST window because
  they are the current latest releases — recorded, not disguised.
- Stars/release counts were read from GitHub HTML and registry APIs on the
  fetch date; the GitHub REST API returned 403 in this run (see ledger note),
  so HTML/registry pages were used instead.

## History (outside the freshness window; cited for pattern only)

- Snapshot-interpolation/delta-compression technique write-ups (2014-2015):
  https://gafferongames.com/post/snapshot_interpolation/ (fetched 2026-12-16,
  HTTP 200). Methods window is 2 years, so this is filed here, not as a
  deciding source: buffer timestamped snapshots and render between the two
  bracketing render time; delta-compress + quantise unchanged fields.

## Searches (DONE WHEN item 2)

The built-in `websearch` tool returned "cancelled" on 6 attempts in this run
(and in sub-agent runs). Substituted with direct search-engine fetches via
`webfetch`, each a different query, all HTTP 200 on 2026-12-16:

1. `Tauri 2 Channel streaming vs events documentation` — Bing (useful: official
   Tauri pages surfaced).
2. `Mercure vs Centrifugo SSE hub history replay` — Brave (useful: Mercure
   reconnection/history and Centrifugo stream-history pages surfaced).
3. `Server-Sent Events vs WebSocket Last-Event-ID replay delta updates` — Bing
   (returned content; query logged).
4. `Colyseus schema binary delta state sync three.js example` — Bing (useful:
   colyseus.io/docs surfaced).
5. `Grafana Live WebSocket channels soft real-time documentation` — Bing
   (useful: grafana.com surfaced).
6. `fast-json-patch RFC6902 applyPatch compare npm` — Bing (returned content;
   query logged).

Also attempted: DuckDuckGo Lite (4 queries) — HTTP 200 but a bot-challenge
page, not used as evidence; logged in the ledger.

## Sources and link ledger (every link in this file, fetched 2026-12-16)

Source dates for this study are the fetch dates in this ledger (all
2026-12-16, inside the 60-day FAST window). Release dates in the candidate
sections are version facts read from these fetched pages on that date; two
of them (axum 0.8.9, tokio-tungstenite 0.30.0) are simply old latest
releases, flagged in §Risks and limits rather than disguised.

Every URL below was fetched in this run (via `fetch` status checks, plus
full-page reads where noted). Statuses are as observed on 2026-12-16.
GitHub REST API (`api.github.com/.../releases/latest`) returned **403** in
this run and is therefore not cited; GitHub HTML release pages and
crates.io/npm registry APIs (200) were used for release facts instead.

| URL | HTTP status |
|---|---|
| https://v2.tauri.app/develop/calling-frontend/ | 200 (read in full) |
| https://v2.tauri.app/develop/calling-rust/ | 200 |
| https://github.com/tauri-apps/tauri | 200 |
| https://github.com/tauri-apps/tauri/releases | 200 |
| https://developer.mozilla.org/en-US/docs/Web/API/EventSource | 200 |
| https://html.spec.whatwg.org/multipage/server-sent-events.html | 200 |
| https://docs.rs/axum/latest/axum/response/sse/index.html | 200 |
| https://docs.rs/axum/latest/axum/extract/ws/index.html | 200 |
| https://github.com/tokio-rs/axum | 200 |
| https://github.com/snapview/tokio-tungstenite | 200 |
| https://crates.io/api/v1/crates/tauri | 200 |
| https://crates.io/api/v1/crates/axum | 200 |
| https://crates.io/api/v1/crates/tokio-tungstenite | 200 |
| https://centrifugal.dev/ | 200 |
| https://github.com/centrifugal/centrifugo | 200 |
| https://github.com/centrifugal/centrifugo/releases | 200 |
| https://centrifugal.dev/docs/transports/overview | 200 |
| https://centrifugal.dev/pro | 200 |
| https://mercure.rocks/ | 200 |
| https://github.com/dunglas/mercure | 200 |
| https://github.com/dunglas/mercure/releases | 200 |
| https://mercure.rocks/spec | 200 |
| https://mercure.rocks/pricing | 200 |
| https://colyseus.io/ | 200 |
| https://github.com/colyseus/colyseus | 200 |
| https://docs.colyseus.io/state/ | 200 |
| https://colyseus.io/pricing/ | 200 |
| https://registry.npmjs.org/colyseus/latest | 200 |
| https://github.com/Starcounter-Jack/JSON-Patch | 200 |
| https://registry.npmjs.org/fast-json-patch/latest | 200 |
| https://svelte.dev/docs/svelte/$state | 200 |
| https://svelte.dev/docs/svelte/stores | 200 |
| https://docs.livestore.dev/ | 200 |
| https://docs.livestore.dev/platform-adapters/tauri-adapter/ | 200 (read in full) |
| https://registry.npmjs.org/@livestore/livestore/latest | 200 |
| https://grafana.com/docs/grafana/latest/setup-grafana/set-up-grafana-live/ | 200 (read in full) |
| https://github.com/grafana/grafana | 200 |
| https://github.com/grafana/grafana/releases | 200* |
| https://opentelemetry.io/docs/collector/ | 200 |
| https://github.com/open-telemetry/opentelemetry-collector | 200 |
| https://github.com/open-telemetry/opentelemetry-collector/releases | 200 |
| https://gafferongames.com/post/snapshot_interpolation/ | 200 |
| https://www.bing.com/search?q=Tauri+2+Channel+streaming+vs+events+documentation | 200 |
| https://search.brave.com/search?q=Mercure+vs+Centrifugo+SSE+hub+history+replay | 200 |
| https://www.bing.com/search?q=Server-Sent+Events+vs+WebSocket+Last-Event-ID+replay+delta+updates | 200 |
| https://www.bing.com/search?q=Colyseus+schema+binary+delta+state+sync+three.js+example | 200 |
| https://www.bing.com/search?q=Grafana+Live+WebSocket+channels+soft+real-time+documentation | 200 |
| https://www.bing.com/search?q=fast-json-patch+RFC6902+applyPatch+compare+npm | 200 |
| https://lite.duckduckgo.com/lite/?q=Tauri+2+Channel+streaming | 200 (bot-challenge page; not used) |
| https://lite.duckduckgo.com/lite/?q=Server-Sent+Events+Last-Event-ID+replay+WebSocket+comparison | 200 (bot-challenge page; not used) |
| https://lite.duckduckgo.com/lite/?q=Mercure+Centrifugo+self-hosted+SSE+hub+history+replay | 200 (bot-challenge page; not used) |
| https://lite.duckduckgo.com/lite/?q=Colyseus+schema+binary+delta+state+sync+three.js | 200 (bot-challenge page; not used) |

\* Grafana releases URL: fetched in this run via the release-facts pass
(github.com/grafana/grafana/releases returned 200 with v13.4.0 dated
2026-12-08); included here so every cited release fact has a ledger row.

## Check line

`python3 -m pytest -q` — run at the end of this row; the pass count is
reported with the row's RESULT line. No file outside
`studies/hunt-world-a5-runner.md` was edited by this row (gate notes were
kept outside the repo).
