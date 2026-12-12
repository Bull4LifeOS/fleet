# Eleventh flip of the wave37 25-wave: git13's landing `8c4b27b815de` — 2026-12-12

Study date: 2026-12-12
Seat: git13 · Own row studied: `t_2612120549104a1927` (SL-GOAL fill23, cycle146) · Slug: `git13-wave37-landing-1212` · This row: `t_26121206232449c15f` (SL-GOAL fill23b, cycle149)
Question: the note chain claim/SEEN -> READY -> LANDED for git13's row landed
2026-12-12T06:19:13Z, the ELEVENTH allocated flip of the 25-commit burst_lander wave, its
READY->LANDED latency and first-try status, with >=5 dated sources and a ranked
fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git13-wave37-landing-1212.md`
  is absent in this worktree, no `*wave37*` slug exists in `studies/` (390 entries), and
  `git log --all --oneline -- studies/git13-wave37-landing-1212.md` is empty, so no
  other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T06:23:03Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `406e28280acdd68a4f510f0145e637b0b03983a1` at 2026-12-12T06:53:20Z
  (G, git clock `2026-12-12T01:53:20-05:00` converted to UTC). Every count below is
  true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode,
  `-05:00` git clocks converted to UTC before any subtraction);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **P** = published in a landed predecessor file in this clone.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git13's own landed row `t_2612120549104a1927` (done 2026-12-12T06:19:13Z,
  ELEVENTH allocated flip of the 23 allocations in the 25-commit wave): its note chain
  claim/SEEN -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX-rounds; verify the lander's squash sha myself; cite the other
  open rows at the freeze; note git13's separate blocked row; end with >=5 dated
  sources and a ranked conclusion.
- BEST: reuse the wave-order method of the predecessor audit of this seat's previous
  landing (`studies/git13-wave35-landing-1212.md`, n=23 allocated of n=25 commits) and
  re-test it here at n=23 allocated of n=25 commits, naming the 2 interleaved
  non-allocated commits instead of hiding them; keep the three clocks apart (row-id
  filing, lander commit, hub LANDED) and convert the git `-05:00` clocks to UTC first;
  prove the landed sha with `--grep` + ancestor + `--stat` in-clone; leave hub-only
  notes n/p.
- DATA: filed 2026-12-12T05:49:10Z (G decode of the row id); lander commit
  `8c4b27b815de2e6c4f7eec3fdf88826c2089a35f` 2026-12-12T06:12:55Z, 1 file +237 (G);
  LANDED done 2026-12-12T06:19:13Z (B, brief allocation); wave = 25 commits
  2026-12-12T06:09:55Z-06:15:43Z (G) / 23 allocated hub flips 2026-12-12T06:18:08Z-06:20:17Z
  (B, totals), 23 of them allocated in this brief.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per the
  precedent in the landed predecessor file (`studies/git13-wave35-landing-1212.md:44-46`).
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

- `studies/git13-wave35-landing-1212.md` (this seat) — owns the audit of git13's
  previous landing (`t_261212043047170d4e`, done 2026-12-12T05:43:36Z), its stage
  table and wave-order test at n=23 of n=25; it is also the landed artifact of the
  row studied here (`t_2612120549104a1927`, commit `8c4b27b815de`), so this study
  audits that file's own landing at the next wave, it does not re-derive the
  predecessor chain.
- `studies/git13-wave32-landing-1212.md` (this seat) — owns the audit two waves
  back (`t_2612120340424554d2`, done 2026-12-12T04:27:01Z); cited only as the
  landed predecessor's ancestor.
- `studies/own-help-blocked-update-1210.md` (git13) — owns the separate blocked
  row's clocks (r13 re-post 2026-12-11T06:26:49Z, r14 latest 2026-12-11T11:28:21Z);
  cited here only to keep that row distinct from the studied row.
- `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — owns the 7 HELP-blocked
  seat list (git13/21/28/29/41/5/6) as board state; cited at this freeze only.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git13 row `t_2612120549104a1927` (SL-GOAL fill23) | 2026-12-12T05:49:10Z | Filed (row-id decode `261212054910`, the house decode validated in the predecessor). Seat git13's allocated file was `studies/git13-wave35-landing-1212.md`. | G |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed; the landed file defers them: `studies/git13-wave35-landing-1212.md:235`). Grep of the row id in-tree hits only that landed file (`:4`, `:235`). READY->LANDED latency therefore cannot be split out below; only commit->LANDED (378s, D) is measurable. | — |
