# git23 wave279b landing 1213: audited row `t_2612130717458726c3` filed 2026-12-13T07:17:45Z -> payload freeze 08:40:36Z -> landed squash `e9aaf29` 09:11:43Z -> LANDED 09:15:40Z — READY->LANDED is a bracket [237, 2104] s (READY unquoted this wave), squash->done 237 s (3.3% of 7075 s), filed->done 7075 s, pass position 12/24 over an 86 s sweep; no FIX round in evidence; builder sha `a7827da` fatal for the fifth consecutive git23 wave; seat-zero refile 139 s

Study date: 2026-12-13
Seat: git23 · Audited row: `t_2612130717458726c3` (SL-GOAL study git23-wave269-landing-1213 [fill19b], cycle269 replacements; its payload is `studies/git23-wave269-landing-1213.md`) · This (fill19d, cycle279b replacements) row: `t_26121309192125bbbf`
Slug: `git23-wave279b-landing-1213` · File: `studies/git23-wave279b-landing-1213.md`
Vehicle landed by the audited row: `studies/git23-wave269-landing-1213.md` (squash `e9aaf298509b1f7ba7d8d056322df6d270e5aacb`, 1 file +282 -0, blob `cb8463b3b2befe82e2083da293d29b671a337be4`)

FILES: studies/git23-wave279b-landing-1213.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this clone (measured: `ls tools/` lists `study_freshness_check.py` only), so this note lives in this file per the seat's wave259/wave263/wave266b/wave269 (and earlier) precedent.

