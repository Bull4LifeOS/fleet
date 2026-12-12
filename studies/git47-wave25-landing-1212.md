# SL-GOAL study: git47 wave-25 landing chain, 2026-12-12 02:13 wave (fill24)

Study date: 2026-12-12
Seat: git47 · This study row: `t_261212022448f0ee3d` (SL-GOAL fill24, cycle124 replacements) · Slug: `studies/git47-wave25-landing-1212.md`
Subject row: `t_2612120133339631fc` (seat git47, SL-GOAL fill17) — brief-supplied done 2026-12-12T02:12:55Z; its landed file is `studies/git47-fill12wave18-landing-1212.md`.

Board goal in this row's own terms (quote, not a tool copy): twenty-four seats zeroed by the 02:13Z landing wave each take one study from hub row/note evidence to dated sources plus a ranked conclusion; cite row ids + note timestamps; state freeze times; never invent numbers. LANDED shas are the lander's note text — verify squash equivalence yourself.

FILES: studies/git47-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, FIRST-GO, before any content edit on this row)

- **ASKS:** Reconstruct the subject row's note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at) for `t_2612120133339631fc`, its READY->LANDED latency, and first-try vs FIX-rounds; then >=5 dated sources and a ranked fleet lesson (first = do first). Done when this file carries the evidence table with timestamps, the wave arithmetic, `git status` shows only this file added, and the READY note carries branch/sha + CHECK output.
- **BEST:** Extend this seat's own predecessor study, do not rebuild it. `studies/git47-fill12wave18-landing-1212.md` (2026-12-12, the subject row's own landed file) already separates git and hub clocks for this seat; `studies/git37-wave25-landing-1212.md` (2026-12-12) grades a sibling row's lander proof set from `superleader/land_gate.py`. The gap only this file fills: joining the 2026-12-12T02:12:49Z-02:13:47Z hub wave to the 2026-12-12T02:09:18Z-02:10:27Z git burst for this exact row id, and testing order preservation across all 24 enumerated seats.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (branch `burst/t_261212022448f0ee3d`): subject commit `8aa3610236b64fb511f59dc85c1458f3aeca3a29` resolves, is an ancestor of HEAD, adds exactly 1 file (113 insertions), and its file blob equals HEAD's blob for that path. Brief-supplied (tier B, hub): subject LANDED 2026-12-12T02:12:55Z, full wave 25 flips 2026-12-12T02:12:49Z-02:13:47Z, leader probe 2026-12-12T02:24:04Z OPEN=0 each. `tools/test_study_door.py` named by FIRST-GO is absent in this worktree (measured 2026-12-12), so this note is embedded per precedent and the door is not claimed to pass.
- **PLAN:** (1) stand-down check — allocated slug absent on this HEAD (measured 2026-12-12); (2) replay the subject commit in git (resolve, ancestor, parent, files, committer UTC converted from -05:00, blob equality vs HEAD); (3) grade each chain leg M (git/code) vs B (hub brief) vs NIC (not in clone), READY/SEEN/FIX seconds included; (4) tabulate the subject's position among the 24 LANDED seconds the brief enumerates and test git-order vs hub-order across all 24; (5) ranked conclusion with named winner and first executable step; (6) checker sub-agent re-runs the brief CHECK, the freshness tool, and the full suite.
- **DONE-10/10:** file exists non-empty; stand-down clean for this slug; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave25-landing-1212.md` >= 5; `python3 tools/study_freshness_check.py studies/git47-wave25-landing-1212.md` exit 0; >=5 dated in-threshold sources; ranked conclusion with a named winner and first executable step; committed diff is this studies file only; full suite green (`python3 -m pytest -q`).

## Question

For git47's subject row `t_2612120133339631fc` (brief-supplied done 2026-12-12T02:12:55Z): what is its claim/SEEN -> READY -> LANDED chain on named clocks, what is its READY->LANDED latency, was it first-try or a FIX round, and where does it sit in the 58s wave? Out of scope: the round-2 recoveries of git14/git41 and the paused git15 rows — brief context only, cited at freeze, never touched.

Freeze times, stated once: hub flip window 2026-12-12T02:12:49Z-2026-12-12T02:13:47Z (58s, 25 rows, brief tier B); leader probe 2026-12-12T02:24:04Z OPEN=0 each (brief tier B); git burst window 2026-12-12T02:09:18Z-02:10:27Z (69s, tier M this run); this worktree HEAD `a6c08562fa2b` replayed 2026-12-12; layout freeze 2026-12-12T02:57:44Z (measured `date -u` this run). Brief context at freeze (tier B): 30 READY rows still awaited verdicts (READYs 02:04-02:14Z), git15 row `t_261210102432740d25` paused with FIX row `t_261212021054a428f4` (do not touch), 7 HELP-blocked seats still blocked. Every count below is true only at its named freeze.

## Prior work read first (cite, do not duplicate)

1. Same-seat predecessor (git47, fill17 — the subject row itself) — `studies/git47-fill12wave18-landing-1212.md:15-21,34-46,60-64` (2026-12-12): filed->commit 2332s vs commit->LANDED 156s on disjoint named clocks for the 01:27 wave; slug labels never prove wave membership; hub seconds stay tier B.
2. Sibling wave-25 audit (git37, fill17) — `studies/git37-wave25-landing-1212.md:74-93,131-157` (2026-12-12): lander proof set is gate-shaped (`decide()` legs), git identity PASS-ID, READY/SEEN/FIX seconds NIC in clone, pair by row id never by clock proximity.
3. Lander mirror (code, re-read 2026-12-12) — `superleader/land_gate.py:110-159`: newest READY decides; FIX after READY holds (`:134-137`); READY sha must prefix-match head; SEEN between previous READY and this one is the normal evidence leg (`:145-147`).
4. Supervisor posting semantics (code, re-read 2026-12-12) — `burst/supervisor.py:447-450`: after a green pytest run and a successful push, SEEN (carrying agent turn seconds) then READY `<branch> <sha>` are posted in the same breath. Agent-seconds is turn time, not a clock leg.
5. Freshness rule — `tools/study_freshness_check.py:4-8,73-77` (2026-12-10): tool sources stale after 60d, method sources after 2y, judged from the file's Study date.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-stated 2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git47-wave25-landing-1212.md`; row `t_261212022448f0ee3d` | File absent at HEAD `a6c08562fa2b` before writing (measured 2026-12-12): no stand-down for this slug | M |
| E1 | Subject row `t_2612120133339631fc`; row-id stamp 2026-12-12T01:33:33Z | Filing instant by the row-id convention the predecessor uses (`studies/git47-fill12wave18-landing-1212.md:39`) | M (row id) |
| E2 | Subject commit `8aa3610236b64fb511f59dc85c1458f3aeca3a29`, committer 2026-12-11T21:09:26-05:00 = 2026-12-12T02:09:26Z; parent `fcef317fe36b`; 1 file `studies/git47-fill12wave18-landing-1212.md`, 113 insertions; subject names seat git47 + subject row id (`git show` this run) | Git-clock landing of the subject work: exactly its allocated file | M |
| E3 | Squash/content equivalence: blob of subject file at E2 = blob at HEAD (`857957142c578a5fdf1962b5859b6a067883f653` both sides, measured 2026-12-12); next main commit `2c669cccb9` (git37) has parent E2 | The landed sha on main carries byte-identical content to HEAD; the chain is continuous, no content drift after landing | M |
| E4 | Claim/SEEN and READY notes for `t_2612120133339631fc` (at/by/sha seconds) | Required form exists in code (`burst/supervisor.py:447-450`; `land_gate.py:43-67`); the subject's own READY line is the placeholder at `studies/git47-fill12wave18-landing-1212.md:113`. Hub note text/seconds are not in this clone (`.superleader/` excluded) | NIC |
| E5 | LANDED (done) 2026-12-12T02:12:55Z for `t_2612120133339631fc` | Hub LANDED clock as allocated in this fill24 brief; stays B, never upgraded | B |
| E6 | Wave window 2026-12-12T02:12:49Z-02:13:47Z, 25 rows flipped (58s span); git42 first flip, git32 last flip (allocation notes) | Brief-supplied wave frame; E5 sits inside it | B |
| E7 | Leader probe 2026-12-12T02:24:04Z: OPEN=0 for each of the 24 named seats | Freeze of the zero-open census behind fill24; 669s after E5 (D) | B + D |
| E8 | FIX rounds for the subject row | Brief marks only git14 and git41 as round-2 FIX recoveries; git47 carries no FIX mark. Landed file contains 0 `FIX` hits (grep this run). Hub FIX history itself is NIC, so this is a tier-B negative, not a per-row PASS | B (negative) |
| E9 | Brief context rows (git15 paused/FIX rows, 30 READY awaiting verdicts, 7 HELP-blocked) | Cited at freeze above; evidence only, not touched by this study | B |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E1 row-id stamp) -> git commit (E2) | 2153s (35m53s) | 91.15% |
| Git commit (E2) -> hub LANDED (E5) | 209s | 8.85% |
| Filed -> LANDED (total) | 2362s (39m22s) | 100% |

