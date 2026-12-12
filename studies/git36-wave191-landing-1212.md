# git36 wave191 landing: row t_2612121149247b95c1 flipped at 14:28:13Z — the wave175 study lands 2 h 38 m after filing, 153 s after its squash, blob-identical at HEAD

Slug: `studies/git36-wave191-landing-1212.md` · Study date: 2026-12-12 · Seat: git36 ·
Subject row: `t_2612121149247b95c1` (git36, `SL-GOAL study git36-wave175-landing-1212
[fill23]`; board done 2026-12-12T14:28:13Z per this row's fill12 brief) ·
Subject artifact: `studies/git36-wave175-landing-1212.md` (commit `048efa94`, blob
`ebe0c851`, 410 lines, 2026-12-12) · This row: `t_26121214365657b6d9`
(git36, SL-GOAL study fill12 / cycle191 replacement).

Freeze times, each stated on the line that uses it (never smoothed):
brief-relayed hub window 2026-12-12T14:27:44Z-14:28:28Z and leader probe
2026-12-12T14:35:58Z (OPEN=0 at each of the twelve allocated seats); git-measured
wave commit window 2026-12-12T14:24:57Z-14:25:49Z; subject squash
2026-12-12T14:25:40Z; repo freeze in this worktree HEAD `a578f34` = `origin/main`
(committer 2026-12-12T15:40:04Z); study wall clock 2026-12-12T16:16Z UTC
(`date -u`, measured this session). The board is not in this clone, so no board
clock is recomputed here.

Stand-down (Done-when 0): `studies/git36-wave191-landing-1212.md` was absent at
build start — `ls` returned no such file, `git log --all -- <that path>` returned
no commit, and a worktree listing had no wave191 study — so no sibling row landed
this slug first and nothing is stood down. No other file is changed by this row.

## STUDY note (FIRST-GO, written before this file's first edit)

- **ASKS:** Audit git36's just-landed row `t_2612121149247b95c1` (the fill23
  wave175 study, brief-stated hub done 2026-12-12T14:28:13Z) on labelled clocks:
  filing -> claim/SEEN -> READY (at/by/sha) -> squash -> hub LANDED, with the
  exact LANDED sha, READY->LANDED latency (point if the brief or artifact carries
  it, honest bound otherwise), first-try vs FIX rounds, brief-404/mirror lag if
  any, >=5 dated sources, and a ranked fleet lesson (first = do first). One new
  file only: this slug.
- **BEST:** Extend, do not rebuild. The subject artifact itself fixed the method
  this row reuses — tier grading (B/G/NIC/D), the single-`--grep` identity recipe,
  the blob-level squash-equivalence test, and the finding that commit->hub is not
  READY latency (`studies/git36-wave175-landing-1212.md`, 2026-12-12). Two other
  landed precedents sharpen it: `studies/git7-wave196-landing-1212.md` (a READY
  sha and a LANDED sha that differ while the tree is identical; READY->LANDED as
  a point value when the brief relays READY) and
  `studies/git1-double-landing-1212.md` (commit / LANDED / READY clocks kept
  apart). What is new here: the subject is that study's own landing, so its
  recommendation and its own READY stamp can be held against each other.
- **DATA (measured 2026-12-12 in this clone unless labelled B/A):** subject
  squash `048efa94b36019801dae0601412cbe2e664ce1ea`, committer
  2026-12-12T14:25:40Z, subject names the row id, one file (+410,
  `studies/git36-wave175-landing-1212.md`), parent
  `bca968f218b78d313947297771e0fe864da046c6`, ancestor of HEAD, and blob
  `ebe0c851c751ba76ec7c660b898b1c91401bda7f` byte-identical at HEAD (empty
  `git diff 048efa9 HEAD -- <path>`). `git log --all --grep=t_2612121149247b95c1`
  = 1 hit; no branch ref and no unreachable object names the row, so the READY
  sha is n/p. The 14-commit wave 2026-12-12T14:24:57Z-14:25:49Z is one linear
  chain (13/13 parent legs), one file per commit, 11 studies + 3 skills, 14 rows
  across 13 seats. B (brief): hub window 14:27:44Z-14:28:28Z, probe 14:35:58Z,
  subject done 14:28:13Z. A (artifact-stated): its own wall clock
  2026-12-12T13:47:43Z and its READY line "tip sha on the row note". D: row-id
  decode of the subject = filing 2026-12-12T11:49:24Z; this refill row decodes to
  14:36:56Z. NIC: claim, SEEN and READY note clocks — no board ledger or export
  is in-tree.
