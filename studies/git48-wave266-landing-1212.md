# git48 wave266 landing 1212: subject row t_261213045509a750e5 done 2026-12-13T06:06:53Z — READY->done 2983 s as a point (2721 s READY->commit + 262 s commit->flip), position 17 of 20 in both orders, lag band 225-525 s = 300 s span difference on a 387 s commit span with 5 interleaved commits, and two impossible relayed READY seconds in the cohort (git10 READY 1887 s before its filing, git18 READY 90 s after its landed commit) excluded from every READY statistic

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git48-wave266-landing-1212` · Seat: git48 · This row: `t_2612130614297e5c2f` (fill20c, cycle266 replacement, filed 2026-12-13T06:14:29Z by row-id decode) · Subject row: `t_261213045509a750e5` (fill10b, cycle259 replacement — the row that wrote `studies/git48-wave259b-landing-1212.md`; hub done 2026-12-13T06:06:53Z per this row's fill20c brief) · Landed commit in clone: `ff141980b6d3ceefa71c9a09d865e191d3682db1` (git-measured, ancestor of HEAD at this freeze) · Brief-relayed READY sha: `beb3066d4307` (sha12 in this row's brief; does not resolve in this clone this run, E5 — the subject payload's own READY section defers its sha to the row note, `studies/git48-wave259b-landing-1212.md:206`)

FILES: studies/git48-wave266-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git48-wave266-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file or directory). No wave266 file for any seat exists in this clone (highest landed waves are wave259b/wave263). The fill20c brief allocates this slug to seat git48 alone; the nineteen sibling studies are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status` at freeze); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `tools/` holds `study_freshness_check.py` for this purpose). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git48-wave259b-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git48-wave266-landing-1212.md` answering one question: seat git48's just-landed row `t_261213045509a750e5` flipped done at 2026-12-13T06:06:53Z inside the burst_lander sweep (allocated commit window 05:56:58Z-06:03:25Z, flip window 06:05:43Z-06:07:10Z) that zeroed the twenty allocated seats (leader probes 06:08:09Z + 06:11:06Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file in `git status`, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing, tail+dwell+flush decomposition and the READY-sha hygiene scan come from this seat's `studies/git48-wave259b-landing-1212.md` (2026-12-13) — the subject payload itself. Gaps only this file fills: (a) this cut audits the wave259b auditor's own landing; its brief-relayed sha (`beb3066d4307`) does not resolve in this clone while its payload defers the sha honestly; (b) the cohort is twenty seats in a 25-slot HEAD segment with 5 interleaved commits, after a 604 s gap from the previous landed commit; (c) two of the eighteen relayed READY seconds are impossible against the row-id filing decode and the landed-commit second (git10, git18) and must be quarantined, a form no earlier wave measured in its allocation lines; (d) the brief relays a sha for 4 of 20 seats and all four fail to resolve.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z), wall freeze `date -u` 2026-12-13T06:20:54Z at first measurement. Subject landed commit `ff14198` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `d55f286` (git45), 1 file +210, diff exactly `studies/git48-wave259b-landing-1212.md`, blob `00ea4f8…` equal to HEAD's blob. Exactly one commit in `--all` and on HEAD names the subject row — and exactly one names each of the other nineteen cohort rows. The twenty allocated commits span HEAD slots 27-51 (newest=0) with 5 interleaved commits inside the segment; the preceding commit is `068963b` (Feed, 05:46:54Z, 604 s before the first allocated commit). The brief-relayed sha `beb3066d4307` fails `git cat-file -t` (exit 128) in this clone.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the nineteen cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`; (4) validate every relayed READY second against filed and commit (the new leg); (5) scan the cohort payloads' READY forms plus the four brief-relayed shas, testing resolve + path-carry + row-name + blob-equality; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a point with its two legs named, never pooled; impossible READY relays quarantined by name; first-try stated as a bounded negative; cohort table complete 20/20 with the interleaved segment named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git48's subject row `t_261213045509a750e5` — the fill10b row that wrote `studies/git48-wave259b-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:06:53Z, 17th of the twenty seats zeroed in this sweep. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, are the brief's READY seconds themselves valid, and what does the sha state say about fleet hygiene?

Answer: READY->done is a measured point, 2983 s (49m43s) = 2721 s READY->landed-commit + 262 s commit->flip, because this brief relays the SEEN+READY second (2026-12-13T05:17:10Z) and sha12 (`beb3066d4307`) for git48. The landed commit (`ff14198`) carries the final bytes; neither the relayed sha (does not resolve here) nor the payload's deferred form can be tested for resolve/path/blob in this clone. Position is 17 of 20 in both commit and flip order; the 525 s -> 225 s lag fall is exactly the -300 s span difference plus position, not seat speed. Two relayed READY seconds in the cohort are impossible (git10 before filing, git18 after its commit) and are excluded from READY statistics rather than averaged. First-try is a bounded negative. Filed->READY, 1321 s (30.7% of the 4304 s row life), is the leg no headline quotes.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:55:09Z (D, row-id decode `t_261213045509a750e5`)
- Hub SEEN+READY (brief relay): 2026-12-13T05:17:10Z, sha `beb3066d4307` (B, this row's fill20c brief)
- Landed commit `ff14198`: 2026-12-13T06:02:31Z (M, committer 2026-12-13T01:02:31-05:00)
- Sweep allocated commit window: 2026-12-13T05:56:58Z-06:03:25Z (M, twenty allocated commits, 5 interleaved slots)
- Sweep flip window: 2026-12-13T06:05:43Z-06:07:10Z (B, twenty quoted `done_at` seconds)
- Subject hub done: 2026-12-13T06:06:53Z (B, this row's fill20c brief)
- Leader zero-open probes: 2026-12-13T06:08:09Z and 06:11:06Z, OPEN=0 each, identical zero-set (B, this row's fill20c brief)
- This study row filed: 2026-12-13T06:14:29Z (D, row-id decode `t_2612130614297e5c2f`)
- This worktree HEAD: `0a7a21b` (committer 2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z), freeze by `date -u` 2026-12-13T06:20:54Z at first measurement (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:55:09Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->READY leg below | When git48 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git48 (the cohort's one BURST-404 relay is git50's, 04:11:10Z) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | same relayed second as E5, 2026-12-13T05:17:10Z | B (brief) + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) + in-artefact stanza | hub: 2026-12-13T05:17:10Z @ `beb3066d4307`; stanza: branch `burst/t_261213045509a750e5`, sha deferred to the row note (`studies/git48-wave259b-landing-1212.md:206`) | B (hub at+sha) + A (stanza text M in blob) | The stanza names its own branch/row correctly and defers honestly; the form `READY <branch> <sha12>` is the gate's (`superleader/ready_note.py:48-65`); the hub second makes READY->done a point; the relay passes the new validation leg (filed 04:55:09Z <= READY 05:17:10Z <= commit 06:02:31Z) | That the relayed sha names anything in this clone: `git cat-file -t beb3066d4307` exits 128 this run, so resolve / path-carry / blob-equality are untestable here — the builder object was not retained; the gate's prefix-match (`superleader/land_gate.py:84,142`) can only have been applied walker-side against the builder tip before pruning |
| E6 | Landed commit = pushed tip | `ff141980b6d3ceefa71c9a09d865e191d3682db1`, committer 2026-12-13T06:02:31Z, parent `d55f286` (git45), author == committer = B4L Fleet, 1 file +210, ancestor of HEAD, blob == HEAD blob (`00ea4f80cd177e7e002fe9a042ae5914959a2a0e`) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes); position input for E9 | The push second itself; the builder-side commit split — the builder objects are absent in this clone (E5) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T06:06:53Z | B (brief) | Flip instant; commit->flip = 262 s; position 17/20 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file on HEAD is `ff14198`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` and on HEAD names the row (`ff14198`); brief relays no FIX for git48 | M (bounded negative) | First-try CONSISTENCY; no send-back commit landed. Cohort-wide: exactly 1 commit names each of the 20 rows (measured this run) | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Cohort position | 17 of 20 in this sweep (commit order and flip order agree, 20/20) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held twenty rows; rows landed earlier the same morning are outside this allocation |
| E10 | Zero->recover context | probes 06:08:09Z + 06:11:06Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 06:14:29Z (D) | B + D | Replacement-driven refill: the study row was filed 203 s after the second probe, 456 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> READY | 04:55:09Z -> 05:17:10Z | **1321 s = 22m01s** (30.7% of row life) | D (E1 + E5-B) |
| READY -> landed commit | 05:17:10Z -> 06:02:31Z | **2721 s = 45m21s** (91.2% of READY->done) | D (E5-B + E6) |
| landed commit -> hub done | 06:02:31Z -> 06:06:53Z | **262 s = 4m22s** | D (E6 + E7) |
| READY -> LANDED (done) | **2983 s = 49m43s, a point** | 2721 + 262, identity closes exactly | D (E5-B + E6 + E7) |
| filed -> LANDED (row age) | 04:55:09Z -> 06:06:53Z | **4304 s = 71m44s** | D (E1 + E7) |

