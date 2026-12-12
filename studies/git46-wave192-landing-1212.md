# git46 wave192 landing (2026-12-12): SL-GOAL study git46-wave175 [fill23], row t_2612121149348a7b31 -> 8c06260, note chain and READY->LANDED latency

Study date: 2026-12-12
Seat / audited primary row: git46 / `t_2612121149348a7b31` (the fill23 study that produced `studies/git46-wave175-landing-1212.md`; landed commit `8c062606f8f629f5e0f9dd1657ee26c496a32832`, 1 file / +140, done 14:42:13Z).
This row: `t_261212145103d4f533` (SL-GOAL study git46-wave192-landing-1212 [fill4])
Slug: `studies/git46-wave192-landing-1212.md`

Freeze times, stated once and used everywhere below: audited row filed 2026-12-12T11:49:34Z (D, row-id decode); the audited file's own content freeze 2026-12-12T13:49:07Z (B/G, quoted inside that file's line 8); lander squash applied 2026-12-12T14:40:03Z (G, git, this run); done/LANDED 2026-12-12T14:42:13Z (B, this row's brief, git46 allocation line); wave applies 2026-12-12T14:39:58Z-14:40:18Z (G, this run, 5 commits, 20 s); five allocated done flips 2026-12-12T14:42:10Z-14:42:20Z (B); this row filed 2026-12-12T14:51:03Z (D, row-id decode). Freeze measured 2026-12-12T16:17:06Z (`date -u`, this run); base HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` measured at the same minute (G, this run).

Provenance tiers: **B** brief-supplied, **G** measured in git/code this run, **D** derived by stdlib `datetime` from quoted clocks, **C** computed, **NIC** not-in-clone (named gap, never upgraded).

Stand-down check: `studies/git46-wave192-landing-1212.md` was absent at first write (`test -e` -> ABSENT, measured 2026-12-12) and no commit on any ref in this clone names it (`git log --all -- studies/git46-wave192-landing-1212.md` empty, measured 2026-12-12); a whole-tree grep for `wave192` returns 0 hits outside this new file — write, do not stand down.

Cohort context at this row's freeze (B, this row's brief, cited not re-derived): 3 READY rows still await verdicts (git34/git22/git27); BURST rows 23 mirror-404 + 11 agent rc125/rc1/rc0 claimed-stuck (a different claimed pool, not this row); 7 HELP7-released todo rows unclaimed; git15 fill2 row requeued to todo 2026-12-12T14:46:23Z (lease expired, evidence only); scoped landed >= 853 (cycle192).

## STUDY note (FIRST-GO, written before the first content section on this row)

