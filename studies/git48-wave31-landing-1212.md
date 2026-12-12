# Wave-31 landing at 04:12:37Z: git48 wave28-audit row — what the clone can prove

Slug: `git48-wave31-landing-1212` · Date: 2026-12-12 · Seat: git48 · Row: t_2612120316440d40dc

FILES: studies/git48-wave31-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** The burst_lander landed 25 git rows on 2026-12-12 in one
  wave (hub done 2026-12-12T04:12:13Z-04:13:10Z, brief-stated), zeroing
  sixteen seats (leader probe 2026-12-12T04:18:25Z OPEN=0 each,
  brief-stated). git48's just-landed row `t_2612120316440d40dc` flipped
  done at 2026-12-12T04:12:37Z (brief-stated). This study audits that
  landing in the common form: the row's note chain (claim/SEEN/mirror
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, brief-404/mirror lag if any, >=5 dated
  sources, ranked conclusion (first = do first). Freeze times stated;
  no invented numbers. Nothing else changes.
- **BEST:** Extend, do not rebuild. The landed row itself,
  `studies/git48-wave28-landing-1212.md` (commit `430e4977917c`,
  2026-12-12), set the same-seat tiers, lag method and cohort replay;
  the coded gate `superleader/land_gate.py` `decide()` already
  defines note-order proof. This study replays only the fresh git
  evidence for the 16 fill16-allocated rows against their brief hub
  done seconds, plus a retrospective replay of the landed file's own
  CHECK.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec` (committer 2026-12-11T23:53:05-05:00 =
  2026-12-12T04:53:05Z). Board notes are hub-side, not in this clone,
  so hub done / SEEN / READY / FIX / mirror seconds are brief-stated
  (tier B) unless git verifies them. Git verifies identity: all 16
  allocated rows resolve to exactly one commit each in `--all`,
  ancestors of HEAD, subjects naming seat + row, one landed file each,
  committer UTC 2026-12-12T04:09:25Z-04:10:09Z (recomputed this run,
  16/16). `tools/test_study_door.py` is absent in this clone (checked
  2026-12-12), so this note lives in the file itself, per landed-study
  precedent (`studies/git48-wave28-landing-1212.md:34-36`).
- **PLAN:** (1) stand-down check for this slug; (2) replay identity in
  git for the allocated row and its 15 cohort neighbours (resolve,
  ancestor, subject, landed file, committer UTC); (3) join brief hub
  done seconds on a separate clock, derive lags and order, never
  assign a hub second to a git event; (4) tier READY/SEEN/FIX/mirror
  as NIC/B negatives (notes absent), so READY->LANDED latency is graded
  uncomputable rather than estimated; (5) verify squash equivalence
  of the landed sha in-clone; (6) replay the landed file's own CHECK
  retrospectively; (7) ranked conclusion, first = do first.
- **DONE-10/10:** file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave31-landing-1212.md`
  >= 5) passes; evidence table carries row ids + timestamps for the
  allocated row plus the 16-row cohort; `git status` shows only this
  file added by this row (the pre-existing harness `opencode.json`
  edit predates this row and is excluded from the commit); full suite
  green.

Stand-down (done-when 0): checked 2026-12-12 before writing — no file
at slug `git48-wave31-landing-1212` in `studies/` and no `*wave31*`
file in `studies/` at all, so no sibling row landed it first.

## Question

When git48's fill15 row `t_2612120316440d40dc` flips in the
2026-12-12T04:12:13Z-04:13:10Z wave, what may a clone-side audit
honestly claim was proven? Three questions decide it: (a) is the
landed commit on this main line the commit that carried the row
(seat + row in subject, landed file inside the brief's FILES, and
squash-equivalent to what the lander flipped)? (b) does the note
chain pass the coded land gate — newest READY decides, a SEEN before
it, no FIX after that READY (K05, `burst/KIT_PREAMBLE.txt:23`),
READY sha matching the branch head
(`superleader/land_gate.py:110-159`)? (c) what latency is actually
computable, given READY seconds are not in this clone?

Freeze times, stated once and used everywhere below: wave hub
2026-12-12T04:12:13Z-04:13:10Z (25 flips, 57 s, brief-stated, tier B);
leader probe 2026-12-12T04:18:25Z (OPEN=0 for the sixteen seats,
brief, tier B); git committer span of all 25 landing commits
2026-12-12T04:09:16Z-04:10:09Z (53 s, measured 2026-12-12, tier G),
of which the 16 allocated rows span 2026-12-12T04:09:25Z-04:10:09Z
(44 s, tier G); this replay at HEAD `f4ea304727ec` on 2026-12-12.

