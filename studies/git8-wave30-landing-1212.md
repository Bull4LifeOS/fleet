# git8 wave30 landing (fill5 audit): fill20 row t_2612120234465420f1, done 2026-12-12T03:41:17Z, landed commit bd291cc0325a verified

Study date: 2026-12-12
Seat: git8 · Audited row: `t_2612120234465420f1` (SL-GOAL study git8-wave27-landing-1212 [fill20]) · This fill5 row: `t_26121203515377e28a`
Slug: `studies/git8-wave30-landing-1212.md`

Question: audit my just-landed row `t_2612120234465420f1` (done
2026-12-12T03:41:17Z, Tier B brief): full visible note chain
(claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
first-try or FIX-rounds, squash equivalence verified myself (never taken from
the lander note alone), >=5 dated sources + ranked fleet lesson (first = do
first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git8-wave30-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git8-wave30-landing-1212.md`
  is empty, so no other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T03:51:38Z (OPEN=0 for
  git2/git5/git7/git8/git29, B); clone HEAD freeze = `a6574fd07902` at
  2026-12-12T03:53:11Z (G, measured this run). Counts below are true only at
  their stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is
  claimed); **G** = measured in this clone this run (`git show` / `git log`
  / row-id decode); **C** = code read this run; **D** = stdlib `datetime`
  arithmetic on the labelled inputs, recomputed this run. Missing hub clocks
  are written n/p (not published), never borrowed or invented.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit my landed fill20 row `t_2612120234465420f1` (done
  2026-12-12T03:41:17Z brief clock, Tier B): reconstruct its note chain
  SEEN/BURST/mirror -> READY at/by -> LANDED sha/at, price READY->LANDED or
  bracket it, say first-try or not, verify the landed sha myself instead of
  assuming squash equivalence, place git8 inside the wave30 segment, then
  rank fleet lessons (first = do first). Done-when: evidence table with
  timestamps + LANDED sha, >=5 dated sources, ranked conclusion, this file
  only, brief CHECK grep >=5, READY note with branch/sha + CHECK output.
- **BEST**: This row is the author row of the wave27 study, so its audit
  *tests* that study's ranked rules one landing later instead of restating
  them: (a) the wave27 offset break at git8 (198-217 s band, F2 there) can be
  re-priced on wave30's allocated five; (b) the refill leg repeats a third
  time on this seat (423 s, then 376 s, now measured again). The honest
  deliverable is the verified legs, an explicit READY bracket, and a ranked
  rule that publishes both clocks per row.
- **DATA**: Brief clocks (B): five flips 2026-12-12T03:41:14Z (git29) ..
  03:41:29Z (git5), this row 03:41:17Z, probe 2026-12-12T03:51:38Z OPEN=0
  for git2/git5/git7/git8/git29; git5 LANDED sha `387d5f094738` with two FIX
  rounds (2026-12-12T01:40:06Z, 02:39:38Z) -> re-READY 03:11:10Z; git7
  LANDED sha `7741dbfbd63f` with BURST brief-404 02:24:24Z -> BRIEF-MIRROR
  02:53:55Z -> READY 03:10:32Z. Git clocks (G): landed commit
  `bd291cc0325a` 2026-12-12T03:39:16Z, parent `29401354e39b` (git29),
  1 file +329; wave30 segment `29401354e39b` (03:39:14Z) ..
  `387d5f094738` (03:39:26Z), 7 commits, span 12 s, after a 362 s quiet
  following `405c3d3` (03:33:12Z). Code (C): `notes_of` drops note `at`
  (`burst/supervisor.py:102-106`, read 2026-12-12); SEEN+READY post only
  after push + green pytest (`burst/supervisor.py:483-491`, read
  2026-12-12); no `enqueued_at` in `superleader/`, `tools/`, `burst/`
  (grep exit 1, this run). No SEEN/BURST/READY note instant for this row
  exists in this checkout — those legs are brackets, never point values.
- **PLAN**: (1) decode filing instants from row ids; (2) resolve the landed
  commit in local git by subject grep and check ancestry, parent diff and
  byte-identity vs HEAD; (3) verify the brief-quoted git5/git7 shas against
  the clone instead of trusting them; (4) keep commit clock and done-note
  clock as separate legs and recompute the n=5 allocated offsets myself;
  (5) bracket READY->LANDED inside [filed, done] with the clock-meaning
  condition named; (6) test the predecessor's R1/R2 rules against this
  landing; (7) rank rules, first = do first.
- **DONE-10/10**: stand-down clean; note-chain table with every stage
  measured, absent (n/p) or bracketed and its tier named; squash verdict
  from the local object, not the note text; READY->LANDED priced only as a
  labelled bracket; first-try verdict qualified by tier and scope; >=5 dated
  sources inventoried (aim 7); ranked conclusion with winner + first
  executable step; CHECK lines measured, not claimed; `git status` shows
  only this one studies file.

`tools/test_study_door.py` does not exist in this checkout (`tools/` read
2026-12-12 holds only `study_freshness_check.py`), so this in-file STUDY
note is the FIRST-GO record, per the predecessor practice
(`studies/git8-wave27-landing-1212.md:80-83`, 2026-12-12).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212023446` parsed YYMMDDHHMMSS (house decode validated in predecessor, `studies/git8-wave27-landing-1212.md:89`) | `t_2612120234465420f1` | 2026-12-12T02:34:46Z | G (decode) | filing instant; left bracket for claim and READY |
| E2 | Claim/SEEN/READY hub notes for this row: instants n/p in this clone — no board export exists in-tree; repo grep for the row id hits only the landed wave27 study itself (`studies/git8-wave27-landing-1212.md:4,101,212,222`, this run) | `t_2612120234465420f1` | — | G (grep, this run) / C | early-chain stages are unmeasurable here; bracketed below, not estimated |
| E3 | READY mechanism: SEEN then `READY <branch> <sha12>` post only after branch push + pytest exit 0 (`burst/supervisor.py:483-491`); every other exit posts BURST. `notes_of` keeps `by`+`note`, drops the event `at` (`burst/supervisor.py:102-106`) | `burst/supervisor.py:102-106,483-491` | code read 2026-12-12 | C | READY precedes landing; its instant is hub-only, so READY->LANDED cannot be a point value from this checkout |
| E4 | Landed commit `bd291cc0325a3ae5c04164a816c881e990cafa6e`, parent `29401354e39b` (git29), adds `studies/git8-wave27-landing-1212.md` only (1 file, +329, -0); author = committer `B4L Fleet` 2026-12-11T22:39:16-05:00 = 2026-12-12T03:39:16Z; subject carries this row id | `t_2612120234465420f1` | 2026-12-12T03:39:16Z | G (`git show`, this run) | the landed commit; allocation quotes no sha for git8, so this sha is verified here, not copied |
| E5 | Squash check (this run): subject grep over all refs = exactly one commit (`bd291cc`); `git merge-base --is-ancestor bd291cc HEAD` = yes; `git diff bd291cc HEAD -- studies/git8-wave27-landing-1212.md` = 0 bytes; file history = only `bd291cc`; no `burst/t_2612120234465420f1` ref survives in this clone (`git branch -a` grep, this run) | `t_2612120234465420f1` | measured 2026-12-12 | G | landed-object equivalence holds; branch-tip equivalence is unverifiable here and not claimed |
| E6 | Wave30 segment, commit clock: 7 commits `29401354e39b` 03:39:14Z .. `387d5f094738` 03:39:26Z (12 s), gaps 2,2,2,1,3,2 s, one continuous parent chain; pre-segment commit `405c3d3` at 03:33:12Z (362 s quiet before the segment) | main branch | 2026-12-12T03:39:14Z-03:39:26Z | G (`git log`, this run) | wave shape on the commit clock; git8 is segment position 2/7 |
| E7 | Wave done-note clock (brief): five allocated flips git29 03:41:14Z, git8 03:41:17Z, git2 03:41:21Z, git7 03:41:26Z, git5 03:41:29Z (15 s span); git3 `b450b8dae771` (03:39:18Z) and git4 `e748c8fa7fe9` (03:39:21Z) sit between them in git order but carry no allocated hub time in this brief | 5-row allocated cohort | 2026-12-12T03:41:14Z-03:41:29Z | B (fill5 brief) | wave shape on the note clock for the allocated five; full-segment hub order is n/p here |
| E8 | Allocated cohort offsets (brief done minus git commit, n=5, recomputed this run): git29 120 s, git8 121 s, git2 121 s, git7 122 s, git5 123 s; median 121 s, mean 121.4 s, spread 3 s; allocated hub order == allocated git order, 5/5, zero inversions | cohort | 2026-12-12 | D (E6/E7 inputs) | this wave's band is 120-123 s with no break at git8 — contrast wave27's 198-217 s band with a 17 s drop at git8 (F2) |
| E9 | Done/LANDED note for the audited row | `t_2612120234465420f1` | 2026-12-12T03:41:17Z | B (fill5 brief, git8 allocation) | commit -> LANDED leg = 121 s (D); LANDED -> probe leg = 621 s (D, E11) |
| E10 | Quoted shas in the brief, verified against the clone (this run): `387d5f094738aad23c12f7df54e4d8c2b801efac` (git5) and `7741dbfbd63f99f19b72abc44907ddfac38a9492` (git7) resolve to exactly the commits their subjects name; git5's two FIX rounds and git7's mirror recovery are separate rows' chains (B, E12), not this row's | git5 / git7 rows | 2026-12-12 | G (`git show`, this run) + B | brief-quoted shas check out where quoted; git8/git2/git29 quote none (F6) |
| E11 | First-try evidence: the landed file embeds its builder's green CHECK (pytest last line `5069 passed, 4 skipped, 309 xfailed`, `studies/git8-wave27-landing-1212.md:324`); single commit ever touched the file (E5); brief names no FIX->todo for this row (its named FIX rounds and mirror recovery are git5's and git7's separate rows, E10) | `t_2612120234465420f1` | 2026-12-12 | G + B | first-try at artefact level; per-row board FIX notes, if any existed, are n/p in this clone (E2) and are not claimed absent |
| E12 | Leader probe: this seat OPEN=0; other open rows at brief freeze stated separately — 20 seat-rows claimed-stuck BURST brief-404 (mirror lag), git15 pause/FIX row evidence only, HELP-blocked 7 still blocked as separate rows | git8 seat / cohort | 2026-12-12T03:51:38Z | B (fill5 brief) | LANDED -> probe leg 621 s (D); freeze context only, none of it is this row's chain |
| E13 | This fill5 row filed, row-id digits `261212035153` | `t_26121203515377e28a` | 2026-12-12T03:51:53Z | G (decode, E1 family) | refill followed the probe by 15 s (D); LANDED -> refill = 636 s (D) |

## Wave30 allocated cohort (recomputed 2026-12-12, stdlib `datetime` from E1/E4/E6/E7)

| Seat | Row | Filed (decode) | Commit (git, G) | Done (brief, B) | filed->commit | commit->done | filed->done |
|---|---|---|---|---|---|---|---|
| git29 | `t_261212023510d028a7` | 2026-12-12T02:35:10Z | `29401354e39b` 03:39:14Z | 03:41:14Z | 3844 s | 120 s | 3964 s |
| git8 | `t_2612120234465420f1` | 2026-12-12T02:34:46Z | `bd291cc0325a` 03:39:16Z | 03:41:17Z | 3870 s | 121 s | 3991 s |
| git2 | `t_26121202532583d7e3` | 2026-12-12T02:53:25Z | `3fbb10af4a49` 03:39:20Z | 03:41:21Z | 2755 s | 121 s | 2876 s |
| git7 | `t_2612120224157b21d3` | 2026-12-12T02:24:15Z | `7741dbfbd63f` 03:39:24Z | 03:41:26Z | 4509 s | 122 s | 4631 s |
| git5 | `t_261212004828d58736` | 2026-12-12T00:48:28Z | `387d5f094738` 03:39:26Z | 03:41:29Z | 10258 s | 123 s | 10381 s |

Filed times span 00:48:28Z-02:53:25Z and filed->commit legs run 2755-10258 s
(D) while the commits land inside one 12 s segment (E6): the long leg is
wait-for-drain, not seat pace (F3). git5's leg is the outlier and is the one
this brief accounts for with two FIX rounds (B, E10); git7's carries the
mirror-recovery wait (B, E10).

## Stage durations (audited row, computed 2026-12-12, stdlib `datetime` from E1/E4/E9/E12/E13)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> commit | 2026-12-12T02:34:46Z -> 03:39:16Z | **3870 s = 64m30s** (97.0% of filed->done) | D (E1/E4) |
| commit -> LANDED note | 03:39:16Z -> 03:41:17Z | **121 s = 2m01s** (3.0%) | D (E4/E9) |
| **filed -> LANDED (total)** | 02:34:46Z -> 03:41:17Z | **3991 s = 66m31s** | D (E1/E9) |
| filed -> claim | inside [filed, commit] | bracket 0-3870 s | D (E1/E4; E2/E3) |
| READY -> LANDED | READY instant n/p (E2/E3); READY follows filing, precedes LANDED | bracket 0-3991 s; **not** the 121 s leg above | D (E1/E9; E3) |
| LANDED -> zero-seat probe | 03:41:17Z -> 03:51:38Z | 621 s = 10m21s | D (E9/E12) |
| LANDED -> refill row filed | 03:41:17Z -> 03:51:53Z | 636 s | D (E9/E13) |

Conditional narrowing, named not assumed: *if* the landed commit clock
(03:39:16Z, E4) were the preserved original branch-commit clock, READY
(E3: READY posts at branch push, before any landing) would precede it and
READY->LANDED would exceed 121 s; *if* the commit clock is the lander's own
apply stamp, READY precedes the apply likewise and the bound is the same
direction — but under the wave27 reading (preserved clocks, READY after the
branch commit) the bound flips to <=121 s. This wave's 1-3 s sequential
cadence on both clocks (E6/E7/E8) cannot split these readings in-clone, so
no conditional bound is quoted as the latency: 121 s is commit->done only.

## Squash-equivalence verdict (verified, not assumed)

The fill5 allocation quotes a done time (03:41:17Z, B) and no LANDED sha for
git8, so the sha had to be recovered and proved here (E4/E5): subject grep
over all refs returns exactly one commit for this row id, `bd291cc0325a`; it
is an ancestor of HEAD `a6574fd07902`; its parent diff adds exactly the one
intended file (+329); and that file is byte-identical between `bd291cc` and
HEAD (0-byte diff). The two shas the brief *does* quote (git5, git7) resolve
in this clone to the full commits those prefixes name (E10) — quoted is not
the same as verified, and both were checked. What cannot be verified here is
equality with the builder branch tip: no `burst/t_2612120234465420f1` ref
survives in this clone (E5), and author = committer on the lander commit.
Verdict: **landed-object equivalence holds** (the sha on main is the landed
work, intact); **branch-tip equivalence is unverifiable in this checkout**
and is not claimed.

## Findings

**F1 — READY->LANDED is still a bracket, and the wave27 rule for it is
still unbuilt.** Claim/SEEN/READY instants are hub-only (E2); `notes_of`
still drops the event `at` (`burst/supervisor.py:102-106`, C, read
2026-12-12, unchanged since the predecessor read it) and no `enqueued_at`
exists in `superleader/`/`tools/`/`burst/` (grep exit 1, this run). The
predecessor study's R1 (two clocks printed together per landed row)
therefore remains unfixed one landing later on the same seat's own row:
READY->LANDED is the 0-3991 s bracket above, and the measurable 121 s leg
is a different quantity (commit apply -> board flip). Quoting 121 s as
"READY wait" would invent the READY instant.

**F2 — Wave30 refutes any constant offset, and the wave27 break does not
repeat at git8.** Allocated commit->done offsets this wave run 120-123 s
(median 121 s, spread 3 s, n=5, E8) against wave27's 198-217 s (n=20,
predecessor E8): the band moved by ~90 s between waves, so no fixed
correction converts one clock to the other. Within wave30 there is no
git8 break: git gaps and hub gaps both run 1-5 s through the segment
(E6/E7), where wave27's break came from a 19 s git gap meeting a 2 s hub
gap at exactly this seat. The predecessor's F2 reading — two independently
paced loops — survives; its band does not generalise. git8 is not a fast
or slow tail here; it sits at the median offset (121 s, E8).

**F3 — Order is drain order on both clocks; the long leg is waiting for
the drain, not seat work.** Allocated hub order equals allocated git
order row for row, 5/5, zero inversions (E8). git8 is segment position
2/7 on the git clock (E6) and allocated position 2/5 on the hub clock
(E7) — the difference is the interleaved git3/git4 commits (E7), which
carry no allocated hub time in this brief, so the full segment's hub
order is n/p and not claimed. Filing-to-commit legs run 2755-10258 s
across the cohort while all five commits land in 12 s after a 362 s quiet
(E6, cohort table): position and filing lag price queue order only. The
one long leg with a named mechanism is git5's (10258 s, two FIX rounds,
B/E10); git8's 3870 s sits beside git29's 3844 s, filed 24 s apart,
committed 2 s apart — a shared drain wait, not two seat performances.

