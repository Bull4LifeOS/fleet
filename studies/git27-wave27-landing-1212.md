# SL-GOAL study: git27 wave27 landing audit, 2026-12-12 — position 19 of 25 on the git clock, squash equivalence verified by the 25-commit parent chain, and no FIX for this row recorded in-tree

Study date: 2026-12-12
Seat: git27 · This row: t_26121202350699852f · Slug: `git27-wave27-landing-1212`
Subject row: t_2612120150313ec2bf (landed as `0bbcd8e60352`, LANDED note 2026-12-12T02:28:26Z, brief-supplied)
Subject artifact: `studies/git27-fill12tail-landing-1212.md` (the predecessor git27 study, landed in that commit)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git27-wave27-landing-1212.md` auditing this seat's
  prior row t_2612120150313ec2bf in the 02:27:41Z-02:28:38Z landing wave:
  full note chain that actually exists (filing/SEEN -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency reduced to what the clocks support,
  first-try or FIX-rounds, >=5 dated sources, ranked conclusion whose first
  item is do-first. Stand-down first: the slug landed nowhere in this clone
  (`git log --all --oneline -- studies/git27-wave27-landing-1212.md` empty and
  the file absent from the worktree this run; the brief CHECK is red on the
  absent file), so write it. Freeze clocks stated; no invented numbers.
- BEST: verify the brief's wave in git instead of trusting it: replay the whole
  25-commit chain (message, single parent, clock, diff) and check the subject
  commit's blob against HEAD, then profile this seat on both clocks — git clock
  (measured here) versus LANDED-note clock (brief) — always labelled. Extend
  this seat's own landed predecessor (`studies/git27-fill12tail-landing-1212.md`),
  which audited the previous wave; do not rebuild its cohort table.
- DATA: measured 2026-12-12 in this clone at HEAD `a6c08562fa2b` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). G (git): subject commit
  `0bbcd8e60352f10f5648ff8f25081bf3942b9e79` at 2026-12-12T02:24:49Z, parent
  `96c8a31c918b` (git25), diff +281 over the one allocated predecessor file,
  and the 25-commit parent chain 2026-12-12T02:24:12Z-02:25:20Z. B (brief):
  LANDED-note clocks for the 20 allocated seats, the 25-row wave window
  2026-12-12T02:27:41Z-02:28:38Z, leader probe 2026-12-12T02:34:33Z (OPEN=0 at
  each allocated seat), and the other-open-rows context. D: offsets, gaps and
  lags by script from B+G. Honest negatives up front: this row's
  SEEN/BURST/mirror/READY note clocks are not in this clone (`.gitignore`
  excludes `.superleader/`), so READY->LANDED latency is a filing bound, never
  a point value, and a hub FIX round for this row, if one existed, is likewise
  not in-tree — the claim below is "no FIX recorded in-tree", nothing stronger.
- PLAN: (1) stand-down check on the slug; (2) verify the subject commit and
  every cohort sha live in git (subject names seat+row, single-parent chain,
  commit clocks, diff scope, blob equality with HEAD); (3) compute both
  clocks' order, spans, gaps and lags by script, labelled D, with per-row
  provenance; (4) state first-try vs recovery from the artifact and history
  that exist, and separate landed rows from zeroed seats; (5) rank rules
  scored on stated criteria, first = do first; (6) checker sub-agent re-runs
  the brief CHECK, the freshness tool and the full suite, then hold each
  done-when line against this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave27-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every clock its chain
  actually has, the LANDED sha (full, git-verified) and both freeze/probe
  clocks with B/G/C/D provenance per line; >=5 dated in-threshold sources
  under `## Sources`; ranked conclusions with a named do-first; `git status`
  shows only this studies file added (the harness `opencode.json` edit in
  this worktree is reverted/excluded, never committed); full suite green as
  reported by the checker, with its last line carried on the RESULT line.

## Question

