# Fourth flip of the wave35 25-wave: git13's landing `c4052dd5252f` — 2026-12-12

Study date: 2026-12-12
Seat: git13 · Own row studied: `t_261212043047170d4e` (SL-GOAL fill22, cycle138) · Slug: `git13-wave35-landing-1212` · This row: `t_2612120549104a1927` (SL-GOAL fill23, cycle146)
Question: the note chain claim/SEEN -> READY -> LANDED for git13's row landed
2026-12-12T05:43:36Z, the FOURTH allocated flip of the 25-row burst_lander wave, its
READY->LANDED latency and first-try status, with >=5 dated sources and a ranked
fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git13-wave35-landing-1212.md`
  is absent in this worktree, no `*wave35*` slug exists in `studies/` (345 entries), and
  `git log --all --oneline -- studies/git13-wave35-landing-1212.md` is empty, so no
  other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T05:48:55Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` at 2026-12-12T05:52:54Z
  (G, git clock `2026-12-12T00:52:54-05:00` converted to UTC). Every count below is
  true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode,
  `-05:00` git clocks converted to UTC before any subtraction);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **P** = published in a landed predecessor file in this clone.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git13's own landed row `t_261212043047170d4e` (done 2026-12-12T05:43:36Z,
  FOURTH allocated flip of the 23 allocations in the 25-wave): its note chain
  claim/SEEN -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX-rounds; verify the lander's squash sha myself; cite the other
  open rows at the freeze; note git13's separate blocked row; end with >=5 dated
  sources and a ranked conclusion.
- BEST: reuse the wave-order method of the predecessor audit of this seat's previous
  landing (`studies/git13-wave32-landing-1212.md`, n=22 of n=25) and re-test it here
  at n=23 allocated of n=25 commits, naming the 2 interleaved non-allocated commits
  instead of hiding them; keep the three clocks apart (row-id filing, lander commit,
  hub LANDED) and convert the git `-05:00` clocks to UTC first; prove the landed sha
  with `--grep` + ancestor + `--stat` in-clone; leave hub-only notes n/p.
- DATA: filed 2026-12-12T04:30:47Z (G decode of the row id); lander commit
  `c4052dd5252f83899ee8be77aec93d94056ea9bb` 2026-12-12T05:39:39Z, 1 file +223 (G);
  LANDED done 2026-12-12T05:43:36Z (B, brief allocation); wave = 25 commits
  2026-12-12T05:39:23Z-05:41:18Z (G) / 25 hub flips 2026-12-12T05:43:28Z-05:44:26Z
  (B, totals), 23 of them allocated in this brief.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per the
  precedent in the landed predecessor file (`studies/git13-wave32-landing-1212.md:41-43`).
- PLAN: (1) stand-down + predecessor reads; (2) evidence table with row ids +
  at-times and tiers; (3) verify squash equivalence in-clone; (4) stage table,
  recomputed; (5) wave-order test (commit order vs LANDED order, n=23 allocated
  done times of n=25 commits); (6) ranked lessons; (7) CHECK grep + freshness +
  full suite via the checker sub-agent; commit this file only.
