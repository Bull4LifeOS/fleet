# Wave29, landed third time round: git24's 2026-12-12 03:29 landing audited — 2026-12-12

Study date: 2026-12-12
Seat: git24 · Landed row: `t_2612120235010e0c94` (SL-GOAL fill20, cycle125) · This row:
`t_261212034048465dde` (SL-GOAL fill24b, cycle133) · Slug: `git24-wave29-landing-1212`
Question: audit this seat's landed row `t_2612120235010e0c94` (hub done 2026-12-12 03:29:51Z
per the fill24b brief): full note chain, READY→LANDED latency, first-try or not, squash
equivalence verified not assumed, then a ranked fleet lesson.

- Stand-down check (Done-when 0), 2026-12-12: `studies/git24-wave29-landing-1212.md`
  is absent in this worktree and no `*wave29*` file exists in `studies/` (G, `ls`),
  so no other row landed this file first. This seat does not stand down.
- Freezes: cohort hub window 2026-12-12 03:28:45Z–03:29:55Z (brief, fill24b: 25 rows
  landed, leader probe 2026-12-12 03:40:27Z OPEN=0 for this seat; the 24 allocated
  hub flips run 03:28:45Z–03:29:51Z, see E9); clone HEAD `a6574fd0790296ab6ce0027754260338c5213d8e`
  committer 2026-12-12 03:53:11Z (G, `git show -s`).
  Every count below is true only at its stated freeze.
- Provenance key: **B** = fill24b-brief-supplied hub clock (no live board read claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib `datetime` arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never filled from a sibling.
- Cohort context (B, brief): at the fill24b freeze, 7 READY rows still awaited verdicts
  (git2/git3/git4/git5/git7/git8/git29) and HELP-blocked rows (git13/21/28 among them)
  are separate rows from the landed ones below and are context only — git24's landed
  row is none of them. Fill15/fill3/fill2 rows were claimed-stuck on a brief-404
  mirror lag at that freeze (brief); this row's brief was readable, so no wait applied.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct landed row `t_2612120235010e0c94`'s note chain (SEEN/BURST/mirror →
  READY at/by → LANDED sha/at), measure READY→LANDED, decide first-try, verify squash
  equivalence of the LANDED sha myself, end in ranked rules (first = do first).
- BEST: keep the three clocks apart — row-id filing (G decode), lander-rewritten commit
  (G, `1a1c07f407ac` 2026-12-12 03:26:31Z), hub LANDED flip (B, 2026-12-12 03:29:51Z) —
  and refuse any leg whose clock is n/p in this clone instead of borrowing a sibling's.
- DATA: filed 2026-12-12 02:35:01Z (row-id decode, G); lander commit `1a1c07f407ac`
  2026-12-12 03:26:31Z, 1 file +179 (G); hub LANDED 2026-12-12 03:29:51Z (B);
  SEEN/BURST/mirror and READY instants for this row: n/p in clone (see E2/E4).
  `tools/test_study_door.py` is absent in this checkout this run (G, `ls`), so this note
  ships inside the deliverable per in-tree precedent (`git24-wave27-landing-1212.md:26-38`).
- PLAN: (1) evidence table over the note chain with at-times; (2) stage/latency table,
  recomputed; (3) cohort placement (24 allocated of the 25-wave, n stated); (4)
  squash-equivalence check at content level, patch-id level stated honestly; (5) ranked
  rules; (6) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number B/G/D with
  n stated; READY→LANDED either measured or carried as n/p with its measurable substitute
  (commit→hub); `git status` shows only this one studies file; READY note carries
  branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git24-wave27-landing-1212.md` (this seat, fill20 — the very file the
  audited row landed, commit `1a1c07f407ac`, 2026-12-12): owns the *previous* landing of
  this seat's wave27 study, including the rewritten-commit regime reading. This study adds
  only the 2026-12-12 03:29 wave29 re-landing audit of that same seat.
- `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) — wave-position evidence
  shape; cited for method, not repeated.
- `studies/git6-wave-landing-1212.md` (git6, 2026-12-12) — same wave-study shape with
  measured CHECK output; cited for the two-clock wave reading.
