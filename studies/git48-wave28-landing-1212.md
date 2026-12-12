# Wave-28 landing at 03:14:20Z: git48 wave25-audit row — what the clone can prove

Slug: `git48-wave28-landing-1212` · Date: 2026-12-12 · Seat: git48 · Row: t_2612120224504bbed9

FILES: studies/git48-wave28-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** The burst_lander landed 25 git rows on 2026-12-12 in one
  wave (2026-12-12T03:13:17Z-03:14:30Z, brief-stated), zeroing fifteen
  seats (leader probe 2026-12-12T03:16:09Z OPEN=0 each, brief-stated).
  git48's just-landed row `t_2612120224504bbed9` flipped done at
  2026-12-12T03:14:20Z (brief-stated). This study audits that landing
  in the common form: the row's note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try
  or FIX-rounds, >=5 dated sources, ranked conclusion (first = do
  first). Freeze times stated; no invented numbers. Nothing else
  changes.
- **BEST:** Extend, do not rebuild. The landed row itself,
  `studies/git48-wave25-landing-1212.md` (commit `88f474bdf2b2`,
  2026-12-12), set the same-seat tiers, lag method and cohort replay;
  the coded gate `superleader/land_gate.py` `decide()` already
  defines note-order proof. This study replays only the fresh git
  evidence for the 15 fill15-allocated rows against their brief done
  seconds, plus a retrospective replay of the landed file's own CHECK.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd07902` (committer 2026-12-11T22:53:11-05:00 =
  2026-12-12T03:53:11Z). Board notes are hub-side, not in this clone,
  so hub done / SEEN / READY / FIX seconds are brief-stated (tier B)
  unless git verifies them. Git verifies identity: all 15 allocated
  rows resolve to exactly one commit each in `--all`, ancestors of
  HEAD, subjects naming seat + row, one landed file each, committer
  UTC 2026-12-12T03:09:23Z-03:11:05Z (recomputed this run, 15/15).
  `tools/test_study_door.py` is absent in this clone (checked
  2026-12-12), so this note lives in the file itself, per landed-study
  precedent (`studies/git48-wave25-landing-1212.md:33-35`).
- **PLAN:** (1) stand-down check for this slug; (2) replay identity in
  git for the allocated row and its 14 cohort neighbours (resolve,
  ancestor, subject, landed file, committer UTC); (3) join brief hub
  done seconds on a separate clock, derive lags and order, never
  assign a hub second to a git event; (4) tier READY/SEEN/FIX as
  NIC/B negatives (notes absent), so READY->LANDED latency is graded
  uncomputable rather than estimated; (5) verify squash equivalence
  of the landed sha in-clone; (6) replay the landed file's own CHECK
  retrospectively; (7) ranked conclusion, first = do first.
