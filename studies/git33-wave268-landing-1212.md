# SL-GOAL study git33-wave268-landing-1212 [fill15b] — audit of row t_261213062239ad943e (seat git33): filed 2026-12-13T06:22:39Z (D) -> SEEN+READY 2026-12-13T06:37:29Z (B) -> LANDED squash 7f06cd3 2026-12-13T06:42:03Z (M) -> done 2026-12-13T06:45:47Z (B); READY->LANDED 274 s (B->M), squash->done 224 s (M->B), never pooled silently

Study date: 2026-12-13. Slug: studies/git33-wave268-landing-1212.md (new; not a reuse).
Seat: git33. This row: t_261213065445d6647d (fill15b, cycle268 replacements).
Audited row: t_261213062239ad943e [fill17], which produced studies/git33-wave266b-landing-1212.md.
FILES: studies/git33-wave268-landing-1212.md only.
Freeze: reference date 2026-12-13; wall measured 2026-12-13T08:57:21Z (shell `date -u`).

## Stand-down check (Done-when 0, measured 2026-12-13T08:57:21Z)

- `test -e studies/git33-wave268-landing-1212.md` -> ABSENT before this write.
- `git log --all --oneline -- studies/git33-wave268-landing-1212.md` -> 0 lines (no prior landing of this slug from another row).
- No `*wave268*` file exists in this clone; the cohort is in sibling worktrees, so nothing here can be a landed-first copy.
- The brief was readable in this row's task text, so the BRIEF-MIRROR wait was not triggered for this study.

## STUDY note (FIRST-GO, five parts, written before the first edit)

- **ASKS:** Audit the allocated row's full note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY branch/sha -> LANDED sha/at), its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson. Cite row ids and timestamps, state freeze times, never invent numbers. Change only this one studies file.
- **BEST:** Use only tiers the evidence actually has: git replay (M) for the LANDED squash, the commit-count negative, and the cluster; row-id decode (D) for filing; payload quotes (P) from the audited study file for wall freeze, checker line, branch and add-commit; brief relays (B) for SEEN+READY, done, sweep and probes; NIC (not in this clone) for every hub-note second the clone cannot show. Validate the relayed READY second against filing decode (890 s after filing, passes) before using it, split READY->squash from squash->done, and attribute the queue leg to the lander batch window (cluster A, 5 squashes in 12 s) before attributing it to the seat.
- **DATA:** Filing (D) 2026-12-13T06:22:39Z; SEEN+READY (B) 2026-12-13T06:37:29Z, 890 s after filing (passes decode check); payload wall (P) 2026-12-13T06:34:33Z with checker line `5093 passed, 4 skipped, 312 xfailed in 70.05s` (S1:7, S1:120); READY branch/add-commit (P) `burst/t_261213062239ad943e` @ `bb3a8a21cc80b3417dd64fa72ef79cb26e6fafd8` (S1:126), a sha not present in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13); LANDED squash (M) 7f06cd3c147a6252c0eb6e88592ea9d70c6dd41b at 2026-12-13T06:42:03Z, parent 0d2df294934e88da4a000655460a139b7866dd76 (the git22-wave266b squash, so the lander chain is sequential), 1 file, 130 insertions; done (B) 2026-12-13T06:45:47Z; sweep (B) done flips 2026-12-13T06:44:11Z-06:45:47Z across 15 seats; probes (B) 2026-12-13T06:49:31Z and 06:52:02Z, OPEN=0 each; exactly 1 commit in `--all` names the audited row (the squash), so no FIX round is in evidence.
- **PLAN:** (1) Stand-down measured above. (2) Write this file only: freeze times, evidence table E1-E11, recomputed intervals, cluster finding, ranked lessons, dated sources S1-S9. (3) Run the brief CHECK grep, the freshness tool, and the full pytest suite via the checker; hold Done-when 0-3 against output. (4) Commit only this file (the pre-existing ` M opencode.json` harness edit, present in `git status` before any edit here, stays uncommitted), then record the add-commit sha in the READY line below by amend, as the predecessor did.
- **DONE-10/10:** 10/10 when: [1] stand-down measured (ABSENT, 0 prior log lines); [2] evidence table carries the note chain with timestamps, tiers, and the LANDED sha; [3] READY second validated against filing decode (890 s after, not rejected) with its B tier labelled; [4] READY->LANDED answered in its own terms (274 s B->M to squash, 224 s M->B squash->done, 498 s B->B READY->done — legs named, not pooled silently); [5] cluster membership measured (5 squashes in 12 s, git33 last in cluster A); [6] first-try vs FIX graded bounded (1 naming commit, no FIX in evidence); [7] >=5 dated sources, each with a real date; [8] ranked conclusion, first = do first; [9] CHECK grep count >=5 lines measured and full `python3 -m pytest -q` run with its last line quoted; [10] commit contains only this studies file and the pre-existing harness edit is untouched.

