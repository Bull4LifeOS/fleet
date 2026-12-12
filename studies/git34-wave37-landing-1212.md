# Wave37 landing: git34's row `t_261212054940772b9b` — 2026-12-12

Slug: `git34-wave37-landing-1212` · Date: 2026-12-12 · Seat: git34 · This row: `t_2612120623449c78d6`
Subject row: `t_261212054940772b9b` (`SL-GOAL study git34-wave35-firstflip-1212 [fill23]`,
brief-stated done 2026-12-12T06:19:58Z, 20th of 23 allocated in the wave37 block)

FILES: studies/git34-wave37-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git34-wave37-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git34-wave37-landing-1212.md`
  is empty (0 lines), so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git34-wave37-landing-1212.md` -> grep exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T06:23:03Z (OPEN=0 for each allocated
  seat, tier B, 185 s after the subject hub second); clone HEAD freeze =
  `406e28280acd` at 2026-12-12T06:53:20Z (git, tier G). Every count below is true
  only at its stated freeze; brief context at the probe (~26 claimed git rows remain
  post-wave, pre-wave READY-no-verdict snapshot; git15 row todo re-offered, FIX closed
  at main `3adb381`, orchestrator resume pending engine, evidence only; Fill16b/fill5b
  rows claimed-stuck BURST brief-404 mirror lag; 7 HELP-blocked rows still blocked, with
  separate blocked rows for the git13/git28 seats) is tier B at 2026-12-12T06:23:03Z
  and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill23b git34 allocation: audit the just-landed row
  `t_261212054940772b9b` (brief-stated done 2026-12-12T06:19:58Z): reconstruct its
  note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), measure
  READY->LANDED latency and first-try vs FIX-rounds, and check brief-404/mirror
  lag. Deliverable: this one file — evidence table with timestamps + LANDED sha,
  >=5 dated sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own study
  `studies/git34-wave35-firstflip-1212.md` (the very file the subject row landed,
  commit `c07b04c5f41e`, 2026-12-12T06:15:02Z) already fixed the blob-proof,
  distinction-table and stage-duration forms for this seat; it also owns the
  wave-order test this wave re-runs at n=23 allocated / 25 commits.
  `superleader/land_gate.py` (2026-12-09) is the rule a lander mirrors. This study
  replays only the subject row's git identity and wave position. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (2026-12-12T06:53:20Z). Subject
  landed commit `c07b04c5f41e7c350da4fd452adab3b2c8de0ef8`: resolves, ancestor
  of HEAD, subject names git34 + `t_261212054940772b9b`, 1 file
  (`studies/git34-wave35-firstflip-1212.md`, 374 insertions), parent
  `9c95806fef0c` (git17, 2026-12-12T06:14:25Z); git stamp
  `2026-12-12T01:15:02-05:00` converts to 2026-12-12T06:15:02Z (G);
  `git log --all --grep=t_261212054940772b9b` = exactly one commit (G); blob at
  the subject commit equals blob at HEAD,
  `e0090dfe0b54ebcdbc9eece6d0b9d8d7a48345cf` (G). Hub LANDED second
  2026-12-12T06:19:58Z, wave window, probe and the other 22 allocated done
  seconds are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds
  `study_freshness_check.py`), so this note ships inside the deliverable, per
  the precedent in the subject file itself
  (`studies/git34-wave35-firstflip-1212.md:28-79`) and in
  `studies/git34-wave31-landing-1212.md:9-59`.
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, blob equality); (3) replay
  all 23 allocated rows + the 2 unallocated block commits the same way and join
  the brief hub seconds (B) as lags (D); (4) stage table filed -> commit -> hub,
  with READY left n/p and READY->LANDED bounded, not invented; (5) wave-order
  test git vs hub (n=23 allocated, 253 pairs); (6) FIX/first-try and brief-404
  reading against the brief (no FIX leg named for this row; separate blocked
  rows for git13/git28 seats are distinct rows); (7) boundary check against the
  second block starting 2026-12-12T06:24:38Z; (8) ranked conclusion, sources,
  CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave37-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `c07b04c5f41e`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (pre-existing harness `opencode.json` edit excluded);
  full suite green with the count on the READY note.

## Question

Was git34's row landed cleanly inside the wave37 block, and what did the lander
have to see before the brief-stated hub flip at 2026-12-12T06:19:58Z? Three
sub-questions decide it: (a) does a git commit naming git34 +
`t_261212054940772b9b` exist, land exactly the allocated file, and sit where the
hub order puts it? (b) does its committer time, converted to UTC, sit coherently
before the hub LANDED second, and does git order track hub order for the
allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED latency, or a
FIX/first-try verdict be read from this clone at all — and if not, what bounds
are honest?

