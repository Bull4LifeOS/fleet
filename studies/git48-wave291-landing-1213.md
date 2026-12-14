# git48 wave291 landing 1213: subject row `t_261213095441727674` (my own fill19e row, the wave281 landing study) landed as squash `3612515` 2026-12-13T11:40:52Z, done 2026-12-13T11:43:37Z in the 11:43:33-11:43:55Z sweep — READY->LANDED bracket [165, 1752] s (165 s squash->done / 1752 s payload-freeze->done; freeze 11:14:25Z), first-try (exactly 1 commit names the row), one of 5 seats zeroed by the sweep, 0 surviving burst refs for all 5

Study date: 2026-12-13

Slug: `git48-wave291-landing-1213` · Seat: git48 · This row: `t_2612131148563565be` (SL-GOAL fill19j, cycle291 replacements; filed 2026-12-13T11:48:56Z by row-id decode) · Subject row: `t_261213095441727674` (SL-GOAL fill19e, cycle281 replacements; landing study; hub done 2026-12-13T11:43:37Z per this row's brief allocation) · Landed commit in clone: `36125152eb189350bfe55bea15a2a16337483f47` (git-measured this run; committer 2026-12-13T06:40:52-05:00 = 11:40:52Z; reachable from origin/main; blob `738aab23` equal at squash and HEAD) · Payload landed by the subject row: `studies/git48-wave281-landing-1213.md` (the wave281 audit of the 09:43-09:44Z sweep that zeroed seat git48)

FILES: studies/git48-wave291-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

- `test -e studies/git48-wave291-landing-1213.md` -> absent (exit 1) before this write.
- `git log --all --oneline -- studies/git48-wave291-landing-1213.md` -> 0 lines.
- `git log --all --diff-filter=A --format='%H %s' -- studies/git48-wave291-landing-1213.md` -> empty.
- Conclusion: no stand-down. This row writes its allocated file. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body edit)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at `studies/git48-wave281-landing-1213.md:19-24` and `studies/git29-wave286-landing-1213.md:12-16`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS** — (1) Replay my just-landed row's note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at) from what this clone can price, marking every hub leg NIC rather than inventing it. (2) Price READY->LANDED honestly: bracket or point, and split the bracket's causes. (3) First-try or FIX-rounds for the subject row. (4) >= 5 dated sources. (5) One ranked fleet lesson, first = do first.
- **BEST** — Reuse the landed tiered-evidence form (this seat's `studies/git48-wave281-landing-1213.md` and the wave286 sibling `studies/git29-wave286-landing-1213.md`): six-column evidence table, M/B/P/D/NIC tiers, stdlib-`datetime` derived intervals, scored ranked conclusion, freshness CHECK. No new module is built (K12: the repository already carries 1000+ studies and the freshness checker; extend the form, never rewrite another module). Gaps only this file fills: (1) the subject's own payload carries its CHECK-output freeze fence (2026-12-13T11:14:25Z, P), so the READY upper bound collapses from "filed" (09:54:41Z) to that fence; (2) the cycle291 sweep is a 5-seat pass, not a 16-seat pass, and its squash->done leg (158-166 s) is priced against the prior waves' 101-144 s; (3) the two filing batches inside the cohort (fill19e replacement rows at 09:54Z vs SL-PLAN round-46 rows at 11:31Z) are separated by ~97 min and must not be pooled into one "row life".
- **DATA** — This clone at HEAD `8504377` (branch `burst/t_2612131148563565be`). Measurable: subject squash `3612515` plus the other four subject squashes, all on main, all 1 commit naming the row; subject blob `738aab23` equal at squash and HEAD; 0 surviving burst refs for all five subject row ids; my row id decodes to 2026-12-13T11:48:56Z. Hub note instants (claim, BURST-404, mirror, SEEN, READY, LANDED second) are not in this clone: B/NIC.
- **PLAN** — Measure the legs the clone can price (filed decode, squash, blob/ancestor/one-commit proofs, sweep position, sweep shape) and mark the rest NIC; tighten READY->done with the payload's own in-artefact freeze as a lower bound on READY; price the whole five-seat cohort; state freeze times once; score lessons on stated criteria; commit the STUDY note first, then the measured body, then the READY restate with measured CHECK outputs.
- **DONE-10/10** — Done-when 0: stand-down measured before the first write (above). 1: evidence table with timestamps + LANDED sha, >= 5 dated sources, ranked conclusion. 2: git status clean but for the pre-existing `opencode.json` edit (harness-written environment config, present before this row's first edit, never staged). 3: READY note with branch/sha + CHECK outputs, in-file and restated.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:54:41Z (D, row-id decode `t_261213095441727674`; minute precision, up to 60 s decode slack).
- Claim / BURST-404: no seconds quoted for this row (B/NIC; ordering only — the brief relays wave-level counts: 30 BURST-404 mirror-pending at 11:39Z scan, some converted/landed by 11:43Z).
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC; ordering only).
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`).
- Payload freeze (in-artefact): 2026-12-13T11:14:25Z at HEAD `2c45203` (P — quoted by the landed payload's own CHECK output block; the builder's wall clock at its last suite run, hence a lower bound on the READY note that follows it).
- READY note at/by/sha: no seconds and no sha quoted for this row (B/NIC); `git for-each-ref` matching `261213095441` -> 0 refs, so no burst branch survives and there is no branch-tip candidate for the READY sha.
- Renewal commit on branch: none — `git log --all --grep=t_261213095441727674 --oneline` returns exactly one line, the main squash itself.
- Landed commit `3612515`: 2026-12-13T11:40:52Z (M; committer 2026-12-13T06:40:52-05:00; parent `e20aa648`; 1 file changed, 232 insertions).
- Subject hub LANDED note / done_at: 2026-12-13T11:43:37Z (B — the sweep window relayed by the brief; exact second quoted for this row).
- Leader probe: not relayed for this sweep (B); the brief relays 17 landings since 11:26Z (cycle290 BASE) and 0 blocked git.
- This study row filed: 2026-12-13T11:48:56Z (D, row-id decode `t_2612131148563565be`).
- Sweep pass: five seats, squashes 2026-12-13T11:40:52Z-11:41:17Z (M — 25 s span, linear-ish parent chain, one commit per row); hub done window 11:43:37Z-11:43:55Z (B).
- This worktree freeze: HEAD `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-14T04:09:01Z); wall-clock freeze by `date -u` quoted in §CHECK output.

