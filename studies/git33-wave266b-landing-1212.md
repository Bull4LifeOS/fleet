# SL-GOAL study git33-wave266b-landing-1212 [fill17] — audit of row t_261213054435982fe8 (seat git33): filed 2026-12-13T05:44:35Z (D) -> SEEN/READY (P, second NIC; no second relayed in this allocation) -> LANDED squash 9dd54a9 2026-12-13T06:11:25Z (M) -> done 2026-12-13T06:15:29Z (B); READY->LANDED answered as bounds [0, 1610] s (D->M), squash->done 244 s (M->B), never pooled into one point

Study date: 2026-12-13. Slug: studies/git33-wave266b-landing-1212.md (new; not a reuse).
Seat: git33. This row: t_261213062239ad943e (fill17, cycle266 replacements).
Audited row: t_261213054435982fe8 [fill22c], which produced studies/git33-wave263-landing-1212.md.
FILES: studies/git33-wave266b-landing-1212.md only.
Freeze: reference date 2026-12-13; wall measured 2026-12-13T06:34:33Z (shell `date -u`).

## Stand-down check (Done-when 0, measured 2026-12-13T06:34:33Z)

- `test -e studies/git33-wave266b-landing-1212.md` -> ABSENT before this write (the red state: no file to check yet).
- `git log --all --oneline -- studies/git33-wave266b-landing-1212.md` -> 0 lines (no prior landing of this slug from another row).
- No `*wave266b*` file exists in this clone; the cohort is in sibling worktrees, so nothing here can be a landed-first copy.
- The brief was readable in this row's task text, so the BRIEF-MIRROR wait was not triggered for this study.

## STUDY note (FIRST-GO, five parts, written before the first edit)