READY->LANDED latency, honestly graded: the READY second is NIC (E4), so no READY->LANDED duration is computable in this clone. The shortest verifiable proxy is the commit->LANDED leg above: 209s (D on M+B). Any sentence quoting a READY->LANDED number for this row would invent the READY timestamp; this study does not write one. Note the predecessor's same-shaped leg for the 01:27 wave was 156s (`studies/git47-fill12wave18-landing-1212.md:53`) — the proxy grew by 53s between waves, still one named-clock leg, never agent-seconds.

## Wave position — the 24 LANDED seconds the brief enumerates

All seconds tier B (brief, 2026-12-12); order, gaps and git pairing computed 2026-12-12. The full wave is brief-stated as 25 flips in 58s; the allocation enumerates 24 seats, so position is stated as 3 of 24 enumerated, never 3 of 25. Git committer stamps (tier M, converted from -05:00) are paired by the row id inside each commit subject — the only licensed pairing.

| Pos (of 24) | Seat | Hub LANDED (B) | Gap from prev (s) | Git commit (M) |
|---|---|---|---|---|
| 1 | git42 | 2026-12-12T02:12:49Z | — | 2026-12-12T02:09:18Z `fc96b6a1c` |
| 2 | git14 | 2026-12-12T02:12:51Z | 2 | 2026-12-12T02:09:21Z `22575e3c6` |
| 3 | **git47 (subject)** | **2026-12-12T02:12:55Z** | **4** | **2026-12-12T02:09:26Z `8aa361023`** |
| 4 | git37 | 2026-12-12T02:12:58Z | 3 | 2026-12-12T02:09:28Z `2c669cccb` |
| 5 | git35 | 2026-12-12T02:13:00Z | 2 | 2026-12-12T02:09:30Z |
| 6 | git41 | 2026-12-12T02:13:02Z | 2 | 2026-12-12T02:09:31Z |
| 7 | git11 | 2026-12-12T02:13:04Z | 2 | 2026-12-12T02:09:33Z |
| 8 | git48 | 2026-12-12T02:13:07Z | 3 | 2026-12-12T02:09:35Z |
| 9 | git16 | 2026-12-12T02:13:10Z | 3 | 2026-12-12T02:09:38Z |
| 10 | git33 | 2026-12-12T02:13:12Z | 2 | 2026-12-12T02:09:40Z |
| 11 | git44 | 2026-12-12T02:13:14Z | 2 | 2026-12-12T02:09:42Z |
| 12 | git18 | 2026-12-12T02:13:17Z | 3 | 2026-12-12T02:09:59Z |
| 13 | git45 | 2026-12-12T02:13:20Z | 3 | 2026-12-12T02:10:02Z |
| 14 | git17 | 2026-12-12T02:13:22Z | 2 | 2026-12-12T02:10:04Z |
| 15 | git43 | 2026-12-12T02:13:24Z | 2 | 2026-12-12T02:10:06Z |
| 16 | git36 | 2026-12-12T02:13:26Z | 2 | 2026-12-12T02:10:09Z |
| 17 | git46 | 2026-12-12T02:13:29Z | 3 | 2026-12-12T02:10:11Z |
| 18 | git49 | 2026-12-12T02:13:31Z | 2 | 2026-12-12T02:10:13Z |
| 19 | git20 | 2026-12-12T02:13:33Z | 2 | 2026-12-12T02:10:15Z |
| 20 | git50 | 2026-12-12T02:13:35Z | 2 | 2026-12-12T02:10:18Z |
| 21 | git7 | 2026-12-12T02:13:38Z | 3 | 2026-12-12T02:10:20Z |
| 22 | git34 | 2026-12-12T02:13:40Z | 2 | 2026-12-12T02:10:22Z |
| 23 | git38 | 2026-12-12T02:13:42Z | 2 | 2026-12-12T02:10:24Z |
| 24 | git32 | 2026-12-12T02:13:47Z | 5 | 2026-12-12T02:10:27Z |

