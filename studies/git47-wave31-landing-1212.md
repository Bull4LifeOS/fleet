# SL-GOAL study: git47 wave-31 landing chain, 2026-12-12 04:12 wave (fill16)

Study date: 2026-12-12
Seat: git47 · This study row: `t_261212041858982978` (SL-GOAL fill16, cycle137 replacements) · Slug: `studies/git47-wave31-landing-1212.md`
Subject row: `t_26121203164200e071` (seat git47, SL-GOAL fill15) — brief-supplied done 2026-12-12T04:12:49Z; its landed file is `studies/git47-wave28-landing-1212.md`, landed commit `ff037d60a4f99ddf3b2affe2a9ef1f163147d841` (2026-12-12T04:09:44Z, tier M).

Board goal in this row's own terms (quote, not a tool copy): sixteen seats zeroed by the 04:13Z landing wave each take one study from hub row/note evidence to dated sources plus a ranked conclusion; cite row ids + note timestamps; state freeze times; never invent numbers. LANDED shas are the lander's note text — verify squash equivalence yourself.

FILES: studies/git47-wave31-landing-1212.md (new, this study only)

## STUDY note (5 parts, FIRST-GO, before any content edit on this row)

- **ASKS:** Reconstruct the subject row's note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at) for `t_26121203164200e071`, its READY->LANDED latency, and first-try vs FIX-rounds; then >=5 dated sources and a ranked fleet lesson (first = do first). Done when this file carries the evidence table with timestamps, the wave arithmetic, `git status` shows only this file added, and the READY note carries branch/sha + CHECK output.
- **BEST:** Extend this seat's own predecessor study, do not rebuild it. `studies/git47-wave28-landing-1212.md` (2026-12-12, the subject row's own landed file) already separates git and hub clocks for this seat and grades its legs M/B/NIC; `studies/git8-wave30-landing-1212.md` (2026-12-12) shows the same chain shape for a wave-30 sibling. The gap only this file fills: joining the 2026-12-12T04:12:13Z-04:13:10Z hub wave to the 2026-12-12T04:09:16Z-04:10:09Z git burst for this exact row id, and testing order preservation across all 16 enumerated seats.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (branch `burst/t_261212041858982978`): subject commit `ff037d60a4f99ddf3b2affe2a9ef1f163147d841` resolves, is an ancestor of HEAD, adds exactly 1 file (145 insertions), and its file blob equals HEAD's blob for that path. Brief-supplied (tier B, hub): subject LANDED 2026-12-12T04:12:49Z, full wave 25 flips 2026-12-12T04:12:13Z-04:13:10Z, leader probe 2026-12-12T04:18:25Z OPEN=0 each. `tools/test_study_door.py` named by FIRST-GO is absent in this worktree (measured 2026-12-12: `ls` exits non-zero), so this note is embedded per precedent and the door is not claimed to pass.
- **PLAN:** (1) stand-down check — allocated slug absent on this HEAD (measured 2026-12-12: brief CHECK `grep` exits 2 on the missing file before writing, the red state); (2) replay the subject commit in git (resolve, ancestor, parent, files, committer UTC converted from -05:00, blob equality vs HEAD); (3) grade each chain leg M (git/code) vs B (hub brief) vs NIC (not in clone), READY/SEEN/FIX seconds included; (4) tabulate the subject's position among the 16 LANDED seconds the brief enumerates and test git-order vs hub-order across all 16; (5) ranked conclusion with named winner and first executable step; (6) checker sub-agent re-runs the brief CHECK, the freshness tool, and the full suite.
- **DONE-10/10:** file exists non-empty; stand-down clean for this slug; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave31-landing-1212.md` >= 5; `python3 tools/study_freshness_check.py studies/git47-wave31-landing-1212.md` exit 0; >=5 dated in-threshold sources; ranked conclusion with a named winner and first executable step; committed diff is this studies file only; full suite green (`python3 -m pytest -q`).

## Question

For git47's subject row `t_26121203164200e071` (brief-supplied done 2026-12-12T04:12:49Z): what is its claim/SEEN -> READY -> LANDED chain on named clocks, what is its READY->LANDED latency, was it first-try or a FIX round, and where does it sit in the 57s wave? Out of scope: the 36 READY rows still awaiting verdicts, the git15 paused row with its FIX row, and git21/git41's separate blocked rows — brief context only, cited at freeze, never touched.

Freeze times, stated once: hub flip window 2026-12-12T04:12:13Z-2026-12-12T04:13:10Z (57s, 25 rows, brief tier B); leader probe 2026-12-12T04:18:25Z OPEN=0 each (brief tier B); git burst window 2026-12-12T04:09:16Z-04:10:09Z (53s, 25 commits, tier M this run); this worktree HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` replayed 2026-12-12; layout freeze 2026-12-12T04:56:40Z (measured `date -u` this run). Brief context at freeze (tier B): 36 READY rows still awaited verdicts, git15 row with WORKFLOW-PATCH proof landed 2026-12-12T04:01:19Z and FIX row `t_261212021054a428f4` DONE (fleet main `3adb381`), orchestrator resume pending engine, 7 HELP-blocked still blocked. Every count below is true only at its named freeze.

