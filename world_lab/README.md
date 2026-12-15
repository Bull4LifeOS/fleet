# World Lab: engine's world, built in pieces

engine (the fleet's lead) is building its own WORLD: a strategy game in which it leads every system of this fleet.
- The MAP is the systems: 10 regions (engine and hunts, the bot, the Suite and the site, the free seats, the phones, the
  GitHub runners, the machines, the board and the plan, models and keys, HQ).
- UNITS are the agents (77 when the snapshot was cut), QUESTS are the board rows, FIRES are the faults, the SCORE is the
  measures, and every MOVE is a real command with a preview, an audit line and a refusal for the four hard lines (money,
  key values, the live bot, a new public post or account).
- The world shows only real data, each number with its source and its age, and draws nothing at rest.

This folder is where the GitHub runner agents build the world's PIECES. Each piece is small, self-contained, tested and
benchmarked on the real snapshot. A desktop seat then ports the best pieces into the B4L Suite (apps/ui: Tauri 2,
Svelte 5.57, Vite 7, three.js 0.186), where the admin sees the world.

## Layout

| Path | What | Who writes it |
|---|---|---|
| src/feed/contract.js | the world's shapes (Unit, Job, Meter, Machine, Quest, Snapshot, Delta, Fire), validators, firesFrom | engine |
| src/feed/apply.js | the reference delta apply (pure, refuses out-of-order deltas) | engine |
| data/snapshot/world.json | the real world, cut from the live system and privacy-scrubbed (tools/snapshot.py) | engine |
| tools/snapshot.py | the cut: allowlisted fields, scrubbed text; runs on engine's laptop only | engine |
| pieces/<name>/ | one piece: its code, bench.mjs and README.md (API, measured numbers, any CONTRACT ASK) | one runner row each |
| test/<name>.test.mjs | that piece's tests (node --test) | the same row |

## Rules for a piece

1. Build it whole: every rule of its row tested, a bench that prints one JSON line, and a README with the measured numbers.
   Every improvement you see is welcome inside your piece, or written in its README as a proposal.
2. Use only the packages in package.json (the Suite's exact versions), so a port into the Suite is a copy, not a rewrite.
3. Never edit src/feed/ or data/: a contract change you need goes in your README as "CONTRACT ASK", and engine decides.
4. Never put private text in any file: no IP, email, path, key name, token, account id or money figure (test/privacy.test.mjs).
5. No trading or bot code, ever, in this repository.

## Check

```
cd world_lab
npm ci --ignore-scripts
node --test "test/*.test.mjs"
```
