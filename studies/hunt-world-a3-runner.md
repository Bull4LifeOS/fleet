# W-hunt-world-a3: rank the best Claude Code kit for the engine's game world

Row: `t_2612152346266f6c34` (A3 CLAUDE CODE KIT). Fetched live on **2026-12-16**; nothing below is from memory.
Freshness window for this FAST subject (models, tool versions, vendor features): sources since **2026-10-16**
(60 days before the 2026-12-15 brief). Anything deciding that falls outside the window is under **History**.
Target stack for every fit judgement: **Tauri 2 + Svelte 5 + three.js r186 on a Windows laptop** — the stack this
repo already pins in `world_lab/package.json` (`three 0.186.1`, `svelte 5.57.1`, `playwright-core 1.61.0`).
This row ranks only; it installs nothing.

## STUDY note (FIRST-GO, 5 parts)

- **ASKS:** Rank the Claude Code plugins, skills and MCP servers that help an agent *build* a live 3D/2.5D game
  world (three.js/WebGPU/shaders, game design, Blender/assets, canvas screenshot checks, Svelte 5, profilers),
  each with install line, what it adds, license, maintainer, cost and last release; one recommended pick.
- **BEST:** Candidate pages fetched live this run win over any prior listing; official vendor repos
  (Anthropic, Svelte, Chrome DevTools, Microsoft, Google) outrank community repos of equal fit, and a fetched
  date inside the 60-day window outranks a stale one.
- **DATA:** Local holdings first (see Prior work), then 5 GitHub searches + 11 repo pages + release/commit
  feeds fetched 2026-12-16 with HTTP statuses (see Links opened). GitHub's REST API was rate-limited (HTTP 403)
  for this IP, so stars/dates come from the fetched repo HTML pages and `.atom` feeds, not the API.
- **PLAN:** Rank 9 candidates by fit to Tauri 2 + Svelte 5 + three.js r186 on Windows, then maturity, then
  freshness; name one pick with file evidence; flag every paid part as paid; put stale items under History.
- **DONE-10/10:** A later build row can install choice #1 from its install line alone, and every name, license,
  date and star count below can be re-checked at the linked page fetched this run.

## Prior work read first (what the fleet already holds)

- No earlier `hunt-world*` study exists in this checkout (`studies/` has no hunt-world file), so this is the
  first A3 report in-tree; a desktop seat hunts the same area in parallel and the two are compared later.
- The A3 parent row and its four sub-questions (plugin marketplace; skills repos incl. three.js/shaders/game
  design; MCP servers incl. Blender/glTF/canvas screenshots; Svelte 5 + Tauri skills/MCP) are recorded in
  `world_lab/data/snapshot/world.json` (parent row and Q9–Q12).
- The held world stack is pinned in `world_lab/package.json`: `three 0.186.1`, `@types/three 0.186.0`,
  `svelte 5.57.1`, `playwright-core 1.61.0`. There is no held Claude Code kit catalogue and no MCP server
  is configured in the committed repo config (`opencode.json`). Gap researched here: the whole kit.

## How this run searched (at least 4 different web searches)

The built-in web-search tool returned `Web search cancelled` for every attempt this run (5 queries:
"Claude Code plugin marketplace three.js WebGPU skills", "gamedev skills three.js Claude Code",
"Blender MCP server Claude Code", "Svelte 5 Claude Code plugin Tauri MCP",
"Chrome DevTools MCP performance traces"). Discovery therefore used GitHub repository search pages,
fetched live — 5 different searches, each HTTP 200:

1. `three.js claude skill` — HTTP 200
2. `blender mcp server` — HTTP 200
3. `svelte mcp claude` — HTTP 200
4. `tauri mcp server` — HTTP 200
5. `chrome devtools mcp performance` — HTTP 200

Every candidate URL below came from those search results or from links inside fetched pages, and each
candidate page was then fetched itself (status in Links opened). No URL was written from memory.

## Ranked candidates

