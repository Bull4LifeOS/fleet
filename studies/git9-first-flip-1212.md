# First flip of the 23-wave: git9's retry path to LANDED `6e1880cfd509` — 2026-12-12

Study date: 2026-12-12
Seat: git9 · Own row studied: `t_261211215248a03303` (SL-PLAN round 27) · Slug: `git9-first-flip-1212` · This row: `t_2612120150196967e6` (SL-GOAL fill21, cycle121)
Question: "your pre-READY BURST notes 2026-12-11T23:36-23:37Z — address retry path" for the
row LANDED `6e1880cfd509` at 2026-12-12 01:42:24Z, the FIRST flip of the 23-row wave.

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git9-first-flip-1212.md` is
  absent in this worktree and `git log --all --oneline -- studies/git9-first-flip-1212.md` is
  empty, so no other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12 01:49:57Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `73d1955` at 2026-12-12 01:52:47Z (G). The exact cycle121 freeze
  instant is not supplied — n/p, never filled in. Every count below is true only at its
  stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib `datetime` arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct this seat's own round-27 row as a stage table (filed → pre-READY
  BURST 2026-12-11 23:36–23:37Z → commit → LANDED 2026-12-12 01:42:24Z), verify the
  lander's sha `6e1880cfd509` in-clone instead of assuming squash equivalence, place
  "first flip" against the other 22 landings of the wave, and end with ranked fleet
  lessons (first = do first).
- BEST: keep the three clocks apart (row-id filing, lander commit, hub LANDED); prove
  landed-sha equivalence with `merge-base` + `--grep` over all refs; treat the BURST
  subtype as n/p where the clone cannot see it — the retry path is read from the door
  code that emits BURST notes, not invented for this row.
- DATA: filed 2026-12-11 21:52:48Z (G decode); BURST window 2026-12-11 23:36–23:37Z (B,
  brief only); commit `6e1880cfd509c6debd5c34ab36d7458404aedcf2` 2026-12-12 01:39:23Z,
  1 file +34 (G); LANDED 2026-12-12 01:42:24Z sha12 `6e1880cfd509` (B, matches G);
  wave = 23 commits 01:39:23Z–01:40:17Z (G) / 23 hub LANDED 01:42:24Z–01:43:19Z (B).
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per the
  precedent in the landed file itself and in sibling studies (see Sources S2/S4).
- PLAN: (1) evidence table with row ids + at-times; (2) verify squash equivalence
  in-clone; (3) stage table, recomputed; (4) wave-order test (commit order vs LANDED
  order, n=23); (5) retry-path reading from `burst/supervisor.py`; (6) ranked lessons;
  (7) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number labelled
  B, G or D with n stated; BURST subtype and READY instant stay n/p; `git status`
  shows only this one studies file; READY note carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/own-fill12-burst-first-1210.md` (git24) — owns the first-of-burst stage-table
  method and the "first tracks commit order" reading for a 5-row burst; this study
  re-tests that reading at n=23 on a different wave and adds the retry leg.
- `studies/same-seat-double-landing-1210.md` (git47) — owns same-seat double landings
  (git1/git2 in this wave are its two cases); their LANDED instants are used here only
  as wave-frame clocks, not re-analysed.
- `studies/overlap-row-landed-1210.md` (git45) — owns post-landing dedup accounting;
  cited for the stand-down/absence-check shape only.
- The landed file's own embedded STUDY note (`git show 6e1880cfd509:...C-restart-midturn...`,
  2026-12-12) — this seat's FIRST-GO note for the round-27 row itself; quoted as evidence
  that the pre-land attempt ran the door, not repeated here.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git9 round-27 row `t_261211215248a03303` | 2026-12-11 21:52:48Z | Filed (row-id decode `261211215248`, the house decode validated in S4). | G |