- **DONE-10/10:** file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave28-landing-1212.md`
  >= 5) passes; evidence table carries row ids + timestamps for the
  allocated row plus the 15-row cohort; `git status` shows only this
  file added by this row (the pre-existing harness `opencode.json`
  edit predates this row and is excluded from the commit); full suite
  green.

Stand-down (done-when 0): checked 2026-12-12 before writing — no file
at slug `git48-wave28-landing-1212` in `studies/` and no `*wave28*`
file in `studies/` at all, so no sibling row landed it first.

## Question

When git48's fill24 row `t_2612120224504bbed9` flips in the
2026-12-12T03:13:17Z-03:14:30Z wave, what may a clone-side audit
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
2026-12-12T03:13:17Z-03:14:30Z (25 flips, 73 s, brief-stated, tier B);
leader probe 2026-12-12T03:16:09Z (OPEN=0 for the fifteen seats,
brief, tier B); git committer span of the 15 allocated rows
2026-12-12T03:09:23Z-03:11:05Z (102 s, measured 2026-12-12, tier G);
this replay at HEAD `a6574fd07902` on 2026-12-12.

Provenance tiers, defined once: **G** = git/in-clone measured this run;
**B** = brief/hub-supplied, not re-measurable in this clone;
**D** = derived here from G+B (lags, order, positions); **NIC** = not
in clone. **PASS-ID, PARTIAL-NOTE** = identity replayed in git while
READY/SEEN/FIX remain tier-B/NIC negatives; a tier-B "none found" is
never upgraded to PASS (same definitions as
`studies/git48-wave25-landing-1212.md:79-85`).

Author/subject split, stated to avoid the trap: the wave28 subject
row `t_2612120224504bbed9` is the fill24 row that *authored*
`studies/git48-wave25-landing-1212.md`. That file's own subject was
the earlier row `t_261212013335926c3e` — already audited, not
re-audited here.

## Evidence table 1 — the allocated row's chain (git48)

| Link | Value | Tier / source |
|---|---|---|
| Row id | `t_2612120224504bbed9` ([fill24] wave25 landing study) | B brief allocation; G in landed subject |
| Filed (row-id decode) | 2026-12-12T02:24:50Z (first 12 digits YYMMDDHHMMSS UTC, decode validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147`) | D |
| Claim / SEEN | no hub note text in this clone; per-note second not stated | NIC |
| READY (at/by/sha) | second, author and branch sha not in clone and not quoted in the brief for this row (form: `READY <branch> <sha>`, posted after push + green pytest at `burst/supervisor.py:490-491`) | NIC |
| Landed commit | `88f474bdf2b2ebe35225a1586d2f939297aed649` (`88f474bdf2b2`) | G `git show`, 2026-12-12 |
| Committer UTC | 2026-12-12T03:10:59Z (authored `2026-12-11T22:10:59-05:00`) | G |
| Subject | `SL-GOAL study git48-wave25-landing-1212 [fill24] (burst agent git48, row t_2612120224504bbed9)` | G |
| Ancestor of HEAD `a6574fd07902` | yes (`git merge-base --is-ancestor`); exactly 1 commit in `--all` names this row | G |
| Landed file (only file) | `studies/git48-wave25-landing-1212.md`, 257 insertions — exactly its own FILES line (`studies/git48-wave25-landing-1212.md:5`) | G |
| Squash equivalence (in-clone) | `git diff 88f474bdf2b2 HEAD -- studies/git48-wave25-landing-1212.md` is empty (0 bytes): the content on this main line is byte-identical to the landed commit's tree for that file. No branch-side sha for this row is quoted in the brief, so equivalence to a lander-quoted branch sha is unprovable here — and unneeded: pairing rests on the row id in the subject | G |
| Hub LANDED (done) | 2026-12-12T03:14:20Z | B brief allocation |
| Filed -> commit | 2769 s (02:24:50Z -> 03:10:59Z, 46m09s) | D |
| Commit -> hub lag | 201 s (03:10:59Z -> 03:14:20Z) | D |
| Filed -> hub done | 2970 s (49m30s) | D |
| READY -> LANDED latency | **not computable** — the READY second is NIC; no estimate is substituted | NIC |
| FIX rounds | no FIX commit naming this row in `--all` besides the landing commit (1 commit total): first-try in clone. Hub-side FIX notes absent, so a pre-READY FIX round on the hub cannot be excluded | G for clone, B/NIC for notes |
| Wave position | 13th of the 15 enumerated done seconds; +63 s after wave start, 10 s before wave end. Rank among all 25 flips unknown — the other 10 flips are not allocated in this brief | D from B |
| Verdict | **PASS-ID, PARTIAL-NOTE** | G identity, B/NIC notes |

The coded gate is the standard a lander verdict must satisfy, not
proof the external lander ran it: `decide()` lands only when the
newest READY had a SEEN between the previous READY and it (or an
earlier same-sha READY had one and no FIX intervened), no FIX came
after the newest READY (`superleader/land_gate.py:134-137`), and the
READY sha prefix-matches the branch head (`:139-143`, SEEN `:145-159`).
For this row all three note legs are NIC in this clone; the flip is
observed only as the brief's tier-B done second
2026-12-12T03:14:20Z. Its internal gate verdict does not live here.

## Evidence table 2 — the 15 allocated rows (cohort replay)

Replayed 2026-12-12 at HEAD `a6574fd07902`: every row has exactly one
commit in `--all` naming it, an ancestor of HEAD, subject naming seat
+ row, one landed file (G). Hub done seconds are brief tier B; lag
and order are derived (D). Sorted by hub done second.