Provenance tiers, defined once: **G** = git/in-clone measured this run;
**B** = brief/hub-supplied, not re-measurable in this clone;
**D** = derived here from G+B (lags, order, positions); **NIC** = not
in clone. **PASS-ID, PARTIAL-NOTE** = identity replayed in git while
READY/SEEN/FIX remain tier-B/NIC negatives; a tier-B "none found" is
never upgraded to PASS (same definitions as
`studies/git48-wave28-landing-1212.md:79-85`).

Author/subject split, stated to avoid the trap: the wave31 subject
row `t_2612120316440d40dc` is the fill15 row that *authored*
`studies/git48-wave28-landing-1212.md`. That file's own subject was
the earlier row `t_2612120224504bbed9` — already audited, not
re-audited here (`studies/git48-wave28-landing-1212.md:87-91`).

## Evidence table 1 — the allocated row's chain (git48)

| Link | Value | Tier / source |
|---|---|---|
| Row id | `t_2612120316440d40dc` ([fill15] wave28 landing study) | B brief allocation; G in landed subject |
| Filed (row-id decode) | 2026-12-12T03:16:44Z (first 12 digits YYMMDDHHMMSS UTC, decode validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-148`) | D |
| Claim / SEEN / mirror | no hub note text in this clone; per-note second not stated; no brief-404/mirror lag stated for this row in the brief or the clone | NIC |
| READY (at/by/sha) | second, author and branch sha not in clone and not quoted in the brief for this row (form: `READY <branch> <sha>`, posted after push + green pytest at `burst/supervisor.py:490-491`) | NIC |
| Landed commit | `430e4977917c3c2493d9721cf1f8a40dac638925` (`430e4977917c`) | G `git show`, 2026-12-12 |
| Committer UTC | 2026-12-12T04:09:37Z (authored `2026-12-11T23:09:37-05:00`) | G |
| Subject | `SL-GOAL study git48-wave28-landing-1212 [fill15] (burst agent git48, row t_2612120316440d40dc)` | G |
| Ancestor of HEAD `f4ea304727ec` | yes (`git merge-base --is-ancestor`); exactly 1 commit in `--all` names this row | G |
| Landed file (only file) | `studies/git48-wave28-landing-1212.md`, 267 insertions — exactly its own FILES line (`studies/git48-wave28-landing-1212.md:5`) | G |
| Squash equivalence (in-clone) | `git diff 430e4977917c HEAD -- studies/git48-wave28-landing-1212.md` is empty (0 bytes): the content on this main line is byte-identical to the landed commit's tree for that file. No branch-side sha for this row is quoted in the brief, so equivalence to a lander-quoted branch sha is unprovable here — and unneeded: pairing rests on the row id in the subject | G |
| Hub LANDED (done) | 2026-12-12T04:12:37Z | B brief allocation |
| Filed -> commit | 3173 s (03:16:44Z -> 04:09:37Z, 52m53s) | D |
| Commit -> hub lag | 180 s (04:09:37Z -> 04:12:37Z) | D |
| Filed -> hub done | 3353 s (55m53s) | D |
| READY -> LANDED latency | **not computable** — the READY second is NIC; no estimate is substituted | NIC |
| FIX rounds | no FIX commit naming this row in `--all` besides the landing commit (1 commit total): first-try in clone. Hub-side FIX notes absent, so a pre-READY FIX round on the hub cannot be excluded | G for clone, B/NIC for notes |
| Wave position | committer: 12th of 25 landing commits, +21 s after the first committer second (2026-12-12T04:09:16Z), 32 s before the last (2026-12-12T04:10:09Z). Hub: 4th of the 16 enumerated done seconds, +24 s after wave start, 33 s before wave end. Rank among all 25 hub flips unknown — the other 9 flips are not allocated in this brief | D from B, G for committer |
| Verdict | **PASS-ID, PARTIAL-NOTE** | G identity, B/NIC notes |

The coded gate is the standard a lander verdict must satisfy, not
proof the external lander ran it: `decide()` lands only when the
newest READY had a SEEN between the previous READY and it (or an
earlier same-sha READY had one and no FIX intervened), no FIX came
after the newest READY (`superleader/land_gate.py:134-137`), and the
READY sha prefix-matches the branch head (`:139-143`, SEEN `:145-159`).
For this row all three note legs are NIC in this clone; the flip is
observed only as the brief's tier-B done second
2026-12-12T04:12:37Z. Its internal gate verdict does not live here.

## Evidence table 2 — the 16 allocated rows (cohort replay)

Replayed 2026-12-12 at HEAD `f4ea304727ec`: every allocated row has
exactly one commit in `--all` naming it, an ancestor of HEAD, subject
naming seat + row, one landed file (G). Hub done seconds are brief
tier B; lag and order are derived (D). Sorted by hub done second —
which on 2026-12-12 is also the committer order for these 16 (finding
2). The full 25-commit committer cohort (2026-12-12T04:09:16Z-
04:10:09Z) replays 25/25 ancestors of HEAD, 24 single-file commits plus
git11's two-file PLAN commit (G, this run); the 9 non-allocated flips
are not named with hub seconds in this brief.

| # | Seat | Row id | Evidence sha12 | Commit UTC (G) | Hub done (B) | Lag s (D) | Landed file (G) |
|---|---|---|---|---|---|---|---|
| 1 | git14 | t_26121203234852174b | c791499fb637 | 2026-12-12T04:09:25Z | 2026-12-12T04:12:21Z | 176 | studies/git14-wave28-lastflip-1212.md |
| 2 | git20 | t_2612120316324ccca0 | e846c8247b60 | 2026-12-12T04:09:32Z | 2026-12-12T04:12:30Z | 178 | studies/git20-wave28-landing-1212.md |
| 3 | git34 | t_261212034102fb292a | 15d78e21bc66 | 2026-12-12T04:09:34Z | 2026-12-12T04:12:33Z | 179 | studies/git34-wave29-landing-1212.md |
| 4 | **git48** | **t_2612120316440d40dc** | **430e4977917c** | **2026-12-12T04:09:37Z** | **2026-12-12T04:12:37Z** | **180** | **studies/git48-wave28-landing-1212.md** |
| 5 | git33 | t_2612120341005446b2 | 72e3292738f0 | 2026-12-12T04:09:39Z | 2026-12-12T04:12:39Z | 180 | studies/git33-wave29-landing-1212.md |
| 6 | git37 | t_26121203410792791c | 86de7de745dd | 2026-12-12T04:09:41Z | 2026-12-12T04:12:42Z | 181 | studies/git37-wave29-landing-1212.md |
| 7 | git47 | t_26121203164200e071 | ff037d60a4f9 | 2026-12-12T04:09:44Z | 2026-12-12T04:12:49Z | 185 | studies/git47-wave28-landing-1212.md |
| 8 | git17 | t_26121203162774fb28 | 00167a07e33a | 2026-12-12T04:09:46Z | 2026-12-12T04:12:51Z | 185 | studies/git17-wave28-landing-1212.md |
| 9 | git16 | t_261212031626348346 | 194600737ae4 | 2026-12-12T04:09:57Z | 2026-12-12T04:12:54Z | 177 | studies/git16-wave28-landing-1212.md |
| 10 | git21 | t_26121203404310a391 | 78ee31141c00 | 2026-12-12T04:09:59Z | 2026-12-12T04:12:56Z | 177 | studies/git21-wave29-landing-1212.md |
| 11 | git41 | t_261212031634ee3ff2 | 214a91acf272 | 2026-12-12T04:10:01Z | 2026-12-12T04:12:58Z | 177 | studies/git41-wave28-landing-1212.md |
| 12 | git19 | t_26121203163107c298 | fc4cd6ff7f6b | 2026-12-12T04:10:03Z | 2026-12-12T04:13:01Z | 178 | studies/git19-wave28-landing-1212.md |
| 13 | git42 | t_261212031635f6e19f | e706201a062f | 2026-12-12T04:10:04Z | 2026-12-12T04:13:03Z | 179 | studies/git42-wave28-landing-1212.md |
| 14 | git24 | t_261212034048465dde | 0d00abf41c50 | 2026-12-12T04:10:06Z | 2026-12-12T04:13:05Z | 179 | studies/git24-wave29-landing-1212.md |
| 15 | git36 | t_2612120341050eb580 | b7871b562f69 | 2026-12-12T04:10:08Z | 2026-12-12T04:13:08Z | 180 | studies/git36-wave29-landing-1212.md |
| 16 | git18 | t_2612120316298fdd4e | ff871c1fc235 | 2026-12-12T04:10:09Z | 2026-12-12T04:13:10Z | 181 | studies/git18-wave28-landing-1212.md |

Note on rows 10-11: git21's and git41's landed files here are their
fill24b/fill15 study rows. The brief's 7 HELP-blocked seats (git21 and
git41 named) are separate blocked rows on those seats — the two must
not be conflated with the rows above (tier B, 2026-12-12). No blocked
sibling row is stated for git48 in this brief, and none is claimed
here. The git7 mirror-recovery commit inside the 25-commit cohort
(`86552c1263bb`, 2026-12-12T04:09:42Z, committer position 15 of 25, G)
is likewise a different seat's row, not mirror-lag evidence for git48.

## Findings (computed, not estimated)

1. **Identity is 16/16 allocated, 25/25 on the committer cohort.**
   Every allocated row's single landing commit is an ancestor of HEAD
   `f4ea304727ec`, names seat + row in its subject, and touches exactly
   one `studies/*.md` file. All 25 commits in the committer window
   2026-12-12T04:09:16Z-04:10:09Z are ancestors of HEAD (25/25, G);
   24/25 touch one file, git11's PLAN commit touches two (its two
   E/F docs). No wrong-sha or files-outside-brief landing in the
   allocated set. git48's commit `430e4977917c` (2026-12-12) is one of
   the 16, and its landed file is byte-identical on HEAD (0-byte diff).
2. **Order is preserved 16/16 allocated.** Committer order
   (2026-12-12T04:09:25Z-04:10:09Z for the 16) and brief hub order
   (2026-12-12T04:12:21Z-04:13:10Z for the 16) rank identically — zero
   inversions. The two clocks are offset, not permuted — flip order is
   queue evidence, never a substitute for a per-row gate verdict.
   git18 is last on both clocks (brief: last flip of the wave,
   2026-12-12T04:13:10Z; also the latest allocated committer second).
3. **Lag range is 176-185 s, median 179 s (n=16, 2026-12-12); git48
   sits mid-pack at 180 s.** git48's 180 s (tied with git33 and git36)
   is 1 s above the median; the minimum is the first enumerated flip
   git14 at 176 s and the maximum is 185 s (git47, git17). The range
   width is 9 s — against 33 s (201-234 s) in the predecessor wave28
   cohort on the same day (`studies/git48-wave28-landing-1212.md:170-178`).
   Copying a neighbour's lag here would err by at most 9 s; that is a
   property of this wave's tight cadence, not a licence to copy lags
   anywhere else. The largest committer gap in the 25-commit cohort
   (11 s, git17 04:09:46Z -> git16 04:09:57Z) meets a 3 s hub gap
   there (04:12:51Z -> 04:12:54Z), and the two lags differ by 8 s
   (185 vs 177) — hub cadence does not inherit committer cadence.
4. **Filed -> commit measures filing batch, not seat speed — three
   batches here.** Decoded filing clusters (2026-12-12): 03:16 rows
   (9 fill15 rows, git48 among them) 3173-3220 s (git48: 3173 s, the
   cluster minimum); 03:40-03:41 rows (6 fill24b rows) 1712-1758 s;
   git14's single 03:23:48Z row (fill2) 2737 s. Pooling these into one
   "build time" would average three filing batches into one
   meaningless number.
5. **READY -> LANDED latency is uncomputable for git48 — and the
   honest answer is to say so.** The READY second (and its sha) is
   NIC for this row: the brief quotes no READY sha for git48. Only
   the committer -> hub lag (180 s, derived) is computable. Any
   READY->LANDED figure for this row written from clone evidence
   would be invented. The same cap applies to claim/SEEN/mirror
   seconds: no mirror-lag leg is computable or stated for this row.
6. **First-try in clone; hub FIX rounds stay PARTIAL.** Exactly one
   commit names git48's row in `--all` (G): no FIX commit, no rebase
   residue. But hub FIX/SEEN notes are NIC, so "no FIX round ever"
   is a tier-B negative, not a PASS. Verdict stays PASS-ID,
   PARTIAL-NOTE — the same cap the landed predecessor applied to its
   own subject (`studies/git48-wave28-landing-1212.md:190-195`).
7. **The landed file passes its own CHECK retrospectively.** At HEAD
   `f4ea304727ec` on 2026-12-12:
   `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on
   `studies/git48-wave28-landing-1212.md` -> 61 (>=5 required);
   freshness checker -> `dated=13 oldest=2026-12-10
   reference=2026-12-12`, exit 0. Suite-green-at-landing (its
   DONE-10/10) is a historical claim HEAD has since moved past; it is
   labelled residual, not passed.
8. **Other open rows are tier-B context, not re-measured.** The brief
   states 36 READY rows still await verdicts, a git15 WORKFLOW-PATCH
   proof landed 2026-12-12T04:01:19Z with its FIX row done on fleet
   main `3adb381` (that commit exists in this clone's log at committer
   2026-12-12T04:14:26Z, after this cohort's window; G for existence,
   B for the row linkage), and 7 HELP-blocked seats still blocked
   (tier B, 2026-12-12). None of that is this row's evidence; nothing
   here re-derives it, and the blocked rows are left untouched per
   the brief.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY second/sha/author, SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. This wave proves the cost
   again: for git48 on 2026-12-12 the READY->LANDED leg is NIC
   forever from clone evidence, and only the landed commit survives.
2. **Replay identity in git per row.** Resolve sha12, ancestry,
   seat+row in subject, landed file(s) vs the brief's FILES (16/16
   allocated here, single-file each; 25/25 cohort ancestors). Cheapest
   check; kills the false-proof class outright.
3. **Keep the clocks separate and never pool legs.** Report filing
   (row-id decode, D), committer (G) and hub done (B) as distinct
   clocks; derive lags labelled by tier (git48: filed->commit
   3173 s, commit->hub 180 s). Filed->commit clusters by filing
   batch (1712-3220 s across three batches here) — pooling it with
   commit->hub produces a number that describes neither leg. Even
   this wave's tight 9 s lag range is a measured property of one
   wave, not a transferable constant.
4. **Grade every landing in separate totals** — git identity (G),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Never
   merge them into one "verified". git48: PASS-ID, PARTIAL-NOTE.
5. **Enumerate the whole wave before ranking positions.** The brief
   enumerates 16 of 25 hub flips (2026-12-12, tier B); git48 is 4th of
   16 enumerated hub seconds (+24 s after wave start, 33 s before wave
   end) and separately 12th of 25 committer seconds (G). Until the
   other 9 hub seconds are named, write "4th of 16 enumerated (hub)",
   never "4th of 25 landed".
6. **Replay the landed file's own CHECK at audit HEAD.** Record the
   numbers (here: grep 61, freshness exit 0 with `dated=13`,
   2026-12-12). Historical suite-green claims HEAD has moved past
   are residuals, not passes.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | fill16 brief for row t_26121204190032d3ab (wave 2026-12-12T04:12:13Z-04:13:10Z, 25 flips; git48 allocation `t_2612120316440d40dc` done 2026-12-12T04:12:37Z; leader probe 2026-12-12T04:18:25Z OPEN=0) | 2026-12-12 | tool (hub ledger relay) |
| S2 | `studies/git48-wave28-landing-1212.md` (the landed git48 row: tiers `:79-85`, FILES `:5`, gate legs `:116-124`, own CHECK `:261-265`) | 2026-12-12 | tool |
| S3 | `superleader/land_gate.py` `decide()` (newest READY, SEEN, FIX hold `:134-137`, sha prefix `:139-143`; `:110-159`) at HEAD `f4ea304727ec` | 2026-12-12 | tool |
| S4 | `burst/supervisor.py` (SEEN then `READY <branch> <sha12>` after push + green pytest, `:490-491`) | 2026-12-12 | tool |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (filing = row-id first-12-digits decode, validated 2026-12-10, `:147-148`; per-leg latency definitions) | 2026-12-12 | tool |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule) | 2026-12-12 | tool |
| S7 | `burst/KIT_PREAMBLE.txt` (FIRST-GO `:12`, K05 `:23`) | 2026-12-12 | tool |
| S8 | `git` replay at HEAD `f4ea304727ec` (25 commits: resolve/ancestor/subject/files/committer UTC; squash check `git diff 430e4977917c HEAD` empty for the landed file; predecessor CHECK replay: grep 61, freshness exit 0) | 2026-12-12 | tool (measured) |

8 dated sources; S1-S8 are tool-class within 60 days of 2026-12-12.
Hub note seconds (READY/SEEN/FIX/mirror) are absent (NIC) wherever
graded above; nothing hub-side was re-measured in this clone, and no
per-row hub second, lag or rank was invented — unenumerated items are
labelled unknown above.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave31-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git48-wave31-landing-1212.md`
must exit 0; `git status` shows only this file added by this row.

Files: studies/git48-wave31-landing-1212.md
