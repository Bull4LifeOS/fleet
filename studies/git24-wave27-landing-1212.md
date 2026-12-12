# Wave27, landed second time round: git24's 2026-12-12 02:28 landing audited — 2026-12-12

Study date: 2026-12-12
Seat: git24 · Landed row: `t_261212015027f9dc88` (SL-GOAL fill21, cycle121) · This row:
`t_2612120235010e0c94` (SL-GOAL fill20, cycle125) · Slug: `git24-wave27-landing-1212`
Question: audit this seat's landed row `t_261212015027f9dc88` (hub done 2026-12-12 02:28:10Z
per the fill20 brief): full note chain, READY→LANDED latency, first-try or not, squash
equivalence verified not assumed, then a ranked fleet lesson.

- Stand-down check (Done-when 0), 2026-12-12: `studies/git24-wave27-landing-1212.md`
  is absent in this worktree and no `*wave27*` file exists in `studies/` (G, `ls`), so
  no other row landed this file first. This seat does not stand down.
- Freezes: cohort hub window 2026-12-12 02:27:41Z–02:28:38Z (brief, fill20: 25 rows
  landed, leader probe 2026-12-12 02:34:33Z OPEN=0 for this seat); clone HEAD
  `a6c08562fa2b` committer 2026-12-12 02:53:28Z (G, `git show -s`).
  Every count below is true only at its stated freeze.
- Provenance key: **B** = fill20-brief-supplied hub clock (no live board read claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib `datetime` arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never filled from a sibling.
- Cohort context (B, brief): at the fill20 freeze, 5 READY rows still awaited verdicts
  (git1/git3/git4/git5/git6, READYs 02:11–02:14Z) and 23 fill24 rows were still todo
  unclaimed; HELP-blocked rows (git13/21/28/29/41/5/6) are separate rows from the landed
  ones below and are context only — git24's landed row is none of them.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct landed row `t_261212015027f9dc88`'s note chain (SEEN/BURST/mirror →
  READY at/by → LANDED sha/at), measure READY→LANDED, decide first-try, verify squash
  equivalence of the LANDED sha myself, end in ranked rules (first = do first).
- BEST: keep the three clocks apart — row-id filing (G decode), lander-rewritten commit
  (G, `6a799f78f902` 2026-12-12 02:24:37Z), hub LANDED flip (B, 2026-12-12 02:28:10Z) —
  and refuse any leg whose clock is n/p in this clone instead of borrowing a sibling's.
- DATA: filed 2026-12-12 01:50:27Z (row-id decode, G); lander commit `6a799f78f902`
  2026-12-12 02:24:37Z, 1 file +179 (G); hub LANDED 2026-12-12 02:28:10Z (B);
  SEEN/BURST/mirror and READY instants for this row: n/p in clone (see E2/E4).
  `tools/test_study_door.py` is absent in this checkout this run (G, `ls`), so this note
  ships inside the deliverable per in-tree precedent (`git24-fill12first-landing-1212.md:24-36`).
- PLAN: (1) evidence table over the note chain with at-times; (2) stage/latency table,
  recomputed; (3) cohort placement (20 allocated of the 25-wave, n stated); (4)
  squash-equivalence check at content level, patch-id level stated honestly; (5) ranked
  rules; (6) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number B/G/D with
  n stated; READY→LANDED either measured or carried as n/p with its measurable substitute
  (commit→hub); `git status` shows only this one studies file; READY note carries
  branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git24-fill12first-landing-1212.md` (this seat, fill21 — the very file the
  audited row landed, commit `6a799f78f902`, 2026-12-12): owns the *previous* landing of
  this seat's fill12 study, including the rewritten-commit regime reading. This study adds
  only the 2026-12-12 02:28 wave27 re-landing audit of that same seat.
- `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) — wave-position evidence
  shape (STUDY note `:7`, evidence table `:74`, ranked conclusion `:159`); cited for
  method, not repeated.
- `studies/git6-wave-landing-1212.md` (git6, 2026-12-12) — same wave-study shape with
  measured CHECK output (`:187-192`); cited for the two-clock wave reading.