The READY->LANDED point exists only because the brief relays the hub second. Its two legs have different owners (2721 s of push/rebase-by-lander/queue before the commit exists on main — the first allocated commit starts 2537 s after the first regular relayed READY (git34, 05:15:02Z), so this leg is mostly batch-start wait; 262 s of flip drain after it) and are reported separately, never pooled.

## Cohort table — this sweep's twenty allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `0a7a21b`; tier B READY seconds, shas and flip seconds are this row's fill20c brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The twenty commits span 25 HEAD slots (05:56:58Z-06:03:25Z) with 5 interleaved commits inside the segment (`4eae1c1` git1 SL-A, `d26c842` git7 wave256, `fd90348` git8 SL-PLAN, `9b0cc3c` git6 SL-G, `dfc4921` git3 SL-PLAN); the preceding commit is `068963b` (Feed, 05:46:54Z), 604 s before the first allocated commit. These twenty are the allocated zeroed seats, not a claimed complete drain census. Tier warnings, stated here and never pooled: git4/git5 relay no READY second (excluded from READY statistics; their commit->flip lags stay in the lag statistics); git10's relayed READY (03:10:44Z) predates its filing decode (03:42:11Z) by 1887 s and git18's relayed READY (05:58:28Z) is 90 s after its landed commit (05:56:58Z) — both are impossible as this row's landed READY stamp and are excluded from every READY statistic below, while their commit->flip lags stay. The regular READY set is n=16.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---|---|---|---|---|---|---|---:|---|---|
| 1 | git18 | `t_261213044722e96795` | `e9d1512` | 05:56:58 | 05:58:28 ⚠ | 06:05:43 | 525 | 387 + 138 + 0 | 435 ⚠ / -90 ⚠ |
| 2 | git34 | `t_261213045504a2b092` | `15ca4a8` | 05:57:19 | 05:15:02 | 06:05:47 | 508 | 366 + 138 + 4 | 3045 / 2537 |
| 3 | git44 | `t_261213044746d4a66b` | `d7ce4ad` | 05:58:04 | 05:15:17 | 06:05:55 | 471 | 321 + 138 + 12 | 3038 / 2567 |
| 4 | git43 | `t_26121304550732f88e` | `cfbb416` | 05:58:24 | 05:15:27 | 06:05:58 | 454 | 301 + 138 + 15 | 3031 / 2577 |
| 5 | git10 | `t_261213034211033220` | `7820c6b` | 05:58:56 | 03:10:44 ⚠ | 06:06:11 | 435 | 269 + 138 + 28 | 10527 ⚠ / 10092 ⚠ |
| 6 | git31 | `t_261213044732c52273` | `d2daec8` | 05:59:07 | 05:15:51 | 06:06:14 | 427 | 258 + 138 + 31 | 3023 / 2596 |
| 7 | git50 | `t_261213041025c39d81` | `1ac8efc` | 05:59:17 | 05:15:58 | 06:06:17 | 420 | 248 + 138 + 34 | 3019 / 2599 |
| 8 | git46 | `t_26121304474943a32c` | `e970428` | 05:59:25 | 05:15:58 | 06:06:22 | 417 | 240 + 138 + 39 | 3024 / 2607 |
| 9 | git36 | `t_2612130447381f9719` | `1960b86` | 05:59:30 | 05:15:59 | 06:06:25 | 415 | 235 + 138 + 42 | 3026 / 2611 |
| 10 | git41 | `t_261213044744182976` | `2d888a6` | 05:59:35 | 05:16:05 | 06:06:29 | 414 | 230 + 138 + 46 | 3024 / 2610 |
| 11 | git38 | `t_26121304474077e869` | `7e40e49` | 05:59:41 | 05:16:14 | 06:06:31 | 410 | 224 + 138 + 48 | 3017 / 2607 |
| 12 | git39 | `t_2612130447412b6257` | `09332da` | 05:59:46 | 05:16:16 | 06:06:34 | 408 | 219 + 138 + 51 | 3018 / 2610 |
| 13 | git47 | `t_261213044751b2887c` | `f2b0732` | 05:59:52 | 05:16:19 | 06:06:37 | 405 | 213 + 138 + 54 | 3018 / 2613 |
| 14 | git40 | `t_261213044743054431` | `953d2ca` | 06:00:02 | 05:16:39 | 06:06:42 | 400 | 203 + 138 + 59 | 3003 / 2603 |
| 15 | git37 | `t_261213045506e43f37` | `2d3061b` | 06:00:26 | 05:16:43 | 06:06:46 | 380 | 179 + 138 + 63 | 3003 / 2623 |
| 16 | git45 | `t_261213044748d86004` | `d55f286` | 06:01:49 | 05:17:04 | 06:06:50 | 301 | 96 + 138 + 67 | 2986 / 2685 |
| 17 | **git48 (this seat)** | **`t_261213045509a750e5`** | **`ff14198`** | **06:02:31** | **05:17:10** | **06:06:53** | **262** | **54 + 138 + 70** | **2983 / 2721** |
| 18 | git49 | `t_26121304475351c890` | `75a2a2e` | 06:02:54 | 05:17:30 | 06:06:59 | 245 | 31 + 138 + 76 | 2969 / 2724 |
| 19 | git5 | `t_261213040150d53dc1` | `313392d` | 06:03:18 | n/p | 06:07:07 | 229 | 7 + 138 + 84 | n/p |
| 20 | git4 | `t_261213040148bf358d` | `4ffc79b` | 06:03:25 | n/p | 06:07:10 | 225 | 0 + 138 + 87 | n/p |