A naming hazard decides how (a) must be answered: the brief calls this wave
wave37 (cycle149 replacements, fill23b), while the subject commit and its file
say wave35/[fill23] and block-mates say wave34/wave35, SL-X, SL-E or SL-PLAN,
from fill23/fill16b cohorts (all tier G subjects, 2026-12-12). Identity below
is therefore paired by row id in the commit subject, never by wave label and
never by clock proximity.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git34-wave35-firstflip-1212.md` (subject file, commit `c07b04c5f41e`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 28-79), blob-equality proof, distinction table for successive git34 rows, wave35 first-flip census (25 commits, 253/253 concordant) | It audits its own subject row (wave31-study row, hub 2026-12-12T05:43:28Z), not its own landing at 2026-12-12T06:19:58Z |
| `studies/git34-wave31-landing-1212.md` (git34, commit `627154fdc740`, 2026-12-12) | Two-clocks method, wave31 census, lag band, NIC hub legs for the earlier wave | Subject-of-subject history only; cited for the decode rule, not re-audited |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window | The mirror, not the lander: no `burst_lander` code or board DB is in this clone, so its application here is a reconstruction, labelled as such |

## Distinction table (successive git34 rows, do not conflate)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_2612120418497750a6 (subject-of-subject) | 2026-12-12T04:18:49Z | `studies/git34-wave31-landing-1212.md` | `627154fdc740` 2026-12-12T05:39:23Z | 2026-12-12T05:43:28Z |
| **t_261212054940772b9b (subject of this study)** | **2026-12-12T05:49:40Z** | **`studies/git34-wave35-firstflip-1212.md`** | **`c07b04c5f41e` 2026-12-12T06:15:02Z** | **2026-12-12T06:19:58Z (20th of 23 allocated, tier B)** |
| t_2612120623449c78d6 (this fill23b row) | 2026-12-12T06:23:44Z | `studies/git34-wave37-landing-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 34-94 minutes; the subject
row's own file is the audit of the previous git34 row, not of itself. The last
row's filing decode (2026-12-12T06:23:44Z, tier G-derived) is 41 s after the
brief probe second (tier B) — the refill row follows the zeroing probe, it
does not precede it.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212054940772b9b` (row-id decode `261212054940`) | 2026-12-12T05:49:40Z | G (decode; house decode in `studies/git34-wave31-landing-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 28-79 of `studies/git34-wave35-firstflip-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no branch named `*054940772b9b*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `c07b04c5f41e7c350da4fd452adab3b2c8de0ef8`, subject names git34 + row, 1 file (`studies/git34-wave35-firstflip-1212.md`, 374 insertions), parent `9c95806fef0c3ef396e65ec6497beb002a426e3e` | committer 2026-12-12T06:15:02Z (`2026-12-12T01:15:02-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `406e28280acd`, single allocated file; path history for that file is this single commit | Any hub note text — git carries no notes |
| 7 | Squash equivalence of the landed sha | blob `e0090dfe0b54ebcdbc9eece6d0b9d8d7a48345cf` at `c07b04c5f41e` == blob at HEAD `406e28280acd` | G | The landed content is byte-identical to what is on main HEAD — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T06:19:58Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 296 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on the 296 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T06:53:20Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; this fill23b brief was readable at claim this run | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12; brief names brief-404 only for Fill16b/fill5b rows (tier B) |
| 11 | Leader OPEN=0 probe for git34 | 2026-12-12T06:23:03Z, 185 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill23b study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4, 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T05:49:40Z -> 06:15:02Z | 1522 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 06:15:02Z -> 06:19:58Z | 296 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 05:49:40Z -> 06:19:58Z | 1818 s | 296 s is ~16% of the total |
| READY -> hub LANDED | READY at n/p -> 06:19:58Z | >296 s and <=1818 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 06:19:58Z -> 06:23:03Z | 185 s | B clocks |
| Probe -> this row filed | 06:23:03Z -> 06:23:44Z | 41 s | B+G-derived decode |

## Wave-order test — does hub order track commit order? (D, n=23 allocated)

Replayed 2026-12-12 at HEAD `406e28280acd`: the block after pre-block parent
`2a2d6991d561` (2026-12-12T05:54:36Z, tier G) is 25 commits
(2026-12-12T06:09:55Z-06:15:43Z, span 348 s, tier G, converted from -05:00
stamps); every allocated row below resolves to exactly one `--all --grep`
commit, an ancestor of HEAD (verified for all 23, tier G), naming its seat +
row and landing exactly one studies (or study-doc) file, except the two
unallocated commits noted. Hub LANDED seconds are brief tier B; lags are
derived (D). Commit shas shown truncated to 12; full subject sha in row 6.

| Pos (git, 25-block) | Seat | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | git2 | efb463ecee18 | 2026-12-12T06:09:55Z | 2026-12-12T06:18:08Z | 493 |
| 2 | git4 | 1dc31dea65e7 | 2026-12-12T06:10:16Z | 2026-12-12T06:18:14Z | 478 |
| 3 | git1 | b3fad8bf223a | 2026-12-12T06:10:40Z | 2026-12-12T06:18:21Z | 461 |
| 4 | git5 | 3b9cfcc74769 | 2026-12-12T06:11:06Z | 2026-12-12T06:18:25Z | 439 |
| 5 | git3 (unallocated, SL-PLAN I) | 9a4dd8a103e9 | 2026-12-12T06:11:33Z | n/p in allocation | — |
| 6 | git7 | 204c0454b029 | 2026-12-12T06:12:04Z | 2026-12-12T06:18:42Z | 398 |
| 7 | git33 | 6d693c9f2bb1 | 2026-12-12T06:12:15Z | 2026-12-12T06:18:50Z | 395 |
| 8 | git20 | 308959879395 | 2026-12-12T06:12:21Z | 2026-12-12T06:18:55Z | 394 |
| 9 | git32 | b3bd1a62d644 | 2026-12-12T06:12:26Z | 2026-12-12T06:18:58Z | 392 |
| 10 | git26 | ef4e6254a438 | 2026-12-12T06:12:39Z | 2026-12-12T06:19:02Z | 383 |
| 11 | git28 | b0fa3ec22148 | 2026-12-12T06:12:45Z | 2026-12-12T06:19:08Z | 383 |
| 12 | git13 | 8c4b27b815de | 2026-12-12T06:12:55Z | 2026-12-12T06:19:13Z | 378 |
| 13 | git22 | 18fd2f15791c | 2026-12-12T06:13:11Z | 2026-12-12T06:19:19Z | 368 |
| 14 | git12 | eea772fd2bc4 | 2026-12-12T06:13:24Z | 2026-12-12T06:19:27Z | 363 |
| 15 | git14 | 00f91f0d2f62 | 2026-12-12T06:13:31Z | 2026-12-12T06:19:31Z | 360 |
| 16 | git36 | 3d2b15e83c83 | 2026-12-12T06:13:38Z | 2026-12-12T06:19:36Z | 358 |
| 17 | git16 | bef123b5d8d6 | 2026-12-12T06:13:45Z | 2026-12-12T06:19:42Z | 357 |
| 18 | git19 | ef202ab14162 | 2026-12-12T06:13:53Z | 2026-12-12T06:19:46Z | 353 |
| 19 | git37 | 9d9e9262dd78 | 2026-12-12T06:14:03Z | 2026-12-12T06:19:51Z | 348 |
| 20 | git17 | 9c95806fef0c | 2026-12-12T06:14:25Z | 2026-12-12T06:19:54Z | 329 |
| 21 | **git34** | **c07b04c5f41e** | **2026-12-12T06:15:02Z** | **2026-12-12T06:19:58Z** | **296** |
| 22 | git23 | 57ae91f210c3 | 2026-12-12T06:15:12Z | 2026-12-12T06:20:06Z | 294 |
| 23 | git6 (unallocated, SL-PLAN E F) | 375a53e85349 | 2026-12-12T06:15:23Z | n/p in allocation | — |
| 24 | git39 | 3cf525ba64d0 | 2026-12-12T06:15:35Z | 2026-12-12T06:20:15Z | 280 |
| 25 | git40 | 1bea9e646745 | 2026-12-12T06:15:43Z | 2026-12-12T06:20:17Z | 274 |

Readings (D, G order vs B order):

1. **Order tracks exactly.** Git order and hub order agree seat-for-seat for
   all 23 allocated rows (253/253 concordant pairs, D). The subject sits at
   git position 21 of 25 and hub position 20 of 23 allocated — the difference
   is exactly the one unallocated commit before it (pos 5).
2. **The 2 unallocated commits are named, their hub seconds are not.**
   git3-PLAN-I `9a4dd8a103e9` (pos 5) and git6-PLAN-E-F `375a53e85349`
   (pos 23) sit inside the block (all tier G) but the fill23b allocation
   gives no hub second for either. So hub ranks are stated out of 23
   allocated, git ranks out of 25 commits — never a bare rank out of 25 on
   the hub clock.
3. **The lag tapers, non-increasing.** Allocated lags run 493 s (pos 1) to
   274 s (pos 25 of block), mean 372.8 s, median 368 s (n=23, D), never
   rising (one flat pair, git26/git28 at 383 s). The subject's 296 s at
   pos 21 is near the tail, not a stall: the preceding git17->git34 git gap
   is the block's largest allocated gap (37 s) against a 4 s hub gap, which
   is what cuts its lag by 33 s. Quote range and direction, not one median.
4. **Hub span vs git span.** Allocated hub span 129 s
   (06:18:08Z-06:20:17Z, gaps 2-17 s, D) vs git span 348 s over 25 commits.
   The git clock is again the wider clock; position is evidence
   (253/253 concordance), spacing is not identity.
5. **Boundaries are clean, and a second block follows.** Pre-block quiet:
   parent `2a2d6991d561` at 2026-12-12T05:54:36Z, 919 s before the block's
   first commit (tier G). Next commit after the block is git24 at
   2026-12-12T06:24:38Z, 535 s after the last wave commit (tier G), starting
   a second block (21 commits, then Feed HEAD `406e28280acd` at
   2026-12-12T06:53:20Z). So `2a2d6991d561..406e28280acd` reconciles exactly:
   25 (this wave) + 21 (second block) + 1 (Feed HEAD) = 47 commits. The
   second block began 95 s after the brief probe (tier B+G) and its hub
   seconds are n/p in this brief; merging it into this census would corrupt
   both, exactly as predecessor waves warned (2026-12-12).

## Findings

1. **The subject landing is identity-proven: PASS-ID, PARTIAL-NOTE.**
   Commit `c07b04c5f41e` is the only commit in all refs naming
   `t_261212054940772b9b`, is an ancestor of HEAD `406e28280acd`, lands exactly
   the allocated file (374 insertions), its blob equals HEAD's blob
   `e0090dfe0b54`, and sits at git pos 21 of the 25-block (all measured
   2026-12-12). Its brief hub flip 2026-12-12T06:19:58Z is tier B and is
   paired by row id, never by the 296 s clock proximity.
2. **Wave labels disagree across sources; row ids do not.** The brief says
   wave37/cycle149/fill23b; the subject commit says wave35/[fill23]; block-mates
   say wave34/wave35/SL-X/SL-E/SL-PLAN from fill23/fill16b cohorts (all tier G
   subjects, 2026-12-12). Any join on wave name pairs the wrong commits into
   this census. The row id in each commit subject is the only key that
   survives (subject pair: brief hub second 06:19:58Z <-> commit
   `c07b04c5f41e` via `t_261212054940772b9b`, tier B+G).
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (296 s, 1818 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 296 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error the predecessor studies refused.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names
   no FIX leg for this row, and no FIX leg for this row exists in-clone — but
   FIX/BURST exits also live only on the hub. The brief's separate blocked
   rows for the git13/git28 seats (tier B) say nothing about this landed row;
   likewise the Fill16b/fill5b brief-404 note (tier B) names other rows, not
   this fill23 subject. The honest verdict is "no FIX round evidenced at the
   2026-12-12T06:53:20Z freeze", with filed->commit (1522 s, D) as context,
   not proof. Brief-404/mirror lag for the subject row is likewise NIC
   (evidence row 10); this fill23b brief was readable at claim, which proves
   nothing about the subject row's mirror state on 2026-12-12.
5. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-12T01:15:02-05:00 local but converts to 2026-12-12T06:15:02Z UTC —
   before conversion it appears to predate its own filing (05:49:40Z) by
   hours. Convert before any date join, or the whole block inverts against
   its pre-block parent (2026-12-12T05:54:36Z).
6. **The probe did not end the landing.** A second 21-commit block starts at
   2026-12-12T06:24:38Z in this clone (tier G), 95 s after the probe freeze
   (tier B): the brief's "~26 claimed git rows remain post-wave" and "wave
   may have continued" (tier B) are consistent with git, but that block's hub
   seconds are n/p here, so it stays outside this census (reading 5).

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit
   kind, lander-commit sha/time, hub LANDED second — captured at flip time,
   row-id keyed. This wave proves the cost again: for the subject row on
   2026-12-12 every note leg is NIC forever from clone evidence,
   READY->LANDED is only bounded (296 s, 1818 s], and first-try cannot be
   separated from a retry.
2. **Join waves by row id, never by wave label.** Brief wave37, subject-file
   wave35 and block-mate wave34/SL-X/SL-E/SL-PLAN names (2026-12-12) disagree
   inside one landing block; the commit-subject row id is the only stable
   key. Print both labels beside any wave claim, or the census silently
   mixes cohorts.
3. **Verify squash equivalence by blob at HEAD, not by subject text.**
   `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `e0090dfe0b54`, 2026-12-12) plus one-`--grep`-hit + ancestor + single-file
   stat is the strongest identity a clone can state; make it the standard
   landed-sha check.
