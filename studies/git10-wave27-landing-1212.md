# git10 wave27 landing (2026-12-12): fill21 study row in the 25-row 57 s burst, commit→landed 213 s

Study date: 2026-12-12
Seat: git10 · Audited row: `t_26121201502044166e` (SL-GOAL study git10-planr27-landing-1212 [fill21]) · This fill20 row: `t_2612120234508c2765`
Freeze: cohort wave 2026-12-12T02:27:41Z..02:28:38Z (25 rows, B); seat probe 2026-12-12T02:34:33Z OPEN=0 (B); measured this run at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (commit 2026-12-12T02:53:28Z, G)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git10-wave27-landing-1212.md` auditing my own
  just-landed row `t_26121201502044166e` (done 2026-12-12T02:28:06Z, B): full
  visible note chain (claim/SEEN → READY at/by/sha → LANDED sha/at), READY→LANDED
  latency or its named absence, first-try or FIX-rounds, squash equivalence
  verified myself (never taken from the lander note alone), >=5 dated sources,
  ranked conclusion (first = do first). Done-when: brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >=5 on this file, `git status` shows only this
  file added, READY note with branch/sha + CHECK output. Stand-down if the same
  file landed first from another row (checked: absent at first edit, 2026-12-12;
  repo grep for the slug = 0 matches).
- BEST: reuse-after-audit. The predecessor study
  `studies/git10-planr27-landing-1212.md` (written by the audited row itself)
  already built the B/G/C evidence-table shape, measured its own subject
  row's 23-row wave (01:42Z), and named the still-missing filed/claimed/READY
  stamps. Gap for this row: whether that gap closed one landing later on the
  same seat, and where `ab4dcaf` sits in the 25-row 02:27Z wave — measured below.
- DATA: measured this run, 2026-12-12, at HEAD `a6c0856`. Landed stamp
  2026-12-12T02:28:06Z, the wave bounds and the 02:34:33Z seat probe are
  brief-supplied (B); commit times, parents, file sets, ancestry and cohort
  order are git-read (G); every duration is computed (C). No board-history
  file exists in this clone (`.superleader/` gitignored and absent, measured
  2026-12-12). `tools/test_study_door.py` does not exist in this clone, so
  this in-file STUDY note is the FIRST-GO record, per predecessor practice.
- PLAN: (1) verify the landed commit myself (`git show`, diff tree vs commit,
  ancestry, single-commit history); (2) measure this row against the whole
  25-commit wave and the 20 brief-stamped allocated rows (commit order vs
  landed order, commit→landed band) from brief stamps + git commit times only;
  (3) name every stage the clone cannot time, never fill it; (4) rank fleet
  lessons on stated criteria with a named winner; (5) re-run the brief CHECK,
  the freshness check and the full suite before close.
- DONE-10/10: file exists non-empty; brief CHECK exits 0 with count >=5;
  freshness check exits 0 at reference date 2026-12-12; squash equivalence
  proved for `ab4dcaf` (subject, file set, clean diff, ancestry); cohort
  latency band computed from all 20 allocated brief pairs (n=20, none dropped,
  the 5 non-allocated wave commits named and excluded for lacking brief stamps);
  READY/filed/claimed gaps labelled, not invented; ranked lessons scored >=3
  options with named winner and first executable step; `git status` shows only
  `studies/git10-wave27-landing-1212.md` added (the pre-existing harness-owned
  `opencode.json` modification is not mine, not staged); full suite green;
  READY note carries branch + sha + CHECK tail.

## Question

My fill21 study row `t_26121201502044166e` — itself an audit of my plan-r27
landing — is brief-recorded as done at 2026-12-12T02:28:06Z, inside the
25-row burst wave 02:27:41Z..02:28:38Z. **Is the squash provably the same
one-file change, where does this row sit in the wave (order, latency,
first-try), and which stages of its chain are still unrecoverable one landing
later on the same seat?**

## Evidence table (B = brief-supplied, G = git-read this run, C = computed)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | `t_26121201502044166e`, commit `ab4dcafa13d5c8cc94eab70f2b453f4eab0bf00d` | 2026-12-12T02:24:33Z (author = committer, `-05:00` 2026-12-11T21:24:33) | Subject `SL-GOAL study git10-planr27-landing-1212 [fill21] (burst agent git10, row t_26121201502044166e)`; 1 file, 172 insertions: `studies/git10-planr27-landing-1212.md`; parent `af5f17af8e88` (git31), child `cc0443d` (git6 plan) | G (`git show ab4dcaf`) |
| E2 | `t_26121201502044166e` landed | 2026-12-12T02:28:06Z | Brief allocation: `git10 -> studies/git10-wave27-landing-1212.md — t_26121201502044166e done 02:28:06Z`; intent: 25 rows LANDED 02:27:41–02:28:38Z by burst_lander. No LANDED sha is quoted in the allocation, so the sha in E1 is the one verified here, not copied | B (time) + G (sha, E1/E3) |
| E3 | Squash equivalence | measured 2026-12-12 | `git show ab4dcaf:studies/git10-planr27-landing-1212.md` diffs clean against the working-tree file (172 lines, `DIFF-CLEAN`); `ab4dcaf` is an ancestor of HEAD `a6c0856` (first-parent position 20 from HEAD at measure time); linear first-parent chain, no merge | G |
| E4 | Cohort position | landed 2026-12-12T02:28:06Z | 9th of the 20 allocated landed stamps (first `t_2612120133104b2e1c` git13 02:27:41Z, last `t_2612120150105edabc` git2 02:28:38Z); 11th of the 25 first-parent wave commits in chronological order; first-parent wave range `dc13aad^..e89b71a` = exactly 25 commits (G) | B + G |
| E5 | Commit→landed latency, this row | commit 02:24:33Z → landed 02:28:06Z | **213 s** (C) | B + G |
| E6 | Cohort commit→landed band (allocated) | commits 02:24:12Z..02:25:20Z; landed 02:27:41Z..02:28:38Z | n=20 brief pairs, none dropped: min 198 s, median 212.0 s, mean 210.6 s, max 217 s; commit span 68 s, landed span 57 s; commit order == landed order for all 20 (`order_same=True`) (C). The other 5 wave commits (git4 plan `608e5b4`, git3 plan `b3ef155`, git6 plan `cc0443d`, git5 plan `924eab8`, git1 double `4f01c64`) carry no landed stamp in this brief's allocation, so they are named here and excluded from the band, not silently dropped | B + G |
| E7 | First-try (git-visible) | measured 2026-12-12 | `git log --all -- studies/git10-planr27-landing-1212.md` = only `ab4dcaf`; subject grep for the row id = only `ab4dcaf`; no FIX/rebase commit for this row in the clone. Board FIX notes, if any, are not in this repo (scoped absence) | G |
| E8 | Filed / claimed / SEEN / READY stamps | not supplied | No board-history file in the clone (`.superleader/` gitignored, absent). The predecessor study measured the same absence for its subject row (`git10-planr27-landing-1212.md:65`). No claim/SEEN/READY at-time is recoverable for this row either. READY→LANDED latency is therefore **not computed**; 213 s (E5) is commit→landed, a different stage pair, and must not be relabelled | G (absence, scoped) |
| E9 | Distinct earlier landing, same seat | subject row `t_261212004833238e5f` commit `ea076db` 2026-12-12T01:40:09Z, landed 2026-12-12T01:43:07Z | The plan-r27 study landed ~45 min before the study-of-it (`ab4dcaf`, E1). Two landings, two rows, two shas — `ea076db` ≠ `ab4dcaf`; and this fill20 row `t_2612120234508c2765` is a third, distinct row. Conflating any two would misdate all three | G + B |
| E10 | Frozen cohort context | probe 2026-12-12T02:34:33Z | Brief: OPEN=0 for this seat after the wave; 5 READY rows (git1/git3/git4/git5/git6, READYs 02:11–02:14Z), 23 unclaimed fill24 rows, the git15 PAUSED/FIX row and 7 HELP-blocked rows are cohort context only, not this row's chain. Same seat names in E6's wave commits are landed fill21/plan rows — different rows, not these awaiting verdicts | B |

## Findings

1. **The squash is what the lander note implies — proved, not assumed.**
   `ab4dcaf` is the only commit in the clone whose subject carries this row
   id (E7), touches exactly the one allocated file with 172 insertions (E1),
   matches the tree byte-for-byte (E3), and sits in linear first-parent
   ancestry. The brief's "verify squash equivalence yourself" is satisfied
   by diff + ancestry + single-commit history, all re-runnable — and needed,
   because the allocation quotes no LANDED sha at all (E2).
2. **In the wave, latency is a lander cadence, not per-row work — again.**
   All 20 allocated rows land 198–217 s after their commit times, mean
   210.6 s (E6), and landed order reproduces commit order exactly. This
   row's 213 s is 1 s over the median. The three shortest (git2 198 s, git30
   198 s, git8 199 s) are the last three allocated commits — the tail of the
   queue lands closer to its commits, not because those diffs were smaller.
3. **First-try, on the only evidence available.** One commit ever touched
   the file (E7). No second commit, no FIX-shaped subject exists in the
   clone. "First-try" is scoped to git-visible history; a board-only FIX
   that left no commit would be invisible here and is not claimed absent.
4. **The predecessor's rank-1 lesson is still open — on its own row, again.**
   `git10-planr27-landing-1212.md:88-93` ranked "stamp every transition on
   the row" first (4.60) because filed/claimed were unrecoverable for the
   r27 subject row, and its own row then repeated the gap (E8 there). For
   the fill21 row audited here, filed/claimed/SEEN/READY are *still*
   unrecoverable from the clone (E8): the audit chain advanced one landing,
   the gap did not move. READY→LANDED latency — the exact stage pair the
   common audit asks for — remains unmeasurable on this seat for the third
   consecutive landing (E9).
5. **A seat's successive landings must not borrow each other's stamps.**
   `ea076db` landed 01:43:07Z (E9), `ab4dcaf` landed 02:28:06Z (E2), and
   this fill20 row is a third row on the same seat/date. Any per-seat
   summary keyed only on seat+date would merge three distinct chains.

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked
method; threshold 60 days for tool, 2 years for method
(`tools/study_freshness_check.py:5,30` at commit `1a4a4c6`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git10) | 2026-12-12 | `ab4dcafa13d5c8cc94eab70f2b453f4eab0bf00d`, `git show --stat ab4dcaf` | tool (60d) | E1/E3/E5: subject, 1 file / 172 insertions, commit time, parent chain |
| 2 | fill20 brief allocation + cohort counts (this row's brief) | 2026-12-12 | row `t_2612120234508c2765` brief: `t_26121201502044166e` done 02:28:06Z, wave 02:27:41–02:28:38Z (25 rows), probe 02:34:33Z | tool (60d) | E2/E4/E6/E10: every B-labelled stamp |
| 3 | Predecessor study, same seat (the audited file) | 2026-12-12 | `studies/git10-planr27-landing-1212.md:65,88-93` at `ab4dcaf` | tool (60d) | E8 gap precedent, Finding 4 rank-1 rule still open |
| 4 | Subject row of the predecessor study | 2026-12-12 | `ea076dbd4182` (commit 01:40:09Z, landed 01:43:07Z per predecessor E2/E9) | tool (60d) | E9: distinct earlier landing, not this row |
| 5 | Wave boundary + non-allocated wave commits | 2026-12-12 | `dc13aadde8de` (git13, commit 02:24:12Z, first), `e89b71a9dc28` (git2, commit 02:25:20Z, last); `608e5b4`, `b3ef155`, `cc0443d`, `924eab8`, `4f01c64`; `git log --first-parent dc13aad^..e89b71a` = 25 commits | tool (60d) | E4/E6: wave size, order, spans, named exclusions |
| 6 | HEAD at measure time | 2026-12-12 | `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (commit 02:53:28Z) | tool (60d) | E3/E4: ancestry, first-parent distance 20 |
| 7 | Study freshness checker | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py:5,30` | tool (60d) | dated-source age classes this file passes |

Foundational (not counted): a clean diff proves content identity between
commit and tree, not the lander's intent — intent stays with the B-labelled
lander note (E2). A definition of the evidence, not a dated claim.

## Ranked fleet lessons (first = do first)

Criteria (1–5, 5 best, weighted): recoverability of the stage chain 0.35 ·
no added landing latency 0.20 · false-block safety 0.20 · cost 0.10 ·
coverage of the measured gaps (E8, Finding 4) 0.15.

| Rank | Lesson | Rec. | Lat. | Safe | Cost | Cov. | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp READY (and filed/claimed/SEEN) on the row in UTC at each transition** — the predecessor's rank-1 rule, still unimplemented on its own row two landings later (E8); only this closes READY→LANDED measurability | 5 | 4 | 5 | 3 | 5 | **4.60** |
| 2 | B. Quote the LANDED sha in the allocation/lander note (this allocation quoted only a done time, E2) — the sha had to be recovered by subject grep; with it quoted, squash verification is one command instead of a search | 4 | 5 | 5 | 5 | 3 | **4.35** |
| 3 | C. Keep the row-id + seat + subject commit format (true for `ab4dcaf` and all 25 wave commits, E1/E6) and monitor the wave band: alert when a burst row's commit→landed falls outside the measured 198–217 s (mean 210.6 s, n=20) or landed order breaks commit order — both held exactly this wave (E6) | 3 | 5 | 4 | 4 | 3 | **3.70** |
| 4 | D. Narrative retro from relayed board notes after the fact — the only evidence class that failed three times on this seat (E8/Finding 4) | 1 | 2 | 2 | 5 | 1 | **1.80** |

Winner: A, unchanged from the predecessor study — now with three landings'
worth of evidence (subject row, study row, and this row's E8) instead of two.
First executable step: the lander writes the READY stamp it already consumes
onto the row (the same event the claim path can emit when events are on), so
the next landing audit reads filed/claimed/SEEN/READY/landed from the row
alone. Measurable check: for the next burst wave, >= 20 of 25 rows have all
stamps on the row, READY→LANDED latencies are reported directly, and
commit→landed is no longer used as its proxy (H08: baseline first, then compare).

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates
  order, ancestry and commit times, not the landed minutes. If the board
  record differs, B cells move and C latencies with them — G cells do not.
- E6 latencies pair brief landed stamps with git commit times across 20
  rows transcribed from the brief allocation; a transcription slip would
  show as an out-of-band value — none appeared outside 198–217 s, which
  corroborates the pairing but does not prove each stamp. The 5
  non-allocated wave commits (E6) have no brief stamp here, so the full
  25-row band is **not** claimed; n=20 is stated wherever the band is used.
- E7's first-try is scoped to git-visible commits in this clone; board-only
  notes (SEEN/BURST/mirror/FIX) for this row are not in the repo and are
  named as a gap (E8), not reconstructed.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in
  this clone; the runnable dating check used here is
  `tools/study_freshness_check.py` (source 7).

## FILES

studies/git10-wave27-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave27-landing-1212.md` (must be >=5; exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/git10-wave27-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show ab4dcafa13d5` + diff `ab4dcaf:studies/git10-planr27-landing-1212.md` vs tree (clean)
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_2612120234508c2765 — branch/sha and CHECK output in the commit
message and the closing RESULT line of this row (`git log -1` on the branch).