Computed 2026-12-12 (D on B hub seconds, M git stamps): enumerated span 58s (mean gap 58/23 = 2.52s; gaps 2s except 3s x7, one 4s before git47, one 5s before git32; median 2s). Full-wave mean gap on the brief's 25 flips: 58/24 = 2.42s. Git span for the same 24 commits: 69s (mean gap 69/23 = 3.00s). Subject position: 3rd of 24 enumerated, +6s into the enumerated window, 52s before its end.

**Order preservation (the new finding).** Sorting the 24 enumerated rows by git committer stamp (M) gives exactly the hub LANDED order (B): 24 of 24 rows matched by row id in commit subjects, 0 inversions (measured 2026-12-12). The commit->LANDED lag per row (D) falls in two tight clusters: the first 11 rows (git42..git44) lag 209-212s, the remaining 13 (git18..git32) lag 197-200s; overall min 197s, max 212s. The cluster break sits exactly on the 17s git pause between git44 (2026-12-12T02:09:42Z) and git18 (2026-12-12T02:09:59Z), during which the hub flips kept the 2-3s cadence (gap 3s) — the 11s difference between the 69s git span and the 58s hub span is absorbed there. The lander flipped in push order at a drain cadence independent of push cadence; position in the wave is drain order, not seat speed.