- **ASKS**: Audit this seat's just-landed row `t_2612121149348a7b31`: the note chain filing -> claim/SEEN -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX rounds, and any brief-404/mirror leg — with the landed commit and its content at HEAD verified by me, never from note text alone. Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do first), one file only in git status, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, READY carrying branch/sha + CHECK output.
- **BEST**: The landed leg is fully measurable in git; the hub-only legs (claim/SEEN/READY/FIX) are not in this checkout, so READY->LANDED ships as a measured commit->done value plus an explicit bracket, never an invented READY minute. This row is a special case: its own landed artifact *states* a content freeze (13:49:07Z) and a READY line that points at a sha, so the bracket's upper end is pinned by the artifact itself, and the READY-sha claim can be checked against the commit body. Reuse the landed wave175/0126 audit form (tier split B vs G, absence never upgraded to PASS, commit->done not relabelled READY wait); extend only with the artifact-freeze bracket and the READY-sha body check.
- **DATA**: Brief clocks (B): audited row done 2026-12-12T14:42:13Z; wave done window 14:42:10Z-14:42:20Z over 5 git rows; 4 zeroed seats git10/git19/git30/git46; probe/cohort counts above. Git clocks (G, this run): `8c06260` at 14:40:03Z, parent `1f52054`, 1 file +140 `studies/git46-wave175-landing-1212.md`, author = committer; wave 14:39:58Z-14:40:18Z, one linear chain, 4/4 links checked, gaps 5/5/6/4 s. Code (G, this run): `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); no board dir in clone (`find` empty). Row-id decode method validated 2026-12-10 (`tests/test_fill23_claim_to_land_1210.py:147-148`, from the predecessor study). Baseline suite measured 2026-12-12T16:0xZ this run before the first write: see CHECK below.
- **PLAN**: (1) stand-down check: slug absent, no landed commit names it (measured 2026-12-12); (2) pin filing from row-id digits, verify sha/stat/parent/apply-position myself; (3) verify ancestry and landed-content equality at HEAD; (4) read the landed artifact's own freeze + READY line and check the READY-sha claim against the commit body (subject-only or not); (5) compute every leg with stdlib `datetime` and bracket READY->LANDED using the artifact freeze as the upper end; (6) first-try verdict by searching all refs for the row id; (7) rank fleet lessons against the measured gaps.
- **DONE-10/10**: evidence table (row ids + timestamps + LANDED sha); READY->LANDED a measured commit->done value plus an explicit artifact-pinned bracket; READY at/by/sha stated with its NIC gap; first-try verdict with its search stated; >=5 dated sources inside the freshness window; ranked conclusion (first = do first); brief CHECK measured; only this one studies file added to git (the pre-existing harness-owned `opencode.json` modification is not this row's change and is not staged).

## Question

The fill4 allocation exists because the burst lander flipped 5 git rows done on 2026-12-12 (done_at 14:42:10Z-14:42:20Z, B), zeroing four seats, and the leader probed OPEN=0 on each (B). This seat's common audit: reconstruct row `t_2612121149348a7b31`'s chain from filing to LANDED, measure READY->LANDED, price the READY at/by/sha claim, and say whether it landed first-try. The audited row is itself a study row and its landed artifact is the wave175 audit already in this clone, so the audit is self-referential: the landed file both *is* the row's output and *carries* its READY line and content freeze. That makes its READY leg more measurable than the predecessor rows, and it exposes one concrete gap: the artifact claims its sha lives in the commit message, which the lander rewrote to a subject-only line.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Audited row filed, row-id digits `261212114934` parsed as YYMMDDHHMMSS (house encoding, validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-148`) | `t_2612121149348a7b31` | 2026-12-12T11:49:34Z | D/G | filing instant; left bracket for claim/READY legs |
| E2 | Landed commit `8c062606f8f629f5e0f9dd1657ee26c496a32832`, subject `SL-GOAL study git46-wave175-landing-1212 [fill23] (burst agent git46, row t_2612121149348a7b31)`, single parent `1f52054046b2006931eaa7aee98115c40bdf7810`, author = committer (lander identity), 1 file +140: `studies/git46-wave175-landing-1212.md` | audited row | 2026-12-12T14:40:03Z (git `2026-12-12T09:40:03-05:00`) | G (`git show -s --stat` this run) | commit instant; squash shape with the row id in the subject; a study-only diff lands on the same gate as a plane row |
| E3 | Content check: `8c06260` is an ancestor of HEAD `a578f34` (`git merge-base --is-ancestor`, yes, this run) and the landed file at HEAD is byte-identical to the landed version (`git diff 8c06260 HEAD -- studies/git46-wave175-landing-1212.md` empty, this run) | main chain | measured 2026-12-12 | G (this run) | landed bytes survive on main for this row; a later Feed commit did not remove it (contrast the wave175 window's git8 row, which carried the opposite shape) |
| E4 | Done/LANDED for the audited row | `t_2612121149348a7b31` | 2026-12-12T14:42:13Z | B (this brief, git46 allocation line) | commit -> done leg = 130 s (D, E2/E4); 2nd of 5 applied in the wave, 2nd of 4 allocated flips |
| E5 | Apply cadence: 5 squashes 14:39:58Z-14:40:18Z (20 s span), 4/4 parent links checked this run, one linear chain, gaps 5/5/6/4 s; this row is 2nd of 5 — predecessor `1f52054` (git30) 14:39:58Z, gap 5 s; successor `6179e25` (git10) 14:40:08Z, gap 5 s | main chain | 2026-12-12T14:39:58Z-14:40:18Z | G (`git log` window + parent check, this run) | 20 s apply span; apply order is the sequencing clock |
| E6 | Cohort composition: the 5 window commits are git30 `1f52054` (wave174 fill16), git46 `8c06260` (wave175 fill23, **this row**), git10 `6179e25` (wave175 fill23), git13 `b92c994` (wave174 fill16), git19 `19b9c24` (wave175 fill23) — 4 allocated zeroed seats (git10/git19/git30/git46) plus git13, which the allocation does not name and whose done stamp the brief does not state | 5 git rows | measured 2026-12-12 | G (this run) | the wave is a mixed fill16/fill23 batch; seat zeroing is a wave-level event, not four independent events; git13's flip is visible in git but its board done minute is not in this brief |
| E7 | Claim/SEEN/READY/FIX note instants for the audited row are absent from this checkout: no `.superleader/`, hub or board directory exists (`find` empty), the tree grep for the row id outside its own landed study hits only the landed commit's subject, and `notes_of` keeps `by` + `note` and drops the event `at` (`burst/supervisor.py:102-106`, this run) | `burst/supervisor.py:102-106` | code read 2026-12-12 | G/C | claim/READY/mirror legs cannot be point values here; bracket only (below) |
| E8 | READY at/by/sha on the audited row: the landed artifact's READY line (`studies/git46-wave175-landing-1212.md:138-140`) names branch `burst/t_2612121149348a7b31` and says branch/sha + full CHECK output live "in this row's commit message"; the landed commit body is subject-only (`git show -s --format=%B 8c06260` = one line, this run) and no branch ref named for the row survives (`git for-each-ref` grep empty). READY content freeze in the same artifact: `2026-12-12T13:49:07Z` (line 8). READY `by` is git46 by the commit subject | `t_2612121149348a7b31` | freeze 2026-12-12T13:49:07Z; commit 14:40:03Z | G/B | READY instant bracket = [artifact freeze 13:49:07Z, commit 14:40:03Z]; READY sha = NIC (the lander's squash discarded the builder's message); READY by = git46 (subject), hub `at`/`by` fields not stored |
| E9 | First-try search: exactly one subject carries the row id — `git log --all --format='%s'` filtered for `t_2612121149348a7b31` = 1, the landed commit (E2); no second landing, no FIX-shaped or rebase commit for this row in the clone; no row-named branch ref survives | all refs | measured 2026-12-12 | G (this run) | first-try at the git-visible level; a board-only FIX that left no commit would be invisible here and is not claimed absent |
| E10 | Baseline from the audited row's own study (same seat, prior wave): commit->done 191 s, same-wave band 171-234 s (median 194 s, n=23, cross-seat), READY->LANDED bracket 191-4117 s, filed->commit 3926 s (`studies/git46-wave175-landing-1212.md:51-54, E10`) | audited study | 2026-12-12 | G (in-clone study) | comparison band: this wave's 130 s sits below the prior wave's 171-234 s band, and the prior wave's bracket method is reused here |
| E11 | Cross-wave hub-lag baselines: git->hub lag 107-141 s (median 116 s, n=4) (`studies/ready-verdict-latency-1212.md:90-91,138`); wave 0126 exact lags 151/153/154/154 s (4/8) (`studies/wave-landing-0126-audit-1212.md:102-107`) | prior waves | 2026-12-12 | G (in-clone studies) | this wave's apply->done 122-132 s (E4/E5) is at the fast end of the prior-wave range, but n=4 and a different wave |
| E12 | Seat git46 census at this row's freeze (`git log --all --grep='burst agent git46'`, this run): 21 commits on this seat reachable, 16 `SL-GOAL study` rows since 2026-12-10, each row id appears in exactly one subject (no duplicate row ids) | seat git46 | measured 2026-12-12 | G (this run) | the seat is a stable study seat: single-file study commits, one subject per row |
| E13 | Zero-seat census legs: LANDED 14:42:13Z -> this row filed 14:51:03Z = 530 s; probe order not stated in this brief (unlike fill23) | git46 seat / this row `t_261212145103d4f533` | 2026-12-12 | B + D | the census gates the seat's next assignment: this row was filed 8m50s after the audited row's done stamp |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T11:49:34Z -> unknown, inside [filed, commit] | bracket 0-10229 s | D (E1/E2/E7) |
| claim -> READY | unknown -> inside [freeze 13:49:07Z, commit 14:40:03Z] | inside [0, 3056] s after freeze | D (E8) |
| READY -> commit (apply) | 2026-12-12T13:49:07Z-14:40:03Z -> 2026-12-12T14:40:03Z | **0-3056 s** (0 s iff READY at apply time) | D (E8/E2) |
| **READY -> LANDED** | 2026-12-12T13:49:07Z-14:40:03Z -> 2026-12-12T14:42:13Z | **bracket 130-3186 s** (130 s iff READY at apply time; 3186 s iff READY at the artifact freeze) | D (E8/E2/E4) |
| filed -> commit | 2026-12-12T11:49:34Z -> 2026-12-12T14:40:03Z | **10229 s = 170m29s** | D (E1/E2) |
| commit -> done | 2026-12-12T14:40:03Z -> 2026-12-12T14:42:13Z | **130 s = 2m10s** | D (E2/E4) |
| filed -> done (total) | 2026-12-12T11:49:34Z -> 2026-12-12T14:42:13Z | **10359 s = 172m39s** | D (E1/E4) |
| artifact freeze -> commit | 2026-12-12T13:49:07Z -> 2026-12-12T14:40:03Z | 3056 s = 50m56s | D (E8/E2) |
| LANDED -> this row filed | 2026-12-12T14:42:13Z -> 2026-12-12T14:51:03Z | 530 s = 8m50s | D (E4/E13) |

Per-seat apply->done in this wave (D, E4/E5; git13 has no brief done stamp): git30 132 s, **git46 130 s**, git10 127 s, git19 122 s — a 122-132 s band, monotone with apply order.

Note chain as far as this checkout proves it: filed 2026-12-12T11:49:34Z (E1, decoded) -> [claim / SEEN / mirror instants not in checkout, E7; all inside the 10229 s filed->commit bracket] -> artifact content frozen 2026-12-12T13:49:07Z with a READY line (E8) -> lander squash applied 2026-12-12T14:40:03Z as `8c06260` (E2/E5) -> done/LANDED 2026-12-12T14:42:13Z (E4). Commit -> done is 130 s = 1.25% of the filed->done total (D, 2026-12-12): the pre-commit leg dominates even more than on the prior wave (there 4.64%).

## Findings

**F1 - 98.75% of this row's life is pre-commit; the flip leg is short and at the fast end of the prior range.** Filed -> commit 10229 s of the 10359 s total (D); commit -> done 130 s = 1.25%. The 130 s sits below the prior wave's measured n=23 band 171-234 s (E10) and inside the fast end of the cross-wave hub lags (E11, 107-154 s). The long leg is queue/drain wait, not seat pace: the artifact's content was frozen at 13:49:07Z, 3056 s before the apply (E8). This row waited ~51 min after its content was written before the lander applied it.

**F2 - Apply order == done order, no inversion, no interloper.** All 5 window commits form one linear parent chain (E5, 4/4 links checked), gaps 5/5/6/4 s, 20 s apply span; the 4 stated done stamps map onto apply positions 1/2/3/5 in order with apply->done 132/130/127/122 s (E4/E5). git13 is the 5th commit and has no brief done stamp, so its position is apply-only (E6). The batch flipper works in apply order, as measured on predecessor waves.

**F3 - READY->LANDED is a bracket, but this row pins its upper end with its own artifact.** Claim/SEEN/READY instants are hub-only (E7); `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-12) and no `enqueued_at`/READY stamp exists in `supervisor/`, `tools/` or `burst/` (grep, this run). The measurable 130 s is commit apply -> board flip, a different stage pair, and must not be relabelled READY wait: quoting it as READY wait would understate the READY instant by up to 3186 s. The bracket's upper end (3186 s) is pinned by the artifact's own content freeze (E8), which is stronger than the predecessor row's brief-only bracket (E10, 191-4117 s).

**F4 - The READY "sha in the commit message" claim is false at the landed commit: the squash is subject-only.** The artifact's READY line (`studies/git46-wave175-landing-1212.md:138-140`) says branch/sha and the full CHECK output live "in this row's commit message". The landed commit body is exactly one subject line (`git show -s --format=%B 8c06260`, this run) and no row-named branch ref survives (`git for-each-ref` empty, this run): the lander re-authored the builder's tip and discarded its message. The READY sha is therefore NIC, not recoverable from the clone, and the "in the commit message" pointer is stale by construction. Any future READY that points at a commit message must be read after the squash, not assumed to survive it.

**F5 - First-try at the evidence-available level; no FIX round priced.** Exactly one commit ever named the row across all refs (E9); no FIX-shaped or rebase commit; the seat's 16 study rows each carry one subject (E12). "First-try" is scoped to git-visible history: a board-only FIX that left no commit would be invisible here and is not claimed absent. The row's long filed->commit leg (F1) is a wait, not evidence of a send-back.

**F6 - This row's landed bytes survived on main; content equality is per-row, not a wave shape.** E3 measured the landed file byte-identical at HEAD. The predecessor wave carried both shapes (its git8 row's files were later removed), so "landed content stays on main" must be checked with `git merge-base --is-ancestor <sha> HEAD` + `git diff <sha> HEAD -- <files>` per row, never asserted at wave level.

**F7 - The wave landed a mixed fill16/fill23 batch, not just the four zeroed seats.** 5 commits = 4 allocated seats + git13 (E6); the commit titles still say "wave174"/"wave175" because the studies were allocated in earlier cycles and only landed at 14:40Z. Auditing by title would misdate the wave by ~16 cycles; audit by the apply window and the brief's done stamps.

**F8 - The seat refilled on the census clock, ~8m50s after LANDED.** LANDED 14:42:13Z -> this row filed 14:51:03Z = 530 s (E13). This is longer than the predecessor wave's probe->filed leg (176 s, E10) but the probe minute is not stated in this brief, so it is a single-seat observation, not a fleet rate.

## Distinction table (successive git46 rows, do not conflate)

| Row | Role | Filed (decode) | Commit (git) | Done |
|---|---|---|---|---|
| `t_2612121149348a7b31` | fill23 study `git46-wave175-landing-1212`; **audited here** | 2026-12-12T11:49:34Z | `8c062606f8f6` 2026-12-12T14:40:03Z | 2026-12-12T14:42:13Z (B) |
| `t_261212145103d4f533` | this fill4 study `git46-wave192-landing-1212` | 2026-12-12T14:51:03Z | - (this file) | - |

(The audited row's study title says "wave175" and the this-row title says "wave192": the wave number in a study title is the allocation cycle, not the landing window. The landing window is 14:39:58Z-14:40:18Z apply / 14:42:10Z-14:42:20Z done.)

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked method; thresholds 60 days tool / 2 years method (`tools/study_freshness_check.py` docstring and `TOOL_LIMIT_DAYS = 60`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git46) | 2026-12-12 | `8c062606f8f629f5e0f9dd1657ee26c496a32832`, `git show -s --format=%B --stat 8c06260` (this run) | tool (60d) | E2/E3/E4/E8/E9: subject, 1 file / +140, body is subject-only, commit time, parent |
| 2 | fill4 brief allocation + cohort counts (this row's brief) | 2026-12-12 | row `t_261212145103d4f533` brief: `t_2612121149348a7b31` done 14:42:13Z; flips 14:42:10Z-14:42:20Z; git10 14:42:15Z; git30 14:42:10Z; git19 14:42:20Z; 3 READY rows; 23+11 BURST; 7 HELP7 todo; git15 requeued 14:46:23Z; scoped landed >= 853 | tool (60d) | E4/E6/E13: every B-labelled stamp |
| 3 | The audited row's own landed artifact | 2026-12-12 | `studies/git46-wave175-landing-1212.md` in this clone: line 8 freeze 13:49:07Z; lines 138-140 READY branch/sha claim; E10 191 s / band 171-234 s / bracket 191-4117 s (lines 51-54) | tool (60d) | E8/E10: READY bracket upper end, prior-wave baseline |
| 4 | Wave boundary + parent commits (wave192) | 2026-12-12 | `1f52054046b2` (git30, first apply 14:39:58Z) through `19b9c241b7f4` (git19, last apply 14:40:18Z); `git log 5dba3bed..19b9c24` = 5 commits, one linear chain, gaps 5/5/6/4 s (this run) | tool (60d) | E5/E6: wave size, order, spans, apply cadence, cohort composition |
| 5 | READY-verdict latency study | 2026-12-12 | `studies/ready-verdict-latency-1212.md`: git->hub 107-141 s median 116 s n=4 (`:90-91,138`); censored C in [956,1495] s n≈43; two-clock discipline (`:10-12`) | tool (60d) | E11: cross-wave hub-lag baseline; two-clock rule |
| 6 | Ready-to-landed wait study | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`: READY->LANDED 912 s / 397 s n=2 (`:134-135`); never convert one clock into another without naming the lag (`:26-28,37-40`) | method (2y) | bracket method and no-relabel rule |
| 7 | Wave 0126 audit study | 2026-12-12 | `studies/wave-landing-0126-audit-1212.md`: exact git->hub lags 151/153/154/154 s 4/8 (`:102-107`); tier-B "none found" never upgraded to PASS; first-try bound [0/8,8/8] (`:123-133`) | tool (60d) | tier rule + first-try scoping + exact-lag baseline |
| 8 | Code reads | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`); filing-decode method `tests/test_fill23_claim_to_land_1210.py:147-148` (validated 2026-12-10, cited from the predecessor study) | tool (60d) | E1/E7: why the READY instant is unrecoverable in-clone |
| 9 | Study freshness checker | 2026-12-10 | `tools/study_freshness_check.py` (`TOOL_LIMIT_DAYS = 60`, docstring) | tool (60d) | age classes this file passes |

Foundational (not counted): the linear-chain/apply-order reading is measured set equality of `git log` listings, not an empirical claim; the row-id digit decode is the house encoding validated 2026-12-10, not a dated tool claim. Probe visibility proves a row was done by probe time, not when it flipped — the 14:42:13Z stamp (E4) is the dated instance for this seat.

## Ranked fleet lessons (first = do first)

Criteria (1-5, 5 best, weighted): recoverability of the READY/sha chain 0.30 · no added landing latency 0.20 · false-block / false-claim safety 0.20 · cost 0.15 · coverage of the measured gaps (E7/E8, F1/F4) 0.15.

| Rank | Lesson | Rec. | Lat. | Safe | Cost | Cov. | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Quote the READY instant + LANDED sha in the brief allocation, as this brief already does for the done time** — no READY second or landed sha was quoted for any of the 4 seats, so this seat's READY sha was unrecoverable (E8/F4) and its sha had to be grep-recovered (E2); one field per seat turns READY->LANDED from a 130-3186 s bracket into a point value | 5 | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **B. Stamp READY/FIX `at` on the row at each transition (hub side)** — still unimplemented (E7/F3); a reader-side tolerance already exists (`notes_of` builds `by`+`note` and would keep `at` if present), so the change is writer-side; this is the only structural fix that closes the bracket on every seat without relying on each artifact's own freeze | 5 | 4 | 5 | 3 | 5 | **4.50** |
| 3 | **D. Make landed-content equality a per-row check before reporting a row landed or missing** — runnable today as `git merge-base --is-ancestor <sha> HEAD` + `git diff <sha> HEAD -- <files>`; the predecessor wave carried both shapes (F6), so a wave-level "landed files stay on main" claim is false at least once in this lineage | 4 | 5 | 5 | 5 | 3 | **4.40** |
| 4 | **C. Track filed->commit (pre-commit wait) separately from commit->done** — this row's pre-commit leg is 10229 s = 98.75% of total (F1); a 130 s flip leg reads "fast" while the row waited ~51 min after its content freeze; publish both legs and their shares so the fast lander never hides the long wait | 4 | 5 | 4 | 5 | 4 | **4.35** |
| 5 | **E. Retro by candidate inference and assumed done/probe windows after the fact** — the evidence class that has failed on prior waves (a presumed window with no git identity misdates a row by 41 min, predecessor study E11 lineage); it misdates a row by over half an hour when the probe window is assumed | 1 | 2 | 2 | 5 | 1 | **2.00** |

Winner: A — the one-field extension of a practice this brief already proves works for the done time. First executable step: the brief writer fills the READY second and the LANDED sha parenthetical from the hub note it already reads, at filing time, the same source as the done stamp. Measurable check: for the next fill wave, every allocated seat's row is named with id + `done_at` + READY instant + LANDED sha (n/n seats), and no audit needs subject-grep to recover a sha or an artifact-freeze nudge to bound READY (H08: baseline first, then compare). Second step (B) is the hub-side stamp, ranked after A only because it costs a board change; when it lands, READY->LANDED stops being a bracket on every seat.

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates order, ancestry, commit times and content equality, not the landed minutes. If the board record differs, B cells move and D latencies with them — G cells do not.
- E6's flip-order claim rests on the brief's done stamps for 4 seats; git13 has no brief done stamp and is positioned by apply order only (5th commit, likely between git10 and git19 in done order, but not asserted). A transcription slip in a B stamp would show as an out-of-band value — the done span is tight (10 s across 4 rows), which corroborates but does not prove each stamp.
- E9/F5's first-try is scoped to git-visible commits in this clone; board-only notes (SEEN/BURST/mirror/FIX) for this row are not in the repo and are named as a gap (E7), not reconstructed. Whether this row ever hit brief-404/mirror lag cannot be read from the clone and is not asserted.
- E8/F4's READY bracket assumes the artifact's content was not edited after its 13:49:07Z freeze and before the 14:40:03Z commit; the file at HEAD is byte-identical to the landed version (E3), but the builder's pre-squash tip is not available, so an edit between freeze and commit would widen the bracket without changing its upper end (the commit).
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this clone (measured 2026-12-12); the runnable dating check used here is `tools/study_freshness_check.py`, and the STUDY note lives in this file, the row's only file, as the landed wave175/0126 study rows do.

## FILES

studies/git46-wave192-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave192-landing-1212.md` (must be >= 5; exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/git46-wave192-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show -s --stat 8c062606f8f629f5e0f9dd1657ee26c496a32832`; ancestry `git merge-base --is-ancestor 8c06260 HEAD` (yes); landed-content `git diff 8c06260 HEAD -- studies/git46-wave175-landing-1212.md` (empty)
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_261212145103d4f533 — branch/sha and the full CHECK output in this row's commit message and in the closing RESULT line (`git log -1` on the branch; not re-quoted inside the file, so the cite stays true after any amend). `git status` on the branch shows only this new `studies/git46-wave192-landing-1212.md` plus the pre-existing harness-owned `opencode.json` modification, which is not this row's change and is not staged.
