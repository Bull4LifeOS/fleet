# Wave-25 landing at 02:13:07Z: git48 drain20-audit row — what the clone can prove

Slug: `git48-wave25-landing-1212` · Date: 2026-12-12 · Seat: git48 · Row: t_261212013335926c3e

FILES: studies/git48-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** The burst_lander landed 25 git rows on 2026-12-12 in one
  minute (wave 2026-12-12T02:12:49Z-02:13:47Z, brief-stated), zeroing
  git48's seat. git48's just-landed row `t_261212013335926c3e` flipped
  done at 2026-12-12T02:13:07Z (brief-stated). This study audits that
  landing in the common form: the row's note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, >=5 dated sources, ranked conclusion
  (first = do first). Freeze times stated; no invented numbers.
  Nothing else changes.
- **BEST:** Extend, do not rebuild. The landed row itself,
  `studies/git48-drain20audit-landing-1212.md` (commit `d9d1d007d869`,
  2026-12-12), already set the PASS-ID / PARTIAL-NOTE tiers and the
  lag method; the coded gate `superleader/land_gate.py` `decide()`
  already defines note-order proof. This study adds only a fresh git
  replay of the 24 allocated fill24 rows against their brief done
  seconds, plus a retrospective replay of the landed file's own CHECK.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b` (committer 2026-12-11T21:53:28-05:00 =
  2026-12-12T02:53:28Z). Board notes are hub-side, not in this clone,
  so hub done / SEEN / READY / FIX seconds are brief-stated (tier B)
  unless git verifies them. Git verifies identity: all 24 allocated
  rows resolve to exactly one commit each in `--all`, ancestors of
  HEAD, subjects naming seat + row, one landed file each, committer
  UTC 2026-12-12T02:09:18Z-02:10:27Z (recomputed this run, 24/24).
  `tools/test_study_door.py` is absent in this clone (checked
  2026-12-12), so this note lives in the file itself, per landed-study
  precedent (`studies/git48-drain20audit-landing-1212.md:33-35`).
- **PLAN:** (1) stand-down check for this slug; (2) replay identity in
  git for the allocated row and its 23 cohort neighbours (resolve,
  ancestor, subject, landed file, committer UTC); (3) join brief hub
  done seconds on a separate clock, derive lags and order, never
  assign a hub second to a git event; (4) tier READY/SEEN/FIX as
  NIC/B negatives (notes absent), so READY->LANDED latency is graded
  uncomputable rather than estimated; (5) verify squash equivalence
  of the landed sha in-clone; (6) replay the landed file's own CHECK
  retrospectively; (7) ranked conclusion, first = do first.
