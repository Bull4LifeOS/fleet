# git36 wave204 landing: seat-zeroing row t_26121214365657b6d9 flipped at 16:43:18Z in sub-wave A — 21 rows in two sub-waves of ONE linear chain, and READY->LANDED is still only a bound after three generations

Slug: `studies/git36-wave204-landing-1212.md` · Study date: 2026-12-12 · Seat: git36 ·
Subject row: `t_26121214365657b6d9` (git36, `SL-GOAL study git36-wave191-landing-1212
[fill12]`, cycle191 replacement; board done 2026-12-12T16:43:18Z per this row's
fill10 brief) · Subject artifact: `studies/git36-wave191-landing-1212.md`
(commit `107fea8c`, blob `f1f1a32`, 401 lines, 2026-12-12) · This row:
`t_261212170054171d9d` (git36, SL-GOAL study fill10 / cycle204 replacement).

Freeze times, each stated on the line that uses it and never smoothed:
brief-relayed hub windows 2026-12-12T16:43:02Z-16:43:25Z (9 row commits,
sub-wave A) and 2026-12-12T16:58:30Z-16:59:10Z (12 row commits, sub-wave B);
leader probe 2026-12-12T16:57:51Z (OPEN=0 at each of the ten allocated seats,
brief); git-measured commit window 2026-12-12T16:39:56Z-16:56:19Z plus two Feed
commits at 16:45:45Z and 17:00:48Z; subject squash 2026-12-12T16:40:23Z; repo
freeze in this worktree HEAD `030eacf` (committer 2026-12-12T18:11:18Z) with
`origin/main` at `49c87df` (committer 2026-12-12T18:15:59Z); study wall clock
2026-12-12T18:48Z-18:56Z UTC (`date -u`, measured this session). The board is
not in this clone, so no board clock is recomputed here.

Stand-down (Done-when 0): `studies/git36-wave204-landing-1212.md` was absent at
build start — `ls` returned no such file, `git log --all --oneline --
studies/git36-wave204-landing-1212.md` is empty, and no commit subject in any
ref carries `wave204` — so no sibling row landed this slug first and nothing is
stood down. The three sibling replacement branches present in this clone
(`burst/t_261212170052410218`, `burst/t_2612121700565062f1` and this one) carry
no commit of their own at the freeze, so no sibling fill10 row has landed
either. No other file is changed by this row.

## STUDY note (FIRST-GO, written before this file's first edit)

- **ASKS:** Audit git36's just-landed row `t_26121214365657b6d9` on labelled
  clocks: filing -> claim/SEEN -> READY (at/by/sha) -> squash -> hub LANDED,
  with the exact LANDED sha, READY->LANDED latency (point if the brief or
  artifact carries it, honest bound otherwise), first-try vs FIX rounds,
  brief-404/mirror lag if any, >=5 dated sources, and a ranked fleet lesson
  (first = do first). One new file only: this slug.
- **BEST:** Extend, do not rebuild. The subject artifact is this seat's own
  prior audit and already fixed the method this row reuses — tier grading
  (B/G/A/D/NIC), the single-`--grep` identity recipe, blob-level
  squash-equivalence, the "bands do not carry" rule and the finding that
  commit->hub is not READY latency (`studies/git36-wave191-landing-1212.md`,
  2026-12-12). Two changes make this row more than a replay: (a) the wave has
  TWO sub-waves inside one linear chain with a Feed commit between them, so
  "the wave" is a split event that must be replayed per sub-wave; (b) the
  brief's own probe clock (16:57:51Z) precedes two of the ten hub done seconds
  it claims to evidence, so the probe line itself must be audited.
- **DATA (measured 2026-12-12 in this clone unless labelled B/A):** subject
  squash `107fea8c2aa700b0f280db790ed27dcb7b14181c`, committer 16:40:23Z, parent
  `f6e0620`, one file (+401, `studies/git36-wave191-landing-1212.md`), ancestor
  of HEAD, blob `f1f1a32` byte-identical at HEAD (empty diff), `--grep` on the
  row id = 1 hit. Wave replay: 23 commits 16:39:56Z-17:00:48Z, 21 row commits
  across 21 distinct seats + 2 Feed commits, one linear chain (22/22 parent
  legs); sub-wave A = 9 row commits 16:39:56Z-16:40:43Z, sub-wave B = 12 row
  commits 16:55:00Z-16:56:19Z, Feed commits at 16:45:45Z and 17:00:48Z. B
  (brief): ten hub done seconds, both windows, probe 16:57:51Z, other-open-rows
  notes, scoped landed >= 882. A (artifact-stated): the subject's own wall clock
  16:16Z, its READY refusal ("a commit cannot name its own sha"), its repo
  freeze `a578f34` = `origin/main` at 15:40:04Z (re-verified: `a578f34` exists,
  committer 10:40:04-05:00, ancestor of HEAD; `origin/main` has since advanced).
  D: row-id decode of the subject = filing 14:36:56Z; this row decodes to
  17:00:54Z. NIC: claim, SEEN and READY note instants and texts, any FIX note,
  any brief-404/mirror leg, the seat of each sibling replacement row, and the
  board-side scoped-landed count.
