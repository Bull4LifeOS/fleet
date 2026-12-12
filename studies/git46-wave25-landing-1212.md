# Wave-25 landing at hub 02:13:29Z: git46's own row on two clocks — order identical on both, rank 17 of 24 allocated (18 of the 25-commit git chain if the unallocated git2 commit is the 25th flip)

Slug: `git46-wave25-landing-1212` · Date: 2026-12-12 · Seat: git46 · Row (this study): `t_261212022447bfbe05` (fill24, cycle124) · Landed row audited: `t_26121201333145ff32` (fill17)

FILES: studies/git46-wave25-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first content edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new file `studies/git46-wave25-landing-1212.md` for seat git46: the audit trail of its just-landed row `t_26121201333145ff32`, hub done 2026-12-12T02:13:29Z `(brief)`, inside the 25-row burst wave done 2026-12-12T02:12:49Z-02:13:47Z `(brief)` that zeroed the 24 allocated seats; the row's note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at) graded leg by leg; READY->LANDED latency stated only as far as the surviving clocks allow; first-try vs FIX rounds; evidence table with row ids + note timestamps, at least 5 dated sources, a ranked conclusion (first = do first), stated freeze times, squash equivalence verified not assumed, `git status` showing only this file, READY note with branch/sha + CHECK output. Stand-down first if the same file landed first from another row.
- BEST: reuse-after-audit, study only. The anchors are in this clone: the landed study this row itself produced last cycle (`studies/git46-lastwave-landing-1212.md`, 2026-12-12, landed commit `8722803c43eb2979fd4d040e492867ac7122b82a`), the sibling wave-25 seat audit (`studies/git37-wave25-landing-1212.md`, 2026-12-12), the gate a lander mirrors (`superleader/land_gate.py:110-159`, 2026-12-09), and this run's replay of the whole 25-commit wave chain in git. No new tool; the ranked recipe names the cheapest evidence standard that makes the next wave's position claims decidable on both clocks.
- DATA: measured this run, 2026-12-12, HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`, branch `burst/t_261212022447bfbe05`, local freeze 2026-12-12T02:57:34Z (`date -u` this run). Stand-down probe: `studies/git46-wave25-landing-1212.md` absent, brief CHECK red first (`grep` exit 2), `git log --all -- studies/git46-wave25-landing-1212.md` empty — no same-file landing, so this row proceeds. Hub instants (done seconds, the 02:24:04Z probe OPEN=0, the 30 READY rows awaiting verdicts) are brief-supplied and labelled `(brief)` wherever used; no board database is in this clone, so SEEN/READY/FIX note seconds for the landed row are NIC (not in clone), never invented. Reference date 2026-12-12; thresholds tool/model/api 60 days, method 2 years (`tools/study_freshness_check.py:4-8`).
- PLAN: (1) stand-down + slug probe (done); (2) verify the landed commit `8722803` and its squash equivalence by blob md5 + diff to HEAD (done); (3) replay all 24 allocated rows on both clocks (hub done `(brief)` vs git committer), resolving each row id to its single landed commit and checking order, gaps and lags with stdlib `datetime`; (4) identify the 25th commit of the linear git chain and grade what it does and does not prove about the hub wave; (5) rank the evidence standards for wave-position and latency claims; (6) checker sub-agent re-runs the brief CHECK, the freshness check and `python3 -m pytest -q`, holding each done-when line against the file.
- DONE-10/10: slug shown free before writing (CHECK red first, exit 2); evidence table separates git-measured, brief-supplied and NIC legs with freeze times named; every computed number shows its inputs; squash equivalence verified by blob md5 equality + zero-line diff + ancestor check, with its limit stated; at least 5 dated sources inside thresholds (brief `grep -cE` at least 5 and freshness exit 0); ranked recipe with named winner, first step first and a measurable check; `git status` shows only `studies/git46-wave25-landing-1212.md` added (harness `opencode.json` edit restored, not committed — the predecessor `studies/git46-lastwave-landing-1212.md:13` records the same precedent); READY line carries branch + a real sha; full suite green with its last line quoted.

## Question

git46's fill17 row `t_26121201333145ff32` is brief-stated done at 2026-12-12T02:13:29Z `(brief)`, in the 25-row wave 2026-12-12T02:12:49Z-02:13:47Z `(brief)` that zeroed 24 allocated seats and was probed OPEN=0 at 2026-12-12T02:24:04Z `(brief)`. **What does this seat's own chain — filed, landed commit, hub flip, zero-at-probe, refilled by this fill24 row — actually show on each clock, what is the strongest position and latency claim the surviving evidence supports, and is there a FIX round in it?**

## Evidence boundary (read before the tables)

- **In this clone (git-verified this run, 2026-12-12):** landed commit `8722803c43eb2979fd4d040e492867ac7122b82a` (committer `2026-12-11T21:10:11-05:00` = 2026-12-12T02:10:11Z, converted this run), subject naming seat git46 + row `t_26121201333145ff32`, 1 file +130 (`studies/git46-lastwave-landing-1212.md`), parent `eaa42a5802a50ad4c5015766097c2e79aa0051dd`; the linear 25-commit chain `fc96b6a1cf25d2bded2317ee59f9d9bffd764b94..02e686ebcb7e1ce6d9f493881179d268d92b121b` (parent-link checked this run, 25 commits, no break); blob md5 of the landed file at `8722803` and at HEAD both `9dbe2e639cadb6d71275c91abf1928a7`; `studies/` holding 210 entries at the local freeze (counted this run).
- **Brief-supplied only (tier B, no board artefact in this clone):** every hub done second in the allocation table (git46: 2026-12-12T02:13:29Z), the wave window and its "25 flips" count, the first/last labels (git42 first at 02:12:49Z, git32 last at 02:13:47Z), the leader probe 2026-12-12T02:24:04Z with OPEN=0 for the 24 seats, and the 30 READY rows awaiting verdicts at the same freeze. Each is labelled `(brief)` at every use.
- **Row-id clock (convention, stated):** a row id `t_YYYYMMDDHHMMSS...` encodes its filing instant. Filed instants derived this way are labelled "row-id clock" and never presented as board stamps. Tiers: M = measured in git/code this run; B = brief/hub-stated, not re-measurable in clone; NIC = not in clone.
- **Freeze times:** hub wave/probe state frozen as brief-stated at the cycle124 census (probe 2026-12-12T02:24:04Z `(brief)`); local facts (slug absence, commits, blob, `studies/` count) frozen at 2026-12-12T02:57:34Z at HEAD `a6c0856`, whose committer stamp is 2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_26121201333145ff32` filed | 2026-12-12T01:33:31Z | Row-id clock | Filing instant inside the clone's own convention | Any hub claim/SEEN stamp |
| E2 | Claim / SEEN note seconds for this row | not in clone | NIC (rule: M, `superleader/land_gate.py:145-147` via `studies/git37-wave25-landing-1212.md:84`) | Nothing alone — a required gate-input shape, not evidence it occurred | That a checker saw the work, or when |
| E3 | READY note (at/by/sha) for this row | second, author and burst-tip sha not in clone | NIC (form: M, `superleader/land_gate.py:113-115`) | Nothing alone in clone | READY->LANDED latency as a stamp; see Finding 3 for the honest bracket |
| E4 | Landed commit `8722803c43eb`, 1 file +130, parent `eaa42a58` | committer 2026-12-12T02:10:11Z | M (`git show` this run) | The row's work landed as exactly its allocated file; identity PASS-ID | Any hub note said READY/SEEN — git carries no notes |
| E5 | Squash equivalence: blob at `8722803` == blob at HEAD; `git diff 8722803..HEAD -- studies/git46-lastwave-landing-1212.md` = 0 lines; `8722803` is an ancestor of HEAD | replayed 2026-12-12 | M (md5 `9dbe2e639cadb6d71275c91abf1928a7` both sides) | Landed content survived unchanged onto this HEAD; the lander's squash, whatever the burst tip was, carried this exact file | Equality with the pre-squash burst tip — that branch is deleted, so the original tip is not re-checkable from this clone (limit stated, per `studies/git26-r3journey-landing-1212.md:114-115`, 2026-12-12) |
| E6 | Hub LANDED flip for this row (done_at) | 2026-12-12T02:13:29Z | B `(brief)` | Position in the wave (table below); apparent lag vs E4 is 198 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| E7 | FIX after READY (K05 hold) | no FIX second in clone; brief flags only git14/git41 as this wave's round-2 FIX recoveries, git46 not flagged | NIC occurrence / B negative | A hold condition that did not fire in any surviving record | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS. First-try is therefore B-grade, and the single landed commit for the file (`git log --all -- <file>` = 1 commit) is the M-grade part |
| E8 | Wave position, hub clock | 17th of the 24 allocated done seconds; 40 s after the first allocated flip (02:12:49Z), 18 s before the last (02:13:47Z) | B seconds, arithmetic this run | Position inside the enumerated allocation, denominator attached | Exact rank in the full 25 — see Finding 4 (one flip is unallocated in the brief table) |
| E9 | Wave position, git clock | 18th commit of the linear 25-commit chain `fc96b6a..02e686e` (02:09:18Z-02:10:27Z converted) | M (replayed this run) | Position inside the git chain, denominator attached | That the git chain and the hub wave are the same 25 flips — strongly suggested by Finding 4, still an inference across tiers |
| E10 | Refill: this fill24 row `t_261212022447bfbe05` filed | 2026-12-12T02:24:47Z | Row-id clock | The refill that ends this zero episode; probe-to-refill = 43 s (02:24:47 - 02:24:04), done-to-refill = 678 s (02:24:47 - 02:13:29) | The mechanism between landing and probe — no holding for git46 is readable in this clone, and none is claimed |

