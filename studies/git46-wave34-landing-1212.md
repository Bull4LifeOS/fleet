# Wave-34 landing at hub 05:13:55Z-05:14:52Z: git46's own row is 7th of 16 allocated on both clocks, 11th of 25 in the git chain — order identical, lag 207 s, no FIX stated

Slug: `git46-wave34-landing-1212` · Date: 2026-12-12 · Seat: git46 · Row (this study): `t_2612120521236e8736` (fill16b, cycle143) · Landed row audited: `t_26121204311792bb7e` (fill22, cycle138)

FILES: studies/git46-wave34-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, in the file before its other content — this row is a study row, so the note lives on its only file)

- ASKS: one new file `studies/git46-wave34-landing-1212.md` for seat git46: the audit trail of its just-landed row `t_26121204311792bb7e`, hub done 2026-12-12T05:14:20Z `(brief)`, inside the 25-row burst_lander wave done 2026-12-12T05:13:55Z-05:14:52Z `(brief)` that zeroed the sixteen seats allocated below and was probed OPEN=0 at 2026-12-12T05:20:55Z `(brief)`; the row's note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at) graded leg by leg; READY->LANDED latency stated only as far as the surviving clocks allow; first-try vs FIX rounds; brief-404/mirror lag if any; evidence table with row ids + note timestamps, at least 5 dated sources, a ranked conclusion (first = do first), stated freeze times, `git status` showing only this file, READY note with branch/sha + CHECK output. Stand-down first if the same file landed first from another row.
- BEST: reuse-after-audit, study only. The anchors are in this clone: the landed study this seat produced last cycle (`studies/git46-wave32-landing-1212.md`, 2026-12-12, landed commit `a12b573f281bf345b0005e77add17a2e69f4b871` — the exact commit audited below), the gate a lander mirrors (`superleader/land_gate.py:110-159`, 2026-12-09), and this run's replay of the whole 25-commit wave-34 git chain against the brief's 16-allocation hub seconds. No new tool; the ranked recipe names the cheapest evidence standard that makes the next wave's position claims decidable on both clocks.
- DATA: measured this run, 2026-12-12, HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43`, branch `burst/t_2612120521236e8736`, local freeze 2026-12-12T05:56:19Z (`date -u` this run). Stand-down probe: `studies/git46-wave34-landing-1212.md` absent, brief CHECK red first (`grep` exit 2), no wave34 study for any seat in the tree — no same-file landing, so this row proceeds. Hub instants (done seconds, the 05:20:55Z probe OPEN=0, the 35 READY rows awaiting verdicts) are brief-supplied and labelled `(brief)` wherever used; no board database is in this clone, so SEEN/READY/FIX note seconds for the landed row are NIC (not in clone), never invented. Reference date 2026-12-12; thresholds tool/model/api 60 days, method 2 years (`tools/study_freshness_check.py:5-6`).
- PLAN: (1) stand-down + slug probe (done); (2) verify the landed commit `a12b573` and its squash equivalence by blob identity + diff to HEAD (done); (3) replay the 25-commit chain and the 16 allocated hub seconds on both clocks, resolving each row id to its single landed commit and checking order, gaps and lags with stdlib `datetime` (done); (4) identify the 9 unallocated commits inside the chain and grade what they do to git46's rank; (5) rank the evidence standards for wave-position and latency claims; (6) checker sub-agent re-runs the brief CHECK, the freshness check and `python3 -m pytest -q`, holding each done-when line against the file.
- DONE-10/10: slug shown free before writing (CHECK red first, exit 2); evidence table separates git-measured, brief-supplied and NIC legs with freeze times named; every computed number shows its inputs; at least 5 dated sources inside thresholds (brief `grep -cE` at least 5 and freshness exit 0); ranked recipe with named winner, first step first and a measurable check; `git status` (committed diff) shows only `studies/git46-wave34-landing-1212.md` added — the harness `opencode.json` edit is left unstaged and uncommitted, per the wave32 precedent (`studies/git46-wave32-landing-1212.md:13`); READY line carries branch + a real sha; full suite green with its last line quoted.

## Question

git46's fill22 row `t_26121204311792bb7e` is brief-stated done at 2026-12-12T05:14:20Z `(brief)`, in the 25-row wave 2026-12-12T05:13:55Z-05:14:52Z `(brief)` that zeroed the 16 allocated seats and was probed OPEN=0 at 2026-12-12T05:20:55Z `(brief)`. **What does this seat's own chain — filed, landed commit, hub flip, zero-at-probe, refilled by this fill16b row — actually show on each clock, what is the strongest position and latency claim the surviving evidence supports, and is there a FIX round or a brief-404/mirror lag in it?**

## Evidence boundary (read before the tables)

- **In this clone (git-verified this run, 2026-12-12):** landed commit `a12b573f281bf345b0005e77add17a2e69f4b871` (committer 2026-12-12T00:10:53-05:00 = 2026-12-12T05:10:53Z, converted this run), subject naming seat git46 + row `t_26121204311792bb7e`, 1 file +161 (`studies/git46-wave32-landing-1212.md`), parent `11a0f534c10b` (git16's commit); the linear 25-commit chain `7d7ea9b3ccab..4f6b3fa42f82` (parent-link checked this run, 25 commits, no break, first parent `f4ea304727ec`); blob of the landed file at `a12b573` and at HEAD both `13cb4e68e7fbe794bc8f9ea0ab608dce28efb29b`; `studies/` holding 345 entries at the local freeze (counted this run).
- **Brief-supplied only (tier B, no board artefact in this clone):** every hub done second in the allocation table (git46: 2026-12-12T05:14:20Z), the wave window and its "25 flips" count, the first-flip label (git43 first at 05:13:55Z) and last-flip label (git49 last at 05:14:52Z), the leader probe 2026-12-12T05:20:55Z with OPEN=0 for the 16 seats, the 35 READY rows awaiting verdicts at the same brief freeze, and the git15 note (re-offered todo by site 05:13:35Z, pause ask stands; FIX closed on fleet main `3adb381` — evidence only, untouched here; the HELP-blocked 7 rows likewise untouched). Each is labelled `(brief)` at every use.
- **Row-id clock (convention, stated):** a row id `t_YYMMDDHHMMSS...` encodes its filing instant. Filed instants derived this way are labelled "row-id clock" and never presented as board stamps. Tiers: M = measured in git/code this run; B = brief/hub-stated, not re-measurable in clone; NIC = not in clone.
- **Freeze times:** hub wave/probe state frozen as brief-stated in this fill16b brief (probe 2026-12-12T05:20:55Z `(brief)`); local facts (slug absence, commits, blobs, `studies/` count) frozen at 2026-12-12T05:56:19Z at HEAD `7b37e40`, whose committer stamp is 2026-12-12T00:52:54-05:00 = 2026-12-12T05:52:54Z.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_26121204311792bb7e` filed | 2026-12-12T04:31:17Z | Row-id clock | Filing instant inside the clone's own convention | Any hub claim/SEEN stamp |
| E2 | Claim / SEEN note seconds for this row | not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`) | Nothing alone — a required gate-input shape, not evidence it occurred | That a checker saw the work, or when |
| E3 | READY note (at/by/sha) for this row | second, author and burst-tip sha not in clone | NIC (form: M, `superleader/land_gate.py:113-115`) | Nothing alone in clone | READY->LANDED latency as a stamp; see Finding 3 for the honest bracket |
| E4 | Landed commit `a12b573f281b`, 1 file +161, parent `11a0f534` | committer 2026-12-12T05:10:53Z | M (`git show` this run) | The row's work landed as exactly its allocated file; identity PASS-ID | Any hub note said READY/SEEN — git carries no notes |
| E5 | Squash equivalence: blob at `a12b573` == blob at HEAD (`13cb4e68e7fb...`, both sides); `git diff a12b573..HEAD -- studies/git46-wave32-landing-1212.md` = 0 lines; `a12b573` is an ancestor of HEAD; exactly 1 commit in `git log --all -- <file>` | replayed 2026-12-12 | M (blob ids this run) | Landed content survived unchanged onto this HEAD; the lander's squash, whatever the burst tip was, carried this exact file | Equality with the pre-squash burst tip — that branch is deleted, so the original tip is not re-checkable from this clone (limit stated, per `studies/git26-r3journey-landing-1212.md`, 2026-12-12) |
| E6 | Hub LANDED flip for this row (done_at) | 2026-12-12T05:14:20Z | B `(brief)` | Position in the wave (table below); apparent lag vs E4 is 207 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| E7 | FIX after READY (K05 hold); brief-404/mirror lag | no FIX second in clone; brief flags no FIX for git46 and no brief-404 for this row (its git15 note is a separate row, FIX closed on main `3adb381` `(brief)`; git41's blocked row likewise separate `(brief)`) | NIC occurrence / B negative | A hold condition that did not fire in any surviving record; this fill16b brief was readable, and the subject row's file reached git (E4/E5), so no mirror lag is observable for git46 in this clone | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS. First-try is therefore B-grade, and the single landed commit for the file (M, E5) is the M-grade part |
| E8 | Wave position, hub clock | 7th of the 16 allocated done seconds; 25 s after the first allocated flip (05:13:55Z), 32 s before the last allocated flip (05:14:52Z) | B seconds, arithmetic this run | Position inside the enumerated allocation, denominator attached | Exact rank in the full 25 — the 9 unallocated flips' hub seconds are not in the brief (Finding 4) |
| E9 | Wave position, git clock | 7th of the 16 allocated in git committer order; 11th commit of the linear 25-commit chain `7d7ea9b..4f6b3fa` (05:09:36Z-05:12:04Z converted) | M (replayed this run) | Position inside the git chain, denominator attached | That the git chain and the hub wave are the same 25 flips — strongly suggested by Finding 4 (both ends agree), still an inference across tiers |
| E10 | Refill: this fill16b row `t_2612120521236e8736` filed | 2026-12-12T05:21:23Z | Row-id clock | The refill that ends this zero episode; probe-to-refill = 28 s (05:21:23 - 05:20:55), done-to-refill = 423 s (05:21:23 - 05:14:20) | The mechanism between landing and probe — no holding for git46 is readable in this clone, and none is claimed |

Read strictly: E4+E5 are PASS-ID for the landed row. E2, E3 and the occurrence half of E7 are NIC as events in this clone, reconstructable only as the gate's required proof set (`superleader/land_gate.py:110-159`, 2026-12-09). E6 is the only landing-second evidence and it is tier B. Any sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> landed commit (E4) | 04:31:17Z -> 05:10:53Z | 2376 | Row-id clock to M |
| Landed commit (E4) -> hub done (E6) | 05:10:53Z -> 05:14:20Z | 207 | M to B |
| Filed (E1) -> hub done (E6) | 04:31:17Z -> 05:14:20Z | 2583 | Row-id clock to B |
| Hub done (E6) -> probe OPEN=0 | 05:14:20Z -> 05:20:55Z | 395 | B to B |
| Hub done (E6) -> refill filed (E10) | 05:14:20Z -> 05:21:23Z | 423 | B to row-id clock |
| READY -> LANDED | READY second NIC (E3) | **not decidable as a stamp**; bracket in Finding 3 | — |

## Wave table — all 16 allocated done seconds (tier B) with their git committer stamps (tier M)

Computed 2026-12-12 from the brief allocation and one `git log` subject replay per row. Every allocated row resolves to exactly one landed commit whose subject names that row id (16/16, this run). The hub order and the git order are identical for all 16 (no inversions, this run); the hub-minus-git lag falls from 259 s at position 1 to 168 s at position 16, in steps (git46: 207 s). Chain position is the commit's place in the full linear 25-commit chain (Finding 4).

| Pos (of 16) | Seat | Hub done (B) | Git commit (M, UTC) | Chain pos (of 25) | Hub-git lag (s) |
|---|---|---|---|---|---|
| 1 | git43 | 2026-12-12T05:13:55Z | 05:09:36Z `7d7ea9b3ccab` | 1 | 259 |
| 2 | git44 | 2026-12-12T05:14:06Z | 05:10:36Z `263e872a08df` | 5 | 210 |
| 3 | git14 | 2026-12-12T05:14:09Z | 05:10:41Z `c51e579aaf9f` | 6 | 208 |
| 4 | git48 | 2026-12-12T05:14:11Z | 05:10:43Z `34d25e5f732e` | 7 | 208 |
| 5 | git42 | 2026-12-12T05:14:13Z | 05:10:45Z `18b72065c127` | 8 | 208 |
| 6 | git16 | 2026-12-12T05:14:18Z | 05:10:50Z `11a0f534c10b` | 10 | 208 |
| 7 | **git46 (this row)** | **2026-12-12T05:14:20Z** | **05:10:53Z `a12b573f281b`** | **11** | **207** |
| 8 | git47 | 2026-12-12T05:14:25Z | 05:10:58Z `378c0a9e5a27` | 13 | 207 |
| 9 | git50 | 2026-12-12T05:14:28Z | 05:11:01Z `6c04e9eb249d` | 14 | 207 |
| 10 | git37 | 2026-12-12T05:14:32Z | 05:11:18Z `61459a3c7d16` | 16 | 194 |
| 11 | git36 | 2026-12-12T05:14:34Z | 05:11:21Z `fee45e206523` | 17 | 193 |
| 12 | git38 | 2026-12-12T05:14:37Z | 05:11:23Z `cb972cfde3cf` | 18 | 194 |
| 13 | git45 | 2026-12-12T05:14:41Z | 05:11:43Z `f9b5843a3620` | 20 | 178 |
| 14 | git33 | 2026-12-12T05:14:46Z | 05:11:51Z `060ee118768b` | 22 | 175 |
| 15 | git41 | 2026-12-12T05:14:48Z | 05:11:54Z `1c48d82adb93` | 23 | 174 |
| 16 | git49 | 2026-12-12T05:14:52Z | 05:12:04Z `4f6b3fa42f82` | 25 | 168 |

Allocated hub span: 57 s (05:13:55Z-05:14:52Z), 15 gaps summing to 57 (mean 57/15 = 3.8 s, computed this run) — the same 57 s as the brief's full 25-flip window, because the allocation's first and last seconds are the brief's first/last labels (git43, git49). Allocated git span: 148 s (05:09:36Z-05:12:04Z) — also the full chain's span, for the same reason. The lag therefore drifts *down* 259 s -> 168 s across the wave (allocated git gaps average wider than hub gaps, because unallocated commits sit between allocated ones in git time), the mirror image of wave32's upward drift (`studies/git46-wave32-landing-1212.md:83`, 2026-12-12); no order inversion anywhere.

## Findings

1. **Git identity for the landed row is clean, single-file and squash-verified.** Commit `a12b573f281b` (2026-12-12T05:10:53Z, tier M) resolves, is an ancestor of HEAD `7b37e40`, names row `t_26121204311792bb7e` in its subject, adds only `studies/git46-wave32-landing-1212.md` (+161), and its blob is byte-identical to HEAD's (blob `13cb4e68e7fbe794bc8f9ea0ab608dce28efb29b`, zero-line diff, E5). No wrong-SHA land hides in this row. The limit travels with the claim: the deleted burst branch means equality with the pre-squash tip is not re-checkable here.
2. **The two clocks keep the same order for all 16 allocated rows.** Hub done seconds `(brief)` and git committer stamps (M) sort identically, 16/16 with no inversion (this run); git46 is 7th on both clocks inside the allocation (E8, E9). Position is therefore evidence on either clock — but a rank quoted without its clock and denominator is still wrong by construction, because the full-wave denominator here is 25 (Finding 4), not 16.
3. **READY->LANDED latency is a bracket, not a stamp.** The READY second is NIC (E3). What the tiers license: filed->done is 2583 s, so a READY posted after filing gives READY->LANDED <= 2583 s; and under the fleet's squash reading (READY names the burst tip, the lander mints the landed sha — cited in the predecessor study `studies/git46-wave32-landing-1212.md:89`, 2026-12-12), the READY preceded the landed commit at 05:10:53Z, so READY->hub-done > 207 s. The honest form is 207 s < READY->LANDED <= 2583 s (conditional on that squash reading, stated).
4. **The 9 unallocated flips sit throughout the chain, 4 of them before git46 — this wave's extra commits move git46's rank more than wave32's did.** The linear chain `7d7ea9b..4f6b3fa` holds exactly 25 commits (parent-link checked, no break, first parent `f4ea304`, this run): the 16 allocated rows plus, before git46, git3's wave33 study `ee878194aab1` (chain position 2), git11's PLAN commit `33b6915e33e5` (position 3), git6's wave33 study `09fc1e449cd9` (position 4) and git1's wave33 study `6cc55768cf68` (position 9); and after git46, git2's wave33 study `7943344d742e` (position 12), git5's wave33 study `b3991b916746` (position 15), git8's PLAN commit `c40b384dff86` (position 19), git10's PLAN commit `eb4fa29ccaf1` (position 21) and git7's PLAN commit `e205d1974857` (position 24), all git-stamped 05:10:23Z-05:11:57Z. Inference, labelled as such: if these 9 commits are the brief's other 9 hub flips (25 landed `(brief)` over the same 05:13:55Z-05:14:52Z window), their hub seconds lie inside that window; git46's full-chain git rank is then a measured 11th of 25, and its full-wave hub rank would be 11th of 25 only if hub order preserved git order for the extras too — true 16/16 inside the allocation (Finding 2), unmeasured for the extras. Both ends agree across tiers — the chain starts at git43 and ends at git49, exactly the brief's first/last labels — which is what makes the inference strong; no hub second for the 9 extras is invented here.
5. **First-try at landing grade, FIX rounds and brief-404 NIC.** The landed row's file has exactly one commit in `git log --all` history (this run), and the brief flags no FIX and no brief-404 for git46 in this wave (its only FIX mention is the separate git15 row, FIX closed `(brief)`; git41's blocked row is likewise a separate row `(brief)`). So: no FIX round and no mirror lag is stated for git46 (tier B negative) and exactly one landing commit exists (tier M). "`git46 landed first-try, PASS`" would overstate both halves; "one landed commit, no FIX stated" is the decidable form (E7).
6. **The refill lag is short and observed at both ends.** Done `(brief)` 05:14:20Z -> probe OPEN=0 `(brief)` 05:20:55Z is 395 s; done -> this fill16b row filed (row-id clock) 05:21:23Z is 423 s; probe -> refill is 28 s (E10). What remains unobserved is only the mechanism between landing and probe. The 35 READY rows awaiting verdicts `(brief)` are cited at this brief's freeze only; this study neither lands nor judges them, and the git15 row named in its brief is evidence-only here, untouched.

## Prior work read (fleet first, cited not duplicated)

1. Same seat, previous cycle — `studies/git46-wave32-landing-1212.md` (2026-12-12): the landed row audited here is exactly the row that produced that study, and its two-clock method, tier discipline and bracket form for READY->LANDED are reused here verbatim; this study replays the method on wave34 instead of re-deriving it.
2. Sibling wave33 seat audit — `studies/git5-wave33-landing-1212.md` (2026-12-12): the same wave family one cycle later (its commit `b3991b916746` is one of this wave's 9 unallocated chain commits, Finding 4).
3. Squash-blob method — `studies/git26-r3journey-landing-1212.md` (2026-12-12): blob identity + zero diff proves landed content == HEAD, never equality with the deleted burst tip. Used verbatim at E5.
4. Land gate — `superleader/land_gate.py:110-159` (2026-12-09): newest READY decides, sha prefix-match, SEEN in window, no later FIX. The required proof set the lander mirrors; reconstructed here, never claimed as observed.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:5-6`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill16b brief (allocation done seconds, 25-flip wave window, 05:20:55Z probe OPEN=0, 35 READY awaiting verdicts, git15 `3adb381` note) | 2026-12-12 | row `t_2612120521236e8736` `(brief)` | tool (60d) | E6, E8, E10 inputs; wave table hub column; labelled brief-supplied throughout |
| 2 | This run's git replay at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (25-commit chain, per-row subject replay, blob identity, ancestor checks; local freeze 2026-12-12T05:56:19Z) | 2026-12-12 | measured this run | tool (60d) | E4, E5, E9; wave table git column; lags and gaps |
| 3 | Landed row's own study (same seat, previous cycle) | 2026-12-12 | `studies/git46-wave32-landing-1212.md` (commit `a12b573f281bf345b0005e77add17a2e69f4b871`) | tool (60d) | E1 context; Finding 3 squash-reading citation at its line 89; predecessor lag form at its line 83 |
| 4 | Sibling wave33 seat audit (git5, same landing wave family) | 2026-12-12 | `studies/git5-wave33-landing-1212.md` (commit `b3991b916746...`) | tool (60d) | Finding 4 unallocated-commit identification |
| 5 | Squash-blob verification method (fill21 study) | 2026-12-12 | `studies/git26-r3journey-landing-1212.md` | tool (60d) | E5 method and its stated limit |
| 6 | Land gate (the proof set a lander mirrors) | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | E2, E3, E7 rule forms; Finding 3 reading |
| 7 | Study freshness checker spec | 2026-12-10 | `tools/study_freshness_check.py:5-6` | tool (60d) | Age classes; dated tally |

