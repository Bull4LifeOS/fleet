# First flip of the wave28 25-wave: git11's landing `e056b193b345` — 2026-12-12

Study date: 2026-12-12
Seat: git11 · Own row studied: `t_2612120224160f85e2` (SL-GOAL fill24) · Slug: `git11-wave28-firstflip-1212` · This row: `t_26121203162220a405` (SL-GOAL fill15, cycle130 replacements)
Question: the note chain claim/SEEN -> READY -> LANDED for git11's row landed
2026-12-12T03:13:17Z, the FIRST flip of the 25-row burst_lander wave, its
READY->LANDED latency and first-try status, with >=5 dated sources and a ranked
fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git11-wave28-firstflip-1212.md`
  is absent in this worktree, no `*wave28*` slug exists in `studies/` (253 entries), and
  `git log --all --oneline -- studies/git11-wave28-firstflip-1212.md` is empty, so no
  other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T03:16:09Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `a6574fd0790296ab6ce0027754260338c5213d8e` at 2026-12-12T03:53:11Z
  (G). Every count below is true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.
- Two waves, two rows, one seat — do not conflate: the landed subject file
  (`studies/git11-wave25-landing-1212.md`) audited an earlier wave28-predecessor
  subject row `t_26121201281266665c` flipped 2026-12-12T02:13:04Z. This study audits
  that file's own landing, row `t_2612120224160f85e2`, flipped 2026-12-12T03:13:17Z (B).

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git11's own landed row `t_2612120224160f85e2` (done 2026-12-12T03:13:17Z,
  FIRST flip of the 25-wave): its note chain claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at, READY->LANDED latency, first-try or FIX-rounds; verify the lander's
  squash sha myself; cite the other open rows at the freeze; end with >=5 dated
  sources and a ranked conclusion.
- BEST: reuse the first-flip method of the wave27 head audit
  (`studies/git13-wave27-firstflip-1212.md`) and the tier discipline of the landed
  file itself (`studies/git11-wave25-landing-1212.md`); keep the three clocks apart
  (row-id filing, lander commit, hub LANDED); prove the landed sha with `--grep` +
  ancestor + `--stat` + byte equality in-clone; leave hub-only notes n/p.
- DATA: filed 2026-12-12T02:24:16Z (G decode of the row id, `261212022416`);
  lander commit `e056b193b345b5dc06c162f1de25256c500932fb` 2026-12-12T03:09:23Z,
  1 file +284 (G); LANDED done 2026-12-12T03:13:17Z (B, brief allocation);
  wave = 25 commits 2026-12-12T03:09:23Z-03:11:07Z (G) / 25 hub flips in 73s
  2026-12-12T03:13:17Z-03:14:30Z (B, brief intent). `tools/test_study_door.py`
  is absent in this checkout (`tools/` holds only `study_freshness_check.py`), so
  this note ships inside the deliverable, per the precedent in the landed file
  itself (`studies/git11-wave25-landing-1212.md:7-64`).
- PLAN: (1) stand-down + predecessor reads; (2) evidence table with row ids +
  at-times and tiers; (3) verify squash equivalence in-clone; (4) stage table,
  recomputed; (5) wave-order test (commit order vs LANDED order, n=15 allocated
  done times of n=25 commits); (6) ranked lessons; (7) CHECK grep + freshness +
  full suite via the checker sub-agent; commit this file only.
- DONE-10/10: stand-down clean; evidence table with timestamps + LANDED sha;
  >=5 dated sources under Sources; every number labelled B, G or D with n stated;
  READY instant and any FIX state stay n/p where the clone cannot see them;
  `git status` shows only this one studies file added by this row; READY note
  carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git11-wave25-landing-1212.md` (this seat, the landed file itself) — owns
  the predecessor audit of the 2026-12-12T02:13:04Z subject flip and the
  PASS-ID/PARTIAL-NOTE tier rule; this study audits that file's own landing at the
  next wave, it does not re-derive the predecessor chain.
- `studies/git13-wave27-firstflip-1212.md` (git13) — owns the first-flip stage-table
  method at n=25 / n=20 allocated; re-tested here at n=25 / n=15 allocated, on a head
  row whose offset is the band maximum, not the minimum.
- `studies/git42-firstflip-1212.md` (git42) — owns the n=24 first-flip replay form
  and the in-file STUDY-note precedent when the door file is absent.