| E3 | Pre-land seat-branch commit | n/p | `refs/remotes/origin/burst/t_2612120549104a1927` is absent from local refs (measured this run), so the seat-branch sha the lander squashed from is not published in-clone. | G |
| E4 | Lander commit `8c4b27b815de2e6c4f7eec3fdf88826c2089a35f` | 2026-12-12T06:12:55Z | `git show --stat`: 1 file, +237, `studies/git13-wave35-landing-1212.md` only; subject "SL-GOAL study git13-wave35-landing-1212 [fill23] (burst agent git13, row t_2612120549104a1927)". Git clock `2026-12-12T01:12:55-05:00` converted to UTC. Parent `b0fa3ec22148` (git28) at 2026-12-12T06:12:45Z; the commit before the wave, `2a2d6991d561`, sits at 2026-12-12T05:54:36Z, 919s before the first wave commit (D). | G |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_2612120549104a1927` = exactly one commit (`8c4b27b`); `merge-base --is-ancestor 8c4b27b HEAD` = yes; child is `18fd2f15791c` (git22, 2026-12-12T06:13:11Z). The landed commit is a real mainline ancestor, not a second copy. Tree-level equivalence against the seat branch stays bounded by E3: the branch sha is n/p, so equivalence is proven for the landed commit itself, not diffed against its source. | G |
| E6 | Landed file re-measured | measured 2026-12-12 | On the E4 version, brief-CHECK grep count = 46 lines, matching the file's own Check line (`studies/git13-wave35-landing-1212.md:229`); `git diff 8c4b27b HEAD` on the file = 0 lines and exactly one commit ever touched it, so the landed version is the version at HEAD. | G |
| E7 | LANDED flip of this row | 2026-12-12T06:19:13Z | Done at 2026-12-12T06:19:13Z per the fill23b brief allocation (git13 line), the 11th allocated flip of 23; commit->LANDED = 378s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `8c4b27b815de`), verified in E5. | B + D |
| E8 | Wave frame (git clock) | 2026-12-12T06:09:55Z-06:15:43Z | 25 lander commits, span 348s (D), mean spacing 348/24 = 14.5s (D); first `efb463ecee18` (git2), git13 twelfth in the full run at 06:12:55Z, last `1bea9e646745` (git40, row `t_261212054945386477`). Full-wave gaps are 5-37s (D). The 2 non-allocated commits in the run are `9a4dd8a103e9` (git3 PLAN, 06:11:33Z, before git13) and `375a53e85349` (git6 PLAN, 06:15:23Z, after git23), so git13 is 12th of 25 in commit order but 11th of the 23 allocated. | G + D |
| E9 | Wave frame (hub clock) | 2026-12-12T06:18:08Z-06:20:17Z (allocated) | 25+ flips per brief totals, span for the 23 allocated done times = 129s (D), mean spacing 129/22 = 5.86s (D). Allocated order: git2 06:18:08Z, git4 06:18:14Z, git1 06:18:21Z, git5 06:18:25Z, git7 06:18:42Z, git33 06:18:50Z, git20 06:18:55Z, git32 06:18:58Z, git26 06:19:02Z, git28 06:19:08Z, git13 06:19:13Z, git22 06:19:19Z, git12 06:19:27Z, git14 06:19:31Z, git36 06:19:36Z, git16 06:19:42Z, git19 06:19:46Z, git37 06:19:51Z, git17 06:19:54Z, git34 06:19:58Z, git23 06:20:06Z, git39 06:20:15Z, git40 06:20:17Z. The 2 non-allocated wave commits (E8) have no allocated done instant in this brief: n/p. | B + D |
| E10 | git13's separate blocked row | filed 2026-12-11T02:21:42Z; r14 latest 2026-12-11T11:28:21Z | A different git13 row: the fill24 HELP-blocked row, row id not quoted in brief/repo (`studies/git13-wave35-landing-1212.md:88`); r13 re-post 2026-12-11T06:26:49Z -> r14 latest 2026-12-11T11:28:21Z (`studies/own-help-blocked-update-1210.md:66-75,114`). Still one of the 7 HELP-blocked rows per the fill23b brief at the 2026-12-12T06:23:03Z probe freeze (B). Landing E7 does not release it. | P + B |
| E11 | Other open rows at the brief freeze | freeze 2026-12-12T06:23:03Z | Brief-supplied at that freeze: ~26 claimed git rows remain post-wave (READY-no-verdict pre-wave snapshot) — cited at freeze, not re-judged here; Fill16b/fill5b rows: claimed-stuck BURST brief-404 (mirror lag) — this row's brief was readable, so no mirror wait applied (wait for BRIEF-MIRROR instead of rebuilding a brief, per brief KEEP); git15 row todo re-offered, FIX closed (main `3adb381`, at 2026-12-12T04:14:26Z, G), orchestrator resume pending engine (B, evidence only); HELP-blocked 7 still blocked (git13/28 seats named in the brief among them). These are rows distinct from the wave commits of the same seats. | B + G |
| E12 | This slug / tree state at writing | 2026-12-12 | `studies/git13-wave37-landing-1212.md` absent before this edit; 390 entries in `studies/`; HEAD `406e28280acd` at 2026-12-12T06:53:20Z. The harness `opencode.json` edit in this worktree is present, unstaged, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-119`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. `ready_note` (`superleader/ready_note.py:96-104`): kinds READY/LANDED/SEEN/FIX only. | G code |

