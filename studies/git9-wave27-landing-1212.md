# Wave-27 landing of git9's fill21 study: `ac98029e36c6` at 2026-12-12 02:28:15Z — seat git9 audit

Study date: 2026-12-12
Seat: git9 · Own row studied: `t_2612120150196967e6` (SL-GOAL fill21, cycle121) · Slug: `git9-wave27-landing-1212` · This row: `t_2612120234488a3edf` (SL-GOAL fill20, cycle125)
Question: common audit for this seat's landed row — note chain (claim/SEEN -> READY
at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
then >=5 dated sources + ranked fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git9-wave27-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git9-wave27-landing-1212.md`
  is empty, so no other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12 02:34:33Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `a6c08562fa2b` at 2026-12-12 02:53:28Z (G). Counts below are
  true only at their stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib `datetime`/statistics arithmetic on the labelled inputs, recomputed
  this run. Missing hub clocks are written n/p (not published), never borrowed.
- Author-row vs subject-row warning (the trap in this chain): the landed file
  `studies/git9-first-flip-1212.md` *studies* row `t_261211215248a03303` (git9's
  SL-PLAN round-27 row, LANDED `6e1880cfd509` at 2026-12-12 01:42:24Z, 2026-12-12),
  but it was *authored* by row `t_2612120150196967e6`, which is the row audited
  here. Same seat, two different rows; the predecessor file itself keeps them
  apart (`studies/git9-first-flip-1212.md:4`, 2026-12-12).

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct this seat's fill21 row as a stage table (filed -> READY ->
  lander commit -> LANDED 2026-12-12 02:28:15Z), verify the landed sha in-clone
  instead of trusting the lander note, bound READY->LANDED latency and
  first-try/FIX status from what the clone can actually see, place git9 inside
  the 25-row wave, and end with ranked fleet lessons (first = do first).
- BEST: keep the three clocks apart (row-id filing, git commit, hub LANDED);
  prove landed-sha equivalence with `--grep` over all refs + `merge-base` +
  parent-chain continuity; treat READY instant, seat-branch sha and any
  BURST/FIX subtype as n/p where the clone cannot see them.
- DATA: filed 2026-12-12 01:50:19Z (G decode); claim/SEEN/READY instants n/p
  (hub only, mechanism from `burst/supervisor.py:447-451`, 2026-12-10); lander
  commit `ac98029e36c6fbae1961849de38dcf93a553f5f8` 2026-12-12 02:24:40Z,
  1 file +207 (G); LANDED 2026-12-12 02:28:15Z (B, fill20 allocation);
  wave = 25 commits 2026-12-12 02:24:12Z-02:25:20Z (G) / 25 hub flips
  2026-12-12 02:27:41Z-02:28:38Z (B). `tools/test_study_door.py` is absent in
  this checkout (`tools/` holds only `study_freshness_check.py`, 2026-12-10),
  so this note ships inside the deliverable, per the precedent in the landed
  file itself (`studies/git9-first-flip-1212.md:20`, 2026-12-12).
- PLAN: (1) evidence table with row ids + at-times; (2) verify squash
  equivalence in-clone; (3) stage table with READY bounds, recomputed;
  (4) wave-order + offset test (n=20 allocated, n=25 git); (5) ranked lessons;
  (6) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number
  labelled B, G or D with n stated; READY instant and FIX-round count stay n/p
  (bounded, never invented); `git status` shows only this one studies file;
  READY note carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git9-first-flip-1212.md` (2026-12-12) — this seat's fill21 study of
  its *earlier* row `t_261211215248a03303`; owns that row's BURST-window and
  first-flip order test (n=23). Not re-audited here; only its author row,
  its landed commit and its clock-separation method carry over.
- `studies/git8-r27-landing-1212.md` (2026-12-12) and
  `studies/git10-planr27-landing-1212.md` (2026-12-12) — same-cohort sibling
  audits of rows landed minutes-or-seconds away in the same 25-commit wave;
  cited for cohort frame and squash-verification shape only, their own rows
  are not re-audited here.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git9 fill21 row `t_2612120150196967e6` | 2026-12-12 01:50:19Z | Filed (row-id decode `261212015019`, the house decode validated in S3). | G |
