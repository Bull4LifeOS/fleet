# git8 wave33 landing (fill11 audit): fill5 row t_26121203515377e28a, done 2026-12-12T04:41:42Z, landed commit 5e37979b86a7 verified

Study date: 2026-12-12
Seat: git8 · Audited row: `t_26121203515377e28a` (SL-GOAL study git8-wave30-landing-1212 [fill5]) · This fill11 row: `t_26121204480694f846`
Slug: `studies/git8-wave33-landing-1212.md`

Question: audit my just-landed row `t_26121203515377e28a` (done
2026-12-12T04:41:42Z, Tier B brief): full visible note chain
(claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if
any, squash equivalence verified myself (never taken from the lander
note alone), >=5 dated sources + ranked fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: this file is absent
  in this worktree and `git log --all --oneline -- studies/git8-wave33-landing-1212.md`
  is empty, so no other row landed this file first. Sibling wave33 studies
  for other seats (git1 `d734840`, git3 `9e93002`, git6 `703f23d`) exist on
  other refs after the HEAD freeze below and use different slugs; they do
  not stand this row down. This seat does not stand down.
- Scope note: `opencode.json` carries a pre-existing unstaged harness edit
  in this worktree (model/mcp config for this session, present at row
  start, measured 2026-12-12). DECIDED: it is not row work - it stays
  unstaged and uncommitted; this file is staged by explicit path, never
  `git add -A`, so the committed diff lists only this study file.
- Freezes: brief freeze = leader probe 2026-12-12T04:47:46Z (OPEN=0 for the
  eleven allocated seats, B); brief Intent window 2026-12-12T04:41:14Z to
  04:41:45Z vs allocation list 04:41:23Z to 04:41:45Z - both quoted under
  their own names, never merged (E7); clone HEAD freeze = `f4ea304727ec`
  at 2026-12-12T04:53:05Z (G, measured this run). Counts below are true
  only at their stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is
  claimed); **G** = measured in this clone this run (`git show` / `git log`
  / row-id decode / grep); **C** = code read this run; **D** = stdlib
  `datetime` arithmetic on the labelled inputs, recomputed this run.
  Missing hub clocks are written n/p (not published), never borrowed or
  invented.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit my landed fill5 row `t_26121203515377e28a` (done
  2026-12-12T04:41:42Z brief clock, Tier B): reconstruct its note chain
  SEEN/BURST/mirror -> READY at/by -> LANDED sha/at, price READY->LANDED
  or bracket it, say first-try or not, verify the landed sha myself
  instead of assuming squash equivalence, place git8 inside the 11-row
  wave33 segment, then rank fleet lessons (first = do first). Done-when:
  evidence table with timestamps + LANDED sha, >=5 dated sources, ranked
  conclusion, this file only, brief CHECK grep >=5, READY note with
  branch/sha + CHECK output.
- **BEST**: This row is the author row of the wave30 study, so its audit
  repeats the predecessor's test one wave later on a much larger cohort
  (n=11, not n=5): (a) is the commit->done band still moving, and is
  git8 still at its median; (b) does the refill leg still follow the
  probe clock a fourth time on this seat; (c) does the offset drift
  across the segment explain itself from the two spans (17 s git vs
  22 s hub). The honest deliverable is the verified legs, an explicit
  READY bracket, and a ranked rule that publishes both clocks per row.
- **DATA**: Brief clocks (B): eleven flips allocated 2026-12-12T04:41:23Z
  (git1, first) .. 04:41:45Z (git9, last), this row 04:41:42Z, Intent
  window stated 04:41:14Z..04:41:45Z, probe 2026-12-12T04:47:46Z OPEN=0
  each; fill3 seats git3/git4/git6 and fill15 seat git9 carry BURST
  brief-404 -> mirror -> READY -> LANDED chains in their allocations;
  git8's allocation is plain (no FIX, no mirror named). Git clocks (G):
  landed commit `5e37979b86a7` 2026-12-12T04:39:34Z, parent `adeaeb08`
  (git6), 1 file +350; wave33 segment `6600cf99adaf` (04:39:18Z) ..
  `04e1ca78de24` (04:39:35Z), 11 commits in one parent chain, span 17 s,
  after an 858 s quiet following `8cf267b4dfc5` (04:25:00Z). Code (C):
  `notes_of` drops note `at` (`burst/supervisor.py:102-106`, read
  2026-12-12); SEEN+READY post only after push + green pytest
  (`burst/supervisor.py:490-491`, read 2026-12-12); no `enqueued_at` in
  `superleader/`, `tools/`, `burst/` (grep exit 1, this run). No
  SEEN/BURST/READY note instant for this row exists in this checkout -
  those legs are brackets, never point values.