Read strictly: E4+E5 are PASS-ID for the landed row. E2, E3 and the occurrence half of E7 are NIC as events in this clone, reconstructable only as the gate's required proof set (`superleader/land_gate.py:110-159`, 2026-12-09). E6 is the only landing-second evidence and it is tier B. Any sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> landed commit (E4) | 01:33:31Z -> 02:10:11Z | 2200 | Row-id clock to M |
| Landed commit (E4) -> hub done (E6) | 02:10:11Z -> 02:13:29Z | 198 | M to B |
| Filed (E1) -> hub done (E6) | 01:33:31Z -> 02:13:29Z | 2398 | Row-id clock to B |
| Hub done (E6) -> probe OPEN=0 | 02:13:29Z -> 02:24:04Z | 635 | B to B |
| Hub done (E6) -> refill filed (E10) | 02:13:29Z -> 02:24:47Z | 678 | B to row-id clock |
| READY -> LANDED | READY second NIC (E3) | **not decidable as a stamp**; bracket in Finding 3 | — |

## Wave table — all 24 allocated done seconds (tier B) with their git committer stamps (tier M)

Computed 2026-12-12 from the brief allocation and one `git log --grep=<row>` replay per row. Every allocated row resolves to exactly one landed commit whose subject names that row id (24/24, this run). The hub order and the git order are identical for all 24 (no inversions, this run); the hub-minus-git lag is 209-212 s for positions 1-11 and 197-200 s for positions 12-24.

