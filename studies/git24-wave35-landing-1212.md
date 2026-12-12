# Wave35: git24's 2026-12-12 05:43 landing audited — 2026-12-12

Study date: 2026-12-12
Seat: git24 · Landed row: `t_261212041845df29ee` (SL-GOAL fill16, cycle137) · This row:
`t_26121205492559b054` (SL-GOAL fill23, cycle146) · Slug: `git24-wave35-landing-1212`
Question: audit this seat's landed row `t_261212041845df29ee` (hub done 2026-12-12 05:43:51Z
per the fill23 brief): full note chain, READY→LANDED latency, first-try or not, squash
equivalence verified not assumed, then a ranked fleet lesson.

- Stand-down check (Done-when 0), 2026-12-12: `studies/git24-wave35-landing-1212.md`
  is absent in this worktree and `git log --all -- studies/git24-wave35-landing-1212.md`
  is empty (G, this run), so no other row landed this file first. This seat does not
  stand down.
- Freezes: full wave hub window 2026-12-12 05:43:28Z–05:44:26Z, 25 rows (fill23 brief,
  B); the 23 allocated hub flips span the same endpoints in 58s (B+D, see E9); leader
  probe 2026-12-12 05:48:55Z OPEN=0 for this seat (B); audit freeze 2026-12-12T05:56:41Z
  (`date -u`, G); clone HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` committer
  2026-12-12 05:52:54Z (G, `git show -s`, converted from -05:00).
  Every count below is true only at its stated freeze.
- Provenance key: **B** = fill23-brief-supplied hub clock (no live board read claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib `datetime` arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never filled from a sibling.
- Cohort context (B, brief): at the fill23 freeze, ~10 READY rows still awaited verdicts
  and 7 HELP-blocked rows were still blocked (git13/git28/git29 seats where applicable) —
  blocked rows are separate rows from the landed ones audited here, and git24's landed
  row is none of them. The git15 FIX row is closed (main `3adb381` per the brief) —
  evidence only, cited for the wave frame, not audited here. This row's own fill23 brief
  was readable, so no BRIEF-MIRROR wait applied to this study; whether the audited row
  waited on a mirror is a different question, carried as n/p at E2.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct landed row `t_261212041845df29ee`'s note chain (SEEN/BURST/mirror →
  READY at/by → LANDED sha/at), measure READY→LANDED, decide first-try, verify squash
  equivalence of the LANDED sha myself, end in ranked rules (first = do first).
- BEST: keep the three clocks apart — row-id filing (G decode), lander-rewritten commit
  (G, `4f2a28dd10ea` 2026-12-12 05:39:58Z), hub LANDED flip (B, 2026-12-12 05:43:51Z) —
  and refuse any leg whose clock is n/p in this clone instead of borrowing a sibling's.
- DATA: filed 2026-12-12 04:18:45Z (row-id decode, G); lander commit `4f2a28dd10ea`
  2026-12-12 05:39:58Z, 1 file +210 (G); hub LANDED 2026-12-12 05:43:51Z (B);
  SEEN/BURST/mirror and READY instants for this row: n/p in clone (see E2/E4).
  `tools/test_study_door.py` is absent in this checkout this run (G, `ls`), so this note
  ships inside the deliverable per in-tree precedent (`studies/git24-wave31-landing-1212.md:44-45`).
- PLAN: (1) evidence table over the note chain with at-times; (2) stage/latency table,
  recomputed; (3) cohort placement (23 allocated of the 25-wave, n stated); (4)
  squash-equivalence check at content level, patch-id level stated honestly; (5) ranked
  rules; (6) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number B/G/D with
  n stated; READY→LANDED either measured or carried as n/p with its measurable substitute
  (commit→hub); `git status` shows only this one studies file added by this row; READY
  note carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git24-wave31-landing-1212.md` (this seat, fill16 — the very file the audited
  row landed, commit `4f2a28dd10ea`, 2026-12-12): owns the previous audit of this seat,
  including the rewritten-commit regime reading, the 176–185s lag band, and the n/p
  READY clock. This study adds only the 2026-12-12 05:43 wave35 re-landing audit of
  that same seat.
- `studies/git24-wave29-landing-1212.md` (this seat, fill24b, 2026-12-12) — the wave29
  landing before wave31; cited via wave31 for its 200–233s lag band and READY rule.
- `studies/git24-wave27-landing-1212.md` (this seat, fill20, 2026-12-12) — the wave27
  landing before wave29; cited for chain continuity.