| E2 | git9 row, pre-READY BURST notes | 2026-12-11 23:36–23:37Z | BURST note(s) before READY (brief wording). Text, subtype and count are n/p in this clone — no hub export exists in-tree. | B |
| E3 | git9 commit `6e1880cfd509c6debd5c34ab36d7458404aedcf2` | 2026-12-12 01:39:23Z | Lander commit on fleet main, author `B4L Fleet`, message "SL-PLAN round 27 (areas C D): plan the next 20 rows (burst agent git9, row t_261211215248a03303)"; 1 file, +34 (`docs/next_rows/C-restart-midturn-wait-for-open-turn.md`); parent `6987594614b6` (git21). Git-clock time is 20:39:23-05:00 on 2026-12-11, i.e. 01:39:23Z on 2026-12-12. | G |
| E4 | git9 row LANDED | 2026-12-12 01:42:24Z | LANDED `6e1880cfd509` on fleet main by burst_lander; 1st of 23 hub flips, offset 0s. | B |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git merge-base --is-ancestor 6e1880cfd509 HEAD` = yes; `git log --all --grep=t_261211215248a03303` = exactly one commit (`6e1880c`); child is `98f054574295` (git49, 01:39:25Z). The brief sha12 is a real mainline ancestor, not a second copy. The pre-land seat-branch sha is n/p (branch not in local refs). | G |
| E6 | Wave frame (git clock) | 2026-12-12 01:39:23Z–01:40:17Z | 23 commits, span 54s; prior commit `6987594614b6` at 01:25:02Z, gap 861s before the wave. Cohort context (B): 3 further rows (git5/git14/git41) went FIX→todo, not landed. | G/B |
| E7 | Wave frame (hub clock) | 2026-12-12 01:42:24Z–01:43:19Z | 23 LANDED flips, span 55s, in the brief's allocation order git9 → git49 → git38 → git22 → git2 → git28 → git27 → git25 → git26 → git12 → git1 → git23 → git7 → git50 → git24 → git30 → git29 → git10 → git4 → git3 → git8 → git1 → git2. | B |
| E8 | File after landing | 2026-12-12 01:52:47Z | HEAD `73d1955` ("Feed: 1 planned briefs filed as board rows, 0 dropped") removes the landed C-restart file (+34 → −34 across the two commits); `docs/next_rows/` at HEAD holds only `README.md`. Absence at HEAD is consumption, not a failed landing. | G |
| E9 | READY instant for git9's row | n/p | The SEEN/READY hub notes and their instants are not in this clone; only the BURST window (E2, B) and LANDED (E4, B) exist. READY→LANDED latency therefore cannot be split from commit→LANDED below. | — |

## Stage table — git9 round-27 row, computed this run (D)

| Stage | From → to | Duration | Share of filed→LANDED |
|---|---|---|---|
| Filed → BURST window | 2026-12-11 21:52:48Z → 23:36:00Z (window start) | 6192s (6311s to window end bound) | ~45% |
| BURST window → lander commit | 23:36:00Z → 2026-12-12 01:39:23Z | 7403s (7284s from window-end bound) | ~54% |
| Lander commit → hub LANDED | 01:39:23Z → 01:42:24Z | 181s | ~1% |
| Filed → lander commit | 21:52:48Z → 01:39:23Z | 13595s | — |
| Filed → LANDED (total) | 21:52:48Z → 2026-12-12 01:42:24Z | 13776s | 100% |

The BURST→commit leg is clock time, not measured work time: it contains the retry
attempt(s), any door cooling, and the wait for the cohort drain window. Nothing in
this clone splits it further (see retry-path reading).

## Wave-order test — does first flip track commit order? (D, n=23)

Commit order (G, E6) and hub LANDED order (B, E7) agree seat for seat for all 23
rows. Commit→LANDED offsets (D, G commit clock minus B hub clock per row) run
177s–182s (n=23, median 180s); git9's 181s sits mid-range, not at the fast end.
The 54s git span and the 55s hub span differ by 1s. Readings:

1. **First flip = earliest lander commit, by 2s.** git9 committed at 01:39:23Z,
   git49 two seconds later at 01:39:25Z (G). First position is a drain-order fact
   about one pass, exactly as in the 5-row fill12 burst (S4) — now at n=23.
2. **First flip is not the shortest landing latency.** git9's 181s offset is
   mid-range (177s–182s); the fastest offset in the wave is 177s (git29). Crediting
   the head seat with speed would invert the evidence: every row waited out the
   same ~3-minute drain spacing.
3. **The drain is near-uniform.** Offsets spread only 5s across 23 rows (177s–182s,
   D). A lander that applies ready branches in commit order at ~2–3s spacing
   (hub gaps all 2s or 3s, D) produces exactly this signature; a per-row speed race
   would not.

## Retry-path reading — what the BURST window can and cannot prove

In-clone door code (`burst/supervisor.py`, measured this run): a run posts SEEN +
READY only after a committed, pushed branch passes pytest green (`:448-449`); every
other exit posts a BURST note first — brief-not-readable (`:386`), all-doors-cooling
(`:425`), no-change after the agent ran (`:437`), push failed (`:445`), or pushed
with RED tests (`:451`). A refused door cools 900s (`COOL_S`, `:215`) or 3h on a
hang (`HANG_COOL_S`, `:38`), and the chain moves to the next door in the same run
(`:418-421`).

- **Proven (B+G):** at least one BURST note precedes READY for this row, so this was
  not a clean first-attempt SEEN→READY path — one earlier run ended in a BURST exit.
  The successful attempt still passed the full gate, because the landed file carries
  its embedded STUDY note and the supervisor only posts READY on green pytest (S2).
- **Not proven:** which of the five BURST exits fired at 23:36–23:37Z, how many
  attempts ran, or what filled the 7284s–7403s BURST→commit leg. Door cooling
  (900s / 10800s) is a candidate component, not a measured one; the leg is also
  consistent with an ordinary later retry plus a wait for the 01:39Z drain window
  (861s quiet before the wave, G). No subtype is assigned here.
- **Refuted:** "first flip = first try, fastest seat". The head row needed a retry
  leg of ~2 hours and landed with a mid-range 181s drain offset. First position
  and first-try are independent facts, and this wave's head had only one of them.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill21 brief (git9 allocation) + leader probe it quotes | 2026-12-12 | E2 BURST window, E4/E7 hub LANDED order, freeze 01:49:57Z |
| S2 | Landed commit `6e1880cfd509` in this clone: `git show` (file + embedded STUDY note) | 2026-12-12 | E3/E5/E8 commit facts, squash-equivalence verdict |
| S3 | `burst/supervisor.py:386,418-451` (door chain, cooling, BURST exits) + `:38,215` (cool durations) | 2026-12-10 | Retry-path reading; last commit to the file 2026-12-10, inside threshold |
| S4 | `studies/own-fill12-burst-first-1210.md` (git24 first-of-burst study) | 2026-12-12 | Stage-table method, row-id decode, commit-order reading at n=5 |
| S5 | `studies/same-seat-double-landing-1210.md` (git47) | 2026-12-11 | Same-seat double-landing frame for git1/git2 rows in E7 |
| S6 | `studies/overlap-row-landed-1210.md` (git45) | 2026-12-12 | Stand-down/absence-check shape (Done-when 0) |
| S7 | Wave commits `6987594614b6..b2ce2e3a36b6` + feed commit `73d1955`, measured via `git log` this run | 2026-12-12 | E6 git span/order, E8 file consumption |
| S8 | `tests/test_exam_restart_midturn_loop.py` (pin test named in the landed brief) | 2026-12-10 | Landed row's gate context (S2 file DONE WHEN 5); last commit to the file 2026-12-10 |

Dated sources inside thresholds: S1–S8 = 8 (tool sources 2026-12-12 / 2026-12-11 / 2026-12-10,
inside 60 days of the 2026-12-12 study date per `tools/study_freshness_check.py`;
same-zone subtractions above are proven math, any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the BURST subtype + attempt count with the wave readout.** This audit's
   central leg (7284s–7403s, ~54% of filed→LANDED) cannot be attributed because the
   BURST text lives only on the hub (E2/E9 n/p). The supervisor already composes a
   distinct text per exit (`burst/supervisor.py:386,425,437,445,451`); one line per
   row in the wave readout — exit kind, doors tried, READY instant — closes the hole
   with no new instrumentation.
2. **Read first-flip as drain order: check commit order before crediting any seat.**
   At n=23 the LANDED order equals lander-commit order seat for seat, and the head
   offset (181s) is mid-range of 177s–182s. A first-flip report that prints no
   commit times credits speed where the clocks show queue position.
3. **Never call a head row "first try" on position alone.** git9 landed first after
   a pre-READY BURST window and a ~2h retry leg (D). Retry state and drain position
   are separate columns; merge them and the retro misranks the head seat.
4. **Verify landed shas in-clone before citing them.** Recipe used here: `git log
   --all --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes), `git show
   --stat` (1 file +34). The brief's sha12 matched a real ancestor (E5); had it been
   a squash copy, the grep/ancestor pair would have shown two commits or a non-ancestor.
