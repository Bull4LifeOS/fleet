# git7 wave249 landing 1212: subject row t_261213014552fe6dc2 done 2026-12-13T02:01:00Z — READY->LANDED bracketed [197, 908] s (no READY second relayed), position 19 of 20 in both orders, lag 197 s = tail 4 + dwell 133 + flush 60, and a plan payload deleted by Feed 5 s after the flip

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git7-wave249-landing-1212` · Seat: git7 · This row: `t_2612130210274fc7e0` (fill20b, cycle249 replacement, filed 2026-12-13T02:10:27Z by row-id decode) · Subject row: `t_261213014552fe6dc2` (SL-PLAN round 39, areas G H — the row that landed `docs/next_rows/G-c14-held-breakthrough-count.md`; hub done 2026-12-13T02:01:00Z per this row's fill20b brief) · Landed commit in clone: `7f81077bd77d4dd8c0eef2c353dcd9c3afb1cad3` (git-measured, ancestor of HEAD at this freeze) · READY sha: none relayed in brief, none in payload (E5)

FILES: studies/git7-wave249-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, wall freeze below)

`studies/git7-wave249-landing-1212.md` is absent from this worktree before this row's first write, absent from every commit (`git log --all --oneline -- studies/git7-wave249-landing-1212.md` -> 0 lines, measured this run), and the brief CHECK is RED first (`grep` exit 2, file absent). Seventeen sibling `wave249` studies are already in-tree (git29, git31, git32, git34, git36, git37, git38, git39, git40, git41, git43, git44, git45, git46, git47, git48, git50); none is this slug, and the other two SL-PLAN seats (git3, git6) have no wave249 file yet. The fill20b brief allocates this slug to seat git7 alone. No row landed this slug first, so this file is written. No GATES.md or other side file is created: the brief allows only this one studies file, so the gates live in the STUDY note and CHECK output below.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is absent in this checkout (measured 2026-12-13: `tools/` holds `study_freshness_check.py` only, no `test_study_door.py` under `tools/` or `tests/`). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git7-wave241-landing-1212.md:10-16`, `studies/git48-wave249-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git7-wave249-landing-1212.md` answering one question: seat git7's just-landed row `t_261213014552fe6dc2` (SL-PLAN round 39) flipped done at 2026-12-13T02:01:00Z inside the burst_lander's tranche-2 drain (allocated commit window 01:55:24Z-01:57:47Z, flip window 02:00:00Z-02:01:02Z) that zeroed twenty seats (leader probes 02:04:48Z + 02:07:27Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing, tail+dwell+flush decomposition and the bracket (not point) reporting for unrelayed READY legs come from this seat's `studies/git7-wave241-landing-1212.md` (2026-12-13) and this wave's sibling `studies/git48-wave249-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) git7 is one of the three SL-PLAN seats whose brief allocation relays no SEEN+READY second and no sha, so its READY->LANDED is a bracket — and the bracket here is narrow and fully bounded by filing and commit, because the plan seats were filed at 2026-12-13T01:45:51Z-01:45:52Z, minutes before the sweep; (b) the subject payload is a plan brief, not a study, and was deleted by the consuming Feed commit 5 s after the flip, so PASS-EQUIV at HEAD is not applicable and the deletion must be named, not read as a blob fault; (c) git7's own wave241 cut had a READY point (1053 s) — this wave regresses to a bracket for the same seat, which prices the relay gap.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z), wall freeze `date -u` 2026-12-13T03:14:30Z. Subject landed commit `7f81077` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `e3047f9` (git6 SL-PLAN), 1 file +36, diff exactly `docs/next_rows/G-c14-held-breakthrough-count.md`, blob `290135d6` at the commit and absent at HEAD (deleted by Feed `325df53` at 2026-12-13T02:01:05Z, 4 files, 142 deletions, measured this run). Exactly one commit in `--all` names the subject row. The twenty allocated commits sit in one 24-commit segment `92509ab..2f0206f` (01:55:24Z-01:57:47Z) with four interleaved non-allocated commits (git18, git27, git25, git28). Brief relays a SEEN+READY second for 17 of 20 seats and a sha for only 3 (`ad308ecca962`, `7ed91e35ec08`, `62a9f12197f2`); git3/git6/git7 relay neither second nor sha. Code read at HEAD (M): `notes_of` drops the event `at` (`burst/supervisor.py:102-106`), SEEN then READY writers (`burst/supervisor.py:537-538`), READY grammar (`superleader/ready_note.py:48-65`), land gate prefix-match and FIX-after-READY hold (`superleader/land_gate.py:84-145`).
- **PLAN:** (1) stand-down check (above, CHECK red first); (2) replay the subject commit and the nineteen cohort commits (resolve, ancestor, subject, parent, diff, deletion by Feed, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags, bracket and tail/dwell/flush with stdlib `datetime`; (4) grade the READY instant/sha (NIC, bracketed) and the landed commit (M); (5) re-check adoption of this seat's wave241 and this wave's wave249-ranked lessons; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a bracket with its bounds proved, never a point; first-try stated as a bounded negative; cohort table complete 20/20 with segment interleave named; ranked conclusion with winner first; `git status` shows only this studies file added by this row; full suite green.

## Question

Seat git7's subject row `t_261213014552fe6dc2` — the SL-PLAN round 39 row (areas G H) that landed the one brief `docs/next_rows/G-c14-held-breakthrough-count.md` — was flipped done on the hub at 2026-12-13T02:01:00Z, 19th of the twenty seats zeroed in tranche-2. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what should the fleet do first for the next wave?

Answer: READY->LANDED is a bracket, not a point: **[197, 908] s**, because this brief relays no SEEN+READY second and no sha for git7 (it relays them for 17 study seats), so the READY instant can only be bounded between filing (2026-12-13T01:45:52Z, row-id decode) and the landed commit (2026-12-13T01:57:43Z, git-measured). The landed commit (`7f81077`) carries the payload; there is no READY stanza anywhere in the chain to resolve or refute. Position is 19 of 20 in both commit and flip order; the 197 s lag is tail 4 + dwell 133 + flush 60, the span-difference arithmetic, not seat speed. First-try is a bounded negative. Filed->commit is 711 s of the 908 s row life (78.3%), all of it containing claim, work, READY and the lander queue, none separable in this clone.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:45:52Z (D, row-id decode `t_261213014552fe6dc2`)
- Hub SEEN+READY: not relayed for git7 (NIC, this row's fill20b brief; relays seconds for 17 seats, none for git3/git6/git7)
- Landed commit `7f81077`: 2026-12-13T01:57:43Z (M, committer 2026-12-12T20:57:43-05:00)
- Payload deletion (Feed `325df53`): 2026-12-13T02:01:05Z (M, committer 2026-12-12T21:01:05-05:00), 5 s after the subject flip
- Tranche-2 allocated commit window: 2026-12-13T01:55:24Z-01:57:47Z (M, twenty allocated commits)
- Tranche-2 flip window: 2026-12-13T02:00:00Z-02:01:02Z (B, twenty quoted `done_at` seconds)
- Subject hub done: 2026-12-13T02:01:00Z (B, this row's fill20b brief)
- Leader zero-open probes: 2026-12-13T02:04:48Z and 02:07:27Z, OPEN=0 each, identical zero-set (B, this row's fill20b brief)
- This study row filed: 2026-12-13T02:10:27Z (D, row-id decode `t_2612130210274fc7e0`)
- This worktree HEAD: `fead2d08` (committer 2026-12-13T02:41:29Z), freeze by `date -u` 2026-12-13T03:14:30Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; any instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:45:52Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py` definitions) | Filing instant; the lower bound of the READY bracket; filed->commit leg below | When git7 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git7; the subject branch `burst/t_261213014552fe6dc2` has no local ref in this clone (0 matches, measured this run) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | n/p (no second relayed for git7) | NIC + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so a SEEN existed inside the E5 bracket if the normal path ran | The pytest tail text, its duration, or its second (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) + in-artefact stanza | hub: not relayed for git7, sha none relayed; payload carries no READY stanza (its header is a planner STUDY note, read at `7f81077`, blob `290135d6`) | NIC (hub) + M (payload absence) | The bracket [filed, commit] is the only honest READY location; the payload form is `READY <branch> <sha12>` when present (`superleader/ready_note.py:48-65`) | Any READY->LANDED point; a builder-tip sha; branch==landed-head equality — there is no sha in this chain to check, so nothing to refute either |
| E6 | Landed commit = pushed tip | `7f81077bd77d4dd8c0eef2c353dcd9c3afb1cad3`, committer 2026-12-13T01:57:43Z, parent `e3047f9` (git6 SL-PLAN), author == committer = B4L Fleet, 1 file +36 (`docs/next_rows/G-c14-held-breakthrough-count.md`), ancestor of HEAD, blob `290135d668104c66a28db4b1a7b90ab762b3166a` at commit, absent at HEAD | M | The content main carried; position input for E9; PASS-EQUIV is N/A at HEAD because Feed `325df53` (2026-12-13T02:01:05Z) deleted the payload as a lifecycle step (see F1) | The push second itself; the builder's pre-rebase bytes; any builder-side commit split |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T02:01:00Z | B (brief) | Flip instant; commit->flip = 197 s; position 19/20 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file is `7f81077`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row; brief relays no FIX for git7; the brief's "READY1 pending: git5" is another seat | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Cohort position | 19 of 20 in tranche-2 (commit order and flip order agree, 20/20) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held twenty rows; rows outside this brief's allocation (the 4 interleaved segment commits carry no relayed flip) |
| E10 | Zero->recover context | probes 02:04:48Z + 02:07:27Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 02:10:27Z (D) | B + D | Replacement-driven refill: the study row was filed 567 s (9m27s) after the subject's own flip, 180 s after the second probe | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E6, E7; READY leg bracketed)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 01:45:52Z -> 01:57:43Z | **711 s = 11m51s** (78.3% of row life) | D (E1 + E6) |
| landed commit -> hub done | 01:57:43Z -> 02:01:00Z | **197 s = 3m17s** (21.7% of row life) | D (E6 + E7) |
| READY -> landed commit | READY in [01:45:52Z, 01:57:43Z] -> 01:57:43Z | **[0, 711] s, bracketed** | D (E1 + E5-NIC + E6) |
| READY -> LANDED (done) | READY in [01:45:52Z, 01:57:43Z] -> 02:01:00Z | **[197, 908] s, bracketed (width 711 s)** | D (E1 + E5-NIC + E7) |
| filed -> LANDED (row age) | 01:45:52Z -> 02:01:00Z | **908 s = 15m08s** | D (E1 + E7) |

