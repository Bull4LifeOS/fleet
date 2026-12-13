# SL-GOAL study git33-wave250-landing-1212 [fill4e] — audit of row t_26121301521131bed1 (seat git33): filed 2026-12-13T01:52:11Z (D) -> wave247 squash f529df76 2026-12-13T02:10:43Z (M) -> brief-relayed done 2026-12-13T02:12:47Z (B); the row's own SEEN+READY second is NIC, and the brief-relayed 01:27:46Z second is rejected (it predates filing)

Study date: 2026-12-13. Slug: studies/git33-wave250-landing-1212.md (new; not a reuse).
Seat: git33. This row: t_2612130224126ac4c5 (fill4e, cycle250 replacements).
Audited row: t_26121301521131bed1 [fill21], which produced studies/git33-wave247-landing-1212.md.
FILES: studies/git33-wave250-landing-1212.md only.
Freeze: reference date 2026-12-13; wall measured 2026-12-13T03:04:07Z (shell `date -u`).

## Stand-down check (Done-when 0, measured 2026-12-13T03:04:07Z)

- `test -e studies/git33-wave250-landing-1212.md` -> ABSENT before this write.
- `git log --all -- studies/git33-wave250-landing-1212.md` -> 0 lines (no prior landing of this slug).
- Brief CHECK before write: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave250-landing-1212.md` -> exit 2 (RED, file absent).
- The brief was readable in this row's task text, so the BRIEF-MIRROR wait was not triggered for this study.

## STUDY note (FIRST-GO, five parts, written before the first edit)

- **ASKS:** Audit the allocated row's full note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY branch/sha -> LANDED sha/at), its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson. Cite row ids and timestamps, state freeze times, never invent numbers. Change only this one studies file.
- **BEST:** Use only tiers the evidence actually has: git replay (M) for the LANDED squash, row-id decode (D) for filing, payload quotes (P) for the predecessor's own READY/CHECK lines, brief relays (B) for done/probe/cohort stamps, and NIC (not in this clone) for every hub-note second the clone cannot show. Reject a relayed second that arithmetic proves impossible instead of smoothing it into a latency.
- **DATA:** Filing (D) 2026-12-13T01:52:11Z; LANDED squash (M) f529df768607d9a55d1edaf3ec3a93e12362cdba at 2026-12-13T02:10:43Z, 1 file / 310 insertions; brief done (B) 2026-12-13T02:12:47Z; brief SEEN+READY relay (B) 01:27:46Z rejected (1465 s before filing, and it is the predecessor subject row's second, S1); READY branch/add-commit (P) `burst/t_26121301521131bed1` @ `65baa5531fd7e8ed16333469afd4920f4ebfb0ea`, a sha not present in this clone (`git show` -> bad object, measured 2026-12-13); exactly 1 commit in `--all` names the audited row (the squash), so no FIX round is in evidence.
- **PLAN:** (1) Stand-down measured above. (2) Write this file only: freeze times, evidence table E1-E11, recomputed intervals, bounded first-try finding, ranked lessons, dated sources S1-S8. (3) Run the brief CHECK grep and the full pytest suite via the checker; hold Done-when 1-3 against output. (4) Commit only this file (the pre-existing `opencode.json` harness edit, present in `git status` before any edit here, stays uncommitted), then record the add-commit sha in the READY line below by amend, as the predecessors did.
- **DONE-10/10:** 10/10 when: [1] stand-down measured RED-then-written; [2] evidence table carries the note chain with timestamps, tiers, and the LANDED sha; [3] the impossible relayed second is named and rejected with its arithmetic, not used; [4] READY->LANDED is answered in its own terms (own second NIC; filing/squash bounds 1112 s / 124 s / 1236 s); [5] first-try vs FIX is graded bounded (1 naming commit, no FIX in evidence); [6] >=5 dated sources, each with a real date; [7] ranked conclusion, first = do first; [8] CHECK grep count >=5 lines measured; [9] full `python3 -m pytest -q` run by the checker with its last line quoted; [10] `git status` after commit shows only this studies file committed and the pre-existing harness edit untouched.

## Question

What was row t_26121301521131bed1's note chain and READY->LANDED latency, was it first-try or FIX rounds, and what is the ranked fleet lesson?

**Answer in its own terms:** the chain's hub-note seconds (claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN, FIX, and the row's own READY second) are NIC in this clone — the local reader drops note timestamps by design (S4) and the brief relays no usable READY second for this row (E9). What is provable: filed (D) 2026-12-13T01:52:11Z, LANDED squash (M) f529df76 at 2026-12-13T02:10:43Z, done flip (B) 2026-12-13T02:12:47Z. So the honest latency statement is a pair of bounds, not a point: filing->squash 1112 s, squash->done 124 s, filing->done 1236 s. First-try: bounded yes — one commit in `--all` names the row and no FIX is in evidence (E11); hub-side FIX notes, if any existed, are NIC and are not claimed absent.

## Freeze times (stated once, tiers never pooled)

Tiers: **M** = measured in this clone (git/shell), **B** = brief-relayed (parent brief text), **D** = row-id decode (first 12 digits YYMMDDHHMMSS UTC, S8), **P** = payload quote from the predecessor study file, **NIC** = not in this clone, named and never filled.

- Audited row filed (D): 2026-12-13T01:52:11Z, from `t_261213015211...`.
- Audited row LANDED squash (M): f529df768607d9a55d1edaf3ec3a93e12362cdba, committer 2026-12-12T21:10:43-05:00 = 2026-12-13T02:10:43Z; subject names row t_26121301521131bed1, seat git33, [fill21]; 1 file, 310 insertions.
- Audited row done flip (B): 2026-12-13T02:12:47Z (brief allocation); probes (B) 2026-12-13T02:19:39Z and 2026-12-13T02:21:51Z, OPEN=0 each.
- Cohort done flips (B): git35 2026-12-13T02:12:38Z, git25 02:12:41Z, git27 02:12:44Z, git33 02:12:47Z — 3 s apart each.
- This study row filed (D): 2026-12-13T02:24:12Z, from `t_261213022412...`.
- Repo HEAD at audit (M): fead2d08ae953c9eca7e45bdb747a15ed877e4b0, committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z; branch `burst/t_2612130224126ac4c5`; wall (M) 2026-12-13T03:04:07Z.
- Reference date for source freshness: 2026-12-13. Every dated source below is 2026-12-09..2026-12-13 (within 60 d).

## Evidence table (note chain: claim -> mirror/pulse -> SEEN -> READY -> LANDED)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed | 2026-12-13T01:52:11Z (`t_261213015211`) | D | The row existed by then; any earlier relayed READY second is impossible for this row | Claim second, assignee history |
| E2 | Claim / BURST-404 | no second relayed for this row | NIC | Nothing local; `notes_of` drops `at` (S4), so hub seconds never reach this clone | Whether a 404/mirror round happened on the hub |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no second relayed for this row | NIC | Nothing local; for *this* study the brief was readable in task text, so no wait fired | The audited row's mirror/pulse seconds |
| E4 | SEEN pytest line | predecessor's own CHECK block records its suite run at its wall freeze 2026-12-13T02:06:36Z (S1) | P | The payload was checked before READY (a pytest line exists in the payload) | The hub SEEN note's exact second or wording |
| E5 | READY branch/sha | `burst/t_26121301521131bed1` @ add-commit `65baa5531fd7e8ed16333469afd4920f4ebfb0ea` (S1 READY line) | P | Branch name and the add-commit the builder recorded | The READY second; this sha is not in this clone (`git show` -> bad object, measured 2026-12-13) |
| E6 | Brief-relayed SEEN+READY 01:27:46Z | 2026-12-13T01:27:46Z | B, **rejected** | It is the predecessor *subject* row's SEEN+READY second (S1 line 5), copied into the wave250 allocation | This row's latency — it predates E1 filing by 1465 s, so 2577 s / 2701 s latencies computed from it are artefacts and are not used |
| E7 | LANDED squash | f529df768607d9a55d1edaf3ec3a93e12362cdba @ 2026-12-13T02:10:43Z, 1 file / 310 insertions | M | Payload `studies/git33-wave247-landing-1212.md` landed; commit subject names this row and seat | The READY second (not in the squash) |
| E8 | Done flip | 2026-12-13T02:12:47Z | B | Hub marked the row done 124 s after the squash committer time (mixed-tier interval, labelled as such) | Per-row READY->LANDED latency (READY second is NIC) |
| E9 | Cohort done flips | git35 02:12:38Z, git25 02:12:41Z, git27 02:12:44Z, git33 02:12:47Z | B | Batch flip cadence of 3 s per row in the 02:12:38Z-02:12:47Z landings | Any single row's work latency |
| E10 | Leader probes OPEN=0 | probes at 2026-12-13T02:19:39Z and 2026-12-13T02:21:51Z, identical | B | Seats stayed zeroed between probes (132 s apart; first probe 412 s after this row's done flip) | Why seats were zero (other rows' states) |
| E11 | FIX rounds | `git log --all --grep=t_26121301521131bed1` -> exactly 1 commit (the E7 squash); no FIX commit in clone | M (negative) | Bounded first-try landing: no FIX round is *in evidence* | That no hub FIX note ever existed (hub notes are NIC, E2) |

## Derived intervals (recomputed 2026-12-13 by `python3`, never pooled across tiers without labels)

| Interval | Seconds | Tiers | Reading |
|---|---:|---|---|
| Squash 02:10:43Z -> done 02:12:47Z | 124 | M->B | Flip lag after the squash commit is small |
| Filing 01:52:11Z -> squash 02:10:43Z | 1112 | D->M | Upper bound on claim/build/check/queue time for this row |
| Filing 01:52:11Z -> done 02:12:47Z | 1236 | D->B | Whole-life bound for the row |
| Done 02:12:47Z -> probe 02:19:39Z | 412 | B->B | Zeroed-seat persistence to first probe |
| Probe 02:19:39Z -> probe 02:21:51Z | 132 | B->B | Identical OPEN=0 readings, 132 s apart |
| Brief SEEN+READY 01:27:46Z -> squash (rejected) | 2577 | B->M | Artefact of E6; computed only to show why it must not be used |

## Findings

1. **The brief's READY second is the wrong row's.** 01:27:46Z is the SEEN+READY of the predecessor study's subject (row t_261213003940f65e71, S1:5), relayed into the wave250 allocation for the study row filed at 01:52:11Z. Any READY->LANDED latency built on it (2577 s to squash, 2701 s to done) is fabricated by relay, however precise it looks.
2. **The landable chain is still provable without it.** Branch (P), add-commit (P), squash (M), done (B) and the bounded first-try negative (M) are enough to audit the landing; only hub-note seconds are NIC, by the reader's design (S4: `burst/supervisor.py:101-106` keeps `by`/`note` and drops `at`; SEEN/READY writers at `burst/supervisor.py:535-540`).
3. **Waiting is pre-squash, flipping is fast.** Squash->done is 124 s while filing->squash is 1112 s; compare the predecessor subject's point latency 1027 s READY->squash (S1). The queue sits before the squash commit, not after it. (S5's gate would hold a FIX-after-READY row instead of landing it, `superleader/land_gate.py:110-143`; no such hold is in evidence here.)
4. **Cohort stamps measure the lander, not the work.** Four done flips 3 s apart (E9) are a batch cadence; reading per-row latency off done spacing would repeat E6's error in miniature.

## Ranked conclusion (first = do first)

| Rank | Lesson | Why it ranks here | Evidence |
|---|---|---|---|
| 1 | **Decode filing first; reject any relayed READY second earlier than filing, label the row's own second NIC, and report filing/squash bounds instead of a point latency.** | It is the only error in this audit that manufactures a precise-looking wrong number (2577 s / 2701 s) from a copied relay; every other gap here is an honest NIC. | E1, E6; S1:5; S8 |
| 2 | **Quote LANDED from the git squash (M), and treat the brief done stamp (B) as a flip time, never as the landing itself.** | The squash is replayable in-clone (sha, subject, file) and its 124 s gap to done shows the two stamps measure different events. | E7, E8; S1 |
| 3 | **Expect hub-note seconds to be NIC in-clone (`notes_of` drops `at`); design audits around M/D/P/B tiers and named NIC legs, never filled from memory.** | Structural, not accidental: the reader code guarantees it for every future row. | E2, E3; S4 |
| 4 | **Grade first-try bounded: count commits naming the row in `--all`; say "no FIX in evidence", never "no FIX occurred", while hub notes are NIC.** | The in-clone negative is real evidence and worth stating at exactly its strength. | E11; S2, S3 (FIX contrast) |
| 5 | **Pool cohort done stamps only as lander cadence (3 s spacing here), never as per-row latency.** | Cheapest guard after rank 1; prevents the same relay error at cohort scale. | E9, E10 |

## Sources (dated; reference date 2026-12-13; all within 60 d)

| # | Source | Date (UTC) | Class | Used for |
|---|---|---|---|---|
| S1 | `studies/git33-wave247-landing-1212.md`, landed squash f529df76 | 2026-12-13T02:10:43Z | study (in-repo) | E4-E7 payload quotes; subject SEEN+READY 01:27:46Z identity (E6); predecessor point latency 1027 s |
| S2 | `studies/git50-wave249-landing-1212.md`, commit 50e7c3a | 2026-12-13T02:27:00Z | study (in-repo) | Wave249 audit form; bounded first-try grading (rank 4) |
| S3 | `studies/git33-wave241-landing-1212.md`, commit 357ccf0 | 2026-12-13T01:41:12Z | study (in-repo) | FIX contrast case (git23 FIX->re-READY 308 s) behind rank 4 |
| S4 | `burst/supervisor.py`, commit d5cdeba | 2026-12-12T18:03:39Z | code (in-repo) | `notes_of` drops `at` (:101-106); SEEN/READY note writers (:535-540) — E2, rank 3 |
| S5 | `superleader/land_gate.py`, commit 2bc5454 | 2026-12-09T13:25:52Z | code (in-repo) | `decide()` FIX-after-READY hold (:110-143) — Finding 3 |
| S6 | `studies/ready-to-landed-latency-1210.md`, commit e5d9399 | 2026-12-11T02:14:11Z | study (in-repo) | Bounds-only discipline when per-row READY pairs are absent — rank 1 |
| S7 | `studies/ready-to-landed-wait-1210.md`, commit 3d60ae1 | 2026-12-11T02:32:43Z | study (in-repo) | Wait/queue framing behind Finding 3 |
| S8 | `tests/test_fill23_claim_to_land_1210.py`, commit ba08c52 | 2026-12-11T05:41:34Z | test (in-repo) | Row-id filing decode, first 12 digits YYMMDDHHMMSS UTC (:147-149) — E1, rank 1 |

Tally: S1-S8 = 8 dated sources, all 2026-12-09..2026-12-13 (within 60 d of the 2026-12-13 reference). No external source is needed; no number above comes from outside this repo, the row-id decode, or the brief relays labelled B.

## CHECK

Commands (run on branch `burst/t_2612130224126ac4c5`):

1. `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave250-landing-1212.md`
2. `python3 -m pytest -q` (whole suite)
3. `git status --porcelain` (only this studies file added; pre-existing `opencode.json` harness edit excluded)

Measured (2026-12-13, this branch, before commit): (1) -> `32` dated lines, exit 0 (Done-when 1 carries >=5). (2) checker run of the whole suite: `5093 passed, 4 skipped, 312 xfailed in 178.88s (0:02:58)`, exit 0, 0 failures. (3) `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, untouched) + `?? studies/git33-wave250-landing-1212.md` (this file).

## READY

READY: branch `burst/t_2612130224126ac4c5` @ add-commit `7eb9351b801a6b1264d53ed686bd5e93748a2752` (1 file, 117 insertions; this line amended in only to record that sha, so the landing squash will differ). CHECK: grep dated-lines = 32 (exit 0); pytest last line `5093 passed, 4 skipped, 312 xfailed in 178.88s (0:02:58)`.

## FILES

One file: `studies/git33-wave250-landing-1212.md` (new file; the only change in this commit).
