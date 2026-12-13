# git48 wave249 landing 1212: subject row t_26121300230012e9bc done 2026-12-13T02:00:51Z — READY->done 1707 s as a point (1500 s READY->commit + 207 s commit->flip), position 15 of 20 in both orders, lag band 195-276 s = the -81 s span difference, and a 24-commit segment of which this brief allocates 20

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git48-wave249-landing-1212` · Seat: git48 · This row: `t_261213021053b6f2c2` (fill20b, cycle249 replacement, filed 2026-12-13T02:10:53Z by row-id decode) · Subject row: `t_26121300230012e9bc` (fill7d, cycle240 replacement — the row that wrote `studies/git48-wave240-landing-1212.md`; hub done 2026-12-13T02:00:51Z per this row's fill20b brief) · Landed commit in clone: `1bf58149fa13fdcaa936dc9ad1b8368ca03c0f07` (git-measured, on `main`, ancestor of HEAD at this freeze) · In-artefact READY sha: `2d1161b16f3c3c1ef708832270945389d83f227b` (absent from this clone, E5)

FILES: studies/git48-wave249-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git48-wave249-landing-1212.md` is absent from this worktree before this row's first write, absent from every commit (`git log --all --oneline -- studies/git48-wave249-landing-1212.md` -> 0 lines), and no `wave249` slug of any seat was present in `studies/` (`ls studies/*wave249*` -> no such file). The fill20b brief allocates this slug to seat git48 alone; the nineteen sibling studies are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/` holds `study_freshness_check.py` only). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git48-wave240-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git48-wave249-landing-1212.md` answering one question: seat git48's just-landed row `t_26121300230012e9bc` flipped done at 2026-12-13T02:00:51Z inside the burst_lander's tranche-2 drain (commit window 01:55:24Z-01:57:47Z for the twenty allocated seats, flip window 02:00:00Z-02:01:02Z) that zeroed twenty seats (leader probes 02:04:48Z + 02:07:27Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing, tail+dwell+flush decomposition and the READY-sha hygiene scan come from this seat's `studies/git48-wave240-landing-1212.md` (2026-12-13) — the subject payload itself. Gaps only this file fills: (a) this cut audits the wave240 auditor's own landing, whose in-artefact READY sha (`2d1161b…`) is again absent in clone; (b) the cohort is 20 allocated seats inside a measured 24-commit main segment, not a claimed consecutive chain; (c) the brief relays a SEEN+READY second for 17 of 20 seats but a sha for only 3, so the second-relay habit wave240 ranked second is nearly complete while sha relay stays partial.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `5134f49200b3c7dba49794e5ae25cb9c43a658cf` (committer 2026-12-13T02:16:05Z), wall freeze `date -u` 2026-12-13T02:18:30Z. Subject landed commit `1bf5814` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `8833b6d` (git37), 1 file +207, diff exactly `studies/git48-wave240-landing-1212.md`, blob equal to HEAD's blob for that path. Exactly one commit in `--all` names the subject row. The twenty allocated commits sit in one 24-commit segment `92509ab..2f0206f` (01:55:24Z-01:57:47Z) with four interleaved non-allocated commits (git18, git27, git25, git28); all 17 study payloads are blob-equal to HEAD, and the 3 SL-PLAN payloads were deleted by the consuming Feed commit `325df53` after landing. The three brief-relayed READY shas (`ad308ecca962`, `7ed91e35ec08`, `62a9f12197f2`) and the subject's in-artefact sha (`2d1161b…`) are all absent objects here.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the nineteen cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`; (4) grade the READY instant/sha and the landed commit; (5) scan the cohort payloads' READY forms; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a point with its two legs named, never pooled; first-try stated as a bounded negative; cohort table complete 20/20 with segment interleave named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git48's subject row `t_26121300230012e9bc` — the fill7d row that wrote `studies/git48-wave240-landing-1212.md` — was flipped done on the hub at 2026-12-13T02:00:51Z, 15th of the twenty seats zeroed in tranche-2. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what does the sha state say about fleet hygiene?

