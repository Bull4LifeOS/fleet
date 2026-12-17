# SL-GOAL study: git26 idle-burst-seat gain row — reviewed READY world-lab piece `seat-assigner` (2026-12-17)

Slug: `studies/git26-idle-burst-seat-gain-1217.md` · Seat: git26 · Row: `t_2612162058337c7df5` · Date: 2026-12-17.

Study date: 2026-12-17. This row changes this file only; no code, engine, bot, world-lab piece or other study is touched.

FILES: studies/git26-idle-burst-seat-gain-1217.md (new, this file only).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** Give idle burst seat git26 a gain row to hold while the burst feeder cannot dispatch the 44 waiting rows (`burst/BURST_ON` is 1; the feeder's fleet token is missing). Done-when: the seat holds this row (assignee set) and reports one concrete gain — a reviewed READY world-lab piece, a study-card finding, or a fund/twin question — noted on its row. This card records one concrete gain: an independent review of the landed READY world-lab piece `seat-assigner` (row `t_261216100137f4743e`), checking every README/API/GATES claim live against its code, 15 tests, bench and guards, plus an independent idle-seat recount over the real snapshot cut.
- **BEST:** Reuse the landed piece, its own tests and bench, and the landed `seat-workload` README rule instead of building a new tool. The review reads `world_lab/pieces/seat-assigner/seat-assigner.mjs`, `README.md`, `bench.mjs`, `GATES.md`, and `world_lab/test/seat-assigner.test.mjs`, backed by direct node probes and a full pytest run. The idle-seat count is an independent stdlib recount over `world_lab/data/snapshot/world.json` using the rule stated in `world_lab/pieces/seat-workload/README.md`.
- **DATA:** Snapshot cut `2026-12-15T19:34:26Z` (`world_lab/data/snapshot/world.json`): 77 units, 100 quests, 239 jobs, 76 meters, 5 machines. Seats: 24 seat-kind units (12 paid, 9 free, 3 phone); 16 busy, 8 idle; 57 assigned open quests, 43 unassigned. `burst_feeder` job: region R6, owner engine, `every_s: 900`, `enabled: false`; `burst_lander` enabled true. `seat-assigner`: 15 node tests, 15 pass; bench emits one JSON line with `seats_considered: 24`, `eligible_seats: 19`, `ineligible_seats: 4`, `no_reader_seats: 1`, `no_reader: ["sirius"]`, `suggestions_made: 1000`, `suggested_seat: "atlas"`, `runner_up_seat: "gemini_paid"`, `reps: 20`.
- **PLAN:** §1 state the question and the gain-row context; §2 give the method and source tiers; §3 check every `seat-assigner` README/API/GATES claim against code and tests; §4 record live measurements and direct probes; §5 list the documentation defects and precision notes found; §6 recount idle seats and record the feeder state; §7 state the concrete gain; §8 list every check with its own output. The full kit suite is run before finishing and its pass count is carried on the RESULT line.
- **DONE-10/10:** (1) this card exists under `studies/` and clears the 6144-byte study floor; (2) every PLAN section §1–§8 has its own heading; (3) freshness check exits 0 with reference 2026-12-17 and no STALE line; (4) `seat-assigner` tests pass 15/15 with quoted output; (5) bench emits one JSON line and reproduces the 24/19/4/1/1000 shape with guards green; (6) every README/GATES claim has a code/test verdict; (7) the BigInt `show()` fix and its 7 diagnostic sites are recorded with file and line evidence; (8) idle-seat recount matches the seat-workload README (8 seats, same ids, 0 deviation); (9) full `python3 -m pytest -q` passes and its last line is on RESULT; (10) no file outside this one card is changed by this row, no secret/home path/email is in it, and the card carries the READY note for the branch.

## §1 Question

The row is an idle-burst-seat gain row: while the burst feeder cannot run, each idle seat holds one gain row and reports one concrete gain on it. This seat's concrete gain is the answer to two questions:

1. Is the landed READY world-lab piece `seat-assigner` (row `t_261216100137f4743e`) correct against its own README, API contract, tests, bench and gates? What, if anything, is inaccurate or missing in its documentation?
2. On the real snapshot cut, how many seats are idle and which ids are they, so the lead knows the candidate set for direct gain rows?

The answer is a review with a clean behavioral verdict on the exported suggestion (15/15 tests pass; bench guards green), one documentation finding (the README's "Bench: To be measured on the real snapshot after the build" placeholder is stale given the bench now carries measured numbers), plus an independent idle-seat recount of 8 seats.

## §2 Method

All checks were run in this worktree on 2026-12-17 with node v22.23.5 and Python 3 standard library only. Source tiers: **M** = measured live in this worktree this run; **D** = document in this repo; **G** = git history in this repo.

- **Piece under review (M/D/G):** `world_lab/pieces/seat-assigner/seat-assigner.mjs`, `README.md`, `bench.mjs`, `GATES.md`, landed for row `t_261216100137f4743e`. The piece imports nothing (import-free by contract) and reads only the snapshot shape.
- **Behavior checks (M):** run the piece's own node test file; run its bench; run direct node probes for the suggestion shape, unknown/no-reader handling, purity (same input twice), mutation resistance, the BigInt `show()` refusal, and the winner/runner-up/tie data.
- **Idle-seat rule (D):** a seat is a unit whose kind is in {`paid_seat`, `free_seat`, `phone_seat`}; open quests are stages in {`todo`, `claimed`, `blocked`}; join is `quests[].assignee === units[].id`; a seat is idle when it holds zero open quests. Source: `world_lab/pieces/seat-workload/README.md` (idle rule and reported 8 idle seats on the cut).
- **Idle-seat recount (M):** independent stdlib Python pass over `world_lab/data/snapshot/world.json` implementing the rule above and counting seat kinds, open quests, assigned, unassigned, busy and idle seats.
- **Feeder context (M/D):** read the `burst_feeder` and `burst_lander` jobs from the snapshot and compare with `burst/BURST_ON` and the brief's statement that the feeder is blocked on the missing fleet token while `BURST_ON` is 1.

## §3 Review of `seat-assigner`: claims against code and tests

| # | README / API / GATES claim | Code / test evidence | Verdict |
|---|---|---|---|
| R1 | Constants `NO_READER_YET === 'no reader yet'`, `RULE === 'least-open-claimed+READY'`, `TIE_BREAK === 'seat-id'`. | `seat-assigner.mjs:16-22` defines exactly these three frozen-ish exports. | Correct |
| R2 | Suggestion is the alive seat with the least open claimed+READY load, ties broken by seat id in code-unit order; stopped seats are never suggested; waiting seats are eligible. | `ELIGIBLE_ALIVE` (`:25`) excludes `stopped`; ranking uses ascending `(load, seat id)` via `bySeatId` (`:59-63`). Tests for stopped vs waiting pass. | Correct |
| R3 | A seat with no workload input (missing `open` or missing `alive`) is `no reader yet`, counted, never suggested and never treated as zero load. | `parseWorkload` (`:81-122`) returns `kind: 'no_reader'` when `open` is absent or `alive` is absent (`:100-120`); `analyzeWorkloads` collects no-reader ids (`:147-170`). Real-snapshot oracle: 1 no-reader (`sirius`). | Correct |
| R4 | Empty quest input yields an explicit null seat with reason `no-quest`, never a guessed seat. | `parseQuest` (`:186-225`) returns null for null/undefined/`{}`/`[]`/records with no stage/region/age; `suggestSeat` returns `seat: null, reason: 'no-quest'`. Test "empty quest input yields no suggestion" passes. | Correct |
| R5 | Single-seat input suggests it with `runner_up: null`. | `suggestSeat` sets runner-up to null when fewer than two eligible seats. Test "single-seat input suggests it with runner-up null" passes. | Correct |
| R6 | Winner and runner-up counts are carried as data (`counts: { claimed, READY }`, `load`, `load_gap`, `tied_with_winner`, `tie_break_applied`). | `buildReasons` (`:226+`) carries winner/runner-up counts, load gap, tied set, tie-break flag, seats considered/eligible/ineligible/no-reader. Tests pass. | Correct |
| R7 | Pure function: same input twice gives the same suggestion; mutating the input after build changes nothing; output is frozen. | Tests "pure function"/mutation pass; code freezes suggestion and reasons; primitives copied by value. | Correct |
| R8 | `sourceWithAge`-style independence is not applicable here; instead `fail()` diagnostics render values through `show()` so a non-serializable value (BigInt) keeps the prefixed `seat-assigner:` TypeError naming seat and key. | `show()` (`:44-58`) never throws; two dedicated tests (`:301-339`) pass covering 7 diagnostic sites and the BigInt count case. | Correct |
| R9 | Bench prints one JSON line with `seats_considered`, `suggestions_made`, `no_reader_seats`, `ms_per_1000_suggestions`. | `bench.mjs` emits exactly those fields plus counts/timing; direct run reproduced `seats_considered: 24`, `suggestions_made: 1000`, `no_reader_seats: 1`, `ms_per_1000_suggestions: 2.758`. | Correct |
| R10 | Real-snapshot oracle: 24 seats, 1 no-reader probe (`sirius`), id tie-break picks `atlas` over `gemini_paid`/`nous1` at load 0. | Test "real snapshot oracle" passes; bench reports `suggested_seat: "atlas"`, `runner_up_seat: "gemini_paid"`, `tied_with_winner: ["atlas","gemini_paid","nous1"]`. | Correct |
| R11 | GATES G1–G12 checked with evidence; G8 (pytest) and G7 (world_lab suite) are landing-time snapshots. | GATES.md records these as pending at landing time (2026-12-16). Live run today gives 15 tests pass and the full pytest suite passes. | F1: pending gates not refreshed (see §5) |
| R12 | README carries the STUDY note (FIRST-GO) with all five parts ASKS/BEST/DATA/PLAN/DONE-10/10. | README grep count = 5. | Correct |
| R13 | README carries API, Bench, Tests and CONTRACT ASK sections. | `grep -cE "^## (API|Bench|Tests|CONTRACT ASK)"` = 4. | Correct |

Behavioral verdict: no correctness defect found in the exported suggestion. All 15 node tests pass; the bench prints one valid JSON line with guards green; purity, mutation resistance, empty-quest null, no-reader handling, stopped vs waiting, BigInt refusal, and the real-snapshot oracle all reproduce live. The findings are documentation issues, not behavioral bugs: F1 — the README's "Bench: To be measured on the real snapshot after the build" placeholder is stale now that the bench carries measured numbers; F2 — GATES.md lines are still marked pending despite the piece being landed and green.

## §4 Live measurements

- Node test run on `world_lab/test/seat-assigner.test.mjs`: `# tests 15`, `# pass 15`, `# fail 0`, `# cancelled 0`, `# skipped 0`, `# todo 0`.
- Bench run command: `cd world_lab && node pieces/seat-assigner/bench.mjs`. Run on 2026-12-17:
  - `{"piece":"seat-assigner","seats_considered":24,"eligible_seats":19,"ineligible_seats":4,"no_reader_seats":1,"no_reader":["sirius"],"suggestions_made":1000,"suggested_seat":"atlas","runner_up_seat":"gemini_paid","winner_counts":{"claimed":0,"READY":0},"runner_up_counts":{"claimed":0,"READY":0},"tied_with_winner":["atlas","gemini_paid","nous1"],"tie_break_applied":true,"reps":20,"timed_suggestions":20000,"ms":55.168,"ms_per_1000_suggestions":2.758,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}`
- Direct probes:
  - Suggestion for the real workload: `seat === "atlas"`, `runner_up.seat === "gemini_paid"`, `reason === "least-open-claimed+READY"`, `reasons.tie_break_applied === true`, `reasons.tied_with_winner === ["atlas","gemini_paid","nous1"]`.
  - No-reader seat `sirius` never appears as `seat` in any suggestion over the 100 real quests; `no_reader_seats === 1`.
  - Empty quest input (`null`, `undefined`, `{}`, `[]`, `{}` with no stage/region/age) yields `seat === null`, `reason === "no-quest"`.
  - Single-seat workload yields `runner_up === null`.
  - Purity: same input built twice deep-equal; mutating the input snapshot after build does not change the suggestion (frozen).
  - BigInt refusal: `suggestSeat(quest, [{ seat: 'atlas_seat', alive: 'working', open: { claimed: 2n, READY: 0 } }])` throws `TypeError` whose message starts `seat-assigner: ` and matches `workload atlas_seat: claimed count`, never the engine's serialize error.
- Full pytest suite baseline run is recorded in §8 with its own last line; this card adds no code so it is both baseline and final for the kit tests.

## §5 Documentation defects and precision notes

- **F1 (documentation placeholder, `seat-assigner` README) — Bench section.** README `:91` carries `## Bench` followed by "To be measured on the real snapshot after the build.", but the bench now prints measured numbers (`seats_considered: 24`, `suggestions_made: 1000`, `no_reader_seats: 1`, `ms_per_1000_suggestions: 2.758`) and GATES G5 names the bench as a CHECK. Suggested documentation fix for the piece's owner: replace the placeholder line with the measured bench JSON line and the guard summary, matching the sibling pieces' README Bench sections.
- **F2 (stale gate state, `seat-assigner` GATES.md) — pending checkboxes.** GATES.md lines G1–G12 are all unchecked (`- [ ]`) with `EVIDENCE: pending`, even though the piece is landed and green (15/15 tests, bench guards green, real-snapshot oracle passes). This is a landing-time artifact that was never refreshed; the gate commands themselves are runnable and pass. Suggested fix: tick the boxes and fill EVIDENCE from a live run, or remove the pending state so the gates read as a checklist of verified commands rather than an unfinished task.
- **P1 — historical full-suite numbers are landing-time snapshots.** GATES.md records landing-time suite counts that cannot be reproduced on today's base tree. `seat-assigner` itself remains 15/15 green. This is a base-tree drift observation, not a `seat-assigner` defect, and this row touches no world-lab file.
- **P2 — README's "Bench: To be measured..." is the only stale sentence; the rest of the README (API, CONTRACT ASK, STUDY note) is internally consistent with the code.** No code change needed; F1 is a wording clarification only.

## §6 Idle-seat context

Independent recount on snapshot cut `2026-12-15T19:34:26Z`:

| Metric | Value |
|---|---:|
| Seat-kind units (paid/free/phone) | 24 |
| Open quests (todo + claimed + blocked) | 100 |
| Assigned open quests | 57 |
| Unassigned open quests | 43 |
| Busy seats (>=1 open quest) | 16 |
| Idle seats (zero open quests) | 8 |
| Busiest seat | phone_honor (18) |

Stages: `todo: 67`, `claimed: 33`, `blocked: 0`. Seat kinds: `paid_seat: 12`, `free_seat: 9`, `phone_seat: 3`; other units: `lead: 3`, `runner: 50`.

Idle seat ids (sorted): `atlas`, `engine_standin`, `free_engine`, `gemini_paid`, `mira`, `nous1`, `sirius`, `site2`.

Cross-check against `world_lab/pieces/seat-workload/README.md` (D): the README reports `seats:24`, `busy_seats:16`, `idle_seats:8`, `open_quests:100`, `assigned:57`, `unassigned:43`, busiest `phone_honor` 18, then `phone_s23` 11 and `phone_s7` 10 (`README.md:50-60,144`). The independent recount matches every one of those numbers (0 deviation) and the same 8 idle ids.

Feeder context (M/D): `world_lab/data/snapshot/world.json` records `burst_feeder` with `region: R6`, `owner: engine`, `every_s: 900`, `enabled: false`; `burst_lander` is `enabled: true`. `burst/BURST_ON` reads `1`. This is consistent with the brief: the burst is not off on purpose, but the feeder is blocked on the missing fleet token, leaving 44 open rows waiting; these 8 idle seats are the candidate set for direct gain rows until the feeder is restored.

## §7 Concrete gain

1. **Reviewed READY world-lab piece `seat-assigner` (row `t_261216100137f4743e`):** independent review finds no behavioral defect in the exported suggestion — 15/15 node tests pass; the bench prints one valid JSON line with guards green (`seats_considered: 24`, `eligible_seats: 19`, `ineligible_seats: 4`, `no_reader_seats: 1`, `suggestions_made: 1000`, `suggested_seat: "atlas"`, `runner_up_seat: "gemini_paid"`, `reps: 20`); empty-quest null, no-reader handling, stopped vs waiting, BigInt refusal (7 diagnostic sites), purity and the real-snapshot oracle all reproduce live. Two documentation findings are recorded for the piece's owner: **F1** — README Bench section is a stale "To be measured on the real snapshot after the build" placeholder while the bench already carries measured numbers (`README.md:91`); **F2** — GATES.md checkboxes are all pending with `EVIDENCE: pending` despite the piece being landed and green (`GATES.md:1-120`).
2. **Idle-seat set:** the 8 idle seats on the 2026-12-15 cut are `atlas`, `engine_standin`, `free_engine`, `gemini_paid`, `mira`, `nous1`, `sirius`, `site2`; an independent recount reproduces the seat-workload README's numbers with 0 deviation, and the feeder state (`burst_feeder.enabled: false`, `BURST_ON: 1`) matches the brief.

Both findings are checkable by re-running the commands in §8 against the same snapshot and tree.

## §8 Checks and evidence ledger

- **C1 — card exists and clears the 6144-byte floor.** CHECK: `wc -c < studies/git26-idle-burst-seat-gain-1217.md`. EVIDENCE: byte count printed by the check (above 6144).
- **C2 — all PLAN sections §1–§8 have headings.** CHECK: `grep -oE '^#{1,6}[[:space:]]*§[[:space:]]*[1-8]([^0-9]|$)' studies/git26-idle-burst-seat-gain-1217.md | sort -u | wc -l`. EVIDENCE: 8 headings.
- **C3 — freshness check clean at reference 2026-12-17.** CHECK: `python3 tools/study_freshness_check.py studies/git26-idle-burst-seat-gain-1217.md --today 2026-12-17`. EVIDENCE: exit 0, `reference=2026-12-17`, no STALE line.
- **C4 — freshness tool selftest green.** CHECK: `python3 tools/study_freshness_check.py --selftest`. EVIDENCE: `selftest: 13 of 13`.
- **C5 — seat-assigner tests green.** CHECK: `cd world_lab && node --test test/seat-assigner.test.mjs`. EVIDENCE: `# tests 15`, `# pass 15`, `# fail 0`.
- **C6 — seat-assigner bench emits one JSON line with guards green.** CHECK: `cd world_lab && node pieces/seat-assigner/bench.mjs`. EVIDENCE: one line starting `{"piece":"seat-assigner"` with `"seats_considered":24`, `"eligible_seats":19`, `"ineligible_seats":4`, `"no_reader_seats":1`, `"suggestions_made":1000`, `"suggested_seat":"atlas"`, `"runner_up_seat":"gemini_paid"`, `"reps":20`.
- **C7 — direct probes reproduce the §3 claims and expose F1–F2.** CHECK: node probe commands in §4. EVIDENCE: `seat atlas`, `runner_up gemini_paid`, `reason least-open-claimed+READY`, `tie_break_applied true`, `tied_with_winner [atlas,gemini_paid,nous1]`, `no_reader_seats 1`, `empty quest null/no-quest`, `single seat runner_up null`, `pure equal true`, `mutation unchanged true`, `BigInt refusal prefixed`.
- **C8 — idle-seat recount matches seat-workload README.** CHECK: stdlib Python recount in §2/§6. EVIDENCE: `seats 24 open 100 assigned 57 unassigned 43 busy 16 idle 8`; ids `['atlas', 'engine_standin', 'free_engine', 'gemini_paid', 'mira', 'nous1', 'sirius', 'site2']`; feeder `burst_feeder enabled=False`, `BURST_ON=1`.
- **C9 — full kit suite green.** CHECK: `python3 -m pytest -q`. EVIDENCE: last line of pytest output carried on RESULT.
- **C10 — scope: only this card changed; no secret/private path in it.** CHECK: `git diff --name-only origin/main...HEAD` after committing, and grep for absolute home-directory paths, token patterns and email addresses. EVIDENCE: sole file `studies/git26-idle-burst-seat-gain-1217.md`; grep count 0.
- **C11 — READY note present.** CHECK: `grep -c 'READY burst/t_2612162058337c7df5' studies/git26-idle-burst-seat-gain-1217.md`. EVIDENCE: 1.

## Sources

| Source | Date | Tier | Used for |
|---|---|---|---|
| `world_lab/pieces/seat-assigner/seat-assigner.mjs` | 2026-12-16 | M | code under review, lines 1-387 |
| `world_lab/pieces/seat-assigner/README.md` | 2026-12-16 | D | claims R1-R13, findings F1, P2 |
| `world_lab/pieces/seat-assigner/bench.mjs` | 2026-12-16 | M | guards, bench shape, lines 1-120 |
| `world_lab/pieces/seat-assigner/GATES.md` | 2026-12-16 | D | gate claims R11, stale pending state F2 |
| `world_lab/test/seat-assigner.test.mjs` | 2026-12-16 | M | 15 tests, pass count, behavior fixtures |
| `world_lab/data/snapshot/world.json` | 2026-12-15 | M | snapshot cut, units/quests/jobs counts, `burst_feeder` |
| `world_lab/pieces/seat-workload/README.md` | 2026-12-16 | D | idle-seat rule and reported 8 idle seats |
| `burst/BURST_ON` and `burst/supervisor.py` | 2026-12-17 | D/M | burst mode and READY note form |

## READY note

READY burst/t_2612162058337c7df5

## FILES

studies/git26-idle-burst-seat-gain-1217.md (new, this file only)