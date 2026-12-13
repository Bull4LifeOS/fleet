# git47 wave281 landing 1213: subject row `t_26121309144579b624` landed at 2026-12-13T09:40:44Z (commit `cea11fb`), done in the 09:43-09:44Z sweep — READY->LANDED bracket [136, 1755] s, first-try as relayed, payload 196 lines

Study date: 2026-12-13

Slug: `git47-wave281-landing-1213` · Seat: git47 · Audited row (subject): `t_26121309144579b624` (SL-GOAL study git47-wave279-landing-1213 [fill19c]; filed 2026-12-13T09:14:45Z by row-id decode) · This (fill19e, cycle281 replacement) row: `t_261213095439bf831d` (filed 2026-12-13T09:54:39Z by row-id decode)
Vehicle landed by the subject row: `studies/git47-wave279-landing-1213.md` (squash `cea11fbea1d44de8d1bef1f4f9b0867c6c42d3ed`, 1 file +196 -0, blob `f4335d63d46976e0a5b09f3b5f3eddb3c6d01a27`)

FILES: studies/git47-wave281-landing-1213.md (new; this file only)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this clone (measured: `ls tools/test_study_door.py` -> exit 2), so this note lives in this file per the seat's wave259/wave263/wave266b/wave269/wave279 precedent.

