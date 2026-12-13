# git48 wave259b landing 1212: subject row t_261213035730f63463 done 2026-12-13T04:47:15Z — READY->done 2051 s as a point (1681 s READY->commit + 370 s commit->flip), position 5 of 10 in both orders, lag band 179-378 s = 199 s on a -181 s span difference, 10 consecutive commits with no interleave, and a hygiene form change: quoted first-add shas now fail to resolve in this clone (8 absent, 1 wrong-row, 1 deferred)

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git48-wave259b-landing-1212` · Seat: git48 · This row: `t_261213045509a750e5` (fill10b, cycle259 replacement, filed 2026-12-13T04:55:09Z by row-id decode) · Subject row: `t_261213035730f63463` (fill22b, cycle256 replacement — the row that wrote `studies/git48-wave256-landing-1212.md`; hub done 2026-12-13T04:47:15Z per this row's fill10b brief) · Landed commit in clone: `281a96dddd6d2902a144c8eee84264edbd3f3108` (git-measured, ancestor of HEAD at this freeze) · In-artefact READY sha: `337bfc40fe72` (sha12 only in the stanza, `studies/git48-wave256-landing-1212.md:221`; does not resolve in this clone this run, E5)

FILES: studies/git48-wave259b-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git48-wave259b-landing-1212.md` is absent from this worktree before this row's first write (`ls` -> No such file or directory; the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on it exits 2 — the red state of this row's check). No wave259 or wave259b file for any seat exists in this clone (highest landed wave is wave256). The fill10b brief allocates this slug to seat git48 alone; the nine sibling studies are separate slugs and separate files. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status` at freeze); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `tools/` holds `study_freshness_check.py` for this purpose). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git48-wave256-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git48-wave259b-landing-1212.md` answering one question: seat git48's just-landed row `t_261213035730f63463` flipped done at 2026-12-13T04:47:15Z inside the burst_lander tranche-2 sweep (allocated commit window 04:40:41Z-04:44:37Z, flip window 04:46:41Z-04:47:36Z) that zeroed the ten allocated seats (leader probes 04:50:16Z + 04:52:22Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file in `git status`, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing, tail+dwell+flush decomposition and the READY-sha hygiene scan come from this seat's `studies/git48-wave256-landing-1212.md` (2026-12-13) — the subject payload itself. Gaps only this file fills: (a) this cut audits the wave256 auditor's own landing; the quoted in-artefact sha (`337bfc40fe72`) does not resolve in this clone, reversing the wave256 form where quoted shas resolved but were blob-stale; (b) the cohort is ten seats in ten consecutive commits with no interleave, after a 798 s gap from the previous landed commit; (c) the brief relays a plain SEEN+READY second for 9 of 10 seats (git37 SEEN-only) and a sha for none.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z), wall freeze `date -u` 2026-12-13T05:05:39Z at first measurement. Subject landed commit `281a96d` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `09e984b` (git28), 1 file +225, diff exactly `studies/git48-wave256-landing-1212.md`, blob `047474e…` equal to HEAD's blob. Exactly one commit in `--all` and on HEAD names the subject row — and exactly one names each of the other nine cohort rows. The ten allocated commits are consecutive on the parent chain (`ead2a1a`..`aa0879d`, 04:40:41Z-04:44:37Z), preceded by `d113644` (git39 wave256, 04:27:23Z, 798 s earlier). The subject payload's quoted sha `337bfc40fe72` fails `git cat-file -t` (exit 128) in this clone.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the nine cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`; (4) grade the READY instant/sha and the landed commit; (5) scan the cohort payloads' READY forms, testing resolve + path-carry + row-name + blob-equality; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a point with its two legs named, never pooled; first-try stated as a bounded negative; cohort table complete 10/10 with the consecutive segment named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git48's subject row `t_261213035730f63463` — the fill22b row that wrote `studies/git48-wave256-landing-1212.md` — was flipped done on the hub at 2026-12-13T04:47:15Z, 5th of the ten seats zeroed in tranche 2 of this sweep. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what does the sha state say about fleet hygiene?