- **PLAN:** (1) stand-down check on the slug (done); (2) run the identity recipe
  on the subject squash (grep hit, ancestor, subject, one file, blob equality,
  parent link) and record PASS-ID; (3) replay all 14 wave commits, then chain,
  order and lag tests; (4) split the four counts (14 commits / 14 rows / 13 seats
  / 12 allocated seats) and decompose the subject's 9 529 s filed->LANDED span;
  (5) hold the subject artifact's own rank 6 against its READY section; (6) rank
  rules scored on stated criteria, first = do first; (7) checker sub-agent runs
  the brief CHECK, the freshness tool and the full suite, then holds each
  done-when line against this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave191-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every leg the chain actually has
  (with B/G/A/D/NIC provenance), the verified LANDED sha `048efa94` and both
  freeze/probe clocks; >=5 dated in-threshold sources; ranked conclusion with a
  named do-first; `git status` shows only this studies file added (the
  harness `opencode.json` edit is pre-existing and is not staged); full
  `python3 -m pytest -q` green as reported by the checker, its pass count carried
  on the RESULT line.

Door note: `tools/test_study_door.py` does not exist on this base (only
`tools/study_freshness_check.py` is present), so the door is not claimed to pass;
the embedded note above is the FIRST-GO record, the same honest-negative
precedent as this seat's wave175 and wave39 studies (2026-12-12).

## Question

Seat git36's subject row was flipped done at 2026-12-12T14:28:13Z, inside the
14:27:44Z-14:28:28Z hub window, leaving git36 at OPEN=0 by the 14:35:58Z probe.
The landed artifact is the seat's own wave175 study. Which chain legs are
repo-provable, what is the exact LANDED sha, how long did the row wait and then
land, was the landing first-try, and what is the one fleet rule this landing
supports?

The stamps force the answer: the landed sha is `048efa94`, one clean commit with
a HEAD-identical blob (F1); the row waited up to ~118 min, then took ~38 min to
build and 2.5 min to land (F2); READY->LANDED stays a bound because the artifact
defers its own READY stamp, and that is the study's own recommendation turned
back on it (F3, F6); first-try is evidenced negatively, not printed as PASS (F4);
and the wave's 14 commits are one linear chain with a flat 153-167 s lag band
(F5).

## Evidence boundary (read before the tables)

- **Git-measured (G):** read from commit objects in this clone, 2026-12-12 — the
  subject squash and its parent, all 14 wave commits, the branch refs, the blob
  ids, HEAD and `origin/main`.
