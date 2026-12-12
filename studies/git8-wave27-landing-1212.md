# git8 wave27 landing (fill20 audit): fill21 study row t_2612120150172bffe5, LANDED 2026-12-12T02:28:30Z, landed commit 41b12d78b3f4 verified

Study date: 2026-12-12
Seat: git8 · Audited row: `t_2612120150172bffe5` (SL-GOAL study git8-r27-landing-1212 [fill21]) · This fill20 row: `t_2612120234465420f1`
Slug: `studies/git8-wave27-landing-1212.md`

Question: audit my just-landed row `t_2612120150172bffe5` (done
2026-12-12T02:28:30Z, Tier B brief): full visible note chain
(claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
first-try or FIX-rounds, squash equivalence verified myself (never taken from
the lander note alone), >=5 dated sources + ranked fleet lesson (first = do
first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git8-wave27-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git8-wave27-landing-1212.md`
  is empty, so no other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T02:34:33Z (OPEN=0 for this
  seat, B); clone HEAD freeze = `a6c08562fa2b` at 2026-12-12T02:53:28Z (G,
  measured this run). Counts below are true only at their stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is
  claimed); **G** = measured in this clone this run (`git show` / `git log`
  / row-id decode); **C** = code read this run; **D** = stdlib `datetime`
  arithmetic on the labelled inputs, recomputed this run. Missing hub clocks
  are written n/p (not published), never borrowed or invented.
- Author-row vs subject-row warning (the trap in this chain): the landed file
  `studies/git8-r27-landing-1212.md` *studies* row `t_2612120048317a3112`
  (git8's fill19 study own-r27-landing-1210, LANDED `e3fb2b3b81f5` at
  2026-12-12T01:43:14Z, B in that file), but it was *authored* by row
  `t_2612120150172bffe5`, which is the row audited here. Same seat, three
  successive rows (see Distinction table); merging any two moves every leg
  by ~48-101 minutes.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit my landed fill21 row `t_2612120150172bffe5` (LANDED
  2026-12-12T02:28:30Z brief clock, Tier B): reconstruct its note chain
  SEEN/BURST/mirror -> READY at/by -> LANDED sha/at, price READY->LANDED or
  bracket it, say first-try or not, verify the landed sha myself instead of
  assuming squash equivalence, place git8 inside the 25-row wave
  (2026-12-12T02:27:41Z-02:28:38Z, B), then rank fleet lessons (first = do
  first). Done-when: evidence table with timestamps + LANDED sha, >=5 dated
  sources, ranked conclusion, this file only, brief CHECK grep >=5, READY
  note with branch/sha + CHECK output.
- **BEST**: This row is the predecessor study's own row, so its audit can
  *test* that study's ranked rules one landing later instead of restating
  them: (a) git8 is the first row after the wave's only long commit gap
  (19 s, E6), so its commit->LANDED offset is the arithmetic witness that
  the two clocks are paced independently; (b) the refill leg repeats the
  predecessor's probe-triggered pattern almost exactly (F4). The honest
  deliverable is the verified legs, an explicit READY bracket, and a ranked
  rule that publishes both clocks per row.
- **DATA**: Brief clocks (B): wave 25 flips 2026-12-12T02:27:41Z-02:28:38Z
  (57 s), this row LANDED 2026-12-12T02:28:30Z, probe 2026-12-12T02:34:33Z
  OPEN=0, 5 READY awaiting verdicts, 23 fill24 todo, 7 HELP-blocked (separate
  rows; git8 in none of those lists at freeze). Git clocks (G): landed commit
  `41b12d78b3f4` 2026-12-12T02:25:11Z, parent `e3dd4d088167` (git23),
  1 file +289; wave `dc13aadde8de` (2026-12-12T02:24:12Z) ..
  `e89b71a9dc28` (2026-12-12T02:25:20Z), 25 commits, span 68 s. Code (C):
  `notes_of` drops note `at` (`burst/supervisor.py:101-105`, read
  2026-12-12); SEEN+READY post only after push + green pytest
  (`burst/supervisor.py:447-450`, read 2026-12-12); no `enqueued_at` in
  `superleader/`, `tools/`, `burst/` (grep exit 1, this run). No
  SEEN/BURST/READY note instant for this row exists in this checkout — those
  legs are brackets, never point values.
- **PLAN**: (1) decode filing instants from row ids; (2) resolve the landed
  commit in local git by subject grep and check ancestry, parent diff and
  byte-identity vs HEAD; (3) keep commit clock and LANDED-note clock as
  separate legs and recompute the n=20 allocated offsets myself; (4) bracket
  READY->LANDED inside [filed, LANDED] with the clock-meaning condition
  named; (5) test the predecessor's R1/R2/R3 against this landing; (6) rank
  rules, first = do first.
- **DONE-10/10**: stand-down clean; note-chain table with every stage
  measured, absent (n/p) or bracketed and its tier named; squash verdict
  from the local object, not the note text; READY->LANDED priced only as a
  labelled bracket; first-try verdict qualified by tier and scope; >=5 dated
  sources inventoried (aim 8); ranked conclusion with winner + first
  executable step; CHECK lines measured, not claimed; `git status` shows
  only this one studies file.

`tools/test_study_door.py` does not exist in this checkout (`tools/` read
2026-12-12 holds only `study_freshness_check.py`), so this in-file STUDY
note is the FIRST-GO record, per the predecessor practice
(`studies/git8-r27-landing-1212.md:19-22`, 2026-12-12).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212015017` parsed YYMMDDHHMMSS (house decode validated n=365 in predecessor E9) | `t_2612120150172bffe5` | 2026-12-12T01:50:17Z | G (decode) | filing instant; left bracket for claim and READY |
| E2 | Claim/SEEN/READY hub notes for this row: instants n/p in this clone — no board export exists in-tree (`.superleader/` gitignored); repo grep for the row id hits only its own landed study | `t_2612120150172bffe5` | — | G (grep, this run) / C | early-chain stages are unmeasurable here; bracketed below, not estimated |
| E3 | READY mechanism: SEEN then `READY <branch> <sha12>` post only after push + pytest exit 0; every other exit posts BURST (`burst/supervisor.py:386,425,437,445,451` exits; `:447-450` green path) | `burst/supervisor.py:386-452` | code read 2026-12-12 | C | READY precedes landing; its instant is hub-only, and `notes_of` keeps `by`+`note`, drops the event `at` (`:101-105`) — so READY->LANDED cannot be a point value from this checkout |
| E4 | Landed commit `41b12d78b3f4a560ca69371f044a7e1ed16d02bf`, parent `e3dd4d088167` (git23, chain pos 20), adds `studies/git8-r27-landing-1212.md` only (1 file, +289, -0); author = committer `B4L Fleet` 2026-12-11T21:25:11-05:00 = 2026-12-12T02:25:11Z; subject carries this row id | `t_2612120150172bffe5` | 2026-12-12T02:25:11Z | G (`git show`, this run) | the landed commit; allocation quotes no sha, so this sha is verified here, not copied |
| E5 | Squash check (this run): subject grep over all refs = exactly one commit (`41b12d7`); `git merge-base --is-ancestor 41b12d7 HEAD` = yes; `git diff 41b12d7 HEAD -- studies/git8-r27-landing-1212.md` = 0 bytes; file history = only `41b12d7`; child `924eab816c5f` (git5 plan, pos 22) | `t_2612120150172bffe5` | measured 2026-12-12 | G | landed-object equivalence holds; no `burst/t_2612120150172bffe5` ref survives in this clone, so branch-tip equivalence is unverifiable here and not claimed |
| E6 | Wave commit clock: 25 commits `dc13aadde8de` 02:24:12Z .. `e89b71a9dc28` 02:25:20Z (68 s), continuous parent chain; gaps 1-3 s except one 19 s gap git23 (02:24:52Z) -> git8 (02:25:11Z); pre-wave commit `02e686ebcb7e` at 02:10:27Z (825 s quiet before the wave) | main branch | 2026-12-12T02:24:12Z-02:25:20Z | G (`git log`, this run) | wave shape on the commit clock; git8 is chain position 21/25, first row after the only long gap |
| E7 | Wave LANDED-note clock (brief): 25 flips 02:27:41Z (git13, first) .. 02:28:38Z (git2, last), 57 s; this row 02:28:30Z, 2 s after git23 (02:28:28Z) | 25-row cohort | 2026-12-12T02:27:41Z-02:28:38Z | B (fill20 brief) | wave shape on the note clock; hub gap git23->git8 is 2 s where the git gap is 19 s (E6) |
| E8 | Allocated cohort offsets (brief LANDED minus git commit, 20 allocated rows, recomputed this run): min 198 s, median 212 s, mean 210.6 s, max 217 s; pre-gap allocated (pos <=20) 209-217 s (n=17), post-gap (git8/git30/git2) 198-199 s (n=3); allocated hub order == allocated git order, 20/20, zero inversions | cohort | 2026-12-12 | D (E6/E7 inputs) | git8's 199 s is third-shortest of 20 and is explained by the E6/E7 gap mismatch, not by seat pace (F2) |
| E9 | LANDED note for the audited row | `t_2612120150172bffe5` | 2026-12-12T02:28:30Z | B (fill20 brief, git8 allocation) | commit -> LANDED leg = 199 s (D); LANDED -> probe-zero = 363 s (D, E11) |
| E10 | First-try evidence: the landed file embeds its builder's green CHECK (pytest last line `5069 passed, 4 skipped, 309 xfailed`, predecessor `:284`); single commit ever touched the file (E5); brief names no FIX->todo for the 25 (its git5 round-2 FIX recovery is a separate later READY row, E12) | `t_2612120150172bffe5` | 2026-12-12 | G + B | first-try at artefact + cohort level; per-row board FIX notes, if any existed, are n/p in this clone (E2) and are not claimed absent |
| E11 | Leader probe: this seat OPEN=0 | git8 seat | 2026-12-12T02:34:33Z | B (fill20 brief) | LANDED -> probe leg 363 s (D) |
| E12 | Other open rows at brief freeze: 5 READY await verdicts (git1/git3/git4/git5/git6, READYs 02:11-02:14Z; git5 = round-2 FIX recovery); fill24 23 rows todo unclaimed; git15 PAUSED/FIX row `t_261212021054a428f4` evidence only (engine DECIDED, do not touch); HELP-blocked 7 (git13/21/28/29/41/5/6) are separate rows from same seats' landed rows — git8 appears in none of these lists at freeze | cohort | 2026-12-12T02:34:33Z | B (fill20 brief) | freeze context only; none of it is this row's chain, and the wave's git5 plan commit (pos 22, `924eab8`) is a different row from git5's awaiting FIX-recovery READY |
| E13 | This fill20 row filed, row-id digits `261212023446` | `t_2612120234465420f1` | 2026-12-12T02:34:46Z | G (decode, E1 family) | refill followed the probe by 13 s (D); LANDED -> refill = 376 s (D) |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E4/E9/E11/E13)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> commit | 2026-12-12T01:50:17Z -> 02:25:11Z | **2094 s = 34m54s** (91.3% of filed->LANDED) | D (E1/E4) |
| commit -> LANDED note | 02:25:11Z -> 02:28:30Z | **199 s = 3m19s** (8.7%) | D (E4/E9) |
| **filed -> LANDED (total)** | 01:50:17Z -> 02:28:30Z | **2293 s = 38m13s** | D (E1/E9) |
| filed -> claim | inside [filed, commit] | bracket 0-2094 s | D (E1/E4; E2/E3) |
| READY -> LANDED | READY instant n/p (E2/E3); READY follows filing, precedes LANDED | bracket 0-2293 s; **not** the 199 s leg above | D (E1/E9; E3) |
| LANDED -> zero-seat probe | 02:28:30Z -> 02:34:33Z | 363 s = 6m03s | D (E9/E11) |
| LANDED -> refill row filed | 02:28:30Z -> 02:34:46Z | 376 s | D (E9/E13) |

Conditional narrowing, named not assumed: *if* the landed commit clock
(02:25:11Z, E4) were the preserved original branch-commit clock, READY
(E3: READY posts at branch push, before any landing) would precede it and
READY->LANDED would exceed 199 s; *if* the commit clock is the lander's own
apply stamp, READY precedes the apply likewise and the bound is the same
direction — but under the predecessor wave's reading (preserved clocks,
READY after the branch commit) the bound flips to <=199 s. The wave's
1-3 s sequential cadence (E6) cannot split these readings in-clone, so no
conditional bound is quoted as the latency: 199 s is commit->LANDED only.

