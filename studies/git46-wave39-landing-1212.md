# Wave39 landing at hub 07:13:43Z-07:15:04Z: git46's own row is tier B/NIC only — clone taken 41 min after the wave still lacks every landed commit, so no git identity is available and every claim carries its clock and denominator

Slug: `git46-wave39-landing-1212` · Date: 2026-12-12 · Seat: git46 · Row (this study): `t_261212072108d35b39` (fill17b, cycle155) · Landed row audited: `t_2612120653568481a4` (fill16b, cycle143-era row, brief-stated done 2026-12-12T07:14:31Z)

FILES: studies/git46-wave39-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before any edit; `tools/test_study_door.py` absent in this clone, verified `ls` exit 2 this run, so the note lives in this file per `studies/git46-wave38-landing-1212.md:7` precedent)

- **ASKS:** One new file `studies/git46-wave39-landing-1212.md` for seat git46: audit its just-landed row `t_2612120653568481a4` (brief-stated done 2026-12-12T07:14:31Z) inside the 25-flip burst_lander wave 2026-12-12T07:13:43Z-07:15:04Z that zeroed the seventeen seats allocated in this fill17b brief and was probed OPEN=0 at 2026-12-12T07:20:09Z; reconstruct the claim/SEEN -> READY -> LANDED chain, measure READY->LANDED latency honestly, state first-try vs FIX-rounds and any brief-404/mirror lag, evidence table with row ids + note timestamps and freeze times, at least 5 dated sources, ranked conclusion (first = do first), `git status` showing only this file, READY note with branch/sha + CHECK output. Stand down if the same file landed first from another row.

- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding landing audit (`studies/git46-wave38-landing-1212.md`, 2026-12-12, landed commit `085d5c1ba78698bc93311d5ec6c879079b51d89b`), the land gate a lander mirrors (`superleader/land_gate.py:110-159`, 2026-12-09), and the freshness checker (`tools/study_freshness_check.py`, 2026-12-10). No new tool; the ranked recipe names the cheapest evidence standard that makes the next wave's claims decidable when the clone itself is older than the wave.

- **DATA:** Measured this run, 2026-12-12, HEAD `09c6b5746f7388368b95042cf9bb617c14c87364`, branch `burst/t_261212072108d35b39`, local freeze 2026-12-12T09:16:19Z (`date -u` this run). Stand-down probe: `studies/git46-wave39-landing-1212.md` absent (`ls` exit 2, this run), brief CHECK red first (`grep` exit 2); no same-file landing, so this row proceeds. Hub instants (done seconds, wave window, 07:20:09Z probe OPEN=0) are brief-supplied and labelled `(brief)` wherever used; no board database is in this clone, so claim/SEEN/READY/FIX note seconds for the landed row are NIC (not in clone), never invented. HEAD's committer stamp 2026-12-12T07:54:52Z is 41 min after the wave, yet no landed commit for this row id is reachable in any ref, so git identity for all 25 flips is NIC here. Reference date 2026-12-12; thresholds tool/model/api 60 days, method 2 years (`tools/study_freshness_check.py:5-6`).

- **PLAN:** (1) stand-down + slug probe (done); (2) record the clone's inability to replay git identity and bound what tier B still licenses (done); (3) build the landed row's chain table with tiers M/B/NIC and freeze times (done); (4) place the row inside the 17 allocated done seconds and state the 25-vs-17 denominator gap (done); (5) rank the evidence standards for waves whose clone is older than the wave, winner first, with a falsifiable check; (6) checker sub-agent re-runs brief CHECK, freshness check and `python3 -m pytest -q`, holding each done-when line against the file.

- **DONE-10/10:** slug shown free before writing (CHECK red first, exit 2); evidence table separates git-measured, brief-supplied and NIC legs with freeze times named; every computed number shows its inputs; at least 5 dated sources inside thresholds (brief `grep -cE` at least 5 and freshness exit 0); ranked recipe with named winner, first step first and a measurable check; `git status` (committed diff) shows only `studies/git46-wave39-landing-1212.md` added — the harness `opencode.json` edit is left unstaged and uncommitted, per the wave38 precedent (`studies/git46-wave38-landing-1212.md:13`); READY line carries branch + a real sha; full suite green with its last line quoted.

