# git7 wave206 landing 1212: row t_261212154802e21ad1 flipped 17:14:45Z — a 194 s squash-to-note in a wave whose replay is FIFO 17/17, while the *fill* wave that freed it measures 1h25m-2h26m per seat and left 4 seats zero for 3h58m+ (3 of them filled on sibling branches in the 16 minutes after this freeze, leaving git7), with READY->squash now a 10-point measured spread (1010 s-3637 s) instead of a bracket

Slug: `git7-wave206-landing-1212` · Study date: 2026-12-12 · Seat: git7 ·
Subject row: `t_261212154802e21ad1` (git7, `SL-GOAL study git7-wave197-landing-1212 [fill1b]`;
board done 2026-12-12T17:14:45Z per this row's brief) · This row:
`t_261212172159371ef1` (git7, SL-GOAL study fill17 / cycle206).

FILES: studies/git7-wave206-landing-1212.md (new, this study only)

## STUDY note (5 parts, written before this file's first content edit, per FIRST-GO)

- **ASKS:** Audit my just-landed row `t_261212154802e21ad1` end to end on labelled
  clocks: filed (id-decoded) -> claim/SEEN -> branch commit (READY at/by/sha) ->
  replay squash -> board LANDED note; READY->LANDED latency as far as evidence
  reaches (a bound, never an invented point); first-try vs FIX-rounds; whether
  the landed blob really is what the seat pushed (squash equivalence); then
  >=5 dated sources and a ranked fleet lesson (first = do first). Second ask,
  from this brief's INTENT ("Restores open >=50 and every-seat >=1"): the 17:14Z
  wave zeroed 17 seats and the fill17 cohort is the refill — measure what the
  refill actually cost per seat, because that number is not in any prior study.
  One file only, this slug. Stand down first if another row landed this slug.
- **BEST:** Reuse-after-audit of this seat's own chain and the wave206
  predecessors that already fixed the method: `studies/git7-wave197-landing-1212.md`
  (the landed artifact itself — row header, its own wall-clock freeze 16:47:13Z,
  worktree standup 16:02:02Z, its 200 s READY->LANDED split 66 s wait + 134 s
  flush, its F1-F5 and R1-R4), `studies/git7-wave196-landing-1212.md` and
  `studies/git7-wave175-landing-1212.md` (the 234 s < x <= 7081 s bracket this
  line keeps narrowing), `studies/git33-wave206-landing-1212.md` (same wave,
  17/17 order concordance, the lag ladder 244 s->184 s, pure drain position),
  `studies/git31-wave206-landing-1212.md` (same-seat wave191 chain depth, the
  [213, 9451] s bracket that this cut narrows to points), `studies/git44-wave206-landing-1212.md`
  and `studies/git17-wave206-landing-1212.md` (fill17 peers that self-quote a
  wall-clock freeze, the inputs the new measurement needs), plus
  `studies/zero-seat-recovery-1210.md` (zero duration set by refill-wave
  cadence) and `studies/second-journey-landed-1212.md` (a study row landed from
  its refill row; the unrecorded-READY gap). What no prior file holds: the
  second-generation refill wave measured per seat (13 seats, done->replacement
  landed), and a 10-point spread for the leg every predecessor could only bound.
  No board DB exists in this clone (`.superleader/` absent, measured
  2026-12-12), so hub note seconds stay bounded/NIC and are never invented.
  `tools/test_study_door.py` (named by FIRST-GO) is absent in this clone
  (`tools/` holds `study_freshness_check.py` only, measured 2026-12-12), so per
  in-tree precedent the STUDY note ships inside the deliverable.
- **DATA (all measured 2026-12-12 in this worktree unless labelled):** replay
  freeze HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1` = `origin/main`, tip
  committer 2026-12-12T20:40:25Z; this session's wall clock
  2026-12-12T21:12:45Z (`date -u`). Subject squash `70dbbeb803239bada927cd8d93eded8836db6e16`,
  committer 2026-12-12T17:11:31Z (from `2026-12-12T12:11:31-05:00`), author =
  committer (lander identity `B4L Fleet`), subject
  `SL-GOAL study git7-wave197-landing-1212 [fill1b] (burst agent git7, row
  t_261212154802e21ad1)`, exactly 1 file / +371 lines
  (`studies/git7-wave197-landing-1212.md`), blob
  `a9c56136751363addce83d176d26686270e5b6b6` byte-identical at the commit, at
  HEAD and at `origin/main`, ancestor of both, parent `a95762c` (the wave's
  position-13 squash), `git diff` against the worktree copy empty,
  `git log --all -- <path>` = this one commit, one commit names the row id.
  Wave replay re-measured here: 19 commits 17:09:59Z-17:11:49Z. Fill17
  replacement commits re-measured: 13 seats, 18:40:17Z-19:40:27Z; no git8/git9/
  git10 commit is reachable from this branch or from `origin/main` after
  17:20Z at this freeze (their three replacement studies exist on sibling
  `burst/*` branches only, committed after this freeze — see the post-freeze
  note under the refill table); this row's own study commit is `eb0efac`
  21:26:30Z, i.e. after its freeze. Brief-stated (tier B):
  17 done seconds incl. git7 17:14:45Z, window 17:14:03Z-17:14:53Z (19 rows),
  probe 17:21:00Z OPEN=0, 1 READY row (git1) awaiting verdict, 7 mirror-404
  BURST rows (mirrors 17:15:29-33Z, recovery pending), 7 HELP7-released rows
  todo unclaimed (~3 h pickup), scoped landed >=901 (cycle206), per-study size
  15-60 min. Quoted artifacts (tier S): the subject study's own freeze
  16:47:13Z, standup 16:02:02Z, and 9 peer wall-clock freezes (file:line cited
  below). Decoded (tier D): subject filed 15:48:02Z; my row filed 17:21:59Z;
  the 13 landed replacements filed 17:22:05Z-17:22:25Z; all 17 (adding git7
  17:21:59Z, git8 17:22:00Z, git9 17:22:02Z, git10 17:22:03Z) filed inside a
  26 s window, my row the earliest of the cohort by 1 s.
- **PLAN:** (1) stand-down slug check, RED first (brief CHECK grep exits 2 on the
  absent file, measured 2026-12-12); (2) replay the subject commit in git
  (resolve, ancestor, subject, files, blob at commit vs HEAD vs origin/main,
  parent, single-file delta, -0500->UTC conversion); (3) rebuild the 19-commit
  wave table and recompute the lag ladder and order concordance myself, not
  copied; (4) grade every hub leg M/B/S/D/NIC, bounding READY->done instead of
  inventing it; (5) NEW: build the fill17 refill table (seat, done, replacement
  commit, seat-zero duration, filed->commit) from M+D+B and the 10-point
  freeze->squash spread from S+M; (6) cross-cohort consistency check over the 13
  landed sibling studies (row-id keyed pairing, no clock proximity);
  (7) ranked conclusion with the method that generalises to the next wave.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave206-landing-1212.md`
  >= 5) passes with its measured output recorded; freshness check exit 0;
  subject note chain tabulated with a tier per timestamp; squash equivalence
  shown by four independent git checks, not asserted; `git status` / the commit
  show only this studies file added (the pre-existing harness `opencode.json`
  edit predates this row, is untouched and excluded); full suite green via
  `python3 -m pytest -q` with the pass count on the RESULT line; every DONE WHEN
  line of the brief held against the file.

## Question

The cycle206 burst lander landed 19 git rows between 2026-12-12T17:14:03Z and
17:14:53Z, zeroing 17 seats (brief), and this fill17 cohort is the refill. My
subject row `t_261212154802e21ad1` (git7, fill1b cycle197, the row that produced
`studies/git7-wave197-landing-1212.md`) flipped at 2026-12-12T17:14:45Z, 14th of
17 enumerated. What is that row's chain from filing to done, is the landed sha in
git really the squash of what the seat pushed, was it first-try, what did the
refill wave it triggered actually cost per seat, and what should the next refill
seat copy?

Answer the stamps force, in the brief's own terms ("Restores open >=50 and
every-seat >=1"): the land half of the chain is fast and fully git-provable —
194 s squash->flip, blob PASS-EQUIV, one commit, first-try-in-evidence; the
variable half is not the landing but the wait between the row's own work freeze
and its squash, now measured as a 10-point same-cohort spread 1010 s-3637 s
(median 1559.5 s) with my subject at 1458 s inside it; and the seat-zero that
this fill wave is meant to close measured 5137 s-8756 s for the 13 seats already
restored, while git7, git8, git9 and git10 were still zero 3h58m+ at my freeze,
so the brief's goal was 13/17 met at freeze (and 16/17 sixteen minutes later,
when three of the four finished on sibling branches — see the post-freeze note).

Freeze times, stated once: git stamps are committer times converted from -05:00
to UTC (tier M); hub done seconds are this fill17 brief's allocation list
(tier B); row-id filings are decoded from the first 12 id digits YYMMDDHHMMSS
(tier D, method S6); the subject study's own freeze 16:47:13Z and standup
16:02:02Z, and the 9 peer freezes, are quoted artifacts (tier S, file:line);
this replay HEAD is `6f0e39b` (= `origin/main`) at 2026-12-12T20:40:25Z and this
session's wall clock 2026-12-12T21:12:45Z — after the brief's probe 17:21:00Z,
after my row's decoded filing 17:21:59Z, and after all 13 sibling replacement
commits.

## Stand-down check (done-when 0)

`studies/git7-wave206-landing-1212.md` did not exist in this worktree before
this row's first write (verified 2026-12-12: the brief CHECK grep exits 2,
"No such file or directory"; no commit names `git7-wave206`, measured
2026-12-12). No sibling row landed this slug first in this clone, so no
stand-down. For the record, 13 of the 17 allocated fill17 studies already exist
in this worktree (git17, git18, git23, git24, git26, git31, git33, git35, git37,
git38, git39, git42 and git44) and git7's was the one missing, which is
consistent with my own seat still being the unlanded one at freeze.
## Timeline — subject row t_261212154802e21ad1, git7 (note chain, tiered)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T15:48:02Z | D: id `261212154802`, method S6; agrees with the subject study's own header (S3) |
| T2 | Claim note | absent in clone (NIC); after T1, before READY | bound only; no board export committed (measured 2026-12-12) |
| T3 | SEEN note | absent in clone (NIC); posted after the green pytest run and the push, immediately before READY, in one code block | code order S7 (`burst/supervisor.py` emits SEEN then READY; re-measured at this freeze, the gate still requires SEEN before READY) |
| T4 | Seat work complete (subject study's own wall-clock freeze, quoted) | 2026-12-12T16:47:13Z, HEAD `a578f34023ba` (its branch base) | S: the subject study's own DATA/CHECK sections (S3) |
| T5 | Subject row's worktree stood up (reflog reset to the wave196 squash) | 2026-12-12T16:02:02Z, 840 s after T1 | S: quoted from the subject study's own reflog read (S3) |
| T6 | READY note (`READY burst/t_261212154802e21ad1 <sha>`) | absent in clone (NIC); the row's own READY text names the branch and says the head sha is the tip commit that adds only its one file, but prints no sha | S3 (text) + absence measured 2026-12-12 |
| T7 | READY at/by seconds | not relayed by this fill17 brief and not printed by the row; bounded only | NIC; the bound is computed at E5 |
| T8 | Subject landed commit `70dbbeb803239` | 2026-12-12T17:11:31Z (from `2026-12-12T12:11:31-05:00`), 1 file, +371 lines, author=committer (lander identity), parent `a95762c` | M: `git show` in this clone 2026-12-12 (S2) |
| T9 | Done flip (burst lander) | 2026-12-12T17:14:45Z, 14th of the 17 enumerated flips | B: fill17 allocation, git7 (S1) |
| T10 | Leader probe OPEN=0 | 2026-12-12T17:21:00Z, 375 s after T9 | B: fill17 brief intent (S1) |
| T11 | This fill17 row filed (decode) | 2026-12-12T17:21:59Z, 59 s after T10 | D: row t_261212172159 (S6) |
| T12 | Replay freeze / wall clock | HEAD `6f0e39b` = `origin/main`, tip committer 20:40:25Z; wall 21:12:45Z | M: `git log -1` / `date -u` 2026-12-12 (S2) |
| T13 | This fill17 row's own worktree stood up (reflog reset to HEAD) | 2026-12-12T20:46:56Z, 2h25m after T11 | M: `git reflog` this session (S2) |

Derived legs (arithmetic recomputed 2026-12-12 with stdlib `datetime`):
filed->standup 840 s (T1->T5); standup->work freeze 2711 s; work freeze->squash
1458 s (T4->T8); squash->done 194 s (T8->T9); done->probe 375 s (T9->T10);
probe->this row's filing 59 s (T10->T11); filed->done 5203 s (T1->T9). Shares
of filed->done (86m43s): seat-side up to the work freeze 3551 s = 68.2%;
post-freeze remainder (READY wait + replay + flip) at most 1652 s = 31.8%, of
which the flip itself is 194 s = 3.7%. The one leg nobody can see from the clone
— READY->squash — is bounded at [0, 1458 s] (E5). So the row's life was
two-thirds seat work and one-third machinery wait, and the landing machinery is
not the bottleneck; the improvement lever is what happens between the work
freeze and the push. The refill clock stays seconds-scale: probe->replacement
filing 59 s here, against git17's measured 65 s (S5).

## Squash-equivalence verification (done myself, per the brief)

The brief warns that LANDED shas are the lander's note text and that the READY
artifact may not survive the push, so equivalence must be verified, not assumed.
Four independent git checks, all measured 2026-12-12 in this worktree:

1. **Identity:** `git log --all --grep=t_261212154802e21ad1` returns exactly one
   commit, `70dbbeb803239...`, subject `SL-GOAL study git7-wave197-landing-1212
   [fill1b] (burst agent git7, row t_261212154802e21ad1)`. It is an ancestor of
   HEAD `6f0e39b` and of `origin/main` (both `merge-base --is-ancestor`, exit 0).
2. **Single-file delta:** `git show --stat 70dbbeb` = 1 file,
   `studies/git7-wave197-landing-1212.md`, +371 lines, nothing else. Its parent
   is `a95762c`, the wave's position-13 squash (git18's row), so the replay is a
   strictly linear FIFO chain of single-row commits, not a batch squash; there is
   no second cherry-pick to diverge from.
3. **Blob identity:** `git rev-parse 70dbbeb:<path>`, `HEAD:<path>` and
   `origin/main:<path>` all yield `a9c56136751363addce83d176d26686270e5b6b6`.
   `git log --all -- <path>` returns only this one commit, so no later commit
   touched the file. The content that landed is byte-for-byte the content on
   main at freeze.
4. **Worktree identity:** `git diff 70dbbeb -- <path>` is empty (exit 0), so the
   file this worktree reads is the file that landed.

Verdict: PASS-EQUIV. This licenses pairing the brief's hub done second (T9,
tier B) with commit `70dbbeb` (tier M) *by the row id in the commit subject*,
per the predecessor rule — never by clock proximity.

## Evidence table — the rest of the chain

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject identity | t_261212154802e21ad1, git7, fill1b (cycle197); landed file `studies/git7-wave197-landing-1212.md`, +371 lines, blob `a9c5613` | M: commit subject 2026-12-12 (S2); B: fill17 allocation (S1) |
| E2 | Landed-commit -> done (derived, cross-tier) | 17:11:31Z -> 17:14:45Z = 194 s | arithmetic on T8/T9, recomputed 2026-12-12 |
| E3 | Wave position | 14th of 17 enumerated flips, 16th of 19 replayed commits; flip span 50 s, commit span 110 s | B seconds (S1), M commit stamps (S2), arithmetic |
| E4 | Commit-order vs done-order | 17/17 enumerated seats agree: commit position == flip position (recomputed here independently; the wave table below is rebuilt from `git log`, not copied) | M commit stamps (S2) + B done seconds (S1) |
| E5 | READY->done, bounded | READY exists between T4 (work freeze 16:47:13Z, S) and T8 (squash 17:11:31Z, M); so READY->squash is at most 1458 s and READY->done is the interval [194 s, 1652 s]. The 10-point cohort spread in "The wait leg, now a spread" places most mass in the upper half of that interval (mean 1000 s+, median 1559.5 s for the freeze->squash proxy), which is why this row reports the interval and never a point | M+B+S, arithmetic 2026-12-12 |
| E6 | READY artifact survival | the subject's own READY text prints no sha (T6); the previous row's READY sha `88f7251d2d67` is absent from this odb (`git cat-file -t` in the subject's session, quoted S3). So for this subject the equivalence proof is squash-only: PASS-EQUIV on the landed content, unprovable on the branch-head tree | S3 + absence measured 2026-12-12 |
| E7 | First-try (git evidence) | exactly one commit names the row id; one file; no FIX and no rebase commit exists in git. Board FIX notes are NIC, so a hub FIX round issued and answered before landing cannot be excluded from the clone — the verdict is "no FIX named in git", labelled as such | M: 2026-12-12 (S2) |
| E8 | Batch type | the 19 commits are 15 SL-GOAL studies plus 2 build rows (git8 SL-C restart-midturn, git9 SL-A c12 price-door) plus 2 unenumerated fill18 studies (git5, git29); the subject is one of the 15 studies | M: commit subjects (S2); B: allocation list (S1) |
| E9 | Brief readability / mirror lag | no brief-404 evidence for the subject row (its fill1b brief reached the seat: the subject study quotes its text, S3) and this fill17 brief is readable here. The 7 mirror-404 BURST rows belong to other seats (evidence only); mirrors arrived 17:15:29-33Z, recovery pending at brief time and still not identifiable in git at my freeze (searched every commit subject after 17:14Z for `mirror|404`: 0 hits, NIC) | absence measured 2026-12-12 (S1/S2) |
| E10 | The READY row the brief flags (git1) | at my freeze the only git1 commit after the wave is `fd86a4e` 17:25:33Z, `SL-PLAN round 37 (areas G H)`, row t_26121215153649f807 (id-decoded filing 15:15:36Z) — consistent with the awaiting READY row having been verdict-and-landed; the board's verdict instant stays NIC | M: `git log -1 fd86a4e` 2026-12-12 (S2); D: id decode |
| E11 | Scoped-landed counter | brief-stated >=901 (cycle206), tier B, decays; not recomputed from the clone (the counter is a board scope number, not a git count) | B: fill17 brief (S1) |
| E12 | Fleet traffic while this row is open | 68 commits landed on `origin/main` between 17:22Z and my freeze (21:12:45Z); `origin/main` == HEAD, so nothing landed after this row's file was written | M: `git rev-list` / `git log` 2026-12-12 (S2) |

## Wave table — 19 commits in commit order (commit M, done B)

Replayed and recomputed in this worktree 2026-12-12 (S2); done seconds from this
fill17 brief's allocation list (S1). Lag = done - commit (cross-tier
arithmetic). 17 flips are enumerated; the two unenumerated fill18 studies (git5,
git29) sit inside the commit block with their hub seconds n/p in this brief.

| # | Seat | Row id | Commit (M) | Done (B) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git33 | t_26121211492061c97c | 17:09:59 (`110cb07`) | 17:14:03 | 244 |
| 2 | git5 (n/p) | t_261212134748fec553 | 17:10:24 (`d5a2a32`) | n/p | n/p |
| 3 | git35 | t_2612121348030674f4 | 17:10:29 (`e773421`) | 17:14:09 | 220 |
| 4 | git44 | t_261212134809811a4d | 17:10:35 (`e52b0c2`) | 17:14:11 | 216 |
| 5 | git23 | t_261212134754430ac3 | 17:10:39 (`5003bf2`) | 17:14:14 | 215 |
| 6 | git29 (n/p) | t_26121213475988846a | 17:10:43 (`19572f1`) | n/p | n/p |
| 7 | git39 | t_261212143700247367 | 17:10:46 (`5666ee5`) | 17:14:22 | 216 |
| 8 | git17 | t_261212134753e60e5b | 17:10:49 (`42a2d59`) | 17:14:24 | 215 |
| 9 | git31 | t_261212143655ccb723 | 17:10:53 (`334e33a`) | 17:14:26 | 213 |
| 10 | git42 | t_26121212021652ea93 | 17:10:58 (`16303ce`) | 17:14:29 | 211 |
| 11 | git37 | t_2612121436589b1ec2 | 17:11:02 (`a751192`) | 17:14:31 | 209 |
| 12 | git8 | t_261212164545bc773b | 17:11:04 (`e86303c`) | 17:14:34 | 210 |
| 13 | git38 | t_26121213480481fd88 | 17:11:13 (`7fc2774`) | 17:14:37 | 204 |
| 14 | git26 | t_261212134758802d6c | 17:11:21 (`e98ef91`) | 17:14:40 | 199 |
| 15 | git18 | t_261212143651e48897 | 17:11:25 (`a95762c`) | 17:14:42 | 197 |
| 16 | **git7 (subject)** | **t_261212154802e21ad1** | **17:11:31 (`70dbbeb`)** | **17:14:45** | **194** |
| 17 | git10 | t_261212145058f672bb | 17:11:39 (`610f1eb`) | 17:14:48 | 189 |
| 18 | git24 | t_261212113807aab684 | 17:11:44 (`a487ff9`) | 17:14:50 | 186 |
| 19 | git9 | t_261212170043567d03 | 17:11:49 (`6ff5f36`) | 17:14:53 | 184 |

Order concordance: 17/17 enumerated seats, commit position == flip position
(recomputed here; my subject is 16th of 19 commits and 14th of 17 flips — same
rank). The lag ladder is pure drain position again: 244 s (first) tapering to
184 s (last), mean 207.2 s, head-tail spread 60 s. Structural identities hold:
lag(first) = commit span + pause = 110 s + 134 s = 244 s; lag(last) = pause +
flip span = 134 s + 50 s = 184 s. Done gaps between consecutive flips are 2-8 s
(mean 3.1 s) against commit gaps 2-30 s (mean 6.9 s): flips drain faster than
commits arrival, which is what tapers the ladder.

## The refill wave — what "Restores open >=50 and every-seat >=1" actually cost

This is the measurement no prior wave206 study made. The 17 seats were zeroed at
their flip seconds (B), the leader probed at 17:21:00Z (B), and the fill17 cohort
was filed 17:21:59Z-17:22:25Z — a 26 s window over all 17 replacement rows (D;
the 13 rows landed at freeze sit inside it at 17:22:05Z-17:22:25Z). Seat-zero =
the seat's done second until its
replacement study's commit (M). Every replacement commit re-measured 2026-12-12
in this worktree (S2); freezes quoted from each study's own wall-clock line (S5,
file:line).

| Seat | Replacement row (filed, D) | Replacement commit (M) | Seat-zero (done->commit) | filed->commit | Freeze->commit |
|---|---|---|---|---|---|
| git26 | t_261212172211dbe073 (17:22:11Z) | 18:40:17Z (`705479b`) | 5137 s (1h25m37s) | 4686 s | 1010 s |
| git35 | t_261212172216075499 (17:22:16Z) | 19:10:08Z (`0cb2b2e`) | 6959 s (1h55m59s) | 6472 s | 1661 s |
| git33 | t_2612121722153b1941 (17:22:15Z) | 19:10:25Z (`06e42b8`) | 6982 s (1h56m22s) | 6490 s | NIC |
| git24 | t_26121217221063e484 (17:22:10Z) | 19:25:07Z (`8794594`) | 7817 s (2h10m17s) | 7377 s | 2287 s |
| git39 | t_261212172222e3c08c (17:22:22Z) | 19:25:09Z (`830315a`) | 7847 s (2h10m47s) | 7367 s | NIC |
| git38 | t_2612121722200ca197 (17:22:20Z) | 19:25:11Z (`46256f9`) | 7834 s (2h10m34s) | 7371 s | 2741 s |
| git31 | t_261212172213833f54 (17:22:13Z) | 19:25:15Z (`93a599c`) | 7849 s (2h10m49s) | 7382 s | 2714 s |
| git23 | t_261212172208349d3c (17:22:08Z) | 19:25:20Z (`b4aa260`) | 7866 s (2h11m06s) | 7392 s | 1348 s |
| git17 | t_261212172205fd7e2b (17:22:05Z) | 19:25:30Z (`5abdd49`) | 7866 s (2h11m06s) | 7405 s | 1155 s |
| git18 | t_2612121722071f9350 (17:22:07Z) | 19:25:33Z (`b36cf91`) | 7851 s (2h10m51s) | 7406 s | 1094 s |
| git44 | t_26121217222561189b (17:22:25Z) | 19:25:37Z (`5a2354c`) | 7886 s (2h11m26s) | 7392 s | 3637 s |
| git42 | t_2612121722237a94a0 (17:22:23Z) | 19:40:17Z (`5ac3093`) | 8748 s (2h25m48s) | 8274 s | NIC |
| git37 | t_261212172218cf4b9b (17:22:18Z) | 19:40:27Z (`1aba9aa`) | 8756 s (2h25m56s) | 8289 s | NIC |
| **git7 (mine)** | t_261212172159371ef1 (17:21:59Z) | **not landed at freeze** | **>= 14280 s (3h58m00s)** | **>= 13846 s** | **NIC until READY** |
| git8 | t_261212172200e425d0 (17:22:00Z) | none reachable at freeze (sibling branch `c8a462a` 21:18:48Z, see note) | >= 14291 s, still zero | NIC | NIC |
| git9 | t_2612121722023dc510 (17:22:02Z) | none reachable at freeze (sibling branch `aef7ab3` 21:27:11Z, see note) | >= 14272 s, still zero | NIC | NIC |
| git10 | t_26121217220313aed9 (17:22:03Z) | none reachable at freeze (sibling branch `34d0832` 21:20:03Z, see note) | >= 14277 s, still zero | NIC | NIC |

Measured shape of the refill wave (n = 13 restored + 4 unrestored):

- Seat-zero for the restored 13: min 5137 s, median 7849 s, max 8756 s — a
  1h25m-2h26m band, against a brief that sizes each study at 15-60 min. The
  refill work itself is not the long pole; the queue wait is.
- filed->commit for the same 13: min 4686 s, median 7382 s, max 8289 s. So
  filing happened inside a 26 s window but completion spread over 2h25m: the
  cohort's *landing* is burst-shaped (8 commits in a 30 s drain at
  19:25:07-19:25:37Z; two 10-17 s clusters at 19:10 and 19:40).
- The four seats still zero at freeze (git7, git8, git9, git10) exceed every
  restored seat: the shallowest is git10 at >= 14277 s versus the restored max of
  8756 s, and git7 (mine) is >= 14280 s. So at freeze the brief's "every-seat
  >=1" was 13/17, and the four outstanding are the tail, not the middle — the
  post-freeze note below shows three of them closing inside 16 minutes, which is
  the same tail measured again, not a different phenomenon.
- Probe->replacement filing is 59 s here and git17 measured 65 s (S5); the
  seconds-scale refill clock and the hours-scale completion are two different
  numbers, and only the second one zeroes or un-zeroes a seat.

### Post-freeze correction (measured after the study freeze, so the four-zero
count decays)

The four still-zero seats above are floors read at the 21:12:45Z freeze. Three
of them filled minutes later, on sibling branches — not on `origin/main` at this
read, so they are *not* landings yet (`merge-base --is-ancestor` exit 1 for each):

| Seat | Replacement row (filed, D) | Replacement commit (M, sibling branch) | Reachable from `origin/main` at this read? |
|---|---|---|---|
| git8 | t_261212172200e425d0 (17:22:00Z) | 21:18:48Z (`c8a462a`) | no |
| git10 | t_26121217220313aed9 (17:22:03Z) | 21:20:03Z (`34d0832`) | no |
| git9 | t_2612121722023dc510 (17:22:02Z) | 21:27:11Z (`aef7ab3`), plus 21:28:44Z and 21:29:40Z | no |
| git7 (mine) | t_261212172159371ef1 (17:21:59Z) | this row's own commits `eb0efac` 21:26:30Z .. `18f22b1`, same situation: branch-local until the supervisor pushes | no |

So the brief's "every-seat >=1" moved from 13/17 at freeze to 1 unrestored seat
(git7) in the 16 minutes after it, purely by the three peers finishing their own
files — and the last one left is the seat writing this study, whose seat-zero
clock keeps running until the push. The 13-seat band (5137 s-8756 s) and the
filing window (26 s over all 17) are unaffected by this decay; the four floors
become points as soon as those commits land.

## The wait leg, now a spread instead of a bracket

Every predecessor study that audited a wave206 landing hit the same wall: the
READY instant is not relayed by the brief and `notes_of` drops the note `at`, so
READY->LANDED could only be bounded — git31's F3 bracket [213, 9451] s (43x wide
at its own bottom), git44's 216 s <= x <= 12,110 s, git33's (244 s, 2779 s).
Those brackets pair a git floor (squash->done) with the whole pre-squash age as
the ceiling. But a study's own wall-clock freeze is the instant its work was
complete, and its squash committer time is git-measured, so freeze->squash is a
*point* per row for free. Ten same-cohort values (my subject + 9 peers, each
peer's freeze quoted from its own file with the line cited in Sources):

`1010, 1094, 1155, 1348, 1458 (mine), 1661, 2287, 2714, 2741, 3637` s.

- min 1010 s (git26), median 1559.5 s, max 3637 s (git44) — a 3.6x spread, so
  the wait is not a machine constant; it is the per-row tail of the drain.
- My subject (1458 s) sits at the 40th percentile of the cohort. Three peers
  waited over 45 min after their own work freeze (git31 2714 s, git38 2741 s,
  git44 3637 s) while two waited under 20 min (git26 1010 s, git23 1348 s).
- Because READY follows the freeze (gate requires SEEN then READY after the
  push, S7), freeze->squash is an upper bound on READY->squash; the spread
  therefore bounds the invisible leg from above with a real distribution, and the
  floor stays the git-measured squash->done (194 s here). The honest reading of
  this row's READY->done is the interval [194 s, 1652 s] with the cohort placing
  most of the mass in the upper half — the reverse of a total-only report, which
  would have called this a 194 s landing.

## Cross-cohort consistency check (new, and it found one defect)

A wave study is only comparable to its siblings if each one pairs the squash sha
to the right row. I checked all 13 landed sibling studies mechanically: for each,
the row id named by its commit subject must be the row id the study audits.
12/13 agree. One disagrees:

| Seat | Study's audited row id | Commit subject's row id | Verdict |
|---|---|---|---|
| 12 of 13 (git17, git18, git23, git24, git26, git31, git33, git35, git37, git38, git39, git42) | matches its brief allocation | matches | consistent |
| git44 | t_2612121149310a3e9b (its wave175 row; its committing squash is `344ac1f` 13:40:52Z) | t_261212134809811a4d for the `e52b0c2` squash the study uses | **mis-paired**: the squash sha, the flip lag (216 s) and the file content are right, but the row id stamped on them is one wave older |

git44's defect is deeper than a label, and I re-measured it rather than repeat
it. Its E5 (labelled M) states: squash `e52b0c2`, parent `344ac1f`, 1 file +101
on `studies/git44-wave175-landing-1212.md`, blob `c1f0e1f6`. Git says: parent
`e773421`, 1 file +148 on `studies/git44-wave186-landing-1212.md`, blob
`1b90c97c94eddc899d4a3ba19511bf71355cb384` — and `c1f0e1f6` matches neither the
wave175 blob (`eedbf679`) nor the wave186 blob, at that commit or at HEAD. Its
E7 conclusion (the payload survives byte-for-byte; `git diff e52b0c2..HEAD` on
that file = 0 lines) is true, but it rests on a blob id that does not exist in
the commit it names. So one of thirteen landed wave206 studies carries an
M-tier claim that a five-second `git show` refutes — and the check that catches
it is the same row-id keyed pairing my own subject used, plus one `rev-parse`.

git44's headline also decodes its filing as 13:48:09Z where the id digits
`261212114931` read 11:49:31Z by the S6 method used by every other study — a
1h58m38s discrepancy that would move every age it reports. git42's study is
consistent but never names its own row id at all, so the same check scores it
"passing on the subject, silent on self". No arithmetic of mine rests on a
sibling's derived numbers; this check is about their comparability, not my own.

## Findings

**F1 — The landing half is fast, FIFO and git-provable; it is not the
bottleneck (E2-E4, E7).** 19 commits replay 17:09:59Z-17:11:49Z linearly (each
squash's parent is the previous row's squash), flips follow 17:14:03Z-17:14:53Z
at 2-8 s cadence, commit order == done order 17/17, lag tapers 244 s->184 s by
pure drain position, and my subject's 194 s squash->flip is right on that
ladder at position 14. Exactly one commit and one file per row id, no FIX commit
in git: first-try-in-evidence. Blob PASS-EQUIV at commit/HEAD/origin/main with an
empty worktree diff. Nothing here needs a tool change.

**F2 — The leg that was a bracket for nine cuts is now a spread (new).** Nine
siblings quote a wall-clock freeze; pairing each with its git-measured squash
gives 10 same-cohort points for work-freeze->squash: 1010-3637 s, median
1559.5 s, my subject 1458 s at the 40th percentile. The invisible READY->squash
leg is bounded above by this spread and below by the git floor (194 s), so
READY->done for this row reads [194 s, 1652 s] with the cohort placing most mass
in the upper half. A total-only report ("a 194 s landing") would have been
wrong by up to 8.5x. This is the first cut of this line that converts the
bracket to points without a board export and without a new tool — it uses only
what every study already writes (its own freeze) and what git already stamps.

**F3 — The fill wave's real cost is seat-zero, and it is 1h25m-2h26m for the 13
restored seats, still open for four at freeze (new; three of the four closed
within 16 minutes after it).** The brief sizes a study at 15-60
min; the measured seat-zero for restored seats is 5137-8756 s (median 7849 s),
filed->commit 4686-8289 s, with all 17 replacement rows filed inside a 20 s
window (17:22:05-17:22:25Z) and completing in bursts (8 commits inside a 30 s
drain). git7, git8, git9 and git10 were still zero >= 14272-14291 s at my
freeze — longer than any restored seat — so "every-seat >=1" was 13/17 at
freeze. The seconds-scale refill clock (probe->replacement 59 s here, git17's
65 s) and the hours-scale completion are different numbers; the second is what
un-zeroes a seat, and it is the one the fill brief does not size for.

**F4 — The READY artifact does not survive, by design of what the seat writes
(E6).** The subject's own READY text names its branch and the file it adds but
prints no sha; the prior row's READY sha `88f7251d2d67` is absent from the odb;
the board's `at` is dropped by `notes_of`. So the tree proof that wave196 could
re-run degrades to squash-only for every wave206 row: content equivalence is
PASS-EQUIV, branch-head equivalence is unprovable, and no audit can invent it.
The cheapest carrier is one line in the READY note text the seat itself writes.

**F5 — One sibling study pairs its squash to the wrong row generation, and its
M-tier blob id fails a `git show` (new).** git44 stamps its correct sha, flip lag
and file content with the row id of its wave175 predecessor (and mis-decodes
that id's filing by 1h58m38s); deeper, its E5's parent, file, +line count and
blob id belong to no commit in the clone (real: parent `e773421`, +148 on the
wave186 file, blob `1b90c97c`). Its hours are unaffected and its equivalence
conclusion survives on the true blob; the labels do not. Because the fix is
row-id keyed pairing plus one `rev-parse`, it is a grep per file, not a board
export. git42's study passes on its subject and never names its own row id at
all.

**F6 — The chain is a documentation recursion, not a gain line (C6/C14).** This
row audits a study row that audited a study row (git7's wave196 -> wave197 ->
wave206; git17 measured the same three-link recursion). The landed artifact is
+371 doc lines, 0 behaviour change, so the fill wave restores open count and
seat presence without shipping anything that beats live on unseen weeks. That is
the brief's stated intent and it is honest work, but it must not be reported as
progress on gain.

**F7 — The fleet kept moving under this row (E12).** 68 commits landed on
`origin/main` between the probe and my freeze, and `origin/main` == HEAD at
freeze, so nothing landed after this file existed: this study is a snapshot of a
draining fleet whose open-count meter moved on without the four zero seats it was
written to serve.

## Ranked conclusion (first = do first)

Weights: gain-per-cost 0.50 (does the change move passing/gain or only the
meter), measurability 0.25, cost 0.25. Scores 1-5.

1. **R1 — Publish the fill wave's seat-zero duration and size the fill brief for
   it; pre-warm the next study inside the drain pause (F3).** Evidence: restored
   seats cost 5137-8756 s against a 15-60 min brief size, all 17 replacements
   filed inside 26 s and completing in bursts, four seats still zero >= 14272 s
   at freeze. Action: carry seat-zero (done second -> replacement commit) beside
   the probe second in every fill readout, and have each seat keep its
   next-study skeleton ready so the queue wait is the only variable. This is
   the number the brief's own goal ("Restores open >=50 and every-seat >=1")
   is judged on, and it is now measurable from git + the brief alone.
   (5 / 5 / 5 -> 5.00)
2. **R2 — Stamp the work-freeze second and the READY sha in the study's own
   READY text, so the wait leg stays a point value across cuts (F2/F4).** My
   subject's freeze was quoted, which is what made F2 possible; its READY sha was
   not printed, which is why R4's proof stays degraded. Action: two lines in the
   READY block the seat already writes (freeze second + 12-hex head sha). Zero
   new tooling, and it converts nine cuts of brackets into a per-row spread.
   (5 / 5 / 5 -> 5.00 — same score, ranked second only because R1's number is
   the one the board's goal is judged on and R2 is its instrument)
3. **R3 — Make row-id-keyed pairing plus one `rev-parse` a one-grep cohort check
   on every wave study (F5).** Evidence: one of 13 landed siblings stamped the
   right sha with the wrong row id, mis-decoded its filing by 1h58m38s, and its
   M-tier blob id matches no commit in the clone. Action: for each wave study,
   assert the row id in its commit subject appears as the study's audited row,
   that the id digits decode to the filing it prints, and that every blob id it
   prints resolves against the commit it names. Cheap, automatable, and it
   protects the comparability every cross-wave conclusion rests on.
   (4 / 5 / 5 -> 4.50)
4. **R4 — Keep reporting READY->LANDED as [git floor, cohort spread], never as
   a single invented point (F2).** Evidence: this row's honest interval is
   [194 s, 1652 s] while a naive read of the done second gives a 194 s point
   that is wrong by up to 8.5x. Action: the two numbers are free; report both,
   with the floor named as git-measured and the ceiling named as
   cohort-observed. (4 / 4 / 5 -> 4.25)
5. **R5 — Refuted: "landing latency is the refill cost" and "the wave window is
   the content age" (F1/F3/F6).** The flip side of this row was 194 s while its
   seat stayed zero for hours; the content existed 4m04s before the flip window
   opened; and the wave restored meters, not gain. Any readout that ranks seats
   by raw flip lag, or counts 19 landed rows as progress, repeats the errors
   F1-F3 measure. (1 / 2 / 5 -> 2.25)

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief (row t_261212172159371ef1): 17 allocations with done seconds (git7 17:14:45Z), wave window 17:14:03Z-17:14:53Z, 19 rows, probe 17:21:00Z OPEN=0, 1 READY row (git1) awaiting verdict, 7 mirror-404 BURST rows (mirrors 17:15:29-33Z, recovery pending), 7 HELP7-released rows todo unclaimed ~3 h, scoped landed >=901, per-study size 15-60 min, INTENT "Restores open >=50 and every-seat >=1" | 2026-12-12 | method (2y) | T9-T11, E1-E5, E9-E11, F3 |
| S2 | Git replay in this worktree: subject commit `70dbbeb` (show/stat/blob/ancestor/parent/diff), 19 cohort commits 17:09:59Z-17:11:49Z, 13 fill17 replacement commits 18:40:17Z-19:40:27Z, no git8/git9/git10 commit after 17:20Z, `git log -1 fd86a4e` 17:25:33Z, HEAD `6f0e39b` = `origin/main` 20:40:25Z, 68 commits since the probe, `git cat-file`/`merge-base`/`rev-parse` checks | 2026-12-12 | tool (60d) | T8, T12, E1-E4, E7-E10, E12, F1, F3, F5 |
| S3 | `studies/git7-wave197-landing-1212.md` (the landed artifact itself: row header, own freeze 16:47:13Z, worktree standup 16:02:02Z, its READY text without a sha, its reflog/git reads, its 200 s READY->LANDED split 66 s + 134 s, its F1-F5/R1-R4) | 2026-12-12 | tool (60d) | T1, T4-T6, E6, F2, F4, F6 |
| S4 | `studies/git7-wave196-landing-1212.md` and `studies/git7-wave175-landing-1212.md` (the seat's prior chain: the tree proof that worked, the READY->LANDED bracket 234 s < x <= 7081 s, `notes_of` drops `at`) | 2026-12-12 | tool (60d) | E6, F2, F4 precedent |
| S5 | Sibling fill17 studies that self-quote a wall-clock freeze, with the line frozen: `studies/git26-wave206-landing-1212.md` (18:23:27Z, line 24), `studies/git44-wave206-landing-1212.md` (18:25:00Z, line 24), `studies/git38-wave206-landing-1212.md` (18:39:30Z, line 28), `studies/git31-wave206-landing-1212.md` (18:40:01Z, line 233), `studies/git35-wave206-landing-1212.md` (18:42:27Z census freeze, line 183/line 7), `studies/git24-wave206-landing-1212.md` (18:47Z wall clock, line 103), `studies/git23-wave206-landing-1212.md` (19:02:52Z, line 27), `studies/git17-wave206-landing-1212.md` (19:06:15Z, line 88; its probe->replacement 65 s), `studies/git18-wave206-landing-1212.md` (19:07:19Z, line 24) | 2026-12-12 | tool (60d) | the 10-point wait spread, F2; seat-zero cross-check, F3 |
| S6 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), method used across the seat's chain and its siblings | 2026-12-12 (read) | method (2y) | T1, T11, the refill table; class D |
| S7 | `superleader/land_gate.py` (SEEN before the newest READY; no FIX after it) and `burst/supervisor.py` (SEEN then `READY <branch> <sha[:12]>`; `notes_of` drops the note `at`), read at this freeze | 2026-12-12 (in tree) | tool (60d) | T2/T3/T6/T7, E5, E7, F4 |
| S8 | `studies/git33-wave206-landing-1212.md`, `studies/git31-wave206-landing-1212.md`, `studies/git39-wave206-landing-1212.md` and `studies/git37-wave206-landing-1212.md` (same-wave siblings: the 17/17 order control, the [213, 9451] s bracket this cut narrows, the surviving-READY-sha problem) | 2026-12-12 | tool (60d) | E4/E5 cross-validation, F2 |
| S9 | `studies/zero-seat-recovery-1210.md` (a seat's zero duration is set by refill-wave cadence, not by the landing that freed it) and `studies/second-journey-landed-1212.md` (a study row landed from its refill row, READY instant unrecorded) | 2026-12-12 (read) | tool (60d) | F3, F4 precedent |

In-threshold dated sources: S1-S9 = 9, all dated inside the 60-day tool
threshold at the 2026-12-12 reference (the oldest in-threshold read is
2026-12-12; no source older than 60 days is used except the method decode S6,
which is proven math and not counted). Interval, share, spread, lag and rank
arithmetic is proven math with its inputs shown, not counted as a dated source.
Hub note seconds (claim/SEEN/READY/FIX) for the subject row are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone.

## Proven math (any age, not counted above)

- Arithmetic (stdlib `datetime`, 2026-12-12): filed 15:48:02Z -> standup
  16:02:02Z = 840 s; standup -> freeze 16:47:13Z = 2711 s; freeze -> squash
  17:11:31Z = 1458 s; squash -> done 17:14:45Z = 194 s; done -> probe 17:21:00Z
  = 375 s; probe -> this row filed 17:21:59Z = 59 s; filed -> done = 5203 s.
- Shares of filed->done: seat-side to freeze 3551/5203 = 68.2%; post-freeze
  <= 1652/5203 = 31.8%; flip alone 194/5203 = 3.7%.
- Wave ladder: lags 244, 220, 216, 215, 216, 215, 213, 211, 209, 210, 204, 199,
  197, 194, 189, 186, 184 — mean 207.2 s, head-tail 60 s; done gaps mean 3.1 s
  vs commit gaps mean 6.9 s; identities 110+134 = 244 and 134+50 = 184.
- Seat-zero (restored 13): 5137, 6959, 6982, 7817, 7834, 7847, 7849, 7851,
  7866, 7866, 7886, 8748, 8756 s — min/median/max 5137/7849/8756.
- filed->commit (same 13): 4686, 6472, 6490, 7367, 7371, 7377, 7382, 7392,
  7392, 7405, 7406, 8274, 8289 s — min/median/max 4686/7382/8289.
- Still-zero four at freeze 21:12:45Z: git7 >= 14280 s, git8 >= 14291 s,
  git9 >= 14272 s, git10 >= 14277 s (>= because the replacement has not landed).
- Wait spread (10 points): 1010, 1094, 1155, 1348, 1458, 1661, 2287, 2714,
  2741, 3637 s — min 1010, median (1458+1661)/2 = 1559.5, max 3637; my subject
  at the 40th percentile (3 of 10 points below it). READY->done interval for
  this row: floor 194 s, ceiling 1652 s.
- Rule of three: 10 wait points and 13 seat-zero points are enough for a band,
  not for a rate; every claim above is a band with its n named.
- Absence is not zero: an unreadable object or an unrelayed second bounds a
  claim, it never fills one.

## Risks and what would refute this study

- Sibling freezes (S5) are self-quoted session wall clocks, not git stamps; a
  peer that edited its file after its freeze would widen its freeze->squash
  value. The 12/13 pairing check and the blob identities are git-measured and
  unaffected.
- Commit stamps are lander-replay committer times on main (the subject author is
  the lander identity), so E4's order agreement could measure the replay
  sequence rather than the agents' push order. The blob verdict is unaffected
  and every pairing is row-id keyed.
- The done seconds are brief-tier; if one middle position was recorded one
  position late, the ladder's shape changes without breaking any pairing or the
  seat-zero bands (their floors are the git-measured replacement commits).
- Seat-zero for the four unrestored seats is a floor, not a point: their
  replacements had not landed at freeze. If they land minutes after this file,
  the 13/17 count and the four floors move; the restored-13 band does not.
- Mirror-404 recovery and the git1 verdict instant are NIC at freeze; a later
  hub export fills them without touching any measured leg (E9/E10).
- git44's mis-pairing (F5) is one check over 13 files at one freeze; a sibling
  study edited after my read could repair its own header and remove the
  discrepancy without touching its arithmetic.
- The freeze->squash spread mixes seats and waves-within-a-wave (the 19:25 drain
  cluster and the 19:40 cluster); treated as one cohort per the brief's single
  filing window, but a cadence split (drain vs late) would narrow the tails.
- My subject's freeze is quoted by its own artifact (S3), the same tier as the
  peers; if that study's wall clock were local-time, its 1458 s would move and
  the spread's median would shift by one position, not its shape.
- A checker sub-agent re-verified this file's claims independently after the
  first commit (a 10-command run) and its two scope flags were adopted here: the
  seat-zero floors decay (post-freeze note) and the "no git8/git9/git10 commit"
  claim is now stated with its ref scope and freeze. Nothing else it flagged
  survived re-measurement.
- The post-freeze sibling commits (git8/git9/git10) are branch-local at this
  read; if the lander rewrites them when it pushes, their shas move while their
  committer times and content do not, so the decay table's shas are the only
  cells that can go stale.

## FILES

- studies/git7-wave206-landing-1212.md (new; the only file added by this row).
  The pre-existing `opencode.json` harness edit predates this row, is untouched
  and excluded from this row's commit (landed precedent: every wave206 sibling).

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave206-landing-1212.md`
  -> `56` (this worktree, 2026-12-12, measured on the file's final committed
  state; RED before the first write: exit 2, "No such file or directory"; the
  count moved 54 (add commit `eb0efac`) -> 55 -> 57 -> 56 as the CHECK, READY and
  refill-table lines were finalised; >= 5 required).
- `python3 tools/study_freshness_check.py studies/git7-wave206-landing-1212.md`
  -> `studies/git7-wave206-landing-1212.md: dated=11 oldest=2026-12-12
  reference=2026-12-12` (exit 0, no STALE line; the tool's count is 11 because
  it also counts the two dated closing lines of the Sources section — the source
  rows themselves are the 9 in-threshold sources listed there).
- `git status --porcelain=v1` before this row's commit: ` M opencode.json`
  (pre-existing harness edit, never staged) and
  `?? studies/git7-wave206-landing-1212.md` (this row's only added file). After
  the commit: only ` M opencode.json` remains.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 73.58s
  (0:01:13)`, exit 0 — re-run 2026-12-12 in this worktree with this study
  committed, identical in counts to the pre-add baseline `5093 passed, 4 skipped,
  312 xfailed in 74.76s (0:01:14)`, exit 0, measured before this file existed; the
  only change is this markdown file and nothing in `tests/` reads `studies/`
  (a checker sub-agent re-ran the same command independently after the first
  commit: `5093 passed, 4 skipped, 312 xfailed in 70.64s`, exit 0).

## READY note (row t_261212172159371ef1; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_261212172159371ef1`. Add-commit sha (measured 2026-12-12 from
`git rev-parse HEAD` right after the study commit; this is the commit that added
the file): `eb0efacccf923ab51721c3847744df3cfbce95db` (committer
2026-12-12T21:26:30Z; 1 file, 552 insertions). Every sha in this row's note text
is measured from git at the line that uses it, never recalled.
Note text to post on the hub: `READY burst/t_261212172159371ef1 <sha from git
rev-parse HEAD>` — `studies/git7-wave206-landing-1212.md` added on this branch
by `eb0efac` (one file; the harness `opencode.json` edit excluded, per the
landed precedent). Brief CHECK, freshness and suite outputs are pasted above.
The post-push tip is the sha the row note carries, and it is read from
`git rev-parse HEAD` at push time, never recalled: at this row's final commit
it reads `f6e4c21a5982b2cec93410a8ed93611490e5a7e9` (8 commits on this branch,
every one of them this studies file and nothing else). If another commit lands
on this branch before the push, push-time's read supersedes this line.
