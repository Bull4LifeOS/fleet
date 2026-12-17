# W-world-w62-14: chart-billboard - charts stood in the world, one panel per region

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the CHART BILLBOARD, which puts the charts INTO the world: a panel standing at the back edge of its region,
facing the default camera, showing any chart piece's SVG as a texture, so the admin reads the runners' idle board above
the runners and the cards' duty above the machines instead of floating text.
- `createBillboards(THREE, {layoutResult, camera, rasterize})` returns `{set(panels), update(), stats(), dispose()}`;
  a panel is `{region, key, svg, widthM}`. `rasterize(svg, w, h)` is injected: in a browser an Image from a data
  URL drawn to a canvas, then a CanvasTexture; in tests a stub that counts calls.
- re-rasterise only when a panel's SVG string changes (a hash); an unchanged string costs nothing and update()
  returns false (0 frames at rest, as the landed `rest` piece asks).
- texel density: at the default camera each panel shows at least 1 texel per screen pixel at 1707x960, computed from
  fov, distance and panel size; the texture size follows, capped at 1024 px.
- at most 2 panels per region and 12 in the world; an extra panel is refused with a reason, never dropped silently.
- one draw call per panel (the frame drawn into the same canvas as the chart).

World A fault it fixes: dashboards of floating text with no charts; the charts now stand where their numbers live.

## OPEN ROWS

- W-world-w62-07..13 make the chart SVGs; this piece only shows them. W3-11 beacons-signs has a name-plate face for
  text; this panel is a flat plane of its own. Edit none of their folders.
- Build on the landed pieces, never edit them: `pieces/layout`, `pieces/scene/plan.mjs` (`groundRect`),
  `pieces/rest/rest.js`, `pieces/labels` (its screen-space budget idea).

## DONE WHEN

- `cd world_lab && npm ci --ignore-scripts && node --test pieces/chart-billboard/billboard.test.mjs` passes, a test
  per rule, each watched failing first:
- every panel lies inside its region's ground rect at its back edge; no two panels overlap in screen space at the
  scene piece's default camera (projected corners) for the real snapshot's layout;
- set() with the same SVG strings twice calls rasterize once per panel; one changed string calls it once more;
- the texel-density formula holds for 3 planted camera distances; the 1024 px cap applies;
- the 13th panel and a third panel in one region are refused with a reason;
- dispose() frees every texture, geometry and material exactly once (counted).
- `node world_lab/pieces/chart-billboard/bench.mjs` prints one JSON line: panels, draw calls, ms for set() of 12.
- README.md: the API, the density rule, the measured numbers, and how the Suite rasterises an SVG.

## FILES

- world_lab/pieces/chart-billboard/billboard.mjs (new)
- world_lab/pieces/chart-billboard/billboard.test.mjs (new)
- world_lab/pieces/chart-billboard/bench.mjs (new)
- world_lab/pieces/chart-billboard/README.md (new)