- **DONE-10/10:** file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave25-landing-1212.md`
  >= 5) passes; evidence table carries row ids + timestamps for the
  allocated row plus the 24-row cohort; `git status` shows only this
  file added by this row (the pre-existing harness `opencode.json`
  edit predates this row and is excluded from the commit); full suite
  green.

Stand-down (done-when 0): checked 2026-12-12 before writing — no file
at slug `git48-wave25-landing-1212` in `studies/` and no hit in
`git log --all` (brief CHECK red first: grep exit 2), so no sibling
row landed it first.

## Question

When git48's fill17 row `t_261212013335926c3e` flips in the
2026-12-12T02:12:49Z-02:13:47Z wave, what may a clone-side audit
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
2026-12-12T02:12:49Z-02:13:47Z (25 flips, 58 s, brief-stated, tier B);
leader probe 2026-12-12T02:24:04Z (OPEN=0 for the 24 seats, brief,
tier B); git committer span of the 24 allocated rows
2026-12-12T02:09:18Z-02:10:27Z (69 s, measured 2026-12-12, tier G);
this replay at HEAD `a6c08562fa2b` on 2026-12-12.

Provenance tiers, defined once: **G** = git/in-clone measured this run;
**B** = brief/hub-supplied, not re-measurable in this clone;
**D** = derived here from G+B (lags, order, positions); **NIC** = not
in clone. **PASS-ID, PARTIAL-NOTE** = identity replayed in git while
READY/SEEN/FIX remain tier-B/NIC negatives; a tier-B "none found" is
never upgraded to PASS (same definitions as
`studies/git48-drain20audit-landing-1212.md:73-78`).

## Evidence table 1 — the allocated row's chain (git48)

| Link | Value | Tier / source |
|---|---|---|
| Row id | `t_261212013335926c3e` ([fill17] drain20-audit landing study) | B brief allocation; G in landed subject |
| Filed (row-id decode) | 2026-12-12T01:33:35Z (first 12 digits YYMMDDHHMMSS UTC, decode validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-149`) | D |
| Claim / SEEN | no hub note text in this clone; per-note second not stated | NIC |
| READY (at/by/sha) | second, author and branch sha not in clone and not quoted in the brief for this row (form: `READY <branch> <sha>`, `superleader/land_gate.py:110-119`) | NIC |
| Landed commit | `d9d1d007d86956e7b85395dcc3749ca5afe4c9fe` (`d9d1d007d869`) | G `git show`, 2026-12-12 |
| Committer UTC | 2026-12-12T02:09:35Z (authored `2026-12-11T21:09:35-05:00`) | G |
| Subject | `SL-GOAL study git48-drain20audit-landing-1212 [fill17] (burst agent git48, row t_261212013335926c3e)` | G |
| Ancestor of HEAD `a6c08562fa2b` | yes (`git merge-base --is-ancestor`); exactly 1 commit in `--all` names this row | G |
| Landed file (only file) | `studies/git48-drain20audit-landing-1212.md`, 241 insertions — exactly its own FILES line (`studies/git48-drain20audit-landing-1212.md:5`) | G |
| Squash equivalence (in-clone) | `git diff d9d1d007d869 HEAD -- studies/git48-drain20audit-landing-1212.md` is empty: the content on this main line is byte-identical to the landed commit's tree for that file. No branch-side sha for this row is quoted in the brief, so equivalence to a lander-quoted branch sha is unprovable here — and unneeded: pairing rests on the row id in the subject | G |
| Hub LANDED (done) | 2026-12-12T02:13:07Z | B brief allocation |
| Filed -> commit | 2160 s (01:33:35Z -> 02:09:35Z, exactly 36m00s) | D |
| Commit -> hub lag | 212 s (02:09:35Z -> 02:13:07Z) | D |
| Filed -> hub done | 2372 s (39m32s) | D |
| READY -> LANDED latency | **not computable** — the READY second is NIC; no estimate is substituted | NIC |
| FIX rounds | no FIX commit naming this row in `--all` besides the landing commit (1 commit total): first-try in clone. Hub-side FIX notes absent, so a pre-READY FIX round on the hub cannot be excluded | G for clone, B/NIC for notes |
| Wave position | 8th of the 24 enumerated done seconds; +18 s after wave start, 40 s before wave end. Rank among all 25 flips unknown — the 25th flip is not allocated in this brief | D from B |
| Verdict | **PASS-ID, PARTIAL-NOTE** | G identity, B/NIC notes |

The coded gate is the standard a lander verdict must satisfy, not
proof the external lander ran it: `decide()` lands only when the
newest READY had a SEEN between the previous READY and it (or an
earlier same-sha READY had one and no FIX intervened), no FIX came
after the newest READY (`superleader/land_gate.py:134-137`), and the
READY sha prefix-matches the branch head (`:139-143`, SEEN `:145-159`).
For this row all three note legs are NIC in this clone; the flip is
observed only as the brief's tier-B done second
2026-12-12T02:13:07Z. Its internal gate verdict does not live here.

## Evidence table 2 — the 24 allocated rows (cohort replay)

Replayed 2026-12-12 at HEAD `a6c08562fa2b`: every row has exactly one
commit in `--all` naming it, an ancestor of HEAD, subject naming seat
+ row, one landed file (G). Hub done seconds are brief tier B; lag
and order are derived (D). Sorted by hub done second.