The bracket width is exactly filed->commit (711 s): every second of uncertainty about READY is a second inside that window, and no narrower bound is honestly available in this clone. The two legs have different owners (the bracketed pre-commit leg bundles claim, work, READY, push/rebase-by-lander and queue; the 197 s leg is flip drain) and are reported separately, never pooled.

## Cohort table — tranche-2 twenty allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `fead2d08`; tier B READY seconds (17 of 20) and flip seconds (20 of 20) are this row's fill20b brief allocation (2026-12-13); lags derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The twenty commits are **not** a consecutive parent chain: they sit in one 24-commit main segment `92509ab..2f0206f` (01:55:24Z-01:57:47Z) with four interleaved non-allocated commits — git18 `f6cdec5`, git27 `7e2b584`, git25 `ac9ac38`, git28 `78284ee` — whose flips this brief does not relay; they are named here and excluded from every statistic below. These twenty are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---:|---|
| 1 | git29 | `t_261213010327def102` | `ec7c516` | 01:55:24 | 01:28:55 | 02:00:00 | 276 | 143 + 133 + 0 |
| 2 | git40 | `t_261213003951c46623` | `65a9146` | 01:55:27 | 01:28:58 | 02:00:02 | 275 | 140 + 133 + 2 |
| 3 | git32 | `t_261213003939c31896` | `b983563` | 01:55:46 | 01:29:39 | 02:00:11 | 265 | 121 + 133 + 11 |
| 4 | git47 | `t_261213010328a72b52` | `bf48b38` | 01:55:50 | 01:29:54 | 02:00:13 | 263 | 117 + 133 + 13 |
| 5 | git41 | `t_261213003953920e23` | `635a877` | 01:55:54 | 01:30:09 | 02:00:19 | 265 | 113 + 133 + 19 |
| 6 | git43 | `t_261213001119361d65` | `b02ee8d` | 01:55:58 | 01:30:19 (sha `ad308ecca962`) | 02:00:22 | 264 | 109 + 133 + 22 |
| 7 | git50 | `t_261213002302bc0f83` | `9d0f569` | 01:56:13 | 01:30:35 (sha `62a9f12197f2`) | 02:00:27 | 254 | 94 + 133 + 27 |
| 8 | git39 | `t_261213003950b6a40e` | `9ed04fc` | 01:56:30 | 01:30:53 | 02:00:33 | 243 | 77 + 133 + 33 |
| 9 | git31 | `t_261213003937206462` | `a9bff7d` | 01:56:34 | 01:30:57 | 02:00:35 | 241 | 73 + 133 + 35 |
| 10 | git36 | `t_26121300394565db77` | `d699012` | 01:56:49 | 01:30:57 | 02:00:38 | 229 | 58 + 133 + 38 |
| 11 | git45 | `t_26121300225748658e` | `e5cc6b3` | 01:57:06 | 01:31:07 | 02:00:40 | 214 | 41 + 133 + 40 |
| 12 | git46 | `t_26121300225914d7c5` | `def99f1` | 01:57:11 | 01:31:07 | 02:00:43 | 212 | 36 + 133 + 43 |
| 13 | git34 | `t_2612130039424a1964` | `0812e98` | 01:57:16 | 01:31:30 | 02:00:45 | 209 | 31 + 133 + 45 |
| 14 | git37 | `t_2612130039468170bd` | `8833b6d` | 01:57:21 | 01:31:53 | 02:00:48 | 207 | 26 + 133 + 48 |
| 15 | git48 | `t_26121300230012e9bc` | `1bf5814` | 01:57:24 | 01:32:24 | 02:00:51 | 207 | 23 + 133 + 51 |
| 16 | git38 | `t_2612130039480e005b` | `95b3f32` | 01:57:28 | 01:32:36 | 02:00:53 | 205 | 19 + 133 + 53 |
| 17 | git44 | `t_261213011743380874` | `828c859` | 01:57:32 | 01:39:39 (sha `7ed91e35ec08`) | 02:00:55 | 203 | 15 + 133 + 55 |
| 18 | git6 | `t_261213014552bb1339` | `e3047f9` | 01:57:36 | n/p in brief | 02:00:58 | 202 | 11 + 133 + 58 |
| 19 | **git7 (this seat)** | **`t_261213014552fe6dc2`** | **`7f81077`** | **01:57:43** | **n/p in brief** | **02:01:00** | **197** | **4 + 133 + 60** |
| 20 | git3 | `t_261213014551b04713` | `2f0206f` | 01:57:47 | n/p in brief | 02:01:02 | 195 | 0 + 133 + 62 |