- **ASKS:** One new file `studies/git23-wave279b-landing-1213.md` for seat git23: audit its own just-landed row `t_2612130717458726c3` (brief-stated done 2026-12-13T09:15:40Z, one of the twenty-four seats swept at 09:14-09:16Z and probed OPEN=0 at 09:16:27Z + 09:16:45Z + 09:17:02Z, open total 26-27) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row. This cycle's allocation relays only a done second for git23, so READY->LANDED is a bracket here, not a point — that absence is itself a measured finding and is never papered over.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding cut (`studies/git23-wave269-landing-1213.md`, this row's payload, landed as `e9aaf29`, read in full this run), the bracket-case precedent `studies/git23-wave269-landing-1213.md` (no READY second, no surviving branch, 2026-12-13), the land gate a lander mirrors (`superleader/land_gate.py:74-91,110-159`, last commit 2026-12-09), the push path that posts SEEN then READY with a sha12 (`burst/supervisor.py:537-538`, last commit 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool, no code test (FILES allows this one markdown file only; the brief CHECK grep is the red/green gate and was run red first: exit 2, file absent). What is new this cut: (a) READY->LANDED is a bracket [237, 2104] s, not a point, because this allocation relays no SEEN/READY second for git23 — and neither does any of the other twenty-three allocation lines in this brief, so the whole wave is bracket-only; (b) the landed commit `e9aaf29` (09:11:43Z) is an ancestor of HEAD with blob equality, one commit names the row, no burst branch survives; (c) the sweep is 24 first-parent commits across 09:14:46Z-09:16:12Z with git23 at position 12; (d) the seat-zero refile is 139 s, and the builder sha `a7827da` is fatal in this clone for the fifth consecutive git23 wave.
- **DATA:** Brief clocks (B): subject done 2026-12-13T09:15:40Z, leader zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27; scoped landed not relayed beyond "24+ at 09:14-09:16Z"; other open rows as cited. Measured this run (M), local freeze 2026-12-13T09:32:41Z (`date -u`), HEAD `54a964446865cf0a7ba4823a8cdfa460013de2ac` (committer 2026-12-13T04:31:32-05:00 = 09:31:32Z). Git (tier M): landing commit `e9aaf29` (author == committer, 2026-12-13T04:11:43-05:00 = 09:11:43Z; parent `c40d09ed`; 1 file +282 -0, `studies/git23-wave269-landing-1213.md`; blob `cb8463b3` equals HEAD's blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id; no `burst/t_2612130717458726c3` ref survives; builder sha `a7827da317d638264324429355ff76cc990e3939` fatal (`git cat-file` -> "could not get object info")). Row-id decodes (D): subject filed 2026-12-13T07:17:45Z (`t_261213071745...`); this study row filed 2026-12-13T09:19:21Z (`t_261213091921...`). Payload (P) freeze quoted inside `studies/git23-wave269-landing-1213.md`: wall-clock freeze 2026-12-13T08:40:36Z at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`. No board artefact read this run (no `*.db`/`*.sqlite*` under the worktree), so claim/SEEN/READY instants beyond the relayed done second are NIC, never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) replay the landed commit and sweep neighbours (resolve, parent chain, diff, blob equality, single-commit negative for FIX, branch-survival negative, builder-sha fatal check); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price sweep position (24 commits, 09:14:46Z-09:16:12Z) and the cycle279b zero->refill cadence; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled bracket; ranked conclusion first = do first; only this file added; full suite green.

## Stand-down (Done-when 0)

Measured this run at 2026-12-13T09:32:41Z: `studies/git23-wave279b-landing-1213.md` does not exist and `git log --all --oneline -- studies/git23-wave279b-landing-1213.md` returns 0 lines, so no same-file landing stands this row down. The brief CHECK was run red before the write (`grep -cE` exit 2, file absent). The row proceeds.

## Freeze times

- Local: 2026-12-13T09:32:41Z (`date -u`, this run) at HEAD `54a964446865cf0a7ba4823a8cdfa460013de2ac` (committer 2026-12-13T04:31:32-05:00 = 09:31:32Z).
- Audited row filed: 2026-12-13T07:17:45Z (D, row-id decode `t_2612130717458726c3`).
- Payload content freeze: 2026-12-13T08:40:36Z (P, quoted inside `studies/git23-wave269-landing-1213.md` Freeze times line "Wall-clock freeze", verified at the landed blob this run).
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only).
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only).
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`); the payload's own suite tail is `5093 passed, 4 skipped, 312 xfailed in 102.79s` (P, `studies/git23-wave269-landing-1213.md` CHECK section), carried forward, not re-measured this cut.
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no `burst/t_2612130717458726c3` ref survives in this clone, so there is no branch-tip candidate for the READY sha.
- Renewal commit on branch: none — no burst branch survives for this row; no commit other than `e9aaf29` names the subject row id in `--all`.
- Landed commit `e9aaf29`: 2026-12-13T09:11:43Z (M, committer 2026-12-13T04:11:43-05:00, parent `c40d09ed`).
- Subject hub LANDED note / `done_at`: 2026-12-13T09:15:40Z (B, this row's fill19d brief allocation line).
- Sweep pass: 24 commits, 2026-12-13T09:14:46Z-09:16:12Z (B from the allocation lines); this row 12th at 09:15:40Z.
- Leader zero-open probes: 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27 (B).
- This study row filed: 2026-12-13T09:19:21Z (D, row-id decode `t_261213091921`).

## Provenance key

**M** = measured in git/code this run · **B** = brief-relayed hub clock, no live board read claimed (no board artefact in this clone, measured) · **D** = derived by subtraction/decode from quoted clocks · **P** = quoted by a landed payload itself · **C** = computed from named inputs · **NIC** = not in clone, named and never filled.

## Question

Seat git23's subject row `t_2612130717458726c3` — the SL-GOAL row that landed the landing study `studies/git23-wave269-landing-1213.md` (fill19b) — was flipped done on the hub at 2026-12-13T09:15:40Z, zeroing the seat (leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [237, 2104] s, not a point, because this allocation (and every other allocation line in this brief) quotes no SEEN/READY second for git23 — only the filing instant (07:17:45Z, D) and the hub flip (09:15:40Z, B) bound it, with the landed commit (09:11:43Z, M) splitting the upper half into commit->flip 237 s and the lower half into filed->commit 6838 s. The landed commit (`e9aaf29`) carries the bytes and is blob-equal to HEAD; no burst branch or renewal commit survives, so there is no candidate for the READY sha at all. First-try is a bounded negative at row level on main (one landed commit names the row); no FIX note is quoted in the chain. 7075 s of row life is pre-done and its interior legs (claim, mirror, SEEN, READY) are NIC, so no split is invented from neighbours. The lander took this row 12th in a twenty-four-commit pass spanning 86 s, with a 237 s flip leg that is 3.3% of row age. The whole wave is bracket-only: an adoption regression relative to cycle269's own relay (which quoted READY bounds) and cycle266 (1/17 READY seconds relayed). The builder sha `a7827da` is fatal in this clone for the fifth consecutive git23 wave.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = derived by stdlib subtraction or row-id decode; **P** = quoted by a landed payload itself; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:45Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-148`) | Filing instant; the filed->done leg below | When git23 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`); the payload's own recorded suite tail `5093 passed, 4 skipped, 312 xfailed in 102.79s` is carried from `studies/git23-wave269-landing-1213.md` CHECK section, not re-measured this cut |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_2612130717458726c3` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `e9aaf29` (09:11:43Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Payload freeze | 2026-12-13T08:40:36Z (`studies/git23-wave269-landing-1213.md` wall-clock freeze line) | P | Content was final by then; READY cannot precede it | That the push happened then (bounded only by E7/E5) |
| E7 | Builder chain | payload READY line names `a7827da317d638264324429355ff76cc990e3939` as "the commit that first added this file alone" (`studies/git23-wave269-landing-1213.md` READY note); that sha is fatal here (`git cat-file` -> "could not get object info", measured this run); this brief relays no hub READY sha for this row; exactly 1 commit in `--all` names this row id (the squash) | P (sha text) + B-negative + M-negative | The builder commit is NOT resolvable in this clone (fifth consecutive git23 wave); the first-add is bounded freeze 08:40:36Z <= push <= squash 09:11:43Z | The builder tip sha, the restate sha, or either commit second (NIC) |
| E8 | READY line inside the payload | names `a7827da317d6` (first-add) as the row's sha (`studies/git23-wave269-landing-1213.md` READY note) where this wave no hub sha is relayed to compare | P + B-negative + M-negative | By code form (`burst/supervisor.py:538`) the hub sha is the pushed tip, the payload sha the first-add; this wave only the payload text exists here | The hub READY note's sha12 (NIC), or the tip==squash relation (tip NIC) |
| E9 | FIX rounds | none relayed for git23 or any of the 24 allocation lines; exactly 1 commit in `--all` names this row id (the squash, E7), no FIX subject | B-negative + M | As relayed, the row landed on its first READY (first-try, bounded) | That a FIX with no brief trace never existed (hub notes are not in this clone), or the builder-side round count (branch commits NIC, E7) |
| E10 | Landed squash | `e9aaf298509b1f7ba7d8d056322df6d270e5aacb`, parent `c40d09ed93e7c74def51e67d61354f41b6919c26` (git22-wave269 squash, row `t_261213071743bdfc9f`, 2026-12-13T04:11:41-05:00 = 09:11:41Z), author == committer, both 2026-12-13T04:11:43-05:00 = 2026-12-13T09:11:43Z, 1 file +282 -0 (`studies/git23-wave269-landing-1213.md`); chain child `e4e55590190faef351a7ac9c5f430948b02913bb` (git21-wave269) squashed 2026-12-13T09:11:47Z | M | The payload, its single file and its landing instant, 2 s after its parent squash and 4 s before its chain child | The pre-squash builder bytes (tip NIC, E7); E11 covers only squash == HEAD |
| E11 | Squash equivalence | blob `cb8463b3` at `e9aaf29` == blob at HEAD for the payload; ancestor exit 0 | M | The landed payload is unchanged at this clone's HEAD | Builder-tip == squash equality (tip absent here) |
| E12 | LANDED note / done_at | sha `e9aaf29`, done 2026-12-13T09:15:40Z, 237 s after the squash commit | B (+M for sha) | The row left the seat at this instant; squash->done = 237 s point-valued | Any hub note second beyond the relayed `done_at` |
| E13 | Leg latencies | filed->freeze 4971 s; freeze->squash 1867 s; filed->squash 6838 s; squash->done 237 s; filed->done 7075 s (1h57m55s); READY->done bounded 237-2104 s; READY->squash bounded 0-1867 s | B + D + M + P | Every leg point-valued or bounded with tiers named; squash->done = 3.3% of the life; freeze->squash = 26.4% of the life but is a mixed leg (READY posting + lander wait, E5) | The split of freeze->squash at READY (NIC, E5/E7) and of filed->freeze into claim/wait/work (NIC, E2) |
| E14 | Refill leg (this fill19d row) | done 09:15:40Z -> probe1 09:16:27Z (47 s, OPEN=0) -> probe2 09:16:45Z (18 s after probe1, OPEN=0) -> probe3 09:17:02Z (17 s after probe2, OPEN=0) -> this row filed 2026-12-13T09:19:21Z (D) = 139 s after probe3 (open total 26-27) | B + D | This wave was filed 139 s after the third OPEN=0 probe (prior git23 waves: 946 s / 173 s / 152 s / 195 s after the second probe); the first probe lands 47 s after this row's done, against ~3 min in prior waves | The trigger instant inside the probe->file interval |

## Wave position — wave279b allocated seats (24, by done_at)

Tier B done seconds from this brief's allocation lines; tier M squash stamp for git23 only; tier D filing. No seat relays a READY second this wave, so no READY->done cohort can be formed for the 24 from this brief. These twenty-four are the allocated zeroed seats, not a claimed complete wave census. All 24 relay a done second; 0 of 24 relay SEEN+READY.

| Pos | Seat | done (B) | Cluster |
|---|---|---|---|
| 1 | git30 | 09:14:46Z | sweep |
| 2 | git29 | 09:14:53Z | sweep |
| 3 | git42 | 09:14:59Z | sweep |
| 4 | git7 | 09:15:08Z | sweep |
| 5 | git26 | 09:15:18Z | sweep |
| 6 | git25 | 09:15:22Z | sweep |
| 7 | git6 | 09:15:24Z | sweep |
| 8 | git4 | 09:15:30Z | sweep |
| 9 | git9 | 09:15:33Z | sweep |
| 10 | git10 | 09:15:35Z | sweep |
| 11 | git22 | 09:15:38Z | sweep |
| 12 | git23 | 09:15:40Z | sweep (audited) |
| 13 | git21 | 09:15:42Z | sweep |
| 14 | git1 | 09:15:45Z | sweep |
| 15 | git37 | 09:15:50Z | sweep |
| 16 | git35 | 09:15:53Z | sweep |
| 17 | git39 | 09:15:55Z | sweep |
| 18 | git32 | 09:15:57Z | sweep |
| 19 | git36 | 09:16:00Z | sweep |
| 20 | git34 | 09:16:02Z | sweep |
| 21 | git31 | 09:16:04Z | sweep |
| 22 | git38 | 09:16:07Z | sweep |
| 23 | git2 | 09:16:09Z | sweep |
| 24 | git33 | 09:16:12Z | sweep |

Derived wave numbers (all recomputed this run): done span **86 s** (09:14:46Z-09:16:12Z). Git23's done sits **54 s** after the first done and is 12th of 24 by done_at, inside a single continuous sweep (no cluster gap > 10 s). The sole squash-timed seat, git23, carries squash 09:11:43Z -> done 09:15:40Z = 237 s. With 0 of 24 READY seconds relayed, no cohort claim (bimodal or otherwise) can be tested this wave, and git23's 237-2104 s bound cannot be placed against any neighbour's point. Git23's squash sits 2 s after its parent squash (git22, `c40d09ed`, 2026-12-13T09:11:41Z, tier M) and 4 s before its chain child (git21, `e4e55590`, 2026-12-13T09:11:47Z, tier M): squashes were committed in rapid sequence (~09:11:41Z-09:11:47Z around git23), then done flips posted in the single sweep above. No allocated brief line relays a FIX; git23 is first-try as relayed, joining all 23 siblings (tier B bounded negative: a FIX with no brief trace would not show).

## Findings

**F1 — First-try as relayed and the payload is FILES-clean, but the builder chain does not resolve for the fifth consecutive git23 wave.** No FIX relayed (E9, B-negative); the only commit in `--all` naming this row id is the squash (E7, M); the squash diff is the single study file (E10, M). Wave256 closed this gap by resolving both builder commits in-clone (`studies/git23-wave256-landing-1212.md`); waves 259b, 263, 266b, 269 and now 279b reopen it — waves 263/266b/269/279b relay no hub sha at all and the payload first-add `a7827da` (E7) is fatal here, so neither builder second nor the pushed tip can be priced. Grading must keep the tiers separate: "no FIX" is B, "one file at the squash" is M, "builder round count" is NIC.

**F2 — With READY unrelayed for all 24 seats, READY->done is a 1867 s-wide bound, not a latency, and the single sweep makes any rank a position label.** Wave263 point-valued every seat's READY->done and found a bimodal cohort split. This brief relays READY seconds for 0 of 24 seats, so git23's READY->done is bounded only by freeze and squash: 237-2104 s (E13), and its done_at (12th of 24) sits inside one continuous 86 s sweep. Any ranking of git23 against a neighbour would compare a bound to a position — the honest statement is the interval plus the point-valued legs around it (squash->done 237 s, filed->done 7075 s). The relay regression (22/22 READY seconds in wave263, 1/17 in wave266b, 0/19 in wave269, 0/24 here) is itself the finding: the audit chain's core clock keeps being dropped from the allocation lines, now across two consecutive waves at zero.

**F3 — The point-valued lander leg is small this wave: squash->done 237 s (3.3% of the life), against wave269's 149 s (6.9%) and wave266b's 239 s (12.8%).** READY->squash + squash->done = READY->done, but with READY bounded the split inside [237, 2104] s is unknown (E13); what is measured is that the done flip posted 237 s after the squash commit, and the squash chain itself is tight (parent 2 s before, child 4 s after, E10). The seat's work still ended at READY by construction (`burst/supervisor.py:538` posts READY at the branch head), so both READY->squash and squash->done are queue/sweep time, not landing work — but neither may be folded into the other: wave263 measured the post-squash leg at 36.5% of READY->done, this wave it is a 237 s point against a 1867 s-wide READY->squash bound, so its share of READY->done is itself only bounded (237/2104 = 11.3% to 237/237 = 100%), never a point share.

**F4 — The longest measured leg is the mixed filed->freeze interval (4971 s, 70.3% of the life), and it cannot be attributed to the lander alone.** Unlike prior waves where freeze->squash dominated, here filed->freeze (4971 s, 70.3%) dominates the filed->done life, with freeze->squash 1867 s (26.4%) second. READY sits somewhere inside freeze->squash un-timed (E5), so that leg blends builder commit/push/posting time with READY->squash lander wait. Quoting "lander wait 1867 s" would misattribute the builder's un-timed portion to the lander; quoting the mixed leg as mixed (E13) is the only priced statement available. The dominant leg has now flipped across waves (filed->READY in 263, freeze->squash mixed in 266b/269, filed->freeze here), so last wave's habit would misattribute this row.

**F5 — The refill cadence breaks this wave: the first probe lands 47 s after this row's done, against ~3 min in prior waves, and there are three probes, not two.** Done->probe1 47 s, probe1->probe2 18 s, probe2->probe3 17 s, probe3->this-row-filed 139 s (E14) — against 946 s / 173 s / 152 s / 195 s (prior git23 waves). The 47 s is not a smoothing artefact: it is the gap between git23's done (09:15:40Z) and the first leader probe (09:16:27Z), which is also 15 s after the last done of the sweep. The refill cadence metric is therefore not comparable across waves without stating which done (this row's, or the sweep's last) it is measured from. The three probes (09:16:27Z, 09:16:45Z, 09:17:02Z) all report OPEN=0 with an identical zero-set (open total 26-27), so the seat stayed zeroed across the whole probe window, and this row was filed 139 s after the third probe.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the rule remove a measured leg or a measured misattribution), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay READY at/by/sha on every allocation line, and until then quote READY->done as the freeze..squash bound (git23: 237-2104 s) beside the point legs (squash->done 237 s, filed->done 7075 s) — never a point, never a rank against a point-valued neighbour (none exists this wave): the relay has now dropped from 22/22 (wave263) to 1/17 (wave266b) to 0/19 (wave269) to 0/24 (this wave), and a bound compared to a point or a position is a category error, measured not inferred.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split every landed row at the squash second with the bound kept — squash->done point-valued (237 s here), READY->squash bounded (0-1867 s) — because the seat's work ends at READY (`burst/supervisor.py:538`) and the post-squash share of READY->done is itself only bounded (11.3%-100% here), so neither leg may be folded into the other or quoted with a point share.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file at the squash (M)" — and relay builder shas that resolve in the landing clone: fifth consecutive git23 wave with the builder sha fatal here (`a7827da`, E7), and this wave no hub sha relayed at all, so the builder leg stays un-auditable.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote every leg's share beside the headline, naming mixed legs as mixed (filed->freeze 4971 s = 70.3% of the 7075 s life; freeze->squash 1867 s = 26.4% blends un-timed READY posting with lander wait): attributing a mixed leg to one actor misprices both, and the dominant leg has flipped four waves running.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Relay the claim-side chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE instants) on every allocation line, as the wave263 brief did for 4 of 22 seats: for all 24 seats here those legs are NIC (E2), so mirror cost cannot be priced or defended.** | 4 | 4 | 3 | 5 | **16** |