## Question

git46's fill16b row `t_2612120653568481a4` is brief-stated done at 2026-12-12T07:14:31Z `(brief)`, in the 25-flip wave 2026-12-12T07:13:43Z-07:15:04Z `(brief)` that zeroed the seventeen seats allocated in this fill17b brief and was probed OPEN=0 at 2026-12-12T07:20:09Z `(brief)`. **What does this seat's own chain — filed, claim/SEEN, READY, LANDED, zero-at-probe, refill — actually show on each clock, what is the strongest position and latency claim the surviving evidence supports, is there a FIX round or a brief-404/mirror lag, and what rule keeps the next such wave auditable when the clone is older than the wave?**

## Evidence boundary (read before the tables)

- **In this clone (git-verified this run, 2026-12-12):** HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (committer 2026-12-12T02:54:52-05:00 = 2026-12-12T07:54:52Z), 41 min after the wave, yet `git log --all --grep=t_2612120653568481a4` returns zero commits and no ref carries a `wave39-landing-1212` path (checked this run). So git identity, the LANDED sha, blob identity and the single-file check are NIC for this wave; the brief allocation prints no LANDED sha to string-compare against. The cause is not decidable from this clone (lander may write to a ref this clone does not carry, or the commits may not be merged yet); no cause is claimed. Local freeze 2026-12-12T09:16:19Z.
- **Brief-supplied only (tier B, no board artefact in this clone):** every hub done second in the allocation table (git46: 2026-12-12T07:14:31Z), the wave window and its "25 flips" count, the first-flip label (git19 first at 07:13:43Z) and last-flip label (git24 last at 07:15:04Z), the leader probe 2026-12-12T07:20:09Z with OPEN=0 for the seventeen seats, and the other-open-rows notes (~20 READY rows await verdicts; fill16b/fill23b claimed-stuck BURST brief-404 — wait for BRIEF-MIRROR if this row's brief shows the same; git15 row todo re-offered, FIX closed on fleet main `3adb381`, orchestrator resume pending engine, evidence only; HELP-blocked 7 still blocked, with separate blocked rows noted for the git13/git28/git29 seats). Each is labelled `(brief)` at every use. git46 carries no separate blocked-row note in this brief.

- **Row-id clock (convention, stated):** a row id `t_YYMMDDHHMMSS...` encodes its filing instant. Filed instants derived this way are labelled "row-id clock" and never presented as board stamps. Tiers: M = measured in git/code this run; B = brief/hub-stated, not re-measurable in clone; NIC = not in clone.

- **Freeze times:** hub wave/probe state frozen as brief-stated (wave 2026-12-12T07:13:43Z-07:15:04Z, probe 2026-12-12T07:20:09Z, `(brief)`); local facts (slug absence, ref absence, HEAD identity) frozen at 2026-12-12T09:16:19Z at HEAD `09c6b574`, whose committer stamp is 2026-12-12T07:54:52Z.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_2612120653568481a4` filed | 2026-12-12T06:53:56Z | Row-id clock | Filing instant inside this clone's own convention | Any hub claim/SEEN stamp |
| E2 | Claim / SEEN note seconds for this row | not in clone | NIC (rule form: M, `superleader/land_gate.py:145-147`) | Nothing alone — a required gate-input shape, not evidence it occurred | That a checker saw the work, or when |
| E3 | READY note (at/by/sha) for this row | second, author and burst-tip sha not in clone | NIC (form: M, `superleader/land_gate.py:113-115`) | Nothing alone in clone | READY->LANDED latency as a stamp; see Finding 3 for the honest bracket |
| E4 | Landed commit (sha) for this row | not in clone, not carried by the brief | NIC | No claim possible | Git identity, squash equivalence, single-file check — all unavailable here |
| E5 | Squash equivalence (blob at landed commit == blob at HEAD) | not decidable | NIC | No claim possible | Equality of landed content with HEAD; the row's file is not in this clone's `studies/` history at all |
| E6 | Hub LANDED flip for this row (done_at) | 2026-12-12T07:14:31Z | B `(brief)` | Position in the wave (table below); apparent lag vs E4 is undefined because E4 is NIC | Git identity — pairing rests on the row id printed in the brief allocation, never on clock proximity |
| E7 | FIX after READY (K05 hold); brief-404/mirror lag | no FIX second in clone; brief flags no FIX for git46 and no brief-404 for this row; the mirror-lag pool and the git15 todo note are other rows, evidence only `(brief)`; no separate blocked-row note is allocated to git46, unlike git13/git28/git29 `(brief)` | NIC occurrence / B negative | A hold condition that did not fire in any surviving record; the brief's negative is tier B, not a per-row PASS | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS. First-try is therefore B-grade only |
| E8 | Wave position, hub clock (allocated) | 17th of the 17 allocated done seconds; 48 s after the first flip (07:13:43Z), 33 s before the last allocated flip (this row, 07:14:31Z) | B seconds, arithmetic this run | Position inside the enumerated allocation, denominator attached | Exact rank among all 25 stated flips — 8 flips are unallocated in this brief, so git46 could sit 17th-25th; no claim made |
| E9 | Wave position, git clock | not available | NIC | No claim possible | Any commit-order claim; no git replay was possible |
| E10 | Refill: this fill17b row `t_261212072108d35b39` filed | 2026-12-12T07:21:08Z | Row-id clock | The refill that ends this zero episode; probe-to-refill = 59 s (07:21:08 - 07:20:09), done-to-refill = 407 s (07:21:08 - 07:14:31) | The mechanism between landing and probe — no holding for git46 is readable in this clone, and none is claimed |

Read strictly: E4, E5 and E9 are NIC in this clone — not even a PASS-ID is available, because no landed commit is reachable. E6 is the only landing-second evidence and it is tier B. E2, E3 and the occurrence half of E7 are NIC as events, reconstructable only as the gate's required proof set (`superleader/land_gate.py:110-159`, 2026-12-09). Any sentence of the form "the lander saw SEEN at HH:MM:SS" or "landed sha X" for this row would invent a fact; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> hub done (E6) | 06:53:56Z -> 07:14:31Z | 1235 | Row-id clock to B |
| Hub done (E6) -> probe OPEN=0 | 07:14:31Z -> 07:20:09Z | 338 | B to B |
| Hub done (E6) -> refill filed (E10) | 07:14:31Z -> 07:21:08Z | 407 | B to row-id clock |
| Probe (brief) -> refill filed (E10) | 07:20:09Z -> 07:21:08Z | 59 | B to row-id clock |
| READY -> LANDED | READY second NIC (E3); landed commit NIC (E4) | **not decidable**; upper bound <= 1235 s if READY was posted after filing, no lower bound available | — |

## Wave table — all 17 allocated done seconds (tier B), sorted this run

Computed 2026-12-12 from the brief allocation only (no git column exists in this clone). Every allocated row is listed with its brief-stated done second; hub-minus-hub gaps are arithmetic only.

| Pos (of 17) | Seat | Hub done (B) | Gap from previous (s) |
|---|---|---|---|
| 1 | git19 | 2026-12-12T07:13:43Z | — (first allocated flip) |
| 2 | git22 | 2026-12-12T07:13:51Z | 8 |
| 3 | git24 | 2026-12-12T07:13:53Z | 2 |
| 4 | git13 | 2026-12-12T07:13:58Z | 5 |
| 5 | git27 | 2026-12-12T07:14:11Z | 13 |
| 6 | git37 | 2026-12-12T07:14:14Z | 3 |
| 7 | git31 | 2026-12-12T07:14:17Z | 3 |
| 8 | git16 | 2026-12-12T07:14:18Z | 1 |
| 9 | git30 | 2026-12-12T07:14:20Z | 2 |
| 10 | git39 | 2026-12-12T07:14:20Z | 0 |
| 11 | git26 | 2026-12-12T07:14:23Z | 3 |
| 12 | git36 | 2026-12-12T07:14:23Z | 0 |
| 13 | git40 | 2026-12-12T07:14:23Z | 0 |
| 14 | git33 | 2026-12-12T07:14:26Z | 3 |
| 15 | git28 | 2026-12-12T07:14:28Z | 2 |
| 16 | git34 | 2026-12-12T07:14:30Z | 2 |
| 17 | **git46 (this row)** | **2026-12-12T07:14:31Z** | **1** |

Allocated hub span: 48 s (07:13:43Z-07:14:31Z), 16 gaps summing to 48 (mean 48/16 = 3.00 s, computed this run). The stated full-wave window is 81 s (07:13:43Z-07:15:04Z), so 8 flips fall after the last allocated second and are not identified in this brief; git46's rank among all 25 is therefore 17th-25th, not 17th of 25. No git committer column exists for this wave in this clone.

## Findings

1. **Git identity is NIC for this wave, and that is itself the finding.** HEAD `09c6b574` (committer 2026-12-12T07:54:52Z) is 41 min after the wave, yet `git log --all --grep=t_2612120653568481a4` returns zero commits and no ref carries a `wave39-landing-1212` path (checked this run). The LANDED sha, blob identity and single-file check are therefore NIC, and the brief allocation prints no LANDED sha to string-compare against. Any PASS-ID claim for this row would be invented; the honest grade is NIC/NIC, not PASS-ID/PASS. The cause is not decidable from this clone (lander may write to a ref this clone does not carry, or the commits may not be merged yet); no cause is claimed.

2. **Hub seconds are brief-tier B and internally consistent, but only for the 17 allocated rows.** All 17 allocated done seconds fall inside the stated wave window 07:13:43Z-07:15:04Z; git46 is the last allocated flip at 07:14:31Z, 48 s after the first and 33 s before the window's stated end. Position inside the allocated subset is evidence; position inside the full 25 is not, because 8 flips are unallocated (E8). The same 25-vs-17 gap is the reason wave34's git46 rank split 7th of 16 allocated vs 11th of 25 in-chain (`studies/git46-wave34-landing-1212.md`, 2026-12-12) — here the split is total, because the git column is missing entirely.

3. **READY->LANDED latency is not decidable in this clone.** The READY second is NIC (E3) and the landed commit is NIC (E4), so there is no lower bound at all; the only license the tiers give is an upper bound of 1235 s (filed -> hub done) if READY was posted after filing. No point value, no bracket with a lower bound, and no "READY wait" is written. The gate legs remain reconstructable as a required proof set (`superleader/land_gate.py:110-159`, 2026-12-09) but not observable after the fact — the same verdict the wave29 and wave38 predecessors reached.

4. **First-try / FIX-rounds and brief-404 are tier-B negatives, not PASSes.** The brief flags no FIX and no brief-404 for git46 in this wave; the mirror-lag pool (fill16b/fill23b claimed-stuck BURST brief-404) and the git15 todo row are other rows, evidence only `(brief)`; no separate blocked-row note is allocated to git46, unlike git13/git28/git29 `(brief)`. The landed row's file has no commit history in this clone to count landings. Decidable form: "no FIX stated, no mirror lag stated, no landing commit observable" (E7). "`git46 landed first-try, PASS`" would overstate all three halves.

5. **Denominators must travel, and here they must be stated as missing.** git46 is 17th of 17 allocated (E8) and 17th-25th of the stated 25 (E8); the git column is absent. A bare "17th of the wave" would be wrong by up to 8 positions; a bare "verified landing" would be wrong by an entire evidence tier. Every position and identity claim in this study is printed with its clock and denominator or marked NIC.

6. **Refill timing is fully observed at both ends.** Done `(brief)` 07:14:31Z -> probe OPEN=0 `(brief)` 07:20:09Z is 338 s; done -> this fill17b row filed (row-id clock) 07:21:08Z is 407 s; probe -> refill is 59 s (E10). What remains unobserved is only the mechanism between landing and probe. The git15 row named in this brief (todo, FIX closed on fleet main `3adb381`, orchestrator resume pending engine, evidence only `(brief)`) and the HELP-blocked 7 are evidence-only here, untouched, as are the ~20 READY rows still awaiting verdicts cited at the 07:20:09Z freeze.

## Prior work read (fleet first, cited not duplicated)

1. Same seat, previous cycle — `studies/git46-wave38-landing-1212.md` (2026-12-12): the landed row audited there is the row that produced that study, and its two-clock method, tier discipline and bracket form for READY->LANDED are reused here; this study applies the same discipline to wave39, where the git column is absent instead of merely split.
2. Wave29 seat audit — `studies/git39-wave29-landing-1212.md` (2026-12-12): the "position stated 'of enumerated, never of the full wave'" rule and the PASS-ID-by-identity method are reused verbatim in substance; here PASS-ID is unavailable, so the study states NIC instead of inventing identity.
3. Land gate — `superleader/land_gate.py:110-159` (2026-12-09): newest READY decides, sha prefix-match, SEEN in window, no later FIX. The required proof set the lander mirrors; reconstructed here as a shape, never claimed as observed.
4. Fleet waiting reader — `superleader/fleet_waiting.py:78-84` (2026-12-08): newest-note READY older than 30 min default. Cited as the shape of the waiting-row leg, not as an observed stamp for this row.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:5-6`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill17b brief (allocation done seconds, 25-flip wave window, 07:20:09Z probe OPEN=0, other-open-rows notes) | 2026-12-12 | row `t_261212072108d35b39` `(brief)` | tool (60d) | E6, E8, E10 inputs; wave table hub column; labelled brief-supplied throughout |
| 2 | This run's git probe at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (ref/commit search returning zero for the row id and for `wave39-landing-1212`; slug absence; local freeze 2026-12-12T09:16:19Z) | 2026-12-12 | measured this run | tool (60d) | Finding 1; E4/E5/E9 = NIC; tier grading |
| 3 | Landed row's own predecessor audit (same seat, previous cycle) | 2026-12-12 | `studies/git46-wave38-landing-1212.md` (commit `085d5c1ba78698bc93311d5ec6c879079b51d89b`) | tool (60d) | E1 context; tier discipline; wave34 rank-split comparison |
| 4 | Wave29 seat audit (denominator rule, PASS-ID method) | 2026-12-12 | `studies/git39-wave29-landing-1212.md` | tool (60d) | Finding 2/5; "of enumerated, never of the full wave" |
| 5 | Land gate (the proof set a lander mirrors) | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | E2, E3, E7 rule forms; Finding 3 |
| 6 | Fleet waiting reader (waiting-row leg shape) | 2026-12-08 | `superleader/fleet_waiting.py:78-84` | tool (60d) | E2/E3 leg forms |
| 7 | Study freshness checker spec | 2026-12-10 | `tools/study_freshness_check.py:5-6` | tool (60d) | Age classes; dated tally |

In-threshold dated sources: 7 (rows 1-7). Proven math, any age (not counted): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled M+B and never pairs identity; a rank inside a subset orders only that subset and its denominator travels with it; mean spacing is span divided by (n-1) gaps — each applied with its inputs shown.

## Ranked conclusion (evidence standards for waves whose clone is older than the wave; winner first)

Criteria (each scored 1-5, 5 best): **C1** completeness (decides the claim inside the full wave) x0.35 · **C2** decidability (a reader can recompute the claim from cited instants) x0.25 · **C3** cost (5 = cheapest, leader-side practice) x0.15 · **C4** attribution (stamps survive for the next timeline) x0.15 · **C5** gate safety (no land-gate semantics weakened) x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.15) | C4 (0.15) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Lander publishes a two-clock ledger at wave close: every flip (seat, row id, hub done second, LANDED sha, git committer stamp), position and lag become sorts and subtractions** | 5 | 5 | 2 | 5 | 5 | **4.55** |
| 2 | B. Dual-clock citation from surviving records (both clocks + lag range + denominator) — the strongest form available today; here unavailable because the git column is missing, so the study states NIC instead | 2 | 3 | 5 | 3 | 5 | **3.20** |
| 3 | C. Single-clock hub-only claims with denominator and freeze stamp | 2 | 3 | 5 | 2 | 5 | **3.00** |
| 4 | D. Bare rank or "verified landing" label from memory, no clock, denominator or tier | 1 | 1 | 5 | 1 | 2 | **1.70** |