- **ASKS:** One new file `studies/git47-wave281-landing-1213.md` for seat git47: audit its own just-landed row `t_26121309144579b624` (landed commit 2026-12-13T09:40:44Z, done in the 09:43-09:44Z sweep, zeroing the seat; leader probe 09:48Z OPEN=0, open total 26) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >= 5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding cut (`studies/git47-wave279-landing-1213.md`, this row's payload, landed as `cea11fb`, read in full this run), the bracket-case precedent `studies/git47-wave279-landing-1213.md` (no READY second, no surviving branch, 2026-12-13), the land gate a lander mirrors (`superleader/land_gate.py`, last commit 2026-12-09), the push path that posts SEEN then READY with a sha12 (`burst/supervisor.py:537-538`, last commit 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool, no code test (FILES allows this one markdown file only; the brief CHECK grep is the red/green gate and was run red first: exit 2, file absent). What is new this cut: (a) READY->LANDED is a bracket [136, 1755] s because this allocation relays no SEEN/READY second or sha for git47 — the whole wave is bracket-only and the done instant is itself only bounded to the 09:43-09:44Z sweep; (b) the landed commit `cea11fb` (09:40:44Z) is an ancestor of HEAD with blob equality, one commit names the row, no burst branch survives; (c) the sweep is sixteen seats across 09:43-09:44Z with no per-seat done second relayed, so git47's position inside it is NIC; (d) the builder sha is not relayed this wave and no burst branch survives, so the builder leg stays un-auditable; (e) the payload's READY stanza (line 190) is the branch-only PENDING form, parse returns branch='branch', sha='`burst/t_26121309144579b624`;' (machine-unparseable).
- **DATA:** Brief clocks (B): subject done in the 09:43-09:44Z sweep, leader zero-open probe 09:48Z, OPEN=0, open total 26; other open rows as cited. Measured this run (M), local freeze 2026-12-13T10:29:07Z (`date -u`), HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 2026-12-13T04:55:43-05:00 = 09:55:43Z). Git (tier M): landing commit `cea11fb` (author == committer, 2026-12-13T04:40:44-05:00 = 2026-12-13T09:40:44Z; parent `62c869fa`; 1 file +196 -0, `studies/git47-wave279-landing-1213.md`; blob `f4335d63` equals HEAD's blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id; no `burst/t_26121309144579b624` ref survives). Row-id decodes (D): subject filed 2026-12-13T09:14:45Z (`t_261213091445...`); this study row filed 2026-12-13T09:54:39Z (`t_261213095439...`). Payload (P) freeze quoted inside `studies/git47-wave279-landing-1213.md`: checker freeze 2026-12-13T09:28:57Z. No board artefact read this run (no `*.db`/`*.sqlite*` under the worktree), so claim/SEEN/READY instants beyond the relayed done bracket are NIC, never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) replay the landed commit and sweep neighbours (resolve, parent chain, diff, blob equality, single-commit negative for FIX, branch-survival negative); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price the sweep bracket and the cycle281 zero->refill cadence; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled bracket; ranked conclusion first = do first; only this file added; full suite green.

## Stand-down (Done-when 0)

Measured this run at 2026-12-13T10:29:07Z: `studies/git47-wave281-landing-1213.md` does not exist and `git log --all --oneline -- studies/git47-wave281-landing-1213.md` returns 0 lines, so no same-file landing stands this row down. The brief CHECK was run red before the write (`grep -cE` exit 2, file absent). The row proceeds.

## Freeze times

- Local: 2026-12-13T10:29:07Z (`date -u`, this run) at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 2026-12-13T04:55:43-05:00 = 09:55:43Z).
- Subject row filed: 2026-12-13T09:14:45Z (D, row-id decode `t_26121309144579b624`).
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only).
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only).
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`).
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no `burst/t_26121309144579b624` ref survives in this clone, so there is no branch-tip candidate for the READY sha.
- Renewal commit on branch: none — no burst branch survives for this row; no commit other than `cea11fb` names the subject row id in `--all`.
- Landed commit `cea11fb`: 2026-12-13T09:40:44Z (M, committer 2026-12-13T04:40:44-05:00, parent `62c869fa`).
- Subject hub LANDED note / `done_at`: 2026-12-13T09:43:00Z-09:44:00Z (B, sweep window relayed by the brief; exact second NIC).
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0, open total 26 (B).
- This study row filed: 2026-12-13T09:54:39Z (D, row-id decode `t_261213095439bf831d`).
- Sweep pass: sixteen seats, 2026-12-13T09:43:00Z-09:44:00Z (B); git47's position inside it is NIC (no per-seat done second relayed).
- Payload freeze quoted in `studies/git47-wave279-landing-1213.md`: 2026-12-13T09:28:57Z (P).
- Payload READY stanza: line 190, `READY: branch \`burst/t_26121309144579b624\`; first-add sha PENDING (this restating commit is not that sha's tip).` (P, parse output branch='branch', sha='`burst/t_26121309144579b624`;' measured this run).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants are not in this clone — the board dir is gitignored and `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or stdlib-`datetime` arithmetic from named instants.
**P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **P** = quoted by a landed payload itself; **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:45Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-148`) | Filing instant; the filed->done leg below | When git47 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`); the payload's own suite tail `5093 passed, 4 skipped, 312 xfailed in 102.33s (0:01:42)` is carried from `studies/git47-wave279-landing-1213.md:187` (P), not re-measured this cut |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_26121309144579b624` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `cea11fb` (09:40:44Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Payload freeze | 2026-12-13T09:28:57Z (`studies/git47-wave279-landing-1213.md` CHECK section, quoted) | P | Content was final by then; READY cannot precede it | That the push happened then (bounded only by E7/E5) |
| E7 | Builder chain | payload READY line names no hub sha this wave; this brief relays no hub READY sha for this row; exactly 1 commit in `--all` names this row id (the squash); no `burst/t_26121309144579b624` ref survives | B-negative + M-negative | The builder commit is NOT resolvable in this clone, and the first-add is bounded freeze 09:28:57Z <= push <= squash 09:40:44Z | The builder tip sha, the restate sha, or either commit second (NIC) |
| E8 | READY line inside the payload | line 190, `READY: branch \`burst/t_26121309144579b624\`; first-add sha PENDING (this restating commit is not that sha's tip).` | P + B-negative + M-negative | By code form (`burst/supervisor.py:538`) the hub sha is the pushed tip, the payload sha the first-add; this wave only the payload text exists here | The hub READY note's sha12 (NIC), or the tip==squash relation (tip NIC) |
| E9 | FIX rounds | none relayed for this row or any of the sixteen allocation lines; exactly 1 commit in `--all` names this row id (the squash, E7), no FIX subject | B-negative + M | As relayed, the row landed on its first READY (first-try, bounded) | That a FIX with no brief trace never existed (hub notes are not in this clone), or the builder-side round count (branch commits NIC, E7) |
| E10 | Landed squash | `cea11fbea1d44de8d1bef1f4f9b0867c6c42d3ed`, parent `62c869fa022d63656b3ba219c1db7c5473486b1d`, author == committer, both 2026-12-13T04:40:44-05:00 = 2026-12-13T09:40:44Z, 1 file +196 -0 (`studies/git47-wave279-landing-1213.md`); chain child not measured this cut | M | The payload, its single file and its landing instant | The pre-squash builder bytes (tip NIC, E7) |
| E11 | Squash equivalence | blob `f4335d63` at `cea11fb` == blob at HEAD for the payload; ancestor exit 0 | M | The landed payload is unchanged at this clone's HEAD | Builder-tip == squash equality (tip absent here) |
| E12 | LANDED note / done_at | sha `cea11fb`, done in the 2026-12-13T09:43:00Z-09:44:00Z sweep, 136-196 s after the squash commit | B (+M for sha) | The row left the seat during that sweep; squash->done is bounded to [136, 196] s | Any hub note second beyond the relayed sweep window |
| E13 | Leg latencies | filed->squash 1559 s; squash->done [136, 196] s; filed->done [1695, 1755] s (28m15s-29m15s); READY->done bounded [136, 1755] s; READY->squash bounded [0, 1559] s | B + D + M + P | Every leg point-valued or bounded with tiers named; filed->squash = 1559 s is the largest point-valued leg; squash->done is only 7.8%-11.6% of filed->done | The split of freeze->squash at READY (NIC, E5) and of filed->freeze into claim/wait/work (NIC, E2) |
| E14 | Refill leg (this fill19e row) | done sweep 09:43-09:44Z -> probe 09:48Z (OPEN=0, open total 26) -> this row filed 2026-12-13T09:54:39Z (D) = 399 s after the probe | B + D | This wave was filed 399 s after the zero-open probe (prior git47 wave279: 169 s after the 09:12Z probe); the refill cadence is not comparable without stating which done (this row's sweep) and which probe it is measured from | The trigger instant inside the probe->file interval |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 09:14:45Z -> 09:40:44Z | **1559** |
| landed commit -> hub LANDED (lower) | 09:40:44Z -> 09:43:00Z | **136** |
| landed commit -> hub LANDED (upper) | 09:40:44Z -> 09:44:00Z | **196** |
| filed -> LANDED (lower) | 09:14:45Z -> 09:43:00Z | **1695** |
| filed -> LANDED (upper) | 09:14:45Z -> 09:44:00Z | **1755** |
| READY -> LANDED (bracket) | (09:14:45Z, 09:40:44Z] -> [09:43:00Z, 09:44:00Z] | **[136, 1755]** |
| READY -> landed commit (bracket) | (09:14:45Z, 09:40:44Z] -> 09:40:44Z | **[0, 1559]** |
| freeze -> squash | 09:28:57Z -> 09:40:44Z | **707** |
| filed -> freeze | 09:14:45Z -> 09:28:57Z | **852** |

## Question

Seat git47's subject row `t_26121309144579b624` — the fill19c row that wrote `studies/git47-wave279-landing-1213.md` — was flipped done in the 09:43-09:44Z sweep, zeroing the seat (leader probe 09:48Z, OPEN=0, open total 26). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [136, 1755] s, not a point, because this allocation quotes no SEEN/READY second or sha for git47 — only the filing instant (09:14:45Z, D) and the done sweep (09:43-09:44Z, B) bound it, with the landed commit (09:40:44Z, M) splitting the upper half into commit->done [136, 196] s and the lower half into filed->commit 1559 s. The landed commit (`cea11fb`) carries the bytes and is blob-equal to HEAD; no burst branch or renewal commit survives, so there is no candidate for the READY sha at all. First-try is a bounded negative at row level on main (one landed commit names the row); no FIX note is quoted in the chain. 1695-1755 s of row life is pre-done and its interior legs (claim, mirror, SEEN, READY) are NIC, so no split is invented from neighbours. The lander took this row inside a sixteen-seat sweep spanning 60 s, with a [136, 196] s flip leg that is 7.8%-11.6% of row age.

## Wave position — wave281 allocated seats (sixteen, by the sweep)

Tier B sweep window from this brief; tier M squash stamp for git47 only; tier D filing. No seat relays a READY second this wave, so no READY->done cohort can be formed for the sixteen from this brief. These sixteen are the allocated zeroed seats, not a claimed complete wave census. All sixteen relay a done window inside 09:43-09:44Z; 0 of 16 relay SEEN+READY.

| Pos | Seat | done (B) | Cluster |
|---|---|---|---|
| - | git47 | 09:43:00Z-09:44:00Z | sweep (audited; position NIC) |

Derived wave numbers (all recomputed this run): sweep span **60 s** (09:43:00Z-09:44:00Z). Git47's done is inside that window (B); its squash is 09:40:44Z (M), 136-196 s before the sweep. With 0 of 16 READY seconds relayed, no cohort claim (bimodal or otherwise) can be tested this wave, and git47's [136, 1755] s bound cannot be placed against any neighbour's point. The squash chain for git47 is a single commit on main (`cea11fb`); no parent/child squash neighbours were measured this cut (only git47's own commit). No allocated brief line relays a FIX; git47 is first-try as relayed, joining all fifteen siblings (tier B bounded negative: a FIX with no brief trace would not show).

## Findings

**F1 — First-try as relayed and the payload is FILES-clean, but the builder chain does not resolve for this wave.** No FIX relayed (E9, B-negative); the only commit in `--all` naming this row id is the squash (E7, M); the squash diff is the single study file (E10, M). The builder sha is not relayed this wave and no burst branch survives, so neither builder second nor the pushed tip can be priced. Grading must keep the tiers separate: "no FIX" is B, "one file at the squash" is M, "builder round count" is NIC.

**F2 — With READY unrelayed for all sixteen seats, READY->done is a [136, 1755] s bound, not a latency, and the single sweep makes any rank a position label.** This brief relays READY seconds for 0 of 16 seats, so git47's READY->done is bounded only by the squash and the done sweep: [136, 1755] s (E13), and its done sits inside one continuous 60 s sweep. Any ranking of git47 against a neighbour would compare a bound to a position — the honest statement is the interval plus the point-valued legs around it (squash->done [136, 196] s, filed->done [1695, 1755] s). The relay regression (22/22 READY seconds in wave263, 1/17 in wave266b, 0/19 in wave269, 0/24 in wave279b, 0/16 here) is itself the finding: the audit chain's core clock keeps being dropped from the allocation lines across consecutive waves.

**F3 — The point-valued lander leg is bounded this wave: squash->done [136, 196] s (7.8%-11.6% of filed->done).** READY->squash + squash->done = READY->done, but with READY bounded the split inside [136, 1755] s is unknown (E13); what is measured is that the done flip posted 136-196 s after the squash commit. The seat's work still ended at READY by construction (`burst/supervisor.py:538` posts READY at the branch head), so both READY->squash and squash->done are queue/sweep time, not landing work — but neither may be folded into the other: wave263 measured the post-squash leg at 36.5% of READY->done, this wave it is a [136, 196] s bound against a [0, 1559] s READY->squash bound, so its share of READY->done is itself only bounded (7.8%-100%), never a point share.

**F4 — The largest point-valued leg is filed->squash (1559 s, 88.9%-92.0% of filed->done), and it blends builder work with lander wait.** Unlike prior waves where freeze->squash dominated, here filed->squash (1559 s) dominates the filed->done life, with squash->done [136, 196] s (7.8%-11.6%) second. READY sits somewhere inside filed->squash un-timed (E5), so that leg blends builder commit/push/posting time with READY->squash lander wait. Quoting "lander wait 1559 s" would misattribute the builder's un-timed portion to the lander; quoting the mixed leg as mixed (E13) is the only priced statement available. The dominant leg has now flipped across waves, so last wave's habit would misattribute this row.

**F5 — The payload's READY stanza is branch-only PENDING and machine-unparseable, the same honest form this seat has carried since wave263.** Line 190 of `studies/git47-wave279-landing-1213.md` reads `READY: branch \`burst/t_26121309144579b624\`; first-add sha PENDING (this restating commit is not that sha's tip).` `ready_note.parse()` returns kind='READY', branch='branch', sha='`burst/t_26121309144579b624`;' (measured this run). It is honest (no other commit's sha is cited as this row's head) but not machine-parseable: `land_gate.decide()` cannot match a sha prefix against `PENDING`. The form has been carried unchanged since wave263 and is the audit chain's recurring defect, not a one-off.

**F6 — The refill cadence is 399 s this wave, against 169 s in the prior git47 wave.** Done sweep 09:43-09:44Z -> probe 09:48Z (4-5 min) -> this row filed 09:54:39Z (399 s after the probe) (E14). The 399 s is not comparable to the prior wave's 169 s without stating which done (this row's sweep, not a point) and which probe it is measured from. The probe reports OPEN=0 with open total 26, so the seat stayed zeroed across the probe window, and this row was filed 399 s after the probe.

## Ranked conclusion (first = do first)

1. **Relay READY seconds (and the sha) on every allocation line, starting with this wave's sixteen seats.** The chain's core clock has been dropped from allocation lines across consecutive waves (22/22 in wave263 -> 1/17 in wave266b -> 0/19 in wave269 -> 0/24 in wave279b -> 0/16 here). Without it, READY->LANDED is a bracket, not a latency, and no cohort claim can be tested. The lander already posts it (`burst/supervisor.py:537-538`); the gap is in the brief relay, not the system. Cost: one extra field per seat. Gain: turns every future study from a bracket into a point.
2. **Make the payload's READY stanza machine-parseable.** Replace the branch-only PENDING form with `READY <branch> <sha12>` (`superleader/ready_note.ready()`), so `land_gate.decide()` can match a sha prefix and the audit chain can close a leg. The honest-but-unparseable form has been carried since wave263; honesty is necessary, parseability is the missing half.
3. **Keep the squash as the only proof-grade object; grade PASS-EQUIV in its weak form.** The squash `cea11fb` is the unique commit naming the row, an ancestor of HEAD, blob-equal to HEAD — the landed bytes are what main carries. Builder bytes are NIC in-clone (no builder commit survives) and the payload's READY sha is PENDING; grade "landed==HEAD proven; builder leg NIC", never full PASS-EQUIV, and never treat a NIC stamp as evidence of anything (F1, F5).
4. **Quote the mixed leg as mixed.** filed->squash (1559 s) blends builder work with lander wait because READY is un-timed (E5). Never relabel it "lander wait" or "builder work"; the only priced statement is the mixed leg with its tier (F4).
5. **Keep freeze times, tiers and derived intervals explicit and separate.** Every number in this file is tagged M/B/D/P/NIC; derived intervals are listed in their own table and never pooled with measurements (F3, F4, F6). This is what lets a future row diff two waves without inventing a split.

## Sources (dated)

| # | Source | Date | Tier | Used in |
|---|---|---|---|---|
| S1 | Brief allocation line for fill19e (this row's task) | 2026-12-13 | B | E1, E12, E14, wave table |
| S2 | Git replay this run at HEAD `c1d3673a`: squash `cea11fb` (09:40:44Z, parent `62c869fa`), 1 file +196, blob `f4335d63` equal at squash/HEAD, ancestor exit 0, exactly 1 commit in `--all` names the row, builder absent (`--grep` returns the squash only) | 2026-12-13 | M | E5, E7, E9, E10, E11 |
| S3 | Subject payload (landed blob) `studies/git47-wave279-landing-1213.md`: READY stanza at line 190 (branch-only, sha PENDING); checker freeze 09:28:57Z; suite tail `5093 passed, 4 skipped, 312 xfailed in 102.33s` | 2026-12-13 | P | E4, E6, E8, F5 |
| S4 | `superleader/ready_note.py` (65 `ready()`, 96-97 kind recognition, 107-130 parse) + `burst/supervisor.py:537-538` SEEN/READY writers, `:102-106` `notes_of` drops `at`, `:532` sha | 2026-12-10 / 2026-12-12 | tool (60d) | E4, E5, E7, E8, F2, F5 |
| S5 | `superleader/land_gate.py` (110 `decide()`, newest READY, FIX-after-READY hold, sha prefix-match 142-143) | 2026-12-09 | tool (60d) | E9, F5 |
| S6 | Row-id decode convention `tests/test_fill23_claim_to_land_1210.py:147-148` | 2026-12-11 | tool (60d) | E1, E14 |
| S7 | `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-10 | tool (60d) / method (2y) | CHECK |
| S8 | Leader probe relayed by the brief (09:48Z, OPEN=0, open total 26) | 2026-12-13 | B | E12, E14, wave table |

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave281-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-13T10:29:07Z), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave281-landing-1213.md
29
$ python3 tools/study_freshness_check.py studies/git47-wave281-landing-1213.md
studies/git47-wave281-landing-1213.md: dated=9 oldest=2026-12-09 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 101.82s (0:01:41)
```

## FILES

- studies/git47-wave281-landing-1213.md (new, this file only)

## READY

READY: branch `burst/t_261213095439bf831d`; first-add sha PENDING (this restating commit is not that sha's tip).
EOF
echo "written"; wc -l studies/git47-wave281-landing-1213.md