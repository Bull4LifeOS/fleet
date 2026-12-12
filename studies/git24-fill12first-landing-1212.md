# Fill12-first, landed second time round: git24's 2026-12-12 landing audited — 2026-12-12

Study date: 2026-12-12
Seat: git24 · This row: `t_261212015027f9dc88` (SL-GOAL fill21, cycle121) · Slug: `git24-fill12first-landing-1212`
Question: audit this seat's landed row `t_26121200452639ad78` (LANDED `d4f9f656ecd4` at
2026-12-12 01:42:59Z per the fill21 brief): full note chain, READY→LANDED latency,
first-try or not, squash equivalence verified not assumed, then a ranked fleet lesson.

- Stand-down check (Done-when 0), 2026-12-12: `studies/git24-fill12first-landing-1212.md`
  is absent in this worktree, so no other row landed this file first. This seat does not
  stand down.
- Freezes: cohort hub window 2026-12-12 01:42:24Z–01:43:19Z (brief, fill21 allocation);
  leader probe 2026-12-12 01:49:57Z (brief: OPEN=0 for this seat); clone HEAD
  `73d19559f212` committer 2026-12-12 01:52:47Z (G, `git show -s`, parent `b2ce2e3a36b6`).
  Every count below is true only at its stated freeze.
- Provenance key: **B** = fill21-brief-supplied hub clock (no live board read claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib `datetime` arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never filled from a sibling.
- Cohort context (B, brief): the burst flushed 23 rows LANDED 2026-12-12 01:42:24Z–
  01:43:19Z and sent 3 to FIX→todo (git5 `t_261212004828d58736`, git14
  `t_2612120048395b90af`, git41 `t_26121200484947d669`); those three are context only.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct landed row `t_26121200452639ad78`'s note chain (SEEN/BURST/mirror →
  READY at/by → LANDED sha/at), measure READY→LANDED, decide first-try, verify squash
  equivalence of `d4f9f656ecd4` myself, end in ranked rules (first = do first).
- BEST: keep the three clocks apart — row-id filing (G decode), lander-rewritten commit
  (G, `d4f9f656ecd4` 2026-12-12 01:39:58Z), hub LANDED flip (B, 2026-12-12 01:42:59Z) —
  and refuse any leg whose clock is n/p in this clone instead of borrowing a sibling's.
- DATA: filed 2026-12-12 00:45:26Z (row-id decode, G); lander commit `d4f9f656ecd4`
  2026-12-12 01:39:58Z, 1 file +193 (G); hub LANDED 2026-12-12 01:42:59Z (B);
  SEEN/BURST/mirror and READY instants for this row: n/p in clone (see E2/E5).
  `tools/test_study_door.py` is absent in this checkout this run (G, `ls`), so this note
  ships inside the deliverable per in-tree precedent (`own-fill12-burst-first-1210.md:29-31`).
- PLAN: (1) evidence table over the note chain with at-times; (2) stage/latency table,
  recomputed; (3) cohort placement (23-wave + fill27 subset of 10); (4) squash-equivalence
  check at content level, patch-id level stated honestly; (5) ranked rules; (6) CHECK
  grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number B/G/D with
  n stated; READY→LANDED either measured or carried as n/p with its measurable substitute
  (commit→hub); `git status` shows only this one studies file; READY note carries
  branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/own-fill12-burst-first-1210.md` (this seat, fill27 — the very file the audited
  row landed): owns the *previous* fill12 burst's head-of-burst reading (2026-12-11
  05:43:45Z evid `e1e5f9d13a83`, commit order = landing order over n=5). This study adds
  only the 2026-12-12 re-landing audit, where the commit clock is lander-rewritten —
  the condition that predecessor never faced.
- `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — wave-drain mechanism
  precedent; cited for the drain reading, not repeated.
- `studies/burst-claim-waves-1210.md` (git11, 2026-12-10) — claim-wave evidence shape;
  cited for wave-evidence discipline.
