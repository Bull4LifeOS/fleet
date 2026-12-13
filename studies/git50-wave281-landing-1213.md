# git50 wave281 landing 1213: subject row `t_2612130914493dbb35` landed at 2026-12-13T09:40:40Z (commit `abbf03c`), done in the 09:43-09:44Z sweep — READY->LANDED bracket [140, 1751] s, first-try as relayed, payload 330 lines

Study date: 2026-12-13
Seat: git50 · Audited row (subject): `t_2612130914493dbb35` (SL-GOAL study git50-wave279-landing-1213 [fill19c]; filed 2026-12-13T09:14:49Z by row-id decode) · This (fill19e, cycle281 replacement) row: `t_261213095444eef641` (filed 2026-12-13T09:54:44Z by row-id decode)
Slug: `git50-wave281-landing-1213` · File: `studies/git50-wave281-landing-1213.md`
Vehicle landed by the subject row: `studies/git50-wave279-landing-1213.md` (squash `abbf03cfceeefe421843b566b49b9c22000e15a2`, 1 file +330 -0, blob `de51ab924fdb92f0ae2c86d1e573dd7dbde1f02f`)

FILES: studies/git50-wave281-landing-1213.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this clone (measured: `ls tools/test_study_door.py` -> exit 2), so this note lives in this file per the seat's wave259/wave263/wave266b/wave269/wave279 precedent.