- **PLAN**: (1) decode filing instants from row ids; (2) resolve the
  landed commit in local git by subject grep and check ancestry, parent
  diff and byte-identity vs HEAD; (3) price the whole 11-row cohort on
  both clocks myself and test order equality, band and drift; (4) keep
  commit clock and done-note clock as separate legs; (5) bracket
  READY->LANDED inside [filed, done] with the clock-meaning condition
  named; (6) test the predecessor's R1/R2 rules against this landing
  (fourth refill leg on this seat); (7) rank rules, first = do first.
- **DONE-10/10**: stand-down clean; note-chain table with every stage
  measured, absent (n/p) or bracketed and its tier named; squash verdict
  from the local object, not the note text; READY->LANDED priced only as
  a labelled bracket; first-try verdict qualified by tier and scope;
  >=5 dated sources inventoried (aim 8-9); ranked conclusion with winner
  + first executable step; CHECK lines measured, not claimed; committed
  diff shows only this one studies file.

`tools/test_study_door.py` does not exist in this checkout (`tools/` read
2026-12-12 holds only `study_freshness_check.py`), so this in-file STUDY
note is the FIRST-GO record, per the predecessor practice
(`studies/git8-wave30-landing-1212.md:75-78`, 2026-12-12). Brief CHECK was
red before this file existed (grep exit 2, measured 2026-12-12).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212035153` parsed YYMMDDHHMMSS (house decode validated in predecessors, `studies/git8-wave30-landing-1212.md:84`) | `t_26121203515377e28a` | 2026-12-12T03:51:53Z | G (decode) | filing instant; left bracket for claim and READY |
| E2 | Claim/SEEN/READY/mirror hub notes for this row: instants n/p in this clone - no board export exists in-tree; repo grep for the row id hits only the landed wave30 study itself (`studies/git8-wave30-landing-1212.md:4,96,225,235`, this run) | `t_26121203515377e28a` | - | G (grep, this run) / C | early-chain stages are unmeasurable here; bracketed below, not estimated |
| E3 | READY mechanism: SEEN then `READY <branch> <sha12>` post only after branch push + pytest exit 0 (`burst/supervisor.py:490-491`); every other exit posts BURST. `notes_of` keeps `by`+`note`, drops the event `at` (`burst/supervisor.py:102-106`) | `burst/supervisor.py:102-106,490-491` | code read 2026-12-12 | C | READY precedes landing; its instant is hub-only, so READY->LANDED cannot be a point value from this checkout |
| E4 | Landed commit `5e37979b86a7fe2b7b90238a92463a48789597c3`, parent `adeaeb087078` (git6), adds `studies/git8-wave30-landing-1212.md` only (1 file, +350, -0); author = committer `B4L Fleet` 2026-12-11T23:39:34-05:00 = 2026-12-12T04:39:34Z; subject carries this row id | `t_26121203515377e28a` | 2026-12-12T04:39:34Z | G (`git show`, this run) | the landed commit; the allocation quotes no sha for any of the 11 rows, so this sha is verified here, not copied |
| E5 | Squash check (this run): subject grep over all refs = exactly one commit (`5e37979`); `git merge-base --is-ancestor 5e37979 HEAD` = yes; `git diff 5e37979 HEAD -- studies/git8-wave30-landing-1212.md` = 0 bytes; file history = only `5e37979`; no `burst/t_26121203515377e28a` ref survives in this clone | `t_26121203515377e28a` | measured 2026-12-12 | G | landed-object equivalence holds; branch-tip equivalence is unverifiable here and not claimed |
| E6 | Wave33 segment, commit clock: 11 commits `6600cf99adaf` 04:39:18Z .. `04e1ca78de24` 04:39:35Z (17 s span), gaps 3,1,2,2,1,2,1,2,2,1 s, one continuous parent chain on base `8cf267b4dfc5`; pre-segment commit `8cf267b4dfc5` at 04:25:00Z (858 s quiet before the segment); exactly the 11 allocated seats, no interleaved commit | main branch | 2026-12-12T04:39:18Z-04:39:35Z | G (`git log`, this run) | wave shape on the commit clock; git8 is segment position 10/11 |
| E7 | Wave done-note clock (brief): eleven allocated flips git1 04:41:23Z, git22 04:41:25Z, git10 04:41:27Z, git4 04:41:29Z, git5 04:41:31Z, git2 04:41:33Z, git3 04:41:35Z, git7 04:41:37Z, git6 04:41:40Z, git8 04:41:42Z, git9 04:41:45Z (22 s span, gaps 2,2,2,2,2,2,2,3,2,3 s); the brief Intent separately states the window as 04:41:14Z-04:41:45Z - its start is 9 s before the first allocated flip and no seat is named for it | 11-row allocated cohort | 2026-12-12T04:41:23Z-04:41:45Z (allocation); 04:41:14Z-04:41:45Z (Intent) | B (fill11 brief) | wave shape on the note clock; Intent and allocation are quoted separately and never merged (F6) |
| E8 | Cohort offsets (brief done minus git commit, n=11, recomputed this run): 125,124,125,125,125,126,126,127,128,128,130 s in git order; median 126 s, mean 126.27 s, spread 6 s; hub order == git order 11/11, zero inversions | cohort | 2026-12-12 | D (E6/E7 inputs) | this wave's band is 124-130 s; git8's 128 s is position drift, not a break (F2) |
| E9 | Done/LANDED note for the audited row | `t_26121203515377e28a` | 2026-12-12T04:41:42Z | B (fill11 brief, git8 allocation) | commit -> LANDED leg = 128 s (D); LANDED -> probe leg = 364 s (D, E11) |
| E10 | First-try evidence: the landed file embeds its builder's green CHECK (pytest last line `5069 passed, 4 skipped, 309 xfailed`, `studies/git8-wave30-landing-1212.md:345-347`); single commit ever touched the file (E5); brief names no FIX->todo and no mirror leg for this row (plain allocation line; named FIX/mirror chains belong to other seats, E12) | `t_26121203515377e28a` | 2026-12-12 | G + B | first-try at artefact level; per-row board FIX notes, if any existed, are n/p in this clone (E2) and are not claimed absent |
| E11 | Leader probe: all eleven seats OPEN=0; LANDED -> probe = 364 s for git8 (D); this fill11 row filed 2026-12-12T04:48:06Z (row-id decode, E1 family); other open rows at brief freeze stated separately - 16 fill16 rows claimed-stuck BURST brief-404 (mirror lag), git15 WORKFLOW-PATCH row evidence only, HELP-blocked 7 still blocked as separate rows | git8 seat / cohort | probe 2026-12-12T04:47:46Z; this row filed 2026-12-12T04:48:06Z | B (fill11 brief, probe + other-rows list) + G (decode) | LANDED -> refill leg 384 s (D); freeze context only, none of it is this row's chain |
| E12 | Brief-404/mirror cohort context: the fill11 allocations name BURST 404 -> mirror -> READY -> LANDED chains for the fill3 seats (git3, git4, git6) and the fill15 seat (git9), and a plain line for git8; the 16 fill16 claimed-stuck rows are mirror-lag context at the same freeze | git3/git4/git6/git9 rows; fill16 cohort | 2026-12-12 | B (fill11 brief) | mirror lag is a cohort leg for four allocated seats, not a leg evidenced for git8 (E10); no mirror instant is transferred to this row |
| E13 | Sibling wave33 audits on other refs (post-freeze, not in HEAD): git1 `d734840` (subject `t_26121203525107b859`), git3 `9e93002`, git6 `703f23d`/`b28df80` - independent recomputations of the same 11-commit segment, offsets and order equality | cohort | commits 2026-12-12T04:56:27Z-04:59:54Z | G (`git log --all`, this run) | cohort numbers are cross-checked by three other seats; this file's numbers were recomputed here, not copied (E6-E8) |

## Wave33 allocated cohort (recomputed 2026-12-12, stdlib `datetime` from E1/E4/E6/E7)

| Seat | Row | Filed (decode) | Commit (git, G) | Done (brief, B) | filed->commit | commit->done | filed->done |
|---|---|---|---|---|---|---|---|
| git1 | `t_26121203525107b859` | 2026-12-12T03:52:51Z | `6600cf99adaf` 04:39:18Z | 04:41:23Z | 2787 s | 125 s | 2912 s |
| git22 | `t_2612120340457d664d` | 2026-12-12T03:40:45Z | `673ad4ebe17e` 04:39:21Z | 04:41:25Z | 3516 s | 124 s | 3640 s |
| git10 | `t_2612120316210b91a2` | 2026-12-12T03:16:21Z | `86c8e7c730bf` 04:39:22Z | 04:41:27Z | 4981 s | 125 s | 5106 s |
| git4 | `t_2612120253143f6a08` | 2026-12-12T02:53:14Z | `2a068a14c507` 04:39:24Z | 04:41:29Z | 6370 s | 125 s | 6495 s |
| git5 | `t_26121203530770928e` | 2026-12-12T03:53:07Z | `640c05b202d1` 04:39:26Z | 04:41:31Z | 2779 s | 125 s | 2904 s |
| git2 | `t_26121203525768deba` | 2026-12-12T03:52:57Z | `ca098873a0d5` 04:39:27Z | 04:41:33Z | 2790 s | 126 s | 2916 s |
| git3 | `t_261212025312a64773` | 2026-12-12T02:53:12Z | `3eef25905486` 04:39:29Z | 04:41:35Z | 6377 s | 126 s | 6503 s |
| git7 | `t_26121203531115f31b` | 2026-12-12T03:53:11Z | `d67e42526ae6` 04:39:30Z | 04:41:37Z | 2779 s | 127 s | 2906 s |
| git6 | `t_261212025315ffa5d5` | 2026-12-12T02:53:15Z | `adeaeb087078` 04:39:32Z | 04:41:40Z | 6377 s | 128 s | 6505 s |
| git8 | `t_26121203515377e28a` | 2026-12-12T03:51:53Z | `5e37979b86a7` 04:39:34Z | 04:41:42Z | 2861 s | 128 s | 2989 s |
| git9 | `t_2612120316197bf26f` | 2026-12-12T03:16:19Z | `04e1ca78de24` 04:39:35Z | 04:41:45Z | 4996 s | 130 s | 5126 s |

Filed times fall in clusters by fill: 02:53 fill3 rows (filed->commit
6370-6377 s, the long legs, carrying the brief-named BURST-404 -> mirror
wait, E12), 03:16 fill15 rows (4981-4996 s, same named chain), git22 at
03:40 (3516 s, plain allocation), and a fresh 03:51-03:53 cluster
(2779-2861 s) holding git8. All eleven commits land inside one 17 s
segment after an 858 s quiet (E6): the long leg is wait-for-drain (and,
for the fill3/fill15 clusters, the named mirror wait), not seat pace (F3).

## Stage durations (audited row, computed 2026-12-12, stdlib `datetime` from E1/E4/E9/E11)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> commit | 2026-12-12T03:51:53Z -> 04:39:34Z | **2861 s = 47m41s** (95.7% of filed->done) | D (E1/E4) |
| commit -> LANDED note | 04:39:34Z -> 04:41:42Z | **128 s = 2m08s** (4.3%) | D (E4/E9) |
| **filed -> LANDED (total)** | 03:51:53Z -> 04:41:42Z | **2989 s = 49m49s** | D (E1/E9) |
| filed -> claim | inside [filed, commit] | bracket 0-2861 s | D (E1/E4; E2/E3) |
| READY -> LANDED | READY instant n/p (E2/E3); READY follows filing, precedes LANDED | bracket 0-2989 s; **not** the 128 s leg above | D (E1/E9; E3) |
| LANDED -> zero-seat probe | 04:41:42Z -> 04:47:46Z | 364 s = 6m04s | D (E9/E11) |
| LANDED -> refill row filed | 04:41:42Z -> 04:48:06Z | 384 s | D (E9/E11) |

Conditional narrowing, named not assumed: *if* the landed commit clock
(04:39:34Z, E4) were the preserved original branch-commit clock, READY
(E3: READY posts at branch push, before any landing) would precede it
and READY->LANDED would exceed 128 s; *if* the commit clock is the
lander's own apply stamp (the wave33 reading: eleven commits authored
1-3 s apart in one segment cannot be eleven builder finish times, E6),
READY precedes the apply likewise and the bound is the same direction -
but under the wave30 reading (preserved clocks, READY after the branch
commit) the bound flips to <=128 s. The two clocks' cadences (E6/E7)
cannot split these readings in-clone, so no conditional bound is quoted
as the latency: 128 s is commit->done only.

## Squash-equivalence verdict (verified, not assumed)

The fill11 allocation quotes a done time (04:41:42Z, B) and no LANDED
sha for git8 - in fact for none of the eleven rows - so the sha had to
be recovered and proved here (E4/E5): subject grep over all refs returns
exactly one commit for this row id, `5e37979b86a7`; it is an ancestor of
HEAD `f4ea304727ec`; its parent diff adds exactly the one intended file
(+350), against parent `adeaeb08` (git6, the previous segment commit);
and that file is byte-identical between `5e37979` and HEAD (0-byte
diff). Three sibling seats independently verified their own commits the
same way on other refs (E13). What cannot be verified here is equality
with the builder branch tip: no `burst/t_26121203515377e28a` ref
survives in this clone (E5), and author = committer on the lander
commit. Verdict: **landed-object equivalence holds** (the sha on main
is the landed work, intact); **branch-tip equivalence is unverifiable
in this checkout** and is not claimed.

## Findings

**F1 - READY->LANDED is still a bracket, for the third wave running on
this seat.** Claim/SEEN/READY instants are hub-only (E2); `notes_of`
still drops the event `at` (`burst/supervisor.py:102-106`, C, read
2026-12-12, unchanged since both predecessors read it) and no
`enqueued_at` exists in `superleader/`/`tools/`/`burst/` (grep exit 1,
this run). The wave27 study's R1 (two clocks printed together per
landed row), repeated as wave30's R1, therefore remains unbuilt one
landing later on the same seat's own row: READY->LANDED is the
0-2989 s bracket above, and the measurable 128 s leg is a different
quantity (commit apply -> board flip). Quoting 128 s as "READY wait"
would invent the READY instant.

**F2 - The band moved again; there is no git8 break, and the drift
across the segment explains itself.** Offsets this wave run 124-130 s
(median 126 s, mean 126.27 s, spread 6 s, n=11, E8) against wave30's
120-123 s (median 121 s, n=5) and wave27's 198-217 s (n=20): no fixed
correction converts one clock to the other, for the third wave running.
Within wave33 the offsets drift upward through the segment (125, 124,
125, 125, 125, 126, 126, 127, 128, 128, 130 s in git order) because the
hub span (22 s) exceeds the git span (17 s) by exactly the 5 s of drift:
the flip pass runs at an even 2-3 s cadence (E7) while squash gaps run
1-3 s (E6), so later seats accumulate the span difference. git8's
128 s (segment position 10/11, median +2 s) is that position effect,
not seat pace - the mirror image of wave27, where a single 19 s git
gap meeting a 2 s hub gap at exactly this seat looked like a break.

**F3 - Order is drain order on both clocks; the long legs are filing
clusters waiting, not seat work.** Hub order equals git order row for
row, 11/11, zero inversions (E8); commit count equals allocated flip
count, 11 = 11, with no interleaved commit (E6) - against wave29's
25-vs-24 gap. Filed->commit legs run 2779-6377 s across the cohort
while all eleven commits land in 17 s after an 858 s quiet (E6, cohort
table): the legs cluster by fill (02:53 fill3 ~6370 s, 03:16 fill15
~4990 s, fresh 03:51-03:53 cluster ~2800 s, cohort table), and the two
long clusters are exactly the seats whose allocations name the
BURST-404 -> mirror wait (E12). git8's 2861 s sits in the fresh
cluster; position and filing lag price queue order only.

**F4 - The seat refilled on the probe clock a fourth time; the leg
shrank because the probe came sooner.** Same seat, successive waves
(wave30 F4 plus this run): LANDED -> probe -> refill row filed =
403 s -> 20 s (total 423 s), 363 s -> 13 s (376 s), 621 s -> 15 s
(636 s), now 364 s -> 20 s (384 s) (E11, D; first three legs from
`studies/git8-wave30-landing-1212.md:189-198`). The driver did not
change - assignment follows the probe (13-20 s after it, four times),
not the LANDED note - while the LANDED->probe leg, and with it the
total, fell from 621 s to 364 s this wave. The seat sat
idle-assignable for ~6 minutes with its LANDED note already posted.
Four waves on one seat is still n=4 for the mechanism, stated as a
pattern to fix (R2), not a fleet rate.

**F5 - First-try at the evidence-available level; attempt count n/p.**
One commit ever touched the landed file (E5), it embeds the builder's
own green suite line (E10), and the brief names no FIX round and no
mirror leg for this row - the chains it does name (fill3, fill15)
belong to other seats' rows (E12). So this row landed first-try as far
as clone + cohort evidence reach; a board-only FIX round leaving no
commit would be invisible here (E2), and no absolute first-try claim
is made. Kit K05 (new READY after a FIX) has no evidenced FIX to answer
for this row.

**F6 - Two quoting gaps this wave: no LANDED sha for any row, and a
9 s Intent window with no seat.** The allocation quotes shas for
0/11 rows (E4), so every seat's sha had to be recovered by subject grep
- this file's E5 recipe, independently run by the git1/git3/git6
siblings (E13). Separately, the brief Intent window starts 04:41:14Z,
9 s before the first allocated flip (git1, 04:41:23Z), with no seat
named for that instant (E7): window text and allocation list are two
different clocks' statements and must be quoted separately, never
merged into one span. A lander note quoting the sha beside done_at for
every row, and naming the window's first flip, would make both gaps
one command instead of a search.

## Distinction table (successive git8 rows, do not conflate)

| Row | Role | Filed (decode) | Commit (git) | Done (brief) |
|---|---|---|---|---|
| `t_2612120150172bffe5` | fill21 study `git8-r27-landing-1212`; subject of the wave27 study | 2026-12-12T01:50:17Z | `41b12d78b3f4` 2026-12-12T02:25:11Z, 1 file +289 | 2026-12-12T02:28:30Z |
| `t_2612120234465420f1` | fill20 study `git8-wave27-landing-1212`; subject of the wave30 study | 2026-12-12T02:34:46Z | `bd291cc0325a` 2026-12-12T03:39:16Z, 1 file +329 | 2026-12-12T03:41:17Z |
| `t_26121203515377e28a` | fill5 study `git8-wave30-landing-1212`; **audited here** | 2026-12-12T03:51:53Z | `5e37979b86a7` 2026-12-12T04:39:34Z, 1 file +350 | 2026-12-12T04:41:42Z |
| `t_26121204480694f846` | this fill11 study `git8-wave33-landing-1212` | 2026-12-12T04:48:06Z | - (this file) | - |

## Sources

Date classes: tool/data sources within 60 days of 2026-12-12; methods
within 2 years; proven math any age (named, not counted in the dated
tally). Thresholds per `tools/study_freshness_check.py` (S8).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill11 brief t_26121204480694f846 (this task): eleven flips allocated 04:41:23Z-04:41:45Z, git8 done 04:41:42Z, Intent window 04:41:14Z-04:41:45Z, probe 2026-12-12T04:47:46Z OPEN=0, fill3/fill15 mirror chains, other-open-rows lists (E11/E12) | 2026-12-12 | data (board relay), 0d | E7, E9, E11, E12 |
| S2 | Landed commit `5e37979b86a7fe2b7b90238a92463a48789597c3` (audited row), 1 file +350, author = committer | 2026-12-12T04:39:34Z | tool/git, 0d | E4, E5, squash verdict |
| S3 | Wave33 segment + pre-segment measured this run: 11 commits `6600cf99adaf`..`04e1ca78de24` 2026-12-12T04:39:18Z-04:39:35Z (17 s), one parent chain on `8cf267b4dfc5`, pre-segment `8cf267b4dfc5` 04:25:00Z (858 s quiet) | 2026-12-12 | tool/git, 0d | E6, E8, F2/F3 |
| S4 | `studies/git8-wave30-landing-1212.md` (the landed work itself, at `5e37979`): predecessor legs, 120-123 s band (n=5), refill legs 423/376/636 s, R1-R5, embedded pytest `5069 passed` at `:345-347` | 2026-12-12 | tool/study, 0d | E10, F1-F5 tests vs predecessor, Distinction table |
| S5 | `studies/git8-wave27-landing-1212.md`: the wave27 two clocks (198-217 s band, n=20, git8 break), first refill legs | 2026-12-12 | tool/study, 0d | F2 band history, F4 refill history |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:490-491` (SEEN/READY only on push + green pytest), this worktree | read 2026-12-12 | tool/code, 0d | E2, E3, Stage brackets, F1 |
| S7 | Clone HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (`Feed: 7 planned briefs filed as board rows, 0 dropped`), child of the last cohort commit, the freeze this file was measured against | 2026-12-12T04:53:05Z | tool/git, 0d | E5 ancestor/byte-identity, freeze |
| S8 | `tools/study_freshness_check.py`: 60-day tool / 2-year method thresholds; `tools/test_study_door.py` absent (`tools/` read 2026-12-12, only `study_freshness_check.py` present) | 2026-12-12 | tool/code, 0d | STUDY-note placement, CHECK |
| S9 | Sibling wave33 audits on other refs: `studies/git1-wave33-landing-1212.md` at `d734840` (2026-12-12T04:59:54Z), `studies/git3-wave33-landing-1212.md` at `9e93002`, `studies/git6-wave33-landing-1212.md` at `703f23d` - same segment, offsets and order equality recomputed independently | 2026-12-12 | tool/study, 0d | E13 cross-check, F6 |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data
class of the 2026-12-12 study date. Proven math (not counted): duration
arithmetic, median/mean over the n=11 offsets (any age). Nearest
predecessor and the gap it leaves: S4 prices the wave30 two clocks
(n=5 allocated, offset 120-123 s, no break) and ranks two-clock
reporting first, but its band, its segment (n=7 git) and its refill leg
(636 s) are single-wave readings; this file tests all three on the next
wave at n=11 (E8/F2, E6/F3, E11/F4) and finds the band moved +5 s median
with a span-drift explanation, order equality exact at 11/11, and the
refill driver still on the probe clock while its total fell to 384 s.

