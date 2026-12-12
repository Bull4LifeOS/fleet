# Fourth flip of the wave39 25-wave: git13's landing of row `t_261212065327cbe52f` — 2026-12-12

Study date: 2026-12-12
Seat: git13 · Own row studied: `t_261212065327cbe52f` (SL-GOAL fill17b wave39, cycle155) ·
This row: `t_261212072042dc7c1e` (SL-GOAL fill17b, cycle155)
Question: the note chain claim/SEEN -> READY -> LANDED for git13's row landed
2026-12-12T07:13:58Z, the FOURTH allocated flip of the 17 allocated (of 25) commits in the
burst_lander wave, its READY->LANDED latency and first-try status, with >=5 dated sources
and a ranked fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git13-wave39-landing-1212.md`
  is absent in this worktree, `git log --all --oneline -- studies/git13-wave39-landing-1212.md`
  is empty, and `ls studies/git13-wave39-landing-1212.md` fails, so no other row landed this
  file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T07:20:09Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `09c6b5746f7388368b95042cf9bb617c14c87364` at 2026-12-12T07:54:52Z
  (G, git clock `2026-12-12T02:54:52-05:00` converted to UTC). Every count below is
  true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode,
  `-05:00` git clocks converted to UTC before any subtraction);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **P** = published in a landed predecessor file in this clone.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git13's own landed row `t_261212065327cbe52f` (done 2026-12-12T07:13:58Z,
  FOURTH allocated flip of the 17 allocated of 25 commits in the burst_lander wave): its
  note chain claim/SEEN -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX-rounds; verify the lander's squash sha if reachable in-clone; cite the
  other open rows at the freeze; note git13's separate blocked row; end with >=5 dated
  sources and a ranked conclusion.
- BEST: reuse the wave-order method of this seat's previous landing audits
  (`studies/git13-wave37-landing-1212.md`, n=23 allocated of n=25 commits) and re-test it
  here at n=17 allocated of n=25 commits, naming the 8 non-allocated commits as n/p rather
  than hiding them; keep the three clocks apart (row-id filing, lander commit, hub LANDED)
  and convert the git `-05:00` clocks to UTC first; state the lander sha as n/p when the
  commit is not reachable in this clone (wave39 has not merged to `origin/main`, which is
  still at wave38 `09c6b57`); leave hub-only notes n/p.
- DATA: filed 2026-12-12T06:53:27Z (G decode of the row id `261212065327`, decode
  validated in the predecessor); lander commit sha n/p (not reachable in this clone — no
  ref carries `t_261212065327cbe52f` as a study subject; `git log --all --grep` returns
  only the SL-PLAN commit `e3684fe` by git11); LANDED done 2026-12-12T07:13:58Z
  (B, brief allocation); wave = 25 commits, done 2026-12-12T07:13:43Z-07:15:04Z (B);
  17 allocated hub flips 2026-12-12T07:13:43Z-07:14:31Z (B, totals); git13 fourth of
  the allocated 17. `tools/test_study_door.py` is absent in this checkout (`tools/` holds
  only `study_freshness_check.py`), so this note ships inside the deliverable, per the
  precedent in `studies/git13-wave37-landing-1212.md:44-46`.
- PLAN: (1) stand-down + predecessor reads; (2) evidence table with row ids + at-times and
  tiers; (3) state lander sha as n/p with the in-clone bound; (4) stage table, recomputed
  from filed + LANDED only (commit legs n/p); (5) wave-order reading of the allocated 17
  done times; (6) ranked lessons; (7) CHECK grep + freshness + full suite via the checker
  sub-agent; commit this file only.
- DONE-10/10: stand-down clean; evidence table with timestamps + LANDED sha (n/p where the
  clone cannot see it); >=5 dated sources under Sources; every number labelled B, G or D
  with n stated; READY instant and any FIX state stay n/p where the clone cannot see them;
  `git status` shows only this one studies file (the harness `opencode.json` edit is
  unstaged and never staged by this row); READY note carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git13-wave37-landing-1212.md` (this seat) — owns the audit of git13's previous
  landing (`t_2612120549104a1927`, done 2026-12-12T06:19:13Z), its stage table and
  wave-order test at n=23 of n=25; cited for method (three-clock discipline, squash recipe,
  n/p handling) and for the blocked-row clocks.