## Prior work read first (cite, do not duplicate)

1. Same-seat predecessor (git47, fill15 — the subject row itself) — `studies/git47-wave28-landing-1212.md:11-17,23,33-48,50-58,122-134` (2026-12-12): filed->commit vs commit->LANDED on disjoint named clocks for the 03:13 wave (2777s vs 203s); hub seconds stay tier B; READY/SEEN/FIX seconds NIC.
2. Sibling wave-30 audit (git8, fill5) — `studies/git8-wave30-landing-1212.md:14-25,233-245` (2026-12-12): same chain shape with hub and git clocks kept separate, stand-down + freeze discipline, sources S1-S7.
3. Lander mirror (code, re-read 2026-12-12) — `superleader/land_gate.py:110-159`: newest READY decides; FIX after READY holds (`:134-137`); READY sha must prefix-match head (`:139-143`); SEEN between previous READY and this one is the normal evidence leg (`:145-147`).
4. Supervisor posting semantics (code, re-read 2026-12-12) — `burst/supervisor.py:490-491`: after a green pytest run and a successful push, SEEN (carrying agent turn seconds) then READY `<branch> <sha>` are posted in the same breath. Agent-seconds is turn time, not a clock leg.
5. Freshness rule — `tools/study_freshness_check.py:4-8,73-77` (2026-12-12): tool sources stale after 60d, method sources after 2y, judged from the file's Study date.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-stated 2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git47-wave31-landing-1212.md`; row `t_261212041858982978` | File absent at HEAD `f4ea304727ec` before writing (measured 2026-12-12): no stand-down for this slug | M |
| E1 | Subject row `t_26121203164200e071`; row-id stamp 2026-12-12T03:16:42Z | Filing instant by the row-id convention the predecessor uses (`studies/git47-wave28-landing-1212.md:40`) | M (row id) |
| E2 | Subject commit `ff037d60a4f99ddf3b2affe2a9ef1f163147d841`, committer 2026-12-11T23:09:44-05:00 = 2026-12-12T04:09:44Z; parent `86552c1263bbbd04fbe3cbfcb0510c5d1780967b`; 1 file `studies/git47-wave28-landing-1212.md`, 145 insertions; subject names seat git47 + subject row id (`git show` this run) | Git-clock landing of the subject work: exactly its allocated file. Parent `86552c1` is git7's mirror-recovery study — adjacency in the burst, not evidence the subject waited on a mirror | M |
| E3 | Squash/content equivalence: blob of subject file at E2 = blob at HEAD (`5f107a142a0c281669ea429bd39dc9d5f13f2d7b` both sides, measured 2026-12-12); child `00167a07e33a` (git17) has parent E2 | The landed sha on main carries byte-identical content to HEAD; the chain is continuous, no content drift after landing | M |
| E4 | Claim/SEEN and READY notes for `t_26121203164200e071` (at/by/sha seconds) | Required form exists in code (`burst/supervisor.py:490-491`; `land_gate.py:110-159`); the subject's own READY line is the placeholder at `studies/git47-wave28-landing-1212.md:145`. Hub note text/seconds are not in this clone (`.superleader/` excluded) | NIC |
| E5 | LANDED (done) 2026-12-12T04:12:49Z for `t_26121203164200e071` | Hub LANDED clock as allocated in this fill16 brief; stays B, never upgraded | B |
| E6 | Wave window 2026-12-12T04:12:13Z-04:13:10Z, 25 rows flipped (57s span); git18 is the last flip of the wave (brief); allocation enumerates 16 seats | Brief-supplied wave frame; E5 sits inside it, 21s before its end and 36s after its start | B + D |
| E7 | Leader probe 2026-12-12T04:18:25Z: OPEN=0 for each of the 16 named seats | Freeze of the zero-open census behind fill16; 336s after E5 (D) | B + D |
| E8 | FIX rounds for the subject row | Brief marks no FIX for git47; it flags git21/git41's separate blocked rows (different row ids, same seats) and the burst itself contains git5's round-2 recovery commit `822d678` (M) — burst cleanliness is therefore not inferred. Hub FIX history itself is NIC, so this is a tier-B negative, not a per-row PASS | B (negative) |
| E9 | Brief context rows (36 READY awaiting verdicts, git15 WORKFLOW-PATCH proof 2026-12-12T04:01:19Z + FIX row `t_261212021054a428f4` DONE on fleet main `3adb381`, 7 HELP-blocked) | Cited at freeze above; evidence only, not touched by this study. Commit `3adb381` (M) is the child of the wave's last enumerated commit `ff871c1`, committer 2026-12-12T04:14:26Z — after the hub window closes, so the engine fix is the first post-wave main commit, not part of the 57s flip drain | B + M |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E1 row-id stamp) -> git commit (E2) | 3182s (53m02s) | 94.51% |
| Git commit (E2) -> hub LANDED (E5) | 185s | 5.49% |
| Filed -> LANDED (total) | 3367s (56m07s) | 100% |

