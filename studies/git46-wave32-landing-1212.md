# Wave-32 landing at hub 04:27:31Z: git46's own row is 17th of 22 allocated on the hub clock, 20th of 25 on the git clock — order identical, lag 159 s, no FIX stated

Slug: `git46-wave32-landing-1212` · Date: 2026-12-12 · Seat: git46 · Row (this study): `t_26121204311792bb7e` (fill22, cycle138) · Landed row audited: `t_26121203411518712e` (fill24b, cycle133)

FILES: studies/git46-wave32-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, in the file before its other content — this row is a study row, so the note lives on its only file)

- ASKS: one new file `studies/git46-wave32-landing-1212.md` for seat git46: the audit trail of its just-landed row `t_26121203411518712e`, hub done 2026-12-12T04:27:31Z `(brief)`, inside the 25-row burst_lander wave done 2026-12-12T04:26:47Z-04:27:41Z `(brief)` that zeroed the twenty-two seats allocated below and was probed OPEN=0 at 2026-12-12T04:30:34Z `(brief)`; the row's note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at) graded leg by leg; READY->LANDED latency stated only as far as the surviving clocks allow; first-try vs FIX rounds; brief-404/mirror lag if any; evidence table with row ids + note timestamps, at least 5 dated sources, a ranked conclusion (first = do first), stated freeze times, `git status` showing only this file, READY note with branch/sha + CHECK output. Stand-down first if the same file landed first from another row.
- BEST: reuse-after-audit, study only. The anchors are in this clone: the landed study this seat produced last cycle (`studies/git46-wave29-landing-1212.md`, 2026-12-12, landed commit `e762be171e6bf1b5a156fe7b5c88acc33590b1af` — the exact commit audited below), the gate a lander mirrors (`superleader/land_gate.py:110-159`, 2026-12-09), and this run's replay of the whole 25-commit wave-32 git chain against the brief's 22-allocation hub seconds. No new tool; the ranked recipe names the cheapest evidence standard that makes the next wave's position claims decidable on both clocks.
- DATA: measured this run, 2026-12-12, HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27`, branch `burst/t_26121204311792bb7e`, local freeze 2026-12-12T04:56:33Z (`date -u` this run). Stand-down probe: `studies/git46-wave32-landing-1212.md` absent, brief CHECK red first (`grep` exit 2), no wave32 study for any seat in the tree — no same-file landing, so this row proceeds. Hub instants (done seconds, the 04:30:34Z probe OPEN=0, the 11 READY rows awaiting verdicts) are brief-supplied and labelled `(brief)` wherever used; no board database is in this clone, so SEEN/READY/FIX note seconds for the landed row are NIC (not in clone), never invented. Reference date 2026-12-12; thresholds tool/model/api 60 days, method 2 years (`tools/study_freshness_check.py:4-8`).
- PLAN: (1) stand-down + slug probe (done); (2) verify the landed commit `e762be1` and its squash equivalence by blob identity + diff to HEAD (done); (3) replay the 25-commit chain and the 22 allocated hub seconds on both clocks, resolving each row id to its single landed commit and checking order, gaps and lags with stdlib `datetime` (done); (4) identify the 3 unallocated commits inside the chain and grade what they do to git46's rank; (5) rank the evidence standards for wave-position and latency claims; (6) checker sub-agent re-runs the brief CHECK, the freshness check and `python3 -m pytest -q`, holding each done-when line against the file.
- DONE-10/10: slug shown free before writing (CHECK red first, exit 2); evidence table separates git-measured, brief-supplied and NIC legs with freeze times named; every computed number shows its inputs; at least 5 dated sources inside thresholds (brief `grep -cE` at least 5 and freshness exit 0); ranked recipe with named winner, first step first and a measurable check; `git status` (committed diff) shows only `studies/git46-wave32-landing-1212.md` added — the harness `opencode.json` edit is left unstaged and uncommitted, per the wave29 precedent (`studies/git46-wave29-landing-1212.md:13`); READY line carries branch + a real sha; full suite green with its last line quoted.

## Question

git46's fill24b row `t_26121203411518712e` is brief-stated done at 2026-12-12T04:27:31Z `(brief)`, in the 25-row wave 2026-12-12T04:26:47Z-04:27:41Z `(brief)` that zeroed the 22 allocated seats and was probed OPEN=0 at 2026-12-12T04:30:34Z `(brief)`. **What does this seat's own chain — filed, landed commit, hub flip, zero-at-probe, refilled by this fill22 row — actually show on each clock, what is the strongest position and latency claim the surviving evidence supports, and is there a FIX round or a brief-404/mirror lag in it?**

## Evidence boundary (read before the tables)

- **In this clone (git-verified this run, 2026-12-12):** landed commit `e762be171e6bf1b5a156fe7b5c88acc33590b1af` (committer 2026-12-11T23:24:52-05:00 = 2026-12-12T04:24:52Z, converted this run), subject naming seat git46 + row `t_26121203411518712e`, 1 file +165 (`studies/git46-wave29-landing-1212.md`), parent `b9cc0787b66a` (git27's commit); the linear 25-commit chain `eef03fdcb580..8cf267b4dfc5` (parent-link checked this run, 25 commits, no break, first parent `3adb38101f92`); blob of the landed file at `e762be1` and at HEAD both `57167da43598e172db4b1ec51aac9c7f11b7bb1a`; `studies/` holding 302 entries at the local freeze (counted this run).
- **Brief-supplied only (tier B, no board artefact in this clone):** every hub done second in the allocation table (git46: 2026-12-12T04:27:31Z), the wave window and its "25 flips" count, the first-flip label (git32 first at 04:26:47Z) and last-flip label (git23 last at 04:27:41Z), the leader probe 2026-12-12T04:30:34Z with OPEN=0 for the 22 seats, the 11 READY rows awaiting verdicts at the same brief freeze, and the git15 note (WORKFLOW-PATCH proof landed, FIX closed on fleet main `3adb381`, orchestrator resume pending engine — evidence only, untouched here). Each is labelled `(brief)` at every use.
- **Row-id clock (convention, stated):** a row id `t_YYYYMMDDHHMMSS...` encodes its filing instant. Filed instants derived this way are labelled "row-id clock" and never presented as board stamps. Tiers: M = measured in git/code this run; B = brief/hub-stated, not re-measurable in clone; NIC = not in clone.
- **Freeze times:** hub wave/probe state frozen as brief-stated in this fill22 brief (probe 2026-12-12T04:30:34Z `(brief)`); local facts (slug absence, commits, blobs, `studies/` count) frozen at 2026-12-12T04:56:33Z at HEAD `f4ea304`, whose committer stamp is 2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_26121203411518712e` filed | 2026-12-12T03:41:15Z | Row-id clock | Filing instant inside the clone's own convention | Any hub claim/SEEN stamp |
| E2 | Claim / SEEN note seconds for this row | not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`) | Nothing alone — a required gate-input shape, not evidence it occurred | That a checker saw the work, or when |
| E3 | READY note (at/by/sha) for this row | second, author and burst-tip sha not in clone | NIC (form: M, `superleader/land_gate.py:113-115`) | Nothing alone in clone | READY->LANDED latency as a stamp; see Finding 3 for the honest bracket |
| E4 | Landed commit `e762be171e6b`, 1 file +165, parent `b9cc0787` | committer 2026-12-12T04:24:52Z | M (`git show` this run) | The row's work landed as exactly its allocated file; identity PASS-ID | Any hub note said READY/SEEN — git carries no notes |
| E5 | Squash equivalence: blob at `e762be1` == blob at HEAD (`57167da43598...`, both sides); `git diff e762be1..HEAD -- studies/git46-wave29-landing-1212.md` = 0 lines; `e762be1` is an ancestor of HEAD; exactly 1 commit in `git log --all -- <file>` | replayed 2026-12-12 | M (blob ids this run) | Landed content survived unchanged onto this HEAD; the lander's squash, whatever the burst tip was, carried this exact file | Equality with the pre-squash burst tip — that branch is deleted, so the original tip is not re-checkable from this clone (limit stated, per `studies/git26-r3journey-landing-1212.md`, 2026-12-12) |
| E6 | Hub LANDED flip for this row (done_at) | 2026-12-12T04:27:31Z | B `(brief)` | Position in the wave (table below); apparent lag vs E4 is 159 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| E7 | FIX after READY (K05 hold); brief-404/mirror lag | no FIX second in clone; brief flags no FIX for git46 and no brief-404 for this row (its git15 note is a separate row, FIX closed on main `3adb381` `(brief)`) | NIC occurrence / B negative | A hold condition that did not fire in any surviving record; this fill22 brief was readable, and the subject row's file reached git (E4/E5), so no mirror lag is observable for git46 in this clone | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS. First-try is therefore B-grade, and the single landed commit for the file (M, E5) is the M-grade part |
| E8 | Wave position, hub clock | 17th of the 22 allocated done seconds; 44 s after the first allocated flip (04:26:47Z), 10 s before the last allocated flip (04:27:41Z) | B seconds, arithmetic this run | Position inside the enumerated allocation, denominator attached | Exact rank in the full 25 — the 3 unallocated flips' hub seconds are not in the brief (Finding 4) |
| E9 | Wave position, git clock | 20th commit of the linear 25-commit chain `eef03fd..8cf267b` (04:24:18Z-04:25:00Z converted); 17th of the 22 allocated in that chain | M (replayed this run) | Position inside the git chain, denominator attached | That the git chain and the hub wave are the same 25 flips — strongly suggested by Finding 4 (both ends agree), still an inference across tiers |
| E10 | Refill: this fill22 row `t_26121204311792bb7e` filed | 2026-12-12T04:31:17Z | Row-id clock | The refill that ends this zero episode; probe-to-refill = 43 s (04:31:17 - 04:30:34), done-to-refill = 226 s (04:31:17 - 04:27:31) | The mechanism between landing and probe — no holding for git46 is readable in this clone, and none is claimed |

Read strictly: E4+E5 are PASS-ID for the landed row. E2, E3 and the occurrence half of E7 are NIC as events in this clone, reconstructable only as the gate's required proof set (`superleader/land_gate.py:110-159`, 2026-12-09). E6 is the only landing-second evidence and it is tier B. Any sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> landed commit (E4) | 03:41:15Z -> 04:24:52Z | 2617 | Row-id clock to M |
| Landed commit (E4) -> hub done (E6) | 04:24:52Z -> 04:27:31Z | 159 | M to B |
| Filed (E1) -> hub done (E6) | 03:41:15Z -> 04:27:31Z | 2776 | Row-id clock to B |
| Hub done (E6) -> probe OPEN=0 | 04:27:31Z -> 04:30:34Z | 183 | B to B |
| Hub done (E6) -> refill filed (E10) | 04:27:31Z -> 04:31:17Z | 226 | B to row-id clock |
| READY -> LANDED | READY second NIC (E3) | **not decidable as a stamp**; bracket in Finding 3 | — |

## Wave table — all 22 allocated done seconds (tier B) with their git committer stamps (tier M)

Computed 2026-12-12 from the brief allocation and one `git log` subject replay per row. Every allocated row resolves to exactly one landed commit whose subject names that row id (22/22, this run). The hub order and the git order are identical for all 22 (no inversions, this run); the hub-minus-git lag grows steadily from 149 s at position 1 to 161 s at position 22 (git46: 159 s).

| Pos (of 22) | Seat | Hub done (B) | Git commit (M, UTC) | Hub-git lag (s) |
|---|---|---|---|---|
| 1 | git32 | 2026-12-12T04:26:47Z | 04:24:18Z `eef03fdcb580` | 149 |
| 2 | git28 | 2026-12-12T04:26:49Z | 04:24:20Z `8e9677b4184f` | 149 |
| 3 | git45 | 2026-12-12T04:26:52Z | 04:24:23Z `54610a3ac622` | 149 |
| 4 | git38 | 2026-12-12T04:26:54Z | 04:24:25Z `43a710ae7098` | 149 |
| 5 | git31 | 2026-12-12T04:26:57Z | 04:24:27Z `10432f788464` | 150 |
| 6 | git39 | 2026-12-12T04:26:59Z | 04:24:28Z `95fc788ee170` | 151 |
| 7 | git13 | 2026-12-12T04:27:01Z | 04:24:30Z `dbef623261f5` | 151 |
| 8 | git43 | 2026-12-12T04:27:03Z | 04:24:31Z `cf96fd002011` | 152 |
| 9 | git49 | 2026-12-12T04:27:07Z | 04:24:33Z `ff3039e403dc` | 154 |
| 10 | git50 | 2026-12-12T04:27:09Z | 04:24:35Z `4890b430ebe5` | 154 |
| 11 | git44 | 2026-12-12T04:27:14Z | 04:24:38Z `fad9ff4e5aef` | 156 |
| 12 | git26 | 2026-12-12T04:27:20Z | 04:24:43Z `cad1420e865e` | 157 |
| 13 | git11 | 2026-12-12T04:27:22Z | 04:24:45Z `9b8a6fe7bcc3` | 157 |
| 14 | git40 | 2026-12-12T04:27:25Z | 04:24:46Z `90e104939f7c` | 159 |
| 15 | git30 | 2026-12-12T04:27:27Z | 04:24:48Z `b08d92ba955b` | 159 |
| 16 | git27 | 2026-12-12T04:27:29Z | 04:24:50Z `b9cc0787b66a` | 159 |
| 17 | **git46 (this row)** | **2026-12-12T04:27:31Z** | **04:24:52Z `e762be171e6b`** | **159** |
| 18 | git25 | 2026-12-12T04:27:33Z | 04:24:53Z `f1afd6ccb7ca` | 160 |
| 19 | git35 | 2026-12-12T04:27:35Z | 04:24:55Z `3a34c2609f4d` | 160 |
| 20 | git29 | 2026-12-12T04:27:37Z | 04:24:56Z `3035305c6ebf` | 161 |
| 21 | git12 | 2026-12-12T04:27:39Z | 04:24:58Z `e3556857f259` | 161 |
| 22 | git23 | 2026-12-12T04:27:41Z | 04:25:00Z `8cf267b4dfc5` | 161 |

Allocated hub span: 54 s (04:26:47Z-04:27:41Z), 21 gaps summing to 54 (mean 54/21 = 2.57 s, computed this run). Allocated git span: 42 s (04:24:18Z-04:25:00Z) — the same 42 s as the full 25-commit chain, because the chain's first and last commits are the allocated first and last. The lag drifts up 149 s -> 161 s across the wave (hub gaps average wider than git gaps), the mirror image of wave29's second-half compression (`studies/git46-wave29-landing-1212.md:85`, 2026-12-12); no order inversion anywhere.

## Findings

1. **Git identity for the landed row is clean, single-file and squash-verified.** Commit `e762be171e6b` (2026-12-12T04:24:52Z, tier M) resolves, is an ancestor of HEAD `f4ea304`, names row `t_26121203411518712e` in its subject, adds only `studies/git46-wave29-landing-1212.md` (+165), and its blob is byte-identical to HEAD's (blob `57167da43598e172db4b1ec51aac9c7f11b7bb1a`, zero-line diff, E5). No wrong-SHA land hides in this row. The limit travels with the claim: the deleted burst branch means equality with the pre-squash tip is not re-checkable here.
2. **The two clocks keep the same order for all 22 allocated rows.** Hub done seconds `(brief)` and git committer stamps (M) sort identically, 22/22 with no inversion (this run); git46 is 17th on both clocks inside the allocation (E8, E9). Position is therefore evidence on either clock — but a rank quoted without its clock and denominator is still wrong by construction, because the full-wave denominator here is 25 (Finding 4), not 22.
3. **READY->LANDED latency is a bracket, not a stamp.** The READY second is NIC (E3). What the tiers license: filed->done is 2776 s, so a READY posted after filing gives READY->LANDED <= 2776 s; and under the fleet's squash reading (READY names the burst tip, the lander mints the landed sha — cited in the predecessor study `studies/git46-wave29-landing-1212.md:91`, 2026-12-12), the READY preceded the landed commit at 04:24:52Z, so READY->hub-done > 159 s. The honest form is 159 s < READY->LANDED <= 2776 s (conditional on that squash reading, stated).
4. **The 3 unallocated flips sit mid-chain, before git46 — this wave's extra commits move git46's rank, unlike wave29's tail extra.** The linear chain `eef03fd..8cf267b` holds exactly 25 commits (parent-link checked, this run): the 22 allocated rows plus git8's PLAN commit `f3920975ff9d` (chain position 11, 2 files — the chain's only multi-file commit, this run), git2's wave30 study `cf2d564018d6` (position 13) and git9's PLAN commit `ab61862c2769` (position 14), all git-stamped 04:24:37Z-04:24:41Z, all before git46. Inference, labelled as such: if these 3 commits are the brief's other 3 hub flips (25 landed `(brief)` over the same 04:26:47Z-04:27:41Z window), their hub seconds lie inside that window and git46's full-wave rank is 20th of 25, not 17th of 22. Both ends agree across tiers — the chain starts at git32 and ends at git23, exactly the brief's first/last labels — which is what makes the inference strong; no hub second for the 3 extras is invented here.
5. **First-try at landing grade, FIX rounds and brief-404 NIC.** The landed row's file has exactly one commit in `git log --all` history (this run), and the brief flags no FIX and no brief-404 for git46 in this wave (its only FIX mention is the separate git15 row, proof landed and FIX closed `(brief)`; the chain's first parent measured this run is `3adb38101f92...`, matching that brief-cited main sha prefix). So: no FIX round and no mirror lag is stated for git46 (tier B negative) and exactly one landing commit exists (tier M). "`git46 landed first-try, PASS`" would overstate both halves; "one landed commit, no FIX stated" is the decidable form (E7).
6. **The refill lag is short and observed at both ends.** Done `(brief)` 04:27:31Z -> probe OPEN=0 `(brief)` 04:30:34Z is 183 s; done -> this fill22 row filed (row-id clock) 04:31:17Z is 226 s (E10). What remains unobserved is only the mechanism between landing and probe. The 11 READY rows awaiting verdicts `(brief)` are cited at this brief's freeze only; this study neither lands nor judges them, and the git15 row named in its brief is evidence-only here, untouched.

## Prior work read (fleet first, cited not duplicated)

1. Same seat, previous cycle — `studies/git46-wave29-landing-1212.md` (2026-12-12): the landed row audited here is exactly the row that produced that study, and its two-clock method, tier discipline and bracket form for READY->LANDED are reused here verbatim; this study replays the method on wave32 instead of re-deriving it.
2. Sibling wave30 seat audit — `studies/git2-wave30-landing-1212.md` (2026-12-12): the same wave family one cycle earlier (its commit `cf2d564018d6` is one of this wave's 3 unallocated chain commits, Finding 4).
3. Squash-blob method — `studies/git26-r3journey-landing-1212.md` (2026-12-12): blob identity + zero diff proves landed content == HEAD, never equality with the deleted burst tip. Used verbatim at E5.
4. Land gate — `superleader/land_gate.py:110-159` (2026-12-09): newest READY decides, sha prefix-match, SEEN in window, no later FIX. The required proof set the lander mirrors; reconstructed here, never claimed as observed.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:4-8`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill22 brief (allocation done seconds, 25-flip wave window, 04:30:34Z probe OPEN=0, 11 READY awaiting verdicts, git15 `3adb381` note) | 2026-12-12 | row `t_26121204311792bb7e` `(brief)` | tool (60d) | E6, E8, E10 inputs; wave table hub column; labelled brief-supplied throughout |
| 2 | This run's git replay at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (25-commit chain, per-row subject replay, blob identity, ancestor checks; local freeze 2026-12-12T04:56:33Z) | 2026-12-12 | measured this run | tool (60d) | E4, E5, E9; wave table git column; lags and gaps |
| 3 | Landed row's own study (same seat, previous cycle) | 2026-12-12 | `studies/git46-wave29-landing-1212.md` (commit `e762be171e6bf1b5a156fe7b5c88acc33590b1af`) | tool (60d) | E1 context; Finding 3 squash-reading citation at its line 91; predecessor lag form at its line 85 |
| 4 | Sibling wave30 seat audit (git2, same landing wave family) | 2026-12-12 | `studies/git2-wave30-landing-1212.md` (commit `cf2d564018d6...`) | tool (60d) | Finding 4 unallocated-commit identification |
| 5 | Squash-blob verification method (fill21 study) | 2026-12-12 | `studies/git26-r3journey-landing-1212.md` | tool (60d) | E5 method and its stated limit |
| 6 | Land gate (the proof set a lander mirrors) | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | E2, E3, E7 rule forms; Finding 3 reading |
| 7 | Study freshness checker spec | 2026-12-10 | `tools/study_freshness_check.py:4-8` | tool (60d) | Age classes; dated tally |

