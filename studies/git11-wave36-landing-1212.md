# Wave36 flip of git11's wave32 study (`cc3b447d150c`) plus its backlog SL-PLAN flip (`33b6915e33e5`) — 2026-12-12

Study date: 2026-12-12
Seat: git11 · Own rows studied: `t_261212043044b20022` (SL-GOAL fill22, cycle138) and
`t_261212045311d37934` (SL-PLAN round 31, areas G H) · Slug: `git11-wave36-landing-1212` ·
This row: `t_261212060206766ff7` (SL-GOAL fill5b, cycle147 replacements)
Question: the note chain claim/SEEN -> READY -> LANDED for both git11 rows flipped by the
2026-12-12T06:01:51Z leader probe — the fill22 study landed 2026-12-12T05:56:42Z in the
10-commit wave36 chain, the SL-PLAN row flipped between 05:58Z and that probe — their
READY->LANDED latency (bounded, not invented) and first-try status, with >=5 dated
sources and a ranked fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git11-wave36-landing-1212.md`
  is absent in this worktree, no `*wave36*` slug exists in `studies/` (390 entries), and
  `git log --all --oneline -- studies/git11-wave36-landing-1212.md` is empty, so no other
  row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T06:01:51Z (pool OPEN=47, this seat
  OPEN=0, B); clone HEAD freeze = `406e28280acdd68a4f510f0145e637b0b03983a1` at
  2026-12-12T06:53:20Z (G). Every count below is true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.
- Two rows, one seat, two different waves — do not conflate, and do not pool their
  latencies: row 1's lander commit sits in the wave36 10-commit chain (E4/E8); row 2's
  lander commit sits in an earlier chain at 2026-12-12T05:10:28Z (E14) and flipped as
  backlog after 05:58Z (E15). Row 2 is not a wave36 commit.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git11's two landed rows — `t_261212043044b20022` (LANDED sha
  `cc3b447d150c`, done 2026-12-12T05:56:42Z, B) and SL-PLAN
  `t_261212045311d37934` (flipped by the 2026-12-12T06:01:51Z probe; read its
  done_at from the row, never assume it): note chains claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX-rounds; verify both
  lander shas myself; cite the other open rows at the freeze; end with >=5 dated
  sources and a ranked conclusion.
- BEST: reuse this seat's wave32 method (`studies/git11-wave32-landing-1212.md`) and
  the tier discipline of `studies/git12-wave35-landing-1212.md`; keep the three clocks
  apart (row-id filing, lander commit, hub LANDED); prove each landed sha with
  `--grep` + ancestor + `--stat` + byte checks in-clone; where the hub `done_at` is
  not in this clone, bound it from the brief's stated window and say so — the
  predecessor studies' "export the READY instant" lesson (wave32 ranked lesson 1)
  applies unchanged.
- DATA: row 1 filed 2026-12-12T04:30:44Z (G decode); lander commit
  `cc3b447d150c393946c5fde495d78e645198c13a` 2026-12-12T05:54:19Z, 1 file +230 (G);
  LANDED done 2026-12-12T05:56:42Z (B). Row 2 filed 2026-12-12T04:53:11Z (G decode);
  lander commit `33b6915e33e5beea7eb562d57ddffc696668d0ff`
  2026-12-12T05:10:28Z, 1 file +34 (G); hub `done_at` n/p in-clone, bounded
  (05:58Z, 06:01:51Z] by the brief (B). `tools/test_study_door.py` is absent in this
  checkout (`tools/` holds `study_freshness_check.py`), so this note ships inside
  the deliverable, per the precedent in `studies/git11-wave32-landing-1212.md:44-47`.
- PLAN: (1) stand-down + predecessor reads; (2) evidence table for both rows with
  row ids + at-times and tiers; (3) verify both lander shas in-clone; (4) stage
  table per row, recomputed, row 2 as a bound; (5) wave36 order/latency test at
  n=5 allocated of n=10 commits; (6) ranked lessons; (7) CHECK grep + freshness +
  full suite via the checker sub-agent; commit this file only.
- DONE-10/10: stand-down clean; evidence table with timestamps + LANDED shas;
  >=5 dated sources under Sources; every number labelled B, G or D with n stated;
  row 2's `done_at` and both READY instants stay n/p or bounded exactly as the
  evidence allows; `git status` shows only this one studies file added by this row
  (the pre-existing `opencode.json` harness edit stays unstaged); READY note
  carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git11-wave32-landing-1212.md` (this seat; the file row 1 landed) — owns
  the wave32 predecessor chain, the three-clock discipline and the squash recipe;
  this study audits that file's own landing in wave36 (E4) plus row 2 (E14-E16),
  it does not re-derive the wave28 chain inside it.