READY->LANDED latency, honestly graded: the READY second is NIC (E4), so no READY->LANDED duration is computable in this clone. The shortest verifiable proxy is the commit->LANDED leg above: 185s (D on M+B). Any sentence quoting a READY->LANDED number for this row would invent the READY timestamp; this study does not write one. Note the predecessor's same-shaped proxy for the 03:13 wave was 203s (`studies/git47-wave28-landing-1212.md:58`) — the proxy moved by -18s between waves, still one named-clock leg, never agent-seconds.

## Wave position — the 16 LANDED seconds the brief enumerates

All seconds tier B (brief, 2026-12-12); order, gaps and git pairing computed 2026-12-12. The full wave is brief-stated as 25 flips in 57s; the allocation enumerates 16 seats, so position is stated as 16 of 16 enumerated, never 16 of 25. Git committer stamps (tier M, converted from -05:00) are paired by the row id inside each commit subject — the only licensed pairing.

| Pos (of 16) | Seat | Hub LANDED (B) | Gap from prev (s) | Git commit (M, UTC) | Commit->LANDED lag (s, D) |
|---|---|---|---|---|---|
| 1 | git14 | 2026-12-12T04:12:21Z | — | 2026-12-12T04:09:25Z `c791499fb637` | 176 |
| 2 | git20 | 2026-12-12T04:12:30Z | 9 | 2026-12-12T04:09:32Z `e846c8247b60` | 178 |
| 3 | git34 | 2026-12-12T04:12:33Z | 3 | 2026-12-12T04:09:34Z `15d78e21bc66` | 179 |
| 4 | git48 | 2026-12-12T04:12:37Z | 4 | 2026-12-12T04:09:37Z `430e4977917c` | 180 |
| 5 | git33 | 2026-12-12T04:12:39Z | 2 | 2026-12-12T04:09:39Z `72e3292738f0` | 180 |
| 6 | git37 | 2026-12-12T04:12:42Z | 3 | 2026-12-12T04:09:41Z `86de7de745dd` | 181 |
| 7 | **git47 (subject)** | **2026-12-12T04:12:49Z** | **7** | **2026-12-12T04:09:44Z `ff037d60a4f9`** | **185** |
| 8 | git17 | 2026-12-12T04:12:51Z | 2 | 2026-12-12T04:09:46Z `00167a07e33a` | 185 |
| 9 | git16 | 2026-12-12T04:12:54Z | 3 | 2026-12-12T04:09:57Z `194600737ae4` | 177 |
| 10 | git21 | 2026-12-12T04:12:56Z | 2 | 2026-12-12T04:09:59Z `78ee31141c00` | 177 |
| 11 | git41 | 2026-12-12T04:12:58Z | 2 | 2026-12-12T04:10:01Z `214a91acf272` | 177 |
| 12 | git19 | 2026-12-12T04:13:01Z | 3 | 2026-12-12T04:10:03Z `fc4cd6ff7f6b` | 178 |
| 13 | git42 | 2026-12-12T04:13:03Z | 2 | 2026-12-12T04:10:04Z `e706201a062f` | 179 |
| 14 | git24 | 2026-12-12T04:13:05Z | 2 | 2026-12-12T04:10:06Z `0d00abf41c50` | 179 |
| 15 | git36 | 2026-12-12T04:13:08Z | 3 | 2026-12-12T04:10:08Z `b7871b562f69` | 180 |
| 16 | git18 | 2026-12-12T04:13:10Z | 2 | 2026-12-12T04:10:09Z `ff871c1fc235` | 181 |

