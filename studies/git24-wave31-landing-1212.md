# Wave31: git24's 2026-12-12 04:13 landing audited — 2026-12-12

Study date: 2026-12-12
Seat: git24 · Landed row: `t_261212034048465dde` (SL-GOAL fill24b, cycle133) · This row:
`t_261212041845df29ee` (SL-GOAL fill16, cycle137) · Slug: `git24-wave31-landing-1212`
Question: audit this seat's landed row `t_261212034048465dde` (hub done 2026-12-12 04:13:05Z
per the fill16 brief): full note chain, READY→LANDED latency, first-try or not, squash
equivalence verified not assumed, then a ranked fleet lesson.

- Stand-down check (Done-when 0), 2026-12-12: `studies/git24-wave31-landing-1212.md`
  is absent in this worktree, no `*wave31*` file exists in `studies/`, and
  `git log --all -- studies/git24-wave31-landing-1212.md` is empty (G, this run),
  so no other row landed this file first. This seat does not stand down.
- Freezes: full wave hub window 2026-12-12 04:12:13Z–04:13:10Z, 25 rows (fill16 brief,
  B); the 16 allocated hub flips run 04:12:21Z–04:13:10Z (B, see E9); leader probe
  2026-12-12 04:18:25Z OPEN=0 for this seat (B); audit freeze 2026-12-12T04:56:25Z
  (`date -u`, G); clone HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` committer
  2026-12-12 04:53:05Z (G, `git show -s`, converted from -05:00).
  Every count below is true only at its stated freeze.
- Provenance key: **B** = fill16-brief-supplied hub clock (no live board read claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib `datetime` arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never filled from a sibling.
- Cohort context (B, brief): at the fill16 freeze, 36 READY rows still awaited verdicts
  and 7 HELP-blocked rows were still blocked (git21/git41 among the seats below) —
  blocked rows are separate rows from the landed ones audited here, and git24's landed
  row is none of them. The git15 WORKFLOW-PATCH proof landed 2026-12-12 04:01:19Z and
  its FIX row `t_261212021054a428f4` is DONE (fleet main `3adb381`, B) — evidence only,
  cited for the wave frame, not audited here. This row's own fill16 brief was readable,
  so no BRIEF-MIRROR wait applied to this study; whether the audited row waited on a
  mirror is a different question, carried as n/p at E2.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct landed row `t_261212034048465dde`'s note chain (SEEN/BURST/mirror →
  READY at/by → LANDED sha/at), measure READY→LANDED, decide first-try, verify squash
  equivalence of the LANDED sha myself, end in ranked rules (first = do first).
- BEST: keep the three clocks apart — row-id filing (G decode), lander-rewritten commit
  (G, `0d00abf41c50` 2026-12-12 04:10:06Z), hub LANDED flip (B, 2026-12-12 04:13:05Z) —
  and refuse any leg whose clock is n/p in this clone instead of borrowing a sibling's.
- DATA: filed 2026-12-12 03:40:48Z (row-id decode, G); lander commit `0d00abf41c50`
  2026-12-12 04:10:06Z, 1 file +184 (G); hub LANDED 2026-12-12 04:13:05Z (B);
  SEEN/BURST/mirror and READY instants for this row: n/p in clone (see E2/E4).
  `tools/test_study_door.py` is absent in this checkout this run (G, `ls`), so this note
  ships inside the deliverable per in-tree precedent (`studies/git24-wave29-landing-1212.md:39-40`).
- PLAN: (1) evidence table over the note chain with at-times; (2) stage/latency table,
  recomputed; (3) cohort placement (16 allocated of the 25-wave, n stated); (4)
  squash-equivalence check at content level, patch-id level stated honestly; (5) ranked
  rules; (6) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number B/G/D with
  n stated; READY→LANDED either measured or carried as n/p with its measurable substitute
  (commit→hub); `git status` shows only this one studies file; READY note carries
  branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git24-wave29-landing-1212.md` (this seat, fill24b — the very file the
  audited row landed, commit `0d00abf41c50`, 2026-12-12): owns the *previous* landing of
  this seat's wave29 study, including the rewritten-commit regime reading and the n/p
  READY clock. This study adds only the 2026-12-12 04:13 wave31 re-landing audit of
  that same seat.
- `studies/git24-wave27-landing-1212.md` (this seat, fill20, commit `1a1c07f407ac`,
  2026-12-12) — the wave27 landing before wave29; cited for chain continuity.
