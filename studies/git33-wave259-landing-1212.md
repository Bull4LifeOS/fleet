# SL-GOAL study git33-wave259-landing-1212 [fill25] — audit of row t_2612130342317024d2 (seat git33): filed 2026-12-13T03:42:31Z (D) -> SEEN+READY 2026-12-13T03:56:32Z (B) -> wave255 squash ad849b2 2026-12-13T04:26:14Z (M) -> done 2026-12-13T04:30:14Z (B); READY->LANDED (squash) 1782 s (B->M, tiers labelled, never pooled silently)

Study date: 2026-12-13. Slug: studies/git33-wave259-landing-1212.md (new; not a reuse).
Seat: git33. This row: t_261213044735117407 (fill25, cycle259 replacements).
Audited row: t_2612130342317024d2 [fill23], which produced studies/git33-wave255-landing-1212.md.
FILES: studies/git33-wave259-landing-1212.md only.
Freeze: reference date 2026-12-13; wall measured 2026-12-13T05:04:43Z (shell `date -u`).

## Stand-down check (Done-when 0, measured 2026-12-13T05:04:43Z)

- `test -e studies/git33-wave259-landing-1212.md` -> ABSENT before this write.
- `git log --all --oneline -- studies/git33-wave259-landing-1212.md` -> 0 lines (no prior landing of this slug from another row).
- No `*wave259*` file exists in this clone; the cohort is in sibling worktrees, so nothing here can be a landed-first copy.
- The brief was readable in this row's task text, so the BRIEF-MIRROR wait was not triggered for this study.

## STUDY note (FIRST-GO, five parts, written before the first edit)

- **ASKS:** Audit the allocated row's full note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY branch/sha -> LANDED sha/at), its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson. Cite row ids and timestamps, state freeze times, never invent numbers. Change only this one studies file.
- **BEST:** Use only tiers the evidence actually has: git replay (M) for the LANDED squash, the commit-count negative, and the cohort squash clusters; row-id decode (D) for filing; payload quotes (P) for the predecessor's own SEEN/READY/CHECK lines; brief relays (B) for SEEN+READY/done/probe stamps; NIC (not in this clone) for every hub-note second the clone cannot show. Validate the relayed READY second against filing decode before using it, split READY->squash from squash->done, and attribute the queue leg to lander batch windows (measured clusters) before attributing it to the seat.
- **DATA:** Filing (D) 2026-12-13T03:42:31Z; SEEN+READY (B) 2026-12-13T03:56:32Z, 841 s after filing (passes decode check); LANDED squash (M) ad849b2cbcf1acf02146caa515517fe3b453099c at 2026-12-13T04:26:14Z, parent 19888981 (the git46 squash, so the lander chain is sequential), 1 file / 122 insertions; done (B) 2026-12-13T04:30:14Z; READY branch/add-commit (P) `burst/t_2612130342317024d2` @ `b6de530f7f3e15b4b2cc7cc8c4a0c85f48eb3d5a`, a sha not present in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13); exactly 1 commit in `--all` names the audited row (the squash), so no FIX round is in evidence.
- **PLAN:** (1) Stand-down measured above. (2) Write this file only: freeze times, evidence table E1-E11, recomputed intervals, cohort cluster finding, ranked lessons, dated sources S1-S9. (3) Run the brief CHECK grep, the freshness tool, and the full pytest suite via the checker; hold Done-when 0-3 against output. (4) Commit only this file (the pre-existing ` M opencode.json` harness edit, present in `git status` before any edit here, stays uncommitted), then record the add-commit sha in the READY line below by amend, as the predecessor did.
- **DONE-10/10:** 10/10 when: [1] stand-down measured (ABSENT, 0 prior log lines); [2] evidence table carries the note chain with timestamps, tiers, and the LANDED sha; [3] READY second validated against filing decode (841 s after, not rejected) with its B tier labelled; [4] READY->LANDED answered in its own terms (1782 s B->M to squash, 240 s M->B squash->done, 2022 s B->B READY->done — legs named, not pooled silently); [5] first-try vs FIX graded bounded (1 naming commit, no FIX in evidence); [6] >=5 dated sources, each with a real date; [7] ranked conclusion, first = do first; [8] CHECK grep count >=5 lines measured; [9] full `python3 -m pytest -q` run by the checker with its last line quoted; [10] commit contains only this studies file and the pre-existing harness edit is untouched.

