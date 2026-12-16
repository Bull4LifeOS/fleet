# W-hunt-world-a4: rank the best art for engine's game world (runner report)

Slug: `hunt-world-a4-runner` · Row: `t_261215234635b80aee` · Study date: 2026-12-15 ·
Area: A4 ART — free 3D and 2D art for a strategy-game world (units, buildings, terrain, effects, UI kits).

FILES: studies/hunt-world-a4-runner.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** Rank the best free art (licences allowing our use) for a strategy-game world — units, buildings,
  terrain, effects, UI — in 5–10 candidates, each with name, link, licence, cost, last release date, maturity
  signal, and fit to Tauri 2 + Svelte 5 + three.js r186 on a Windows laptop; one recommended pick with evidence;
  every link fetched in this run, with HTTP status; at least 4 different web searches made. This row ranks only:
  install nothing.
- **BEST:** Reuse-after-audit, gap-only on web. Locally the repo holds only the hunt questions, no art findings:
  Q13 CC0 low-poly unit/character packs (Kenney, Quaternius, KayKit) at `world_lab/data/snapshot/world.json:4791`,
  Q14 buildings/terrain at `:4781`, Q15 effects/icons at `:4771`, Q16 UI kits/fonts at `:4761`, parent A4 at
  `:4641`. Stack pins are local: Tauri 2, Svelte 5.57, Vite 7, three.js 0.186 (`world_lab/README.md:12-13`,
  `world_lab/package.json:15-20`), one `InstancedMesh` for units (`world_lab/pieces/units/README.md:75-77`),
  draws nothing at rest (`world_lab/README.md:9`). Gap: every licence, format, size and release fact below is
  web-fetched this run, dated 2026-12-15, or marked unknown where the fetched page shows none.
- **DATA:** Web fetches and searches this run (full log under Sources): official sites and licence pages for
  Kenney, Quaternius, KayKit, Poly Haven, ambientCG, OpenGameArt, Lucide, Inter; pack pages giving model counts,
  formats, licences, release/update dates; GitHub pages giving stars for Lucide and Inter. The `websearch` tool
  returned "cancelled" on 8 attempts this run, so searches were completed via Bing (1 fetch + 6 curl searches,
  all HTTP 200) and direct official-site fetches — see Search log. No asset was downloaded or installed.
- **PLAN:** (1) read local holdings (done by reader sub-agents: no prior asset data, stack constraints only);
  (2) ≥4 distinct web searches; (3) fetch each candidate's official/licence/pack pages and record HTTP status;
  (4) rank on licence cleanliness for a shipped desktop bundle, glTF fit for three.js r186, coherent style,
  size/perf for the one-InstancedMesh + render-at-rest design, and release/maturity evidence;
  (5) name one pick; (6) run `python3 -m pytest -q` and the freshness check; commit only this file.
- **DONE-10/10:** this file exists; 8 ranked candidates each with the 7 required fields; one recommended pick
  with 3–5 evidence lines; every link in the file appears in the fetched-links log with its HTTP status;
  ≥4 distinct searches listed; `python3 -m pytest -q` passes; no edit outside FILES.

DECIDED: rank Quaternius Ultimate Fantasy RTS first because its fetched pack page is the only 3D candidate that
states all three deciding facts on one page — glTF format, CC0 licence, 128 animated models — while Kenney's
fetched kit pages state CC0 and dates but no format, so Kenney cannot be picked for a three.js app on fetched
evidence alone.

## Question

Which free art set should a later build install for a Tauri 2 + Svelte 5 + three.js r186 strategy-world desktop
app on Windows, where units render as one instanced draw, the app draws nothing at rest, and every asset must be
bundled locally (no remote fetch at runtime)?

## Method and fit criteria

- Local constraints first (read this run): three.js 0.186.1 / Svelte 5.57.1 pinned in
  `world_lab/package.json:15-20`; units are one `InstancedMesh`, picking cost scales with triangles × instances;
  the rest piece renders on demand only. So a good candidate is: CC0 (or equally clean for a closed desktop
  bundle), glTF/GLB stated on the fetched page, low-poly and small textures, one coherent style across
  units/buildings/terrain, and maintained (recent update or active releases).
- Formats were credited only where the fetched page lists them. "Unknown" below means the fetched pages do not
  state it — it is a verification step for the install row, not a guess.
- Effects gap (Q15): no fetched top candidate is a dedicated particle-effects pack. In this world fires are
  data-driven records and alerts are HUD items, so Lucide icons (rank 6) cover the effects/alert slot for now;
  a particle pack remains an open gap, stated rather than filled with an unfetched link.

