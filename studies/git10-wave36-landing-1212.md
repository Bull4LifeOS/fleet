# git10 wave36 landing (2026-12-12): fill11 row in the 10-row burst, commit→landed 143 s

Study date: 2026-12-12
Seat: git10 · Audited primary row: `t_261212044809e61637` (SL-GOAL study git10-wave33-landing-1212 [fill11], LANDED `f82917c6575a` 05:56:46Z) · Second row: unnamed in this brief, strongest candidate `t_2612120453115a21a4` (SL-PLAN round 31 E F, commit `eb4fa29ccaf1`) — labelled candidate, not asserted · This fill5b row: `t_261212060205303a83`
Freeze: ten-row flip window 2026-12-12T05:56:39Z..05:57:00Z (B, checker-verified per intent); allocated landed stamps 05:56:39Z..05:57:00Z (5 rows, B); leader full-pool probe 2026-12-12T06:01:51Z OPEN=0 for git8/git9/git10/git11/git25, pool OPEN=47 (B); measured this run at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (commit 2026-12-12T01:53:20-05:00 = 06:53:20Z, G). Census context at freeze (B): ~35 READY rows await verdicts at cycle147.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git10-wave36-landing-1212.md` auditing my two
  rows zeroed by the probe: primary `t_261212044809e61637` (LANDED
  `f82917c6575a` 2026-12-12T05:56:46Z, B) and the second row flipped before
  the 06:01:51Z probe (read its `done_at` from the row, never assumed).
  Common audit: note chains (claim/SEEN/mirror → READY at/by/sha → LANDED
  sha/at), READY→LANDED latency, first-try or FIX-rounds, >=5 dated
  sources, ranked conclusion (first = do first). Done-when: brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >=5 on this file, `git status`
  shows only this file added, READY note with branch/sha + CHECK output.
  Stand-down if the same file landed first from another row (checked:
  absent at first edit, 2026-12-12; repo glob `*wave36*` = 0 matches).
- BEST: reuse-after-audit of my own predecessor
  `studies/git10-wave33-landing-1212.md` (the audited primary row's own
  deliverable, landed as `f82917c`): it already proved B/G/C table shape,
  squash verification, cohort banding, and ranked "stamp every transition"
  first. Gap for this row: that allocation quoted no LANDED sha; this
  brief quotes sha+stamp for the primary row but names no second row at
  all — whether the gap moved is measured below.
- DATA: measured this run, 2026-12-12, at HEAD `406e282`. Landed stamps,
  flip window and the 06:01:51Z probe are brief-supplied (B); commit
  times, parents, file sets, ancestry and wave order are git-read (G);
  every duration is computed (C). No board-history file exists in this
  clone (`.superleader/` gitignored and absent, per predecessor
  `git10-wave33-landing-1212.md:31-32`), so hub note chains and the second
  row's `done_at` are not readable here and are named as gaps, never
  filled. `tools/test_study_door.py` does not exist in this clone
  (`tools/` holds only `study_freshness_check.py`, measured 2026-12-12),
  so this in-file STUDY note is the FIRST-GO record, per predecessor
  practice.
- PLAN: (1) verify the landed commit myself (`git show`, diff tree vs
  commit, ancestry, single-commit history); (2) measure this row against
  the whole 10-commit wave (commit order vs allocated landed order,
  commit→landed band) from brief stamps + git commit times only;
  (3) identify the second row by git-visible pattern only, labelled as
  candidate, with its `done_at` left unread rather than invented;
  (4) name every stage the clone cannot time; (5) rank fleet lessons on
  stated criteria with a named winner; (6) re-run the brief CHECK, the
  freshness check and the full suite before close.
- DONE-10/10: file exists non-empty; brief CHECK exits 0 with count >=5;
  freshness check exits 0 at reference date 2026-12-12; squash equivalence
  proved for `f82917c` (subject, file set, clean diff, ancestry); cohort
  latency band computed from all 5 allocated brief pairs (n=5, none
  dropped); second row presented as labelled candidate with scoped
  absence for its `done_at`; READY→LANDED gaps labelled, not invented;
  ranked lessons scored >=3 options with named winner and first
  executable step; `git status` shows only
  `studies/git10-wave36-landing-1212.md` added (the pre-existing
  harness-owned `opencode.json` modification is not mine, not staged);
  full suite green; READY note carries branch + sha + CHECK tail.

## Question

My fill11 study row `t_261212044809e61637` (the git10-wave33 study) is
brief-recorded LANDED `f82917c6575a` at 2026-12-12T05:56:46Z, inside the
checker-verified ten-row flip window 05:56:39Z..05:57:00Z, and the
06:01:51Z probe found git10 OPEN=0. **Is the squash provably the same
one-file change, where does this row sit in the wave (order, latency,
first-try), which row is the second flipped row and can its `done_at` be
read from this clone, and which stages of the chain remain unrecoverable?**

## Evidence table (B = brief-supplied, G = git-read this run, C = computed)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | `t_261212044809e61637`, commit `f82917c6575a34eb161548f9d9b7e5b20287e25f` | 2026-12-12T05:54:23Z (author = committer, `-05:00` 2026-12-12T00:54:23) | Subject `SL-GOAL study git10-wave33-landing-1212 [fill11] (burst agent git10, row t_261212044809e61637)`; 1 file, 195 insertions: `studies/git10-wave33-landing-1212.md`; parent `39e65b1` (git1 SL-A) | G (`git show f82917c`) |
| E2 | `t_261212044809e61637` landed | 2026-12-12T05:56:46Z | Brief allocation: `git10 -> studies/git10-wave36-landing-1212.md — t_261212044809e61637 LANDED f82917c6575a 05:56:46Z`; intent: rows flipped done 05:56:39Z–05:57:00Z (checker-verified wave `done_at`), zeroing git8/git9/git10/git11/git25 at the 06:01:51Z probe (OPEN=0 each, pool OPEN=47). Unlike the predecessor wave33 allocation, this one quotes the LANDED sha, and it matches the git-read commit E1 | B (time) + G (sha, E1/E3) |
| E3 | Squash equivalence | measured 2026-12-12 | `git show f82917c:studies/git10-wave33-landing-1212.md` diffs clean against the working-tree file (195 lines, `DIFF-CLEAN`); `f82917c` is an ancestor of HEAD `406e282`; linear first-parent chain, no merge | G |
| E4 | Cohort position | landed 2026-12-12T05:56:46Z | 4th of the 10 wave commits in chronological order (git25 `1894a2f` 05:54:17Z, git11 `cc3b447` 05:54:19Z, git1 `39e65b1` 05:54:21Z, then git10); 3rd of the 5 allocated landed stamps (git25 05:56:39Z first allocated and brief-labelled first flip of the 10-wave, git11 05:56:42Z, git10, git8 05:56:58Z, git9 05:57:00Z last allocated); first-parent wave range `1894a2f^..2a2d699` = exactly 10 commits (G) | B + G |
| E5 | Commit→landed latency, this row | commit 05:54:23Z → landed 05:56:46Z | **143 s** (C), equal to the allocated median | B + G |
| E6 | Cohort commit→landed band (allocated) | commits 05:54:17Z..05:54:36Z; landed 05:56:39Z..05:57:00Z | n=5 brief pairs, none dropped: git25 142 s (05:54:17→05:56:39), git11 143 s, git10 143 s, git8 144 s, git9 144 s (last allocated); min 142 s, median 143 s, mean 143.2 s, max 144 s; allocated commit span 19 s, allocated landed span 21 s, full brief flip window 21 s (05:56:39Z..05:57:00Z, B, 10 rows); commit order == landed order for all 5 allocated (`order_same=True`) (C). The 5 unallocated wave rows (git1/git2/git4/git5/git7) carry no stamps in this brief, so no n=10 latency band is claimed | B + G |
| E7 | First-try (git-visible) | measured 2026-12-12 | `git log --all -- studies/git10-wave33-landing-1212.md` = only `f82917c`; subject grep for the row id = only `f82917c`; no FIX/rebase commit for this row in the clone. Board FIX notes, if any, are not in this repo (scoped absence) | G |
| E8 | Filed / claimed / SEEN / READY stamps; brief-404/mirror | not supplied | No board-history file in the clone (`.superleader/` gitignored, absent). No claim/SEEN/READY at-time is recoverable for this row. READY→LANDED latency is therefore **not computed**; 143 s (E5) is commit→landed, a different stage pair, and must not be relabelled. This brief carries no BURST-404/mirror label for git10 (it names that lag only for the fill16b cohort), and this row's own brief was readable this run (B) — board-side lag, if any, stays the named gap | G (absence, scoped) + B |
| E9 | Second flipped row (candidate) | commit 2026-12-12T05:11:48Z; `done_at` not in clone | Brief names no second-row id for git10 (`second row flipped by probe (read done_at)`), unlike git9/git11 whose second rows it names. Strongest git-visible candidate: `eb4fa29ccaf12efdc0093026aeb9048763ed2914` `SL-PLAN round 31 (areas E F)` (burst agent git10, row `t_2612120453115a21a4`), 2 files / 50 insertions (`docs/next_rows/E-c6-finish-line-endpoint.md`, `F-c13-one-goal-one-source.md`), ancestor of `f82917c`. It matches git11's named second row class-for-class (`33b6915` SL-PLAN round 31 G H, row `t_261212045311d37934`): both sit in the 9 unenumerated commits of the wave34 segment, whose hub seconds wave34 studies record as not provided (`studies/git44-wave34-landing-1212.md:159` `eb4fa29c` hub n/p; `studies/git49-wave34-lastflip-1212.md:86` E7). The `done_at` must be read from the hub row; from this clone it is **unrecoverable, and no value is asserted**. Candidate status is inference from the parallel pattern, labelled as such | G (commit) + B (brief silence) + scoped absence (`done_at`) |
| E10 | Why "flipped by probe" ≠ "flipped 05:58–06:01" | git9 second row stamp 2026-12-12T04:41:45Z | git9's named second row `t_2612120316197bf26f` (fill15) already carries stamp 04:41:45Z in the predecessor study (`studies/git10-wave33-landing-1212.md:71`, last allocated of the 04:41Z wave) — over an hour before the 06:01:51Z probe. Probe visibility therefore does not date a flip to the 05:58Z–06:01:51Z window the intent quotes; the git10 candidate's flip could sit in the wave34 window (05:13:55Z–05:14:52Z inference labelled hypothesis at `studies/git46-wave34-landing-1212.md:84`) or any later hub moment. Only the hub row's `done_at` decides, and it is not in this clone | G + B |
| E11 | Distinct earlier landings, same seat | `86c8e7c` commit 2026-12-12T04:39:22Z landed 04:41:27Z; `eb4fa29` commit 05:11:48Z (E9) | Six earlier git10 commits precede `f82917c` in this cycle: `ee4642a` (r27 E/F slice, commit 2026-12-12T00:15:18Z), `ea076db` (own-planr27 study, 01:40:09Z), `ab4dcaf` (planr27-landing study, 02:24:33Z), `e9b40fc` (wave27 study, 03:10:26Z), `86c8e7c` (wave28 study, 04:39:22Z), `eb4fa29` (PLAN r31 E F, 05:11:48Z). Seven rows, seven shas — `f82917c` is the seventh distinct row. Conflating any two would misdate all seven | G + B |
| E12 | Frozen cohort context | probe 2026-12-12T06:01:51Z | Brief: OPEN=0 for git8/git9/git10/git11/git25 after the flips, pool OPEN=47; ~35 READY rows await verdicts at cycle147 census; this fill5b wave restores open >=50 and every-seat >=1. The fill16b BURST-404 rows, git15 todo re-offer and orchestrator-resume item are cohort context only, not this row's chain (B). Wave composition by commit subject (G): 5 allocated studies (git25/git11/git10/git8/git9) + git1 SL-A, git4 SL-F, git5 SL-G, git2 SL-C, git7 wave33 study = 10 commits, `1894a2f^..2a2d699` (E4) | B + G |

## Findings

1. **The squash is what the allocation implies — proved, and this time the
   allocation quoted the sha.** `f82917c` is the only commit in the clone
   whose subject carries this row id (E7), touches exactly the one
   allocated file with 195 insertions (E1), matches the tree byte-for-byte
   (E3), and sits in linear first-parent ancestry. The predecessor wave33
   allocation quoted only a done time and its sha had to be recovered by
   subject grep (`git10-wave33-landing-1212.md:85`); this brief quotes
   `LANDED f82917c6575a 05:56:46Z` and the quoted sha is the git-read one
   (E2). That fleet lesson landed for the primary row.
2. **In the wave, latency is a lander cadence, now tighter still.** All 5
   allocated rows land 142–144 s after their commit times, mean 143.2 s,
   median 143 s (E6) — against wave33's 124–130 s, mean 126.3 s, median
   126 s (n=11, `git10-wave33-landing-1212.md:87-91`). The median rose
   17 s wave-over-wave while the spread stayed at 2 s and landed order
   still reproduces commit order exactly. Commit→landed here is a queue
   cadence with at most a few seconds of per-row jitter, not a measure of
   each row's work. This row's 143 s equals the allocated median. The band
   must be retuned per wave; it does not carry across waves.
3. **First-try, on the only evidence available.** One commit ever touched
   the file (E7). No second commit, no FIX-shaped subject exists in the
   clone. "First-try" is scoped to git-visible history; a board-only FIX
   that left no commit would be invisible here and is not claimed absent.
4. **The second row is auditable as a candidate, not as a fact — and the
   brief's own git9 parallel proves why its `done_at` must not be assumed.**
   The allocation names git9's and git11's second rows with ids, but for
   git10 (and git8) it says only "second row flipped by probe (read
   done_at)" (E9). The git-visible candidate `eb4fa29` matches git11's
   named second row exactly in class (SL-PLAN round 31, unenumerated-9 of
   wave34, hub n/p in wave34 studies), yet git9's named second row shows a
   probe-visible row can carry a stamp over an hour old (E10). So even the
   candidate's flip time — wave34 window, 05:58–06:01 window, or other —
   cannot be dated from this clone. Presenting `eb4fa29` as certain, or
   inventing its `done_at`, would repeat the exact fault the allocation
   warns against ("must be read from the rows, not assumed").
5. **A seat's successive landings must not borrow each other's stamps.**
   `86c8e7c` landed 04:41:27Z, `eb4fa29` committed 05:11:48Z, `f82917c`
   landed 05:56:46Z (E2/E11) — same seat, same date, different rows/shas;
   likewise all ten wave-commits sit inside 19 s of commit time (E4/E6).
   Any per-seat summary keyed only on seat+date would merge seven distinct
   git10 chains (E11), and any "second row flipped at probe" summary would
   misdate git9's by over an hour (E10).

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked
method; threshold 60 days for tool, 2 years for method
(`tools/study_freshness_check.py` docstring and `TOOL_LIMIT_DAYS`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git10) | 2026-12-12 | `f82917c6575a34eb161548f9d9b7e5b20287e25f`, `git show --stat f82917c` | tool (60d) | E1/E3/E5: subject, 1 file / 195 insertions, commit time, parent chain |
| 2 | fill5b brief allocation + cohort counts (this row's brief) | 2026-12-12 | row `t_261212060205303a83` brief: `t_261212044809e61637` LANDED `f82917c6575a` 05:56:46Z, flips 05:56:39Z–05:57:00Z (10 rows), probe 06:01:51Z OPEN=0, pool OPEN=47, ~35 READY at cycle147 | tool (60d) | E2/E4/E6/E12: every B-labelled stamp; second-row silence (E9) |
| 3 | Predecessor study, same seat (the audited file) | 2026-12-12 | `studies/git10-wave33-landing-1212.md:66-75,79-98,137-157` at `f82917c` | tool (60d) | E7/E11 gap precedent, wave33 band, git9 second-row stamp 04:41:45Z (E10), rank-2 lesson this brief applied (Finding 1) |
| 4 | Second-row candidate commit (this seat, git10) | 2026-12-12 | `eb4fa29ccaf12efdc0093026aeb9048763ed2914`, `git show --stat eb4fa29`: SL-PLAN round 31 E F, row `t_2612120453115a21a4`, commit 05:11:48Z, 2 files / 50 insertions | tool (60d) | E9/E11: candidate identity, class parallel to git11's `33b6915` |
| 5 | Wave34 hub-absence records for the candidate | 2026-12-12 | `studies/git44-wave34-landing-1212.md:159` (git10 plan hub n/p), `studies/git49-wave34-lastflip-1212.md:86` (E7: 9 unenumerated, no hub second), `studies/git46-wave34-landing-1212.md:84` (labelled-hypothesis window) | tool (60d) | E9/E10: `done_at` not provided in clone; scoped absence |
| 6 | Wave boundary commits (wave36) | 2026-12-12 | `1894a2f85a0e` (git25, commit 05:54:17Z, first), `2a2d6991d561` (git9, commit 05:54:36Z, last allocated); `git log --first-parent 1894a2f^..2a2d699` = exactly 10 commits, incl. `cc3b447`, `39e65b1`, `f82917c`, `b95822d`, `78d7254`, `0a545ec`, `cd7eb12`, `247dec4`; range parent `7b37e40f2c6d` | tool (60d) | E4/E6: wave size, order, spans |
| 7 | HEAD at measure time | 2026-12-12 | `406e28280acdd68a4f510f0145e637b0b03983a1` (commit 06:53:20Z) | tool (60d) | E3/E4: ancestry, first-parent position |
| 8 | Study freshness checker | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` (docstring, `TOOL_LIMIT_DAYS = 60`) | tool (60d) | dated-source age classes this file passes |