Answer: READY->done is a measured point, 2051 s (34m11s) = 1681 s READY->landed-commit + 370 s commit->flip, because this brief relays the SEEN+READY second (2026-12-13T04:13:04Z) with no sha for git48. The landed commit (`281a96d`) carries the final bytes; the in-artefact quoted sha (`337bfc40fe72`) does not resolve in this clone, so neither path-carry nor blob-equality can be tested here. Position is 5 of 10 in both commit and flip order; the 378 s -> 179 s lag fall is the -181 s span difference plus position, not seat speed. First-try is a bounded negative. Filed->READY, 934 s (31.3% of the 2985 s row life), is the leg no headline quotes.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:57:30Z (D, row-id decode `t_261213035730f63463`)
- Hub SEEN+READY (brief relay): 2026-12-13T04:13:04Z (B, this row's fill10b brief; no sha relayed for git48)
- Landed commit `281a96d`: 2026-12-13T04:41:05Z (M, committer 2026-12-12T23:41:05-05:00)
- Sweep allocated commit window: 2026-12-13T04:40:41Z-04:44:37Z (M, ten allocated commits, consecutive, no interleave)
- Sweep flip window: 2026-12-13T04:46:41Z-04:47:36Z (B, ten quoted `done_at` seconds)
- Subject hub done: 2026-12-13T04:47:15Z (B, this row's fill10b brief)
- Leader zero-open probes: 2026-12-13T04:50:16Z and 04:52:22Z, OPEN=0 each, identical zero-set (B, this row's fill10b brief)
- This study row filed: 2026-12-13T04:55:09Z (D, row-id decode `t_261213045509a750e5`)
- This worktree HEAD: `aa0879d` (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z), freeze by `date -u` 2026-12-13T05:05:39Z at first measurement (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:57:30Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->READY leg below | When git48 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git48 |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | same relayed second as E5, 2026-12-13T04:13:04Z | B (brief) + M (code form) | SEEN is machine-posted immediately before READY on green (`burst/supervisor.py:537-538`), so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) + in-artefact stanza | hub: 2026-12-13T04:13:04Z, sha not relayed for git48; stanza: branch `burst/t_261213035730f63463` @ `337bfc40fe72` (`studies/git48-wave256-landing-1212.md:221`), described there as the first commit that carried the file alone (1 file, 225 insertions) | B (hub at) + A (stanza text M in blob) | The stanza names its own branch/row correctly; the form `READY <branch> <sha12>` is the gate's (`superleader/ready_note.py:48-65`); the hub second makes READY->done a point | That the quoted sha names anything in this clone: `git cat-file -t 337bfc40fe72` exits 128 this run, so resolve / path-carry / blob-equality are untestable here — the builder object was not retained (contrast wave256, E5 there: quoted `98dba5f…` resolved but was blob-stale); the gate's prefix-match (`superleader/land_gate.py:84,142`) can only have been applied walker-side against the builder tip before pruning |
| E6 | Landed commit = pushed tip | `281a96dddd6d2902a144c8eee84264edbd3f3108`, committer 2026-12-13T04:41:05Z, parent `09e984b` (git28), author == committer = B4L Fleet, 1 file +225, ancestor of HEAD, blob == HEAD blob (`047474e07af463aebf7c47e1346338964d3b33a7`) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes); position input for E9 | The push second itself; the builder-side commit split (first commit + restating follow-up named in the payload stanza) — the builder objects are absent in this clone (E5) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T04:47:15Z | B (brief) | Flip instant; commit->flip = 370 s; position 5/10 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file on HEAD is `281a96d`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` and on HEAD names the row (`281a96d`); brief relays no FIX for git48 | M (bounded negative) | First-try CONSISTENCY; no send-back commit landed. Cohort-wide: exactly 1 commit names each of the 10 rows (measured this run) | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here, and any builder-side restatement is pruned (E5) |
| E9 | Cohort position | 5 of 10 in this sweep (commit order and flip order agree, 10/10) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held ten rows in tranche 2; rows landed in tranche 1 (`d113644` and earlier, 04:27:23Z) are outside this allocation |
| E10 | Zero->recover context | probes 04:50:16Z + 04:52:22Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 04:55:09Z (D) | B + D | Replacement-driven refill: the study row was filed 167 s after the second probe, 474 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> READY | 03:57:30Z -> 04:13:04Z | **934 s = 15m34s** (31.3% of row life) | D (E1 + E5-B) |
| READY -> landed commit | 04:13:04Z -> 04:41:05Z | **1681 s = 28m01s** (82.0% of READY->done) | D (E5-B + E6) |
| landed commit -> hub done | 04:41:05Z -> 04:47:15Z | **370 s = 6m10s** | D (E6 + E7) |
| READY -> LANDED (done) | **2051 s = 34m11s, a point** | 1681 + 370, identity closes exactly | D (E5-B + E6 + E7) |
| filed -> LANDED (row age) | 03:57:30Z -> 04:47:15Z | **2985 s = 49m45s** | D (E1 + E7) |

The READY->LANDED point exists only because the brief relays the hub second. Its two legs have different owners (1681 s of push/rebase-by-lander/queue before the commit exists on main — the first allocated commit starts 1730 s after the first relayed READY, so this leg is mostly batch-start wait; 370 s of flip drain after it) and are reported separately, never pooled.

## Cohort table — this sweep's ten allocated seats (tranche 2), paired by row id

Tier M commit columns replayed this run at HEAD `aa0879d`; tier B READY seconds and flip seconds are this row's fill10b brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The ten commits are consecutive on the parent chain (`ead2a1a`..`aa0879d`, 04:40:41Z-04:44:37Z) with no interleaved commit inside the segment; the preceding commit is `d113644` (git39-wave256, 04:27:23Z), 798 s before the first tranche-2 commit. These ten are the allocated tranche-2 zeroed seats, not a claimed complete drain census. Tier warning, stated here and never pooled: git37 relays a SEEN second only (04:29:14Z, "READY per notes", no READY second), so its READY->done figure is a SEEN->done bracket, not a point; it is excluded from every READY statistic below, while its commit->flip lag (commit-measured) stays in the lag statistics. The regular set is n=9.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---|---|---|---|---|---|---|---:|---|---|
| 1 | git43 | `t_261213035726d1f810` | `ead2a1a` | 04:40:41 | 04:11:51 | 04:46:41 | 360 | 236 + 124 + 0 | 2090 / 1730 |
| 2 | git30 | `t_261213035714572102` | `543a9bb` | 04:40:45 | 04:12:25 | 04:46:59 | 374 | 232 + 124 + 18 | 2074 / 1700 |
| 3 | git23 | `t_261213035706fb10b3` | `3616340` | 04:40:50 | 04:12:47 | 04:47:08 | 378 | 227 + 124 + 27 | 2061 / 1683 |
| 4 | git28 | `t_261213035713991420` | `09e984b` | 04:40:54 | 04:12:50 | 04:47:12 | 378 | 223 + 124 + 31 | 2062 / 1684 |
| 5 | **git48 (this seat)** | **`t_261213035730f63463`** | **`281a96d`** | **04:41:05** | **04:13:04** | **04:47:15** | **370** | **212 + 124 + 34** | **2051 / 1681** |
| 6 | git34 | `t_261213035718eff021` | `eb9bf0c` | 04:41:26 | 04:13:05 | 04:47:18 | 352 | 191 + 124 + 37 | 2053 / 1701 |
| 7 | git25 | `t_2612130357106f483c` | `42174df` | 04:42:22 | 04:13:28 | 04:47:21 | 299 | 135 + 124 + 40 | 2033 / 1734 |
| 8 | git24 | `t_261213035708740a4f` | `13179f8` | 04:43:37 | 04:14:44 | 04:47:25 | 228 | 60 + 124 + 44 | 1961 / 1733 |
| 9 | git26 | `t_261213035711445552` | `85455dd` | 04:44:12 | 04:15:49 | 04:47:32 | 200 | 25 + 124 + 51 | 1903 / 1703 |
| 10 | git37 | `t_261213035721e7ad6a` | `aa0879d` | 04:44:37 | 04:29:14 SEEN only | 04:47:36 | 179 | 0 + 124 + 55 | 1102 (SEEN bracket) / 923 (SEEN bracket) |

Derived cohort numbers (all stdlib, this run): allocated commit span **236 s**, flip span **55 s**, span difference **-181 s**, dwell (last allocated commit -> first allocated flip) **124 s**; lags n=10, min 179 s, max 378 s, band 199 s, mean 311.8 s, median 356.0 s; order preservation 10/10 (commit order == flip order, and READY order == commit order for the nine regular seats); the lag fall is flat 348-378 s through position 6, then tail-dominated down to 179 s at position 10 — the band is construction (span difference) plus the late tail, not a per-seat speed order. Relayed READY->done for the regular nine (git37 SEEN-bracket excluded): 1903-2090 s, mean 2032.0 s, median 2053 s; git48's 2051 s sits at the median because its READY second is mid-window, not because its queue leg is seat-specific. READY->commit for the nine regular seats spans only 1681-1734 s (band 53 s, mean 1705.4 s, median 1701 s) while their READY seconds span 238 s (04:11:51Z-04:15:49Z): the first allocated commit (04:40:41Z) starts 1730 s after the first relayed READY, so the pre-commit leg is a shared batch-start wait, tighter this tranche than last wave's 498 s band. All ten landed commits: author == committer = B4L Fleet, ancestors of HEAD, each the sole commit naming its row in `--all` (measured this run).

Cross-wave comparison (same decomposition): wave259b tranche 2 — commit span 236 s, flip span 55 s, dwell 124 s, lags 179-378 s on span difference -181 s, segment 10 consecutive commits after a 798 s gap; wave256 (`studies/git48-wave256-landing-1212.md:98-100`) — commit span 306 s, flip span 77 s, dwell 116 s, lags 189-422 s on -229 s, segment 24 commits with 2 interleaved; wave252 — commit span 63 s, flip span 41 s, dwell 132 s, lags 172-195 s on -22 s. Dwell now reads 116-132 s across three waves (124 s here): the lander's post-commit wait stays the stable pacing number, while the lag band widens with the commit span. Subject READY->commit held near wave256's level (1681 s here vs 1938 s there) because both sweeps' batches started ~29 minutes after the first READY; the tranche-2 READY->commit band (53 s) is far tighter than wave256's regular-cohort band (498 s), which is batch cadence, not seat speed.

## READY hygiene across the cohort (measured 2026-12-13, extends the wave256 scan)

Machine-checkable means a stanza quoting a sha that (a) resolves in this clone, (b) whose tree carries that seat's payload file, and (c) whose subject names that seat's row — plus (d) whose payload blob equals the landed commit's payload blob. (a)-(c) are wave252's test; (d) was forced by wave256's measurement. Payload READY sections read at HEAD blobs this run; every quoted own sha was tested with `git cat-file -t` and, where it resolves, `git cat-file -e <sha>:<path>`; a non-resolving quote fails (a) and (b)-(d) are untestable, recorded as such.

| Seat | Payload READY section | Quoted own sha | (a) Resolves? (b) Carries path? (c) Names row? (d) Blob == landed? | Verdict |
|---|---|---|---|---|
| git23 | `studies/git23-wave256-landing-1212.md:252` | `ce88074205eb9a9239e314f2583f768c0c5a8863` | **NO** (exit 128) / untestable / untestable / untestable | red on (a): absent builder object |
| git24 | `studies/git24-wave256-landing-1212.md:411` | `584f336c2f16c4506fdc9908dc7dfcb521fa269b` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git25 | `studies/git25-wave256-landing-1212.md:356` | `f0e60983b013d56b5478286ec7a828025d3b0bd6` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git26 | `studies/git26-wave256-landing-1212.md:224` | `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (freeze HEAD at its freeze) | YES / **NO** (`cat-file -e …:studies/git26-wave256-landing-1212.md` exit 128) / **NO** (subject is git17-wave255, row `t_261213034221b26213`) / n/a | red: resolves-but-wrong-row (freeze-HEAD quote) |
| git28 | `studies/git28-wave256-landing-1212.md:317` | `f87dcf9fc0670c343e17704152825c1b08c5cf78` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git30 | `studies/git30-wave256-landing-1212.md:523` | `bec47187862b7414b7016b211f7efc536aba4e79` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git34 | `studies/git34-wave256-landing-1212.md:346` | `94bdb5b87f83997ce7ee77071456e5130bb690bc` | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| git37 | `studies/git37-wave256-landing-1212.md:527` | — (defers sha to the row note, standing form) | n/a | red: no own sha in artefact (honest deferral) |
| git43 | `studies/git43-wave256-landing-1212.md:393` | `fe1ff57c2860` (sha12 in stanza) | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |
| **git48** | `studies/git48-wave256-landing-1212.md:219` | `337bfc40fe72` (sha12 in stanza) | **NO** (exit 128) / untestable / untestable / untestable | red on (a) |

0 of 9 quoted own shas resolve-and-carry-and-name-and-match; 8 are absent builder objects in this clone, 1 resolves to another row's commit (git26 freeze-HEAD quote), 1 payload carries no own sha (git37 deferral). The form changed again: wave256 measured ten quoted shas all resolving but blob-stale (builder objects retained via `--all` refs); wave259b measures the same stanza habit — quote the first-add commit — with the builder objects pruned, so leg (a) fails before (b)-(d) can be tested. A sha embedded in a file can never name the commit that lands the file; quoting the first-add builder commit is quotable only while that object survives in the reader's clone, which this wave shows it does not reliably do. No test in `tests/` scans landed payload READY stanzas for resolve+tree+row+blob match (the wave256 grep finding stands; no scanner was added since). Sixth consecutive measured wave: wave232 wrong-row, wave240 wrong-row, wave249 all-absent (0 of 20), wave252 0 of 15 (all-absent plus wrong-row), wave256 0 of 10 blob-equal (all-resolving but stale), wave259b 0 of 9 (8 absent, 1 wrong-row).

## Findings

**F1 — The sha split persists and changes form again: quotes are now absent, not stale.** The subject row's chain carries `337bfc40fe72` (in-artefact sha12, does not resolve here), no brief-relayed sha, and `281a96d` (landed commit, the only commit carrying the final file). Cohort-wide: eight first-add quotes fail to resolve in this clone, one freeze-HEAD quote resolves to git17's wave255 commit, one payload defers honestly. Wave256's four-leg test would have passed legs (a)-(c) for ten seats and failed (d); this wave fails (a) for eight. Any single-sha citation from this chain is still wrong unless the reader picks the landed commit — or the stanza defers, as git37's does.

**F2 — READY->LANDED is a point (2051 s) whose dominant leg is a shared batch-start wait, and it is now tight.** 1681 s (82.0%) elapsed between the hub READY second and the landed commit existing on main; only 370 s (18.0%) is commit->flip. For the nine regular seats READY->commit spans just 1681-1734 s (band 53 s) — the first allocated commit starts 1730 s after the first relayed READY, so this leg is the lander's batch schedule, shared by all ten seats. Pooling it as a per-seat "READY->LANDED wait" hides the batch schedule the fleet can actually move; wave256's subject read 1938 s on the same shared schedule.

**F3 — The falling lag band is arithmetic on a clean segment.** Span difference -181 s = flip span 55 s - commit span 236 s; the lag band is 199 s (179-378 s), flat 348-378 s through position 6 then falling with the tail. The segment is 10 consecutive commits with no interleave, preceded after a 798 s gap by `d113644` (git39, tranche 1's last commit at 04:27:23Z) — name the gap, every time; unlabelled, the tranche split looks like a slow lander period. Git48's 370 s is position 5 (tail 212 s), not its speed. Dwell is again the stable number: 124 s here, 116 s in wave256, 132 s in wave252.

**F4 — Filed->READY is 31.3% of this row's life and remains the least instrumented leg.** 934 s from filing (2026-12-13T03:57:30Z) to the hub READY second, against 2051 s READY->done. Inside that 934 s sit claim (NIC, E2), mirror recovery (NIC, E3), build, and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second.

**F5 — First-try is a bounded negative, cohort-wide, with builder restatements invisible.** Exactly one commit in `--all` names the subject row, and exactly one names each of the other nine cohort rows; the brief relays no FIX for any of the ten. The payload stanza itself records a builder-side first commit plus a restating follow-up (`studies/git48-wave256-landing-1212.md:221`), yet neither builder object resolves in this clone — the lander's squash (`281a96d`, 1 file +225) is the sole retained object. This is consistency with a first READY for the whole tranche, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F6 — The zero->recover cycle measured again, twice-probed, identical zero-set.** The last flip (git37) landed at 04:47:36Z; probe 04:50:16Z read 160 s after it and probe 04:52:22Z 126 s after the first, both OPEN=0 with the identical zero-set; this study row was filed 167 s after the second probe. Same shape as wave256 (probes 03:51:09Z + 03:54:02Z, row filed 208 s later) and wave252 (~181 s). A one-study-per-seat replacement pipeline's steady state is OPEN=0 between the flip and the refill; the refill latency (~167-208 s from second probe) is stable across waves — it is not the bottleneck the probes make it look like.

**F7 — The READY-second relay is tier-mixed at the end (9 plain + 1 SEEN-only of 10); sha relay is 0 of 10.** This brief relays a plain SEEN+READY second for nine seats and git37 SEEN-only (04:29:14Z, "READY per notes", no READY second, no sha). Pooling git37's 1102 s SEEN bracket with the regular nine (1903-2090 s) would move the mean without adding information; the exclusion is stated in the cohort table. Unlike wave256, where the sole relayed sha (git39) was the one green citation, this brief relays no sha for any seat — the quotable form (final builder tip, blob-equal) exists in the code path (`burst/supervisor.py:532`) but was not carried into the allocation lines. Zero code, available on the next brief.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test waves232/240/249/252/256 ranked first and wave259b re-specifies with the absent-object leg: scan every landed payload's READY stanza (and every brief-relayed READY sha) and fail when a quoted sha does not resolve in a fresh clone of main, does not carry that payload's path in its tree, names another row's commit, or its payload blob differs from the landed commit's payload blob — unless the stanza explicitly defers the sha to the row note (git37's form this wave).** Wave259b measures 0 of 9 quoted shas passing (8 absent builder objects, 1 wrong-row freeze-HEAD), 1 deferral; wave256 measured the same habit with objects retained (0 of 10 blob-equal). Sixth consecutive measured wave with no scanner in `tests/` — a fault corrected six times in prose gets a test (S07). First testable step: for each `studies/*-landing-1212.md` READY quote on HEAD, assert resolve + tree-carries-path + subject-names-row + blob-equality against the HEAD commit naming that row, or an explicit deferral; red on `337bfc40fe72` (exit 128) and on `1d13db1…` (wrong row), green on deferrals and on landed squashes. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the final builder tip sha (not the first commit), labelled by tier — seconds for every seat, sha for every seat.** This brief: 9 plain seconds + git37 SEEN-only; sha 0 of 10. The second is what makes READY->done a point (2051 s here, F2) instead of git37's 1102 s SEEN bracket; the tip sha is what makes the chain falsifiable (lesson 1's green case, proven by git39's relay in wave256). Zero code, available on the next brief. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Quote the span difference and the segment construction before any lag comparison.** Wave259b: -181 s (55 - 236), so the 378 s -> 179 s fall is construction and git48's 370 s is position 5, not speed (F3); the segment is 10 consecutive commits after a 798 s gap from tranche 1's last commit — say which, every time. One subtraction plus one gap count, stated first, kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners, and name batch-start wait inside the first.** 1681 s vs 370 s here (F2, 82.0% pre-commit); the batch started 1730 s after the first READY and the regular cohort's READY->commit band is only 53 s, so the pre-commit leg is a shared schedule, not a per-seat queue. Pooling hides the schedule the fleet can actually move. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Carry the claim/BURST-404 second into the allocation line.** Git48's filed->claim leg is NIC this cut (E2) while 31.3% of row life sits in filed->READY (F4); without it, that leg cannot be split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — the READY-stanza red test, still unbuilt after six measured waves, now re-specified with the absent-object leg.** Wave232 ranked it first on a wrong-row instance; wave240 supplied the second instance from the diagnosing seat itself; wave249 supplied the third measurement (0 of 20, all-absent); wave252 the fourth (0 of 15, all-absent plus wrong-row); wave256 the fifth (0 of 10 blob-equal despite resolving) and the green exemplar (git39's relayed final tip); wave259b supplies the sixth (0 of 9, 8 absent in this clone plus 1 wrong-row) and the honest deferral form (git37) that defines the passing alternative. Lesson 2 (23) is the zero-code half and should ship with the next brief regardless; lesson 1 wins the rank because it is the only option that makes the sha chain falsifiable in CI rather than in studies.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the 04:13:04Z READY second is brief-relayed (B-tier), and if that relay names the SEEN second rather than READY, the 2051 s point overstates READY->done by the SEEN->READY gap (same-second by construction, `burst/supervisor.py:537-538`, so the bias is sub-second to seconds, not minutes).
- The 1681 s READY->commit leg bundles push, rebase-by-lander, queue and batch-start wait; the split among those is not observable in-clone and is not guessed. The batch-start reading rests on the first allocated commit time (04:40:41Z, M) minus the first relayed READY second (04:11:51Z, B).
- Builder-object absence is clone-dependent: a clone retaining the builder refs (as wave256's did) would pass leg (a) for the eight absent quotes and fail them on leg (d) instead. Legs (b)-(d) are therefore untestable for those eight here and are recorded untestable, never passed; the ranked test must run against a fresh clone of main, where retention is not assumed.
- Git37's relay is SEEN-only, relayed by the same brief line shape as the nine plain seconds; every READY statistic in this study excludes it, and if its tier is in fact the same SEEN+READY second, then its READY->done point belongs in the cohort mean — the exclusion is stated, reversible, and the raw pair is in the cohort table either way.
- The in-artefact stanza carries no instant (date-only freeze in the payload), so no stanza->hub gap is computed this cut; neither its sha nor a date is used for the hub leg.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5), and builder-side restatements are pruned here (E5).
- Open counts are B-tier (per-seat OPEN=0 from two probes 126 s apart, identical zero-set); no absolute board count is claimed.
- The ten-seat cohort is this brief's tranche-2 allocation; it happens to form a clean 10-commit segment in-clone, but tranche-1 rows with flips earlier the same morning are not folded into the wave statistics. Scoped landed >=1239 (cycle259) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill10b brief: ten-seat tranche-2 allocation with `done_at` seconds (git43 2026-12-13T04:46:41Z … git37 04:47:36Z; git48 04:47:15Z); SEEN+READY relays for 9 plain seats (git48 04:13:04Z), git37 SEEN-only 04:29:14Z "READY per notes"; no sha relayed for any seat; probes 04:50:16Z + 04:52:22Z OPEN=0 each; scoped landed >=1239 (cycle259) | 2026-12-13 | tool (60d) | E4, E5, E7, E10, cohort table, F6, F7 |
| S2 | Landed commits replayed this run at HEAD `aa0879d`: `281a96d` (git48, parent `09e984b`, commit 2026-12-13T04:41:05Z, +225) and the nine cohort commits `ead2a1a`…`aa0879d` consecutive (04:40:41Z-04:44:37Z), preceded by `d113644` (git39, 04:27:23Z), author == committer = B4L Fleet, all ancestors of HEAD; subject blob == HEAD blob (`047474e…`) | 2026-12-13 | tool (60d) | E6, E8, E9, cohort table, F2-F5 |
| S3 | In-artefact READY stanza in the subject payload: `studies/git48-wave256-landing-1212.md:221` (READY branch @ `337bfc40fe72`, first commit carrying the file alone); fails `git cat-file -t` this run (measured) | 2026-12-13 | tool (60d) | E5, F1, hygiene scan |
| S4 | Cohort payload READY sections read at HEAD blobs this run: git23 `:252`, git24 `:411`, git25 `:356`, git26 `:224`, git28 `:317`, git30 `:523`, git34 `:346`, git37 `:527`, git43 `:393`, git48 `:219`; eight quoted shas exit 128 on `git cat-file -t`, git26's resolves to git17-wave255's commit and does not carry its path, git37 defers | 2026-12-13 | tool (60d) | Hygiene scan, F1, F7, lesson 1 |
| S5 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`, last touch 2026-12-12), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then READY machine writers) | 2026-12-12 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:84,110-145` (last touch 2026-12-09) — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match against branch head (`_prefix_ok` :84, used :142) | 2026-12-09 | tool (60d) | E5, E8, F5 |
| S7 | tool `superleader/ready_note.py:48-65` (last touch 2026-12-08) — the `READY <branch> <sha12>` writer form | 2026-12-08 | tool (60d) | E5, hygiene scan form |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC; last touch 2026-12-11) — subject -> 2026-12-13T03:57:30Z; this row -> 2026-12-13T04:55:09Z | 2026-12-11 | method (2y) | E1, E10 |
| S9 | `studies/git48-wave256-landing-1212.md` (git48, 2026-12-13) — predecessor cut and subject payload: 0-of-10 blob-equal hygiene scan, 24-commit segment with interleave, tail+dwell+flush method, first READY-stanza-test ranking, dwell 116 s | 2026-12-13 | method (2y) | F1-F7, lessons, cross-wave |
| S10 | `studies/git48-wave252-landing-1212.md` (git48, 2026-12-13) — earlier cut: 0-of-15 hygiene scan, clean 15-commit segment, dwell 132 s | 2026-12-13 | method (2y) | F3, cross-wave |
| S11 | tool `studies/evidence-sha-discipline-1210.md` (2026-12-11) — a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-11 | tool (60d) | F1, lesson 1 |
| S12 | tool `tools/study_freshness_check.py` (last touch 2026-12-10) — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-08). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git48-wave259b-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave259b-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave259b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log HEAD --grep=t_261213035730f63463 --oneline` (1 line); `git rev-parse 281a96d:studies/git48-wave256-landing-1212.md` == `git rev-parse HEAD:studies/git48-wave256-landing-1212.md`; `git cat-file -t 337bfc40fe72` exits 128 (absent builder object); `git log --reverse ead2a1a^..aa0879d --oneline` (10 lines, consecutive, no interleave)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `aa0879d`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave259b-landing-1212.md
42
# >=5 dated sources verified (12 sources S1-S12 above, all in class at the 2026-12-13 reference); count at the checker freeze, before this output block's own dated lines
$ python3 tools/study_freshness_check.py studies/git48-wave259b-landing-1212.md
studies/git48-wave259b-landing-1212.md: dated=26 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 26 dated lines (60-day tool threshold), oldest 2026-12-08
$ git log HEAD --grep=t_261213035730f63463 --oneline
281a96d SL-GOAL study git48-wave256-landing-1212 [fill22b] (burst agent git48, row t_261213035730f63463)
# exactly one HEAD commit names the subject row -> first-try bounded negative (E8, F5)
$ git rev-parse 281a96d:studies/git48-wave256-landing-1212.md ; git rev-parse HEAD:studies/git48-wave256-landing-1212.md
047474e07af463aebf7c47e1346338964d3b33a7
047474e07af463aebf7c47e1346338964d3b33a7
# PASS-EQUIV landed==HEAD blob (E6)
$ git cat-file -t 337bfc40fe72
# fatal: Not a valid object name 337bfc40fe72 (exit 128)
# absent builder object, as graded in E5/F1 — an expected red leg, not a check failure
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 269.08s (0:04:29)
# suite green on the checker sub-agent's run (exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213045509a750e5`; sha is the commit carrying this file alone, recorded on the row note with the CHECK output (Done-when 3) — a sha embedded in this file can never name the commit that lands it (F1's structural pattern, stated rather than hidden; git37's deferral form in this cohort). Subject landed commit `281a96dddd6d2902a144c8eee84264edbd3f3108` (git-measured, ancestor of HEAD, blob-equal to HEAD). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git48-wave259b-landing-1212.md (new — this file only)