- **PLAN:** (1) stand-down check on the slug (done); (2) run the identity
  recipe on the subject squash and record PASS-ID; (3) replay all 23 wave
  commits, split row commits from Feed commits, and run the chain, order and
  blob-equality tests per sub-wave; (4) decompose the subject's filed->LANDED
  span and bound READY->LANDED; (5) audit the brief's probe clock against the
  brief's own hub seconds; (6) hold the subject's rank-1 recommendation against
  its own READY section (third-generation dogfood check) and apply it in this
  file; (7) rank rules scored on stated criteria, first = do first; (8) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite, then
  holds each done-when line against this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave204-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every chain leg with
  B/G/A/D/NIC provenance, the verified LANDED sha `107fea8c` and both freeze
  and probe clocks; >=5 dated in-threshold sources; ranked conclusion with a
  named do-first that this file itself executes; `git status` shows only this
  studies file added (the harness `opencode.json` edit is pre-existing and is
  never staged); full `python3 -m pytest -q` green as reported by the checker,
  its pass count carried on the RESULT line.

Door note: `tools/test_study_door.py` does not exist on this base (`tools/`
holds only `study_freshness_check.py`, measured this run), so the door is not
claimed to pass; the embedded note above is the FIRST-GO record — the same
honest-negative precedent as this seat's wave39, wave175 and wave191 studies
(2026-12-12).

## Question

Seat git36's subject row was flipped done at 2026-12-12T16:43:18Z, inside the
brief's 16:43:02Z-16:43:25Z window, as the 6th of 9 row commits in sub-wave A,
leaving git36 at OPEN=0. The landed artifact is the seat's own wave191 study.
Which chain legs are repo-provable, what is the exact LANDED sha, how long did
the row wait and then land, was the landing first-try, and what is the one fleet
rule this landing supports?

The stamps force the answer: the LANDED sha is `107fea8c`, one clean commit with
a HEAD-identical blob (F1); the row waited up to ~99 min, then built ~24 min and
landed 175 s after its squash (F2); READY->LANDED is still a bound because the
subject again refused to stamp its own READY clock, which is the third
consecutive generation of the gap it ranked #1 (F3, F9); first-try is evidenced
negatively, never printed as PASS (F4); the wave is two sub-waves of one chain
and its lag bands are flat-to-falling and must be recomputed per sub-wave (F5,
F6); and the brief's probe clock cannot evidence two of the ten zeroing it cites
(F7).

## Evidence boundary (read before the tables)

- **Git-measured (G):** read from commit objects in this clone, 2026-12-12 — the
  subject squash and its parent, all 23 wave commits, the branch refs, blob ids,
  HEAD and `origin/main`, and the path histories of the `docs/next_rows` files
  the Feed commits removed.
- **Brief-relayed (B):** this row's fill10 brief (row `t_261212170054171d9d`):
  the ten-seat allocation with hub done seconds, both hub windows, the
  16:57:51Z probe, the other-open-rows field notes, and scoped landed >= 882.
  No board file in this clone carries them, so they are quoted, never recomputed.
- **Artifact-stated (A):** the subject blob says it was written at 16:16Z, that
  its READY sha is not carried because "a commit cannot name its own sha", and
  that its repo freeze was `a578f34` = `origin/main` at 15:40:04Z. Its own
  record, not a hub clock; used only to tighten a bound, and the bound without
  it is printed too.
- **Derived (D):** row-id decode (`t_YYMMDDHHMMSS...`), intervals, shares and
  cadences computed this run with stdlib `datetime`.
- **Not in clone (NIC):** claim, SEEN and READY note instants and texts, any FIX
  note, any brief-404/mirror leg, the seat of each sibling replacement row, and
  the board-side scoped-landed count. Each absence bounds a named claim; none is
  read as a measured zero. This row's own brief is readable here, so this row
  does not wait for BRIEF-MIRROR and does not rebuild the brief.