- **Brief-relayed (B):** this row's fill12 brief (row `t_26121214365657b6d9`):
  the 12-seat allocation with hub done seconds, the 14:27:44Z-14:28:28Z window,
  the 14:35:58Z probe, and the other-open-rows field notes (1 READY row awaiting
  verdict, 18 mirror-404 + 17 rc125/rc1/rc0 claimed-stuck BURST rows, 7 HELP7
  released todo rows, git15's expired row, scoped landed >= 848). No board file
  in this clone carries them, so they are quoted, never recomputed.
- **Artifact-stated (A):** the subject blob says it was written at
  2026-12-12T13:47:43Z and that its READY sha is on the row note. This is its own
  record, not a hub clock; it is used only to tighten a bound, and the bound
  without it is printed too.
- **Derived (D):** row-id decode (`t_YYMMDDHHMMSS...`), intervals, shares and
  cadences computed this run with stdlib `datetime`.
- **Not in clone (NIC):** claim, SEEN and READY note instants and texts, any FIX
  note, and any brief-404/mirror leg. Each absence bounds a named claim; none is
  read as a measured zero. The brief itself is readable here, so this row does
  not wait for BRIEF-MIRROR and does not rebuild the brief.

## Evidence table — subject row note chain (all UTC, 2026-12-12)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612121149247b95c1` | 11:49:24Z | D (id decode; method validated in `studies/git36-wave34-landing-1212.md`) | Filing clock | Claim time or claimant |
| 2 | Claim | n/p; bound [11:49:24Z, 13:47:43Z] (or [11:49:24Z, 14:25:40Z] if the artifact clock is not trusted) | NIC + D bound | The row sat queued for up to 7 099 s before the artifact's own clock | A point claim time, or who claimed it |
| 3 | SEEN note | n/p; gate requires it before the newest READY (`superleader/land_gate.py:110-159`) | NIC + G-code shape | A SEEN leg was required | Its second, author or text |
| 4 | READY note at / by / sha | at: n/p; bound [13:47:43Z, 14:25:40Z]. by: git36 (row assignee, B). sha: n/p — the artifact says "tip sha on the row note" | A + D + B + NIC | The READY leg existed and must precede the squash | The READY second, the pre-squash sha, the note text |
| 5 | Squash `048efa94b36019801dae0601412cbe2e664ce1ea` | 14:25:40Z | G (`git show`) | The lander's commit second; 1 file, +410; parent `bca968f` | When the READY note was posted |
| 6 | Landed content equals HEAD content | blob `ebe0c851c751ba76ec7c660b898b1c91401bda7f` at both `048efa9` and HEAD; empty diff | G | Nothing rewrote or deleted the study after landing | That a later wave will not delete it (it is present at this freeze) |
| 7 | Hub LANDED / done flip | 14:28:13Z | B (brief allocation) | Position in the wave (11th of 14 commits) | Git identity — the pairing rests on the row id in the subject |
| 8 | Commit -> hub LANDED latency | 153 s | D (G commit + B hub) | The lander/note flush for this row | READY latency |
| 9 | READY -> hub LANDED latency | bound [153 s, 2 430 s] using the artifact clock; bound [153 s, 9 529 s] without it | D (bounded) | The window the READY leg must fall inside | A point value; no READY clock exists in this clone |
| 10 | Filed -> squash | 9 376 s (2 h 36 m 16 s) | D | Total queue + build path before landing | How much was queue and how much was work (split in the stage table) |
| 11 | Filed -> hub LANDED | 9 529 s (2 h 38 m 49 s) | D (D + B) | The whole visible life of the row | Anything board-side after the flip |
| 12 | First-try vs FIX rounds | exactly one commit in all refs names the row (`--grep` = 1); no FIX commit; brief names no FIX for git36 | G negative + B negative | "Single commit, no FIX round evidenced at the freeze" | A printed first-try PASS: "none stated" is a negative, never a PASS |
| 13 | Brief-404 / mirror leg | none evidenced; the artifact quotes its own brief verbatim and this row's brief is readable | G negative (positive in-artifact evidence) + B | No mirror leg for this row | That no retry happened on the seat path (hub mirror clocks are NIC) |
| 14 | Stand-down (Done-when 0) | no file, no commit under `--all` for `studies/git36-wave191-landing-1212.md` | G | No other row landed this slug first | — |
| 15 | Probe -> this replacement row | probe 14:35:58Z; this row filed 14:36:56Z | B + D | The refill was filed 58 s after the probe | Board-side pickup time |

Read strictly: rows 1, 5, 6, 14 are measured positives; rows 2-4 are gate legs
that are required but NIC as occurrences; rows 8 and 10-11 are commit->hub and
filed-side paths, never READY latency; row 9 is a bound, and the 153 s figure is
never quoted as READY->LANDED.

## Wave cohort table — all 14 commits replayed this run (G unless marked B)

Landed commit, committer clock (UTC), hub LANDED second (B), commit->hub lag (D).
Order shown is git order; it equals hub order for all 13 rows whose hub second
the brief names.

| Pos | Seat | Row id | Commit | Commit UTC | Hub done (B) | Lag s | File landed |
|---|---|---|---|---|---|---|---|
| 1 | git40 | t_2612121149286e3089 | `5e60a9f` | 14:24:57Z | 14:27:44Z | 167 | studies/git40-wave175-landing-1212.md |
| 2 | git9 | t_261212120211118680 | `196ffa2` | 14:25:03Z | 14:27:46Z | 163 | studies/git9-wave176-landing-1212.md |
| 3 | git1 | t_26121212224762bcfb | `b5d8fbc` | 14:25:08Z | 14:27:49Z | 161 | studies/git1-wave178-landing-1212.md |
| 4 | git20 | t_26121214004918acb2 | `f7c85d5` | 14:25:12Z | 14:27:52Z | 160 | skills/superleader/references/memory-playbook.md |
| 5 | git48 | t_261212114938d6996a | `d2e16cc` | 14:25:17Z | 14:27:54Z | 157 | studies/git48-wave175-landing-1212.md |
| 6 | git37 | t_261212114926a6dbc1 | `8874000` | 14:25:22Z | 14:27:57Z | 155 | studies/git37-wave175-landing-1212.md |
| 7 | git39 | t_261212120214b20484 | `a02998f` | 14:25:25Z | 14:28:01Z | 156 | studies/git39-wave176-landing-1212.md |
| 8 | git31 | t_261212114916b81898 | `ca90683` | 14:25:29Z | 14:28:04Z | 155 | studies/git31-wave175-landing-1212.md |
| 9 | git3 | t_2612121202061b5485 | `d889597` | 14:25:33Z | 14:28:07Z | 154 | studies/git3-wave176-landing-1212.md |
| 10 | git28 | t_261212113812a1c210 | `bca968f` | 14:25:37Z | n/p (not in the 12-seat allocation) | n/p | studies/git28-wave174-landing-1212.md |
| 11 | **git36** | **t_2612121149247b95c1** | **`048efa9`** | **14:25:40Z** | **14:28:13Z** | **153** | **studies/git36-wave175-landing-1212.md** |
| 12 | git11 | t_26121214004357aded | `eb4a6fc` | 14:25:42Z | 14:28:18Z | 156 | skills/superleader/references/verification-landing.md |
| 13 | git1 | t_2612121415526e8a49 | `8cce8dc` | 14:25:45Z | 14:28:25Z | 160 | skills/superleader/references/loop.md |
| 14 | git18 | t_2612121137590f0102 | `5dba3be` | 14:25:49Z | 14:28:28Z | 159 | studies/git18-wave174-landing-1212.md |

Each of the 14 commits was replayed clean: exactly one commit in all refs names
its row id, single parent, ancestor of HEAD, exactly one file changed, and that
file's blob is identical at HEAD (measured). The chain test passes 13/13 parent
legs: every commit's parent is the previous commit in the table; the first
commit's parent (`11e01dc`) is outside the wave. The order test passes 13/13 for
the rows whose hub second is given: sorting by committer clock gives the hub
order, with `bca968f` (git28, n/p) sitting between `d889597` (14:28:07Z) and
`048efa9` (14:28:13Z), consistent with both clocks.

Lag statistics (D, n=13 known): band 153-167 s, median 157 s, mean 158.15 s.
Unlike the wave175 study's 171-234 s band that grew with position, this band is
flat and slightly falls: the commit stream ran at 52 s / 13 = 4.0 s per row while
the hub note stream ran at 44 s / 13 = 3.38 s per row, so the lag drifts down by
about 0.6 s per position. The subject holds the minimum (153 s) at position 11.
The 44 s hub span for 14 notes is 3.38 s per note; the 52 s git span for 14
commits is 4.0 s per commit — two different clocks and never merged.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> artifact clock | 11:49:24Z -> 13:47:43Z | 7 099 s (1 h 58 m 19 s) | Queue wait upper bound; the artifact self-reports this clock |
| Artifact clock -> squash | 13:47:43Z -> 14:25:40Z | 2 277 s (37 m 57 s) | Worktail + checks + lander pickup; no READY clock to split it |
| Squash -> hub LANDED | 14:25:40Z -> 14:28:13Z | 153 s | Commit->hub; row 8 |
| Filed -> squash | 11:49:24Z -> 14:25:40Z | 9 376 s | Row 10 |
| Filed -> hub LANDED | 11:49:24Z -> 14:28:13Z | 9 529 s | Row 11 |
| READY -> hub LANDED | READY at n/p -> 14:28:13Z | bound [153 s, 2 430 s] | Without the artifact clock: [153 s, 9 529 s] |
| Hub LANDED -> probe | 14:28:13Z -> 14:35:58Z | 465 s | B clocks |
| Probe -> this row filed | 14:35:58Z -> 14:36:56Z | 58 s | B + D |

The honest split is: **at most ~118 min queued, ~38 min from the study's own
write clock to the squash, 153 s from squash to the board flip.** The 153 s is
not the build time and not the READY latency.

## Findings

**F1 — The subject landing is identity-proven in this clone: PASS-ID.** The one
commit in all refs naming `t_2612121149247b95c1` is `048efa94`, committer
14:25:40Z, parent `bca968f`, one file (+410,
`studies/git36-wave175-landing-1212.md`), an ancestor of HEAD, and its blob
`ebe0c851` is byte-identical at HEAD with an empty diff (evidence rows 5-6).
Nothing in the clone shows a second commit, a FIX round, or a rewrite after
landing.

**F2 — Queue age is not stuck age: the row waited up to ~118 min, then landed.**
Filed 11:49:24Z, the artifact self-reports 13:47:43Z, the squash is 14:25:40Z and
the hub flip 14:28:13Z. The whole life is 9 529 s, but the artifact's own clock
puts the work tail at ~38 min and the board flush at 153 s (stage table). A seat
with a 2.6 h-old row is not necessarily failing; without a claim clock the queue
leg is a bound, not an alarm.

**F3 — READY->LANDED is a bound, not a point, for this row.** The artifact's
READY section says "branch `burst/t_2612121149247b95c1`; tip sha on the row note"
and carries no READY timestamp; this brief relays no READY second or sha either.
The gate shape (READY after filing, before the squash) bounds the leg to
[153 s, 9 529 s]; the artifact's self-reported 13:47:43Z tightens the upper end
to 2 430 s. The only point value available is commit->hub = 153 s, a different
quantity; printing it as READY latency would invent a clock.

**F4 — First-try is evidenced negatively, never printed as PASS.** Exactly one
commit names the row, the wave is a single linear chain with no FIX commit, and
the brief names no FIX for git36. The honest verdict is "single commit, no FIX
round evidenced at the freeze"; a board-side FIX before the squash is not
excludable from a clone without notes.

**F5 — This wave's lag band is flat and narrow; bands do not carry.** The band is
153-167 s (median 157 s, mean 158.15 s, n=13), versus 171-234 s median 194 s in
wave175 and 274-493 s median 368 s in wave37 (as cited by the subject artifact).
The tiny downward drift is explained by the two cadences (4.0 s/commit vs
3.38 s/note), not by a universal growth law. Recompute the band from the wave's
own commits and notes every time.

**F6 — The subject's own recommendation was not applied to itself (dogfood
gap).** Its rank 6 asked to "record the FIX lineage in the landed artifact and
fill the READY sha, instead of leaving the template placeholder". Its own READY
section does exactly the opposite: it defers the sha to the row note and carries
no READY clock. That is why this audit inherits a bound instead of a point. A
template that asks for a clock must carry that clock in the artifact it produces.

