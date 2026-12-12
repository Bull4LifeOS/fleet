# Wave-29 landing at hub 03:29:17Z: git46's own row is 12th of 24 allocated on both clocks — order identical, lag 232 s, no FIX stated

Slug: `git46-wave29-landing-1212` · Date: 2026-12-12 · Seat: git46 · Row (this study): `t_26121203411518712e` (fill24b, cycle133) · Landed row audited: `t_261212022447bfbe05` (fill24, cycle124)

FILES: studies/git46-wave29-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first content edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new file `studies/git46-wave29-landing-1212.md` for seat git46: the audit trail of its just-landed row `t_261212022447bfbe05`, hub done 2026-12-12T03:29:17Z `(brief)`, inside the 25-row burst wave done 2026-12-12T03:28:45Z-03:29:55Z `(brief)` that zeroed the 24 allocated seats and was probed OPEN=0 at 2026-12-12T03:40:27Z `(brief)`; the row's note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at) graded leg by leg; READY->LANDED latency stated only as far as the surviving clocks allow; first-try vs FIX rounds; evidence table with row ids + note timestamps, at least 5 dated sources, a ranked conclusion (first = do first), stated freeze times, squash equivalence verified not assumed, `git status` showing only this file, READY note with branch/sha + CHECK output. Stand-down first if the same file landed first from another row.
- BEST: reuse-after-audit, study only. The anchors are in this clone: the landed study this row itself produced last cycle (`studies/git46-wave25-landing-1212.md`, 2026-12-12, landed commit `d05d9b962aa2b1420f96932caa52e670a0f2bb69`), the sibling wave-25 seat audit (`studies/git37-wave25-landing-1212.md`, 2026-12-12), the gate a lander mirrors (`superleader/land_gate.py:110-159`, 2026-12-09), and this run's replay of the whole 24-row wave-29 chain plus its 25th git commit in git. No new tool; the ranked recipe names the cheapest evidence standard that makes the next wave's position claims decidable on both clocks.
- DATA: measured this run, 2026-12-12, HEAD `a6574fd0790296ab6ce0027754260338c5213d8e`, branch `burst/t_26121203411518712e`, local freeze 2026-12-12T03:57:33Z (`date -u` this run). Stand-down probe: `studies/git46-wave29-landing-1212.md` absent, brief CHECK red first (`grep` exit 2), `git log --all -- studies/git46-wave29-landing-1212.md` empty — no same-file landing, so this row proceeds. Hub instants (done seconds, the 03:40:27Z probe OPEN=0, the 7 READY rows awaiting verdicts) are brief-supplied and labelled `(brief)` wherever used; no board database is in this clone, so SEEN/READY/FIX note seconds for the landed row are NIC (not in clone), never invented. Reference date 2026-12-12; thresholds tool/model/api 60 days, method 2 years (`tools/study_freshness_check.py:4-8`).
- PLAN: (1) stand-down + slug probe (done); (2) verify the landed commit `d05d9b9` and its squash equivalence by blob md5 + diff to HEAD (done); (3) replay all 24 allocated rows on both clocks (hub done `(brief)` vs git committer), resolving each row id to its single landed commit and checking order, gaps and lags with stdlib `datetime`; (4) identify the 25th commit of the linear git chain and grade what it does and does not prove about the hub wave; (5) rank the evidence standards for wave-position and latency claims; (6) checker sub-agent re-runs the brief CHECK, the freshness check and `python3 -m pytest -q`, holding each done-when line against the file.
- DONE-10/10: slug shown free before writing (CHECK red first, exit 2); evidence table separates git-measured, brief-supplied and NIC legs with freeze times named; every computed number shows its inputs; squash equivalence verified by blob md5 equality + zero-line diff + ancestor check, with its limit stated; at least 5 dated sources inside thresholds (brief `grep -cE` at least 5 and freshness exit 0); ranked recipe with named winner, first step first and a measurable check; `git status` shows only `studies/git46-wave29-landing-1212.md` added (harness `opencode.json` edit restored, not committed — the predecessor `studies/git46-wave25-landing-1212.md:13` records the same precedent); READY line carries branch + a real sha; full suite green with its last line quoted.