Derived cohort numbers (all stdlib, this run): allocated commit span **387 s**, flip span **87 s**, span difference **-300 s**, dwell (last allocated commit -> first allocated flip) **138 s**; lags n=20, min 225 s, max 525 s, band 300 s, mean 387.6 s, median 412.0 s; order preservation 20/20 (commit order == flip order). Relayed READY seconds: 18 of 20 (git4/git5 none), of which 2 are impossible and quarantined (git10, git18), leaving the regular n=16: READY->done 2969-3045 s, band 76 s, mean 3014.2 s, median 3018.5 s; READY->commit 2537-2724 s, mean 2618.1 s. Git48's 2983 s sits inside that tight band because its READY second is inside the shared 05:15:02Z-05:17:30Z cluster (148 s span), not because its queue leg is seat-specific. If the two ⚠ rows were pooled naively, the 18-row READY->done mean would read 3288.3 s — moved +274 s by two stamps that cannot be this wake's READY — which is exactly the pooling trap the quarantine exists to stop.

Cross-wave comparison (same decomposition): wave266 — commit span 387 s, flip span 87 s, dwell 138 s, lags 225-525 s on span difference -300 s, segment 20 allocated in 25 slots after a 604 s gap; wave259b tranche 2 (`studies/git48-wave259b-landing-1212.md:69-88`) — commit span 236 s, flip span 55 s, dwell 124 s, lags 179-378 s on -181 s, segment 10 consecutive commits after a 798 s gap; wave256 — commit span 306 s, flip span 77 s, dwell 116 s, lags 189-422 s on -229 s, segment 24 commits with 2 interleaved. Dwell now reads 116-138 s across three waves (138 s here): the lander's post-commit wait stays the stable pacing number, while the lag band widens with the commit span. Subject READY->commit lengthened (2721 s here vs 1681 s in wave259b) because this batch started 2537 s after the first regular READY, vs 1730 s there — batch-start wait, not seat speed.

