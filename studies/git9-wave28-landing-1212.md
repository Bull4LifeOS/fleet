# Wave-28 landing of git9's fill20 study: `527657cf3ae7` at 2026-12-12 03:10:15Z — seat git9 audit

Study date: 2026-12-12
Seat: git9 · Own row studied: `t_2612120234488a3edf` (SL-GOAL fill20, cycle125) · Slug: `git9-wave28-landing-1212` · This row: `t_2612120316197bf26f` (SL-GOAL fill15, cycle130)
Question: common audit for this seat's landed row — note chain (claim/SEEN -> READY
at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
then >=5 dated sources + ranked fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git9-wave28-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git9-wave28-landing-1212.md`
  is empty, so no other row landed this file first. This seat does not stand down.
  Sibling fill15 rows for other seats have landed their own wave28 files on other
  branches (measured in `--all`, 2026-12-12; see lesson 2) — none is this seat's file.
- Freezes: brief freeze = leader probe 2026-12-12 03:16:09Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `a6574fd07902` at 2026-12-12 03:53:11Z (G). Counts below are
  true only at their stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib `datetime`/statistics arithmetic on the labelled inputs, recomputed
  this run. Missing hub clocks are written n/p (not published), never borrowed.
- Three-row chain warning (the trap in this chain, one level deeper than last wave):
  the landed file `studies/git9-wave27-landing-1212.md` *studies* row
  `t_2612120150196967e6` (git9's fill21 row, LANDED 2026-12-12 02:28:15Z), but it was
  *authored* by row `t_2612120234488a3edf`, which is the row audited here. One link
  further back, that subject row `t_2612120150196967e6` authored
  `studies/git9-first-flip-1212.md`, which studies row `t_261211215248a03303`
  (`studies/git9-wave27-landing-1212.md:19-24`, 2026-12-12). Same seat, three different
  rows in the chain; merging any two of them audits the wrong landing.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct this seat's fill20 row as a stage table (filed -> READY ->
  lander commit -> LANDED 2026-12-12 03:13:40Z), verify the landed sha in-clone
  instead of trusting the lander note, bound READY->LANDED latency and
  first-try/FIX status from what the clone can actually see, place git9 inside
  the 25-row wave, and end with ranked fleet lessons (first = do first).
- BEST: keep the three clocks apart (row-id filing, git commit, hub LANDED);
  prove landed-sha equivalence with `--grep` over all refs + `merge-base` +
  parent-chain continuity, selecting the landing-window hit when later audit
  commits also cite the subject row id; treat READY instant, seat-branch sha
  and any BURST/FIX subtype as n/p where the clone cannot see them.
- DATA: filed 2026-12-12 02:34:48Z (G decode); claim/SEEN/READY instants n/p
  (hub only, mechanism from `burst/supervisor.py:489-493`, 2026-12-12); lander
  commit `527657cf3ae74c3899659b6d944f5d0bf55d5e99` 2026-12-12 03:10:15Z,
  1 file +241 (G); LANDED 2026-12-12 03:13:40Z (B, fill15 allocation);
  wave = 25 commits 2026-12-12 03:09:23Z-03:11:07Z (G) / 25 hub flips
  2026-12-12 03:13:17Z-03:14:30Z (B). `tools/test_study_door.py` is absent in
  this checkout (`tools/` holds only `study_freshness_check.py`, 2026-12-10),
  so this note ships inside the deliverable, per the precedent in the landed
  file itself (`studies/git9-wave27-landing-1212.md:42-45`, 2026-12-12).
- PLAN: (1) evidence table with row ids + at-times; (2) verify squash
  equivalence in-clone; (3) stage table with READY bounds, recomputed;
  (4) wave-order + offset test (n=15 allocated, n=25 git); (5) ranked lessons;
  (6) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number
  labelled B, G or D with n stated; READY instant and FIX-round count stay n/p
  (bounded, never invented); `git status` shows only this one studies file;
  READY note carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git9-wave27-landing-1212.md` (2026-12-12) — this seat's fill20 study of
  its *earlier* row `t_2612120150196967e6`; owns that row's stage bounds and its
  n=20 wave-order test. Not re-audited here; only its author row (the subject
  row of this study), its landed commit and its clock-separation method carry over.