## Question

git46's fill24 row `t_261212022447bfbe05` is brief-stated done at 2026-12-12T03:29:17Z `(brief)`, in the 25-row wave 2026-12-12T03:28:45Z-03:29:55Z `(brief)` that zeroed 24 allocated seats and was probed OPEN=0 at 2026-12-12T03:40:27Z `(brief)`. **What does this seat's own chain — filed, landed commit, hub flip, zero-at-probe, refilled by this fill24b row — actually show on each clock, what is the strongest position and latency claim the surviving evidence supports, and is there a FIX round in it?**

## Evidence boundary (read before the tables)

- **In this clone (git-verified this run, 2026-12-12):** landed commit `d05d9b962aa2b1420f96932caa52e670a0f2bb69` (committer `2026-12-11T22:25:25-05:00` = 2026-12-12T03:25:25Z, converted this run), subject naming seat git46 + row `t_261212022447bfbe05`, 1 file +165 (`studies/git46-wave25-landing-1212.md`), parent `38ed789cd8de1cd78b15d1dd592ac53e8166d2df`; the linear 25-commit chain `6fcf5e0cd3638bc74d367e71bce6d547d1a772e0..8818f13a4127bb7b43e9b44c4ecb4869958bdefd` (parent-link checked this run, 25 commits, no break); blob md5 of the landed file at `d05d9b9` and at HEAD both `efe5939e5372903dc2aadb6c3d2f0465`; `studies/` holding 253 tracked entries at the local freeze (counted this run).
- **Brief-supplied only (tier B, no board artefact in this clone):** every hub done second in the allocation table (git46: 2026-12-12T03:29:17Z), the wave window and its "25 flips" count, the first-flip label (git36 first at 03:28:45Z), the leader probe 2026-12-12T03:40:27Z with OPEN=0 for the 24 seats, the 7 READY rows awaiting verdicts (git2/git3/git4/git5/git7/git8/git29) at the same brief freeze, and the git15 pause/FIX note (FIX landed on fleet main `405c3d3`, proof pending next burst run) — evidence only, untouched here. Each is labelled `(brief)` at every use.
- **Row-id clock (convention, stated):** a row id `t_YYYYMMDDHHMMSS...` encodes its filing instant. Filed instants derived this way are labelled "row-id clock" and never presented as board stamps. Tiers: M = measured in git/code this run; B = brief/hub-stated, not re-measurable in clone; NIC = not in clone.
- **Freeze times:** hub wave/probe state frozen as brief-stated in this fill24b brief (probe 2026-12-12T03:40:27Z `(brief)`); local facts (slug absence, commits, blob, `studies/` count) frozen at 2026-12-12T03:57:33Z at HEAD `a6574fd`, whose committer stamp is 2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_261212022447bfbe05` filed | 2026-12-12T02:24:47Z | Row-id clock | Filing instant inside the clone's own convention | Any hub claim/SEEN stamp |
| E2 | Claim / SEEN note seconds for this row | not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`) | Nothing alone — a required gate-input shape, not evidence it occurred | That a checker saw the work, or when |
| E3 | READY note (at/by/sha) for this row | second, author and burst-tip sha not in clone | NIC (form: M, `superleader/land_gate.py:113-115`) | Nothing alone in clone | READY->LANDED latency as a stamp; see Finding 3 for the honest bracket |
| E4 | Landed commit `d05d9b962aa2`, 1 file +165, parent `38ed789c` | committer 2026-12-12T03:25:25Z | M (`git show` this run) | The row's work landed as exactly its allocated file; identity PASS-ID | Any hub note said READY/SEEN — git carries no notes |
| E5 | Squash equivalence: blob at `d05d9b9` == blob at HEAD; `git diff d05d9b9..HEAD -- studies/git46-wave25-landing-1212.md` = 0 lines; `d05d9b9` is an ancestor of HEAD | replayed 2026-12-12 | M (md5 `efe5939e5372903dc2aadb6c3d2f0465` both sides) | Landed content survived unchanged onto this HEAD; the lander's squash, whatever the burst tip was, carried this exact file | Equality with the pre-squash burst tip — that branch is deleted, so the original tip is not re-checkable from this clone (limit stated, per `studies/git26-r3journey-landing-1212.md:114-115` in the predecessor study's citation, 2026-12-12) |
| E6 | Hub LANDED flip for this row (done_at) | 2026-12-12T03:29:17Z | B `(brief)` | Position in the wave (table below); apparent lag vs E4 is 232 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| E7 | FIX after READY (K05 hold) | no FIX second in clone; brief flags no FIX for git46 in this wave (its git15 note is a separate row, FIX `405c3d3` proof pending `(brief)`) | NIC occurrence / B negative | A hold condition that did not fire in any surviving record | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS. First-try is therefore B-grade, and the single landed commit for the file (`git log --all -- <file>` = 1 commit) is the M-grade part |
| E8 | Wave position, hub clock | 12th of the 24 allocated done seconds; 32 s after the first allocated flip (03:28:45Z), 34 s before the last allocated flip (03:29:51Z) | B seconds, arithmetic this run | Position inside the enumerated allocation, denominator attached | Exact rank in the full 25 unless Finding 4's git-side identification is accepted as an inference |
| E9 | Wave position, git clock | 12th commit of the linear 25-commit chain `6fcf5e0..8818f13` (03:24:53Z-03:26:33Z converted); 12th of the 24 allocated in that chain | M (replayed this run) | Position inside the git chain, denominator attached | That the git chain and the hub wave are the same 25 flips — strongly suggested by Finding 4, still an inference across tiers |
| E10 | Refill: this fill24b row `t_26121203411518712e` filed | 2026-12-12T03:41:15Z | Row-id clock | The refill that ends this zero episode; probe-to-refill = 48 s (03:41:15 - 03:40:27), done-to-refill = 718 s (03:41:15 - 03:29:17) | The mechanism between landing and probe — no holding for git46 is readable in this clone, and none is claimed |

