# Wave-33 landing of git9's fill15 study: `04e1ca78de24` at 2026-12-12 04:39:35Z — seat git9 audit, last flip

Study date: 2026-12-12
Seat: git9 · Own row studied: `t_2612120316197bf26f` (SL-GOAL fill15, cycle130,
done 2026-12-12 04:41:45Z, last flip of the window) · Slug:
`git9-wave33-landing-1212` · This row: `t_261212044808bd5163` (SL-GOAL fill11,
cycle140 replacements)
Question: common audit for this seat's just-landed row — note chain
(claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
(first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git9-wave33-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git9-wave33-landing-1212.md`
  is empty (measured 2026-12-12 05:07:02Z, red CHECK `grep` exit 2 file-not-found),
  so no other row landed this file first — not even on fetched refs past HEAD
  (wave31/wave32 landings at 2026-12-12 05:01-05:04Z are in `--all` this run).
  This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12 04:47:46Z (OPEN=0 for this
  seat, B); clone HEAD freeze = `f4ea304727ec` at 2026-12-12 04:53:05Z (G,
  `2026-12-11T23:53:05-05:00`); audit freeze = 2026-12-12 05:07:02Z (G,
  `date -u` this run). Counts below are true only at their stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is
  claimed); **G** = measured in this clone this run (`git show` / `git log` /
  row-id decode); **D** = stdlib `datetime`/statistics arithmetic on the
  labelled inputs, recomputed this run. Missing hub clocks are written n/p
  (not published), never borrowed.
- Four-row chain warning (one level deeper than the wave28 audit): the landed
  file `studies/git9-wave28-landing-1212.md` *studies* row
  `t_2612120234488a3edf` (git9 fill20, LANDED 2026-12-12 03:13:40Z) but was
  *authored* by `t_2612120316197bf26f`, the row audited here. Behind it,
  `studies/git9-wave27-landing-1212.md` studies `t_2612120150196967e6` and was
  authored by `t_2612120234488a3edf` (`studies/git9-wave27-landing-1212.md:4`,
  2026-12-12); behind that, `studies/git9-first-flip-1212.md` studies
  `t_261211215248a03303` and was authored by `t_2612120150196967e6`
  (`studies/git9-wave27-landing-1212.md:19-24`, 2026-12-12). Same seat, four
  different rows; merging any two audits the wrong landing.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct this seat's fill15 row as a stage table (filed -> BURST/
  mirror -> READY -> lander commit -> LANDED 2026-12-12 04:41:45Z), verify the
  landed sha in-clone instead of trusting the lander note, bound READY->LANDED
  latency and first-try/FIX status from what the clone and brief can actually
  see, place git9 inside the 11-row wave33 window, and end with ranked fleet
  lessons (first = do first).
- BEST: keep the three clocks apart (row-id filing, git commit, hub LANDED);
  prove landed-sha equivalence with `--grep` over all refs + `merge-base` +
  parent-chain continuity; treat READY instant, seat-branch sha and the BURST
  subtype as n/p where the clone cannot see them; use this wave's clean
  feature — allocated git cohort is the whole continuous git slice (n=11,
  no interleaved non-allocated commits) — instead of re-running the
  predecessor's n=15-of-25 partial-cohort test.
- DATA: filed 2026-12-12 03:16:19Z (G decode); brief-relayed chain BURST ->
  mirror -> READY -> LANDED (B, fill11 allocation; instants n/p — hub notes
  are not in this clone, `.gitignore:7-8`, 2026-12-12); lander commit
  `04e1ca78de24c9b04c0f02e974739a59f60e8314` 2026-12-12 04:39:35Z, 1 file
  +266 (G); LANDED 2026-12-12 04:41:45Z (B); wave = 11 commits
  2026-12-12 04:39:18Z-04:39:35Z (G) / 11 allocated hub flips
  2026-12-12 04:41:23Z-04:41:45Z (B). `tools/test_study_door.py` is absent in
  this checkout (measured 2026-12-12; `tools/` holds only
  `study_freshness_check.py`, last change 2026-12-10), so this note ships
  inside the deliverable, per the precedent in the landed file itself
  (`studies/git9-wave28-landing-1212.md:47-50`, 2026-12-12).
- PLAN: (1) evidence table with row ids + at-times; (2) verify squash
  equivalence in-clone; (3) stage table with READY bounds, recomputed;
  (4) wave-order + offset test (n=11 allocated = n=11 git slice);
  (5) ranked lessons; (6) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number
  labelled B, G or D with n stated; READY instant and BURST subtype stay n/p
  (bounded, never invented); `git status` shows only this one studies file
  (temp `GATES.md` removed and harness `opencode.json` dirt restored before
  commit, as predecessors recorded); READY note carries branch/sha + CHECK
  output.

## Prior work read first (cite, do not duplicate)

- `studies/git9-wave28-landing-1212.md` (2026-12-12) — this seat's fill15
  study of its *earlier* row `t_2612120234488a3edf`; owns that row's stage
  bounds, its n=15-of-25 wave-order test and the landing-window `--grep`
  recipe. Not re-audited here; only its author row (the subject row of this
  study), its landed commit and its clock-separation method carry over.
  Its `:9-13` stand-down and `:14-20` freeze/provenance wording are the
  template for the header above.
- `studies/git2-wave30-landing-1212.md` (2026-12-12) — wave30 slice where
  git2 flipped middle (3 of 5 allocated, offsets 120-123s, band 3s) and
  whose Finding 2 refuses the commit->LANDED proxy as a latency even on a
  tight band. Cited for the proxy warning and the ranked-stamp recipe.
- `studies/git9-wave27-landing-1212.md` (2026-12-12) — cited only for the
  four-row chain at the top. Its own row's audit is not repeated here.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git9 fill15 row `t_2612120316197bf26f` | 2026-12-12 03:16:19Z | Filed (row-id decode `261212031619`, the house decode validated in S3). | G |
| E2 | git9 row, claim/SEEN/BURST/mirror/READY hub notes | n/p in this clone | Brief-relayed chain (B): BURST -> mirror -> READY -> LANDED, no instants and no BURST subtype quoted — note git3/git4/git6's allocation names "BURST 404 -> mirror", git9's does not (2026-12-12 brief). Claim, SEEN, mirror and READY instants and the seat-branch sha are hub-only; no hub export exists in-tree (`.superleader/` is gitignored, `.gitignore:7-8`). Mechanism (S4): a not-readable brief posts BURST and waits (`burst/supervisor.py:429-431`, 2026-12-12); SEEN + READY are posted only after the branch is pushed and pytest exits 0 (`:489-491`); every other exit posts a BURST note (`:468,480,493`). The landed file preserves its own READY line (`studies/git9-wave28-landing-1212.md:264`, 2026-12-12): branch `burst/t_2612120316197bf26f`, "tip sha on the row note". | G/B |
| E3 | git9 lander commit `04e1ca78de24c9b04c0f02e974739a59f60e8314` | 2026-12-12 04:39:35Z | Lander commit on fleet main, message "SL-GOAL study git9-wave28-landing-1212 [fill15] (burst agent git9, row t_2612120316197bf26f)"; 1 file, +266 (`studies/git9-wave28-landing-1212.md`); parent `5e37979b86a7` (git8, 2026-12-12 04:39:34Z). Author clock = committer clock. Git-clock time is 2026-12-11 23:39:35-05:00, i.e. 2026-12-12 04:39:35Z. | G |
| E4 | git9 row LANDED | 2026-12-12 04:41:45Z | Hub done_at from the fill11 allocation (B), last flip of the allocated window. The allocation supplies a position in the wave but no sha12 for git9, so E3 is verified independently in E5 rather than matched against a quoted sha. | B |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_2612120316197bf26f` = exactly one commit (`04e1ca78de24`); `git merge-base --is-ancestor 04e1ca78de24 HEAD` = yes; child on HEAD ancestry is `f4ea304727ec` (2026-12-12 04:53:05Z); the 11-commit cohort (E6) is one continuous parent chain; `studies/git9-wave28-landing-1212.md` at HEAD `f4ea304727ec` (2026-12-12 04:53:05Z) is byte-identical to the landed version (empty diff vs `04e1ca78de24`). The pre-land seat-branch sha is n/p. | G |
| E6 | Wave frame (git clock) | 2026-12-12 04:39:18Z-04:39:35Z | 11 commits, span 17s, parent chain continuous, and exactly the 11 allocated rows — no interleaved non-allocated commit (contrast wave28's 25-commit cohort with 10 non-allocated interleaved, S3). Prior commit `8cf267b` at 2026-12-12 04:25:00Z, gap 858s before the wave; next commit on HEAD ancestry after the wave at 2026-12-12 04:53:05Z, gap 810s after it. Commit gaps: 3,1,2,2,1,2,1,2,2,1 s (mean 1.7s). Git9 is position 11 of 11 in git order. Author = committer clock on all 11 commits (G, this run). | G/D |
| E7 | Wave frame (hub clock) | 2026-12-12 04:41:23Z-04:41:45Z allocated; brief window 04:41:14Z-04:41:45Z | Brief (B): eleven rows flipped in the window (done_at 2026-12-12 04:41:14Z-04:41:45Z). Allocated subset independently (D on B times): 11 flips, hub span 22s (first git1 at 04:41:23Z, last git9 at 04:41:45Z). Allocated hub order: git1 -> git22 -> git10 -> git4 -> git5 -> git2 -> git3 -> git7 -> git6 -> git8 -> git9. Hub gaps: 2,2,2,2,2,2,2,3,2,3 s (mean 2.2s). The brief window opens 9s before the first allocated flip (04:41:14Z vs 04:41:23Z) and no allocated git commit precedes git1's 04:39:18Z inside the slice — that 9s head is n/p in this brief, so the full flip-pass span is not testable from the allocation list alone. | B/D |
| E8 | Other open rows at brief freeze | 2026-12-12 04:47:46Z | Brief (B): probe OPEN=0 for each of the eleven seats (replacement studies restore open >=1 per seat); 16 fill16 rows claimed-stuck BURST brief-404 (mirror lag) — this brief itself is readable, so that state is not applied to git9 and nothing here touches those rows; git15 row WORKFLOW-PATCH proof landed, FIX closed (main `3adb381` quoted by the brief; clone verifies `3adb381` exists in HEAD ancestry at 2026-12-12 04:14:26Z, G), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, git5's blocked row separate from its landed row in this wave (`t_26121203530770928e`, E6). For git9 the operative freeze fact is OPEN=0 at 2026-12-12 04:47:46Z: no open row for this seat at freeze (B). | B |
| E9 | READY instant + BURST subtype + FIX rounds for git9's row | n/p | No READY instant, BURST note text/subtype or FIX note for `t_2612120316197bf26f` exists in this clone (repo grep hits only the landed file's author line `:4` and READY branch `:264`, both 2026-12-12). The brief names the stage sequence BURST -> mirror -> READY (B, E2) but no FIX round for git9. True first-try therefore cannot be asserted from the clone; only bounds are possible (stage table). This is the fourth consecutive git9 audit (S3 chain) in which the READY instant is n/p in-clone. | — |

## Stage table — git9 fill15 row, computed this run (D)

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12 03:16:19Z -> 04:39:35Z | 4996s | 97.5% |
| Lander commit -> hub LANDED | 04:39:35Z -> 04:41:45Z | 130s | 2.5% |
| Filed -> LANDED (total) | 03:16:19Z -> 04:41:45Z | 5126s | 100% |
| READY -> LANDED (bounds only) | READY is before the lander commit (S4 mechanism) and after filing | 130s < latency < 5126s | — |
| Filed -> READY (bounds only) | filed -> READY instant n/p (E9), includes the brief-relayed BURST/mirror wait | 0s < leg < 4996s | — |

The filed->commit leg is clock time, not measured work time: it contains the
seat's run(s), the brief-relayed BURST/mirror recovery wait (E2), any door
cooling, and the wait for the 04:39Z drain window (858s quiet before the
wave, G). It cannot be split further from this clone.

## First-try or FIX-rounds — what the clone and brief prove and what they do not

- **Proven (G):** exactly one landed commit exists for this row (E5), adding
  exactly one file (E3), and the landed file contains no FIX text — its READY
  section is a clean branch/tip-sha line (E2). The successful attempt passed
  the full gate, because the supervisor posts READY only on pushed + green
  pytest (S4).
- **Proven (B, brief level):** this was not a pristine first try. The fill11
  allocation names the chain BURST -> mirror -> READY -> LANDED for git9
  (2026-12-12), i.e. a recovered landing after a BURST round and a mirror
  recovery — the same shape the allocation names explicitly as "BURST 404 ->
  mirror" for the fill3 seats git3/git4/git6 (E2). No FIX is named for git9,
  so kit rule K05 (new READY after a FIX) has no evidenced FIX to answer for
  this row; the recovery visible at brief level is BURST/mirror, not FIX.
- **Not proven:** the BURST subtype (which of the four BURST exits, S4), its
  instant, and the mirror/READY instants. Those notes would live only on the
  hub (E2/E9); the absence of a second commit proves at most one *landing*,
  not one *attempt* — and the brief positively evidences an earlier attempt
  round (BURST). Verdict: **recovered landing, single-commit land, FIX
  status n/p** — the first git9 audit where the brief, not the clone,
  supplies the recovery stage.
- **Refuted:** "READY->LANDED = commit->LANDED (130s)". READY precedes the
  lander squash commit, so 130s is a lower bound on READY->LANDED latency,
  and the true latency is unmeasurable without the hub READY instant. The
  tight 124-130s offset band (E6/E7) does not promote the proxy (S6,
  Finding 2).

## Wave-order test — does hub order track git order? (D, n=11 allocated = n=11 git slice)

Allocated git order and allocated hub order agree seat for seat for all 11
rows: git1 -> git22 -> git10 -> git4 -> git5 -> git2 -> git3 -> git7 ->
git6 -> git8 -> git9. Git9 is last (11 of 11) on both clocks. Commit->LANDED
offsets (D, B hub minus G git per row) run 124-130s (n=11, median 126s, mean
126.3s), drifting upward across the slice (125, 124, 125, 125, 125, 126, 126,
127, 128, 128, 130) because the hub pass runs slower than the git pass
(2.2s/row mean hub gaps vs 1.7s/row mean git gaps, E6/E7). Git9's 130s is the
slice maximum precisely because it is last — the maximum is a position
artifact of the drift, not a per-seat pace signal. Readings:

1. **Position is drain order, not seat speed — now on three clocks' shapes.**
   At n=11 the hub flip order equals lander-commit order seat for seat, as at
   n=15 allocated in the predecessor wave (S3) and n=5 in wave30 (S6). Git9
   was 6 of 15 allocated in wave28 (S3), last here; git2 was last twice in
   wave27 and middle in wave30 (S6). The seat that is last changes per wave;
   the order-equals-commit-order rule does not.
2. **The two clocks must not be merged, and this wave has three spans.**
   Git slice 17s (04:39:18Z-04:39:35Z, G); allocated hub flips 22s
   (04:41:23Z-04:41:45Z, B); brief-relayed full flip window 31s
   (04:41:14Z-04:41:45Z, B). Merging any two manufactures a different wave
   head (and a 9s phantom head, E7). Offsets (124-130s) are a post-commit
   processing delay of roughly 2.1 minutes, widening only because the hub
   pass is 5s wider than the git pass over the slice.
3. **A tight offset band is the drain signature, again.** Offsets span only
   6s (n=11); every row waited out roughly the same post-commit processing.
   Crediting git22 (124s) with individual speed or git9 (130s) with
   individual slowness inside a 6s band would invert the evidence — the
   ordering inside the band is slice position, reproduced exactly by the
   drift in reading 2.

## Other open rows at freeze (brief-supplied, B — E8)

Cited here so this audit's freeze is complete, not re-analysed: the sixteen
fill16 rows claimed-stuck on BURST brief-404 (mirror lag) are not touched —
this row's brief is readable, so per the brief it waits for BRIEF-MIRROR/a
leader slice rather than rebuilding anything; git15's WORKFLOW-PATCH row
(FIX closed, main `3adb381` quoted, orchestrator resume pending engine) is
evidence only; the 7 HELP-blocked rows remain blocked as separate rows from
the same seats' landed rows — in this wave that split is visible for git5
(landed `t_26121203530770928e`, E6; blocked row separate, B). For git9 there
is no blocked/READY split at freeze beyond the author/subject chain split at
the top.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill11 brief (git9 allocation + leader probe OPEN=0, 2026-12-12 04:47:46Z; eleven flips 04:41:14Z-04:41:45Z) | 2026-12-12 | E2 chain stages, E4 LANDED instant, E7 hub order/window, E8 freeze + other open rows |
| S2 | Landed commit `04e1ca78de24` in this clone: `git show` / `git log` / `merge-base` this run | 2026-12-12 | E3/E5/E6 commit facts, squash-equivalence verdict, cohort structure |
| S3 | `studies/git9-wave28-landing-1212.md` (the landed artifact itself, +266 lines) | 2026-12-12 | Author/subject chain (top, E2), READY-line preservation, predecessor clock method and n/p precedent (E9) |
| S4 | `burst/supervisor.py:429-431,468,480,489-493` (BURST exits incl. not-readable brief; SEEN/READY only on pushed + green pytest); last commit to the file 2026-12-12 03:33:12Z | 2026-12-12 | E2/E9 mechanism, READY->LANDED bounds |
| S5 | `studies/git9-wave27-landing-1212.md` (landed 2026-12-12 02:28:15Z, commit `ac98029e36c6`) | 2026-12-12 | Four-row chain at the top; second of the consecutive n/p audits (E9) |
| S6 | `studies/git2-wave30-landing-1212.md` (wave30: middle flip, offsets 120-123s band 3s, proxy refused as latency) | 2026-12-12 | First-try section, wave-order reading 1, ranked-stamp recipe (lesson 1) |
| S7 | Cohort commits `6600cf99adaf..04e1ca78de24` measured via `git log` this run (11 commits, continuous, 858s pre-wave quiet, 810s post-wave gap on HEAD ancestry) | 2026-12-12 | E6 git span/order/gaps, author=committer clocks |
| S8 | `tools/study_freshness_check.py` (60d / 2y staleness rule; last change 2026-12-10) + absence of `tools/test_study_door.py` in `tools/` measured this run | 2026-12-12 | FIRST-GO note placement, dated-source thresholds for this file |

Dated sources inside thresholds: S1-S8 = 8 (latest-change dates 2026-12-12 /
2026-12-10, inside 60 days of the 2026-12-12 study date per
`tools/study_freshness_check.py:2-9`, 2026-12-10; same-zone subtractions
above are proven math, any age, and are not counted as sources).

## Ranked lessons (first = do first)

1. **Export the READY instant (and BURST/mirror attempt instants) with every
   wave readout — fourth consecutive git9 audit with the same hole, now with
   the stage names but still no clocks.** This wave improves on its
   predecessors in exactly one dimension: the brief names git9's chain
   BURST -> mirror -> READY -> LANDED (B, E2), where wave28's audit could
   only write n/p for every stage (S3). But READY->LANDED still bounds only
   (130s < latency < 5126s, D) and the BURST subtype/instants stay n/p (E9),
   because the hub notes the supervisor already composes
   (`burst/supervisor.py:429-431,468,480,489-493`, 2026-12-12) never reach
   the clone. The predecessor raised this as lesson 1 in wave28 (S3) and
   wave27 (S5); four audits, four bound-only latencies. One line per row —
   filed, BURST/mirror instants + subtype, READY instant, lander-commit
   time, LANDED time — closes it with no new instrumentation. The stamp is
   still unbuilt in-tree (the `enqueued_at` grep from S6's wave30 recipe
   applies unchanged; not re-claimed as built here).
2. **Filter `--grep` by the landing window, not by recency — the ambiguity
   wave28 predicted now triggers on this very row.** At this freeze every
   one of the 11 allocated subject rows returns exactly 1 hit in `--all`
   (G, E5/E6) — a clean baseline that holds only until the wave33 studies
   land and cite their subject rows (this file cites
   `t_2612120316197bf26f` throughout), after which the subject row returns 2
   hits and the newest hit has a negative commit->LANDED offset (the next
   wave grading the last one, S3 lesson 2). The recipe that works here:
   take the hit inside the wave's git window (04:39:18Z-04:39:35Z, G), then
   confirm `--grep` count, `merge-base`, `git show --stat` (1 file) and
   byte-identity at HEAD (E5). Any counting script landed later must filter
   by window, or every wave32/33 audit commit will be miscounted as a
   second landing of its subject.
3. **Print git-clock and hub-clock times in separate columns; report every
   span, including the unresolved head.** This wave has three spans that a
   merged clock would conflate: git 17s, allocated hub 22s, brief-relayed
   flip window 31s (E6/E7) — plus a 9s brief-window head (04:41:14Z) with no
   allocated commit behind it, recorded n/p rather than silently dropped.
   Offsets (124-130s, n=11, median 126s) are a post-commit processing delay;
   the upward drift across the slice is the hub pass running 0.5s/row slower
   than the git pass, reproduced arithmetically this run (D).
4. **Label author row and subject row separately on every self-study — now
   four rows deep for this seat.** The chain at the top runs
   `t_261211215248a03303` -> `t_2612120150196967e6` -> `t_2612120234488a3edf`
   -> `t_2612120316197bf26f` -> this row `t_261212044808bd5163` (S3/S5, G):
   each landed file studies the previous row and was authored by the next.
   Merging any two makes the next audit chase the wrong landing (02:28:15Z,
   03:13:40Z or 04:41:45Z). Two row ids on line 1 cost nothing and prevent a
   whole wrong-chain audit.
5. **Read landing position as drain order, and state freezes + n/p cells on
   every wave claim.** Hub order equals git order 11/11 allocated (D) with
   zero inversions, in a slice that is exactly the allocated cohort — the
   cleanest of the four git9 slices (S3/S5/S6) and still position carries no
   per-seat speed signal: git9 is last here, 6th of 15 in wave28 (S3).
   Hub cells here are brief-supplied (B) at the 2026-12-12 04:47:46Z probe
   freeze while git cells are measured (G) at the 2026-12-12 04:53:05Z HEAD
   freeze; a table that hides which clock and freeze each cell came from
   manufactures latencies this clone cannot support.

## First executable step

On the next burst this seat observes: write one readout line per row —
filed (row id), BURST/mirror instants + subtype, READY instant, lander-commit
time, LANDED time — then apply lesson 3 (three spans, separate columns) and
lesson 2 (landing-window hit selection) before any per-seat comment. Check:
the readout reproduces this file's table from hub notes + `git log` alone
(git9: 5126s = 4996s + 130s legs; order match n=11; offsets 124-130s, median
126s; git span 17s vs allocated hub span 22s vs brief window 31s).

## Risks

- Hub clocks (LANDED instants/order, probe freeze, other-open-rows lists,
  the BURST->mirror stage sequence) are brief-supplied (B); only
  filed/commit/cohort clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E4/E7/E8 and every D leg using them must be
  re-issued, not patched silently.
- The filed->commit leg (4996s) mixes seat run(s), the brief-relayed
  BURST/mirror recovery wait, possible door cooling and drain-window wait;
  no work-time claim is made from it. The BURST subtype stays n/p: the
  allocation names "BURST -> mirror" for git9 without the "404" it names for
  git3/git4/git6 (E2), and this audit does not upgrade the brief's wording.
- Single wave: order test n=11 allocated = n=11 git slice, but the brief's
  04:41:14Z window head (9s before the first allocated flip) is unexplained
  by any commit here; if those flips belong to rows outside this allocation,
  the full-window hub-order test (n>11) remains unrun. Re-check on the next
  drain window before treating lesson 3's three-span reading as settled.
- The `--grep` ambiguity in lesson 2 triggers as soon as this study lands:
  subject row `t_2612120316197bf26f` will return 2 hits. Any future counting
  script must filter by the landing window (04:39:18Z-04:39:35Z, G), not by
  recency.

## FILES

studies/git9-wave33-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave33-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git9-wave33-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212044808bd5163`; tip sha on the row note (supervisor pushes).
One new file: `studies/git9-wave33-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