5. **State freezes and n/p cells on every wave claim.** Hub clocks here are
   brief-supplied (B) and git clocks measured (G); the READY instant and cycle121
   freeze instant are n/p (E9). A wave table that hides which clock each cell came
   from manufactures a READY→LANDED latency this clone cannot support.

## First executable step

On the next burst this seat observes: write one readout line per row — filed (row
id), last BURST exit kind + time, READY instant, lander-commit time, LANDED time —
then apply lesson 2 (commit order vs LANDED order) before any per-seat comment.
Check: the readout reproduces this file's table from hub notes + `git log` alone
(git9: 13776s = 6192s + 7403s + 181s legs; order match n=23; offsets 177s–182s).

## Risks

- Hub clocks (BURST window, LANDED order/instants, probe freeze) are brief-supplied;
  only filed/commit/feed clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E2/E4/E7 and every D leg using them must be
  re-issued, not patched silently.
- The BURST→commit leg mixes retry attempts, possible door cooling and drain-window
  wait; no work-time claim is made from it. The subtype stays n/p until a hub
  export or wave readout supplies it (lesson 1).
- Single wave, n=23 landings but n=1 retry leg: lessons 2–3 rest on the order test
  (n=23) plus this head row's chain (n=1); re-check on the next drain window before
  treating the retry reading as settled.

## FILES

studies/git9-first-flip-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-first-flip-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git9-first-flip-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_2612120150196967e6`; tip sha on the row note (supervisor pushes).
One new file: `studies/git9-first-flip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
