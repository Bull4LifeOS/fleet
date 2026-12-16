# W-hunt-world-a2: rank the best fleet views for engine's game world (runner)

Date: 2026-12-16

STUDY (FIRST-GO, written before the first edit of this file):

- ASKS: Rank how others SHOW and STEER fleets of AI agents or game units live, for a Tauri 2 + Svelte 5 + three.js r186 desktop app on a Windows laptop; one leader sees every unit and acts in one or two clicks. Free things only (paid named as paid). Install nothing.
- BEST: No fetched candidate is a drop-in Svelte component. The best fits are (a) a mature agent backend driven over its API from native Svelte, and (b) a Tauri 2 game-map shell used as the template. Paid games are pattern sources only.
- DATA: Local holdings first: no prior A2 ranking exists in-tree; the target stack is pinned in `world_lab/package.json:18-20` (svelte 5.57.1, three 0.186.1, vite 7.3.6) and the in-tree `world_lab/pieces/` already cover HUD/picking/moves. External: 4 web searches and every link below fetched in this run (status list in Sources).
- PLAN: Fetch 10 candidates (agent-ops consoles, mission-control projects, game/sim interfaces, one NOC wall); record name, link, license, cost, last release, maturity, and fit for each; name ONE pick with evidence; list every opened link with its status.
- DONE-10/10: This file exists with 10 ranked candidates carrying all six required fields each, one recommended pick with evidence lines, and a complete fetched-link list; `python3 -m pytest -q` passes with no edit outside this file.

## How the ranking was scored

Fit to a Tauri 2 + Svelte 5 + three.js r186 Windows desktop app, in this order: (1) can the leader SEE every unit live, (2) can the leader STEER in one or two clicks (dispatch, approve, stop, retry, re-run), (3) embeds or drives from native Svelte without replacing the three.js world, (4) free to use, (5) maturity and a release inside the 60-day window (since 2026-10-17). A proprietary paid game can only be a pattern source, never an install.

## Ranked candidates

### 1. OpenHands — Agent Canvas (+ Agent Server API)

- Link: https://github.com/OpenHands/OpenHands (repo and README fetched 2026-12-16); latest release: https://github.com/OpenHands/OpenHands/releases/latest ; pricing: https://www.openhands.dev/pricing
- License: MIT (repo page and pricing page both state MIT for the open-source edition).
- Cost: Free — open source, self-hosted, bring your own model key (pricing page). Paid tier named: Teams $500/month (10 users included, +$50/mo per seat).
- Last release: v1.54.0, published 2026-12-12 (fetched release page redirects to that tag).
- Maturity signal: 95,626 stars on the fetched repo page; active release cadence inside the window.
- Fit: The only top candidate whose fetched README evidences BOTH halves of the brief at fleet scale: Agent Canvas as a self-hosted control center to run several agents in parallel, and an Agent Server API behind it (agent execution, conversations, automations/dispatch, run history). Windows is a documented local path (PowerShell commands in the README). It is NOT a Svelte component: the frontend is React and the backend is a Node/Python sidecar, so the fit is "drive the Agent Server REST/WebSocket API from native Svelte inside Tauri, or show its UI in a separate Tauri window" — never embed it in the three.js canvas. Its fleet is coding agents specifically, which matches this fleet of coding seats. On this stack: Tauri 2 shell on Windows, Svelte 5 panels calling the sidecar API, three.js r186 world untouched.

### 2. agent-mission-control (Tauri 2 + Phaser 4)

