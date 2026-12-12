# Seventh flip of the wave32 25-wave: git13's landing `dbef623261f5` — 2026-12-12

Study date: 2026-12-12
Seat: git13 · Own row studied: `t_2612120340424554d2` (SL-GOAL fill24b, cycle133 replacements) · Slug: `git13-wave32-landing-1212` · This row: `t_261212043047170d4e` (SL-GOAL fill22, cycle138 replacements)
Question: the note chain claim/SEEN -> READY -> LANDED for git13's row landed
2026-12-12T04:27:01Z, the SEVENTH allocated flip of the 25-row burst_lander wave, its
READY->LANDED latency and first-try status, with >=5 dated sources and a ranked
fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git13-wave32-landing-1212.md`
  is absent in this worktree, no `*wave32*` slug exists in `studies/` (302 entries), and
  `git log --all --oneline -- studies/git13-wave32-landing-1212.md` is empty, so no
  other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T04:30:34Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` at 2026-12-12T04:53:05Z
  (G). Every count below is true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git13's own landed row `t_2612120340424554d2` (done 2026-12-12T04:27:01Z,
  SEVENTH allocated flip of the 22 allocations in the 25-wave): its note chain
  claim/SEEN -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX-rounds; verify the lander's squash sha myself; cite the other
  open rows at the freeze; note git13's separate blocked row; end with >=5 dated
  sources and a ranked conclusion.
- BEST: reuse the wave-order method of the predecessor audit of this seat's previous
  landing (`studies/git13-wave29-landing-1212.md`, n=24 of n=25) and re-test it here
  at n=22 allocated of n=25 commits, naming the 3 interleaved non-allocated commits
  instead of hiding them; keep the three clocks apart (row-id filing, lander commit,
  hub LANDED); prove the landed sha with `--grep` + ancestor + `--stat` in-clone;
  leave hub-only notes n/p.
- DATA: filed 2026-12-12T03:40:42Z (G decode of the row id); lander commit
  `dbef623261f5926439036e26136b0c3701c5a1c9` 2026-12-12T04:24:30Z, 1 file +213 (G);
  LANDED done 2026-12-12T04:27:01Z (B, brief allocation); wave = 25 commits
  2026-12-12T04:24:18Z-04:25:00Z (G) / 25 hub flips 2026-12-12T04:26:47Z-04:27:41Z
  (B, totals), 22 of them allocated in this brief.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per the
  precedent in the landed predecessor file (`studies/git13-wave29-landing-1212.md:38-40`).
- PLAN: (1) stand-down + predecessor reads; (2) evidence table with row ids +
  at-times and tiers; (3) verify squash equivalence in-clone; (4) stage table,
  recomputed; (5) wave-order test (commit order vs LANDED order, n=22 allocated
  done times of n=25 commits); (6) ranked lessons; (7) CHECK grep + freshness +
  full suite via the checker sub-agent; commit this file only.
- DONE-10/10: stand-down clean; evidence table with timestamps + LANDED sha;
  >=5 dated sources under Sources; every number labelled B, G or D with n stated;
  READY instant and any FIX state stay n/p where the clone cannot see them;
  `git status` shows only this one studies file; READY note carries branch/sha +
  CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git13-wave29-landing-1212.md` (this seat) — owns the audit of git13's
  previous landing (`t_26121202345391d303`, done 2026-12-12T03:28:48Z), its stage
  table and wave-order test at n=24; it is also the landed artifact of the row
  studied here (`t_2612120340424554d2`), so this study audits that file's own
  landing at the next wave, it does not re-derive the predecessor chain.
- `studies/git13-wave27-firstflip-1212.md` (this seat) — owns the audit two waves
  back (`t_2612120133104b2e1c`, done 2026-12-12T02:27:41Z); cited only as the
  landed predecessor's ancestor.
- `studies/own-help-blocked-update-1210.md` (git13) — owns the separate blocked
  row's clocks (r13 re-post 2026-12-11T06:26:49Z, r14 latest 2026-12-11T11:28:21Z);
  cited here only to keep that row distinct from the studied row.
- `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — owns the 7 HELP-blocked
  seat list (git13/21/28/29/41/5/6) as board state; cited at this freeze only.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git13 row `t_2612120340424554d2` (SL-GOAL fill24b) | 2026-12-12T03:40:42Z | Filed (row-id decode `261212034042`, the house decode validated in the predecessor). Seat git13's allocated file was `studies/git13-wave29-landing-1212.md`. | G |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed; the landed file defers them: `studies/git13-wave29-landing-1212.md:211`). Grep of the row id in-tree hits only that landed file. READY->LANDED latency therefore cannot be split out below; only commit->LANDED (151s, D) is measurable. | — |
