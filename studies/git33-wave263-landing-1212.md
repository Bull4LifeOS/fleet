# SL-GOAL study git33-wave263-landing-1212 [fill22c] — audit of row t_261213044735117407 (seat git33): filed 2026-12-13T04:47:35Z (D) -> brief-relayed SEEN+READY 2026-12-13T03:56:32Z (B, rejected: 3063 s before filing, it is the predecessor row's second) -> wave259 squash 10c1512 2026-12-13T05:32:06Z (M) -> done 2026-12-13T05:37:29Z (B); own READY second NIC, READY->LANDED answered as bounds [0, 2671] s (D->M), never a point

Study date: 2026-12-13. Slug: studies/git33-wave263-landing-1212.md (new; not a reuse).
Seat: git33. This row: t_261213054435982fe8 (fill22c, cycle263 replacements).
Audited row: t_261213044735117407 [fill25], which produced studies/git33-wave259-landing-1212.md.
FILES: studies/git33-wave263-landing-1212.md only.
Freeze: reference date 2026-12-13; wall measured 2026-12-13T05:50:40Z (shell `date -u`).

## Stand-down check (Done-when 0, measured 2026-12-13T05:50:40Z)

- `test -e studies/git33-wave263-landing-1212.md` -> ABSENT before this write (the red state: no file to audit-check yet).
- `git log --all --oneline -- studies/git33-wave263-landing-1212.md` -> 0 lines (no prior landing of this slug from another row).
- No `*wave263*` file exists in this clone; the cohort is in sibling worktrees, so nothing here can be a landed-first copy.
- The brief was readable in this row's task text, so the BRIEF-MIRROR wait was not triggered for this study.

## STUDY note (FIRST-GO, five parts, written before the first edit)

- **ASKS:** Audit the allocated row's full note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY branch/sha -> LANDED sha/at), its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson. Cite row ids and timestamps, state freeze times, never invent numbers. Change only this one studies file.
- **BEST:** Use only tiers the evidence actually has: git replay (M) for the LANDED squash, the commit-count negative, and the first-parent cohort; row-id decode (D) for filing; payload quotes (P) for the audited study's own SEEN/READY/CHECK lines; brief relays (B) for done/probe/sweep stamps; NIC (not in this clone) for every hub-note second the clone cannot show. Validate the relayed READY second against filing decode before using it — and when it fails (as it does here, for the second cycle running on this seat), report bounds from filing, never a point latency built on a copied second.
- **DATA:** Filing (D) 2026-12-13T04:47:35Z; brief SEEN+READY relay (B) 2026-12-13T03:56:32Z rejected — 3063 s before filing, and it is the predecessor subject row t_2612130342317024d2's own SEEN+READY second (S1:1, S1:51: 841 s after that row's filing, tag [fill23], which the relay also carried); LANDED squash (M) 10c151233738519ffb71a7075a5345a2ffae665a at 2026-12-13T05:32:06Z, parent c1b461fbd9c1070541b0722467f37f2d61e913c8 (the git30-wave259b squash, so the lander chain is sequential), 1 file / 127 insertions; done (B) 2026-12-13T05:37:29Z; READY branch/add-commit (P) `burst/t_261213044735117407` @ `017aeb2cf3314c851d36472adf6f6de4fc908d9d`, a sha not present in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13); exactly 1 commit in `--all` names the audited row (the squash), so no FIX round is in evidence. `tools/test_study_door.py` does not exist in this clone (measured 2026-12-13: `ls tools/` -> only `study_freshness_check.py`), so this in-file note is the FIRST-GO record, as on the predecessor rows.
- **PLAN:** (1) Stand-down measured above. (2) Write this file only: freeze times, evidence table E1-E11, recomputed intervals with the rejected relay shown as an artefact, cohort cluster finding, ranked lessons, dated sources S1-S9. (3) Run the brief CHECK grep, the freshness tool, and the full pytest suite via the checker; hold Done-when 0-3 against output. (4) Commit only this file (the pre-existing ` M opencode.json` harness edit, present in `git status` before any edit here, stays uncommitted), then record the add-commit sha in the READY line below by amend, as the predecessor did.
- **DONE-10/10:** 10/10 when: [1] stand-down measured (ABSENT, 0 prior log lines); [2] evidence table carries the note chain with timestamps, tiers, and the LANDED sha; [3] the impossible relayed second is named and rejected with its arithmetic (3063 s before filing), not used; [4] READY->LANDED answered in its own terms (own second NIC; bounds [0, 2671] s D->M to squash, 323 s M->B squash->done, 2994 s D->B filing->done — legs named, not pooled silently into a point); [5] first-try vs FIX graded bounded (1 naming commit, no FIX in evidence); [6] >=5 dated sources, each with a real date; [7] ranked conclusion, first = do first; [8] CHECK grep count >=5 lines measured; [9] full `python3 -m pytest -q` run by the checker with its last line quoted; [10] commit contains only this studies file and the pre-existing harness edit is untouched.