## Squash-equivalence verdict (verified, not assumed)

The fill20 allocation quotes a done time (02:28:30Z, B) and no LANDED sha,
so the sha had to be recovered and proved here (E4/E5): subject grep over
all refs returns exactly one commit for this row id, `41b12d78b3f4`; it is
an ancestor of HEAD `a6c08562fa2b`; its parent diff adds exactly the one
intended file (+289); and that file is byte-identical between `41b12d7` and
HEAD (0-byte diff). What cannot be verified here is equality with the
builder branch tip: no `burst/t_2612120150172bffe5` ref survives in this
clone (E5), and author = committer on the lander commit. Verdict:
**landed-object equivalence holds** (the sha on main is the landed work,
intact); **branch-tip equivalence is unverifiable in this checkout** and is
not claimed.

## Findings

**F1 — READY->LANDED is still a bracket, and git8's own predecessor rule
for it is still unbuilt.** Claim/SEEN/READY instants are hub-only (E2);
`notes_of` still drops the event `at` (`burst/supervisor.py:101-105`, C,
read 2026-12-12, unchanged since the predecessor read it) and no
`enqueued_at` exists in `superleader/`/`tools/`/`burst/` (grep exit 1,
this run). The predecessor study's R1/R2 (two clocks printed together;
export READY `at`/`by` + `claimed_at`) therefore remain unfixed one
landing later on the same seat's own row: READY->LANDED is the 0-2293 s
bracket above, and the measurable 199 s leg is a different quantity
(commit apply -> board flip). Quoting 199 s as "READY wait" would invent
the READY instant.