| # | Seat | Row id | Evidence sha12 | Commit UTC (G) | Hub done (B) | Lag s (D) | Landed file (G) |
|---|---|---|---|---|---|---|---|
| 1 | git42 | t_261212013327a15f12 | fc96b6a1cf25 | 2026-12-12T02:09:18Z | 2026-12-12T02:12:49Z | 211 | studies/git42-wave18proof-landing-1212.md |
| 2 | git14 | t_2612120048395b90af | 22575e3c6fb1 | 2026-12-12T02:09:21Z | 2026-12-12T02:12:51Z | 210 | studies/own-wave18-update-1210.md |
| 3 | git47 | t_2612120133339631fc | 8aa3610236b6 | 2026-12-12T02:09:26Z | 2026-12-12T02:12:55Z | 209 | studies/git47-fill12wave18-landing-1212.md |
| 4 | git37 | t_261212013323ec7403 | 2c669cccb9c8 | 2026-12-12T02:09:28Z | 2026-12-12T02:12:58Z | 210 | studies/git37-wave25-landing-1212.md |
| 5 | git35 | t_261212013322d4c9b7 | f3dae454da97 | 2026-12-12T02:09:30Z | 2026-12-12T02:13:00Z | 210 | studies/git35-drainfill-landing-1212.md |
| 6 | git41 | t_26121200484947d669 | e6120e826a01 | 2026-12-12T02:09:31Z | 2026-12-12T02:13:02Z | 211 | studies/own-help-blocked-update-1210.md |
| 7 | git11 | t_26121201281266665c | b7d848f963f5 | 2026-12-12T02:09:33Z | 2026-12-12T02:13:04Z | 211 | studies/wave-landing-0126-audit-1212.md |
| 8 | **git48** | **t_261212013335926c3e** | **d9d1d007d869** | **2026-12-12T02:09:35Z** | **2026-12-12T02:13:07Z** | **212** | **studies/git48-drain20audit-landing-1212.md** |
| 9 | git16 | t_261212013311fb12f9 | 2b656b1f557e | 2026-12-12T02:09:38Z | 2026-12-12T02:13:10Z | 212 | studies/git16-fill7-landing-1212.md |
| 10 | git33 | t_261212012819097bfa | 756923c60c3e | 2026-12-12T02:09:40Z | 2026-12-12T02:13:12Z | 212 | studies/own-landed-0126-timeline-1212.md |
| 11 | git44 | t_2612120133301df703 | c4e817eaac48 | 2026-12-12T02:09:42Z | 2026-12-12T02:13:14Z | 212 | studies/git44-fill12cohort-landing-1212.md |
| 12 | git18 | t_2612120128158eb316 | b067e24b512f | 2026-12-12T02:09:59Z | 2026-12-12T02:13:17Z | 198 | studies/lander-flip-order-0126-1212.md |
| 13 | git45 | t_2612120128241e591c | 9be0535ec56a | 2026-12-12T02:10:02Z | 2026-12-12T02:13:20Z | 198 | studies/overlap-second-landing-1212.md |
| 14 | git17 | t_26121201281402fb03 | a8935644e53a | 2026-12-12T02:10:04Z | 2026-12-12T02:13:22Z | 198 | studies/ready-verdict-latency-1212.md |
| 15 | git43 | t_261212013328f73331 | 23f986fb4e50 | 2026-12-12T02:10:06Z | 2026-12-12T02:13:24Z | 198 | studies/git43-refix-landing-1212.md |
| 16 | git36 | t_261212012820a548f9 | eaa42a5802a5 | 2026-12-12T02:10:09Z | 2026-12-12T02:13:26Z | 197 | studies/second-journey-landed-1212.md |
| 17 | git46 | t_26121201333145ff32 | 8722803c43eb | 2026-12-12T02:10:11Z | 2026-12-12T02:13:29Z | 198 | studies/git46-lastwave-landing-1212.md |
| 18 | git49 | t_261212015040e99078 | 9b686e2a19b7 | 2026-12-12T02:10:13Z | 2026-12-12T02:13:31Z | 198 | studies/git49-throughput-landing-1212.md |
| 19 | git20 | t_2612120133133ac6ba | 9bea0b464db5 | 2026-12-12T02:10:15Z | 2026-12-12T02:13:33Z | 198 | studies/git20-postmirror-landing-1212.md |
| 20 | git50 | t_261212015041802af6 | 309d0ba673cb | 2026-12-12T02:10:18Z | 2026-12-12T02:13:35Z | 197 | studies/git50-mirrorchain-landing-1212.md |
| 21 | git7 | t_2612120150154bce6c | fbebe4d7db88 | 2026-12-12T02:10:20Z | 2026-12-12T02:13:38Z | 198 | studies/git7-feeder-landing-1212.md |
| 22 | git34 | t_2612120133200ac05e | 44d01fa0a3cb | 2026-12-12T02:10:22Z | 2026-12-12T02:13:40Z | 198 | studies/git34-drain20-landing-1212.md |
| 23 | git38 | t_26121201503814bc16 | 7fcf00f04ae2 | 2026-12-12T02:10:24Z | 2026-12-12T02:13:42Z | 198 | studies/git38-claimland-landing-1212.md |
| 24 | git32 | t_26121201331887afee | 02e686ebcb7e | 2026-12-12T02:10:27Z | 2026-12-12T02:13:47Z | 200 | studies/git32-drain18-landing-1212.md |