In-threshold dated sources: 7 (rows 1-7). Proven math, any age (not counted): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled M+B and never pairs identity; a rank inside a subset orders only that subset, and its denominator travels with it; mean spacing is span divided by (n-1) gaps — each applied with its inputs shown.

## Ranked conclusion (evidence standards for wave-position and latency claims; winner first)

Criteria (each scored 1-5, 5 best): **C1** completeness (decides the claim inside the full wave) x0.35 · **C2** decidability (a reader can recompute the claim from cited instants) x0.25 · **C3** cost (5 = cheapest, leader-side practice) x0.15 · **C4** attribution (stamps survive for the next timeline) x0.15 · **C5** gate safety (no land-gate semantics weakened) x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.15) | C4 (0.15) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Two-clock wave ledger: at each wave close the lander/leader note lists every flip (seat, row id, hub done second, landed sha, git committer stamp); position and lag claims sort that list on both clocks** | 5 | 5 | 2 | 5 | 5 | **4.55** |
| 2 | B. Dual-clock citation from surviving records (both clocks + lag range + denominator) — the strongest form available today, used in this study | 3 | 4 | 5 | 3 | 5 | **3.75** |
| 3 | C. Single-clock rank with denominator (hub seconds only, e.g. "17th of 22 allocated") | 2 | 3 | 5 | 2 | 5 | **3.00** |
| 4 | D. Bare rank or "first-try landed" label from memory, no clock or denominator cited | 1 | 1 | 5 | 1 | 2 | **1.70** |