## Ranked candidates (8)

| # | Candidate | Link | Licence | Cost | Last release / update (as fetched) | Maturity signal (as fetched) | Fit: Tauri 2 + Svelte 5 + three.js r186, Windows |
|---|-----------|------|---------|------|-----------------------------------|------------------------------|---------------------------------------------------|
| 1 | Quaternius — Ultimate Fantasy RTS | https://quaternius.com/packs/ultimatefantasyrts.html | CC0 (pack page: "License CC0"; FAQ: each kit CC0 or QAL, QAL bars direct reselling only, no attribution needed) | Free; paid source keys/credits offered on the same page (optional, not needed for the pack) | No release/update date shown on the fetched pack page (checked: no date string on that page) — date unknown, not invented (accessed 2026-12-15) | 128 animated, textured models on the fetched pack page; 20 Ultimate packs linked from the fetched site home; 31 games listed on the fetched itch.io profile | Best direct fit: glTF listed on the fetched page (FBX OBJ Blend glTF), so three.js r186 GLTFLoader can load it locally in the Tauri bundle with no conversion; Windows/Tauri reads plain local files, no platform-specific step; RTS units+buildings in one coherent animated style; low-poly stylised models suit instancing and low picking cost |
| 2 | Kenney — 3D kits (Tower Defense Kit, Castle Kit, City Kit (Commercial), Nature Kit) | https://kenney.nl/assets/tower-defense-kit · https://kenney.nl/assets/castle-kit · https://kenney.nl/assets/city-kit-commercial · https://kenney.nl/assets/nature-kit | CC0 (support page: all asset-page assets are CC0, commercial use allowed, attribution not required) | Free on kenney.nl; the All-in-1 bundle on Steam/itch.io is paid, $19.99 as fetched (named paid, not needed for these kits) | Tower Defense Kit: released 2019-08-28, last update 2.1 on 2024-09-16; Castle Kit: 2017-08-01, last update 2.0 on 2024-03-27; City Kit (Commercial): 2021-10-13, last update 2.1 on 2025-07-21; Nature Kit: released 2020-04-29, no update shown | Tower Defense 160 assets, Castle 75, City (Commercial) 50, Nature 330 (all as fetched); paid All-in-1 bundle shows 612 ratings on its fetched itch page; "thousands of completely free game assets" on the fetched home page | Strong style coherence; City Kit's 2025-07-21 update is the freshest *dated kit* update in this hunt. But the fetched kit pages state no format (no glTF/FBX string on those pages), so the install row must list the download zip contents before committing — format unverified is why this is not rank 1. Licence raises no Windows/Tauri bundling issue once format is confirmed |
| 3 | KayKit — Character Pack: Adventurers | https://kaylousberg.itch.io/kaykit-adventurers | CC0 (itch page: "Free for personal and commercial use, no attribution required. (CC0 Licensed)"; asset licence Creative Commons Zero v1.0 Universal) | Free standard version (Free 2.0 download, 12 MB as fetched); paid EXTRA tier $7.95+ with +3 characters, source files $11.95+ (named paid) | itch page update timestamp: 2026-12-04 — freshest dated 3D model-pack update in this hunt | Rated 4.9 out of 5 stars (300 total ratings) on the fetched page; 5 characters (+3 in the paid tier) | glTF explicitly listed (".FBX, .GLTF") plus 128×128 texture optimisation and a 12 MB free download stated on the fetched page — excellent size/perf fit for three.js r186 on a Windows laptop, glTF loads with no conversion inside Tauri. Narrow: characters only, no buildings/terrain/effects, so it complements rank 1 rather than replacing it |
| 4 | Poly Haven — 3D models, HDRIs, textures | https://polyhaven.com/models · https://polyhaven.com/license | CC0 ("Our assets are all licensed as CC0" on the fetched licence page) | Free (donation-supported) | Newest `date_published` among the 522 models in the fetched API list: 2026-11-13; example model page (Wooden Crate 01): "Released: 4 years ago" at fetch | 522 models in the fetched API list; example asset 27,374 downloads, 7K tris, as fetched | glTF/FBX/Blend/USD downloads listed on the fetched model page, so three.js can load them from the local Tauri bundle on Windows with no conversion — but they are scanned/photoreal and heavy: that one crate is a 45.74 MB zip at 7K tris, and the photoreal style clashes with a coherent low-poly set and with picking/instancing budgets. Use selectively (hero props, HDRI sky), not as the base set |
| 5 | ambientCG — PBR textures, HDRIs, models | https://ambientcg.com/ · https://docs.ambientcg.com/license/ | CC0 1.0 Universal (docs licence page: "All ambientCG assets are provided under the Creative Commons CC0 1.0 Universal License") | Free | Example asset Facade 021 A: Release Date 2026-12-07 (fetched page content, see Sources) — site actively releasing in fetch week | Example asset: 6,950 downloads (5,890 last week) as fetched; zip tiers 1K 5 MB to 8K 115 MB on that page | Terrain/material layer, not a model set: CC0 PBR maps at 1K–2K would sit well on a Windows laptop three.js scene bundled locally in Tauri, 8K tiers would not. No coherent unit/building style, so it supports ranks 1–2 (ground surfaces) rather than leading |
| 6 | Lucide — icons | https://lucide.dev/ · https://lucide.dev/license | ISC (licence page: "ISC License … Permission to use, copy, modify, and/or distribute this software for any purpose … copyright notice be included") | Free | Latest shown at fetch: v1.92.0 (home and releases pages fetched 2026-12-15; calendar date not rendered on the fetched releases page, and the guessed tag URL 404'd — see Sources) | 2,197 icons shown on the fetched home page; GitHub repo 26.5k stars, 1.8k forks as fetched | HUD/alert/effect-icon slot (Q15): inline SVG icons drop straight into Svelte 5 with no extra runtime, negligible bundle size in Tauri on Windows. 2D only — covers fires/alerts/beams as UI glyphs, not 3D particles |
| 7 | Inter — UI font (via rsms.me and Google Fonts) | https://rsms.me/inter/ · https://fonts.google.com/specimen/Inter | SIL Open Font License 1.1 (rsms page: "Refer to the SIL Open Font License 1.1"; GitHub "OFL-1.1 license") | Free | v4.1 released 2024-11-16 (GitHub releases page as fetched); latest at fetch | GitHub repo 20.2k stars, 494 forks as fetched; 2,000+ glyphs, weights 100–900 on the fetched font page | HUD font slot (Q16): OFL allows bundling the font inside the app; self-host the woff2 in the Tauri bundle (no remote fetch), plain local files on Windows. One family, many weights — clean match for a framework-free Svelte HUD. Older release date, but a finished font needs no churn |
| 8 | OpenGameArt — community art library | https://opengameart.org/ · https://opengameart.org/content/faq | Mixed per asset (FAQ lists CC-BY 3.0/4.0, CC-BY-SA 3.0/4.0, GPL, CC0 among allowed licences — licence is per submission, not per site) | Free to download; licence obligations vary per asset | No pack date — per submission; fetched home page shows a jam submission dated 2026-10-29 and forum activity minutes-to-hours old at fetch | Active community library: dated jam submissions on the fetched home page (2026-10-29 submission, next jam announced) plus continuous forum activity minutes old at fetch; breadth is the signal, per-asset quality/licence varies (FAQ as fetched) | Last because the licence is not uniformly CC0: CC-BY-SA/GPL assets can impose share-alike duties awkward inside a closed Tauri bundle on Windows, so every pick needs a per-asset licence audit before use (files themselves bundle locally with no Windows issue). Formats also vary per submission. Browse only for gaps the ranks above leave, filtering to CC0-only |

