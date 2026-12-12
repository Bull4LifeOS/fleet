# SL-GOAL study: git27 wave32 landing audit, 2026-12-12 — position 19 of 25 on the git clock and 16 of 22 allocated on the note clock, squash equivalence verified by the 25-commit parent chain, tighter clock divergence than wave29, and no FIX for this row recorded in-tree

Study date: 2026-12-12
Seat: git27 · This row: t_261212043054f5c433 · Slug: `git27-wave32-landing-1212`
Subject row: t_261212034054ccbf4f (landed as `b9cc0787b66a`, LANDED note 2026-12-12T04:27:29Z, brief-supplied)
Subject artifact: `studies/git27-wave29-landing-1212.md` (this seat's predecessor study, landed in that commit)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git27-wave32-landing-1212.md` auditing this seat's
  prior row t_261212034054ccbf4f in the 2026-12-12T04:26:47Z-04:27:41Z landing
  wave: full note chain that actually exists (filing/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency reduced to what the clocks support,
  first-try or FIX-rounds, brief-404/mirror lag if any, >=5 dated sources,
  ranked conclusion whose first item is do-first. Stand-down first (done-when
  0): the slug landed nowhere in this clone (file absent from the worktree;
  the brief CHECK is red on the absent file, grep exit 2, re-run this run),
  so write it. Freeze clocks stated; no invented numbers.
- BEST: verify the brief's wave in git instead of trusting it: replay the whole
  25-commit chain (subject, single parent, clock, diff) and check the subject
  commit's blob against HEAD, then profile this seat on both clocks — git clock
  (measured here) versus LANDED-note clock (brief) — always labelled, with the
  three unallocated landings kept visible so position 19-of-25 and 16-of-22 are
  never conflated. Extend this seat's own landed predecessor
  (`studies/git27-wave29-landing-1212.md`), which audited the previous wave;
  do not rebuild its cohort table from memory.
- DATA: measured 2026-12-12 in this clone at HEAD `f4ea304727ec` (committer
  2026-12-12T04:53:05Z), first check 2026-12-12T04:56:52Z. G (git): subject
  commit `b9cc0787b66a459de3bd950d8b288e8ac39428f5` at 2026-12-12T04:24:50Z
  (2026-12-11T23:24:50-05:00), parent `b08d92ba955b` (git30), diff +335 over
  the one allocated predecessor file, and the 25-commit parent chain
  2026-12-12T04:24:18Z-04:25:00Z. B (brief): LANDED-note clocks for the 22
  allocated seats, the wave note window 2026-12-12T04:26:47Z-04:27:41Z,
  leader probe 2026-12-12T04:30:34Z (OPEN=0 at each allocated seat), and the
  other-open-rows context. D: offsets, gaps and lags by script from B+G.
  Honest negatives up front: this row's SEEN/BURST/mirror/READY note clocks
  are not in this clone (`.gitignore` excludes `.superleader/`), so
  READY->LANDED latency is a filing bound, never a point value, a hub FIX
  round for this row if one existed is likewise not in-tree, and mirror lag
  is therefore unmeasurable here — the claim below is "no FIX and no
  brief-404 recorded in-tree", nothing stronger.
- PLAN: (1) stand-down check on the slug; (2) verify the subject commit and
  every cohort sha live in git (subject names seat+row, single-parent chain,
  commit clocks, diff scope, blob equality with HEAD); (3) compute both
  clocks' order, spans, gaps and lags by script, labelled D, with per-row
  provenance, keeping the 3 unallocated commits in the git order; (4) state
  first-try vs recovery and brief-404/mirror from the artifact and history
  that exist, and separate landed rows from zeroed seats and from separate
  READY/blocked rows on the same seats; (5) rank rules scored on stated
  criteria, first = do first; (6) checker sub-agent re-runs the brief CHECK,
  the freshness tool and the full suite, then hold each done-when line
  against this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave32-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every clock its chain
  actually has, the LANDED sha (full, git-verified) and both freeze/probe
  clocks with B/G/C/D provenance per line; >=5 dated in-threshold sources
  under `## Sources`; ranked conclusions with a named do-first; `git status`
  shows only this studies file added (the harness `opencode.json` edit in
  this worktree is excluded, never committed); full suite green as reported
  by the checker, with its last line carried on the RESULT line.

## Question

The burst_lander landed 25 rows on 2026-12-12 (done_at 04:26:47Z-04:27:41Z,
brief), zeroing the twenty-two allocated seats below (leader probe
2026-12-12T04:30:34Z: OPEN=0 each), and this fill22 row refills the git27
seat. This seat's landed row in that wave was t_261212034054ccbf4f, whose
artifact is the predecessor study `studies/git27-wave29-landing-1212.md`.
What is that row's chain, where does it sit in the 25, what does
READY->LANDED latency reduce to with the clocks that actually exist, was it
first-try, did it hit a brief-404/mirror lag, and is the LANDED sha
squash-equivalent to what is in git? Out of scope: the other seats' full
journeys (their own fill22 studies) and hub state after the brief's freeze,
cited as brief context only.

Definitions (provenance per line): **B** = fill22 brief for this row
(t_261212043054f5c433); **G** = measured in git in this clone this run;
**C** = code/file read in this clone this run; **D** = derived by script this
run from B+G clocks.

Freezes, stated once: brief wave window (note clock) 2026-12-12T04:26:47Z-
2026-12-12T04:27:41Z; leader probe 2026-12-12T04:30:34Z (B); this replay at
HEAD `f4ea304727ec` (committer 2026-12-12T04:53:05Z, first check
2026-12-12T04:56:52Z, G). The brief carries no clock for its HELP-blocked
count or its 11-READY-awaiting-verdicts count, so both are cited as B at the
probe freeze and never re-measured here.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Wave: 25 rows landed (brief intent: "landed 25 git rows", note-clock window 04:26:47Z-04:27:41Z, span 54 s over the 22 allocated notes, D); 22 of them are this brief's allocated zeroed seats, the other 3 commits are git8's SL-PLAN row t_261212035314ef4d4a (`f3920975ff9d`, git pos 11), git2's row t_2612120351486f3969 (`cf2d564018d6`, git pos 13) and git9's SL-PLAN row t_261212035314a0cd39 (`ab61862c2769`, git pos 14), none allocated by this brief | fill22 brief intent + E6 | 2026-12-12T04:26:47Z-04:27:41Z | B + D | landed rows (25) and zeroed seats (22) are different counts; both are frozen at the probe in E9 |
| E2 | Subject row filed (row-id time decode `t_YYMMDDHHMMSS`, pattern validated in the landed predecessor at `studies/git27-wave29-landing-1212.md:301-303`); neighbours git26 03:40:52Z / git28 03:40:55Z by the same decode | t_261212034054ccbf4f | 2026-12-12T03:40:54Z | G + D | chain leg 0: filing |
| E3 | Subject landed commit: subject names seat git27 and this row (`SL-GOAL study git27-wave29-landing-1212 [fill24b]`); single parent is git30's cohort commit; diff adds only the predecessor study (+335, one file) | `b9cc0787b66a459de3bd950d8b288e8ac39428f5`, parent `b08d92ba955bb50ad68c370f49a9fa5a3d065618` | 2026-12-12T04:24:50Z (2026-12-11T23:24:50-05:00) | G | the landed commit is this row's squash; filing->commit = 2636 s (D) |
| E4 | LANDED note for this row in the fill22 allocation ("t_261212034054ccbf4f done 04:27:29Z") | git27 allocation | 2026-12-12T04:27:29Z | B | chain end: commit->LANDED-note lag = 159 s (D from E3); filing->LANDED = 2795 s (D) |
| E5 | SEEN / BURST / mirror / READY note clocks for this row, and any brief-404 record for it: absent from this clone (tracked-text grep for the row id hits only its own artifact, `studies/git27-wave29-landing-1212.md:4,76,100,277,335`, plus the commit subject in git objects; the artifact's READY line keeps the unfilled template `READY burst/t_261212034054ccbf4f <pushed tip sha>`, line 335; no `burst/t_261212034054ccbf4f` branch ref exists in this clone; `.gitignore:8` excludes `.superleader/`); this fill22 brief, by contrast, was mirror-readable to this seat this run | t_261212034054ccbf4f | — | G + C (negative) | READY->LANDED latency and any mirror lag are unmeasurable here; only the filing legs in E3/E4 exist, and no brief-404 for this row is recorded in-tree. No clock is invented to fill either gap |
| E6 | Squash equivalence, whole wave: the 25 commits in the git window form one linear single-parent chain (each parent exactly the previous commit in git order; first commit `eef03fdcb580`'s parent is the pre-wave `3adb38101f92` at 2026-12-12T04:14:26Z, the git15 FIX commit the brief cites as fleet main `3adb381` — evidence B, clock G; last commit is git23's `8cf267b4dfc5` at 04:25:00Z); every subject names its seat and row id | 25 commits, 2026-12-12T04:24:18Z-04:25:00Z (git clock, span 42 s, D) | 2026-12-12 | G + D | the lander's wave is the commit chain on main, in order — verified, not assumed (F3) |
| E7 | Landed artifact unchanged since landing: blob of `studies/git27-wave29-landing-1212.md` at `b9cc0787b66a` equals its blob at HEAD `f4ea304727ec` (`8d59b2c00762...` both), and `git log --all -- <path>` shows exactly that one commit | predecessor study file | read 2026-12-12 | G | what landed is what the fleet now runs; no post-landing edit, and exactly one landing commit ever touched the file (E8) |
| E8 | First-try reading: the artifact contains no scope note of a FIX on its own row (its FIX hits concern earlier waves' subject rows and that cohort, e.g. `studies/git27-wave29-landing-1212.md:98,178-189`); E7 shows a single commit landed it whole | t_261212034054ccbf4f + predecessor study | 2026-12-12 | C + G | first recorded landing of this row, no FIX recorded in-tree — a hub-only FIX round, if any, cannot be excluded from this clone (F4) |
| E9 | Freezes/probe and other open rows, brief-stated at its freeze: leader probe OPEN=0 at each of the 22 allocated seats; 11 READY rows still await verdicts (seats not enumerated in the brief); HELP-blocked 7 still blocked (brief parenthetical names git13/git21/git28/git29 seats "where applicable" — their blocked rows are separate from their landed wave rows here); git15 row: WORKFLOW-PATCH proof landed and FIX closed (fleet main `3adb381`, E6) with orchestrator resume pending engine — evidence only; git27 is not named among the blocked seats in the brief | fill22 brief, other-open-rows section | probe 2026-12-12T04:30:34Z (185 s after this row's LANDED note, 173 s after the window end, D) | B + D (3adb381 clock G) | every count is only true at its freeze; a seat is not a row — the same seat can hold a landed wave row and a separate READY/blocked row |
| E10 | This seat's refill: this fill22 row filed after the probe | row id t_261212043054f5c433 | 2026-12-12T04:30:54Z (D decode), 20 s after the probe, 205 s after this row's LANDED note (D) | G + D | the zeroed seat was refilled 205 s after landing — filing time only, no latency claim |

## Cohort position table (25 LANDED commits; git clock G this run, LANDED-note clock B where the brief allocates it, offsets/gaps/lags D)

| Pos. | Seat | Row (short) | Commit (git, UTC) | Git off (s) | LANDED note (UTC) | Note off (s) | Lag (s) |
|---:|---|---|---|---:|---|---:|---:|
| 1 | git32 | ...a4668c | 04:24:18 | 0 | 04:26:47 | 0 | 149 |
| 2 | git28 | ...1d629f | 04:24:20 | 2 | 04:26:49 | 2 | 149 |
| 3 | git45 | ...b09eeb | 04:24:23 | 5 | 04:26:52 | 5 | 149 |
| 4 | git38 | ...382733 | 04:24:25 | 7 | 04:26:54 | 7 | 149 |
| 5 | git31 | ...e26cd6 | 04:24:27 | 9 | 04:26:57 | 10 | 150 |
| 6 | git39 | ...b27b45 | 04:24:28 | 10 | 04:26:59 | 12 | 151 |
| 7 | git13 | ...4554d2 | 04:24:30 | 12 | 04:27:01 | 14 | 151 |
| 8 | git43 | ...dec1d1 | 04:24:31 | 13 | 04:27:03 | 16 | 152 |
| 9 | git49 | ...ccb77c | 04:24:33 | 15 | 04:27:07 | 20 | 154 |
| 10 | git50 | ...1072d9 | 04:24:35 | 17 | 04:27:09 | 22 | 154 |
| 11 | git8 (SL-PLAN, not allocated) | ...ef4d4a | 04:24:37 | 19 | — (not allocated) | — | — |
| 12 | git44 | ...56b585 | 04:24:38 | 20 | 04:27:14 | 27 | 156 |
| 13 | git2 (not allocated) | ...6f3969 | 04:24:40 | 22 | — (not allocated) | — | — |
| 14 | git9 (SL-PLAN, not allocated) | ...a0cd39 | 04:24:41 | 23 | — (not allocated) | — | — |
| 15 | git26 | ...99e613 | 04:24:43 | 25 | 04:27:20 | 33 | 157 |
| 16 | git11 | ...20a405 | 04:24:45 | 27 | 04:27:22 | 35 | 157 |
| 17 | git40 | ...62ee7d | 04:24:46 | 28 | 04:27:25 | 38 | 159 |
| 18 | git30 | ...00a6ce | 04:24:48 | 30 | 04:27:27 | 40 | 159 |
| 19 | **git27 (this seat)** | **...ccbf4f** | **04:24:50** | **32** | **04:27:29** | **42** | **159** |
| 20 | git46 | ...18712e | 04:24:52 | 34 | 04:27:31 | 44 | 159 |
| 21 | git25 | ...ff8ec3 | 04:24:53 | 35 | 04:27:33 | 46 | 160 |
| 22 | git35 | ...6bbef7 | 04:24:55 | 37 | 04:27:35 | 48 | 160 |
| 23 | git29 | ...d89d48 | 04:24:56 | 38 | 04:27:37 | 50 | 161 |
| 24 | git12 | ...4d1f68 | 04:24:58 | 40 | 04:27:39 | 52 | 161 |
| 25 | git23 | ...e95c76 | 04:25:00 | 42 | 04:27:41 | 54 | 161 |

All 25 shas/messages/parents verified this run (E6); row shorts from commit
subjects (G). Summary (D): git-clock span 42 s over 25 commits (allocated 22:
also 42 s, first and last allocated are the chain ends; mean gap 42/24 =
1.75 s; every git gap 1-3 s, none >= 4 s); brief note-clock span 54 s over
the 22 allocated notes (mean gap 54/21 = 2.57 s; allocated note gaps 2-6 s,
the 5 s and 6 s gaps being exactly where unallocated commits sit between
allocated ones — into git44 across git8, into git26 across git2+git9);
allocated lags (n=22) min 149 s, max 161 s, mean 155.3 s; note order and git
order agree on all 22 allocated rows (22/22).

## Findings

**F1 — This seat lands late-mid wave, and its position depends on the count:
19 of 25 (git) / 16 of 22 allocated (note); offsets 32 s (git) / 42 s
(note) (D).** The three unallocated commits all sit before this row, so the
git position (19) and the allocated-note position (16) differ by exactly
those three. Neighbours are unremarkable on both clocks (git30 -> git27:
2 s git / 2 s note; git27 -> git46: 2 s git / 2 s note). Position is a
lander-side ordering fact, never a seat-side latency — the predecessor
wave's subject made the same point from position 16 of 25.

**F2 — READY->LANDED latency reduces to a bound, and the bound is the filing leg.**
The chain in-tree is filing 03:40:54Z (E2) -> commit 04:24:50Z (E3, G) ->
LANDED note 04:27:29Z (E4, B): 2636 s and 2795 s (D). SEEN/READY clocks are
absent (E5), so no leg decomposition exists for this row and any "READY wait"
quoted for it would be invented. What the two clocks do give exactly is the
commit->note lag — 159 s here, in a tight 149-161 s allocated range (D) — a
lander/hub-side quantity, not a seat wait; the two clocks are kept separate
and never subtracted across (F3). The filing leg here (2795 s to the note)
is shorter than the predecessor wave's for this seat (3263 s, predecessor
study E4/F2): with READY clocks missing on both waves, that comparison is
filing-to-landing only and says nothing about where inside either leg the
wait sat.

**F3 — Squash equivalence verified; this wave's clocks are tighter than wave29's, but the unallocated three still split the counts.**
Each of the 25 commits has exactly one parent, each parent the previous
commit in git order, the head's parent predates the wave (and is itself
the brief-cited git15 FIX commit `3adb381`, E6), and each subject names seat
and row (E6, G+D), so a LANDED sha from a lander note for this wave
identifies the mainline commit. Note order equals git order for the 22
allocated rows (22/22, D). Unlike wave29 — whose allocated git span (98 s)
exceeded its note span (66 s) by 32 s with five 6-12 s git gaps — wave32's
git gaps never exceed 3 s and its allocated git span (42 s) is *shorter*
than its note span (54 s) by 12 s, with lags stepping monotonically
149 s -> 161 s down the chain as the slower note clock (mean 2.57 s per
allocated landing) drifts from the git clock (mean 1.75 s per commit).
Offsets therefore diverge by up to 12 s at the tail (git23: 42 s git /
54 s note) and by 10 s at this row — narrower than wave29's 32 s cohort
maximum, but the same lesson with the sign flipped: positions and
orderings survive across clocks, offsets and gaps do not, unless both
clocks are quoted. The 5 s / 6 s note gaps into git44/git26 are not pauses
at all: they are the unallocated commits (git8; git2+git9) occupying note
slots the brief does not allocate (F5).

**F4 — First recorded landing for this row; no FIX and no brief-404 recorded in-tree for it.**
E7/E8: exactly one commit in `--all` history ever touched the artifact, it
landed the file whole (+335), and the artifact carries no FIX scope note
for its own row (its FIX material is about earlier waves). The honest
statement is therefore "first recorded landing, no in-tree FIX" — the same
discipline the predecessor applied to its own subject. Likewise nothing
in-tree records a brief-404 or a mirror lag for this row, and its artifact
landing whole is positive evidence it was read at some point; but the
SEEN/mirror legs are hub-side (E5), so mirror lag is unmeasurable from this
clone, not zero. A hub FIX note after a READY would still need a fresh
READY to land (K05); from this clone that leg is unverifiable, which is
why the artifact keeping its READY line as an unfilled template (E5)
remains a record-keeping gap worth closing (rule 5), not evidence of a
FIX. The gap has now recurred on three consecutive git27 artifacts
(wave27's line 308 as cited by the predecessor, wave29's line 335), so it
reads as a seat template habit, not a one-off slip.

**F5 — Landed rows, zeroed seats and unallocated landings are three counts.**
25 commits landed (E1/E6), but only 22 are fill22-allocated zeroed seats;
the other 3 are git8/git9 SL-PLAN rows and a git2 row (E1) — and the brief
separately lists 11 READY rows awaiting verdicts plus HELP-blocked rows
(E9), whose seats can coincide with landed wave seats (git13/git28/git29
are named in both lists' contexts). Quoting "25 landed" as "25 seats
zeroed" overstates the refill need by 3 this wave (by 1 in wave29), and
quoting a seat's state without its row and freeze mixes the wave row with
its successor rows. The refill arithmetic that restores open >= 50 runs on
seats, not on landings.

**F6 — Counts are freeze-bound, and this refill is fast.** At the
2026-12-12T04:30:34Z probe (E9, B) the 22 allocated seats read OPEN=0; this
row was filed at 04:30:54Z (E10), 205 s after its predecessor's LANDED note
and 20 s after the probe. A freeze at the subject's own note time
04:27:29Z would have counted 16 of the 22 allocated notes done and 6
allocated seats not yet zeroed; a freeze at the git-wave end 04:25:00Z
would have counted all 25 commits landed and zero notes done. Three
different wave verdicts from freezes minutes apart. Post-wave state quoted
without its freeze clock (and its row, per F5) is not a measurement. For
calibration only, the pre-wave parent `3adb381` (E6/E9, git clock
04:14:26Z) sits before the wave: the brief's "FIX closed (fleet main
3adb381), orchestrator resume pending engine" is a B-tier statement at the
probe freeze, and this study cites it as evidence only, without
re-measuring the engine resume here.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented,
**C** cost (5 = free, template/check only), **M** measurability from records
that exist or that the rule itself requires. Weights: T 0.4, C 0.3, M 0.3.
No rule adds a cap or limit; each is a verification or reporting discipline
this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single-parent chain, subject names seat+row, diff touches the allocated file(s).** This wave passes all three on all 25 commits (E3/E6/E7); a sha failing any leg is a note error, quoted as unverified. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the two clocks labelled and never subtract across them; report the lag range and flag single-clock gaps.** Order agrees 22/22 (F3) but lags run 149-161 s and offsets diverge by up to 12 s (10 s at this row); this wave the git clock is the *tighter* one and the 5-6 s note gaps are unallocated slots, not pauses — offsets are quoted per clock, never merged into one timeline. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and SEEN where the template asks) in every allocation/evidence line** — the missing legs of E5 are why READY->LANDED latency for this row is only a 2795 s filing bound (F2). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Report landed rows, zeroed seats and unallocated landings as three counts, each with its freeze clock.** "25 landed, 22 seats zeroed (probe 2026-12-12T04:30:34Z), 3 unallocated (git8/git2/git9)" (E1/E9/F5) cannot be misread the way a bare landing count can. | 4 | 5 | 4 | 4.40 |
| 5 | **Record first-try vs FIX lineage in the landed artifact, and fill the READY sha** instead of leaving the template placeholder (E5/E8); it has now recurred on three consecutive git27 artifacts, and it is what lets a later clone-only audit state recovery vs first landing without hub access. | 3 | 5 | 4 | 3.90 |
| 6 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 205 s after its LANDED note, 20 s after the probe (E10). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It converts the brief's own warning ("verify squash
equivalence yourself") into a mechanical check on records that already
exist, and this wave shows it passing on all 25 commits (E6) — including
the three unallocated landings a seat-count reading would have missed (F5).

First executable step (rules 1+2, as its own builder row, no code in this
study row): extend the existing wave-verification test family
(`tests/test_wave_verification_sampling_1210.py`, present in-tree this run)
with a wave32 fixture — the 25 subjects/parents/clocks above plus the 22
brief note times — asserting red first that a fixture with a second parent,
a subject naming the wrong row, or a diff outside the allocated file fails
the verifier, and that a wave report merging the two clocks into one offset
column, or quoting "25 landed" as "25 seats zeroed", fails; then a
wave-report template check (per row: filing, READY, commit sha, LANDED
note clock, freeze) until green. Check: the new test fails before the
template rule and passes after; `python3 -m pytest -q` green; the table
above reproduced from git + brief with no bound left standing on E5.

## What would refute this study

- A hub export giving this row's SEEN/READY note clocks would replace F2's
  2795 s bound with leg measurements; a READY clock after the commit clock
  (2026-12-12T04:24:50Z) would indict the note ordering itself.
- Any wave commit found with a second parent, a parent outside the chain, or
  a subject naming a different row than its allocation would break E6/F3 and
  demote that seat's LANDED sha to unverified.
- A hub FIX note for t_261212034054ccbf4f after its READY would refute E8's
  "no FIX recorded in-tree" reading as a hub fact (it would stand as a clone
  fact) and, per K05, would have needed a fresh READY to land.
- Hub note clocks for the three unallocated rows (git8/git2/git9) surfacing
  out of git order would refute F3's order claim beyond the allocated 22;
  note clocks landing exactly in the 5 s / 6 s gaps would confirm F3's
  unallocated-slot reading.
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
| S1 | Fill22 brief for this row: allocation note times for 22 seats, 25-row wave window, OPEN=0 probe, other-open-rows context (11 READY awaiting verdicts, git15 FIX evidence, HELP-blocked rows) | 2026-12-12 | row t_261212043054f5c433 brief | tool (60d) | E1, E4, E9; every note clock (all B) |
| S2 | Subject landed commit, measured in git: subject, parent, clock, +335 single-file diff | 2026-12-12 | `b9cc0787b66a459de3bd950d8b288e8ac39428f5` | tool (60d) | E3; F2/F4 |
| S3 | Landed predecessor study (the subject artifact): its STUDY note, cohort method, row-id decode precedent, unfilled READY template line | 2026-12-12 | `studies/git27-wave29-landing-1212.md`, landed in S2 | method (2y) | E2, E5, E8; F1/F4 comparisons |
| S4 | Wave commit chain measured in git this run: 25 subjects, parents, commit clocks, 2026-12-12T04:24:18Z-04:25:00Z | 2026-12-12 | `eef03fdcb580`..`8cf267b4dfc5` (table above) | tool (60d) | E6; F3/F5 |
| S5 | Wave-25 landing study: landed-row vs seat discipline, hub seconds stay brief-tier, gate-leg grading precedent | 2026-12-12 | `studies/git37-wave25-landing-1212.md` | method (2y) | F5/F6 framing |
| S6 | Lander wave batching study: saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | F2/F3 clock discipline |
| S7 | READY-to-LANDED wait study, seat side: wave-quantized waits, inter-wave scale | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | F2 latency framing |
| S8 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head (`decide`, line 110) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454` | tool (60d) | F4/K05 reading (C) |
| S9 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Sources header |
| S10 | Pre-wave parent / supervisor FIX commit cited as evidence only for the git15 row (brief E9 context): subject names the sweep and its row, clock 2026-12-12T04:14:26Z, parent of the wave head | 2026-12-12 | `3adb38101f925b8d5d70d241877b344a4ad45d96` | tool (60d) | E6/E9; F6 calibration |

Recent sources inside thresholds: S1-S10 = 10 dated sources, all 2026-12-09 to
2026-12-12 fleet records (0-3 days from the 2026-12-12 reference date).
Proven/definitional items are flagged below and not counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied here to the git clock (42/24) and to
  the allocated note clock (54/21) separately, so the two never share a
  denominator.
- Order-agreement check (elementary permutation comparison, any age): two
  clocks agree on order iff sorting by each yields the same sequence; tested
  at n=22 allocated rows and claimed only for those (F3).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time;
  used only as a filing leg (E2/E10), never as a latency, following the
  landed predecessor's validated use (S3).

## Row handoff note

- STUDY (FIRST-GO): ASKS audit of git27's wave32 landing (row
  t_261212034054ccbf4f, position 19 of 25 git / 16 of 22 allocated). BEST
  git-verification of the whole 25-commit chain (parents + subjects + diffs +
  blob equality) against the brief's note clocks, extending the landed
  predecessor study. DATA: G chain/clocks/diffs, B note clocks/probe/other
  rows, D offsets/gaps/lags; negatives: subject SEEN/READY clocks, mirror
  lag and any hub FIX round absent in-tree (E5/E8). PLAN: stand-down ->
  chain verification -> both-clocks table -> position/counts profile ->
  ranked rules -> checker. DONE-10/10: this file only, 10 dated sources
  counted, ranked rules with do-first rule 1, first executable step named,
  stand-down checked.
- Prior work reused, not duplicated: this seat's landed wave29 study as
  subject artifact and method control (including its F3 clock-divergence
  warning, which wave32 narrows to 12 s with the sign flipped), git37
  wave-25 landing study for landed-row/seat discipline, lander wave-batching
  and READY-to-LANDED wait studies for clock framing. Gap researched: the
  git-clock side of the 2026-12-12T04:26:47Z wave, its 149-161 s lag band,
  and the landed-rows vs zeroed-seats split (25 vs 22, with 3 unallocated
  landings named).

## FILES

studies/git27-wave32-landing-1212.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave32-landing-1212.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git27-wave32-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this row adds only this markdown file and no code)

READY burst/t_261212043054f5c433 <pushed tip sha>