- Link: https://github.com/DanWahlin/agent-mission-control ; latest release: https://github.com/DanWahlin/agent-mission-control/releases/latest
- License: MIT (fetched repo page).
- Cost: Free (open source; builds for macOS, Windows, and Linux produced from the latest GitHub Release, per fetched README).
- Last release: v0.3.1, published 2026-10-20 (57 days before the fetch date, inside the window).
- Maturity signal: 47 stars, 4 forks (fetched repo page) — a small, young project; this is its main weakness.
- Fit: The closest shell match that exists: built with Tauri 2 and a game engine (Phaser 4), rendering an animated mission map of nine sectors with a selected-session panel, a sector/session inspector (filter by MCP, hooks, skills, sub-agents, failures) and replay controls — sectors map directly onto this world's regions. Two gaps: it is an OBSERVER (see/inspect/replay; the fetched README evidences spotting stalls and following active work, not dispatch/kill), and its map engine is Phaser, not three.js. Use it as the template for the Tauri shell and map layout, keep the existing three.js pieces, and add steering from candidate 1 or 3. On this stack: it already runs in Tauri 2 on Windows; only the map renderer swaps (Phaser to three.js r186) and the panels become Svelte 5.

### 3. mission-control (builderz-labs)

- Link: https://github.com/builderz-labs/mission-control ; latest release: https://github.com/builderz-labs/mission-control/releases/latest
- License: MIT (fetched repo page).
- Cost: Free, self-hosted (fetched README: a self-hosted control plane backed by SQLite; an optional paid install sprint is offered by the project and is not needed to self-host).
- Last release: v2.4.0, published 2026-12-05.
- Maturity signal: 6,575 stars (fetched repo page).
- Fit: The strongest STEERING semantics in the set: dispatch tasks, inspect runs, review failures, track spend, with roles/approvals/audits in governance and Web UI + CLI + MCP + REST + WebSocket/SSE interfaces (fetched README). Windows install is documented (`./install.ps1 -Mode local`). It is a Next.js/React web app, alpha-paced, with no game map — port its dispatch → execute → review → approve lifecycle into Svelte panels beside the three.js scene; do not adopt its stack. On this stack: its lifecycle becomes Svelte 5 panels inside the Tauri 2 Windows app beside the three.js r186 canvas — a port, not an embed.

### 4. AI Town (a16z-infra)