## Question

What was row t_261213044735117407's note chain and READY->LANDED latency, was it first-try or FIX rounds, and what is the ranked fleet lesson?

**Answer in its own terms:** the brief relays SEEN+READY 2026-12-13T03:56:32Z (B) for this row, and the decode check rejects it: the row's filing decode is 2026-12-13T04:47:35Z (D), so the relayed second is 3063 s *before* the row existed. That second is provably the predecessor subject row's (t_2612130342317024d2, [fill23]: filed 03:42:31Z (D), SEEN+READY 03:56:32Z (B), 841 s after filing — S1:1, S1:35, S1:51); the wave263 allocation even carried that row's [fill23] tag, while the audited row is [fill25] (its squash subject). This is the same copied-relay fault the wave250 audit on this seat rejected (S3), recurring one cycle later. The row's own READY second is therefore NIC: the payload quotes its READY branch/add-commit and a completed checker run (E4-E5, P), but no valid second survives. Provable chain: filed (D) 04:47:35Z -> READY (P, second NIC) -> LANDED squash (M) 10c1512 at 05:32:06Z -> done (B) 05:37:29Z. So READY->LANDED is bounded, not pointed: [0, 2671] s to the squash (filing->squash is the outer bound), then 323 s squash->done (M->B); filing->done pooled is 2994 s (D->B) and is reported only with those legs named. The squash sits 17th in an 18-seat first-parent lander cluster spanning 376 s (E8), so the pre-squash wait is lander batch cadence measured in-clone, not seat work. First-try: bounded yes — one commit in `--all` names the row and no FIX is in evidence (E10); hub-side FIX notes, if any existed, are NIC and are not claimed absent.

## Freeze times (stated once, tiers never pooled)

Tiers: **M** = measured in this clone (git/shell), **B** = brief-relayed (parent brief text), **D** = row-id decode (first 12 digits YYMMDDHHMMSS UTC, S6), **P** = payload quote from the audited study file, **NIC** = not in this clone, named and never filled.