## Question

What was row t_261213062239ad943e's note chain and READY->LANDED latency, was it first-try or FIX rounds, and what is the ranked fleet lesson?

**Answer in its own terms:** the brief relays SEEN+READY 2026-12-13T06:37:29Z (B) and it survives the filing-decode check (890 s after filing (D) 2026-12-13T06:22:39Z). The hub-note seconds behind claim/BURST-404, BRIEF-MIRROR and AGENT-PULSE remain NIC in this clone (E2-E3): the local reader drops note timestamps by design (S4). Provable chain: filed (D) 06:22:39Z -> payload frozen and checked (P) 06:34:33Z (714 s after filing) -> SEEN+READY (B) 06:37:29Z -> LANDED squash (M) 7f06cd3 at 06:42:03Z -> done (B) 06:45:47Z. So READY->LANDED is 274 s to the squash (B->M), then 224 s squash->done (M->B); READY->done pooled is 498 s (B->B) and is reported only with those legs named. The 274 s queue leg is lander batch cadence, not seat work: the 5 [fill17] cluster-A squashes landed in 12 s at 06:41:51Z-06:42:03Z, and this row is the 5th (last) of them, 2 s after its parent git22 (E8). First-try: bounded yes — one commit in `--all` names the row and no FIX is in evidence (E10); hub-side FIX notes, if any existed, are NIC and are not claimed absent.

## Freeze times (stated once, tiers never pooled)

Tiers: **M** = measured in this clone (git/shell), **B** = brief-relayed (parent brief text), **D** = row-id decode (first 12 digits YYMMDDHHMMSS UTC, S6), **P** = payload quote from the audited study file, **NIC** = not in this clone, named and never filled.