In-threshold dated sources: 7 (rows 1-7). Proven math, any age (not counted): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled M+B and never pairs identity; a rank inside a subset orders only that subset, and its denominator travels with it; mean spacing is span divided by (n-1) gaps — each applied with its inputs shown.

## Ranked conclusion (evidence standards for wave-position and latency claims; winner first)

Criteria (each scored 1-5, 5 best): **C1** completeness (decides the claim inside the full wave) x0.35 · **C2** decidability (a reader can recompute the claim from cited instants) x0.25 · **C3** cost (5 = cheapest, leader-side practice) x0.15 · **C4** attribution (stamps survive for the next timeline) x0.15 · **C5** gate safety (no land-gate semantics weakened) x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.15) | C4 (0.15) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Two-clock wave ledger: at each wave close the lander/leader note lists every flip (seat, row id, hub done second, landed sha, git committer stamp); position and lag claims sort that list on both clocks** | 5 | 5 | 2 | 5 | 5 | **4.55** |
| 2 | B. Dual-clock citation from surviving records (both clocks + lag range + denominator) — the strongest form available today, used in this study | 3 | 4 | 5 | 3 | 5 | **3.75** |
| 3 | C. Single-clock rank with denominator (hub seconds only, e.g. "7th of 16 allocated") | 2 | 3 | 5 | 2 | 5 | **3.00** |
| 4 | D. Bare rank or "first-try landed" label from memory, no clock or denominator cited | 1 | 1 | 5 | 1 | 2 | **1.70** |