"Free" means the repo/MCP server itself costs nothing; running Claude Code on a user's own plan may still
apply and is not priced on any fetched page. Dates are the last release shown by the repo's release feed
(an explicit "none" where that feed, fetched 2026-12-16, has no release entries), plus the last commit on
`main` from its commit feed — both fetched 2026-12-16 and labelled.
Maintainer is the repo owner from the URL path.

### 1. awesome-gamedev-agent-skills (gamedev-skills) — RECOMMENDED PICK

- **Link:** https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- **What it adds:** 82 agent skills across 12 engines with a router, including three.js skills
  (`threejs-scene-setup` incl. `WebGPURenderer`, `threejs-gltf-loading`, `threejs-materials-lighting`) and
  cross-engine disciplines `shader-programming`, `game-feel`, `level-design`, `camera-systems`,
  `performance-optimization`, plus a `game-loop` workflow that builds a playable game and playtests it.
- **License:** Apache-2.0 · **Cost:** free · **Maintainer:** gamedev-skills org
- **Install:** `npx skills add gamedev-skills/awesome-gamedev-agent-skills -y`
- **Last release:** 3.0.1 on 2026-12-14 · **Last commit on main:** 2026-12-16
- **Maturity:** 15,533 stars, ~1.6k forks, 406 commits on the fetched repo page.
- **Fit:** The only fetched candidate that covers game design *and* three.js together. Its three.js skills
  target three.js r187, one minor version ahead of this repo's pinned r186 — close, but the build row should
  confirm each skill against r186 APIs. Markdown skills have no Windows-specific obstacle stated on the
  fetched page (an inference, not fetched Windows-specific evidence).

### 2. chrome-devtools-mcp (ChromeDevTools) — performance profiler

- **Link:** https://github.com/ChromeDevTools/chrome-devtools-mcp
- **What it adds:** Official MCP server + plugin: record Chrome DevTools performance traces, screenshots,
  console/network inspection, and bundled skills incl. `debug-optimize-lcp` and `memory-leak-debugging`.
- **License:** BSD-3-Clause · **Cost:** free · **Maintainer:** ChromeDevTools org
- **Install:** `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp` then
  `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`
- **Last release:** v1.16.0 on 2026-12-09 · **Last commit on main:** 2026-12-15
- **Maturity:** 63,744 stars, ~5.0k forks, 1,812 commits.
- **Fit:** The profiler for a three.js canvas (frame traces, memory) in Chrome on the Windows laptop
  (its README requires current-stable Chrome). Caveat from its
  README: it officially supports Google Chrome / Chrome for Testing only — it profiles the browser build,
  not a Tauri WebView2 surface directly.

### 3. ai-tools (sveltejs) — official Svelte 5 plugin

- **Link:** https://github.com/sveltejs/ai-tools (docs: https://svelte.dev/docs/ai/claude-plugin)
- **What it adds:** According to the fetched Svelte docs page, the `svelte` plugin gives a local stdio MCP
  server, skills for writing Svelte 5 code, and a specialised agent for editing `.svelte` / `.svelte.ts` /
  `.svelte.js` files.
- **License:** MIT · **Cost:** free · **Maintainer:** sveltejs org
- **Install:** `/plugin marketplace add sveltejs/ai-tools` then `/plugin install svelte`
- **Last release:** the sveltejs mcp package (package-registry release, not the repo release feed),
  version 0.1.31, on 2026-11-17 · **Last commit on main:** 2026-12-14
- **Maturity:** 353 stars, 52 forks, 560 commits — small counts, but it is the official Svelte org repo.
- **Fit:** Exact match for the Svelte 5 UI layer of the target stack, as a local stdio server on the
  Windows laptop; says nothing about Tauri or three.js.

### 4. playwright-mcp (microsoft) — canvas screenshot checker

- **Link:** https://github.com/microsoft/playwright-mcp
- **What it adds:** Official Playwright MCP server for browser automation. Its default accessibility
  snapshots cannot see a WebGL `<canvas>`; the README config table lists a `--caps vision` capability for
  coordinate-based (pixel) interaction and screenshots, and documents the Windows profile path
  `%LOCALAPPDATA%\ms-playwright-mcp\...`.