- Audited row filed (D): 2026-12-13T04:47:35Z, from `t_261213044735...`.
- Audited row SEEN+READY relay (B, **rejected**): 2026-12-13T03:56:32Z (brief allocation, tagged [fill23]); 3063 s before filing, so the decode check fails (S6). It is the predecessor subject row's second (S1:51), 841 s after that row's filing (S1:35).
- Audited row LANDED squash (M): 10c151233738519ffb71a7075a5345a2ffae665a, committer 2026-12-13T00:32:06-05:00 = 2026-12-13T05:32:06Z; parent c1b461fbd9c1070541b0722467f37f2d61e913c8 (git30-wave259b squash); subject names row t_261213044735117407, seat git33, [fill25]; 1 file, 127 insertions.
- Audited row done flip (B): 2026-12-13T05:37:29Z (brief allocation); wave263 sweep flips (B) run 2026-12-13T05:34:45Z-05:37:33Z across the 22 zeroed seats; leader probes (B) 2026-12-13T05:38:20Z and 05:41:04Z, OPEN=0 each.
- Cohort wave259 first-parent squashes (M): 19 commits on the first-parent chain from HEAD; singleton git21 at 05:11:55Z, then a main cluster of 18 seats 2026-12-13T05:26:03Z-05:32:19Z (376 s span, 848 s after the singleton); git33 is 17th in the main cluster, 363 s after it opened, 25 s after git30-wave259b (05:31:41Z, also its squash parent) and 13 s before git24-wave259b (05:32:19Z).
- This study row filed (D): 2026-12-13T05:44:35Z, from `t_261213054435...`.
- Repo HEAD at audit (M): 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a, committer 2026-12-13T00:46:54-05:00 = 2026-12-13T05:46:54Z; branch `burst/t_261213054435982fe8`; wall (M) 2026-12-13T05:50:40Z.
- Reference date for source freshness: 2026-12-13. Every dated source below is 2026-12-09..2026-12-13 (within 60 d, S7).

## Evidence table (note chain: claim -> mirror/pulse -> SEEN -> READY -> LANDED)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed | 2026-12-13T04:47:35Z (`t_261213044735`) | D | The row existed by then; any READY second earlier than this is impossible, which is what rejects E5's relay | Claim second, assignee history |
| E2 | Claim / BURST-404 | no second relayed for this row | NIC | Nothing local; `notes_of` drops `at` (S4), so hub seconds never reach this clone | Whether a 404/mirror round happened on the hub |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no second relayed for this row | NIC | Nothing local; for *this* study the brief was readable in task text, so no wait fired | The audited row's mirror/pulse seconds |
| E4 | SEEN pytest line | audited payload's own CHECK block records its checker suite run before its add-commit: `5093 passed, 4 skipped, 312 xfailed in 147.60s` (S1:119), wall freeze 2026-12-13T05:04:43Z (S1:7) | P | The payload was checked before READY (a pytest line exists in the payload) | The hub SEEN note's exact second or wording |
| E5 | SEEN+READY / READY branch/sha | relayed second 2026-12-13T03:56:32Z (B, **rejected**, see E1); `burst/t_261213044735117407` @ add-commit `017aeb2cf3314c851d36472adf6f6de4fc908d9d` (S1:123) | B rejected + P | Branch name and add-commit; the relayed second is the predecessor subject row's own (S1:1, S1:51), carried with its [fill23] tag into a [fill25] row's allocation | The READY second from the clone or the relay (hub note, NIC); this sha is not in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13) |
| E6 | LANDED squash | 10c151233738519ffb71a7075a5345a2ffae665a @ 2026-12-13T05:32:06Z, parent c1b461fbd (git30-wave259b squash), 1 file / 127 insertions | M | Payload `studies/git33-wave259-landing-1212.md` landed; commit subject names this row and seat; parentage shows the lander chained squashes sequentially | The READY second (not in the squash) |
| E7 | Done flip | 2026-12-13T05:37:29Z | B | Hub marked the row done 323 s after the squash committer time (mixed-tier interval, labelled as such) | Per-row READY->LANDED latency on its own (needs E5+E6 legs) |
| E8 | Cohort wave259 first-parent | 19 squashes (M): singleton 05:11:55Z (git21), main cluster 05:26:03Z-05:32:19Z (n=18, 376 s span, 848 s gap); git33 17th in main cluster, 363 s after it opened, gaps 25 s (after git30) / 13 s (before git24) | M | Squash spacing measures lander batch windows, not seat work; git33's squash is chained directly on git30's (E6) | Why any given seat landed where it did in the window (no per-row lander log in clone) |
| E9 | Wave263 sweep + probes | 22 seats done (B) 05:34:45Z-05:37:33Z (168 s span); probes (B) 05:38:20Z and 05:41:04Z, OPEN=0 each | B | The sweep flushed the zeroed batch in 168 s; seats stayed zeroed between probes (164 s apart; first probe 51 s after this row's done) | Why seats were zero (other rows' states) |
| E10 | FIX rounds | `git log --all --grep=t_261213044735117407` -> exactly 1 commit (the E6 squash); no FIX commit in clone | M (negative) | Bounded first-try landing: no FIX round is *in evidence* | That no hub FIX note ever existed (hub notes are NIC, E2) |
| E11 | LANDED note sha/at | squash sha 10c1512 (E6, M); board LANDED-note second not relayed | M + NIC | The landing commit identity is replayable in-clone | The board LANDED note's own second (NIC; the done flip E7 is its labelled substitute) |