| # | Seat | Row id | Evidence sha12 | Commit UTC (G) | Hub done (B) | Lag s (D) | Landed file (G) |
|---|---|---|---|---|---|---|---|
| 1 | git11 | t_2612120224160f85e2 | e056b193b345 | 2026-12-12T03:09:23Z | 2026-12-12T03:13:17Z | 234 | studies/git11-wave25-landing-1212.md |
| 2 | git16 | t_2612120224217cc2f8 | 8a0e05872dd4 | 2026-12-12T03:09:48Z | 2026-12-12T03:13:24Z | 216 | studies/git16-wave25-landing-1212.md |
| 3 | git18 | t_2612120224244b9b43 | e9545e9c2a6d | 2026-12-12T03:09:55Z | 2026-12-12T03:13:32Z | 217 | studies/git18-wave25-landing-1212.md |
| 4 | git20 | t_261212022425b803cc | 9ff8ba54a736 | 2026-12-12T03:10:09Z | 2026-12-12T03:13:35Z | 206 | studies/git20-wave25-landing-1212.md |
| 5 | git41 | t_261212022438ed1223 | d9e6e2137121 | 2026-12-12T03:10:12Z | 2026-12-12T03:13:38Z | 206 | studies/git41-round2-recovery-1212.md |
| 6 | git9 | t_2612120234488a3edf | 527657cf3ae7 | 2026-12-12T03:10:15Z | 2026-12-12T03:13:40Z | 205 | studies/git9-wave27-landing-1212.md |
| 7 | git12 | t_261212023451022c87 | 67fb637df6f9 | 2026-12-12T03:10:20Z | 2026-12-12T03:13:52Z | 212 | studies/git12-wave27-landing-1212.md |
| 8 | git44 | t_261212022443c31075 | a6c9e79cc066 | 2026-12-12T03:10:24Z | 2026-12-12T03:14:00Z | 216 | studies/git44-wave25-landing-1212.md |
| 9 | git10 | t_2612120234508c2765 | e9b40fcf2c61 | 2026-12-12T03:10:26Z | 2026-12-12T03:14:02Z | 216 | studies/git10-wave27-landing-1212.md |
| 10 | git42 | t_261212022440f2a8fe | 624ce39a8e57 | 2026-12-12T03:10:32Z | 2026-12-12T03:14:07Z | 215 | studies/git42-firstflip-1212.md |
| 11 | git45 | t_261212022445aec881 | 14fafebe2435 | 2026-12-12T03:10:34Z | 2026-12-12T03:14:11Z | 217 | studies/git45-wave25-landing-1212.md |
| 12 | git19 | t_261212023455e7c33a | 60e0769c597d | 2026-12-12T03:10:52Z | 2026-12-12T03:14:17Z | 205 | studies/git19-wave27-landing-1212.md |
| 13 | **git48** | **t_2612120224504bbed9** | **88f474bdf2b2** | **2026-12-12T03:10:59Z** | **2026-12-12T03:14:20Z** | **201** | **studies/git48-wave25-landing-1212.md** |
| 14 | git17 | t_261212022422cefcd8 | 0c9320ea41ca | 2026-12-12T03:11:01Z | 2026-12-12T03:14:22Z | 201 | studies/git17-wave25-landing-1212.md |
| 15 | git47 | t_261212022448f0ee3d | 5f376c64c8fa | 2026-12-12T03:11:05Z | 2026-12-12T03:14:28Z | 203 | studies/git47-wave25-landing-1212.md |

Note on row 5: git41's landed file here is its round-2 recovery audit
study (the seat allocation in the brief). That is a different row
from git41's separate HELP-blocked seat row named in the brief's
"other open rows" — the two must not be conflated (tier B).

## Findings (computed, not estimated)

1. **Identity is 15/15.** Every allocated row's single landing commit
   is an ancestor of HEAD `a6574fd07902`, names seat + row in its
   subject, and touches exactly one `studies/*.md` file. No
   wrong-sha or files-outside-brief landing in the allocated set.
   git48's commit `88f474bdf2b2` (2026-12-12) is one of the 15.
2. **Order is preserved 15/15.** Committer order
   (2026-12-12T03:09:23Z-03:11:05Z) and brief hub order
   (2026-12-12T03:13:17Z-03:14:28Z for these 15) rank identically.
   The two clocks are offset, not permuted — flip order is queue
   evidence, never a substitute for a per-row gate verdict. The
   first flip is git11 (brief: FIRST flip of the 25-wave,
   2026-12-12T03:13:17Z), also the earliest committer second.
3. **Lag range is 201-234 s, median 212 s (n=15, 2026-12-12); git48
   sits at the cohort minimum.** git48's 201 s is tied with git17;
   the maximum is the first flip git11 at 234 s. Unlike wave25's
   bimodal step (197-212 s with a clean split), this cohort's lags
   step down gradually: 234, then 205-217 for rows 2-12, then
   201-203 for rows 13-15. The largest committer gap (25 s,
   git11 03:09:23Z -> git16 03:09:48Z) meets a 7 s hub gap there —
   hub cadence does not inherit committer cadence, so a lag copied
   from a neighbour would err by up to 33 s here.
4. **Filed -> commit measures filing batch, not seat speed.** Decoded
   filing clusters (2026-12-12): 02:24 rows (11 rows, git48 among
   them) 2707-2799 s (git48: 2769 s); 02:34 rows (git9, git10,
   git12, git19) 2127-2157 s. Pooling these into one "build time"
   would average two filing batches into one meaningless number.
5. **READY -> LANDED latency is uncomputable for git48 — and the
   honest answer is to say so.** The READY second (and its sha) is
   NIC for this row: the brief quotes no READY sha for git48. Only
   the committer -> hub lag (201 s, derived) is computable. Any
   READY->LANDED figure for this row written from clone evidence
   would be invented.
