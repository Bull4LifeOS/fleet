# git48 wave268 landing 1212: subject row t_2612130614297e5c2f done 2026-12-13T06:45:01Z — READY->done 1671 s (1451 s READY->commit + 220 s commit->flip), position 9 of 15 in both orders, lags flat 217-235 s on a +3 s span difference, 8 of 15 seats carry a valid READY stamp, 7 are predecessor stamps (READY before filing), and the brief's two relayed READY shas both fail to resolve

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git48-wave268-landing-1212` · Seat: git48 · This row: `t_2612130655018760b5` (fill15b, cycle268 replacement, filed 2026-12-13T06:55:01Z by row-id decode) · Subject row: `t_2612130614297e5c2f` (fill20c, cycle266 replacement — the row that wrote `studies/git48-wave266-landing-1212.md`; hub done 2026-12-13T06:45:01Z per this row's fill15b brief) · Landed commit in clone: `538cd24d14988a5d35a2032e36743b40d8a34717` (git-measured, ancestor of HEAD at this freeze) · Brief-relayed READY sha: `beb3066d4307` (sha12 in this row's fill15b brief; does not resolve in this clone this run) · Brief-relayed READY second: 2026-12-13T06:17:10Z

FILES: studies/git48-wave268-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git48-wave268-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file or directory). No wave268 file for any seat exists in this clone (glob `studies/*wave268*` empty). The fill15b brief allocates this slug to seat git48 alone; the fourteen sibling studies are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status` at freeze); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git48-wave268-landing-1212.md` answering one question: seat git48's just-landed row `t_2612130614297e5c2f` flipped done at 2026-12-13T06:45:01Z inside the burst_lander sweep (allocated commit window 06:40:30Z-06:42:03Z, flip window 06:44:11Z-06:45:47Z) that zeroed the fifteen allocated seats. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, are the brief's READY seconds themselves valid, and what does the sha state say about fleet hygiene? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file in `git status`, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing, tail+dwell+flush decomposition, READY-second validation and the READY-sha hygiene scan come from this seat's `studies/git48-wave266-landing-1212.md` (2026-12-13) and `studies/git48-wave259b-landing-1212.md` (2026-12-13) — the subject payload itself. Gaps only this file fills: (a) this cut audits the wave266 auditor's own landing; its brief-relayed sha (`beb3066d4307`) does not resolve in this clone while its payload defers the sha honestly; (b) the cohort is fifteen seats in a 25-slot HEAD segment with 10 interleaved commits, after a 541 s gap from the previous landed commit; (c) 7 of the 15 relayed READY seconds are predecessor stamps (READY before filing) and must be quarantined, a wider failure than wave266's 2 of 18; (d) the commit and flip spans are nearly equal (93 s vs 96 s, +3 s), so lags are flat (217-235 s, mean 222 s) rather than falling — the opposite shape from wave266; (e) two sub-cohorts (fill20c and fill17) share one sweep with READY->commit legs of ~1409-1518 s vs ~274-294 s.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`, wall freeze `date -u` 2026-12-13T08:43:30Z at first measurement. Subject landed commit `538cd24` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `d1cdc52` (git50), 1 file +224, diff exactly `studies/git48-wave266-landing-1212.md`, blob `871c5a8…` equal to HEAD's blob. Exactly one commit in `--all` and on HEAD names the subject row — and exactly one names each of the other fourteen cohort rows. The fifteen allocated commits span 25 HEAD slots (06:40:30Z-06:42:03Z) with 10 interleaved commits inside the segment; the preceding commit is `7b204c92` (Feed, 06:31:29Z), 541 s before the first allocated commit. The brief-relayed sha `beb3066d4307` fails `git cat-file -t` (exit 128) in this clone; `3b9d08e371c3` (git32) also fails.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the fourteen cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing seconds and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`; (4) validate every relayed READY second against filed and commit; (5) scan the brief-relayed READY shas for resolve; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a point with its two legs named, never pooled; impossible READY relays quarantined by name; first-try stated as a bounded negative; cohort table complete 15/15 with the interleaved segment named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git48's subject row `t_2612130614297e5c2f` — the fill20c row that wrote `studies/git48-wave266-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:45:01Z, 9th of the fifteen seats zeroed in this sweep. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, are the brief's READY seconds themselves valid, and what does the sha state say about fleet hygiene?

Answer: READY->done is a measured point, 1671 s (27m51s) = 1451 s READY->landed-commit + 220 s commit->flip, because this brief relays the SEEN+READY second (2026-12-13T06:17:10Z) and sha12 (`beb3066d4307`) for git48. The landed commit (`538cd24`) carries the final bytes; the relayed sha does not resolve here, so resolve/path-carry/blob-equality are untestable in this clone. Position is 9 of 15 in commit order (06:41:21Z) and 9 of 15 in flip order (06:45:01Z) — both orders agree 15/15. First-try is a bounded negative (one commit per row). Only 8 of 15 relayed READY seconds pass the filed<=READY<=commit validation; the other 7 are predecessor stamps (READY before filing) and are quarantined. The brief relays shas for 2 seats (git32, git48) and both fail to resolve. Git48's READY->commit leg (1451 s) sits in the fill20c group's shared batch-start wait; the fill17 group's three seats waited only 274-294 s because their batch started right after READY.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:14:29Z (D, row-id decode `t_2612130614297e5c2f`)
- Hub SEEN+READY (brief relay): 2026-12-13T06:17:10Z, sha `beb3066d4307` (B, this row's fill15b brief)
- Landed commit `538cd24`: 2026-12-13T06:41:21Z (M, committer 2026-12-13T01:41:21-05:00)
- Sweep allocated commit window: 2026-12-13T06:40:30Z-06:42:03Z (M, fifteen allocated commits, 10 interleaved slots)
- Sweep flip window: 2026-12-13T06:44:11Z-06:45:47Z (B, fifteen quoted `done_at` seconds)
- Subject hub done: 2026-12-13T06:45:01Z (B, this row's fill15b brief)
- Leader zero-open probes: cited by brief as the 06:44-06:45Z era, OPEN=0 each, identical zero-set (B, this row's fill15b brief)
- This study row filed: 2026-12-13T06:55:01Z (D, row-id decode `t_2612130655018760b5`)
- This worktree HEAD: `a987ceb` (committer 2026-12-13), freeze by `date -u` 2026-12-13T08:43:30Z at first measurement (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:14:29Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->READY leg below | When git48 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for any of the fifteen seats (unlike wave266, which carried one for git50) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | same relayed second as E5, 2026-12-13T06:17:10Z | B (brief) + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) + in-artefact stanza | hub: 2026-12-13T06:17:10Z @ `beb3066d4307`; stanza: branch `burst/t_2612130614297e5c2f`, sha deferred to the row note (`studies/git48-wave266-landing-1212.md:206`) | B (hub at+sha) + A (stanza text M in blob) | The stanza names its own branch/row correctly and defers honestly; the form `READY <branch> <sha12>` is the gate's (`superleader/ready_note.py:48-65`); the hub second makes READY->done a point; the relay passes the validation leg (filed 06:14:29Z <= READY 06:17:10Z <= commit 06:41:21Z) | That the relayed sha names anything in this clone: `git cat-file -t beb3066d4307` exits 128 this run, so resolve / path-carry / blob-equality are untestable here — the builder object was not retained; the gate's prefix-match (`superleader/land_gate.py:84,142`) can only have been applied walker-side against the builder tip before pruning |
| E6 | Landed commit = pushed tip | `538cd24d14988a5d35a2032e36743b40d8a34717`, committer 2026-12-13T06:41:21Z, parent `d1cdc52` (git50), author == committer = B4L Fleet, 1 file +224, ancestor of HEAD, blob == HEAD blob (`871c5a8…`) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes); position input for E9 | The push second itself; the builder-side commit split — the builder objects are absent in this clone (E5) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T06:45:01Z | B (brief) | Flip instant; commit->flip = 220 s; position 9/15 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file on HEAD is `538cd24`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` and on HEAD names the row (`538cd24`); brief relays no FIX for git48 | M (bounded negative) | First-try CONSISTENCY; no send-back commit landed. Cohort-wide: exactly 1 commit names each of the 15 rows (measured this run) | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Cohort position | 9 of 15 in this sweep (commit order and flip order agree, 15/15) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held fifteen rows; rows landed earlier the same morning are outside this allocation |
| E10 | Zero->recover context | probes cited by brief as the 06:44-06:45Z era, OPEN=0 each, identical zero-set; this study row filed 06:55:01Z (D) | B + D | Replacement-driven refill: the study row was filed after the sweep; the refill latency is stable across waves | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> READY | 06:14:29Z -> 06:17:10Z | **161 s = 2m41s** (8.8% of row life) | D (E1 + E5-B) |
| READY -> landed commit | 06:17:10Z -> 06:41:21Z | **1451 s = 24m11s** (86.9% of READY->done) | D (E5-B + E6) |
| landed commit -> hub done | 06:41:21Z -> 06:45:01Z | **220 s = 3m40s** | D (E6 + E7) |
| READY -> LANDED (done) | **1671 s = 27m51s, a point** | 1451 + 220, identity closes exactly | D (E5-B + E6 + E7) |
| filed -> LANDED (row age) | 06:14:29Z -> 06:45:01Z | **1832 s = 30m32s** | D (E1 + E7) |

The READY->LANDED point exists only because the brief relays the hub second. Its two legs have different owners (1451 s of push/rebase-by-lander/queue/batch-start wait before the commit exists on main — the first allocated commit starts 1397 s after the first valid relayed READY (git45, 06:17:04Z), so this leg is mostly batch-start wait; 220 s of flip drain after it) and are reported separately, never pooled. Note the 1451 s READY->commit is ~1270 s shorter than wave266's 2721 s because this batch started earlier relative to READY (1397 s after the first valid READY vs wave266's 2537 s).

## Cohort table — this sweep's fifteen allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `a987ceb`; tier B READY seconds, shas and flip seconds are this row's fill15b brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The fifteen commits span 25 HEAD slots (06:40:30Z-06:42:03Z) with 10 interleaved commits inside the segment (`a890e5b9` SL-PLAN round 42 areas C D, `3626b3ba` SL-E, `2967cd15` SL-PLAN round 42 areas E F, `24490cb1` git10 wave266, `a103165c` SL-PLAN round 42 areas I, `5d6fd9f3` SL-PLAN round 42 areas A B, `1aee6e46` git4 wave266, `2289734a` git5 wave266, `86149126` SL-G, `0d2df294` git22 wave266b); the preceding commit is `7b204c92` (Feed, 06:31:29Z), 541 s before the first allocated commit. These fifteen are the allocated zeroed seats, not a claimed complete drain census. Tier warnings, stated here and never pooled: 7 of 15 relayed READY seconds are predecessor stamps (READY before filing) and are quarantined (git36, git39, git31, git40, git38, git43, git42); the remaining 8 are valid. The valid READY set splits into two sub-cohorts: fill20c (git45, git49, git46, git50, git48) with READY 06:15:58Z-06:17:30Z and READY->commit 1409-1518 s; fill17 (git32, git35, git33) with READY 06:37:05Z-06:37:29Z and READY->commit 274-294 s. The two brief-relayed shas (git32 `3b9d08e371c3`, git48 `beb3066d4307`) both fail to resolve. Lags (commit->flip, n=15): min 217 s, max 235 s, mean 222.0 s, median 221.0 s; band 18 s — flat because the commit and flip spans are nearly equal (93 s vs 96 s, +3 s), the opposite shape from wave266 (-300 s span difference, falling lags). Dwell (last allocated commit -> first allocated flip) = 128 s.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---|---|---|---|---|---|---|---:|---|---|
| 1 | git36 | `t_26121306141022170f` | `1c612fa` | 06:40:30 | 06:09:38 ⚠ | 06:44:11 | 221 | 93 + 128 + 0 | n/p (predecessor stamp) |
| 2 | git45 | `t_2612130614238f9fcb` | `c257d0f` | 06:40:33 | 06:17:04 | 06:44:15 | 222 | 90 + 128 + 4 | 1631 / 1409 |
| 3 | git39 | `t_261213061415e08aba` | `36b7403` | 06:40:38 | 06:11:32 ⚠ | 06:44:24 | 226 | 85 + 128 + 13 | n/p (predecessor stamp) |
| 4 | git31 | `t_261213061407860e74` | `a0bd0f4` | 06:40:42 | 06:11:24 ⚠ | 06:44:37 | 235 | 81 + 128 + 26 | n/p (predecessor stamp) |
| 5 | git49 | `t_2612130614307091a1` | `21a108d` | 06:41:02 | 06:17:30 | 06:44:46 | 224 | 61 + 128 + 35 | 1636 / 1412 |
| 6 | git40 | `t_261213061416e24769` | `866024b` | 06:41:09 | 06:12:30 ⚠ | 06:44:49 | 220 | 54 + 128 + 38 | n/p (predecessor stamp) |
| 7 | git46 | `t_261213061424722eed` | `3d08551` | 06:41:12 | 06:15:58 | 06:44:52 | 220 | 51 + 128 + 41 | 1734 / 1514 |
| 8 | git50 | `t_261213061432ceef4c` | `d1cdc52` | 06:41:16 | 06:15:58 | 06:44:56 | 220 | 47 + 128 + 45 | 1738 / 1518 |
| 9 | **git48 (this seat)** | **`t_2612130614297e5c2f`** | **`538cd24`** | **06:41:21** | **06:17:10** | **06:45:01** | **220** | **42 + 128 + 50** | **1671 / 1451** |
| 10 | git38 | `t_2612130614133f60bf` | `70eb367` | 06:41:32 | 06:09:38 ⚠ | 06:45:12 | 220 | 31 + 128 + 61 | n/p (predecessor stamp) |
| 11 | git43 | `t_261213061420586a3e` | `c96f59b` | 06:41:48 | 06:11:51 ⚠ | 06:45:25 | 217 | 15 + 128 + 74 | n/p (predecessor stamp) |
| 12 | git32 | `t_261213062238af7953` | `d5b2373` | 06:41:51 | 06:37:08 | 06:45:30 | 219 | 12 + 128 + 79 | 502 / 283 |
| 13 | git42 | `t_26121306224394c05d` | `4ae8183` | 06:41:53 | 06:12:49 ⚠ | 06:45:34 | 221 | 10 + 128 + 83 | n/p (predecessor stamp) |
| 14 | git35 | `t_2612130622418e77c9` | `929d1dd` | 06:41:59 | 06:37:05 | 06:45:40 | 221 | 4 + 128 + 89 | 515 / 294 |
| 15 | git33 | `t_261213062239ad943e` | `7f06cd3` | 06:42:03 | 06:37:29 | 06:45:47 | 224 | 0 + 128 + 96 | 498 / 274 |

Derived cohort numbers (all stdlib, this run): allocated commit span **93 s**, flip span **96 s**, span difference **+3 s**, dwell (last allocated commit -> first allocated flip) **128 s**; lags n=15, min 217 s, max 235 s, band 18 s, mean 222.0 s, median 221.0 s; order preservation 15/15 (commit order == flip order). Valid READY stamps: 8 of 15 (filed <= READY <= commit), of which 5 are fill20c (READY 06:15:58Z-06:17:30Z; READY->done 1631-1738 s, mean 1679.0 s; READY->commit 1409-1518 s, mean 1460.8 s) and 3 are fill17 (READY 06:37:05Z-06:37:29Z; READY->done 498-515 s, mean 505.0 s; READY->commit 274-294 s, mean 283.7 s). Invalid (predecessor) stamps: 7, with READY 106-594 s before filing (git36 272 s, git38 275 s, git31 163 s, git39 163 s, git43 149 s, git40 106 s, git42 594 s). Git48's 1671 s sits in the fill20c tight band because its READY second is inside the shared 06:15:58Z-06:17:30Z cluster (92 s span), not because its queue leg is seat-specific. If the 7 invalid stamps were pooled naively, the 15-row READY->done mean would read (8 valid mean 1240.6 s plus 7 impossible values) — the pooling trap the quarantine exists to stop; the impossible values (READY before filing) cannot describe this wake's READY instant at all. Cross-wave: wave266 — commit span 387 s, flip span 87 s, dwell 138 s, lags 225-525 s on span difference -300 s, segment 20 allocated in 25 slots after a 604 s gap; wave259b tranche 2 — commit span 236 s, flip span 55 s, dwell 124 s, lags 179-378 s on -181 s, segment 10 consecutive commits after a 798 s gap; wave268 (this) — commit span 93 s, flip span 96 s, dwell 128 s, lags 217-235 s on +3 s, segment 15 allocated in 25 slots after a 541 s gap. Dwell now reads 116-138 s across four waves (128 s here): the lander's post-commit wait stays the stable pacing number, while the lag band shape depends entirely on the span difference.

## READY hygiene across the cohort (measured 2026-12-13)

Machine-checkable means a quote that (a) resolves in this clone, (b) whose tree carries that seat's payload file, and (c) whose subject names that seat's row — plus (d) whose payload blob equals the landed commit's payload blob. (a)-(c) are wave252's test; (d) was forced by wave256's measurement. Two quote sources were tested this run: the two brief-relayed READY shas, and (none) payload READY stanzas, because no wave268 study file exists yet in this clone (none landed). Every quoted sha was tested with `git cat-file -t`.

| Seat | Quote source | Quoted sha | (a) Resolves? | Verdict |
|---|---|---|---|---|
| git32 | brief relay | `3b9d08e371c3` | **NO** (exit 128) | red on (a); builder object absent |
| git48 | brief relay (subject) | `beb3066d4307` | **NO** (exit 128) | red on (a); payload deferral honest (`studies/git48-wave266-landing-1212.md:206`) |

0 of 2 brief-relayed READY shas pass leg (a); both are absent builder objects in this clone. No payload quotes exist yet for this wave (no wave268 study files landed), so the hygiene scan is limited to the brief-relay leg. This is the standing pattern: wave266 measured 0 of 12 testable quotes passing (11 absent payload quotes, 1 wrong-row, 4 of 4 brief relays absent, 6 deferrals); wave268 now adds 2 more absent brief relays. A sha embedded in a file can never name the commit that lands the file; quoting the first-add builder commit is quotable only while that object survives in the reader's clone, which wave after wave shows it does not reliably do. No test in `tests/` scans landed payload READY stanzas or brief-relayed READY shas for resolve+tree+row+blob match (the wave256 grep finding stands; no scanner was added since). Eighth consecutive measured wave of absent/wrong-row shas: wave232 wrong-row, wave240 wrong-row, wave249 all-absent (0 of 20), wave252 0 of 15, wave256 0 of 10 blob-equal, wave259b 0 of 9, wave266 0 of 12 testable quotes, wave268 0 of 2 brief relays.

## Findings

**F1 — New this wave: 7 of 15 relayed READY seconds are predecessor stamps (READY before filing), and must be quarantined, not averaged.** Git36's relayed SEEN+READY (06:09:38Z) predates its own filing decode (06:14:10Z) by 272 s; git38 by 275 s; git31 and git39 by 163 s; git43 by 149 s; git40 by 106 s; git42 by 594 s (READY 06:12:49Z vs filed 06:22:43Z). All seven pass READY <= commit (none after commit), but all seven fail filed <= READY, so none can be this wake's READY instant. This is the wave263 git24 predecessor-stamp shape, now 7 of 15 instead of 1 of 18 — a wider failure than wave266's 2 of 18. The validation is three comparisons any reader can do (filed <= READY <= landed commit); this brief is the second allocation in this seat's series to need it visibly, and the first where the failure is the majority of one sub-cohort (the fill20c group: 5 of its 10 seats are predecessor stamps, while all 5 fill20c valid READY stamps and all 3 fill17 valid READY stamps pass).

**F2 — The sha split persists an eighth wave, now on the brief-relay leg: 2 of 2 brief relays absent.** The subject chain carries `beb3066d4307` (brief relay, absent here), a deferral (payload, `studies/git48-wave266-landing-1212.md:206`), and `538cd24` (landed commit). Cohort-wide the brief now relays shas for 2 seats (git32, git48) where wave266 relayed 4 of 20 — adoption of the relay shrank, resolvability stayed 0. Any single-sha citation from this chain is still wrong unless the reader picks the landed commit — or the stanza defers, as git37/git45/git48's do (`studies/git37-wave259b-landing-1212.md:506`, `studies/git45-wave259-landing-1212.md:312`, `studies/git48-wave266-landing-1212.md:206`).

**F3 — READY->LANDED is a point (1671 s) whose dominant leg is a shared batch-start wait, and the cohort splits into two sub-cohorts.** 1451 s (86.9%) elapsed between the hub READY second and the landed commit existing on main; only 220 s (13.1%) is commit->flip. For the 8 valid seats READY->done spans 498-1738 s, but it is not one population: the 5 fill20c seats (READY 06:15:58Z-06:17:30Z) waited 1409-1518 s (READY->commit) because their batch started 1397 s after the first valid READY, while the 3 fill17 seats (READY 06:37:05Z-06:37:29Z) waited only 274-294 s because their batch started right after READY. Pooling the two sub-cohorts as one "READY->LANDED wait" hides the batch schedule the fleet can actually move; wave266's subject read 2721 s READY->commit on the same shared schedule, 1270 s longer because that batch started 2537 s after the first regular READY.

**F4 — The lag band is flat because the commit and flip spans nearly cancel.** Span difference +3 s = flip span 96 s - commit span 93 s; the lag band is 18 s (217-235 s), nearly flat, where wave266's -300 s span difference produced a 300 s falling band (525 s -> 225 s) and wave259b's -181 s produced 199 s. Git48's 220 s is position 9 (tail 42 s), not its speed — but unlike wave266, position barely moves the lag here. Dwell is again the stable number: 128 s here, 138 s in wave266, 124 s in wave259b, 116 s in wave256. Name the gap (541 s from `7b204c92` Feed) and the interleave (10 commits) every time; unlabelled, the segment looks like a slow lander period.

**F5 — Filed->READY is 8.8% of this row's life and remains the least instrumented leg.** 161 s from filing (2026-12-13T06:14:29Z) to the hub READY second, against 1671 s READY->done. Inside that 161 s sit claim (NIC, E2), mirror recovery (NIC, E3), build, and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second for any of the fifteen seats. The cohort carries valid filed->READY legs for 8 of 15 (fill20c 86-180 s, fill17 864-890 s); the 7 predecessor stamps cannot contribute a filed->READY leg at all.

**F6 — First-try is a bounded negative, cohort-wide, with builder restatements invisible.** Exactly one commit in `--all` names the subject row, and exactly one names each of the other fourteen cohort rows; the brief relays no FIX for any of the fifteen. The subject payload records a deferral rather than a builder split (`studies/git48-wave266-landing-1212.md:206`), yet the relayed builder sha still does not resolve here — the lander's squash (`538cd24`, 1 file +224) is the sole retained object. This is consistency with a first READY for the whole sweep, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F7 — The zero->recover cycle measured again, twice-probed, identical zero-set.** The last flip (git33) landed at 06:45:47Z; the probes cited by the brief sit in the 06:44-06:45Z era with OPEN=0 each and an identical zero-set; this study row was filed after the sweep (06:55:01Z). Same shape as wave266 (probes 06:08:09Z + 06:11:06Z, row filed 203 s after the second probe) and wave259b (probes 04:50:16Z + 04:52:22Z, row filed 167 s later). A one-study-per-seat replacement pipeline's steady state is OPEN=0 between the flip and the refill; the refill latency (~167-208 s from second probe) is stable across waves — it is not the bottleneck the probes make it look like.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — validate every relayed READY second before it is used: a relayed stamp must satisfy filed (row-id decode) <= READY <= landed commit, or it is quarantined by name and excluded from every READY statistic.** This wave is the first in this seat's series where the majority of one sub-cohort fails the test: 7 of 15 predecessor stamps (5 of 10 fill20c seats), vs wave266's 2 of 18 and wave263's 1 of 1 (F1); pooling them would inject stamps that cannot be this wake's READY instant. The check is three `datetime` comparisons on records every brief already carries, and it turns an impossible stamp from a silent poisoned mean into a named quarantine with the raw pair preserved in the cohort table. First testable step: extend the study CHECK to assert the inequality per allocation line and fail red on the 7 predecessor relays (git36, git39, git31, git40, git38, git43, git42). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Build the red test waves232/240/249/252/256/259b/266 ranked first and wave268 re-specifies with the brief-relay leg: scan every landed payload's READY stanza AND every brief-relayed READY sha and fail when a quoted sha does not resolve in a fresh clone of main, does not carry that payload's path in its tree, names another row's commit, or its payload blob differs from the landed commit's payload blob — unless the stanza explicitly defers the sha to the row note.** Wave268 measures 0 of 2 brief relays passing (both absent); eighth consecutive measured wave with no scanner in `tests/` — a fault corrected eight times in prose gets a test (S07). First testable step: for each quoted sha, assert resolve + tree-carries-path + subject-names-row + blob-equality against the HEAD commit naming that row, or an explicit deferral; red on `beb3066d4307` (exit 128) and `3b9d08e371c3` (exit 128), green on deferrals and on landed squashes. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Relay the final builder tip sha (not the first commit), labelled by tier — seconds for every seat, sha for every seat.** This brief: 8 of 15 seconds? no — 15 of 15 seconds (git4/git5 none in wave266; here all fifteen carry READY seconds) and 2 of 15 shas, both absent here. The second is what makes READY->done a point (1671 s here, F3) instead of a bracket; the tip sha is what makes the chain falsifiable (lesson 2's green case). Zero code, available on the next brief — but only useful once lesson 1's validation quarantines the stamps that fail it. | 5 | 5 | 5 | 5 | 2 | **22** |
| 4 | **Quote the span difference and the segment construction before any lag comparison.** Wave268: +3 s (96 - 93), so the 217-235 s band is flat and git48's 220 s is position 9, not speed (F4); the segment is 15 allocated in 25 slots after a 541 s gap with 10 interleaved commits — say which, every time. One subtraction plus one gap/interleave count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 | **Carry the claim/BURST-404 second into the allocation line.** Git48's filed->READY leg is 161 s this cut but the cohort carries no claim relay for any of the 15 seats (E2 NIC), so filed->READY cannot be split into claim wait vs build; wave266 carried it for 1 of 20. Without it, that leg cannot be split. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — quarantine impossible READY stamps by validation, measured for the second time this seat's series (wider this wave).** Lessons 2-4 are the standing set (red test 23 with the brief leg, span-difference 23, relay 22); lesson 1 outranks them because it is the only one that protects every other number in the brief: without it, the 7 predecessor seconds poison any READY->done mean before any sha or lag analysis begins, and the fix is three comparisons on records already relayed. Lesson 2 (23, tied score broken by being the standing eighth-wave test) remains the only option that makes the sha chain falsifiable in CI rather than in studies, and lesson 4 (23) should ship as the cohort-table header on the next brief regardless; neither protects the READY seconds lesson 1 quarantines.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the 06:17:10Z READY second is brief-relayed (B-tier), and if that relay names the SEEN second rather than READY, the 1671 s point overstates READY->done by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so the bias is sub-second to seconds, not minutes).
- The seven quarantined stamps are graded impossible against the filing decode under the code form (READY written from the branch tip before landing, `burst/supervisor.py:532,537-538`). Alternative explanations — a predecessor row's stamp relayed (the wave263 git24 shape), a late re-READY or a mis-copied second — are not distinguished here; either way the stamp cannot serve as this landed commit's READY instant, which is all the quarantine claims. The raw pairs stay in the cohort table, reversible.
- The 1451 s READY->commit leg bundles push, rebase-by-lander, queue and batch-start wait; the split among those is not observable in-clone and is not guessed. The batch-start reading rests on the first allocated commit time (06:40:30Z, M) minus the first valid relayed READY second (06:17:04Z, B).
- Builder-object absence is clone-dependent: a clone retaining the builder refs would pass leg (a) for the absent quotes and fail them on later legs instead. Legs (b)-(d) are therefore untestable for those quotes here and are recorded untestable, never passed; the ranked test must run against a fresh clone of main, where retention is not assumed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F6).
- Open counts are B-tier (per-seat OPEN=0 cited by brief); no absolute board count is claimed.
- The fifteen-seat cohort is this brief's allocation; tranche rows with flips earlier the same morning are not folded into the wave statistics. Scoped landed >=1343 (cycle268) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15b brief: fifteen-seat allocation with `done_at` seconds (git36 2026-12-13T06:44:11Z … git33 06:45:47Z; git48 06:45:01Z); SEEN+READY relays for 15 seats (git48 06:17:10Z @ `beb3066d4307`, git32 06:37:08Z @ `3b9d08e371c3`, others 06:09:38Z-06:37:29Z), git36/git38 "06:09:38Z-era per notes"; probes 06:44-06:45Z era OPEN=0 each; scoped landed >=1343 (cycle268) | 2026-12-13 | tool (60d) | E4, E5, E7, E9, E10, cohort table, F1-F7 |
| S2 | Landed commits replayed this run at HEAD `a987ceb`: `538cd24` (git48, parent `d1cdc52`, commit 2026-12-13T06:41:21Z, +224) and the fourteen cohort commits 06:40:30Z-06:42:03Z in 25 HEAD slots with 10 interleaved, preceded by `7b204c92` (Feed, 06:31:29Z, 541 s gap), author == committer = B4L Fleet, all ancestors of HEAD; subject blob == HEAD blob (`871c5a8…`) | 2026-12-13 | tool (60d) | E6, E8, E9, cohort table, F2-F6 |
| S3 | In-artefact READY stanza in the subject payload: `studies/git48-wave266-landing-1212.md:206` (READY branch; sha deferred to the row note); brief-relayed `beb3066d4307` fails `git cat-file -t` this run (measured) | 2026-12-13 | tool (60d) | E5, F2, hygiene scan |
| S4 | Brief-relayed READY shas tested this run: `beb3066d4307` (git48) and `3b9d08e371c3` (git32) both exit 128 on `git cat-file -t`; no wave268 payload studies exist yet in this clone, so no payload quotes to scan | 2026-12-13 | tool (60d) | Hygiene scan, F2, lesson 2 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`, last touch 2026-12-12), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then READY machine writers) | 2026-12-12 | tool (60d) | E2-E5 tiering, F1 validation form, Risks |
| S6 | tool `superleader/land_gate.py:84,110-148` (last touch 2026-12-09) — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match against branch head (`_prefix_ok` :84, used :142) | 2026-12-09 | tool (60d) | E5, E8, F6 |
| S7 | tool `superleader/ready_note.py:48-65` (last touch 2026-12-08) — the `READY <branch> <sha12>` writer form | 2026-12-08 | tool (60d) | E5, hygiene scan form |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC; last touch 2026-12-11) — subject -> 2026-12-13T06:14:29Z; git36 -> 2026-12-13T06:14:10Z; this row -> 2026-12-13T06:55:01Z | 2026-12-11 | method (2y) | E1, E10, F1 |
| S9 | `studies/git48-wave266-landing-1212.md` (git48, 2026-12-13) — predecessor cut and subject payload: 0-of-12 hygiene scan, 20-seat clean segment, tail+dwell+flush method, READY-stanza-test ranking, dwell 138 s, deferral form at `:206` | 2026-12-13 | method (2y) | F2-F7, lessons, cross-wave |
| S10 | tool `studies/evidence-sha-discipline-1210.md` (2026-12-11) — a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-11 | tool (60d) | F2, lesson 2 |
| S11 | tool `tools/study_freshness_check.py` (last touch 2026-12-10) — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S11 = 11 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-08). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git48-wave268-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave268-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave268-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log HEAD --grep=t_2612130614297e5c2f --oneline` (1 line); `git rev-parse 538cd24:studies/git48-wave266-landing-1212.md` == `git rev-parse HEAD:studies/git48-wave266-landing-1212.md`; `git cat-file -t beb3066d4307` exits 128 (absent builder object); `git cat-file -t 3b9d08e371c3` exits 128 (absent builder object)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `a987ceb`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave268-landing-1212.md
39
# >=5 dated sources verified (11 sources S1-S11 above, all in class at the 2026-12-13 reference); 39 dated lines
$ python3 tools/study_freshness_check.py studies/git48-wave268-landing-1212.md
studies/git48-wave268-landing-1212.md: dated=25 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 25 dated lines (60-day tool threshold), oldest 2026-12-08
$ git log HEAD --grep=t_2612130614297e5c2f --oneline
538cd24 SL-GOAL study git48-wave266-landing-1212 [fill20c] (burst agent git48, row t_2612130614297e5c2f)
# exactly one HEAD commit names the subject row -> first-try bounded negative (E8, F6)
$ git rev-parse 538cd24:studies/git48-wave266-landing-1212.md ; git rev-parse HEAD:studies/git48-wave266-landing-1212.md
871c5a8e800590aa82128673963c1d25a33c8f79
871c5a8e800590aa82128673963c1d25a33c8f79
# PASS-EQUIV landed==HEAD blob (E6)
$ git cat-file -t beb3066d4307
# fatal: Not a valid object name beb3066d4307 (exit 128)
# absent builder object, as graded in E5/F2 — an expected red leg, not a check failure
$ git cat-file -t 3b9d08e371c3
# fatal: Not a valid object name 3b9d08e371c3 (exit 128)
# absent builder object, as graded in E5/F2 — an expected red leg, not a check failure
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 84.87s
# suite green on this run (exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130655018760b5`; sha is the commit carrying this file alone, recorded on the row note with the CHECK output (Done-when 3) — a sha embedded in this file can never name the commit that lands it (F2's structural pattern, stated rather than hidden; the subject payload's own deferral form at `studies/git48-wave266-landing-1212.md:206`). Subject landed commit `538cd24d14988a5d35a2032e36743b40d8a34717` (git-measured, ancestor of HEAD, blob-equal to HEAD). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git48-wave268-landing-1212.md (new — this file only)