| Pos (of 24) | Seat | Hub done (B) | Gap (s) | Git commit (M, UTC) | Hub-git lag (s) |
|---|---|---|---|---|---|
| 1 | git42 | 2026-12-12T02:12:49Z | — | 02:09:18Z `fc96b6a1cf25` | 211 |
| 2 | git14 | 2026-12-12T02:12:51Z | 2 | 02:09:21Z `22575e3c6fb1` | 210 |
| 3 | git47 | 2026-12-12T02:12:55Z | 4 | 02:09:26Z `8aa3610236b6` | 209 |
| 4 | git37 | 2026-12-12T02:12:58Z | 3 | 02:09:28Z `2c669cccb9c8` | 210 |
| 5 | git35 | 2026-12-12T02:13:00Z | 2 | 02:09:30Z `f3dae454da97` | 210 |
| 6 | git41 | 2026-12-12T02:13:02Z | 2 | 02:09:31Z `e6120e826a01` | 211 |
| 7 | git11 | 2026-12-12T02:13:04Z | 2 | 02:09:33Z `b7d848f963f5` | 211 |
| 8 | git48 | 2026-12-12T02:13:07Z | 3 | 02:09:35Z `d9d1d007d869` | 212 |
| 9 | git16 | 2026-12-12T02:13:10Z | 3 | 02:09:38Z `2b656b1f557e` | 212 |
| 10 | git33 | 2026-12-12T02:13:12Z | 2 | 02:09:40Z `756923c60c3e` | 212 |
| 11 | git44 | 2026-12-12T02:13:14Z | 2 | 02:09:42Z `c4e817eaac48` | 212 |
| 12 | git18 | 2026-12-12T02:13:17Z | 3 | 02:09:59Z `b067e24b512f` | 198 |
| 13 | git45 | 2026-12-12T02:13:20Z | 3 | 02:10:02Z `9be0535ec56a` | 198 |
| 14 | git17 | 2026-12-12T02:13:22Z | 2 | 02:10:04Z `a8935644e53a` | 198 |
| 15 | git43 | 2026-12-12T02:13:24Z | 2 | 02:10:06Z `23f986fb4e50` | 198 |
| 16 | git36 | 2026-12-12T02:13:26Z | 2 | 02:10:09Z `eaa42a5802a5` | 197 |
| 17 | **git46 (this row)** | **2026-12-12T02:13:29Z** | **3** | **02:10:11Z `8722803c43eb`** | **198** |
| 18 | git49 | 2026-12-12T02:13:31Z | 2 | 02:10:13Z `9b686e2a19b7` | 198 |
| 19 | git20 | 2026-12-12T02:13:33Z | 2 | 02:10:15Z `9bea0b464db5` | 198 |
| 20 | git50 | 2026-12-12T02:13:35Z | 2 | 02:10:18Z `309d0ba673cb` | 197 |
| 21 | git7 | 2026-12-12T02:13:38Z | 3 | 02:10:20Z `fbebe4d7db88` | 198 |
| 22 | git34 | 2026-12-12T02:13:40Z | 2 | 02:10:22Z `44d01fa0a3cb` | 198 |
| 23 | git38 | 2026-12-12T02:13:42Z | 2 | 02:10:24Z `7fcf00f04ae2` | 198 |
| 24 | git32 | 2026-12-12T02:13:47Z | 5 | 02:10:27Z `02e686ebcb7e` | 200 |