- `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) — wave-position evidence
  shape; cited for method, not repeated.
- `studies/lander-wave-batching-1210.md` (git2, 2026-12-11 UTC) — wave-drain mechanism
  precedent; cited for the drain reading, not repeated.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git24 landed row `t_261212041845df29ee` | 2026-12-12 04:18:45Z | Filed (row-id decode `t_261212041845…`; decode method validated by the 2026-12-11/12 predecessors, see Sources S5/S6). | G |
| E2 | SEEN / BURST / mirror notes for this row | n/p | No SEEN clock and no BURST/mirror instant for `t_261212041845df29ee` exists in this clone: the row id occurs only inside its own landed file (`studies/git24-wave31-landing-1212.md:5,208`, G, `grep -r` this run), and no `.superleader/` board exists in this clone (G, `ls`). Brief-404/mirror lag for this row is therefore neither provable nor refutable from clone evidence — carried as n/p, not asserted absent on the hub. The hub note chain is not exported to the fleet repo. | G (absence) |
| E3 | Agent's original commit (branch `burst/t_261212041845df29ee`) | n/p | The landed file's READY line names the branch and puts the tip sha "on the row note" (`studies/git24-wave31-landing-1212.md:208`); that note is not in the clone and no ref for that branch exists in this clone (G, this run; `refs/heads/burst/` holds only the current fill23 seats). Original agent commit time and patch-id are therefore unmeasurable here. | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing: the landed file carries a READY section (`studies/git24-wave31-landing-1212.md:206-210`, branch + "tip sha on the row note"), but publishes no READY timestamp and no author. READY→LANDED latency cannot be computed from clone evidence — carried as n/p, with the measurable commit→hub leg in the stage table instead. This is the fifth consecutive git24 audit with the READY instant n/p (wave31 E4 counted four, `studies/git24-wave31-landing-1212.md:76`). | G |
| E5 | Lander commit `4f2a28dd10ea03f0866f8363038f3a9e28a71f6a` | 2026-12-12 05:39:58Z | Subject `SL-GOAL study git24-wave31-landing-1212 [fill16] (burst agent git24, row t_261212041845df29ee)`; fleet author+committer identity, equal timestamps (2026-12-12T00:39:58-05:00 converted to UTC); parent `f2f0a796eb54`; 1 file, +210/−0, `studies/git24-wave31-landing-1212.md` (G, `git show`). This is a lander-rewritten commit, not a preserved agent commit. | G |
| E6 | Hub LANDED note | 2026-12-12 05:43:51Z | "done 05:43:51Z" per the fill23 brief's allocation line for git24 (B); the sha is verified in-clone at E5/E7 (G). 233s after the E5 committer time (D). | B |
| E7 | Squash equivalence (content level) | checked 2026-12-12 | `git diff 4f2a28dd10ea HEAD -- studies/git24-wave31-landing-1212.md` is empty (0 lines, G) and `git log --all -- <file>` lists exactly one commit, `4f2a28dd10ea` (G): the landed patch is byte-identical to what is on main at HEAD `7b37e40f2c`. Patch-id equivalence against the agent's original is *not* provable from this clone (E3) — equivalence is verified at content level only, and said so. | G |
| E8 | First-try? | cohort window 2026-12-12 05:43:28Z–05:44:26Z | First-try landing *on brief+clone evidence*: the brief accounts this row once among the 25-wave flips and names no FIX for git24 (its READY-await list is a count of ~10 other rows and its HELP-blocked list names git13/git28/git29's separate blocked rows, B); the row appears once in `git log --all --grep=t_261212041845df29ee` (G, `4f2a28dd10ea`). Any hub FIX note for this row would live outside the clone (E2) — the claim is scoped to B+G evidence, not asserted over hub notes. | B/G |
| E9 | Cohort frame | allocated hub 2026-12-12 05:43:28Z–05:44:26Z | 23 allocated hub LANDED flips in 58s (D on B inputs), spanning the brief's full 25-row hub window endpoints (B) — so the other 2 flips sit inside the window at times this brief does not publish (n/p). The matching clone committer window holds 25 commits in 115s, 2026-12-12 05:39:23Z–05:41:18Z (G, `git log`); the 23 allocated rows are a named subset of it (n=23; the window's other 2 commits are git4 `1ef064a27f6a` and git9 `5cdc6a264657`, whose hub flip times the allocation does not publish). For the 23 allocated rows, hub-minus-committer lag spans 188–245s, median 227s, git24 = 233s (D); commit order equals hub order seat for seat, 23/23 (D). | B/G/D |

## Stage table — git24's landed row, computed this run (D)

| Stage | From → to | Duration |
|---|---|---|
| Filed → lander commit | 2026-12-12 04:18:45Z (G) → 05:39:58Z (G) | 4873s |
| Lander commit → hub LANDED | 2026-12-12 05:39:58Z (G) → 05:43:51Z (B) | 233s |
| Filed → hub LANDED (total) | 2026-12-12 04:18:45Z → 05:43:51Z | 5106s |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY → LANDED | READY instant n/p (E4) | n/p — commit→hub 233s is the measurable substitute, and it is *not* READY→LANDED: READY must precede the lander commit (E5), so READY→hub LANDED ≥ 233s; no upper bound exists in clone evidence |

## Cohort placement (D on B+G inputs; n=23 allocated subset stated)

- Overall: git24 is 9th of the 23 brief-allocated hub flips (3s after git26 at
  2026-12-12 05:43:48Z, D) and likewise 9th of the 23 allocated lander commits
  (4s after git26 at 05:39:54Z, G) — but 10th of the full 25-commit committer
  window, because git4's commit sits ahead of it at 05:39:45Z (G). Hub order equals
  lander-commit order seat for seat, 23/23 (D) — but under a rewritten-commit
  landing (E5) that equality is the lander's own processing order, not evidence
  about agent commit order.
- Two clocks, widening lag: for the allocated 23, hub-minus-committer lag spans
  188–245s (57s spread, D), median 227s, git24 at 233s. The spread is positional:
  the committer drain took 115s while the hub flips compressed into 58s, so the
  first allocated row (git34) necessarily lags 245s and the last (git28) 188s (D).
  The widest hub gap is 5s (git24→git19, immediately after this row, B+D) and the
  widest committer gap is 9s (git18→git32, G). The band moved again between waves:
  wave31 lagged only 176–185s (`studies/git24-wave31-landing-1212.md:102-103`), wave29
  200–233s (ibid. `:108-110`), wave35 188–245s — every allocated wave35 row sits
  *above* wave31's whole band (D). The lag band is a per-wave fact, not a standing
  constant to carry forward.
- Filing clusters confound filed→hub: allocated rows were filed in three bursts —
  seven seats at 2026-12-12 04:18:37Z–04:18:49Z (git17/18/19/20/21/24/34, G decode),
  thirteen at 04:30:45Z–04:31:09Z (git12/13/23/26/27/28/29/30/31/32/35/39/40, G
  decode), and three at 04:48:11Z–04:53:05Z (git22/3/6, G decode). Filed→hub LANDED
  therefore runs 5079–5135s for the early seven (git24 = 5106s), 4352–4415s for the
  middle thirteen, and 3067–3370s for the late three (D) — filing offsets of ~12
  and ~17 minutes, not a measure of agent work speed.
- Honest negatives: SEEN stage, READY instant, agent commit time and patch-id are n/p
  (E2–E4, E7); the 2 unallocated seats' hub flip times are n/p in the brief allocation
  (E9), so git24's position in the full 25-row hub order is n/p even though its
  committer position (10th of 25, G) is measured; no per-leg blame or credit survives
  on legs that do not exist for this row.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill23 brief (git24 allocation, 25-wave accounting, probe freeze 05:48:55Z, ~10 READY / 7 HELP-blocked context) | 2026-12-12 | E6 hub LANDED, E8 FIX census, E9 frame, git24 done line |
| S2 | Lander commit `4f2a28dd10ea` (`git show`, this clone) | 2026-12-12 | E5 rewritten-commit facts, E7 content-check setup |
| S3 | `studies/git24-wave31-landing-1212.md:5,76,102-110,206-210` (the landed file itself) | 2026-12-12 | E2/E3/E4 row presence, READY existence, branch name, wave31 lag band, decode precedent |
| S4 | Clone HEAD `7b37e40f2c` + 25-commit committer window (`git log --since/--until`) | 2026-12-12 | E7 HEAD identity, E9 committer span/order, cohort placement |
| S5 | `studies/git24-wave29-landing-1212.md` (git24, fill24b) | 2026-12-12 | Prior git24 audit in the chain; wave29 200–233s band and READY rule via S3 |
| S6 | `studies/git24-wave27-landing-1212.md` (git24, fill20) | 2026-12-12 | Prior git24 audit in the chain; E4 fifth-audit count via S3 |
| S7 | `studies/git37-wave25-landing-1212.md` (git37) | 2026-12-12 | Wave-study evidence shape; two-clock wave reading |
| S8 | `studies/lander-wave-batching-1210.md` (git2) | 2026-12-11 | Wave-drain mechanism precedent for ranked rule 2 |

Dated sources inside thresholds: S1–S8 = 8 (tool sources 2026-12-12/2026-12-11,
inside 60 days of the 2026-12-12 study date per `tools/study_freshness_check.py`; the
same-zone subtractions above are proven math, any age, and are not counted).

## Ranked rules (first = do first)

1. **Publish the READY timestamp on the row — it is still the one clock this landing
   lacks.** E4 is n/p for the fifth consecutive git24 audit in this chain (wave31 E4
   already counted four, `studies/git24-wave31-landing-1212.md:76`), so READY→LANDED,
   the latency a leader actually manages, remains unmeasurable from clone evidence;
   only the bound (≥233s, stage table) and the 188–245s commit→hub band (E9) are
   visible. A READY note carrying "READY <ISO time> by <seat>" costs nothing and
   closes the hole for the next cohort.
2. **Recompute the lag band per wave; never carry the previous wave's band forward.**
   Wave35 lagged 188–245s hub-minus-committer with a 57s spread (E9), against
   wave31's 176–185s (9s spread) and wave29's 200–233s (S3): every one of the 23
   allocated wave35 rows sits above wave31's entire band (D). Checking a new wave
   against the old band would report phantom drift that is really just a new drain.
   Measure the cohort in front of you, then place the row in it.
3. **Classify the landed commit before reading any order from it.** Preserved (agent
   author time survives) vs lander-rewritten (fleet identity, equal author/committer
   times, E5): under a rewrite, commit order *is* drain order and says nothing about
   agent commit speed. One `git show -s` per landing settles which regime you are in;
   git24's row is rewritten, so its 9th-of-23 position is a queue place, full stop.
4. **A falling lag across a window is a window-shape artifact, not per-row
   improvement.** The committer drain span (115s) is twice the hub flip span (58s)
   this wave, so lag must fall from 245s at the first allocated row to 188s at the
   last by construction (E9, D) — regardless of how fast any agent or flip actually
   moved. Never rank rows by commit→hub lag inside one drain; rank the drain's own
   window shapes instead, and read each clock on its own.
5. **Discount filed→hub spans that mix filing bursts.** The allocated seats were
   filed in three bursts (04:18:37Z–04:18:49Z, 04:30:45Z–04:31:09Z, 04:48:11Z–
   04:53:05Z, G decode), so filed→LANDED splits into 5079–5135s / 4352–4415s /
   3067–3370s clusters (D) that measure filing time, not work. Rank rows by
   filed→LANDED only inside one filing burst, or not at all.
6. **Verify squash equivalence at a named level, never as a blanket claim.** Content
   level (E7: diff vs main empty, sole commit touching the file) is provable in-clone;
   patch-id level is not when the agent branch is unreachable (E3). State which level
   was checked; "verified squash" without a level is an assumption wearing a check's
   clothes. Scope every rank the same way: 9th of 23 allocated on both clocks, 10th
   of 25 committer commits, n/p in the full 25-row hub order (E9) — write the n
   beside every rank.

## First executable step

On the next burst this seat observes: for each landing, record one line — filing decode
(and its burst, rule 5), READY instant (ask the row note; rule 1), lander commit class
(rule 3), hub LANDED — then compute that wave's own commit→hub lag band and window
spans (rules 2 and 4) and check them against this wave's 188–245s / 115s-vs-58s shapes
only as a prior. Check: the readout reproduces this file's stage table (4873s + 233s =
5106s) from hub notes + clone alone, with READY→LANDED filled rather than n/p.

## Risks

- Hub clocks (E6, E9 frame) are brief-supplied; only filing/committer clocks were
  re-measured in this clone. If a hub export contradicts a brief instant, E6/E8/E9
  must be re-issued, not patched silently.
- The agent's original commit and SEEN/READY instants are outside the clone (E2–E4);
  any future hub export that publishes them supersedes the n/p cells, not the G cells.
- Single cohort, n=23 allocated flips but n=1 audited row in depth: rules 2–4 are
  mechanism readings of this drain, to be re-checked on the next rewritten-commit burst.

## FILES

studies/git24-wave35-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave35-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave35-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (a pre-existing harness edit to `opencode.json` is not this row's).

## READY

READY: branch `burst/t_26121205492559b054`; tip sha on the row note (supervisor pushes).
One new file: `studies/git24-wave35-landing-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.
