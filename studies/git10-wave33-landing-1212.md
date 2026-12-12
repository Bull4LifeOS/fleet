# git10 wave33 landing (2026-12-12): fill11 study row in the 11-row burst, commit→landed 125 s

Study date: 2026-12-12
Seat: git10 · Audited row: `t_2612120316210b91a2` (SL-GOAL study git10-wave28-landing-1212 [fill15]) · This fill11 row: `t_261212044809e61637`
Freeze: eleven-row flip window 2026-12-12T04:41:14Z..04:41:45Z (B); allocated landed stamps 04:41:23Z..04:41:45Z (11 rows, B); leader seat probe 2026-12-12T04:47:46Z OPEN=0 per seat (B); measured this run at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (commit 2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z, G)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git10-wave33-landing-1212.md` auditing my own
  just-landed row `t_2612120316210b91a2` (done 2026-12-12T04:41:27Z, B): full
  visible note chain (claim/SEEN/mirror → READY at/by/sha → LANDED sha/at),
  READY→LANDED latency or its named absence, first-try or FIX-rounds, squash
  equivalence verified myself (never taken from the lander note alone),
  brief-404/mirror lag if any, >=5 dated sources, ranked conclusion
  (first = do first). Done-when: brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >=5 on this file, `git status` shows only this
  file added, READY note with branch/sha + CHECK output. Stand-down if the same
  file landed first from another row (checked: absent at first edit, 2026-12-12;
  repo glob for `*wave33*` = 0 matches).
- BEST: reuse-after-audit. The predecessor study
  `studies/git10-wave28-landing-1212.md` (written by the audited row itself)
  already built the B/G/C evidence-table shape, measured its own subject
  row's 25-row wave (03:13Z), and named the still-missing
  filed/claimed/READY stamps. Gap for this row: whether that gap closed one
  landing later on the same seat, and where `86c8e7c` sits in the 11-row
  04:41Z wave — measured below.
- DATA: measured this run, 2026-12-12, at HEAD `f4ea304`. Landed stamp
  2026-12-12T04:41:27Z, the flip window, the allocation stamps and the
  04:47:46Z seat probe are brief-supplied (B); commit times, parents, file
  sets, ancestry and cohort order are git-read (G); every duration is
  computed (C). No board-history file exists in this clone (`.superleader/`
  gitignored and absent, measured 2026-12-12). `tools/test_study_door.py`
  does not exist in this clone (`tools/` holds only
  `study_freshness_check.py`, measured 2026-12-12), so this in-file STUDY
  note is the FIRST-GO record, per predecessor practice.
- PLAN: (1) verify the landed commit myself (`git show`, diff tree vs commit,
  ancestry, single-commit history); (2) measure this row against the whole
  11-row wave (commit order vs landed order, commit→landed band) from brief
  stamps + git commit times only; (3) name every stage the clone cannot time,
  never fill it; (4) rank fleet lessons on stated criteria with a named
  winner; (5) re-run the brief CHECK, the freshness check and the full suite
  before close.
- DONE-10/10: file exists non-empty; brief CHECK exits 0 with count >=5;
  freshness check exits 0 at reference date 2026-12-12; squash equivalence
  proved for `86c8e7c` (subject, file set, clean diff, ancestry); cohort
  latency band computed from all 11 allocated brief pairs (n=11, none dropped);
  READY/filed/claimed gaps labelled, not invented; ranked lessons scored >=3
  options with named winner and first executable step; `git status` shows only
  `studies/git10-wave33-landing-1212.md` added (the pre-existing harness-owned
  `opencode.json` modification is not mine, not staged); full suite green;
  READY note carries branch + sha + CHECK tail.

## Question

My fill15 study row `t_2612120316210b91a2` — itself an audit of my wave27
landing — is brief-recorded as done at 2026-12-12T04:41:27Z, inside the
eleven-row flip window 04:41:14Z..04:41:45Z. **Is the squash provably the same
one-file change, where does this row sit in the wave (order, latency,
first-try), and which stages of its chain are still unrecoverable one landing
later on the same seat?**

## Evidence table (B = brief-supplied, G = git-read this run, C = computed)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | `t_2612120316210b91a2`, commit `86c8e7c730bf03b40fbc37ed8f213d2a2ee05603` | 2026-12-12T04:39:22Z (author = committer, `-05:00` 2026-12-11T23:39:22) | Subject `SL-GOAL study git10-wave28-landing-1212 [fill15] (burst agent git10, row t_2612120316210b91a2)`; 1 file, 186 insertions: `studies/git10-wave28-landing-1212.md`; parent `673ad4ebe17e` (git22) | G (`git show 86c8e7c`) |
| E2 | `t_2612120316210b91a2` landed | 2026-12-12T04:41:27Z | Brief allocation: `git10 -> studies/git10-wave33-landing-1212.md — t_2612120316210b91a2 done 04:41:27Z`; intent: eleven rows flipped done 04:41:14Z-04:41:45Z, zeroing the eleven seats. No LANDED sha is quoted in the allocation, so the sha in E1 is the one verified here, not copied | B (time) + G (sha, E1/E3) |
| E3 | Squash equivalence | measured 2026-12-12 | `git show 86c8e7c:studies/git10-wave28-landing-1212.md` diffs clean against the working-tree file (186 lines, `DIFF-CLEAN`); `86c8e7c` is an ancestor of HEAD `f4ea304`; linear first-parent chain, no merge | G |
| E4 | Cohort position | landed 2026-12-12T04:41:27Z | 3rd of the 11 allocated landed stamps (first allocated `t_26121203525107b859` git1 04:41:23Z, last allocated `t_2612120316197bf26f` git9 04:41:45Z); also 3rd of the 11 wave commits in chronological order; first-parent wave range `6600cf99..04e1ca78` = exactly 11 commits (G) | B + G |
| E5 | Commit→landed latency, this row | commit 04:39:22Z → landed 04:41:27Z | **125 s** (C), 1 s under the allocated median | B + G |
| E6 | Cohort commit→landed band (allocated) | commits 04:39:18Z..04:39:35Z; landed 04:41:23Z..04:41:45Z | n=11 brief pairs, none dropped: min 124 s (git22 `t_2612120340457d664d`, commit 04:39:21Z → landed 04:41:25Z), median 126 s, mean 126.3 s, max 130 s (git9, commit 04:39:35Z → landed 04:41:45Z, the latest commit); allocated commit span 17 s, allocated landed span 22 s, full brief flip window 31 s (04:41:14Z..45Z, B); commit order == landed order for all 11 (`order_same=True`) (C). The 04:41:14Z window start carries no allocated stamp in this brief (earliest allocated is 04:41:23Z), so the 9 s difference is named here, not reconciled | B + G |
| E7 | First-try (git-visible) | measured 2026-12-12 | `git log --all -- studies/git10-wave28-landing-1212.md` = only `86c8e7c`; subject grep for the row id = only `86c8e7c`; no FIX/rebase commit for this row in the clone. Board FIX notes, if any, are not in this repo (scoped absence) | G |
| E8 | Filed / claimed / SEEN / READY stamps; brief-404/mirror | not supplied | No board-history file in the clone (`.superleader/` gitignored, absent). The predecessor studies measured the same absence for their subject rows (`git10-wave28-landing-1212.md:70`). No claim/SEEN/READY at-time is recoverable for this row either. READY→LANDED latency is therefore **not computed**; 125 s (E5) is commit→landed, a different stage pair, and must not be relabelled. This brief's allocation labels the git3/git4/git6 (fill3) and git9 (fill15) chains with BURST-404 → mirror, but carries no such label for git10, and this row's own brief was readable this run (B) — board-side lag, if any, stays the named gap, not a reconstructed stamp | G (absence, scoped) + B |
| E9 | Distinct earlier landings, same seat | `e9b40fc` commit 2026-12-12T03:10:26Z landed 03:14:02Z; `ab4dcaf` commit 2026-12-12T02:24:33Z landed 02:28:06Z | Four earlier git10 landings precede this one: `ee4642a` (r27 E/F slice, commit 2026-12-12T00:15:18Z), `ea076db` (own-planr27 study, commit 01:40:09Z), `ab4dcaf` (planr27-landing study), `e9b40fc` (wave27 study, wave28 E1/E9). Five rows, five shas, five landed stamps — `86c8e7c` is the fifth distinct row. Conflating any two would misdate all five | G + B |
| E10 | Frozen cohort context | probe 2026-12-12T04:47:46Z | Brief: OPEN=0 for each of the eleven seats after the flips; this fill11 wave restores open >=50 and every-seat >=1. The 16 fill16 rows claimed-stuck on brief-404, the git15 workflow-proof row and the 7 HELP-blocked rows are cohort context only, not this row's chain (B). Wave composition by commit subject (G): 4 fill3 wave27b studies (git3/git4/git6 + git7 SL-X), 2 fill15 wave28 studies (git9/git10), git1 SL-A, git2 SL-C, git5 SL-G, git8 fill5 wave30 study, git22 fill24b wave29 study | B + G |

## Findings

1. **The squash is what the lander note implies — proved, not assumed.**
   `86c8e7c` is the only commit in the clone whose subject carries this row
   id (E7), touches exactly the one allocated file with 186 insertions (E1),
   matches the tree byte-for-byte (E3), and sits in linear first-parent
   ancestry. The brief's "verify squash equivalence yourself" is satisfied
   by diff + ancestry + single-commit history, all re-runnable — and needed,
   because the allocation quotes no LANDED sha at all (E2).
2. **In the wave, latency is a lander cadence, not per-row work — and the
   cadence tightened sharply.** All 11 allocated rows land 124–130 s after
   their commit times, mean 126.3 s, median 126 s (E6) — against wave28's
   201–234 s, mean 211.3 s, median 212 s (n=15,
   `git10-wave28-landing-1212.md:68`). The median fell 86 s wave-over-wave
   while the landed order still reproduces commit order exactly. The spread
   also collapsed (range 6 s vs 33 s), so commit→landed here is a queue
   cadence with at most a few seconds of per-row jitter, not a measure of
   each row's work. This row's 125 s is 1 s under the median.
3. **First-try, on the only evidence available.** One commit ever touched
   the file (E7). No second commit, no FIX-shaped subject exists in the
   clone. "First-try" is scoped to git-visible history; a board-only FIX
   that left no commit would be invisible here and is not claimed absent.
4. **The predecessor's rank-1 lesson is still open — on its own row, again,
   for the fifth consecutive landing.** `git10-planr27-landing-1212.md`
   ranked "stamp every transition on the row" first; the wave27 and wave28
   studies then found the same gap on the next two landings. For the fill15
   row audited here, filed/claimed/SEEN/READY are *still* unrecoverable from
   the clone (E8): the audit chain advanced one landing, the gap did not
   move. READY→LANDED latency — the exact stage pair the common audit asks
   for — remains unmeasurable on this seat for the **fifth consecutive
   landing** (`ee4642a`, `ea076db`, `ab4dcaf`, `e9b40fc`, `86c8e7c`; E9).
   The wave27b/fill3 and git9/fill15 BURST-404 → mirror chains in this same
   brief (E8) show the mirror stage does get named when it bites; git10's
   chain simply has no readable stage stamps at all.
5. **A seat's successive landings must not borrow each other's stamps.**
   `e9b40fc` landed 03:14:02Z, `86c8e7c` landed 04:41:27Z (E2/E9) — same
   seat, same date, different rows/shas; likewise all eleven wave33 shas are
   distinct rows inside 17 s of commit time (E4/E6). Any per-seat summary
   keyed only on seat+date would merge five distinct git10 chains (E9).

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked
method; threshold 60 days for tool, 2 years for method
(`tools/study_freshness_check.py:5,30` at commit `1a4a4c6`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git10) | 2026-12-12 | `86c8e7c730bf03b40fbc37ed8f213d2a2ee05603`, `git show --stat 86c8e7c` | tool (60d) | E1/E3/E5: subject, 1 file / 186 insertions, commit time, parent chain |
| 2 | fill11 brief allocation + cohort counts (this row's brief) | 2026-12-12 | row `t_261212044809e61637` brief: `t_2612120316210b91a2` done 04:41:27Z, flips 04:41:14–04:41:45Z (11 rows), probe 04:47:46Z OPEN=0 | tool (60d) | E2/E4/E6/E10: every B-labelled stamp |
| 3 | Predecessor study, same seat (the audited file) | 2026-12-12 | `studies/git10-wave28-landing-1212.md:63-72,96-104,139-151` at `86c8e7c` | tool (60d) | E8/E9 gap precedent, Finding 2 wave28 band, Finding 4 rank-1 rule still open |
| 4 | Earlier same-seat landing (wave28 subject) | 2026-12-12 | `e9b40fcf2c61be16c4114521a02b1eadb8f96776` (commit 03:10:26Z, landed 03:14:02Z per predecessor E2) | tool (60d) | E9: distinct earlier landing, not this row |
| 5 | Wave boundary commits (wave33) | 2026-12-12 | `6600cf99adaf` (git1, commit 04:39:18Z, first), `04e1ca78de24` (git9, commit 04:39:35Z, last); `git log --first-parent 6600cf9^..04e1ca7` = exactly 11 commits, incl. `673ad4e`, `2a068a1`, `640c05b`, `ca09887`, `3eef259`, `d67e425`, `adeaeb0`, `5e37979` | tool (60d) | E4/E6: wave size, order, spans |
| 6 | HEAD at measure time | 2026-12-12 | `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (commit 04:53:05Z) | tool (60d) | E3/E4: ancestry, first-parent position |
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
| 1 | **A. Stamp READY (and filed/claimed/SEEN) on the row in UTC at each transition** — the predecessor's rank-1 rule, still unimplemented on the fifth consecutive landing (E8); only this closes READY→LANDED measurability | 5 | 4 | 5 | 3 | 5 | **4.60** |
| 2 | B. Quote the LANDED sha in the allocation/lander note (this allocation quoted only a done time, E2) — the sha had to be recovered by subject grep; with it quoted, squash verification is one command instead of a search | 4 | 5 | 5 | 5 | 3 | **4.35** |
| 3 | C. Keep the row-id + seat + subject commit format (true for `86c8e7c` and all 11 wave commits, E1/E6) and monitor the wave band: alert when a burst row's commit→landed falls outside the measured 124–130 s (mean 126.3 s, median 126 s, n=11) or landed order breaks commit order — both held exactly this wave (E6); retune the band per wave, since the median moved 212 s → 126 s between wave28 and wave33 | 3 | 5 | 4 | 4 | 3 | **3.70** |
| 4 | D. Narrative retro from relayed board notes after the fact — the only evidence class that failed five times on this seat (E8/Finding 4) | 1 | 2 | 2 | 5 | 1 | **1.80** |

