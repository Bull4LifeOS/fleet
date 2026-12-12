# Wave-34 landing at 05:14:11Z: git48 wave31-audit row — what the clone can prove

Slug: `git48-wave34-landing-1212` · Date: 2026-12-12 · Seat: git48 · Row: t_26121204190032d3ab

FILES: studies/git48-wave34-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** The burst_lander landed 25 git rows on 2026-12-12 in one
  wave (hub done 2026-12-12T05:13:55Z-05:14:52Z, brief-stated), zeroing
  sixteen seats (leader probe 2026-12-12T05:20:55Z OPEN=0 each,
  brief-stated). git48's just-landed row `t_26121204190032d3ab` flipped
  done at 2026-12-12T05:14:11Z (brief-stated). This study audits that
  landing in the common form: the row's note chain (claim/SEEN/mirror
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, brief-404/mirror lag if any, >=5 dated
  sources, ranked conclusion (first = do first). Freeze times stated;
  no invented numbers. Nothing else changes.
- **BEST:** Extend, do not rebuild. The landed row itself,
  `studies/git48-wave31-landing-1212.md` (commit `34d25e5f732e`,
  2026-12-12), set the same-seat tiers, lag method and cohort replay;
  the coded gate `superleader/land_gate.py` `decide()` already
  defines note-order proof. This study replays only the fresh git
  evidence for the 16 fill16b-allocated rows against their brief hub
  done seconds, plus a retrospective replay of the landed file's own
  CHECK.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6d` (committer 2026-12-12T00:52:54-05:00 =
  2026-12-12T05:52:54Z). Board notes are hub-side, not in this clone,
  so hub done / SEEN / READY / FIX / mirror seconds are brief-stated
  (tier B) unless git verifies them. Git verifies identity: all 16
  allocated rows resolve to exactly one commit each in `--all`,
  ancestors of HEAD, subjects naming seat + row, one landed file each,
  committer UTC 2026-12-12T05:09:36Z-05:12:04Z (recomputed this run,
  16/16). `tools/test_study_door.py` is absent in this clone (checked
  2026-12-12), so this note lives in the file itself, per landed-study
  precedent (`studies/git48-wave31-landing-1212.md:35-37`).
- **PLAN:** (1) stand-down check for this slug; (2) replay identity in
  git for the allocated row and its 15 cohort neighbours (resolve,
  ancestor, subject, landed file, committer UTC); (3) join brief hub
  done seconds on a separate clock, derive lags and order, never
  assign a hub second to a git event; (4) tier READY/SEEN/FIX/mirror
  as NIC/B negatives (notes absent), so exact READY->LANDED latency is
  graded uncomputable rather than estimated; (5) verify squash
  equivalence of the landed sha in-clone; (6) replay the landed file's
  own CHECK retrospectively; (7) ranked conclusion, first = do first.
- **DONE-10/10:** file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave34-landing-1212.md`
  >= 5) passes; evidence table carries row ids + timestamps for the
  allocated row plus the 16-row cohort; `git status` shows only this
  file added by this row (the pre-existing harness `opencode.json`
  edit predates this row, is restored before commit, and is never
  committed); full suite green.

Stand-down (done-when 0): checked 2026-12-12 before writing — no file
at slug `git48-wave34-landing-1212` in `studies/` and
`git log --all -- studies/git48-wave34-landing-1212.md` is empty, so
no sibling row landed it first.

## Question

When git48's fill16 row `t_26121204190032d3ab` flips in the
2026-12-12T05:13:55Z-05:14:52Z wave, what may a clone-side audit
honestly claim was proven? Three questions decide it: (a) is the
landed commit on this main line the commit that carried the row
(seat + row in subject, landed file inside the brief's FILES, and
squash-equivalent to what the lander flipped)? (b) does the note
chain pass the coded land gate — newest READY decides, a SEEN before
it, no FIX after that READY (K05, `burst/KIT_PREAMBLE.txt:28`),
READY sha matching the branch head
(`superleader/land_gate.py:110-159`)? (c) what latency is actually
computable, given READY seconds are not in this clone?

Freeze times, stated once and used everywhere below: wave hub
2026-12-12T05:13:55Z-05:14:52Z (25 flips, 57 s, brief-stated, tier B);
leader probe 2026-12-12T05:20:55Z (OPEN=0 for the sixteen seats,
brief, tier B); git committer span of the 16 allocated rows
2026-12-12T05:09:36Z-05:12:04Z (148 s, measured 2026-12-12, tier G);
this replay at HEAD `7b37e40f2c6d` on 2026-12-12. The other 9 hub
flips of the 25 are not allocated or named with hub seconds in this
brief, so no full-25 committer span is claimed here.