Derived cohort numbers (all stdlib, this run): allocated commit span **143 s**, flip span **62 s**, span difference **-81 s**, dwell (last allocated commit -> first allocated flip) **133 s**; lags n=20, min 195 s, max 276 s, band 81 s (= the span difference exactly), mean 231.3 s, median 221.5 s; order preservation 20/20; tail+dwell+flush sums verified 20/20 (recomputed this run). Relayed READY->done for the 17 study seats spans 1276-1865 s (sibling measurement, `studies/git48-wave249-landing-1212.md` cohort section); the three SL-PLAN seats (git3 filed 01:45:51Z, git6 and git7 filed 01:45:52Z, all D) are excluded from every READY series — none of the three can have a READY second inside the 01:28:55Z-01:39:39Z window the study seats occupy, because they were filed after that window closed. All twenty landed commits: author == committer = B4L Fleet, ancestors of HEAD (measured this run); 17 study payloads blob-equal to HEAD, the 3 SL-PLAN payloads deleted after landing by Feed commit `325df53` (2026-12-13T02:01:05Z, 4 files, 142 deletions) once their briefs were filed as board rows — a lifecycle deletion, not a blob fault.

Cross-wave comparison (same decomposition): tranche-2/wave249 — commit span 143 s, flip span 62 s, dwell 133 s, lags 195-276 s on span difference -81 s; wave241 (`studies/git7-wave241-landing-1212.md`) — Git7's own READY->LANDED was a 1053 s **point** that wave (joint SEEN+READY relayed), flip lag 232 s. The seat regressed from point to bracket not because the lander changed, but because the allocation line for a plan seat carries no relayed second: relay completeness, not latency, is the variable that moved.