- `studies/git37-wave25-landing-1212.md` (git37, commit `278dd3b`, 2026-12-12) —
  wave-position evidence shape; cited for method, not repeated.
- `studies/lander-wave-batching-1210.md` (git2, commit `0cbf4e2`, 2026-12-11 UTC) —
  wave-drain mechanism precedent; cited for the drain reading, not repeated.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git24 landed row `t_261212034048465dde` | 2026-12-12 03:40:48Z | Filed (row-id decode `t_261212034048…`; decode method validated by the 2026-12-11/12 predecessors, see Sources S5/S6). | G |
| E2 | SEEN / BURST / mirror notes for this row | n/p | No SEEN clock and no BURST/mirror instant for `t_261212034048465dde` exists in this clone: the row id occurs only inside its own landed file (`studies/git24-wave29-landing-1212.md:5,182`, G, `grep -r`), and the hub done time 04:13:05 occurs nowhere in-tree (G). Brief-404/mirror lag for this row is therefore neither provable nor refutable from clone evidence — carried as n/p, not asserted absent on the hub. The hub note chain is not exported to the fleet repo. | G (absence) |
| E3 | Agent's original commit (branch `burst/t_261212034048465dde`) | n/p | The landed file's READY line names the branch and puts the tip sha "on the row note" (`studies/git24-wave29-landing-1212.md:182`); that note is not in the clone and no local or remote-tracking ref for that branch exists in `git branch -a` (G, this run). Original agent commit time and patch-id are therefore unmeasurable here. | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing: the landed file carries a READY section (`studies/git24-wave29-landing-1212.md:180-184`, branch + "tip sha on the row note"), but publishes no READY timestamp and no author. READY→LANDED latency cannot be computed from clone evidence — carried as n/p, with the measurable commit→hub leg in the stage table instead. This is the fourth consecutive git24 audit with the READY instant n/p (wave29 ranked rule 1, `studies/git24-wave29-landing-1212.md:125-130`, citing its two predecessors). | G |
| E5 | Lander commit `0d00abf41c50cbf0276e2c11eaf7b7a79804079e` | 2026-12-12 04:10:06Z | Subject `SL-GOAL study git24-wave29-landing-1212 [fill24b] (burst agent git24, row t_261212034048465dde)`; fleet author+committer identity, equal timestamps (2026-12-11T23:10:06-05:00 converted to UTC); parent `e706201a062f`; 1 file, +184/−0, `studies/git24-wave29-landing-1212.md` (G, `git show`). This is a lander-rewritten commit, not a preserved agent commit. | G |
| E6 | Hub LANDED note | 2026-12-12 04:13:05Z | "done 04:13:05Z" per the fill16 brief's allocation line for git24 (B); the sha is verified in-clone at E5/E7 (G). 179s after the E5 committer time (D). | B |
| E7 | Squash equivalence (content level) | checked 2026-12-12 | `git diff 0d00abf41c50 HEAD -- studies/git24-wave29-landing-1212.md` is empty (0 lines, G) and `git log --all -- <file>` lists exactly one commit, `0d00abf41c50` (G): the landed patch is byte-identical to what is on main at HEAD `f4ea304727ec`. Patch-id equivalence against the agent's original is *not* provable from this clone (E3) — equivalence is verified at content level only, and said so. | G |
| E8 | First-try? | cohort window 2026-12-12 04:12:13Z–04:13:10Z | First-try landing *on brief+clone evidence*: the brief accounts this row once among the 25-wave flips and names no FIX for git24 (its READY-await list is a count of 36 other rows and its HELP-blocked list names git21/git41's separate blocked rows, B); the row appears once in `git log --all --grep=t_261212034048465dde` (G, `0d00abf41c50`). Any hub FIX note for this row would live outside the clone (E2) — the claim is scoped to B+G evidence, not asserted over hub notes. | B/G |
| E9 | Cohort frame | allocated hub 2026-12-12 04:12:21Z–04:13:10Z | 16 allocated hub LANDED flips in 49s (D on B inputs), inside the brief's full 25-row hub window 04:12:13Z–04:13:10Z, 57s (B); the matching clone committer window holds 25 commits in 53s, 2026-12-12 04:09:16Z–04:10:09Z (G, `git log`) — of which the 16 fill16-allocated rows are a named subset (n=16; the window's other 9 commits are git4 `5842480`, git11 `2990836`, git3 `6bef4fb`, git12 `6c6a4df`, git10 `9b195f1`, git1 `74beb8a`, git5 `822d678`, git6 `eda106d`, git7 `86552c1`, whose hub flip times the brief allocation does not publish, so no 16-of-25 hub claim is made). For the 16 allocated rows, hub-minus-committer lag spans 176–185s per row, git24 = 179s, the cohort median (D); commit order equals hub order seat for seat, 16/16 (D). | B/G/D |