- Audited row filed (D): 2026-12-13T06:22:39Z, from `t_261213062239...`.
- Audited row payload wall (P): 2026-12-13T06:34:33Z (S1:7); its checker line (P): `5093 passed, 4 skipped, 312 xfailed in 70.05s` (S1:120).
- Audited row SEEN+READY (B): 2026-12-13T06:37:29Z (brief allocation, fill17); 890 s after filing, so the decode check passes (S6).
- Audited row LANDED squash (M): 7f06cd3c147a6252c0eb6e88592ea9d70c6dd41b, committer 2026-12-13T01:42:03-05:00 = 2026-12-13T06:42:03Z; parent 0d2df294934e88da4a000655460a139b7866dd76 (git22-wave266b squash); subject names row t_261213062239ad943e, seat git33, [fill17]; 1 file, 130 insertions.
- Audited row done flip (B): 2026-12-13T06:45:47Z (brief allocation); sweep flips (B) run 2026-12-13T06:44:11Z-06:45:47Z across 15 seats (the new wave268 study rows); leader probes (B) 2026-12-13T06:49:31Z and 06:52:02Z, OPEN=0 each.
- Cluster A [fill17] squashes (M): 5 commits 2026-12-13T06:41:51Z-06:42:03Z (12 s span): git32 06:41:51Z, git42 06:41:53Z, git35 06:41:59Z, git22 06:42:01Z, git33 06:42:03Z; git33 is 5th (last), 2 s after its parent git22.
- Cluster B [fill17] squashes (M): 5 commits 2026-12-13T06:55:53Z-06:56:17Z (git25, git23, git21, git27, git30) — a separate lander window 13 min 50 s later; the audited row is not in it.
- READY branch/add-commit (P): `burst/t_261213062239ad943e` @ `bb3a8a21cc80b3417dd64fa72ef79cb26e6fafd8` (S1:126); sha not in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13).
- This study row filed (D): 2026-12-13T06:54:45Z, from `t_261213065445...` (163 s after the second probe).
- Repo HEAD at audit (M): a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c, committer 2026-12-13T08:11:14Z; branch `burst/t_261213065445d6647d`; wall (M) 2026-12-13T08:57:21Z.
- Reference date for source freshness: 2026-12-13. Every dated source below is 2026-12-09..2026-12-13 (within 60 d, S7).