## READY hygiene across the cohort (measured 2026-12-13, extends the wave259b scan)

Machine-checkable means a quote that (a) resolves in this clone, (b) whose tree carries that seat's payload file, and (c) whose subject names that seat's row — plus (d) whose payload blob equals the landed commit's payload blob. (a)-(c) are wave252's test; (d) was forced by wave256's measurement. Two quote sources were tested this run: the four brief-relayed READY shas, and the eighteen study payloads' own READY sections at HEAD blobs. Every quoted sha was tested with `git cat-file -t`; a non-resolving quote fails (a) and (b)-(d) are untestable, recorded as such.

| Seat | Quote source | Quoted sha | (a) Resolves? (b) Carries path? (c) Names row? (d) Blob == landed? | Verdict |
|---|---|---|---|---|
| git10 | payload `studies/git10-wave255-landing-1212.md:349` | `ab4b4f1eb441…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git18 | payload `studies/git18-wave259-landing-1212.md:210` | `a1b1e9bc1220…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git31 | payload `studies/git31-wave259-landing-1212.md:411` | `a260fd12a977…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git34 | payload `studies/git34-wave259b-landing-1212.md:344` + brief relay | `030bf2775e7a…` / `36a103796c1d` | **NO** (exit 128) / **NO** (exit 128) / untestable / untestable | red on (a), twice: two different builder shas for one row, neither resolves |
| git36 | payload `studies/git36-wave259-landing-1212.md:495` | `7b66a710ffa7` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git37 | payload defers (`studies/git37-wave259b-landing-1212.md:506`) + brief relay `2bdcc9adc5e1` | — / `2bdcc9adc5e1` | n/a / **NO** (exit 128) / untestable / untestable | red on brief leg (a); payload deferral honest |
| git38 | payload `studies/git38-wave259-landing-1212.md:301` | `fd6f88e7869c…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git40 | payload `studies/git40-wave259-landing-1212.md:426` | `938255813f97…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git41 | payload `studies/git41-wave259-landing-1212.md:313` | `ca4a574e9226…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git44 | payload `studies/git44-wave259-landing-1212.md:168` | `aa0879d1fec5…` (freeze HEAD) | YES / **NO** (subject git37-wave256, row `t_261213035721e7ad6a`) / **NO** / n/a | red: resolves-but-wrong-row (freeze-HEAD quote) |
| git46 | payload `studies/git46-wave259-landing-1212.md:241` | `fda917760750…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git47 | payload `studies/git47-wave259-landing-1212.md:325` | `d00726824b65…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git50 | payload `studies/git50-wave257-landing-1212.md:286` | `19f5d1acc0b5…` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git48 | brief relay (subject) | `beb3066d4307` | **NO** (exit 128) / untestable / untestable / untestable | red on (a); payload deferral honest (`:206`) |
| git10 | brief relay | `b099be323ab1` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git39, git43, git45, git49 | payload READY sections | — (defer/pointer form; no testable own sha quoted) | n/a | no own sha in artefact (honest deferral where stated) |