**F4 — The seat refilled on the probe clock a third time, and the leg
grew.** Same seat, successive waves (predecessor F4 plus this run):
LANDED -> probe OPEN=0 -> refill row filed = 403 s -> 20 s, then 363 s ->
13 s, now 621 s -> 15 s (E12/E13, D; first two legs from
`studies/git8-wave27-landing-1212.md:177-181`). The driver did not
change — assignment follows the probe (13-20 s after it, three times),
not the LANDED note — while the LANDED->refill leg grew from 376 s to
636 s. The seat sat idle-assignable for ~10 minutes with its LANDED note
already posted. Three waves on one seat is still n=3 for the mechanism,
stated as a pattern to fix (R2), not a fleet rate.

**F5 — First-try at the evidence-available level; attempt count n/p.**
One commit ever touched the landed file (E5), it embeds the builder's own
green suite line (E11), and the brief names no FIX round for this row —
the FIX rounds it does name are git5's two same-file conflicts
(2026-12-12T01:40:06Z, 02:39:38Z -> re-READY 03:11:10Z, B) and git7's
brief-404 mirror recovery (B), both separate rows from their seats'
landed commits. So this row landed first-try as far as clone + cohort
evidence reach; a board-only FIX round leaving no commit would be
invisible here (E2), and no absolute first-try claim is made. Kit K05
(new READY after a FIX) has no evidenced FIX to answer for this row.