## Findings (computed, not estimated)

1. **Identity is 24/24.** Every allocated row's single landing commit
   is an ancestor of HEAD `a6c08562fa2b`, names seat + row in its
   subject, and touches exactly one `studies/*.md` file. No
   wrong-sha or files-outside-brief landing in the allocated set.
   git48's commit `d9d1d007d869` (2026-12-12) is one of the 24.
2. **Order is preserved 24/24.** Committer order
   (2026-12-12T02:09:18Z-02:10:27Z) and brief hub order
   (2026-12-12T02:12:49Z-02:13:47Z) rank identically. The two clocks
   are offset, not permuted — flip order is queue evidence, never a
   substitute for a per-row gate verdict.
3. **Lag is bimodal, and git48 sits at the top step.** Committer ->
   hub lags: 209-212 s for the first 11 rows, 197-200 s for the last
   13 (n=24, 2026-12-12); overall min 197 s, median 199 s, max 212 s.
   git48's 212 s is the cohort max (tied: git16, git33, git44). The
   step comes from one 17 s committer gap (git44 02:09:42Z ->
   git18 02:09:59Z) against a 3 s hub gap — hub cadence does not
   inherit committer cadence. A lag copied from a neighbour across
   the step would err by up to 15 s here.
4. **Filed -> commit measures filing batch, not seat speed.** Decoded
   filing clusters (2026-12-12): 00:48 rows (git14, git41 — the two
   round-2 FIX recoveries) 4842 s each; 01:28 rows 2481-2510 s;
   01:33 rows 2151-2229 s (git48: 2160 s, exactly 36m00s); 01:50 rows
   1173-1205 s. Pooling these into one "build time" would average a
   FIX round-trip and a fresh filing into one meaningless number.
5. **READY -> LANDED latency is uncomputable for git48 — and the
   honest answer is to say so.** The READY second (and its sha) is
   NIC for this row: the brief quotes no READY sha for git48 (unlike
   the round-2 rows git14 `fe332e260daa` at 2026-12-12T02:00:02Z and
   git41 `cda2b5406d22` at 2026-12-12T02:01:27Z, tier B). Only the
   committer -> hub lag (212 s, derived) is computable. Any
   READY->LANDED figure for this row written from clone evidence
   would be invented.
6. **First-try in clone; hub FIX rounds stay PARTIAL.** Exactly one
   commit names git48's row in `--all` (G): no FIX commit, no rebase
   residue. But hub FIX/SEEN notes are NIC, so "no FIX round ever"
   is a tier-B negative, not a PASS. Verdict stays PASS-ID,
   PARTIAL-NOTE — the same cap the landed predecessor applied
   (`studies/git48-drain20audit-landing-1212.md:96,165-173`).