- `studies/git12-wave35-landing-1212.md` (git12, wave35) — owns the latest-wave
  freeze/tier form (probe freeze, "no board file exists in this clone, so no B
  clock is in-tree verifiable here"); re-applied here at the 06:01:51Z probe.
- `studies/git11-wave28-firstflip-1212.md` + `studies/git11-wave25-landing-1212.md`
  (this seat) — own the first-flip stage-table method and the counterexample that
  a ROUND-2 row also lands as one commit; cited for first-try bounds.
- `tests/test_fill23_claim_to_land_1210.py:140-155` — filing/claim/READY/commit/
  LANDED-note definitions including the pooling trap this study must not fall into.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git11 row 1 `t_261212043044b20022` (SL-GOAL fill22) | 2026-12-12T04:30:44Z | Filed (row-id decode `261212043044`, first 12 digits YYMMDDHHMMSS UTC, definitions at `tests/test_fill23_claim_to_land_1210.py:147-149`). Its allocated file was `studies/git11-wave32-landing-1212.md` (that file's header line 4; re-verified in-clone). | G |
| E2 | Claim/SEEN -> READY notes on both rows | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed; repo grep for both row ids hits only row 1's landed file). READY->LANDED latency therefore cannot be split out for either row; only commit->LANDED (row 1 exact, row 2 bounded) is measurable. | — |
| E3 | Pre-land seat-branch commits, both rows | n/p | No local or remote ref names either row id (`git for-each-ref` grep = 0 hits, measured this run), so the seat-branch shas the lander squashed from are not published in-clone. | G |
| E4 | Row 1 lander commit `cc3b447d150c393946c5fde495d78e645198c13a` | 2026-12-12T05:54:19Z | `git show --stat`: 1 file, +230, `studies/git11-wave32-landing-1212.md` only; subject "SL-GOAL study git11-wave32-landing-1212 [fill22] (burst agent git11, row t_261212043044b20022)"; committer clock 2026-12-12T00:54:19-05:00. Parent `1894a2f85a0e` (git25) at 2026-12-12T05:54:17Z; child `39e65b1` (git1) at 2026-12-12T05:54:21Z. | G |
| E5 | Row 1 squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_261212043044b20022` = exactly one commit (`cc3b447`); `merge-base --is-ancestor cc3b447 HEAD` = yes; landed-commit bytes = HEAD bytes = 20219 (`git cat-file -s`), `git diff cc3b447 HEAD` on the file = 0 lines, exactly one commit ever touched it. Tree-level equivalence against the seat branch stays bounded by E3. | G |
| E6 | Row 1 landed file re-measured | measured 2026-12-12 | On the E4 version (byte-identical at HEAD, E5), brief-CHECK grep count = 45 (the count its own Check lines record at its line 222). | G |
| E7 | Row 1 LANDED flip | 2026-12-12T05:56:42Z | Done at 2026-12-12T05:56:42Z per the fill5b brief allocation (git11 line); commit->LANDED = 143s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `cc3b447d150c`), verified in E5. | B + D |
| E8 | Wave36 frame (git clock) | 2026-12-12T05:54:17Z-05:54:36Z | 10 lander commits in one linear chain off parent `7b37e40f2c6d` (Feed, 2026-12-12T05:52:54Z, 83s before the first wave commit, D), span 19s (D), mean spacing 19/9 = 2.11s (D); first `1894a2f85a0e` (git25, `t_261212043050b713fa`), subject commit `cc3b447` is position 2, last `2a2d6991d561` (git9, `t_261212044808bd5163`) at 2026-12-12T05:54:36Z. | G + D |
| E9 | Wave36 frame (hub clock, allocated 5) | 2026-12-12T05:56:39Z-05:57:00Z | The 5 brief-allocated flips: git25 05:56:39Z (commit 05:54:17Z, offset 142s), git11 05:56:42Z (143s), git10 05:56:46Z (`f82917c6575a`, commit 05:54:23Z, 143s), git8 05:56:58Z (`247dec465037`, commit 05:54:34Z, 144s), git9 05:57:00Z (`2a2d6991d561`, commit 05:54:36Z, 144s) — all B done times, offsets D. Hub order of the 5 equals lander-commit order seat for seat (positions 1, 2, 4, 9, 10), 0 displacements at n=5. The other 5 wave36 commits (git1 `39e65b1`, git4 `b95822d`, git5 `78d7254`, git2 `0a545ec`, git7 `cd7eb12`) have no done instant in this brief: n/p. | B + G + D |
| E10 | Row 1 first-try status | — | Exactly one lander commit exists for row 1 (E5, G) and the brief names no FIX for it (B). But FIX notes are hub-side (E2): provably first-try 0/1 in-clone, bound [0/1, 1/1] — the wave25/wave32 rule stands (ROUND-2 rows also land as single commits). | G + B |
| E11 | Both rows at the brief freeze | freeze 2026-12-12T06:01:51Z | Brief-supplied at that freeze: pool OPEN=47, git8/git9/git10/git11/git25 OPEN=0 each (zeroed by the flips this study audits); ~35 READY rows await verdicts at the cycle147 census; Fill16b rows claimed-stuck BURST brief-404 (mirror lag) — this row's brief was readable, so no BRIEF-MIRROR wait applied here; git15 row todo re-offered, FIX closed (main `3adb381`), orchestrator resume pending engine, evidence only — `3adb38101f92` is an ancestor of this clone's HEAD (G), which corroborates the sha half of that line. | B (sha half G) |
| E12 | This slug / tree state at writing | 2026-12-12 | `studies/git11-wave36-landing-1212.md` absent before this edit; 390 entries in `studies/`; HEAD `406e28280acd` at 2026-12-12T06:53:20Z. The harness `opencode.json` edit in this worktree is present, unstaged, pre-existing, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-159`): land only when the newest READY has a SEEN before it, no FIX after it (`:134-137`), and (when given) a sha matching the branch head with prefix allowed (`:139-143`); READY form `READY <branch> <sha>` at `:43-47`. | G code |
| E14 | Row 2 lander commit `33b6915e33e5beea7eb562d57ddffc696668d0ff` | 2026-12-12T05:10:28Z | `git show --stat`: 1 file, +34, `docs/next_rows/G-c14-held-breakthrough-count.md` only; subject "SL-PLAN round 31 (areas G H): plan the next 20 rows (burst agent git11, row t_261212045311d37934)"; committer clock 2026-12-12T00:10:28-05:00. Parent `ee878194aab1` (git3) at 05:10:23Z; child `09fc1e4` (git6) at 05:10:32Z. So row 2's commit is **not** in the wave36 chain (E8): it sits ~44min earlier in a different lander chain. `git log --all --grep=t_261212045311d37934` = exactly this one commit; ancestor of HEAD = yes (G). | G |
| E15 | Row 2 hub `done_at` — NOT read from the row in this clone | (05:58Z, 06:01:51Z] | No board file, ref, or env board door exists in this checkout (E2/E3; no `BOARD`/`HUB` env names present this run), so row 2's exact `done_at` is n/p here and is **not assumed** to any instant. The brief bounds second-row flips to "between 05:58Z and the 06:01:51Z leader probe" — that window (B) is the only hub clock available: commit->LANDED in [2852s, 3083s] (D on the window endpoints). Any readiness/readout that needs the exact instant must read the hub row; this study does not invent it. | B window + D |
| E16 | Row 2 landed-file lifecycle (why HEAD equality does not apply) | 2026-12-12 | At `33b6915` the brief file is 4121 bytes (`git cat-file -s`) and did not exist at its parent; the path is a reused slot touched by 32 commits in `git log --all` (every SL-PLAN round rewrites it), and Feed `406e28280acd` (2026-12-12T06:53:20Z, G) consumed the then-current `docs/next_rows/` briefs — at HEAD the path is absent (only `docs/next_rows/README.md` remains). Landed-version bytes are therefore the only byte fact; a HEAD diff would measure later rounds, not this landing. | G |
| E17 | Row 2 first-try status | — | Exactly one lander commit names row 2 (E14, G) and the brief names no FIX for it (B), same bound as E10: provably first-try 0/1 in-clone, bound [0/1, 1/1]. Its long commit->LANDED window (E15) is backlog wait, not evidence of a FIX round — waiting and rework are different legs (E2). | G + B |

## Stage table — per row, computed this run (D)

Row 1 (`t_261212043044b20022`):

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T04:30:44Z -> 2026-12-12T05:54:19Z | 5015s | 97.3% |
| Lander commit -> hub LANDED | 2026-12-12T05:54:19Z -> 2026-12-12T05:56:42Z | 143s | 2.7% |
| Filed -> LANDED (total) | 2026-12-12T04:30:44Z -> 2026-12-12T05:56:42Z | 5158s | 100% |
| LANDED -> leader probe | 2026-12-12T05:56:42Z -> 2026-12-12T06:01:51Z | 309s | — |
| READY -> LANDED | n/p -> 2026-12-12T05:56:42Z | cannot be split (E2) | — |

Row 2 (`t_261212045311d37934`), bounded — exact `done_at` n/p (E15):

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T04:53:11Z -> 2026-12-12T05:10:28Z | 1037s | — |
| Lander commit -> hub LANDED | 2026-12-12T05:10:28Z -> (05:58Z, 06:01:51Z] | 2852s-3083s (D on B window) | 73.3%-74.8% of the filed->LANDED bound |
| Filed -> LANDED (total) | 2026-12-12T04:53:11Z -> (05:58Z, 06:01:51Z] | 3889s-4120s (D on B window) | 100% |
| READY -> LANDED | n/p -> (05:58Z, 06:01:51Z] | cannot be split (E2) | — |

The filed->commit legs are clock time, not measured work time: they contain each
seat's build, its READY/SEEN notes (E2, n/p), and the wait for a lander drain.
Row 1's commit waited for wave36 (its parent Feed sits 83s before the wave, E8);
row 2's commit landed promptly (1037s after filing) and then waited ~48-51min for
its hub flip (E15). Pooling the two commit->LANDED legs into one "seat latency"
would average a 143s drain spacing with a ~3000s backlog wait — the pooling trap
named at `tests/test_fill23_claim_to_land_1210.py:140-144`.

## Wave36 order test — does flip order track commit order? (D, n=5 of n=10)

For the 5 allocated rows, hub LANDED order (E9, B) equals lander-commit order
(E8, G) seat for seat, 0 displacements; commit->LANDED offsets run 142s-144s (D).
Readings:

1. **Wave36 is a tight drain, not a speed ranking.** Git span 19s (E8) vs hub span
   21s for the allocated 5 (05:56:39Z-05:57:00Z, B+D): offsets grow only 142s ->
   144s across the wave. git11's 143s (E7) is the third of five values inside a
   2s band; position in either pass is drain order, not per-seat pace — the same
   reading as wave32 (`studies/git11-wave32-landing-1212.md:113-116`), now at n=5.
2. **Row 2 must stay out of the wave band.** Its commit (05:10:28Z, E14) predates
   wave36 by 2631s (D: 05:54:19Z - 05:10:28Z), and its flip window gives a
   2852s-3083s leg (E15) — 20x the wave36 band. Including it in any wave36 mean
   would manufacture a latency that belongs to backlog clearing between waves,
   not to the 05:54 drain. Report waves and backlog flips as separate cohorts.
3. **Order proven only for the allocated 5.** The 5 unallocated wave36 commits
   (E9) sit at git positions 3, 5, 6, 7, 8 — interleaved with the allocated ones —
   and their hub instants are n/p here, so "the wave flipped in commit order"
   holds at n=5 and is unproven for the interleaved 5.
4. **Seats zeroed != rows released.** At the 06:01:51Z probe git11 reads OPEN=0
   (E11) while ~35 READY rows await verdicts fleet-wide and row 2's exact flip
   instant is still hub-only. A fill cycle restores seats; the READY backlog and
   each hub `done_at` still need their own readout (lesson 1).

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill5b brief (cycle147): wave36 allocations with done times (git25 05:56:39Z first flip, git11 05:56:42Z, git10 05:56:46Z, git8 05:56:58Z, git9 05:57:00Z), second-row flips between 05:58Z and the 06:01:51Z probe, pool OPEN=47, ~35 READY awaiting verdicts, Fill16b brief-404 stuck, git15 FIX closed at main `3adb381` | 2026-12-12 | E7, E9, E11, E15 window; freezes |
| S2 | Row 1 lander commit `cc3b447d150c` in this clone: `git show --stat` (1 file, +230, parent, subject), byte equality vs HEAD (20219, diff 0), 1-commit file history, grep count 45 re-measured | 2026-12-12 | E4, E5, E6 squash verdict |
| S3 | Landed file `studies/git11-wave32-landing-1212.md` at E4 commit and at HEAD: header/row ids, STUDY note, Check lines grep 45, first-try counterexample lines 176-187 | 2026-12-12 | E1, E6; two-rows disambiguation |
| S4 | Wave36 commits `7b37e40f2c6d..2a2d6991d561` (10) + Feed parent, measured via `git log` this run | 2026-12-12 | E8 git span/order/gaps; E9 positions |
| S5 | Row 2 lander commit `33b6915e33e5` + its file at that commit (4121 bytes, STUDY-note brief for exam case C14) and Feed `406e28280acd` consuming `docs/next_rows/` at HEAD freeze | 2026-12-12 | E14, E16 |
| S6 | `studies/git12-wave35-landing-1212.md` (git12, wave35, landed 2026-12-12T01:13:24-05:00) + `studies/git11-wave32-landing-1212.md` tier/freeze form | 2026-12-12 | Freeze/provenance form; exemption case for n/p B clocks |
| S7 | `tests/test_fill23_claim_to_land_1210.py:140-155` (filing/claim/READY/commit definitions + pooling trap; decode validated 2026-12-10) | 2026-12-10 | E1/E14 filing instants; stage-split discipline |
| S8 | `superleader/land_gate.py:43-47,110-159`, read in this checkout (last commit 2026-12-09) | 2026-12-09 | E13 gate terms |
| S9 | Live workspace measurement this run: slug absent, 390 `studies/` entries, seat-branch refs absent for both rows, HEAD `406e28280acd`, `tools/test_study_door.py` absent | 2026-12-12 | E3, E12 stand-down and equivalence bounds |

Dated sources inside thresholds: S1-S6, S9 = 7 at 2026-12-12, S7 at 2026-12-10,
S8 at 2026-12-09 (all inside 60 days of the 2026-12-12 study date per
`tools/study_freshness_check.py`); the subtractions above are proven math, any
age, and are not counted.

## Ranked lessons (first = do first)

1. **Publish each flipped row's exact `done_at` (and READY at/by/sha12 + FIX
   count) in the wave readout — bounded windows are not latency data.** Row 2's
   flip is known here only as a 231s-wide window (05:58Z, 06:01:51Z], E15, which
   is the fifth consecutive git11 wave audit (S3, S6) hitting the same hole, now
   for a backlog flip rather than a wave flip. One readout line per row closes it
   with no new instrumentation and makes READY->LANDED and first-try decidable
   instead of tier-B. Until then, write n/p or the bound — never a point value.