Computed 2026-12-12 (D on B hub seconds, M git stamps): enumerated span 49s (mean gap 49/15 = 3.27s; gaps 9,3,4,2,3,7,2,3,2,2,3,2,2,3,2; median 3s). Full-wave mean gap on the brief's 25 flips: 57/24 = 2.38s. Git span for the same 16 commits: 44s (mean gap 44/15 = 2.93s); full git burst 2026-12-12T04:09:16Z-04:10:09Z is 53s. Subject position: 7th of 16 enumerated, +28s into the enumerated window, 21s before its end, 36s after the full window's start (2026-12-12T04:12:13Z).

**Order preservation (the finding, repeated).** Sorting the 16 enumerated rows by git committer stamp (M) gives exactly the hub LANDED order (B): 16 of 16 rows matched by row id in commit subjects, 0 inversions (measured 2026-12-12). The commit->LANDED lag per row (D) runs 176-185s (median 179s, mean 179.5s); excluding the subject pair git47/git17 (185s each, joint maximum), the remaining 14 lags are a tight 176-181s (mean 178.7s). Unlike the 03:13 wave, where the first flip carried the maximum lag (234s, `studies/git47-wave28-landing-1212.md:84`), here the first enumerated flip git14 carries the minimum lag (176s) — there is no stable first-flip offset to model across waves. The subject's 7s hub gap after git37 occurs over a 3s git gap that contains the unenumerated git7 commit `86552c1` at 2026-12-12T04:09:42Z (M), so at least part of that gap is interleave, not drain pause; the residual lag jump to 185s is the wave's only lag excursion and it persists into git17 before dropping back to 177s at git16, after an 11s git pause (04:09:46Z->04:09:57Z, zero commits of any kind in the 25-commit range) that the hub drain did not follow.

