# Second flip of the wave29 25-wave: git13's landing `5ce4a3824090` — 2026-12-12

Study date: 2026-12-12
Seat: git13 · Own row studied: `t_26121202345391d303` (SL-GOAL fill20, cycle125 replacements) · Slug: `git13-wave29-landing-1212` · This row: `t_2612120340424554d2` (SL-GOAL fill24b, cycle133 replacements)
Question: the note chain claim/SEEN -> READY -> LANDED for git13's row landed
2026-12-12T03:28:48Z, the SECOND flip of the 25-row burst_lander wave, its
READY->LANDED latency and first-try status, with >=5 dated sources and a ranked
fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git13-wave29-landing-1212.md`
  is absent in this worktree, no `*wave29*` slug exists in `studies/` (253 entries), and
  `git log --all --oneline -- studies/git13-wave29-landing-1212.md` is empty, so no
  other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T03:40:27Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `a6574fd0790296ab6ce0027754260338c5213d8e` at 2026-12-12T03:53:11Z
  (G). Every count below is true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git13's own landed row `t_26121202345391d303` (done 2026-12-12T03:28:48Z,
  SECOND flip of the 25-wave): its note chain claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at, READY->LANDED latency, first-try or FIX-rounds; verify the lander's
  squash sha myself; cite the other open rows at the freeze; note git13's separate
  blocked row; end with >=5 dated sources and a ranked conclusion.
- BEST: reuse the wave-order method of the predecessor audit of this seat's previous
  landing (`studies/git13-wave27-firstflip-1212.md`, n=20 of n=25) and re-test it here
  at n=24 of n=25; keep the three clocks apart (row-id filing, lander commit, hub
  LANDED); prove the landed sha with `--grep` + ancestor + `--stat` in-clone; leave
  hub-only notes n/p.
- DATA: filed 2026-12-12T02:34:53Z (G decode of the row id); lander commit
  `5ce4a3824090f03bbdf11367ec5425dddf36d295` 2026-12-12T03:24:56Z, 1 file +213 (G);
  LANDED done 2026-12-12T03:28:48Z (B, brief allocation); wave = 25 commits
  2026-12-12T03:24:53Z-03:26:33Z (G) / 25 hub flips from 2026-12-12T03:28:45Z (B, totals).
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per the
  precedent in the landed predecessor file (`studies/git13-wave27-firstflip-1212.md:37-39`).
- PLAN: (1) stand-down + predecessor reads; (2) evidence table with row ids +
  at-times and tiers; (3) verify squash equivalence in-clone; (4) stage table,
  recomputed; (5) wave-order test (commit order vs LANDED order, n=24 allocated
  done times of n=25 commits); (6) ranked lessons; (7) CHECK grep + freshness +
  full suite via the checker sub-agent; commit this file only.
- DONE-10/10: stand-down clean; evidence table with timestamps + LANDED sha;
  >=5 dated sources under Sources; every number labelled B, G or D with n stated;
  READY instant and any FIX state stay n/p where the clone cannot see them;
  `git status` shows only this one studies file; READY note carries branch/sha +
  CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git13-wave27-firstflip-1212.md` (this seat) — owns the audit of git13's
  previous landing (`t_2612120133104b2e1c`, done 2026-12-12T02:27:41Z), its stage
  table and wave-order test at n=20; this study audits that file's own landing at
  the next wave, it does not re-derive the predecessor chain.
- `studies/git13-h19-landing-1212.md` (this seat) — owns the chain two waves back
  into the 2026-12-12T01:27:17Z landing; cited only as the landed file's ancestor.
- `studies/own-help-blocked-update-1210.md` (git13) — owns the separate blocked
  row's clocks (r13 re-post 2026-12-11T06:26:49Z, r14 latest 2026-12-11T11:28:21Z);
  cited here only to keep that row distinct from the studied row.