Totals recomputed this run (each row: sum of score x weight; A 1.75+1.25+0.30+0.75+0.50 = 4.55; B 1.05+1.00+0.75+0.45+0.50 = 3.75; C 0.70+0.75+0.75+0.30+0.50 = 3.00; D 0.35+0.25+0.75+0.15+0.20 = 1.70).

### Winner (first = do first)

**Option A — publish the two-clock ledger at wave close, so "Nth of the wave" and commit-to-flip lag are sorts and subtractions, not reconstructions.** Findings 2 and 4 are the evidence: the surviving records already agree on order (16/16, no inversions) and both wave ends match across tiers, yet this wave's 9 extra commits sit throughout the chain, 4 of them before git46, so its citable rank splits into 7th of 16 allocated (both clocks) vs 11th of 25 in the git chain (hub rank for the extras unmeasured) — exactly the ambiguity a one-note ledger removes. Option B is the correct interim citation form (this study uses it at every position and latency claim) and ranks second for exactly that reason; Option A removes the undecidability at its source for the price of one note per wave.

| Step | Action | Check that proves it |
|---|---|---|
| W1 Ledger | lander/leader practice: each wave-close note lists all flips with seat, row id, hub done second, landed sha and git committer stamp | ledger completeness = flips listed / flips in window = 1.0 at the next wave census; both-clock order agreement printed, not asserted |
| W2 Cite | until W1 exists, position claims cite clock + rank + denominator (form B), latency claims cite the bracket form of Finding 3 | every wave-position claim in studies carries its clock and denominator or a ledger reference |
| W3 Stamp | close-out note per landed row keeps SEEN/READY instants and the burst-tip sha beside the landed sha | stamp completeness = 1.0 over landed rows; READY->LANDED becomes a subtraction and E7-style negatives become decidable |