Totals recomputed this run (A 1.75+1.25+0.30+0.75+0.50 = 4.55; B 0.70+0.75+0.75+0.45+0.50 = 3.20; C 0.70+0.75+0.75+0.30+0.50 = 3.00; D 0.35+0.25+0.75+0.15+0.20 = 1.70).

### Winner (first = do first)

**Option A — publish the two-clock ledger at wave close, so "Nth of the wave", commit-to-flip lag and squash identity are sorts and subtractions, not reconstructions, and a clone taken after the wave can still replay them.** Findings 1 and 2 are the evidence: here the clone is 41 min newer than the wave and still lacks every landed commit and every LANDED sha, so dual-clock citation (Option B) degrades to NIC/NIC and a single-clock hub claim (Option C) is the best available, capped at 17th of 17 allocated. Option A removes that undecidability at its source for the price of one note per wave. Until A exists, C is the correct interim form (this study uses it at every position and latency claim, with the denominator and the tier printed).

| Step | Action | Check that proves it |
|---|---|---|
| W1 Ledger | lander/leader practice: each wave-close note lists all flips with seat, row id, hub done second, LANDED sha and git committer stamp | ledger completeness = flips listed / flips in window = 1.0 at the next wave census; both-clock order agreement printed, not asserted; LANDED sha present for every flip |
| W2 Cite | until W1 exists, position claims cite clock + rank + denominator and identity claims cite M or NIC, never a bare "verified" | every wave-position claim in studies carries its clock and denominator or a ledger reference; no claim prints PASS-ID without a reachable commit |
| W3 Stamp | close-out note per landed row keeps SEEN/READY instants and the burst-tip sha beside the landed sha | stamp completeness = 1.0 over landed rows; READY->LANDED becomes a subtraction and E7-style negatives become decidable |