- DONE-10/10: stand-down clean; evidence table with timestamps + LANDED sha;
  >=5 dated sources under Sources; every number labelled B, G or D with n stated;
  READY instant and any FIX state stay n/p where the clone cannot see them;
  `git status` shows only this one studies file (the harness `opencode.json` edit
  is unstaged and never staged by this row); READY note carries branch/sha +
  CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git13-wave32-landing-1212.md` (this seat) — owns the audit of git13's
  previous landing (`t_2612120340424554d2`, done 2026-12-12T04:27:01Z), its stage
  table and wave-order test at n=22; it is also the landed artifact of the row
  studied here (`t_261212043047170d4e`, commit `c4052dd5252f`), so this study audits
  that file's own landing at the next wave, it does not re-derive the predecessor chain.
- `studies/git13-wave29-landing-1212.md` (this seat) — owns the audit two waves
  back (`t_26121202345391d303`, done 2026-12-12T03:28:48Z); cited only as the
  landed predecessor's ancestor.
- `studies/own-help-blocked-update-1210.md` (git13) — owns the separate blocked
  row's clocks (r13 re-post 2026-12-11T06:26:49Z, r14 latest 2026-12-11T11:28:21Z);
  cited here only to keep that row distinct from the studied row.
- `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — owns the 7 HELP-blocked
  seat list (git13/21/28/29/41/5/6) as board state; cited at this freeze only.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git13 row `t_261212043047170d4e` (SL-GOAL fill22) | 2026-12-12T04:30:47Z | Filed (row-id decode `261212043047`, the house decode validated in the predecessor). Seat git13's allocated file was `studies/git13-wave32-landing-1212.md`. | G |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed; the landed file defers them: `studies/git13-wave32-landing-1212.md:221`). Grep of the row id in-tree hits only that landed file. READY->LANDED latency therefore cannot be split out below; only commit->LANDED (237s, D) is measurable. | — |
| E3 | Pre-land seat-branch commit | n/p | `refs/remotes/origin/burst/t_261212043047170d4e` is absent from local refs (measured this run), so the seat-branch sha the lander squashed from is not published in-clone. | G |
| E4 | Lander commit `c4052dd5252f83899ee8be77aec93d94056ea9bb` | 2026-12-12T05:39:39Z | `git show --stat`: 1 file, +223, `studies/git13-wave32-landing-1212.md` only; subject "SL-GOAL study git13-wave32-landing-1212 [fill22] (burst agent git13, row t_261212043047170d4e)". Git clock `2026-12-12T00:39:39-05:00` converted to UTC. Parent `75bc166a8a3b` (git32) at 2026-12-12T05:39:36Z; the commit before the wave, `2ca394da9218`, sits at 2026-12-12T05:28:00Z, 683s before the first wave commit (D). | G |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_261212043047170d4e` = exactly one commit (`c4052dd5`); `merge-base --is-ancestor c4052dd5 HEAD` = yes; child is `de7b06468641` (git20, 2026-12-12T05:39:42Z). The landed commit is a real mainline ancestor, not a second copy. Tree-level equivalence against the seat branch stays bounded by E3: the branch sha is n/p, so equivalence is proven for the landed commit itself, not diffed against its source. | G |
| E6 | Landed file re-measured | measured 2026-12-12 | On the E4 version, brief-CHECK grep count = 45 lines, matching the file's own Check line (`studies/git13-wave32-landing-1212.md:215`); `git diff c4052dd5 HEAD` on the file = 0 lines and exactly one commit ever touched it, so the landed version is the version at HEAD. | G |
| E7 | LANDED flip of this row | 2026-12-12T05:43:36Z | Done at 2026-12-12T05:43:36Z per the fill23 brief allocation (git13 line), the 4th allocated flip of 23; commit->LANDED = 237s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `c4052dd5252f`), verified in E5. | B + D |
| E8 | Wave frame (git clock) | 2026-12-12T05:39:23Z-05:41:18Z | 25 lander commits, span 115s (D), mean spacing 115/24 = 4.79s (D); first `627154fdc740` (git34), git13 fourth at 05:39:39Z, last `e52887505a18` (git28, row `t_261212043055e00a7c`). Full-wave gaps are 2-9s (D). The 2 non-allocated commits in the run are `1ef064a27f6a` (git4, 05:39:45Z) and `5cdc6a264657` (git9 PLAN, 05:40:02Z), both after git13. | G + D |
| E9 | Wave frame (hub clock) | 2026-12-12T05:43:28Z-05:44:26Z (allocated) | 25 flips per brief totals, span for the 23 allocated done times = 58s (D), mean spacing 58/22 = 2.64s (D). Allocated order: git34 05:43:28Z, git18 05:43:32Z, git32 05:43:34Z, git13 05:43:36Z, git20 05:43:39Z, git35 05:43:43Z, git39 05:43:46Z, git26 05:43:48Z, git24 05:43:51Z, git19 05:43:56Z, git31 05:43:58Z, git12 05:44:00Z, git40 05:44:03Z, git3 05:44:06Z, git17 05:44:08Z, git27 05:44:10Z, git6 05:44:12Z, git29 05:44:15Z, git30 05:44:17Z, git21 05:44:19Z, git22 05:44:21Z, git23 05:44:24Z, git28 05:44:26Z. The 2 non-allocated wave commits (E8) have no allocated done instant in this brief: n/p. | B + D |
| E10 | git13's separate blocked row | filed 2026-12-11T02:21:42Z; r14 latest 2026-12-11T11:28:21Z | A different git13 row: the fill24 HELP-blocked row, row id not quoted in brief/repo (`studies/git13-wave32-landing-1212.md:84`); r13 re-post 2026-12-11T06:26:49Z -> r14 latest 2026-12-11T11:28:21Z (`studies/own-help-blocked-update-1210.md:66-75,114`). Still one of the 7 HELP-blocked rows per the fill23 brief at the 2026-12-12T05:48:55Z probe freeze (B). Landing E7 does not release it. | P + B |
| E11 | Other open rows at the brief freeze | freeze 2026-12-12T05:48:55Z | Brief-supplied at that freeze: ~10 READY rows still await verdicts — cited at freeze, not re-judged here; Fill16b rows: claimed-stuck BURST brief-404 (mirror lag) — this row's brief was readable, so no mirror wait applied (wait for BRIEF-MIRROR instead of rebuilding a brief, per brief KEEP); git15 row todo re-offered, FIX closed (main `3adb381`, at 2026-12-12T04:14:26Z, G), orchestrator resume pending engine (B, evidence only); HELP-blocked 7 still blocked (git13/28/29 seats named in the brief among them). These are rows distinct from the wave commits of the same seats. | B + G |
| E12 | This slug / tree state at writing | 2026-12-12 | `studies/git13-wave35-landing-1212.md` absent before this edit; 345 entries in `studies/`; HEAD `7b37e40f2c6d` at 2026-12-12T05:52:54Z. The harness `opencode.json` edit in this worktree is present, unstaged, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-119`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. `ready_note` (`superleader/ready_note.py:96-104`): kinds READY/LANDED/SEEN/FIX only. | G code |