## Question

What was row t_2612130342317024d2's note chain and READY->LANDED latency, was it first-try or FIX rounds, and what is the ranked fleet lesson?

**Answer in its own terms:** the brief relays SEEN+READY 2026-12-13T03:56:32Z (B) and it survives the filing-decode check (841 s after filing (D) 2026-12-13T03:42:31Z). The hub-note seconds behind claim/BURST-404, BRIEF-MIRROR and AGENT-PULSE remain NIC in this clone (E2-E3): the local reader drops note timestamps by design (S5). Provable chain: filed (D) 03:42:31Z -> SEEN+READY (B) 03:56:32Z -> LANDED squash (M) ad849b2 at 04:26:14Z -> done (B) 04:30:14Z. So READY->LANDED is 1782 s to the squash (B->M), then 240 s squash->done (M->B); READY->done pooled is 2022 s (B->B) and is reported only with those legs named. The 1782 s queue leg is lander batch cadence, not seat work: the 20 [fill23] wave255 squashes landed in two clusters 1573 s apart, and this row is the 8th of 15 in the second (E8). First-try: bounded yes — one commit in `--all` names the row and no FIX is in evidence (E10); hub-side FIX notes, if any existed, are NIC and are not claimed absent.

## Freeze times (stated once, tiers never pooled)

Tiers: **M** = measured in this clone (git/shell), **B** = brief-relayed (parent brief text), **D** = row-id decode (first 12 digits YYMMDDHHMMSS UTC, S7), **P** = payload quote from the predecessor study file, **NIC** = not in this clone, named and never filled.

- Audited row filed (D): 2026-12-13T03:42:31Z, from `t_261213034231...`.
- Audited row SEEN+READY (B): 2026-12-13T03:56:32Z (brief allocation, fill23); 841 s after filing, so the decode check passes (S7).
- Audited row LANDED squash (M): ad849b2cbcf1acf02146caa515517fe3b453099c, committer 2026-12-12T23:26:14-05:00 = 2026-12-13T04:26:14Z; parent 19888981ebb69733c094023ba914dc18a2c24299; subject names row t_2612130342317024d2, seat git33, [fill23]; 1 file, 122 insertions.
- Audited row done flip (B): 2026-12-13T04:30:14Z (brief allocation); wave259 sweep flips (B) run 2026-12-13T04:29:42Z-04:30:55Z across the 25 zeroed seats; leader probes (B) 2026-12-13T04:42:03Z and 04:44:14Z, OPEN=0 each.
- Cohort [fill23] squashes (M): 20 commits in `--all`; cluster 1 2026-12-13T03:58:41Z-03:59:20Z (5 seats, 39 s), cluster 2 2026-12-13T04:25:33Z-04:26:43Z (15 seats, 70 s); git33 is 8th in cluster 2, 9 s after git46 (04:26:05Z) and 6 s before git38 (04:26:20Z).
- This study row filed (D): 2026-12-13T04:47:35Z, from `t_261213044735...`.
- Repo HEAD at audit (M): aa0879d1fec5106a736b54768d82127ce755d83f, committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z; branch `burst/t_261213044735117407`; wall (M) 2026-12-13T05:04:43Z.
- Reference date for source freshness: 2026-12-13. Every dated source below is 2026-12-09..2026-12-13 (within 60 d, S8).