| E3 | Pre-land seat-branch commit | n/p | `refs/remotes/origin/burst/t_2612120340424554d2` is absent from local refs (measured this run), so the seat-branch sha the lander squashed from is not published in-clone. | G |
| E4 | Lander commit `dbef623261f5926439036e26136b0c3701c5a1c9` | 2026-12-12T04:24:30Z | `git show --stat`: 1 file, +213, `studies/git13-wave29-landing-1212.md` only; subject "SL-GOAL study git13-wave29-landing-1212 [fill24b] (burst agent git13, row t_2612120340424554d2)". Parent `95fc788ee170` (git39) at 2026-12-12T04:24:28Z; the commit before the wave, `3adb38101f92`, sits at 2026-12-12T04:14:26Z, 592s before the wave (D). | G |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_2612120340424554d2` = exactly one commit (`dbef6232`); `merge-base --is-ancestor dbef6232 HEAD` = yes; child is `cf96fd002011` (git43, 2026-12-12T04:24:31Z). The landed commit is a real mainline ancestor, not a second copy. Tree-level equivalence against the seat branch stays bounded by E3: the branch sha is n/p, so equivalence is proven for the landed commit itself, not diffed against its source. | G |
| E6 | Landed file re-measured | measured 2026-12-12 | On the E4 version, brief-CHECK grep count = 45 lines, matching the file's own Check line (`studies/git13-wave29-landing-1212.md:205`); `git diff dbef6232 HEAD` on the file = 0 lines and exactly one commit ever touched it, so the landed version is the version at HEAD. | G |
| E7 | LANDED flip of this row | 2026-12-12T04:27:01Z | Done at 2026-12-12T04:27:01Z per the fill22 brief allocation (git13 line), the 7th allocated flip of 22; commit->LANDED = 151s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `dbef623261f5`), verified in E5. | B + D |
| E8 | Wave frame (git clock) | 2026-12-12T04:24:18Z-04:25:00Z | 25 lander commits, span 42s (D), mean spacing 42/24 = 1.75s (D); first `eef03fdcb580` (git32), git13 seventh at 04:24:30Z, last `8cf267b4dfc5` (git23, row `t_261212034046e95c76`). Full-wave gaps are 1-3s (D). The 3 non-allocated commits in the run are `f392097` (git8 PLAN, 04:24:37Z), `cf2d564` (git2, 04:24:40Z) and `ab61862` (git9 PLAN, 04:24:41Z), all after git13. | G + D |
| E9 | Wave frame (hub clock) | 2026-12-12T04:26:47Z-04:27:41Z (allocated) | 25 flips per brief totals, span for the 22 allocated done times = 54s (D), mean spacing 54/21 = 2.57s (D). Allocated order: git32 04:26:47Z, git28 04:26:49Z, git45 04:26:52Z, git38 04:26:54Z, git31 04:26:57Z, git39 04:26:59Z, git13 04:27:01Z, git43 04:27:03Z, git49 04:27:07Z, git50 04:27:09Z, git44 04:27:14Z, git26 04:27:20Z, git11 04:27:22Z, git40 04:27:25Z, git30 04:27:27Z, git27 04:27:29Z, git46 04:27:31Z, git25 04:27:33Z, git35 04:27:35Z, git29 04:27:37Z, git12 04:27:39Z, git23 04:27:41Z. The 3 non-allocated wave commits (E8) have no allocated done instant in this brief: n/p. | B + D |
| E10 | git13's separate blocked row | filed 2026-12-11T02:21:42Z; r14 latest 2026-12-11T11:28:21Z | A different git13 row: the fill24 HELP-blocked row, row id not quoted in brief/repo (`tests/test_help_blocked_release_1210.py:133`); r13 re-post 2026-12-11T06:26:49Z -> r14 latest 2026-12-11T11:28:21Z (`studies/own-help-blocked-update-1210.md:66-75`). Still one of the 7 HELP-blocked rows per the fill22 brief at the 2026-12-12T04:30:34Z probe freeze (B). Landing E7 does not release it. | P + B |
| E11 | Other open rows at the brief freeze | freeze 2026-12-12T04:30:34Z | Brief-supplied at that freeze: 11 READY rows still await verdicts — cited at freeze, not re-judged here; Fill16 rows: 16 claimed-stuck BURST brief-404 (mirror lag) — this row's brief was readable, so no mirror wait applied; git15 row: WORKFLOW-PATCH proof landed, FIX closed (fleet main `3adb381`), orchestrator resume pending engine (B, evidence only; in-clone that sha is the pre-wave commit at 2026-12-12T04:14:26Z, G, E4); HELP-blocked 7 still blocked (git13/21/28/29 seats named in the brief among them). These are rows distinct from the wave commits of the same seats. | B + G |
| E12 | This slug / tree state at writing | 2026-12-12 | `studies/git13-wave32-landing-1212.md` absent before this edit; 302 entries in `studies/`; HEAD `f4ea304727ec` at 2026-12-12T04:53:05Z. The harness `opencode.json` edit in this worktree is present, unstaged, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-119`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. `ready_note` (`superleader/ready_note.py:96-104`): kinds READY/LANDED/SEEN/FIX only. | G code |