Answer: READY->done is a measured point, 1707 s (28m27s) = 1500 s READY->landed-commit + 207 s commit->flip, because this brief relays the SEEN+READY second (2026-12-13T01:32:24Z). The landed commit (`1bf5814`) carries the bytes; no READY sha relayed or embedded for this row resolves in this clone (`2d1161b…` in the artefact, absent). Position is 15 of 20 in both commit and flip order; the 276 s -> 195 s lag fall is the -81 s span difference (flip span 62 s minus commit span 143 s), not seat speed. First-try is a bounded negative. Filed->READY, 4164 s (70.9% of the 5871 s row life), is the leg no headline quotes.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T00:23:00Z (D, row-id decode `t_26121300230012e9bc`)
- Hub SEEN+READY (brief relay): 2026-12-13T01:32:24Z (B, this row's fill20b brief; no sha relayed for git48)
- Landed commit `1bf5814`: 2026-12-13T01:57:24Z (M, committer 2026-12-12T20:57:24-05:00)
- Tranche-2 allocated commit window: 2026-12-13T01:55:24Z-01:57:47Z (M, twenty allocated commits)
- Tranche-2 flip window: 2026-12-13T02:00:00Z-02:01:02Z (B, twenty quoted `done_at` seconds)
- Subject hub done: 2026-12-13T02:00:51Z (B, this row's fill20b brief)
- Leader zero-open probes: 2026-12-13T02:04:48Z and 02:07:27Z, OPEN=0 each, identical zero-set (B, this row's fill20b brief)
- This study row filed: 2026-12-13T02:10:53Z (D, row-id decode `t_261213021053b6f2c2`)
- This worktree HEAD: `5134f49` (committer 2026-12-13T02:16:05Z), freeze by `date -u` 2026-12-13T02:18:30Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T00:23:00Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->READY leg below | When git48 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git48; the subject branch `burst/t_26121300230012e9bc` has no local ref in this clone (0 matches, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | same relayed second as E5, 2026-12-13T01:32:24Z | B (brief) + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) + in-artefact stanza | hub: 2026-12-13T01:32:24Z, sha not relayed for git48; stanza: branch `burst/t_26121300230012e9bc` @ `2d1161b16f3c…` (`studies/git48-wave240-landing-1212.md:203`), CHECK freeze date-only 2026-12-13 (`:173`) | B (hub at) + A (stanza text M in blob) | The stanza names its own branch correctly; the form `READY <branch> <sha12>` is the gate's (`superleader/ready_note.py:49-65`); the hub second makes READY->done a point | That the quoted sha is this row's landed head: `2d1161b…` is not a valid object in this clone (`git cat-file -t` -> rc128, measured); the gate's prefix-match (`superleader/land_gate.py:139-145`) can only have been applied walker-side against the builder tip before pruning |
| E6 | Landed commit = pushed tip | `1bf58149fa13fdcaa936dc9ad1b8368ca03c0f07`, committer 2026-12-13T01:57:24Z, parent `8833b6d` (git37), author == committer = B4L Fleet, 1 file +207, ancestor of HEAD, blob == HEAD blob | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes `1b029102…`); position input for E9 | The push second itself; the builder's pre-rebase bytes or commits (the branch tip is absent, E5); any builder-side commit split |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T02:00:51Z | B (brief) | Flip instant; commit->flip = 207 s; position 15/20 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file is `1bf5814`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row; brief relays no FIX for git48; the brief's "READY1 pending: git5" is another seat | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Cohort position | 15 of 20 in tranche-2 (commit order and flip order agree, 20/20) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held twenty rows; rows outside this brief's allocation (the 4 interleaved segment commits carry no relayed flip) |
| E10 | Zero->recover context | probes 02:04:48Z + 02:07:27Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 02:10:53Z (D) | B + D | Replacement-driven refill: the study row was filed 206 s (3m26s) after the second probe, 602 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> READY | 00:23:00Z -> 01:32:24Z | **4164 s = 1h09m24s** (70.9% of row life) | D (E1 + E5-B) |
| READY -> landed commit | 01:32:24Z -> 01:57:24Z | **1500 s = 25m00s** (87.9% of READY->done) | D (E5-B + E6) |
| landed commit -> hub done | 01:57:24Z -> 02:00:51Z | **207 s = 3m27s** | D (E6 + E7) |
| READY -> LANDED (done) | **1707 s = 28m27s, a point** | 1500 + 207, identity closes exactly | D (E5-B + E6 + E7) |
| filed -> LANDED (row age) | 00:23:00Z -> 02:00:51Z | **5871 s = 1h37m51s** | D (E1 + E7) |

The READY->LANDED point exists only because the brief relays the hub second. Its two legs have different owners (1500 s of push/rebase-by-lander/queue before the commit exists on main; 207 s of flip drain after it) and are reported separately, never pooled.

## Cohort table — tranche-2 twenty allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `5134f49`; tier B READY seconds (17 of 20) and flip seconds (20 of 20) are this row's fill20b brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The twenty commits are **not** a consecutive parent chain: they sit in one 24-commit main segment `92509ab..2f0206f` (01:55:24Z-01:57:47Z) with four interleaved non-allocated commits — git18 `f6cdec5`, git27 `7e2b584`, git25 `ac9ac38`, git28 `78284ee` — whose flips this brief does not relay; they are named here and excluded from every statistic below. These twenty are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---|---|---|---|---|---|---|---:|---|---|---|
| 1 | git29 | `t_261213010327def102` | `ec7c516` | 01:55:24 | 01:28:55 | 02:00:00 | 276 | 143 + 133 + 0 | 1865 / 1589 |
| 2 | git40 | `t_261213003951c46623` | `65a9146` | 01:55:27 | 01:28:58 | 02:00:02 | 275 | 140 + 133 + 2 | 1864 / 1589 |
| 3 | git32 | `t_261213003939c31896` | `b983563` | 01:55:46 | 01:29:39 | 02:00:11 | 265 | 121 + 133 + 11 | 1832 / 1567 |
| 4 | git47 | `t_261213010328a72b52` | `bf48b38` | 01:55:50 | 01:29:54 | 02:00:13 | 263 | 117 + 133 + 13 | 1819 / 1556 |
| 5 | git41 | `t_261213003953920e23` | `635a877` | 01:55:54 | 01:30:09 | 02:00:19 | 265 | 113 + 133 + 19 | 1810 / 1545 |
| 6 | git43 | `t_261213001119361d65` | `b02ee8d` | 01:55:58 | 01:30:19 (sha `ad308ecca962`) | 02:00:22 | 264 | 109 + 133 + 22 | 1803 / 1539 |
| 7 | git50 | `t_261213002302bc0f83` | `9d0f569` | 01:56:13 | 01:30:35 (sha `62a9f12197f2`) | 02:00:27 | 254 | 94 + 133 + 27 | 1792 / 1538 |
| 8 | git39 | `t_261213003950b6a40e` | `9ed04fc` | 01:56:30 | 01:30:53 | 02:00:33 | 243 | 77 + 133 + 33 | 1780 / 1537 |
| 9 | git31 | `t_261213003937206462` | `a9bff7d` | 01:56:34 | 01:30:57 | 02:00:35 | 241 | 73 + 133 + 35 | 1778 / 1537 |
| 10 | git36 | `t_26121300394565db77` | `d699012` | 01:56:49 | 01:30:57 | 02:00:38 | 229 | 58 + 133 + 38 | 1781 / 1552 |
| 11 | git45 | `t_26121300225748658e` | `e5cc6b3` | 01:57:06 | 01:31:07 | 02:00:40 | 214 | 41 + 133 + 40 | 1773 / 1559 |
| 12 | git46 | `t_26121300225914d7c5` | `def99f1` | 01:57:11 | 01:31:07 | 02:00:43 | 212 | 36 + 133 + 43 | 1776 / 1564 |
| 13 | git34 | `t_2612130039424a1964` | `0812e98` | 01:57:16 | 01:31:30 | 02:00:45 | 209 | 31 + 133 + 45 | 1755 / 1546 |
| 14 | git37 | `t_2612130039468170bd` | `8833b6d` | 01:57:21 | 01:31:53 | 02:00:48 | 207 | 26 + 133 + 48 | 1735 / 1528 |
| 15 | **git48 (this seat)** | **`t_26121300230012e9bc`** | **`1bf5814`** | **01:57:24** | **01:32:24** | **02:00:51** | **207** | **23 + 133 + 51** | **1707 / 1500** |
| 16 | git38 | `t_2612130039480e005b` | `95b3f32` | 01:57:28 | 01:32:36 | 02:00:53 | 205 | 19 + 133 + 53 | 1697 / 1492 |
| 17 | git44 | `t_261213011743380874` | `828c859` | 01:57:32 | 01:39:39 (sha `7ed91e35ec08`) | 02:00:55 | 203 | 15 + 133 + 55 | 1276 / 1073 |
| 18 | git6 | `t_261213014552bb1339` | `e3047f9` | 01:57:36 | n/p in brief | 02:00:58 | 202 | 11 + 133 + 58 | n/p |
| 19 | git7 | `t_261213014552fe6dc2` | `7f81077` | 01:57:43 | n/p in brief | 02:01:00 | 197 | 4 + 133 + 60 | n/p |
| 20 | git3 | `t_261213014551b04713` | `2f0206f` | 01:57:47 | n/p in brief | 02:01:02 | 195 | 0 + 133 + 62 | n/p |

Derived cohort numbers (all stdlib, this run): allocated commit span **143 s**, flip span **62 s**, span difference **-81 s**, dwell (last allocated commit -> first allocated flip) **133 s**; lags n=20, min 195 s, max 276 s, band 81 s (= the span difference exactly), mean 231.3 s, median 221.5 s; order preservation 20/20; lags fall in commit order except two +2 s bumps (git47 263 s -> git41 265 s, at the interleaved git18/git27 commits; git41 265 s -> git43 264 s is a 1 s fall) — the band is construction, not a strict per-seat speed order. Relayed READY->done (n=17): 1276-1865 s, mean 1755.5 s, median 1780 s; excluding the late-READY outlier git44 (READY 01:39:39Z, 429 s after the next seat), the remaining sixteen span 1697-1865 s. READY->commit for the sixteen regular seats spans 1492-1589 s (97 s) while their READY seconds span 221 s (01:28:55Z-01:32:36Z): the lander's queue compresses ready-time spread into commit-time spread. All twenty landed commits: author == committer = B4L Fleet, ancestors of HEAD (measured this run); 17 study payloads blob-equal to HEAD, the 3 SL-PLAN payloads (`docs/next_rows/A-c12…`, `E-c6…`+`F-c13…`, `G-c14…`) deleted after landing by Feed commit `325df53` (4 files, 142 deletions) once their briefs were filed as board rows — a lifecycle deletion, not a blob fault.

Cross-wave comparison (same decomposition): tranche-2/wave249 — commit span 143 s, flip span 62 s, dwell 133 s, lags 195-276 s on span difference -81 s; wave240 (`studies/git48-wave240-landing-1212.md:84-86`) — commit span 112 s, flip span 43 s, dwell 121 s, lags 164-233 s on -69 s; wave238 — dwell 147 s; wave232 — dwell 136 s. Dwell stays in a 121-147 s band across four waves while commit spans grow 34 s -> 41 s -> 112 s -> 143 s: the lander's post-commit wait is the stable pacing number; the falling lag band widens with the commit span, not with any seat's speed.

## READY hygiene across the cohort (measured 2026-12-13, extends the wave240 0-of-7 scan)

Machine-checkable means a stanza naming a sha that resolves in this clone AND whose tree carries that seat's payload file AND whose subject names that seat's row. Payload READY sections read at HEAD blobs this run; every sha extracted from a payload READY line and every brief-relayed READY sha was tested with `git cat-file -t`.

| Seat | Payload / relay | Quoted own sha | Resolves here? | Verdict |
|---|---|---|---|---|
| **git48** | `studies/git48-wave240-landing-1212.md:203` | `2d1161b16f3c` | **NO** (rc128) | red: unresolved (honest about the follow-up-commit mechanism) |
| git36 | `studies/git36-wave241-landing-1212.md:411` | `0475f43ee6dd` | NO (rc128) | red: unresolved |
| git38 | `studies/git38-wave241-landing-1212.md:249` | `9d56c7374da4` | NO (rc128) | red: unresolved |
| git39 | `studies/git39-wave241-landing-1212.md` READY section | `fd8ec60ff9ce` | NO (rc128) | red: unresolved (payload itself discloses the dead pointer) |
| git41 | `studies/git41-wave241-landing-1212.md:258` | `0c4a96b15243` | NO (rc128) | red: unresolved |
| git43 | `studies/git43-wave239-landing-1212.md:363` + brief relay | `b7fc0e002fd0` / `ad308ecca962` | NO / NO (rc128) | red: unresolved both ways |
| git44 | `studies/git44-wave244-landing-1212.md:170` + brief relay | `d70e0c0` (short) / `7ed91e35ec08` | NO / NO (rc128) | red: unresolved |
| git46 | `studies/git46-wave240-landing-1212.md:222` | `b09ec17a6fdd` | NO (rc128) | red: unresolved |
| git50 | `studies/git50-wave240-landing-1212.md:239` + brief relay | `7a2bebd2b896` / `62a9f12197f2` | NO / NO (rc128) | red: unresolved both ways |
| git29, git31, git32, git34, git37, git45, git47 | payload READY sections defer the sha to the row note / pushed head | — | n/a | red: no own sha in artefact (several say so explicitly) |
| git3, git6, git7 | `docs/next_rows/*` plan payloads (deleted by `325df53` after landing) | — | n/a | red: no READY stanza (plan payloads, not studies) |

0 of 20 payloads carry a stanza that resolves AND names a commit of its own row carrying its own file. The three brief-relayed READY shas (`ad308ecca962` git43, `7ed91e35ec08` git44, `62a9f12197f2` git50) are likewise absent objects here — they are pre-rebase builder tips, pruned when the lander's rebased commits landed. This is the structural trap wave240 named: a sha embedded in a file can never name the commit that lands the file, and builder tips do not survive landing in a fresh clone. No test in `tests/` scans landed payload READY stanzas for resolve+tree+row match (grep `cat-file` over `tests/` finds only embedded-study prose, measured this run).

## Findings

**F1 — The sha split persists, innocuously this time.** The subject row's chain carries `2d1161b…` (in-artefact stanza, absent here), no brief-relayed sha (the fill20b allocation line for git48 relays a second only), and `1bf5814` (landed commit, the only one carrying the file). Unlike wave240's subject — whose stanza resolved to *another row's* commit (`f27405c`, git34) — no wrong-row sha is quoted here; the failure mode has degraded from "wrong object" to "no resolvable object". Any single-sha citation from this chain is still wrong two ways out of three if a reader treats the stanza sha as the landed head.

**F2 — READY->LANDED is a point (1707 s) whose dominant leg is pre-commit, again.** 1500 s (87.9%) elapsed between the hub READY second and the landed commit existing on main; only 207 s (12.1%) is commit->flip. The cohort agrees: every relayed READY->commit (1492-1589 s for the sixteen regular seats) dwarfs its commit->flip lag (202-276 s). Pooling the legs into one "READY->LANDED wait" hides where the time actually sits — before the commit, in push/rebase/queue.

**F3 — The falling lag band is arithmetic, widened by a wider commit span, with interleave bumps.** Span difference -81 s = flip span 62 s - commit span 143 s, and the lag band is exactly 81 s (276 - 195). Wave240's band was 69 s on a 112 s commit span; tranche-2's commit span grew to 143 s because twenty rebases landed over 2m23s (with four interleaved commits in the same segment). The two +2 s lag bumps sit exactly at the interleave points. No seat got slower or faster; position 1 pays the 143 s tail, position 20 pays none (tail+dwell+flush sums verified 20/20).

**F4 — Filed->READY is 70.9% of this row's life and the least instrumented leg.** 4164 s from filing (2026-12-13T00:23:00Z) to the hub READY second, against 1707 s READY->done. Inside that 4164 s sit claim (NIC, E2), mirror recovery (NIC, E3), build, and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second.

**F5 — First-try is a bounded negative, and the brief's pending traffic is other seats'.** Exactly one commit in `--all` names the subject row; the brief relays no FIX for git48 and its "READY1 pending: git5 (READY 01:55:35Z)" watch names a different seat whose commit sits the segment after this cohort. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F6 — The zero->recover cycle measured again, twice-probed, identical zero-set.** Probe 02:04:48Z read 226 s after the last flip (02:01:02Z) and probe 02:07:27Z 159 s after the first, both OPEN=0 with the identical zero-set; this study row was filed 206 s after the second probe. Same shape as wave240 (probes 00:18:13Z + 00:20:30Z, row filed 150 s later) and wave232/238 (~145 s). A one-study-per-seat replacement pipeline's steady state is OPEN=0 between the flip and the refill; the refill latency (~150-206 s from second probe) is stable across waves — it is not the bottleneck the probes make it look like.

**F7 — The READY-second relay habit is now near-complete (17 of 20); sha relay is not (3 of 20).** This brief relays a SEEN+READY second for every study seat and none for the three SL-PLAN seats (git3/git6/git7, whose READY->done stays bracketed); it relays a sha for only git43, git44, git50 — and all three quoted shas are absent in clone (hygiene table). Wave240's ranked rule 2 (relay the second on every brief) has been adopted for a majority-to-near-all; the remaining gap is allocation-line completeness for the plan seats, plus the sha leg, which relaying alone cannot fix because builder tips are pruned on landing (F1).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test wave240 ranked first and wave249 measures still unbuilt: scan every landed payload's READY stanza (and every brief-relayed READY sha) and fail when the quoted sha does not resolve here, does not carry that payload's path in its tree, or names another row's commit.** Wave249 measures 0 of 20 honest (hygiene table): every extracted payload sha and all three relayed shas fail `git cat-file -t`. This is the third consecutive wave with a measured instance (wave232 wrong-row, wave240 wrong-row from the diagnosing seat, wave249 all-absent) and `grep cat-file tests/` finds no such scanner — a fault corrected twice in prose gets a test (S07). First testable step: for each `studies/*-landing-1212.md` READY line, assert the sha resolves, its tree contains the payload path, and its subject names the payload's row; red on `2d1161b…`, green on `1bf5814`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the SEEN+READY second+sha for every allocated seat, including SL-PLAN seats — 17 of 20 seconds and 3 of 20 shas this wave.** The second is what makes READY->done a point (1707 s here, F2) instead of a bracket; git3/git6/git7 stay bracketed only for want of one line (F7). Zero code, available on the next brief. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Quote the span difference before any lag comparison, and name segment interleave.** Wave249: -81 s (62 - 143), so the 276 s -> 195 s fall is construction and git48's 207 s is position 15, not speed (F3); the segment held 24 commits, not 20, and the two lag bumps sit at the interleave. One subtraction plus one interleave count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners.** 1500 s vs 207 s here (F2, 87.9% pre-commit); the sixteen regular cohort seats agree (1492-1589 s pre-commit). Pooling hides the queue the fleet can actually shorten. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Carry the claim/BURST-404 second into the allocation line.** Git48's filed->claim leg is NIC this cut (E2) while 70.9% of row life sits in filed->READY (F4); without it, that leg cannot be split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — the READY-stanza red test, still unbuilt after three measured waves.** Wave232 ranked it first on a wrong-row instance; wave240 supplied the second instance from the diagnosing seat itself; wave249 supplies the third measurement (0 of 20, all-absent) and confirms no scanner exists in `tests/`. A fault that recurs after being diagnosed twice in measured prose is the S07 trigger. Lesson 2 (23) is the zero-code half and should ship with the next brief regardless; lesson 1 wins the rank because it is the only option that makes the sha chain falsifiable in CI rather than in studies.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the 01:32:24Z READY second is brief-relayed (B-tier), and if that relay names the SEEN second rather than READY, the 1707 s point overstates READY->done by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so the bias is sub-second to seconds, not minutes).
- The 1500 s READY->commit leg bundles push, rebase-by-lander, and queue; the split among those is not observable in-clone and is not guessed.
- The in-artefact stanza carries no instant (date-only freeze, `studies/git48-wave240-landing-1212.md:173`), so no stanza->hub gap is computed this cut; neither its sha nor a date is used for the hub leg.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from two probes 159 s apart, identical zero-set); no absolute board count is claimed.
- The twenty-seat cohort is this brief's allocation inside a 24-commit segment; the four interleaved commits and the git5 READY pending since 01:55:35Z (B-tier, brief) carry no quoted flips here and are not folded into the wave statistics. Scoped landed >=1098 (cycle249) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20b brief: twenty-seat allocation with `done_at` seconds (git29 2026-12-13T02:00:00Z … git3 02:01:02Z; git48 02:00:51Z); SEEN+READY relays for 17 seats (git48 01:32:24Z; shas for git43 `ad308ecca962`, git44 `7ed91e35ec08`, git50 `62a9f12197f2`); probes 02:04:48Z + 02:07:27Z OPEN=0 each; READY1 pending git5 01:55:35Z; scoped landed >=1098 (cycle249) | 2026-12-13 | tool (60d) | E4, E5, E7, E10, cohort table, F6, F7 |
| S2 | Landed commits replayed this run at HEAD `5134f49`: `1bf5814` (git48, parent `8833b6d`, commit 2026-12-13T01:57:24Z, +207) and the nineteen cohort commits `ec7c516`…`2f0206f` in the 24-commit segment `92509ab..2f0206f`, author == committer = B4L Fleet, all ancestors of HEAD; 17 study blobs == HEAD blobs, 3 SL-PLAN payloads deleted by Feed `325df53` | 2026-12-13 | tool (60d) | E6, E9, cohort table, F1-F3 |
| S3 | In-artefact READY stanza + CHECK freeze in the subject payload: `studies/git48-wave240-landing-1212.md:173` (freeze date 2026-12-13 at HEAD `515968e`) and `:203` (READY branch @ `2d1161b16f3c…`); `git cat-file -t 2d1161b16f3c` -> rc128 this run | 2026-12-13 | tool (60d) | E5, F1, hygiene scan |
| S4 | Cohort payload READY sections read at HEAD blobs this run: git36 `:411`, git38 `:249`, git41 `:258`, git43 `:363`, git44 `:170`, git46 `:222`, git50 `:239`, git48 `:203` and the deferral-form sections of git29/git31/git32/git34/git37/git45/git47; every extracted sha and the three brief-relayed shas fail `git cat-file -t` (rc128) | 2026-12-13 | tool (60d) | Hygiene scan, F1, F7, lesson 1 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha from `git rev-parse HEAD`) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:84-145` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match against branch head (`_prefix_ok` :84-85) | 2026-12-13 | tool (60d) | E5, E8, F5 |
| S7 | tool `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, hygiene scan form |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T00:23:00Z; this row -> 2026-12-13T02:10:53Z | 2026-12-10 | method (2y) | E1, E10 |
| S9 | `studies/git48-wave240-landing-1212.md` (git48, 2026-12-13) — predecessor cut and subject payload: wrong-row stanza `f27405c` diagnosis, 0-of-7 hygiene scan, tail+dwell+flush method, first READY-stanza-test ranking | 2026-12-13 | method (2y) | F1-F7, lessons |
| S10 | `studies/git35-wave247-landing-1212.md` (git35, 2026-12-13) — nearest-wave form: stand-down, tiered freezes, ranked conclusion with criteria stated first | 2026-12-13 | method (2y) | Structure, lesson scoring |
| S11 | tool `studies/evidence-sha-discipline-1210.md` (2026-12-10) — a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-10 | tool (60d) | F1, lesson 1 |
| S12 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git48-wave249-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave249-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave249-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121300230012e9bc --oneline` (1 line); `git rev-parse 1bf5814:studies/git48-wave240-landing-1212.md` == `git rev-parse HEAD:studies/git48-wave240-landing-1212.md`; `git cat-file -t 2d1161b16f3c3c1ef708832270945389d83f227b` (fails); `git log --reverse 92509ab..2f0206f --oneline` (24 lines)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `5134f49`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave249-landing-1212.md
46
# >=5 dated sources verified (12 sources S1-S12 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git48-wave249-landing-1212.md
studies/git48-wave249-landing-1212.md: dated=24 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 24 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_26121300230012e9bc --oneline
1bf5814 SL-GOAL study git48-wave240-landing-1212 [fill7d] (burst agent git48, row t_26121300230012e9bc)
# exactly one commit names the subject row -> first-try bounded negative (E8, F5)
$ git rev-parse 1bf5814:studies/git48-wave240-landing-1212.md ; git rev-parse HEAD:studies/git48-wave240-landing-1212.md
1b02910200ba5d0b753a0fa321afadce232036e5
1b02910200ba5d0b753a0fa321afadce232036e5
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ git cat-file -t 2d1161b16f3c3c1ef708832270945389d83f227b ; echo exit=$?
fatal: git cat-file: could not get object info
exit=128
# in-artefact READY sha absent in clone (E5, F1)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 203.66s (0:03:23)
# suite green on the final file state (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213021053b6f2c2` @ `e3460e6839fdb84f7deeb73b741b356c4db356fa` — the first commit that carried this file alone (1 file, 220 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F1's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **46** >= 5; freshness exit 0 `dated=24 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed` (checker sub-agent run, exit 0). Subject landed commit `1bf58149fa13fdcaa936dc9ad1b8368ca03c0f07` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git48-wave249-landing-1212.md (new — this file only)
