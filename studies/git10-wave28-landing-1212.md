# git10 wave28 landing (2026-12-12): fill20 study row in the 25-row 73 s burst, commit→landed 216 s

Study date: 2026-12-12
Seat: git10 · Audited row: `t_2612120234508c2765` (SL-GOAL study git10-wave27-landing-1212 [fill20]) · This fill15 row: `t_2612120316210b91a2`
Freeze: cohort wave 2026-12-12T03:13:17Z..03:14:30Z (25 rows, B); seat probe 2026-12-12T03:16:09Z OPEN=0 (B); measured this run at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (commit 2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z, G)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git10-wave28-landing-1212.md` auditing my own
  just-landed row `t_2612120234508c2765` (done 2026-12-12T03:14:02Z, B): full
  visible note chain (claim/SEEN → READY at/by/sha → LANDED sha/at), READY→LANDED
  latency or its named absence, first-try or FIX-rounds, squash equivalence
  verified myself (never taken from the lander note alone), >=5 dated sources,
  ranked conclusion (first = do first). Done-when: brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >=5 on this file, `git status` shows only this
  file added, READY note with branch/sha + CHECK output. Stand-down if the same
  file landed first from another row (checked: absent at first edit, 2026-12-12;
  repo grep for the slug = 0 matches).
- BEST: reuse-after-audit. The predecessor study
  `studies/git10-wave27-landing-1212.md` (written by the audited row itself)
  already built the B/G/C evidence-table shape, measured its own subject
  row's 25-row wave (02:27Z), and named the still-missing filed/claimed/READY
  stamps. Gap for this row: whether that gap closed one landing later on the
  same seat, and where `e9b40fc` sits in the 25-row 03:13Z wave — measured below.
- DATA: measured this run, 2026-12-12, at HEAD `a6574fd`. Landed stamp
  2026-12-12T03:14:02Z, the wave bounds and the 03:16:09Z seat probe are
  brief-supplied (B); commit times, parents, file sets, ancestry and cohort
  order are git-read (G); every duration is computed (C). No board-history
  file exists in this clone (`.superleader/` gitignored and absent, measured
  2026-12-12). `tools/test_study_door.py` does not exist in this clone, so
  this in-file STUDY note is the FIRST-GO record, per predecessor practice.
- PLAN: (1) verify the landed commit myself (`git show`, diff tree vs commit,
  ancestry, single-commit history); (2) measure this row against the whole
  25-commit wave and the 15 brief-stamped allocated rows (commit order vs
  landed order, commit→landed band) from brief stamps + git commit times only;
  (3) name every stage the clone cannot time, never fill it; (4) rank fleet
  lessons on stated criteria with a named winner; (5) re-run the brief CHECK,
  the freshness check and the full suite before close.
- DONE-10/10: file exists non-empty; brief CHECK exits 0 with count >=5;
  freshness check exits 0 at reference date 2026-12-12; squash equivalence
  proved for `e9b40fc` (subject, file set, clean diff, ancestry); cohort
  latency band computed from all 15 allocated brief pairs (n=15, none dropped,
  the 10 non-allocated wave commits named and excluded for lacking brief stamps);
  READY/filed/claimed gaps labelled, not invented; ranked lessons scored >=3
  options with named winner and first executable step; `git status` shows only
  `studies/git10-wave28-landing-1212.md` added (the pre-existing harness-owned
  `opencode.json` modification is not mine, not staged); full suite green;
  READY note carries branch + sha + CHECK tail.

## Question

My fill20 study row `t_2612120234508c2765` — itself an audit of my wave27
landing — is brief-recorded as done at 2026-12-12T03:14:02Z, inside the
25-row burst wave 03:13:17Z..03:14:30Z. **Is the squash provably the same
one-file change, where does this row sit in the wave (order, latency,
first-try), and which stages of its chain are still unrecoverable one landing
later on the same seat?**

## Evidence table (B = brief-supplied, G = git-read this run, C = computed)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | `t_2612120234508c2765`, commit `e9b40fcf2c61be16c4114521a02b1eadb8f96776` | 2026-12-12T03:10:26Z (author = committer, `-05:00` 2026-12-11T22:10:26) | Subject `SL-GOAL study git10-wave27-landing-1212 [fill20] (burst agent git10, row t_2612120234508c2765)`; 1 file, 181 insertions: `studies/git10-wave27-landing-1212.md`; parent `a6c9e79cc066` (git44) | G (`git show e9b40fc`) |
| E2 | `t_2612120234508c2765` landed | 2026-12-12T03:14:02Z | Brief allocation: `git10 -> studies/git10-wave28-landing-1212.md — t_2612120234508c2765 done 03:14:02Z`; intent: 25 rows LANDED 03:13:17–03:14:30Z by burst_lander. No LANDED sha is quoted in the allocation, so the sha in E1 is the one verified here, not copied | B (time) + G (sha, E1/E3) |
| E3 | Squash equivalence | measured 2026-12-12 | `git show e9b40fc:studies/git10-wave27-landing-1212.md` diffs clean against the working-tree file (181 lines, `DIFF-CLEAN`); `e9b40fc` is an ancestor of HEAD `a6574fd`; linear first-parent chain, no merge | G |
| E4 | Cohort position | landed 2026-12-12T03:14:02Z | 9th of the 15 allocated landed stamps (first `t_2612120224160f85e2` git11 03:13:17Z, last allocated `t_261212022448f0ee3d` git47 03:14:28Z); 16th of the 25 first-parent wave commits in chronological order; first-parent wave range `a6c08562..355727ad` = exactly 25 commits (G). Position among all 25 landed stamps is **not** claimed: the 10 non-allocated stamps are not in this brief (E6) | B + G |
| E5 | Commit→landed latency, this row | commit 03:10:26Z → landed 03:14:02Z | **216 s** (C), 4 s over the allocated median | B + G |
| E6 | Cohort commit→landed band (allocated) | commits 03:09:23Z..03:11:05Z; landed 03:13:17Z..03:14:28Z | n=15 brief pairs, none dropped: min 201 s (git17, git48), median 212 s, mean 211.3 s, max 234 s (git11, the earliest commit); allocated commit span 102 s, allocated landed span 71 s, full-wave landed span 73 s (brief); commit order == landed order for all 15 (`order_same=True`) (C). The other 10 wave commits (git5 plan `c437259`, git1 build `be6d135`, git8 plan `1c6ad97`, git3 build `7e55cf0`, git6 plan `8fa66e7`, git4 plan `62a0031`, git7 plan `394792f`, git31 study `dabca67`, git2 study `a80e1bb`, git14 study `355727a`) carry no landed stamp in this brief's allocation, so they are named here and excluded from the band, not silently dropped | B + G |
| E7 | First-try (git-visible) | measured 2026-12-12 | `git log --all -- studies/git10-wave27-landing-1212.md` = only `e9b40fc`; subject grep for the row id = only `e9b40fc`; no FIX/rebase commit for this row in the clone. Board FIX notes, if any, are not in this repo (scoped absence) | G |
| E8 | Filed / claimed / SEEN / READY stamps | not supplied | No board-history file in the clone (`.superleader/` gitignored, absent). The predecessor studies measured the same absence for their subject rows (`git10-wave27-landing-1212.md:70`, `git10-planr27-landing-1212.md:65`). No claim/SEEN/READY at-time is recoverable for this row either. READY→LANDED latency is therefore **not computed**; 216 s (E5) is commit→landed, a different stage pair, and must not be relabelled | G (absence, scoped) |
| E9 | Distinct earlier landings, same seat | `ea076db` commit 2026-12-12T01:40:09Z landed 01:43:07Z; `ab4dcaf` commit 02:24:33Z landed 02:28:06Z | Three earlier git10 landings precede this one: `ee4642a` (r27 E F slice, 00:15:18Z→00:17:05Z), `ea076db` (own-planr27 study), `ab4dcaf` (planr27-landing study, wave27 E1). Four rows, four shas, four landed stamps — `e9b40fc` is the fourth distinct row. Conflating any two would misdate all four | G + B |
| E10 | Frozen cohort context | probe 2026-12-12T03:16:09Z | Brief: OPEN=0 for this seat after the wave; ~35 READY rows still await verdicts (READYs 03:01–03:11Z), git15 pause/FIX row and 7 HELP-blocked rows are cohort context only, not this row's chain. The 15 allocated rows are 4 fill20 wave27 studies (git9/git10/git12/git19) and 11 fill24 wave25/round-2 studies (git11/git16/git17/git18/git20/git41/git42/git44/git45/git47/git48), by commit subject (G) | B + G |

## Findings

1. **The squash is what the lander note implies — proved, not assumed.**
   `e9b40fc` is the only commit in the clone whose subject carries this row
   id (E7), touches exactly the one allocated file with 181 insertions (E1),
   matches the tree byte-for-byte (E3), and sits in linear first-parent
   ancestry. The brief's "verify squash equivalence yourself" is satisfied
   by diff + ancestry + single-commit history, all re-runnable — and needed,
   because the allocation quotes no LANDED sha at all (E2).
2. **In the wave, latency is a lander cadence, not per-row work — again,
   with the median unchanged.** All 15 allocated rows land 201–234 s after
   their commit times, mean 211.3 s, median 212 s (E6) — against wave27's
   198–217 s, mean 210.6 s, median 212.0 s (n=20,
   `git10-wave27-landing-1212.md:68`). Landed order reproduces commit order
   exactly again. The sole out-of-band tail value is git11 (234 s), the
   earliest commit of the wave (03:09:23Z): the first committer pays the
   longest queue wait, not because its diff was larger. This row's 216 s
   is 4 s over the median.
3. **First-try, on the only evidence available.** One commit ever touched
   the file (E7). No second commit, no FIX-shaped subject exists in the
   clone. "First-try" is scoped to git-visible history; a board-only FIX
   that left no commit would be invisible here and is not claimed absent.
4. **The predecessor's rank-1 lesson is still open — on its own row, again.**
   `git10-planr27-landing-1212.md:88-93` ranked "stamp every transition on
   the row" first (4.60); the wave27 study then found the same gap on the
   fill21 row (`git10-wave27-landing-1212.md:93-101`). For the fill20 row
   audited here, filed/claimed/SEEN/READY are *still* unrecoverable from
   the clone (E8): the audit chain advanced one landing, the gap did not
   move. READY→LANDED latency — the exact stage pair the common audit asks
   for — remains unmeasurable on this seat for the **fourth consecutive
   landing** (`ee4642a`, `ea076db`, `ab4dcaf`, `e9b40fc`; E9).
5. **A seat's successive landings must not borrow each other's stamps.**
   `ea076db` landed 01:43:07Z, `ab4dcaf` landed 02:28:06Z, `e9b40fc` landed
   03:14:02Z (E2/E9) — same seat, same date, different rows/shas. Any
   per-seat summary keyed only on seat+date would merge four distinct
   chains (E9).

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked
method; threshold 60 days for tool, 2 years for method
(`tools/study_freshness_check.py:5,30` at commit `1a4a4c6`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git10) | 2026-12-12 | `e9b40fcf2c61be16c4114521a02b1eadb8f96776`, `git show --stat e9b40fc` | tool (60d) | E1/E3/E5: subject, 1 file / 181 insertions, commit time, parent chain |
| 2 | fill15 brief allocation + cohort counts (this row's brief) | 2026-12-12 | row `t_2612120316210b91a2` brief: `t_2612120234508c2765` done 03:14:02Z, wave 03:13:17–03:14:30Z (25 rows), probe 03:16:09Z | tool (60d) | E2/E4/E6/E10: every B-labelled stamp |
| 3 | Predecessor study, same seat (the audited file) | 2026-12-12 | `studies/git10-wave27-landing-1212.md:63-72,93-101,135` at `e9b40fc` | tool (60d) | E8/E9 gap precedent, Finding 2 wave27 band, Finding 4 rank-1 rule still open |
| 4 | Earlier same-seat landing (wave27 subject) | 2026-12-12 | `ab4dcafa13d5c8cc94eab70f2b453f4eab0bf00d` (commit 02:24:33Z, landed 02:28:06Z per predecessor E2) | tool (60d) | E9: distinct earlier landing, not this row |
| 5 | Wave boundary + non-allocated wave commits | 2026-12-12 | `e056b193b345` (git11, commit 03:09:23Z, first), `355727ad1f54` (git14, commit 03:11:07Z, last); `c437259`, `be6d135`, `1c6ad97`, `7e55cf0`, `8fa66e7`, `62a0031`, `394792f`, `dabca67`, `a80e1bb`; `git log --first-parent a6c08562..355727ad` = 25 commits | tool (60d) | E4/E6: wave size, order, spans, named exclusions |
| 6 | HEAD at measure time | 2026-12-12 | `a6574fd0790296ab6ce0027754260338c5213d8e` (commit 03:53:11Z) | tool (60d) | E3/E4: ancestry, first-parent position |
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
| 1 | **A. Stamp READY (and filed/claimed/SEEN) on the row in UTC at each transition** — the predecessor's rank-1 rule, still unimplemented on the fourth consecutive landing (E8); only this closes READY→LANDED measurability | 5 | 4 | 5 | 3 | 5 | **4.60** |
| 2 | B. Quote the LANDED sha in the allocation/lander note (this allocation quoted only a done time, E2) — the sha had to be recovered by subject grep; with it quoted, squash verification is one command instead of a search | 4 | 5 | 5 | 5 | 3 | **4.35** |
| 3 | C. Keep the row-id + seat + subject commit format (true for `e9b40fc` and all 25 wave commits, E1/E6) and monitor the wave band: alert when a burst row's commit→landed falls outside the measured 201–234 s (mean 211.3 s, median 212 s, n=15) or landed order breaks commit order — both held exactly this wave (E6) | 3 | 5 | 4 | 4 | 3 | **3.70** |
| 4 | D. Narrative retro from relayed board notes after the fact — the only evidence class that failed four times on this seat (E8/Finding 4) | 1 | 2 | 2 | 5 | 1 | **1.80** |

Winner: A, unchanged from the predecessor study — now with four landings'
worth of evidence (subject row, two study rows, and this row's E8) instead
of three. First executable step: the lander writes the READY stamp it already
consumes onto the row (the same event the claim path can emit when events are
on), so the next landing audit reads filed/claimed/SEEN/READY/landed from the
row alone. Measurable check: for the next burst wave, >= 20 of 25 rows have all
stamps on the row, READY→LANDED latencies are reported directly, and
commit→landed is no longer used as its proxy (H08: baseline first, then compare).

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates
  order, ancestry and commit times, not the landed minutes. If the board
  record differs, B cells move and C latencies with them — G cells do not.
- E6 latencies pair brief landed stamps with git commit times across 15
  rows transcribed from the brief allocation; a transcription slip would
  show as an out-of-band value — only git11 (234 s) sits above the rest,
  explained by its earliest commit time (E6), which corroborates the
  pairing but does not prove each stamp. The 10 non-allocated wave commits
  (E6) have no brief stamp here, so the full 25-row band is **not** claimed;
  n=15 is stated wherever the band is used.
- E7's first-try is scoped to git-visible commits in this clone; board-only
  notes (SEEN/BURST/mirror/FIX) for this row are not in the repo and are
  named as a gap (E8), not reconstructed.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in
  this clone (measured 2026-12-12); the runnable dating check used here is
  `tools/study_freshness_check.py` (source 7).

## FILES

studies/git10-wave28-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave28-landing-1212.md` (must be >=5; exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/git10-wave28-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show e9b40fcf2c61` + diff `e9b40fc:studies/git10-wave27-landing-1212.md` vs tree (clean)
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_2612120316210b91a2 — branch/sha and CHECK output in the commit
message and the closing RESULT line of this row (`git log -1` on the branch).