## Stage table — git24's landed row, computed this run (D)

| Stage | From → to | Duration |
|---|---|---|
| Filed → lander commit | 2026-12-12 03:40:48Z (G) → 04:10:06Z (G) | 1758s |
| Lander commit → hub LANDED | 2026-12-12 04:10:06Z (G) → 04:13:05Z (B) | 179s |
| Filed → hub LANDED (total) | 2026-12-12 03:40:48Z → 04:13:05Z | 1937s |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY → LANDED | READY instant n/p (E4) | n/p — commit→hub 179s is the measurable substitute, and it is *not* READY→LANDED: READY must precede the lander commit (E5), so READY→hub LANDED ≥ 179s; no upper bound exists in clone evidence |

## Cohort placement (D on B+G inputs; n=16 allocated subset stated)

- Overall: git24 is 14th of the 16 brief-allocated hub flips (offset +44s from first
  allocated flip git14 at 2026-12-12 04:12:21Z, D), and likewise 14th of the 16 allocated
  lander commits (offset +41s from `c791499f` at 04:09:25Z, G) — but 23rd of the full
  25-commit committer window, before git36 `b7871b56` at 04:10:08Z and git18
  `ff871c1f` at 04:10:09Z (G). Hub order equals lander-commit order seat for seat, 16/16
  (D) — but under a rewritten-commit landing (E5) that equality is the lander's own
  processing order, not evidence about agent commit order.
- Two clocks, tight lag: for the allocated 16, hub-minus-committer lag spans only
  176–185s (9s spread, D), with git24 at the median 179s. The widest commit gap is
  11s (git17→git16, 04:09:46Z→04:09:57Z, G) and the widest hub gap is 9s
  (git14→git20, 04:12:21Z→04:12:30Z, B); across the 11s committer gap the lag drops
  from 185s to 177s because the hub flips only 3s apart there (D). A committer pause
  is not a hub pause, and vice versa — each clock must be read on its own. Note the
  band moved between waves: wave29's allocated lags spanned 200–233s
  (`studies/git24-wave29-landing-1212.md:75`), this wave's 176–185s — the lag band is
  a per-wave fact, not a standing constant to carry forward.
- Filing clusters confound filed→hub: allocated rows were filed in two bursts —
  nine seats at 2026-12-12 03:16:26Z–03:16:44Z (git16/17/18/19/20/41/42/47/48,
  G decode), git14 alone at 03:23:48Z, and six seats at 03:40:43Z–03:41:07Z
  (git21/24/33/34/36/37, G decode). Filed→hub LANDED therefore runs 3353–3401s for
  the early nine, 2913s for git14, and 1891–1937s for the late six including git24
  at 1937s (D) — a ~24-minute filing offset, not a measure of agent work speed.
- Honest negatives: SEEN stage, READY instant, agent commit time and patch-id are n/p
  (E2–E4, E7); the 9 unallocated seats' hub flip times are n/p in the brief allocation
  (E9), so git24's position in the full 25-row hub order is n/p even though its
  committer position (23rd of 25, G) is measured; no per-leg blame or credit survives
  on legs that do not exist for this row.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill16 brief (git24 allocation, 25-wave accounting, probe freeze 04:18:25Z, 36 READY / 7 HELP-blocked context) | 2026-12-12 | E6 hub LANDED, E8 FIX census, E9 frame, git24 done line |
| S2 | Lander commit `0d00abf41c50` (`git show`, this clone) | 2026-12-12 | E5 rewritten-commit facts, E7 content-check setup |
| S3 | `studies/git24-wave29-landing-1212.md:5,180-184` (the landed file itself) | 2026-12-12 | E2/E3/E4 row presence, READY existence, branch name, decode precedent |
| S4 | Clone HEAD `f4ea304727ec` + 25-commit committer window (`git log --since/--until`) | 2026-12-12 | E7 HEAD identity, E9 committer span/order, cohort placement |
| S5 | `studies/git24-wave27-landing-1212.md` (git24, commit `1a1c07f407ac`) | 2026-12-12 | Prior git24 audit in the chain; E4 fourth-audit count via wave29 rule 1 |
| S6 | `studies/git37-wave25-landing-1212.md` (git37, commit `278dd3b`) | 2026-12-12 | Wave-study evidence shape; two-clock wave reading |
| S7 | `studies/lander-wave-batching-1210.md` (git2, commit `0cbf4e2`) | 2026-12-11 | Wave-drain mechanism precedent for ranked rule 2 |
| S8 | `studies/git24-wave29-landing-1212.md:75,125-130` (wave29 cohort band + READY rule) | 2026-12-12 | Wave29 lag band 200–233s comparison; READY n/p precedent |

