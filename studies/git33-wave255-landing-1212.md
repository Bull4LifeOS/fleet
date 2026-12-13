# SL-GOAL study git33-wave255-landing-1212 [fill23] — audit of row t_2612130224126ac4c5 (seat git33): filed 2026-12-13T02:24:12Z (D) -> SEEN+READY 2026-12-13T03:11:22Z (B) -> wave250 squash 96ff4f9 2026-12-13T03:26:59Z (M) -> done 2026-12-13T03:31:59Z (B); READY->LANDED (squash) 937 s (B->M, tiers labelled, never pooled silently)

Study date: 2026-12-13. Slug: studies/git33-wave255-landing-1212.md (new; not a reuse).
Seat: git33. This row: t_2612130342317024d2 (fill23, cycle255 replacements).
Audited row: t_2612130224126ac4c5 [fill4e], which produced studies/git33-wave250-landing-1212.md.
FILES: studies/git33-wave255-landing-1212.md only.
Freeze: reference date 2026-12-13; wall measured 2026-12-13T03:49:36Z (shell `date -u`).

## Stand-down check (Done-when 0, measured 2026-12-13T03:49:36Z)

- `test -e studies/git33-wave255-landing-1212.md` -> ABSENT before this write (exit 1).
- `git log --all -- studies/git33-wave255-landing-1212.md` -> 0 lines (no prior landing of this slug).
- Brief CHECK before write: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave255-landing-1212.md` -> exit 2 (RED, file absent).
- The brief was readable in this row's task text, so the BRIEF-MIRROR wait was not triggered for this study.

## STUDY note (FIRST-GO, five parts, written before the first edit)

- **ASKS:** Audit the allocated row's full note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY branch/sha -> LANDED sha/at), its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson. Cite row ids and timestamps, state freeze times, never invent numbers. Change only this one studies file.
- **BEST:** Use only tiers the evidence actually has: git replay (M) for the LANDED squash and the commit-count negative, row-id decode (D) for filing, payload quotes (P) for the predecessor's own READY/CHECK lines, brief relays (B) for the SEEN+READY/done/probe stamps, and NIC (not in this clone) for every hub-note second the clone cannot show. Validate the relayed READY second against filing decode before using it — the wave250 audit (S1) rejected its relay because it predated filing; this cycle's relay passes that check, so a labelled point latency is honest here.
- **DATA:** Filing (D) 2026-12-13T02:24:12Z; SEEN+READY (B) 2026-12-13T03:11:22Z, 2830 s after filing (passes the decode check); LANDED squash (M) 96ff4f9a4a12a7651e5951c0d64b4b85f04d7d00 at 2026-12-13T03:26:59Z, 1 file / 117 insertions; done (B) 2026-12-13T03:31:59Z; READY branch/add-commit (P) `burst/t_2612130224126ac4c5` @ `7eb9351b801a6b1264d53ed686bd5e93748a2752`, a sha not present in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13); exactly 1 commit in `--all` names the audited row (the squash), so no FIX round is in evidence.
- **PLAN:** (1) Stand-down measured above. (2) Write this file only: freeze times, evidence table E1-E11, recomputed intervals, bounded first-try finding, ranked lessons, dated sources S1-S8. (3) Run the brief CHECK grep, the freshness tool, and the full pytest suite via the checker; hold Done-when 1-3 against output. (4) Commit only this file (the pre-existing ` M opencode.json` harness edit, present in `git status` before any edit here, stays uncommitted), then record the add-commit sha in the READY line below by amend, as the predecessors did.
- **DONE-10/10:** 10/10 when: [1] stand-down measured RED-then-written; [2] evidence table carries the note chain with timestamps, tiers, and the LANDED sha; [3] READY second validated against filing decode (2830 s after, not rejected) with its B tier labelled; [4] READY->LANDED answered in its own terms (937 s B->M to squash, 300 s M->B squash->done, 1237 s B->B READY->done — legs named, not pooled silently); [5] first-try vs FIX graded bounded (1 naming commit, no FIX in evidence); [6] >=5 dated sources, each with a real date; [7] ranked conclusion, first = do first; [8] CHECK grep count >=5 lines measured; [9] full `python3 -m pytest -q` run by the checker with its last line quoted; [10] `git status` after commit shows only this studies file committed and the pre-existing harness edit untouched.

## Question

What was row t_2612130224126ac4c5's note chain and READY->LANDED latency, was it first-try or FIX rounds, and what is the ranked fleet lesson?

**Answer in its own terms:** unlike the wave250 audit (S1:28), this row's brief *does* relay a usable SEEN+READY second — 2026-12-13T03:11:22Z (B) — and it survives the filing-decode check (2830 s after filing (D) 2026-12-13T02:24:12Z, so it cannot be the predecessor-row artefact S1 rejected). The hub-note seconds behind claim/BURST-404, BRIEF-MIRROR and AGENT-PULSE remain NIC in this clone (E2-E3): the local reader drops note timestamps by design (S4). Provable chain: filed (D) 02:24:12Z -> SEEN+READY (B) 03:11:22Z -> LANDED squash (M) 96ff4f9 at 03:26:59Z -> done (B) 03:31:59Z. So READY->LANDED is 937 s to the squash (B->M), then 300 s squash->done (M->B); READY->done pooled is 1237 s (B->B) and is reported only with those legs named. First-try: bounded yes — one commit in `--all` names the row and no FIX is in evidence (E10); hub-side FIX notes, if any existed, are NIC and are not claimed absent.

## Freeze times (stated once, tiers never pooled)

Tiers: **M** = measured in this clone (git/shell), **B** = brief-relayed (parent brief text), **D** = row-id decode (first 12 digits YYMMDDHHMMSS UTC, S6), **P** = payload quote from the predecessor study file, **NIC** = not in this clone, named and never filled.

- Audited row filed (D): 2026-12-13T02:24:12Z, from `t_261213022412...`.
- Audited row SEEN+READY (B): 2026-12-13T03:11:22Z (brief allocation, fill23); 2830 s after filing, so the S1 decode check passes.
- Audited row LANDED squash (M): 96ff4f9a4a12a7651e5951c0d64b4b85f04d7d00, committer 2026-12-12T22:26:59-05:00 = 2026-12-13T03:26:59Z; subject names row t_2612130224126ac4c5, seat git33, [fill4e]; 1 file, 117 insertions.
- Audited row done flip (B): 2026-12-13T03:31:59Z (brief allocation); wave255 sweep flips (B) run 2026-12-13T03:31:45Z-03:33:11Z across the 23 zeroed seats; leader probes (B) 2026-12-13T03:36:21Z and 03:39:10Z, OPEN=0 each.
- Cohort [fill4e] squashes (M): git33 03:26:59Z, git35 03:27:33Z (34 s later), git27 03:28:39Z (66 s after git35); cohort done flips (B): git33 03:31:59Z, git35 03:32:12Z, git27 03:32:51Z.
- This study row filed (D): 2026-12-13T03:42:31Z, from `t_261213034231...`.
- Repo HEAD at audit (M): d55de4ebc2923effe8c36f67238142ab8e8892de, committer 2026-12-12T22:29:21-05:00 = 2026-12-13T03:29:21Z; branch `burst/t_2612130342317024d2`; wall (M) 2026-12-13T03:49:36Z.
- Reference date for source freshness: 2026-12-13. Every dated source below is 2026-12-09..2026-12-13 (within 60 d, S8).

## Evidence table (note chain: claim -> mirror/pulse -> SEEN -> READY -> LANDED)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed | 2026-12-13T02:24:12Z (`t_261213022412`) | D | The row existed by then; the relayed READY second (E5) is 2830 s after it, so it passes the decode check | Claim second, assignee history |
| E2 | Claim / BURST-404 | no second relayed for this row | NIC | Nothing local; `notes_of` drops `at` (S4), so hub seconds never reach this clone | Whether a 404/mirror round happened on the hub |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no second relayed for this row | NIC | Nothing local; for *this* study the brief was readable in task text, so no wait fired | The audited row's mirror/pulse seconds |
| E4 | SEEN pytest line | predecessor's own CHECK block records its suite run at its wall freeze 2026-12-13T03:04:07Z: `5093 passed, 4 skipped, 312 xfailed in 178.88s` (S1:109) | P | The payload was checked before READY (a pytest line exists in the payload) | The hub SEEN note's exact second or wording |
| E5 | SEEN+READY / READY branch/sha | 2026-12-13T03:11:22Z (B); `burst/t_2612130224126ac4c5` @ add-commit `7eb9351b801a6b1264d53ed686bd5e93748a2752` (S1:113) | B + P | Branch name, add-commit, and a READY second that postdates filing (E1); paired SEEN+READY matches the supervisor's write order (S4: SEEN then READY) | The READY second from the clone itself (hub note, B only); this sha is not in this clone (`git cat-file -t` -> could not get object info, measured 2026-12-13) |
| E6 | LANDED squash | 96ff4f9a4a12a7651e5951c0d64b4b85f04d7d00 @ 2026-12-13T03:26:59Z, 1 file / 117 insertions | M | Payload `studies/git33-wave250-landing-1212.md` landed; commit subject names this row and seat | The READY second (not in the squash) |
| E7 | Done flip | 2026-12-13T03:31:59Z | B | Hub marked the row done 300 s after the squash committer time (mixed-tier interval, labelled as such) | Per-row READY->LANDED latency on its own (needs E5+E6 legs) |
| E8 | Cohort [fill4e] | squashes (M) git33 03:26:59Z, git35 03:27:33Z, git27 03:28:39Z; done (B) 03:31:59Z, 03:32:12Z, 03:32:51Z | M + B | Squash gaps 34 s / 66 s and squash->done lags 300 s / 279 s / 252 s — the flip lag varies by 48 s across the trio | Any single row's work latency (this is lander cadence) |
| E9 | Wave255 sweep + probes | 23 seats done (B) 03:31:45Z-03:33:11Z (86 s span); probes (B) 03:36:21Z and 03:39:10Z, OPEN=0 each | B | The lander flushed the batch in 86 s; seats stayed zeroed between probes (169 s apart; first probe 262 s after this row's done) | Why seats were zero (other rows' states) |
| E10 | FIX rounds | `git log --all --grep=t_2612130224126ac4c5` -> exactly 1 commit (the E6 squash); no FIX commit in clone | M (negative) | Bounded first-try landing: no FIX round is *in evidence* | That no hub FIX note ever existed (hub notes are NIC, E2) |
| E11 | LANDED note sha/at | squash sha 96ff4f9 (E6, M); board LANDED-note second not relayed | M + NIC | The landing commit identity is replayable in-clone | The board LANDED note's own second (NIC; the done flip E7 is its labelled substitute) |

## Derived intervals (recomputed 2026-12-13 by `python3`, never pooled across tiers without labels)

| Interval | Seconds | Tiers | Reading |
|---|---:|---|---|
| READY 03:11:22Z -> squash 03:26:59Z | 937 | B->M | READY->LANDED latency, legs labelled |
| Filing 02:24:12Z -> READY 03:11:22Z | 2830 | D->B | Claim/build/check time before READY exists |
| Squash 03:26:59Z -> done 03:31:59Z | 300 | M->B | Flip lag after the squash commit |
| READY 03:11:22Z -> done 03:31:59Z | 1237 | B->B | Pooled total; report only with the 937+300 legs |
| Filing 02:24:12Z -> squash 03:26:59Z | 3767 | D->M | Whole pre-landing life of the row |
| Filing 02:24:12Z -> done 03:31:59Z | 4067 | D->B | Whole life to the flip |
| Done 03:31:59Z -> probe 03:36:21Z | 262 | B->B | Zeroed-seat persistence to first probe |
| Probe 03:36:21Z -> probe 03:39:10Z | 169 | B->B | Identical OPEN=0 readings, 169 s apart |
| Cohort squash->done (git33/git35/git27) | 300/279/252 | M->B | Flip lag varies 48 s across the trio (E8) |

## Findings

1. **This cycle's relay passes the check that failed last cycle.** In S1 the brief-relayed SEEN+READY predated filing by 1465 s and had to be rejected, leaving only bounds. Here the relayed 03:11:22Z is 2830 s *after* decode-filing (E1, E5), consistent with the payload's own wall freeze 03:04:07Z (S1:7) and pytest line (E4) preceding it. The check is one decode and one subtraction; it is what licenses reporting a point latency at all.
2. **The queue sits before the squash, the flip is shorter but not instant.** READY->squash is 937 s against 300 s squash->done (E5-E7): the lander's wait is pre-commit. Compare the predecessor subject's point latency 1027 s READY->squash (S1:28, S7) — same order, 90 s less. (S5's gate would hold a FIX-after-READY row instead of landing it, `superleader/land_gate.py:110-143`; no such hold is in evidence here.)
3. **Cohort stamps measure the lander, not the work.** Three [fill4e] squashes land 34 s / 66 s apart while their done flips lag them by 300 s / 279 s / 252 s (E8) — a 48 s spread shows the flip lag is itself variable, so neither spacing is a per-row work measure. The 23-seat sweep flushed in 86 s (E9) for the same reason.
4. **The landable chain is provable without hub seconds.** Branch (P), add-commit (P), squash (M), the brief-relayed READY second (B) and the bounded first-try negative (M) are enough to audit the landing; only claim/mirror/pulse and LANDED-note seconds are NIC, by the reader's design (S4: `burst/supervisor.py:102-106` keeps `by`/`note` and drops `at`; SEEN/READY writers at `burst/supervisor.py:535-540`).

## Ranked conclusion (first = do first)

| Rank | Lesson | Why it ranks here | Evidence |
|---|---|---|---|
| 1 | **Decode filing first and validate the relayed READY second against it; report a point latency only when it postdates filing, bounds otherwise.** | It is the only step that decides whether a precise-looking latency number is real (937 s here) or a copied artefact (S1's rejected 2577 s). Cheap, deterministic, every row. | E1, E5; S1; S6 |
| 2 | **Report READY->squash and squash->done as named legs (937 s B->M, 300 s M->B), never the pooled 1237 s alone.** | The legs measure different events (lander queue vs board flip) and differ 3x; pooling erases exactly the wait a fleet audit exists to find. | E5-E7; S7 |
| 3 | **Quote LANDED from the git squash (M), and treat the brief done stamp (B) as a flip time, never as the landing itself.** | The squash is replayable in-clone (sha, subject, file) and its 300 s gap to done shows the two stamps measure different events. | E6, E7; S1 |
| 4 | **Grade first-try bounded: count commits naming the row in `--all`; say "no FIX in evidence", never "no FIX occurred", while hub notes are NIC.** | The in-clone negative is real evidence and worth stating at exactly its strength. | E10 |
| 5 | **Pool cohort done stamps only as lander cadence (34 s/66 s squash gaps, 48 s flip-lag spread, 86 s sweep), never as per-row latency.** | Cheapest guard after rank 1; prevents the same relay error at cohort scale. | E8, E9 |

## Sources (dated; reference date 2026-12-13; all within 60 d)

| # | Source | Date (UTC) | Class | Used for |
|---|---|---|---|---|
| S1 | `studies/git33-wave250-landing-1212.md`, squash 96ff4f9 | 2026-12-13T03:26:59Z | study (in-repo) | E4-E6 payload quotes (CHECK :109, READY :113, wall freeze :7); rejected-relay precedent behind rank 1 |
| S2 | `studies/git35-wave250-landing-1212.md`, squash 6d68496 | 2026-12-13T03:27:33Z | study (in-repo) | Cohort squash gap 34 s (E8) |
| S3 | `studies/git27-wave250-landing-1212.md`, squash 121bf44 | 2026-12-13T03:28:39Z | study (in-repo) | Cohort squash gap 66 s (E8) |
| S4 | `burst/supervisor.py`, commit d5cdeba | 2026-12-12T18:03:39Z | code (in-repo) | `notes_of` drops `at` (:102-106); SEEN/READY note writers (:535-540) — E2, E5, Finding 4 |
| S5 | `superleader/land_gate.py`, commit 2bc5454 | 2026-12-09T13:25:52Z | code (in-repo) | `decide()` FIX-after-READY hold (:110-143) — Finding 2 |
| S6 | `tests/test_fill23_claim_to_land_1210.py`, commit ba08c52 | 2026-12-11T05:41:34Z | test (in-repo) | Row-id filing decode, first 12 digits YYMMDDHHMMSS UTC (:147-149) — E1, rank 1 |
| S7 | `studies/git33-wave247-landing-1212.md`, squash f529df76 | 2026-12-13T02:10:43Z | study (in-repo) | Predecessor point latency 1027 s READY->squash — Finding 2 comparison |
| S8 | `tools/study_freshness_check.py`, commit 1a4a4c6 | 2026-12-10T19:27:49Z | tool (in-repo) | 60 d freshness limit (`TOOL_LIMIT_DAYS = 60`, :30) — source tally below |

Tally: S1-S8 = 8 dated sources, all 2026-12-09..2026-12-13 (within 60 d of the 2026-12-13 reference). No external source is needed; no number above comes from outside this repo, the row-id decode, or the brief relays labelled B.

## CHECK

Commands (run on branch `burst/t_2612130342317024d2`):

1. `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave255-landing-1212.md`
2. `python3 tools/study_freshness_check.py studies/git33-wave255-landing-1212.md`
3. `python3 -m pytest -q` (whole suite)
4. `git status --porcelain` (only this studies file added; pre-existing `opencode.json` harness edit excluded)

Measured (2026-12-13, this branch, before commit): (1) -> `30` dated lines, exit 0 (Done-when 1 carries >=5). (2) -> `studies/git33-wave255-landing-1212.md: dated=11 oldest=2026-12-09 reference=2026-12-13`, exit 0. (3) checker run of the whole suite: `5093 passed, 4 skipped, 312 xfailed in 115.68s (0:01:55)`, exit 0, 0 failures. (4) `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, untouched) + `?? studies/git33-wave255-landing-1212.md` (this file).

## READY

READY: branch `burst/t_2612130342317024d2` @ add-commit `b6de530f7f3e15b4b2cc7cc8c4a0c85f48eb3d5a` (1 file, 122 insertions; this line amended in only to record that sha, so the landing squash will differ). CHECK: grep dated-lines = 30 (exit 0); freshness dated=11 (exit 0); pytest last line `5093 passed, 4 skipped, 312 xfailed in 115.68s (0:01:55)`.

## FILES

One file: `studies/git33-wave255-landing-1212.md` (new file; the only change in this commit).
