# W-world-w62-10: burn-gauge - weekly quota used against the week's pace, per account

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the BURN GAUGE: for each paid account, how much of its weekly quota is used against how much of the week is
gone, because quota left at the reset is waste the lead must see early. One horizontal bullet bar per account (a
gauge of two numbers, not a dial):
- the bar is used %; a tick is the share of the week elapsed (the pace); the end label is the projected use at reset
  (used / elapsed x 100, capped in the label at "over 100 %").
- projected under 85 %: amber (quota will be wasted); 85-100 %: teal; over 100 %: red (runs out before the reset).
- input: meter-shaped records `{id: 'burn:<label>', region: 'R9', value: <used %>, level, target, why}` and
  `opts.windows = {<label>: {start, end}}`; elapsed is computed at the snapshot's `at`. A window not started or
  already ended is stated in words, never drawn as 0.
- labels are generic ("account A", "account B"), never a real account name; more than 8 accounts: the 8 worst by
  projection and "+n more".
- title: the worst account ("account B ends the week near 64 %: 36 % unused").

World A fault it fixes: agents idle while rows wait, which is paid quota burning to nothing. The waste shows days
before the reset, while the lead can still put seats to work.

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
- The lead's burn meter lives outside this repo; the Suite port feeds it real values locally. No open row draws burn.

## DONE WHEN

- `node --test world_lab/pieces/burn-gauge/burn-gauge.test.mjs` passes, a test per rule, each watched failing first:
- the numbers equal an independent recount from the fixture made inside the test;
- two runs give byte-identical SVG; it holds no NaN, undefined or Infinity; every fill and stroke is a token above;
- each mark colour has contrast at least 3:1 on the surface (WCAG relative luminance, computed in the test);
- empty input renders the `no reader yet` state, and the fixture passes validateSnapshot and applies delta by delta;
- planted windows: at 50 % elapsed and 20 % used the projection is 40 % (amber); at 90 % elapsed and 95 % used it is
  over 100 % (red); a window ending before `at` reads "window ended".
- `node world_lab/pieces/burn-gauge/bench.mjs` prints one JSON line: input size and ms for model plus svg at 10x the fixture.
- README.md: the API, the rule behind each number, the bench, and preview.svg shown.

## FILES

- world_lab/pieces/burn-gauge/burn-gauge.mjs (new)
- world_lab/pieces/burn-gauge/burn-gauge.test.mjs (new)
- world_lab/pieces/burn-gauge/fixture.json (new)
- world_lab/pieces/burn-gauge/preview.svg (new)
- world_lab/pieces/burn-gauge/bench.mjs (new)
- world_lab/pieces/burn-gauge/README.md (new)
