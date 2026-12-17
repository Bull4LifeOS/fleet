# W-world-w62-08: region-sparks - ten 24 h sparklines, working agents and fires per region

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: REGION SPARKS, ten small line charts (2 rows of 5, one per region in contract order) over the last 24 h in
48 half-hour steps: working agents (teal line) and open fires (red line, from `firesFrom` of each replayed state).
- each panel: the region's short name, both end values labelled at the line ends, the day's peak marked with a dot.
- the value at a step is the state as of that step's end: replay the snapshot and deltas through applyDelta and
  sample at each step end; steps before the first reading are gaps (no line), never 0.
- one shared y scale per series across the ten panels, so heights compare; the desc says so.
- a region with no unit and no fire all day shows `no reader yet` instead of a flat line.
- title: the biggest change of the day ("Runners: working 3 to 31 since 06:00Z; fires flat").

World A fault it fixes: walls of text and no charts. Where work and fires moved today reads in one look, which is how
the world helps the lead lead.

## CHART RULES (shared by W-world-w62-07..13)

- One pure ES module, no DOM and no package: `model(input, opts)` returns the numbers, each with its source and age
  (a missing reading is `no reader yet`, never a 0); `svg(model, opts)` returns one SVG string with a fixed viewBox,
  `role="img"`, a `<title>` and a `<desc>`. The Suite ports it as `{@html svg(model(feed))}` with no rewrite.
- The title states the FINDING with its number, never the subject alone. Direct labels, no legend under 4 series, and
  a source and as-of line at the foot ("feed: units, quests - 4 min old").
- Tokens only: working teal #00d4aa, waiting amber #ff8c42, stopped grey #8a8f98, alarm red #ff4d4d, brass #f0b429,
  GPU purple #9b6dff, surface slate #1b2129, text #e6e8eb, grid #3a4350 (fewer and fainter than the marks). Tabular
  figures, no text under 11 px, no word cut. Colour is never the only code: a shape, mark or label carries each state.
- Input is the world feed shape: a b4l-world/1 snapshot plus its deltas (world_lab/src/feed/contract.js, replayed with
  world_lab/src/feed/apply.js; import them, never edit them). `fixture.json` is SYNTHETIC `{snapshot, deltas}`, valid
  under validateSnapshot and applyDelta. The repo is public: no fund amount, no `$`, no account name or id, no path.
- `preview.svg` is the fixture's render, committed: the lead shows it to the admin.

## OPEN ROWS

- W-world-w62-07..13 are this wave's charts, one folder each; W-world-w62-14 (chart-billboard) stands them in the world.
- engine's new lead console in the Suite is landing now: never edit it; this piece is the world's own chart.
- Landed region-heat-strip (machine load samples per region, data only), weather-line (one text line per region) and
  diff-trend (series over snapshots, data only): reuse what fits by import; edit none.

## DONE WHEN

- `node --test world_lab/pieces/region-sparks/region-sparks.test.mjs` passes, a test per rule, each watched failing first:
- the numbers equal an independent recount from the fixture made inside the test;
- two runs give byte-identical SVG; it holds no NaN, undefined or Infinity; every fill and stroke is a token above;
- each mark colour has contrast at least 3:1 on the surface (WCAG relative luminance, computed in the test);
- empty input renders the `no reader yet` state, and the fixture passes validateSnapshot and applies delta by delta;
- a planted gap (no delta for 3 h) draws as a gap, and a delta at a step's last second counts in that step.
- `node world_lab/pieces/region-sparks/bench.mjs` prints one JSON line: input size and ms for model plus svg at 10x the fixture.
- README.md: the API, the rule behind each number, the bench, and preview.svg shown.

## FILES

- world_lab/pieces/region-sparks/region-sparks.mjs (new)
- world_lab/pieces/region-sparks/region-sparks.test.mjs (new)
- world_lab/pieces/region-sparks/fixture.json (new)
- world_lab/pieces/region-sparks/preview.svg (new)
- world_lab/pieces/region-sparks/bench.mjs (new)
- world_lab/pieces/region-sparks/README.md (new)