4. **State READY latency only when a READY second exists; otherwise print
   filed->git and filed->hub bounds and label the leg NIC.** Never relabel
   git->hub lag (here 274-493 s, tapering) as READY->LANDED time.
5. **Report wave lags as range + direction, not one median.** Here
   493->274 s, non-increasing (n=23, mean 372.8 s, median 368 s, 2026-12-12)
   while the predecessor wave tapered 245->188 s
   (`studies/git34-wave35-firstflip-1212.md`, 2026-12-12). A single median
   across either drift describes no actual end row; segment the block (here
   pos 1-4: 439-493 s; pos 21-25: 274-296 s) before quoting speed.
6. **Keep hub ranks honest about unallocated commits and stop at the probe
   boundary.** Two of the 25 git commits (git3 `9a4dd8a103e9` pos 5, git6
   `375a53e85349` pos 23, 2026-12-12) have no hub second in this brief, and
   a 21-commit second block follows at 2026-12-12T06:24:38Z: write hub ranks
   out of 23 allocated and git ranks out of 25, and never merge the second
   block into this census.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-6 become
one-line readouts instead of replays. Rule 2 is the wave-specific addition
this block forced: without row-id joins, even a perfect export would be
filed under the wrong wave name.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill23b brief `t_2612120623449c78d6` (git34 allocation: subject `t_261212054940772b9b` done 2026-12-12T06:19:58Z; 23 allocated done seconds 06:18:08Z-06:20:17Z; probe 06:23:03Z OPEN=0; ~26 claimed remain; separate blocked rows git13/git28; Fill16b/fill5b brief-404 note) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (25-commit wave `2a2d6991d561..1bea9e646745`; 23 allocated SHAs resolve/ancestor/subject/file; subject blob equality; second block 21 commits; UTC conversions; order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Landed commit `c07b04c5f41e7c350da4fd452adab3b2c8de0ef8` (`studies/git34-wave35-firstflip-1212.md`, 374 insertions, embedded STUDY note lines 28-79) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git34-wave35-firstflip-1212.md` (subject file: two-clocks method, wave35 253/253 concordance, lag band 188-245 s, NIC hub legs) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git34-wave31-landing-1212.md` (predecessor: Study-note precedent lines 9-59, row-id decode, blob-proof form) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51) | 2026-12-09 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` (K05 FIX-after-READY rule; FIRST-GO STUDY-note requirement; last touched by parent commit `2ca394da9218`, 2026-12-12T05:28:00Z) | 2026-12-12 | method (within 2y) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S6 and S8 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC/n/p) wherever graded above; nothing hub-side was re-measured in
this clone, and no number above rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, blocked-row notes) are
  brief-supplied; only filing/commit/parent clocks were re-measured in this
  clone. If a hub export contradicts a brief instant, the wave table and
  every D lag using it must be re-issued, not patched silently.
- The filed->commit leg (1522 s) mixes claim, work, possible retries and
  drain wait; no work-time or first-try claim is made from it. READY->LANDED
  stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=23 allocated order tests but n=1 subject row: the order/lag
  readings rest on n=23 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The 2 unallocated flips' hub seconds (git3 `9a4dd8a103e9`, git6
  `375a53e85349`) are n/p in the allocation and sit at git pos 5 and 23;
  reading 2's disclaimer is the protection — any hub rank stated out of 25
  would be invented.
- The second block's hub seconds (from 2026-12-12T06:24:38Z, tier G) are n/p
  in this brief; if a later brief supplies them, that block needs its own
  census, not a merge into this one.
- Wave-name drift (brief wave37 vs file wave35, 2026-12-12) is unresolved as
  a naming convention: this study asserts only that the row-id pair is one
  landing, and flags the label mismatch for the lead to settle fleet-wide.

## FILES

studies/git34-wave37-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave37-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave37-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_2612120623449c78d6`; tip sha on the row note (supervisor pushes).
One new file: `studies/git34-wave37-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