The burst_lander landed 25 rows between 2026-12-12T02:27:41Z and
2026-12-12T02:28:38Z (brief). Twenty seats were zeroed by it (leader probe
2026-12-12T02:34:33Z: OPEN=0 each), and this fill20 row refills the git27 seat.
This seat's landed row in that wave was t_2612120150313ec2bf, whose artifact
is the predecessor study `studies/git27-fill12tail-landing-1212.md`. What is
that row's chain, where does it sit in the 25, what does READY->LANDED latency
reduce to with the clocks that actually exist, was it first-try, and is the
LANDED sha squash-equivalent to what is in git? Out of scope: the other
seats' full journeys (their own fill20 studies) and hub state after the
brief's freeze, cited as brief context only.

Definitions (provenance per line): **B** = fill20 brief for this row
(t_26121202350699852f); **G** = measured in git in this clone this run;
**C** = code/file read in this clone this run; **D** = derived by script this
run from B+G clocks.

Freezes, stated once: brief wave window (note clock) 2026-12-12T02:27:41Z-
2026-12-12T02:28:38Z; leader probe 2026-12-12T02:34:33Z (B); this replay at
HEAD `a6c08562fa2b` on 2026-12-12 (G). The brief's cycle125 freeze carries no
clock for its Fill24 count, so those counts are cited as B at that freeze and
never re-measured here.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Wave: 25 rows landed, note-clock window 02:27:41Z-02:28:38Z (span 57 s, D); 20 of them are this brief's allocated zeroed seats, the other 5 commits are git1's fill21 study and the four SL-PLAN round-28 rows (git3/git4/git5/git6 seats) by their commit subjects (E6) | fill20 brief intent + E6 | 2026-12-12T02:27:41Z-02:28:38Z | B + D | landed rows (25) and zeroed seats (20) are different counts; both are frozen at the probe in E9 |
| E2 | Subject row filed (row-id time decode `t_YYMMDDHHMMSS`, pattern validated in the landed predecessor at `studies/git27-fill12tail-landing-1212.md:250-252`); neighbours git26 01:50:30Z / git28 01:50:33Z by the same decode | t_2612120150313ec2bf | 2026-12-12T01:50:31Z | G + D | chain leg 0: filing |
| E3 | Subject landed commit: subject names seat git27 and this row (`SL-GOAL study git27-fill12tail-landing-1212 [fill21]`); single parent is git25's cohort commit; diff adds only the predecessor study (+281, one file) | `0bbcd8e60352f10f5648ff8f25081bf3942b9e79`, parent `96c8a31c918bcf6afca3172940d9077dd0fdd2e3` | 2026-12-12T02:24:49Z (2026-12-11T21:24:49-05:00) | G | the landed commit is this row's squash; filing->commit = 2058 s (D) |
| E4 | LANDED note for this row in the fill20 allocation ("t_2612120150313ec2bf done 02:28:26Z") | git27 allocation | 2026-12-12T02:28:26Z | B | chain end: commit->LANDED-note lag = 217 s (D from E3); filing->LANDED = 2275 s (D) |
| E5 | SEEN / BURST / mirror / READY note clocks for this row: absent from this clone (tracked-text grep for the row id hits only the predecessor study that is its own artifact, lines 4/26/81/229/281, plus the commit subject in git objects; the artifact's READY line keeps the unfilled template `READY burst/t_2612120150313ec2bf <pushed tip sha>`, `studies/git27-fill12tail-landing-1212.md:281`); no `burst/t_2612120150313ec2bf` branch ref exists in this clone | t_2612120150313ec2bf | — | G (negative) | READY->LANDED latency is unmeasurable here; only the filing legs in E3/E4 exist. No clock is invented to fill it |
| E6 | Squash equivalence, whole wave: the 25 commits in the git window form one linear single-parent chain (each parent exactly the previous commit in git order; head `dc13aadde8de`'s parent is the pre-wave `02e686ebcb7e`); every subject names its seat and row id | 25 commits, 2026-12-12T02:24:12Z-02:25:20Z (git clock, span 68 s, D) | 2026-12-12 | G + D | the lander's wave is the commit chain on main, in order — verified, not assumed (F3) |
| E7 | Landed artifact unchanged since landing: blob of `studies/git27-fill12tail-landing-1212.md` at `0bbcd8e60352` equals its blob at HEAD `a6c08562fa2b` (`b2c941e81cfa...` both), and `git log --all -- <path>` shows exactly that one commit | predecessor study file | read 2026-12-12 | G | what landed is what the fleet now runs; no post-landing edit, and exactly one landing commit ever touched the file (E8) |
| E8 | First-try reading: the artifact contains no scope note of a FIX on its own row (its FIX hits concern the previous 01:42Z cohort and that cohort's round-2 subject artifact, `studies/git27-fill12tail-landing-1212.md:54,72,79,147-156`); E7 shows a single commit landed it | t_2612120150313ec2bf + predecessor study | 2026-12-12 | C + G | first recorded landing of this row, no FIX recorded in-tree — a hub-only FIX round, if any, cannot be excluded from this clone (F4) |
| E9 | Freezes/probe and other open rows, brief-stated at its freeze: leader probe OPEN=0 at each of the 20 allocated seats; 5 READY rows still await verdicts (git1/git3/git4/git5/git6 seats, READYs 2026-12-12T02:11Z-02:14Z, git5 the round-2 FIX recovery) — those are later rows on those seats, not the wave commits in E6; Fill24 still had 23 rows todo unclaimed at the cycle125 freeze (no clock stated); git27 has no separate blocked row in the brief (unlike git13/git21/git28/git29) | fill20 brief, other-open-rows section | probe 2026-12-12T02:34:33Z (355 s after the last LANDED note, 367 s after this row's, D) | B + D | every count is only true at its freeze; a seat is not a row — the same seat can hold a landed wave row and a separate READY/blocked row |
| E10 | This seat's refill: this fill20 row filed after the probe | row id t_26121202350699852f | 2026-12-12T02:35:06Z (D decode), 33 s after the probe, 400 s after this row's LANDED note (D) | G + D | the zeroed seat was refilled 400 s after landing — filing time only, no latency claim |

## Cohort position table (25 LANDED commits; git clock G this run, LANDED-note clock B where the brief allocates it, offsets/gaps/lags D)

| Pos. | Seat | Row (short) | Commit (git, UTC) | Git off (s) | LANDED note (UTC) | Note off (s) | Lag (s) |
|---:|---|---|---|---:|---|---:|---:|
| 1 | git13 | ...b2e1c | 02:24:12 | 0 | 02:27:41 | 0 | 209 |
| 2 | git21 | ...cfa7d | 02:24:14 | 2 | 02:27:44 | 3 | 210 |
| 3 | git19 | ...bcac62 | 02:24:17 | 5 | 02:27:46 | 5 | 209 |
| 4 | git28 | ...fd563a | 02:24:19 | 7 | 02:27:49 | 8 | 210 |
| 5 | git4 (SL-PLAN) | ...40d7e | 02:24:21 | 9 | — (not allocated) | — | — |
| 6 | git12 | ...9e79cc | 02:24:23 | 11 | 02:27:53 | 12 | 210 |
| 7 | git39 | ...68741 | 02:24:25 | 13 | 02:27:55 | 14 | 210 |
| 8 | git3 (SL-PLAN) | ...694371 | 02:24:27 | 15 | — (not allocated) | — | — |
| 9 | git40 | ...560e1d | 02:24:29 | 17 | 02:28:01 | 20 | 212 |
| 10 | git31 | ...0111a6 | 02:24:31 | 19 | 02:28:03 | 22 | 212 |
| 11 | git10 | ...1666e | 02:24:33 | 21 | 02:28:06 | 25 | 213 |
| 12 | git6 (SL-PLAN) | ...eca9f8 | 02:24:35 | 23 | — (not allocated) | — | — |
| 13 | git24 | ...9dc88 | 02:24:37 | 25 | 02:28:10 | 29 | 213 |
| 14 | git26 | ...f31aa | 02:24:38 | 26 | 02:28:12 | 31 | 214 |
| 15 | git9 | ...67e6 | 02:24:40 | 28 | 02:28:15 | 34 | 215 |
| 16 | git22 | ...51e7 | 02:24:42 | 30 | 02:28:17 | 36 | 215 |
| 17 | git29 | ...c975ec | 02:24:44 | 32 | 02:28:19 | 38 | 215 |
| 18 | git25 | ...17d7b4 | 02:24:46 | 34 | 02:28:23 | 42 | 217 |
| 19 | **git27 (this seat)** | **...3ec2bf** | **02:24:49** | **37** | **02:28:26** | **45** | **217** |
| 20 | git23 | ...dbb9 | 02:24:52 | 40 | 02:28:28 | 47 | 216 |
| 21 | git8 | ...2bffe5 | 02:25:11 | 59 | 02:28:30 | 49 | 199 |
| 22 | git5 (SL-PLAN) | ...a7368f | 02:25:14 | 62 | — (not allocated) | — | — |
| 23 | git1 | ...28dac8 | 02:25:16 | 64 | — (not allocated) | — | — |
| 24 | git30 | ...d91763 | 02:25:18 | 66 | 02:28:36 | 55 | 198 |
| 25 | git2 | ...5edabc | 02:25:20 | 68 | 02:28:38 | 57 | 198 |

All 25 shas/messages/parents verified this run (E6); row shorts from commit
subjects (G). Summary (D): git-clock span 68 s, mean gap 68/24 = 2.83 s
(gaps: twenty-three of 1-3 s and one 19 s gap into git8 at position 21);
brief note-clock span 57 s (first and last both allocated seats); allocated
lags (n=20) min 198 s, max 217 s, mean 210.6 s; note order and git order
agree on all 20 allocated rows (20/20).

## Findings

**F1 — This seat lands late-mid wave on both clocks: position 19 of 25 (git),
offset 37 s (git) / 45 s (note); 16th of the 20 allocated seats (D).**
Neighbours are unremarkable on both clocks (git25 -> git27: 3 s git / 3 s
note; git27 -> git23: 3 s git / 2 s note, inside the cohort's 1-3 s gap
range). Position is a lander-side ordering fact, never a seat-side latency —
the predecessor wave made the same point from position 7 of 23.

**F2 — READY->LANDED latency reduces to a bound, and the bound is the filing leg.**
The chain in-tree is filing 01:50:31Z (E2) -> commit 02:24:49Z (E3, G) ->
LANDED note 02:28:26Z (E4, B): 2058 s and 2275 s (D). SEEN/READY clocks are
absent (E5), so no leg decomposition exists for this row and any "READY wait"
quoted for it would be invented. What the two clocks do give exactly is the
commit->note lag — 217 s here, 198-217 s allocated-wide (D) — a
lander/hub-side quantity, not a seat wait; the two clocks are kept separate
and never subtracted across (F3).

**F3 — Squash equivalence verified; the clocks agree on order but diverge at one git gap.**
Each of the 25 commits has exactly one parent, each parent the previous
commit in git order, the head's parent predates the wave, and each subject
names seat and row (E6, G+D), so a LANDED sha from a lander note for this
wave identifies the mainline commit. Note order equals git order for the 20
allocated rows (20/20, D). The one divergence is local: a single 19 s git gap
into git8 (position 21) has no counterpart on the note clock (2 s there), so
the lag steps down from 216 s (git23) to 199 s (git8) and git8's offsets
differ by 10 s between clocks (59 s git vs 49 s note) — the wave's maximum.
Read on the git clock alone, git8 looks paused; on the note clock it does
not. Positions survive; gap stories do not, unless both clocks are quoted.

**F4 — First recorded landing for this row; no FIX recorded in-tree for it.**
E7/E8: exactly one commit in `--all` history ever touched the artifact, it
landed the file whole (+281), and the artifact carries no FIX scope note for
its own row (its FIX material is about the previous wave's cohort and subject
artifact). The honest statement is therefore "first recorded landing, no
in-tree FIX" — the same discipline the predecessor applied in reverse to a
round-2 recovery artifact. A hub FIX note after a READY would still need a
fresh READY to land (K05); from this clone that leg is unverifiable, which is
why the artifact keeping its READY line as an unfilled template (E5) is a
record-keeping gap worth closing (rule 5), not evidence of a FIX.

**F5 — Landed rows, zeroed seats and unallocated landings are three counts.**
25 commits landed (E1/E6), but only 20 are fill20-allocated zeroed seats;
the other 5 are git1's study and four SL-PLAN round-28 rows, and the brief
separately lists git1/git3/git4/git5/git6 seats holding fresh READY rows
awaiting verdicts (E9). Quoting "25 landed" as "25 seats zeroed" overstates
the refill need by 5, and quoting a seat's state without its row and freeze
mixes the wave row with its successor row. The refill arithmetic that
restores open >= 50 runs on seats, not on landings.

**F6 — Counts are freeze-bound, and this refill is fast.** At the
2026-12-12T02:34:33Z probe (E9, B) the 20 allocated seats read OPEN=0; this
row was filed at 02:35:06Z (E10), 400 s after its predecessor's LANDED note
and 33 s after the probe. A freeze at 02:28:10Z would have counted 10
allocated landings and 10 allocated seats not yet zeroed — three different
wave verdicts from freezes seconds apart. Post-wave state quoted without its
freeze clock (and its row, per F5) is not a measurement.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented,
**C** cost (5 = free, template/check only), **M** measurability from records
that exist or that the rule itself requires. Weights: T 0.4, C 0.3, M 0.3.
No rule adds a cap or limit; each is a verification or reporting discipline
this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single-parent chain, subject names seat+row, diff touches the allocated file(s).** This wave passes all three on all 25 commits (E3/E6/E7); a sha failing any leg is a note error, quoted as unverified. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the two clocks labelled and never subtract across them; report the lag range and flag single-clock gaps.** Order agrees 20/20 (F3) but lags run 198-217 s and step at the one 19 s git-only gap (into git8), so offsets are quoted per clock, never merged into one timeline. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and SEEN where the template asks) in every allocation/evidence line** — the missing legs of E5 are why READY->LANDED latency for this row is only a 2275 s filing bound (F2). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Report landed rows, zeroed seats and unallocated landings as three counts, each with its freeze clock.** "25 landed, 20 seats zeroed (probe 2026-12-12T02:34:33Z), 5 unallocated incl. 4 SL-PLAN" (E1/E9/F5) cannot be misread the way a bare landing count can. | 4 | 5 | 4 | 4.40 |
| 5 | **Record first-try vs FIX lineage in the landed artifact, and fill the READY sha** instead of leaving the template placeholder (E5/E8); it is what lets a later clone-only audit state recovery vs first landing without hub access. | 3 | 5 | 4 | 3.90 |
| 6 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 400 s after its LANDED note (E10). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It converts the brief's own warning ("verify squash
equivalence yourself") into a mechanical check on records that already
exist, and this wave shows it passing on all 25 commits (E6) — including
the four SL-PLAN landings a seat-count reading would have missed (F5).

First executable step (rules 1+2, as its own builder row, no code in this
study row): extend the existing wave-verification test family
(`tests/test_wave_verification_sampling_1210.py`, present in-tree this run)
with a wave27 fixture — the 25 subjects/parents/clocks above plus the 20
brief note times — asserting red first that a fixture with a second parent,
a subject naming the wrong row, or a diff outside the allocated file fails
the verifier, and that a wave report merging the two clocks into one offset
column fails; then a wave-report template check (per row: filing, READY,
commit sha, LANDED note clock, freeze) until green. Check: the new test
fails before the template rule and passes after; `python3 -m pytest -q`
green; the table above reproduced from git + brief with no bound left
standing on E5.

## What would refute this study

- A hub export giving this row's SEEN/READY note clocks would replace F2's
  2275 s bound with leg measurements; a READY clock after the commit clock
  (2026-12-12T02:24:49Z) would indict the note ordering itself.
- Any wave commit found with a second parent, a parent outside the chain, or
  a subject naming a different row than its allocation would break E6/F3 and
  demote that seat's LANDED sha to unverified.
- A hub FIX note for t_2612120150313ec2bf after its READY would refute E8's
  "no FIX recorded in-tree" reading as a hub fact (it would stand as a clone
  fact) and, per K05, would have needed a fresh READY to land.
- Note clocks for the 5 unallocated rows surfacing in a different order than
  their commits would refute F3's order claim beyond the allocated 20.
- A second landing of this study's slug from another row would trigger the
  brief's stand-down (done-when 0) for the later writer.

## Sources

Reference date: the study date at the top of this file (2026-12-12).
Thresholds: tool sources within 60 days, method sources within 2 years,
exactly-at-threshold fresh (`tools/study_freshness_check.py`, commit
`1a4a4c6`, 2026-12-10). Fleet records below were read or measured in this
clone this run; B items are this brief's own.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill20 brief for this row: allocation note times for 20 seats, 25-row wave window, OPEN=0 probe, other-open-rows context (5 READY awaiting verdicts, Fill24 count, blocked rows) | 2026-12-12 | row t_26121202350699852f brief | tool (60d) | E1, E4, E9; every note clock (all B) |
| S2 | Subject landed commit, measured in git: subject, parent, clock, +281 single-file diff | 2026-12-12 | `0bbcd8e60352f10f5648ff8f25081bf3942b9e79` | tool (60d) | E3; F2/F4 |
| S3 | Landed predecessor study (the subject artifact): its STUDY note, cohort method, row-id decode precedent, unfilled READY template line | 2026-12-12 | `studies/git27-fill12tail-landing-1212.md`, landed in S2 | method (2y) | E5, E8; F1/F4 comparisons |
| S4 | Wave commit chain measured in git this run: 25 subjects, parents, commit clocks, 2026-12-12T02:24:12Z-02:25:20Z | 2026-12-12 | `dc13aadde8de`..`e89b71a9dc28` (table above) | tool (60d) | E6; F3/F5 |
| S5 | Wave-25 landing study: landed-row vs seat discipline, hub seconds stay brief-tier, gate-leg grading precedent | 2026-12-12 | `studies/git37-wave25-landing-1212.md`, commit `2c669cc` | method (2y) | F5/F6 framing |
| S6 | Lander wave batching study: saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | F2/F3 clock discipline |
| S7 | READY-to-LANDED wait study, seat side: wave-quantized waits, inter-wave scale | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | F2 latency framing |
| S8 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head (`decide`, line 110) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454` | tool (60d) | F4/K05 reading (C) |
| S9 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Sources header |

Recent sources inside thresholds: S1-S9 = 9 dated sources, all 2026-12-09 to
2026-12-12 fleet records (0-3 days from the 2026-12-12 reference date).
Proven/definitional items are flagged below and not counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied to the git clock here (68/24) and kept
  separate from the note clock's span, so the two never share a denominator.
- Order-agreement check (elementary permutation comparison, any age): two
  clocks agree on order iff sorting by each yields the same sequence; tested
  at n=20 allocated rows and claimed only for those (F3).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time;
  used only as a filing leg (E2/E10), never as a latency, following the
  landed predecessor's validated use (S3).

## Row handoff note

- STUDY (FIRST-GO): ASKS audit of git27's wave27 landing (row
  t_2612120150313ec2bf, position 19 of 25 git / 16 of 20 allocated). BEST
  git-verification of the whole 25-commit chain (parents + subjects + diffs +
  blob equality) against the brief's note clocks, extending the landed
  predecessor study. DATA: G chain/clocks/diffs, B note clocks/probe/other
  rows, D offsets/gaps/lags; negatives: subject SEEN/READY clocks and any hub
  FIX round absent in-tree (E5/E8). PLAN: stand-down -> chain verification ->
  both-clocks table -> position/counts profile -> ranked rules -> checker.
  DONE-10/10: this file only, 9 dated sources counted, ranked rules with
  do-first rule 1, first executable step named, stand-down checked.
- Prior work reused, not duplicated: this seat's landed fill12-tail study as
  subject artifact and method control, git37 wave-25 landing study for
  landed-row/seat discipline, lander wave-batching and READY-to-LANDED wait
  studies for clock framing. Gap researched: the git-clock side of the
  2026-12-12T02:27:41Z wave, its one 19 s single-clock gap, and the
  landed-rows vs zeroed-seats split (25 vs 20).

## FILES

studies/git27-wave27-landing-1212.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave27-landing-1212.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git27-wave27-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this row adds only this markdown file and no code)

READY burst/t_26121202350699852f <pushed tip sha>