**F2 — git8 is the wave's clock-separation witness: the offset break is
mechanical, at exactly this seat.** The wave's only git gap over 3 s is
the 19 s pause git23 -> git8 (E6); the matching hub gap is 2 s (E7). The
commit->LANDED offset therefore drops 17 s at git8 (216 s -> 199 s) and
stays at 198-199 s for git30/git2, against a 209-217 s pre-gap band
(n=17 allocated, E8). Neither a constant clock skew (predicts no drop)
nor a fixed batch delay (predicts hub gaps mirroring git gaps) survives
this row: the two loops are paced independently. Crediting git8/git30/git2
with a "fast tail" would be crediting them with a lander pause that
happened *before* git8 in the commit loop and never happened in the hub
loop. This refines the predecessor's F2: its ~180 s offset (n=3 pairs,
01:39Z wave) was a band to check, not a constant — this wave's band is
198-217 s with the break (n=20, D/E8).

**F3 — Order is drain order on both clocks; position carries no seat
verdict.** Allocated hub order equals allocated git order seat for seat,
20/20, zero inversions (E8), as in the predecessor wave (23/23). git8 is
chain position 21/25 (G) and allocated-hub position 18/20 (B/D) — the
difference is exactly the 3 SL-PLAN commits interleaved before it in git
order (pos 5/8/12) plus git5-plan/git1 after it, none allocated a hub
stamp in this brief (E12). A mid-tail position in a 68 s commit wave
prices queue order only; the seat's work leg sits inside F1's bracket.