**The one unenumerated commit.** The git burst window 2026-12-12T02:09:18Z-02:10:27Z contains exactly 25 commits (measured 2026-12-12): the 24 enumerated seats plus `fcef317fe36b` (git2 SL-PLAN, committer 2026-12-12T02:09:23Z), sitting in git order between git14 and the subject — precisely where the subject's anomalous 4s hub gap (two ~2s intervals) sits. Hypothesis (labelled, not asserted): the git2 plan commit is the 25th flip. Its hub second is not in the brief or the clone, so no "3 of 25" claim is made from it.

## Findings

1. **The chain is commit-dominated, on two clocks that must stay named.** Filed->commit is 2153s (91.15%, D) against commit->LANDED 209s (8.85%, D). Substituting the git clock for the hub clock would move the subject 209s earlier, before its own wave window opens (commit 2026-12-12T02:09:26Z vs window start 2026-12-12T02:12:49Z, a 203s difference). Same separation the predecessor required for the 01:27 wave (`studies/git47-fill12wave18-landing-1212.md:60`).
2. **Git identity is clean and squash-equivalent.** E2/E3: single commit, single allocated file, blob identical to HEAD, parent chain continuous into the next landed commit. The lander's note-text sha is NIC, but the content it certified is byte-identical on main — equivalence is proven at content level, which is the level a clone can decide.
3. **READY->LANDED latency is not computable in clone; the 209s proxy must be labelled as such.** READY/SEEN seconds are NIC (E4). The brief's common audit asks for the latency; the honest answer is the proxy leg with its tiers (M commit, B LANDED), mirroring the sibling's NIC grading (`studies/git37-wave25-landing-1212.md:88-93`).
4. **No FIX round is visible for the subject; first-try is a tier-B negative, not a PASS.** The brief flags round-2 recoveries explicitly for git14/git41 and not for git47 (E8); the landed file has no FIX text and landed in one commit. But hub FIX history is NIC, so "landed first-try" stays B-negative — the same discipline as the predecessor's "none stated is never PASS".
5. **Push order == flip order, with a ~200s lag in two clusters.** Zero inversions across 24 rows (M vs B) is the strongest cross-clock pairing evidence this wave offers, and it licenses the git2 hypothesis above as a hypothesis only. The 17s git pause mid-burst did not disturb flip cadence, so drain rate (median 2s gaps) describes the lander queue, not the seats.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git and hub clocks separate and named; EVID — decidable from row-id-joined stamps already required; COST — cycles saved on the next landing-wave audit; REUSE — uses landed gates/checks, builds nothing new.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. Capture the lander-visible proof at flip time, row-id keyed (newest READY branch/sha, SEEN second, FIX-check result, branch head sha) before the burst branch dies (winner) | 4 | 5 | 5 | 5 | **19** |
| 2 | B. Pair git and hub clocks by row id only, test order preservation + lag clusters per wave, and report proxy legs labelled (commit->LANDED 209s here) never as READY->LANDED | 5 | 5 | 4 | 4 | 18 |
| 3 | C. State positions only over the enumerated subset ("3 of 24 enumerated, +6s") and name unenumerated commits (git2 `fcef317` here) as labelled hypotheses | 4 | 4 | 4 | 5 | 17 |
| 4 | D. REJECTED: quote READY->LANDED latency, first-try PASS, or "3 of 25" from clone/brief evidence that does not carry those seconds | 1 | 1 | 3 | 2 | 7 |