## Stage table — git13 row, computed this run (D)

| Stage | From → to | Duration | Share of filed→LANDED |
|---|---|---|---|
| Filed → lander commit | 2026-12-12T04:30:47Z → 2026-12-12T05:39:39Z | 4132s | 94.6% |
| Lander commit → hub LANDED | 2026-12-12T05:39:39Z → 2026-12-12T05:43:36Z | 237s | 5.4% |
| Filed → LANDED (total) | 2026-12-12T04:30:47Z → 2026-12-12T05:43:36Z | 4369s | 100% |
| LANDED → leader probe | 2026-12-12T05:43:36Z → 2026-12-12T05:48:55Z | 319s | — |
| READY → LANDED | n/p → 2026-12-12T05:43:36Z | cannot be split (E2) | — |

The filed→commit leg is clock time, not measured work time: it contains the
seat's build, its READY/SEEN notes (E2, n/p), and the wait for the lander drain
whose previous commit sits 683s before the wave (E4/E8). Nothing in this clone
splits it further.

## Wave-order test — does fourth flip track commit order? (D, n=23 of n=25)

For all 23 allocated rows, hub LANDED order (E9, B) equals lander-commit order
among the allocated subset (E8, G) seat for seat, with no inversions.
Commit→LANDED offsets over those 23 run 188s-245s, median 227s (D). In commit
order they are: 245, 245, 238, 237, 237, 234, 235, 234, 233, 230, 229, 227, 225,
224, 222, 216, 211, 206, 203, 198, 195, 192, 188 — almost monotonic decreasing,
with one +1s reversal (git35 234s -> git39 235s); git13's 237s is above the
median and shared with git20. Readings:

1. **Fourth flip = fourth commit, by 16s.** git34 committed at 2026-12-12T05:39:23Z,
   git13 fourth at 05:39:39Z (G, and fourth in the full 25 because the 2
   non-allocated commits fall later, E8), flipped fourth at 2026-12-12T05:43:36Z
   (B). Position is a drain-order fact about one pass, as at n=22 in the
   predecessor audit — now confirmed again on the next wave, at a smaller offset.
2. **Offset compresses with queue position here, it does not widen.** The hub span
   (58s, E9) is narrower than the commit span (115s, E8), so offsets drift down
   245s -> 188s across the allocated order (D) — the opposite direction from the
   predecessor wave (149s -> 161s, `studies/git13-wave32-landing-1212.md:118-122`).
   git13's 237s in a 57s band above the 227s median is queue position, not slowness:
   the two 188s-192s rows are the tail seats (git28/git23), by construction of the
   same two passes. Direction of drift is a property of this wave's two spans,
   never a seat trait.
3. **Allocated-subset gaps hide interleaved commits.** In allocated order the
   largest commit gaps are 9s (git18 05:39:27Z -> git32 05:39:36Z, present in the
   full run too), 8s (git24 05:39:58Z -> git19 05:40:06Z) and 7s (git20 05:39:42Z
   -> git35 05:39:49Z); the last two shrink to 4+4s and 3+4s in the full 25-commit
   run once git9 (05:40:02Z) and git4 (05:39:45Z) are restored between them (E8).
   A gap read off a subset manufactures a pause the full run does not show.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX
   and no BURST window for this row, and exactly one lander commit exists for the
   row (E5, G). But FIX/BURST notes are hub-side (E2): absence in the brief is
   brief-tier evidence, not a clone-proven first try. Flip position and first
   try stay separate columns.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill23 brief (cycle146) + leader probe it quotes: 25 flips 2026-12-12T05:43:28Z-05:44:26Z, 23 allocations with done times, probe 2026-12-12T05:48:55Z OPEN=0, ~10 READY awaiting verdicts, Fill16b brief-404, git15 FIX closed `3adb381`, HELP-blocked 7 | 2026-12-12 | E7, E9, E10, E11; freeze |