**F4 — The seat refilled on the probe clock again, 376 s after LANDED —
the predecessor's F4 pattern repeats almost exactly.** Predecessor wave,
same seat: LANDED 01:43:14Z -> probe OPEN=0 01:49:57Z (403 s) -> refill
row filed 01:50:17Z (423 s after LANDED, 20 s after probe). This wave:
LANDED 02:28:30Z -> probe 02:34:33Z (363 s) -> this row filed
02:34:46Z (376 s after LANDED, 13 s after probe). The leg shrank by 47 s
and the driver did not change: assignment is census/probe-triggered, not
LANDED-triggered, so the seat sat idle-assignable for ~6 minutes with its
LANDED note already posted. Two consecutive waves on one seat is still
n=2 for the mechanism, stated as a pattern to fix (R2), not a fleet rate.

**F5 — First-try at the evidence-available level; attempt count n/p.**
One commit ever touched the landed file (E5), it embeds the builder's own
green suite line (E10), and the brief accounts the 25-row wave as landed
with no FIX->todo split named for these twenty — the one named FIX item
(git5 round-2 recovery, READY awaiting a verdict at freeze, E12) is a
separate row from the git5 plan commit at chain pos 22. So this row landed
first-try as far as clone + cohort evidence reach; a board-only FIX round
leaving no commit would be invisible here (E2), and no absolute first-try
claim is made. Kit K05 (new READY after a FIX) has no evidenced FIX to
answer for this row.