Totals recomputed this run (each row: sum of score x weight; A 1.75+1.25+0.30+0.75+0.50 = 4.55; B 1.05+1.00+0.75+0.45+0.50 = 3.75; C 0.70+0.75+0.75+0.30+0.50 = 3.00; D 0.35+0.25+0.75+0.15+0.20 = 1.70).

### Winner (first = do first)

**Option A — publish the two-clock ledger at wave close, so "Nth of the wave" and commit-to-flip lag are sorts and subtractions, not reconstructions.** Findings 2 and 4 are the evidence: the surviving records already agree on order (22/22, no inversions) and both wave ends match across tiers, yet this wave's 3 extra commits sit mid-chain before git46, so its citable rank splits into 17th of 22 allocated (hub) vs 20th of 25 (git, under the labelled inference) — exactly the ambiguity a one-note ledger removes. Option B is the correct interim citation form (this study uses it at every position and latency claim) and ranks second for exactly that reason; Option A removes the undecidability at its source for the price of one note per wave.

| Step | Action | Check that proves it |
|---|---|---|
| W1 Ledger | lander/leader practice: each wave-close note lists all flips with seat, row id, hub done second, landed sha and git committer stamp | ledger completeness = flips listed / flips in window = 1.0 at the next wave census; both-clock order agreement printed, not asserted |
| W2 Cite | until W1 exists, position claims cite clock + rank + denominator (form B), latency claims cite the bracket form of Finding 3 | every wave-position claim in studies carries its clock and denominator or a ledger reference |
| W3 Stamp | close-out note per landed row keeps SEEN/READY instants and the burst-tip sha beside the landed sha | stamp completeness = 1.0 over landed rows; READY->LANDED becomes a subtraction and E7-style negatives become decidable |