- `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — owns the 7 HELP-blocked
  seat list (git13/21/28/29/41/5/6) as board state; cited at this freeze only.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git13 row `t_26121202345391d303` (SL-GOAL fill20) | 2026-12-12T02:34:53Z | Filed (row-id decode `261212023453`, the house decode validated in the predecessor). Seat git13's allocated file was `studies/git13-wave27-firstflip-1212.md`. | G |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed; the landed file defers them: `studies/git13-wave27-firstflip-1212.md:72`). Grep of the row id in-tree hits only that landed file. READY->LANDED latency therefore cannot be split out below; only commit->LANDED (232s, D) is measurable. | — |
| E3 | Pre-land seat-branch commit | n/p | `refs/remotes/origin/burst/t_26121202345391d303` is absent from local refs (measured this run), so the seat-branch sha the lander squashed from is not published in-clone. | G |
| E4 | Lander commit `5ce4a3824090f03bbdf11367ec5425dddf36d295` | 2026-12-12T03:24:56Z | `git show --stat`: 1 file, +213, `studies/git13-wave27-firstflip-1212.md` only; subject "SL-GOAL study git13-wave27-firstflip-1212 [fill20] (burst agent git13, row t_26121202345391d303)". Parent `6fcf5e0cd363` (git36) at 2026-12-12T03:24:53Z is the wave's first commit; the commit before the wave, `355727ad1f54` (git14), sits at 2026-12-12T03:11:07Z, 826s before the wave (D). | G |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_26121202345391d303` = exactly one commit (`5ce4a382`); `merge-base --is-ancestor 5ce4a382 HEAD` = yes; child is `08cce03e60e8` (git26, 2026-12-12T03:24:58Z). The landed commit is a real mainline ancestor, not a second copy. Tree-level equivalence against the seat branch stays bounded by E3: the branch sha is n/p, so equivalence is proven for the landed commit itself, not diffed against its source. | G |
| E6 | Landed file re-measured | measured 2026-12-12 | On the E4 version, brief-CHECK grep count = 45, matching the file's own Check line (`studies/git13-wave27-firstflip-1212.md:205`); `git diff 5ce4a382 HEAD` on the file = 0 lines and exactly one commit ever touched it, so the landed version is the version at HEAD. | G |
| E7 | LANDED flip of this row | 2026-12-12T03:28:48Z | Done at 2026-12-12T03:28:48Z per the fill24b brief allocation (git13 line), the SECOND flip of the 25-wave; commit->LANDED = 232s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `5ce4a3824090`), verified in E5. | B + D |
| E8 | Wave frame (git clock) | 2026-12-12T03:24:53Z-03:26:33Z | 25 lander commits, span 100s (D), mean spacing 100/24 = 4.17s (D); first `6fcf5e0c` (git36), git13 second at 03:24:56Z, last `8818f13a4127` (git6, row `t_2612120253140d8cbe`). Gaps are 2-6s except 11s before git50 (03:26:00Z->03:26:11Z) and 12s before git22 (03:26:15Z->03:26:27Z) near the tail (D). | G + D |
| E9 | Wave frame (hub clock) | 2026-12-12T03:28:45Z-03:29:51Z (allocated) | 25 flips per brief totals, span for the 24 allocated done times = 66s (D), mean spacing 66/23 = 2.87s (D). Allocated order: git36 03:28:45Z, git13 03:28:48Z, git26 03:28:51Z, git49 03:28:54Z, git39 03:28:57Z, git23 03:28:59Z, git1 03:29:02Z, git37 03:29:05Z, git35 03:29:08Z, git38 03:29:11Z, git34 03:29:14Z, git46 03:29:17Z, git33 03:29:20Z, git32 03:29:23Z, git43 03:29:26Z, git27 03:29:29Z, git28 03:29:32Z, git21 03:29:35Z, git30 03:29:38Z, git40 03:29:41Z, git50 03:29:44Z, git25 03:29:46Z, git22 03:29:49Z, git24 03:29:51Z. The 25th commit (git6) has no allocated done instant in this brief: n/p. | B + D |
| E10 | git13's separate blocked row | filed 2026-12-11T02:21:42Z; r14 latest 2026-12-11T11:28:21Z | A different git13 row: the fill24 HELP-blocked row, row id not quoted in brief/repo (`tests/test_help_blocked_release_1210.py:133`); r13 re-post 2026-12-11T06:26:49Z -> r14 latest 2026-12-11T11:28:21Z (`studies/own-help-blocked-update-1210.md:66-75`). Still one of the 7 HELP-blocked rows per the fill24b brief at the 2026-12-12T03:40:27Z probe freeze (B; last in-clone board evidence is the 2026-12-12T02:34:33Z probe in the predecessor, E11/S1). Landing E7 does not release it. | P + B |
| E11 | Other open rows at the brief freeze | freeze 2026-12-12T03:40:27Z | Brief-supplied at that freeze: 7 READY rows still await verdicts (git2/git3/git4/git5/git7/git8/git29) — cited at freeze, not re-judged here; Fill15/fill3/fill2 rows: 20 claimed-stuck BURST brief-404 (mirror lag) — this row's brief was readable, so no mirror wait applied; git15 row: pause applied, FIX landed on fleet main `405c3d3cb493` at 2026-12-12T03:33:12Z (G) with proof pending the next burst run (B, evidence only); HELP-blocked 7 still blocked (git13/21/28 seats named in the brief among them). These are rows distinct from the wave commits of the same seats. | B + G |
| E12 | This slug / tree state at writing | 2026-12-12 | `studies/git13-wave29-landing-1212.md` absent before this edit; 253 entries in `studies/`; HEAD `a6574fd07902` at 2026-12-12T03:53:11Z. The harness `opencode.json` edit in this worktree is present, unstaged, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-118`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. `ready_note` (`superleader/ready_note.py:96-104`): kinds READY/LANDED/SEEN/FIX only. | G code |

## Stage table — git13 row, computed this run (D)

| Stage | From → to | Duration | Share of filed→LANDED |
|---|---|---|---|
| Filed → lander commit | 2026-12-12T02:34:53Z → 2026-12-12T03:24:56Z | 3003s | 92.8% |
| Lander commit → hub LANDED | 2026-12-12T03:24:56Z → 2026-12-12T03:28:48Z | 232s | 7.2% |
| Filed → LANDED (total) | 2026-12-12T02:34:53Z → 2026-12-12T03:28:48Z | 3235s | 100% |
| LANDED → leader probe | 2026-12-12T03:28:48Z → 2026-12-12T03:40:27Z | 699s | — |
| READY → LANDED | n/p → 2026-12-12T03:28:48Z | cannot be split (E2) | — |

The filed→commit leg is clock time, not measured work time: it contains the
seat's build, its READY/SEEN notes (E2, n/p), and the wait for the lander drain
whose previous commit sits 826s before the wave (E4/E8). Nothing in this clone
splits it further.

## Wave-order test — does second flip track commit order? (D, n=24 of n=25)

For all 24 allocated rows, hub LANDED order (E9, B) equals lander-commit order
(E8, G) seat for seat, with no inversions. Commit→LANDED offsets over those 24
run 200s-233s, median 230.5s (D); git13's 232s is one of four rows at exactly
232s (git36, git13, git23, git46) and sits above the median — the smallest
offsets are the tail rows (git24 200s, git22 202s). Readings:

1. **Second flip = second commit, by 3s.** git36 committed at 2026-12-12T03:24:53Z,
   git13 three seconds later (G), and flipped second at 2026-12-12T03:28:48Z (B),
   with a twin 232s offset (D). Second position is a drain-order fact about one
   pass, as at n=20 in the predecessor audit — now confirmed on a third wave.
2. **Offset is not speed.** git13's 232s sits in a 33s offset band (200s-233s, D)
   produced by near-uniform ~3s hub spacing against widening commit gaps at the
   tail (11s, 12s, E8). Crediting the head seats with speed inverts the evidence:
   every row waited out the same ~3.5-4 minute drain spacing.
3. **Tail commit gaps compress offsets, hub gaps do not widen.** Commits pause
   12s before git22 (E8, G) yet hub flips continue at 3s spacing (git25
   03:29:46Z -> git22 03:29:49Z, B), so offsets compress 233s -> 200s across the
   tail (D). The hub clock is paced by the flip loop, not by commit arrival —
   offsets measure queue position in two different passes, not per-row work.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX
   and no BURST window for this row, and exactly one lander commit exists for the
   row (E5, G). But FIX/BURST notes are hub-side (E2): absence in the brief is
   brief-tier evidence, not a clone-proven first try. Flip position and first
   try stay separate columns.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill24b brief (cycle133) + leader probe it quotes: 25 flips from 2026-12-12T03:28:45Z, 24 allocations with done times, probe 2026-12-12T03:40:27Z OPEN=0, 7 READY awaiting verdicts, git15 FIX `405c3d3`, HELP-blocked 7 | 2026-12-12 | E7, E9, E10, E11; freeze |
| S2 | Lander commit `5ce4a3824090` in this clone: `git show --stat` (1 file, +213, parent, subject) | 2026-12-12 | E4, E5 commit facts, squash verdict |
| S3 | Landed file `studies/git13-wave27-firstflip-1212.md` at E2 commit and at HEAD: own Check line, READY deferral at line 72 | 2026-12-12 | E2, E6 re-measurement (grep 45) |
| S4 | Wave commits `355727ad1f54^..8818f13a4127` (25) + pre-wave parent, measured via `git log` this run | 2026-12-12 | E4, E8 git span/order/gaps; wave-order test |
| S5 | `studies/git13-wave27-firstflip-1212.md` (git13, second flip's predecessor audit, n=20) | 2026-12-12 | Wave-order method, three-clock discipline, squash recipe, n=20 precedent at :100-125 |
| S6 | `studies/own-help-blocked-update-1210.md` (git13 blocked-row update) + `tests/test_help_blocked_release_1210.py:133` | 2026-12-12 | E10 separate blocked row clocks; row-id-not-quoted finding |
| S7 | `superleader/land_gate.py:110-118` + `superleader/ready_note.py:96-104`, read in this checkout | 2026-12-12 | E13 gate/note-kind terms |
| S8 | `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — 7 HELP-blocked seats list | 2026-12-12 | E10/E11 blocked-7 frame at earlier freeze |
| S9 | Live workspace measurement this run: slug absent, 253 `studies/` entries, seat-branch ref absent, HEAD `a6574fd07902`, git15 FIX commit `405c3d3cb493` at 2026-12-12T03:33:12Z | 2026-12-12 | E3, E11, E12 stand-down and equivalence bound |