Read strictly: E4+E5 are PASS-ID for the landed row. E2, E3 and the occurrence half of E7 are NIC as events in this clone, reconstructable only as the gate's required proof set (`superleader/land_gate.py:110-159`, 2026-12-09). E6 is the only landing-second evidence and it is tier B. Any sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> landed commit (E4) | 02:24:47Z -> 03:25:25Z | 3638 | Row-id clock to M |
| Landed commit (E4) -> hub done (E6) | 03:25:25Z -> 03:29:17Z | 232 | M to B |
| Filed (E1) -> hub done (E6) | 02:24:47Z -> 03:29:17Z | 3870 | Row-id clock to B |
| Hub done (E6) -> probe OPEN=0 | 03:29:17Z -> 03:40:27Z | 670 | B to B |
| Hub done (E6) -> refill filed (E10) | 03:29:17Z -> 03:41:15Z | 718 | B to row-id clock |
| READY -> LANDED | READY second NIC (E3) | **not decidable as a stamp**; bracket in Finding 3 | — |

## Wave table — all 24 allocated done seconds (tier B) with their git committer stamps (tier M)

Computed 2026-12-12 from the brief allocation and one `git log --all` subject replay per row. Every allocated row resolves to exactly one landed commit whose subject names that row id (24/24, this run). The hub order and the git order are identical for all 24 (no inversions, this run); the hub-minus-git lag is 232-233 s for positions 1-11, 232 s at position 12 (git46), then falls steadily to 200 s by position 24.