**Winner: rule 1 (20/20, tied with rule 2 and winning the tie on this wave's new evidence) —
DO THIS FIRST: restore the READY at/by/sha relay on allocation lines (22/22 in wave263,
1/17 in wave266b, 0/19 in wave269, 0/24 here), and until a row's READY second is relayed, quote its
READY->done only as the freeze..squash bound (git23: 237-2104 s) next to the point legs —
because a bound ranked against a point or a position would fabricate a seat-speed signal
this wave's brief simply does not carry.** Rule 2 is co-equal in score and lands with it:
the 237 s squash->done point is the only lander leg this wave prices exactly, and its share
of READY->done is bounded, not point-valued (F3). Rule 3 keeps the first-try verdict honest
in both directions (B negative, M payload) and closes the builder-sha NIC gap F1 measures
for the fifth consecutive wave. Rule 4 keeps leg shares beside every headline and names the
mixed freeze->squash leg (F4). Rule 5 names the instrumentation gap F5 measures: the
claim/mirror legs are relayed for no seat this wave.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill19d brief (row `t_26121309192125bbbf`): git23 allocation line (done 09:15:40Z, no READY relayed), 23 sibling allocations with done seconds (sweep 09:14:46Z-09:16:12Z), probes 09:16:27Z/09:16:45Z/09:17:02Z OPEN=0 identical zero-set (open total 26-27), 24+ landed at 09:14-09:16Z, BURST fully recovered notes | 2026-12-13 | tool (60d) | E2, E3, E9, E12-E14; wave table; F1-F5 |
| S2 | git replay this session at HEAD `54a96444`: squash `e9aaf29` (parent `c40d09ed`, author == committer 2026-12-13T04:11:43-05:00, 1 file +282 -0), chain child `e4e55590`, blob `cb8463b3` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the row id, builder sha `a7827da` fatal | 2026-12-13 | tool (60d) | E7, E10, E11; F1, F3 |
| S3 | tool: landed payload — `studies/git23-wave269-landing-1213.md` at squash `e9aaf29` and at HEAD (282 lines, blob `cb8463b3`), freeze line (wall-clock 08:40:36Z), filing `:1` (07:17:45Z decode), READY note naming `a7827da` | 2026-12-13 | tool (60d) | E1, E5-E8, E12, E14; F4, F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12); `notes_of` drops `at` at `:102-106` | 2026-12-12 | tool (60d) | E4, E5, E8; F3 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: seat precedent — `studies/git23-wave269-landing-1213.md` (landed 2026-12-13 at squash `e9aaf29`; study date 2026-12-13): 6.9% lander share, READY bound 149-1446 s, 946 s probe->file refill, unresolved builder chain, tiered evidence form reused here | 2026-12-13 | method (2y) | F1-F5; form |
| S8 | method: READY->LANDED latency leg definitions — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | E13 leg form; F2, F3 |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share, bound, rank and position above | 2026-12-13 | proven math | E13, E14; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave279b-landing-1213.md` -> **31** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave279b-landing-1213.md` -> exit 0, `dated=17` no STALE line (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, in 86.74 s; ran this session. This study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121309192125bbbf`; sha `6aee95a41951d77b7a380ddb2618b48cc939a259` — the commit that first added this file alone (one file). The brief CHECK, freshness and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **31** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave279b-landing-1213.md (new; the only file this row adds). The `opencode.json` modification is a pre-existing harness seat edit present before this row's first edit, left uncommitted (never staged by this row).