**The nine unenumerated commits.** The git range `5842480^..ff871c1` on main contains exactly 25 commits (measured 2026-12-12): the 16 enumerated seats plus 9 commits interleaved in git order — `5842480` (git4 SL-F), `2990836` (git11 SL-PLAN), `6bef4fb` (git3 SL-E), `6c6a4df` (git12 SL-PLAN), `9b195f1` (git10 SL-PLAN), `74beb8a` (git1 wave29), `822d678` (git5 round-2), `eda106d` (git6 SL-X), and `86552c1` (git7 mirror-recovery, the subject's parent). The count matches the brief's 25 flips exactly. Hypothesis (labelled, not asserted): these 9 are the other 9 flips, interleaved in git order — e.g. the 9s hub gap before git20 sits over the plan commits, and the 7s hub gap before the subject sits partly over `86552c1`. Their hub seconds are not in the brief or the clone, so no "16 of 25" claim is made from it.

## Findings

1. **The chain is commit-dominated, on two clocks that must stay named.** Filed->commit is 3182s (94.51%, D) against commit->LANDED 185s (5.49%, D). Substituting the git clock for the hub clock would move the subject 185s earlier than its LANDED second (commit 2026-12-12T04:09:44Z vs LANDED 2026-12-12T04:12:49Z), and 185s is also how far before its wave window opens in git time (window start 2026-12-12T04:12:13Z) the commit sits — the burst is fully pushed before the drain starts. Same separation the predecessor required for the 03:13 wave (`studies/git47-wave28-landing-1212.md:90`).
2. **Git identity is clean and squash-equivalent.** E2/E3: single commit, single allocated file, blob identical to HEAD, parent is the preceding burst commit and child is the next enumerated commit (`00167a0`). The lander's note-text sha is NIC, but the content it certified is byte-identical on main — equivalence is proven at content level, which is the level a clone can decide.
3. **READY->LANDED latency is not computable in clone; the 185s proxy must be labelled as such.** READY/SEEN seconds are NIC (E4). The brief's common audit asks for the latency; the honest answer is the proxy leg with its tiers (M commit, B LANDED), mirroring the predecessor's NIC grading (`studies/git47-wave28-landing-1212.md:92`). The proxy also carries a wave-specific caveat this wave: at 185s the subject sits at the joint maximum lag, so quoting the wave median (179s) for this row would misstate it by 6s.
4. **No FIX round is visible for the subject; first-try is a tier-B negative, not a PASS.** The brief flags git21/git41's blocked rows (separate row ids on the same seats) and the burst contains git5's round-2 recovery (E8), neither for git47's subject row. But hub FIX history is NIC and the landed file's prose mentions FIX as analysis, so "landed first-try" stays B-negative — the same discipline as the predecessor's "none stated is never PASS".
5. **Push order == flip order for the enumerated 16, with a 176-181s lag band and one 185s excursion at the subject.** Zero inversions across 16 rows (M vs B) repeats the 03:13 wave's strongest cross-clock pairing evidence, and the 25-commit git range matching the brief's 25 flips licenses the nine-commit hypothesis above as a hypothesis only. The subject's mid-wave position (7 of 16 enumerated, +28s) is drain order, not seat speed: its commit is the 7th of the enumerated commits as well. New vs the predecessor: the first-flip lag offset does not repeat (minimum here, maximum at 03:13), so per-wave lag bands must be measured wave by wave, never carried over.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git and hub clocks separate and named; EVID — decidable from row-id-joined stamps already required; COST — cycles saved on the next landing-wave audit; REUSE — uses landed gates/checks, builds nothing new.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. Capture the lander-visible proof at flip time, row-id keyed (newest READY branch/sha, SEEN second, FIX-check result, branch head sha) before the burst branch dies (winner) | 4 | 5 | 5 | 5 | **19** |
| 2 | B. Pair git and hub clocks by row id only, test order preservation + lag bands per wave, and report proxy legs labelled (commit->LANDED 185s here) never as READY->LANDED | 5 | 5 | 4 | 4 | 18 |
| 3 | C. State positions only over the enumerated subset ("16 of 16 enumerated, +28s") and name unenumerated commits (the nine in the wave table above) as labelled hypotheses | 4 | 4 | 4 | 5 | 17 |
| 4 | D. REJECTED: quote READY->LANDED latency, first-try PASS, or "16 of 25" from clone/brief evidence that does not carry those seconds | 1 | 1 | 3 | 2 | 7 |

**Winner: A.** Findings 3-4 are the deciding evidence, and Finding 5 sharpens them: for this row the READY second, the SEEN second and any FIX history are NIC forever from clone evidence, and 9 of the wave's 25 flips are not even enumerated in any brief here — only the landed commits survive. That is exactly the predecessor's verdict at 203s scale (`studies/git47-wave28-landing-1212.md:107`), repeated here at 185s scale with the nine-commit gap and the non-repeating first-flip offset added. A costs one capture at flip time, when the lander already holds every leg. B follows because Finding 5 shows the pairing test is decidable today from stamps both sides already post. C is B's reporting discipline. D is refuted by Findings 3-4 and E8.

### First executable step (follow-up builder row)

On the next landing-wave study: table each row as row-id | filed stamp | git commit sha + committer clock | hub LANDED clock + window, with provenance (M/B/D/NIC) per cell; run the order-preservation check (git order vs hub order, inversion count, lag min/max/median and whether the excursion sits at the first flip or mid-wave); count the git burst range and name every unenumerated commit as a labelled hypothesis; check: no cell carries a slug-derived wave name, every duration sums filed->LANDED on disjoint legs, irregular hub gaps are explained by interleave or named as drain pauses, and the brief CHECK + freshness checker pass on the file.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Tool, 2026-12-12: this row's fill16 brief — allocation, LANDED clocks, wave window, probe, context rows | 2026-12-12 | row `t_261212041858982978` brief | tool (60d) | E5/E6/E7/E9, always labelled B |
| S2 | Tool, 2026-12-12: subject commit in-clone (committer clock, parent, file, blob vs HEAD) | 2026-12-12 | `ff037d60a4f9` (`git show`/`git rev-parse` this run) | tool (60d) | E2/E3 chain legs |
| S3 | Method, 2026-12-12: same-seat predecessor study (03:13 wave chain, clock separation, NIC discipline) | 2026-12-12 | `studies/git47-wave28-landing-1212.md:11-17,40-44,54-58,93,107` | method (2y) | E1/E4; Findings 1,3,4,5 |
| S4 | Method, 2026-12-12: sibling wave-30 audit (chain shape, named clocks, stand-down discipline) | 2026-12-12 | `studies/git8-wave30-landing-1212.md:14-25,233-245` | method (2y) | Chain-shape precedent |
| S5 | Tool, 2026-12-12: lander mirror + supervisor posting semantics, re-read this run | 2026-12-12 | `superleader/land_gate.py:110-159`; `burst/supervisor.py:490-491` | tool (60d) | E4/E8 form; agent-seconds semantics |
| S6 | Tool, 2026-12-12: git burst replay across all 16 enumerated rows + 25-commit range count (commit stamps, order test, lag band, unenumerated nine) | 2026-12-12 | `git log` this run, HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` | tool (60d) | Wave table; Finding 5; nine-commit hypothesis |
| S7 | Tool, 2026-12-12: freshness rule + this worktree at HEAD (slug absence, branch, clean-tree checks) | 2026-12-12 | `tools/study_freshness_check.py:4-8,73-77`; HEAD `f4ea304727ec` (`git status`/`ls` this run) | tool (60d) | E0; stand-down; source-age rule |

Dated sources inside their class: S1-S7 = 7. Proven math (flagged, any age, not counted): interval subtraction on one clock; leg-share = leg / sum of disjoint clock legs on the same row; mean gap = span / (n-1) on one clock; order test = absence of inversions between two total orders paired by row id.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts E5 (2026-12-12T04:12:49Z), the 185s leg, the +28s position and the lag band move with it; the filed->commit leg (3182s, M+M) does not.
- **Row-id filing convention.** E1 uses the predecessor's row-id stamp reading; if filing is instead the hub-created instant and it differs, filed->commit shifts by that difference and the 94.51% share must be recomputed.
- **READY/SEEN/FIX seconds are NIC.** A hub-side dump could upgrade E4/E8 and turn the B-negatives into measured legs; until then no READY->LANDED latency and no first-try PASS is claimed.
- **The nine unenumerated flips.** The 25-commit git range count matches the brief's 25 flips, but the nine commits' hub seconds are unstated; if any of them flipped out of git order, Finding 5's interleave explanation for the irregular hub gaps (9s before git20, 7s before the subject) needs revision — the enumerated 16-row order test is unaffected either way.
- **The 185s excursion.** Subject and git17 share the joint-maximum lag while every other enumerated row sits at 176-181s; whether that is a drain pause between git37's flip and the subject's, or a lander batch boundary, is not decidable from clone or brief evidence and is left as a measured fact, not an explanation.

## FILES

studies/git47-wave31-landing-1212.md (new, this file only)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave31-landing-1212.md` (floor >= 5; measured by the checker this run, recorded count must equal measured count).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave31-landing-1212.md` exit 0 (measured by the checker this run).
- Scope: `git status --short` shows only this studies file added (pre-existing harness `opencode.json` edit predates this row, is untouched by the commit, and is excluded).
- Suite: `python3 -m pytest -q` whole suite green, reported by the checker sub-agent before the READY note.

READY burst/t_261212041858982978 <tip sha at push; supervisor pushes this branch>