## Evidence table (note chain: claim -> mirror/pulse -> SEEN -> READY -> LANDED)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed | 2026-12-13T03:42:31Z (`t_261213034231`) | D | The row existed by then; the relayed READY second (E5) is 841 s after it, so it passes the decode check | Claim second, assignee history |
| E2 | Claim / BURST-404 | no second relayed for this row | NIC | Nothing local; `notes_of` drops `at` (S5), so hub seconds never reach this clone | Whether a 404/mirror round happened on the hub |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no second relayed for this row | NIC | Nothing local; for *this* study the brief was readable in task text, so no wait fired | The audited row's mirror/pulse seconds |
| E4 | SEEN pytest line | predecessor's own CHECK block records its suite run at its wall freeze 2026-12-13T03:49:36Z: `5093 passed, 4 skipped, 312 xfailed in 115.68s` (S1:114) | P | The payload was checked before READY (a pytest line exists in the payload) | The hub SEEN note's exact second or wording |
| E5 | SEEN+READY / READY branch/sha | 2026-12-13T03:56:32Z (B); `burst/t_2612130342317024d2` @ add-commit `b6de530f7f3e15b4b2cc7cc8c4a0c85f48eb3d5a` (S1:118) | B + P | Branch name, add-commit, and a READY second that postdates filing (E1) and its own wall freeze (E4); paired SEEN+READY matches the supervisor's write order (S5:537-538, SEEN then READY) | The READY second from the clone itself (hub note, B only); this sha is not in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13) |
| E6 | LANDED squash | ad849b2cbcf1acf02146caa515517fe3b453099c @ 2026-12-13T04:26:14Z, parent 19888981 (git46 squash), 1 file / 122 insertions | M | Payload `studies/git33-wave255-landing-1212.md` landed; commit subject names this row and seat; parentage shows the lander chained squashes sequentially | The READY second (not in the squash) |
| E7 | Done flip | 2026-12-13T04:30:14Z | B | Hub marked the row done 240 s after the squash committer time (mixed-tier interval, labelled as such) | Per-row READY->LANDED latency on its own (needs E5+E6 legs) |
| E8 | Cohort [fill23] | 20 squashes (M) in two clusters: 03:58:41Z-03:59:20Z (n=5, 39 s) and 04:25:33Z-04:26:43Z (n=15, 70 s), 1573 s between clusters; git33 8th in cluster 2, gaps 9 s (after git46) / 6 s (before git38) | M | Squash spacing measures lander batch windows, not seat work; git33's squash is 41 s after cluster 2 opened | Why git33 missed cluster 1 (no per-row lander log in clone) |
| E9 | Wave259 sweep + probes | 25 seats done (B) 04:29:42Z-04:30:55Z (73 s span); probes (B) 04:42:03Z and 04:44:14Z, OPEN=0 each | B | The flip flushed the zeroed batch in 73 s; seats stayed zeroed between probes (131 s apart; first probe 709 s after this row's done) | Why seats were zero (other rows' states) |
| E10 | FIX rounds | `git log --all --grep=t_2612130342317024d2` -> exactly 1 commit (the E6 squash); no FIX commit in clone | M (negative) | Bounded first-try landing: no FIX round is *in evidence* | That no hub FIX note ever existed (hub notes are NIC, E2) |
| E11 | LANDED note sha/at | squash sha ad849b2 (E6, M); board LANDED-note second not relayed | M + NIC | The landing commit identity is replayable in-clone | The board LANDED note's own second (NIC; the done flip E7 is its labelled substitute) |

## Derived intervals (recomputed 2026-12-13 by `python3`, never pooled across tiers without labels)

| Interval | Seconds | Tiers | Reading |
|---|---:|---|---|
| READY 03:56:32Z -> squash 04:26:14Z | 1782 | B->M | READY->LANDED latency, legs labelled |
| Filing 03:42:31Z -> READY 03:56:32Z | 841 | D->B | Claim/build/check time before READY exists |
| Squash 04:26:14Z -> done 04:30:14Z | 240 | M->B | Flip lag after the squash commit |
| READY 03:56:32Z -> done 04:30:14Z | 2022 | B->B | Pooled total; report only with the 1782+240 legs |
| Filing 03:42:31Z -> squash 04:26:14Z | 2623 | D->M | Whole pre-landing life of the row |
| Filing 03:42:31Z -> done 04:30:14Z | 2863 | D->B | Whole life to the flip |
| Done 04:30:14Z -> probe 04:42:03Z | 709 | B->B | Zeroed-seat persistence to first probe |
| Probe 04:42:03Z -> probe 04:44:14Z | 131 | B->B | Identical OPEN=0 readings, 131 s apart |
| READY -> cluster 1 open 03:58:41Z | 129 | B->M | First lander window opened 129 s after this READY; this row was not in it (E8) |
| Cluster 1 close 03:59:20Z -> cluster 2 open 04:25:33Z | 1573 | M->M | Gap between the two [fill23] lander windows |
| Queue share of READY->done | 1782 of 2022 (88%) | B->M->B | The pre-squash leg dominates; legs named, share is a ratio of labelled legs |