Provenance tiers, defined once: **G** = git/in-clone measured this run;
**B** = brief/hub-supplied, not re-measurable in this clone;
**D** = derived here from G+B (lags, order, positions); **NIC** = not
in clone. **PASS-ID, PARTIAL-NOTE** = identity replayed in git while
READY/SEEN/FIX remain tier-B/NIC negatives; a tier-B "none found" is
never upgraded to PASS (same definitions as
`studies/git48-wave31-landing-1212.md:81-87`).

Author/subject split, stated to avoid the trap: the wave34 subject
row `t_26121204190032d3ab` is the fill16 row that *authored*
`studies/git48-wave31-landing-1212.md`. That file's own subject was
the earlier row `t_2612120316440d40dc` — already audited, not
re-audited here (`studies/git48-wave31-landing-1212.md:89-93`).

## Evidence table 1 — the allocated row's chain (git48)

| Link | Value | Tier / source |
|---|---|---|
| Row id | `t_26121204190032d3ab` ([fill16] wave31 landing study) | B brief allocation; G in landed subject |
| Filed (row-id decode) | 2026-12-12T04:19:00Z (first 12 digits YYMMDDHHMMSS UTC, decode validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-148`) | D |
| Claim / SEEN / mirror | no hub note text in this clone; per-note second not stated; no brief-404/mirror lag stated for this row in the brief or the clone (brief-not-readable form: `burst/supervisor.py:429-431`) | NIC |
| READY (at/by/sha) | second, author and branch sha not in clone and not quoted in the brief for this row (form: `READY <branch> <sha12>`, posted after push + green pytest at `burst/supervisor.py:490-491`) | NIC |
| Landed commit | `34d25e5f732ebfb3294c19929de99916b69e039b` (`34d25e5f732e`) | G `git show`, 2026-12-12 |
| Committer UTC | 2026-12-12T05:10:43Z (authored `2026-12-12T00:10:43-05:00`) | G |
| Subject | `SL-GOAL study git48-wave31-landing-1212 [fill16] (burst agent git48, row t_26121204190032d3ab)` | G |
| Ancestor of HEAD `7b37e40f2c6d` | yes (`git merge-base --is-ancestor`); exactly 1 commit in `--all` names this row | G |
| Landed file (only file) | `studies/git48-wave31-landing-1212.md`, 294 insertions — exactly its own FILES line (`studies/git48-wave31-landing-1212.md:5`) | G |
| Squash equivalence (in-clone) | `git diff 34d25e5f732e HEAD -- studies/git48-wave31-landing-1212.md` is empty (0 bytes) and the file blob is identical at the landed commit and at HEAD (`b4a4d3471123`): the content on this main line is byte-identical to the landed commit's tree for that file. No branch-side sha for this row is quoted in the brief, so equivalence to a lander-quoted branch sha is unprovable here — and unneeded: pairing rests on the row id in the subject | G |
| Hub LANDED (done) | 2026-12-12T05:14:11Z | B brief allocation |
| Filed -> commit | 3103 s (04:19:00Z -> 05:10:43Z, 51m43s) | D |
| Commit -> hub lag | 208 s (05:10:43Z -> 05:14:11Z) | D |
| Filed -> hub done | 3311 s (55m11s) | D |
| READY -> LANDED latency | **exact value not computable** — the READY second is NIC; no estimate is substituted. Lower bound only: >208 s (the squash commit's committer second follows the READY the lander acted on, by construction of the gate-then-squash path) | NIC, D bound |
| FIX rounds | no FIX commit naming this row in `--all` besides the landing commit (1 commit total): first-try in clone. Hub-side FIX notes absent, so a pre-READY FIX round on the hub cannot be excluded | G for clone, B/NIC for notes |
| Wave position | committer: 4th of the 16 allocated commits, +67 s after the first allocated committer second (2026-12-12T05:09:36Z, git43), 81 s before the last (2026-12-12T05:12:04Z, git49). Hub: 4th of the 16 enumerated done seconds, +16 s after wave start (2026-12-12T05:13:55Z), 41 s before wave end (2026-12-12T05:14:52Z). Rank among all 25 hub flips unknown — the other 9 flips are not allocated in this brief | D from B, G for committer |
| Verdict | **PASS-ID, PARTIAL-NOTE** | G identity, B/NIC notes |

The coded gate is the standard a lander verdict must satisfy, not
proof the external lander ran it: `decide()` lands only when the
newest READY had a SEEN between the previous READY and it (or an
earlier same-sha READY had one and no FIX intervened), no FIX came
after the newest READY (`superleader/land_gate.py:135-137`), and the
READY sha prefix-matches the branch head (`:139-143`, SEEN `:146`).
For this row all three note legs are NIC in this clone; the flip is
observed only as the brief's tier-B done second
2026-12-12T05:14:11Z. Its internal gate verdict does not live here.

## Evidence table 2 — the 16 allocated rows (cohort replay)

Replayed 2026-12-12 at HEAD `7b37e40f2c6d`: every allocated row has
exactly one commit in `--all` naming it, an ancestor of HEAD, subject
naming seat + row, one landed file (G). Hub done seconds are brief
tier B; lag and order are derived (D). Sorted by hub done second —
which on 2026-12-12 is also the committer order for these 16 (finding
2). The brief enumerates 16 of the 25 hub flips; the other 9 are not
named with hub seconds in this brief, so no 25-commit committer span
is claimed.

| # | Seat | Row id | Evidence sha12 | Commit UTC (G) | Hub done (B) | Lag s (D) | Landed file (G) |
|---|---|---|---|---|---|---|---|
| 1 | git43 | t_26121204311184d765 | 7d7ea9b3ccab | 2026-12-12T05:09:36Z | 2026-12-12T05:13:55Z | 259 | studies/git43-wave32-landing-1212.md |
| 2 | git44 | t_261212043114204955 | 263e872a08df | 2026-12-12T05:10:36Z | 2026-12-12T05:14:06Z | 210 | studies/git44-wave32-landing-1212.md |
| 3 | git14 | t_261212041834c381c7 | c51e579aaf9f | 2026-12-12T05:10:41Z | 2026-12-12T05:14:09Z | 208 | studies/git14-wave31-landing-1212.md |
| 4 | **git48** | **t_26121204190032d3ab** | **34d25e5f732e** | **2026-12-12T05:10:43Z** | **2026-12-12T05:14:11Z** | **208** | **studies/git48-wave31-landing-1212.md** |
| 5 | git42 | t_261212041856c03ab1 | 18b72065c127 | 2026-12-12T05:10:45Z | 2026-12-12T05:14:13Z | 208 | studies/git42-wave31-landing-1212.md |
| 6 | git16 | t_261212041836c3f391 | 11a0f534c10b | 2026-12-12T05:10:50Z | 2026-12-12T05:14:18Z | 208 | studies/git16-wave31-landing-1212.md |
| 7 | git46 | t_26121204311792bb7e | a12b573f281b | 2026-12-12T05:10:53Z | 2026-12-12T05:14:20Z | 207 | studies/git46-wave32-landing-1212.md |
| 8 | git47 | t_261212041858982978 | 378c0a9e5a27 | 2026-12-12T05:10:58Z | 2026-12-12T05:14:25Z | 207 | studies/git47-wave31-landing-1212.md |
| 9 | git50 | t_26121204312070bcf0 | 6c04e9eb249d | 2026-12-12T05:11:01Z | 2026-12-12T05:14:28Z | 207 | studies/git50-wave32-landing-1212.md |
| 10 | git37 | t_261212041852acc350 | 61459a3c7d16 | 2026-12-12T05:11:18Z | 2026-12-12T05:14:32Z | 194 | studies/git37-wave31-landing-1212.md |
| 11 | git36 | t_261212041850a7dfd2 | fee45e206523 | 2026-12-12T05:11:21Z | 2026-12-12T05:14:34Z | 193 | studies/git36-wave31-landing-1212.md |
| 12 | git38 | t_26121204310683ef02 | cb972cfde3cf | 2026-12-12T05:11:23Z | 2026-12-12T05:14:37Z | 194 | studies/git38-wave32-landing-1212.md |
| 13 | git45 | t_261212043115cc8cb9 | f9b5843a3620 | 2026-12-12T05:11:43Z | 2026-12-12T05:14:41Z | 178 | studies/git45-wave32-landing-1212.md |
| 14 | git33 | t_261212041847c1e742 | 060ee118768b | 2026-12-12T05:11:51Z | 2026-12-12T05:14:46Z | 175 | studies/git33-wave31-landing-1212.md |
| 15 | git41 | t_261212041854775730 | 1c48d82adb93 | 2026-12-12T05:11:54Z | 2026-12-12T05:14:48Z | 174 | studies/git41-wave31-landing-1212.md |
| 16 | git49 | t_26121204311917fb7d | 4f6b3fa42f82 | 2026-12-12T05:12:04Z | 2026-12-12T05:14:52Z | 168 | studies/git49-wave32-landing-1212.md |

Note on row 15: git41's landed file here is its fill16 wave31 study
row. The brief also states a separate HELP-blocked row on the git41
seat that is still blocked — the two must not be conflated (tier B,
2026-12-12). No blocked sibling row is stated for git48 in this
brief, and none is claimed here. Rows 1 and 16 are also first and
last on the committer clock (G): git43 is the brief's FIRST flip of
the wave (2026-12-12T05:13:55Z) and git49 its LAST flip
(2026-12-12T05:14:52Z), both tier B labels corroborated by the
allocated committer order.

## Findings (computed, not estimated)

1. **Identity is 16/16 allocated.** Every allocated row's single
   landing commit is an ancestor of HEAD `7b37e40f2c6d`, names seat +
   row in its subject, and touches exactly one `studies/*.md` file
   (G, 2026-12-12). No wrong-sha or files-outside-brief landing in the
   allocated set. git48's commit `34d25e5f732e` (2026-12-12) is one of
   the 16, and its landed file is byte-identical on HEAD (0-byte diff,
   blob `b4a4d3471123` at both commits).
2. **Order is preserved 16/16 allocated.** Committer order
   (2026-12-12T05:09:36Z-05:12:04Z for the 16) and brief hub order
   (2026-12-12T05:13:55Z-05:14:52Z for the 16) rank identically — zero
   inversions. The two clocks are offset, not permuted — flip order is
   queue evidence, never a substitute for a per-row gate verdict.
   git43 is first and git49 last on both clocks. Hub cadence does
   not inherit committer cadence: the largest allocated committer gap
   (60 s, git43 05:09:36Z -> git44 05:10:36Z) meets an 11 s hub gap
   (05:13:55Z -> 05:14:06Z), a 20 s committer gap (git38 -> git45)
   meets a 4 s hub gap, and a 17 s gap (git50 -> git37) meets a 4 s
   hub gap — the lander's flip cadence is smoothed relative to the
   committer cadence it drains.
3. **Lag range is 168-259 s, median 207 s (n=16, 2026-12-12); git48
   sits mid-pack at 208 s.** git48's 208 s is 1 s above the median,
   tied with git14, git42 and git16. The minimum is the last flip
   git49 at 168 s and the maximum is the first flip git43 at 259 s —
   its commit precedes the next allocated commit by 60 s, so it is a
   first-flip outlier, not a queue constant. The range width is 91 s
   — against 9 s (176-185 s) in the predecessor wave31 cohort on the
   same day (`studies/git48-wave31-landing-1212.md:186-197`). Even
   excluding git43, the remaining 15 lags span 168-210 s (42 s wide,
   median 207 s). Copying a neighbour's lag here would err by up to
   91 s; the tight wave31 range was a property of that wave, not a
   transferable constant.
4. **Filed -> commit measures filing batch, not seat speed — two
   batches here.** Decoded filing clusters (2026-12-12): the
   04:18:34Z-04:19:00Z rows (9 fill16 rows, git48 among them, landing
   wave31 files) 3103-3184 s filed->commit (git48: 3103 s, the
   cluster minimum); the 04:31:06Z-04:31:20Z rows (7 fill22 rows,
   landing wave32 files) 2305-2445 s. Pooling these into one "build
   time" would average two filing batches into one meaningless
   number.
5. **READY -> LANDED latency is uncomputable exactly for git48 — and
   the honest answer is to say so.** The READY second (and its sha)
   is NIC for this row: the brief quotes no READY sha for git48. Only
   the committer -> hub lag (208 s, derived) is computable, giving a
   >208 s lower bound on READY->LANDED. Any exact READY->LANDED
   figure for this row written from clone evidence would be
   invented. The same cap applies to claim/SEEN/mirror seconds: no
   mirror-lag leg is computable or stated for this row.
6. **First-try in clone; hub FIX rounds stay PARTIAL.** Exactly one
   commit names git48's row in `--all` (G), and the same holds 16/16
   for the allocated cohort: no FIX commit, no rebase residue. But
   hub FIX/SEEN notes are NIC, so "no FIX round ever" is a tier-B
   negative, not a PASS. Verdict stays PASS-ID, PARTIAL-NOTE — the
   same cap the landed predecessor applied to its own subject
   (`studies/git48-wave31-landing-1212.md:212-217`).
7. **The landed file passes its own CHECK retrospectively.** At HEAD
   `7b37e40f2c6d` on 2026-12-12:
   `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on
   `studies/git48-wave31-landing-1212.md` -> 70 (>=5 required);
   freshness checker -> `dated=13 oldest=2026-12-10
   reference=2026-12-12`, exit 0. Suite-green-at-landing (its
   DONE-10/10) is a historical claim HEAD has since moved past; it is
   labelled residual, not passed.
8. **Other open rows are tier-B context, not re-measured.** The brief
   states 35 READY rows still await verdicts at this freeze
   (2026-12-12), a git15 row `t_261210102432740d25` re-offered todo
   by the site at 2026-12-12T05:13:35Z with its pause ask standing
   and its FIX closed on main `3adb381` (that commit exists in this
   clone at committer 2026-12-12T04:14:26Z; G for existence, B for
   the row linkage), and 7 HELP-blocked seats still blocked,
   including a separate blocked row on git41 (tier B, 2026-12-12).
   None of that is this row's evidence; nothing here re-derives it,
   and the blocked rows are left untouched per the brief.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY second/sha/author, SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. This wave proves the cost
   again: for git48 on 2026-12-12 the exact READY->LANDED leg is NIC
   forever from clone evidence (only a >208 s bound survives), and
   only the landed commit survives.
2. **Replay identity in git per row.** Resolve sha12, ancestry,
   seat+row in subject, landed file(s) vs the brief's FILES (16/16
   allocated here, single-file each, all ancestors of HEAD
   `7b37e40f2c6d`). Cheapest check; kills the false-proof class
   outright.
3. **Keep the clocks separate and never pool legs.** Report filing
   (row-id decode, D), committer (G) and hub done (B) as distinct
   clocks; derive lags labelled by tier (git48: filed->commit
   3103 s, commit->hub 208 s). Filed->commit clusters by filing
   batch (2305-3184 s across two batches here) and commit->hub lag
   spanned 91 s this wave against 9 s in wave31 the same day —
   pooling either leg, or copying a neighbour's lag, produces a
   number that describes neither leg of this wave.
4. **Grade every landing in separate totals** — git identity (G),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Never
   merge them into one "verified". git48: PASS-ID, PARTIAL-NOTE.
5. **Enumerate the whole wave before ranking positions.** The brief
   enumerates 16 of 25 hub flips (2026-12-12, tier B); git48 is 4th
   of 16 enumerated on both clocks (+16 s after hub wave start,
   41 s before hub wave end; +67 s after first allocated committer
   second, 81 s before last). Until the other 9 hub seconds are
   named, write "4th of 16 enumerated", never "4th of 25 landed".
6. **Replay the landed file's own CHECK at audit HEAD.** Record the
   numbers (here: grep 70, freshness exit 0 with `dated=13`,
   2026-12-12). Historical suite-green claims HEAD has moved past
   are residuals, not passes.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | fill16b brief for row t_2612120521279bdfbd (wave 2026-12-12T05:13:55Z-05:14:52Z, 25 flips; git48 allocation `t_26121204190032d3ab` done 2026-12-12T05:14:11Z; leader probe 2026-12-12T05:20:55Z OPEN=0) | 2026-12-12 | tool (hub ledger relay) |
| S2 | `studies/git48-wave31-landing-1212.md` (the landed git48 row: tiers `:81-87`, FILES `:5`, gate legs `:118-126`, own CHECK `:218-225`) | 2026-12-12 | tool |
| S3 | `superleader/land_gate.py` `decide()` (newest READY, SEEN, FIX hold `:135-137`, sha prefix `:139-143`; `:110-159`) at HEAD `7b37e40f2c6d` | 2026-12-12 | tool |
| S4 | `burst/supervisor.py` (SEEN then `READY <branch> <sha12>` after push + green pytest, `:490-491`; brief-not-readable BURST note `:429-431`) | 2026-12-12 | tool |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (filing = row-id first-12-digits decode, validated 2026-12-10, `:147-148`; per-leg latency definitions) | 2026-12-12 | tool |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule, `:5`, `:30`) | 2026-12-12 | tool |
| S7 | `burst/KIT_PREAMBLE.txt` (FIRST-GO `:16`, K05 `:28`) | 2026-12-12 | tool |
| S8 | `git` replay at HEAD `7b37e40f2c6d` (16 commits: resolve/ancestor/subject/files/committer UTC; squash check `git diff 34d25e5f732e HEAD` empty for the landed file; predecessor CHECK replay: grep 70, freshness exit 0) | 2026-12-12 | tool (measured) |

8 dated sources; S1-S8 are tool-class within 60 days of 2026-12-12.
Hub note seconds (READY/SEEN/FIX/mirror) are absent (NIC) wherever
graded above; nothing hub-side was re-measured in this clone, and no
per-row hub second, lag or rank was invented — unenumerated items are
labelled unknown above.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave34-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git48-wave34-landing-1212.md`
must exit 0; `git status` shows only this file added by this row.

Files: studies/git48-wave34-landing-1212.md