- Link: https://github.com/a16z-infra/ai-town ; latest commits: https://github.com/a16z-infra/ai-town/commits/main/
- License: MIT (fetched repo page).
- Cost: Free code (MIT); running its agents needs an LLM provider key of your own, priced by that provider.
- Last release: none tagged — the fetched releases page (https://github.com/a16z-infra/ai-town/releases) carries no release tags; latest commit on the default branch is 2026-12-08 (fetched commits page), so activity is current but unversioned.
- Maturity signal: 10,926 stars (fetched repo page); no versioned releases is the weakness.
- Fit: Architecture analogue rather than a console: an isolated `<Game/>` canvas component (PixiJS, per fetched README) renders the town while simulation state lives outside the renderer — exactly the split this world wants between the three.js canvas and the Svelte HUD, with a freeze/pause control surface separate from rendering. Adopt the component-boundary pattern only; do not adopt its hosted backend/auth stack for a local desktop app. On this stack: three.js r186 canvas isolated like `<Game/>`, Svelte 5 HUD outside it, all inside the Tauri 2 Windows shell.

### 5. LangGraph Studio / LangSmith

- Link: https://github.com/langchain-ai/langgraph ; latest release: https://github.com/langchain-ai/langgraph/releases/latest ; Studio docs: https://docs.langchain.com/oss/python/langgraph/studio ; pricing: https://www.langchain.com/pricing
- License: MIT for the LangGraph framework repo; the hosted LangSmith/Studio service is proprietary SaaS (pricing page fetched).
- Cost: Free tier exists — Developer $0/seat (up to 5k base traces/mo, then pay-as-you-go) and the Studio docs call Studio a free visual interface for a locally running agent. Paid tier named: Plus $39/seat/month, which the fetched pricing page ties to Agent Server access.
- Last release: cli==0.5.2, published 2026-12-15 (fetched release page).
- Maturity signal: 46,369 stars (fetched repo page).
- Fit: Best step-level steering in the set — Studio shows each agent step and can re-run conversation threads from any step, connected to a local agent server (127.0.0.1:2024) started with `langgraph dev` (fetched docs). But it needs a Python sidecar, the UI is a hosted web app (not embeddable), and full Agent Server access sits behind the paid tier. Copy its threads/runs/step data model natively in Svelte; do not budget seat licenses for a desktop app. On this stack: a Python sidecar next to the Tauri 2 app on Windows, Svelte 5 panels calling its local API, three.js r186 world staying native.

### 6. CrewAI (+ AMP tracing)

- Link: https://github.com/crewAIInc/crewAI ; latest release: https://github.com/crewAIInc/crewAI/releases/latest ; pricing: https://crewai.com/pricing
- License: MIT for the CrewAI framework repo (fetched repo page); the AMP control plane is a commercial hosted service (pricing page fetched).
- Cost: Free tier — Basic Free on the fetched pricing page, with Tracing and OpenTelemetry marked Yes on the free plan. Paid tier named: Enterprise (custom pricing, SSO/RBAC).
- Last release: 1.15.52, published 2026-12-11.
- Maturity signal: 61,924 stars (fetched repo page).
- Fit: Telemetry only. Built-in tracing (agent decisions, task timelines, tool use, tokens/cost, errors) is shown in the hosted AMP dashboard; there is no embeddable UI and no run-control surface to drive from Tauri. The useful path is its documented OpenTelemetry export into your own Svelte view. Python dependency if adopted. On this stack: export telemetry to native Svelte 5 panels beside the three.js r186 canvas in Tauri 2 on Windows; there is no UI to embed.

### 7. AgentOps

- Link: https://github.com/AgentOps-AI/agentops ; latest release: https://github.com/AgentOps-AI/agentops/releases/latest ; site/pricing: https://www.agentops.ai/
- License: MIT for the SDK repo (fetched repo page); the hosted dashboard is SaaS.
- Cost: Free tier — Basic $0/month, free up to 5,000 events, including Replay and Analytics (fetched homepage). Paid tier named: Pro starts at $40/month.
- Last release: 0.4.21, published 2025-08-29 — OUTSIDE the 60-day window; see History. This staleness is the deciding negative.
- Maturity signal: 6,003 stars (fetched repo page), but no release in over a year at fetch date.
- Fit: Easiest instrumentation (a two-line Python SDK pattern) and a readable session waterfall with replay, but the dashboard is read/replay/export oriented — no pause/redirect/kill steering was evidenced — and self-hosting bundles a heavy web stack (API + dashboard + Postgres + ClickHouse) that does not belong inside a Windows desktop app. Use only as a telemetry feed if its release cadence resumes. On this stack: at most an SDK feed into native Svelte 5 panels in the Tauri 2 Windows app; its hosted dashboard does not embed beside three.js r186.

### 8. Grafana

- Link: https://github.com/grafana/grafana ; latest release: https://github.com/grafana/grafana/releases/latest ; pricing: https://grafana.com/pricing/
- License: AGPL-3.0 (fetched repo page) — copyleft; an iframe link to a separate instance is a different question from bundling a fork, and neither is needed here.
- Cost: Free — the fetched pricing page lists a free tier ("Always $0", usage limits, 14-day retention). Paid tiers named: Pro and Enterprise.
- Last release: v13.4.0, published 2026-12-08.
- Maturity signal: 78,562 stars (fetched repo page); the most mature observability wall in the set.
- Fit: Pattern source for the wall layer, not an embed: dashboard panels re-scoped by one global filter bar, and alert rules where "no data" (a silent unit) is itself an alert — steal both into native Svelte/Rust. It shows metrics only (no steering), and a Grafana server sidecar is heavyweight for a laptop desktop app. On this stack: reimplement variables/alert rules in native Svelte 5 + Rust inside Tauri 2 on Windows, driving the same filter state as the three.js r186 scene; do not sidecar the server.

### 9. Factorio (Wube Software) — pattern only, paid

- Link: https://www.factorio.com/ ; blog: https://www.factorio.com/blog/ ; alerts UI: https://wiki.factorio.com/Alerts
- License: Proprietary (commercial game; wiki content is CC BY-NC-SA 3.0 per the fetched page).
- Cost: Paid.
- Last release: 2.1 Stable announced 2026-10-23 (Friday Facts #449, fetched blog page); the fetched homepage lists Stable 2.1.25 and Experimental 2.1.27 as current at fetch date.
- Maturity signal: a continuously updated commercial release line (stable + experimental channels on the fetched homepage).
- Fit: Nothing to install into Tauri — steal the interaction grammar: an alerts button above a minimap whose entries, when clicked, jump the view to the causing entity ("Alerts can be clicked to show the position of the entity", fetched wiki), plus fleet-group editing where changing one unit's schedule changes its whole group, and reusable blueprint templates. In this world: 2D minimap overlay in Svelte, edge arrows in the HUD for off-screen fires, one panel edit applied to a whole unit group, command templates importable as JSON. On this stack: pure pattern — minimap and edge arrows are Svelte 5 HUD elements over the three.js r186 canvas in Tauri 2 on Windows.

### 10. RimWorld (Ludeon Studios) — pattern only, paid

- Link: https://rimworldgame.com/ ; store page: https://store.steampowered.com/app/294100/RimWorld/ ; work grid: https://rimworldwiki.com/wiki/Work ; version 1.7.5028: https://rimworldwiki.com/wiki/Version/1.7.5028
- License: Proprietary (commercial game; wiki content CC BY-SA 3.0 per the fetched page).
- Cost: Paid.
- Last release: 1.7.5028 released 2026-12-04 (fetched version page: "Released on: 4 December 2026"), inside the window.
- Maturity signal: a maintained wiki (2,829 articles stated on the fetched main page, https://rimworldwiki.com/wiki/Main_Page) tracking a current stable version line.
- Fit: Steal the Work grid, the best fleet-matrix pattern fetched: rows are units, columns are work types, Standard mode is a green check/red X, Manual mode is priority 1 (highest) to 4 (blank = never), skill shows as box-outline colour, incapable units have no box, and a direct order is select-unit then right-click-target with Shift-chaining and a queued-jobs inspect pane (all on the fetched Work page). In Svelte this is a cheap, proven steering core beside the three.js canvas. On this stack: the grid is a Svelte 5 panel beside the three.js r186 canvas in Tauri 2 on Windows, sharing selection state with units in the scene.

## Recommended pick

**Install (later build row): OpenHands Agent Canvas, driven through its Agent Server API from the native Svelte UI — candidate 1.**

Evidence, all fetched 2026-12-16:

1. It is the only candidate that is simultaneously free (MIT, self-host), actively released inside the window (v1.54.0, 2026-12-12), and mature (95,626 stars) — candidates 2–3 are far smaller, and 5–7 charge or stall.
2. Its fetched README evidences the exact show+steer pairing the brief asks for: parallel agent conversations in one control center plus an Agent Server API for execution, automations/dispatch and run history, consumable over REST/WebSocket from Svelte.
3. Windows is a documented first-class path (PowerShell local install in the fetched README), unlike the Linux/macOS-first stacks at candidates 5 and 7.
4. The known cost is bounded and explicit: run it as a Tauri sidecar backend and build this world's three.js view natively over its API; only its React Canvas UI (if used at all) goes in a separate window. Do not embed it and do not replace the three.js world with it.

Pair it with candidate 2's Tauri shell/map layout and candidate 10's work grid as the panel design; candidates 4, 8, 9 and 10 contribute patterns only.

## History (outside the fast 60-day window)

- AgentOps latest release 0.4.21 dates to 2025-08-29 (fetched release page, 2026-12-16). That is the deciding fact behind rank 7: a telemetry tool whose release line has been silent for over a year cannot be the recommended base today, whatever its older merits.
- Everything ranked 1–6 and 8–10 rests on releases or commits between 2026-10-20 and 2026-12-15, inside the window.

## Sources

Every link below was fetched in this run on 2026-12-16. Status is the HTTP status received for that URL (a redirect to a tag page counts as the final 200 shown). The built-in websearch routine was attempted four times and returned "Web search cancelled" each time, so the four searches were made through fetched search pages instead; both facts are recorded here.

Searches made (4):

- https://www.bing.com/search?q=Tauri+2+agent+mission+control+dashboard+open+source — 200 — 2026-12-16
- https://www.bing.com/search?q=OpenHands+Agent+Canvas+MIT+pricing+latest+release — 200 — 2026-12-16
- https://www.bing.com/search?q=LangSmith+Studio+pricing+free+Developer+Plus — 200 — 2026-12-16
- https://www.bing.com/search?q=multi-agent+mission+control+dashboard+open+source+2026 — 200 — 2026-12-16

Candidate pages opened:

- https://github.com/OpenHands/OpenHands — 200 — 2026-12-16
- https://github.com/OpenHands/OpenHands/releases/latest — 200 (redirect to v1.54.0 tag page) — 2026-12-16
- https://www.openhands.dev/pricing — 200 — 2026-12-16
- https://github.com/DanWahlin/agent-mission-control — 200 — 2026-12-16
- https://github.com/DanWahlin/agent-mission-control/releases/latest — 200 (redirect to v0.3.1 tag page) — 2026-12-16
- https://github.com/builderz-labs/mission-control — 200 — 2026-12-16
- https://github.com/builderz-labs/mission-control/releases/latest — 200 (redirect to v2.4.0 tag page) — 2026-12-16
- https://github.com/a16z-infra/ai-town — 200 — 2026-12-16
- https://github.com/a16z-infra/ai-town/releases — 200 (no release tags present) — 2026-12-16
- https://github.com/a16z-infra/ai-town/commits/main/ — 200 — 2026-12-16
- https://github.com/langchain-ai/langgraph — 200 — 2026-12-16
- https://github.com/langchain-ai/langgraph/releases/latest — 200 (redirect to cli==0.5.2 tag page) — 2026-12-16
- https://docs.langchain.com/oss/python/langgraph/studio — 200 — 2026-12-16
- https://www.langchain.com/pricing — 200 — 2026-12-16
- https://github.com/crewAIInc/crewAI — 200 — 2026-12-16
- https://github.com/crewAIInc/crewAI/releases/latest — 200 (redirect to 1.15.52 tag page) — 2026-12-16
- https://crewai.com/pricing — 200 — 2026-12-16
- https://github.com/AgentOps-AI/agentops — 200 — 2026-12-16
- https://github.com/AgentOps-AI/agentops/releases/latest — 200 (redirect to 0.4.21 tag page) — 2026-12-16
- https://www.agentops.ai/ — 200 — 2026-12-16
- https://github.com/grafana/grafana — 200 — 2026-12-16
- https://github.com/grafana/grafana/releases/latest — 200 (redirect to v13.4.0 tag page) — 2026-12-16
- https://grafana.com/pricing/ — 200 — 2026-12-16
- https://www.factorio.com/ — 200 — 2026-12-16
- https://www.factorio.com/blog/ — 200 — 2026-12-16
- https://wiki.factorio.com/Alerts — 200 — 2026-12-16
- https://rimworldgame.com/ — 200 — 2026-12-16
- https://store.steampowered.com/app/294100/RimWorld/ — 200 — 2026-12-16
- https://rimworldwiki.com/wiki/Work — 200 via the page-fetch routine (a direct scripted fetch of the same URL received a 403 bot wall) — 2026-12-16
- https://rimworldwiki.com/wiki/Main_Page — 200 via the page-fetch routine (a direct scripted fetch received a 403 bot wall) — 2026-12-16
- https://rimworldwiki.com/wiki/Version/1.7.5028 — 200 via the page-fetch routine (a direct scripted fetch received a 403 bot wall) — 2026-12-16

Negative fetches recorded honestly: the GitHub API endpoint used early in this run began returning 403 (rate limit) after the first repository, so all star counts and release dates above were re-read from the fetched github.com repo and release pages listed here, not from the API. No link in this file comes from memory.