6. **First-try in clone; hub FIX rounds stay PARTIAL.** Exactly one
   commit names git48's row in `--all` (G): no FIX commit, no rebase
   residue. But hub FIX/SEEN notes are NIC, so "no FIX round ever"
   is a tier-B negative, not a PASS. Verdict stays PASS-ID,
   PARTIAL-NOTE — the same cap the landed predecessor applied to its
   own subject (`studies/git48-wave25-landing-1212.md:106-108`).
7. **The landed file passes its own CHECK retrospectively.** At HEAD
   `a6574fd07902` on 2026-12-12:
   `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on
   `studies/git48-wave25-landing-1212.md` -> 68 (>=5 required);
   freshness checker -> `dated=13 oldest=2026-12-10
   reference=2026-12-12`, exit 0. Suite-green-at-landing (its
   DONE-10/10) is a historical claim HEAD has since moved past; it is
   labelled residual, not passed.
8. **Other open rows are tier-B context, not re-measured.** The brief
   states ~35 READY rows await verdicts (READYs 2026-12-12T03:01Z-
   03:11Z), fill3 seats claimed-stuck on brief-404 mirror lag (do not
   touch), a git15 pause with a FIX row claimed elsewhere, and 7
   HELP-blocked seats (tier B, 2026-12-12). None of that is in this
   clone; nothing here re-derives it, and the fill rows are left
   untouched per the brief.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY second/sha/author, SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. This wave proves the cost
   again: for git48 on 2026-12-12 the READY->LANDED leg is NIC
   forever from clone evidence, and only the landed commit survives.
2. **Replay identity in git per row.** Resolve sha12, ancestry,
   seat+row in subject, landed file(s) vs the brief's FILES (15/15
   here, single-file each). Cheapest check; kills the false-proof
   class outright.
3. **Keep the clocks separate and never pool legs.** Report filing
   (row-id decode, D), committer (G) and hub done (B) as distinct
   clocks; derive lags labelled by tier (git48: filed->commit
   2769 s, commit->hub 201 s). Filed->commit clusters by filing
   batch (2127-2799 s here) — pooling it with commit->hub produces a
   number that describes neither leg.
4. **Grade every landing in separate totals** — git identity (G),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). Never
   merge them into one "verified". git48: PASS-ID, PARTIAL-NOTE.
5. **Enumerate the whole wave before ranking positions.** The brief
   enumerates 15 of 25 flips (2026-12-12, tier B); git48 is 13th of
   15 enumerated, +63 s after wave start, 10 s before wave end.
   Until the other 10 flips are named, write "13 of 15 enumerated",
   never "13th of 25".
6. **Replay the landed file's own CHECK at audit HEAD.** Record the
   numbers (here: grep 68, freshness exit 0 with `dated=13`,
   2026-12-12). Historical suite-green claims HEAD has moved past
   are residuals, not passes.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | fill15 brief for row t_2612120316440d40dc (wave 2026-12-12T03:13:17Z-03:14:30Z, 25 flips; git48 allocation `t_2612120224504bbed9` done 2026-12-12T03:14:20Z; leader probe 2026-12-12T03:16:09Z OPEN=0) | 2026-12-12 | tool (hub ledger relay) |
| S2 | `studies/git48-wave25-landing-1212.md` (the landed git48 row: tiers, lag method, cohort replay, own CHECK at `:251-257`) | 2026-12-12 | tool |
| S3 | `superleader/land_gate.py` `decide()` (newest READY, SEEN, FIX hold `:134-137`, sha prefix `:139-143`; `:110-159`) at HEAD `a6574fd07902` | 2026-12-12 | tool |
| S4 | `burst/supervisor.py` (SEEN then `READY <branch> <sha12>` after push + green pytest, `:490-491`) | 2026-12-12 | tool |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (filing = row-id first-12-digits decode, validated 2026-12-10, `:147`; per-leg latency definitions) | 2026-12-12 | tool |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule `:5-8`) | 2026-12-12 | tool |
| S7 | `burst/KIT_PREAMBLE.txt` (FIRST-GO `:12`, K05 `:23`) | 2026-12-12 | tool |
| S8 | `git` replay at HEAD `a6574fd07902` (15 commits: resolve/ancestor/subject/files/committer UTC; squash check `git diff 88f474bdf2b2 HEAD` empty for the landed file; predecessor CHECK replay: grep 68, freshness exit 0) | 2026-12-12 | tool (measured) |

8 dated sources; S1-S8 are tool-class within 60 days of 2026-12-12.
Hub note seconds (READY/SEEN/FIX) are absent (NIC) wherever graded
above; nothing hub-side was re-measured in this clone, and no per-row
hub second, lag or rank was invented — unenumerated items are
labelled unknown above.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave28-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git48-wave28-landing-1212.md`
must exit 0; `git status` shows only this file added by this row.

Files: studies/git48-wave28-landing-1212.md