## Findings

**F1 — There is no READY sha in this chain at all; the surviving sha is the landed commit, and its payload is already deleted.** Unlike the study seats (whose payloads embed a builder-tip sha that does not resolve here, sibling hygiene scan `studies/git48-wave249-landing-1212.md`), the plan payload carries no READY stanza and the brief relays no sha, so the sha split degenerates to a single honest value: `7f81077`, the landed commit. PASS-EQUIV at HEAD is not applicable — Feed `325df53` deleted `G-c14-held-breakthrough-count.md` at 2026-12-13T02:01:05Z, 5 s after git7's flip, with all four plan files (142 deletions). A reader who looks for the payload at HEAD finds nothing and must replay the commit; that is the lifecycle working as designed (brief consumed -> filed as board rows), named here so the absence is never read as a landing fault.

**F2 — READY->LANDED is a bracket [197, 908] s whose width is exactly the pre-commit leg.** Because the brief relays no READY second for git7, the only honest statement is READY in [filed 01:45:52Z, commit 01:57:43Z], giving READY->commit in [0, 711] s and READY->done in [197, 908] s. The bracket is tight in absolute terms (711 s wide, against row ages of ~1-2 h for the study seats) only because the plan seats were filed ~12 minutes before the sweep — an accident of planning-round timing, not a reporting improvement. This seat held a point last wave (1053 s, `studies/git7-wave241-landing-1212.md:56`) and holds a bracket this wave: the regression is in the relay, priced in seconds.