| Pos (of 24) | Seat | Hub done (B) | Gap (s) | Git commit (M, UTC) | Hub-git lag (s) |
|---|---|---|---|---|---|
| 1 | git36 | 2026-12-12T03:28:45Z | — | 03:24:53Z `6fcf5e0cd363` | 232 |
| 2 | git13 | 2026-12-12T03:28:48Z | 3 | 03:24:56Z `5ce4a3824090` | 232 |
| 3 | git26 | 2026-12-12T03:28:51Z | 3 | 03:24:58Z `08cce03e60e8` | 233 |
| 4 | git49 | 2026-12-12T03:28:54Z | 3 | 03:25:01Z `dbba457a8ec4` | 233 |
| 5 | git39 | 2026-12-12T03:28:57Z | 3 | 03:25:04Z `a7e3029178fb` | 233 |
| 6 | git23 | 2026-12-12T03:28:59Z | 2 | 03:25:07Z `4f03f7afc487` | 232 |
| 7 | git1 | 2026-12-12T03:29:02Z | 3 | 03:25:09Z `07ef445c81d1` | 233 |
| 8 | git37 | 2026-12-12T03:29:05Z | 3 | 03:25:12Z `278dd3beee3b` | 233 |
| 9 | git35 | 2026-12-12T03:29:08Z | 3 | 03:25:15Z `c262a9678553` | 233 |
| 10 | git38 | 2026-12-12T03:29:11Z | 3 | 03:25:18Z `246c51c1e438` | 233 |
| 11 | git34 | 2026-12-12T03:29:14Z | 3 | 03:25:21Z `38ed789cd8de` | 233 |
| 12 | **git46 (this row)** | **2026-12-12T03:29:17Z** | **3** | **03:25:25Z `d05d9b962aa2`** | **232** |
| 13 | git33 | 2026-12-12T03:29:20Z | 3 | 03:25:31Z `6bbca5e290f1` | 229 |
| 14 | git32 | 2026-12-12T03:29:23Z | 3 | 03:25:35Z `6533d20d71a4` | 228 |
| 15 | git43 | 2026-12-12T03:29:26Z | 3 | 03:25:38Z `a60d7a449f85` | 228 |
| 16 | git27 | 2026-12-12T03:29:29Z | 3 | 03:25:41Z `e746074c75f1` | 228 |
| 17 | git28 | 2026-12-12T03:29:32Z | 3 | 03:25:45Z `8658839faede` | 227 |
| 18 | git21 | 2026-12-12T03:29:35Z | 3 | 03:25:48Z `eb0cfe72c4d3` | 227 |
| 19 | git30 | 2026-12-12T03:29:38Z | 3 | 03:25:54Z `59dfaf829be3` | 224 |
| 20 | git40 | 2026-12-12T03:29:41Z | 3 | 03:26:00Z `59c38b0edfe7` | 221 |
| 21 | git50 | 2026-12-12T03:29:44Z | 3 | 03:26:11Z `3f1d0c0777b8` | 213 |
| 22 | git25 | 2026-12-12T03:29:46Z | 2 | 03:26:15Z `5cb792f6e077` | 211 |
| 23 | git22 | 2026-12-12T03:29:49Z | 3 | 03:26:27Z `55e7985bc014` | 202 |
| 24 | git24 | 2026-12-12T03:29:51Z | 2 | 03:26:31Z `1a1c07f407ac` | 200 |

Allocated hub span: 66 s (03:28:45Z-03:29:51Z), 23 gaps 3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,2 (mean 66/23 = 2.87 s, computed this run). Allocated git span: 98 s (03:24:53Z-03:26:31Z). The lag compression is in the second half: git gaps widen (e.g. 11 s before git50, 12 s before git22) while hub gaps stay at 2-3 s, so the lag falls from 232 s at git46 to 200 s at git24 with no order inversion anywhere.

## Findings

