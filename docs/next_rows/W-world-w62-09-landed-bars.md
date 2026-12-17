# W-world-w62-09: landed-bars - rows landed per hour over 24 h, dry hours marked

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: LANDED BARS, rows landed per hour over the last 24 h: 24 teal bars with the count on each non-zero bar, and
every DRY HOUR (no row landed while at least one row was open) marked with an amber tick under the axis.
- a landing is an upsert that moves a quest to status `done` from another status; a `remove` op is never counted
  (a removal can be a void). If the live feed drops finished rows by remove alone, the README files a CONTRACT ASK:
  the feed should upsert `done` before the remove.
- hours are UTC clock hours ending at the fixture's last delta; tick labels every 3 h.
- `opts.by = 'lane'` stacks the bars by quest lane (at most 4 lanes, the rest "other"), each with a direct label.
- title: "38 rows landed in 24 h; 5 dry hours, the last at 14:00Z".

World A fault it fixes: he cannot see how the world helps the lead lead. The fleet's output per hour, and the hours it
stalled, read in one look.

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
- Landed quest-dwell (stage dwell histogram), evidence-lane (READY and FIX events per row) and stale-claims are data
  pieces; edit none.

## DONE WHEN

- `node --test world_lab/pieces/landed-bars/landed-bars.test.mjs` passes, a test per rule, each watched failing first:
- the numbers equal an independent recount from the fixture made inside the test;
- two runs give byte-identical SVG; it holds no NaN, undefined or Infinity; every fill and stroke is a token above;
- each mark colour has contrast at least 3:1 on the surface (WCAG relative luminance, computed in the test);
- empty input renders the `no reader yet` state, and the fixture passes validateSnapshot and applies delta by delta;
- a quest that goes done, back to claimed, then done again counts twice; a removed quest never counts.
- `node world_lab/pieces/landed-bars/bench.mjs` prints one JSON line: input size and ms for model plus svg at 10x the fixture.
- README.md: the API, the rule behind each number, the bench, and preview.svg shown.

## FILES

- world_lab/pieces/landed-bars/landed-bars.mjs (new)
- world_lab/pieces/landed-bars/landed-bars.test.mjs (new)
- world_lab/pieces/landed-bars/fixture.json (new)
- world_lab/pieces/landed-bars/preview.svg (new)
- world_lab/pieces/landed-bars/bench.mjs (new)
- world_lab/pieces/landed-bars/README.md (new)