- **ASKS:** One new file `studies/git50-wave281-landing-1213.md` for seat git50: audit its own just-landed row `t_2612130914493dbb35` (landed commit 2026-12-13T09:40:40Z, done in the 09:43-09:44Z sweep, zeroing the seat; leader probe 09:48Z OPEN=0, open total 26) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >= 5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding cut (`studies/git50-wave279-landing-1213.md`, this row's payload, landed as `abbf03c`, read in full this run), the bracket-case precedent `studies/git50-wave279-landing-1213.md` (no READY second, no surviving branch, 2026-12-13), the land gate a lander mirrors (`superleader/land_gate.py`, last commit 2026-12-09), the push path that posts SEEN then READY with a sha12 (`burst/supervisor.py:537-538`, last commit 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool, no code test (FILES allows this one markdown file only; the brief CHECK grep is the red/green gate and was run red first: exit 2, file absent). What is new this cut: (a) READY->LANDED is a bracket [140, 1751] s because this allocation relays no SEEN/READY second or sha for git50 — the whole wave is bracket-only and the done instant is itself only bounded to the 09:43-09:44Z sweep; (b) the landed commit `abbf03c` (09:40:40Z) is an ancestor of HEAD with blob equality, one commit names the row, no burst branch survives; (c) the sweep is sixteen seats across 09:43-09:44Z with no per-seat done second relayed, so git50's position inside it is NIC; (d) the builder sha is not relayed this wave and no burst branch survives, so the builder leg stays un-auditable.
- **DATA:** Brief clocks (B): subject done in the 09:43-09:44Z sweep, leader zero-open probe 09:48Z, OPEN=0, open total 26; other open rows as cited. Measured this run (M), local freeze 2026-12-13T10:27:12Z (`date -u`), HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 2026-12-13T04:55:43-05:00 = 09:55:43Z). Git (tier M): landing commit `abbf03c` (author == committer, 2026-12-13T04:40:40-05:00 = 09:40:40Z; parent `1f8a07ba`; 1 file +330 -0, `studies/git50-wave279-landing-1213.md`; blob `de51ab92` equals HEAD's blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id; no `burst/t_2612130914493dbb35` ref survives). Row-id decodes (D): subject filed 2026-12-13T09:14:49Z (`t_261213091449...`); this study row filed 2026-12-13T09:54:44Z (`t_261213095444...`). Payload (P) freeze quoted inside `studies/git50-wave279-landing-1213.md`: wall-clock freeze 2026-12-13T09:28:22Z at HEAD `097b4e7afc7ab51c49657ad9ad08011c1405d52b`. No board artefact read this run (no `*.db`/`*.sqlite*` under the worktree), so claim/SEEN/READY instants beyond the relayed done bracket are NIC, never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) replay the landed commit and sweep neighbours (resolve, parent chain, diff, blob equality, single-commit negative for FIX, branch-survival negative); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price the sweep bracket and the cycle281 zero->refill cadence; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled bracket; ranked conclusion first = do first; only this file added; full suite green.

## Stand-down (Done-when 0)

Measured this run at 2026-12-13T10:27:12Z: `studies/git50-wave281-landing-1213.md` does not exist and `git log --all --oneline -- studies/git50-wave281-landing-1213.md` returns 0 lines, so no same-file landing stands this row down. The brief CHECK was run red before the write (`grep -cE` exit 2, file absent). The row proceeds.

## Freeze times

- Local: 2026-12-13T10:27:12Z (`date -u`, this run) at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 2026-12-13T04:55:43-05:00 = 09:55:43Z).
- Subject row filed: 2026-12-13T09:14:49Z (D, row-id decode `t_2612130914493dbb35`).
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only).
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only).
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`).
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no `burst/t_2612130914493dbb35` ref survives in this clone, so there is no branch-tip candidate for the READY sha.
- Renewal commit on branch: none — no burst branch survives for this row; no commit other than `abbf03c` names the subject row id in `--all`.
- Landed commit `abbf03c`: 2026-12-13T09:40:40Z (M, committer 2026-12-13T04:40:40-05:00, parent `1f8a07ba`).
- Subject hub LANDED note / `done_at`: 2026-12-13T09:43:00Z-09:44:00Z (B, sweep window relayed by the brief; exact second NIC).
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0, open total 26 (B).
- This study row filed: 2026-12-13T09:54:44Z (D, row-id decode `t_261213095444eef641`).
- Sweep pass: sixteen seats, 2026-12-13T09:43:00Z-09:44:00Z (B); git50's position inside it is NIC (no per-seat done second relayed).
- Payload freeze quoted in `studies/git50-wave279-landing-1213.md`: 2026-12-13T09:28:22Z (P).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **P** = quoted by a landed payload itself; **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:49Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-148`) | Filing instant; the filed->done leg below | When git50 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`); the payload's own suite tail is carried from `studies/git50-wave279-landing-1213.md` CHECK section, not re-measured this cut |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_2612130914493dbb35` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `abbf03c` (09:40:40Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Payload freeze | 2026-12-13T09:28:22Z (`studies/git50-wave279-landing-1213.md` wall-clock freeze line) | P | Content was final by then; READY cannot precede it | That the push happened then (bounded only by E7/E5) |
| E7 | Builder chain | payload READY line names no hub sha this wave; this brief relays no hub READY sha for this row; exactly 1 commit in `--all` names this row id (the squash); no `burst/t_2612130914493dbb35` ref survives | B-negative + M-negative | The builder commit is NOT resolvable in this clone, and the first-add is bounded freeze 09:28:22Z <= push <= squash 09:40:40Z | The builder tip sha, the restate sha, or either commit second (NIC) |
| E8 | READY line inside the payload | no hub sha relayed this wave to compare | P + B-negative + M-negative | By code form (`burst/supervisor.py:538`) the hub sha is the pushed tip, the payload sha the first-add; this wave only the payload text exists here | The hub READY note's sha12 (NIC), or the tip==squash relation (tip NIC) |
| E9 | FIX rounds | none relayed for this row or any of the sixteen allocation lines; exactly 1 commit in `--all` names this row id (the squash, E7), no FIX subject | B-negative + M | As relayed, the row landed on its first READY (first-try, bounded) | That a FIX with no brief trace never existed (hub notes are not in this clone), or the builder-side round count (branch commits NIC, E7) |
| E10 | Landed squash | `abbf03cfceeefe421843b566b49b9c22000e15a2`, parent `1f8a07ba63455ad832537863454ebf7017a38a53`, author == committer, both 2026-12-13T04:40:40-05:00 = 2026-12-13T09:40:40Z, 1 file +330 -0 (`studies/git50-wave279-landing-1213.md`); chain child not measured this cut | M | The payload, its single file and its landing instant | The pre-squash builder bytes (tip NIC, E7) |
| E11 | Squash equivalence | blob `de51ab92` at `abbf03c` == blob at HEAD for the payload; ancestor exit 0 | M | The landed payload is unchanged at this clone's HEAD | Builder-tip == squash equality (tip absent here) |
| E12 | LANDED note / done_at | sha `abbf03c`, done in the 2026-12-13T09:43:00Z-09:44:00Z sweep, 140-200 s after the squash commit | B (+M for sha) | The row left the seat during that sweep; squash->done is bounded to [140, 200] s | Any hub note second beyond the relayed sweep window |
| E13 | Leg latencies | filed->freeze 813 s; freeze->squash 738 s; filed->squash 1551 s; squash->done [140, 200] s; filed->done [1691, 1751] s (28m11s-29m11s); READY->done bounded [140, 1751] s; READY->squash bounded [0, 1551] s | B + D + M + P | Every leg point-valued or bounded with tiers named; filed->squash = 1551 s is the largest point-valued leg; squash->done is only 8.0%-11.8% of filed->done | The split of freeze->squash at READY (NIC, E5) and of filed->freeze into claim/wait/work (NIC, E2) |
| E14 | Refill leg (this fill19e row) | done sweep 09:43-09:44Z -> probe 09:48Z (OPEN=0, open total 26) -> this row filed 2026-12-13T09:54:44Z (D) = 404 s after the probe | B + D | This wave was filed 404 s after the zero-open probe (prior git50 wave279: 169 s after the 09:12Z probe); the refill cadence is not comparable without stating which done (this row's sweep) and which probe it is measured from | The trigger instant inside the probe->file interval |

## Question

Seat git50's subject row `t_2612130914493dbb35` — the SL-GOAL row that landed the landing study `studies/git50-wave279-landing-1213.md` (fill19c) — was flipped done in the 09:43-09:44Z sweep, zeroing the seat (leader probe 09:48Z, OPEN=0, open total 26). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [140, 1751] s, not a point, because this allocation quotes no SEEN/READY second or sha for git50 — only the filing instant (09:14:49Z, D) and the done sweep (09:43-09:44Z, B) bound it, with the landed commit (09:40:40Z, M) splitting the upper half into commit->done [140, 200] s and the lower half into filed->commit 1551 s. The landed commit (`abbf03c`) carries the bytes and is blob-equal to HEAD; no burst branch or renewal commit survives, so there is no candidate for the READY sha at all. First-try is a bounded negative at row level on main (one landed commit names the row); no FIX note is quoted in the chain. 1691-1751 s of row life is pre-done and its interior legs (claim, mirror, SEEN, READY) are NIC, so no split is invented from neighbours. The lander took this row inside a sixteen-seat sweep spanning 60 s, with a [140, 200] s flip leg that is 8.0%-11.8% of row age.

## Wave position — wave281 allocated seats (sixteen, by the sweep)

Tier B sweep window from this brief; tier M squash stamp for git50 only; tier D filing. No seat relays a READY second this wave, so no READY->done cohort can be formed for the sixteen from this brief. These sixteen are the allocated zeroed seats, not a claimed complete wave census. All sixteen relay a done window inside 09:43-09:44Z; 0 of 16 relay SEEN+READY.

| Pos | Seat | done (B) | Cluster |
|---|---|---|---|
| - | git50 | 09:43:00Z-09:44:00Z | sweep (audited; position NIC) |

Derived wave numbers (all recomputed this run): sweep span **60 s** (09:43:00Z-09:44:00Z). Git50's done is inside that window (B); its squash is 09:40:40Z (M), 140-200 s before the sweep. With 0 of 16 READY seconds relayed, no cohort claim (bimodal or otherwise) can be tested this wave, and git50's [140, 1751] s bound cannot be placed against any neighbour's point. The squash chain for git50 is a single commit on main (`abbf03c`); no parent/child squash neighbours were measured this cut (only git50's own commit). No allocated brief line relays a FIX; git50 is first-try as relayed, joining all fifteen siblings (tier B bounded negative: a FIX with no brief trace would not show).

## Findings

**F1 — First-try as relayed and the payload is FILES-clean, but the builder chain does not resolve for this wave.** No FIX relayed (E9, B-negative); the only commit in `--all` naming this row id is the squash (E7, M); the squash diff is the single study file (E10, M). The builder sha is not relayed this wave and no burst branch survives, so neither builder second nor the pushed tip can be priced. Grading must keep the tiers separate: "no FIX" is B, "one file at the squash" is M, "builder round count" is NIC.

**F2 — With READY unrelayed for all sixteen seats, READY->done is a [140, 1751] s bound, not a latency, and the single sweep makes any rank a position label.** This brief relays READY seconds for 0 of 16 seats, so git50's READY->done is bounded only by the squash and the done sweep: [140, 1751] s (E13), and its done sits inside one continuous 60 s sweep. Any ranking of git50 against a neighbour would compare a bound to a position — the honest statement is the interval plus the point-valued legs around it (squash->done [140, 200] s, filed->done [1691, 1751] s). The relay regression (22/22 READY seconds in wave263, 1/17 in wave266b, 0/19 in wave269, 0/24 in wave279b, 0/16 here) is itself the finding: the audit chain's core clock keeps being dropped from the allocation lines across consecutive waves.

**F3 — The point-valued lander leg is bounded this wave: squash->done [140, 200] s (8.0%-11.8% of filed->done).** READY->squash + squash->done = READY->done, but with READY bounded the split inside [140, 1751] s is unknown (E13); what is measured is that the done flip posted 140-200 s after the squash commit. The seat's work still ended at READY by construction (`burst/supervisor.py:538` posts READY at the branch head), so both READY->squash and squash->done are queue/sweep time, not landing work — but neither may be folded into the other: wave263 measured the post-squash leg at 36.5% of READY->done, this wave it is a [140, 200] s bound against a [0, 1551] s READY->squash bound, so its share of READY->done is itself only bounded (8.0%-100%), never a point share.

**F4 — The largest point-valued leg is filed->squash (1551 s, 88.6%-91.7% of filed->done), and it blends builder work with lander wait.** Unlike prior waves where freeze->squash dominated, here filed->squash (1551 s) dominates the filed->done life, with squash->done [140, 200] s (8.0%-11.8%) second. READY sits somewhere inside filed->squash un-timed (E5), so that leg blends builder commit/push/posting time with READY->squash lander wait. Quoting "lander wait 1551 s" would misattribute the builder's un-timed portion to the lander; quoting the mixed leg as mixed (E13) is the only priced statement available. The dominant leg has now flipped across waves, so last wave's habit would misattribute this row.

**F5 — The refill cadence is 404 s this wave, against 169 s in the prior git50 wave.** Done sweep 09:43-09:44Z -> probe 09:48Z (4-5 min) -> this row filed 09:54:44Z (404 s after the probe) (E14). The 404 s is not comparable to the prior wave's 169 s without stating which done (this row's sweep, not a point) and which probe it is measured from. The probe reports OPEN=0 with open total 26, so the seat stayed zeroed across the probe window, and this row was filed 404 s after the probe.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the rule remove a measured leg or a measured misattribution), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay READY at/by/sha on every allocation line, and until then quote READY->done as the squash..done bound (git50: [140, 1751] s) beside the point legs (squash->done [140, 200] s, filed->done [1691, 1751] s) — never a point, never a rank against a point-valued neighbour (none exists this wave): the relay has now dropped from 22/22 (wave263) to 1/17 (wave266b) to 0/19 (wave269) to 0/24 (wave279b) to 0/16 (this wave), and a bound compared to a point or a position is a category error, measured not inferred.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split every landed row at the squash second with the bound kept — squash->done bounded (git50: [140, 200] s), READY->squash bounded (git50: [0, 1551] s) — because the seat's work ends at READY (`burst/supervisor.py:538`) and the post-squash share of READY->done is itself only bounded (8.0%-100% here), so neither leg may be folded into the other or quoted with a point share.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file at the squash (M)" — and relay builder shas that resolve in the landing clone: this wave no hub sha is relayed at all and no burst branch survives, so the builder leg stays un-auditable.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote every leg's share beside the headline, naming mixed legs as mixed (filed->squash 1551 s = 88.6%-91.7% of the 1691-1751 s life blends un-timed READY posting with lander wait): attributing a mixed leg to one actor misprices both, and the dominant leg has flipped five waves running.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Relay the claim-side chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE instants) on every allocation line, as the wave263 brief did for 4 of 22 seats: for all sixteen seats here those legs are NIC (E2), so mirror cost cannot be priced or defended.** | 4 | 4 | 3 | 5 | **16** |