0 of 12 quoted payload/brief shas that name this wake's seats pass all four legs; 11 payload quotes are absent builder objects in this clone, 1 resolves to another row's commit (git44 freeze-HEAD), 4 brief relays are all absent, and 6 payloads carry no testable own sha. Wave259b measured the same habit on the previous cohort (8 absent, 1 wrong-row, 1 deferral); wave266 widens it to twenty seats and adds the brief-relay leg, which now fails 4 of 4. A sha embedded in a file can never name the commit that lands the file; quoting the first-add builder commit is quotable only while that object survives in the reader's clone, which wave after wave shows it does not reliably do. No test in `tests/` scans landed payload READY stanzas or brief-relayed READY shas for resolve+tree+row+blob match (the wave256 grep finding stands; no scanner was added since). Seventh consecutive measured wave: wave232 wrong-row, wave240 wrong-row, wave249 all-absent (0 of 20), wave252 0 of 15, wave256 0 of 10 blob-equal, wave259b 0 of 9, wave266 0 of 12 testable quotes.

## Findings

**F1 — New this wave: two relayed READY seconds are impossible and must be quarantined, not averaged.** Git10's relayed SEEN+READY (03:10:44Z) predates its own filing decode (03:42:11Z) by 1887 s — the predecessor-stamp shape wave263 met for git24 — and git18's relayed READY (05:58:28Z) falls 90 s after its landed commit (05:56:58Z), which the code form forbids (READY is written from the pushed branch tip before landing, `burst/supervisor.py:532,537-538`). Pooling the eighteen relayed seconds naively moves the READY->done mean to 3288.3 s (+274 s over the regular sixteen's 3014.2 s) with two values (10527 s, 435 s) that describe no leg this wake ran. The validation is three comparisons any reader can do (filed <= READY <= landed commit); this brief is the first allocation in this seat's series to need it visibly.

**F2 — The sha split persists a seventh wave, now on both legs: payload quotes absent/wrong-row, brief relays 4 of 4 absent.** The subject chain carries `beb3066d4307` (brief relay, absent here), a deferral (payload), and `ff14198` (landed commit). Cohort-wide the brief now relays shas for 4 seats (git10, git34, git37, git48) where wave259b relayed 0 of 10 — adoption of the relay happened, resolvability did not. Any single-sha citation from this chain is still wrong unless the reader picks the landed commit — or the stanza defers, as git37/git45/git48's do (`studies/git37-wave259b-landing-1212.md:506`, `studies/git45-wave259-landing-1212.md:312`, `studies/git48-wave259b-landing-1212.md:206`).

**F3 — READY->LANDED is a point (2983 s) whose dominant leg is a shared batch-start wait, and the regular band is now very tight.** 2721 s (91.2%) elapsed between the hub READY second and the landed commit existing on main; only 262 s (8.8%) is commit->flip. For the sixteen regular seats READY->done spans just 2969-3045 s (band 76 s) and READY->commit 2537-2724 s — the first allocated commit starts 2537 s after the first regular relayed READY, so this leg is the lander's batch schedule, shared by all twenty seats. Pooling it as a per-seat "READY->LANDED wait" hides the batch schedule the fleet can actually move; wave259b's subject read 1681 s READY->commit on the same shared schedule, 1040 s shorter because that batch started earlier.

**F4 — The falling lag band is arithmetic on a gapped segment.** Span difference -300 s = flip span 87 s - commit span 387 s; the lag band is 300 s (225-525 s), falling with the tail from position 16 onward (301 s, 262 s, 245 s, 229 s, 225 s). The segment is 20 allocated commits in 25 HEAD slots with 5 interleaved commits inside it, preceded after a 604 s gap by `068963b` (Feed) — name the gap and the interleave, every time; unlabelled, the segment looks like a slow lander period. Git48's 262 s is position 17 (tail 54 s), not its speed. Dwell is again the stable number: 138 s here, 124 s in wave259b, 116 s in wave256.

**F5 — Filed->READY is 30.7% of this row's life and remains the least instrumented leg.** 1321 s from filing (2026-12-13T04:55:09Z) to the hub READY second, against 2983 s READY->done. Inside that 1321 s sit claim (NIC, E2), mirror recovery (NIC, E3), build, and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second for git48. The cohort's one claim-side relay (git50 BURST-404 04:11:10Z, filed 04:10:25Z) proves the relay can be carried; it was carried for 1 of 20.

**F6 — First-try is a bounded negative, cohort-wide, with builder restatements invisible.** Exactly one commit in `--all` names the subject row, and exactly one names each of the other nineteen cohort rows; the brief relays no FIX for any of the twenty. The subject payload records a deferral rather than a builder split (`studies/git48-wave259b-landing-1212.md:206`), yet the relayed builder sha still does not resolve here — the lander's squash (`ff14198`, 1 file +210) is the sole retained object. This is consistency with a first READY for the whole sweep, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F7 — The zero->recover cycle measured again, twice-probed, identical zero-set.** The last flip (git4) landed at 06:07:10Z; probe 06:08:09Z read 59 s after it and probe 06:11:06Z 177 s after the first, both OPEN=0 with the identical zero-set; this study row was filed 203 s after the second probe. Same shape as wave259b (probes 04:50:16Z + 04:52:22Z, row filed 167 s later) and wave256 (~208 s). A one-study-per-seat replacement pipeline's steady state is OPEN=0 between the flip and the refill; the refill latency (~167-208 s from second probe) is stable across waves — it is not the bottleneck the probes make it look like.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — validate every relayed READY second before it is used: a relayed stamp must satisfy filed (row-id decode) <= READY <= landed commit, or it is quarantined by name and excluded from every READY statistic.** This wave is the first in this seat's series where the brief's own allocation lines fail the test visibly: git10 READY 1887 s before filing, git18 READY 90 s after its landed commit (F1); pooling them moves the cohort mean +274 s. The check is three `datetime` comparisons on records every brief already carries, and it turns an impossible stamp from a silent poisoned mean into a named quarantine with the raw pair preserved in the cohort table. First testable step: extend the study CHECK to assert the inequality per allocation line and fail red on git10/git18's relays. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Build the red test waves232/240/249/252/256/259b ranked first and wave266 re-specifies with the brief-relay leg: scan every landed payload's READY stanza AND every brief-relayed READY sha and fail when a quoted sha does not resolve in a fresh clone of main, does not carry that payload's path in its tree, names another row's commit, or its payload blob differs from the landed commit's payload blob — unless the stanza explicitly defers the sha to the row note.** Wave266 measures 0 of 12 testable quotes passing (11 absent payload quotes, 1 wrong-row, 4 of 4 brief relays absent, 6 deferrals); seventh consecutive measured wave with no scanner in `tests/` — a fault corrected seven times in prose gets a test (S07). First testable step: for each quoted sha, assert resolve + tree-carries-path + subject-names-row + blob-equality against the HEAD commit naming that row, or an explicit deferral; red on `beb3066d4307` (exit 128) and on `aa0879d…` (wrong row), green on deferrals and on landed squashes. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Relay the final builder tip sha (not the first commit), labelled by tier — seconds for every seat, sha for every seat.** This brief: 18 of 20 seconds (git4/git5 none) and 4 of 20 shas, all four absent here. The second is what makes READY->done a point (2983 s here, F3) instead of a bracket; the tip sha is what makes the chain falsifiable (lesson 2's green case). Zero code, available on the next brief — but only useful once lesson 1's validation quarantines the stamps that fail it. | 5 | 5 | 5 | 5 | 2 | **22** |
| 4 | **Quote the span difference and the segment construction before any lag comparison.** Wave266: -300 s (87 - 387), so the 525 s -> 225 s fall is construction and git48's 262 s is position 17, not speed (F4); the segment is 20 allocated in 25 slots after a 604 s gap — say which, every time. One subtraction plus one gap/interleave count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 | **Carry the claim/BURST-404 second into the allocation line.** Git48's filed->claim leg is NIC this cut (E2) while 30.7% of row life sits in filed->READY (F5); the cohort carries it for 1 of 20 (git50). Without it, that leg cannot be split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — quarantine impossible READY stamps by validation, measured for the first time this wave.** Lessons 2-4 are the standing wave259b set (red test 23 with the brief leg added, span-difference 23, relay 22); lesson 1 outranks them because it is the only one that protects every other number in the brief: without it, the two impossible seconds poison the READY->done mean (+274 s, F1) before any sha or lag analysis begins, and the fix is three comparisons on records already relayed. Lesson 2 (23, tied score broken by being the standing seventh-wave test) remains the only option that makes the sha chain falsifiable in CI rather than in studies, and lesson 4 (23) should ship as the cohort-table header on the next brief regardless; neither protects the READY seconds lesson 1 quarantines.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the 05:17:10Z READY second is brief-relayed (B-tier), and if that relay names the SEEN second rather than READY, the 2983 s point overstates READY->done by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so the bias is sub-second to seconds, not minutes).
- The two quarantined stamps are graded impossible against the filing decode and the landed-commit second under the code form (READY written from the branch tip before landing, `burst/supervisor.py:532,537-538`). Alternative explanations — a predecessor row's stamp relayed (git10, the wave263 git24 shape), a late re-READY or a mis-copied second (git18) — are not distinguished here; either way the stamp cannot serve as this landed commit's READY instant, which is all the quarantine claims. The raw pairs stay in the cohort table, reversible.
- The 2721 s READY->commit leg bundles push, rebase-by-lander, queue and batch-start wait; the split among those is not observable in-clone and is not guessed. The batch-start reading rests on the first allocated commit time (05:56:58Z, M) minus the first regular relayed READY second (05:15:02Z, B).
- Builder-object absence is clone-dependent: a clone retaining the builder refs would pass leg (a) for the absent quotes and fail them on later legs instead. Legs (b)-(d) are therefore untestable for those quotes here and are recorded untestable, never passed; the ranked test must run against a fresh clone of main, where retention is not assumed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F6).
- Open counts are B-tier (per-seat OPEN=0 from two probes 177 s apart, identical zero-set); no absolute board count is claimed.
- The twenty-seat cohort is this brief's allocation; tranche rows with flips earlier the same morning are not folded into the wave statistics. Scoped landed >=1289 (cycle266) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20c brief: twenty-seat allocation with `done_at` seconds (git18 2026-12-13T06:05:43Z … git4 06:07:10Z; git48 06:06:53Z); SEEN+READY relays for 18 seats (git48 05:17:10Z @ `beb3066d4307`, git10 03:10:44Z @ `b099be323ab1`, git34 05:15:02Z @ `36a103796c1d`, git37 05:16:43Z @ `2bdcc9adc5e1`), git4/git5 none; git50 BURST-404 04:11:10Z -> mirror; probes 06:08:09Z + 06:11:06Z OPEN=0 each; scoped landed >=1289 (cycle266) | 2026-12-13 | tool (60d) | E4, E5, E7, E10, cohort table, F1-F7 |
| S2 | Landed commits replayed this run at HEAD `0a7a21b`: `ff14198` (git48, parent `d55f286`, commit 2026-12-13T06:02:31Z, +210) and the nineteen cohort commits 05:56:58Z-06:03:25Z in 25 HEAD slots with 5 interleaved, preceded by `068963b` (Feed, 05:46:54Z, 604 s gap), author == committer = B4L Fleet, all ancestors of HEAD; subject blob == HEAD blob (`00ea4f8…`) | 2026-12-13 | tool (60d) | E6, E8, E9, cohort table, F2-F6 |
| S3 | In-artefact READY stanza in the subject payload: `studies/git48-wave259b-landing-1212.md:206` (READY branch; sha deferred to the row note); brief-relayed `beb3066d4307` fails `git cat-file -t` this run (measured) | 2026-12-13 | tool (60d) | E5, F2, hygiene scan |
| S4 | Cohort payload READY sections read at HEAD blobs this run: git10 `:349`, git18 `:210`, git31 `:411`, git34 `:344`, git36 `:495`, git37 `:506`, git38 `:301`, git40 `:426`, git41 `:313`, git44 `:168`, git46 `:241`, git47 `:325`, git50 `:286`; eleven quoted shas exit 128 on `git cat-file -t`, git44's resolves to git37-wave256's commit, git37/git45/git48 defer explicitly | 2026-12-13 | tool (60d) | Hygiene scan, F2, lesson 2 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`, last touch 2026-12-12), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then READY machine writers) | 2026-12-12 | tool (60d) | E2-E5 tiering, F1 validation form, Risks |
| S6 | tool `superleader/land_gate.py:84,110-148` (last touch 2026-12-09) — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match against branch head (`_prefix_ok` :84, used :142) | 2026-12-09 | tool (60d) | E5, E8, F6 |
| S7 | tool `superleader/ready_note.py:48-65` (last touch 2026-12-08) — the `READY <branch> <sha12>` writer form | 2026-12-08 | tool (60d) | E5, hygiene scan form |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC; last touch 2026-12-11) — subject -> 2026-12-13T04:55:09Z; git10 -> 2026-12-13T03:42:11Z; this row -> 2026-12-13T06:14:29Z | 2026-12-11 | method (2y) | E1, E10, F1 |
| S9 | `studies/git48-wave259b-landing-1212.md` (git48, 2026-12-13) — predecessor cut and subject payload: 0-of-9 hygiene scan, 10-commit clean segment, tail+dwell+flush method, READY-stanza-test ranking, dwell 124 s, deferral form at `:206` | 2026-12-13 | method (2y) | F2-F7, lessons, cross-wave |
| S10 | tool `studies/evidence-sha-discipline-1210.md` (2026-12-11) — a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-11 | tool (60d) | F2, lesson 2 |
| S11 | tool `tools/study_freshness_check.py` (last touch 2026-12-10) — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S11 = 11 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-08). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git48-wave266-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave266-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave266-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log HEAD --grep=t_261213045509a750e5 --oneline` (1 line); `git rev-parse ff14198:studies/git48-wave259b-landing-1212.md` == `git rev-parse HEAD:studies/git48-wave259b-landing-1212.md`; `git cat-file -t beb3066d4307` exits 128 (absent builder object)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `0a7a21b`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave266-landing-1212.md
44
# >=5 dated sources verified (11 sources S1-S11 above, all in class at the 2026-12-13 reference); 42 at the checker freeze, recount after filling this block: 44
$ python3 tools/study_freshness_check.py studies/git48-wave266-landing-1212.md
studies/git48-wave266-landing-1212.md: dated=27 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 27 dated lines (60-day tool threshold), oldest 2026-12-08
$ git log HEAD --grep=t_261213045509a750e5 --oneline
ff14198 SL-GOAL study git48-wave259b-landing-1212 [fill10b] (burst agent git48, row t_261213045509a750e5)
# exactly one HEAD commit names the subject row -> first-try bounded negative (E8, F6)
$ git rev-parse ff14198:studies/git48-wave259b-landing-1212.md ; git rev-parse HEAD:studies/git48-wave259b-landing-1212.md
00ea4f80cd177e7e002fe9a042ae5914959a2a0e
00ea4f80cd177e7e002fe9a042ae5914959a2a0e
# PASS-EQUIV landed==HEAD blob (E6)
$ git cat-file -t beb3066d4307
# fatal: Not a valid object name beb3066d4307 (exit 128)
# absent builder object, as graded in E5/F2 — an expected red leg, not a check failure
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 102.25s (0:01:42)
# suite green on the checker sub-agent's run (exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130614297e5c2f`; sha is the commit carrying this file alone, recorded on the row note with the CHECK output (Done-when 3) — a sha embedded in this file can never name the commit that lands it (F2's structural pattern, stated rather than hidden; the subject payload's own deferral form at `studies/git48-wave259b-landing-1212.md:206`). Subject landed commit `ff141980b6d3ceefa71c9a09d865e191d3682db1` (git-measured, ancestor of HEAD, blob-equal to HEAD). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git48-wave266-landing-1212.md (new — this file only)