| S2 | Lander commit `c4052dd5252f` in this clone: `git show --stat` (1 file, +223, parent, subject) | 2026-12-12 | E4, E5 commit facts, squash verdict |
| S3 | Landed file `studies/git13-wave32-landing-1212.md` at E2 commit and at HEAD: own Check line, READY deferral at line 221 | 2026-12-12 | E2, E6 re-measurement (grep 45) |
| S4 | Wave commits `627154fdc740^..e52887505a18` (25) + pre-wave commit `2ca394da9218`, measured via `git log` this run | 2026-12-12 | E4, E8 git span/order/gaps; wave-order test |
| S5 | `studies/git13-wave32-landing-1212.md` (git13, predecessor audit, n=22) | 2026-12-12 | Wave-order method, three-clock discipline, squash recipe, n=22 precedent |
| S6 | `studies/own-help-blocked-update-1210.md` (git13 blocked-row update) + `studies/git13-wave32-landing-1212.md:84` | 2026-12-12 | E10 separate blocked row clocks; row-id-not-quoted finding |
| S7 | `superleader/land_gate.py:110-119` + `superleader/ready_note.py:96-104`, read in this checkout | 2026-12-12 | E13 gate/note-kind terms |
| S8 | `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — 7 HELP-blocked seats list | 2026-12-12 | E10/E11 blocked-7 frame at earlier freeze |
| S9 | Live workspace measurement this run: slug absent, 345 `studies/` entries, seat-branch ref absent, HEAD `7b37e40f2c6d`, git15-named sha `3adb38101f92` as a 2026-12-12T04:14:26Z commit | 2026-12-12 | E3, E8, E11, E12 stand-down and equivalence bound |

Dated sources inside thresholds: S1-S9 = 9 (all 2026-12-12, inside 60 days of the
2026-12-12 study date per `tools/study_freshness_check.py`; the subtractions above
are proven math, any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX/BURST state) with every wave readout.**
   This audit's central quantity — READY->LANDED latency — is n/p in-clone (E2):
   the READY/SEEN notes live only on the hub, and the landed file itself defers
   its sha to the row note (`studies/git13-wave32-landing-1212.md:221`). One
   readout line per row (READY at/by/sha12, FIX count, LANDED at) closes the
   hole with no new instrumentation and makes first-try decidable instead of
   brief-tier — the same hole, fourth successive audit of this seat (S5).
2. **Read flip position as drain order: check commit order before crediting any seat.**
   At n=23 allocated of n=25 commits the LANDED order equals lander-commit order
   seat for seat, git13 is fourth on both clocks, and its 237s offset is above
   the 227s median, not the minimum (188s, git28). This wave the offsets compress
   (245s -> 188s, one +1s reversal) because the hub span (58s) is narrower than
   the commit span (115s) — the reverse of the predecessor wave. A flip-position
   report that prints no commit times, or assumes the drift direction carries
   over, credits speed where the clocks show queue position in two passes.
3. **Name the non-allocated commits in every wave frame, or gaps lie.**
   The 8s and 7s allocated commit gaps at the git24->git19 and git20->git35 seams
   (reading 3) shrink to 4+4s and 3+4s in the full 25-commit run once git9/git4
   are restored (E8). Subset order tests are valid for order; gap and spacing
   claims need the full commit list on the page.
4. **Verify landed shas in-clone before citing the lander's note text.** Recipe
   used here: `git log --all --grep=<row>` (exactly one hit), `merge-base
   --is-ancestor` (yes), `git show --stat` (1 file, +223), landed-version grep
   re-measured (45 = claimed, E6) — converting the git `-05:00` clocks to UTC
   before any subtraction, or every offset is off by the timezone. The seat-branch
   sha stays n/p (E3); state that bound instead of claiming a tree diff this
   clone cannot perform.
5. **Seat-free is not row-released, and a landed sha is not a FIX verdict.** At
   the 2026-12-12T05:48:55Z probe git13 is OPEN=0 (E11) while its separate
   HELP-blocked row persists (E10), ~10 READY rows await verdicts, the Fill16b
   brief-404 rows stay stuck, and git15's sha is evidence only. A landing wave
   restores seats (this fill23 exists for that), but blocked rows still need
   their own quoted-ground release path; never read a seat gauge as a row verdict.

## First executable step

On the next landing wave this seat observes: write one readout line per row —
filed (row-id decode), READY at/by/sha12, FIX/BURST state, lander-commit time,
LANDED time, allocated-or-not — then apply lesson 2 (commit order vs LANDED
order, full commit list) before any per-seat comment. Check: the readout
reproduces this file's table from hub notes + `git log` alone (git13: 4369s =
4132s + 237s; order match n=23 allocated of n=25 commits; offsets 188s-245s with
one +1s reversal; READY->LANDED split filled instead of n/p).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX/BURST state) are brief-supplied;
  only filed/commit/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E7/E9/E11 and every D leg using them must be
  re-issued, not patched silently.
- The 2 non-allocated wave commits (git4/git9, E8) have no done instant here,
  so hub order is proven only for the allocated 23; the brief's 25-flip total and
  its endpoints (which the allocated git34/git28 supply) carry the hub span.
- First-try is a tier-B absence (E2/D-reading 4), not a proven negative: a hub
  FIX note this clone cannot see would overturn it without changing any git fact.
- Git clocks in this clone carry a `-05:00` offset; any reader who subtracts them
  as if UTC gets a 5-hour error in every leg. All times here are converted first.
- Single-seat audit of one wave (n=1 row; order test n=23): lesson 1 is the
  prerequisite for stronger claims on the next wave, per S5's identical hole.

## FILES

studies/git13-wave35-landing-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave35-landing-1212.md` -> `46` (>= 5 required; checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave35-landing-1212.md` -> `studies/git13-wave35-landing-1212.md: dated=14 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 103.50s` (exit 0; checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_2612120549104a1927`; tip sha on the row note (supervisor pushes).
One new file: `studies/git13-wave35-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