Dated sources inside thresholds: S1–S8 = 8 (tool sources 2026-12-12/2026-12-11,
inside 60 days of the 2026-12-12 study date per `tools/study_freshness_check.py`; the
same-zone subtractions above are proven math, any age, and are not counted).

## Ranked rules (first = do first)

1. **Publish the READY timestamp on the row — it is still the one clock this landing
   lacks.** E4 is n/p for the fourth consecutive git24 audit in this chain (wave29
   rule 1 already counted three, `studies/git24-wave29-landing-1212.md:125-130`), so
   READY→LANDED, the latency a leader actually manages, remains unmeasurable from
   clone evidence; only the bound (≥179s, stage table) and the 176–185s commit→hub
   band (E9) are visible. A READY note carrying "READY <ISO time> by <seat>" costs
   nothing and closes the hole for the next cohort.
2. **Classify the landed commit before reading any order from it.** Preserved (agent
   author time survives) vs lander-rewritten (fleet identity, equal author/committer
   times, E5): under a rewrite, commit order *is* drain order and says nothing about
   agent commit speed. One `git show -s` per landing settles which regime you are in;
   git24's row is rewritten, so its 14th-of-16 position is a queue place, full stop.
3. **Recompute the lag band per wave; never carry the previous wave's band forward.**
   Wave29 lagged 200–233s hub-minus-committer (`studies/git24-wave29-landing-1212.md:75`),
   wave31 only 176–185s with git24 at the 179s median (E9). Checking a new wave
   against the old band would report a phantom 15–57s "improvement" that is really
   just a new drain. Measure the cohort in front of you, then place the row in it.
4. **Read the committer clock and the hub clock separately; never infer a pause in one
   from the other.** Wave31's widest committer gap (11s, git17→git16) coincides with
   a 3s hub gap, dropping that lag step by 8s (185s→177s, D). A straight line drawn
   between the two clocks would invent a stall that neither clock shows.
5. **Discount filed→hub spans that mix filing bursts.** The allocated seats were
   filed in two bursts ~24 minutes apart (03:16:26Z–03:16:44Z and 03:40:43Z–03:41:07Z
   plus git14 at 03:23:48Z, G decode), so filed→LANDED splits into 3353–3401s /
   2913s / 1891–1937s clusters (D) that measure filing time, not work. Rank rows by
   filed→LANDED only inside one filing burst, or not at all.
6. **Verify squash equivalence at a named level, never as a blanket claim.** Content
   level (E7: diff vs main empty, sole commit touching the file) is provable in-clone;
   patch-id level is not when the agent branch is unreachable (E3). State which level
   was checked; "verified squash" without a level is an assumption wearing a check's
   clothes. Scope every rank the same way: 14th of 16 allocated, 23rd of 25 committer
   commits, n/p in the full hub order (E9) — write the n beside every rank.

## First executable step

On the next burst this seat observes: for each landing, record one line — filing decode
(and its burst, rule 5), READY instant (ask the row note; rule 1), lander commit class
(rule 2), hub LANDED — then compute that wave's own commit→hub lag band (rule 3) and
check it against this wave's 176–185s only as a prior, watching for compression across
any committer gap (rule 4). Check: the readout reproduces this file's stage table
(1758s + 179s = 1937s) from hub notes + clone alone, with READY→LANDED filled rather
than n/p.

## Risks

- Hub clocks (E6, E9 frame) are brief-supplied; only filing/committer clocks were
  re-measured in this clone. If a hub export contradicts a brief instant, E6/E8/E9
  must be re-issued, not patched silently.
- The agent's original commit and SEEN/READY instants are outside the clone (E2–E4);
  any future hub export that publishes them supersedes the n/p cells, not the G cells.
- Single cohort, n=16 allocated flips but n=1 audited row in depth: rules 1–4 are
  mechanism readings of this drain, to be re-checked on the next rewritten-commit burst.

## FILES

studies/git24-wave31-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave31-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave31-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212041845df29ee`; tip sha on the row note (supervisor pushes).
One new file: `studies/git24-wave31-landing-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.