Foundational (not counted): a clean diff proves content identity between
commit and tree, not the lander's intent — intent stays with the B-labelled
lander note (E2). Probe visibility proves a row was done by probe time,
not when it flipped — the git9 stamp (E10) is the dated instance. A
definition of the evidence, not a dated claim.

## Ranked fleet lessons (first = do first)

Criteria (1–5, 5 best, weighted): recoverability of the stage chain 0.35 ·
no added landing latency 0.20 · false-block safety 0.20 · cost 0.10 ·
coverage of the measured gaps (E8, E9, Finding 4) 0.15.

| Rank | Lesson | Rec. | Lat. | Safe | Cost | Cov. | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Quote the second row's id + `done_at` + LANDED sha in the allocation, as this brief already does for the primary row** — for git10/git8 it quoted neither id nor stamp, forcing candidate inference from a parallel seat (E9) and leaving the exact datum the audit asks for unreadable from the clone; quoting it costs one line and closes the chain without board access | 5 | 5 | 5 | 5 | 4 | **4.85** |
| 2 | B. Stamp READY (and filed/claimed/SEEN) on the row in UTC at each transition — still unimplemented on this seat's seventh landing (E8); only this closes READY→LANDED measurability, which commit→landed (143 s, E5) must not proxy | 5 | 4 | 5 | 3 | 5 | **4.60** |
| 3 | C. Keep the row-id + seat + subject commit format (true for `f82917c` and all 10 wave commits, E1/E6) and monitor the wave band: alert when a burst row's commit→landed falls outside the measured allocated 142–144 s (mean 143.2 s, median 143 s, n=5) or landed order breaks commit order — both held exactly this wave (E6); retune the band per wave, since the median moved 126 s (wave33) → 143 s (wave36) | 3 | 5 | 4 | 4 | 3 | **3.70** |
| 4 | D. Retro by candidate inference and assumed `done_at` after the fact — the only evidence class that failed on this row (E9/E10): it misdates git9's second row by over an hour if the probe window is assumed | 1 | 2 | 2 | 5 | 1 | **1.80** |