- `studies/git9-first-flip-1212.md` (git9) — owns the original first-flip method at
  n=23; cited for the decode rule, not re-derived.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git11 row `t_2612120224160f85e2` (SL-GOAL fill24) | 2026-12-12T02:24:16Z | Filed (row-id decode `261212022416`, first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-149`). Seat git11's allocated file was `studies/git11-wave25-landing-1212.md`. | G |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed; the landed file grades rows 4-6 NIC at `studies/git11-wave25-landing-1212.md:103-105`). Repo grep for the row id hits only that landed file. READY->LANDED latency therefore cannot be split out below; only commit->LANDED (234s, D) is measurable. | — |
| E3 | Pre-land seat-branch commit | n/p | `refs/remotes/origin/burst/t_2612120224160f85e2` is absent from local refs (measured this run), so the seat-branch sha the lander squashed from is not published in-clone. | G |
| E4 | Lander commit `e056b193b345b5dc06c162f1de25256c500932fb` | 2026-12-12T03:09:23Z | `git show --stat`: 1 file, +284, `studies/git11-wave25-landing-1212.md` only; subject "SL-GOAL study git11-wave25-landing-1212 [fill24] (burst agent git11, row t_2612120224160f85e2)"; committer clock 2026-12-11T22:09:23-05:00. Parent `a6c08562fa2b` at 2026-12-12T02:53:28Z, 955s before the wave (D). | G |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_2612120224160f85e2` = exactly one commit (`e056b19`); `merge-base --is-ancestor e056b19 HEAD` = yes; child is `c4372597a2d9` (git5 plan, 2026-12-12T03:09:33Z). Landed-commit bytes = HEAD bytes = 18207, `git diff e056b19 HEAD` on the file = 0 lines, exactly one commit ever touched it. Tree-level equivalence against the seat branch stays bounded by E3: the branch sha is n/p. | G |
| E6 | Landed file re-measured | measured 2026-12-12 | On the E4 version (byte-identical at HEAD, E5), brief-CHECK grep count = 74. | G |
| E7 | LANDED flip of this row | 2026-12-12T03:13:17Z | Done at 2026-12-12T03:13:17Z per the fill15 brief allocation (git11 line), the FIRST flip of the 25-wave; commit->LANDED = 234s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `e056b193b345`), verified in E5. | B + D |
| E8 | Wave frame (git clock) | 2026-12-12T03:09:23Z-03:11:07Z | 25 lander commits in one linear chain off parent `a6c08562fa2b`, span 104s (D), mean spacing 104/24 = 4.33s (D), median gap 2.5s (D); first `e056b19` (git11), last `355727ad1f54` (git14 round-2 recovery, 2026-12-12T03:11:07Z). Largest internal gaps: 14s (git18 03:09:55Z -> git20 03:10:09Z), 13s (git1 03:09:35Z -> git16 03:09:48Z), 10s (git11 -> git5). | G + D |
| E9 | Wave frame (hub clock) | 2026-12-12T03:13:17Z-03:14:30Z | 25 flips in 73s per the brief intent (B). The 15 allocated done times run git11 03:13:17Z, git16 03:13:24Z, git18 03:13:32Z, git20 03:13:35Z, git41 03:13:38Z, git12 03:13:52Z, git44 03:14:00Z, git9 03:14:02Z, git10 03:14:02Z, git42 03:14:07Z, git45 03:14:11Z, git19 03:14:17Z, git48 03:14:20Z, git17 03:14:22Z, git47 03:14:28Z — allocated span 71s (D). The 10 unallocated wave commits have no done instant in this brief: n/p. | B + D |
| E10 | Allocated wave order (n=15) | commit vs hub, this run | Git positions of the allocated seats in the 25-commit block: git11 1, git16 4, git18 7, git20 8, git41 9, git9 10, git12 13, git44 15, git10 16, git42 18, git45 19, git19 21, git48 22, git17 23, git47 24. Hub order (E9) is that same sequence except git9 (git position 10) flips 8th of the allocated 15, after git44 (position 15), tied with git10 at 03:14:02Z. Commit->LANDED offsets over the 15 run 201s-234s, median 215s (D); git11's 234s is the maximum. | G + B + D |
| E11 | This row's separate state at freeze | freeze 2026-12-12T03:16:09Z | Brief-supplied at that freeze: ~35 READY rows still awaited verdicts (READYs 2026-12-12T03:01Z-03:11Z); Fill3 rows (git3/git4/git6) claimed-stuck on brief-404 mirror lag, do not touch; git15 row `t_261212021054a428f4` paused (engine orchestrator) with a FIX row claimed by engine_helper2, evidence only; HELP-blocked 7 still blocked. Landing E7 does not release any of these. | B |
| E12 | This slug / tree state at writing | 2026-12-12T04:02:27Z | `studies/git11-wave28-firstflip-1212.md` absent before this edit; 253 entries in `studies/`; HEAD `a6574fd07902` at 2026-12-12T03:53:11Z. The harness `opencode.json` edit in this worktree is present, unstaged, pre-existing, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-118`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. | G code |

## Stage table — git11 row, computed this run (D)

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T02:24:16Z -> 2026-12-12T03:09:23Z | 2707s | 92.0% |
| Lander commit -> hub LANDED | 2026-12-12T03:09:23Z -> 2026-12-12T03:13:17Z | 234s | 8.0% |
| Filed -> LANDED (total) | 2026-12-12T02:24:16Z -> 2026-12-12T03:13:17Z | 2941s | 100% |
| LANDED -> leader probe | 2026-12-12T03:13:17Z -> 2026-12-12T03:16:09Z | 172s | — |
| READY -> LANDED | n/p -> 2026-12-12T03:13:17Z | cannot be split (E2) | — |

The filed->commit leg is clock time, not measured work time: it contains the
seat's build, its READY/SEEN notes (E2, n/p), and the wait for the lander drain
whose previous commit sits 955s before the wave (E4/E8). Nothing in this clone
splits it further.

## Wave-order test — does first flip track commit order? (D, n=15 of n=25)

For all 15 allocated rows, hub LANDED order (E9, B) equals lander-commit order
(E8, G) seat for seat except one displacement: git9 (commit position 10,
2026-12-12T03:10:15Z) flips after git44 (position 15) and ties git10 at
2026-12-12T03:14:02Z. Commit->LANDED offsets over those 15 run 201s-234s,
median 215s (D). Readings:

1. **First flip = earliest lander commit, by 10s.** git11 committed at
   2026-12-12T03:09:23Z, the next commit (git5 plan) ten seconds later (G), and
   flipped first at 2026-12-12T03:13:17Z (B). First position is a drain-order
   fact about one pass — the third wave in a row showing it (S5 at n=20, S8 at n=23).
2. **First flip here is the *slowest* offset, not the fastest.** git11's 234s is
   the maximum of the 201s-234s band (E10, D); the fastest offsets are the tail
   rows (git48/git17, 201s). Crediting the head seat with speed inverts the
   evidence: the head row waited out the longest commit->flip spacing because
   the hub clock runs at its own ~2-3s cadence while git commits arrive in bursts.
3. **The hub clock is paced by its own loop, not by commit arrival.** Git commits
   span 104s with gaps up to 14s (E8, G) yet allocated hub flips span 71s at
   near-uniform spacing (E9, B), so offsets compress 234s -> 201s across the wave
   (D) and one row (git9) flips out of commit order. Offsets measure queue
   position in two different passes, not per-row work.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX for
   this row, and exactly one lander commit exists for it (E5, G). But FIX notes are
   hub-side (E2): absence in the brief is brief-tier evidence, not a clone-proven
   first try — the same-wave git41 allocated row is itself a round-2 recovery
   artifact (`git41-round2-recovery-1212`, commit `d9e6e2137121`, E8/E10), and in
   the predecessor wave ROUND-2 rows also landed as single commits
   (`studies/git11-wave25-landing-1212.md:176-187`). First flip and first try
   stay separate columns: provably first-try 0/1 in-clone, bound [0/1, 1/1].

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill15 brief (cycle130) + leader probe it quotes: 25 flips 2026-12-12T03:13:17Z-03:14:30Z in 73s, 15 allocations with done times, probe 2026-12-12T03:16:09Z OPEN=0, ~35 READY awaiting verdicts, Fill3 stuck, git15 pause, HELP-blocked 7 | 2026-12-12 | E7, E9, E11; freeze |
| S2 | Lander commit `e056b193b345` in this clone: `git show --stat` (1 file, +284, parent, subject), byte equality vs HEAD, 1-commit file history | 2026-12-12 | E4, E5, E6 commit facts, squash verdict |
| S3 | Landed file `studies/git11-wave25-landing-1212.md` at E4 commit and at HEAD: STUDY note, NIC rows 4-6, first-try counterexample lines 176-187 | 2026-12-12 | E2, E6 re-measurement (grep 74); two-waves disambiguation |
| S4 | Wave commits `a6c08562fa2b..355727ad1f54` (25) + parent, measured via `git log` this run | 2026-12-12 | E8 git span/order/gaps; E10 positions |
| S5 | `studies/git13-wave27-firstflip-1212.md` (git13, first flip of the wave27 25-wave) | 2026-12-12 | First-flip method, three-clock discipline, squash recipe |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id decode definition, validated 2026-12-10) | 2026-12-10 | E1 filing instant |
| S7 | `superleader/land_gate.py:110-159`, read in this checkout (last commit 2026-12-09) | 2026-12-09 | E13 gate terms |
| S8 | `studies/git9-first-flip-1212.md` (git9, first flip of the n=23 wave) + `studies/git42-firstflip-1212.md` (n=24 replay form) | 2026-12-12 | First-flip precedent at n=23/n=24; STUDY-note door-absence precedent |
| S9 | Live workspace measurement this run: slug absent, 253 `studies/` entries, seat-branch ref absent, HEAD `a6574fd07902` | 2026-12-12 | E3, E12 stand-down and equivalence bound |

Dated sources inside thresholds: S1-S9 = 9 (S1-S5, S8-S9 are 2026-12-12, S6 is
2026-12-10, S7 is 2026-12-09; all inside 60 days of the 2026-12-12 study date
per `tools/study_freshness_check.py`; the subtractions above are proven math,
any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX state) with every wave readout.**
   This audit's central quantity — READY->LANDED latency for the head row — is
   n/p in-clone (E2) for the third consecutive first-flip audit (S5, S8): the
   READY/SEEN notes live only on the hub. One readout line per row (READY
   at/by/sha12, FIX count, LANDED at) closes the hole with no new instrumentation
   and makes first-try decidable instead of brief-tier.
2. **Read first-flip as drain order: check commit order before crediting any seat.**
   At n=15 allocated of n=25 commits the head offset (234s) is the band *maximum*
   (201s-234s, median 215s, D), and one allocated row (git9) flips out of commit
   order. A first-flip report that prints no commit times credits speed where
   the clocks show queue position.
3. **Verify landed shas in-clone before citing the lander's note text.** Recipe
   used here: `git log --all --grep=<row>` (exactly one hit), `merge-base
   --is-ancestor` (yes), `git show --stat` (1 file, +284), landed-bytes ==
   HEAD-bytes (18207, diff 0), landed-version grep re-measured (74, E6). The
   seat-branch sha stays n/p (E3); state that bound instead of claiming a tree
   diff this clone cannot perform.
4. **Keep the three clocks apart and label every latency with its endpoints.**
   "234s" here is lander-commit -> hub-flip spacing in a 201s-234s band (D), not
   builder latency and not READY->LANDED. The two passes also have different
   spans (git 104s vs hub 73s, E8/E9): a latency quoted without its two clock
   names manufactures speed or slowness.
5. **Seat-free is not row-released.** At the 2026-12-12T03:16:09Z probe git11 is
   OPEN=0 (E11) while ~35 READY rows await verdicts, the git15 row sits paused
   with its FIX row claimed elsewhere, Fill3 seats stay claimed-stuck, and the
   HELP-blocked 7 persist. A landing wave restores seats (this fill15 exists for
   that), but blocked rows still need their own release path; never read a seat
   gauge as a row verdict.

## First executable step

On the next landing wave this seat observes: write one readout line per row —
filed (row-id decode), READY at/by/sha12, FIX state, lander-commit time,
LANDED time — then apply lesson 2 (commit order vs LANDED order) before any
per-seat comment. Check: the readout reproduces this file's table from hub notes
+ `git log` alone (git11: 2941s = 2707s + 234s; order match 14 of 15 allocated
with git9 displaced; offsets 201s-234s; READY->LANDED split filled instead of n/p).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX state) are brief-supplied;
  only filed/commit/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E7/E9/E11 and every D leg using them must be
  re-issued, not patched silently.
- The 10 unallocated wave commits (E9) have no done instant here, so the hub
  span 73s and last-flip position rest on the brief's wave totals (25 flips,
  2026-12-12T03:13:17Z-03:14:30Z), with flip order proven only for the allocated 15.
- First-try is a tier-B absence (E2/reading 4), not a proven negative: a hub
  FIX note this clone cannot see would overturn it without changing any git fact.
- Single-seat audit of one wave (n=1 head row; order test n=15): lesson 1 is the
  prerequisite for stronger claims on the next wave, per S5/S8's identical hole.

## FILES

studies/git11-wave28-firstflip-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave28-firstflip-1212.md` -> `48` (exit 0; >= 5 required; checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave28-firstflip-1212.md` -> `studies/git11-wave28-firstflip-1212.md: dated=17 oldest=2026-12-09 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 78.29s` (exit 0; checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_26121203162220a405`; tip sha on the row note (supervisor pushes).
One new file: `studies/git11-wave28-firstflip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