## Stage table — git13 row, computed this run (D)

| Stage | From → to | Duration | Share of filed→LANDED |
|---|---|---|---|
| Filed → lander commit | 2026-12-12T05:49:10Z → 2026-12-12T06:12:55Z | 1425s | 79.0% |
| Lander commit → hub LANDED | 2026-12-12T06:12:55Z → 2026-12-12T06:19:13Z | 378s | 21.0% |
| Filed → LANDED (total) | 2026-12-12T05:49:10Z → 2026-12-12T06:19:13Z | 1803s | 100% |
| LANDED → leader probe | 2026-12-12T06:19:13Z → 2026-12-12T06:23:03Z | 230s | — |
| READY → LANDED | n/p → 2026-12-12T06:19:13Z | cannot be split (E2) | — |

The filed→commit leg is clock time, not measured work time: it contains the
seat's build, its READY/SEEN notes (E2, n/p), and the wait for the lander drain
whose previous commit sits 919s before the wave (E4/E8). Nothing in this clone
splits it further.

## Wave-order test — does eleventh flip track commit order? (D, n=23 of n=25)

For all 23 allocated rows, hub LANDED order (E9, B) equals lander-commit order
among the allocated subset (E8, G) seat for seat, with no inversions.
Commit→LANDED offsets over those 23 run 274s-493s, median 368s (D). In commit
order they are: 493, 478, 461, 439, 398, 395, 394, 392, 383, 383, 378, 368, 363,
360, 358, 357, 353, 348, 329, 296, 294, 280, 274 — non-increasing throughout,
with one tie (git26 383s = git28 383s) and no reversal; git13's 378s sits 10s
above the median and is shared with no other allocated row. Readings:

1. **Eleventh allocated flip = eleventh allocated commit.** git2 committed at
   2026-12-12T06:09:55Z, git13 eleventh allocated (twelfth of the full 25,
   because the git3 PLAN commit falls before it, E8) at 06:12:55Z (G), flipped
   eleventh at 2026-12-12T06:19:13Z (B). Position is a drain-order fact about
   one pass, as at n=23 in the predecessor audit — now confirmed again on the
   next wave, at a larger offset.
