# Wave-38 landing at 06:29:52Z: git48 wave34-audit row — what the clone can prove

Slug: `git48-wave38-landing-1212` · Date: 2026-12-12 · Seat: git48 · Row: t_2612120521279bdfbd

FILES: studies/git48-wave38-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** The burst_lander landed 21 git rows on 2026-12-12 in one
  wave (hub done 2026-12-12T06:29:22Z-06:30:23Z, brief-stated), zeroing
  twenty-one seats (leader probe 2026-12-12T06:47:42Z OPEN=0 each,
  brief-stated). git48's just-landed row `t_2612120521279bdfbd` flipped
  done at 2026-12-12T06:29:52Z (brief-stated). This study audits that
  landing in the common form: the row's note chain (claim/SEEN/mirror
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, brief-404/mirror lag if any, >=5 dated
  sources, ranked conclusion (first = do first). Freeze times stated;
  no invented numbers. Nothing else changes.
- **BEST:** Extend, do not rebuild. The landed row itself,
  `studies/git48-wave34-landing-1212.md` (commit `924e5ad63056`,
  2026-12-12), set the same-seat tiers, lag method and cohort replay;
  the coded gate `superleader/land_gate.py` `decide()` already
  defines note-order proof. This study replays only the fresh git
  evidence for the 21 fill21c-allocated rows against their brief hub
  done seconds, plus a retrospective replay of the landed file's own
  CHECK.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acd` (committer 2026-12-12T01:53:20-05:00 =
  2026-12-12T06:53:20Z). Board notes are hub-side, not in this clone,
  so hub done / SEEN / READY / FIX / mirror seconds are brief-stated
  (tier B) unless git verifies them. Git verifies identity: all 21
  allocated rows resolve to exactly one commit each in `--all`,
  ancestors of HEAD, subjects naming seat + row, one landed file each,
  committer UTC 2026-12-12T06:24:38Z-06:27:21Z (recomputed this run,
  21/21). `tools/test_study_door.py` is absent in this clone (checked
  2026-12-12), so this note lives in the file itself, per landed-study
  precedent (`studies/git48-wave34-landing-1212.md:35-37`).
- **PLAN:** (1) stand-down check for this slug; (2) replay identity in
  git for the allocated row and its 20 cohort neighbours (resolve,
  ancestor, subject, landed file, committer UTC); (3) join brief hub
  done seconds on a separate clock, derive lags and order, never
  assign a hub second to a git event; (4) tier READY/SEEN/FIX/mirror
  as NIC/B negatives (notes absent), so exact READY->LANDED latency is
  graded uncomputable rather than estimated; (5) verify squash
  equivalence of the landed sha in-clone; (6) replay the landed file's
  own CHECK retrospectively; (7) ranked conclusion, first = do first.
- **DONE-10/10:** file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave38-landing-1212.md`
  >= 5) passes; evidence table carries row ids + timestamps for the
  allocated row plus the 21-row cohort; `git status` shows only this
  file added by this row (the pre-existing harness `opencode.json`
  edit predates this row, is restored before commit, and is never
  committed); full suite green.

Stand-down (done-when 0): checked 2026-12-12 before writing — no file
at slug `git48-wave38-landing-1212` in `studies/` and
`git log --all -- studies/git48-wave38-landing-1212.md` is empty, so
no sibling row landed it first.

## Question

When git48's fill21c row `t_2612120521279bdfbd` flips in the
2026-12-12T06:29:22Z-06:30:23Z wave, what may a clone-side audit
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
2026-12-12T06:29:22Z-06:30:23Z (21 flips, 61 s, brief-stated, tier B);
leader probe 2026-12-12T06:47:42Z (OPEN=0 for the twenty-one seats,
brief, tier B); git committer span of the 21 allocated rows
2026-12-12T06:24:38Z-06:27:21Z (163 s, measured 2026-12-12, tier G);
this replay at HEAD `406e28280acd` on 2026-12-12. Unlike the
predecessor audits, this brief enumerates all 21 flips it counts, so
the allocated set is the whole stated wave — no unenumerated tail is
claimed or needed.