Winner: A — the one-sentence extension of a practice this brief already
proved works for the primary row (Finding 1: sha quoted, sha verified).
First executable step: the brief writer fills the second-row parenthetical
from the hub row it already reads (`id`, `done_at`, LANDED sha) at filing
time, the same source as the primary stamp. Measurable check: for the next
fill wave, every allocated seat's second row is named with id + `done_at`
+ sha in the brief (n/n seats), and no audit needs candidate inference for
a row identity (H08: baseline first, then compare).

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates
  order, ancestry and commit times, not the landed minutes. If the board
  record differs, B cells move and C latencies with them — G cells do not.
- The second row is a labelled candidate (E9), not an identification: if
  the hub row the leader meant is a different git10 row, E9's candidate
  reasoning still stands as the audit trail of what the clone can and
  cannot show, but the candidate row itself would need its own `done_at`
  read. Either way the clone absence (no hub seconds for `eb4fa29` in
  wave34 records, source 5) is measured, not conjectured.
- E6 latencies pair 5 brief landed stamps with git commit times; the 5
  unallocated wave rows carry no brief stamps, so the n=10 band is not
  claimed. A transcription slip in a B stamp would show as an out-of-band
  value — the band is tight (142–144 s), which corroborates the pairing
  but does not prove each stamp.
- E7's first-try is scoped to git-visible commits in this clone; board-only
  notes (SEEN/BURST/mirror/FIX) for either row are not in the repo and are
  named as a gap (E8), not reconstructed. Whether the primary row ever hit
  brief-404/mirror lag cannot be read from the clone.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in
  this clone (measured 2026-12-12); the runnable dating check used here is
  `tools/study_freshness_check.py` (source 8).

## FILES

studies/git10-wave36-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave36-landing-1212.md` (must be >=5; exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/git10-wave36-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show f82917c6575a` + diff `f82917c:studies/git10-wave33-landing-1212.md` vs tree (clean)
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_261212060205303a83 — branch/sha and CHECK output in the commit
message and the closing RESULT line of this row (`git log -1` on the branch).
