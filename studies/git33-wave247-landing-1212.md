# git33 wave247 landing 1212: audited row t_261213003940f65e71 SEEN+READY 2026-12-13T01:27:46Z -> squash 357ccf0 01:41:12Z -> done 01:44:53Z — READY->LANDED 1027 s (806 s to squash + 221 s flip, the cohort median flip lag), position 13 of 21 by squash and by flip, and the wave241 payload's deferred READY sha still the only sha form this seat ships

Study date: 2026-12-13

Slug: `git33-wave247-landing-1212` · Seat: git33 · Allocation row: `t_26121301521131bed1` (SL-GOAL fill21, cycle247 replacements) · Subject row: `t_261213003940f65e71` (SL-GOAL fill20, cycle241 replacements; the row that wrote `studies/git33-wave241-landing-1212.md`; brief-relayed done 2026-12-13T01:44:53Z, SEEN+READY 01:27:46Z) · Landed squash: `357ccf07eeb07ea50d13da9209a111430ee0d334` (git-measured; ancestor of HEAD `325df53` at this freeze)

FILES: studies/git33-wave247-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git33-wave247-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git33-wave247-landing-1212.md` -> 0 lines;
brief CHECK RED first: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave247-landing-1212.md`
-> `No such file or directory`, exit 2. No row landed this slug first, so this
file is written. This row's brief is readable in full here, so the
brief's "wait for BRIEF-MIRROR" rule for brief-not-readable rows is not triggered.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same
absence is recorded in-tree by `studies/git33-wave241-landing-1212.md:20-24` and
`studies/git44-wave244-landing-1212.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git33-wave247-landing-1212.md` answering one
  question: seat git33's just-landed row `t_261213003940f65e71` — the fill20 row
  that wrote `studies/git33-wave241-landing-1212.md` — flipped done at
  2026-12-13T01:44:53Z after SEEN+READY at 01:27:46Z, one of twenty-one seats
  zeroed by the 01:44:18Z-01:45:19Z sweep (leader probes 01:46:06Z + 01:48:55Z,
  OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked
  fleet lesson (first = do first)? Done-when: stand-down measured; evidence
  table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked
  conclusion, only this file committed, brief CHECK >= 5, full suite green.

- **BEST:** Extend this seat's own audit relay, do not rebuild it. The tier
  discipline (M/B/D/P/NIC), freeze-times block and point-value latency form come
  from the subject payload `studies/git33-wave241-landing-1212.md` (2026-12-12)
  and the newest sibling cut `studies/git44-wave244-landing-1212.md` (2026-12-13).
  What is new here, measurable nowhere earlier for this seat: (1) the wave241
  payload itself shipped the deferred READY placeholder it had named as a cost
  (`<sha from git rev-parse HEAD>`, wave241 file line 408), so its subject row
  is the first in this seat's relay whose own READY sha form is auditable from
  the payload alone; (2) the full 21-row wave247 squash cluster is in this
  clone (01:40:27Z-01:41:56Z), so squash order vs flip order and the
  squash->flip lag band are measured for the whole cohort, not relayed;
  (3) this seat's refill leg after the last flip can now be priced a fourth
  time (62 s -> 360 s -> 481 s -> 412 s).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `325df53`. Git (M):
  landing squash `357ccf07eeb07ea50d13da9209a111430ee0d334` (author ==
  committer, 2026-12-12T20:41:12-05:00 = 2026-12-13T01:41:12Z; parent
  `6cb6a9e` = git14's wave239 squash; 1 file `studies/git33-wave241-landing-1212.md`
  +443; blob `73c9f931bfec61b22948cb467e0b6f0c07bdcede` at squash == at HEAD;
  ancestor exit 0; exactly one commit in `--all` names the subject row).
  Brief relays (B): SEEN+READY 01:27:46Z, done 01:44:53Z, and the same pair for
  the other twenty seats (READY 01:25:34Z git22 -> 01:28:52Z git30; done
  01:44:18Z git22 -> 01:45:19Z git30); leader probes 01:46:06Z + 01:48:55Z
  OPEN=0 each; scoped landed >=1074 (cycle247). Code read at HEAD (M):
  `notes_of` still drops note `at` (`burst/supervisor.py:102-106`); the push
  path posts `SEEN: pytest ...` then `READY <branch> <sha[:12]>`
  (`burst/supervisor.py:537-538`). No claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE,
  FIX or resolved READY-sha second is relayed for git33 in the allocation, so
  those legs stay NIC below, named and never filled.

- **PLAN:** (1) stand-down slug probe + brief CHECK RED first (done, above);
  (2) replay the subject squash (resolve, parent, ancestor, stat, blob
  equality, single-commit negative for FIX); (3) decode both row ids and
  compute every leg with stdlib `datetime`, READY->LANDED decomposed as
  READY->squash + squash->flip; (4) recompute the 21-row cohort series from the
  brief pairs and the 21 squash instants from git, and test FIFO
  (squash position vs flip position); (5) price this seat's refill leg a fourth
  time against the series recorded in the wave241 payload; (6) re-check the
  wave241 rank-1 lesson for adoption at this freeze; (7) >=5 dated sources,
  ranked lessons; (8) brief CHECK, freshness tool and full suite via the
  checker sub-agent, output pasted below; (9) commit only this file.

- **DONE-10/10:** this file exists non-empty; stand-down measured before the
  first body line; evidence table carries row ids + timestamps + LANDED sha
  with a tier per leg; READY->LANDED a point (1027 s = 806 + 221) with every
  input tiered; >=5 dated sources inside their classes; ranked conclusion with
  a named first step; brief CHECK >= 5 with its own output pasted; committed
  diff lists only this studies file (the pre-existing harness `opencode.json`
  edit, present at freeze, is excluded per seat precedent); suite green.

## Question

Seat git33's subject row `t_261213003940f65e71` — the fill20 row that wrote
`studies/git33-wave241-landing-1212.md` — was flipped done on the hub at
2026-12-13T01:44:53Z, zeroing the seat with twenty others in the
01:44:18Z-01:45:19Z sweep (leader probes 01:46:06Z and 01:48:55Z, OPEN=0 each).
What legs are repo-provable, what is the READY->LANDED latency, was it
first-try or a FIX round, where does it sit in the wave247 drain, and what
should the fleet do first for the next wave?

Answer in its own terms: the landing half is fully git-provable (squash
`357ccf0` 01:41:12Z, position 13 of 21 by squash and by flip — FIFO held
21/21 — 1 file +443, blob byte-identical at HEAD, exactly one commit names
the row). READY->LANDED is a point, **1027 s = 806 s (READY->squash) + 221 s
(squash->flip)**, and 221 s is exactly the cohort median flip lag (band
203-231 s over 21 rows). The one rule that decides what to do first is still
**H01** through this seat's history: `notes_of` still drops `at`
(`burst/supervisor.py:102-106`, measured 2026-12-13), so every leg above exists
only because a brief happened to relay hub seconds in prose — keep `at` in
`notes_of` (rank 1 below), now re-checked for the third consecutive generation
of this seat and still not adopted. The refill leg improved from 481 s to
412 s after the last flip, but that is lesson 2, not lesson 1.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T00:39:40Z (D, row-id decode `t_261213003940`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: no seconds relayed for git33 (B/NIC ordering only)
- SEEN+READY (joint relay): 2026-12-13T01:27:46Z (B)
- Landed squash commit `357ccf0`: 2026-12-13T01:41:12Z (M; author 2026-12-12T20:41:12-05:00)
- Subject hub LANDED flip (`done_at`): 2026-12-13T01:44:53Z (B)
- Wave247 cohort: squashes 01:40:27Z-01:41:56Z (M); flips 01:44:18Z-01:45:19Z (B)
- Leader zero-open probes: 2026-12-13T01:46:06Z and 01:48:55Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T01:52:11Z (D, row-id decode `t_261213015211`)
- This worktree HEAD: `325df53` (committer 2026-12-12T21:01:05-05:00 = 2026-12-13T02:01:05Z), wall freeze 2026-12-13T02:04:08Z (`date -u` this run)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **P** = quoted by the landed payload; **NIC** = not in
this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T00:39:40Z | D | The row existed by this instant, 574 s after this seat's wave241 flip 00:30:06Z (P, wave241 file E15) | When git33 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for git33 in the fill21 allocation (the brief's BURST-404 rows are the fill3g seats, git33 not named) | B (negative) | This row walked the plain claim -> push path; no mirror leg opened the chain | Any hub second for these legs (NIC) |
| E3 | SEEN line (pytest) | push path posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`, M code); brief relays SEEN+READY jointly at 01:27:46Z | M (code) + B (second) | A SEEN preceded the READY on the push path | The SEEN text or its separate second (none relayed) |
| E4 | READY at/by/sha | at 01:27:46Z (B); by git33 (seat identity, B); sha: payload defers it — `READY burst/t_261213003940f65e71 <sha from git rev-parse HEAD>` (P, wave241 file line 408); the hub note itself carried a resolved 12-char sha (`burst/supervisor.py:538`, M code) but that sha is absent in this clone | B + P + M (code) | A checked READY existed at that second; the in-file sha form is a placeholder, named as a cost by the payload itself (wave241 file lines 404-408) | The pushed tip sha (NIC) |
| E5 | Landed squash | `357ccf07eeb07ea50d13da9209a111430ee0d334`, parent `6cb6a9e` (git14's wave239 squash), author == committer, 01:41:12Z, 1 file +443 | M | The payload, identity and single file | The builder head — the commit is lander-rewritten |
| E6 | Squash equivalence | blob `73c9f931bfec61b22948cb467e0b6f0c07bdcede` at `357ccf0` == at HEAD `325df53`; ancestor exit 0; exactly 1 commit in `--all` names the row | M | Nothing was lost after landing; the payload persists byte-for-byte to this freeze | Equality against the builder's original bytes (no builder object survives, E4) |
| E7 | LANDED note / flip | sha `357ccf0`, at 01:44:53Z | M (sha) + B (at) | The row left the seat at this instant; squash->flip = 221 s | Hub seconds beyond the relayed `done_at` |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names `t_261213003940f65e71` (M); no FIX relayed for git33 in the allocation (B) | M + B | Bounded negative: no FIX round after READY stood at flip time, so the K05 hold never armed | A FIX with no new commit, or a retry inside the builder branch — invisible here |
| E9 | READY->LANDED | **1027 s** point = 806 s READY->squash (B+M) + 221 s squash->flip (M+B) | B + M | This row's leg decomposes exactly and closes: 806 + 221 = 1027 | The split of the 806 s into queue wait vs lander pass time (NIC) |
| E10 | Cohort position | READY->done 1027 s is the 9th-shortest of 21 (median 1039 s, mean 1041.8 s, min 987 s git30, max 1124 s git22 — recomputed this run from the 21 brief pairs); squash position 13/21 == flip position 13/21; FIFO squash-order == flip-order 21/21 (M+B); squash->flip lags 203-231 s, median 221 s = this row's lag | B + M | git33 sat mid-cohort on every measure; the drain is a FIFO queue with a near-constant ~221 s flip lag, not a seat-speed signal | Seat effort (position is queue arithmetic, F4) |
| E11 | Row service | filed->READY 2886 s = 73.8% of filed->done 3913 s; filed->squash 3692 s | D + B + M | The long pole is pre-READY, as in every prior wave of this seat | The internal split of the 2886 s (claim/dispatch/work are NIC here) |
| E12 | Refill legs (this seat, trailing the last flip) | wave216 filing 62 s after its last flip (P) -> wave230 360 s (P) -> wave241 481 s (P) -> this fill21 row: filed 438 s after this seat's own flip 01:44:53Z, 412 s after the cohort's last flip 01:45:19Z, 196 s after probe 2 (D+B) | D + B + P | The trailing refill leg improved 481 s -> 412 s but remains 6.6x the first measured value (62 s); probe 2 -> filing is 196 s of the 412 s | The trigger rule inside the leader (probe vs flip event) — brief-relayed only |
| E13 | Payload chain | 13 existing `studies/git33-*.md` files at HEAD (counted M this run; this file is the 14th); the subject payload audits wave230, whose subject audited wave216 — this study audits the wave241 author's row, so the relay continues one wave deep per row | M + P | The seat's rows form an audit relay; the deferred-sha form and the `notes_of` lesson are inherited, not re-derived | Gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 00:39:40Z -> 01:27:46Z | **2886** |
| SEEN+READY -> landed squash | 01:27:46Z -> 01:41:12Z | **806** |
| landed squash -> hub flip | 01:41:12Z -> 01:44:53Z | **221** |
| READY->LANDED (total) | 01:27:46Z -> 01:44:53Z | **1027** |
| filed -> LANDED (total) | 00:39:40Z -> 01:44:53Z | **3913** |
| READY spread (cohort) | 01:25:34Z git22 -> 01:28:52Z git30 | **198** |
| flip spread (cohort) | 01:44:18Z git22 -> 01:45:19Z git30 | **61** |
| squash spread (cohort) | 01:40:27Z git22 -> 01:41:56Z git30 | **89** |
| own flip -> probe 1 / probe 2 | 01:44:53Z -> 01:46:06Z / 01:48:55Z | **73 / 242** |
| probe 2 -> this row filed | 01:48:55Z -> 01:52:11Z | **196** |
| own flip -> this row filed | 01:44:53Z -> 01:52:11Z | **438** |

Cohort READY->done series (21 brief pairs, recomputed this run): min 987 s
(git30), median 1039 s, mean 1041.8 s, max 1124 s (git22); this row 1027 s,
9th-shortest. READY spread 198 s compressed to a 61 s flip spread because
squash order == flip order held 21/21 with squash->flip lags in a 203-231 s
band — the lander drained the queue in order at a near-constant flip lag, so
a row's READY->done position is its queue position, not its speed.

## Findings

1. **PASS-EQUIV holds for the landed squash: `357ccf0` blob == HEAD blob for
   `studies/git33-wave241-landing-1212.md`** (`73c9f931bfec61b22948cb467e0b6f0c07bdcede`
   both sides, ancestor exit 0). The subject row wrote the wave241 study; this
   cut audits that audit's author row, and the landed content is byte-for-byte
   what HEAD carries (E5, E6).

2. **READY->LANDED is a point: 1027 s = 806 s + 221 s, and the flip leg is the
   cohort median.** The 221 s squash->flip lag sits in a tight 203-231 s band
   over all 21 rows (median 221 s). Whatever varies between seats in this wave
   lives in the 806 s READY->squash leg (queue wait plus lander pass), not in
   the flip (E9, E10).

3. **FIFO held 21/21, so latency position is queue arithmetic.** Squash order
   == flip order for every seat; git33 is 13th by both. READY spread (198 s)
   compressed to flip spread (61 s) because rows entered the squash cluster in
   READY order. Reporting a seat's READY->done rank as a speed measure would
   misread this wave entirely (E10).

4. **First-try is a bounded negative.** Exactly one commit in `--all` names
   the subject row and the allocation relays no FIX for git33, so no FIX round
   after READY stood at flip time (consistent with `superleader/land_gate.py`
   holding on a post-READY FIX). An intra-branch retry would leave no trace
   here and is not claimed either way (E8).

5. **The payload shipped the deferred READY placeholder it had itself named.**
   The wave241 file's READY section posts `<sha from git rev-parse HEAD>`
   (line 408) while noting the predecessor form deferred the same way
   (lines 404-408). The hub note carried a real 12-char sha
   (`burst/supervisor.py:538`), but no resolved READY sha survives in the clone
   holding the squash — the same NIC as wave241, now self-inflicted and
   documented by the subject itself (E4).

6. **The refill leg improved but is still 6.6x its first measured value.**
   Trailing the cohort's last flip: 62 s (wave216, P) -> 360 s (wave230, P) ->
   481 s (wave241, P) -> 412 s (this wave, D+B). Probe 2 -> filing is 196 s of
   the 412 s. The direction is right; the magnitude says the filing trigger is
   still probe-paced, not flip-paced (E12).

7. **The rank-1 lesson of the last two generations is still not adopted.**
   `notes_of` at HEAD still builds `[{'by', 'note'}]` and drops `at`
   (`burst/supervisor.py:102-106`, last touch 2026-12-12). Every timestamp in
   E2-E4 above is brief-tier for exactly this reason; the point values in E9
   exist only because the fill21 brief relayed hub seconds in prose (E2-E4).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform; a repeat forced by measured non-adoption scores low here honestly).
Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — keep `at` in `notes_of`.** Re-checked at this freeze: `burst/supervisor.py:102-106` still drops `at`, the wave230 rank-1 and wave241 rank-1 lesson, now a third consecutive generation unadopted. Until it lands, every audit's claim/BRIEF-MIRROR/SEEN legs are NIC and every latency point depends on a brief relaying seconds in prose (F7, E2-E4). | 5 | 5 | 5 | 5 | 2 | **22** |
| 2 | **File the refill row on the flip event, and report the trailing-last-flip leg every wave.** The leg improved 481 s -> 412 s but is still 6.6x its first measured 62 s; 196 s of it is probe-2-paced. A flip-triggered filing plus a published per-seat series makes the regression decidable next wave (F6, E12). | 4 | 5 | 4 | 4 | 4 | **21** |
| 3 | **Never ship a deferred READY placeholder in the payload.** The subject payload named the cost and shipped it anyway (wave241 line 408). Either resolve the tip sha in a follow-up commit's READY section (the wave241 file already does this for its add-commit, lines 412-418) or state the add-commit pattern explicitly — a `<sha from ...>` placeholder in a landed file is a dead pointer by construction (F5, E4). | 3 | 5 | 5 | 5 | 3 | **21** |
| 4 | **Report READY->squash and squash->flip separately, and test FIFO per wave.** This wave: flip lag band 203-231 s (median 221 s), FIFO 21/21 — but wave241's FIFO was also 20/20, so the test is cheap insurance, not a law. Pooled READY->LANDED hides which leg moved (F2, F3). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Do not read cohort latency rank as seat speed.** With FIFO holding and a 198 s READY spread compressing to 61 s of flips, rank is queue position. Any seat comparison must use the pre-READY leg (E11: 2886 s here, 73.8% of service time) with its internal split measured, not the drain order (F3, E10-E11). | 3 | 4 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — keep `at` in `notes_of`.** It ties lesson 4 on
points and wins the tie-break on G. Its N score of 2 is the finding, not a
mistake: this is the third generation of this seat's relay to rank it first,
the adopting change is two lines at `burst/supervisor.py:104`, and until it
lands every future audit of this form re-derives E2-E4 as NIC from brief prose.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill21 brief allocation: git33 subject `t_261213003940f65e71` done 01:44:53Z, SEEN+READY 01:27:46Z, plus the same pair for the other twenty seats; sweep 01:44:18Z-01:45:19Z; probes 01:46:06Z + 01:48:55Z OPEN=0; scoped landed >=1074 cycle247 | 2026-12-13 | data (0d) | E2-E4, E7-E12 |
| S2 | Landing squash `357ccf07eeb07ea50d13da9209a111430ee0d334` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit grep this clone; author 2026-12-12T20:41:12-05:00) | 2026-12-13 | tool/git (0d) | E5, E6, E8, F1 |
| S3 | Subject payload `studies/git33-wave241-landing-1212.md` (Study date line 2026-12-12; READY placeholder line 408; add-commit record lines 414-418) | 2026-12-12 | tool (1d) | E1, E4, E12, E13, F5 |
| S4 | `studies/git44-wave244-landing-1212.md` — newest sibling audit-of-an-audit cut in this tree (Study date 2026-12-13), tier/FIFO method template | 2026-12-13 | tool (0d) | Method template |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY post path); last touch 2026-12-12T13:03:39-05:00 | 2026-12-12 | tool (1d) | E3, E4, F7, lesson 1 |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode, as cited at `studies/git33-wave241-landing-1212.md:128-129` | 2026-12-11 | method (2d) | E1, E12 |
| S7 | `superleader/land_gate.py` (last touch 2026-12-09) — a FIX after READY holds the landing; READY grammar at lines 43-47 | 2026-12-09 | tool (4d) | E8, F4 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `datetime` stdlib — leg decomposition, cohort series and FIFO arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, E10 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S9 is proven math, named and excluded per the brief.

## FILES

studies/git33-wave247-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave247-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git33-wave247-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213003940f65e71 --oneline` (1 line); `git rev-parse 357ccf0:studies/git33-wave241-landing-1212.md` == `git rev-parse HEAD:studies/git33-wave241-landing-1212.md`; `git merge-base --is-ancestor 357ccf0 HEAD` (exit 0)

## CHECK output (measured, not claimed; checker sub-agent run, wall freeze 2026-12-13T02:06:36Z at HEAD `325df53`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave247-landing-1212.md
32
# >= 5 dated sources verified (brief CHECK, exit 0)

$ python3 tools/study_freshness_check.py studies/git33-wave247-landing-1212.md
studies/git33-wave247-landing-1212.md: dated=18 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213003940f65e71 --oneline
357ccf0 SL-GOAL study git33-wave241-landing-1212 [fill20] (burst agent git33, row t_261213003940f65e71)
# exactly one commit names the subject row -> no FIX round (E8)

$ git rev-parse 357ccf0:studies/git33-wave241-landing-1212.md ; git rev-parse HEAD:studies/git33-wave241-landing-1212.md
73c9f931bfec61b22948cb467e0b6f0c07bdcede
73c9f931bfec61b22948cb467e0b6f0c07bdcede
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 97.85s (0:01:37)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121301521131bed1` @ add-commit
`65baa5531fd7e8ed16333469afd4920f4ebfb0ea` (1 file, 303 insertions; this
follow-up commit recording that sha is the row's tip, not the add-commit —
the resolved-sha form lesson 3 asks for, replacing the subject payload's
deferred placeholder). Subject landed sha
`357ccf07eeb07ea50d13da9209a111430ee0d334` (git-measured, ancestor of HEAD,
blob-equal). The pre-existing `opencode.json` modification is harness-written
environment config present before this row's first edit; it is outside this
row's brief and is not staged. Both commits touch only this markdown file, so
the checker suite line above still holds on the final state; the brief CHECK
and freshness outputs were re-measured on the final committed state by this
seat (see the RESULT line on the row).

## FILES

studies/git33-wave247-landing-1212.md (new — this file only)