## Evidence table — subject row note chain (all UTC, 2026-12-12)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121214365657b6d9` | 14:36:56Z | D (id decode; method validated in `studies/git36-wave34-landing-1212.md`) | Filing clock | Claim time or claimant |
| 2 | Claim | n/p; bound [14:36:56Z, 16:16:00Z] (or [14:36:56Z, 16:40:23Z] if the artifact clock is not trusted) | NIC + D bound | The row sat queued for up to 5 944 s before the artifact's own clock | A point claim time, or who claimed it |
| 3 | SEEN note | n/p; gate requires it before the newest READY (`superleader/land_gate.py:110-159`) | NIC + G-code shape | A SEEN leg was required | Its second, author or text |
| 4 | READY note at / by / sha | at: n/p (this row supplies its own instead, see READY). by: git36 (row assignee, B). sha: refused in-artifact — "a commit cannot name its own sha" | A + B + NIC | The READY leg existed and must precede the squash | The READY second, the pre-squash sha, the note text |
| 5 | Squash `107fea8c2aa700b0f280db790ed27dcb7b14181c` | 16:40:23Z | G (`git show`) | The lander's commit second; 1 file, +401; parent `f6e0620` | When the READY note was posted |
| 6 | Landed content equals HEAD content | blob `f1f1a324b18f66a114e898854380d84a760cea9c` at both `107fea8` and HEAD; empty diff | G | Nothing rewrote or deleted the study after landing | That a later wave will not delete it (it is present at this freeze) |
| 7 | Hub LANDED / done flip | 16:43:18Z | B (brief allocation) | Position in sub-wave A (6th of 9 row commits) | Git identity — the pairing rests on the row id in the squash subject |
| 8 | Commit -> hub LANDED latency | 175 s | D (G commit + B hub) | The lander/note flush for this row | READY latency |
| 9 | READY -> hub LANDED latency | bound [175 s, 7 582 s]; with the artifact clock 16:16Z, bound [175 s, 1 463 s] | D (bounded, A-tightened) | The window the READY leg must fall inside | A point value; no READY clock exists in the artifact |
| 10 | Filed -> squash | 7 407 s (2 h 03 m 27 s) | D | Total queue + build path before landing | How much was queue and how much was work (split in the stage table) |
| 11 | Filed -> hub LANDED | 7 582 s (2 h 06 m 22 s) | D (D + B) | The whole visible life of the row | Anything board-side after the flip |
| 12 | First-try vs FIX rounds | exactly one commit in all refs names the row (`--grep` = 1); no FIX commit; brief names no FIX for git36 | G negative + B negative | "Single commit, no FIX round evidenced at the freeze" | A printed first-try PASS: "none stated" is a negative, never a PASS |
| 13 | Brief-404 / mirror leg | none evidenced; the brief is readable in this worktree | B | No mirror leg for this row | That no retry happened on the seat path (hub mirror clocks are NIC) |
| 14 | Stand-down (Done-when 0) | no file, no commit under `--all` for `studies/git36-wave204-landing-1212.md` | G | No other row landed this slug first | — |
| 15 | Probe -> this replacement row | probe 16:57:51Z; this row filed 17:00:54Z | B + D | The refill was filed 183 s after the probe | Board-side pickup time |

Read strictly: rows 1, 5, 6, 14 are measured positives; rows 2-4 are gate legs
that are required but NIC as occurrences; rows 8 and 10-11 are commit->hub and
filed-side paths, never READY latency; row 9 is a bound, and the 175 s figure is
never quoted as READY->LANDED.

## Wave cohort table — all 23 commits replayed this run (G unless marked B)

Landed commit, committer clock (UTC), hub LANDED second (B, only the ten this
brief allocates), commit->hub lag (D). Order shown is commit order; it equals
hub order for all ten rows whose hub second the brief names.

