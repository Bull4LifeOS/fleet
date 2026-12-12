# Own SL-PLAN round 27 (areas G H) landing — stage table

Study date: 2026-12-12
Seat: git11 · Row: t_26121200483517abc1 (SL-GOAL fill19, cycle114 replacements)
Slug: `studies/own-planr27-gh-1210.md`
**Freeze: evidence set frozen at the fill19 census stated in the brief, 2026-12-12T00:47Z. The landed time 2026-12-11T23:32:19Z is brief-supplied and cross-checked below against git-object commit times; nothing after the freeze is claimed, and no timestamp is invented where the brief evidence omits it. HEAD at read time (bdd9f42, 2026-12-12T00:52:59Z) is post-freeze and its feed event is excluded from the claims.**

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/own-planr27-gh-1210.md` — my SL-PLAN round 27 (areas G H) row landed 2026-12-11T23:32:19Z; produce its stage table (claim -> file/commit -> land -> feed-filed) from dated evidence, with a ranked conclusion. Done-when: evidence table (row ids + timestamps / artifact + at-time), >=5 dated sources, ranked conclusion (first = do first); `git status` shows only this file; READY note with branch/sha + CHECK output.
- BEST: the git objects themselves. The planner commit, its sibling round-27 commits, and the feed commits that delete `docs/next_rows/` files are all in this clone's refs (`git log --all`), so every stage except the supervisor's landed stamp is provable from artifacts. Predecessor form: same-seat `studies/git11-brief-completeness-gate-1210.md` (STUDY note at top, dated Sources, ranked recipe); honesty-about-unobservable-stages precedent `studies/git33-fill-13-outcome-lessons-1210.md:18,142` (scoped absence, no invented sha/timestamp).
- DATA: measured this run, 2026-12-12, branch `burst/t_26121200483517abc1` at `bdd9f42`. (1) `git log --all --grep='SL-PLAN round 27'` returns exactly 4 commits (I, G H, A B, E F); mine is `4a23bca41dbcd0130d76e523d04184b1316cf044`, 2026-12-11T18:30:15-05:00 = 2026-12-11T23:30:15Z, row `t_261211215249ead9b5`, 1 file / 25 insertions. (2) Row-id embedded timestamps (`t_261211215249…` -> 2026-12-11T21:52:49Z) validated against the feed commit that created the batch: 4 s after `89197d8` (2026-12-11T21:52:45Z). (3) Feed filings verified by deleted filenames, not subjects alone. (4) Diff r26->r27 for the G file: trailing-newline only. `tools/test_study_door.py` (FIRST-GO's named check) is absent in this clone — `ls tools/` shows only `study_freshness_check.py` — so the note lives here and the brief CHECK is the door. Durations below were computed by script from the timestamps, not estimated.
- PLAN: (1) extract all r27 + git11-GH-lineage commits with UTC times and files; (2) build the stage table for my row and the sibling comparison; (3) write this file; (4) have the checker re-run the brief CHECK, the freshness checker and the full suite; (5) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; stage table with durations for claim->commit->land->feed; sibling + lineage tables; >=5 dated sources in threshold; ranked conclusion with first = do first; `git status` shows only this file; full suite green; READY line records branch and sha handling honestly.

## Question

What happened, stage by stage, between the board creating my SL-PLAN round 27 (G H) row and that brief reaching a downstream builder — and which stage actually consumed the time?

## Evidence — stage table for this row (git11, r27 G H)

All `-05:00` git times converted to UTC. Durations computed from the stated timestamps.

| Stage | At-time (UTC) | Artifact / evidence | Duration from previous stage |
|---|---|---|---|
| 0. Trigger feed files the previous round's briefs and creates this batch | 2026-12-11T21:52:45Z | Feed commit `89197d8098446a526edc03bd738a5501f21b5afb`, subject "6 planned briefs filed as board rows, 1 dropped"; deletes 7 `docs/next_rows/` files, 133 deletions | — |
| 1. Claim (row created) | 2026-12-11T21:52:49Z | Row `t_261211215249ead9b5` (embedded timestamp, decoded; see Limits). Subject of `4a23bca` names this row and seat git11 | 4 s after the feed commit |
| 2. Planner file committed | 2026-12-11T23:30:15Z | Commit `4a23bca41dbcd0130d76e523d04184b1316cf044` (author and committer date identical, 2026-12-11T18:30:15-05:00); adds `docs/next_rows/G-c14-held-breakthrough-count.md`, 1 file, 25 insertions | claim -> commit **97m26s** (5846 s) |
| 3. Landed | 2026-12-11T23:32:19Z | Brief-supplied landed time for this row (fill19 allocation). Not in the git object; pattern-checked in the sibling table below | commit -> land **2m04s** (124 s); claim -> land 99m30s |
| 4. Brief feed-filed as a board row | 2026-12-11T23:52:40Z | Feed commit `b379da2fc416755de86099d207c88587c97d58dc` (2026-12-11T18:52:40-05:00), subject "1 planned briefs filed as board rows, 0 dropped"; deletes exactly the G file (25 deletions) | land -> feed **20m21s** (1221 s); claim -> feed-filed 119m51s |
| 5. Downstream builder commits the brief | not by freeze | Latest `G-c14` commit in `git log --all` at freeze is `012e694` (2026-12-12T00:00:15Z), whose row `t_261211215243c3b796` was claimed 2026-12-11T21:52:43Z — a builder of the *r26* brief, filed by the stage-0 feed. No builder commit for the r27-filed brief exists by the freeze, 54m20s after stage 4 | — |

Stage 2's file is a standing brief, not new work: `git diff 72522cc 4a23bca -- docs/next_rows/G-c14-held-breakthrough-count.md` (r26 -> r27) differs only in a trailing newline on the CHECK line. The brief's intent is the C14 held-breakthrough rule (`docs/next_rows/G-c14-held-breakthrough-count.md` at `4a23bca`, 25 lines: reword rule 16 in `skills/superleader/references/fleet-health-doctor.md`, exactly one `<!-- exam-case: C14 -->` marker, matching checklist line, `python3 -m pytest -q` passes).

## Evidence — sibling round-27 rows (same claim batch, 2026-12-11T21:52:48Z)

| Areas / seat | Row | Commit (UTC) | Claim -> commit | Commit -> landed (brief) | Files at commit |
|---|---|---|---|---|---|
| I / git7 | `t_2612112152486a05ca` | `e5fb7b8` 2026-12-11T22:00:13Z | 7m25s (445 s) | not stated exactly; brief window for feeder lands 22:02Z–00:17Z | 2 files, 36 insertions |
| G H / git11 (this row) | `t_261211215249ead9b5` | `4a23bca` 2026-12-11T23:30:15Z | **97m26s** | **2m04s** (landed 23:32:19Z) | 1 file, 25 insertions |
| A B / git8 | `t_261211215248f3545b` | `a4a92bb` 2026-12-12T00:00:19Z | 127m31s (7651 s) | 1m48s (landed 00:02:07Z, brief) | 1 file, 34 insertions |
| E F / git10 | `t_2612112152480e489f` | `ee4642a` 2026-12-12T00:15:18Z | 142m30s (8550 s) | 1m47s (landed 00:17:05Z, brief) | 2 files, 50 insertions |

No round-27 C D commit exists in `git log --all` (the grep returns the 4 commits above). The stage-0 feed subject says "1 dropped" of 7 deleted files; whether the dropped brief is the C D pair is not recorded in the git objects, so it is not asserted here. Feed `9c2b280` (2026-12-11T22:52:39Z, "2 planned briefs filed, 0 dropped") deletes exactly the two I files — the I brief reached the board 59m51s after its claim batch.

## Evidence — git11 G H lineage (why 97m26s is a tick, not a delay)

| Round | Row | Claim (embedded) | Commit (UTC) | Claim -> commit | File |
|---|---|---|---|---|---|
| r23 | `t_261211165247455e5a` | 2026-12-11T16:52:47Z | `b262fd5` 2026-12-11T17:30:07Z | 37m20s (2240 s) | G-c14…, 25 insertions |
| r24 | `t_261211175248bbfc81` | 2026-12-11T17:52:48Z | `58fc73d` 2026-12-11T19:30:13Z | 97m25s (5845 s) | G-c14…, 25 insertions |
| r26 | `t_2612112052517aeb72` | 2026-12-11T20:52:51Z | `72522cc` 2026-12-11T21:30:18Z | 37m27s (2247 s) | G-c14…, 25 insertions |
| r27 | `t_261211215249ead9b5` | 2026-12-11T21:52:49Z | `4a23bca` 2026-12-11T23:30:15Z | 97m26s (5846 s) | G-c14…, 25 insertions |

(r25 G H was git10's `588aeeb`; git11 also held r21 E F at `85989a3`, claim 2026-12-11T12:52:59Z -> commit 2026-12-11T14:30:04Z, 97m05s.) Every git11 planner commit lands seconds after a :30 boundary (17:30, 19:30, 21:30, 23:30 UTC) while claims land at :52:4x. Duration therefore quantizes: one tick = ~37m, two ticks = ~97m. r27 took two ticks, like r24 and r21; r23 and r26 took one.

## Findings

1. **The lander is not the bottleneck.** Across the three rows whose landed times the briefs state, commit -> land is 124 s, 108 s, 107 s. Claim -> commit spans 445 s to 8550 s. Essentially all variance is seat-side, before the commit exists.
2. **Planner latency is tick-quantized.** Claims batch at :52 (feed time); commits cluster just after :30 (and :00 for I/A B). A planner row's wait is 1, 2 or 3 hourly ticks, so its duration says little about effort — r27's 97m26s equals r24's 97m25s to within a second, for a byte-identical brief.
3. **The G H brief is a standing refresh.** r23, r24, r26 and r27 all commit the same 25-insertion G file; r26 -> r27 is a trailing-newline diff. The round's measurable output is not the file (unchanged) but the next feed filing it (`b379da2`: 1 filed, 0 dropped).
4. **End-to-end latency is dominated downstream.** Claim batch 21:52:49Z -> board filing 23:52:40Z is already 119m51s for this brief; a builder of the previous filing of the same brief took 127m32s from its claim (2026-12-11T21:52:43Z) to its commit (`012e694`, 2026-12-12T00:00:15Z). At freeze, this brief's builder had not committed (54m20s post-filing).
5. **Feed deletion is the filing proof.** A `docs/next_rows/` file present on a commit = planned, not yet filed; a feed commit deleting it with a matching "N filed" subject = filed. Subjects alone can mislead ("1 dropped" is unreconciled in-object); the deleted-filename list is the evidence.

## Sources

Reference date: 2026-12-12 (study date above). Thresholds per `tools/study_freshness_check.py:4-8,30,73-77`: tool = 60 days, method = 2 years, exactly-at-threshold is fresh. All rows below are 2026-12-10..2026-12-12, inside the 60-day class.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Planner commit, r27 G H (git11) | 2026-12-11 | `4a23bca41dbcd0130d76e523d04184b1316cf044`, row `t_261211215249ead9b5` | tool (60d) | Stage 2 commit time, file, 25 insertions |
| S2 | Feed commit creating the claim batch | 2026-12-11 | `89197d8098446a526edc03bd738a5501f21b5afb` (21:52:45Z) | tool (60d) | Stage 0/1 anchor; validates row-id claim decode (4 s gap) |
| S3 | Feed commit filing the r27 G brief | 2026-12-11 | `b379da2fc416755de86099d207c88587c97d58dc` (23:52:40Z) | tool (60d) | Stage 4; deletion-list proof of filing |
| S4 | Sibling r27 planner commits I / A B / E F + I-feed | 2026-12-11 / 2026-12-12 | `e5fb7b8`, `a4a92bb`, `ee4642a`; feed `9c2b280` | tool (60d) | Sibling table; commit->land pattern 107–124 s |
| S5 | git11 G H lineage commits r23/r24/r26 (+r21 E F) | 2026-12-11 | `b262fd5`, `58fc73d`, `72522cc`, `85989a3` | tool (60d) | Tick quantization; standing-brief identity |
| S6 | fill19 brief (this row's prompt): census freeze + landed times for git11/git8/git10 | 2026-12-12 | census 2026-12-12T00:47Z; landed 23:32:19Z / 00:02:07Z / 00:17:05Z | tool (60d) | Stage 3 and freeze; brief-supplied, labelled as such |
| S7 | Same-seat predecessor study + freshness checker spec | 2026-12-10 | `studies/git11-brief-completeness-gate-1210.md`; `tools/study_freshness_check.py` | tool (60d) | Format precedent; dating thresholds |

Dated-source count: S1–S7 = 7 (>=5 required).

## Ranked conclusion (first = do first)

- **R1 — Budget planner rows at two ticks, refill at the feed.** When a :52 feed creates planner rows, expect commits at the next :30 (one tick, ~37m) but budget two ticks (~97m; r24, r27, r21) and do not treat a pending planner row at +40m as stuck. First executable step: in the next fill19-style census, count planner rows by ticks-since-claim (row-id decode, R3) and refill seats whose planner row is at tick 2 without a commit — that is the r27 case.
- **R2 — Measure landed as its own stage, never as commit time.** Stage tables must carry commit time (git-proven) and landed time (supervisor-supplied) separately; here they differ by 2m04s, and conflating them understates every downstream duration by that lag.
- **R3 — Use the row-id timestamp as the claim proxy only when the board DB is absent, and validate it.** Validation here: batch rows decode to 21:52:48/49Z, 3–4 s after the creating feed commit `89197d8` (21:52:45Z). Label decoded claims "inferred" in any table that mixes them with git-proven times.
- **R4 — Score a planner round by briefs filed at the next feed, not files written.** The G file was byte-identical r26 -> r27 (newline only); the round still produced a filing (`b379da2`, 1 filed / 0 dropped). A round whose files are deleted by a feed with a matching count succeeded, however small the diff.
- **R5 — Add builder capacity at filing time (:52), not planner capacity.** The binding latency is downstream: 119m51s claim -> filing here, 127m32s claim -> builder commit for the r26 filing of the same brief, and no r27 builder commit by freeze. Seats released at landing (this seat was zero-open at the 00:47Z census) should be refilled into builder rows for just-filed briefs before new planner rounds.
- **R6 — Reconcile every feed subject against its deletion list before citing it.** "6 filed, 1 dropped" over 7 deletions and the missing r27 C D commit are unresolved in-object; cite the filename list (proven) and mark the dropped brief's identity unknown rather than guessing C D.

## Limits — what this study does not claim

- Landed times (stage 3) are brief-supplied, not git-proven. They are pattern-consistent (107–124 s after commit across three rows) but no git object in this clone records them.
- Claim times are decoded from row ids (`t_YYMMDDHHMMSS…`, UTC). The decode is validated to 4 s against the creating feed commit for this batch; it is still an inference, and intra-batch HELP/FIX notes (not in this clone — no board DB) between claim and commit are unobservable here.
- The identity of the stage-0 feed's "1 dropped" brief, and the reason no r27 C D planner commit exists, are not recorded in the git objects.
- Post-freeze events are excluded: HEAD `bdd9f42` (2026-12-12T00:52:59Z, "2 filed, 1 dropped", deletes the A/E/F files) landed after the 00:47Z freeze and is not used as evidence for any stage above.

## FILES

- `studies/own-planr27-gh-1210.md` (this file, new). No other file changed.

## Check line

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-planr27-gh-1210.md` — output recorded in the READY/result line.
- Stand-down check (done-when 0): the slug did not exist at start (`ls studies/own-planr27-gh-1210.md` -> no such file; no `*r27*` study among the 122 files in `studies/`), so nothing was landed first from another row.

## READY

READY branch `burst/t_26121200483517abc1` — sha is the commit carrying this file (this study cannot name its own commit sha before committing); the supervisor-facing RESULT line carries the branch, the commit subject and the CHECK output.