**F7 — A landing wave is not seat-for-seat.** Fourteen commits landed, but they
are 14 rows across 13 seats: git1 has two rows in the same wave (`b5d8fbc` study,
`8cce8dc` skill), and git28's row (`bca968f`) is in the wave but outside the
12-seat allocation. The wave mixes 11 study commits and 3 skill commits. A
verifier that equates "12 seats" with "12 commits" or "12 studies" undercounts
the wave; a verifier that reads seat->file only misses git1's second row.

**F8 — The allocated seat landed a study, not its earlier artifact.** The
subject row's file is the wave175 study (blob `ebe0c85`), not the
`git36-pool-health-task-size-1212.md` artifact that study audited. Identity
rests on the row id in the commit subject and in the artifact's own header, not
on the slug family; the wave175 study's own subject line drops a suffix from its
audited file's slug, the same trap recorded there.

**F9 — Brief context is cited, not tested.** The brief's other-open-rows notes
(1 READY row awaiting verdict; 18 mirror-404 and 17 rc125/rc1/rc0 claimed-stuck
BURST rows; 7 HELP7 released todo rows; git15's expired row; scoped landed
>= 848) are field notes at the brief's freeze. This row did not read the board
and makes no present-tense claim about them; none blocked this study because the
brief was readable.

## Ranked conclusion (first = do first)

