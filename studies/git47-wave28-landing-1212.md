# SL-GOAL study: git47 wave-28 landing chain, 2026-12-12 03:13 wave (fill15)

Study date: 2026-12-12
Seat: git47 · This study row: `t_26121203164200e071` (SL-GOAL fill15, cycle130 replacements) · Slug: `studies/git47-wave28-landing-1212.md`
Subject row: `t_261212022448f0ee3d` (seat git47, SL-GOAL fill24) — brief-supplied done 2026-12-12T03:14:28Z; its landed file is `studies/git47-wave25-landing-1212.md`.

Board goal in this row's own terms (quote, not a tool copy): fifteen seats zeroed by the 03:13Z landing wave each take one study from hub row/note evidence to dated sources plus a ranked conclusion; cite row ids + note timestamps; state freeze times; never invent numbers. LANDED shas are the lander's note text — verify squash equivalence yourself.

FILES: studies/git47-wave28-landing-1212.md (new, this study only)

## STUDY note (5 parts, FIRST-GO, before any content edit on this row)

- **ASKS:** Reconstruct the subject row's note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at) for `t_261212022448f0ee3d`, its READY->LANDED latency, and first-try vs FIX-rounds; then >=5 dated sources and a ranked fleet lesson (first = do first). Done when this file carries the evidence table with timestamps, the wave arithmetic, `git status` shows only this file added, and the READY note carries branch/sha + CHECK output.
- **BEST:** Extend this seat's own predecessor study, do not rebuild it. `studies/git47-wave25-landing-1212.md` (2026-12-12, the subject row's own landed file) already separates git and hub clocks for this seat and grades its legs M/B/NIC; `studies/git26-wave27-landing-1212.md` (2026-12-12) shows the same chain shape for a wave-27 sibling. The gap only this file fills: joining the 2026-12-12T03:13:17Z-03:14:30Z hub wave to the 2026-12-12T03:09:23Z-03:11:07Z git burst for this exact row id, and testing order preservation across all 15 enumerated seats.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (branch `burst/t_26121203164200e071`): subject commit `5f376c64c8fa4fc2cee40f04a4646066ab78c441` resolves, is an ancestor of HEAD, adds exactly 1 file (154 insertions), and its file blob equals HEAD's blob for that path. Brief-supplied (tier B, hub): subject LANDED 2026-12-12T03:14:28Z, full wave 25 flips 2026-12-12T03:13:17Z-03:14:30Z, leader probe 2026-12-12T03:16:09Z OPEN=0 each. `tools/test_study_door.py` named by FIRST-GO is absent in this worktree (measured 2026-12-12 by the reader sub-agent), so this note is embedded per precedent and the door is not claimed to pass.
- **PLAN:** (1) stand-down check — allocated slug absent on this HEAD (measured 2026-12-12, currently `grep` exits 2 on the missing file); (2) replay the subject commit in git (resolve, ancestor, parent, files, committer UTC converted from -05:00, blob equality vs HEAD); (3) grade each chain leg M (git/code) vs B (hub brief) vs NIC (not in clone), READY/SEEN/FIX seconds included; (4) tabulate the subject's position among the 15 LANDED seconds the brief enumerates and test git-order vs hub-order across all 15; (5) ranked conclusion with named winner and first executable step; (6) checker sub-agent re-runs the brief CHECK, the freshness tool, and the full suite.
- **DONE-10/10:** file exists non-empty; stand-down clean for this slug; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave28-landing-1212.md` >= 5; `python3 tools/study_freshness_check.py studies/git47-wave28-landing-1212.md` exit 0; >=5 dated in-threshold sources; ranked conclusion with a named winner and first executable step; committed diff is this studies file only; full suite green (`python3 -m pytest -q`).

## Question

For git47's subject row `t_261212022448f0ee3d` (brief-supplied done 2026-12-12T03:14:28Z): what is its claim/SEEN -> READY -> LANDED chain on named clocks, what is its READY->LANDED latency, was it first-try or a FIX round, and where does it sit in the 73s wave? Out of scope: the Fill3 brief-404 rows, the paused git15/FIX rows, and git41's separate blocked row — brief context only, cited at freeze, never touched.

Freeze times, stated once: hub flip window 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z (73s, 25 rows, brief tier B); leader probe 2026-12-12T03:16:09Z OPEN=0 each (brief tier B); git burst window 2026-12-12T03:09:23Z-03:11:07Z (104s, 25 commits, tier M this run); this worktree HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` replayed 2026-12-12; layout freeze 2026-12-12T03:56:33Z (measured `date -u` this run). Brief context at freeze (tier B): ~35 READY rows still awaited verdicts (READYs 2026-12-12T03:01Z-03:11Z), Fill3 rows claimed-stuck on brief-404 mirror lag (do not touch), git15 pause with FIX row `t_261212021054a428f4` claimed by engine_helper2 (evidence only), 7 HELP-blocked still blocked. Every count below is true only at its named freeze.