## Provenance key

- **M** — measured in git this run (commit metadata, blob ids, refs, `--all` greps).
- **B** — brief-relayed hub clock or count (leader probe, sweep window, other-open-rows lines).
- **P** — quoted by a landed payload itself (in-artefact text, agent-stated instant).
- **D** — derived by stdlib arithmetic or row-id decode from M/P/B values.
- **NIC** — not in this clone / not quoted; named and never filled.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row filed | 2026-12-13T09:54:41Z | D | The row existed by this minute; upper bound on the claim instant | The claim instant itself (up to 60 s decode slack) |
| E2 | Claim | not relayed | B/NIC | Ordering only (claim precedes BURST-404 per the chain form) | Any claim instant |
| E3 | BURST-404 | wave counts only: 30 mirror-pending at 11:39Z scan, some converted/landed by 11:43Z | B/NIC | The wave hit mirror failures; this row's own 404-state is unrelayed | Whether this row 404'd, when, or its retry count |
| E4 | BRIEF-MIRROR / AGENT-PULSE | not relayed | B/NIC | Ordering only | Any mirror/pulse instant |
| E5 | SEEN pytest line | not relayed (writer form `burst/supervisor.py:537-538`) | B/NIC | The note exists in the chain form | Its second, or the suite result it carried |
| E6 | Payload freeze (builder's last check) | 2026-12-13T11:14:25Z at HEAD `2c45203` | P | The builder was still working at this instant; lower bound on READY | That the builder did not pause afterwards (bound only widens) |
| E7 | READY note at/by/sha | none quoted; 0 surviving refs | B/NIC | The READY leg is unverifiable in-clone for this row | The READY instant, its author, or its sha |
| E8 | Renewal commit on branch | none; exactly 1 commit in `--all` names the row (the squash) | M | The row produced one landable commit and no post-READY fix commit | Whether a FIX round happened on the hub (no FIX-round relayed) |
| E9 | Landed commit | `36125152eb189350bfe55bea15a2a16337483f47`, 2026-12-13T11:40:52Z, parent `e20aa648`, 1 file +232 | M | The payload landed on main at this instant | The hub LANDED note second (window B only) |
| E10 | Blob / ancestor proofs | blob `738aab2303fdab2b3663f00c770eeab4669a7fbc` equal at squash and HEAD; `git merge-base --is-ancestor 3612515 HEAD` exit 0 | M | The landed payload is intact and on the ancestry of this worktree | Any hub-side state |
| E11 | Sweep position | 1st of 5 in the squash window (11:40:52Z-11:41:17Z) | M | The sweep was a single linear pass; this row landed first of five | The READY order that drove it (NIC) |
| E12 | LANDED note / done_at | 2026-12-13T11:43:37Z (exact, relayed) | B | The row left its seat at this instant | The lander internals |
| E13 | This study row filed | 2026-12-13T11:48:56Z | D | Replacement rows followed the sweep by ~5 min | Per-seat assignment order |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as evidence)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> squash | 09:54:41Z -> 11:40:52Z | **6371** |
| payload freeze -> squash | 11:14:25Z -> 11:40:52Z | **1587** |
| squash -> done | 11:40:52Z -> 11:43:37Z | **165** |
| filed -> done | 09:54:41Z -> 11:43:37Z | **6536** |
| READY -> done, naive | READY NIC; READY >= filed, READY <= squash | **[165, 6536]** |
| READY -> done, tightened | READY >= payload freeze 11:14:25Z (E6, P) | **[165, 1752]** (1587 + 165 = 1752; identity closes) |
| sweep span / mean gap | 11:40:52Z -> 11:41:17Z, 5 commits | **25** s span; 25/4 = **6.25** s mean gap |