## Stage table — git13 row, computed this run (D)

| Stage | From → to | Duration | Share of filed→LANDED |
|---|---|---|---|
| Filed → lander commit | 2026-12-12T03:40:42Z → 2026-12-12T04:24:30Z | 2628s | 94.6% |
| Lander commit → hub LANDED | 2026-12-12T04:24:30Z → 2026-12-12T04:27:01Z | 151s | 5.4% |
| Filed → LANDED (total) | 2026-12-12T03:40:42Z → 2026-12-12T04:27:01Z | 2779s | 100% |
| LANDED → leader probe | 2026-12-12T04:27:01Z → 2026-12-12T04:30:34Z | 213s | — |
| READY → LANDED | n/p → 2026-12-12T04:27:01Z | cannot be split (E2) | — |

The filed→commit leg is clock time, not measured work time: it contains the
seat's build, its READY/SEEN notes (E2, n/p), and the wait for the lander drain
whose previous commit sits 592s before the wave (E4/E8). Nothing in this clone
splits it further.

## Wave-order test — does seventh flip track commit order? (D, n=22 of n=25)

For all 22 allocated rows, hub LANDED order (E9, B) equals lander-commit order
among the allocated subset (E8, G) seat for seat, with no inversions.
Commit→LANDED offsets over those 22 run 149s-161s, median 156.5s (D), and are
non-decreasing along the flip order (149,149,149,149,150,151,151,152,154,154,156,
157,157,159,159,159,159,160,160,161,161,161); git13's 151s is below the median
and shared with git39. Readings:

1. **Seventh flip = seventh commit, by 12s.** git32 committed at 2026-12-12T04:24:18Z,
   git13 seventh at 04:24:30Z (G, and seventh in the full 25 because the 3
   non-allocated commits fall later, E8), flipped seventh at 2026-12-12T04:27:01Z
   (B). Position is a drain-order fact about one pass, as at n=24 in the
   predecessor audit — now confirmed again on the next wave, at a smaller offset.
2. **Offset widens with queue position here, it does not compress.** The hub span
   (54s, E9) is wider than the commit span (42s, E8), so offsets drift up
   149s -> 161s across the allocated order (D). git13's 151s in a 12s band below
   the 156.5s median is queue position, not speed: the four 149s rows are the head
   seats (git32/git28/git45/git38), by construction of the same two passes.
3. **Allocated-subset gaps hide interleaved commits.** In allocated order the
   largest commit gap is 5s (git44 04:24:38Z -> git26 04:24:43Z) and the largest
   hub gap is 6s at the same seam (04:27:14Z -> 04:27:20Z); in the full 25-commit
   run the gaps there are 1-2s once git8/git2/git9 (E8) are restored between them.
   A gap read off a subset manufactures a pause the full run does not show.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX
   and no BURST window for this row, and exactly one lander commit exists for the
   row (E5, G). But FIX/BURST notes are hub-side (E2): absence in the brief is
   brief-tier evidence, not a clone-proven first try. Flip position and first
   try stay separate columns.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill22 brief (cycle138) + leader probe it quotes: 25 flips 2026-12-12T04:26:47Z-04:27:41Z, 22 allocations with done times, probe 2026-12-12T04:30:34Z OPEN=0, 11 READY awaiting verdicts, Fill16 16 brief-404, git15 FIX closed `3adb381`, HELP-blocked 7 | 2026-12-12 | E7, E9, E10, E11; freeze |