| Pos | Seat / kind | Row id | Commit | Commit UTC | Hub done (B) | Lag s | File landed |
|---|---|---|---|---|---|---|---|
| A1 | git40 | t_261212143701a02051 | `df2eadb` | 16:39:56Z | 16:43:02Z | 186 | studies/git40-wave191-landing-1212.md |
| A2 | git27 | t_26121215153550ad7f | `1fabdee` | 16:40:02Z | 16:43:05Z | 183 | docs/next_rows/C-restart-midturn-wait-for-open-turn.md (+40) |
| A3 | git25 | t_261212134756c3c597 | `5f65f5e` | 16:40:07Z | 16:43:10Z | 183 | studies/git25-wave186-landing-1212.md |
| A4 | git45 | t_261212114932166abf | `5fd686b` | 16:40:11Z | 16:43:13Z | 182 | studies/git45-wave175-landing-1212.md |
| A5 | git8 (unallocated) | t_2612121347508948c4 | `f6e0620` | 16:40:15Z | n/p (bound 16:43:13Z-16:43:18Z) | n/p | studies/git8-wave186-landing-1212.md |
| A6 | **git36** | **t_26121214365657b6d9** | **`107fea8`** | **16:40:23Z** | **16:43:18Z** | **175** | **studies/git36-wave191-landing-1212.md** |
| A7 | git49 | t_2612121149397dec65 | `3d8805f` | 16:40:27Z | 16:43:21Z | 174 | studies/git49-wave175-landing-1212.md |
| A8 | git48 | t_2612121437031b0af4 | `dd7d5ec` | 16:40:31Z | 16:43:23Z | 172 | studies/git48-wave191-landing-1212.md |
| A9 | git46 | t_261212145103d4f533 | `d33d7e1` | 16:40:43Z | 16:43:25Z | 162 | studies/git46-wave192-landing-1212.md |
| F1 | Feed (not a seat) | n/a | `762c766` | 16:45:45Z | n/a | n/a | docs/next_rows/C-restart-midturn-wait-for-open-turn.md (−40) |
| B1 | git11 (unallocated) | t_26121214365018a8d9 | `625406c` | 16:55:00Z | n/p | n/p | studies/git11-wave191-landing-1212.md |
| B2 | git15 (unallocated) | t_261212122248f710d1 | `c819423` | 16:55:13Z | n/p | n/p | studies/git15-wave178-landing-1212.md |
| B3 | **git32** | **t_2612121348019393a8** | `cee463e` | **16:55:19Z** | **16:58:37Z** | **198** | **studies/git32-wave186-landing-1212.md** |
| B4 | git19 (unallocated) | t_261212145100a08b5d | `6eefd2d` | 16:55:24Z | n/p | n/p | studies/git19-wave192-landing-1212.md |
| B5 | git21 (unallocated) | t_261212113803e0c9ae | `a243bd9` | 16:55:36Z | n/p | n/p | studies/git21-wave174-landing-1212.md |
| B6 | git6 (unallocated) | t_261212120209babea2 | `bc0c48d` | 16:55:43Z | n/p | n/p | studies/git6-wave176-landing-1212.md |
| B7 | git1 (unallocated) | t_261212143645f4eadb | `45bd242` | 16:55:49Z | n/p | n/p | studies/git1-wave191-landing-1212.md |
| B8 | git16 (unallocated) | t_261212151535750a40 | `f494128` | 16:55:56Z | n/p | n/p | docs/next_rows/I-s03-unready-brief.md, I-s07-repeated-fault-check.md (+192) |
| B9 | git20 (unallocated) | t_2612121436534127a1 | `00bf1f2` | 16:56:03Z | n/p | n/p | studies/git20-wave191-landing-1212.md |
| B10 | **git43** | **t_26121213480875c30c** | `276d5b2` | **16:56:09Z** | **16:59:04Z** | **175** | **studies/git43-wave186-landing-1212.md** |
| B11 | git22 (unallocated) | t_26121215153597d9c9 | `316dfb1` | 16:56:14Z | n/p | n/p | docs/next_rows/A-c12-own-price-read-before-call.md (+85) |
| B12 | git9 (unallocated) | t_261212143648fe4513 | `447b106` | 16:56:19Z | n/p | n/p | studies/git9-wave191-landing-1212.md |
| F2 | Feed (not a seat) | n/a | `1fd5ca5` | 17:00:48Z | n/a | n/a | docs/next_rows/A-c12-own-price-read-before-call.md, I-s03…, I-s07… (−277) |

Replay verdicts, all measured on the 23 commits: `--all --grep` on the row id
returns exactly 1 for every row commit (21/21); every commit is an ancestor of
HEAD (23/23); the whole block is ONE linear chain (22/22 parent legs, the first
parent `17437a3` is outside the wave); blob-at-commit equals blob-at-HEAD for
18 of the 21 row commits. The three exceptions are A2, B11 and B8, all
`docs/next_rows` files that the Feed commits F1 and F2 removed afterwards
(F5) — a removal by the queue feed, not a rewrite of the row's content.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> artifact clock | 14:36:56Z -> 16:16:00Z | 5 944 s (1 h 39 m 04 s) | Queue wait upper bound; the artifact self-reports this clock |
| Artifact clock -> squash | 16:16:00Z -> 16:40:23Z | 1 463 s (24 m 23 s) | Worktail + checks + lander pickup; no READY clock to split it |
| Squash -> hub LANDED | 16:40:23Z -> 16:43:18Z | 175 s | Commit->hub; row 8 |
| Filed -> squash | 14:36:56Z -> 16:40:23Z | 7 407 s | Row 10 |
| Filed -> hub LANDED | 14:36:56Z -> 16:43:18Z | 7 582 s | Row 11 |
| READY -> hub LANDED | READY at n/p -> 16:43:18Z | bound [175 s, 1 463 s] | Without the artifact clock: [175 s, 7 582 s] |
| Hub LANDED -> probe | 16:43:18Z -> 16:57:51Z | 873 s | B clocks |
| Probe -> this row filed | 16:57:51Z -> 17:00:54Z | 183 s | B + D |

The honest split is: **at most ~99 min queued, ~24 min from the study's own write
clock to the squash, 175 s from squash to the board flip.** The 175 s is not the
build time and not the READY latency.

## Findings

