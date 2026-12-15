# W-hunt-world-a5: rank the best live feed for engine's game world

## INTENT

The lead (engine) is building its own WORLD: a strategy game in which it leads every system of this fleet - the map is
the systems, agents are units, work rows are quests, faults are fires and the measures are the score, and every move is a
real command. Before the design, the fleet hunts the best tools and know-how. This row's area (A5 LIVE FEED): how a game world reads a live system without polling waste: JSON feeds published every minute -> an event stream (SSE, WebSocket, Tauri events), a client-side state store, delta updates and a replay of the last hour; what game netcode, Grafana Live and OpenTelemetry-based tools do.
A desktop seat hunts the same area in parallel; the two reports are compared, so work on your own. Free things only (a
paid tool is named as paid). Install nothing: this row ranks; a later build installs.

## OPEN ROWS

The five other W-hunt-world rows each own one other area (a1..a6) and one other file; no other open row writes
studies/hunt-world-a5-runner.md.

## DONE WHEN

1. studies/hunt-world-a5-runner.md exists with: the top 5-10 candidates ranked, each with name, link, license, cost
   (free/paid), last release date, a maturity signal (stars, users, releases) and its fit to a Tauri 2 + Svelte 5 +
   three.js r186 desktop app on a Windows laptop; ONE recommended pick with 3-5 lines of evidence; and a list of every
   link you opened with the HTTP status you got.
2. Every link in the file was fetched in this run (no link from memory), and at least 4 different web searches were made.
3. `python3 -m pytest -q` passes with no edit outside FILES.

## FILES

- studies/hunt-world-a5-runner.md

## CHECK

`python3 -m pytest -q`