Allocated hub span: 58 s (02:12:49Z-02:13:47Z), 23 gaps 2,4,3,2,2,2,3,3,2,2,3,3,2,2,2,3,2,2,2,3,2,2,5 (mean 58/23 = 2.52 s, computed this run). Allocated git span: 69 s (02:09:18Z-02:10:27Z). The one structural break is between positions 11 and 12: the git gap is 17 s (02:09:42Z -> 02:09:59Z) while the hub gap is 3 s, and the lag drops by 14 s across the break (212 s -> 198 s). Order survives the break intact on both clocks.

## Findings

1. **Git identity for the landed row is clean, single-file and squash-verified.** Commit `8722803c43eb` (2026-12-12T02:10:11Z, tier M) resolves, is an ancestor of HEAD `a6c0856`, names row `t_26121201333145ff32` in its subject, adds only `studies/git46-lastwave-landing-1212.md` (+130), and its blob is byte-identical to HEAD's (md5 `9dbe2e639cadb6d71275c91abf1928a7`, zero-line diff, E5). No wrong-SHA land hides in this row. The limit travels with the claim: the deleted burst branch means equality with the pre-squash tip is not re-checkable here.
2. **The two clocks keep the same order for all 24 allocated rows.** Hub done seconds `(brief)` and git committer stamps (M) sort identically, 24/24 with no inversion (this run); git46 is 17th on the hub clock and, inside the full git chain, 18th (E8, E9, Finding 4). Position is therefore evidence on either clock — but the two positions differ by the one unallocated commit, so a rank quoted without its clock and denominator is wrong by construction even when its arithmetic is right.
3. **READY->LANDED latency is a bracket, not a stamp.** The READY second is NIC (E3). What the tiers license: filed->done is 2398 s, so a READY posted after filing gives READY->LANDED <= 2398 s; and under the fleet's squash reading (READY names the burst tip, the lander mints the landed sha — `studies/git26-r3journey-landing-1212.md:114-115`, 2026-12-12), the READY preceded the landed commit at 02:10:11Z, so READY->LANDED > 198 s. The honest form is 198 s < READY->LANDED <= 2398 s (conditional on that squash reading, stated). The predecessor's tighter "<=160 s" form for the earlier wave (`studies/git46-lastwave-landing-1212.md:83`, 2026-12-12) rested on the opposite conditional — a READY naming the landed sha itself — which the squash reading contradicts; this study does not carry that conditional forward, and flags it rather than silently inheriting it.
4. **The 25th flip is identifiable in git and unallocated in the brief.** The linear chain `fc96b6a..02e686e` holds exactly 25 commits (parent-link checked, this run): the 24 allocated rows plus git2's SL-PLAN commit `fcef317fe36bb0620dd7d46839984d7cb36d3e76` (row `t_261212015250a40174`, git stamp 2026-12-12T02:09:23Z), sitting between git14 and git47 on the git clock. That makes the git-chain span 02:09:18Z-02:10:27Z (69 s) with git42 first and git32 last, matching the brief's first/last labels `(brief)`. Inference, labelled as such: if this git2 commit is the brief's 25th hub flip, git46's full-wave rank is 18th of 25 and its hub-window position sits after an unenumerated flip somewhere in 02:12:51Z-02:12:55Z; the brief table alone cannot decide it, because git2's seat was not zeroed into this allocation. No hub second for git2 is invented here.
5. **First-try at landing grade, FIX rounds NIC.** The landed row's file has exactly one commit in `git log --all` history (this run), and the brief flags only git14 and git41 in this wave as round-2 FIX recoveries (its allocation lines), git46 not among them. So: no FIX round is stated for git46 (tier B negative) and exactly one landing commit exists (tier M). "`git46 landed first-try, PASS`" would overstate both halves; "one landed commit, no FIX stated" is the decidable form (E7).
6. **The refill lag is short and observed at both ends.** Done `(brief)` 02:13:29Z -> probe OPEN=0 `(brief)` 02:24:04Z is 635 s; done -> this fill24 row filed (row-id clock) 02:24:47Z is 678 s (E10). What remains unobserved is only the mechanism between landing and probe. The 30 READY rows awaiting verdicts `(brief)` are cited at the cycle124 freeze only; this study neither lands nor judges them, and the git15 PAUSED/FIX rows named in its brief are evidence-only here, untouched.