- `studies/git9-first-flip-1212.md` (2026-12-12) — the fill21 artifact studied by
  the file above; cited only for the three-row chain at the top and for the
  READY-line preservation convention. Its own row's audit is not repeated here.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git9 fill20 row `t_2612120234488a3edf` | 2026-12-12 02:34:48Z | Filed (row-id decode `261212023448`, the house decode validated in S3). | G |
| E2 | git9 row, claim/SEEN/READY hub notes | n/p in this clone | Claim, SEEN, READY instants and seat-branch sha are hub-only; no hub export exists in-tree (`.superleader/` is gitignored). Mechanism (S4): SEEN + READY are posted only after the branch is pushed and pytest exits 0 (`burst/supervisor.py:489-492`, 2026-12-12); every other exit posts a BURST note (`:468,480-481,493`). The landed file preserves its own READY line (`studies/git9-wave27-landing-1212.md:239`, 2026-12-12): branch `burst/t_2612120234488a3edf`, "tip sha on the row note". | G/B |
| E3 | git9 lander commit `527657cf3ae74c3899659b6d944f5d0bf55d5e99` | 2026-12-12 03:10:15Z | Lander commit on fleet main, author `B4L Fleet`, message "SL-GOAL study git9-wave27-landing-1212 [fill20] (burst agent git9, row t_2612120234488a3edf)"; 1 file, +241 (`studies/git9-wave27-landing-1212.md`); parent `d9e6e2137121` (git41, 2026-12-12 03:10:12Z). Git-clock time is 2026-12-11 22:10:15-05:00, i.e. 2026-12-12 03:10:15Z. | G |
| E4 | git9 row LANDED | 2026-12-12 03:13:40Z | Hub done_at from the fill15 allocation (B). The allocation supplies a position in the wave but no sha12 for git9, so E3 is verified independently in E5 rather than matched against a quoted sha. | B |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_2612120234488a3edf` = exactly one commit (`527657cf3ae7`); `git merge-base --is-ancestor 527657cf3ae7 HEAD` = yes; child is `8fa66e75d31a` (git6 plan, 2026-12-12 03:10:17Z); the 25-commit cohort (E6) is one continuous parent chain; `studies/git9-wave27-landing-1212.md` at HEAD `a6574fd07902` (2026-12-12 03:53:11Z) is byte-identical to the landed version (241 lines, empty diff). The pre-land seat-branch sha is n/p. | G |
| E6 | Wave frame (git clock) | 2026-12-12 03:09:23Z-03:11:07Z | 25 commits, span 104s, parent chain continuous; prior commit `a6c08562fa2b` at 2026-12-12 02:53:28Z, gap 955s before the wave; next commit after the wave at 2026-12-12 03:24:53Z, gap 826s after it. Cohort = the 15 fill15-allocated rows + 10 further rows (SL-PLAN round-29 plans, SL-X/SL-A/SL-C rows and further fill studies interleaved in the same drain pass). Gaps: 24 gaps, median 2.5s, max 14s (git18 `e9545e9c2a6d` -> git20 `9ff8ba54a736`); the first gap is 10s and the second-largest early gap is 13s (git1 -> git16). Git9 is position 10 of 25 in git order. | G/D |
| E7 | Wave frame (hub clock) | 2026-12-12 03:13:17Z-03:14:30Z | Brief (B): 25 rows flipped in 73s. Allocated subset independently (D on B times): 15 flips, hub span 71s (first git11 at 03:13:17Z, last git47 at 03:14:28Z). Allocated hub order: git11 -> git16 -> git18 -> git20 -> git41 -> git9 -> git12 -> git44 -> git10 -> git42 -> git45 -> git19 -> git48 -> git17 -> git47. Hub instants for the 10 non-allocated rows are n/p in this brief, so the full-25 hub order is not testable from this brief. | B/D |
| E8 | Other open rows at brief freeze | 2026-12-12 03:16:09Z | Brief (B): ~35 READY rows still await verdicts (READYs 2026-12-12 03:01-03:11Z) — none enumerated by seat in the brief, so no seat-level claim is made from this list; Fill3 rows (git3/git4/git6) claimed-stuck on brief-404 mirror lag, not touched; git15 row PAUSED/FIX `t_261212021054a428f4` claimed by engine_helper2, evidence only; HELP-blocked 7 still blocked (for git41: its blocked row is separate from its landed round-2 recovery row in this wave). The probe records OPEN=0 for the fifteen fill15 seats including git9, i.e. no open row for this seat at 2026-12-12 03:16:09Z (B). | B |
| E9 | READY instant + FIX rounds for git9's row | n/p | No READY instant, BURST/FIX note or round count for `t_2612120234488a3edf` exists in this clone (repo grep hits only the landed file's author line `:4` and its READY branch `:239`, both 2026-12-12). First-try therefore cannot be asserted; only bounds are possible (stage table). This is the third consecutive git9 audit (S3 chain) in which this cell is n/p. | — |

## Stage table — git9 fill20 row, computed this run (D)

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12 02:34:48Z -> 03:10:15Z | 2127s | 91.2% |
| Lander commit -> hub LANDED | 03:10:15Z -> 03:13:40Z | 205s | 8.8% |
| Filed -> LANDED (total) | 02:34:48Z -> 03:13:40Z | 2332s | 100% |
| READY -> LANDED (bounds only) | READY is before the lander commit (S4 mechanism) and after filing | 205s < latency < 2332s | — |
| Filed -> READY (bounds only) | filed -> READY instant n/p (E9) | 0s < leg < 2127s | — |

The filed->commit leg is clock time, not measured work time: it contains the
seat's run(s), any door cooling, and the wait for the 03:09Z drain window
(955s quiet before the wave, G). It cannot be split further from this clone.

## First-try or FIX-rounds — what the clone proves and what it does not

- **Proven (G+B):** exactly one landed commit exists for this row (E5), adding
  exactly one file (E3), and the landed file contains no FIX text — its READY
  section is a clean branch/tip-sha line (E2). The successful attempt passed
  the full gate, because the supervisor posts READY only on pushed + green
  pytest (S4).
- **Not proven:** that there were no earlier BURST attempts, door refusals or
  FIX rounds on the hub. Those notes would live only on the hub (E2/E9); the
  absence of a second commit proves at most one *landing*, not one *attempt*.
  No first-try claim is made for git9 in this wave — for the third consecutive
  git9 audit in a row.
- **Refuted:** "READY->LANDED = commit->LANDED (205s)". READY precedes the
  lander squash commit, so 205s is a lower bound on READY->LANDED latency,
  and the true latency is unmeasurable in-clone without the hub READY instant.

## Wave-order test — does hub order track git order? (D, n=15 allocated)

Allocated git order and allocated hub order (E6/E7) agree seat for seat for
all 15 rows: git11 -> git16 -> git18 -> git20 -> git41 -> git9 -> git12 ->
git44 -> git10 -> git42 -> git45 -> git19 -> git48 -> git17 -> git47.
Git9 is position 6 of 15 allocated on both clocks, and position 10 of 25 in
the full git cohort (E6) — the difference is exactly the 4 non-allocated
commits interleaved before it in git order (positions 2, 3, 5, 6 of the
full cohort). Commit->LANDED offsets (D, B hub minus G git per row) run
201-234s (n=15, median 212s, mean 211.3s); git9's 205s sits low in the band
(only 201s git17, 201s git48 and 203s git47 below it; git19 tied at 205s).
The one wide offset is the wave head: git11 at 234s, whose commit is followed
by the cohort's 10s + 13s early gaps before the next allocated commits land
in git order. Readings:

1. **Position is drain order, not seat speed.** At n=15 the hub flip order
   equals lander-commit order seat for seat, as at n=20 in the predecessor
   wave (S3) and n=23 in the wave before it. Git9's position (6/15 allocated,
   10/25 full) is queue position in one drain pass, not a per-seat pace signal.
2. **The two clocks must not be merged, and their spans differ.** The git
   cohort spans 104s (03:09:23Z-03:11:07Z, G) while the hub flips span 73s
   (03:13:17Z-03:14:30Z, B): the board flip pass compresses the lander pass by
   31s. Every allocated offset nevertheless sits in a 201-217s band except the
   head row (234s), so hub done_at measures a near-constant post-commit
   processing delay (~3.5 minutes), not per-seat work. Borrowing one clock
   for the other would manufacture a "slow head" (git11) that is really the
   cohort's early git gaps.
3. **A tight offset band is the drain signature.** Excluding the head row,
   offsets span only 201-217s (n=14 allocated); every row waited out roughly
   the same post-commit processing. Crediting git17/git48 (201s) or git9
   (205s) with individual speed inside a 16s band would invert the evidence.

## Other open rows at freeze (brief-supplied, B — E8)

Cited here so this audit's freeze is complete, not re-analysed: ~35 READY rows
await verdicts (READYs 2026-12-12 03:01-03:11Z, no seat enumeration in the
brief — for git9 the operative freeze fact is the probe's OPEN=0 for this seat
at 2026-12-12 03:16:09Z); Fill3 rows (git3/git4/git6) claimed-stuck on
brief-404 mirror lag are not touched by this audit; git15's PAUSED/FIX row
`t_261212021054a428f4` (claimed by engine_helper2 after a pause was applied)
is evidence only; the 7 HELP-blocked rows remain blocked as separate rows
from the same seats' landed rows — for git41 in particular its blocked row is
distinct from its landed round-2 recovery row `t_261212022438ed1223` in this
wave. For git9 there is no such blocked/READY split at freeze beyond the
author/subject chain split at the top.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill15 brief (git9 allocation) + leader probe it quotes (OPEN=0, 2026-12-12 03:16:09Z) | 2026-12-12 | E4 LANDED instant, E7 hub order/span, E8 freeze + other open rows |
| S2 | Landed commit `527657cf3ae7` in this clone: `git show` / `git log` / `merge-base` this run | 2026-12-12 | E3/E5/E6 commit facts, squash-equivalence verdict, cohort structure |
| S3 | `studies/git9-wave27-landing-1212.md` (the landed artifact itself, +241 lines) | 2026-12-12 | Author/subject chain (top, E2), READY-line preservation, predecessor clock method and n/p precedent (E9) |
| S4 | `burst/supervisor.py:468,480-481,489-493` (BURST exits, SEEN/READY only on pushed + green pytest); last commit to the file 2026-12-12 (03:33:12Z) | 2026-12-12 | E2/E9 mechanism, READY->LANDED bounds; line numbers shifted from the predecessor's 2026-12-10 citation (S3) |
| S5 | `studies/git9-first-flip-1212.md` (landed 2026-12-12 02:24:40Z, commit `ac98029e36c6`) | 2026-12-12 | Three-row chain at the top; first of the three consecutive n/p audits (E9) |
| S6 | Cohort commits `e056b193b345..355727ad1f54` measured via `git log` this run | 2026-12-12 | E6 git span/order/gaps, 955s pre-wave quiet, 826s post-wave gap |
| S7 | `tools/study_freshness_check.py` (60d / 2y staleness rule) + absence of `tools/test_study_door.py` in `tools/` | 2026-12-10 | FIRST-GO note placement, dated-source thresholds for this file |
| S8 | Sibling wave28 landing commits visible in `--all` this run (e.g. git18 `094b7f5175cc` 2026-12-12 04:02:26Z, git44 `c7dbc6d11a9f` 2026-12-12 04:03:10Z, git48 `5e26116f011f` 2026-12-12 03:59:56Z) | 2026-12-12 | Lesson 2: later audit commits cite subject row ids, so `--grep` returns 2 hits for git18/git44/git48 subjects (G, not ancestors of HEAD freeze `a6574fd07902`) |

Dated sources inside thresholds: S1-S8 = 8 (latest-change dates 2026-12-12 /
2026-12-10, inside 60 days of the 2026-12-12 study date per
`tools/study_freshness_check.py:2-9`, 2026-12-10; same-zone subtractions
above are proven math, any age, and are not counted as sources).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any BURST/FIX round count) with every wave
   readout — this is now the third consecutive wave with the same hole.** This
   audit's central latency, READY->LANDED, can again only be bounded
   (205s < latency < 2332s, D) and first-try vs FIX-rounds again stays n/p
   (E9), because the hub notes the supervisor already composes
   (`burst/supervisor.py:468,480-481,489-493`, 2026-12-12) never reach the
   clone. The predecessor wave raised exactly this as lesson 1 (S3) and the
   wave before it found the same hole (S5): three git9 audits, three bound-only
   latencies. One line per row — READY instant, attempt/FIX count,
   lander-commit time, LANDED time — closes it with no new instrumentation.
   Until the readout ships, every future landing audit will repeat this
   paragraph verbatim.
2. **Select the landing-window hit when a later audit cites the subject row
   id.** In this wave, `--grep=<subject row>` returns 2 hits for git18, git44
   and git48 (S8): the fill15 wave28 audits for those seats cite their subject
   row in their own commit messages at 2026-12-12 03:59:56Z-04:03:10Z. Picking
   the newest hit yields commit->LANDED offsets of -2736s to -2950s (D) —
   negative latencies that are really the next wave grading the last one.
   The recipe that works here: take the hit inside the wave's git window
   (03:09:23Z-03:11:07Z, G), then confirm `--grep` count, `merge-base`,
   `git show --stat` (1 file) and byte-identity at HEAD (E5). Git9's own row
   still returns exactly 1 hit only because this very study has not landed yet.
3. **Print git-clock and hub-clock times in separate columns; never merge
   them, and report both spans.** This wave's git cohort spans 104s while its
   hub flips span 73s (E6/E7, G/B) — a 31s compression that a merged clock
   would read as tail-seat speed. Offsets (201-234s, n=15, median 212s) are a
   post-commit processing delay, with the single wide value at the wave head
   (git11, 234s) explained by the cohort's own early git gaps, not by the seat.
4. **Label author row and subject row separately on every self-study — now
   three rows deep for this seat.** The landed file studies
   `t_2612120150196967e6` but was authored by `t_2612120234488a3edf` (S3), and
   this study audits that author row under a third id, `t_2612120316197bf26f`.
   Merging any two makes the next audit chase the wrong landing (02:28:15Z
   `ac98029e36c6` or 03:13:40Z `527657cf3ae7`). Two row ids on line 1 cost
   nothing and prevent a whole wrong-chain audit.
5. **Read landing position as drain order, and state freezes + n/p cells on
   every wave claim.** Hub order equals git order 15/15 allocated (D) and
   non-head offsets sit in a 201-217s band (n=14), so position carries no
   per-seat speed signal. Hub cells here are brief-supplied (B) at the
   2026-12-12 03:16:09Z probe freeze while git cells are measured (G) at the
   2026-12-12 03:53:11Z HEAD freeze; a table that hides which clock and freeze
   each cell came from manufactures latencies this clone cannot support.

## First executable step

On the next burst this seat observes: write one readout line per row —
filed (row id), READY instant + attempt/FIX count, lander-commit time,
LANDED time — then apply lesson 3 (two clocks, separate columns) and lesson 2
(landing-window hit selection) before any per-seat comment. Check: the readout
reproduces this file's table from hub notes + `git log` alone (git9: 2332s =
2127s + 205s legs; order match n=15; offsets 201-234s, median 212s; git spans
104s vs hub spans 73s).

## Risks

- Hub clocks (LANDED instants/order, probe freeze, other-open-rows lists) are
  brief-supplied (B); only filed/commit/cohort clocks were re-measured in this
  clone. If a hub export contradicts a brief instant, E4/E7/E8 and every D leg
  using them must be re-issued, not patched silently.
- The filed->commit leg (2127s) mixes seat run(s), possible door cooling and
  drain-window wait; no work-time or first-try claim is made from it.
  Attempt/FIX status stays n/p until a hub export or wave readout supplies it
  (lesson 1) — now outstanding across three consecutive git9 audits (S3/S5/E9).
- Single wave: order test n=15 allocated / n=25 git, but only n=1 retry-leg
  reading (this row's bounds). The 10 non-allocated cohort rows have no hub
  instants in this brief, so the full-25 hub-order test remains unrun;
  re-check on the next drain window before treating lesson 3 as settled.
- The `--grep` ambiguity in lesson 2 will worsen as more wave28 audits land:
  once this study lands, git9's subject row will also return 2 hits. Any
  future counting script must filter by the landing window, not by recency.

## FILES

studies/git9-wave28-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave28-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git9-wave28-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_2612120316197bf26f`; tip sha on the row note (supervisor pushes).
One new file: `studies/git9-wave28-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