| E2 | git9 row, claim/SEEN/READY hub notes | n/p in this clone | Claim, SEEN, READY instants and seat-branch sha are hub-only; no hub export exists in-tree (`.superleader/` is gitignored). Mechanism (S4): SEEN + READY are posted only after the branch is pushed and pytest exits 0 (`burst/supervisor.py:447-450`, 2026-12-10); every other exit posts a BURST note (`:386,425,437,445,451`). The landed file preserves its own READY line (`studies/git9-first-flip-1212.md:205`, 2026-12-12): branch `burst/t_2612120150196967e6`, "tip sha on the row note". | G/B |
| E3 | git9 lander commit `ac98029e36c6fbae1961849de38dcf93a553f5f8` | 2026-12-12 02:24:40Z | Lander commit on fleet main, author `B4L Fleet`, message "SL-GOAL study git9-first-flip-1212 [fill21] (burst agent git9, row t_2612120150196967e6)"; 1 file, +207 (`studies/git9-first-flip-1212.md`); parent `0a3208707783` (git26, 2026-12-12 02:24:38Z). Git-clock time is 2026-12-11 21:24:40-05:00, i.e. 2026-12-12 02:24:40Z. | G |
| E4 | git9 row LANDED | 2026-12-12 02:28:15Z | Hub done_at from the fill20 allocation (B). The allocation supplies no sha12 for git9, so E3 is verified independently in E5 rather than matched against a quoted sha. | B |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_2612120150196967e6` = exactly one commit (`ac98029e36c6`); `git merge-base --is-ancestor ac98029e36c6 HEAD` = yes; child is `1868a780efce` (git22, 2026-12-12 02:24:42Z); the 25-commit cohort (E6) is one continuous parent chain; `studies/git9-first-flip-1212.md` at HEAD `a6c08562fa2b` is byte-identical to the landed version (207 lines, empty diff). The pre-land seat-branch sha is n/p. | G |
| E6 | Wave frame (git clock) | 2026-12-12 02:24:12Z-02:25:20Z | 25 commits, span 68s, parent chain continuous; prior commit `02e686ebcb7e` at 2026-12-12 02:10:27Z, gap 825s before the wave. Cohort = 20 fill20-allocated studies + git1-double (`t_26121201500828dac8`, position 23) + 4 SL-PLAN round-28 plans (git4 position 5, git3 position 8, git6 position 12, git5 position 22). Gaps: 24 gaps, median 2s; the only gap >3s is 19s between git23 (`e3dd4d088167`, 02:24:52Z) and git8 (`41b12d78b3f4`, 02:25:11Z). | G |
| E7 | Wave frame (hub clock) | 2026-12-12 02:27:41Z-02:28:38Z | Brief (B): 25 rows flipped in 57s. Allocated subset independently (D on B times): 20 flips, same 57s span (first git13 and last git2 are both allocated), hub gaps 2-6s (n=19). Allocated hub order: git13 -> git21 -> git19 -> git28 -> git12 -> git39 -> git40 -> git31 -> git10 -> git24 -> git26 -> git9 -> git22 -> git29 -> git25 -> git27 -> git23 -> git8 -> git30 -> git2. Hub instants for the 4 plans + git1 are n/p, so the full-25 hub order is not testable from this brief. | B/D |
| E8 | Other open rows at brief freeze | 2026-12-12 02:34:33Z | Brief (B): 5 READY rows await verdicts (git1/git3/git4/git5/git6, READYs 2026-12-12 02:11-02:14Z; git5 is the round-2 FIX recovery); Fill24 has 23 rows todo unclaimed; git15 row PAUSED/FIX `t_261212021054a428f4` (engine DECIDED, evidence only); HELP-blocked 7 (git13/21/28/29/41/5/6) are separate rows from the landed ones below. Git9 appears in neither the READY-awaiting nor the blocked list at this freeze — its fill21 row had already landed (E4). | B |
| E9 | READY instant + FIX rounds for git9's row | n/p | No READY instant, BURST/FIX note or round count for `t_2612120150196967e6` exists in this clone (repo grep hits only the landed file's author line and READY section, 2026-12-12). First-try therefore cannot be asserted; only bounds are possible (stage table). | — |

## Stage table — git9 fill21 row, computed this run (D)

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12 01:50:19Z -> 02:24:40Z | 2061s | 90.6% |
| Lander commit -> hub LANDED | 02:24:40Z -> 02:28:15Z | 215s | 9.4% |
| Filed -> LANDED (total) | 01:50:19Z -> 02:28:15Z | 2276s | 100% |
| READY -> LANDED (bounds only) | READY is before the lander commit (S4 mechanism) and after filing | 215s < latency < 2276s | — |
| Filed -> READY (bounds only) | filed -> READY instant n/p (E9) | 0s < leg < 2061s | — |

The filed->commit leg is clock time, not measured work time: it contains the
seat's run(s), any door cooling, and the wait for the 02:24Z drain window
(825s quiet before the wave, G). It cannot be split further from this clone.

## First-try or FIX-rounds — what the clone proves and what it does not

- **Proven (G+B):** exactly one landed commit exists for this row (E5), adding
  exactly one file (E3), and the landed file contains no FIX text — its READY
  section is a clean branch/tip-sha line (E2). The successful attempt passed
  the full gate, because the supervisor posts READY only on pushed + green
  pytest (S4).
- **Not proven:** that there were no earlier BURST attempts, door refusals or
  FIX rounds on the hub. Those notes would live only on the hub (E2/E9); the
  absence of a second commit proves at most one *landing*, not one *attempt*.
  No first-try claim is made for git9 in this wave.
- **Refuted:** "READY->LANDED = commit->LANDED (215s)". READY precedes the
  lander squash commit, so 215s is a lower bound on READY->LANDED latency,
  and the true latency is unmeasurable in-clone without the hub READY instant.

## Wave-order test — does hub order track git order? (D, n=20 allocated)

Allocated git order and allocated hub order (E6/E7) agree seat for seat for
all 20 rows. Git9 is git position 15 of 25, but allocated-hub position 12 of
20 — the difference is exactly the 3 SL-PLAN commits interleaved before it
in git order (positions 5, 8, 12), which fill20 does not allocate. Commit->
LANDED offsets (D, B hub minus G git per row) run 198-217s (n=20, median
212s, mean 210.6s); git9's 215s is joint-4th slowest (217s, 217s, 216s above;
tied at 215s with git22 and git29). Readings:

1. **Position is drain order, not seat speed.** At n=20 the hub flip order
   equals lander-commit order seat for seat, as at n=23 in the predecessor
   wave (S3). Git9's mid-wave position (12/20 allocated) is queue position in
   one drain pass, not a per-seat pace signal.
2. **The two clocks must not be merged.** The single 19s git pause
   (git23 -> git8, E6) collapses to a 2s hub gap (2026-12-12 02:28:28Z ->
   02:28:30Z, B), and the post-pause offsets drop to 198-199s (git8, git30,
   git2) against 209-217s before it. Spread of offsets (19s) is exactly the
   size of that one git pause: hub done_at measures board-flip processing
   after the push, git time measures the lander pass. One clock borrowed for
   the other manufactures a "fast tail" that is really a pause.
3. **A tight offset band is the drain signature.** Pre-pause offsets span
   only 209-217s (n=17 allocated); every row waited out the same ~3.5-minute
   post-commit processing. Crediting git9 (215s) or git13 (209s) with
   individual speed inside a 9s band would invert the evidence.

## Other open rows at freeze (brief-supplied, B — E8)

Cited here so this audit's freeze is complete, not re-analysed: 5 READY rows
await verdicts (git1/git3/git4/git5/git6, READYs 2026-12-12 02:11-02:14Z,
git5 = round-2 FIX recovery — none of them is this seat's row); Fill24's 23
todo-unclaimed rows are the reason fill20 seats must not duplicate them;
git15's PAUSED/FIX row `t_261212021054a428f4` is evidence only (engine
DECIDED); the 7 HELP-blocked rows (git13/21/28/29/41/5/6) are separate rows
from the same seats' landed rows in this wave — for git9 there is no such
blocked/READY row at freeze, so no seat-vs-row split is needed here beyond
the author/subject split at the top.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill20 brief (git9 allocation) + leader probe it quotes (OPEN=0) | 2026-12-12 | E4 LANDED instant, E7 hub order/span, E8 freeze + other open rows |
| S2 | Landed commit `ac98029e36c6` in this clone: `git show` / `git log` / `merge-base` this run | 2026-12-12 | E3/E5/E6 commit facts, squash-equivalence verdict, cohort structure |
| S3 | `studies/git9-first-flip-1212.md` (the landed artifact itself, +207 lines) | 2026-12-12 | Author/subject row split (E2), READY-line preservation, predecessor clock method |
| S4 | `burst/supervisor.py:386,425,437,445-451` (BURST exits, SEEN/READY only on pushed + green pytest) | 2026-12-10 | E2/E9 mechanism, READY->LANDED bounds; last commit to the file 2026-12-10 |
| S5 | `studies/git8-r27-landing-1212.md` (sibling cohort audit, git pos 21) | 2026-12-12 | Cohort frame, post-pause position of git8 in E6/E7 |
| S6 | `studies/git10-planr27-landing-1212.md` (sibling cohort audit, git pos 11) | 2026-12-12 | Cohort frame, allocated order cross-check |
| S7 | Cohort commits `02e686ebcb7e..e89b71a9dc28` measured via `git log` this run | 2026-12-12 | E6 git span/order/gaps, pre-wave 825s quiet |
| S8 | `tools/study_freshness_check.py` (60d / 2y staleness rule) + absence of `tools/test_study_door.py` in `tools/` | 2026-12-10 | FIRST-GO note placement, dated-source thresholds for this file |

Dated sources inside thresholds: S1-S8 = 8 (latest-change dates 2026-12-12 /
2026-12-10, inside 60 days of the 2026-12-12 study date per
`tools/study_freshness_check.py:2-9`, 2026-12-10; same-zone subtractions
above are proven math, any age, and are not counted as sources).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any BURST/FIX round count) with every wave
   readout.** This audit's central latency, READY->LANDED, can only be
   bounded (215s < latency < 2276s, D) and first-try vs FIX-rounds stays n/p
   (E9), because the hub notes the supervisor already composes
   (`burst/supervisor.py:386,425,437,445-451`, 2026-12-10) never reach the
   clone. One line per row — READY instant, attempt/FIX count, lander-commit
   time, LANDED time — closes the hole with no new instrumentation. The
   predecessor wave found the same hole (S3 lesson 1); it is still open.
2. **Print git-clock and hub-clock times in separate columns; never merge
   them.** The 19s git pause at git23 -> git8 vanishes on the hub clock (2s),
   moving post-pause offsets by ~19s (E6/E7, D). A merged clock would credit
   the tail seats with speed and blame the head seats for a lander pause
   neither caused.
3. **Verify landed shas in-clone before citing them — especially when the
   brief quotes none.** Recipe used here: `git log --all --grep=<row>`
   (exactly one hit), `merge-base --is-ancestor` (yes), `git show --stat`
   (1 file +207), parent-chain continuity over the cohort, landed file
   byte-identical at HEAD (E5). The fill20 allocation gave git9's done_at
   but no sha12 (E4); the recipe, not the note text, is what proved
   `ac98029e36c6`.
4. **Label author row and subject row separately on every self-study.** The
   landed file studies `t_261211215248a03303` but was authored by
   `t_2612120150196967e6` (S3); merging the two rows makes the next audit
   chase the wrong landing (01:42:24Z `6e1880cfd509` instead of 02:28:15Z
   `ac98029e36c6`). Two row ids on line 1 cost nothing and prevent a whole
   wrong-chain audit.
5. **Read landing position as drain order, and state freezes + n/p cells on
   every wave claim.** Hub order equals git order 20/20 (D) and offsets sit
   in a 209-217s pre-pause band (n=17), so position carries no per-seat speed
   signal. Hub cells here are brief-supplied (B) at the 2026-12-12 02:34:33Z
   probe freeze while git cells are measured (G) at the 2026-12-12 02:53:28Z
   HEAD freeze; a table that hides which clock and freeze each cell came
   from manufactures latencies this clone cannot support.

## First executable step

On the next burst this seat observes: write one readout line per row —
filed (row id), READY instant + attempt/FIX count, lander-commit time,
LANDED time — then apply lesson 2 (two clocks, separate columns) before any
per-seat comment. Check: the readout reproduces this file's table from hub
notes + `git log` alone (git9: 2276s = 2061s + 215s legs; order match n=20;
offsets 198-217s, median 212s).

## Risks

- Hub clocks (LANDED instants/order, probe freeze, other-open-rows lists)
  are brief-supplied (B); only filed/commit/cohort clocks were re-measured
  in this clone. If a hub export contradicts a brief instant, E4/E7/E8 and
  every D leg using them must be re-issued, not patched silently.
- The filed->commit leg (2061s) mixes seat run(s), possible door cooling
  and drain-window wait; no work-time or first-try claim is made from it.
  Attempt/FIX status stays n/p until a hub export or wave readout supplies
  it (lesson 1).
- Single wave: order test n=20 allocated / n=25 git, but only n=1 retry-leg
  reading (this row's bounds). The 4 plan commits + git1 have no hub instants
  in this brief, so the full-25 hub-order test remains unrun; re-check on
  the next drain window before treating lesson 2 as settled.

## FILES

studies/git9-wave27-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave27-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git9-wave27-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_2612120234488a3edf`; tip sha on the row note (supervisor pushes).
One new file: `studies/git9-wave27-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