### Measurable check (recipe-level)

At the first wave close after adopting A: (1) the ledger lists 25/25 flips for a 25-row wave (completeness printed, not asserted); (2) git46-class claims recompute from the ledger by sorting on each clock — if the two orders ever disagree, the disagreement is itself the finding and single-clock ranks are withdrawn until explained; (3) hub-minus-git lag per flip is printed (this wave: allocated lags 168-259 s, drifting down across the wave), so a drift like that one is a number on record rather than a reconstruction sixteen studies deep.

## Risks and open questions

- Hub done seconds, the probe and the first/last-flip labels are brief-stated (2026-12-12) with no board artefact in this clone; a study with board access should re-verify the full 25-flip list — starting with whether the 9 unallocated commits (Finding 4) are the brief's other 9 flips, and their hub seconds — before any exact full-wave hub rank for git46 is quoted anywhere without its denominator.
- The READY->LANDED bracket (Finding 3) is conditional on the fleet's squash reading of READY vs landed sha; if a READY in fact named the landed sha, the upper form (<=207 s style) is the correct one for that row. Either way the stamp itself is NIC here and the bracket, not a point value, is the citable form.
- The lag drift 259 s -> 168 s across the wave (allocated hub gaps averaging 3.8 s vs allocated git gaps averaging 9.87 s, the wider git gaps absorbing the 9 unallocated commits' stamps) is measured; its cause (queue pacing, batching, clock handling in the flip recorder) is not decidable from instants alone and no cause is claimed.
- Sibling fill16b studies own their seats' chains (the other 15 allocations in this same brief); this file neither duplicates nor re-times them beyond the shared wave table, whose hub column is exactly the brief's allocation, sorted this run.
- This row changes no code (FILES = this study only); W1-W3 are leader-side practice plus a follow-up builder row if the ledger is to be mechanical.

## FILES

studies/git46-wave34-landing-1212.md (new, this file only)

## CHECK output

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave34-landing-1212.md` (must be at least 5) — actual output this run (2026-12-12, checker sub-agent): `50`, exit 0; parent re-run after this CHECK-section edit: `50`, exit 0
CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave34-landing-1212.md --today 2026-12-12` (must exit 0) — actual output: `studies/git46-wave34-landing-1212.md: dated=9 oldest=2026-12-09 reference=2026-12-12`, exit 0
CHECK (suite): `python3 -m pytest -q` — actual last line this run (2026-12-12, checker sub-agent): `5069 passed, 4 skipped, 309 xfailed in 186.20s (0:03:06)`, exit 0. A docs-only file cannot change code results; the parent re-ran the brief CHECK + freshness after this edit (no code path touched).
READY: branch `burst/t_2612120521236e8736`, HEAD at study freeze `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43`; this study's own commit sha is the commit carrying this file (see `git log -1 -- studies/git46-wave34-landing-1212.md`).