1. **Git identity for the landed row is clean, single-file and squash-verified.** Commit `d05d9b962aa2` (2026-12-12T03:25:25Z, tier M) resolves, is an ancestor of HEAD `a6574fd`, names row `t_261212022447bfbe05` in its subject, adds only `studies/git46-wave25-landing-1212.md` (+165), and its blob is byte-identical to HEAD's (md5 `efe5939e5372903dc2aadb6c3d2f0465`, zero-line diff, E5). No wrong-SHA land hides in this row. The limit travels with the claim: the deleted burst branch means equality with the pre-squash tip is not re-checkable here.
2. **The two clocks keep the same order for all 24 allocated rows.** Hub done seconds `(brief)` and git committer stamps (M) sort identically, 24/24 with no inversion (this run); git46 is 12th on both clocks (E8, E9). Position is therefore evidence on either clock — but a rank quoted without its clock and denominator is still wrong by construction, because the full-wave denominator here is 25 (Finding 4), not 24.
3. **READY->LANDED latency is a bracket, not a stamp.** The READY second is NIC (E3). What the tiers license: filed->done is 3870 s, so a READY posted after filing gives READY->LANDED <= 3870 s; and under the fleet's squash reading (READY names the burst tip, the lander mints the landed sha — cited in the predecessor study `studies/git46-wave25-landing-1212.md:91`, 2026-12-12), the READY preceded the landed commit at 03:25:25Z, so READY->hub-done > 232 s. The honest form is 232 s < READY->LANDED <= 3870 s (conditional on that squash reading, stated).
4. **The 25th flip is identifiable in git at the tail of the chain and unallocated in the brief.** The linear chain `6fcf5e0..8818f13` holds exactly 25 commits (parent-link checked, this run): the 24 allocated rows plus git6's commit `8818f13a4127bb7b43e9b44c4ecb4869958bdefd` (row `t_2612120253140d8cbe`, git stamp 2026-12-12T03:26:33Z, parent = git24's allocated commit `1a1c07f4`, a 2 s git gap), sitting after git24 on the git clock. That makes the git-chain span 03:24:53Z-03:26:33Z (100 s) with git36 first and git6 last, and the allocated git span 98 s inside it. Inference, labelled as such: if this git6 commit is the brief's 25th hub flip, its hub second lies in (03:29:51Z, 03:29:55Z], inside the brief's stated window end, and git46's full-wave rank is still 12th of 25 — this wave's extra commit does not move git46, unlike the previous wave where the extra commit sat mid-chain. No hub second for git6 is invented here.
5. **First-try at landing grade, FIX rounds NIC.** The landed row's file has exactly one commit in `git log --all` history (this run), and the brief flags no FIX for git46 in this wave (its only FIX mention is the separate git15 row, `405c3d3` proof pending `(brief)`). So: no FIX round is stated for git46 (tier B negative) and exactly one landing commit exists (tier M). "`git46 landed first-try, PASS`" would overstate both halves; "one landed commit, no FIX stated" is the decidable form (E7).
6. **The refill lag is short and observed at both ends.** Done `(brief)` 03:29:17Z -> probe OPEN=0 `(brief)` 03:40:27Z is 670 s; done -> this fill24b row filed (row-id clock) 03:41:15Z is 718 s (E10). What remains unobserved is only the mechanism between landing and probe. The 7 READY rows awaiting verdicts `(brief)` are cited at this brief's freeze only; this study neither lands nor judges them, and the git15 PAUSED/FIX row named in its brief is evidence-only here, untouched.

## Prior work read (fleet first, cited not duplicated)