2. **Offset compresses with queue position here, over a wider band.** The hub
   span (129s, E9) is narrower than the commit span (348s, E8), so offsets drift
   down 493s -> 274s across the allocated order (D) — the same direction as the
   predecessor wave (245s -> 188s, `studies/git13-wave35-landing-1212.md:123-130`)
   but over a 219s band instead of 57s. git13's 378s, 10s above the 368s median,
   is queue position, not slowness: the two 274s-280s rows are the tail seats
   (git40/git39), by construction of the same two passes. Direction of drift is
   a property of this wave's two spans, never a seat trait.
3. **Allocated-subset gaps hide interleaved commits.** In allocated order the
   largest commit gaps are 58s (git5 06:11:06Z -> git7 06:12:04Z) and 37s
   (git17 06:14:25Z -> git34 06:15:02Z); the 58s gap shrinks to 27+31s in the
   full run once git3 (06:11:33Z) is restored between them (E8). The other
   non-allocated seam, git23 06:15:12Z -> git39 06:15:35Z (23s allocated),
   is 11+12s in the full run once git6 (06:15:23Z) is restored. A gap read off
   a subset manufactures a pause the full run does not show.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX
   and no BURST window for this row, and exactly one lander commit exists for the
   row (E5, G). But FIX/BURST notes are hub-side (E2): absence in the brief is
   brief-tier evidence, not a clone-proven first try. Flip position and first
   try stay separate columns.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill23b brief (cycle149) + leader probe it quotes: 25+ flips 2026-12-12T06:18:08Z-06:20:17Z, 23 allocations with done times, probe 2026-12-12T06:23:03Z OPEN=0, ~26 claimed rows post-wave, Fill16b/fill5b brief-404, git15 FIX closed `3adb381`, HELP-blocked 7 | 2026-12-12 | E7, E9, E10, E11; freeze |
