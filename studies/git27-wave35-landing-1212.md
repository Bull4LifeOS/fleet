# SL-GOAL study: git27 wave35 landing audit, 2026-12-12 — position 18 of 25 on the git clock and 16 of 23 allocated on the note clock, squash equivalence verified by the 25-commit parent chain, clock divergence wider than wave32 (57 s at the tail, lag shrinking 245 s -> 188 s), and no FIX for this row recorded in-tree

Study date: 2026-12-12
Seat: git27 · This row: t_2612120549306893b9 · Slug: `git27-wave35-landing-1212`
Subject row: t_261212043054f5c433 (landed as `55a39e84d167`, LANDED note 2026-12-12T05:44:10Z, brief-supplied)
Subject artifact: `studies/git27-wave32-landing-1212.md` (this seat's predecessor study, landed in that commit)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git27-wave35-landing-1212.md` auditing this seat's
  prior row t_261212043054f5c433 in the 2026-12-12T05:43:28Z-05:44:26Z landing
  wave: full note chain that actually exists (filing/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency reduced to what the clocks support,
  first-try or FIX-rounds, brief-404/mirror lag if any, >=5 dated sources,
  ranked conclusion whose first item is do-first. Stand-down first (done-when
  0): the slug landed nowhere in this clone (no file, `grep -cE` on it exits 2
  on the absent file, and no commit in `--all` names wave35 for this seat),
  so write it. Freeze clocks stated; no invented numbers.
- BEST: verify the brief's wave in git instead of trusting it: replay the whole
  25-commit chain (subject, single parent, clock, diff) and check the subject
  commit's blob against HEAD, then profile this seat on both clocks — git clock
  (measured here) versus LANDED-note clock (brief) — always labelled, with the
  two unallocated landings kept visible so position 18-of-25 and 16-of-23 are
  never conflated. Extend this seat's own landed predecessor
  (`studies/git27-wave32-landing-1212.md`, the subject artifact itself), which
  audited the previous wave; do not rebuild its cohort table from memory.
- DATA: measured 2026-12-12 in this clone at HEAD `7b37e40f2c6d` (committer
  2026-12-12T05:52:54Z), first git checks from 2026-12-12T05:56:34Z. G (git):
  subject commit `55a39e84d167eb997b5e76268c86a8396821c3d4` at
  2026-12-12T05:40:34Z (2026-12-12T00:40:34-05:00), parent `e84fd845ea5f`
  (git17), diff +355 over the one allocated predecessor file, and the
  25-commit parent chain 2026-12-12T05:39:23Z-05:41:18Z. B (brief): LANDED-note
  clocks for the 23 allocated seats, the wave note window
  2026-12-12T05:43:28Z-05:44:26Z, leader probe 2026-12-12T05:48:55Z (OPEN=0 at
  each allocated seat), and the other-open-rows context. D: offsets, gaps and
  lags by script from B+G. Honest negatives up front: this row's
  SEEN/BURST/mirror/READY note clocks are not in this clone (`.gitignore`
  excludes `.superleader/`), so READY->LANDED latency is a filing bound, never
  a point value, a hub FIX round for this row if one existed is likewise not
  in-tree, and mirror lag is therefore unmeasurable here — the claim below is
  "no FIX and no brief-404 recorded in-tree", nothing stronger. This fill23
  brief itself was mirror-readable to this seat this run.
- PLAN: (1) stand-down check on the slug; (2) verify the subject commit and
  every cohort sha live in git (subject names seat+row, single-parent chain,
  commit clocks, diff scope, blob equality with HEAD); (3) compute both
  clocks' order, spans, gaps and lags by script, labelled D, with per-row
  provenance, keeping the 2 unallocated commits in the git order; (4) state
  first-try vs recovery and brief-404/mirror from the artifact and history
  that exist, and separate landed rows from zeroed seats and from separate
  READY/blocked rows on the same seats; (5) rank rules scored on stated
  criteria, first = do first; (6) checker sub-agent re-runs the brief CHECK,
  the freshness tool and the full suite, then hold each done-when line
  against this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave35-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every clock its chain
  actually has, the LANDED sha (full, git-verified) and both freeze/probe
  clocks with B/G/C/D provenance per line; >=5 dated in-threshold sources
  under `## Sources`; ranked conclusions with a named do-first; `git status`
  shows only this studies file added (the harness `opencode.json` edit in
  this worktree is excluded, never committed); full suite green as reported
  by the checker, with its last line carried on the RESULT line.

Note on the door check named in the kit: `tools/test_study_door.py` does not
exist on this base (only `tools/study_freshness_check.py` is present in
`tools/` here), so this embedded note is the FIRST-GO record and the door is
not claimed to pass — the same honest-negative precedent as the shipped
wave32/wave33 studies for this seat family.

## Question

The burst_lander landed 25 git rows on 2026-12-12 (done_at 05:43:28Z-05:44:26Z,
brief), zeroing the twenty-three seats below (leader probe 2026-12-12T05:48:55Z:
OPEN=0 each), and this fill23 row refills the git27 seat. This seat's landed
row in that wave was t_261212043054f5c433, whose artifact is the predecessor
study `studies/git27-wave32-landing-1212.md`. What is that row's chain, where
does it sit in the 25, what does READY->LANDED latency reduce to with the
clocks that actually exist, was it first-try, did it hit a brief-404/mirror
lag, and is the LANDED sha squash-equivalent to what is in git? Out of scope:
the other seats' full journeys (their own fill23 studies) and hub state after
the brief's freeze, cited as brief context only.

Definitions (provenance per line): **B** = fill23 brief for this row
(t_2612120549306893b9); **G** = measured in git in this clone this run;
**C** = code/file read in this clone this run; **D** = derived by script this
run from B+G clocks.

Freezes, stated once: brief wave window (note clock) 2026-12-12T05:43:28Z-
2026-12-12T05:44:26Z; leader probe 2026-12-12T05:48:55Z (B); this replay at
HEAD `7b37e40f2c6d` (committer 2026-12-12T05:52:54Z, G). The brief carries no
clock for its HELP-blocked count or its ~10-READY-awaiting-verdicts count, so
both are cited as B at the probe freeze and never re-measured here.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Wave: 25 rows landed (brief intent: "landed 25 git rows", note-clock window 05:43:28Z-05:44:26Z, span 58 s over the 23 allocated notes, D); 23 of them are this brief's allocated zeroed seats, the other 2 commits are git4's row t_261212044800e900ee (`1ef064a27f6a`, git pos 6) and git9's SL-PLAN row t_261212045310f90bc4 (`5cdc6a264657`, git pos 11), neither allocated by this brief | fill23 brief intent + E6 | 2026-12-12T05:43:28Z-05:44:26Z | B + D | landed rows (25) and zeroed seats (23) are different counts; both are frozen at the probe in E9 |
| E2 | Subject row filed (row-id time decode `t_YYMMDDHHMMSS`, pattern validated in the landed predecessor at `studies/git27-wave32-landing-1212.md:319-321`); neighbours git26 04:30:52Z / git28 04:30:55Z by the same decode | t_261212043054f5c433 | 2026-12-12T04:30:54Z | G + D | chain leg 0: filing |
| E3 | Subject landed commit: subject names seat git27 and this row (`SL-GOAL study git27-wave32-landing-1212 [fill22]`); single parent is git17's cohort commit; diff adds only the predecessor study (+355, one file) | `55a39e84d167eb997b5e76268c86a8396821c3d4`, parent `e84fd845ea5fc5630d6302c82c1e9a9c36442326` | 2026-12-12T05:40:34Z (2026-12-12T00:40:34-05:00) | G | the landed commit is this row's squash; filing->commit = 4180 s (D) |
| E4 | LANDED note for this row in the fill23 allocation ("t_261212043054f5c433 done 05:44:10Z") | git27 allocation | 2026-12-12T05:44:10Z | B | chain end: commit->LANDED-note lag = 216 s (D from E3); filing->LANDED = 4396 s (D) |
| E5 | SEEN / BURST / mirror / READY note clocks for this row, and any brief-404 record for it: absent from this clone (tracked-text grep for the row id hits only its own artifact, `studies/git27-wave32-landing-1212.md:4,79,103,295,355`, plus the commit subject in git objects; the artifact's READY line keeps the unfilled template `READY burst/t_261212043054f5c433 <pushed tip sha>`, line 355; no `burst/t_261212043054f5c433` branch ref exists in this clone; `.gitignore:8` excludes `.superleader/`); this fill23 brief, by contrast, was mirror-readable to this seat this run | t_261212043054f5c433 | — | G + C (negative) | READY->LANDED latency and any mirror lag are unmeasurable here; only the filing legs in E3/E4 exist, and no brief-404 for this row is recorded in-tree. No clock is invented to fill either gap |
| E6 | Squash equivalence, whole wave: the 25 commits in the git window form one linear single-parent chain (each parent exactly the previous commit in git order; first commit `627154fdc740`'s parent is the pre-wave `2ca394da9218` at 2026-12-12T05:28:00Z, a KIT-REACH-BURST commit; last commit is git28's `e52887505a18` at 05:41:18Z); every subject names its seat and row id | 25 commits, 2026-12-12T05:39:23Z-05:41:18Z (git clock, span 115 s, D) | 2026-12-12 | G + D | the lander's wave is the commit chain on main, in order — verified, not assumed (F3) |
| E7 | Landed artifact unchanged since landing: blob of `studies/git27-wave32-landing-1212.md` at `55a39e84d167` equals its blob at HEAD `7b37e40f2c6d` (`31e369de9d95...` both), and `git log --all -- <path>` shows exactly that one commit | predecessor study file | read 2026-12-12 | G | what landed is what the fleet now runs; no post-landing edit, and exactly one landing commit ever touched the file (E8) |
| E8 | First-try reading: the artifact contains no scope note of a FIX on its own row (its FIX hits concern the earlier wave32 subject row and that cohort, e.g. `studies/git27-wave32-landing-1212.md:101,189-204`); E7 shows a single commit landed it whole | t_261212043054f5c433 + predecessor study | 2026-12-12 | C + G | first recorded landing of this row, no FIX recorded in-tree — a hub-only FIX round, if any, cannot be excluded from this clone (F4) |
| E9 | Freezes/probe and other open rows, brief-stated at its freeze: leader probe OPEN=0 at each of the 23 allocated seats; ~10 READY rows still await verdicts (seats not enumerated in the brief); HELP-blocked 7 still blocked (brief parenthetical names git13/git21/git28/git29 seats "where applicable" — their blocked rows are separate from their landed wave rows here); git15 row todo re-offered, FIX closed (fleet main `3adb381`), orchestrator resume pending engine — evidence only; git27 is not named among the blocked seats in the brief | fill23 brief, other-open-rows section | probe 2026-12-12T05:48:55Z (285 s after this row's LANDED note, 269 s after the window end, D) | B + D | every count is only true at its freeze; a seat is not a row — the same seat can hold a landed wave row and a separate READY/blocked row |
| E10 | This seat's refill: this fill23 row filed after the probe | row id t_2612120549306893b9 | 2026-12-12T05:49:30Z (D decode), 35 s after the probe, 320 s after this row's LANDED note (D) | G + D | the zeroed seat was refilled 320 s after landing — filing time only, no latency claim |

## Cohort position table (25 LANDED commits; git clock G this run, LANDED-note clock B where the brief allocates it, offsets/gaps/lags D)

| Pos. | Seat | Row (short) | Commit (git, UTC) | Git off (s) | LANDED note (UTC) | Note off (s) | Lag (s) |
|---:|---|---|---|---:|---|---:|---:|
| 1 | git34 | ...7750a6 | 05:39:23 | 0 | 05:43:28 | 0 | 245 |
| 2 | git18 | ...354b2a | 05:39:27 | 4 | 05:43:32 | 4 | 245 |
| 3 | git32 | ...c6fab2 | 05:39:36 | 13 | 05:43:34 | 6 | 238 |
| 4 | git13 | ...170d4e | 05:39:39 | 16 | 05:43:36 | 8 | 237 |
| 5 | git20 | ...da1097 | 05:39:42 | 19 | 05:43:39 | 11 | 237 |
| 6 | git4 (not allocated) | ...e900ee | 05:39:45 | 22 | — | — | — |
| 7 | git35 | ...c9fd64 | 05:39:49 | 26 | 05:43:43 | 15 | 234 |
| 8 | git39 | ...b24334 | 05:39:51 | 28 | 05:43:46 | 18 | 235 |
| 9 | git26 | ...19550d | 05:39:54 | 31 | 05:43:48 | 20 | 234 |
| 10 | git24 | ...df29ee | 05:39:58 | 35 | 05:43:51 | 23 | 233 |
| 11 | git9 SL-PLAN (not allocated) | ...f90bc4 | 05:40:02 | 39 | — | — | — |
| 12 | git19 | ...d98f3e | 05:40:06 | 43 | 05:43:56 | 28 | 230 |
| 13 | git31 | ...4ddc95 | 05:40:09 | 46 | 05:43:58 | 30 | 229 |
| 14 | git12 | ...716596 | 05:40:13 | 50 | 05:44:00 | 32 | 227 |
| 15 | git40 | ...b7c98f | 05:40:18 | 55 | 05:44:03 | 35 | 225 |
| 16 | git3 | ...55e141 | 05:40:22 | 59 | 05:44:06 | 38 | 224 |
| 17 | git17 | ...2ef9cd | 05:40:26 | 63 | 05:44:08 | 40 | 222 |
| 18 | **git27 (this seat)** | **...f5c433** | **05:40:34** | **71** | **05:44:10** | **42** | **216** |
| 19 | git6 | ...afbb35 | 05:40:41 | 78 | 05:44:12 | 44 | 211 |
| 20 | git29 | ...e56542 | 05:40:49 | 86 | 05:44:15 | 47 | 206 |
| 21 | git30 | ...3333dc | 05:40:54 | 91 | 05:44:17 | 49 | 203 |
| 22 | git21 | ...2d629b | 05:41:01 | 98 | 05:44:19 | 51 | 198 |
| 23 | git22 | ...b7290d | 05:41:06 | 103 | 05:44:21 | 53 | 195 |
| 24 | git23 | ...106796 | 05:41:12 | 109 | 05:44:24 | 56 | 192 |
| 25 | git28 | ...e00a7c | 05:41:18 | 115 | 05:44:26 | 58 | 188 |

All 25 shas/messages/parents verified this run (E6); row shorts from commit
subjects (G). Summary (D): git-clock span 115 s over 25 commits (allocated 23:
also 115 s, first and last allocated are the chain ends; mean gap 115/24 =
4.79 s; every git gap 2-9 s, the 9 s gap being git18 -> git32); brief
note-clock span 58 s over the 23 allocated notes (mean gap 58/22 = 2.64 s;
allocated note gaps 2-5 s, the single 5 s gap being into git19 across the
unallocated git9 commit); allocated lags (n=23) min 188 s, max 245 s, mean
221.9 s, and the lag *shrinks* down the chain — 245 s at the head to 188 s at
the tail (one 1 s uptick, git35 234 s -> git39 235 s) — because the git clock
runs wider (115 s) than the note clock (58 s); note order and git order agree
on all 23 allocated rows (23/23).

## Findings

**F1 — This seat lands late-mid wave, and its position depends on the count:
18 of 25 (git) / 16 of 23 allocated (note); offsets 71 s (git) / 42 s
(note) (D).** The two unallocated commits (git4 pos 6, git9 pos 11) both sit
before this row, so the git position (18) and the allocated-note position
(16) differ by exactly those two. Neighbours are ordinary on the note clock
but slow on the git clock (git17 -> git27: 8 s git / 2 s note; git27 -> git6:
7 s git / 2 s note) — the two largest git gaps around this row are exactly
where the clocks diverge most locally. Position is a lander-side ordering
fact, never a seat-side latency — the predecessor wave's subject made the
same point from position 19 of 25.

**F2 — READY->LANDED latency reduces to a bound, and the bound is the filing leg.**
The chain in-tree is filing 04:30:54Z (E2) -> commit 05:40:34Z (E3, G) ->
LANDED note 05:44:10Z (E4, B): 4180 s and 4396 s (D). SEEN/READY clocks are
absent (E5), so no leg decomposition exists for this row and any "READY wait"
quoted for it would be invented. What the two clocks do give exactly is the
commit->note lag — 216 s here — a lander/hub-side quantity, not a seat wait;
the two clocks are kept separate and never subtracted across (F3). The filing
leg here (4396 s to the note) is longer than the predecessor wave's for this
seat (2795 s, predecessor study E4/F2): this row was filed in the wave32
refill batch at 04:30:54Z and its artifact audited that wave, so with READY
clocks missing on both waves, that comparison is filing-to-landing only and
says nothing about where inside either leg the wait sat.

**F3 — Squash equivalence verified; this wave's clocks diverge more than wave32's, and the lag is a trend, not a constant.**
Each of the 25 commits has exactly one parent, each parent the previous
commit in git order, the head's parent predates the wave (E6), and each
subject names seat and row (E6, G+D), so a LANDED sha from a lander note for
this wave identifies the mainline commit. Note order equals git order for
the 23 allocated rows (23/23, D). Unlike wave32 — whose allocated git span
(42 s) was *shorter* than its note span (54 s) by 12 s, with lags stepping
up monotonically 149 s -> 161 s — wave35 reverses the sign at larger scale:
git span 115 s exceeds note span 58 s by 57 s, git gaps run 2-9 s (mean
4.79 s) against note gaps of 2-5 s (mean 2.64 s), lags shrink 245 s -> 188 s
down the chain, and offsets diverge by 29 s at this row (71 s git / 42 s
note) and 57 s at the tail (git28: 115 s git / 58 s note) — wider than
wave32's 12 s cohort maximum. The lesson sharpens: positions and orderings
survive across clocks, offsets and gaps do not, and neither does a mean lag
quoted without its direction — "mean lag 222 s" is true for wave35 and
useless for any single row in it, because the lag is a shrinking trend
bounded by 188 s and 245 s, not a stationary wait. The single 5 s note gap
into git19 is not a pause at all: it is the unallocated git9 commit
occupying a note slot the brief does not allocate (F5).

**F4 — First recorded landing for this row; no FIX and no brief-404 recorded in-tree for it.**
E7/E8: exactly one commit in `--all` history ever touched the artifact, it
landed the file whole (+355), and the artifact carries no FIX scope note
for its own row (its FIX material is about the wave32 subject and earlier
waves). The honest statement is therefore "first recorded landing, no
in-tree FIX" — the same discipline the predecessor applied to its own
subject. Likewise nothing in-tree records a brief-404 or a mirror lag for
this row, and its artifact landing whole is positive evidence it was read at
some point; but the SEEN/mirror legs are hub-side (E5), so mirror lag is
unmeasurable from this clone, not zero. (The brief's fill16b brief-404s are
other seats' rows in the other-open-rows note, not this row.) A hub FIX note
after a READY would still need a fresh READY to land (K05); from this clone
that leg is unverifiable, which is why the artifact keeping its READY line
as an unfilled template (E5) remains a record-keeping gap worth closing
(rule 5), not evidence of a FIX. The subject artifact is itself the wave32
study that counted this template gap on three consecutive git27 artifacts
(its F4, lines 202-204); this wave adds no new instance of the habit beyond
that same artifact landing with the template still unfilled.

**F5 — Landed rows, zeroed seats and unallocated landings are three counts.**
25 commits landed (E1/E6), but only 23 are fill23-allocated zeroed seats;
the other 2 are a git4 study row and a git9 SL-PLAN row (E1) — and the brief
separately lists ~10 READY rows awaiting verdicts plus HELP-blocked rows
(E9), whose seats can coincide with landed wave seats (git13/git28/git29
are named in both lists' contexts; git27 is not named blocked). Quoting "25
landed" as "25 seats zeroed" overstates the refill need by 2 this wave (by
3 in wave32, by 1 in wave29), and quoting a seat's state without its row and
freeze mixes the wave row with its successor rows. The refill arithmetic
that restores open >= 50 runs on seats, not on landings.

**F6 — Counts are freeze-bound, and this refill is fast.** At the
2026-12-12T05:48:55Z probe (E9, B) the 23 allocated seats read OPEN=0; this
row was filed at 05:49:30Z (E10), 320 s after its predecessor's LANDED note
and 35 s after the probe. A freeze at the subject's own note time
05:44:10Z would have counted 16 of the 23 allocated notes done and 7
allocated seats not yet zeroed; a freeze at the git-wave end 05:41:18Z
would have counted all 25 commits landed and zero notes done. Three
different wave verdicts from freezes minutes apart. Post-wave state quoted
without its freeze clock (and its row, per F5) is not a measurement. For
calibration only, the pre-wave parent `2ca394da` (E6, git clock
2026-12-12T05:28:00Z) sits before the wave: the brief's "git15 row todo
re-offered; FIX closed (main 3adb381)" is a B-tier statement at the probe
freeze, and this study cites it as evidence only, without re-measuring it
here.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented,
**C** cost (5 = free, template/check only), **M** measurability from records
that exist or that the rule itself requires. Weights: T 0.4, C 0.3, M 0.3.
No rule adds a cap or limit; each is a verification or reporting discipline
this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single-parent chain, subject names seat+row, diff touches the allocated file(s).** This wave passes all three on all 25 commits (E3/E6/E7); a sha failing any leg is a note error, quoted as unverified. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the two clocks labelled and never subtract across them; report the lag as a bounded trend, not a mean.** Order agrees 23/23 (F3) but lags shrink 245 s -> 188 s and offsets diverge by up to 57 s (29 s at this row); this wave the git clock is the *wider* one and its 9 s head gap is not a pause — offsets and lags are quoted per clock and per position, never merged into one timeline or one mean. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and SEEN where the template asks) in every allocation/evidence line** — the missing legs of E5 are why READY->LANDED latency for this row is only a 4396 s filing bound (F2). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Report landed rows, zeroed seats and unallocated landings as three counts, each with its freeze clock.** "25 landed, 23 seats zeroed (probe 2026-12-12T05:48:55Z), 2 unallocated (git4/git9)" (E1/E9/F5) cannot be misread the way a bare landing count can. | 4 | 5 | 4 | 4.40 |
| 5 | **Record first-try vs FIX lineage in the landed artifact, and fill the READY sha** instead of leaving the template placeholder (E5/E8); the subject artifact landed with it unfilled again (its own predecessor counted three consecutive git27 instances), and it is what lets a later clone-only audit state recovery vs first landing without hub access. | 3 | 5 | 4 | 3.90 |
| 6 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 320 s after its LANDED note, 35 s after the probe (E10). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It converts the brief's own warning ("verify squash
equivalence yourself") into a mechanical check on records that already
exist, and this wave shows it passing on all 25 commits (E6) — including
the two unallocated landings a seat-count reading would have missed (F5).

First executable step (rules 1+2, as its own builder row, no code in this
study row): extend the existing wave-verification test family
(`tests/test_wave_verification_sampling_1210.py`, present in-tree this run)
with a wave35 fixture — the 25 subjects/parents/clocks above plus the 23
brief note times — asserting red first that a fixture with a second parent,
a subject naming the wrong row, a diff outside the allocated file, or a
report quoting one mean lag for a wave whose lag trend spans 188-245 s
fails the verifier; then a wave-report template check (per row: filing,
READY, commit sha, LANDED note clock, freeze) until green. Check: the new
test fails before the template rule and passes after;
`python3 -m pytest -q` green; the table above reproduced from git + brief
with no bound left standing on E5.

## What would refute this study

- A hub export giving this row's SEEN/READY note clocks would replace F2's
  4396 s bound with leg measurements; a READY clock after the commit clock
  (2026-12-12T05:40:34Z) would indict the note ordering itself.
- Any wave commit found with a second parent, a parent outside the chain, or
  a subject naming a different row than its allocation would break E6/F3 and
  demote that seat's LANDED sha to unverified.
- A hub FIX note for t_261212043054f5c433 after its READY would refute E8's
  "no FIX recorded in-tree" reading as a hub fact (it would stand as a clone
  fact) and, per K05, would have needed a fresh READY to land.
- Hub note clocks for the two unallocated rows (git4/git9) surfacing out of
  git order would refute F3's order claim beyond the allocated 23; note
  clocks landing in the 5 s note gap into git19 would confirm F3's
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
| S1 | Fill23 brief for this row: allocation note times for 23 seats, 25-row wave window, OPEN=0 probe, other-open-rows context (~10 READY awaiting verdicts, git15 FIX evidence, HELP-blocked rows) | 2026-12-12 | row t_2612120549306893b9 brief | tool (60d) | E1, E4, E9; every note clock (all B) |
| S2 | Subject landed commit, measured in git: subject, parent, clock, +355 single-file diff | 2026-12-12 | `55a39e84d167eb997b5e76268c86a8396821c3d4` | tool (60d) | E3; F2/F4 |
| S3 | Landed predecessor study (the subject artifact): its STUDY note, cohort method, row-id decode precedent, unfilled READY template line | 2026-12-12 | `studies/git27-wave32-landing-1212.md`, landed in S2 | method (2y) | E2, E5, E8; F1-F4 comparisons |
| S4 | Wave commit chain measured in git this run: 25 subjects, parents, commit clocks, 2026-12-12T05:39:23Z-05:41:18Z | 2026-12-12 | `627154fdc740`..`e52887505a18` (table above) | tool (60d) | E6; F3/F5 |
| S5 | Wave-25 landing study: landed-row vs seat discipline, hub seconds stay brief-tier, gate-leg grading precedent | 2026-12-12 | `studies/git37-wave25-landing-1212.md`, commit `2c669cc` | method (2y) | F5/F6 framing |
| S6 | Lander wave batching study: saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | F2/F3 clock discipline |
| S7 | READY-to-LANDED wait study, seat side: wave-quantized waits, inter-wave scale | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | F2 latency framing |
| S8 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head (`decide`, line 110) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454` | tool (60d) | F4/K05 reading (C) |
| S9 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Sources header |
| S10 | Wave35-format landing study (method precedent for the two-clock table and freeze discipline) | 2026-12-12 | `studies/git5-wave33-landing-1212.md`, commit `b3991b9` | method (2y) | Evidence-table format; F6 framing |

Recent sources inside thresholds: S1-S10 = 10 dated sources, all 2026-12-09 to
2026-12-12 fleet records (0-3 days from the 2026-12-12 reference date).
Proven/definitional items are flagged below and not counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied here to the git clock (115/24) and to
  the allocated note clock (58/22) separately, so the two never share a
  denominator.
- Order-agreement check (elementary permutation comparison, any age): two
  clocks agree on order iff sorting by each yields the same sequence; tested
  at n=23 allocated rows and claimed only for those (F3).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time;
  used only as a filing leg (E2/E10), never as a latency, following the
  landed predecessor's validated use (S3).

## Row handoff note

- STUDY (FIRST-GO): ASKS audit of git27's wave35 landing (row
  t_261212043054f5c433, position 18 of 25 git / 16 of 23 allocated). BEST
  git-verification of the whole 25-commit chain (parents + subjects + diffs +
  blob equality) against the brief's note clocks, extending the landed
  predecessor study (which is the subject artifact). DATA: G chain/clocks/
  diffs, B note clocks/probe/other rows, D offsets/gaps/lags; negatives:
  subject SEEN/READY clocks, mirror lag and any hub FIX round absent in-tree
  (E5/E8). PLAN: stand-down -> chain verification -> both-clocks table ->
  position/counts profile -> ranked rules -> checker. DONE-10/10: this file
  only, 10 dated sources counted, ranked rules with do-first rule 1, first
  executable step named, stand-down checked.
- Prior work reused, not duplicated: this seat's landed wave32 study as
  subject artifact and method control (including its F3 clock-divergence
  warning, which wave35 widens to 57 s with the lag trend reversed), git37
  wave-25 landing study for landed-row/seat discipline, lander wave-batching
  and READY-to-LANDED wait studies for clock framing. Gap researched: the
  git-clock side of the 2026-12-12T05:43:28Z wave, its 188-245 s shrinking
  lag band, and the landed-rows vs zeroed-seats split (25 vs 23, with 2
  unallocated landings named).

## FILES

studies/git27-wave35-landing-1212.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave35-landing-1212.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git27-wave35-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this row adds only this markdown file and no code)

READY burst/t_2612120549306893b9 <pushed tip sha>