## Derived intervals (recomputed 2026-12-13 by `python3`, never pooled across tiers without labels)

| Interval | Seconds | Tiers | Reading |
|---|---:|---|---|
| Filing 04:47:35Z -> squash 05:32:06Z | 2671 | D->M | Outer bound for READY->LANDED; the row's whole pre-landing life |
| READY (NIC) -> squash | [0, 2671] | NIC->M | Bounded only: own READY second is NIC after E5's relay is rejected |
| Squash 05:32:06Z -> done 05:37:29Z | 323 | M->B | Flip lag after the squash commit |
| Filing 04:47:35Z -> done 05:37:29Z | 2994 | D->B | Whole life to the flip; report only with the 2671+323 legs |
| Filing 04:47:35Z -> payload wall 05:04:43Z | 1028 | D->P | Payload written and frozen by then (S1:7) |
| Payload wall 05:04:43Z -> squash 05:32:06Z | 1643 | P->M | Freeze-to-squash leg; an upper envelope for the queue leg, not a READY point |
| Relayed 03:56:32Z -> filing 04:47:35Z | -3063 | B->D | Negative: the relay predates filing, so any latency from it is an artefact |
| Relayed 03:56:32Z -> squash (rejected) | 5734 | B->M | Artefact of E5; computed only to show what must not be reported |
| Relayed 03:56:32Z -> done (rejected) | 6057 | B->B | Artefact of E5; the pooled number the allocation invites and arithmetic forbids |
| Done 05:37:29Z -> probe 05:38:20Z | 51 | B->B | Zeroed-seat persistence to first probe |
| Probe 05:38:20Z -> probe 05:41:04Z | 164 | B->B | Identical OPEN=0 readings, 164 s apart |
| Cluster open 05:26:03Z -> git33 squash 05:32:06Z | 363 | M->M | Position of this squash inside the lander window (E8) |