Comparison (same seat's previous audited row, S1:63-66): READY->squash 937 s, squash->done 300 s, READY->done 1237 s, filing->READY 2830 s. This row: queue leg +845 s vs that row, flip leg -60 s, pre-READY leg -1989 s. The growth is in the lander queue, not in build/check time.

## Findings

1. **The relay passes the decode check again, faster.** The brief-relayed 03:56:32Z is 841 s after decode-filing (E1, E5), consistent with the payload's wall freeze 03:49:36Z (S1:7) and pytest line (E4) preceding it. The predecessor row of this seat passed the same check at 2830 s (S1:64). One decode and one subtraction license the point latency; without them the number is a copied artefact risk (the wave250 precedent S9 rejected).
2. **The queue sits before the squash and dominates.** READY->squash is 1782 s against 240 s squash->done (E5-E7): 88% of READY->done is pre-commit wait. Against this seat's previous row (937 s + 300 s, S1) the queue leg grew 845 s while the flip shrank 60 s — so a pooled READY->LANDED wait that blames the seat would be wrong in both directions. (S6's gate would hold a FIX-after-READY row instead of landing it, `superleader/land_gate.py:110-143`; no such hold is in evidence here.)
3. **The queue is lander batch windows, measured.** The 20 [fill23] squashes (M) form two clusters — 5 seats in 39 s at 03:58:41Z-03:59:20Z, then 15 seats in 70 s at 04:25:33Z-04:26:43Z, 1573 s later (E8). This row's READY preceded cluster 1 by only 129 s yet landed 8th in cluster 2, 41 s after it opened, chained directly on git46's squash (E6). READY->squash spacing of 9 s / 6 s to neighbours is lander cadence. Any per-row latency claim must first ask which window the row landed in.
4. **The landable chain is provable without hub seconds.** Branch (P), add-commit (P), squash (M), the brief-relayed READY second (B) and the bounded first-try negative (M) are enough to audit the landing; only claim/mirror/pulse and LANDED-note seconds are NIC, by the reader's design (S5: `burst/supervisor.py:102-106` keeps `by`/`note` and drops `at`; SEEN/READY writers at `burst/supervisor.py:537-538`).

## Ranked conclusion (first = do first)

| Rank | Lesson | Why it ranks here | Evidence |
|---|---|---|---|
| 1 | **Decode filing first and validate the relayed READY second against it; report a point latency only when it postdates filing, bounds otherwise.** | It decides whether a precise-looking latency (1782 s here) is real or a copied artefact. Cheap, deterministic, every row. | E1, E5; S7, S9 |
| 2 | **Report READY->squash and squash->done as named legs (1782 s B->M, 240 s M->B), never the pooled 2022 s alone.** | The legs measure different events (lander queue vs board flip), differ 7x, and moved in opposite directions vs the previous row (+845 s / -60 s); pooling erases exactly the wait an audit exists to find. | E5-E7; S1 |
| 3 | **Attribute the queue leg to lander batch windows before blaming the seat: check cluster membership (M) first.** | Two windows 1573 s apart explain most of the 1782 s; the row's own build/check leg (841 s filing->READY) actually shrank vs the previous row. | E8, E1; S2-S4 |
| 4 | **Quote LANDED from the git squash (M), and treat the brief done stamp (B) as a flip time, never as the landing itself.** | The squash is replayable in-clone (sha, parent, subject, file) and its 240 s gap to done shows the two stamps measure different events. | E6, E7; S1 |
| 5 | **Grade first-try bounded: count commits naming the row in `--all`; say "no FIX in evidence", never "no FIX occurred", while hub notes are NIC.** | The in-clone negative is real evidence and worth stating at exactly its strength. | E10; S6 |