- **License:** Apache-2.0 · **Cost:** free · **Maintainer:** microsoft org
- **Install:** MCP config `"command": "npx", "args": ["@playwright/mcp@latest"]` (verbatim standard config
  on the fetched page), plus the README's `--caps` option with value `vision` for pixel/screenshot work.
  Requires Node.js 20+.
- **Last release:** v0.0.87 on 2026-12-10 · **Last commit on main:** 2026-12-15
- **Maturity:** 41,093 stars, ~3.6k forks, 650 commits.
- **Fit:** Screenshot/inspect checks for the Vite browser build of the world on Windows. The fetched page
  makes no claim of driving a packaged Tauri WebView2 window, so Tauri-side checks need choice #5.

### 5. mcp-server-tauri (hypothesi) — Tauri v2 in-app MCP

- **Link:** https://github.com/hypothesi/mcp-server-tauri
- **What it adds:** MCP server + Rust bridge plugin for Tauri v2: screenshots, DOM state, console logs and
  IPC monitoring from the running app (19 tools listed on the fetched page).
- **License:** MIT · **Cost:** free · **Maintainer:** hypothesi account
- **Install:** `npx -y @a1st/aix add mcp tauri --command 'npx @hypothesi/tauri-mcp-server' --user`,
  plus the bridge plugin inside the Tauri app (its README walks through the setup).
- **Last release:** 0.13.3 on 2026-12-03 · **Last commit on main:** 2026-12-10
- **Maturity:** 343 stars, 48 forks, 259 commits.
- **Fit:** The only fetched Tauri-v2-specific MCP; fills the WebView2 gap left by choices #2 and #4 — the
  agent can screenshot and inspect the actual desktop app. Its README states it works on Windows among
  other platforms, and carries the project's own disclaimer that it was developed with agentic tools and
  may contain bugs. Community project, ranked below the official-vendor tools above for that reason.

### 6. mcp-for-blender (ahujasid) — Blender control + asset generation