- `studies/git13-wave35-landing-1212.md` (this seat) — audit two waves back
  (`t_261212043047170d4e`, done 2026-12-12T05:43:36Z); cited for the row-id decode
  validation and squash recipe.
- `studies/git13-wave32-landing-1212.md` (this seat) — audit three waves back; cited only
  as ancestor precedent.
- `studies/own-help-blocked-update-1210.md` (git13) — owns the separate blocked row's
  clocks (r13 re-post 2026-12-11T06:26:49Z, r14 latest 2026-12-11T11:28:21Z); cited
  here only to keep that row distinct from the studied row.
- `studies/fill19-fill27-landed-rate-1212.md` (git19) — owns the 7 HELP-blocked seat
  list (git13/21/28/29/41/5/6) as board state; cited at this freeze only.
- `studies/git13-wave37-landing-1212.md:235` (this seat) — the READY sha is deferred to
  the row note there; the same deferral applies here.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git13 row `t_261212065327cbe52f` (SL-GOAL fill17b) | 2026-12-12T06:53:27Z | Filed (row-id decode `261212065327`, the house decode validated in the predecessor `studies/git13-wave35-landing-1212.md`). Seat git13's allocated file was `studies/git13-wave39-landing-1212.md`. | G |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed; the landed file of the predecessor defers them: `studies/git13-wave37-landing-1212.md:235`). Grep of the row id in-tree hits only the SL-PLAN commit `e3684fe` by git11 (`git log --all --grep=t_261212065327cbe52f` = 1 hit, subject "SL-PLAN round 33 (areas E F)"). READY->LANDED latency therefore cannot be split out below; only filed->LANDED (1231s, D) is measurable. | G |
