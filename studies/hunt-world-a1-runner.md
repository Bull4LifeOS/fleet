# W-hunt-world-a1: rank the best engine for the game world (A1 ENGINE, runner hunt)

- Slug: `hunt-world-a1-runner`
- Date: 2026-12-16
- Row: `t_2612152346198ec01d` — SL-X W-hunt-world-a1: rank the best engine for engine's game world.
- Scope: this row ranks only. Nothing was installed.

## STUDY note (5 parts, written before the first line of this file)

- **ASKS:** Which engine best runs a light, always-on game world inside the desktop app
  (Tauri 2 + Svelte 5 + Vite 7 + three.js r186, Windows laptop, shared GPU): frames at rest,
  memory, WebGPU, instancing of 100+ units, click picking, text labels, game camera —
  comparing three.js, Threlte, Babylon.js, PlayCanvas, Bevy (wasm), Godot web export and
  the 2.5D/isometric pair (PixiJS, Phaser)?
- **BEST:** Bare three.js at the held pinned version (0.186.x), driven on demand by the
  already-held `rest` piece and mounted from Svelte — see §6 for the evidence lines.
  Threlte is the runner-up; PlayCanvas is the first full replacement if three.js were dropped.
- **DATA:** Repo holdings read first (§2), then the gap researched live on 2026-12-16:
  9 dated release sources (§8, all within the last 60 days), primary docs/repo pages for
  every candidate, 5 successful distinct web searches plus 6 built-in-search attempts that
  returned a tool error (§9), and an HTTP status for every link opened (§10).
- **PLAN:** §2 prior work; §3 weighted criteria; §4 findings per requirement; §5 eight
  candidates ranked with scores; §6 the one pick; §7 risks for the later build row;
  §8 dated sources; §9 search record; §10 fetch ledger.
- **DONE-10/10:** This file exists; 5-10 candidates ranked, each with name, link, license,
  cost, last release date, maturity signal and fit; one pick with 3-5 evidence lines;
  every link fetched this run and listed with its HTTP status; at least 4 distinct web
  searches made; `python3 -m pytest -q` passes; no file outside
  `studies/hunt-world-a1-runner.md` in the commit.

## 1. Question and target stack

The world is a strategy game whose map is the fleet's systems, agents are units, board
rows are quests, faults are fires and measures are the score; every move is a real
command. The question for area A1 (ENGINE) is which rendering/game engine should run that
world inside the existing desktop app, on a laptop whose GPU is shared with other work:

- the app shell is Tauri 2, the UI is Svelte 5, the bundler is Vite 7, and the 3D library
  already chosen and held is three.js 0.186.x (exact held versions in §2);
- the world must draw nothing at rest (frames at rest is a hard requirement, not a nicety);
- it must handle 100+ agent units, click picking on units/regions, text labels for units,
  and a game camera (orbit/pan/zoom over a map);
- WebGPU would be welcome but must never be a single point of failure on the Windows
  laptop, whose webview runtime version floats (see §4).

## 2. Prior work read (what the fleet already holds)

Read before any web search, in this repo:

| Prior item | What it is | Reuse for this study |
|---|---|---|
| `world_lab/README.md:9-13` | The world "draws nothing at rest"; pieces built here are ported into the Suite app on Tauri 2, Svelte 5.57, Vite 7, three.js 0.186. | Fixes the target stack and the zero-frames-at-rest requirement. |
| `world_lab/package.json:15-21` | Exact held versions: Svelte plugin 6.2.1, three 0.186.1, Svelte 5.57.1, Vite 7.3.6. | Any candidate must fit these versions; a port must be a copy, not a rewrite (`world_lab/README.md:30`). |
| `world_lab/pieces/rest/README.md:3-6,88-103,128-139` | A tested render-on-demand controller already exists: dirty-flag scheduling, 0 frames in 60 s idle and 0 frames while hidden in its bench (27 frames in a scripted 60 s scenario, all for real work). | Frames-at-rest is already solved engine-agnostically for the held stack; candidates that replace three.js throw this piece's tested behaviour away. |
| `world_lab/pieces/` (directory listing) | Pieces already built on the held stack include `units/`, `picking/`, `hud/`, `layout/`, `moves/`, `quests/`, `fires/`, `rest/`. | Bare-three.js units and picking pieces exist; the engine choice is keep-and-port vs replace. |
| `studies/` (glob `studies/hunt*`, this run) | No prior hunt-world report exists in this repo before this row. | Format follows the house study shape (title, slug/date lines, 5-part note, prior-work table, dated sources, ranked options); all topical content is the gap researched below. |