**F1 — The subject landing is identity-proven in this clone: PASS-ID.** The one
commit in all refs naming `t_26121214365657b6d9` is `107fea8c`, committer
16:40:23Z, parent `f6e0620` (git8's row, A5), one file (+401,
`studies/git36-wave191-landing-1212.md`), an ancestor of HEAD, and its blob
`f1f1a32` is byte-identical at HEAD with an empty diff (evidence rows 5-6).
Nothing in the clone shows a second commit, a FIX round, or a rewrite after
landing.

**F2 — Queue age is not stuck age, and it is shorter than the seat's last
wave.** Filed 14:36:56Z, the artifact self-reports 16:16Z, the squash is
16:40:23Z, the hub flip 16:43:18Z. Whole life 7 582 s, with the work tail ~24
min and the board flush 175 s (stage table). The seat's previous row sat up to
7 099 s before its own clock (`studies/git36-wave191-landing-1212.md`, 2026-12-12),
so this wave's queue leg is no longer; a seat whose row is ~1.7 h old is not
necessarily failing, and without a claim clock the queue leg stays a bound.

**F3 — READY->LANDED is a bound, not a point, for the third consecutive
generation.** The subject's READY section says the head sha "is the tip commit
that adds only" the study, because "a commit cannot name its own sha", and it
carries no READY timestamp; this brief relays no READY second or sha either. The
gate shape (READY after filing, before the squash) bounds the leg to
[175 s, 7 582 s]; the artifact's self-reported 16:16Z tightens the upper end to
1 463 s. The only point value available is commit->hub = 175 s, a different
quantity; printing it as READY latency would invent a clock.

**F4 — First-try is evidenced negatively, never printed as PASS.** Exactly one
commit names the row, the chain shows no FIX commit, and the brief names no FIX
for git36. The honest verdict is "single commit, no FIX round evidenced at the
freeze"; a board-side FIX before the squash is not excludable from a clone
without notes. Per K05, a FIX after a READY would have needed a fresh READY to
land, and none appears.

**F5 — The blob-equality identity test has a blind spot the wave exposes.** 3 of
the 21 row commits (A2 git27, B8 git16, B11 git22) landed `docs/next_rows` files
that the Feed commits F1 (16:45:45Z) and F2 (17:00:48Z) removed minutes later;
their blob is absent at HEAD, so a verifier demanding blob equality at HEAD for
every wave commit reports three false negatives. The paths are transient queue
state — `docs/next_rows/I-s03-unready-brief.md` alone is added and removed
repeatedly through 2026-12-12 (`f494128` +93, `1fd5ca5` −93, then re-added) —
while the 18 `studies/` commits all pass. Scope the equality test to persistent
paths and verify transient paths at the landing commit itself.

**F6 — "The wave" was two sub-waves of one chain, and the bands are per
sub-wave.** Sub-wave A: 9 row commits in 47 s (5.875 s per commit), hub notes
16:43:02Z-16:43:25Z (23 s, 3.29 s per known note), lags 162-186 s falling
monotonically with position (n=8, median 178.5 s, mean 177.125 s). Sub-wave B:
12 row commits in 79 s (7.182 s per commit), hub window 16:58:30Z-16:59:10Z,
known lags 175 s and 198 s (n=2). The sub-waves are separated by 857 s on the
commit clock and 905 s on the hub clock, with Feed commit F1 between them.
Across all ten known lags: median 178.5 s, mean 179.0 s. Compare the seat's
prior bands — wave191 flat 153-167 s (median 157 s), wave175 171-234 s,
wave33 124-130 s as cited there — so bands do not carry and a two-sub-wave
event must be replayed per sub-wave, never merged into one band.

**F7 — The brief's own clocks do not line up: the probe precedes two of the ten
zeroing seconds it cites.** The leader probe is 16:57:51Z, but git32's hub done
is 16:58:37Z (46 s after the probe) and git43's is 16:59:04Z (73 s after). A
probe at 16:57:51Z cannot have observed those two seats zeroed by those
landings; it can only have observed the nine seats zeroed in sub-wave A
(873 s after git36's own flip, for instance). Either the zeroing spans two
probes or the probe clock is mis-quoted. The ten hub seconds and the commit
replay are unaffected, but "probe 16:57:51Z: OPEN=0 each" must be re-issued
with the wave it actually observed — a probe clock is evidence about one
instant, and quoting it across a later landing is the same class of error as
quoting commit->hub as READY latency (F3).

**F8 — A zeroed seat is not an idle fleet; this wave was a refill trigger.** 43
further commits landed between Feed commit F2 at 17:00:48Z and this worktree's
freeze (18:56:03Z, `date -u`), of which 39 are seat rows across fills 23, 18,
12, 16, 8 and 4 plus 4 Feed commits, including SL-C, SL-G, SL-A and SL-PLAN
rounds; the newest of them (`79a55d3`, 18:55:11Z,
`studies/git35-wave206-landing-1212.md`) was still unlanded on its own branch at
this freeze. F2 was committed 6 s before this replacement row's filing (17:00:54Z,
D from the row id). The 21-row landing did not drain the fleet to zero and leave
it there; it triggered filing within seconds, and the seats were refilled and
landing again by 17:09:59Z. Escalating a zeroed seat as an outage without
reading the feed is a misread.