- `tests/test_own_fill12_journey_1210.py` (git24 fill7b, 2026-12-11) and siblings
  `test_fill12_burst_19s_1210.py` / `test_own_fill12_latency_1210.py` /
  `test_own_fill12_burst_tail_1210.py` — own the 2026-12-11 fill12 stage clocks; used
  here only as the row-id-decode validation precedent (DRAFT note in predecessor).

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git24 landed row `t_26121200452639ad78` | 2026-12-12 00:45:26Z | Filed (row-id decode `t_261212004526…`; decode method validated by the 2026-12-11 fill12 carriers, see Sources S4). | G |
| E2 | SEEN / BURST / mirror notes for this row | n/p | No SEEN clock or seconds, and no BURST/mirror instant for `t_26121200452639ad78`, exists in this clone: the row id occurs only inside its own landed file (`own-fill12-burst-first-1210.md:4,191`) and the landed sha occurs nowhere in-tree (G, `grep -r`). The hub note chain is not exported to the fleet repo — refused, not invented. | G (absence) |
| E3 | Agent's original commit (branch `burst/t_26121200452639ad78`) | n/p | The landed file's READY line names the branch and puts the tip sha "on the row note" (`own-fill12-burst-first-1210.md:191`); that note is not in the clone, and the branch ref is absent locally (G). Original agent commit time and patch-id are therefore unmeasurable here. | G (absence) |
| E4 | READY (at / by) | n/p (existence only) | READY existed before landing: the landed file carries a READY section (`:189-193`, branch + "tip sha on the row note"), but publishes no READY timestamp and no author. READY→LANDED latency cannot be computed from clone evidence — carried as n/p, with the measurable commit→hub leg in the stage table instead. | G |
| E5 | Lander commit `d4f9f656ecd452f15d6c229afb9a844aedd6e24d` | 2026-12-12 01:39:58Z | Subject `SL-GOAL study own-fill12-burst-first-1210 [fill27] (burst agent git24, row t_26121200452639ad78)`; author+committer `B4L Fleet`, equal timestamps; parent `36fcd0ae3e73` (git50); 1 file, +193/−0, `studies/own-fill12-burst-first-1210.md` (G, `git show`). This is a lander-rewritten commit, not a preserved agent commit. | G |
| E6 | Hub LANDED note | 2026-12-12 01:42:59Z | "LANDED `d4f9f656ecd4` on fleet main by burst_lander" per the fill21 brief's allocation line for git24 (B). 181s after the E5 committer time (D). | B |
| E7 | Squash equivalence (content level) | checked 2026-12-12 | `git diff d4f9f656ecd4 HEAD -- studies/own-fill12-burst-first-1210.md` is empty (0 lines, G) and `git log --all -- <file>` lists exactly one commit, `d4f9f656ecd4` (G): the landed patch is byte-identical to what is on main at HEAD `73d19559f212`. Patch-id equivalence against the agent's original is *not* provable from this clone (E3) — equivalence is verified at content level only, and said so. | G |
| E8 | First-try? | cohort window 2026-12-12 01:42:24Z–01:43:19Z | First-try landing *on brief+clone evidence*: the brief's cohort accounting lands this row once among the 23 and names only git5/git14/git41 as FIX→todo; this row appears once in `git log --all --grep` range and once as a main commit (G). Any hub FIX note for this row would live outside the clone (E2) — the claim is scoped to B+G evidence, not asserted over hub notes. | B/G |
| E9 | Cohort frame | 2026-12-12 01:42:24Z–01:43:19Z | 23 hub LANDED flips in 55s (D on B inputs); the matching 23 lander commits span 2026-12-12 01:39:23Z–01:40:17Z, 54s (G, `git log`); hub-minus-committer lag 177–182s per row, git24 = 181s (D). Prior wave for scale: 2026-12-11 burst landed 7 in 19s (B, predecessor E9). | B/G/D |

## Stage table — git24's landed row, computed this run (D)

| Stage | From → to | Duration |
|---|---|---|
| Filed → lander commit | 2026-12-12 00:45:26Z (G) → 01:39:58Z (G) | 3272s |
| Lander commit → hub LANDED | 2026-12-12 01:39:58Z (G) → 01:42:59Z (B) | 181s |
| Filed → hub LANDED (total) | 2026-12-12 00:45:26Z → 01:42:59Z | 3453s |
| SEEN-stage leg | SEEN clock n/p (E2) | n/p — refused |
| READY → LANDED | READY instant n/p (E4) | n/p — commit→hub 181s is the measurable substitute, and it is *not* READY→LANDED: READY must precede the lander commit (E5), so READY→hub LANDED ≥ 181s; no upper bound exists in clone evidence |

## Cohort placement (D on B+G inputs; n stated)

- Overall: git24 is 15th of 23 hub flips (offset +35s from first flip git9 at
  2026-12-12 01:42:24Z, D), and likewise 15th of 23 lander commits (offset +35s from
  `6e1880cfd509` at 01:39:23Z, G). Hub order equals lander-commit order seat for seat,
  23/23 (D) — but under a rewritten-commit landing (E5) that equality is the lander's
  own processing order, not evidence about agent commit order. The predecessor's
  "commit order = landing order ⇒ drain order" reading survives, with its premise
  now visible: the commits *are* the drain.
- Fill27 subset (n=10, the `t_2612120045*` batch incl. git50 at 00:46:02Z): git24 filed
  3rd (00:45:26Z, after git22 00:45:22Z and git23 00:45:24Z, G decode) but landed 8th
  of the 10 (hub order git22, git28, git27, git25, git26, git23, git50, **git24**,
  git30, git29; B+D). Filing position predicted nothing here; +35s of drain offset
  inside a 55s wave is processing sequence, not seat speed.