**F6 — The LANDED sha had to be recovered for git8, because the
allocation quotes none — while quoting git5's and git7's.** E4/E5's recipe
(subject grep = 1 hit, ancestor, parent diff = intended file,
byte-identity vs HEAD) proved `bd291cc`; E10 shows the two quoted shas
also needed the same check to be evidence rather than relay. A lander
note quoting the sha beside done_at for *every* row would make this one
command instead of a search.

## Distinction table (successive git8 rows, do not conflate)

| Row | Role | Filed (decode) | Commit (git) | Done (brief) |
|---|---|---|---|---|
| `t_2612120150172bffe5` | fill21 study `git8-r27-landing-1212`; subject of the wave27 study | 2026-12-12T01:50:17Z | `41b12d78b3f4` 2026-12-12T02:25:11Z, 1 file +289 | 2026-12-12T02:28:30Z |
| `t_2612120234465420f1` | fill20 study `git8-wave27-landing-1212`; **audited here** | 2026-12-12T02:34:46Z | `bd291cc0325a` 2026-12-12T03:39:16Z, 1 file +329 | 2026-12-12T03:41:17Z |
| `t_26121203515377e28a` | this fill5 study `git8-wave30-landing-1212` | 2026-12-12T03:51:53Z | — (this file) | — |