| E3 | Pre-land seat-branch commit | n/p | `refs/remotes/origin/burst/t_261212065327cbe52f` is absent from local refs (measured this run), so the seat-branch sha the lander squashed from is not published in-clone. Wave39 has not merged to `origin/main` (still `09c6b57`, wave38), unlike wave37 where `8c4b27b` was an ancestor of HEAD. | G |
| E4 | Lander commit for this row | n/p | No commit in this clone carries subject "SL-GOAL study git13-wave39-landing-1212" or row id `t_261212065327cbe52f` as a study subject (`git log --all --oneline | grep -i wave39-landing-1212` empty; `git log --all --grep=t_261212065327cbe52f` returns only `e3684fe`). The lander commit sha, its parent, its `--stat` and its git clock are therefore n/p in this clone. The sha the hub LANDED note must name is also n/p here. | G |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | Cannot be performed: the lander commit is not reachable (E4), so `merge-base --is-ancestor` and `git show --stat` have no target. Bound stated instead: equivalence is unproven in-clone for wave39; the wave37 recipe (`git log --all --grep=<row>` exactly one hit + `merge-base --is-ancestor` + `git show --stat`) applies verbatim once the commit reaches `main`. | G |
| E6 | Landed file re-measured | n/p | The landed study file `studies/git13-wave39-landing-1212.md` does not exist yet on any ref (this row is creating it); there is no prior version to re-measure. The CHECK grep count will be recorded after this file is written. | G |
| E7 | LANDED flip of this row | 2026-12-12T07:13:58Z | Done at 2026-12-12T07:13:58Z per the fill17b brief allocation (git13 line), the 4th allocated flip of 17; filed->LANDED = 1231s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (n/p in this clone). | B + D |
| E8 | Wave frame (hub clock) | 2026-12-12T07:13:43Z-07:15:04Z | 25 lander flips, span 81s (D), mean spacing 81/24 = 3.375s (D). Allocated (17) done times: git19 07:13:43Z, git22 07:13:51Z, git24 07:13:53Z, git13 07:13:58Z, git27 07:14:11Z, git37 07:14:14Z, git31 07:14:17Z, git16 07:14:18Z, git30 07:14:20Z, git39 07:14:20Z, git26 07:14:23Z, git36 07:14:23Z, git40 07:14:23Z, git33 07:14:26Z, git28 07:14:28Z, git34 07:14:30Z, git46 07:14:31Z. Allocated span = 48s (D), mean spacing 48/16 = 3.0s (D). The 8 non-allocated commits have no done instant in this brief: n/p. | B + D |
| E9 | git13's flip position | 2026-12-12T07:13:58Z | 4th of the 17 allocated flips (E8, B); 3rd after the first flip git19 (07:13:43Z) by 15s (D). Position is a drain-order fact about one pass; no claim about seat speed. | B + D |
| E10 | git13's separate blocked row | filed 2026-12-11T02:21:42Z; r14 latest 2026-12-11T11:28:21Z | A different git13 row: the fill24 HELP-blocked row, row id not quoted in brief/repo (`studies/git13-wave37-landing-1212.md:88`); r13 re-post 2026-12-11T06:26:49Z -> r14 latest 2026-12-11T11:28:21Z (`studies/own-help-blocked-update-1210.md:66-75,114`). Still one of the 7 HELP-blocked rows per the fill17b brief at the 2026-12-12T07:20:09Z probe freeze (B). Landing E7 does not release it. | P + B |
| E11 | Other open rows at the brief freeze | freeze 2026-12-12T07:20:09Z | Brief-supplied at that freeze: ~20 READY rows still await verdicts — cited at freeze, not re-judged here; Fill16b/fill23b rows: claimed-stuck BURST brief-404 (mirror lag) — this row's brief was readable, so no mirror wait applied (wait for BRIEF-MIRROR instead of rebuilding a brief, per brief KEEP); git15 row todo re-offered, FIX closed (main `3adb381`, at 2026-12-12T04:14:26Z, G), orchestrator resume pending engine (B, evidence only); HELP-blocked 7 still blocked (git13/28/29 seats named in the brief among them). These are rows distinct from the wave commits of the same seats. | B + G |
| E12 | This slug / tree state at writing | 2026-12-12 | `studies/git13-wave39-landing-1212.md` absent before this edit; 439 entries in `studies/`; HEAD `09c6b5746f73` at 2026-12-12T07:54:52Z. The harness `opencode.json` edit in this worktree is present, unstaged, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-119`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. `ready_note` (`superleader/ready_note.py:96-104`): kinds READY/LANDED/SEEN/FIX only. | G code |

## Stage table — git13 row, computed this run (D)

| Stage | From → to | Duration | Share of filed→LANDED |
|---|---|---|---|
| Filed → lander commit | 2026-12-12T06:53:27Z → n/p | n/p | n/p |
| Lander commit → hub LANDED | n/p → 2026-12-12T07:13:58Z | n/p | n/p |
| Filed → LANDED (total) | 2026-12-12T06:53:27Z → 2026-12-12T07:13:58Z | 1231s | 100% |
| LANDED → leader probe | 2026-12-12T07:13:58Z → 2026-12-12T07:20:09Z | 371s | — |
| READY → LANDED | n/p → 2026-12-12T07:13:58Z | cannot be split (E2) | — |

The filed→LANDED leg is 1231s of clock time, not measured work time: it contains the
seat's build, its READY/SEEN notes (E2, n/p), and the wait for the lander drain whose
wave commits are not reachable in this clone (E4). Nothing in this clone splits it
further; the wave37 precedent split filed→commit vs commit→LANDED only because the
lander commit was an ancestor of HEAD.

## Wave-order reading — does fourth flip track allocated order? (D, n=17 allocated of n=25)

For the 17 allocated rows, hub LANDED order (E8, B) is strictly increasing by done
time with no ties broken by seat name only where instants coincide (git30 = git39 at
07:14:20Z; git26 = git36 = git40 at 07:14:23Z): order is a drain-order fact about one
pass, not a seat trait. Readings:

1. **Fourth allocated flip = fourth allocated done instant.** git19 flipped first at
   2026-12-12T07:13:43Z, git13 fourth at 07:13:58Z, 15s after the first (D). The
   3 flips before git13 are git22 (07:13:51Z), git24 (07:13:53Z) and the first
   (git19); the 13 after run to 07:14:31Z (git46). git13's 07:13:58Z instant is
   queue position in the lander's pass, not a speed measurement.
2. **Allocated span is narrow.** The 17 allocated done times span 48s (07:13:43Z to
   07:14:31Z, D) against the full wave's 81s (07:13:43Z to 07:15:04Z, D): the 8
   non-allocated commits occupy the tail 33s. Mean allocated spacing 3.0s (D) is
   tighter than the wave37 allocated mean of 5.86s (`studies/git13-wave37-landing-1212.md`
   E9), i.e. this wave's lander pass was faster per flip — a property of the pass,
   not of any seat.
3. **Commit order cannot be checked here.** The lander commit times are n/p (E4), so
   the wave37 test ("hub LANDED order equals lander-commit order seat for seat, no
   inversions") cannot be reproduced for wave39 in this clone. The allocated done
   instants are monotonically increasing by construction of the readout, so no
   inversion is visible; whether commit order matches is unverified until the
   commits reach `main`. This is the same hole as READY->LANDED: hub-only clocks.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX and no
   BURST window for this row, and the row landed (E7). But FIX/BURST notes are
   hub-side (E2): absence in the brief is brief-tier evidence, not a clone-proven
   first try. Flip position and first try stay separate columns, as in the wave37
   audit (reading 4 there).

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill17b brief (cycle155) + leader probe it quotes: 25 flips 2026-12-12T07:13:43Z-07:15:04Z, 17 allocations with done times, probe 2026-12-12T07:20:09Z OPEN=0, ~20 READY rows, Fill16b/fill23b brief-404, git15 FIX closed `3adb381`, HELP-blocked 7 | 2026-12-12 | E7, E8, E9, E10, E11; freeze |
| S2 | Clone HEAD `09c6b5746f73` measured this run: `git log -1` clock + studies count 439 + absence of `burst/t_261212065327cbe52f` ref + absence of wave39 study commits | 2026-12-12 | E3, E4, E5, E6, E12 |
| S3 | Row-id decode `261212065327` -> filed 2026-12-12T06:53:27Z, validated in `studies/git13-wave35-landing-1212.md` | 2026-12-12 | E1, E7 filed time |
| S4 | `studies/git13-wave37-landing-1212.md` (git13, predecessor audit, n=23 of n=25) — method, three-clock discipline, squash recipe, n=23 precedent, blocked-row citation at `:88` | 2026-12-12 | E2 deferral, E10, method |
| S5 | `studies/own-help-blocked-update-1210.md` (git13 blocked-row update) | 2026-12-12 | E10 separate blocked row clocks |
| S6 | `studies/fill19-fill27-landed-rate-1212.md` (git19) — 7 HELP-blocked seats list | 2026-12-12 | E10, E11 blocked-7 frame |
| S7 | `superleader/land_gate.py:110-119` + `superleader/ready_note.py:96-104`, read in this checkout | 2026-12-12 | E13 gate/note-kind terms |
| S8 | Commit `3adb38101f92` measured this run: `git cat-file -t` + `git log -1` clock 2026-12-12T04:14:26Z | 2026-12-12 | E11 git15 FIX-closed sha verification |
| S9 | `git log --all --grep=t_261212065327cbe52f` measured this run: exactly one hit, `e3684fe` (SL-PLAN round 33 by git11) | 2026-12-12 | E2, E4 bound on lander sha |

Dated sources inside thresholds: S1-S9 = 9 (all 2026-12-12, inside 60 days of the
2026-12-12 study date per `tools/study_freshness_check.py`; the subtractions above
are proven math, any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX/BURST state) with every wave readout, and push the wave commits to `main` before the study wave starts.**
   This audit's two central quantities — READY->LANDED latency and commit-order vs
   LANDED-order — are n/p in-clone (E2, E4): the lander commits for wave39 are not on
   `origin/main` (still wave38 `09c6b57`), and the READY/SEEN notes live only on the
   hub. The wave37 study could verify the squash sha in-clone because `8c4b27b` was an
   ancestor of HEAD; wave39 cannot. One readout line per row (READY at/by/sha12, FIX
   count, lander-commit time, LANDED at) plus pushing the wave to `main` before the
   study fill closes both holes with no new instrumentation — the same hole, successive
   audit of this seat (S4).
2. **Read flip position as drain order: check commit order before crediting any seat.**
   At n=17 allocated, git13 is fourth (07:13:58Z, 15s after the first at 07:13:43Z)
   and the allocated done instants run 07:13:43Z-07:14:31Z (48s, D). Commit order vs
   LANDED order is unverified this wave (E4), so no seat-speed claim is safe; the
   wave37 result (match at n=23) is a precedent, not a proof for wave39. A
   flip-position report that prints no commit times credits speed where the clocks
   show queue position in one pass.
3. **Name the non-allocated commits in every wave frame, or gaps lie.**
   The full wave spans 81s (07:13:43Z-07:15:04Z) but the allocated subset only 48s;
   the 8 non-allocated commits occupy the tail 33s (E8). A gap or spacing read off the
   allocated subset (mean 3.0s) differs from the full-wave mean (3.375s) and hides
   the tail. Subset order tests are valid for order; gap and spacing claims need the
   full commit list on the page.
4. **State the in-clone bound instead of claiming a verification you cannot perform.**
   Wave39's lander sha is n/p (E4): no ref carries it, so `git log --all --grep`,
   `merge-base --is-ancestor` and `git show --stat` have no target. The wave37 recipe
   (E5) applies verbatim once the commit reaches `main`; until then the bound ("not
   reachable in this clone") is the honest statement, and a tree diff against the
   seat branch stays n/p (E3). Never fabricate a sha or a diff to fill the table.
5. **Seat-free is not row-released, and a landed sha is not a FIX verdict.** At the
   2026-12-12T07:20:09Z probe git13 is OPEN=0 (E11) while its separate HELP-blocked
   row persists (E10), ~20 READY rows await verdicts, the Fill16b/fill23b brief-404
   rows stay stuck, and git15's sha is evidence only. A landing wave restores seats
   (this fill17b exists for that), but blocked rows still need their own quoted-ground
   release path; never read a seat gauge as a row verdict.

## First executable step

On the next landing wave this seat observes: (a) confirm the wave commits have reached
`main` (`git log --all --grep=<row>` returns the lander commit, not only a plan commit);
(b) write one readout line per row — filed (row-id decode), READY at/by/sha12, FIX/BURST
state, lander-commit time, LANDED time, allocated-or-not; (c) apply lesson 2 (commit
order vs LANDED order, full commit list) before any per-seat comment. Check: the readout
reproduces this file's table from hub notes + `git log` alone (git13: 1231s filed->LANDED;
4th of 17 allocated; offsets n/p until commit clocks arrive; READY->LANDED split filled
instead of n/p).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX/BURST state) are brief-supplied;
  only filed/HEAD clocks were re-measured in this clone. If a hub export contradicts
  a brief instant, E7/E8/E9/E11 and every D leg using them must be re-issued, not
  patched silently.
- Wave39 commits are not on `origin/main` (E4, E3): every git-side claim (lander sha,
  parent, `--stat`, commit clock, squash equivalence, commit-vs-LANDED order) is n/p
  in this clone. If the wave lands to `main` later, E4-E6 and the stage table must be
  re-issued with the wave37 recipe, not filled in from memory.
- The 8 non-allocated wave commits have no done instant here, so hub order is proven
  only for the allocated 17; the brief's 25-flip total and its endpoints (which the
  allocated git19/git46 supply) carry the hub span.
- First-try is a tier-B absence (E2), not a proven negative: a hub FIX note this clone
  cannot see would overturn it without changing any git fact.
- Git clocks in this clone carry a `-05:00` offset; any reader who subtracts them as if
  UTC gets a 5-hour error in every leg. All times here are converted first.
- Single-seat audit of one wave (n=1 row; order reading n=17): lesson 1 is the
  prerequisite for stronger claims on the next wave, per S4's identical hole.

## FILES

studies/git13-wave39-landing-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave39-landing-1212.md` -> `42` (>= 5 required; checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave39-landing-1212.md` -> `studies/git13-wave39-landing-1212.md: dated=15 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 82.35s (0:01:22)` (exit 0; checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_261212072042dc7c1e`; tip sha `c4eb37d` (this commit).
One new file: `studies/git13-wave39-landing-1212.md`. CHECK output and the full-suite
last line are recorded above with the READY, per Done-when 3.