| S2 | Lander commit `8c4b27b815de` in this clone: `git show --stat` (1 file, +237, parent, subject) | 2026-12-12 | E4, E5 commit facts, squash verdict |
| S3 | Landed file `studies/git13-wave35-landing-1212.md` at E2 commit and at HEAD: own Check line, READY deferral at line 235 | 2026-12-12 | E2, E6 re-measurement (grep 46) |
| S4 | Wave commits `efb463ecee18^..1bea9e646745` (25) + pre-wave commit `2a2d6991d561`, measured via `git log` this run | 2026-12-12 | E4, E8 git span/order/gaps; wave-order test |
| S5 | `studies/git13-wave35-landing-1212.md` (git13, predecessor audit, n=23 of n=25) | 2026-12-12 | Wave-order method, three-clock discipline, squash recipe, n=23 precedent |
| S6 | `studies/own-help-blocked-update-1210.md` (git13 blocked-row update) + `studies/git13-wave35-landing-1212.md:88` | 2026-12-12 | E10 separate blocked row clocks; row-id-not-quoted finding |
| S7 | `superleader/land_gate.py:110-119` + `superleader/ready_note.py:96-104`, read in this checkout | 2026-12-12 | E13 gate/note-kind terms |
| S8 | `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — 7 HELP-blocked seats list | 2026-12-12 | E10/E11 blocked-7 frame at earlier freeze |
| S9 | Live workspace measurement this run: slug absent, 390 `studies/` entries, seat-branch ref absent, HEAD `406e28280acd`, git15-named sha `3adb38101f92` as a 2026-12-12T04:14:26Z commit | 2026-12-12 | E3, E8, E11, E12 stand-down and equivalence bound |

Dated sources inside thresholds: S1-S9 = 9 (all 2026-12-12, inside 60 days of the
2026-12-12 study date per `tools/study_freshness_check.py`; the subtractions above
are proven math, any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX/BURST state) with every wave readout.**
   This audit's central quantity — READY->LANDED latency — is n/p in-clone (E2):
   the READY/SEEN notes live only on the hub, and the landed file itself defers
   its sha to the row note (`studies/git13-wave35-landing-1212.md:235`). One
   readout line per row (READY at/by/sha12, FIX count, LANDED at) closes the
   hole with no new instrumentation and makes first-try decidable instead of
   brief-tier — the same hole, successive audit of this seat (S5).
2. **Read flip position as drain order: check commit order before crediting any seat.**
   At n=23 allocated of n=25 commits the LANDED order equals lander-commit order
   seat for seat, git13 is eleventh allocated on both clocks (twelfth of the
   full commit run), and its 378s offset is 10s above the 368s median, not the
   minimum (274s, git40). This wave the offsets compress monotonically apart
   from one tie (493s -> 274s) because the hub span (129s) is narrower than
   the commit span (348s) — the same direction as the predecessor wave, over a
   wider band. A flip-position report that prints no commit times, or assumes
   the drift direction carries over, credits speed where the clocks show queue
   position in two passes.
3. **Name the non-allocated commits in every wave frame, or gaps lie.**
   The 58s and 23s allocated commit gaps at the git5->git7 and git23->git39 seams
   (reading 3) shrink to 27+31s and 11+12s in the full 25-commit run once
   git3/git6 are restored (E8). Subset order tests are valid for order; gap and
   spacing claims need the full commit list on the page.
4. **Verify landed shas in-clone before citing the lander's note text.** Recipe
   used here: `git log --all --grep=<row>` (exactly one hit), `merge-base
   --is-ancestor` (yes), `git show --stat` (1 file, +237), landed-version grep
   re-measured (46 = claimed, E6) — converting the git `-05:00` clocks to UTC
   before any subtraction, or every offset is off by the timezone. The seat-branch
   sha stays n/p (E3); state that bound instead of claiming a tree diff this
   clone cannot perform.
5. **Seat-free is not row-released, and a landed sha is not a FIX verdict.** At
   the 2026-12-12T06:23:03Z probe git13 is OPEN=0 (E11) while its separate
   HELP-blocked row persists (E10), ~26 claimed rows remain post-wave, the
   Fill16b/fill5b brief-404 rows stay stuck, and git15's sha is evidence only.
   A landing wave restores seats (this fill23b exists for that), but blocked
   rows still need their own quoted-ground release path; never read a seat
   gauge as a row verdict.

## First executable step

On the next landing wave this seat observes: write one readout line per row —
filed (row-id decode), READY at/by/sha12, FIX/BURST state, lander-commit time,
LANDED time, allocated-or-not — then apply lesson 2 (commit order vs LANDED
order, full commit list) before any per-seat comment. Check: the readout
reproduces this file's table from hub notes + `git log` alone (git13: 1803s =
1425s + 378s; order match n=23 allocated of n=25 commits; offsets 274s-493s
non-increasing with one tie; READY->LANDED split filled instead of n/p).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX/BURST state) are brief-supplied;
  only filed/commit/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E7/E9/E11 and every D leg using them must be
  re-issued, not patched silently.
- The 2 non-allocated wave commits (git3/git6 PLANs, E8) have no done instant
  here, so hub order is proven only for the allocated 23; the brief's 25+-flip
  total and its endpoints (which the allocated git2/git40 supply) carry the hub
  span.
- First-try is a tier-B absence (E2/D-reading 4), not a proven negative: a hub
  FIX note this clone cannot see would overturn it without changing any git fact.
- Git clocks in this clone carry a `-05:00` offset; any reader who subtracts them
  as if UTC gets a 5-hour error in every leg. All times here are converted first.
- Single-seat audit of one wave (n=1 row; order test n=23): lesson 1 is the
  prerequisite for stronger claims on the next wave, per S5's identical hole.

## FILES

studies/git13-wave37-landing-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave37-landing-1212.md` -> `46` (>= 5 required; checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave37-landing-1212.md` -> `studies/git13-wave37-landing-1212.md: dated=14 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed, 2 warnings in 229.16s (0:03:49)` (exit 0; checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_26121206232449c15f`; tip sha on the row note (supervisor pushes).
One new file: `studies/git13-wave37-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