## Sources

Date classes: tool/data sources within 60 days of 2026-12-12; methods
within 2 years; proven math any age (named, not counted in the dated
tally). Thresholds per `tools/study_freshness_check.py` (S7).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill5 brief t_26121203515377e28a (this task): five flips 03:41:14Z-03:41:29Z, git8 done 03:41:17Z, probe 2026-12-12T03:51:38Z OPEN=0, git5 two FIX rounds + LANDED `387d5f094738`, git7 mirror recovery + LANDED `7741dbfbd63f`, other-open-rows lists (E12) | 2026-12-12 | data (board relay), 0d | E7, E9, E10, E12 |
| S2 | Landed commit `bd291cc0325a3ae5c04164a816c881e990cafa6e` (audited row), 1 file +329, author = committer | 2026-12-12T03:39:16Z | tool/git, 0d | E4, E5, squash verdict |
| S3 | Wave30 segment + pre-segment measured this run: 7 commits `29401354e39b`..`387d5f094738` 2026-12-12T03:39:14Z-03:39:26Z (12 s), pre-segment `405c3d3` 03:33:12Z (362 s quiet); git5/git7 quoted shas resolved in-clone | 2026-12-12 | tool/git, 0d | E6, E8, E10, F2/F3 |
| S4 | `studies/git8-wave27-landing-1212.md` (the landed work itself, at `bd291cc`): predecessor legs, two-clock F2, refill F4 (423 s/403 s legs), R1-R5, embedded pytest `5069 passed` at `:324` | 2026-12-12 | tool/study, 0d | E11, F1-F5 tests vs predecessor, Distinction table |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:483-491` (SEEN/READY only on push + green pytest), this worktree | read 2026-12-12 | tool/code, 0d | E2, E3, Stage brackets, F1 |
| S6 | Clone HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (`Feed: 7 planned briefs filed as board rows, 0 dropped`), the freeze this file was measured against | 2026-12-12T03:53:11Z | tool/git, 0d | E5 ancestor/byte-identity, freeze |
| S7 | `tools/study_freshness_check.py`: 60-day tool / 2-year method thresholds; `tools/test_study_door.py` absent (`tools/` read 2026-12-12, only `study_freshness_check.py` present) | 2026-12-12 | tool/code, 0d | STUDY-note placement, CHECK |

Dated tally: S1-S7 = 7 dated sources, all within the 60-day tool/data
class of the 2026-12-12 study date. Proven math (not counted): duration
arithmetic, median/mean over the n=5 offsets (any age). Nearest
predecessor and the gap it leaves: S4 prices the wave27 two clocks
(n=20 allocated, offset 198-217 s with the git8 break) and ranks
two-clock reporting first, but its band and its refill leg (376 s) are
single-wave readings; this file tests both on the next wave (E8/F2,
E13/F4) and finds the band moved ~90 s with no break while the refill
driver stayed on the probe clock.

## Ranked rules for wave landings (first = do first)

Criteria: decidability of the next wave first, then refill latency, then
no invented numbers. Winner is R1.

1. **R1 - Stamp both clocks + READY per landed row, in the lander log.**
   One line per landed row at landing: READY instant (`at`/`by`, which the
   board already writes and `notes_of` drops, E3/S5), landed sha, commit
   time (G), LANDED-note time (B), chain position. Two waves now prove no
   constant correction can substitute: offsets ran 198-217 s on wave27
   and 120-123 s on wave30 with opposite break behaviour (F2), so only
   per-row stamps make READY->LANDED a measurement instead of the
   0-3991 s bracket (F1).
2. **R2 - Refill on the LANDED clock, not the probe clock.** Same seat,
   three waves: LANDED->refill 423 s, 376 s, now 636 s, in every case
   13-20 s after a probe rather than at the LANDED note (F4). Assign the
   replacement row when the LANDED note posts; let the probe confirm
   OPEN instead of causing the refill. At this wave's measured values
   that removes ~620 s of seat-idle per landing (E9/E12/E13, D).
3. **R3 - Quote READY->LANDED only as a labelled bracket until R1 lands.**
   This row: bracket 0-3991 s (filed->LANDED, D); the 121 s
   commit->LANDED leg and the 3870 s filed->commit leg are different
   quantities and must never be relabelled as READY wait or work time
   (Stage table, F1). Conditional bounds whose direction flips with the
   commit-clock meaning are named in the Stage table, not voted on.
4. **R4 - Quote the LANDED sha in the allocation/lander note for every
   row, and verify it by diff anyway.** This allocation quoted shas for
   git5/git7 but not git8/git2/git29 (E10/F6); git8's was recovered by
   subject grep + ancestor + parent-diff + byte-identity (E5). With the
   sha quoted that is one command; without the check it is still a
   claim — cite landed-object equivalence for what was checked, never
   branch-tip equivalence (E5).
5. **R5 - Read wave position as drain order, and publish n + freeze.**
   Hub order == git order 5/5 allocated (F3); git8's 2/7 git vs 2/5 hub
   split is interleaved non-allocated commits (git3/git4), not pace, and
   filed->commit legs (2755-10258 s) price the wait for a 12 s drain
   window after a 362 s quiet (E6), not seat work. Every wave claim
   states its clock tier (B/G), its n (5 allocated vs 7 git segment),
   and its freeze (probe 2026-12-12T03:51:38Z B; HEAD `a6574fd07902` G).

First executable step: **R1** as one log line in the landing snapshot
loop (`superleader/landing_process.py:983-987`, code read 2026-12-12)
emitting READY `at`/`by`, landed sha, commit time, LANDED
time and chain position per landed row, with a test asserting the five
fields — red first, then green. It changes no land/hold verdict; it
makes R2/R3 measurable on the next wave and splits the two clock
readings left open in F2.

## Risks and open questions

- Hub clocks (done instants/order, probe freeze, other-open-rows lists,
  E7/E9/E12) are Tier B (brief-relayed); only filed/commit/cohort clocks
  were re-measured in this clone. If a hub export contradicts a brief
  instant, E9 and every D leg using it must be re-issued, not patched
  silently; filed->commit (3870 s, G/D) is unaffected.
- The filed->commit leg (3870 s) mixes seat run(s), any door cooling, and
  wait for the 03:39Z drain window (362 s quiet before the segment, E6);
  no work-time claim is made from it. Attempt/FIX count for this row
  stays n/p until R1 lands (F5).
- The landed commit clock's meaning (preserved branch times vs lander
  apply stamps) is unresolved by the available clocks; that is exactly
  why R3 quotes a bracket with the condition named instead of a bound
  direction.
- Cohort n here is one allocated row plus the n=5 allocated wave (n=7
  git segment); F4's refill pattern is n=3 waves on one seat, not a
  fleet rate. git3/git4 hub times are n/p, so segment-wide hub order
  beyond the allocated five is not claimed (E7).

## Row handoff note

One file only: `studies/git8-wave30-landing-1212.md` (this file). No code
changed. Audited row `t_2612120234465420f1` landed as commit
`bd291cc0325a3ae5c04164a816c881e990cafa6e` at 2026-12-12T03:39:16Z (G,
verified E5), done note 2026-12-12T03:41:17Z (B). Follow-ups that decide
the open legs are R1 (per-row two-clock + READY stamp in the lander log)
and R2 (refill on the LANDED clock); no further study of this row's
clocks is needed — every surviving clock is in the Stage table above
(2026-12-12).

## FILES

- studies/git8-wave30-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK (red before this file existed: grep exit 2, measured
  2026-12-12): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave30-landing-1212.md`
  returned **60** dated lines (threshold: at least 5), measured
  2026-12-12 on the final file (checker sub-agent run, then re-measured).
- `python3 tools/study_freshness_check.py studies/git8-wave30-landing-1212.md`
  returned exit 0: `dated=12 oldest=2026-12-12 reference=2026-12-12`
  (checker sub-agent run, measured 2026-12-12).
- `python3 -m pytest -q` last line: `5069 passed, 4 skipped, 309 xfailed in 126.95s (0:02:06)`
  (checker sub-agent run, exit 0, measured 2026-12-12; this study-only
  file adds no code).
- `git status --porcelain` shows only this study file added by this row
  (a pre-existing harness edit to `opencode.json` was present at row start
  and is restored, not committed; measured 2026-12-12).