**F3 — The falling lag band is arithmetic; git7's 197 s is position 19, not speed.** Span difference -81 s = flip span 62 s - commit span 143 s, and the lag band is exactly 81 s (276 - 195). Git7's lag decomposes as tail 4 (last commit 01:57:47Z minus its commit 01:57:43Z) + dwell 133 + flush 60 (its flip offset in the flip window) = 197 s, identity verified 20/20 this run. The 24-commit segment (not 20) held four interleaved non-allocated commits; no per-seat speed reading survives the decomposition.

**F4 — First-try is a bounded negative, and the brief's pending traffic is another seat's.** Exactly one commit in `--all` names the subject row; the brief relays no FIX for git7 and its "READY1 pending: git5 (READY 01:55:35Z)" watch names a different seat. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here. The land gate's FIX-after-READY hold (`superleader/land_gate.py:134-137`) never visibly armed for this row in-clone.

**F5 — 78.3% of this row's life is pre-commit and internally NIC.** Filed->commit is 711 s of the 908 s row life; inside it sit claim (NIC, E2), mirror recovery (NIC, E3), the plan work itself, SEEN/READY (NIC, E4/E5), push, rebase-by-lander and queue — none separable, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim or READY second. The study seats have the same unseen interior; they merely have its endpoint (READY) relayed, which is why this seat's bracket exists where theirs are points.