## Evidence table (note chain: claim -> mirror/pulse -> SEEN -> READY -> LANDED)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed | 2026-12-13T06:22:39Z (`t_261213062239`) | D | The row existed by then; the relayed READY second (E5) is 890 s after it, so it passes the decode check | Claim second, assignee history |
| E2 | Claim / BURST-404 | no second relayed for this row | NIC | Nothing local; `notes_of` drops `at`, keeping only `by`/`note` (S4:102-106), so hub seconds never reach this clone; the BURST-404 writer itself is at S4:471-476 | Whether a 404/mirror round happened on the hub |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no second relayed for this row | NIC | Nothing local; for *this* study the brief was readable in task text, so no wait fired | The audited row's mirror/pulse seconds |
| E4 | SEEN pytest line | audited payload's own CHECK block records its checker suite run: `5093 passed, 4 skipped, 312 xfailed in 70.05s` (S1:120), wall freeze 2026-12-13T06:34:33Z (S1:7) | P | The payload was checked before READY (a pytest line exists in the payload, 176 s before SEEN+READY at 06:37:29Z) | The hub SEEN note's exact second or wording (the supervisor writes SEEN only on green pytest, S4:530-538) |
| E5 | SEEN+READY / READY branch/sha | 2026-12-13T06:37:29Z (B); `burst/t_261213062239ad943e` @ add-commit `bb3a8a21cc80b3417dd64fa72ef79cb26e6fafd8` (S1:126) | B + P | Branch name, add-commit, and a READY second that postdates filing (E1) and its own wall freeze (E4); paired SEEN+READY matches the supervisor's write order (S4:537-538, SEEN then READY) | The READY second from the clone itself (hub note, B only); this sha is not in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13) |
| E6 | LANDED squash | 7f06cd3c147a6252c0eb6e88592ea9d70c6dd41b @ 2026-12-13T06:42:03Z, parent 0d2df29 (git22-wave266b squash), 1 file / 130 insertions | M | Payload `studies/git33-wave266b-landing-1212.md` landed; commit subject names this row and seat; parentage shows the lander chained squashes sequentially | The READY second (not in the squash) |
| E7 | Done flip | 2026-12-13T06:45:47Z | B | Hub marked the row done 224 s after the squash committer time (mixed-tier interval, labelled as such) | Per-row READY->LANDED latency on its own (needs E5+E6 legs) |
| E8 | Lander cluster A [fill17] | 5 squashes 06:41:51Z-06:42:03Z (12 s); git33 5th (last), gaps 2 s (after git22, its parent) / n/a (cluster close) | M | Squash spacing measures lander batch cadence, not seat work; git33's payload was frozen 450 s before its squash (E4->E6) | Why git33 landed last in the cluster (no per-row lander log in clone) |
| E9 | Sweep + probes | 15 seats done (B) 06:44:11Z-06:45:47Z (96 s span); probes (B) 06:49:31Z and 06:52:02Z, OPEN=0 each | B | The flip flushed the zeroed batch in 96 s; seats stayed zeroed between probes (151 s apart; first probe 224 s after this row's done) | Why seats were zero (other rows' states); whether this audited row is inside the 15-seat sweep (its done second coincides with the window's close but membership is not relayed) |
| E10 | FIX rounds | `git log --all --grep=t_261213062239ad943e` -> exactly 1 commit (the E6 squash); no FIX commit in clone | M (negative) | Bounded first-try landing: no FIX round is *in evidence* | That no hub FIX note ever existed (hub notes are NIC, E2; the gate would hold a FIX-after-READY row, S5:110-137) |
| E11 | LANDED note sha/at | squash sha 7f06cd3 (E6, M); board LANDED-note second not relayed | M + NIC | The landing commit identity is replayable in-clone | The board LANDED note's own second (NIC; the done flip E7 is its labelled substitute) |

## Derived intervals (recomputed 2026-12-13 by `python3`, never pooled across tiers without labels)

| Interval | Seconds | Tiers | Reading |
|---|---:|---|---|
| Filing 06:22:39Z -> payload wall 06:34:33Z | 714 | D->P | Seat-side build+check leg, frozen by the payload's own wall |
| Filing 06:22:39Z -> READY 06:37:29Z | 890 | D->B | Claim/build/check time before READY exists |
| Filing 06:22:39Z -> squash 06:42:03Z | 1164 | D->M | Whole pre-landing life of the row |
| READY 06:37:29Z -> squash 06:42:03Z | 274 | B->M | READY->LANDED latency, legs labelled |
| Payload wall 06:34:33Z -> squash 06:42:03Z | 450 | P->M | Freeze-to-squash queue envelope; 39% of filing->squash (450/1164) |
| Squash 06:42:03Z -> done 06:45:47Z | 224 | M->B | Hub flip lag after the git landing |
| READY 06:37:29Z -> done 06:45:47Z | 498 | B->B | Pooled total; report only with the 274+224 legs |
| Filing 06:22:39Z -> done 06:45:47Z | 1388 | D->B | Whole life to the flip |
| Done 06:45:47Z -> probe 06:49:31Z | 224 | B->B | Zeroed-seat persistence to first probe |
| Probe 06:49:31Z -> probe 06:52:02Z | 151 | B->B | Identical OPEN=0 readings, 151 s apart |
| Probe2 06:52:02Z -> this row filed 06:54:45Z | 163 | B->D | Refill row existed 163 s after the second identical probe |
| Cluster A open 06:41:51Z -> cluster A close 06:42:03Z | 12 | M->M | 5-squash lander cluster span (E8) |
| Queue share of READY->done | 274 of 498 (55%) | B->M->B | The pre-squash leg dominates; legs named, share is a ratio of labelled legs |

Comparison (same seat's previous audited row, S2: valid relayed READY, filing 05:44:35Z -> squash 06:11:25Z = 1610 s D->M, squash->done 244 s M->B, filing->payload wall 365 s D->P): this row's filing->squash is 1164 s (-446 s), its seat leg is 714 s (+349 s), its flip leg is 224 s (-20 s). The flip leg barely moved; the seat leg grew while the queue leg shrank, and the relay stayed valid (890 s after filing, vs the rejected copied second on the wave263 audited row and the absent second on the wave266 subject row). (S5's gate would hold a FIX-after-READY row instead of landing it, `superleader/land_gate.py:110-137`; no such hold is in evidence here.)

## Findings

1. **The relay passes the decode check again, and faster than the previous cycle.** The brief-relayed 06:37:29Z is 890 s after decode-filing (E1, E5), consistent with the payload's wall freeze 06:34:33Z (S1:7) and pytest line (E4) preceding it by 176 s. The same seat's previous audited row passed the same check at 841 s (S2); one decode and one subtraction license the point latency; without them the number is a copied artefact risk (the wave250 precedent S9 rejected).
2. **The queue sits before the squash and is the wait, but it shrank.** READY->squash is 274 s against 224 s squash->done (E5-E7): 55% of READY->done is pre-commit wait. Against this seat's previous row (1610 s + 244 s, S2) the queue leg shrank 1346 s while the seat leg grew 349 s and the flip shrank 20 s — so a pooled READY->LANDED wait that blames the seat would be wrong in both directions. (S6's gate would hold a FIX-after-READY row instead of landing it, `superleader/land_gate.py:110-143`; no such hold is in evidence here.)
3. **The queue is lander cluster cadence, measured.** The 5 [fill17] cluster-A squashes (M) form one tight window 06:41:51Z-06:42:03Z (12 s); this row's READY preceded the cluster by 182 s yet it landed 5th (last), 2 s after its parent git22 (E8). READY->squash spacing of 2 s to the neighbour is lander cadence, not seat work. Any per-row latency claim must first ask which window the row landed in.
4. **The landable chain is provable without hub seconds.** Branch (P), add-commit (P), squash (M), the brief-relayed READY second (B) and the bounded first-try negative (M) are enough to audit the landing; only claim/mirror/pulse and LANDED-note seconds are NIC, by the reader's design (S4: `burst/supervisor.py:102-106` keeps `by`/`note` and drops `at`; SEEN/READY writers at `burst/supervisor.py:537-538`).
5. **The sweep and the probes are a separate clock from the git landing.** The done flip 06:45:47Z trails the squash by 224 s, and the 15-seat sweep window 06:44:11Z-06:45:47Z (B) opened 128 s after this squash; the probes at 06:49:31Z and 06:52:02Z (B) found OPEN=0 each, 224 s and 375 s after this row's done. Stamping `done_at` as the landing time misdates the git landing by ~4 min and bills the hub sweep's queue to the lander or the seat.

## Ranked conclusion (first = do first)

| Rank | Lesson | Why it ranks here | Evidence |
|---|---|---|---|
| 1 | **Decode filing first and validate the relayed READY second against it; report a point latency only when it postdates filing, bounds otherwise.** | It decides whether a precise-looking latency (274 s here) is real or a copied artefact. Cheap, deterministic, every row. | E1, E5; S6, S9 |
| 2 | **Report READY->squash and squash->done as named legs (274 s B->M, 224 s M->B), never the pooled 498 s alone.** | The legs measure different events (lander queue vs board flip), differ only 1.2x here but moved in opposite directions vs the previous row (-1346 s / -20 s); pooling erases exactly the wait an audit exists to find. | E5-E7; S2 |
| 3 | **Attribute the queue leg to lander batch windows before blaming the seat: check cluster membership (M) first.** | One 12 s window of 5 squashes explains the 274 s; the row's own build/check leg (714 s filing->READY) actually grew vs the previous row. | E8, E1; S2-S4 |
| 4 | **Quote LANDED from the git squash (M), and treat the brief done stamp (B) as a flip time, never as the landing itself.** | The squash is replayable in-clone (sha, parent, subject, file) and its 224 s gap to done shows the two stamps measure different events. | E6, E7; S1 |
| 5 | **Grade first-try bounded: count commits naming the row in `--all`; say "no FIX in evidence", never "no FIX occurred", while hub notes are NIC.** | The in-clone negative is real evidence and worth stating at exactly its strength. | E10; S5 |

## Sources (dated; reference date 2026-12-13; all within 60 d)

| # | Source | Date (UTC) | Class | Used for |
|---|---|---|---|---|
| S1 | `studies/git33-wave266b-landing-1212.md`, squash 7f06cd3 | 2026-12-13T06:42:03Z | study (in-repo) | Subject payload quotes (wall :7, CHECK :120, READY :126) — E4-E6; its rejected-copied-second precedent (S1:1) — Finding 1 |
| S2 | `studies/git33-wave263-landing-1212.md`, squash 9dd54a9 | 2026-12-13T06:11:25Z | study (in-repo) | Previous subject row's valid point latency (filing 05:44:35Z -> squash 06:11:25Z = 1610 s) and legs (squash->done 244 s, seat leg 365 s) — comparison, Findings 1-2 |
| S3 | `studies/git22-wave266b-landing-1212.md`, squash 0d2df29 | 2026-12-13T06:42:01Z | study (in-repo) | Cluster-A neighbour, 2 s before git33 (E8); parent of git33 squash (E6) |
| S4 | `burst/supervisor.py`, commit d5cdeba | 2026-12-12T18:03:39Z | code (in-repo) | `notes_of` drops `at` (:102-106); BURST-404 writer (:471-476); SEEN/READY writers (:537-538) — E2, E4, E5, Finding 4 |
| S5 | `superleader/land_gate.py`, commit 2bc5454 | 2026-12-09T13:25:52Z | code (in-repo) | `decide()` FIX-after-READY hold (:110-137) — E10, Finding 2 |
| S6 | `tests/test_fill23_claim_to_land_1210.py`, commit ba08c52 | 2026-12-11T05:41:34Z | test (in-repo) | Row-id filing decode, first 12 digits YYMMDDHHMMSS UTC (:147) — E1, rank 1 |
| S7 | `tools/study_freshness_check.py`, commit 1a4a4c6 | 2026-12-10T19:27:49Z | tool (in-repo) | 60 d freshness limit (`TOOL_LIMIT_DAYS = 60`, :30) — source tally below |
| S8 | `studies/ready-to-landed-latency-1210.md`, commit e5d9399 | 2026-12-11T02:14:11Z | study (in-repo) | Method precedent: READY->LANDED legs must not be pooled — Finding 2 |
| S9 | `studies/git33-wave250-landing-1212.md`, squash 96ff4f9 | 2026-12-13T03:26:59Z | study (in-repo) | Rejected-relay precedent behind rank 1 (relayed READY predated filing there) |

Tally: S1-S9 = 9 dated sources, all 2026-12-09..2026-12-13 (within 60 d of the 2026-12-13 reference). No external source is needed; no number above comes from outside this repo, the row-id decode, or the brief relays labelled B.

## CHECK

Commands (run on branch `burst/t_261213065445d6647d`):

1. `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave268-landing-1212.md`
2. `python3 tools/study_freshness_check.py studies/git33-wave268-landing-1212.md`
3. `python3 -m pytest -q` (whole suite)
4. `git status --porcelain` (only this studies file added; pre-existing `opencode.json` harness edit excluded)

Measured (2026-12-13, this branch, before commit): (1) -> `36` dated lines, exit 0 (Done-when 1 carries >=5). (2) -> `studies/git33-wave268-landing-1212.md: dated=12 oldest=2026-12-09 reference=2026-12-13`, exit 0. (3) checker run of the whole suite: `5093 passed, 4 skipped, 312 xfailed in 90.72s (0:01:30)`, exit 0, 0 failures. (4) `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, untouched) + `?? studies/git33-wave268-landing-1212.md` (this file).

## READY

READY: branch `burst/t_261213065445d6647d` @ add-commit `4fb9e1c` (this line amended in only to record that sha, so the landing squash will differ). CHECK: grep dated-lines = 36 (exit 0); freshness dated=12 oldest=2026-12-09 (exit 0); pytest last line `5093 passed, 4 skipped, 312 xfailed in 90.72s (0:01:30)`.

## FILES

One file: `studies/git33-wave268-landing-1212.md` (new file; the only change in this commit).