1. Same seat, previous cycle — `studies/git46-wave25-landing-1212.md` (2026-12-12): the landed row audited here is exactly the row that produced that study; its own chain (filed 02:24:47Z row-id clock, landed commit `d05d9b9`, its recorded CHECK section at its lines 160-165) is the subject of E1-E7 above. This study audits that landing; the earlier subject row's chain is cited there, not re-derived.
2. Sibling wave-25 seat audit — `studies/git37-wave25-landing-1212.md` (2026-12-12): tier discipline (M/B/NIC per leg), pair-by-row-id rule, and denominator rule. Applied here with both clocks instead of one.
3. Squash-blob method — `studies/git26-r3journey-landing-1212.md` (2026-12-12) as cited at `studies/git46-wave25-landing-1212.md:34,100`: blob md5 + zero diff proves landed content == HEAD, never equality with the deleted burst tip. Used verbatim at E5.
4. Earlier wave-25 proof audit — `studies/wave25-audit-complete-1210.md` (2026-12-12) and its test `tests/test_wave25_proof_completion_1210.py` (2026-12-11): strict evidence leg NIC in clone for the same reason (E2/E3 here).
5. Land gate — `superleader/land_gate.py:110-159` (2026-12-09): newest READY decides, sha prefix-match, SEEN in window, no later FIX. The required proof set the lander mirrors; reconstructed here, never claimed as observed.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:4-8`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill24b brief (allocation done seconds, 25-flip wave window, 03:40:27Z probe OPEN=0, 7 READY awaiting verdicts, git15 `405c3d3` note) | 2026-12-12 | row `t_26121203411518712e` `(brief)` | tool (60d) | E6, E8, E10 inputs; wave table hub column; labelled brief-supplied throughout |
| 2 | This run's git replay at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (25-commit chain, per-row subject replay, blob md5, ancestor checks; local freeze 2026-12-12T03:57:33Z) | 2026-12-12 | measured this run | tool (60d) | E4, E5, E9; wave table git column; lags and gaps |
| 3 | Landed row's own study (same seat, previous cycle) | 2026-12-12 | `studies/git46-wave25-landing-1212.md` (commit `d05d9b962aa2b1420f96932caa52e670a0f2bb69`) | tool (60d) | E1 context; Finding 3 squash-reading citation at its line 91 |
| 4 | Sibling wave-25 seat audit (git37, same landing wave family) | 2026-12-12 | `studies/git37-wave25-landing-1212.md` (commit `278dd3beee3b958e5a9d2f340f7b09af6f0b03c8`) | tool (60d) | Tier discipline; denominator rule at E8 |
| 5 | Squash-blob verification method (fill21 study) | 2026-12-12 | `studies/git26-r3journey-landing-1212.md` | tool (60d) | E5 method and its stated limit |
| 6 | Earlier wave-25 proof audit + test (strict evidence leg NIC in clone) | 2026-12-12 | `studies/wave25-audit-complete-1210.md`; `tests/test_wave25_proof_completion_1210.py` (2026-12-11) | tool (60d) | E2/E3 NIC grading precedent |
| 7 | Land gate (the proof set a lander mirrors) | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | E2, E3, E7 rule forms; Finding 3 reading |
| 8 | Study freshness checker spec | 2026-12-10 | `tools/study_freshness_check.py:4-8`, commit `1a4a4c6` | tool (60d) | Age classes; dated tally |

In-threshold dated sources: 8 (rows 1-8). Proven math, any age (not counted): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled M+B and never pairs identity; a rank inside a subset orders only that subset, and its denominator travels with it; mean spacing is span divided by (n-1) gaps — each applied with its inputs shown.

## Ranked conclusion (evidence standards for wave-position and latency claims; winner first)

Criteria (each scored 1-5, 5 best): **C1** completeness (decides the claim inside the full wave) x0.35 · **C2** decidability (a reader can recompute the claim from cited instants) x0.25 · **C3** cost (5 = cheapest, leader-side practice) x0.15 · **C4** attribution (stamps survive for the next timeline) x0.15 · **C5** gate safety (no land-gate semantics weakened) x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.15) | C4 (0.15) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Two-clock wave ledger: at each wave close the lander/leader note lists every flip (seat, row id, hub done second, landed sha, git committer stamp); position and lag claims sort that list on both clocks** | 5 | 5 | 2 | 5 | 5 | **4.55** |
| 2 | B. Dual-clock citation from surviving records (both clocks + lag range + denominator) — the strongest form available today, used in this study | 3 | 4 | 5 | 3 | 5 | **3.75** |
| 3 | C. Single-clock rank with denominator (hub seconds only, e.g. "12th of 24 allocated") | 2 | 3 | 5 | 2 | 5 | **3.00** |
| 4 | D. Bare rank or "first-try landed" label from memory, no clock or denominator cited | 1 | 1 | 5 | 1 | 2 | **1.70** |

Totals recomputed this run (each row: sum of score x weight; A 1.75+1.25+0.30+0.75+0.50 = 4.55; B 1.05+1.00+0.75+0.45+0.50 = 3.75; C 0.70+0.75+0.75+0.30+0.50 = 3.00; D 0.35+0.25+0.75+0.15+0.20 = 1.70).

### Winner (first = do first)

**Option A — publish the two-clock ledger at wave close, so "Nth of the wave" and commit-to-flip lag are sorts and subtractions, not reconstructions.** Findings 2 and 4 are the evidence: the surviving records already agree on order (24/24, no inversions) and this wave's extra commit sits at the tail (so git46 is 12th of 24 allocated and, under the labelled inference, 12th of 25 in git), yet the hub second of that 25th flip, the lag step after position 12, and every READY second still have to be bracketed or inferred across tiers. Option B is the correct interim citation form (this study uses it at every position and latency claim) and ranks second for exactly that reason; Option A removes the undecidability at its source for the price of one note per wave.

| Step | Action | Check that proves it |
|---|---|---|
| W1 Ledger | lander/leader practice: each wave-close note lists all flips with seat, row id, hub done second, landed sha and git committer stamp | ledger completeness = flips listed / flips in window = 1.0 at the next wave census; both-clock order agreement printed, not asserted |
| W2 Cite | until W1 exists, position claims cite clock + rank + denominator (form B), latency claims cite the bracket form of Finding 3 | every wave-position claim in studies carries its clock and denominator or a ledger reference |
| W3 Stamp | close-out note per landed row keeps SEEN/READY instants and the burst-tip sha beside the landed sha | stamp completeness = 1.0 over landed rows; READY->LANDED becomes a subtraction and E7-style negatives become decidable |

### Measurable check (recipe-level)

At the first wave close after adopting A: (1) the ledger lists 25/25 flips for a 25-row wave (completeness printed, not asserted); (2) git46-class claims recompute from the ledger by sorting on each clock — if the two orders ever disagree, the disagreement is itself the finding and single-clock ranks are withdrawn until explained; (3) hub-minus-git lag per flip is printed (this wave: 200-233 s, with the second-half compression from 232 s at position 12 to 200 s at position 24), so a step like that one is a number on record rather than a reconstruction eight studies deep.

## Risks and open questions

- Hub done seconds, the probe and the first-flip label are brief-stated (2026-12-12) with no board artefact in this clone; a study with board access should re-verify the full 25-flip list — starting with whether git6's `8818f13a4127` row `t_2612120253140d8cbe` is the unallocated 25th flip (Finding 4) — before any exact full-wave rank for git46 is quoted anywhere without its denominator.
- The READY->LANDED bracket (Finding 3) is conditional on the fleet's squash reading of READY vs landed sha; if a READY in fact named the landed sha, the upper form (<=232 s style) is the correct one for that row. Either way the stamp itself is NIC here and the bracket, not a point value, is the citable form.
- The lag compression in the second half (232 s at position 12 falling to 200 s at position 24 while hub gaps stay 2-3 s and git gaps widen to 11-12 s) is measured; its cause (queue pause, batching, clock handling in the flip recorder) is not decidable from instants alone and no cause is claimed.
- Sibling fill24b studies own their seats' chains (the other 23 allocations in this same brief); this file neither duplicates nor re-times them beyond the shared wave table, whose hub column is exactly the brief's allocation, sorted this run.
- This row changes no code (FILES = this study only); W1-W3 are leader-side practice plus a follow-up builder row if the ledger is to be mechanical.

## FILES

studies/git46-wave29-landing-1212.md (new, this file only)

## CHECK output

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave29-landing-1212.md` (must be at least 5) — actual output this run (2026-12-12, checker sub-agent): `60`, exit 0
CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave29-landing-1212.md --today 2026-12-12` (must exit 0) — actual output: `studies/git46-wave29-landing-1212.md: dated=11 oldest=2026-12-09 reference=2026-12-12`, exit 0
CHECK (suite): `python3 -m pytest -q` — actual last line this run (2026-12-12, checker sub-agent then parent re-run after the CHECK-section edit): `5069 passed, 4 skipped, 309 xfailed in 124.10s (0:02:04)`, exit 0
READY: branch `burst/t_26121203411518712e`, HEAD at study freeze `a6574fd0790296ab6ce0027754260338c5213d8e`; this study's own commit sha is the commit carrying this file (see `git log -1 -- studies/git46-wave29-landing-1212.md`).