### Measurable check (recipe-level)

At the first wave close after adopting A: (1) the ledger lists 25/25 flips for a 25-row wave (completeness printed, not asserted); (2) git46-class claims recompute from the ledger by sorting on each clock — if the two orders ever disagree, the disagreement is itself the finding and single-clock ranks are withdrawn until explained; (3) hub-minus-git lag per flip is printed (this wave none available, which is the finding), so a missing git column is a number on record rather than a reconstruction twenty-one studies deep; (4) every flip carries a LANDED sha, so squash equivalence becomes an identity check instead of a NIC.

## Risks and open questions

- Hub done seconds, the probe and the first/last-flip labels are brief-stated (2026-12-12) with no board artefact in this clone; a study with board access should re-verify the full 25-flip list before any exact full-wave hub rank for git46 is quoted anywhere without its denominator — this study's 17th-of-17-allocated rests on the brief's 17-row allocation plus arithmetic, not on board access, and no full-wave rank is claimed.
- Git identity for this wave is NIC in a clone taken 41 min after the wave; either the lander writes to a ref this clone does not carry, or the commits are not merged yet. Neither cause is claimed; a builder with board/lander access should record which, and the ledger (Option A) would make the question moot.
- READY->LANDED is not decidable here at all (no lower bound); if a READY in fact named the landed sha, a point value would be the correct form for that row. Either way the stamp itself is NIC here and no value is written.
- The ~20 READY rows still awaiting verdicts, the fill16b/fill23b claimed-stuck BURST brief-404 pool, the git15 todo row (FIX closed on fleet main `3adb381`, orchestrator resume pending engine) and the HELP-blocked 7 are cited at the 07:20:09Z freeze only; none is touched or upgraded by this study.
- This row changes no code (FILES = this study only); W1-W3 are leader-side practice plus a follow-up builder row if the ledger is to be mechanical.

## FILES

studies/git46-wave39-landing-1212.md (new, this file only)

## CHECK output

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave39-landing-1212.md` (must be at least 5) — to be filled by checker sub-agent.
CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave39-landing-1212.md` (must exit 0) — to be filled by checker sub-agent.
CHECK (suite): `python3 -m pytest -q` — to be filled by checker sub-agent.
READY: branch `burst/t_261212072108d35b39`, HEAD at study freeze `09c6b5746f7388368b95042cf9bb617c14c87364`; this study's own commit sha is the commit carrying this file (see `git log -1 -- studies/git46-wave39-landing-1212.md`).