## Ranked rules for wave landings (first = do first)

Criteria: decidability of the next wave first, then refill latency, then
no invented numbers. Winner is R1.

1. **R1 - Stamp both clocks + READY per landed row, in the lander log.**
   One line per landed row at landing: READY instant (`at`/`by`, which
   the board already writes and `notes_of` drops, E3/S6), landed sha,
   commit time (G), LANDED-note time (B), chain position. Three waves
   now prove no constant correction can substitute: offsets ran
   198-217 s on wave27, 120-123 s on wave30 and 124-130 s on wave33
   (F2), so only per-row stamps make READY->LANDED a measurement
   instead of the 0-2989 s bracket (F1).
2. **R2 - Refill on the LANDED clock, not the probe clock.** Same seat,
   four waves: LANDED->refill 423 s, 376 s, 636 s, now 384 s, in every
   case 13-20 s after a probe rather than at the LANDED note (F4).
   Assign the replacement row when the LANDED note posts; let the probe
   confirm OPEN instead of causing the refill. At this wave's measured
   values that removes ~364 s of seat-idle per landing (E9/E11, D).
3. **R3 - Quote READY->LANDED only as a labelled bracket until R1 lands.**
   This row: bracket 0-2989 s (filed->LANDED, D); the 128 s
   commit->LANDED leg and the 2861 s filed->commit leg are different
   quantities and must never be relabelled as READY wait or work time
   (Stage table, F1). Conditional bounds whose direction flips with the
   commit-clock meaning are named in the Stage table, not voted on.