Comparison (predecessor subject row, S1:63-68): filing->squash 2623 s, squash->done 240 s, filing->done 2863 s, with a valid point READY. This row: filing->squash 2671 s (+48 s), squash->done 323 s (+83 s), filing->done 2994 s (+131 s). The like-for-like legs barely moved; what changed is the relay — last cycle it carried this row's own valid second, this cycle it carried the predecessor's. (S5's gate would hold a FIX-after-READY row instead of landing it, `superleader/land_gate.py:110-137`; no such hold is in evidence here.)

## Findings

1. **The copied-relay fault recurred, one cycle later, on the same seat.** The wave263 allocation relays SEEN+READY 03:56:32Z [fill23] for row t_261213044735117407. That second and tag belong to the predecessor subject row t_2612130342317024d2 (S1:1, S1:51), for which they are valid (841 s after its filing). For the audited [fill25] row it predates filing by 3063 s (E1, E5). The wave250 audit on this seat rejected the identical pattern (S3: a predecessor subject row's second copied into the allocation, 1465 s before filing) — so the fault is in the allocation generator's per-seat carry-over, not in this row, and it survived a documented rejection because nothing re-checks the relay at allocation time.
2. **With the relay rejected, READY->LANDED is honestly a bound, and the bound is still informative.** Filing->squash is 2671 s (D->M) against the predecessor's 2623 s, and squash->done is 323 s against 240 s (E6-E7): the legs moved +48 s and +83 s. The payload's own wall (05:04:43Z, P) with its completed checker line (E4) shows the seat-side work was frozen 1643 s before the squash — the wait after the payload existed is lander queue, and E8 shows exactly whose queue: an 18-seat window.
3. **The queue is lander batch windows, measured again.** The 19 first-parent wave259 squashes (M) are a singleton at 05:11:55Z and an 18-seat cluster 05:26:03Z-05:32:19Z, 848 s apart (E8). This row landed 17th in the main cluster, chained on git30's squash (E6), 25 s behind it and 13 s ahead of git24. READY->squash spacing at this cadence measures the lander's sequential replay, not seat effort; any per-row latency claim must first ask which window the row landed in — and only a valid READY second can ask it at point resolution.
4. **The landable chain is provable without the rejected second.** Branch (P), add-commit (P), squash (M), the brief-relayed done stamp (B) and the bounded first-try negative (M) are enough to audit the landing; only claim/mirror/pulse, the READY second and LANDED-note seconds are NIC, by the reader's design (S4: `burst/supervisor.py:102-106` keeps `by`/`note` and drops `at`; SEEN/READY writers at `burst/supervisor.py:537-538`). Rejecting one copied second costs a point latency, not the audit.

## Ranked conclusion (first = do first)

| Rank | Lesson | Why it ranks here | Evidence |
|---|---|---|---|
| 1 | **Decode filing first and reject any relayed READY second earlier than filing — at allocation time, not audit time: a relay generated per seat will otherwise carry the predecessor subject row's second and tag into the next cycle.** | It is the only error here that manufactures a precise-looking wrong number (5734 s / 6057 s) from a copied relay, and it recurred after a documented rejection (S3) proved the audit alone does not stop it. One decode and one subtraction at generation time kill it. | E1, E5; S1:1,51; S3, S6 |
| 2 | **When the row's own READY second is NIC or rejected, report bounds from filing ([0, 2671] s to squash), never a point latency borrowed from another row's second.** | The bounds still separate seat time from queue time (payload frozen 1028 s after filing, P->D) without inventing a second the clone cannot show. | E1, E4-E6; S3 |
| 3 | **Report filing->squash and squash->done as named legs (2671 s D->M, 323 s M->B), never the pooled 2994 s alone.** | The legs measure different events (pre-landing life vs board flip) and the pooled total hides which one moved (+48 s vs +83 s vs the predecessor). | E6, E7; S1 |
| 4 | **Attribute the pre-squash wait to lander batch windows before blaming the seat: check first-parent cluster membership (M) first.** | One 376 s window of 18 seats explains this row's position; its own payload was frozen 1643 s before its squash. | E8, E4; S9 |
| 5 | **Grade first-try bounded: count commits naming the row in `--all`; say "no FIX in evidence", never "no FIX occurred", while hub notes are NIC.** | The in-clone negative is real evidence and worth stating at exactly its strength. | E10; S5 |

## Sources (dated; reference date 2026-12-13; all within 60 d)

| # | Source | Date (UTC) | Class | Used for |
|---|---|---|---|---|
| S1 | `studies/git33-wave259-landing-1212.md`, squash 10c1512 | 2026-12-13T05:32:06Z | study (in-repo) | E4-E6 payload quotes (wall :7, CHECK :119, READY :123); predecessor second 03:56:32Z (:1, :35, :51) and its legs (2623+240, :63-68) — E5 rejection, rank 1 |
| S2 | `studies/git33-wave255-landing-1212.md`, squash ad849b2 | 2026-12-13T04:26:14Z | study (in-repo) | Predecessor subject row t_2612130342317024d2's landing (filed 03:42:31Z -> SEEN+READY 03:56:32Z) — the true owner of the relayed second |
| S3 | `studies/git33-wave250-landing-1212.md`, squash 96ff4f9 | 2026-12-13T03:26:59Z | study (in-repo) | Same-fault precedent: predecessor subject row's second copied into the allocation, rejected there 1465 s before filing (its :1, :20) — Finding 1, rank 1 |
| S4 | `burst/supervisor.py`, commit d5cdeba | 2026-12-12T18:03:39Z | code (in-repo) | `notes_of` drops `at` (:102-106); SEEN/READY note writers (:537-538) — E2, E5, Finding 4 |
| S5 | `superleader/land_gate.py`, commit 2bc5454 | 2026-12-09T13:25:52Z | code (in-repo) | `decide()` FIX-after-READY hold (:110-137) — Finding 2 comparison, E10 |
| S6 | `tests/test_fill23_claim_to_land_1210.py`, commit ba08c52 | 2026-12-11T05:41:34Z | test (in-repo) | Row-id filing decode, first 12 digits YYMMDDHHMMSS UTC (:147-149) — E1, rank 1 |
| S7 | `tools/study_freshness_check.py`, commit 1a4a4c6 | 2026-12-10T19:27:49Z | tool (in-repo) | 60 d freshness limit (`TOOL_LIMIT_DAYS = 60`, :30) — source tally below |
| S8 | `skills/superleader/references/loop.md`, commit 4b5d5ae | 2026-12-13T02:26:54Z | method (in-repo) | FIRST-GO five-part STUDY note form (ASKS/BEST/DATA/PLAN/DONE-10/10) — STUDY note above; `tools/test_study_door.py` absent in this clone (measured) |
| S9 | Cohort squashes c1b461fbd (git30-wave259b) 2026-12-13T05:31:41Z and 16f4ea083 (git24-wave259b) 2026-12-13T05:32:19Z, first-parent from HEAD 068963b | 2026-12-13T05:31:41Z / 05:32:19Z | study (in-repo) | Neighbour gaps 25 s / 13 s and E6 parentage (E8, Finding 3) |

Tally: S1-S9 = 9 dated sources, all 2026-12-09..2026-12-13 (within 60 d of the 2026-12-13 reference). No external source is needed; no number above comes from outside this repo, the row-id decode, or the brief relays labelled B.

## CHECK

Commands (run on branch `burst/t_261213054435982fe8`):

1. `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave263-landing-1212.md`
2. `python3 tools/study_freshness_check.py studies/git33-wave263-landing-1212.md`
3. `python3 -m pytest -q` (whole suite)
4. `git status --porcelain` (only this studies file added; pre-existing `opencode.json` harness edit excluded)

Measured (2026-12-13, this branch, before commit): (1) -> `33` dated lines on the final file (`31` at first measure, before this record was written), exit 0 (Done-when 1 carries >=5). (2) -> `studies/git33-wave263-landing-1212.md: dated=14 oldest=2026-12-09 reference=2026-12-13`, exit 0. (3) checker run of the whole suite: `5093 passed, 4 skipped, 312 xfailed in 69.74s (0:01:09)`, exit 0, 0 failures. (4) `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, untouched) + `?? studies/git33-wave263-landing-1212.md` (this file).

## READY

READY: branch `burst/t_261213054435982fe8` @ add-commit `f2421f949e4a75700f299c50c589dfe2b7a961a2` (1 file, 128 insertions; this line amended in only to record that sha, so the landing squash will differ). CHECK: grep dated-lines = 33 on final file (31 at first measure; exit 0); freshness dated=14 oldest=2026-12-09 (exit 0); pytest last line `5093 passed, 4 skipped, 312 xfailed in 69.74s (0:01:09)`.

## FILES

One file: `studies/git33-wave263-landing-1212.md` (new file; the only change in this commit).