History (outside the 60-day deciding window; the pinned version we run, so its own docs
are current by definition): three.js r186 / 0.186.0 was released on 24 Sep 2026
(GitHub release API fetched this run, §10). It is the latest three.js the held pieces are
tested against; r187 (30 Oct 2026) is recorded as a later build row's upgrade question
(§7), not used as deciding evidence here.

Gap researched: everything topical — current versions, licenses, costs, release dates,
star counts, WebGPU status, idle-render mechanisms, instancing/picking/labels/camera
support, and bundle/memory size for each of the eight candidates.

## 3. Criteria (weighted, scored /10 each in §5)

| Criterion | Weight | Why |
|---|---:|---|
| Fit to the held stack (Tauri 2 + Svelte 5.57 + Vite 7 + three 0.186.x as held) | 30 | A port must be a copy, not a rewrite; a second runtime fights Svelte's canvas lifecycle. |
| Frames at rest (render-on-demand / idle GPU) | 20 | The laptop GPU is shared; the world draws nothing at rest. |
| WebGPU on Windows WebView2, with a working fallback | 15 | WebView2 is the Windows webview; its version floats, so detection + fallback matter more than peak API. |
| Completeness: instancing 100+, picking, labels, camera | 15 | All five are required by the world design. |
| Memory / bundle weight inside the webview | 10 | Always-on desktop app; every extra engine heap is resident forever. |
| Maturity vs churn risk | 10 | Stars, release cadence, API stability; pre-1.0 breaking churn is a cost. |

## 4. Findings by requirement

