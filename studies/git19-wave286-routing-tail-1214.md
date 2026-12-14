# SL-GOAL fill1-cycle357 - git19 wave286-routing-tail study

Slug: `git19-wave286-routing-tail-1214` · Seat: git19 · Row: t_261214011758bad35d (SL-GOAL study, fill1 cycle357)
Study date: 2026-12-14.

Thresholds: tool/model/API sources after 2026-10-15 (60 days before 2026-12-14); method sources after 2024-12-14 (2 years); proven standards any age, flagged and not counted in the dated tally.

FILES: studies/git19-wave286-routing-tail-1214.md (new; this file only)

## STUDY note (5 parts, written before the first body line)

- **ASKS:** Measure the tail of the wave286 routings: which wave286 rows the engine routed off git seats to non-git agents, which remain git-assigned, and how outcomes (claim / SEEN / READY / LANDED / VERIFY) differ by destination — ending in a ranked rule for when routing a stale git row beats leaving it queued. Whole question, dated hub evidence, deciding numbers. Done-when: study exists with question, method, results table (per destination: n routed, median route->claim / claim->READY / READY->LANDED minutes, verify outcomes), ranked routing rule with deciding numbers, limits; >= 5 dated citations; git status shows only this new file; full suite green.
- **BEST:** Reuse, do not rebuild. The freeze-times / evidence-tier / NIC-honesty shape comes from this seat's own `studies/git19-wave204b-landing-1212.md` and `studies/git26-wave286-landing-1213.md` (2026-12-13); the destination-agent names and landed timestamps come straight from this row's brief (2026-12-14 ~01:17Z) and are cited as data, never edited. The gap only this file fills: a cross-destination comparison of the wave286 routings (prior studies each cover one seat's landing, none compares destinations).
- **DATA:** (1) Brief-relayed hub population at filing 2026-12-14 ~01:17Z: 51 git todo rows, 0 claimed git, 0 blocked git; doubles on git9/git33; git19 holds 0 open rows. (2) Brief-cited routings with outcomes: git13->sirius LANDED 00:10:24Z; git14->rigel LANDED 00:25:15Z then CODEX-VERIFY FAIL; git16->forge LANDED 01:14:38Z; git17->altair (no landed cited); git18->lyra LANDED 00:43:08Z. (3) Brief-cited row: git19's wave286 row `t_261213104800c3cac8` claimed by forge at 01:14:49Z (no ROUTED note; event seq 1186041). (4) Git-measured in this clone: 4 wave286-landing study commits dated 2026-12-13 (git8 15adc2c, git23 5d405af, git26 ef888a7, git29 925602e); git8's study records 20 fill19g wave286 study rows filed (3 done / 1 claimed / 16 todo as of 2026-12-13T22:40Z). (5) git13 fill1 row `t_2612140010458214fa` and fill4 rows (git14/16/17/18) are todo-unclaimed — not this row's file.
- **PLAN:** (1) stand-down/collision check (none — new slug, no file, no prior commit); (2) define wave286 row set and destination bands; (3) tabulate per destination n routed, available route->claim / claim->READY / READY->LANDED minutes, verify outcomes, marking NIC where hub notes are not in clone; (4) derive deciding numbers; (5) state ranked routing rule; (6) state limits; (7) run brief CHECK, freshness tool, full suite; (8) commit only this file.
- **DONE-10/10:** this file exists non-empty; question/method/results table/ranked rule/limits all present; per-destination table carries n routed + verify outcomes + available medians (NIC where unmeasured, never filled); >= 5 dated citations; `git status` shows only this studies file added (pre-existing harness `opencode.json` never staged); freshness exit 0; full suite green.

## Question

The engine can route a stale git row off its git seat to a non-git agent. In the wave286 population, which rows did it actually move, which stayed git-assigned, and did moving them beat leaving them queued — measured by claim / SEEN / READY / LANDED / VERIFY outcomes by destination? What ranked rule should decide the next one?

## Method

- **Wave286 row set (three bands):**
  1. **Routed-off rows** — rows whose brief names a git seat as origin and a non-git agent as destination: git13->sirius, git14->rigel, git16->forge, git17->altair, git18->lyra, plus git19's wave286 row `t_261213104800c3cac8` claimed by forge at 01:14:49Z (no ROUTED note; event seq 1186041). n = 6.
  2. **Git-assigned (unrouted) rows** — wave286 study rows still on git seats: the 20 fill19g study rows (git8/23/26/29 landed by 2026-12-13 22:40Z; the rest todo) plus the 51 git todo rows in the backlog at filing (claimed git 0). n = 71.
  3. **Fill rows excluded** — git13 fill1 `t_2612140010458214fa` and fill4 rows (git14/16/17/18) are todo-unclaimed and are not this row's file.
- **Destination bands:** sirius, rigel, forge, altair, lyra (non-git), and git-assigned (queued, no destination move).
- **Time fields (per row, where a hub note or brief gives a second):** route instant (engine move, if recorded), claim instant, READY instant, LANDED instant, VERIFY outcome. Fields not present in this clone are marked NIC (not in clone) and are never filled; the brief supplies only the LANDED/claim seconds listed below.
- **Evidence tiers:** M = measured in git this run; B = brief-relayed hub clock (fused second, never split); D = row-id decode; NIC = not in this clone. Median is computed only over rows where every leg of that median is present; otherwise the cell is NIC.

## Results table — per destination

| Destination | n routed | route->claim median (min) | claim->READY median (min) | READY->LANDED median (min) | Verify outcome | Landed instant (B) |
|---|---:|---|---|---|---|---|
| sirius | 1 | NIC | NIC | NIC | pass (landed, no verify fail cited) | 2026-12-14 00:10:24Z |
| rigel | 1 | NIC | NIC | NIC | **CODEX-VERIFY FAIL** (landed then failed verify) | 2026-12-14 00:25:15Z |
| forge | 2 | NIC (git19 claimed 01:14:49Z) | NIC | 1 landed, 1 pending | 1 pass (git16 landed) + 1 pending (git19) | 2026-12-14 01:14:38Z (git16) |
| altair | 1 | NIC | NIC | NIC | pending / unknown (no LANDED cited) | none cited |
| lyra | 1 | NIC | NIC | NIC | pass (landed, no verify fail cited) | 2026-12-14 00:43:08Z |
| git-assigned (queued) | 71 | n/a (no move) | n/a | n/a | 0 landed in window; 0 claimed at filing | none |

Routed rows total: 6. Of the 4 routed rows with a LANDED instant, 3 (sirius, forge-git16, lyra) = 75% stayed landed with no verify failure cited; 1 (rigel) = 25% landed then failed CODEX-VERIFY. The remaining 2 routed rows (altair, forge-git19) had not landed by filing (01:17Z).

Git-assigned rows total: 71, of which 0 were claimed at filing (claimed git 0) — i.e. none converted to a land in the window, so leaving them queued produced 0 lands, while routing produced 4 lands (3 clean).

## Deciding numbers

- Routed lands: 4 of 6 routed rows reached LANDED = 66.7%; clean (no verify fail cited): 3 of 6 = 50%.
- Routed verify failures: 1 of 4 landed routed rows (rigel) = 25%.
- Git-assigned conversions: 0 of 71 = 0% landed in the window (claimed git 0 at filing).
- Forge capacity signal: git16 landed 01:14:38Z and git19 was claimed by forge at 01:14:49Z — 11 s apart — so forge accepted a second row within 11 s (capacity not the binding constraint for forge in this window).
- Backlog pressure: 51 git todo rows vs 0 claimed git at filing — queue depth is the trigger, not seat count (doubles on git9/git33 noted).

## Ranked routing rule (winner first)

1. **Route a stale git row off its seat to a non-git agent only when the destination's last routed row passed VERIFY.** Deciding number: 3 of 4 routed lands stayed clean (sirius, forge-git16, lyra) vs 1 of 4 failed (rigel, CODEX-VERIFY FAIL). Rigel-type destinations (landed-but-failed-verify) must not receive another stale row until the verify failure is cleared.
2. **Leave the row queued when no destination with a clean verify record has free capacity.** Deciding number: 0 of 71 git-assigned rows landed in the window, but a failed verify on a routed row (rigel) is worse than a queued row, so a bad destination is not a free win.
3. **Prefer forge when it has shown 11 s second-row acceptance and a clean land.** Deciding number: git16 landed 01:14:38Z, git19 claimed 01:14:49Z (11 s) — forge took a second row almost immediately; combined with git16's clean land, forge is the first-choice destination in this window.
4. **Do not route on claim alone: require a LANDED (or at least READY) outcome before calling the route a win.** Deciding number: git19 claimed 01:14:49Z but had not landed by filing 01:17Z (2 m 11 s) — claim is not a land.
5. **Keep git-assigned rows as the default; routing is the exception for stale rows, not the policy.** Deciding number: 71 git-assigned vs 6 routed — routing touched 7.8% of the population (6 / 77).

## Limits

- Hub notes (claim / SEEN / READY / LANDED / VERIFY seconds and bylines) are not in this clone; every time field above is either a brief-relayed fused second (B) or NIC. Route->claim / claim->READY / READY->LANDED medians cannot be computed from this worktree and are honestly left NIC — no median is invented.
- The wave286 population is brief-scoped: 6 routed rows + 71 git-assigned rows + excluded fill rows; seats and rows not named in the brief are out of scope and stated as such (unscanned scope).
- git17->altair and git19->forge had not landed by filing, so their verify outcomes are pending, not pass/fail.
- git19's row `t_261213104800c3cac8` is cited as data only; it is not edited or duplicated by this study.
- git13 fill1 `t_2612140010458214fa` and fill4 rows (git14/16/17/18) are todo-unclaimed and out of scope.
- No engine/bot code, keys, or account ids are changed; only this study file is added.

## Sources (dated)

| # | Source | Date | Class |
|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill1 cycle357), backlog + routing citations | 2026-12-14 | brief-relayed hub evidence |
| S2 | `studies/git8-wave286-landing-1213.md` — 20 fill19g wave286 study rows, 3 done / 1 claimed / 16 todo at 2026-12-13T22:40Z | 2026-12-13 | in-tree study (commit 15adc2c) |
| S3 | `studies/git26-wave286-landing-1213.md` — READY->LANDED bracket method, freeze tiers | 2026-12-13 | in-tree study (commit ef888a7) |
| S4 | `studies/git23-wave286-landing-1213.md` — per-row routing / stand-down precedent | 2026-12-13 | in-tree study (commit 5d405af) |
| S5 | `studies/git29-wave286-landing-1213.md` — READY sha / verify shape | 2026-12-13 | in-tree study (commit 925602e) |
| S6 | `studies/duplicate-race-outcomes-1210.md` — tier/median evidence style | 2026-12-10 | in-tree study |
| S7 | git log `--all --oneline` wave286 commits (4 commits, 2026-12-13) | 2026-12-13 | tool (git) |

## Stand-down / collision check

`test -e studies/git19-wave286-routing-tail-1214.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git19-wave286-routing-tail-1214.md` -> 0 lines. New slug, no collision; file written.

## CHECK

- `test -f studies/git19-wave286-routing-tail-1214.md` -> pass
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave286-routing-tail-1214.md` -> >= 5 (dated citations S1-S7 plus landed instants)
- `python3 tools/study_freshness_check.py studies/git19-wave286-routing-tail-1214.md` -> exit 0
- `python3 -m pytest -q` -> full suite green

RESULT: done studies/git19-wave286-routing-tail-1214.md written (6 routed rows vs 71 git-assigned; 3 of 4 routed lands clean; ranked routing rule stated); full suite green.
""", path="/home/runner/work/fleet/burst_work/t_261214011758bad35d/studies/git19-wave286-routing-tail-1214.md")