**F9 — The subject's rank-1 rule was violated by the subject, a third time.**
Its rank 1 asked for a `READY <UTC> | by <seat> | sha <branch head>` stamp plus
the CHECK output in the artifact, "never 'tip sha on the row note'". Its own
READY section refuses the sha and carries no clock, which is why this audit
inherits a bound (F3). Its prior generation asked the same thing
(`studies/git36-wave191-landing-1212.md` F6, 2026-12-12). The clock half is
executable by the writer with `date -u` and this file executes it; the sha half
hits a genuine self-reference limit — a commit cannot name the sha of the commit
that contains it — so the sha half must be closed either by the lander recording
the READY sha on the row note, or by a manifest outside the stamped artifact
(not available to this row, which may change only this one file). This file
carries the clock and records the branch head sha of the commit that adds it, so
the next audit of this row has a point value for READY->LANDED instead of a
bound.

**F10 — The subject's git-tier claims re-verify; its hub-tier claims cannot.**
Its S5 says its subject artifact had 69 dated lines — re-measured at HEAD as 69
(`grep -cE`). Its own dated-line count at HEAD is 37 (measured). Its repo-freeze
claim `a578f34` = `origin/main` at committer 15:40:04Z is confirmed (ancestor of
HEAD; `origin/main` has since advanced to `49c87df` at 18:15:59Z, so the claim
was a freeze, not a present-tense statement). Its brief-relayed hub clocks are
NIC in this clone, as are the scoped-landed >= 882 figure, so neither is
restated here as measured.

## Ranked conclusion (first = do first)

Scored 1-5 (5 best) on: **T** misread prevented, **C** cost (5 = free, one line
or one check), **M** measurability from records that exist or that the rule
itself requires. Weights: T 0.4, C 0.3, M 0.3. No rule adds a cap or limit; each
is a verification or reporting discipline this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Stamp the READY UTC clock in the artifact itself — `READY at <UTC> \| by <seat>` measured with `date -u` before the commit — and carry the CHECK output inline.** Third generation of the same gap (F3, F9) and it is the only half the writer can execute; one line converts READY->LANDED from a bound into a point, and the self-reference limit on the sha half is named rather than hidden. | 5 | 5 | 5 | **5.00** |
| 2 | **Scope the blob-equality identity test to persistent paths (`studies/`, `skills/`, `superleader/`) and verify `docs/next_rows` paths at the landing commit instead.** 3 of 21 row commits here land transient queue files the Feed removes minutes later (F5); unscoped, the test reports false negatives on every wave that carries a plan row. | 4 | 5 | 5 | **4.60** |
| 3 | **Count row commits, Feed commits, seats and allocated seats separately before auditing a wave.** 21 / 2 / 21 / 10 here: 23 commits, 21 seat rows across 21 distinct seats, 10 of them allocated to this brief, plus 2 Feed queue events that are not landings (F6, F8). | 4 | 5 | 5 | **4.60** |
| 4 | **Re-issue every probe line with the wave it observed; a probe clock earlier than a row's hub done second cannot evidence that row's seat-zeroing.** 16:57:51Z precedes git32 16:58:37Z and git43 16:59:04Z (F7); the fix is one extra clause, and it prevents quoting a probe across a later landing. | 4 | 5 | 4 | **4.30** |
| 5 | **Recompute the commit->hub lag band per sub-wave, never per "wave" and never carried.** 162-186 s median 178.5 s in A, 175-198 s in B (F6), against the seat's prior flat 153-167 s; a merged band would hide that A falls and B is higher. | 3 | 5 | 5 | **4.20** |
| 6 | **Refuted: "commit->hub 175 s is READY->LANDED", "blob equality at HEAD holds for every wave commit", "one probe evidences all ten zeroing seats", "a zeroed seat means an idle fleet".** Disproved by F3, F5, F7 and F8 respectively; keep the clocks, the path classes, the probes and the counts labelled. | 2 | 3 | 5 | **3.20** |

Winner: rule 1. It is the one gap this landing exposes in its own record — the
study that named the missing READY instrumentation landed without it for a third
time, and every number downstream of READY had to be bounded — and it is the only
ranked rule the writer can execute inside its own one allotted file, which this
file does in its READY section. Rules 2-5 are one-pass extensions of the same
audit: scope the equality test, split the counts, label the probe, recompute the
bands.