- **Link:** https://github.com/ahujasid/mcp-for-blender
- **What it adds:** Two-way Blender control from the agent (scene info, executing Blender Python, multi-view
  renders for visual checks) and asset import/generation. Its README has a **Premium** section for AI
  generation (Meshy, Hunyuan3D, Tripo, Hyper3D Rodin and similar) — that generation part is **paid**
  (it runs through the vendor's paid generation service); the Blender-control server itself is the free repo.
- **License:** GPL-3.0 (badge on the fetched page) · **Cost:** free core; paid Premium generation
- **Maintainer:** ahujasid account
- **Install (Windows, verbatim from README):** `irm https://www.mcp-for-blender.com/install.ps1 | iex`,
  or `winget install --id=astral-sh.uv -e` then `uvx mcp-for-blender setup`; Claude Code route shown as
  `claude mcp add blender uvx mcp-for-blender`.
- **Last release:** none — the repo's release feed (fetched 2026-12-16) contains no release entries ·
  **Last commit on main:** 2026-12-15
- **Maturity:** 39,281 stars.
- **Fit:** Explicit Windows setup and the mature route to Blender-made GLB assets and visual scene checks
  for the world. GPL-3.0 is copyleft — fine to use as a tool, worth a thought before redistributing
  kit code under another licence.

### 7. three-live (google) — three.js validate/render MCP

- **Link:** https://github.com/google/three-live
- **What it adds:** MCP tools to validate a three.js scene, render headless multi-view contact sheets and
  step simulations (`three_live_validate`, `three_live_render`, `three_live_sim`, …), plus GLB/USDZ
  conversion. Windows `x86_64.exe` standalone binaries are listed on the fetched page.
- **License:** Apache-2.0 · **Cost:** free · **Maintainer:** google org
- **Install:** `claude mcp add three-live -- npx -y -p three-live three-live-cli mcp`
- **Last release:** v1.5.1 on 2026-11-20 · **Last commit on main:** 2026-12-16
- **Maturity:** 612 stars, 77 forks, 496 commits.
- **Fit:** A headless visual/spatial checker for three.js scenes on the Windows laptop with no GPU needed
  for its renders. Two fetched-page caveats: it is built on three.js r171 (this repo pins r186), and its
  WebGPU piece is an opt-in Gaussian-splat accelerator, not general WebGPU development tooling.

### 8. skills (anthropics) — official example skills (frontend-design, webapp-testing)

- **Link:** https://github.com/anthropics/skills
- **What it adds:** Anthropic's public skills repo. Fetched skill files this run:
  `frontend-design` ("Guidance for distinctive, intentional visual design when building new UI…") and
  `webapp-testing` ("Toolkit for interacting with and testing local web applications using Playwright…
  capturing browser screenshots"). Neither is three.js-, Svelte- or Tauri-specific.
- **License:** no top-level `LICENSE` file in the repo (raw fetch returned HTTP 404 this run); licensing is
  per-skill — the fetched `frontend-design` skill's `LICENSE.txt` is the Apache License 2.0, and each skill
  file states "Complete terms in LICENSE.txt".
- **Cost:** free repo · **Maintainer:** anthropics org
- **Install:** `/plugin marketplace add anthropics/skills` then
  `/plugin install example-skills@anthropic-agent-skills`
- **Last release:** none — the repo's release feed (fetched 2026-12-16) contains no release entries ·
  **Last commit on main:** 2026-12-04
- **Maturity:** 208,465 stars — by far the largest star count here, but for general skills, not game skills.
- **Fit:** `webapp-testing` is a reasonable Playwright test companion for the browser build, and
  `frontend-design` helps the world's HUD/panels look deliberate; both are agent-run markdown/scripts with
  no platform gate stated on the fetched pages, so they run on the Windows laptop. It does not teach
  three.js or game design.
  The official plugin marketplace route is documented at https://code.claude.com/docs/en/plugins;
  the marketplace listing page the official community repo points to, https://claude.ai/plugins,
  returned HTTP 403 to this run's fetcher (listed below, not used as evidence).

### 9. open-3d-skills (Moh4696) — small fresh three.js skill pack

- **Link:** https://github.com/Moh4696/open-3d-skills
- **What it adds:** A small three.js-focused skill pack installable both ways (skills CLI and as a
  Claude Code plugin/marketplace).
- **License:** MIT (badge on the fetched page) · **Cost:** free · **Maintainer:** Moh4696 account
- **Install:** `npx skills add Moh4696/open-3d-skills`, or `/plugin marketplace add Moh4696/open-3d-skills`
  + `/plugin install open-3d-skills@open-3d-skills`
- **Last release:** none — the repo's release feed (fetched 2026-12-16) contains no release entries ·
  **Last commit on main:** 2026-11-30
- **Maturity:** 761 stars — fresh but immature next to choice #1.
- **Fit:** A lightweight alternative/supplement to choice #1's three.js skills (`npx`/plugin install lines,
  no platform gate stated on the fetched page — an inference, not fetched Windows-specific evidence);
  ranked last because its maturity signal is far weaker, not because its licence or freshness fails.

## Recommended pick

**Install choice #1 first: gamedev-skills/awesome-gamedev-agent-skills** (`npx skills add gamedev-skills/awesome-gamedev-agent-skills -y`).
Evidence from the fetched page: it is the only candidate combining three.js engine skills with game-design disciplines (`shader-programming`, `game-feel`, `level-design`, `camera-systems`) and a playtest loop.
It is Apache-2.0 and free, with release 3.0.1 on 2026-12-14 and a main-branch commit on 2026-12-16 (inside the 60-day window), and at 15,533 stars / 406 commits it is the most mature game-specific pack fetched.
Its router preserves an existing project's pinned engine version, which suits this repo's pinned three.js r186 (its skills target r187 — verify on install); choices #2–#5 are the companions for profiling, Svelte 5, canvas screenshots and in-Tauri inspection, since no single fetched candidate covers that whole stack.

## History and unranked watch list (not ranked)

- **webgpu-claude-skill (dgreenheck)** — https://github.com/dgreenheck/webgpu-claude-skill — the deepest
  fetched match for WebGPU/TSL shader work ("An Agent Skill for developing WebGPU-enabled Three.js
  applications using TSL"), install via `/skill install webgpu-threejs-tsl@<user>/webgpu-claude-skill`
  or copying `skills/webgpu-threejs-tsl` into `~/.claude/skills/`. But its README states "Last updated:
  April 1, 2026 — aligned with Three.js r183+", its last main commit is 2026-04-10 (outside the window),
  and no `LICENSE` file exists at the repo root (raw fetch HTTP 404 this run), so its licence is
  unverified despite 1,318 stars. Re-check if WebGPU/TSL becomes the world's main renderer path.
- **claude-plugins-community (anthropics)** — https://github.com/anthropics/claude-plugins-community —
  fetched HTTP 200 this run (last main commit 2026-12-08 per its commit feed, fetched this run; inside
  the window, but unranked) because this report's evidence for it is thinner than for the nine above and
  its linked marketplace page returned HTTP 403 (see Links opened).

## Links opened this run (every full URL in this file, with the HTTP status fetched 2026-12-16; search/feed fetches summarised below)

| Link | HTTP status |
|---|---|
| https://github.com/gamedev-skills/awesome-gamedev-agent-skills | 200 (curl + page fetch) |
| https://github.com/ChromeDevTools/chrome-devtools-mcp | 200 (curl + page fetch) |
| https://github.com/sveltejs/ai-tools | 200 (curl + page fetch) |
| https://svelte.dev/docs/ai/claude-plugin | 200 (fetch) |
| https://github.com/microsoft/playwright-mcp | 200 (curl + page fetch) |
| https://github.com/hypothesi/mcp-server-tauri | 200 (curl + page fetch) |
| https://github.com/ahujasid/mcp-for-blender | 200 (curl + repo/README fetch) |
| https://github.com/google/three-live | 200 (curl + page fetch) |
| https://github.com/anthropics/skills | 200 (curl + README/skill-file fetch) |
| https://code.claude.com/docs/en/plugins | 200 (curl, redirects to `/docs/en/plugins/overview`) |
| https://github.com/Moh4696/open-3d-skills | 200 (curl + repo/README fetch) |
| https://github.com/dgreenheck/webgpu-claude-skill | 200 (curl + README fetch) |
| https://github.com/anthropics/claude-plugins-community | 200 (curl) |
| https://claude.ai/plugins | **403** (curl — not used as evidence) |
| https://www.mcp-for-blender.com/install.ps1 | 200 (downloaded and discarded, not run) |

Other fetches made this run (no markdown link in the text points at them, listed for completeness):
GitHub repository search pages for the 5 searches above — HTTP 200 each; per-repo `commits/main.atom`
and `releases.atom` feeds for the ranked repos — HTTP 200 each; raw `README.md` files for the ranked
repos and the anthropics/skills `frontend-design/LICENSE.txt` — HTTP 200 each; raw `LICENSE` for
anthropics/skills and dgreenheck/webgpu-claude-skill —
HTTP 404 each (that 404 is itself the evidence cited); the Blender Windows installer script URL printed
in choice #6 (`mcp-for-blender.com/install.ps1`, downloaded and discarded, not run) — HTTP 200;
GitHub REST API (`api.github.com/repos/...`) —
HTTP 403 rate-limit exceeded for every repo, which is why stars/dates above cite the fetched HTML
pages and `.atom` feeds instead of the API.

## Row note

Ranking only — nothing was installed. Suggested build order for a later row: #1 gamedev skills, then
#3 svelte plugin, #2 chrome-devtools-mcp, #4 playwright-mcp (vision cap), #5 tauri MCP; add #6/#7 only
when Blender assets or headless scene renders are actually needed.