## Prior work read first (cite, do not duplicate)

1. Same-seat predecessor (git47, fill24 — the subject row itself) — `studies/git47-wave25-landing-1212.md:11-17,23,33-48,50-58,122-134` (2026-12-12): filed->commit vs commit->LANDED on disjoint named clocks for the 02:13 wave (2153s vs 209s); hub seconds stay tier B; READY/SEEN/FIX seconds NIC.
2. Sibling wave-27 audit (git26, fill20) — `studies/git26-wave27-landing-1212.md:54,68,88,121,138` (2026-12-12): same chain shape with hub and git clocks kept separate, stage durations recomputed on named clocks.
3. Lander mirror (code, re-read 2026-12-12) — `superleader/land_gate.py:110-159`: newest READY decides; FIX after READY holds (`:134-137`); READY sha must prefix-match head (`:139-143`); SEEN between previous READY and this one is the normal evidence leg (`:145-147`).
4. Supervisor posting semantics (code, re-read 2026-12-12) — `burst/supervisor.py:490-491`: after a green pytest run and a successful push, SEEN (carrying agent turn seconds) then READY `<branch> <sha>` are posted in the same breath. Agent-seconds is turn time, not a clock leg.
5. Freshness rule — `tools/study_freshness_check.py:4-8,73-77` (2026-12-12): tool sources stale after 60d, method sources after 2y, judged from the file's Study date.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-stated 2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git47-wave28-landing-1212.md`; row `t_26121203164200e071` | File absent at HEAD `a6574fd0790296` before writing (measured 2026-12-12): no stand-down for this slug | M |
| E1 | Subject row `t_261212022448f0ee3d`; row-id stamp 2026-12-12T02:24:48Z | Filing instant by the row-id convention the predecessor uses (`studies/git47-wave25-landing-1212.md:40`) | M (row id) |
| E2 | Subject commit `5f376c64c8fa4fc2cee40f04a4646066ab78c441`, committer 2026-12-11T22:11:05-05:00 = 2026-12-12T03:11:05Z; parent `0c9320ea41ca11138fc1e981475be789aa8e1325`; 1 file `studies/git47-wave25-landing-1212.md`, 154 insertions; subject names seat git47 + subject row id (`git show` this run) | Git-clock landing of the subject work: exactly its allocated file | M |
| E3 | Squash/content equivalence: blob of subject file at E2 = blob at HEAD (`aeddccc6f4ac645e3c6bed5f050192a94d37de91` both sides, measured 2026-12-12); next main commit `355727ad1f54` (git14 round-2) has parent E2 | The landed sha on main carries byte-identical content to HEAD; the chain is continuous, no content drift after landing | M |
| E4 | Claim/SEEN and READY notes for `t_261212022448f0ee3d` (at/by/sha seconds) | Required form exists in code (`burst/supervisor.py:490-491`; `land_gate.py:110-159`); the subject's own READY line is the placeholder at `studies/git47-wave25-landing-1212.md:154`. Hub note text/seconds are not in this clone (`.superleader/` excluded) | NIC |
| E5 | LANDED (done) 2026-12-12T03:14:28Z for `t_261212022448f0ee3d` | Hub LANDED clock as allocated in this fill15 brief; stays B, never upgraded | B |
| E6 | Wave window 2026-12-12T03:13:17Z-03:14:30Z, 25 rows flipped (73s span); git11 first flip (brief), allocation enumerates 15 seats | Brief-supplied wave frame; E5 sits inside it, 2s before its end | B |
| E7 | Leader probe 2026-12-12T03:16:09Z: OPEN=0 for each of the 15 named seats | Freeze of the zero-open census behind fill15; 101s after E5 (D) | B + D |
| E8 | FIX rounds for the subject row | Brief marks git41's round-2 recovery (and the git14 commit `355727ad` in the same git burst is a round-2 recovery, M), not git47. The landed file discusses FIX throughout as study prose, so its text is no evidence either way. Hub FIX history itself is NIC, so this is a tier-B negative, not a per-row PASS | B (negative) |
| E9 | Brief context rows (~35 READY awaiting verdicts, Fill3 brief-404, git15 paused/FIX `t_261212021054a428f4`, 7 HELP-blocked) | Cited at freeze above; evidence only, not touched by this study | B |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E1 row-id stamp) -> git commit (E2) | 2777s (46m17s) | 93.19% |
| Git commit (E2) -> hub LANDED (E5) | 203s | 6.81% |
| Filed -> LANDED (total) | 2980s (49m40s) | 100% |