- **ASKS:** Audit the allocated row's full note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY branch/sha -> LANDED sha/at), its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson. Cite row ids and timestamps, state freeze times, never invent numbers. Change only this one studies file.
- **BEST:** Use only tiers the evidence actually has: git replay (M) for the LANDED squash, the commit-count negative, and the lander batch; row-id decode (D) for filing; payload quotes (P) for the audited study's own SEEN/READY/CHECK lines; brief relays (B) for done/probe stamps; NIC (not in this clone) for every hub-note second the clone cannot show. Validate any relayed READY second against filing decode and squash before using it — here this allocation relays no SEEN+READY second for the subject row, so the READY second stays NIC and latency is reported as bounds from filing, never a point borrowed from another row. Keep squash (M) and done flip (B) as named legs: the brief's tranche window is done flips, the git squashes are minutes earlier.
- **DATA:** Filing (D) 2026-12-13T05:44:35Z; payload wall (P) 2026-12-13T05:50:40Z with its checker line `5093 passed, 4 skipped, 312 xfailed in 69.74s` (S1:7, S1:120); READY branch/add-commit (P) `burst/t_261213054435982fe8` @ `f2421f949e4a75700f299c50c589dfe2b7a961a2` (S1:124), a sha not present in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13); LANDED squash (M) 9dd54a9508ee08a9c53cebc260738b8b3588c101 at 2026-12-13T06:11:25Z, parent eb5e510e1611399f4bf9709baae2584b95d964ff (the git23-wave263 squash, so the lander chain is sequential), 1 file / 128 insertions; done (B) 2026-12-13T06:15:29Z (this brief's allocation, [fill22c]); exactly 1 commit in `--all` names the audited row (the squash), so no FIX round is in evidence.
- **PLAN:** (1) Stand-down measured above. (2) Write this file only: freeze times, evidence table E1-E11, recomputed intervals, allocated-done cohort check (17 done seats vs the 18-squash git segment — git12 is in the segment but not in the allocation), ranked lessons, dated sources S1-S9. (3) Run the brief CHECK grep, the freshness tool, and the full pytest suite via the checker; hold Done-when 0-3 against output. (4) Commit only this file (the pre-existing ` M opencode.json` harness edit, present in `git status` before any edit here, stays uncommitted), then record the add-commit sha in the READY line below by amend, as the predecessor did.
- **DONE-10/10:** 10/10 when: [1] stand-down measured (ABSENT, 0 prior log lines); [2] evidence table carries the note chain with timestamps, tiers, and the LANDED sha; [3] READY second graded NIC honestly (no second relayed to validate this cycle; bounds [0, 1610] s D->M, not a point, and no predecessor second borrowed); [4] READY->LANDED answered in its own terms (bounds to squash, 244 s M->B squash->done, 1854 s D->B filing->done pooled only with legs named); [5] squash/done split measured on the allocated cohort (17 order-preserving gaps 203-252 s, M->B); [6] first-try vs FIX graded bounded (1 naming commit, no FIX in evidence); [7] >=5 dated sources, each with a real date; [8] ranked conclusion, first = do first; [9] CHECK grep count >=5 lines measured and full `python3 -m pytest -q` run with its last line quoted; [10] commit contains only this studies file and the pre-existing harness edit is untouched.

## Question

What was row t_261213054435982fe8's note chain and READY->LANDED latency, was it first-try or FIX rounds, and what is the ranked fleet lesson?

**Answer in its own terms:** this allocation relays only the done second (2026-12-13T06:15:29Z, B) for the subject row — no SEEN+READY second is relayed, so there is no copied second to reject this cycle and also none to validate: the READY second is NIC, proven only as a payload quote (branch + add-commit, P). Provable chain: filed (D) 2026-12-13T05:44:35Z -> payload frozen and checked (P) 2026-12-13T05:50:40Z (365 s after filing) -> READY (P, second NIC) -> LANDED squash (M) 9dd54a9 at 2026-12-13T06:11:25Z -> done (B) 2026-12-13T06:15:29Z. So READY->LANDED is bounded [0, 1610] s to the squash, then 244 s squash->done (M->B); filing->done pooled is 1854 s (D->B) and is reported only with those legs. The brief's tranche-2 window (done flips 2026-12-13T06:14:37Z-06:16:07Z, B) is not the git landing window: the allocated seats' squashes are 2026-12-13T06:11:14Z-06:11:55Z (M) inside a 25-commit lander batch 06:10:40Z-06:11:55Z, and done order matches squash order seat-for-seat with a 203-252 s flip lag each — the done stamps measure a hub sweep queued after the git batch, not lander or seat work. First-try: bounded yes — one commit in `--all` names the row and no FIX is in evidence (E10); hub-side FIX notes, if any existed, are NIC and are not claimed absent.

## Freeze times (stated once, tiers never pooled)

Tiers: **M** = measured in this clone (git/shell), **B** = brief-relayed (parent brief text), **D** = row-id decode (first 12 digits YYMMDDHHMMSS UTC, S6), **P** = payload quote from the audited study file, **NIC** = not in this clone, named and never filled.

- Audited row filed (D): 2026-12-13T05:44:35Z, from `t_261213054435...`.
- Audited row payload wall (P): 2026-12-13T05:50:40Z (S1:7); its checker line (P): `5093 passed, 4 skipped, 312 xfailed in 69.74s` (S1:120).
- Audited row LANDED squash (M): 9dd54a9508ee08a9c53cebc260738b8b3588c101, committer 2026-12-13T01:11:25-05:00 = 2026-12-13T06:11:25Z; parent eb5e510e1611399f4bf9709baae2584b95d964ff (git23-wave263 squash); subject names row t_261213054435982fe8, seat git33, [fill22c]; 1 file, 128 insertions.
- Audited row done flip (B): 2026-12-13T06:15:29Z (brief allocation); allocated tranche-2 done flips (B) run 2026-12-13T06:14:37Z-06:16:07Z across the 17 zeroed seats; leader probes (B) 2026-12-13T06:16:59Z and 06:19:38Z, OPEN=0 each, identical zero-set.
- Lander batch (M): 25 commits 2026-12-13T06:10:40Z-06:11:55Z (75 s span); the allocated seats' segment runs git42 06:11:14Z .. git22 06:11:55Z, 18 squashes in 41 s (including git12-wave263 [fill22c] at 06:11:37Z, which is **not** in this brief's allocation, and git21-wave262 [fill1l], which is); git33 is 5th in that segment, 4 s after its parent git23 (06:11:21Z) and 2 s before git30 (06:11:27Z).
- This study row filed (D): 2026-12-13T06:22:39Z, from `t_261213062239...` (181 s after the second probe).
- Repo HEAD at audit (M): 7b204c92b2fc3cfe3efba6d22895582a66932f81, committer 2026-12-13T01:31:29-05:00 = 2026-12-13T06:31:29Z; branch `burst/t_261213062239ad943e`; wall (M) 2026-12-13T06:34:33Z.
- Reference date for source freshness: 2026-12-13. Every dated source below is 2026-12-09..2026-12-13 (within 60 d, S7).