| S2 | Lander commit `dbef623261f5` in this clone: `git show --stat` (1 file, +213, parent, subject) | 2026-12-12 | E4, E5 commit facts, squash verdict |
| S3 | Landed file `studies/git13-wave29-landing-1212.md` at E2 commit and at HEAD: own Check line, READY deferral at line 211 | 2026-12-12 | E2, E6 re-measurement (grep 45) |
| S4 | Wave commits `eef03fdcb580^..8cf267b4dfc5` (25) + pre-wave parent `3adb38101f92`, measured via `git log` this run | 2026-12-12 | E4, E8 git span/order/gaps; wave-order test |
| S5 | `studies/git13-wave29-landing-1212.md` (git13, predecessor audit, n=24) | 2026-12-12 | Wave-order method, three-clock discipline, squash recipe, n=24 precedent |
| S6 | `studies/own-help-blocked-update-1210.md` (git13 blocked-row update) + `tests/test_help_blocked_release_1210.py:133` | 2026-12-12 | E10 separate blocked row clocks; row-id-not-quoted finding |
| S7 | `superleader/land_gate.py:110-119` + `superleader/ready_note.py:96-104`, read in this checkout | 2026-12-12 | E13 gate/note-kind terms |
| S8 | `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — 7 HELP-blocked seats list | 2026-12-12 | E10/E11 blocked-7 frame at earlier freeze |
| S9 | Live workspace measurement this run: slug absent, 302 `studies/` entries, seat-branch ref absent, HEAD `f4ea304727ec`, git15-named sha `3adb38101f92` as pre-wave commit | 2026-12-12 | E3, E8, E11, E12 stand-down and equivalence bound |

Dated sources inside thresholds: S1-S9 = 9 (all 2026-12-12, inside 60 days of the
2026-12-12 study date per `tools/study_freshness_check.py`; the subtractions above
are proven math, any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX/BURST state) with every wave readout.**
   This audit's central quantity — READY->LANDED latency — is n/p in-clone (E2):
   the READY/SEEN notes live only on the hub, and the landed file itself defers
   its sha to the row note (`studies/git13-wave29-landing-1212.md:211`). One
   readout line per row (READY at/by/sha12, FIX count, LANDED at) closes the
   hole with no new instrumentation and makes first-try decidable instead of
   brief-tier — the same hole, third successive audit of this seat (S5).
2. **Read flip position as drain order: check commit order before crediting any seat.**
   At n=22 allocated of n=25 commits the LANDED order equals lander-commit order
   seat for seat, git13 is seventh on both clocks, and its 151s offset is below
   the 156.5s median, not the minimum (149s, four head rows). Because the hub span
   (54s) exceeds the commit span (42s), offsets widen with position (149s-161s,
   monotonic, D): a flip-position report that prints no commit times credits
   speed where the clocks show queue position in two passes.
3. **Name the non-allocated commits in every wave frame, or gaps lie.**
   The 5s allocated commit gap and 6s hub gap at the git44->git26 seam (reading 3)
   shrink to 1-2s in the full 25-commit run once git8/git2/git9 are restored (E8).
   Subset order tests are valid for order; gap and spacing claims need the full
   commit list on the page.
4. **Verify landed shas in-clone before citing the lander's note text.** Recipe
   used here: `git log --all --grep=<row>` (exactly one hit), `merge-base
   --is-ancestor` (yes), `git show --stat` (1 file, +213), landed-version grep
   re-measured (45 = claimed, E6). The seat-branch sha stays n/p (E3); state that
   bound instead of claiming a tree diff this clone cannot perform.
5. **Seat-free is not row-released, and a landed sha is not a FIX verdict.** At
   the 2026-12-12T04:30:34Z probe git13 is OPEN=0 (E11) while its separate
   HELP-blocked row persists (E10), 11 READY rows await verdicts, the 16
   brief-404 rows stay stuck, and git15's sha is evidence only. A landing wave
   restores seats (this fill22 exists for that), but blocked rows still need
   their own quoted-ground release path; never read a seat gauge as a row verdict.

## First executable step

On the next landing wave this seat observes: write one readout line per row —
filed (row-id decode), READY at/by/sha12, FIX/BURST state, lander-commit time,
LANDED time, allocated-or-not — then apply lesson 2 (commit order vs LANDED
order, full commit list) before any per-seat comment. Check: the readout
reproduces this file's table from hub notes + `git log` alone (git13: 2779s =
2628s + 151s; order match n=22 allocated of n=25 commits; offsets 149s-161s
monotonic; READY->LANDED split filled instead of n/p).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX/BURST state) are brief-supplied;
  only filed/commit/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E7/E9/E11 and every D leg using them must be
  re-issued, not patched silently.
- The 3 non-allocated wave commits (git8/git2/git9, E8) have no done instant here,
  so hub order is proven only for the allocated 22; the brief's 25-flip total and
  its endpoints (which the allocated git32/git23 supply) carry the hub span.
- First-try is a tier-B absence (E2/D-reading 4), not a proven negative: a hub
  FIX note this clone cannot see would overturn it without changing any git fact.
- Single-seat audit of one wave (n=1 row; order test n=22): lesson 1 is the
  prerequisite for stronger claims on the next wave, per S5's identical hole.

## FILES

studies/git13-wave32-landing-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave32-landing-1212.md` -> `45` (>= 5 required; checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave32-landing-1212.md` -> `studies/git13-wave32-landing-1212.md: dated=13 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 156.69s` (exit 0; checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_261212043047170d4e`; tip sha on the row note (supervisor pushes).
One new file: `studies/git13-wave32-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