## Prior work read (fleet first, cited not duplicated)

1. Same seat, previous cycle — `studies/git46-lastwave-landing-1212.md` (2026-12-12): this row's predecessor chain (filed 01:33:31Z row-id clock, carrier, landed 01:27:38Z-wave context for its subject row) and the subset-rank discipline. This study audits that row's own landing; the earlier subject row's chain is cited there, not re-derived. One conditional (its <=160 s READY bound) is explicitly not inherited — Finding 3.
2. Sibling wave-25 seat audit — `studies/git37-wave25-landing-1212.md` (2026-12-12): tier discipline (M/B/NIC per leg), pair-by-row-id rule, and "7 of 17 enumerated, never 7 of 25" denominator rule. Applied here with both clocks instead of one.
3. Squash-blob method — `studies/git26-r3journey-landing-1212.md:40,114-115,163-166` (2026-12-12): blob md5 + zero diff proves landed content == HEAD, never equality with the deleted burst tip. Used verbatim at E5.
4. Earlier wave-25 proof audit — `studies/wave25-audit-complete-1210.md` (2026-12-12) and its test `tests/test_wave25_proof_completion_1210.py` (2026-12-11): strict evidence==LANDED was 0/25 verifiable from clone in that wave for the same NIC reason (E2/E3 here).
5. Land gate — `superleader/land_gate.py:110-159` (2026-12-09): newest READY decides, sha prefix-match, SEEN in window, no later FIX. The required proof set the lander mirrors; reconstructed here, never claimed as observed.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:4-8`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill24 brief (allocation done seconds, 25-flip wave window, 02:24:04Z probe OPEN=0, 30 READY awaiting verdicts) | 2026-12-12 | row `t_261212022447bfbe05` `(brief)` | tool (60d) | E6, E8, E10 inputs; wave table hub column; labelled brief-supplied throughout |
| 2 | This run's git replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (25-commit chain, per-row `git log --grep`, blob md5, ancestor checks; local freeze 2026-12-12T02:57:34Z) | 2026-12-12 | measured this run | tool (60d) | E4, E5, E9; wave table git column; lags and gaps |
| 3 | Landed row's own study (same seat, previous cycle) | 2026-12-12 | `studies/git46-lastwave-landing-1212.md:9-13,83`, landed commit `8722803c43eb2979fd4d040e492867ac7122b82a` | tool (60d) | E1 context; predecessor conditional flagged at Finding 3 |
| 4 | Sibling wave-25 seat audit (git37, same landing wave family) | 2026-12-12 | `studies/git37-wave25-landing-1212.md:76-93,95-127` | tool (60d) | Tier discipline; denominator rule at E8 |
| 5 | Squash-blob verification method (fill21 study) | 2026-12-12 | `studies/git26-r3journey-landing-1212.md:40,114-115,163-166` | tool (60d) | E5 method and its stated limit |
| 6 | Earlier wave-25 proof audit + test (strict evidence leg NIC in clone) | 2026-12-12 | `studies/wave25-audit-complete-1210.md`; `tests/test_wave25_proof_completion_1210.py` (2026-12-11) | tool (60d) | E2/E3 NIC grading precedent |
| 7 | Land gate (the proof set a lander mirrors) | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | E2, E3, E7 rule forms; Finding 3 reading |
| 8 | Study freshness checker spec | 2026-12-10 | `tools/study_freshness_check.py:4-8,17-30`, commit `1a4a4c6` | tool (60d) | Age classes; dated tally |

In-threshold dated sources: 8 (rows 1-8). Proven math, any age (not counted): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled M+B and never pairs identity; a rank inside a subset orders only that subset, and its denominator travels with it; mean spacing is span divided by (n-1) gaps — each applied with its inputs shown.

## Ranked conclusion (evidence standards for wave-position and latency claims; winner first)

Criteria (each scored 1-5, 5 best): **C1** completeness (decides the claim inside the full wave) x0.35 · **C2** decidability (a reader can recompute the claim from cited instants) x0.25 · **C3** cost (5 = cheapest, leader-side practice) x0.15 · **C4** attribution (stamps survive for the next timeline) x0.15 · **C5** gate safety (no land-gate semantics weakened) x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.15) | C4 (0.15) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Two-clock wave ledger: at each wave close the lander/leader note lists every flip (seat, row id, hub done second, landed sha, git committer stamp); position and lag claims sort that list on both clocks** | 5 | 5 | 2 | 5 | 5 | **4.55** |
| 2 | B. Dual-clock citation from surviving records (both clocks + lag range + denominator) — the strongest form available today, used in this study | 3 | 4 | 5 | 3 | 5 | **3.75** |
| 3 | C. Single-clock rank with denominator (hub seconds only, e.g. "17th of 24 allocated") | 2 | 3 | 5 | 2 | 5 | **3.00** |
| 4 | D. Bare rank or "first-try landed" label from memory, no clock or denominator cited | 1 | 1 | 5 | 1 | 2 | **1.70** |

Totals recomputed this run (each row: sum of score x weight; A 1.75+1.25+0.30+0.75+0.50 = 4.55; B 1.05+1.00+0.75+0.45+0.50 = 3.75; C 0.70+0.75+0.75+0.30+0.50 = 3.00; D 0.35+0.25+0.75+0.15+0.20 = 1.70).

### Winner (first = do first)

**Option A — publish the two-clock ledger at wave close, so "Nth of the wave" and commit-to-flip lag are sorts and subtractions, not reconstructions.** Findings 2 and 4 are the evidence: the surviving records already agree on order (24/24, no inversions) yet still leave git46's full-wave rank at "17 of 24 allocated, 18 of 25 git commits if git2 is the 25th flip" — a coin the brief table alone cannot flip, because one flip's seat was never zeroed into the allocation. Option B is the correct interim citation form (this study uses it at every position and latency claim) and ranks second for exactly that reason; Option A removes the undecidability at its source for the price of one note per wave.

| Step | Action | Check that proves it |
|---|---|---|
| W1 Ledger | lander/leader practice: each wave-close note lists all flips with seat, row id, hub done second, landed sha and git committer stamp | ledger completeness = flips listed / flips in window = 1.0 at the next wave census; both-clock order agreement printed, not asserted |
| W2 Cite | until W1 exists, position claims cite clock + rank + denominator (form B), latency claims cite the bracket form of Finding 3 | every wave-position claim in studies carries its clock and denominator or a ledger reference |
| W3 Stamp | close-out note per landed row keeps SEEN/READY instants and the burst-tip sha beside the landed sha | stamp completeness = 1.0 over landed rows; READY->LANDED becomes a subtraction and E7-style negatives become decidable |

### Measurable check (recipe-level)

At the first wave close after adopting A: (1) the ledger lists 25/25 flips for a 25-row wave (completeness printed, not asserted); (2) git46-class claims recompute from the ledger by sorting on each clock — if the two orders ever disagree, the disagreement is itself the finding and single-clock ranks are withdrawn until explained; (3) hub-minus-git lag per flip is printed (this wave: 197-212 s, with the 14 s step at the position 11/12 break), so a step like that one is a number on record rather than a reconstruction eight studies deep.

## Risks and open questions

- Hub done seconds, the probe and the first/last labels are brief-stated (2026-12-12) with no board artefact in this clone; a study with board access should re-verify the full 25-flip list — starting with whether git2's `fcef317fe36b` row `t_261212015250a40174` is the unallocated 25th flip (Finding 4) — before any exact full-wave rank for git46 (or any seat) is quoted anywhere without its denominator.
- The READY->LANDED bracket (Finding 3) is conditional on the fleet's squash reading of READY vs landed sha; if a READY in fact named the landed sha, the upper form (<=198 s style) is the correct one for that row. Either way the stamp itself is NIC here and the bracket, not a point value, is the citable form.
- The lag step between positions 11 and 12 (212 s -> 198 s across a 17 s git gap compressed to 3 s on the hub clock) is measured; its cause (queue pause, batching, clock handling in the flip recorder) is not decidable from instants alone and no cause is claimed.
- Sibling fill24 studies own their seats' chains (the other 23 allocations in this same brief); this file neither duplicates nor re-times them beyond the shared wave table, whose hub column is exactly the brief's allocation, sorted this run.
- This row changes no code (FILES = this study only); W1-W3 are leader-side practice plus a follow-up builder row if the ledger is to be mechanical.

## FILES

studies/git46-wave25-landing-1212.md (new, this file only)

## CHECK output

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave25-landing-1212.md` (must be at least 5) — actual output this run (2026-12-12): `60`, exit 0
CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave25-landing-1212.md --today 2026-12-12` (must exit 0) — actual output: `studies/git46-wave25-landing-1212.md: dated=11 oldest=2026-12-09 reference=2026-12-12`, exit 0
CHECK (suite): `python3 -m pytest -q` — actual last line this run (2026-12-12, checker sub-agent then parent re-run after the CHECK-section edit): `5069 passed, 4 skipped, 309 xfailed in 141.94s`, exit 0
READY: branch `burst/t_261212022447bfbe05`, HEAD at study freeze `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`; this study's own commit sha is the commit carrying this file (see `git log -1 -- studies/git46-wave25-landing-1212.md`).