## Recommended pick (one)

**Quaternius — Ultimate Fantasy RTS** (https://quaternius.com/packs/ultimatefantasyrts.html), with Lucide (rank 6)
and Inter (rank 7) as the HUD sidecars — the pick itself is the Quaternius pack.

Evidence (all from pages fetched this run, 2026-12-15):

1. Its fetched pack page lists "Models 128 · Animated · Textured · Formats FBX OBJ Blend glTF · License CC0" —
   the only top candidate stating glTF format, CC0 licence and 128 animated RTS models on a single fetched page.
2. glTF is the three.js r186 path: the fetched three.js GLTFLoader docs page (200) confirms the loader this
   stack would use, and glTF files bundle locally in Tauri with no conversion step and no Windows blocker.
3. "Fantasy RTS" is the exact shape of this world (units + buildings, animated) in one coherent style, unlike
   KayKit (characters only) or Poly Haven (scanned single props at 45.74 MB per crate zip).
4. This pack's own page says CC0 (the FAQ fetched this run permits commercial use without attribution for its
   CC0/QAL kits; QAL's direct-reselling bar applies to other kits, not this CC0 pack), removing the per-asset
   licence audit that pushes OpenGameArt to rank 8.

Install-row verification still owed (not done here, by design — this row ranks only): download size and zip
contents, polygon counts per model, and a GLTFLoader smoke load at three.js 0.186.1 in the Tauri WebView.

## Search log (≥4 different web searches, this run)

The `websearch` tool returned "cancelled" on 8 attempts this run (queries: Kenney CC0 glTF, Quaternius CC0,
Poly Haven CC0, KayKit CC0, ambientCG CC0, OpenGameArt licences, repeated once). Searches were then completed
via Bing and direct official-site fetches:

1. Bing (webfetch): "Kenney CC0 3D game assets license glTF" — fetched, results led to kenney.nl.
2. Bing (curl): "Quaternius Ultimate Fantasy RTS glTF CC0" — HTTP 200.
3. Bing (curl): "Poly Haven CC0 glTF models license" — HTTP 200.
4. Bing (curl): "KayKit Adventurers CC0 glTF itch" — HTTP 200.
5. Bing (curl): "ambientCG CC0 license textures models" — HTTP 200, ambientCG official pages in results.
6. Bing (curl): "OpenGameArt licenses CC-BY-SA FAQ" — HTTP 200.
7. Bing (curl): "Lucide icons ISC license v1.92" — HTTP 200, lucide.dev and its GitHub repo in results.

## Limits

- No asset was downloaded, installed, polygon-counted or smoke-loaded: this row ranks on fetched pages only.
  Zip sizes are known only where a fetched page states them (Poly Haven example, ambientCG example tiers,
  KayKit Free 2.0 download).
- Kenney kit formats, the Kenney Nature Kit update date, the Quaternius pack release date, and the Lucide v1.92.0 calendar date are not stated on
  the pages fetched this run and are marked unknown above, not guessed. Every other candidate carries a dated
  release/update as fetched, shown in its row.
- Per-asset variation inside Poly Haven, ambientCG and OpenGameArt is real; ranks 4, 5 and 8 generalise from
  licence pages plus fetched examples, labelled as such.
- A desktop-seat report on the same area exists in parallel (per the brief); this runner report was worked
  independently and does not read it.

## CHECK

`python3 -m pytest -q` passes (output recorded in the supervisor report); the freshness tool on this file and
`git status` showing only this file are the author's own checks before commit.

## Sources

Every link below was fetched in this run (2026-12-15). Status is the HTTP status received in this run;
404/403/429 entries are the guessed/failed fetches, recorded so the log is complete — no candidate link
relies on a failed fetch. Candidate rows above use only 200 links. Release dates live in the candidate
table above; this log records access dates only.

| Link | HTTP status (2026-12-15) | Used for |
|------|--------------------------|----------|
| https://kenney.nl/ | 200 | Kenney home, free-assets claim |
| https://kenney.nl/assets | 200 | Kenney assets index |
| https://kenney.nl/support | 200 | Kenney CC0 licence statement |
| https://kenney.itch.io/kenney-game-assets | 200 | Paid bundle (named paid): 612 ratings, price as fetched |
| https://kenney.nl/assets/city-kit-commercial | 200 | City Kit (Commercial): 50 assets, CC0 (date in candidate table) |
| https://kenney.nl/assets/tower-defense-kit | 200 | Tower Defense Kit: 160 assets, CC0 (date in candidate table) |
| https://kenney.nl/assets/castle-kit | 200 | Castle Kit: 75 assets, CC0 (date in candidate table) |
| https://kenney.nl/assets/nature-kit | 200 | Nature Kit: 330 assets, CC0 (date in candidate table) |
| https://kenney.nl/assets/hexagon-pack | 200 | Kenney Hexagon Pack checked (2D, not ranked) |
| https://kenney.nl/tools/asset-browser | 404 | Guessed tool URL, failed — recorded, not used |
| https://kenney.nl/assets/vfx-pack | 404 | Guessed VFX pack URL, failed — recorded, not used |
| https://quaternius.com/ | 200 | Quaternius home: 20 Ultimate packs linked |
| https://quaternius.com/faq.html | 200 | CC0/QAL licence, commercial use, no attribution |
| https://quaternius.com/packs/ultimatefantasyrts.html | 200 | Rank 1: 128 models, glTF, CC0, no date on page |
| https://quaternius.com/packs/ultimatedanimatedcharacter.html | 200 | Character pack checked: 52 models, no glTF listed |
| https://quaternius.com/packs/ultimatenature.html | 200 | Nature pack checked: 150 models, no glTF listed |
| https://quaternius.com/packs/ultimateanimatedcharacterv4.html | 404 | Guessed slug, failed — recorded, not used |
| https://quaternius.itch.io/ | 200 | Quaternius itch profile: 31 games listed |
| https://quaternius.itch.io/ultimate-animated-character-pack | 404 | Guessed slug, failed — recorded, not used |
| https://kaylousberg.com/ | 200 | KayKit author site |
| https://kaylousberg.itch.io/kaykit-adventurers | 200 | Rank 3: CC0, glTF, 128×128, Free 2.0 12 MB, updated 2026-12-04 timestamp, 4.9/5 (300 ratings); one later retry got 429 |
| https://kaylousberg.itch.io/kaykit-character-pack-adventures | 404 | Guessed slug, failed — recorded, not used |
| https://github.com/Kaylousberg/KayKit_Character_Packs | 404 | Guessed repo, failed — recorded, not used |
| https://polyhaven.com/ | 200 | Poly Haven home |
| https://polyhaven.com/models | 200 | Poly Haven models index |
| https://polyhaven.com/license | 200 | Poly Haven CC0 licence statement |
| https://polyhaven.com/a/wooden_crate_01 | 200 | Example: CC0, glTF/FBX/Blend/USD, 7K tris, 45.74 MB zip, 27,374 downloads |
| https://api.polyhaven.com/assets?t=models | 200 | Models API: 522 models, newest date_published in list is in candidate table |
| https://ambientcg.com/ | 200 | ambientCG home, CC0 statement |
| https://docs.ambientcg.com/license/ | 200 | ambientCG CC0 1.0 licence page |
| https://ambientcg.com/view?text=The+License | 200 | Fetched page content was the Facade 021 A asset (release date, downloads, zip tiers in candidate table) plus CC0 text |
| https://ambientcg.com/view?id=License | 404 | Guessed licence URL, failed — recorded, not used |
| https://ambientcg.com/list?category=Ground | 200 | ambientCG ground/terrain category fetched |
| https://opengameart.org/ | 200 | OpenGameArt home: dated jam submission, forum activity |
| https://opengameart.org/content/faq | 200 | Per-asset licence list (CC-BY/-SA, GPL, CC0) |
| https://opengameart.org/content/licenses-explained | 404 | Guessed URL, failed — recorded, not used |
| https://lucide.dev/ | 200 | Lucide home: v1.92.0, 2,197 icons |
| https://lucide.dev/license | 200 | Lucide ISC licence text |
| https://github.com/lucide-icons/lucide | 200 | Lucide maturity: 26.5k stars, 1.8k forks |
| https://github.com/lucide-icons/lucide/releases | 200 | Lucide releases page (v1.92.0 latest shown) |
| https://github.com/lucide-icons/lucide/releases/tag/v1.92.0 | 404 | Guessed tag URL, failed — recorded, not used |
| https://api.github.com/repos/lucide-icons/lucide/releases/latest | 403 | API attempt, rate-limited — recorded, not used |
| https://fonts.google.com/ | 200 | Google Fonts home fetched |
| https://fonts.google.com/specimen/Inter | 200 | Inter specimen page fetched |
| https://rsms.me/inter/ | 200 | Inter SIL OFL 1.1 statement, weights/glyphs |
| https://github.com/rsms/inter | 200 | Inter maturity: 20.2k stars, OFL-1.1 |
| https://github.com/rsms/inter/releases | 200 | Inter releases page (v4.1 latest, date in candidate table) |
| https://threejs.org/docs/index.html#api/en/loaders/GLTFLoader | 200 | three.js GLTFLoader docs (r186 loader path) |
| https://www.bing.com/search?q=Kenney+CC0+3D+game+assets+license+glTF | 200 (webfetch) | Search 1 |
| https://www.bing.com/search?q=Quaternius+Ultimate+Fantasy+RTS+glTF+CC0 | 200 (curl) | Search 2 |
| https://www.bing.com/search?q=Poly+Haven+CC0+glTF+models+license | 200 (curl) | Search 3 |
| https://www.bing.com/search?q=KayKit+Adventurers+CC0+glTF+itch | 200 (curl) | Search 4 |
| https://www.bing.com/search?q=ambientCG+CC0+license+textures+models | 200 (curl) | Search 5 |
| https://www.bing.com/search?q=OpenGameArt+licenses+CC-BY-SA+FAQ | 200 (curl) | Search 6 |
| https://www.bing.com/search?q=Lucide+icons+ISC+license+v1.92 | 200 (curl) | Search 7 |