Dated sources inside thresholds: S1-S9 = 9 (all 2026-12-12, inside 60 days of the
2026-12-12 study date per `tools/study_freshness_check.py`; the subtractions above
are proven math, any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX/BURST state) with every wave readout.**
   This audit's central quantity — READY->LANDED latency — is n/p in-clone (E2):
   the READY/SEEN notes live only on the hub, and the landed file itself defers
   its sha to the row note (`studies/git13-wave27-firstflip-1212.md:72`). One
   readout line per row (READY at/by/sha12, FIX count, LANDED at) closes the
   hole with no new instrumentation and makes first-try decidable instead of
   brief-tier — the same hole, third wave running (S5).
2. **Read flip position as drain order: check commit order before crediting any seat.**
   At n=24 allocated of n=25 commits the LANDED order equals lander-commit order
   seat for seat, and git13's 232s offset is above the 230.5s median, not the
   fastest (200s, tail git24). A flip-position report that prints no commit times
   credits speed where the clocks show queue position — confirmed at n=20 (S5)
   and now n=24.
3. **Verify landed shas in-clone before citing the lander's note text.** Recipe
   used here: `git log --all --grep=<row>` (exactly one hit), `merge-base
   --is-ancestor` (yes), `git show --stat` (1 file, +213), landed-version grep
   re-measured (45 = claimed, E6). The seat-branch sha stays n/p (E3); state that
   bound instead of claiming a tree diff this clone cannot perform.