Winner: A, unchanged from the predecessor study — now with five landings'
worth of evidence (subject row, three study rows, and this row's E8) instead
of four. First executable step: the lander writes the READY stamp it already
consumes onto the row (the same event the claim path can emit when events are
on), so the next landing audit reads filed/claimed/SEEN/READY/landed from the
row alone. Measurable check: for the next burst wave, >= 20 of 25 rows have all
stamps on the row, READY→LANDED latencies are reported directly, and
commit→landed is no longer used as its proxy (H08: baseline first, then compare).

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates
  order, ancestry and commit times, not the landed minutes. If the board
  record differs, B cells move and C latencies with them — G cells do not.
- The brief intent window starts at 04:41:14Z but the earliest allocated
  stamp is 04:41:23Z (E6); which row, if any, flipped at 04:41:14Z is not
  stated in this brief. The git side is unambiguous — exactly 11 commits in
  the window — so the gap is a naming gap in B, not an extra commit. E6
  latencies pair brief landed stamps with git commit times across 11 rows
  transcribed from the brief allocation; a transcription slip would show as
  an out-of-band value — the band is tight (124–130 s), which corroborates
  the pairing but does not prove each stamp.
- E7's first-try is scoped to git-visible commits in this clone; board-only
  notes (SEEN/BURST/mirror/FIX) for this row are not in the repo and are
  named as a gap (E8), not reconstructed. In particular, whether this row
  ever hit the brief-404/mirror lag that the git3/git4/git6/git9 chains in
  this brief name cannot be read from the clone.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in
  this clone (measured 2026-12-12); the runnable dating check used here is
  `tools/study_freshness_check.py` (source 7).

## FILES

studies/git10-wave33-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave33-landing-1212.md` (must be >=5; exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/git10-wave33-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show 86c8e7c730bf` + diff `86c8e7c:studies/git10-wave28-landing-1212.md` vs tree (clean)
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_261212044809e61637 — branch/sha and CHECK output in the commit
message and the closing RESULT line of this row (`git log -1` on the branch).