- **Frames at rest.** Bare three.js has no built-in demand mode: demand rendering is an
  application pattern (render on change/dirty, stop the loop when hidden) — and the held
  `rest` piece already implements exactly that pattern with tests and a bench (§2).
  Threlte ships the same idea as a default (`renderMode="on-demand"`, §5 #2). PlayCanvas
  documents `autoRender = false` + render-next-frame so "an idle scene leaves the GPU
  idle" (§5 #3). PixiJS documents ticker/manual-render control (§5 #4). Babylon.js exposes
  loop start/stop primitives but no demand default was found in its fetched docs, so idle
  behaviour is app-level work (§5 #5). Bevy, Godot and Phaser each own their loop/canvas;
  none documents a render-on-change mode in the pages fetched (§5 #6-#8).
- **WebGPU on the Windows target.** Tauri on Windows hosts the frontend in Microsoft Edge
  WebView2 (fetched prerequisites page, §10). WebView2 follows the Edge/Chromium line and
  auto-updates (Evergreen), so the practical floor is a recent Chromium, but the exact
  runtime/GPU/driver on the laptop is unknowable in advance: runtime detection
  (`navigator.gpu`, adapter may be absent) plus a WebGL2 fallback is the safe shape.
  three.js r186's `WebGPURenderer` tries a WebGPU backend and falls back to WebGL2
  (source fetched, §10). PlayCanvas likewise documents WebGPU with WebGL2 fallback and
  lists Edge on Windows among WebGPU-capable browsers (fetched, §10). Babylon.js documents
  a WebGPU engine alongside WebGL; the engine choice is made before scene creation, so
  fallback is the app's own detection work (§5 #5). PixiJS marks its WebGPURenderer
  experimental (fetched, §10). Phaser's display docs cover WebGL/Canvas only (fetched).
  Godot's web-export docs state verbatim that Godot does not support WebGPU (fetched, §10).
- **Memory.** Whole-entry bundle sizes measured this run (bundlephobia API, §10;
  whole-entry imports, not tree-shaken app bundles): three.js 0.186.0 ≈ 185 KB gzip,
  PlayCanvas ≈ 731 KB gzip (but PlayCanvas is tree-shakeable by registering only used
  systems, per its fetched standalone/bundle docs), Babylon.js core ≈ 1,898 KB gzip —
  about 10× the three.js entry. Bevy/Godot add a compiled wasm engine resident in the
  same webview heap plus JS glue.
- **Instancing / picking / labels / camera.** All eight can field 100+ units cheaply;
  the differences are in picking precision and label pipeline, detailed per candidate
  in §5. Headlines: three.js `InstancedMesh` raycast returns the instance id; Threlte
  wraps the same calls declaratively; PlayCanvas has a dedicated scene Picker but its
  in-canvas text needs an MSDF font asset (HTML/Svelte labels projected from world
  coordinates avoid that pipeline); Babylon.js thin-instance picking returns the exact
  instance index and its GUI `TextBlock` needs no font asset; PixiJS picks natively in
  2D and can share three.js's WebGL context (its fetched guide); Phaser picks natively
  in 2D; Bevy has picking examples/plugins in-tree; Godot picking is DIY ray queries.

## 5. Ranked candidates

Scores are weighted (/100) from §3. The honest close calls are PixiJS vs Babylon.js
(§5 #4/#5): PixiJS wins on fit/memory as a co-layer but is 2D-only, so Babylon.js is the
first full-3D replacement after PlayCanvas if a replacement is ever required.

| Rank | Candidate | Score |
|---:|---|---:|
| 1 | three.js (bare, held 0.186.x) | 93.5 |
| 2 | Threlte (over three.js) | 88.5 |
| 3 | PlayCanvas | 77.0 |
| 4 | PixiJS (2.5D co-layer over three.js) | 69.5 |
| 5 | Babylon.js | 67.5 |
| 6 | Bevy (wasm) | 57.5 |
| 7 | Phaser (2D framework) | 54.0 |
| 8 | Godot web export | 44.0 |

### #1 three.js, bare (held pinned version 0.186.x) — score 93.5

- Link: https://github.com/mrdoob/three.js · https://threejs.org/
- License: MIT. Cost: free ($0).
- Last release: r187 — 2026-10-30 (latest upstream at fetch time; the held/tested line
  is r186, see §2 History).
- Maturity: 121,314 stars, 37,305 forks (repo API fetched 2026-12-16); pushed 2026-12-16.
- Fit: This is the engine the held pieces already run on, at the exact versions in
  `world_lab/package.json`, so the Suite port is a copy. Frames at rest: no built-in
  demand mode, but the held `rest` piece (§2) is the demand pattern, tested. WebGPU:
  r186 `WebGPURenderer` source (fetched) tries WebGPU and falls back to WebGL2, and the
  classic WebGL renderer gives the manual render-on-change path. Instancing/picking:
  r186 `InstancedMesh` and `Raycaster` sources (fetched) — raycast over instances
  returns `instanceId`, which is the unit-selection query. Labels: r186 `CSS2DRenderer`
  source (fetched) projects DOM labels (Svelte can own them, updated only when dirty).
  Camera: r186 `OrbitControls` source (fetched) exposes a `change` event — a natural
  invalidate trigger for the `rest` loop. Memory: ≈185 KB gzip whole entry (fetched).
  Mounting in Svelte is the documented `$effect`-for-third-party/canvas pattern
  (fetched, §10) with teardown disposing the renderer. Cost of this pick: the loop and
  lifecycle glue are ours — but they are already written and tested in the pieces.
  In the Tauri 2 webview on the Windows laptop this runs unchanged: same renderer,
  same WebGL2 fallback, no second canvas to hide behind Svelte.

### #2 Threlte (Svelte binding over three.js) — score 88.5

- Link: https://github.com/Threlte/threlte
- License: MIT. Cost: free ($0).
- Last release: `@threlte/core` 8.7.0 — 2026-11-02; monorepo latest overall
  `@threlte/extras` 9.25.1 — 2026-12-15 (both fetched via release APIs).
- Maturity: 3,378 stars, 172 forks (repo API fetched 2026-12-16); very frequent patch
  releases (active, but a fast-moving target).
- Fit: A declarative Svelte 5 layer over the same three.js — no second engine, and its
  package declares peer ranges Svelte >=5 and three >=0.172 (fetched package.json), so
  it fits the held stack without replacing it. Frames at rest: its Canvas defaults to
  `renderMode="on-demand"` with manual `invalidate()` (fetched docs) — the cleanest
  out-of-the-box idle story of any candidate. Picking/instancing/labels: the
  `interactivity()` plugin and `<InstancedMesh>`/`<Instance>` components are documented
  (pages fetched). WebGPU: a `three/webgpu`-backed export exists, but the
  fetched docs note a Vite top-level-await wrinkle and that some extras are not yet
  migrated — real friction on Vite 7. Why not #1: it rewrites the held imperative
  three.js pieces (units/picking/rest) into declarative components for no rendering
  gain — the renderer, instancing, picking and fallback are three.js's either way —
  while adding a churn-prone layer between the sim and the scene. It would run inside
  the same Tauri 2 webview on Windows; the friction is rewrite plus churn, not the shell.

### #3 PlayCanvas (engine) — score 77.0

- Link: https://github.com/playcanvas/engine
- License: MIT (engine). Cost: engine free ($0) self-hosted; the hosted Editor is paid
  and is named as paid — Free $0/month, Personal $15/month, Organization $50/seat/month
  (pricing page fetched). Standalone use inside Tauri needs no plan.
- Last release: v2.24.4 — 2026-12-09.
- Maturity: 17,506 stars, 2,095 forks (repo API fetched 2026-12-16); a long 2.x release line (latest above).
- Fit: The strongest replacement engine on the two hardest constraints: its fetched
  render-on-demand doc (`autoRender = false`, render only when changed) is built for a
  shared-GPU laptop, and its fetched supported-browsers doc covers WebGPU with WebGL2
  fallback (Edge on Windows listed). Instancing is documented (hardware instancing,
  fetched); picking is a dedicated scene Picker (`getSelectionAsync`, fetched); a
  production camera-controls script exists (fetched). Labels are the friction: in-canvas
  text elements need an MSDF font asset (fetched) — mitigated by projecting Svelte HTML
  labels, updated only when dirty. Bundle: ≈731 KB gzip whole entry, mitigated by
  registering only used systems (fetched standalone doc). Why #3 not higher: it replaces
  the held three.js pieces and the tested `rest` loop outright; every gain must repay
  that rewrite.

### #4 PixiJS (2.5D/isometric co-layer) — score 69.5

- Link: https://github.com/pixijs/pixijs · https://pixijs.com/8.x/guides/third-party/mixing-three-and-pixi
- License: MIT. Cost: free ($0).
- Last release: v8.23.0 — 2026-11-11.
- Maturity: 49,142 stars, 5,224 forks (repo API fetched 2026-12-16).
- Fit: PixiJS is a 2D renderer, so as an *engine* for a 3D map it does not compete; its
  fetched "mixing three and Pixi" guide is what earns it #4 — it documents sharing
  three.js's single WebGL context for a 2D overlay layer (labels, isometric sprites over
  the 3D scene), with the render-loop guide (fetched) covering ticker/manual-render
  control for idle behaviour. WebGPU is its weak point: the fetched renderers guide marks the WebGPU
  renderer experimental, recommending WebGL for production — on WebView2 that means the
  shared-context WebGL path, not WebGPU. Use it only if the design pivots the map to
  isometric 2D or needs a 2D overlay; never as the 3D engine.

### #5 Babylon.js — score 67.5

- Link: https://github.com/BabylonJS/Babylon.js · https://doc.babylonjs.com/setup/support/webGPU/webGPUStatus
- License: Apache-2.0. Cost: free ($0) for commercial use under Apache-2.0.
- Last release: 9.40.0 — 2026-12-14.
- Maturity: 26,681 stars, 3,784 forks (repo API fetched 2026-12-16).
- Fit: The most complete single engine after PlayCanvas on paper: thin instances with
  exact per-instance picking (fetched thin-instances and picking pages), a GUI with
  `TextBlock` needing no font-asset pipeline (fetched), and a long-standing WebGPU
  engine beside WebGL (fetched status page).
  Two structural costs keep it at #5: the engine (WebGPU vs WebGL) is chosen before
  scene creation with no in-engine swap, so fallback on an unknown WebView2 runtime is
  our own detection code; and at ≈1,898 KB gzip whole entry it is roughly 10× the
  three.js entry resident in an always-on app (fetched, §4). It also replaces the held
  pieces, and no demand-render default was found in its fetched docs — idle is
  app-level loop control.

### #6 Bevy (wasm) — score 57.5

- Link: https://github.com/bevyengine/bevy
- License: MIT OR Apache-2.0 (dual; MIT licence file fetched). Cost: free ($0).
- Last release: v0.20.1 — 2026-10-28.
- Maturity: 50,488 stars, 5,192 forks (repo API fetched 2026-12-16); still pre-1.0 at
  0.20.x, so API stability between releases is a budget item rather than an assumption.
- Fit: A Rust ECS engine whose wasm build runs the `wgpu` graphics abstraction — real
  WebGPU-class rendering, but as a *separate runtime*: its own canvas/surface and loop,
  bridged to the Svelte page across the wasm/JS boundary. Within Bevy, the fetched
  automatic-instancing example shows many cubes in one draw call, and the fetched
  picking example uses its in-tree picking plugin — the 3D capability is genuine.
  Why #6: adopting it means abandoning the held three.js pieces for a second engine
  heap (compiled wasm + glue) whose loop and picking integration with Svelte must be
  built and owned, on a pre-1.0 API. Rational only as a wholesale replacement decision,
  never as a layer under the current stack. Inside a Tauri 2 page on Windows it would
  be a second runtime beside WebView2, not a guest in the Svelte page.

### #7 Phaser (2D framework) — score 54.0

- Link: https://github.com/phaserjs/phaser · https://docs.phaser.io/phaser/concepts/display
- License: MIT (library). Cost: free ($0) for the library used here.
- Last release: v4.3.0 — 2026-12-10.
- Maturity: 41,069 stars, 7,225 forks (repo API fetched 2026-12-16).
- Fit: A complete 2D game framework (display and GPU-sprite-layer docs fetched).
  Against the
  target: it renders on WebGL/Canvas only in its fetched display docs (no WebGPU
  path), and owns a separate canvas and RAF loop. It makes sense only if the world becomes
  a Phaser-native 2D game; as a layer inside the held Svelte + three.js stack it is a
  second engine competing with both. Hosted in the Tauri 2 webview on Windows it
  still owns its own canvas and loop beside Svelte's.

### #8 Godot web export — score 44.0

- Link: https://github.com/godotengine/godot · https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst
- License: MIT. Cost: free ($0).
- Last release: 4.8-stable — 2026-12-10.
- Maturity: 122,222 stars, 27,964 forks (repo API fetched 2026-12-16) — the largest
  community here, and the most mature export pipeline of the eight.
- Fit: Maturity is not the problem; embed shape is. The fetched export docs state that
  Godot does not support WebGPU (web export is WebGL2), and describe the exported page
  as insertable into an iframe: the game is a self-contained wasm/html island with its
  own canvas and loop, authored in Godot's editor in GDScript/scenes — wholly outside
  the npm/Svelte/TypeScript world the held pieces live in, talking to the host over a
  JS bridge. For a world whose every move must be a real command through the Suite,
  that island is the heaviest integration of the eight. Last, despite the maturity.
  Embedded in the Tauri 2 app on Windows it would sit in an iframe island inside
  WebView2, outside Svelte's lifecycle.

## 6. Recommendation (ONE pick)

**Pick: bare three.js at the held pinned 0.186.x line, driven by the held `rest`
render-on-demand piece and mounted/disposed from Svelte 5.**

Evidence:

- It is already held and tested at the exact Suite versions (three 0.186.1, Svelte
  5.57.1, Vite 7.3.6 — `world_lab/package.json:18-21`), with units, picking, hud and rest
  pieces built on it, so the port into Tauri is a copy, not a rewrite.
- Frames at rest are already solved and measured in the held stack: the `rest` piece
  renders only on change and its scripted 60 s bench rendered 0 idle frames and 0
  hidden frames (`world_lab/pieces/rest/README.md:128-139`).
- Its r186 WebGPU renderer falls back to WebGL2 in the same codebase (source fetched,
  §10) — the safe shape on Windows WebView2, where the runtime version floats; no rival
  offers that fallback without either replacing the stack (PlayCanvas, Babylon.js) or
  lacking WebGPU outright (Godot, Phaser) / marking it experimental (PixiJS).
- It is the smallest resident engine measured (≈185 KB gzip whole entry vs ≈1,898 KB
  for Babylon.js core, §4), and its fetched r186 primitives cover the whole brief:
  `InstancedMesh` + `instanceId` raycast picking, `CSS2DObject` labels, and
  `OrbitControls` change events as the loop's invalidate trigger.

What would change the pick: if a later build row shows the declarative Svelte scene
graph earns its rewrite cost in UI productivity, Threlte (#2) is the drop-in upgrade —
same renderer, `renderMode="on-demand"` by default. If three.js itself were ever to be
abandoned, PlayCanvas (#3) is the first replacement to evaluate.

## 7. Risks and checks for the later build row (this row installs nothing)

1. Prove WebGPU in the real Tauri Windows build: runtime-detect `navigator.gpu` and an
   adapter inside the actual WebView2 (prerequisites fetched, §10), with the WebGL2
   fallback path exercised — desktop-browser results are not evidence for WebView2.
2. Minimised/occluded Tauri webview vs `visibilitychange`: still unverified in any
   fetched source (recorded in `world_lab/pieces/rest/README.md:119-122`); keep gating
   on both visibility and intersection, as the `rest` piece does.
3. DOM labels must reposition only when camera/data is dirty; per-frame label updates
   would defeat frames-at-rest regardless of engine.
4. Cap pixel ratio and skip post-processing initially; on a shared laptop GPU those,
   not instance count at 100+, dominate frame cost.
5. Version bump question for later: r187 (2026-10-30) post-dates the held r186 line;
   any bump is that row's decision with the pieces' tests as the gate.

## 8. Sources

Deciding sources are the latest-release records fetched live on 2026-12-16. Age class
`tool-60d` = dated within the last 60 days of the study date (FAST subjects). The pinned
r186 record is history, not a deciding source (§2).

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | three.js latest release (r187) | 2026-10-30 | https://api.github.com/repos/mrdoob/three.js/releases/latest | tool-60d |
| S2 | Threlte core 8.7.0 release | 2026-11-02 | https://api.github.com/repos/Threlte/threlte/releases/tags/%40threlte%2Fcore%408.7.0 | tool-60d |
| S3 | Threlte latest release (extras 9.25.1) | 2026-12-15 | https://api.github.com/repos/Threlte/threlte/releases/latest | tool-60d |
| S4 | Babylon.js latest release (9.40.0) | 2026-12-14 | https://api.github.com/repos/BabylonJS/Babylon.js/releases/latest | tool-60d |
| S5 | PlayCanvas latest release (v2.24.4) | 2026-12-09 | https://api.github.com/repos/playcanvas/engine/releases/latest | tool-60d |
| S6 | Bevy latest release (v0.20.1) | 2026-10-28 | https://api.github.com/repos/bevyengine/bevy/releases/latest | tool-60d |
| S7 | Godot latest release (4.8-stable) | 2026-12-10 | https://api.github.com/repos/godotengine/godot/releases/latest | tool-60d |
| S8 | PixiJS latest release (v8.23.0) | 2026-11-11 | https://api.github.com/repos/pixijs/pixijs/releases/latest | tool-60d |
| S9 | Phaser latest release (v4.3.0) | 2026-12-10 | https://api.github.com/repos/phaserjs/phaser/releases/latest | tool-60d |

Licence, stars, forks and push dates for §5 come from the matching repo API URLs in
§10 (fetched 2026-12-16, HTTP 200 each); feature claims come from the docs/source URLs
in §10. No deciding claim rests on a source older than the window above except the
pinned-version history in §2.

## 9. Web searches made

The built-in web-search tool returned a "cancelled" error on every attempt this run
(no results, no HTTP status); those attempts are recorded honestly and were replaced by
direct fetches. Successful distinct searches: 5 (W7-W11 below), plus 6 failed attempts
(W1-W6) and 1 accepted-but-unusable probe (W12). Total distinct search queries made: 12.

| # | Query | How | Outcome |
|---|---|---|---|
| W1 | three.js latest release r187 WebGPU InstancedMesh 2026 | built-in web-search tool | Tool error: cancelled, no results |
| W2 | Threlte Svelte 5 renderMode on-demand WebGPU interactivity 2026 | built-in web-search tool | Tool error: cancelled, no results |
| W3 | Babylon.js 9 latest release WebGPU thin instances picking license 2026 | built-in web-search tool | Tool error: cancelled, no results |
| W4 | PlayCanvas engine latest release autoRender render on demand WebGPU fallback 2026 | built-in web-search tool | Tool error: cancelled, no results |
| W5 | Bevy 0.20 wasm WebGPU wgpu picking release 2026 | built-in web-search tool | Tool error: cancelled, no results |
| W6 | Godot 4.8 web export WebGL2 no WebGPU PixiJS Phaser 4 WebGPU 2026 | built-in web-search tool | Tool error: cancelled, no results |
| W7 | three.js r187 release WebGPU InstancedMesh | Bing search page fetched directly | HTTP 200; results noisy (generic "three" matches) — used as search evidence only, no deciding fact taken from it |
| W8 | three.js in:name (stars) | GitHub repository search API | HTTP 200; top hit mrdoob/three.js (121,314 stars at fetch) |
| W9 | threlte svelte (stars) | GitHub repository search API | HTTP 200; top hit threlte/threlte (3,378 stars at fetch) |
| W10 | babylonjs OR playcanvas engine (stars) | GitHub repository search API | HTTP 200; broad-query noise — candidate facts taken from the repos' own API pages instead |
| W11 | bevy OR godot OR pixijs OR phaser (stars) | GitHub repository search API | HTTP 200; surfaced godotengine/godot and bevyengine/bevy among top hits |
| W12 | three.js latest release 2026 | DuckDuckGo HTML search page fetched directly (https://html.duckduckgo.com/html/?q=three.js+latest+release+2026) | HTTP 202; accepted, no usable results — connectivity probe only, no deciding fact taken from it |

Every deciding URL below was then fetched directly from its primary source (official
repo, release API, or official docs) — no link in this file is taken from memory.

## 10. Every link opened, with HTTP status

All rows fetched in this run on 2026-12-16 by the runner (direct GET; status is the
final status after redirects). Reader sub-agents fetched pages in parallel during the
study; every URL cited in this file was re-fetched by the runner before writing, so
each row below is a runner fetch from this run.

| # | URL | HTTP |
|---|---|---:|
| 1 | https://api.github.com/repos/mrdoob/three.js | 200 |
| 2 | https://api.github.com/repos/mrdoob/three.js/releases/latest | 200 |
| 3 | https://api.github.com/repos/mrdoob/three.js/releases/tags/r186 | 200 |
| 4 | https://api.github.com/repos/Threlte/threlte | 200 |
| 5 | https://api.github.com/repos/Threlte/threlte/releases/latest | 200 |
| 6 | https://api.github.com/repos/Threlte/threlte/releases/tags/%40threlte%2Fcore%408.7.0 | 200 |
| 7 | https://api.github.com/repos/BabylonJS/Babylon.js | 200 |
| 8 | https://api.github.com/repos/BabylonJS/Babylon.js/releases/latest | 200 |
| 9 | https://api.github.com/repos/playcanvas/engine | 200 |
| 10 | https://api.github.com/repos/playcanvas/engine/releases/latest | 200 |
| 11 | https://api.github.com/repos/bevyengine/bevy | 200 |
| 12 | https://api.github.com/repos/bevyengine/bevy/releases/latest | 200 |
| 13 | https://api.github.com/repos/godotengine/godot | 200 |
| 14 | https://api.github.com/repos/godotengine/godot/releases/latest | 200 |
| 15 | https://api.github.com/repos/pixijs/pixijs | 200 |
| 16 | https://api.github.com/repos/pixijs/pixijs/releases/latest | 200 |
| 17 | https://api.github.com/repos/phaserjs/phaser | 200 |
| 18 | https://api.github.com/repos/phaserjs/phaser/releases/latest | 200 |
| 19 | https://raw.githubusercontent.com/Threlte/threlte/main/packages/core/package.json | 200 |
| 20 | https://unpkg.com/three%400.186.0/package.json | 200 |
| 21 | https://raw.githubusercontent.com/bevyengine/bevy/main/LICENSE-MIT | 200 |
| 22 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | 200 |
| 23 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js | 200 |
| 24 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/renderers/CSS2DRenderer.js | 200 |
| 25 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js | 200 |
| 26 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/webgpu/WebGPURenderer.js | 200 |
| 27 | https://github.com/mrdoob/three.js | 200 |
| 28 | https://threejs.org/ | 200 |
| 29 | https://github.com/Threlte/threlte | 200 |
| 30 | https://threlte.xyz/docs/learn/basics/render-modes | 200 |
| 31 | https://threlte.xyz/docs/reference/extras/interactivity | 200 |
| 32 | https://threlte.xyz/docs/reference/core/webgpu | 200 |
| 33 | https://threlte.xyz/docs/reference/extras/instanced-mesh | 200 |
| 34 | https://github.com/BabylonJS/Babylon.js | 200 |
| 35 | https://doc.babylonjs.com/setup/support/webGPU/webGPUStatus | 200 |
| 36 | https://doc.babylonjs.com/features/featuresDeepDive/mesh/copies/thinInstances | 200 |
| 37 | https://doc.babylonjs.com/features/featuresDeepDive/mesh/interactions/picking_collisions | 200 |
| 38 | https://doc.babylonjs.com/features/featuresDeepDive/gui/gui | 200 |
| 39 | https://github.com/playcanvas/engine | 200 |
| 40 | https://developer.playcanvas.com/user-manual/gaussian-splatting/building/render-on-demand.md | 200 |
| 41 | https://developer.playcanvas.com/user-manual/graphics/advanced-rendering/hardware-instancing.md | 200 |
| 42 | https://developer.playcanvas.com/user-manual/graphics/cameras/scene-picker.md | 200 |
| 43 | https://developer.playcanvas.com/user-manual/user-interface/text-elements.md | 200 |
| 44 | https://developer.playcanvas.com/user-manual/engine/standalone.md | 200 |
| 45 | https://developer.playcanvas.com/user-manual/engine/supported-browsers.md | 200 |
| 46 | https://developer.playcanvas.com/user-manual/graphics/cameras/camera-controls.md | 200 |
| 47 | https://playcanvas.com/pricing | 200 |
| 48 | https://github.com/bevyengine/bevy | 200 |
| 49 | https://raw.githubusercontent.com/bevyengine/bevy/main/examples/shader/automatic_instancing.rs | 200 |
| 50 | https://raw.githubusercontent.com/bevyengine/bevy/main/examples/picking/simple_picking.rs | 200 |
| 51 | https://github.com/godotengine/godot | 200 |
| 52 | https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst | 200 |
| 53 | https://github.com/pixijs/pixijs | 200 |
| 54 | https://pixijs.com/8.x/guides/third-party/mixing-three-and-pixi | 200 |
| 55 | https://pixijs.com/8.x/guides/concepts/render-loop | 200 |
| 56 | https://pixijs.com/8.x/guides/components/renderers | 200 |
| 57 | https://github.com/phaserjs/phaser | 200 |
| 58 | https://docs.phaser.io/phaser/concepts/display | 200 |
| 59 | https://docs.phaser.io/phaser/concepts/gameobjects/sprite-gpu-layer | 200 |
| 60 | https://v2.tauri.app/start/prerequisites/ | 200 |
| 61 | https://v2.tauri.app/start/frontend/vite/ | 200 |
| 62 | https://svelte.dev/docs/svelte/$effect | 200 |
| 63 | https://bundlephobia.com/api/size?package=three%400.186.0 | 200 |
| 64 | https://bundlephobia.com/api/size?package=%40babylonjs/core%409.40.0 | 200 |
| 65 | https://bundlephobia.com/api/size?package=%40babylonjs%2Fcore%409.40.0 | 200 |
| 66 | https://bundlephobia.com/api/size?package=playcanvas%402.24.4 | 200 |
| 67 | https://www.bing.com/search?q=three.js+r187+release+WebGPU+InstancedMesh | 200 |
| 68 | https://api.github.com/search/repositories?q=three.js+in:name&sort=stars&per_page=3 | 200 |
| 69 | https://api.github.com/search/repositories?q=threlte+svelte&sort=stars&per_page=3 | 200 |
| 70 | https://api.github.com/search/repositories?q=babylonjs+OR+playcanvas+engine&sort=stars&per_page=3 | 200 |
| 71 | https://api.github.com/search/repositories?q=bevy+OR+godot+OR+pixijs+OR+phaser&sort=stars&per_page=5 | 200 |
| 72 | https://html.duckduckgo.com/html/?q=three.js+latest+release+2026 | 202 |

Row 72 is the one non-200 fetch: an early connectivity probe of a search page, answered
202 (accepted for processing, no usable results); it is recorded for completeness and no
claim rests on it. Rows 64-65 are the same measurement fetched with two
percent-encoded package-name forms (both HTTP 200, same figures). The six built-in
web-search attempts (W1-W6, §9) returned no HTTP response at all (tool-level
cancellation) and therefore have no status to record.

FILES: studies/hunt-world-a1-runner.md (new; the only file in this row's commit)