Scored 1-5 (5 best) on: **T** misread prevented, **C** cost (5 = free, one line
or one check), **M** measurability from records that exist or that the rule
itself requires. Weights: T 0.4, C 0.3, M 0.3. No rule adds a cap or limit; each
is a verification or reporting discipline this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Put the READY stamp in the artifact: `READY <UTC> \| by <seat> \| sha <branch head>` plus the CHECK output — never "tip sha on the row note".** The subject's own rank 6 asked for this and its own READY section violated it, which is why its READY->LANDED is only [153 s, 2 430 s] (F3, F6). A one-line template change makes every future landing point-measurable. | 5 | 5 | 5 | **5.00** |
| 2 | **Verify every quoted LANDED sha in git before using it: one `--all --grep` hit on the row id, ancestor of HEAD, subject names seat+row, exactly one file, blob equality at HEAD, parent link.** This wave it passes for all 14 rows (F1, F7); when the commit is absent the recipe reports NIC instead of a false PASS, as this seat's wave39 study showed. | 5 | 5 | 4 | **4.70** |
| 3 | **Count commits, rows, seats and allocated seats separately before auditing a wave.** 14 / 14 / 13 / 12 here; git1 contributes two rows and git28 is unallocated (F7). A single count silently undercounts and misses a row. | 4 | 5 | 5 | **4.60** |
| 4 | **Recompute the commit->hub lag band from the wave's own commits and notes; never carry a prior band.** 153-167 s median 157 s here, versus 171-234 s and 274-493 s in earlier waves (F5); the flat band is explained by the two cadences, not by a law. | 4 | 5 | 5 | **4.60** |
| 5 | **Treat queue age as an unknown, not a fault; bound the claim with the artifact's own clock.** The subject sat up to 7 099 s, then built ~2 277 s and landed 153 s (F2). Escalating a 2.6 h-old row without a claim clock is a misread. | 4 | 5 | 4 | **4.30** |
| 6 | **Refuted: "commit->hub 153 s is READY->LANDED", "12 seats means 12 commits", "lag grows with wave position".** The three are disproved by F3, F7 and F5 respectively; keep the clocks and counts labelled. | 2 | 3 | 5 | **3.20** |