**F6 — The landed sha had to be recovered by search, because the
allocation quotes none.** E4/E5's recipe (subject grep = 1 hit, ancestor,
parent diff = intended file, byte-identity vs HEAD) is what proved
`41b12d7`. A lander note that quoted the sha beside done_at would make
this one command instead of a search — and a quoted sha would still need
the same check, never trust (S1/E4).

## Distinction table (successive git8 rows, do not conflate)

| Row | Role | Filed (decode) | Commit (git) | LANDED (brief) |
|---|---|---|---|---|
| `t_261211215248f3545b` | SL-PLAN r27 subject of `own-r27-landing-1210` | 2026-12-11T21:52:48Z | `a4a92bbea3cf` 2026-12-12T00:00:19Z, 1 file +34 | 2026-12-12T00:02:07Z |
| `t_2612120048317a3112` | fill19 study (the predecessor study itself); subject of `git8-r27-landing-1212` | 2026-12-12T00:48:31Z | `e3fb2b3b81f5` 2026-12-12T01:40:14Z, 1 file +274 | 2026-12-12T01:43:14Z |
| `t_2612120150172bffe5` | fill21 study `git8-r27-landing-1212`; **audited here** | 2026-12-12T01:50:17Z | `41b12d78b3f4` 2026-12-12T02:25:11Z, 1 file +289 | 2026-12-12T02:28:30Z |
| `t_2612120234465420f1` | this fill20 study `git8-wave27-landing-1212` | 2026-12-12T02:34:46Z | — (this file) | — |

## Sources