### Measurable check (recipe-level)

At the first wave close after adopting A: (1) the ledger lists 25/25 flips for a 25-row wave (completeness printed, not asserted); (2) git46-class claims recompute from the ledger by sorting on each clock — if the two orders ever disagree, the disagreement is itself the finding and single-clock ranks are withdrawn until explained; (3) hub-minus-git lag per flip is printed (this wave: 149-161 s, drifting up across the wave), so a drift like that one is a number on record rather than a reconstruction eight studies deep.

## Risks and open questions

- Hub done seconds, the probe and the first/last-flip labels are brief-stated (2026-12-12) with no board artefact in this clone; a study with board access should re-verify the full 25-flip list — starting with whether the 3 mid-chain unallocated commits (Finding 4) are the brief's other 3 flips, and their hub seconds — before any exact full-wave rank for git46 is quoted anywhere without its denominator.
- The READY->LANDED bracket (Finding 3) is conditional on the fleet's squash reading of READY vs landed sha; if a READY in fact named the landed sha, the upper form (<=159 s style) is the correct one for that row. Either way the stamp itself is NIC here and the bracket, not a point value, is the citable form.
- The lag drift 149 s -> 161 s across the wave (hub gaps averaging 2.57 s vs git gaps averaging 1.75 s in the chain) is measured; its cause (queue pacing, batching, clock handling in the flip recorder) is not decidable from instants alone and no cause is claimed.
- Sibling fill22 studies own their seats' chains (the other 21 allocations in this same brief); this file neither duplicates nor re-times them beyond the shared wave table, whose hub column is exactly the brief's allocation, sorted this run.
- This row changes no code (FILES = this study only); W1-W3 are leader-side practice plus a follow-up builder row if the ledger is to be mechanical.

## FILES

studies/git46-wave32-landing-1212.md (new, this file only)

## CHECK output

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave32-landing-1212.md` (must be at least 5) — actual output this run (2026-12-12, checker sub-agent): `53`, exit 0; parent re-run after this CHECK-section edit: `56`, exit 0
CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave32-landing-1212.md --today 2026-12-12` (must exit 0) — actual output: `studies/git46-wave32-landing-1212.md: dated=9 oldest=2026-12-09 reference=2026-12-12`, exit 0
CHECK (suite): `python3 -m pytest -q` — actual last line this run (2026-12-12, checker sub-agent): `5069 passed, 4 skipped, 309 xfailed, 4 warnings in 165.34s (0:02:45)`, exit 0. A docs-only file cannot change code results; the parent re-ran the brief CHECK + freshness after this edit (no code path touched).
READY: branch `burst/t_26121204311792bb7e`, HEAD at study freeze `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27`; this study's own commit sha is the commit carrying this file (see `git log -1 -- studies/git46-wave32-landing-1212.md`).