2. **Keep cohorts separate: wave-drain spacing and backlog flips are different
   measures.** Wave36 commit->LANDED runs 142s-144s at n=5 (E9, D); row 2's
   backlog leg runs 2852s-3083s (E15, D). Averaging them — or ranking seats by
   either — manufactures a fact neither clock contains. Label every latency with
   its endpoints, its cohort and its n (the pooling trap at S7:140-144).
3. **Verify landed shas in-clone before citing the lander's note text, and
   re-measure byte counts, do not carry them.** Recipe used here per row:
   `git log --all --grep=<row>` (exactly one hit each), `merge-base
   --is-ancestor` (yes for both), `git show --stat` (row 1: 1 file +230; row 2:
   1 file +34), row 1 landed-bytes == HEAD-bytes (20219, diff 0; grep 45
   re-measured, E6), row 2 landed-bytes at its commit (4121) with HEAD absence
   explained by the Feed consumption (E16) rather than treated as a mismatch.
   Seat-branch shas stay n/p (E3); state that bound.
4. **Keep the three clocks apart and label every latency with its endpoints and
   allocation n.** "143s" for git11 is lander-commit -> hub-flip spacing inside a
   142s-144s band (D, n=5 of n=10), not builder latency and not READY->LANDED.
   Row 2's "[2852s, 3083s]" is a window bound (B+D), not a measurement. Order
   agreement is proven only for the allocated 5 (reading 3).
