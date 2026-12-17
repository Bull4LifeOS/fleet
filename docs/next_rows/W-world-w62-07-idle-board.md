# W-world-w62-07: idle-board - one square per agent, red when it idles while its rows wait

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the IDLE BOARD, the world's chart of its loudest fault: one square per agent in rows by region (contract
order), each square coloured by state, so the admin counts idle agents at a glance instead of reading names.
- working: teal square. stopped: grey square with a diagonal slash. waiting: amber square with a centre dot.
- IDLE WHILE ROWS WAIT: red square with a heavy outline and a "!": a waiting unit for which the board holds a todo
  quest whose `assignee` is that unit. W-world-w62-05 (agent-formation) uses this same rule for `idleWithWork`.
- each region row starts with its name and "idle n / m"; inside a row: red, amber, teal, grey, then by id (stable).
- title: "9 agents idle while 14 rows wait" (the red agents and the todo rows assigned to them), plus "12 rows
  unassigned" for todo quests with no assignee; "no agent idle while rows wait" when none.
- each square carries `data-id` and `data-state` and a `<title>` (id, state, rows waiting) for the Suite's hover.
- 120 agents fit a 1707x960 panel (square 14 px, gap 3 px).

World A fault it fixes: agents sit idle while work exists and he cannot see it; one glance now shows who and how many.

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
- Landed seat-workload (README only: open quests per seat, an idle flag), seat-health (alive/waiting/stopped rollup)
  and world-summary (one text line) are data and text; this row is the chart. Read them; edit none.

## DONE WHEN

- `node --test world_lab/pieces/idle-board/idle-board.test.mjs` passes, a test per rule, each watched failing first:
- the numbers equal an independent recount from the fixture made inside the test;
- two runs give byte-identical SVG; it holds no NaN, undefined or Infinity; every fill and stroke is a token above;
- each mark colour has contrast at least 3:1 on the surface (WCAG relative luminance, computed in the test);
- empty input renders the `no reader yet` state, and the fixture passes validateSnapshot and applies delta by delta;
- no square overlaps another and all lie inside the viewBox for 1, 77 and 120 agents;
- the real snapshot (world_lab/data/snapshot/world.json) renders: square count and per-state counts equal a recount.
- `node world_lab/pieces/idle-board/bench.mjs` prints one JSON line: input size and ms for model plus svg at 10x the fixture.
- README.md: the API, the rule behind each number, the bench, and preview.svg shown.

## FILES

- world_lab/pieces/idle-board/idle-board.mjs (new)
- world_lab/pieces/idle-board/idle-board.test.mjs (new)
- world_lab/pieces/idle-board/fixture.json (new)
- world_lab/pieces/idle-board/preview.svg (new)
- world_lab/pieces/idle-board/bench.mjs (new)
- world_lab/pieces/idle-board/README.md (new)