Date classes: tool/data sources within 60 days of 2026-12-12; methods
within 2 years; proven math any age (named, not counted in the dated
tally). Thresholds per `tools/study_freshness_check.py` (S8).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill20 brief t_2612120234465420f1 (this task): git8 allocation LANDED 02:28:30Z, 25-row/57 s wave, probe 2026-12-12T02:34:33Z OPEN=0, other-open-rows lists (E12) | 2026-12-12 | data (board relay), 0d | E7, E9, E11, E12 |
| S2 | Landed commit `41b12d78b3f4a560ca69371f044a7e1ed16d02bf` (audited row), 1 file +289, author = committer | 2026-12-12T02:25:11Z | tool/git, 0d | E4, E5, squash verdict |
| S3 | Wave chain measured this run: 25 commits `dc13aadde8de`..`e89b71a9dc28` 2026-12-12T02:24:12Z-02:25:20Z (68 s, one 19 s gap), pre-wave `02e686ebcb7e` 2026-12-12T02:10:27Z | 2026-12-12 | tool/git, 0d | E6, E8, F2/F3 |
| S4 | `studies/git8-r27-landing-1212.md` (the landed work itself, at `41b12d7`): predecessor legs, two-clock F2, refill F4, R1-R5, embedded pytest `5069 passed` at `:284` | 2026-12-12 | tool/study, 0d | E10, F1-F5 tests vs predecessor |
| S5 | `studies/own-r27-landing-1210.md` landed as `e3fb2b3b81f5` (the earlier git8 landing in the Distinction table) | 2026-12-12T01:40:14Z | tool/git, 0d | Distinction table, F4 predecessor legs |
| S6 | `burst/supervisor.py:101-105` (`notes_of` drops `at`), `:386,425,437,445,451` (BURST exits), `:447-450` (SEEN/READY only on push + green pytest), this worktree | read 2026-12-12 | tool/code, 0d | E2, E3, Stage brackets, F1 |
| S7 | `superleader/fleet_aging.py:10,34` (`claimed_at` row time key exists); `superleader/landing_process.py:983-987` (landing snapshot loop, first-step site); `enqueued_at` grep empty in `superleader/`+`tools/`+`burst/` (exit 1, this run) | read 2026-12-12 | tool/code, 0d | F1, R1 first step |
| S8 | `tools/study_freshness_check.py`: 60-day tool / 2-year method thresholds; `tools/test_study_door.py` absent (`tools/` read 2026-12-12) | 2026-12-12 | tool/code, 0d | STUDY-note placement, CHECK |

Dated tally: S1-S8 = 8 dated sources, all within the 60-day tool/data
class of the 2026-12-12 study date. Proven math (not counted): duration
arithmetic, median/mean over the n=20 offsets (any age). Nearest
predecessor and the gap it leaves: S4 prices the 01:39Z wave's two clocks
(n=3 pairs, offset 180-182 s) and ranks two-clock reporting first, but its
offset band and its refill leg (423 s) are single-wave readings; this file
tests both on the next wave (E8/F2, E13/F4) and finds the band moved and
broke at the tail while the refill driver did not.

## Ranked rules for wave landings (first = do first)

Criteria: decidability of the next wave first, then refill latency, then
no invented numbers. Winner is R1.

1. **R1 - Stamp both clocks + READY per landed row, in the lander log.**
   One line per landed row at landing: READY instant (`at`/`by`, which the
   board already writes and `notes_of` drops, E3/S6), landed sha, commit
   time (G), LANDED-note time (B), chain position. This wave proves no
   constant correction can substitute: offsets run 198-217 s with a 17 s
   mechanical drop at the 19 s git gap (F2), so only per-row stamps make
   READY->LANDED a measurement instead of the 0-2293 s bracket (F1).
2. **R2 - Refill on the LANDED clock, not the probe clock.** Same seat,
   two waves: 423 s then 376 s from LANDED to refill row filed, in both
   cases 13-20 s after a probe rather than at the LANDED note (F4).
   Assign the replacement row when the LANDED note posts; let the probe
   confirm OPEN instead of causing the refill. Saves ~360 s of seat-idle
   per landing at this wave's measured values (E9/E11/E13, D).