- Honest negatives: SEEN stage, READY instant, agent commit time and patch-id are n/p
  (E2–E4, E7); no per-leg blame or credit survives on legs that do not exist for this row.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill21 brief (git24 allocation, cohort accounting, probe freeze) | 2026-12-12 | E6 hub LANDED, E8 FIX census, E9 frame, git24 LANDED line |
| S2 | Lander commit `d4f9f656ecd4` (`git show`, this clone) | 2026-12-12 | E5 rewritten-commit facts, E7 content check setup |
| S3 | `studies/own-fill12-burst-first-1210.md:4,189-193` (the landed file itself) | 2026-12-12 | E2/E3/E4 row presence, READY existence, branch name |
| S4 | `tests/test_own_fill12_journey_1210.py` + `test_own_fill12_latency_1210.py` (git24/git25 carriers) | 2026-12-11 | Row-id decode validation precedent (E1) |
| S5 | `studies/lander-wave-batching-1210.md` (git2) | 2026-12-11 | Wave-drain mechanism precedent for ranked rule 2 |
| S6 | `studies/burst-claim-waves-1210.md` (git11) | 2026-12-10 | Wave-evidence shape; brief-labelled discipline |
| S7 | Clone HEAD `73d19559f212` + 23-commit lander range (`git log --since/--until`) | 2026-12-12 | E7 HEAD identity, E9 committer span/order |
| S8 | `studies/own-r27-landing-1210.md` (git8, same cohort) | 2026-12-12 | Sibling landing-study shape; cohort cross-check |

Dated sources inside thresholds: S1–S8 = 8 (tool sources 2026-12-12/2026-12-11/2026-12-10,
inside 60 days of the 2026-12-12 study date per `tools/study_freshness_check.py`; the
same-zone subtractions above are proven math, any age, and are not counted).

## Ranked rules (first = do first)

1. **Classify the landed commit before reading any order from it.** Preserved (agent
   author time survives) vs lander-rewritten (fleet identity, equal author/committer
   times, 23 commits compressed into 54s on 2026-12-12, E5/E9): under a rewrite, commit
   order *is* drain order and says nothing about agent commit speed. One `git show -s`
   per landing settles which regime you are in; git24's row is rewritten, so its 15th
   position is a queue place, full stop.
2. **Publish the READY timestamp on the row — it is the one clock this landing lacks.**
   E4 is n/p, so READY→LANDED, the latency a leader actually manages, is unmeasurable
   for all 23 rows from clone evidence; only the 177–182s commit→hub drain lag (E9) is
   visible. A READY note carrying "READY <ISO time> by <seat>" costs nothing and closes
   the hole for the next cohort.
3. **Verify squash equivalence at a named level, never as a blanket claim.** Content level
   (E7: diff vs main empty, sole commit touching the file) is provable in-clone;
   patch-id level is not when the agent branch is unreachable (E3). State which level
   was checked; "verified squash" without a level is an assumption wearing a check's clothes.
4. **Scope every first-try claim to the evidence that can see a FIX.** E8 holds on
   brief cohort accounting + clone log (the only FIX seats named are git5/git14/git41);
   hub FIX notes outside the repo (E2) could refute it. Write "first-try on B+G
   evidence" until the hub note chain ships with the landing.
5. **Never read seat speed off burst position.** Git24 filed 3rd of its fill27 ten and
   landed 8th (offset +35s of a 55s wave); position inside a sub-minute drain is
   processing sequence. Rank seats on filed→LANDED totals (3453s here, stage table),
   with n and freeze attached — or not at all.

## First executable step

On the next burst this seat observes: for each landing, record one line — filing decode,
READY instant (ask the row note; rule 2), lander commit class (rule 1), hub LANDED —
then compute the commit→hub lag and check it against E9's 177–182s band. Check: the
readout reproduces this file's stage table (3272s + 181s = 3453s) from hub notes + clone
alone, with READY→LANDED filled rather than n/p.

## Risks

- Hub clocks (E6, E9 frame) are brief-supplied; only filing/committer clocks were
  re-measured in this clone. If a hub export contradicts a brief instant, E6/E8/E9
  must be re-issued, not patched silently.
- The agent's original commit and SEEN/READY instants are outside the clone (E2–E4);
  any future hub export that publishes them supersedes the n/p cells, not the G cells.
- Single cohort, n=23 flips but n=1 audited row in depth: rules 1–3 are mechanism
  readings of this drain, to be re-checked on the next rewritten-commit burst.

## FILES

studies/git24-fill12first-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-fill12first-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-fill12first-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212015027f9dc88`; tip sha on the row note (supervisor pushes).
One new file: `studies/git24-fill12first-landing-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.