4. **R4 - Quote the LANDED sha in the allocation/lander note for every
   row, and verify it by diff anyway.** This allocation quoted shas for
   0/11 rows (E4/F6); git8's was recovered by subject grep + ancestor +
   parent-diff + byte-identity (E5), as the git1/git3/git6 siblings
   independently did for theirs (E13). With the sha quoted that is one
   command; without the check it is still a claim - cite landed-object
   equivalence for what was checked, never branch-tip equivalence (E5).
5. **R5 - Read wave position as drain order, and publish n + freeze.**
   Hub order == git order 11/11 and 11 commits == 11 flips here (F3);
   offsets drift across the segment by the span difference (22 s hub
   minus 17 s git = 5 s, F2), so a late seat's larger offset is
   position, not pace. Every wave claim states its clock tier (B/G),
   its n (11 allocated == 11 git this wave), its freeze (probe
   2026-12-12T04:47:46Z B; HEAD `f4ea304727ec` G), and quotes the Intent
   window and the allocation list separately (F6).

First executable step: **R1** as one log line in the landing snapshot
loop (`superleader/landing_process.py:983-987`, code read 2026-12-12)
emitting READY `at`/`by`, landed sha, commit time, LANDED time and
chain position per landed row, with a test asserting the five fields -
red first, then green. It changes no land/hold verdict; it makes
R2/R3 measurable on the next wave and splits the two clock readings
left open in F2.