READY->LANDED latency, honestly graded: the READY second is NIC (E4), so no READY->LANDED duration is computable in this clone. The shortest verifiable proxy is the commit->LANDED leg above: 203s (D on M+B). Any sentence quoting a READY->LANDED number for this row would invent the READY timestamp; this study does not write one. Note the predecessor's same-shaped proxy for the 02:13 wave was 209s (`studies/git47-wave25-landing-1212.md:54-58`) — the proxy moved by -6s between waves, still one named-clock leg, never agent-seconds.

## Wave position — the 15 LANDED seconds the brief enumerates

All seconds tier B (brief, 2026-12-12); order, gaps and git pairing computed 2026-12-12. The full wave is brief-stated as 25 flips in 73s; the allocation enumerates 15 seats, so position is stated as 15 of 15 enumerated, never 15 of 25. Git committer stamps (tier M, converted from -05:00) are paired by the row id inside each commit subject — the only licensed pairing.

| Pos (of 15) | Seat | Hub LANDED (B) | Gap from prev (s) | Git commit (M, UTC) | Commit->LANDED lag (s, D) |
|---|---|---|---|---|---|
| 1 | git11 | 2026-12-12T03:13:17Z | — | 2026-12-12T03:09:23Z `e056b193b3` | 234 |
| 2 | git16 | 2026-12-12T03:13:24Z | 7 | 2026-12-12T03:09:48Z `8a0e05872d` | 216 |
| 3 | git18 | 2026-12-12T03:13:32Z | 8 | 2026-12-12T03:09:55Z `e9545e9c2a` | 217 |
| 4 | git20 | 2026-12-12T03:13:35Z | 3 | 2026-12-12T03:10:09Z `9ff8ba54a7` | 206 |
| 5 | git41 | 2026-12-12T03:13:38Z | 3 | 2026-12-12T03:10:12Z `d9e6e21371` | 206 |
| 6 | git9 | 2026-12-12T03:13:40Z | 2 | 2026-12-12T03:10:15Z `527657cf3a` | 205 |
| 7 | git12 | 2026-12-12T03:13:52Z | 12 | 2026-12-12T03:10:20Z `67fb637df6` | 212 |
| 8 | git44 | 2026-12-12T03:14:00Z | 8 | 2026-12-12T03:10:24Z `a6c9e79cc0` | 216 |
| 9 | git10 | 2026-12-12T03:14:02Z | 2 | 2026-12-12T03:10:26Z `e9b40fcf2c` | 216 |
| 10 | git42 | 2026-12-12T03:14:07Z | 5 | 2026-12-12T03:10:32Z `624ce39a8e` | 215 |
| 11 | git45 | 2026-12-12T03:14:11Z | 4 | 2026-12-12T03:10:34Z `14fafebe24` | 217 |
| 12 | git19 | 2026-12-12T03:14:17Z | 6 | 2026-12-12T03:10:52Z `60e0769c59` | 205 |
| 13 | git48 | 2026-12-12T03:14:20Z | 3 | 2026-12-12T03:10:59Z `88f474bdf2` | 201 |
| 14 | git17 | 2026-12-12T03:14:22Z | 2 | 2026-12-12T03:11:01Z `0c9320ea41` | 201 |
| 15 | **git47 (subject)** | **2026-12-12T03:14:28Z** | **6** | **2026-12-12T03:11:05Z `5f376c64c8`** | **203** |