Winner: rule 1. It is the one gap this landing exposes in its own record: the
study that named the missing READY instrumentation landed without it, and every
number downstream of READY had to be bounded. Rule 2 is the re-runnable identity
proof that makes the rest honest; rules 3-5 are one-pass extensions of the same
audit.

First executable step (rules 1+2, as its own builder row, no code in this study
row): add a `READY at | by | sha` line and the CHECK output to the study/landing
template used by fill briefs, and extend the wave-verification test family with
a fixture asserting that a READY section which says "sha on the row note" fails
the stamp check while the measured wave passes. Check: the new test fails before
the template change and passes after; `python3 -m pytest -q` green.

## What would refute this study

- A hub export giving this row's claim/SEEN/READY note clocks and the READY sha
  would replace F3's bound with leg measurements; a READY clock after the squash
  (14:25:40Z) would indict the gate ordering itself.
- A second commit naming `t_2612121149247b95c1` with a different content or a
  parent outside the chain would break F1 and the no-FIX reading; per K05 a FIX
  after READY would have needed a fresh READY to land.
- A hub second for git28 outside (14:28:07Z, 14:28:13Z) would break the 13/13
  order agreement and require the cohort order to be re-modelled.
- A later deletion or rewrite of `studies/git36-wave175-landing-1212.md` at HEAD
  would break the blob-equality row; the file is present and identical at this
  freeze.