4. **Keep the three clocks apart and label every latency with its endpoints.**
   "232s" here is lander-commit -> hub-flip spacing in a 200s-233s band (D), not
   builder latency and not READY->LANDED. The builder-visible leg is
   filed->commit = 3003s of clock time including drain wait (E4, 826s quiet
   before the wave). A latency quoted without its two clock names manufactures
   speed or slowness.
5. **Seat-free is not row-released.** At the 2026-12-12T03:40:27Z probe git13 is
   OPEN=0 (E11) while its separate HELP-blocked row persists (E10), 7 READY rows
   await verdicts, and the brief-404 mirror rows stay stuck. A landing wave
   restores seats (this fill24b exists for that), but blocked rows still need
   their own quoted-ground release path; never read a seat gauge as a row verdict.

## First executable step

On the next landing wave this seat observes: write one readout line per row —
filed (row-id decode), READY at/by/sha12, FIX/BURST state, lander-commit time,
LANDED time — then apply lesson 2 (commit order vs LANDED order) before any
per-seat comment. Check: the readout reproduces this file's table from hub notes
+ `git log` alone (git13: 3235s = 3003s + 232s; order match n=24 of n=25;
offsets 200s-233s; READY->LANDED split filled instead of n/p).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX/BURST state) are brief-supplied;
  only filed/commit/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E7/E9/E11 and every D leg using them must be
  re-issued, not patched silently.
- The 25th wave commit (git6, E9) has no done instant here, so the hub span and
  last-flip position rest on the brief's wave totals (25 flips), with order
  proven only for the allocated 24.
- First-try is a tier-B absence (E2/D-reading 4), not a proven negative: a hub
  FIX note this clone cannot see would overturn it without changing any git fact.
- Single-seat audit of one wave (n=1 row; order test n=24): lesson 1 is the
  prerequisite for stronger claims on the next wave, per S5's identical hole.

## FILES

studies/git13-wave29-landing-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave29-landing-1212.md` -> `45` (>= 5 required; checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave29-landing-1212.md` -> `studies/git13-wave29-landing-1212.md: dated=14 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 135.56s` (exit 0; checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_2612120340424554d2`; tip sha on the row note (supervisor pushes).
One new file: `studies/git13-wave29-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