- `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — wave-drain mechanism
  precedent; cited for the drain reading, not repeated.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git24 landed row `t_261212015027f9dc88` | 2026-12-12 01:50:27Z | Filed (row-id decode `t_261212015027…`; decode method validated by the 2026-12-11/12 predecessors, see Sources S3). | G |
| E2 | SEEN / BURST / mirror notes for this row | n/p | No SEEN clock and no BURST/mirror instant for `t_261212015027f9dc88` exists in this clone: the row id occurs only inside its own landed file (`git24-fill12first-landing-1212.md:4,177`, G, `grep -r`), and the hub done time 02:28:10 occurs nowhere in-tree (G). The hub note chain is not exported to the fleet repo — refused, not invented. | G (absence) |
| E3 | Agent's original commit (branch `burst/t_261212015027f9dc88`) | n/p | The landed file's READY line names the branch and puts the tip sha "on the row note" (`git24-fill12first-landing-1212.md:177`); that note is not in the clone and no local ref for that branch exists (G, `git branch -a`). Original agent commit time and patch-id are therefore unmeasurable here. | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing: the landed file carries a READY section (`git24-fill12first-landing-1212.md:175-179`, branch + "tip sha on the row note"), but publishes no READY timestamp and no author. READY→LANDED latency cannot be computed from clone evidence — carried as n/p, with the measurable commit→hub leg in the stage table instead. | G |
| E5 | Lander commit `6a799f78f902b89816f59fdc5ef8d17f5ce760ff` | 2026-12-12 02:24:37Z | Subject `SL-GOAL study git24-fill12first-landing-1212 [fill21] (burst agent git24, row t_261212015027f9dc88)`; author+committer `B4L Fleet`, equal timestamps; parent `cc0443df6399`; 1 file, +179/−0, `studies/git24-fill12first-landing-1212.md` (G, `git show`). This is a lander-rewritten commit, not a preserved agent commit. | G |
| E6 | Hub LANDED note | 2026-12-12 02:28:10Z | "done 02:28:10Z" per the fill20 brief's allocation line for git24 (B); the sha in the brief is lander note text, verified in-clone at E5/E7 (G). 213s after the E5 committer time (D). | B |
| E7 | Squash equivalence (content level) | checked 2026-12-12 | `git diff 6a799f78f902 HEAD -- studies/git24-fill12first-landing-1212.md` is empty (0 lines, G) and `git log --all -- <file>` lists exactly one commit, `6a799f78f902` (G): the landed patch is byte-identical to what is on main at HEAD `a6c08562fa2b`. Patch-id equivalence against the agent's original is *not* provable from this clone (E3) — equivalence is verified at content level only, and said so. | G |
| E8 | First-try? | cohort window 2026-12-12 02:27:41Z–02:28:38Z | First-try landing *on brief+clone evidence*: the brief accounts this row once among the 25-wave flips and names no FIX for git24 (its READY-await and HELP-blocked lists are other rows, see freezes); the row appears once in `git log --all --grep=t_261212015027f9dc88` (G, `6a799f78f902`). Any hub FIX note for this row would live outside the clone (E2) — the claim is scoped to B+G evidence, not asserted over hub notes. | B/G |
| E9 | Cohort frame | 2026-12-12 02:27:41Z–02:28:38Z | 25 hub LANDED flips in 57s (D on B inputs); the matching clone committer window holds 25 commits in 68s, 2026-12-12 02:24:12Z–02:25:20Z (G, `git log`) — of which the 20 fill20-allocated study rows are a named subset (n=20; the window also carries a git1 study and 4 round-28 PLAN commits whose hub flip times the brief does not give, so no 10-of-25 claim is made). For the 20 allocated rows, hub-minus-committer lag spans 198–217s per row, git24 = 213s (D); commit order equals hub order seat for seat, 20/20 (D). | B/G/D |

## Stage table — git24's landed row, computed this run (D)

| Stage | From → to | Duration |
|---|---|---|
| Filed → lander commit | 2026-12-12 01:50:27Z (G) → 02:24:37Z (G) | 2050s |
| Lander commit → hub LANDED | 2026-12-12 02:24:37Z (G) → 02:28:10Z (B) | 213s |
| Filed → hub LANDED (total) | 2026-12-12 01:50:27Z → 02:28:10Z | 2263s |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY → LANDED | READY instant n/p (E4) | n/p — commit→hub 213s is the measurable substitute, and it is *not* READY→LANDED: READY must precede the lander commit (E5), so READY→hub LANDED ≥ 213s; no upper bound exists in clone evidence |

## Cohort placement (D on B+G inputs; n=20 allocated subset stated)

- Overall: git24 is 10th of the 20 brief-allocated hub flips (offset +29s from first
  flip git13 at 2026-12-12 02:27:41Z, D), and likewise 10th of the 20 lander commits
  (offset +25s from `dc13aad` at 02:24:12Z, G). Hub order equals lander-commit order
  seat for seat, 20/20 (D) — but under a rewritten-commit landing (E5) that equality is
  the lander's own processing order, not evidence about agent commit order.
- Two clocks, one gap: the committer clock has a 19s hole between git23 (02:24:52Z) and
  git8 (02:25:11Z) with no commits, while the hub clock's largest gap in the same span
  is 6s (git39→git40 and git8→git30, D on B). The hub-minus-committer lag therefore
  compresses across the hole: git23 = 216s, git8 = 199s (D). A committer pause is not
  a hub pause, and vice versa — each clock must be read on its own.
- Honest negatives: SEEN stage, READY instant, agent commit time and patch-id are n/p
  (E2–E4, E7); no per-leg blame or credit survives on legs that do not exist for this row.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill20 brief (git24 allocation, 25-wave accounting, probe freeze) | 2026-12-12 | E6 hub LANDED, E8 FIX census, E9 frame, git24 done line |
| S2 | Lander commit `6a799f78f902` (`git show`, this clone) | 2026-12-12 | E5 rewritten-commit facts, E7 content check setup |
| S3 | `studies/git24-fill12first-landing-1212.md:4,175-179` (the landed file itself) | 2026-12-12 | E2/E3/E4 row presence, READY existence, branch name, decode precedent |
| S4 | Clone HEAD `a6c08562fa2b` + 25-commit committer window (`git log --since/--until`) | 2026-12-12 | E7 HEAD identity, E9 committer span/order, cohort placement |
| S5 | `studies/git37-wave25-landing-1212.md` (git37, commit `2c669cc`) | 2026-12-12 | Wave-study evidence shape; two-clock wave reading |
| S6 | `studies/git6-wave-landing-1212.md` (git6, commit `80b5d25`) | 2026-12-12 | Wave-study shape; measured CHECK-output precedent |
| S7 | `studies/lander-wave-batching-1210.md` (git2, commit `0cbf4e2`) | 2026-12-11 | Wave-drain mechanism precedent for ranked rule 2 |
| S8 | `studies/burst-claim-waves-1210.md` (git11, commit `866b297`) | 2026-12-11 | Wave-evidence shape; brief-labelled discipline |

Dated sources inside thresholds: S1–S8 = 8 (tool sources 2026-12-12/2026-12-11,
inside 60 days of the 2026-12-12 study date per `tools/study_freshness_check.py`; the
same-zone subtractions above are proven math, any age, and are not counted).

## Ranked rules (first = do first)

1. **Publish the READY timestamp on the row — it is still the one clock this landing
   lacks.** E4 is n/p for the second straight git24 landing, so READY→LANDED, the latency
   a leader actually manages, remains unmeasurable from clone evidence; only the bound
   (≥213s, stage table) and the 198–217s commit→hub band (E9) are visible. A READY note
   carrying "READY <ISO time> by <seat>" costs nothing and closes the hole for the next
   cohort.
2. **Classify the landed commit before reading any order from it.** Preserved (agent
   author time survives) vs lander-rewritten (fleet identity, equal author/committer
   times, E5): under a rewrite, commit order *is* drain order and says nothing about
   agent commit speed. One `git show -s` per landing settles which regime you are in;
   git24's row is rewritten, so its 10th position is a queue place, full stop.
3. **Read the committer clock and the hub clock separately; never infer a pause in one
   from the other.** Wave27's committer clock stops for 19s between git23 and git8 while
   the hub clock never gaps more than 6s, compressing the lag from 216s to 199s (cohort
   placement). A straight line drawn between the two clocks would invent a stall that
   neither clock shows.
4. **Verify squash equivalence at a named level, never as a blanket claim.** Content level
   (E7: diff vs main empty, sole commit touching the file) is provable in-clone;
   patch-id level is not when the agent branch is unreachable (E3). State which level
   was checked; "verified squash" without a level is an assumption wearing a check's clothes.
5. **Scope every first-try and wave-position claim to its named subset.** E8 holds on
   brief cohort accounting + clone log, and the 10th place is 10th of the 20 allocated
   rows in the brief — not 10th of the 25-flip wave, whose other five hub times the
   brief does not publish (E9). Write the n beside every rank, or the rank is theatre.

## First executable step

On the next burst this seat observes: for each landing, record one line — filing decode,
READY instant (ask the row note; rule 1), lander commit class (rule 2), hub LANDED —
then compute the commit→hub lag and check it against E9's 198–217s band, watching for
compression across any committer gap (rule 3). Check: the readout reproduces this file's
stage table (2050s + 213s = 2263s) from hub notes + clone alone, with READY→LANDED
filled rather than n/p.

## Risks

- Hub clocks (E6, E9 frame) are brief-supplied; only filing/committer clocks were
  re-measured in this clone. If a hub export contradicts a brief instant, E6/E8/E9
  must be re-issued, not patched silently.
- The agent's original commit and SEEN/READY instants are outside the clone (E2–E4);
  any future hub export that publishes them supersedes the n/p cells, not the G cells.
- Single cohort, n=20 allocated flips but n=1 audited row in depth: rules 1–3 are
  mechanism readings of this drain, to be re-checked on the next rewritten-commit burst.

## FILES

studies/git24-wave27-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave27-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave27-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_2612120235010e0c94`; tip sha on the row note (supervisor pushes).
One new file: `studies/git24-wave27-landing-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.