Computed 2026-12-12 (D on B hub seconds, M git stamps): enumerated span 71s (mean gap 71/14 = 5.07s; gaps 2,2,2,3,3,3,4,5,6,6,7,8,8,12; median 4s). Full-wave mean gap on the brief's 25 flips: 73/24 = 3.04s. Git span for the same 15 commits: 102s (mean gap 102/14 = 7.29s); full git burst to the git14 child at 2026-12-12T03:11:07Z is 104s. Subject position: 15th of 15 enumerated, +71s into the enumerated window, 0s before its end, 2s before the full window's end (2026-12-12T03:14:30Z).

**Order preservation (the new finding).** Sorting the 15 enumerated rows by git committer stamp (M) gives exactly the hub LANDED order (B): 15 of 15 rows matched by row id in commit subjects, 0 inversions (measured 2026-12-12). The commit->LANDED lag per row (D) runs 201-234s (median 212s, mean 211.3s); excluding the first flip git11 (234s, the lander's start-of-drain offset against its commit), the remaining 14 lags are a tight 201-217s. The subject's 203s sits at the low end of that band. As in the 02:13 wave, drain order follows push order; the irregular hub gaps describe interleaved unenumerated flips and two lander pauses (12s before git12, 8s before git44), not seat speed. The subject's own 6s hub gap after git17 occurs with no commit between them in git order, so at least that gap is drain cadence, not interleave.

**The ten unenumerated commits.** The git range `a6c08562fa2b..355727ad1f54` on main contains exactly 25 commits (measured 2026-12-12): the 15 enumerated seats plus 10 commits interleaved in git order — `c437259` (git5 SL-PLAN), `be6d135` (git1 SL-X), `1c6ad97` (git8 SL-PLAN), `7e55cf0` (git3 SL-A), `8fa66e7` (git6 SL-PLAN), `62a0031` (git4 SL-PLAN), `394792f` (git7 SL-PLAN), `dabca67` (git31 wave27), `a80e1bb` (git2 wave27 lastflip), and `355727a` (git14 round-2, the child after the subject). The count matches the brief's 25 flips exactly. Hypothesis (labelled, not asserted): these 10 are the other 10 flips, interleaved in git order — e.g. the 12s hub gap before git12 sits over the git6/git4 plan commits, and the 7s gap before git16 over the git5/git1 commits. Their hub seconds are not in the brief or the clone, so no "15 of 25" claim is made from it.

## Findings

1. **The chain is commit-dominated, on two clocks that must stay named.** Filed->commit is 2777s (93.19%, D) against commit->LANDED 203s (6.81%, D). Substituting the git clock for the hub clock would move the subject 203s earlier than its LANDED second (commit 2026-12-12T03:11:05Z vs LANDED 2026-12-12T03:14:28Z), and 132s before its own wave window even opens (window start 2026-12-12T03:13:17Z). Same separation the predecessor required for the 02:13 wave (`studies/git47-wave25-landing-1212.md:99`).
2. **Git identity is clean and squash-equivalent.** E2/E3: single commit, single allocated file, blob identical to HEAD, parent chain continuous into the next landed commit (`355727a`). The lander's note-text sha is NIC, but the content it certified is byte-identical on main — equivalence is proven at content level, which is the level a clone can decide.
3. **READY->LANDED latency is not computable in clone; the 203s proxy must be labelled as such.** READY/SEEN seconds are NIC (E4). The brief's common audit asks for the latency; the honest answer is the proxy leg with its tiers (M commit, B LANDED), mirroring the predecessor's NIC grading (`studies/git47-wave25-landing-1212.md:101`).
4. **No FIX round is visible for the subject; first-try is a tier-B negative, not a PASS.** The brief flags git41's round-2 recovery explicitly and the git14 commit in this burst is a round-2 recovery (E8), neither for git47. But hub FIX history is NIC and the landed file's prose mentions FIX as analysis, so "landed first-try" stays B-negative — the same discipline as the predecessor's "none stated is never PASS".
5. **Push order == flip order for the enumerated 15, with a ~201-217s lag band after the first flip.** Zero inversions across 15 rows (M vs B) repeats the 02:13 wave's strongest cross-clock pairing evidence, and the 25-commit git range matching the brief's 25 flips licenses the ten-commit hypothesis above as a hypothesis only. The subject's trailing position (15 of 15 enumerated, +71s) is drain order at the tail of the queue, not seat slowness: its commit lag (203s) is among this wave's lowest.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git and hub clocks separate and named; EVID — decidable from row-id-joined stamps already required; COST — cycles saved on the next landing-wave audit; REUSE — uses landed gates/checks, builds nothing new.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. Capture the lander-visible proof at flip time, row-id keyed (newest READY branch/sha, SEEN second, FIX-check result, branch head sha) before the burst branch dies (winner) | 4 | 5 | 5 | 5 | **19** |
| 2 | B. Pair git and hub clocks by row id only, test order preservation + lag bands per wave, and report proxy legs labelled (commit->LANDED 203s here) never as READY->LANDED | 5 | 5 | 4 | 4 | 18 |
| 3 | C. State positions only over the enumerated subset ("15 of 15 enumerated, +71s") and name unenumerated commits (the ten in E-wave table above) as labelled hypotheses | 4 | 4 | 4 | 5 | 17 |
| 4 | D. REJECTED: quote READY->LANDED latency, first-try PASS, or "15 of 25" from clone/brief evidence that does not carry those seconds | 1 | 1 | 3 | 2 | 7 |

**Winner: A.** Findings 3-4 are the deciding evidence, and Finding 5 sharpens them: for this row the READY second, the SEEN second and any FIX history are NIC forever from clone evidence, and 10 of the wave's 25 flips are not even enumerated in any brief here — only the landed commits survive. That is exactly the predecessor's verdict at 209s scale (`studies/git47-wave25-landing-1212.md:116`), repeated here at 203s scale with the unenumerated-ten gap added. A costs one capture at flip time, when the lander already holds every leg. B follows because Finding 5 shows the pairing test is decidable today from stamps both sides already post. C is B's reporting discipline. D is refuted by Findings 3-4 and E8.

### First executable step (follow-up builder row)

On the next landing-wave study: table each row as row-id | filed stamp | git commit sha + committer clock | hub LANDED clock + window, with provenance (M/B/D/NIC) per cell; run the order-preservation check (git order vs hub order, inversion count, lag min/max and the first-flip offset); count the git burst range and name every unenumerated commit as a labelled hypothesis; check: no cell carries a slug-derived wave name, every duration sums filed->LANDED on disjoint legs, irregular hub gaps are explained by interleave or named as drain pauses, and the brief CHECK + freshness checker pass on the file.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Tool, 2026-12-12: this row's fill15 brief — allocation, LANDED clocks, wave window, probe, context rows | 2026-12-12 | row `t_26121203164200e071` brief | tool (60d) | E5/E6/E7/E9, always labelled B |
| S2 | Tool, 2026-12-12: subject commit in-clone (committer clock, parent, file, blob vs HEAD) | 2026-12-12 | `5f376c64c8fa` (`git show`/`git rev-parse` this run) | tool (60d) | E2/E3 chain legs |
| S3 | Method, 2026-12-12: same-seat predecessor study (02:13 wave chain, clock separation, NIC discipline) | 2026-12-12 | `studies/git47-wave25-landing-1212.md:11-17,40-44,54-58,93,99-104,116` | method (2y) | E1/E4; Findings 1,3,4,5 |
| S4 | Method, 2026-12-12: sibling wave-27 audit (chain shape, named clocks, stage durations) | 2026-12-12 | `studies/git26-wave27-landing-1212.md:54,68,88,121,138` | method (2y) | Chain-shape precedent |
| S5 | Tool, 2026-12-12: lander mirror + supervisor posting semantics, re-read this run | 2026-12-12 | `superleader/land_gate.py:110-159`; `burst/supervisor.py:490-491` | tool (60d) | E4/E8 form; agent-seconds semantics |
| S6 | Tool, 2026-12-12: git burst replay across all 15 enumerated rows + 25-commit range count (commit stamps, order test, lag band, unenumerated ten) | 2026-12-12 | `git log` this run, HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` | tool (60d) | Wave table; Finding 5; ten-commit hypothesis |
| S7 | Tool, 2026-12-12: freshness rule + this worktree at HEAD (slug absence, branch, clean-tree checks) | 2026-12-12 | `tools/study_freshness_check.py:4-8,73-77`; HEAD `a6574fd0790296` (`git status`/`ls` this run) | tool (60d) | E0; stand-down; source-age rule |

Dated sources inside their class: S1-S7 = 7. Proven math (flagged, any age, not counted): interval subtraction on one clock; leg-share = leg / sum of disjoint clock legs on the same row; mean gap = span / (n-1) on one clock; order test = absence of inversions between two total orders paired by row id.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts E5 (2026-12-12T03:14:28Z), the 203s leg, the +71s position and the lag band move with it; the filed->commit leg (2777s, M+M) does not.
- **Row-id filing convention.** E1 uses the predecessor's row-id stamp reading; if filing is instead the hub-created instant and it differs, filed->commit shifts by that difference and the 93.19% share must be recomputed.
- **READY/SEEN/FIX seconds are NIC.** A hub-side dump could upgrade E4/E8 and turn the B-negatives into measured legs; until then no READY->LANDED latency and no first-try PASS is claimed.
- **The ten unenumerated flips.** The 25-commit git range count matches the brief's 25 flips, but the ten commits' hub seconds are unstated; if any of them flipped out of git order, Finding 5's interleave explanation for the irregular hub gaps (12s before git12, 8s before git44) needs revision — the enumerated 15-row order test is unaffected either way.

## FILES

studies/git47-wave28-landing-1212.md (new, this file only)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave28-landing-1212.md` (floor >= 5; measured by the checker this run, recorded count must equal measured count).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave28-landing-1212.md` exit 0 (measured by the checker this run).
- Scope: `git status --short` shows only this studies file added (pre-existing harness `opencode.json` edit predates this row, is untouched by the commit, and is excluded).
- Suite: `python3 -m pytest -q` whole suite green, reported by the checker sub-agent before the READY note.

READY burst/t_26121203164200e071 <tip sha at push; supervisor pushes this branch>