## Evidence table (note chain: claim -> mirror/pulse -> SEEN -> READY -> LANDED)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed | 2026-12-13T05:44:35Z (`t_261213054435`) | D | The row existed by then; it is the outer anchor for every bound below | Claim second, assignee history |
| E2 | Claim / BURST-404 | no second relayed for this row | NIC | Nothing local; `notes_of` drops `at`, keeping only `by`/`note` (S4:102-106), so hub seconds never reach this clone; the BURST-404 writer itself is at S4:471-476 | Whether a 404/mirror round happened on the hub |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no second relayed for this row | NIC | Nothing local; for *this* study the brief was readable in task text, so no wait fired | The audited row's mirror/pulse seconds |
| E4 | SEEN pytest line | audited payload's own CHECK block records its checker suite run: `5093 passed, 4 skipped, 312 xfailed in 69.74s` (S1:120), wall freeze 2026-12-13T05:50:40Z (S1:7) | P | The payload was checked before READY (a pytest line exists in the payload, 365 s after filing) | The hub SEEN note's exact second or wording (the supervisor writes SEEN only on green pytest, S4:530-538) |
| E5 | SEEN+READY / READY branch/sha | **no SEEN+READY second relayed in this allocation**; `burst/t_261213054435982fe8` @ add-commit `f2421f949e4a75700f299c50c589dfe2b7a961a2` (S1:124) | P + NIC | Branch name and add-commit; nothing to decode-validate or reject this cycle — and therefore no point latency (contrast the predecessor's rejected copied second, S2/S1:1) | The READY second (hub note, NIC); this sha is not in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13) |
| E6 | LANDED squash | 9dd54a9508ee08a9c53cebc260738b8b3588c101 @ 2026-12-13T06:11:25Z, parent eb5e510 (git23-wave263 squash), 1 file / 128 insertions | M | Payload `studies/git33-wave263-landing-1212.md` landed; commit subject names this row and seat; parentage shows the lander chained squashes sequentially | The READY second (not in the squash) |
| E7 | Done flip | 2026-12-13T06:15:29Z | B | Hub marked the row done 244 s after the squash committer time (mixed-tier interval, labelled as such) | Per-row READY->LANDED latency on its own (needs E5+E6 legs) |
| E8 | Lander batch / segment (M) | batch 25 commits 06:10:40Z-06:11:55Z (75 s); allocated segment git42..git22 = 18 squashes 06:11:14Z-06:11:55Z (41 s); git33 5th, gaps 4 s (after git23, its parent) / 2 s (before git30) | M | Squash spacing measures lander batch cadence, not seat work; git33's payload was frozen 1245 s before its squash (E4->E6) | Why any given seat landed where it did in the window (no per-row lander log in clone) |
| E9 | Allocated done cohort + probes (B) vs squashes (M) | 17 allocated seats done (B) 06:14:37Z-06:16:07Z (90 s span); done order == squash order for all 17; per-seat squash->done gaps 203-252 s (git33: 244 s); probes (B) 06:16:59Z and 06:19:38Z, OPEN=0 each | B + M | The done sweep replays the squash order with a ~4 min queued lag; seats stayed zeroed between probes (159 s apart; 90 s and 249 s after this row's done) | Why git12-wave263 (squash in the segment at 06:11:37Z, between git16 and git19) is absent from the allocation — its done second is not relayed here (NIC), so 17 is the *allocated* universe, 18 the git segment, 25 the batch: never pool them as one cohort |
| E10 | FIX rounds | `git log --all --grep=t_261213054435982fe8` -> exactly 1 commit (the E6 squash); no FIX commit in clone | M (negative) | Bounded first-try landing: no FIX round is *in evidence* | That no hub FIX note ever existed (hub notes are NIC, E2; the gate would hold a FIX-after-READY row, S5:110-137) |
| E11 | LANDED note sha/at | squash sha 9dd54a9 (E6, M); board LANDED-note second not relayed | M + NIC | The landing commit identity is replayable in-clone | The board LANDED note's own second (NIC; the done flip E7 is its labelled substitute — and E9 shows it trails the squash by 203-252 s, so it must never be stamped as the landing time) |

## Derived intervals (recomputed 2026-12-13 by `python3`, never pooled across tiers without labels)

| Interval | Seconds | Tiers | Reading |
|---|---:|---|---|
| Filing 05:44:35Z -> payload wall 05:50:40Z | 365 | D->P | Seat-side build+check leg, frozen by the payload's own wall |
| Filing 05:44:35Z -> squash 06:11:25Z | 1610 | D->M | Outer bound for READY->LANDED; the row's whole pre-landing life |
| READY (NIC) -> squash | [0, 1610] | NIC->M | Bounded only: no valid READY second survives (E5) |
| Payload wall 05:50:40Z -> squash 06:11:25Z | 1245 | P->M | Freeze-to-squash queue envelope; 77% of filing->squash (1245/1610) |
| Squash 06:11:25Z -> done 06:15:29Z | 244 | M->B | Hub flip lag after the git landing |
| Filing 05:44:35Z -> done 06:15:29Z | 1854 | D->B | Whole life to the flip; report only with the 1610+244 legs named |
| Done 06:15:29Z -> probe 06:16:59Z | 90 | B->B | Zeroed-seat persistence to first probe |
| Probe 06:16:59Z -> probe 06:19:38Z | 159 | B->B | Identical OPEN=0 readings, 159 s apart |
| Probe2 06:19:38Z -> this row filed 06:22:39Z | 181 | B->D | Refill row existed 181 s after the second identical probe |
| Segment open 06:11:14Z -> segment close 06:11:55Z | 41 | M->M | 18-squash lander segment span (E8) |
| Batch open 06:10:40Z -> batch close 06:11:55Z | 75 | M->M | Full 25-commit lander batch span (E8) |
| Allocated done span 06:14:37Z -> 06:16:07Z | 90 | B->B | 17 done flips, order == squash order (E9) |
| Allocated squash->done gaps (n=17) | 203-252 | M->B | Per-seat flip lag range; git33 = 244 |

Comparison (same seat's previous subject row, S2:63-66: valid relayed READY, filing->squash 2623 s D->M, squash->done 240 s M->B, filing->payload wall 1028 s D->P): this row's filing->squash is 1610 s (-1013 s), its seat leg is 365 s (-663 s), its flip leg is 244 s (+4 s). The like-for-like flip leg barely moved; what changed is the pre-squash life (shorter seat leg, same batch queue) and the relay (a valid point second last subject cycle, a rejected copied second for the wave263 audited row, and no second at all here). (S5's gate would hold a FIX-after-READY row instead of landing it, `superleader/land_gate.py:110-137`; no such hold is in evidence here.)

## Findings

1. **Squash time and done time are different events, minutes apart, and the brief's window names the wrong one for git.** The tranche-2 window in the allocation (done flips 06:14:37Z-06:16:07Z, B) trails the git squashes (06:11:14Z-06:11:55Z segment, M) by a per-seat lag of 203-252 s, order-preserving across all 17 allocated seats (E9). For this row the gap is 244 s — 13% of its filing->done life. Any "landed at" stamp taken from `done_at` misdates the git landing by ~4 min and bills the hub sweep's queue to the lander or the seat.
2. **No READY second was relayed this cycle, which is cleaner than a copied one and still costs the point.** The allocation gives branch-side payload evidence (P) but no SEEN+READY second, so READY->LANDED is honestly [0, 1610] s (E5). The same seat's predecessor cycle manufactured a precise wrong point from a copied second (3063 s before filing, rejected in S1); wave266's git10/git18 relays failed validation two other ways (S3:204-217). A relay that carries the second *and* is checked `filed < READY < squash` at allocation time (S3's tier V) prevents both failure modes; an absent second at least fails safe into bounds.
3. **The cohort numbers belong to three different universes and must not be pooled.** Allocated done seats n=17 (B), git segment squashes n=18 (M, incl. git12 at 06:11:37Z between git16 and git19, whose done second is not relayed), lander batch n=25 (M). Pooling "17" as the landing window understates the batch and silently drops git12; ranking seats inside a pooled cohort then compares universes, not seats (E8-E9).
4. **The seat leg is short; the queue leg is the wait.** Filed->wall is 365 s (D->P) against wall->squash 1245 s (P->M, 77% of filing->squash), and squash spacing around git33 is 4 s / 2 s (E8). The predecessor subject row on this seat shows the same shape at larger scale (1028 s seat leg, then a batch queue). READY->squash latency at this cadence measures which lander window a row catches, not how fast the seat worked.
5. **The landable chain is provable without a READY second.** Branch (P), add-commit (P), squash (M), the brief-relayed done stamp (B) and the bounded first-try negative (M) are enough to audit the landing; only claim/mirror/pulse, the READY second and LANDED-note seconds are NIC, by the reader's design (S4:102-106 keeps `by`/`note` and drops `at`; SEEN/READY writers at S4:537-538). Rejecting or lacking one second costs a point latency, not the audit.

## Ranked conclusion (first = do first)

| Rank | Lesson | Why it ranks here | Evidence |
|---|---|---|---|
| 1 | **Stamp and report the git squash (M) and the hub done flip (B) as separate legs with tiers, always: never call `done_at` the landing time.** | It is the only error here that misdates every seat in the tranche by 203-252 s while looking precise, and the brief's own window is the done flips, not the squashes. | E6, E7, E9, E11 |
| 2 | **Relay the READY second together with its sha at allocation time and validate `filed < READY < squash` before any point latency is computed — or mark it NIC and report bounds ([0, 1610] s here), never a borrowed second.** | Same-seat history has all three failure shapes: valid point, copied second predating filing, and (now) absent second. Validation at generation kills the first two; bounds handle the third honestly. | E1, E5; S1:1; S2; S3:204-217 |
| 3 | **Reconcile the cohort universe before pooling: allocated done seats (17), git segment squashes (18), lander batch (25) are different sets — name which one each number belongs to, and flag members present in git but absent from the allocation (git12).** | A pooled "17-seat landing" silently drops a landed squash and compares B-universe ranks against M-universe ranks. | E8, E9; S9 |
| 4 | **Attribute the pre-squash wait to lander batch windows before blaming the seat: check payload freeze (D->P seat leg) and first-parent segment membership (M) first.** | This row: 365 s seat leg vs 1245 s queue envelope; 2-4 s squash spacing is lander cadence. | E4, E8; S2, S8 |
| 5 | **Grade first-try bounded: count commits naming the row in `--all`; say "no FIX in evidence", never "no FIX occurred", while hub notes are NIC.** | The in-clone negative is real evidence and worth stating at exactly its strength. | E10; S5 |

## Sources (dated; reference date 2026-12-13; all within 60 d)

| # | Source | Date (UTC) | Class | Used for |
|---|---|---|---|---|
| S1 | `studies/git33-wave263-landing-1212.md`, squash 9dd54a9 | 2026-12-13T06:11:25Z | study (in-repo) | Subject payload quotes (wall :7, CHECK :120, READY :124) — E4-E6; its rejected copied second (:1) — Finding 2 |
| S2 | `studies/git33-wave259-landing-1212.md`, squash 10c1512 | 2026-12-13T05:32:06Z | study (in-repo) | Previous subject row's valid point latency and legs (:63-66), seat leg 1028 s (:67) — comparison, Finding 4 |
| S3 | `studies/git41-wave266-landing-1212.md`, squash 4bc3d9f | 2026-12-13T06:26:07Z | study (in-repo) | Relay-validation failures git10/git18 (:204-217) and tier V form (:45-49) — Finding 2, rank 2 |
| S4 | `burst/supervisor.py`, commit d5cdeba | 2026-12-12T18:03:39Z | code (in-repo) | `notes_of` drops `at` (:102-106); BURST-404 writer (:471-476); SEEN/READY writers (:537-538) — E2, E4, Finding 5 |
| S5 | `superleader/land_gate.py`, commit 2bc5454 | 2026-12-09T13:25:52Z | code (in-repo) | `decide()` FIX-after-READY hold (:110-137) — E10 |
| S6 | `tests/test_fill23_claim_to_land_1210.py`, commit ba08c52 | 2026-12-11T05:41:34Z | test (in-repo) | Row-id filing decode, first 12 digits YYMMDDHHMMSS UTC (:147) — E1, rank 2 |
| S7 | `tools/study_freshness_check.py`, commit 1a4a4c6 | 2026-12-10T19:27:49Z | tool (in-repo) | 60 d freshness limit (`TOOL_LIMIT_DAYS = 60`, :30) — source tally below |
| S8 | `studies/ready-to-landed-latency-1210.md`, commit e5d9399 (Date: 2026-12-10, :3) | 2026-12-11T02:14:11Z | study (in-repo) | Method precedent: READY->LANDED legs must not be pooled — Finding 4 |
| S9 | Neighbour/segment squashes: eb5e510 (git23-wave263) 2026-12-13T06:11:21Z, 44ecf3b (git30-wave263) 2026-12-13T06:11:27Z, 0252f00 (git12-wave263) 2026-12-13T06:11:37Z | 2026-12-13T06:11:21Z / 06:11:27Z / 06:11:37Z | study (in-repo) | Parent/neighbour gaps 4 s / 2 s and the git12 segment member absent from the allocation (E8-E9) |

Tally: S1-S9 = 9 dated sources, all 2026-12-09..2026-12-13 (within 60 d of the 2026-12-13 reference). No external source is needed; no number above comes from outside this repo, the row-id decode, or the brief relays labelled B.

## CHECK

Commands (run on branch `burst/t_261213062239ad943e`):

1. `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave266b-landing-1212.md`
2. `python3 tools/study_freshness_check.py studies/git33-wave266b-landing-1212.md`
3. `python3 -m pytest -q` (whole suite)
4. `git status --porcelain` (only this studies file added; pre-existing `opencode.json` harness edit excluded)

Measured (2026-12-13, this branch, before commit): (1) -> `33` dated lines on the final file (`31` at first measure, before this record was written), exit 0 (Done-when 1 carries >=5). (2) -> `studies/git33-wave266b-landing-1212.md: dated=16 oldest=2026-12-09 reference=2026-12-13`, exit 0. (3) checker run of the whole suite: `5093 passed, 4 skipped, 312 xfailed in 70.05s (0:01:10)`, exit 0, 0 failures. (4) `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, untouched) + `?? studies/git33-wave266b-landing-1212.md` (this file).

## READY

READY: branch `burst/t_261213062239ad943e` @ add-commit `bb3a8a21cc80b3417dd64fa72ef79cb26e6fafd8` (this line amended in only to record that sha, so the landing squash will differ). CHECK: grep dated-lines = 33 on final file (31 at first measure; exit 0); freshness dated=16 oldest=2026-12-09 (exit 0); pytest last line `5093 passed, 4 skipped, 312 xfailed in 70.05s (0:01:10)`.

## FILES

One file: `studies/git33-wave266b-landing-1212.md` (new file; the only change in this commit).