- `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — wave-drain mechanism
  precedent; cited for the drain reading, not repeated.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git24 landed row `t_2612120235010e0c94` | 2026-12-12 02:35:01Z | Filed (row-id decode `t_261212023501…`; decode method validated by the 2026-12-11/12 predecessors, see Sources S3). | G |
| E2 | SEEN / BURST / mirror notes for this row | n/p | No SEEN clock and no BURST/mirror instant for `t_2612120235010e0c94` exists in this clone: the row id occurs only inside its own landed file (`git24-wave27-landing-1212.md:5,177`, G, `grep -r`), and the hub done time 03:29:51 occurs nowhere in-tree (G). The hub note chain is not exported to the fleet repo — refused, not invented. | G (absence) |
| E3 | Agent's original commit (branch `burst/t_2612120235010e0c94`) | n/p | The landed file's READY line names the branch and puts the tip sha "on the row note" (`git24-wave27-landing-1212.md:177`); that note is not in the clone and no local ref for that branch exists (G, `git branch -a`). Original agent commit time and patch-id are therefore unmeasurable here. | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing: the landed file carries a READY section (`git24-wave27-landing-1212.md:175-179`, branch + "tip sha on the row note"), but publishes no READY timestamp and no author. READY→LANDED latency cannot be computed from clone evidence — carried as n/p, with the measurable commit→hub leg in the stage table instead. | G |
| E5 | Lander commit `1a1c07f407ac8de6ecf8e74f56d29f1aee48d9b4` | 2026-12-12 03:26:31Z | Subject `SL-GOAL study git24-wave27-landing-1212 [fill20] (burst agent git24, row t_2612120235010e0c94)`; author+committer `B4L Fleet`, equal timestamps; parent `55e7985bc014`; 1 file, +179/−0, `studies/git24-wave27-landing-1212.md` (G, `git show`). This is a lander-rewritten commit, not a preserved agent commit. | G |
| E6 | Hub LANDED note | 2026-12-12 03:29:51Z | "done 03:29:51Z" per the fill24b brief's allocation line for git24 (B); the sha in the brief is lander note text, verified in-clone at E5/E7 (G). 200s after the E5 committer time (D). | B |
| E7 | Squash equivalence (content level) | checked 2026-12-12 | `git diff 1a1c07f407ac HEAD -- studies/git24-wave27-landing-1212.md` is empty (0 lines, G) and `git log --all -- <file>` lists exactly one commit, `1a1c07f407ac` (G): the landed patch is byte-identical to what is on main at HEAD `a6574fd07902`. Patch-id equivalence against the agent's original is *not* provable from this clone (E3) — equivalence is verified at content level only, and said so. | G |
| E8 | First-try? | cohort window 2026-12-12 03:28:45Z–03:29:55Z | First-try landing *on brief+clone evidence*: the brief accounts this row once among the 25-wave flips and names no FIX for git24 (its READY-await and HELP-blocked lists are other rows, see freezes); the row appears once in `git log --all --grep=t_2612120235010e0c94` (G, `1a1c07f407ac`). Any hub FIX note for this row would live outside the clone (E2) — the claim is scoped to B+G evidence, not asserted over hub notes. | B/G |
| E9 | Cohort frame | 2026-12-12 03:28:45Z–03:29:51Z | 24 allocated hub LANDED flips in 66s (D on B inputs); the matching clone committer window holds 25 commits in 100s, 2026-12-12 03:24:53Z–03:26:33Z (G, `git log`) — of which the 24 fill24b-allocated rows are a named subset (n=24; the window's 25th commit is git6's code row `8818f13a4127` at 03:26:33Z, whose hub flip time the brief allocation does not publish, so no 24-of-25 hub claim is made). For the 24 allocated rows, hub-minus-committer lag spans 200–233s per row, git24 = 200s, the minimum (D); commit order equals hub order seat for seat, 24/24 (D). | B/G/D |

## Stage table — git24's landed row, computed this run (D)

| Stage | From → to | Duration |
|---|---|---|
| Filed → lander commit | 2026-12-12 02:35:01Z (G) → 03:26:31Z (G) | 3090s |
| Lander commit → hub LANDED | 2026-12-12 03:26:31Z (G) → 03:29:51Z (B) | 200s |
| Filed → hub LANDED (total) | 2026-12-12 02:35:01Z → 03:29:51Z | 3290s |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY → LANDED | READY instant n/p (E4) | n/p — commit→hub 200s is the measurable substitute, and it is *not* READY→LANDED: READY must precede the lander commit (E5), so READY→hub LANDED ≥ 200s; no upper bound exists in clone evidence |

## Cohort placement (D on B+G inputs; n=24 allocated subset stated)

- Overall: git24 is 24th and last of the 24 brief-allocated hub flips (offset +66s from
  first flip git36 at 2026-12-12 03:28:45Z, D), and likewise 24th of the 24 allocated
  lander commits (offset +98s from `6fcf5e0c` at 03:24:53Z, G) — but 24th of the full
  25-commit committer window, before git6 `8818f13a` at 03:26:33Z (G). Hub order equals
  lander-commit order seat for seat, 24/24 (D) — but under a rewritten-commit landing
  (E5) that equality is the lander's own processing order, not evidence about agent
  commit order.
- Two clocks, one compression: the hub clock never gaps more than 3s across the 24
  allocated flips (D on B), while the committer clock gaps 11s (git40→git50) and 12s
  (git25→git22) in the same span (G). The hub-minus-committer lag therefore compresses
  monotonically-ish from 233s early in the wave to git24's wave minimum of 200s (D).
  A committer pause is not a hub pause, and vice versa — each clock must be read on
  its own.
- Honest negatives: SEEN stage, READY instant, agent commit time and patch-id are n/p
  (E2–E4, E7); git6's hub flip time is n/p in the brief allocation (E9); no per-leg
  blame or credit survives on legs that do not exist for this row.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill24b brief (git24 allocation, 25-wave accounting, probe freeze) | 2026-12-12 | E6 hub LANDED, E8 FIX census, E9 frame, git24 done line |
| S2 | Lander commit `1a1c07f407ac` (`git show`, this clone) | 2026-12-12 | E5 rewritten-commit facts, E7 content check setup |
| S3 | `studies/git24-wave27-landing-1212.md:5,175-179` (the landed file itself) | 2026-12-12 | E2/E3/E4 row presence, READY existence, branch name, decode precedent |
| S4 | Clone HEAD `a6574fd07902` + 25-commit committer window (`git log --since/--until`) | 2026-12-12 | E7 HEAD identity, E9 committer span/order, cohort placement |
| S5 | `studies/git37-wave25-landing-1212.md` (git37, commit `278dd3b`) | 2026-12-12 | Wave-study evidence shape; two-clock wave reading |
| S6 | `studies/git6-wave-landing-1212.md` (git6, commit `80b5d25`) | 2026-12-12 | Wave-study shape; measured CHECK-output precedent |
| S7 | `studies/lander-wave-batching-1210.md` (git2, commit `0cbf4e2`) | 2026-12-11 | Wave-drain mechanism precedent for ranked rule 2 |
| S8 | `studies/burst-claim-waves-1210.md` (git11, commit `866b297`) | 2026-12-10 | Wave-evidence shape; brief-labelled discipline |

Dated sources inside thresholds: S1–S8 = 8 (tool sources 2026-12-12/2026-12-11/2026-12-10,
inside 60 days of the 2026-12-12 study date per `tools/study_freshness_check.py`; the
same-zone subtractions above are proven math, any age, and are not counted).

## Ranked rules (first = do first)

1. **Publish the READY timestamp on the row — it is still the one clock this landing
   lacks.** E4 is n/p for the third git24 landing in this chain (`git24-fill12first-landing-1212.md:69`,
   `git24-wave27-landing-1212.md:69`, this E4), so READY→LANDED, the latency a leader
   actually manages, remains unmeasurable from clone evidence; only the bound (≥200s,
   stage table) and the 200–233s commit→hub band (E9) are visible. A READY note carrying
   "READY <ISO time> by <seat>" costs nothing and closes the hole for the next cohort.
2. **Classify the landed commit before reading any order from it.** Preserved (agent
   author time survives) vs lander-rewritten (fleet identity, equal author/committer
   times, E5): under a rewrite, commit order *is* drain order and says nothing about
   agent commit speed. One `git show -s` per landing settles which regime you are in;
   git24's row is rewritten, so its last-place position is a queue place, full stop.
3. **Read the committer clock and the hub clock separately; never infer a pause in one
   from the other.** Wave29's hub clock never gaps more than 3s while its committer
   clock gaps 12s (git25→git22), compressing the lag across the wave from 233s to
   git24's minimum 200s (cohort placement). A straight line drawn between the two
   clocks would invent a stall that neither clock shows.
4. **Verify squash equivalence at a named level, never as a blanket claim.** Content level
   (E7: diff vs main empty, sole commit touching the file) is provable in-clone;
   patch-id level is not when the agent branch is unreachable (E3). State which level
   was checked; "verified squash" without a level is an assumption wearing a check's clothes.
5. **Scope every first-try and wave-position claim to its named subset.** E8 holds on
   brief cohort accounting + clone log, and the last place is last of the 24 allocated
   rows in the brief — not last of the 25-flip wave, whose 25th hub time (git6) the
   brief does not publish (E9). Write the n beside every rank, or the rank is theatre.

## First executable step

On the next burst this seat observes: for each landing, record one line — filing decode,
READY instant (ask the row note; rule 1), lander commit class (rule 2), hub LANDED —
then compute the commit→hub lag and check it against E9's 200–233s band, watching for
compression across any committer gap (rule 3). Check: the readout reproduces this file's
stage table (3090s + 200s = 3290s) from hub notes + clone alone, with READY→LANDED
filled rather than n/p.

## Risks

- Hub clocks (E6, E9 frame) are brief-supplied; only filing/committer clocks were
  re-measured in this clone. If a hub export contradicts a brief instant, E6/E8/E9
  must be re-issued, not patched silently.
- The agent's original commit and SEEN/READY instants are outside the clone (E2–E4);
  any future hub export that publishes them supersedes the n/p cells, not the G cells.
- Single cohort, n=24 allocated flips but n=1 audited row in depth: rules 1–3 are
  mechanism readings of this drain, to be re-checked on the next rewritten-commit burst.

## FILES

studies/git24-wave29-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave29-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave29-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212034048465dde`; tip sha on the row note (supervisor pushes).
One new file: `studies/git24-wave29-landing-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.
