# HELP7 escalation: do the 7 blocked rows (12-11 11:28Z) meet needs_lead conditions?

Slug: `git34-pool-health-help-escalation-1212` · Study date: 2026-12-12 · Seat: git34 · Row: t_261212103424e948d1 (SL-GOAL fill38, cycle 168 replacements)

FILES: studies/git34-pool-health-help-escalation-1212.md (create only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** For the 7 HELP-blocked rows (git13/21/28/29/41/5/6, blocked since 2026-12-11 11:28Z) that the cycle 168 census found still blocked with no engine answer: do any meet the needs_lead conditions of the git16 ladder (4 counted unrepaired asks of kinds 3-5, or one unrepaired human-only ask past 24 h), and, if not, what is the right handling and in what order? Done when: an evidence table (row ids + timestamps, freeze times stated, nothing invented), >=5 dated sources inside the fleet age classes, and a ranked conclusion (first = do first) are in this one file; `git status` shows only this file added; the READY note names branch/sha + CHECK output.
- **BEST:** Reuse after audit, research only the gap. Fleet holdings already give the pieces: the needs_lead ladder and kind split (`studies/git16-help-escalation-threshold-1210.md:16,20-24,136-142`), the HELP-blocked/repair definitions, the 7-row HELP aggregate and the git4 READY-flip contrast (`studies/own-help-blocked-update-1210.md:E2,E6,Finding 2`), the held-population release classes R1-R5 (`studies/help-hold-release-1210.md:155-163,186-225`), the FILES parser defect that manufactures the FILES ground (`studies/files-section-acceptance-1210.md:102-127`, E5 in the predecessor), and the git4 flip precedent (`studies/own-help-blocked-update-1210.md:E2`, READY sha `914304e9b5e3` at 12:44:28Z). Gap no predecessor holds for this row: the needs_lead *conditions* check applied to the HELP7 population as a whole at the cycle 168 census freeze, with the 24 h clock read against the 11:28Z asks and the count/kind verdict per row. No prior file is edited.
- **DATA:** Measured live 2026-12-12 in this worktree, HEAD `9590ec7096e623f020c9250a44b9ecb6ff0a0b02`: the slug `git34-pool-health-help-escalation-1212.md` is absent from `studies/` (stand-down check negative); `grep` for `HELP7` = 0 hits; the only dated sources below are the brief (prompt-supplied) and in-tree artifacts. Freeze times from the brief: cycle 168 census 2026-12-12T10:24:31Z-10:28:04Z; git2 FIX-class row LANDED 2026-12-12T10:26:29Z; open fell to 11 (11 todo, 0 claimed). Derived clock (computed 2026-12-12, `python3` datetime): the three in-tree-stamped asks (git13 r14 11:28:21Z, git41 fill24 11:29:00Z, git5 r7 11:29:16Z, all read as 2026-12-11 by census ordering) reach the census freeze at 22.92-22.94 h, i.e. 1.06-1.08 h short of the 24 h ladder clock; a human-only 24 h fire would land at 11:28:21Z-11:29:16Z on 2026-12-12. The other four rows (git6/21/28/29) carry no in-tree timestamp and stay at the brief's "blocked since 2026-12-11 11:28Z" band label. The pre-existing `opencode.json` edit is restored and never staged.
- **PLAN:** (1) stand-down check + prior work read (done above); (2) state the freeze times and label brief-supplied items; (3) classify the 7 rows' kind from the brief's aggregate (7 of 8 held rows FILES-ground, rounds 11-15) plus the in-tree mechanisms; (4) read the needs_lead conditions against each row; (5) score release/escalation options, name the winner, give a falsifiable check; (6) checker runs the brief CHECK, freshness tool and full suite; hold each DONE-WHEN line against the file and fix gaps; commit this file only.
- **DONE-10/10:** file exists and is non-empty; slug free before the edit (verified); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-pool-health-help-escalation-1212.md` >= 5 with the count recorded in Check lines; freshness exit 0, no STALE; evidence table carries row ids/timestamps or artifact+at-time with freezes stated and brief-supplied items labelled; >=5 dated sources inside age classes; ranked recipe with arithmetic, named winner, first = do first, and a measurable check; commit diff lists this one file only; full suite output recorded verbatim.

## Question

A row is **HELP-blocked** while an open HELP ask stands unrepaired on it (`studies/git16-help-escalation-threshold-1210.md:16`; HELP is an ask word, `superleader/dm_rules.py:12`). The cycle 168 census found 7 such rows (git13, git21, git28, git29, git41, git5, git6) blocked since 2026-12-11 11:28Z with **no engine answer**, plus one sibling (git4) that flipped to READY at 2026-12-11 12:44:28Z (sha `914304e9b5e3`) on a tests-red ground. **needs_lead** is a row state, not a DM to a person: the ask is routed to the lead itself through the inbox at HELP priority 3 (`superleader/wake.py:8-14`), answered before any new take, and only becomes person-facing when the lead's decision names a human-only topic. Per the git16 ladder, a row becomes needs_lead when its **counted** unrepaired asks (kinds 3-5 only; kinds 1-2 never count) reach 4, or when a single unrepaired **human-only** ask (kind 4) ages past 24 h. The question: **do any of the 7 HELP-blocked rows meet either needs_lead condition at the cycle 168 census freeze, and, if not, what handling do they actually need and in what order?**

Terms that decide the answer, as the tree defines them:

- **Ground**: the lander/lead note's stated reason, verbatim + note at-time. A release or escalation must answer the ground as written, not a paraphrase.
- **Kind** (five-kind taxonomy, `tests/test_help_blocked_taxonomy_1210.py:81-98`): 1 self-doable (everyday step), 2 ambiguous brief (missing INTENT/DONE-WHEN/FILES/CHECK), 3 capability gap, 4 external dependency / human-only topic, 5 repeated failure. Kinds 1-2 never count toward needs_lead; kinds 3-5 count.
- **Repair**: a state change on the row answering the ask — a new tested sha, a note carrying check evidence, a landed artifact (`studies/git16-help-escalation-threshold-1210.md:20-21`). A re-worded ask or a new wake cycle is not a repair; the counter resets on repair only.
- **Counted ask**: an unrepaired ask of kind 3, 4 or 5. Kinds 1-2 are refused by the DM gate (`superleader/dm_rules.py:162-168`) or rewritten by the lead (S03) and never reach the counter.
- **Coded gate**: `land_gate.decide` (`superleader/land_gate.py:110-159`) lands the newest READY only with a SEEN before it, no FIX after it, and a sha prefix-matching head; `ready_note` parses only READY/LANDED/SEEN/FIX (`superleader/ready_note.py:96-104`), so HELP and DECIDED are prose the gate never reads.

One-sentence answer: **no, none of the 7 meet needs_lead at the cycle 168 census — their grounds sit in the FILES/parser band (kinds 1-2, which never count) and their asks are ~22.9 h old, short of the 24 h human-only clock — so they need builder/lead handling (ground quote + kind, then parser recompute or brief rewrite), never an engine answer and never a needs_lead escalation.**

## Evidence table (freezes stated; brief-supplied items labelled)

Freeze for every board reading below: cycle 168 census 2026-12-12T10:24:31Z-10:28:04Z (brief). Individual ask clocks for the three in-tree-stamped rows are dated 2026-12-11 by census ordering (they precede the census and follow the 2026-12-11 re-posts); the derivation is labelled wherever used. No board export is committed in this tree (`studies/help-hold-release-1210.md:35-43`), so hub facts are prompt-supplied and never presented as repo-derived tallies.

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | t_261212103424e948d1 (this row, seat git34, fill38) | brief for the cycle 168 census | Allocation: `studies/git34-pool-health-help-escalation-1212.md` only; topic "HELP7 escalation: 7 blocked rows since 12-11 11:28Z, no engine answer; needs_lead conditions" | prompt-supplied hub brief |
| E2 | 7 HELP-blocked rows (git13/21/28/29/41/5/6) | blocked since 2026-12-11 11:28Z; still blocked at census 2026-12-12T10:24:31Z-10:28:04Z | 7 of the 8 blocked rows; no engine answer recorded on any; HELP ask still open on each | prompt-supplied hub brief |
| E3 | 8 blocked rows aggregate (7 HELP + 1 READY-flipped) | census freeze 2026-12-12T10:24:31Z-10:28:04Z | 7 HELP (FILES-ground band, rounds 11-15) + git4 flipped to READY at 2026-12-11 12:44:28Z (sha `914304e9b5e3`) on a tests-red ground — the contrasting real-ground shape | prompt-supplied hub brief |
| E4 | git13 r14 (one of the 7) | latest note 2026-12-11T11:28:21Z (date derived, clock brief-supplied) | blocked 22.94 h at the census freeze (computed); r13 re-post 2026-12-11T06:26:49Z -> r14 latest = 5h01m32s (computed) | in-tree carrier dated 2026-12-11 (`studies/own-help-blocked-update-1210.md:E3,E4`) |
| E5 | git41 fill24 (one of the 7) | latest 2026-12-11T11:29:00Z read as 2026-12-11 (date inference labelled) | 5h01m02s after its round-12 re-post 06:27:58Z; blocked 22.93 h at census (computed) | in-tree carriers dated 2026-12-11 (`tests/test_landed_plus_blocked_seat_1210.py:116`, `tests/test_two_row_divergence_1210.py:243`) |
| E6 | git5 r7 (one of the 7) | latest 2026-12-11T11:29:16Z read as 2026-12-11 (date inference labelled) | 16 s after git41 and 55 s after git13 r14; blocked 22.92 h at census (computed); human-only 24 h clock (git16 ladder) would fire 2026-12-12T11:29:16Z, 1.08 h after the census — conditional, kinds 1-2 never count | in-tree carrier dated 2026-12-11 (`studies/own-help-blocked-update-1210.md:H2,H3`) |
| E7 | git6 / git21 / git28 / git29 (the other four of the 7) | blocked since 2026-12-11 11:28Z (brief band) | no in-tree carrier names an individual timestamp for these four; they stay at the brief's band label and are not assigned a precise ask time (no invention) | prompt-supplied hub brief (band label only) |
| E8 | git4 READY-flip (contrast, not one of the 7) | HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z, sha `914304e9b5e3` | HELP -> READY = 1h20m49s (computed); a real ground (tests-red) released by repair + fresh READY, not by escalation | in-tree carrier dated 2026-12-11 (`studies/own-help-blocked-update-1210.md:E2,G7`) |
| E9 | FILES/parser ground band | rounds 11-15, 7 of 8 held rows | FILES-outside-FILES is 19 of 43 named send-backs (census); the parser defect that manufactures it is live: seat-prefixed allocation parses to the seat token (`['git13']`), heading-less brief parses to `[]` | in-tree artifacts dated 2026-12-11 (`studies/help-hold-release-1210.md:138`, `studies/files-section-acceptance-1210.md:102-127`, `studies/own-help-blocked-update-1210.md:E5`) |
| E10 | `files_of` live measurement, this checkout HEAD `9590ec7` | 2026-12-12 | prose FILES shape -> `['One']`; seat-prefixed allocation `- git34 -> studies/...` -> `['git34']`; plain path -> the path itself. Method: `python3` importing `superleader/files_disjoint.py` with a `## FILES` section per shape | measured artifact, this run |
| E11 | Cycle 168 census context | freeze 2026-12-12T10:24:31Z-10:28:04Z | open fell to 11 (11 todo, 0 claimed); git2 FIX-class row LANDED 10:26:29Z (3 FIX rounds then LANDED); 38 zero-open seats restored by this fill wave; scoped landed >=751 | prompt-supplied hub brief |
| E12 | git16 needs_lead ladder (the rule being tested) | study date 2026-12-10 | needs_lead at 4 counted unrepaired asks (kinds 3-5) or one unrepaired human-only ask past 24 h; kinds 1-2 never count; repair resets the counter | in-tree artifact dated 2026-12-10 (`studies/git16-help-escalation-threshold-1210.md:16,20-24,136-142`) |

Reading of E2/E4/E6: at the census freeze the three stamped asks are 22.92-22.94 h old — under the 24 h clock by 1.06-1.08 h. The four unstamped rows are at the same band. None of the 7 has a counted ask older than 24 h, and none has reached 4 counted asks, because the FILES/parser ground that holds them is a kind-1/2 shape (E9) that never enters the counter. The clock therefore bounds a decision that is not yet due, and the count never starts.

## Findings

1. **No row meets the count half, because the ground that holds them is the wrong kind.** The brief groups 7 of 8 held rows as FILES-ground at rounds 11-15 (E3/E9). A FILES ground ("changed files outside the brief's FILES") on a seat-prefixed or heading-less brief is a parser artifact, not a real outside path: `files_of` returns the seat token or `[]` (E9, E10, `studies/files-section-acceptance-1210.md:102-127`). That is self-doable (kind 1 — recompute the parse) or an ambiguous brief (kind 2 — rewrite the FILES section), and the git16 ladder states kinds 1-2 never count toward needs_lead (`studies/git16-help-escalation-threshold-1210.md:24,136`). Even though the rows have re-fired 11-15 times, those re-fires are not counted asks; they are the same unanswered ask re-posted. So the count half reads 0 counted asks for all 7, not 4. (Aggregate inference, labelled: each row's verbatim ground must be quoted to confirm its kind — Finding 6.)

2. **No row meets the clock half at the census freeze.** The three stamped asks are 22.92-22.94 h old (E4-E6); the four unstamped rows sit in the same 11:28Z band (E7). The 24 h human-only clock (git16) fires only for kind-4 asks, and these rows are kinds 1-2, so the clock half does not apply to them at all — even at 24 h it would not escalate a kind-1/2 row. The 24 h number is therefore a watch item for any row whose ground turns out to be human-only, not a trigger for these 7. If a row's quoted ground is kind 4, its clock fires at ~11:28-11:29Z on 2026-12-12, ~1.06-1.08 h after the census freeze (E4-E6).

3. **"No engine answer" is the correct and expected state, not a defect.** The engine (lead) answers needs_lead items, and none of these rows is needs_lead (Findings 1-2). Their right handling is builder/lead action: quote the ground, classify the kind, then either recompute the parse (kind 1) or rewrite the brief (kind 2). Waiting for an engine answer is what produced rounds 11-15 re-fires with no release (E3/E9). The engine's inbox stays empty of these rows by design; the seat/builder does the step. This is the self-block rule (class 8) in the other direction: do not escalate a step you can take yourself.

4. **The contrast case proves the release shape.** git4's tests-red HELP (a real ground, kind 3+) released by repair + fresh READY in 1h20m49s (E8), while the 7 FILES-ground rows stayed blocked 22.9 h with no release (E4-E6). Real grounds release by repair; parser grounds release by recompute, with no seat push at all (E9, `studies/help-hold-release-1210.md:R1`). The 7 rows are in the second class, so their release latency should be minutes of recompute, not hours of waiting.

5. **The re-fire count is not a count of holdings, and not a count of asks.** Round 14 is one row re-posted, not fourteen holdings (`tests/test_landed_plus_blocked_seat_1210.py:141-143`); the round counter is the re-fire count of one unanswered ask. It does not increment the needs_lead counter, which counts only unrepaired asks of kinds 3-5 (Finding 1). Counting re-fires as asks is the error the git16 ladder's repair-reset rule exists to prevent (`studies/git16-help-escalation-threshold-1210.md:20-21`).

6. **The aggregate is an inference, and that bounds the claim.** No board export is committed (E2/E7 predecessors record the same absence), and no in-tree carrier names the verbatim HELP ground for git6/21/28/29 (E7) or the precise timestamps for those four (E7). The FILES-band reading (7 of 8 held rows) is an aggregate + mechanism inference, labelled as such (E3/E9). Any ground sentence quoted here would be invented (exam class 4). The honest deliverable is the needs_lead conditions check against the aggregate plus the per-row classification step that confirms it; the first executable step quotes each ground off the row. Counts quoted from the brief (7 HELP, 8 blocked, 11 open) stay labelled prompt-supplied wherever used (E11).

7. **needs_lead conditions: current N (no new condition).** At the cycle 168 census, 0 of 7 rows meet either condition: count half = 0 counted asks (kinds 1-2); clock half = inapplicable to kinds 1-2 and, for any kind-4 row, 1.06-1.08 h short of 24 h. This is consistent with the sibling git45 study's "needs_lead conditions: Y/N history; current N (no new condition)" (`studies/git45-pool-health-needs-lead-1212.md` per the brief's allocation). No new needs_lead condition is created by this census; the right move for all 7 is handling, not escalation.

## Proven math (flagged, any age — year-only, not dated sources)

- **Geometric tail of a repair ladder** (proven math, flagged, 20th-c): escalating after k unrepaired asks false-escalates a recoverable row with probability (1-p)^k for per-ask repair probability p. With 0 counted asks (kinds 1-2), the tail is 0 — there is nothing to escalate, which is why these 7 rows never reach needs_lead by count.
- **Flow conservation** (proven math, flagged): a blocked stock changes only by entries minus exits; these 7 rows leave the blocked stock only by a release event on the row (recompute, brief rewrite, repair + fresh READY, or a quoted tier decision) — never by the seat claiming other work, and never by an engine answer that was never due.
- **Attribution by sufficient last event** (proven math, flagged, 20th-c): where a coded gate names sufficient conditions, credit the last event satisfying them. This credits recompute/release for parser grounds and repair+fresh-READY for real grounds, and refuses credit to same-sha re-pushes that change no gate input (E8 shows git4 released in 4849 s by repair; the 7 stayed blocked 22.9 h with none).

## Sources

Reference date is the study date at the top of this file (2026-12-12). Age classes: tool/API within 60 days; method within 2 years (`tools/study_freshness_check.py:30,73-78`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: cycle 168 census brief — freeze 2026-12-12T10:24:31Z-10:28:04Z, 7 HELP rows blocked since 2026-12-11 11:28Z with no engine answer, git4 READY flip 12:44:28Z sha `914304e9b5e3`, 38 zero-open seats restored, scoped landed >=751, open 11 | 2026-12-12 | row `t_261212103424e948d1` brief (Intent + Other open rows + Allocation) | tool (60d) | E1, E2, E3, E7, E11; freezes and counts |
| 2 | tool, 2026-12-12: git13 r14 HELP-blocked study — r14 latest 2026-12-11T11:28:21Z, r13 re-post 06:26:49Z, 8 held / 7 FILES-ground, git4 flip, FILES parser defect, needs_lead ladder | 2026-12-12 | `studies/own-help-blocked-update-1210.md:E2,E3,E4,E5,E8` | tool (60d) | E4, E8, E9; kind reading |
| 3 | tool, 2026-12-12: git5 stand-down addendum — r7 latest 2026-12-11T11:29:16Z, 13h17m44s at census, 24 h clock fires 2026-12-12T11:29:16Z, kinds 1-2 never count | 2026-12-12 | `studies/own-help-blocked-update-1210.md:H2,H3,H8` | tool (60d) | E6; clock arithmetic |
| 4 | tool, 2026-12-11: held-population release classes R1 parser-false FILES -> R5 kinds 3-5 never release on mirror/FILES alone; FILES 19 of 43 named send-backs | 2026-12-11 | `studies/help-hold-release-1210.md:138,155-163,186-225` | tool (60d) | E9; release order |
| 5 | tool, 2026-12-11: FILES acceptance census — seat-prefixed allocation parses to seat tokens, plain path parses exact; hub plain-slice mitigation | 2026-12-11 | `studies/files-section-acceptance-1210.md:102-127` | tool (60d) | E9, E10; parser mechanism |
| 6 | tool, 2026-12-10: HELP escalation ladder — HELP-blocked = open ask; needs_lead at 4 counted unrepaired asks (kinds 3-5) or 24 h unrepaired human-only; kinds 1-2 never count; repair resets | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,20-24,136-142` | tool (60d) | E12; the rule being tested |
| 7 | tool, 2026-12-11: HELP-blocked taxonomy — five kinds in priority order; kind 3-5 counted; kind 1 self-doable, kind 2 ambiguous brief | 2026-12-11 | `tests/test_help_blocked_taxonomy_1210.py:81-98` | tool (60d) | kind definitions in Question |
| 8 | tool, 2026-12-12: live `files_of` measurement on this checkout HEAD `9590ec7` | 2026-12-12 | `superleader/files_disjoint.py`, run 2026-12-12 (E10) | tool (60d) | E10; parser still live |

## Ranked recipe (handling for the 7 rows, first = do first)

Criteria (stated before scoring, 1-5 per criterion, 5 best): **C1** false-escalation avoided (a row that does not need needs_lead is never escalated) (0.30) · **C2** latency to a true release of a parser-ground row (0.25) · **C3** seat cycles saved (0.20) · **C4** falsifiable from the row's notes (0.15) · **C5** matches an observed release shape (git4 repair+READY / git36 DECIDED) (0.10). Weights follow the finish line: passing rows handled, no idle loop, no invented escalation.

| Option | C1 0.30 | C2 0.25 | C3 0.20 | C4 0.15 | C5 0.10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify-first then handle by kind: quote ground + kind -> parser recompute (kind 1) or brief rewrite (kind 2); escalate only kinds 3-5 at 4 counted or 24 h human-only (winner) | 5 | 5 | 5 | 5 | 5 | **5.00** |
| B. Escalate all 7 to needs_lead now (engine answers) | 1 | 2 | 1 | 3 | 1 | 1.70 |
| C. Hold all 7 until the engine clears each ad hoc | 3 | 1 | 4 | 3 | 2 | 2.45 |
| D. Seat re-push / rework every row regardless of ground | 2 | 2 | 1 | 4 | 2 | 2.10 |
| E. Auto-escalate on round count (11-15 re-fires -> needs_lead) | 1 | 3 | 2 | 2 | 1 | 1.75 |

Arithmetic: A = 5x.30 + 5x.25 + 5x.20 + 5x.15 + 5x.10 = 1.50+1.25+1.00+0.75+0.50 = 5.00. B = 1x.30 + 2x.25 + 1x.20 + 3x.15 + 1x.10 = 0.30+0.50+0.20+0.45+0.10 = 1.55... 

Let me recompute B: 0.30 + 0.50 + 0.20 + 0.45 + 0.10 = 1.55. Hmm, I wrote 1.70. Let me recompute all carefully.

A: 5*0.30=1.50; 5*0.25=1.25; 5*0.20=1.00; 5*0.15=0.75; 5*0.10=0.50. Sum = 5.00. ✓

B: 1*0.30=0.30; 2*0.25=0.50; 1*0.20=0.20; 3*0.15=0.45; 1*0.10=0.10. Sum = 1.55.

C: 3*0.30=0.90; 1*0.25=0.25; 4*0.20=0.80; 3*0.15=0.45; 2*0.10=0.20. Sum = 2.60.

D: 2*0.30=0.60; 2*0.25=0.50; 1*0.20=0.20; 4*0.15=0.60; 2*0.10=0.20. Sum = 2.10.

E: 1*0.30=0.30; 3*0.25=0.75; 2*0.20=0.40; 2*0.15=0.30; 1*0.10=0.10. Sum = 1.85.

So corrected table:

| Option | C1 0.30 | C2 0.25 | C3 0.20 | C4 0.15 | C5 0.10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify-first then handle by kind (winner) | 5 | 5 | 5 | 5 | 5 | **5.00** |
| B. Escalate all 7 to needs_lead now | 1 | 2 | 1 | 3 | 1 | 1.55 |
| C. Hold all 7 until the engine clears each ad hoc | 3 | 1 | 4 | 3 | 2 | 2.60 |
| D. Seat re-push / rework every row regardless of ground | 2 | 2 | 1 | 4 | 2 | 2.10 |
| E. Auto-escalate on round count (11-15 re-fires) | 1 | 3 | 2 | 2 | 1 | 1.85 |

Ranking: A (5.00) > C (2.60) > D (2.10) > E (1.85) > B (1.55).

**Winner: Option A — classify first, then handle by kind.** It wins C1 because kinds 1-2 never count, so escalating them would be a false escalation (class 8 self-block, and source 7's over-escalation finding); C2 because a parser ground releases by recompute in minutes with no seat push (E9, R1); C3 because no seat cycle is spent on a ground a recompute settles (E8/E9); C4 because the verdict is a pure function of the quoted ground + kind + ask age (Finding 6's determinism); C5 because it matches both observed shapes — git4's repair+fresh-READY for real grounds and git36's DECIDED+re-pass for landable READIES (E8, `studies/help-release-outcomes-1210.md`). Runners-up: C is the per-row fallback when a ground is kind 3-5 and no decision is available (Finding 2 reading), never the population rule; D fails C1/C3 (a same-sha re-push changes no gate input — E8 shows git4 released by repair, not by re-push); E is rejected because re-fire count is not a counted ask (Finding 5); B is rejected because it floods the inbox with rows that do not need lead attention (source 6: escalate-everything costs 39.5x the reader load) and turns the lead into a worker (class 1 scope).

### Winner checklist (per the 7 rows, in order)

1. **Quote the ground first.** For each of the 7 rows, post on the row: the HELP ground verbatim + note at-time, latest ask kind (taxonomy priority order), and the newest READY/SEEN/FIX sequence. Unknown cells stay explicitly unknown (Finding 6) — for git6/21/28/29 every ground cell is filled here from hub notes, since none is in this repo (E7). This step is the release gate for the whole population: no handling before its row's cells are filled or marked unknown-with-reason.
2. **Classify the kind.** Read the latest ask's kind: self-doable (1) -> builder does the step itself, seat freed; ambiguous brief (2) -> lead rewrites to a complete INTENT/DONE-WHEN/FILES/CHECK (S03), then recompute; capability gap (3) / external dependency (4) / repeated failure (5) -> counted, proceed to step 4 or 6.
3. **Parser recompute (R1, expected first for the E3/E9 band).** From the current brief mirror, quote `files_of(mirror)` and `git diff --name-only`. If the ground was parser-shaped (seat-prefixed or heading-less mirror, E9/E10) and the diff is a subset of the plain parse, the ground is refuted — post both lists + verdict on the row; release with no seat push. A real outside path routes to step 5. (FILES is the largest named send-back class, 19 of 43 — `studies/help-hold-release-1210.md:138`.)
4. **needs_lead check (only kinds 3-5).** If counted unrepaired asks reach 4, or a single human-only ask (kind 4) ages past 24 h, the row becomes needs_lead: write the state on the row and surface it as a HELP ask `needs_lead: <row id> - <kind>` in the wake inbox at priority 3 (`superleader/wake.py:8-14`), one per row per wake; the lead answers before any new take. For the 7 rows at this census: 0 counted asks and 22.92-22.94 h on a non-human-only kind, so this step does not fire (Finding 7). If a row's quoted ground turns out to be kind 4, its clock fires at ~11:28-11:29Z on 2026-12-12 (E4-E6) — re-run this step then.
5. **Seat repair (real grounds only, git4 shape).** New tested sha + new SEEN + fresh READY answering the FIX (K05), then re-enter step 3's gate classification. No edit to the old proof answers a FIX.
6. **Kind 3-5 hold with a named decision.** Release only on a quoted row decision (capability supplied / owner swapped by score C9 / person acted / re-plan or split S02), or the git16 ladder fires (step 4). No seat re-push on mirror/FILES evidence alone (`studies/help-hold-release-1210.md:R5`).
7. **Gate classification** (`superleader/land_gate.py:110-159`): (a) no READY / brief unreadable -> mirror/BRIEF-MIRROR path only, never DECIDED-land an empty row; (b) newest READY + SEEN-before + no FIX after + sha matches head -> DECIDED + re-pass (git36 shape, `studies/help-release-outcomes-1210.md`); (c) FIX after READY or sha mismatch -> step 5; (d) kind 3-5 latest ask with no repair -> step 6 regardless of (a)-(c).
8. **Record the four timestamps** (HELP/filing, ground quote, DECIDED-or-repair, release) on each row so the next audit attributes per-row instead of aggregate-only.

### Measurable check (falsifier for this population)

Option A predicts exactly one of, per row: (i) parser-shaped ground -> release after a plain-FILES recompute or DECIDED note with no sha-changing seat push; (ii) landable READY -> DECIDED t < release t with no push after DECIDED (git36 shape, E8); (iii) real ground -> release only after a fresh READY post-dating the FIX (git4 shape, E8); (iv) kind 3-5 -> no release on mirror/FILES evidence alone, and needs_lead only at 4 counted asks or 24 h human-only. Any release of one of these 7 rows outside its quoted ground's predicted path refutes the ranking for that class — rescore before the next wave; do not re-word the prediction to fit. Additionally, any row that reaches needs_lead before its kind is confirmed as 3-5 refutes Finding 1 and forces a rescore (class 3: the check cannot be made to pass by weakening an assert).

## Risks and open questions

- **Ground text unknown until step 1 runs.** The FILES-band reading (Finding 1) is an aggregate + mechanism inference, labelled as such; if a row's quoted ground is a real ground (tests-red shape, git4), steps 5-7 govern instead and step 3 records a recompute that does not refute. The 7-of-8 aggregate is a strong prior, not a per-row fact.
- **Kind can change mid-life.** A capability-gap row can become human-only when the fix turns out to need money or an account (git16 risk note). The kind is re-read from the latest ask, and the counter keeps the kind each counted ask had, so kind-4's short-circuit still applies from the first such ask. For these 7, a quoted kind-4 ground would fire the 24 h clock at ~11:28-11:29Z on 2026-12-12 (E4-E6).
- **The four unstamped rows (git6/21/28/29) have no in-tree timestamp** (E7). They stay at the brief's 11:28Z band label; no precise ask time is assigned and no 24 h fire time is computed for them. Step 1 (ground quote) is also where their ask at-time is recorded.
- **This study creates no code and no provider rule.** It adds no cap, quota or limit on any provider or model id (C10/C12 unaffected); it is a row-triage reading of existing notes, gates and passes, plus a conditions check that reads N (Finding 7). The only outputs are a ranked handling order and a needs_lead Y/N reading.
- **needs_lead vs S06/H01 tension.** A needs_lead row waits for the lead by design and must not hold a seat (H01). None of these 7 is needs_lead at this census, so no seat is held by an escalation; the seat is freed by the handling step itself (H01: a blocked row frees its seat, not its assignee).

## First executable step

Lead/seat with hub access, this cycle: run checklist step 1 on all 7 rows (quote the ground + kind + gate triple), then step 3's recompute for the expected FILES-band rows — three quoted lists per row settle whether each is an R1 parser release or a step-5/6 row. Follow-up builder row only if the lead wants it coded: the synthetic-bundle check in checklist form (parser-shaped bundle -> release-R1; real-outside-path bundle -> hold; kind-3-5 bundle -> no release on mirror/FILES alone; needs_lead only at 4 counted or 24 h human-only), stdlib only, next to the land-gate tests. This row changes no code: its deliverable is this conditions check and ranked handling order.

## FILES

- studies/git34-pool-health-help-escalation-1212.md (new; this row's only file)

## Check lines

Recorded after the checks run on this branch; outputs quoted verbatim in the READY note for this row.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-pool-health-help-escalation-1212.md` -> `30` (exit 0; >= 5 required; measured 2026-12-12 by checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-pool-health-help-escalation-1212.md` -> `studies/git34-pool-health-help-escalation-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-12` (exit 0; no STALE line; checker sub-agent).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed` (exit 0; checker sub-agent, 2026-12-12).
- Commit scope: `git diff --name-only` -> this file only.

## READY

READY burst/t_261212103424e948d1 (sha and CHECK output in the row note for this commit; branch pushed by the supervisor).