## Sources (dated; reference date 2026-12-13; all within 60 d)

| # | Source | Date (UTC) | Class | Used for |
|---|---|---|---|---|
| S1 | `studies/git33-wave255-landing-1212.md`, squash ad849b2 | 2026-12-13T04:26:14Z | study (in-repo) | E4-E6 payload quotes (CHECK :114, READY :118, wall freeze :7); previous-row legs 937+300 (S1:63-66) for the comparison |
| S2 | `studies/git46-wave255-landing-1212.md`, squash 19888981 | 2026-12-13T04:26:05Z | study (in-repo) | Cohort prev squash, 9 s before git33 (E8); also E6 parent |
| S3 | `studies/git38-wave255-landing-1212.md`, squash 4bbdce56 | 2026-12-13T04:26:20Z | study (in-repo) | Cohort next squash, 6 s after git33 (E8) |
| S4 | `studies/git27-wave255-landing-1212.md`, squash c4d3a916 | 2026-12-13T04:25:33Z | study (in-repo) | Cluster 2 opening stamp (E8, Finding 3) |
| S5 | `burst/supervisor.py`, commit d5cdeba | 2026-12-12T18:03:39Z | code (in-repo) | `notes_of` drops `at` (:102-106); SEEN/READY note writers (:537-538) — E2, E5, Finding 4 |
| S6 | `superleader/land_gate.py`, commit 2bc5454 | 2026-12-09T13:25:52Z | code (in-repo) | `decide()` FIX-after-READY hold (:110-143) — Finding 2 |
| S7 | `tests/test_fill23_claim_to_land_1210.py`, commit ba08c52 | 2026-12-11T05:41:34Z | test (in-repo) | Row-id filing decode, first 12 digits YYMMDDHHMMSS UTC (:147-149) — E1, rank 1 |
| S8 | `tools/study_freshness_check.py`, commit 1a4a4c6 | 2026-12-10T19:27:49Z | tool (in-repo) | 60 d freshness limit (`TOOL_LIMIT_DAYS = 60`, :30) — source tally below |
| S9 | `studies/git33-wave250-landing-1212.md`, squash 96ff4f9 | 2026-12-13T03:26:59Z | study (in-repo) | Rejected-relay precedent behind rank 1 (relayed READY predated filing there) |

Tally: S1-S9 = 9 dated sources, all 2026-12-09..2026-12-13 (within 60 d of the 2026-12-13 reference). No external source is needed; no number above comes from outside this repo, the row-id decode, or the brief relays labelled B.

## CHECK

Commands (run on branch `burst/t_261213044735117407`):

1. `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave259-landing-1212.md`
2. `python3 tools/study_freshness_check.py studies/git33-wave259-landing-1212.md`
3. `python3 -m pytest -q` (whole suite)
4. `git status --porcelain` (only this studies file added; pre-existing `opencode.json` harness edit excluded)

Measured (2026-12-13, this branch, before commit): (1) -> `32` dated lines, exit 0 (Done-when 1 carries >=5). (2) -> `studies/git33-wave259-landing-1212.md: dated=12 oldest=2026-12-09 reference=2026-12-13`, exit 0. (3) checker run of the whole suite: `5093 passed, 4 skipped, 312 xfailed in 147.60s (0:02:27)`, exit 0, 0 failures. (4) `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, untouched) + `?? studies/git33-wave259-landing-1212.md` (this file) + `?? GATES.md` (temp gate file, removed before commit and never committed).

## READY

READY: branch `burst/t_261213044735117407` @ add-commit `017aeb2cf3314c851d36472adf6f6de4fc908d9d` (1 file, 127 insertions; this line amended in only to record that sha, so the landing squash will differ). CHECK: grep dated-lines = 32 (exit 0); freshness dated=12 (exit 0); pytest last line `5093 passed, 4 skipped, 312 xfailed in 147.60s (0:02:27)`.

## FILES

One file: `studies/git33-wave259-landing-1212.md` (new file; the only change in this commit).