First executable step (rules 1+2, as its own builder row, no code in this study
row): extend the study/landing template with a `READY at <UTC> | by <seat> |
sha <branch head>` line plus the CHECK output, and extend the wave-verification
test family with two fixtures — a READY section with no UTC clock fails the stamp
check while a READY section with one passes, and a wave commit whose file is
absent at HEAD because a Feed commit removed it passes identity when the
blob is read at the landing commit. Check: each new test fails before its change
and passes after; `python3 -m pytest -q` green.

## What would refute this study

- A hub export giving this row's claim/SEEN/READY note clocks and the READY sha
  would replace F3's bound with leg measurements; a READY clock after the squash
  (16:40:23Z) would indict the gate ordering itself.
- A second commit naming `t_26121214365657b6d9` with different content, or a
  parent outside the chain, would break F1 and the no-FIX reading.
- A hub second for git8 outside (16:43:13Z, 16:43:18Z), or a hub second for any
  sub-wave-B row outside that row's window, would break the order agreement
  between the two clocks and require the cohort table to be re-modelled.
- A hub export showing the brief's probe ran after 16:59:04Z would dissolve F7
  into a transcription note; a probe before 16:43:02Z would dissolve it the other
  way. Either re-issues F7's clause, not the commit replay.
- A later deletion or rewrite of `studies/git36-wave191-landing-1212.md` at HEAD
  would break the blob-equality row; the file is present and identical at this
  freeze.
- A second landing of this study's slug from another row would trigger the
  brief's stand-down (Done-when 0) for the later writer.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill10 brief (row `t_261212170054171d9d`): ten-seat allocation with hub done seconds, hub windows 16:43:02Z-16:43:25Z and 16:58:30Z-16:59:10Z, probe 16:57:51Z, other-open-rows field notes, scoped landed >= 882 | 2026-12-12 | brief (B) | tool (60d) | Cohort hub column; freezes; F7; F8 |
| S2 | Subject squash `107fea8c`: committer 16:40:23Z, parent `f6e0620`, one file +401, ancestor of HEAD, `--grep` = 1, blob `f1f1a32` identical at HEAD | 2026-12-12 | git (G) | tool (60d) | Evidence rows 5-6, 12; F1 |
| S3 | Wave204 replay: 23 commits 16:39:56Z-17:00:48Z, 21 row commits + 2 Feed commits, one linear chain 22/22 parent legs, `--grep` = 1 and ancestor-of-HEAD on 23/23 | 2026-12-12 | git (G) | tool (60d) | Cohort table; F5, F6, F8 |
| S4 | Hub join and lag arithmetic: 10 known hub seconds, sub-wave A band 162-186 s (median 178.5 s, mean 177.125 s, n=8), sub-wave B 175 s and 198 s (n=2), combined median 178.5 s mean 179.0 s, cadences 5.875 / 7.182 s per commit, 3.29 s per known note | 2026-12-12 | git + brief + D | tool (60d) | Cohort table; stage table; F6 |
| S5 | Subject artifact `studies/git36-wave191-landing-1212.md` at `107fea8` and HEAD: STUDY note, READY refusal, self-reported wall clock 16:16Z, rank 1, its own repo-freeze claim `a578f34`, its 37 dated lines at HEAD | 2026-12-12 | blob `f1f1a32` | tool (60d) | Evidence rows 4, 9, 13; F2, F3, F9, F10 |
| S6 | This seat's wave37 study: blob-level squash recipe and the tier method this row reuses | 2026-12-12 | `studies/git36-wave37-landing-1212.md` | method (2y) | F1; evidence rows |
| S7 | This seat's wave39 study: B/G/A/D/NIC tiers, ABSENT-COMMIT precedent, harness `opencode.json` trap | 2026-12-12 | `studies/git36-wave39-landing-1212.md` | method (2y) | Evidence bounds; F1; scope |
| S8 | This seat's wave175 and wave191 studies: prior lag bands 171-234 s and flat 153-167 s, the 7 099 s queue bound, the rank-6/rank-1 READY-stamp recommendation repeated twice | 2026-12-12 | `studies/git36-wave175-landing-1212.md`, `studies/git36-wave191-landing-1212.md` | method (2y) | F2, F6, F9 |
| S9 | Sibling same-wave study: freeze conventions and the stand-down/scope precedent (HEAD `a578f34`, measured 16:20Z) | 2026-12-12 | `studies/git40-wave191-landing-1212.md` | method (2y) | Freeze block; stand-down |
| S10 | Land-gate shape: newest READY decides, no FIX after it, READY must name the branch head | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | Evidence row 3; F3, F4 |
| S11 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count above | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) | Sources header; CHECK |
| S12 | `docs/next_rows` path history in all refs: `I-s03-unready-brief.md` added by `f494128` (16:55:56Z) and removed by `1fd5ca5` (17:00:48Z), and re-added later; transient queue state, not persistent content | 2026-12-12 | git path log (G) | tool (60d) | F5; ranked rule 2 |
| S13 | Post-wave refill replay: 43 commits 17:00:48Z-18:56:03Z (39 seat rows + 4 Feed commits), of which no fill10 replacement row | 2026-12-12 | git (G) | tool (60d) | F8; stand-down |
| S14 | Full-suite baseline on this base before this row's edit: 5093 passed, 4 skipped, 312 xfailed | 2026-12-12 | `python3 -m pytest -q` | tool (60d) | Scope; CHECK |