## Risks and open questions

- Hub clocks (done instants/order, probe freeze, other-open-rows lists,
  E7/E9/E11/E12) are Tier B (brief-relayed); only filed/commit/cohort
  clocks were re-measured in this clone. If a hub export contradicts a
  brief instant, E9 and every D leg using it must be re-issued, not
  patched silently; filed->commit (2861 s, G/D) is unaffected. The
  sibling audits in E13 share the same Tier B inputs, so they check the
  git side independently, not the hub side.
- The filed->commit leg (2861 s) mixes seat run(s), any door cooling,
  and wait for the 04:39Z drain window (858 s quiet before the segment,
  E6), and for the fill3/fill15 cohort legs the brief-named mirror wait
  (E12); no work-time claim is made from it. Attempt/FIX count for this
  row stays n/p until R1 lands (F5).
- The landed commit clock's meaning (preserved branch times vs lander
  apply stamps) is unresolved by the available clocks; that is exactly
  why R3 quotes a bracket with the condition named instead of a bound
  direction.
- Cohort n here is one allocated row plus the n=11 allocated wave
  (n=11 git segment, equal this wave); F4's refill pattern is n=4 waves
  on one seat, not a fleet rate. The Intent window's first 9 s (E7) are
  unexplained by any named seat and are not assigned here.