**Winner: rule 1 (20/20, tied with rule 2 and winning the tie on this wave's new evidence) —
DO THIS FIRST: restore the READY at/by/sha relay on allocation lines (22/22 in wave263,
1/17 in wave266b, 0/19 in wave269, 0/24 in wave279b, 0/16 here), and until a row's READY second is relayed, quote its
READY->done only as the squash..done bound (git50: [140, 1751] s) next to the point legs —
because a bound ranked against a point or a position would fabricate a seat-speed signal
this wave's brief simply does not carry.** Rule 2 is co-equal in score and lands with it:
the [140, 200] s squash->done bound is the only lander leg this wave prices exactly, and its share
of READY->done is bounded, not point-valued (F3). Rule 3 keeps the first-try verdict honest
in both directions (B negative, M payload) and closes the builder-sha NIC gap F1 measures.
Rule 4 keeps leg shares beside every headline and names the mixed filed->squash leg (F4).
Rule 5 names the instrumentation gap F5 measures: the claim/mirror legs are relayed for no
seat this wave.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill19e brief (row `t_261213095444eef641`): git50 allocation line (done in the 09:43-09:44Z sweep, no READY relayed), sixteen allocated seats zeroed, probes 09:48Z OPEN=0 open total 26, 23 landed since 09:27 (cycle280 BASE), 7 READY at 09:23 now landed, 18 BURST 404 mirror-pending at 09:23 with 10+ converted, git8 SL-PLAN landed 08:58:52Z | 2026-12-13 | tool (60d) | E2, E3, E9, E12-E14; F1-F5 |
| S2 | git replay this session at HEAD `c1d3673a`: squash `abbf03c` (parent `1f8a07ba`, author == committer 2026-12-13T04:40:40-05:00, 1 file +330 -0), blob `de51ab92` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the subject row id, no `burst/t_2612130914493dbb35` ref survives | 2026-12-13 | tool (60d) | E7, E10, E11; F1, F3 |
| S3 | tool: landed payload — `studies/git50-wave279-landing-1213.md` at squash `abbf03c` and at HEAD (330 lines, blob `de51ab92`), freeze line (wall-clock 09:28:22Z), filing `:1` (09:14:49Z decode), READY note naming no hub sha this wave | 2026-12-13 | tool (60d) | E1, E5-E8, E12, E14; F4, F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12); `notes_of` drops `at` at `:102-106` | 2026-12-12 | tool (60d) | E4, E5, E8; F3 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: seat precedent — `studies/git50-wave279-landing-1213.md` (landed 2026-12-13 at squash `abbf03c`; study date 2026-12-13): tiered evidence form, bracket precedent, unresolved builder chain, tiered evidence form reused here | 2026-12-13 | method (2y) | F1-F5; form |
| S8 | method: READY->LANDED latency leg definitions — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | E13 leg form; F2, F3 |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share, bound and rank above | 2026-12-13 | proven math | E13, E14; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave281-landing-1213.md` -> **31** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave281-landing-1213.md` -> exit 0, `dated=17 oldest=2026-12-09 reference=2026-12-13` (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** in 99.03s (exit 0, measured this session).

## READY

READY: branch `burst/t_261213095444eef641`; sha `fb3fcf2c401191ba45490d123de0bb530fae878d` — the commit that first added this file alone (one file, +142 lines). The brief CHECK, freshness and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **31** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0, 99.03s). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git50-wave281-landing-1213.md (new; the only file this row adds). The `opencode.json` modification is a pre-existing harness seat edit present before this row's first edit, left uncommitted (never staged by this row).