Provenance tiers, defined once: **G** = git/in-clone measured this run;
**B** = brief/hub-supplied, not re-measurable in this clone;
**D** = derived here from G+B (lags, order, positions); **NIC** = not
in clone. **PASS-ID, PARTIAL-NOTE** = identity replayed in git while
READY/SEEN/FIX remain tier-B/NIC negatives; a tier-B "none found" is
never upgraded to PASS (same definitions as
`studies/git48-wave34-landing-1212.md:83-89`).

Author/subject split, stated to avoid the trap: the wave38 subject
row `t_2612120521279bdfbd` is the fill16b row that *authored*
`studies/git48-wave34-landing-1212.md`. That file's own subject was
the earlier row `t_26121204190032d3ab` — already audited, not
re-audited here (`studies/git48-wave34-landing-1212.md:91-95`).

## Evidence table 1 — the allocated row's chain (git48)

| Link | Value | Tier / source |
|---|---|---|
| Row id | `t_2612120521279bdfbd` ([fill16b] wave34 landing study) | B brief allocation; G in landed subject |
| Filed (row-id decode) | 2026-12-12T05:21:27Z (first 12 digits YYMMDDHHMMSS UTC, decode validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-148`) | D |
| Claim / SEEN / mirror | no hub note text in this clone; per-note second not stated; no brief-404/mirror lag stated for this row in the brief or the clone (brief-not-readable form: `burst/supervisor.py:429-431`) | NIC |
| READY (at/by/sha) | second, author and branch sha not in clone and not quoted in the brief for this row (form: `READY <branch> <sha12>`, posted after push + green pytest at `burst/supervisor.py:490-491`) | NIC |
| Landed commit | `924e5ad63056b92e4527cd24cae8de5070ca0f4d` (`924e5ad63056`) | G `git show`, 2026-12-12 |
| Committer UTC | 2026-12-12T06:26:01Z (authored `2026-12-12T01:26:01-05:00`) | G |
| Subject | `SL-GOAL study git48-wave34-landing-1212 [fill16b] (burst agent git48, row t_2612120521279bdfbd)` | G |
| Ancestor of HEAD `406e28280acd` | yes (`git merge-base --is-ancestor`); exactly 1 commit in `--all` names this row | G |
| Landed file (only file) | `studies/git48-wave34-landing-1212.md`, 305 insertions — exactly its own FILES line (`studies/git48-wave34-landing-1212.md:5`) | G |
| Squash equivalence (in-clone) | `git diff 924e5ad63056 HEAD -- studies/git48-wave34-landing-1212.md` is empty (0 bytes) and the file blob is identical at the landed commit and at HEAD (`a8d85e598a10`): the content on this main line is byte-identical to the landed commit's tree for that file. No branch-side sha for this row is quoted in the brief, so equivalence to a lander-quoted branch sha is unprovable here — and unneeded: pairing rests on the row id in the subject | G |
| Hub LANDED (done) | 2026-12-12T06:29:52Z | B brief allocation |
| Filed -> commit | 3874 s (05:21:27Z -> 06:26:01Z, 1h04m34s) | D |
| Commit -> hub lag | 231 s (06:26:01Z -> 06:29:52Z) | D |
| Filed -> hub done | 4105 s (1h08m25s) | D |
| READY -> LANDED latency | **exact value not computable** — the READY second is NIC; no estimate is substituted. Lower bound only: >231 s (the squash commit's committer second follows the READY the lander acted on, by construction of the gate-then-squash path) | NIC, D bound |
| FIX rounds | no FIX commit naming this row in `--all` besides the landing commit (1 commit total): first-try in clone. Hub-side FIX notes absent, so a pre-READY FIX round on the hub cannot be excluded | G for clone, B/NIC for notes |
| Wave position | committer: 12th of the 21 allocated commits, +83 s after the first allocated committer second (2026-12-12T06:24:38Z, git24), 80 s before the last (2026-12-12T06:27:21Z, git6). Hub: 12th of the 21 enumerated done seconds, +30 s after wave start (2026-12-12T06:29:22Z), 31 s before wave end (2026-12-12T06:30:23Z) | D from B, G for committer |
| Verdict | **PASS-ID, PARTIAL-NOTE** | G identity, B/NIC notes |

The coded gate is the standard a lander verdict must satisfy, not
proof the external lander ran it: `decide()` lands only when the
newest READY had a SEEN between the previous READY and it (or an
earlier same-sha READY had one and no FIX intervened), no FIX came
after the newest READY (`superleader/land_gate.py:135-137`), and the
READY sha prefix-matches the branch head (`:139-143`, SEEN `:146`).
For this row all three note legs are NIC in this clone; the flip is
observed only as the brief's tier-B done second
2026-12-12T06:29:52Z. Its internal gate verdict does not live here.

## Evidence table 2 — the 21 allocated rows (cohort replay)

Replayed 2026-12-12 at HEAD `406e28280acd`: every allocated row has
exactly one commit in `--all` naming it, an ancestor of HEAD, subject
naming seat + row, one landed file (G). Hub done seconds are brief
tier B; lag and order are derived (D). Sorted by hub done second —
which on 2026-12-12 is also the committer order for all 21 (finding
2). The brief enumerates all 21 flips it counts; 11 landed wave34
files ([fill16b], filed 2026-12-12T05:21:13Z-05:21:30Z) and 10 landed
wave35 files ([fill23], filed 2026-12-12T05:49:05Z-05:49:42Z) drained
in this one hub wave.

| # | Seat | Row id | Evidence sha12 | Commit UTC (G) | Hub done (B) | Lag s (D) | Landed file (G) |
|---|---|---|---|---|---|---|---|
| 1 | git24 | t_26121205492559b054 | 8a57cfb35e2f | 2026-12-12T06:24:38Z | 2026-12-12T06:29:22Z | 284 | studies/git24-wave35-landing-1212.md |
| 2 | git18 | t_26121205491507893f | 3d096327cf9c | 2026-12-12T06:24:42Z | 2026-12-12T06:29:24Z | 282 | studies/git18-wave35-landing-1212.md |
| 3 | git38 | t_26121205211374c3ed | dd541743f9ef | 2026-12-12T06:24:50Z | 2026-12-12T06:29:27Z | 277 | studies/git38-wave34-landing-1212.md |
| 4 | git21 | t_2612120549205a0bf6 | b0d29177a0f1 | 2026-12-12T06:24:59Z | 2026-12-12T06:29:29Z | 270 | studies/git21-wave35-landing-1212.md |
| 5 | git27 | t_2612120549306893b9 | d76f22abc885 | 2026-12-12T06:25:10Z | 2026-12-12T06:29:32Z | 262 | studies/git27-wave35-landing-1212.md |
| 6 | git35 | t_26121205494265e245 | 399f508bb125 | 2026-12-12T06:25:15Z | 2026-12-12T06:29:35Z | 260 | studies/git35-wave35-landing-1212.md |
| 7 | git31 | t_261212054937248079 | 144e7b7de584 | 2026-12-12T06:25:27Z | 2026-12-12T06:29:37Z | 250 | studies/git31-wave35-landing-1212.md |
| 8 | git29 | t_261212054934f3dbc2 | 6655a05dd287 | 2026-12-12T06:25:35Z | 2026-12-12T06:29:41Z | 246 | studies/git29-wave35-landing-1212.md |
| 9 | git30 | t_2612120549352223b6 | 8c88275df1c5 | 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z | 239 | studies/git30-wave35-landing-1212.md |
| 10 | git47 | t_2612120521251a5872 | b89baef37e0f | 2026-12-12T06:25:50Z | 2026-12-12T06:29:46Z | 236 | studies/git47-wave34-landing-1212.md |
| 11 | git41 | t_2612120521155bb0d6 | 7a3ba4908724 | 2026-12-12T06:25:55Z | 2026-12-12T06:29:50Z | 235 | studies/git41-wave34-landing-1212.md |
| 12 | **git48** | **t_2612120521279bdfbd** | **924e5ad63056** | **2026-12-12T06:26:01Z** | **2026-12-12T06:29:52Z** | **231** | **studies/git48-wave34-landing-1212.md** |
| 13 | git49 | t_261212052128134594 | 45865badda6e | 2026-12-12T06:26:09Z | 2026-12-12T06:29:57Z | 228 | studies/git49-wave34-lastflip-1212.md |
| 14 | git43 | t_261212052118cf7e6c | 29be340429c3 | 2026-12-12T06:26:13Z | 2026-12-12T06:30:01Z | 228 | studies/git43-wave34-firstflip-1212.md |
| 15 | git45 | t_26121205212245949b | 97d7b8354881 | 2026-12-12T06:26:22Z | 2026-12-12T06:30:05Z | 223 | studies/git45-wave34-landing-1212.md |
| 16 | git44 | t_261212052120cf9b6e | e2dd1ff6125b | 2026-12-12T06:26:28Z | 2026-12-12T06:30:08Z | 220 | studies/git44-wave34-landing-1212.md |
| 17 | git46 | t_2612120521236e8736 | 085d5c1ba786 | 2026-12-12T06:26:34Z | 2026-12-12T06:30:12Z | 218 | studies/git46-wave34-landing-1212.md |
| 18 | git50 | t_261212052130502363 | bcaef9f85af5 | 2026-12-12T06:26:39Z | 2026-12-12T06:30:15Z | 216 | studies/git50-wave34-landing-1212.md |
| 19 | git42 | t_261212052117de5310 | c3fe99be71cc | 2026-12-12T06:26:54Z | 2026-12-12T06:30:18Z | 204 | studies/git42-wave34-landing-1212.md |
| 20 | git3 | t_261212054905446b27 | e6349b8397b4 | 2026-12-12T06:27:09Z | 2026-12-12T06:30:20Z | 191 | studies/git3-wave35-landing-1212.md |
| 21 | git6 | t_2612120549078f2d47 | 3ac874c776f5 | 2026-12-12T06:27:21Z | 2026-12-12T06:30:23Z | 182 | studies/git6-wave35-landing-1212.md |

Notes on rows 4, 8 and 11: git21, git29 and git41 each have a
separate HELP-blocked row still blocked (brief, tier B, 2026-12-12) —
the landed rows above must not be conflated with those blocked
siblings. The brief states no blocked sibling for git48, and none is
claimed here. Rows 1 and 21 are also first and last on the committer
clock (G): git24 is the brief's FIRST flip of the wave
(2026-12-12T06:29:22Z) and git6 its LAST flip
(2026-12-12T06:30:23Z), both tier B labels corroborated by the
allocated committer order.

## Findings (computed, not estimated)

1. **Identity is 21/21 allocated.** Every allocated row's single
   landing commit is an ancestor of HEAD `406e28280acd`, names seat +
   row in its subject, and touches exactly one `studies/*.md` file
   (G, 2026-12-12). No wrong-sha or files-outside-brief landing in the
   allocated set. git48's commit `924e5ad63056` (2026-12-12) is one of
   the 21, and its landed file is byte-identical on HEAD (0-byte diff,
   blob `a8d85e598a10` at both commits).
2. **Order is preserved 21/21 allocated.** Committer order
   (2026-12-12T06:24:38Z-06:27:21Z for the 21) and brief hub order
   (2026-12-12T06:29:22Z-06:30:23Z for the 21) rank identically — zero
   inversions. The two clocks are offset, not permuted — flip order is
   queue evidence, never a substitute for a per-row gate verdict.
   git24 is first and git6 last on both clocks. Hub cadence does
   not inherit committer cadence: the largest allocated committer gaps
   (15 s, git50 06:26:39Z -> git42 06:26:54Z and git42 -> git3
   06:27:09Z) meet hub gaps of 3 s and 2 s — the lander's flip cadence
   is smoothed relative to the committer cadence it drains.
3. **Lag range is 182-284 s, median 235 s (n=21, 2026-12-12); git48
   sits just below the median at 231 s.** git48's 231 s is 4 s below
   the median. The minimum is the last flip git6 at 182 s and the
   maximum is the first flip git24 at 284 s. The range width is
   102 s — wider than wave34's 91 s (168-259 s, n=16) the same day
   (`studies/git48-wave34-landing-1212.md:191-202`), so copying a
   neighbour's lag here would err by up to 102 s. The lag is a
   property of this wave's drain, not a transferable constant.
4. **Filed -> commit measures filing batch, not seat speed — two
   batches here.** Decoded filing clusters (2026-12-12): the
   05:21:13Z-05:21:30Z rows (11 fill16b rows, git48 among them, landing
   wave34 files) 3817-3937 s filed->commit, median 3895 s (git48:
   3874 s, 21 s below its batch median); the 05:49:05Z-05:49:42Z rows
   (10 fill23 rows, landing wave35 files) 2113-2294 s, median 2145 s.
   One hub wave drained both batches, so pooling filed->commit into
   "build time" would average two filing batches 1750 s apart into
   one meaningless number.
5. **READY -> LANDED latency is uncomputable exactly for git48 — and
   the honest answer is to say so.** The READY second (and its sha)
   is NIC for this row: the brief quotes no READY sha for git48. Only
   the committer -> hub lag (231 s, derived) is computable, giving a
   >231 s lower bound on READY->LANDED. Any exact READY->LANDED
   figure for this row written from clone evidence would be
   invented. The same cap applies to claim/SEEN/mirror seconds: no
   mirror-lag leg is computable or stated for this row.
6. **First-try in clone; hub FIX rounds stay PARTIAL.** Exactly one
   commit names git48's row in `--all` (G), and the same holds 21/21
   for the allocated cohort: no FIX commit, no rebase residue. But
   hub FIX/SEEN notes are NIC, so "no FIX round ever" is a tier-B
   negative, not a PASS. Verdict stays PASS-ID, PARTIAL-NOTE — the
   same cap the landed predecessor applied to its own subject
   (`studies/git48-wave34-landing-1212.md:219-225`).
7. **The landed file passes its own CHECK retrospectively.** At HEAD
   `406e28280acd` on 2026-12-12:
   `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on
   `studies/git48-wave34-landing-1212.md` -> 69 (>=5 required);
   freshness checker -> `dated=13 oldest=2026-12-10
   reference=2026-12-12`, exit 0. Suite-green-at-landing (its
   DONE-10/10) is a historical claim HEAD has since moved past; it is
   labelled residual, not passed.
8. **Other open rows are tier-B context, not re-measured.** The brief
   states the claimed pool is mirror-lag BURST rows (fill16b/fill5b
   brief-404s — wait for BRIEF-MIRROR), a git15 row todo (resumed
   2026-12-12T06:25:08Z, spine seq1162812, seat has not claimed yet;
   evidence only), and 7 HELP-blocked rows still blocked, with
   separate blocked rows on git21, git29 and git41 (tier B,
   2026-12-12). None of that is this row's evidence; nothing here
   re-derives it, and the blocked rows are left untouched per the
   brief.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY second/sha/author, SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. This wave proves the cost
   again: for git48 on 2026-12-12 the exact READY->LANDED leg is NIC
   forever from clone evidence (only a >231 s bound survives), and
   only the landed commit survives.
2. **Replay identity in git per row.** Resolve sha12, ancestry,
   seat+row in subject, landed file(s) vs the brief's FILES (21/21
   allocated here, single-file each, all ancestors of HEAD
   `406e28280acd`). Cheapest check; kills the false-proof class
   outright.
3. **Keep the clocks separate and never pool legs.** Report filing
   (row-id decode, D), committer (G) and hub done (B) as distinct
   clocks; derive lags labelled by tier (git48: filed->commit
   3874 s, commit->hub 231 s). Filed->commit clusters by filing
   batch (3817-3937 s vs 2113-2294 s here) and commit->hub lag
   spanned 102 s this wave against 91 s in wave34 the same day —
   pooling either leg, or copying a neighbour's lag, produces a
   number that describes neither leg of this wave.
4. **Grade every landing in separate totals** — git identity (G),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Never
   merge them into one "verified". git48: PASS-ID, PARTIAL-NOTE.
5. **Enumerate the whole wave before ranking positions.** This brief
   enumerates all 21 hub flips (2026-12-12, tier B); git48 is 12th of
   21 on both clocks (+30 s after hub wave start, 31 s before hub
   wave end; +83 s after first committer second, 80 s before last).
   Because the wave is fully enumerated here, "12th of 21" is a
   whole-wave rank, unlike the partial enumerations of predecessor
   waves — keep that distinction when comparing waves.
6. **Replay the landed file's own CHECK at audit HEAD.** Record the
   numbers (here: grep 69, freshness exit 0 with `dated=13`,
   2026-12-12). Historical suite-green claims HEAD has moved past
   are residuals, not passes.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | fill21c brief for row t_2612120648243526f6 (wave 2026-12-12T06:29:22Z-06:30:23Z, 21 flips; git48 allocation `t_2612120521279bdfbd` done 2026-12-12T06:29:52Z; leader probe 2026-12-12T06:47:42Z OPEN=0) | 2026-12-12 | tool (hub ledger relay) |
| S2 | `studies/git48-wave34-landing-1212.md` (the landed git48 row: tiers `:83-89`, FILES `:5`, author/subject split `:91-95`, gate legs `:120-128`, own CHECK `:226-233`) | 2026-12-12 | tool |
| S3 | `superleader/land_gate.py` `decide()` (newest READY, SEEN, FIX hold `:135-137`, sha prefix `:139-143`; `:110-159`) at HEAD `406e28280acd` | 2026-12-12 | tool |
| S4 | `burst/supervisor.py` (SEEN then `READY <branch> <sha12>` after push + green pytest, `:490-491`; brief-not-readable BURST note `:429-431`) | 2026-12-12 | tool |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (filing = row-id first-12-digits decode, validated 2026-12-10, `:147-148`; per-leg latency definitions) | 2026-12-12 | tool |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule, `:5`, `:30`) | 2026-12-12 | tool |
| S7 | `burst/KIT_PREAMBLE.txt` (FIRST-GO `:16`, K05 `:28`) | 2026-12-12 | tool |
| S8 | `git` replay at HEAD `406e28280acd` (21 commits: resolve/ancestor/subject/files/committer UTC; squash check `git diff 924e5ad63056 HEAD` empty for the landed file; predecessor CHECK replay: grep 69, freshness exit 0) | 2026-12-12 | tool (measured) |

8 dated sources; S1-S8 are tool-class within 60 days of 2026-12-12.
Hub note seconds (READY/SEEN/FIX/mirror) are absent (NIC) wherever
graded above; nothing hub-side was re-measured in this clone, and no
per-row hub second, lag or rank was invented — unenumerated items are
labelled unknown above.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave38-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git48-wave38-landing-1212.md`
must exit 0; `git status` shows only this file added by this row.

Files: studies/git48-wave38-landing-1212.md