5. **Seat-free is not row-released, and a consumed brief slot is not a lost
   landing.** At the 06:01:51Z probe git11 is OPEN=0 (E11) while ~35 READY rows
   await verdicts and Fill16b seats stay claimed-stuck on mirror lag; row 2's
   brief file was legitimately consumed by Feed `406e282` after landing (E16) —
   absence at HEAD would falsely read as "never landed" without the lifecycle
   check. Brief shas remain checkable in-clone (`3adb381` ancestor, E11); brief
   clocks are not — use each at its tier.

## First executable step

On the next landing readout this seat observes: write one line per flipped row —
filed (row-id decode), READY at/by/sha12, FIX state, lander-commit sha/time,
LANDED time, cohort (wave id or backlog) — then apply lesson 2 (cohort + band +
n) before any per-seat comment. Check: the readout reproduces this file's tables
from hub notes + `git log` alone (row 1: 5158s = 5015s + 143s; row 2 bound
3889s-4120s with the exact `done_at` filled in instead of n/p; wave36 allocated
offsets 142s-144s at n=5, backlog leg excluded).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX state) are brief-supplied;
  only filed/commit/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E7/E9/E11/E15 and every D leg using them must be
  re-issued, not patched silently.
- Row 2's exact `done_at` is n/p (E15): its 2852s-3083s leg is a window bound on
  the brief's "between 05:58Z and the probe" wording. If the true flip sits
  outside that window the bound, the stage table row and lesson 2's cohort
  contrast must all be re-issued; the git-side facts (E14, E16) stand regardless.
- The 5 unallocated wave36 commits (E9) have no done instant here, so mid-wave
  hub order for git positions 3, 5, 6, 7, 8 rests on nothing; flip order is
  proven only for the allocated 5.
- First-try is a tier-B absence for both rows (E10/E17), not a proven negative:
  a hub FIX note this clone cannot see would overturn it without changing any
  git fact.
- Single-seat audit (n=2 subject rows; order test n=5): lesson 1 is the
  prerequisite for stronger claims on the next wave, per S3/S6's identical hole.

## FILES

studies/git11-wave36-landing-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave36-landing-1212.md` -> recorded on the row note with the READY (checker sub-agent; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave36-landing-1212.md` -> recorded on the row note with the READY (checker sub-agent).
- Full suite: `python3 -m pytest -q` -> last line recorded on the row note with the READY (checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_261212060206766ff7`; tip sha on the row note (supervisor pushes).
One new file: `studies/git11-wave36-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