3. **R3 - Quote READY->LANDED only as a labelled bracket until R1 lands.**
   This row: bracket 0-2293 s (filed->LANDED, D); the 199 s commit->LANDED
   leg and the 2094 s filed->commit leg are different quantities and must
   never be relabelled as READY wait or work time (Stage table, F1).
   Conditional bounds whose direction flips with the commit-clock meaning
   are named in the Stage table, not voted on.
4. **R4 - Quote the LANDED sha in the allocation/lander note, and verify
   it by diff anyway.** This allocation quoted only done_at (E9/F6); the
   sha was recovered by subject grep + ancestor + parent-diff +
   byte-identity (E5). With the sha quoted that is one command; without
   the check it is still a claim — cite landed-object equivalence for
   what was checked, never branch-tip equivalence (E5).
5. **R5 - Read wave position as drain order, and publish n + freeze.**
   Hub order == git order 20/20 allocated (F3); git8's 21/25 vs 18/20
   split is interleaved non-allocated commits, not pace. Every wave claim
   states its clock tier (B/G), its n (20 allocated vs 25 git), and its
   freeze (probe 2026-12-12T02:34:33Z B; HEAD `a6c08562fa2b` G).

First executable step: **R1** as one log line in the landing pass
(`superleader/landing_process.py:983-987` snapshot loop, S7) emitting
READY `at`/`by`, landed sha, commit time, LANDED time and chain position
per landed row, with a test asserting the five fields — red first, then
green. It changes no land/hold verdict; it makes R2/R3 measurable on the
next wave and splits the two clock readings left open in F2.

## Risks and open questions

- Hub clocks (LANDED instants/order, probe freeze, other-open-rows lists,
  E7/E9/E11/E12) are Tier B (brief-relayed); only filed/commit/cohort
  clocks were re-measured in this clone. If a hub export contradicts a
  brief instant, E9 and every D leg using it must be re-issued, not
  patched silently; filed->commit (2094 s, G/D) is unaffected.
- The filed->commit leg (2094 s) mixes seat run(s), any door cooling, and
  wait for the 02:24Z drain window (825 s quiet before the wave, E6); no
  work-time claim is made from it. Attempt/FIX count for this row stays
  n/p until R1 lands (F5).
- The landed commit clock's meaning (preserved branch times vs lander
  apply stamps) is unresolved by the available clocks; that is exactly
  why R3 quotes a bracket with the condition named instead of a bound
  direction.
- Cohort n here is one allocated row plus the n=20 allocated wave;
  F4's two-wave refill pattern is n=2 on one seat, not a fleet rate.

## Row handoff note

One file only: `studies/git8-wave27-landing-1212.md` (this file). No code
changed. Audited row `t_2612120150172bffe5` landed as commit
`41b12d78b3f4a560ca69371f044a7e1ed16d02bf` at 2026-12-12T02:25:11Z (G,
verified E5), LANDED note 2026-12-12T02:28:30Z (B). Follow-ups that decide
the open legs are R1 (per-row two-clock + READY stamp in the lander log)
and R2 (refill on the LANDED clock); no further study of this row's clocks
is needed — every surviving clock is in the Stage table above (2026-12-12).

## FILES

- studies/git8-wave27-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK (red before this file existed: grep exit 2, measured
  2026-12-12): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave27-landing-1212.md`
  returned **57** dated lines (threshold: at least 5), measured
  2026-12-12 on the final file (checker run, then re-measured).
- `python3 tools/study_freshness_check.py studies/git8-wave27-landing-1212.md`
  returned exit 0: `dated=14 oldest=2026-12-12 reference=2026-12-12`
  (checker sub-agent run, measured 2026-12-12).
- `python3 -m pytest -q` last line: `5069 passed, 4 skipped, 309 xfailed in 103.41s (0:01:43)`
  (checker sub-agent run, exit 0, measured 2026-12-12; this study-only
  file adds no code).
- `git status --porcelain` shows only this study file added by this row
  (a pre-existing harness edit to `opencode.json` was present at row start
  and is restored, not committed; measured 2026-12-12).