**F6 — The zero->recover cycle measured again, and the relay gap is systematic for plan seats.** Probe 02:04:48Z read 228 s after git7's flip and probe 02:07:27Z 159 s after the first probe, both OPEN=0 with the identical zero-set; this study row was filed 180 s after the second probe (567 s after git7's flip). Same shape as wave241 (refill 513 s after flip, 173 s after probe 2) and sibling wave249 cuts (~150-206 s from second probe). The three plan seats share one allocation pattern — filed together at 01:45:51Z-01:45:52Z, committed at the tail of the segment (positions 18, 19, 20), flipped last (195-202 s lags), and relayed with neither second nor sha. That is a cohort-shaped omission in the brief, not three independent slips, which is what makes lesson 2 below zero-code and immediate.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**. Adoption re-checked at this freeze: wave241's winner (file refill from the LANDED flip event, not the probe pair) remains unadopted — refill here is still 180 s after probe 2 (F6) — and wave249 sibling lesson 1 (READY-stanza scanner test) remains unbuilt in `tests/` as a stanza-resolve+tree+row assertion (grep this run, sibling scan `studies/git48-wave249-landing-1212.md` hygiene section). Both are carried below with their repeat cost priced, not silently dropped.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test three waves have now ranked and none has built: scan every landed payload's READY stanza (and every brief-relayed READY sha) and fail when the quoted sha does not resolve here, does not carry that payload's path in its tree, or names another row's commit.** Wave249 measures 0 of 20 honest (sibling hygiene scan, F1-companion): every extracted payload sha and all three relayed shas fail `git cat-file -t`; this seat's plan payload carries no stanza at all, which the same test must classify (red: no own sha in artefact), not skip. Third consecutive measured wave (wave232 wrong-row, wave240 wrong-row from the diagnosing seat, wave249 all-absent/no-stanza) — a fault corrected twice in prose gets a test (S07). First testable step: for each `studies/*-landing-1212.md` READY line, assert the sha resolves, its tree contains the payload path, and its subject names the payload's row; red on the wave249 cohort forms, green on a landed squash sha. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the SEEN+READY second and sha for every allocated seat, including SL-PLAN seats — 17 of 20 seconds and 3 of 20 shas this wave, and the 3 excluded seats are exactly the bracketed ones.** The second is what makes READY->LANDED a point (sibling git48: 1707 s) instead of a bracket (this seat: [197, 908] s, F2); plan seats filed together at 01:45:51Z-01:45:52Z get the same one-line relay as study seats. Zero code, available on the next brief; F6 shows the omission is cohort-shaped, so one allocation-line template change closes all three seats at once. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Quote the span difference before any lag comparison, and name segment interleave.** Wave249: -81 s (62 - 143), so the 276 s -> 195 s fall is construction and git7's 197 s is position 19 (tail 4 + dwell 133 + flush 60, F3), not speed; the segment held 24 commits, not 20. One subtraction plus one interleave count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners, and report unrelayed READY legs as brackets with proved bounds.** Here: [0, 711] s + 197 s, never pooled into a single "wait" (F2, F5); the sixteen regular study seats agree (READY->commit 1492-1589 s dwarfs commit->flip 202-276 s, sibling measurement). A bracket with named bounds ([197, 908] s) is falsifiable; a point invented from a missing second is not. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **File each zeroed seat's next row from the LANDED flip event, not from the probe pair.** F6: refill keys on the probe tail for a fifth consecutive generation on this seat (567 s after flip, 180 s after probe 2; wave241: 513 s / 173 s) while both probes already read OPEN=0 after every flip. Scored below lessons 1-2 only on N (unchanged repeat, S02): the minutes are real (~9 min x 20 seats per wave) but the fleet has now measured this five times without adopting it in code; lessons 1-2 are the ones this wave's evidence newly prices. | 4 | 5 | 5 | 5 | 1 | **20** |