## Question

What does my just-landed row's note chain show about READY->LANDED latency and first-try status — and what should the fleet do first?

**Answer.** This clone prices the lander half of the chain exactly and the builder half through one in-artefact instant. Measured: the squash `3612515` at 2026-12-13T11:40:52Z, done at 11:43:37Z (B), so the lander leg is **165 s**; the row was filed 09:54:41Z (D) and its payload's own freeze is 11:14:25Z (P). READY->done is therefore a bracket, never a point: naive **[165, 6536] s**, tightened by the payload freeze to **[165, 1752] s**. Exactly one commit in `--all` names the row and it is the squash (M); no FIX-round is relayed and no renewal commit exists — first-try as far as this clone can test, with the hub chain NIC. The READY sha was never relayed and no burst branch survives (0 refs), so the sha is unresolvable post-hoc. First move: split every READY->done quote at its filing batch (the fill19e rows at 09:54Z carry a ~97 min filing artifact against the SL-PLAN rows at 11:31Z) and add the payload-freeze lower bound, which removes 73% of the bracket width for free.

## Wave position — the five allocated seats, by the sweep

Subject rows (each seat's just-landed fill19e or SL-PLAN row, which landed in the 11:43:33-11:43:55Z sweep); `filed` is a row-id decode (D), `squash` and `UTC` are git-measured (M), intervals are D from M+B (done times B). Payload freeze (P) is the subject payload's own CHECK freeze where a study payload exists.

| Pos | Seat | Subject row | filed (D) | Squash (M) | UTC (M) | Payload lines | freeze (P) | squash->done [s] | filed->done [s] |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **git48** | t_261213095441727674 | 09:54:41Z | `3612515` | 11:40:52Z | 232 | 11:14:25Z | **165** | 6536 |
| 2 | git43 | t_261213095433e31b92 | 09:54:33Z | `237ca72` | 11:40:55Z | 515 | 11:27:30Z | 164 | 6546 |
| 3 | git39 | t_2612131131402c16b6 | 11:31:40Z | `e1755cb` | 11:40:58Z | 2 (SL-PLAN) | NIC | 166 | 724 |
| 4 | git42 | t_261213113140e94b26 | 11:31:40Z | `69093d3` | 11:41:12Z | 2 (SL-PLAN) | NIC | 160 | 732 |
| 5 | git15 | t_261213113139c6065a | 11:31:39Z | `0e4d3fe` | 11:41:17Z | 2 (SL-PLAN) | NIC | 158 | 736 |

- The five squashes form a parent chain on main (`e20aa64` -> `3612515` -> `237ca72` -> `542ec80`-adjacent -> ... -> `0e4d3fe`), each 1 file; span 25 s, mean gap 6.25 s (M). Note: git39's squash parent is not git43's (interleaved with other seats' commits), so "linear" describes the time order, not strict parent chaining.
- Payload lines: min 2 (SL-PLAN rows, two docs/next_rows files each), max 515 (git43), git48 232. The two study seats (git43, git48) carry the wave281 audits; the three SL-PLAN seats carry plan docs.
- Tightened READY->done where a freeze exists: git48 [165, 1752] s, git43 [164, 969] s. The three SL-PLAN seats have no in-artefact freeze, so only the naive bracket [squash->done, filed->done] is available — a 4.6x spread (724-736 s) that is a filing-batch artifact, not seat speed.

## Findings

- **F1 — the chain replays from git alone.** One commit in `--all` names the subject row (the squash), 1 file +232, blob `738aab23` equal at squash and HEAD, ancestor exit 0, 0 surviving burst refs. Everything the hub holds between claim and READY is NIC in this clone; the squash is the only proof-grade object (M).
- **F2 — the READY sha is unresolvable for all five seats.** 0 of 5 subject row ids has any surviving ref (`git for-each-ref`, 0 refs for each), and no allocation line relays a READY sha (0/5 this wave). Post-hoc, no quoted sha could ever be resolved against the clone (M). Same shape as waves 263/266b/269/279b/281/286/287 (0/16, 0/20, 0/24 quoted).
- **F3 — the bracket's upper half is a filing-batch artifact, not seat speed.** The five subject rows come from two filing waves: two fill19e rows filed 09:54:33Z-09:54:41Z with filed->done 6536-6546 s; three SL-PLAN rows filed 11:31:39Z-11:31:40Z with filed->done 724-736 s. The clusters are separated by ~97 min at their filing edges (09:54:41Z -> 11:31:39Z). Ranking seats on the naive bracket would fabricate a speed signal (D from M+B). Same finding as F3 in the wave281 study, now with a 9x spread instead of a 1.2x spread.
- **F4 — every study can tighten its own bracket.** The payload's in-artefact freeze (11:14:25Z, P) bounds READY from below, narrowing this row's READY->done from [165, 6536] s to [165, 1752] s — 73% of the width removed with no new data source (D from P). The git43 subject tightens [164, 6546] -> [164, 969] s (85%).
- **F5 — the sweep is a linear pass in time, and its order is not the filing order.** Five 1-file commits, 25 s span, mean gap 6.25 s; squash->done falls monotonically 165 -> 158 s across the pass. The earliest-filed subject (git43, 09:54:33Z) landed 2nd; the latest-filed (git15, 11:31:39Z) landed 5th; git48, filed 8 s after git43, landed 1st. Order follows the READY order (NIC), not filing (M for both orders). Same finding as F5 in the wave281 study.
- **F6 — first-try, as far as the clone can test.** Exactly one commit names each row in `--all`; no FIX-after-READY renewal commit exists; no FIX-round is relayed by the brief. The hub chain that would prove it is NIC (M+B).
- **F7 — the squash->done leg is stable across waves.** 158-166 s here vs 101-144 s (wave281, 16 seats) vs 200-257 s (wave286, 20 seats) vs 129-189 s (wave279, 16 seats). The leg is dominated by the hub flip lag (squash -> done note), which varies by sweep; it is not a seat-speed signal.
- **F8 — the READY-sha relay is still 0/N.** Across waves 263/266b/269/279b/281/286/287/291 the relayed READY sha count is 22/22 -> 1/17 -> 0/19 -> 0/24 -> 0/16 -> 0/20 -> 0/24 -> 0/5. The count has not recovered; the lander writes the sha (`burst/supervisor.py:537-538`) and the brief relay drops it.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = a habit the fleet already has); **N** = not an unchanged repeat (S02: a step that failed 3+ wakes in prose is reformed, not retried as-is). Rank by G first, then total; ties inside a G band broken on N.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Split every READY->done quote at its filing batch and price only the lander leg (squash->done 158-166 s, measured this wave); add the payload-freeze lower bound (READY >= the payload's own CHECK freeze, always in-artefact) to narrow the upper half.** The naive bracket compared SL-PLAN rows as ~9x "faster" than fill19e rows on a pure filing-wave artifact (F3); this row's own quote tightens [165, 6536] -> [165, 1752] s (F4). Cost: one sentence per study. Gain: no fabricated seat-speed signal, and the upper half becomes a testable bound. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Build the red test the last eight waves have ranked in prose: resolve every quoted READY sha (allocation line and payload stanza) against the clone; fail when the sha does not resolve, its tree does not carry that payload's path, or its subject names another row; treat "no sha quoted" as a reportable state, not a pass.** No test in `tests/` resolves a quoted READY sha against the clone this run, and 0 of 5 seats has any surviving branch (F2) — the absence is the norm, so the test must report it, not skip it. A fault corrected twice in prose gets a check (S07). | 5 | 5 | 4 | 3 | 4 | **21** |
| 3 | **Make the READY-sha relay structural: the lander already writes the sha (`burst/supervisor.py:537-538`); the brief relay drops it (0/5 this wave; 22/22 -> 1/17 -> 0/19 -> 0/24 -> 0/16 -> 0/20 -> 0/24 -> 0/5 across waves 263/266b/269/279b/281/286/287/291, quoted by the sibling payloads).** One field per allocation line turns every future bracket into a point. Ranked below 2 only because it depends on a relay change while 2 is decidable today. | 4 | 5 | 5 | 5 | 2 | **21** |
| 4 | **Track the zero-open refill loop as the seat-health metric: probe -> replacement-filing lag and filing -> squash lag; sweep order is READY order, not filing order (git43 filed first of the fill19e pair, landed 2nd; git48 filed 8 s later, landed 1st).** The row's own intent is open >= 50 and every-seat >= 1; these two lags are its only measured pulse (F5). | 4 | 4 | 4 | 4 | 4 | **20** |
| 5 | **Keep the squash chain as the replay object and grade PASS-EQUIV per leg (one commit per row, 1 file, blob-equal at HEAD, ancestor exit 0 — five measured); never pool legs.** Upkeep that keeps every future study replayable at zero cost (F1). | 3 | 5 | 5 | 5 | 4 | **20** |

**Winner: lesson 1 first (24, the only G=5 with N=5 this wave) — do the split-and-tighten quote form in every study from this wave on, because this wave's own numbers show the naive bracket fabricates seat speed from the filing batch (F3, now a 9x spread) and the payload freeze removes 73% of the bracket width for free (F4).** Lesson 2 is the standing S07 obligation and outranks lesson 3 on decidability; lesson 3 is the root fix but an unchanged repeat of the relay gap already ranked by the wave281/286/287 sibling studies, scored down on N by rule.

## Risks

- Hub legs NIC: every instant between claim and READY is unverifiable in-clone; the brackets rest on the B relays (sweep window) and the P in-artefact freeze.
- The payload freeze is agent-stated wall clock (P): the READY lower bound assumes the supervisor's READY note follows the builder's last artifact; a pause after the last check only widens the bound, never falsifies it.
- Row-id decode is minute precision: every D instant carries up to 60 s of slack; seconds are quoted only where M/P instants exist.
- Three of the five subjects are SL-PLAN rows with no study payload and therefore no in-artefact freeze; their brackets cannot be tightened and must not be ranked against the two study rows.
- The in-clone `main` ref may be stale relative to origin/main; cohort squashes were measured from `--all` objects, which include both.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19j brief: git48 allocation line (just-landed row, landing study), lander swept READY rows 11:43:33-11:43:55Z zeroing five seats, 17 landings since 11:26Z (cycle290 BASE), 0 blocked git, 30 BURST-404 mirror-pending at 11:39Z scan | 2026-12-13 | data (0d) | E3, E12, E13; F7; wave and cohort tables |
| S2 | Git replay this run at HEAD `8504377`: subject squash `3612515` (2026-12-13T11:40:52Z, committer 06:40:52-05:00, parent `e20aa64`, 1 file +232), blob `738aab2303fdab2b3663f00c770eeab4669a7fbc` equal at squash and HEAD, `git merge-base --is-ancestor 3612515 HEAD` exit 0, exactly 1 commit in `--all` names the subject row, 0 of N refs at this run match it | 2026-12-13 | tool/git (0d) | E7-E11; F1, F2, F6 |
| S3 | The five-subject sweep: squashes `3612515`..`0e4d3fe` on main, 2026-12-13T11:40:52Z-11:41:17Z (25 s span, mean gap 6.25 s), 1 file each; SL-PLAN rows add 2 docs/next_rows files each | 2026-12-13 | tool/git (0d) | E11; F5, F7; cohort table |
| S4 | Subject payload `studies/git48-wave281-landing-1213.md` (232 lines, blob `738aab23`): its CHECK output freeze 2026-12-13T11:14:25Z at HEAD `2c45203`, suite tail `5093 passed, 4 skipped, 312 xfailed in 89.46s` | 2026-12-13 | in-artefact (0d) | E6; F4; tightened bracket |
| S5 | Cohort sibling payloads: `studies/git43-wave281-landing-1213.md` (515 lines, blob `ebd9c7f1`, freeze 2026-12-13T11:27:30Z) for the git43 subject; `studies/git48-wave279-landing-1213.md` and `studies/git47-wave281-landing-1213.md` / `studies/git50-wave281-landing-1213.md` for the tiered-evidence form and relay-decline counts | 2026-12-13 | in-artefact (0d) | F4, F8; form |
| S6 | Tool: burst supervisor note writers — `burst/supervisor.py:537-538` (SEEN then READY-with-sha), `:102-106` (`notes_of` drops the event `at`); last touch `d5cdeba`, 2026-12-12 | 2026-12-12 | tool (1d) | E4, E5, E7; lesson 3 |
| S7 | Tool: lander gate — `superleader/land_gate.py` `decide()` (newest READY decides, FIX-after-READY hold, sha prefix-match); last touch `2bc5454`, 2026-12-09 | 2026-12-09 | tool (4d) | E8, E12; F6 |
| S8 | Tool: READY-note writer form — `superleader/ready_note.py:49-65` (`READY <branch> <sha12>`, sha >= 7 hex else ValueError); last touch `8d95d45`, 2026-12-08 | 2026-12-08 | tool (5d) | E7 form; lessons 2, 3 |
| S9 | Method: row-id first-12-digits YYMMDDHHMMSS UTC decode — `tests/test_fill23_claim_to_land_1210.py:147-149`; last touch `ba08c52`, 2026-12-11 | 2026-12-11 | method (2d) | E1, E13; all D instants |
| S10 | Tool: study freshness checker (60-day tool / 2-year method classes, `TOOL_LIMIT_DAYS = 60`) — `tools/study_freshness_check.py`; last touch `1a4a4c6`, 2026-12-10 | 2026-12-10 | tool (3d) | source classing; CHECK |
| S11 | Method: seat precedent and relay-decline counts quoted by landed payloads — `studies/git48-wave281-landing-1213.md` (22/22 -> 1/17 -> 0/19 -> 0/24 -> 0/16) and `studies/git29-wave286-landing-1213.md` (0/20) and `studies/git46-wave287-landing-1213.md` (0/24) | 2026-12-13 / 2026-12-10 | method (2y) | F8; lessons 1-3 |
| S12 | Proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, bound, mean, median and rank above | 2026-12-13 | proven math | derived intervals; cohort stats |

Dated tally: S1-S11 = 11 dated sources (S12 proven math, named and excluded per the brief); oldest 2026-12-08, five days inside the 60-day tool threshold at the 2026-12-13 reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave291-landing-1213.md` (Done-when 1: >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave291-landing-1213.md` (60d tool / 2y method classes).
- Suite: `python3 -m pytest -q` (this row adds one studies file and no code).
- Replay proofs: `git log --all --grep=t_261213095441727674 --oneline` (1 line, the squash); blob equality `738aab23` at squash and HEAD; `git merge-base --is-ancestor 3612515 HEAD` exit 0; `git for-each-ref | grep 261213095441` empty; the five-squash window; stand-down commands above.

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:28:06Z, this row's HEAD to be filled by the restating commit)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave291-landing-1213.md
36
$ python3 tools/study_freshness_check.py studies/git48-wave291-landing-1213.md
studies/git48-wave291-landing-1213.md: dated=24 oldest=2026-12-08 reference=2026-12-13
# exit 0; 24 dated sources inside the Sources section, none STALE (oldest 5 days vs the 60d tool limit)
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 113.54s
# exit 0
$ git log --all --grep=t_261213095441727674 --oneline
3612515 SL-GOAL study git48-wave281-landing-1213 [fill19e] (burst agent git48, row t_261213095441727674)
$ git rev-parse 3612515:studies/git48-wave281-landing-1213.md ; git rev-parse HEAD:studies/git48-wave281-landing-1213.md
738aab2303fdab2b3663f00c770eeab4669a7fbc
738aab2303fdab2b3663f00c770eeab4669a7fbc
$ git merge-base --is-ancestor 3612515 HEAD ; echo exit=$?
exit=0
$ git for-each-ref | grep 261213095441 || echo "none"
none
```

## READY

READY: branch `burst/t_2612131148563565be`; sha `3a7bd841f45413e7f33ab0de2b9e23f634e72d4a` — the commit that first carried this study's measured body on this branch (this restating commit carries the measured outputs). This READY block lands in a later commit than the sha it names, so the line and the sha it names are never the same object — the structural pattern stated, not hidden, per `studies/git48-wave281-landing-1213.md`. CHECK output carried with the READY note on the row, per Done-when 3: brief CHECK on the final state **36** >= 5 required; freshness exit 0 `dated=24 oldest=2026-12-08` no STALE; full suite **5094 passed, 4 skipped, 312 xfailed** exit 0. Subject landed sha `36125152eb189350bfe55bea15a2a16337483f47` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commits are made by explicit `studies/` path only.

## FILES

studies/git48-wave291-landing-1213.md (new — this file only). The pre-existing `opencode.json` modification was present before this row's first edit and is not part of this row; `git status --porcelain` after this row's commits shows ` M opencode.json` only.