7. **The landed file passes its own CHECK retrospectively.** At HEAD
   `a6c08562fa2b` on 2026-12-12:
   `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on
   `studies/git48-drain20audit-landing-1212.md` -> 50 (>=5 required);
   freshness checker -> `dated=12 oldest=2026-12-11
   reference=2026-12-12`, exit 0. Suite-green-at-landing (its
   DONE-10/10) is a historical claim HEAD has since moved past; it is
   labelled residual, not passed.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY second/sha/author, SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. This wave proves the cost
   again: for git48 on 2026-12-12 the READY->LANDED leg is NIC
   forever from clone evidence, and only the landed commit survives.
2. **Replay identity in git per row.** Resolve sha12, ancestry,
   seat+row in subject, landed file(s) vs the brief's FILES (24/24
   here, single-file each). Cheapest check; kills the false-proof
   class outright.
3. **Keep the clocks separate and never pool legs.** Report filing
   (row-id decode, D), committer (G) and hub done (B) as distinct
   clocks; derive lags labelled by tier (git48: filed->commit
   2160 s, commit->hub 212 s). Filed->commit clusters by filing
   batch (1173-4842 s here) — pooling it with commit->hub produces a
   number that describes neither leg.
4. **Grade every landing in separate totals** — git identity (G),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Never
   merge them into one "verified". git48: PASS-ID, PARTIAL-NOTE.
5. **Enumerate the whole wave before ranking positions.** The brief
   enumerates 24 of 25 flips (2026-12-12, tier B); git48 is 8th of
   24 enumerated, +18 s after wave start. Until the 25th flip is
   named, write "8 of 24 enumerated", never "8th of 25".
6. **Replay the landed file's own CHECK at audit HEAD.** Record the
   numbers (here: grep 50, freshness exit 0 with `dated=12`,
   2026-12-12). Historical suite-green claims HEAD has moved past
   are residuals, not passes.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | fill24 brief for row t_2612120224504bbed9 (wave 2026-12-12T02:12:49Z-02:13:47Z, 25 flips; git48 allocation `t_261212013335926c3e` done 2026-12-12T02:13:07Z; leader probe 2026-12-12T02:24:04Z OPEN=0; git14/git41 round-2 READY shas `fe332e260daa`/`cda2b5406d22`) | 2026-12-12 | tool (hub ledger relay) |
| S2 | `studies/git48-drain20audit-landing-1212.md` (the landed git48 row: tiers, lag method, own CHECK at `:43-47,235-239`) | 2026-12-12 | tool |
| S3 | `superleader/land_gate.py` `decide()` (newest READY, SEEN, FIX hold `:134-137`, sha prefix `:139-143`; `:110-159`) at HEAD `a6c08562fa2b` | 2026-12-12 | tool |
| S4 | `studies/git37-wave25-landing-1212.md` (sibling cohort analogue: per-leg grading, enumerated-position rule, `:74-93,159-182`) | 2026-12-12 | tool |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (filing = row-id first-12-digits decode, validated 2026-12-10, `:147-149`; per-leg latency definitions) | 2026-12-11 | tool |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule `:5-6`) | 2026-12-12 | tool |
| S7 | `burst/KIT_PREAMBLE.txt` (FIRST-GO `:12`, K05 `:23`) | 2026-12-12 | tool |
| S8 | `git` replay at HEAD `a6c08562fa2b` (24 commits: resolve/ancestor/subject/files/committer UTC; squash check `git diff d9d1d007d869 HEAD` empty for the landed file; predecessor CHECK replay: grep 50, freshness exit 0) | 2026-12-12 | tool (measured) |

8 dated sources; S1-S8 are tool-class within 60 days of 2026-12-12.
Hub note seconds (READY/SEEN/FIX) are absent (NIC) wherever graded
above; nothing hub-side was re-measured in this clone, and no per-row
hub second, lag or rank was invented — unenumerated items are
labelled unknown above.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave25-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git48-wave25-landing-1212.md`
must exit 0; `git status` shows only this file added by this row.

Files: studies/git48-wave25-landing-1212.md