**Winner: lesson 1 first — the READY-stanza red test, still unbuilt after three measured waves.** It agrees with the sibling wave249 ranking (`studies/git48-wave249-landing-1212.md` lesson 1, 24/25 with identical criteria) and this seat's cut adds the fourth form of the fault: a plan payload with no stanza at all, where the scanner must fail closed rather than skip. Lesson 2 (23) is the zero-code half and should ship with the next brief regardless; lesson 1 wins the rank because it is the only option that makes the sha chain falsifiable in CI rather than in studies. Lesson 5 is recorded unadopted, fifth generation, so the repeat is visible instead of forgotten.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the bracket bounds rest on the row-id decode for filing (D) and the git committer stamp for the commit (M). If the board `created_at` differs from the row-id decode by minutes, the [197, 908] s bracket moves at both ends; the 197 s lag and the cohort decomposition do not.
- The bracket assumes READY preceded the landed commit (the land gate decides on the newest READY, `superleader/land_gate.py:110-145`). A READY posted after the squash but before the flip would widen READY->commit above 711 s and narrow the bracket from below; no in-clone record can exclude it, and none is claimed to.
- The pre-commit leg bundles claim, work, READY, push, rebase-by-lander and queue; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from two probes 159 s apart, identical zero-set); no absolute board count is claimed.
- The twenty-seat cohort is this brief's allocation inside a 24-commit segment; the four interleaved commits and the git5 READY pending since 01:55:35Z (B-tier, brief) carry no quoted flips here and are not folded into the wave statistics. Scoped landed >=1098 (cycle249) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20b brief: twenty-seat allocation with `done_at` seconds (git29 2026-12-13T02:00:00Z … git3 02:01:02Z; git7 02:01:00Z); SEEN+READY relays for 17 seats, none for git3/git6/git7; shas for git43 `ad308ecca962`, git44 `7ed91e35ec08`, git50 `62a9f12197f2`; probes 02:04:48Z + 02:07:27Z OPEN=0 each; READY1 pending git5 01:55:35Z; scoped landed >=1098 (cycle249) | 2026-12-13 | tool (60d) | E4, E5, E7, E10, cohort table, F2, F6 |
| S2 | Landed commits replayed this run at HEAD `fead2d08`: `7f81077` (git7, parent `e3047f9`, commit 2026-12-13T01:57:43Z, +36) and the nineteen cohort commits `ec7c516`…`2f0206f` in the 24-commit segment `92509ab..2f0206f`, author == committer = B4L Fleet, all ancestors of HEAD; payload blob `290135d6` at commit, absent at HEAD via Feed `325df53` (2026-12-13T02:01:05Z, 4 files, 142 deletions) | 2026-12-13 | tool (60d) | E6, E9, cohort table, F1-F3 |
| S3 | Subject payload read at `7f81077`: `docs/next_rows/G-c14-held-breakthrough-count.md` (planner STUDY header, areas G H, 2026-12-13; no READY stanza anywhere in the 36-line file) | 2026-12-13 | tool (60d) | E5, F1 |
| S4 | Sibling wave249 audit `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13): cohort table with git7 row (position 19, `7f81077`, lag 197 s), READY-hygiene scan 0 of 20, READY->done series for the 17 relayed seats, lesson ranking with identical criteria | 2026-12-13 | method (2y) | Cohort cross-check, F3, lessons 1-4 |
| S5 | This seat's predecessor `studies/git7-wave241-landing-1212.md` (git7, 2026-12-13): READY->LANDED point 1053 s from a joint relay, refill leg 513 s, lag-ladder decomposition, ranked winners re-checked for adoption | 2026-12-13 | method (2y) | F2, F6, lesson 5 adoption |
| S6 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); `superleader/ready_note.py:48-65` (READY grammar); `superleader/land_gate.py:84-145` (prefix-match, FIX-after-READY hold) | 2026-12-13 | tool (60d) | E2-E5, E8, F4, F5 |
| S7 | method `tests/test_fill23_claim_to_land_1210.py` definitions (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T01:45:52Z; this row -> 2026-12-13T02:10:27Z | 2026-12-10 | method (2y) | E1, E10 |
| S8 | tool `studies/evidence-sha-discipline-1210.md` (2026-12-11) — a landed sha is never the READY sha; citing the wrong one is a false proof; and `tools/study_freshness_check.py` (60-day tool threshold, `TOOL_LIMIT_DAYS = 60` at :30) | 2026-12-11 | tool (60d) | F1, lesson 1, CHECK classing |

Dated tally: S1-S8 = 8 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, bracket bound, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git7-wave249-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave249-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git7-wave249-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213014552fe6dc2 --oneline` (1 line); `git show 7f81077:docs/next_rows/G-c14-held-breakthrough-count.md` (36 lines, deleted at HEAD by `325df53`); `git log --reverse 92509ab..2f0206f --oneline` (24 lines)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `fead2d08`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave249-landing-1212.md
38
# >=5 dated sources verified (8 sources S1-S8 above, all in class at the reference date)
$ python3 tools/study_freshness_check.py studies/git7-wave249-landing-1212.md
studies/git7-wave249-landing-1212.md: dated=21 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 21 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_261213014552fe6dc2 --oneline
7f81077 SL-PLAN round 39 (areas G H): plan the next 20 rows (burst agent git7, row t_261213014552fe6dc2)
# exactly one commit names the subject row -> first-try bounded negative (E8, F4)
$ git show 7f81077:docs/next_rows/G-c14-held-breakthrough-count.md | wc -l
36
$ git cat-file -e HEAD:docs/next_rows/G-c14-held-breakthrough-count.md ; echo exit=$?
fatal: path 'docs/next_rows/G-c14-held-breakthrough-count.md' does not exist in 'HEAD'
exit=128
# payload absent at HEAD: deleted by Feed 325df53 after landing (E6, F1)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 80.70s (0:01:20)
# suite green on the final file state (checker sub-agent run, exit 0); this row adds one studies file and no code
$ git status --short
?? studies/git7-wave249-landing-1212.md
# only this studies file added by this row (pre-commit state, checker run)
```

## READY

READY: branch `burst/t_2612130210274fc7e0` @ `b33b2904ab650c4c5a4c665ffd3025123f42b278` — the first commit that carried this file alone (1 file, 188 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (the structural pattern F1 prices, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **38** >= 5; freshness exit 0 (dated lines in class at the reference, oldest in class); full suite `5093 passed, 4 skipped, 312 xfailed` (checker sub-agent run, exit 0). Subject landed commit `7f81077bd77d4dd8c0eef2c353dcd9c3afb1cad3` (git-measured, ancestor of HEAD at freeze, payload deleted by Feed `325df53` after landing).