- A hub export showing the wave zeroed a different set of seats than the brief's
  twelve would change F7's counts, not the commit replay (which is measured).
- A second landing of this study's slug from another row would trigger the
  brief's stand-down (Done-when 0) for the later writer.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill12 brief (row `t_26121214365657b6d9`): 12-seat allocation with hub done seconds, wave window 14:27:44Z-14:28:28Z, probe 14:35:58Z, other-open-rows field notes, scoped landed >= 848 | 2026-12-12 | brief (B) | tool (60d) | Table hub column; freezes; F9 |
| S2 | Subject squash `048efa94`: committer 14:25:40Z, parent `bca968f`, one file +410, ancestor of HEAD, `--grep` = 1, blob `ebe0c851` identical at HEAD | 2026-12-12 | git (G) | tool (60d) | Evidence rows 5-6, 12; F1 |
| S3 | Wave replay: 14 commits 14:24:57Z-14:25:49Z, one file each, 13/13 parent legs, 11 studies + 3 skills, 14 rows / 13 seats | 2026-12-12 | git (G) | tool (60d) | Cohort table; F5, F7 |
| S4 | Hub join and lag arithmetic: 13 known hub seconds, 13/13 order agreement, band 153-167 s median 157 s mean 158.15 s, cadences 4.0 / 3.38 s | 2026-12-12 | git + brief + D | tool (60d) | Cohort table; stage table; F5 |
| S5 | Subject artifact `studies/git36-wave175-landing-1212.md` at `048efa9` and HEAD: STUDY note, READY section ("tip sha on the row note"), self-reported wall clock 13:47:43Z, CHECK outputs (69 dated lines, 5093 passed), rank 6 | 2026-12-12 | blob `ebe0c851` | tool (60d) | Evidence rows 4, 13; F3, F6, F8 |
| S6 | Prior git36 wave37 study: blob-level squash recipe, prior lag band 274-493 s median 368 s | 2026-12-12 | `studies/git36-wave37-landing-1212.md` | method (2y) | F1, F5 |
| S7 | Prior git36 wave39 study: B/G/NIC/D tiers, ABSENT-COMMIT precedent, harness `opencode.json` trap | 2026-12-12 | `studies/git36-wave39-landing-1212.md` | method (2y) | Evidence bounds; F1; scope |
| S8 | git7 wave196 study: READY sha vs LANDED sha with identical tree; READY->LANDED as a point only when the brief relays READY | 2026-12-12 | `studies/git7-wave196-landing-1212.md` | method (2y) | F3; ranked rule 1 |
| S9 | git1 double-landing study: commit / LANDED / READY clocks kept apart; row id as the join key | 2026-12-12 | `studies/git1-double-landing-1212.md` | method (2y) | Evidence boundary; F8 |
| S10 | Land-gate shape: newest READY decides, no FIX after it, READY must name the branch head | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | Evidence row 3; F3, F4 |
| S11 | Row-id filing decode validated (pattern `t_YYMMDDHHMMSS...`), used for filing legs only | 2026-12-12 | `studies/git36-wave34-landing-1212.md` | method (2y) | Evidence row 1; stage table |
| S12 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) | Sources header; CHECK |
| S13 | Wave33 landing study: per-wave band 124-130 s, another proof that bands differ | 2026-12-12 | `studies/git22-wave33-landing-1212.md` | method (2y) | F5 |

