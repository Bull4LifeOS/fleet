# git5 wave208c landing audit: the fill18 row's 17:47Z straggler flip (commit->note 2196 s +/-60, a 2136-2256 s band against the day's 184-244 s wave bands) zeroed the seat 3m47s before the probe, and git5's 2026-12-12 seat cycles are 96.4-98.5% row service with 15-181 s refill reactions

Study date: 2026-12-12
Row: t_2612121751043524ef (git5, SL-GOAL fill1c, cycle208c replacement)
Slug: studies/git5-wave208c-landing-1212.md
Audited rows (git5's last three landed): t_261212134748fec553 [fill18] -> `studies/git5-wave186-landing-1212.md` (commit `d5a2a32d`, 2026-12-12T17:10:24Z, G; hub done 2026-12-12T17:47Z, B, this brief); t_261212114904b04e94 [fill23] -> `studies/git5-wave175-landing-1212.md` (`875e7ef`, 13:40:47Z, G; done 13:44:13Z, B); t_26121210334933ef4a [fill38] -> `studies/git5-pool-health-blocked-row-triage-1212.md` (`5e5ec33`, 11:40:51Z, G; done 11:44:42Z, B).
Freeze times: the zeroing landing 2026-12-12T17:47Z (B, minute precision, this brief's only carrier); leader probe 2026-12-12T17:50:49Z reading OPEN=0 for git5 (B, this brief); this row filed 2026-12-12T17:51:04Z (D, row-id decode). Repo freeze: HEAD `6f0e39b` committer 2026-12-12T15:40:25-05:00 = 2026-12-12T20:40:25Z (G); this file's git reads freeze at 2026-12-12T21:37:10Z (G, `date -u`). Every hub-side instant below is brief-relayed at its stated freeze and labelled B; nothing is interpolated.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (read 2026-12-12T21:37:10Z: `git status --porcelain=v1` shows ` M opencode.json`). It is not this row's work and is not staged or committed here — the same in-tree precedent the audited payloads themselves carry (`studies/git5-wave186-landing-1212.md:16-20`, `studies/git5-wave175-landing-1212.md:16-19`). After this row's commit the committed diff lists exactly one path, this file.

## STUDY note (FIRST-GO, written before the first content edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent on this base (`tools/` holds only `study_freshness_check.py`, measured 2026-12-12T21:37:10Z), and the in-tree record of that absence plus the embedded-note house substitute is `tests/test_fill23_claim_to_land_1210.py:85-88` (also cited by every wave186/wave207/wave208 sibling study). So this note ships inside the deliverable and no claim is made that the named door test passes; the brief CHECK, the freshness checker and the full suite substitute, per precedent.

- ASKS: audit git5's last three landed rows on labelled clocks — note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at) as far as in-repo evidence carries it, READY->LANDED latency where evidence bounds it, first-try vs FIX-rounds, the 17:47Z zeroing landing decomposed against the waves the row missed, and a ranked fleet lesson with the do-first rule first. Done-when: evidence table with row ids + timestamps + LANDED sha; >=5 dated sources inside thresholds; ranked conclusion (first = do first); commit contains only this file; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave208c-landing-1212.md` >= 5 with the measured count on the row note; full suite green.
- BEST: extend, do not rebuild. The G/B/D provenance, the two-clock split keyed by row id, the n/p refusal of unpublished hub legs, the squash-equivalence table and the seat-cycle decomposition exist in this seat's own landed payloads — `studies/git5-wave186-landing-1212.md` (row B's audit of the 13:40Z wave, its (206, 6909] s READY bound, its cohort table), `studies/git5-wave175-landing-1212.md` (row C's flip 11:44:42Z and the 11:46:38Z probe) — and in the sibling cycle208 audits `studies/git2-wave208-landing-1212.md`, `studies/git4-wave208-landing-1212.md`, `studies/git50-wave207-landing-1212.md`. What is new here and owned by this file: (1) the fill18 row is followed past its own wave — the wave206 window skipped git5 and git29 with hub cells absent (n/p), and this row's brief carries the flip that followed at 17:47Z, so a 32-minute straggler dwell is measured for the first time in-tree; (2) three consecutive git5 seat cycles are decomposed on one day (96.35% / 98.52% service, 146/181/15 s refill reactions); (3) row C's commit subject names a path that does not exist (`git5-pool-health-1212`) while its landed file is `studies/git5-pool-health-blocked-row-triage-1212.md`, re-proving the key-by-row-id rule.
- DATA: measured 2026-12-12 in this checkout at HEAD `6f0e39b` (G); reads freeze 2026-12-12T21:37:10Z (`date -u`, G). Git facts (this run): committer stamps, subjects, parents, children, per-file stats, blob-vs-disk identity, per-path commit counts and per-row-id commit counts for `d5a2a32`/`875e7ef`/`5e5ec33`; ancestry of all three vs HEAD; `git for-each-ref` (no branch ref for any of the three row ids); `git log --all -- <path>` counts of exactly 1 each; the commit chunks 11:40:26-11:40:53Z (12 commits), 13:40:06-13:40:59Z (wave186 batch), 17:09:59-17:11:49Z (19 commits). Hub clocks (B, quoted from this brief or the named sibling studies, never recomputed): done_at 17:47Z / 13:44:13Z / 11:44:42Z; probes 17:50:49Z / 13:44:47Z / 11:46:38Z / 17:21:00Z / 17:31:52Z / 17:45:09Z; flip windows 17:14:03-17:14:53Z / 13:43:50-13:44:47Z / 11:42:44-11:44:47Z / 17:28:28-17:28:40Z / 17:43:09-17:43:28Z; scoped landed >=913 (cycle208). Row-id filing clocks decode from the ids' first 12 digits (D), the method recorded at `tests/test_fill23_claim_to_land_1210.py:145-153`. Claim/SEEN/READY notes are published nowhere in this clone: no `.superleader/` board state, no event log, no branch objects for the three rows — refused as n/p, never estimated. Every derived value below was recomputed this session with stdlib `datetime` subtraction and is labelled D.
- PLAN: (1) stand-down check for the slug (done-when 0); (2) evidence tables for the three rows on labelled clocks, with the flip bands and the waves each row did or did not ride; (3) squash equivalence (subject + stat + blob identity + parent/child + ancestry + one-commit-per-path) per row; (4) the day's lag band table; (5) seat-cycle decomposition; (6) findings; (7) >=5 dated sources; (8) scored ranked rules with a winner and a first executable step; (9) checker sub-agent re-runs the brief CHECK, the freshness tool and the full suite before commit.
- DONE-10/10: stand-down verified before the first edit; evidence tables carry row ids + timestamps + landed shas with G/B/D labels and stated freezes; the three READY legs bounded with their missing clocks named; first-try verdicts stated as measured absence; >=5 dated sources in class (14 carried); ranked rules >=5 scored with a winner and a first executable step; brief CHECK count measured on this exact blob; freshness exit 0 with no STALE line; full-suite last line on the RESULT line; committed diff shows only this file; READY block names branch + sha + CHECK output.

Stand-down (done-when 0), measured 2026-12-12T21:37:10Z before writing: `ls studies/ | grep -c wave208c` = 0 on disk, `git log --all --oneline -- studies/git5-wave208c-landing-1212.md` returns 0 commits, and a repo-wide grep for `wave208c` returns no study, test or doc. No sibling row landed this slug first, so this row writes it. This row's own brief was readable (carried in the task text), so the brief's BURST mirror-404 note does not trigger a BRIEF-MIRROR wait.

## Question

For git5's three landed rows — t_261212134748fec553 [fill18] (done 17:47Z, the landing that zeroed the seat), t_261212114904b04e94 [fill23] (done 13:44:13Z) and t_26121210334933ef4a [fill38] (done 11:44:42Z) — what note chain can honestly be reconstructed, what is each row's READY->LANDED latency (measured or bounded), which were first-try, why did the newest row's hub flip come 32m07s after its own wave's last flip, what does the seat-zero cycle decompose into, and what is the ranked fleet lesson (first = do first)?

Definitions: **G** = git/in-clone measured this run; **B** = brief-relayed (this row's brief or a named sibling study's quoted hub cells); **D** = derived this run by stdlib subtraction from G+B clocks; **n/p** = not published in this clone. **LANDED note** = the hub `done_at` clock (B). **Lag** = LANDED-note clock minus committer clock of the same row (D across clocks, read as an offset). **READY->LANDED** = LANDED clock minus the hub READY clock; the READY clock is n/p for all three rows, so every such leg is a bound, never a point. **First-try** = no FIX note / FIX round before landing, evidenced by (a) exactly one commit naming the row id across all refs, (b) exactly one commit on the row's path, (c) no FIX named in any brief. **Seat-zero cycle** = the gap between a seat's consecutive LANDED notes, decomposed into idle-at-probe (flip->probe) + refill reaction (probe->next row filed) + row service (filed->flip).

## Evidence table — row A, t_261212134748fec553 [fill18] (the 17:47Z straggler; all 2026-12-12, UTC)

| # | Event | Clock / value | Source |
|---|---|---|---|
| A1 | Row filed (row-id encoding `261212134748`) | 13:47:48Z | D (id decode; same value carried in-tree by `studies/git37-wave206-landing-1212.md:96` and `studies/git5-wave186-landing-1212.md:136`) |
| A2 | Claim / SEEN notes (at/by) | n/p | no board export, no event log, no branch ref for the row id in this clone (measured this run) |
| A3 | READY note: branch `burst/t_261212134748fec553`, at/by/sha | n/p | same; the payload's own READY block (`studies/git5-wave186-landing-1212.md:439-445`) names the branch but no sha12 and no clock |
| A4 | FIX note / FIX round | none named; exactly one commit on the path across all refs; exactly one commit naming the row id | G measured absence (`git log --all -- <path>` = 1; `git log --all --grep=<id>` = 1) |
| A5 | Landed commit `d5a2a32d`: subject names seat git5 + row id, 1 file / +445 (`studies/git5-wave186-landing-1212.md`), parent `110cb07` (git33, 17:09:59Z), child `e773421` (git35, 17:10:29Z), ancestor of HEAD, blob byte-identical to the on-disk file | 17:10:24Z | G (`git show -s`/`--stat`, `git rev-parse`, `git merge-base --is-ancestor`, `git show <rev>:<path> \| diff -q -`) |
| A6 | Wave position: commit #2 of the 19-commit chunk 17:09:59Z-17:11:49Z; the chunk's 17 allocated LANDED notes ran 17:14:03Z-17:14:53Z and skipped git5 and git29 (hub cells carried absent) | 17:10:24Z / flips 17:14:03-17:14:53Z | G (chunk, `git log`) + B (flips and the skip, `studies/git37-wave206-landing-1212.md:93-113` and `studies/git31-wave206-landing-1212.md` freeze lines) |
| A7 | LANDED note (done_at) | 2026-12-12T17:47Z (minute precision) | B (this row's fill1c brief: title "zeroed by the 17:47Z landing"; allocation "latest landed row t_261212134748fec553 [fill18] (done before 17:50:49Z probe)") |
| A8 | Leader probe OPEN=0 for git5 | 17:50:49Z, 229 s after A7 | B (this brief) |
| A9 | This refill row filed (row-id `261212175104`) | 17:51:04Z, 15 s after A8 | D (id decode) |
| A10 | Flips the row did not ride before its own: wave206's last flip 17:14:53Z, wave207's flips 17:28:28Z-17:28:40Z, wave208's flips 17:43:09Z-17:43:28Z; A7 followed wave208's last flip by 212 s and wave206's last flip by 1927 s | 17:14:53Z / 17:28:40Z / 17:43:28Z | B (`studies/git37-wave206-landing-1212.md:93-113`, `studies/git50-wave207-landing-1212.md:225`, `studies/git2-wave208-landing-1212.md` freeze lines) |

Row A stage durations (D, stdlib): filed->commit 12156 s = 3h22m36s; commit->LANDED **2196 s = 36m36s at the mid-band, band [2136, 2256] s** (the source is minute-precision, so the band is reported, not a point); filed->LANDED 14352 s = 3h59m12s; flip->probe 229 s; probe->this row filed 15 s. READY->LANDED: the READY clock is n/p (A2/A3), so the leg is bounded (0, 14352] s with the measured commit->flip leg 2196 s +/-60 inside it; no point value exists and none is claimed. Two admissible causes for the missed waves — a late READY note (seat-side) or a lander skip of an early READY — are both n/p; neither is filled.

## Evidence table — row B, t_261212114904b04e94 [fill23] (all 2026-12-12, UTC)

| # | Event | Clock / value | Source |
|---|---|---|---|
| B1 | Row filed (row-id encoding `261212114904`) | 11:49:04Z | D (id decode; same value in `studies/git5-wave186-landing-1212.md:128`) |
| B2 | Claim / SEEN notes (at/by) | n/p | same absence as A2 |
| B3 | READY note: branch `burst/t_261212114904b04e94`, at/by/sha | n/p | same; the payload's READY block (`studies/git5-wave175-landing-1212.md`, tail) names the branch and defers the sha to the row note; `git for-each-ref` has no ref for the row id (G) |
| B4 | FIX note / FIX round | none named; exactly one commit on the path; exactly one commit naming the row id | G measured absence |
| B5 | Landed commit `875e7ef`: subject names seat + row, 1 file / +379 (`studies/git5-wave175-landing-1212.md`), parent `ec65d0a` (git26 wave174 study, 13:40:43Z), child `344ac1f` (git44, 13:40:52Z), ancestor of HEAD, blob byte-identical to the on-disk file | 13:40:47Z | G (`git show -s`/`--stat`, ancestry, blob diff, this run) |
| B6 | LANDED note (done_at); flip window 13:43:50Z-13:44:47Z (18 allocated); position 8th of 18 allocated flips, 9th of 19 commits | 13:44:13Z | B (`studies/git5-wave186-landing-1212.md:185`; corroborated by `studies/git17-wave186-landing-1212.md:58`, `studies/git25-wave186-landing-1212.md:175`, `studies/git26-wave186-landing-1212.md:87,109`) |
| B7 | Leader probe OPEN=0 for git5 | 13:44:47Z, 34 s after B6 | B (carried by `studies/git5-wave186-landing-1212.md:135`) |
| B8 | Row A filed (this audit's newest audited row) | 13:47:48Z, 181 s after B7 | D (id decode) |

Row B stage durations (D): filed->commit 6703 s = 1h51m43s; commit->LANDED 206 s; filed->LANDED 6909 s = 1h55m09s; READY->LANDED bounded 206 s < x <= 6909 s (the READY instant is n/p; the bound is carried from the wave186 payload's own derivation, `studies/git5-wave186-landing-1212.md:145-150`).

## Evidence table — row C, t_26121210334933ef4a [fill38] (all 2026-12-12, UTC)

| # | Event | Clock / value | Source |
|---|---|---|---|
| C1 | Row filed (row-id encoding `261212103349`) | 10:33:49Z | D (id decode; same value in `studies/git5-pool-health-blocked-row-triage-1212.md:7`) |
| C2 | Claim / SEEN notes (at/by) | n/p | same absence as A2 |
| C3 | READY note: branch, at/by/sha | n/p; a READY note existed hub-side (the payload's CHECK section defers its counts to "the row's READY note") | absence + artifact text (`studies/git5-pool-health-blocked-row-triage-1212.md:192-197`) |
| C4 | FIX note / FIX round | none named for this row; its brief's FIX mention concerns the separate HELP row t_261211022144710a13; exactly one commit on the path; exactly one commit naming the row id | G measured absence + artifact's own brief quote (`:140`) |
| C5 | Landed commit `5e5ec33`: subject names seat + row (subject text reads `git5-pool-health-1212`, a path that does not exist in the tree), 1 file / +197 (`studies/git5-pool-health-blocked-row-triage-1212.md`), parent `efa3b22` (git8, 11:40:48Z), child `b4ff893` (git7, 11:40:53Z), ancestor of HEAD, blob byte-identical to the on-disk file | 11:40:51Z | G (`git show -s`/`--stat`, ancestry, blob diff, this run) |
| C6 | LANDED note (done_at); flip window 11:42:44Z-11:44:47Z (25 flips); position 22nd-24th across sibling tables | 11:44:42Z | B (`studies/git5-wave175-landing-1212.md:4-8`; corroborated by `studies/git10-wave175-landing-1212.md:290`, `studies/git29-wave175-landing-1212.md:212`, `studies/git31-wave175-landing-1212.md:216`) |
| C7 | Leader probe OPEN=0 for git5 | 11:46:38Z, 116 s after C6 | B (carried by `studies/git5-wave175-landing-1212.md:9-14`) |
| C8 | Row B filed | 11:49:04Z, 146 s after C7 | D (id decode) |

Row C stage durations (D): filed->commit 4022 s = 1h07m02s; commit->LANDED 231 s; filed->LANDED 4253 s = 1h10m53s; READY->LANDED bounded (0, 4253] s (READY clock n/p; C3).

## The day's commit->LANDED bands (one lander, five waves, all 2026-12-12)

Row A's 2196 s +/-60 s is held against the bands its own day produced. Wave-level cells are B (brief-quoted flip clocks) joined to G commit clocks; lags are D.

| Wave / row | Commit clock (G) | Flip clock (B) | Lag (D) | Source |
|---|---|---|---|---|
| wave175 flip window (git5 row C inside it) | 11:40:51Z | 11:44:42Z | 231 s (git50 co-row: 195 s) | C table; `studies/git10-wave175-landing-1212.md:282,290` |
| wave186 flip window | 13:40:47Z | 13:44:13Z | 206 s (cohort 190-224 s) | B table; `studies/git5-wave186-landing-1212.md:178-195` |
| wave206 flip window (17 allocated) | 17:10:24Z (row A, #2/19) | 17:14:03Z-17:14:53Z for the 17; **none for git5/git29** | 2196 s +/-60 for git5; co-rows 184-244 s, median 210, mean 207.18 | A table; `studies/git37-wave206-landing-1212.md:93-118` |
| wave207 flip window | 17:25:48Z (git50) | 17:28:35Z | 159-196 s, median 179 | `studies/git50-wave207-landing-1212.md:258-263` |
| wave208 flip window | 17:40:17Z (git2) / 17:40:51Z (git4) | 17:43:16Z / 17:43:28Z | 179 s / 217 s | `studies/git2-wave208-landing-1212.md`, `studies/git4-wave208-landing-1212.md` |
| **git5 fill18 straggler** | **17:10:24Z** | **17:47Z** | **2196 s, band [2136, 2256] s** | A5/A7 |

Read: every paired row of the day flipped 159-244 s after its commit. Row A's band is 8.7x the smallest co-row lag (217 s, wave208) and 9.7x the wave206 median (210 s). Note order equalled commit order in each paired wave (measured in the sibling studies); no inversion is observable in any of them.

## Seat-cycle decomposition (git5, 2026-12-12; D from the B/G clocks above)

| Cycle | idle-at-probe | refill reaction | row service (filed->flip) | cycle total | service share |
|---|---|---|---|---|---|
| row C flip -> row B flip | 116 s | 146 s | 6909 s | 7171 s = 1h59m31s | 96.35% |
| row B flip -> row A flip | 34 s | 181 s | 14352 s | 14567 s = 4h02m47s | 98.52% |
| row A flip -> this row's filing | 229 s | 15 s | pending (this row filed 17:51:04Z; service not yet closed) | — | — |

Two closed cycles span 21738 s = 6h02m18s of landing-to-landing time and carry 21261 s of row service (97.80%); the four fast legs sum to 477 s (2.19%). Refill reactions across the day's three zeroing probes: 146 s, 181 s, 15 s (mean 114 s). The probes that did NOT zero git5 while row A sat committed-but-unflipped: 17:21:00Z (B, `studies/git31-wave206-landing-1212.md`), 17:31:52Z (B, `studies/git50-wave207-landing-1212.md:24`, its own five seats), 17:45:09Z (B, `studies/git2-wave208-landing-1212.md` freeze lines).

## Squash equivalence (verified here, not assumed)

- Row A: `d5a2a32d` — subject names seat git5 + row t_261212134748fec553; stat exactly one file (+445); blob byte-identical to the on-disk `studies/git5-wave186-landing-1212.md`; parent `110cb07` and child `e773421` verified; ancestor of HEAD `6f0e39b`; exactly one commit on the path and one commit naming the row id across all refs.
- Row B: `875e7ef` — same six checks; parent `ec65d0a`, child `344ac1f`; blob identical to `studies/git5-wave175-landing-1212.md` (379 lines).
- Row C: `5e5ec33` — same six checks; parent `efa3b22`, child `b4ff893`; blob identical to `studies/git5-pool-health-blocked-row-triage-1212.md` (197 lines).
- For all three rows the agent branch object is absent (`git for-each-ref` lists no ref for any row id), so a READY-tree -> squash-tree diff cannot run here; equivalence rests on squash-to-main byte identity + subject naming the row, exactly as in `studies/git50-wave207-landing-1212.md` F1. Nothing stronger is claimed.
- Row C's subject names `git5-pool-health-1212` while the landed path is `studies/git5-pool-health-blocked-row-triage-1212.md`; the audit key is the row id, never the subject text.

## Findings

**F1 — The fill18 row is the day's straggler: commit #2/19 in the 17:10Z chunk, flipped 2196 s +/-60 later (band [2136, 2256]) after missing two later waves.** Its wave's 17 allocated flips ran 17:14:03Z-17:14:53Z and carried git5's and git29's rows with hub cells absent (n/p, not zero); wave207 flipped 17:28:28Z-17:28:40Z and wave208 17:43:09Z-17:43:28Z; git5's note came at 17:47Z, 212 s after wave208's last flip and 1927 s after its own wave's last flip. Every other paired row of the day flipped 159-244 s after its commit. The dwell (17:10:24Z -> 17:47Z) is measured; its cause splits into two n/p hypotheses — a late READY note (seat-side) or a lander skip of an early READY — and neither is filled.

**F2 — Seat-zeroing is a flip-side event that probes confirm; probes cannot see a READY-unflipped row.** The 17:21:00Z, 17:31:52Z and 17:45:09Z probes all left git5 with an open (unflipped) row; only the 17:47Z flip zeroed the seat, and the 17:50:49Z probe then read OPEN=0, with the refill filed 15 s later. An OPEN=0 probe is evidence about the flip clock, not about the seat's readiness.

**F3 — git5's seat cycles are service-dominated and the refill loop is already fast.** Two closed cycles on 2026-12-12 carry 96.35% / 98.52% service; the four fast legs sum to 477 s; the last refill reaction was 15 s. Tuning the probe->refill path cannot recover material time; the controllable legs are the row services (6909 s, 14352 s) and, inside row A's, the 2196 s +/-60 s post-commit straggler dwell.

**F4 — First-try-visible for all three rows; hub FIX rounds not excludable.** Each row id has exactly one commit across all refs, each path exactly one commit, no FIX/RETRY commit in the day's windows, and no brief names a FIX round for any of the three (row C's brief FIX mention concerns the separate HELP row). The verdicts are "named FIX rounds = 0" with the READY/SEEN clocks n/p — an evidence statement about the clone, not a hub fact.

**F5 — The hub note chain is published nowhere in this clone, so every READY leg is a bound.** No board export, no `.superleader/` state, no event log, no branch objects for the three row ids (all measured this run). READY->LANDED is (0, 4253] s for row C, (206, 6909] s for row B (carried from its own payload), and (0, 14352] s for row A. Reporting the commit->flip lags (231 / 206 / 2196 s) as READY->LANDED would drop the invisible READY->commit leg, the exact error the wave186 payload ranked second.

**F6 — The 17:47Z flip has exactly one carrier and is minute-precision; the lag is a band.** This row's brief is the only artifact in the repo that carries the flip (grep across `studies/`: the wave206 tables keep git5's hub cells absent and the wave208 siblings cover other seats). So the B cell is 17:47Z at minute precision and D reports [2136, 2256] s; a point value would be invented.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | tool: this row's fill1c brief (t_2612121751043524ef): the 17:47Z landing, probe 17:50:49Z OPEN=0, scoped landed >=913, the BURST mirror-404 and HELP7-pickup notes, the three-row allocation | 2026-12-12 | tool (60d) | A7-A9; question; context |
| S2 | tool: git measurements this session (`git show -s`/`--stat`, `rev-parse`, `merge-base --is-ancestor`, `for-each-ref`, `log --all --grep=<id>`, `log --all -- <path>`, blob-vs-disk diffs) at HEAD `6f0e39b` (committer 20:40:25Z); reads freeze 21:37:10Z | 2026-12-12 | tool (60d) | A5, B5, C5; squash equivalence; F1/F4/F5 |
| S3 | tool: `studies/git5-wave186-landing-1212.md` (row A's landed payload; filed 11:49:04Z -> squash 13:40:47Z -> done 13:44:13Z; probe 13:44:47Z; its READY block; its (206, 6909] s bound; its 190-224 s cohort table) | 2026-12-12 | tool (60d) | B1-B8; band table |
| S4 | tool: `studies/git5-wave175-landing-1212.md` (row B's landed payload; row C's done 11:44:42Z; flip window 11:42:44Z-11:44:47Z; probe 11:46:38Z OPEN=0; scoped >=793 at cycle175) | 2026-12-12 | tool (60d) | C6-C8; cycle C->B |
| S5 | tool: `studies/git5-pool-health-blocked-row-triage-1212.md` (row C's landed payload; filed 10:33:49Z; 197 insertions; its READY-note house form; its brief quote naming the separate HELP row) | 2026-12-12 | tool (60d) | C1-C4 |
| S6 | tool: `studies/git37-wave206-landing-1212.md` (19-commit chunk 17:09:59Z-17:11:49Z; git5 #2 with hub cells absent; 17 allocated flips 17:14:03Z-17:14:53Z; offsets 184-244 s, median 210, mean 207.18; note order = commit order) | 2026-12-12 | tool (60d) | A6, A10; F1; band table |
| S7 | tool: `studies/git31-wave206-landing-1212.md` (probe 17:21:00Z; git5 and git29 notes n/p in its brief; its own row's flip 17:14:26Z) | 2026-12-12 | tool (60d) | F2 |
| S8 | tool: `studies/git50-wave207-landing-1212.md` (wave207 window: six commits 17:25:12Z-17:26:16Z, flips 17:28:28Z-17:28:40Z, probe 17:31:52Z, lags 159-196 s median 179; its absent-READY-leg method) | 2026-12-12 | tool (60d) | A10; F2; F5; band table |
| S9 | tool: `studies/git2-wave208-landing-1212.md` and `studies/git4-wave208-landing-1212.md` (wave208 window: six commits 17:40:13Z-17:40:51Z, flips 17:43:09Z-17:43:28Z, probe 17:45:09Z; git2 179 s, git4 217 s) | 2026-12-12 | tool (60d) | A10; F2; band table |
| S10 | tool: `studies/git17-wave186-landing-1212.md:58`, `studies/git25-wave186-landing-1212.md:175`, `studies/git26-wave186-landing-1212.md:87,109` (row B done 13:44:13Z, 206 s, position 8/18 allocated and 9/19 commits, parent chain) | 2026-12-12 | tool (60d) | B5-B6 |
| S11 | tool: `studies/git10-wave175-landing-1212.md:282,290`, `studies/git29-wave175-landing-1212.md:212`, `studies/git31-wave175-landing-1212.md:216` (row C done 11:44:42Z, 231 s, positions 22-24) | 2026-12-12 | tool (60d) | C5-C6 |
| S12 | tool: `superleader/land_gate.py` decide gate (SEEN before the newest READY, FIX hold, READY names the branch head) — read 2026-12-12 in this clone | 2026-12-12 | tool (60d) | A2-A4, B2-B4, C2-C4 existence bounds |
| S13 | tool: `tools/study_freshness_check.py` (60d tool / 2y method classes, `dated/oldest/reference` summary) | 2026-12-12 | tool (60d) | Sources classes; CHECK section |
| S14 | method: `tests/test_fill23_claim_to_land_1210.py:85-88,145-153` (row-id `YYMMDDHHMMSS` UTC filing decode; "LANDED note = board LANDED timestamp, brief-supplied"; the in-tree record that `tools/test_study_door.py` is absent) | 2026-12-12 | method (2y) | every D filing clock; STUDY-note placement |

In-threshold dated sources: S1-S14 = 14 (>= 5 required). S14 is method-class (2 y threshold); the rest are tool-class (60 d). Every source is dated 2026-12-12 at source, inside both thresholds at the 2026-12-12 reference.

## Proven math (any age, not counted above)

- Subtraction (stdlib `datetime`, this run): 4022/231/4253 (row C); 6703/206/6909 (row B); 12156/2196 (band 2136-2256)/14352 (row A); 116/146, 34/181, 229/15 (seat legs); 1927 s (row A flip minus wave206's last flip 17:14:53Z); 212 s (row A flip minus wave208's last flip 17:43:28Z); cycle totals 7171 s and 14567 s, two-cycle span 21738 s; service shares 96.35% / 98.52%; two-cycle service share 21261/21738 = 97.80%; ratio of row A's mid-band lag to the wave206 median 2196/210 = 10.46.
- Little's law: one lander pass serving 17-25 READY rows in a 47-57 s flip run makes a row's filed->LANDED dominated by queue age at pass time; the filing-age spread inside the 17:10Z chunk (666-20017 s, per `studies/git37-wave206-landing-1212.md:118`) is queue state, not seat throughput.
- Rule of three: row A is ONE straggler observation; its band is an outlier statement against five paired waves of the same day, not a distribution, and no rate is stated from n=1.

## Ranked conclusion (first = do first)

Weights unchanged from the landed subject study so scores stay comparable across waves (`studies/git50-wave207-landing-1212.md:365-366`): latency cut 0.35, cost/risk 0.25, measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Lat. | Cost | Meas. | Load | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | Make the next lander pass drain every committed-but-unflipped READY row, oldest first, and carry that row's flip-wait beside the seat's OPEN count in the leader probe. Measured: row A sat committed-unflipped across wave206's flip run and two later waves, flipped 2196 s +/-60 after its commit against the day's 159-244 s band, and three probes (17:21:00Z, 17:31:52Z, 17:45:09Z) could not see it (F1/F2) | 5 | 4 | 5 | 3 | **4.20** |
| 2 | Publish per-row service (filed->LANDED) and the seat-cycle split from clocks that already exist (row-id decode + done note + probe). Measured: 96.35% / 98.52% service, 477 s of fast legs across two cycles, refill reactions 146/181/15 s (F3) | 4 | 4 | 5 | 4 | **4.00** |
| 3 | Do not tune the probe->refill path: the zeroing problem is service plus the straggler dwell, not the refill loop — the day's last refill reaction was 15 s (F3) | 3 | 5 | 4 | 3 | **3.55** |
| 4 | Key every wave audit by row id + committer stamp, never by a commit subject or a filename: row C's subject names `git5-pool-health-1212`, a path that does not exist, while its landed file is `studies/git5-pool-health-blocked-row-triage-1212.md` (F4/squash-equivalence) | 2 | 5 | 5 | 3 | **3.40** |
| 5 | Label absence as absence and minute-precision clocks as bands: git5's and git29's wave206 rows were carried with hub cells absent (not zero), and row A's flip is brief-only, so its lag is [2136, 2256] s, never a point (F5/F6) | 2 | 5 | 5 | 2 | **3.25** |

**Winner: rule 1 (4.20).** DO THIS FIRST: give the lander pass a rule that takes every READY row whose commit is older than the pass's own oldest already-flipped row (or equivalently: the supervisor prints the commit age on the READY note), and surface the resulting flip-wait next to each seat's OPEN count. First executable step (as its own builder rows — no code in this study row): a pre-land check that holds a row READY older than one flip pass, with a test that fails red first on this day's replay (the 17:10Z chunk: row A must be taken by the 17:14Z pass) and goes green on the rule; plus the fleet_aging landed-rows service view already specified by `studies/git50-wave207-landing-1212.md:387-398`, now with git5's three 2026-12-12 cycles as fixtures. Check for both: the new tests green plus the full suite. Rule 2 owns the answer to "where did the 6h02m go": 21261 s of service against 477 s of refill. Rules 4-5 keep the reading disciplines that stop a straggler from being misread as seat latency or a subject from being misread as a path.

## Risks / what would refute this study

- If the hub publishes the READY at/by for t_261212134748fec553, F1's two hypotheses resolve: a READY at or before 17:14:53Z makes it a lander skip across two waves; a READY after ~17:40Z makes it a late-READY seat-side latency. Either way the measured dwell (commit 17:10:24Z -> flip 17:47Z, band [2136, 2256] s for the commit->note leg) stands, and F5's bounds tighten.
- If the 17:47Z note resolves to a specific second, the band collapses to a point by the stated arithmetic; the weight of the comparison to the 159-244 s day band does not change (any value in the band is 8.7x the smallest co-row lag).
- If a second commit naming any of the three row ids appears (a FIX round), F4's first-try-visible verdicts weaken for that row.
- If a hub export or a later sibling study quotes git5's fill18 done_at other than 17:47Z, F6's single-carrier reading is superseded and the B cell is re-priced.
- If the lander's queue log shows why positions 2 and 6 of the 17:10Z chunk were skipped at 17:14Z, F1's cause becomes decided; no other finding depends on the cause.
- All LANDED-note clocks are brief-supplied; a hub recount at a later freeze supersedes the B cells and every D value is recomputed, not patched. The scoped-landed counts (>=913 at cycle208, >=907 at cycle207) are freeze state and decay immediately.
- This file is a study row, not a code change; if a later audit lands a second copy of this slug from another row, this file is the stand-down loser and writes nothing more.

## Context quoted at this row's freeze (B, evidence only, none of it this row's work)

- BURST rows claimed-stuck on brief-404 mirror lag: if this row's own brief had shown the same, the rule was to wait for BRIEF-MIRROR or a leader slice — this brief was readable, so no wait applied. The fleet-context count (15 mirror-404 BURST rows) is quoted from the wave207 brief via `studies/git50-wave207-landing-1212.md:410`.
- HELP7-released rows: pickup pending (runner-loop fix filed) — recorded as evidence only; no git5 row is claimed by it.
- Scoped landed >=913 (cycle208) — quoted at this row's freeze.

## CHECK output (measured 2026-12-12; numbers only, checker sub-agent run)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave208c-landing-1212.md`
  -> 34 dated lines (floor 5), exit 0; Done-when 1 requires >=5 and the Sources section carries 14 dated sources. The count is measured on the committed content (no edit follows this measurement) and repeated on the row note.
- Freshness: `python3 tools/study_freshness_check.py studies/git5-wave208c-landing-1212.md`
  -> exit 0, no STALE line; `dated=17 oldest=2026-12-12 reference=2026-12-12` (every dated source 2026-12-12).
- Scope (Done-when 2): `git status --porcelain=v1` shows only the pre-existing ` M opencode.json` harness edit plus this row's one new studies file; only this file is staged and committed by this row.
- Full suite: `python3 -m pytest -q` -> the pass count is carried on the RESULT line (checker sub-agent run, 2026-12-12).

## Row note (Done-when 3, for row t_2612121751043524ef)

READY burst/t_2612121751043524ef studies/git5-wave208c-landing-1212.md
(branch `burst/t_2612121751043524ef`; the head sha is the commit that adds only `studies/git5-wave208c-landing-1212.md`, recorded in the commit subject and on the row note and pushed by the supervisor; the CHECK output above is repeated on the row note). The counts in this block were measured on the committed content, so this block does not repeat the stale-count defect class ranked first by `studies/git50-wave207-landing-1212.md`.

## FILES

- studies/git5-wave208c-landing-1212.md (new; the only file this row adds). The `opencode.json` modification is a pre-existing harness seat edit, present before this row's first edit, left uncommitted per the Scope note and the in-tree precedent in the audited payloads.