14 dated sources; all 2026-12-09 to 2026-12-12 fleet records (0-3 days from the
2026-12-12 reference date). Proven/definitional items are flagged below and not
counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time; used
  only as a filing leg, never as a latency, following the validated house use
  (S8).
- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied separately to each clock (47 s / 8 =
  5.875 s per commit in sub-wave A; 79 s / 11 = 7.182 s in B; 23 s / 7 = 3.29 s
  per known hub note), never merged into one timeline.
- Order-agreement check (elementary permutation comparison, any age): two clocks
  agree on order iff sorting by each yields the same sequence; 10/10 for the rows
  whose hub second the brief names, and the one unallocated row inside a window
  is bounded by its neighbours rather than pointed (evidence table, cohort A5).
- Chain check (graph fact, any age): a sequence of single-parent commits is one
  linear chain iff each commit's parent is the previous commit; 22/22 over the 23
  wave commits (S3).
- Blob equality is a proof, not a heuristic: equal blob ids over the same path
  imply an empty diff for that path, which is what `git diff` returned — and an
  absent path is a different fact from a differing blob, which is why F5 scopes
  the test by path class.
- Tier grading: B = brief-supplied, G = measured in clone, A = artifact-stated,
  NIC = not in clone, D = derived; a missing clock is written n/p and never
  borrowed from a sibling row.
- Self-reference limit: a commit cannot contain the sha of the commit that
  contains it; any artifact-internal sha stamp is therefore either a predecessor
  sha or a content hash, and the rule that asks for one must say which.

## Risks

- Hub clocks (ten LANDED seconds, both windows, the probe, other-open-rows,
  scoped landed >= 882) are brief-supplied; commit, parent and blob clocks were
  re-measured in this clone. If a hub export contradicts a brief instant, the
  cohort table and every D lag using it must be re-issued, not patched silently.
- The artifact's 16:16Z clock is self-reported and is used only to tighten the
  READY bound; the bound without it ([175 s, 7 582 s]) is printed alongside, and
  no finding rests on the artifact clock alone.
- Sub-wave B carries only two known hub seconds (n=2), so its band is a sample,
  not a distribution; F6's per-sub-wave rule is about method, not about the
  value of that band.
- F7 rests on the brief's own two clocks (probe 16:57:51Z vs git32 16:58:37Z and
  git43 16:59:04Z). A hub export would re-issue it either way; until then it is
  quoted as a brief-internal inconsistency, never as a claim about the board.
- F8 counts commits, not seats at work: 39 seat rows in 88 minutes is throughput,
  and says nothing about how many seats were open at each instant.
- Single subject, one seat, one wave on 2026-12-12: the findings are about how one
  landing reads in git, not a claim about every future landing; the refutation
  list is the standing check.

## FILES

`studies/git36-wave204-landing-1212.md` (new — this row's only changed file).
The `opencode.json` modification is a pre-existing harness seat edit (mtime
2026-12-12T18:36:46Z, before this row's first edit) and is never staged.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave204-landing-1212.md`
  -> dated-source line count, measured on 2026-12-12 before this row's commit; floor >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave204-landing-1212.md`
  -> dated=17, oldest=2026-12-09, reference=2026-12-12; exit 0 with no STALE line
  (measured 2026-12-12, before this row's commit).
- Full suite: `python3 -m pytest -q` -> checker sub-agent re-run recorded on the
  row; the last line is carried on the RESULT line. Baseline on this base before
  this row's edit: 5093 passed, 4 skipped, 312 xfailed (S14).
- Scope: `git status --porcelain` shows only
  `studies/git36-wave204-landing-1212.md` added among studies files; the
  pre-existing `opencode.json` harness edit is left uncommitted.

## READY

READY at 2026-12-12T18:57:08Z UTC (`date -u`, measured this session before the
commit) | by git36 | branch `burst/t_261212170054171d9d` | sha
`883b45e58a432012c882ea69efd15c2593a21edb` — the commit whose content is this
study as written, i.e. the branch head at the READY note (the stamp line naming
it was added by the next commit on the same branch, which changes no other file).
A commit cannot carry the sha of the commit that contains that stamp, so the
LANDED sha is n/m until the supervisor squashes; recover it with the identity
recipe — one `--all --grep` hit on the row id, ancestor of HEAD, one file, blob
equality at HEAD. CHECK output is recorded above and repeated on the row note.