13 dated sources; all 2026-12-09 to 2026-12-12 fleet records (0-3 days from the
2026-12-12 reference date). Proven/definitional items are flagged below and not
counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time; used
  only as a filing leg, never as a latency, following the validated house use
  (S11).
- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied separately to each clock (44 s hub span /
  13 = 3.38 s; 52 s git span / 13 = 4.0 s), never merged into one timeline.
- Order-agreement check (elementary permutation comparison, any age): two clocks
  agree on order iff sorting by each yields the same sequence; 13/13 here (S4).
- Chain check (graph fact, any age): a sequence of single-parent commits is one
  linear chain iff each commit's parent is the previous commit; 13/13 over the 14
  wave commits (S3).
- Tier grading: B = brief-supplied, G = measured in clone, A = artifact-stated,
  NIC = not in clone, D = derived; a missing clock is written n/p and never
  borrowed from a sibling row.
- Tree/blob equality is a proof, not a heuristic: equal blob ids over the same
  path imply an empty diff for that path, which is what `git diff` returned.

## Risks

- Hub clocks (LANDED seconds, window, probe, other-open-rows) are brief-supplied;
  commit, parent and blob clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, the cohort table and every D lag using it must be
  re-issued, not patched silently.
- The artifact's 13:47:43Z clock is self-reported and is used only to tighten the
  READY bound; the bound without it is printed alongside, and no finding rests on
  the artifact clock alone.
- The lag band is n=13 on one wave on 2026-12-12; the "bands do not carry" rule
  rests on three cited prior bands (S5, S6, S13). Re-check on the next drain
  window before treating it as settled beyond a day.
- The 12-seat allocation and the 14-row wave do not pair one-to-one (git1 two
  rows, git28 unallocated); F7's counts are measured for the wave, while the
  zeroed-seat count is brief-stated and not independently verified.
- Single subject, one seat: the findings are about how one landing reads in git,
  not a claim about every future landing; the refutation list is the standing
  check.

## FILES

`studies/git36-wave191-landing-1212.md` (new — this row's only changed file).
The `opencode.json` modification is a pre-existing harness seat edit, present
before this row's first edit, and is never staged.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave191-landing-1212.md`
  -> recorded on the row note and below (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave191-landing-1212.md`
  -> exit 0, no STALE line (recorded on the row note).
- Full suite: `python3 -m pytest -q` -> checker sub-agent re-run recorded on the
  row; the last line is carried on the RESULT line.
- Scope: `git status --porcelain` shows only
  `studies/git36-wave191-landing-1212.md` added among studies files; the
  `opencode.json` harness edit is left uncommitted.

## READY

READY: branch `burst/t_26121214365657b6d9`; the head sha is the tip commit that
adds only `studies/git36-wave191-landing-1212.md` (a commit cannot name its own
sha — the supervisor pushes and records it on the row note). CHECK output is
recorded above and repeated on the row note.