**Winner: A.** Findings 3-4 are the deciding evidence: for this row the READY second, the SEEN second and any FIX history are NIC forever from clone evidence, and only the landed commit survives — exactly the sibling's verdict for the 01:27 wave, repeated here at 209s scale. A costs one capture at flip time, when the lander already holds every leg. B follows because Finding 5 shows the pairing test is decidable today from stamps both sides already post. C is B's reporting discipline. D is refuted by Findings 3-4 and E8.

### First executable step (follow-up builder row)

On the next landing-wave study: table each row as row-id | filed stamp | git commit sha + committer clock | hub LANDED clock + window, with provenance (M/B/D/NIC) per cell; run the order-preservation check (git order vs hub order, inversion count, lag min/max/clusters); check: no cell carries a slug-derived wave name, every duration sums filed->LANDED on disjoint legs, both clusters and any pause are named, and the brief CHECK + freshness checker pass on the file.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Tool, 2026-12-12: this row's fill24 brief — allocation, LANDED clocks, wave window, probe, context rows | 2026-12-12 | row `t_261212022448f0ee3d` brief | tool (60d) | E5/E6/E7/E9, always labelled B |
| S2 | Tool, 2026-12-12: subject commit in-clone (committer clock, parent, file, blob vs HEAD) | 2026-12-12 | `8aa3610236b6` (`git show`/`git rev-parse` this run) | tool (60d) | E2/E3 chain legs |
| S3 | Method, 2026-12-12: same-seat predecessor study (01:27 wave chain, clock separation, NIC discipline) | 2026-12-12 | `studies/git47-fill12wave18-landing-1212.md:15-21,39,53,60,113` | method (2y) | E1/E4; Findings 1,3,4 |
| S4 | Method, 2026-12-12: sibling wave-25 audit (lander proof set, NIC legs, pair-by-row-id rule) | 2026-12-12 | `studies/git37-wave25-landing-1212.md:74-93,131-157` | method (2y) | E4 grading; Findings 3,5 |
| S5 | Tool, 2026-12-12: lander mirror + supervisor posting semantics, re-read this run | 2026-12-12 | `superleader/land_gate.py:43-67,110-159`; `burst/supervisor.py:447-450` | tool (60d) | E4/E8 form; agent-seconds semantics |
| S6 | Tool, 2026-12-12: git burst replay across all 24 enumerated rows (commit stamps, order test, lag clusters, 25-commit window count) | 2026-12-12 | `git log` this run, HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` | tool (60d) | Wave table; Finding 5; git2 hypothesis |
| S7 | Tool, 2026-12-12: this worktree at HEAD (slug absence, branch, clean-tree checks) | 2026-12-12 | HEAD `a6c08562fa2b` (`git status`/`ls` this run) | tool (60d) | E0; stand-down |

Dated sources inside their class: S1-S7 = 7. Proven math (flagged, any age, not counted): interval subtraction on one clock; leg-share = leg / sum of disjoint clock legs on the same row; mean gap = span / (n-1) on one clock; order test = absence of inversions between two total orders paired by row id.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts E5 (2026-12-12T02:12:55Z), the 209s leg, the +6s position and both lag clusters move with it; the filed->commit leg (2153s, M+M) does not.
- **Row-id filing convention.** E1 uses the predecessor's row-id stamp reading; if filing is instead the hub-created instant and it differs, filed->commit shifts by that difference and the 91.15% share must be recomputed.
- **READY/SEEN/FIX seconds are NIC.** A hub-side dump could upgrade E4/E8 and turn the B-negatives into measured legs; until then no READY->LANDED latency and no first-try PASS is claimed.
- **The 25th flip.** The git2 commit `fcef317fe36b` is the only unenumerated commit in the git burst window, but its hub second is unstated; if the 25th flip is a different row, the 4s gap before the subject needs another explanation and Finding 5's hypothesis falls — the 24-row order test is unaffected either way.

## FILES

studies/git47-wave25-landing-1212.md (new, this file only)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave25-landing-1212.md` (floor >= 5; measured by the checker this run, recorded count must equal measured count).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave25-landing-1212.md` exit 0 (measured by the checker this run).
- Scope: `git status --short` shows only this studies file added (pre-existing harness `opencode.json` edit predates this row, is untouched by the commit, and is excluded).
- Suite: `python3 -m pytest -q` whole suite green, reported by the checker sub-agent before the READY note.

READY burst/t_261212022448f0ee3d <tip sha at push; supervisor pushes this branch>