## Row handoff note

One file only: `studies/git8-wave33-landing-1212.md` (this file). No code
changed. Audited row `t_26121203515377e28a` landed as commit
`5e37979b86a7fe2b7b90238a92463a48789597c3` at 2026-12-12T04:39:34Z (G,
verified E5), done note 2026-12-12T04:41:42Z (B). Follow-ups that decide
the open legs are R1 (per-row two-clock + READY stamp in the lander log)
and R2 (refill on the LANDED clock); no further study of this row's
clocks is needed - every surviving clock is in the Stage table above
(2026-12-12).

## FILES

- studies/git8-wave33-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK (red before this file existed: grep exit 2, measured
  2026-12-12): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave33-landing-1212.md`
  returned **70** dated lines (threshold: at least 5), measured
  2026-12-12 on the final file (checker sub-agent run, then re-measured).
- `python3 tools/study_freshness_check.py studies/git8-wave33-landing-1212.md`
  returned exit 0: `dated=15 oldest=2026-12-12 reference=2026-12-12`
  (checker sub-agent run, measured 2026-12-12).
- `python3 -m pytest -q` last line: `5069 passed, 4 skipped, 309 xfailed in 104.69s (0:01:44)`
  (checker sub-agent run, exit 0, measured 2026-12-12; this study-only
  file adds no code).
- `git status --porcelain` shows only this study file added by this row
  (a pre-existing harness edit to `opencode.json` was present at row
  start, stays unstaged/uncommitted by the DECIDED scope note above,
  and the commit stages this file by explicit path; measured 2026-12-12).
