# Mid-wave flip of the wave32 25-wave: git11's landing `9b8a6fe7bcc3` — 2026-12-12

Study date: 2026-12-12
Seat: git11 · Own row studied: `t_26121203162220a405` (SL-GOAL fill15, cycle130 replacements) · Slug: `git11-wave32-landing-1212` · This row: `t_261212043044b20022` (SL-GOAL fill22, cycle138 replacements)
Question: the note chain claim/SEEN -> READY -> LANDED for git11's row landed
2026-12-12T04:27:22Z, a mid-wave flip (git position 16 of 25) of the burst_lander
wave that flipped 25 rows 2026-12-12T04:26:47Z-04:27:41Z, its READY->LANDED
latency and first-try status, with >=5 dated sources and a ranked fleet lesson
(first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git11-wave32-landing-1212.md`
  is absent in this worktree, no `*wave32*` slug exists in `studies/` (302 entries),
  and `git log --all --oneline -- studies/git11-wave32-landing-1212.md` is empty, so
  no other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T04:30:34Z (OPEN=0 for this seat,
  B); clone HEAD freeze = `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` at
  2026-12-12T04:53:05Z (G). Every count below is true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.
- Two rows, one seat, do not conflate: the landed subject file
  (`studies/git11-wave28-firstflip-1212.md`) is the deliverable of the studied row
  `t_26121203162220a405`, flipped 2026-12-12T04:27:22Z (B). This study audits that
  file's own landing in the 2026-12-12T04:26:47Z-04:27:41Z wave; it does not
  re-derive the predecessor chain inside that file.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git11's own landed row `t_26121203162220a405` (done 2026-12-12T04:27:22Z,
  git position 16 of the 25-commit wave): its note chain claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX-rounds;
  verify the lander's squash sha myself; cite the other open rows at the freeze;
  end with >=5 dated sources and a ranked conclusion.
- BEST: reuse this seat's first-flip method (`studies/git11-wave28-firstflip-1212.md`)
  and the tier discipline of `studies/git11-wave25-landing-1212.md`; keep the three
  clocks apart (row-id filing, lander commit, hub LANDED); prove the landed sha
  with `--grep` + ancestor + `--stat` + byte equality in-clone; leave hub-only
  notes n/p; test wave order at the full allocation n=22 of n=25.
- DATA: filed 2026-12-12T03:16:22Z (G decode of the row id, `261212031622`);
  lander commit `9b8a6fe7bcc3eeee11c608c8ee9fe406b3f72b9d` 2026-12-12T04:24:45Z,
  1 file +222 (G); LANDED done 2026-12-12T04:27:22Z (B, brief allocation);
  wave = 25 commits 2026-12-12T04:24:18Z-04:25:00Z (G) / 25 hub flips
  2026-12-12T04:26:47Z-04:27:41Z (B, brief intent). `tools/test_study_door.py`
  is absent in this checkout (`tools/` holds only `study_freshness_check.py`), so
  this note ships inside the deliverable, per the precedent in the landed file
  itself (`studies/git11-wave28-firstflip-1212.md:42-45`).
- PLAN: (1) stand-down + predecessor reads; (2) evidence table with row ids +
  at-times and tiers; (3) verify squash equivalence in-clone; (4) stage table,
  recomputed; (5) wave-order test (commit order vs LANDED order, n=22 allocated
  done times of n=25 commits); (6) ranked lessons; (7) CHECK grep + freshness +
  full suite via the checker sub-agent; commit this file only.
- DONE-10/10: stand-down clean; evidence table with timestamps + LANDED sha;
  >=5 dated sources under Sources; every number labelled B, G or D with n stated;
  READY instant and any FIX state stay n/p where the clone cannot see them;
  `git status` shows only this one studies file added by this row; READY note
  carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git11-wave28-firstflip-1212.md` (this seat, the landed file itself) — owns
  the first-flip audit of the 2026-12-12T03:13:17Z flip, the three-clock discipline
  and the squash recipe; this study audits that file's own landing one wave later,
  at a mid-wave position, it does not re-derive the predecessor chain.
- `studies/git11-wave25-landing-1212.md` (this seat) — owns the PASS-ID/NIC tier
  rule and the counterexample that a ROUND-2 row also lands as one commit
  (`studies/git11-wave25-landing-1212.md:176-187`); cited for first-try bounds.
- `studies/git13-wave27-firstflip-1212.md` (git13) — owns the first-flip stage-table
  method at n=25 / n=20 allocated; re-tested here at n=25 / n=22 allocated.
- `studies/git9-first-flip-1212.md` (git9) and `studies/git42-firstflip-1212.md`
  (git42) — own the first-flip precedent at n=23/n=24 and the in-file STUDY-note
  precedent when the door file is absent.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git11 row `t_26121203162220a405` (SL-GOAL fill15) | 2026-12-12T03:16:22Z | Filed (row-id decode `261212031622`, first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-149`). Seat git11's allocated file was `studies/git11-wave28-firstflip-1212.md` (its own header, line 4). | G |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed). Repo grep for the row id hits only the landed file. READY->LANDED latency therefore cannot be split out below; only commit->LANDED (157s, D) is measurable. | — |
| E3 | Pre-land seat-branch commit | n/p | No local or remote ref names `t_26121203162220a405` (`git for-each-ref` grep = 0 hits, measured this run), so the seat-branch sha the lander squashed from is not published in-clone. | G |
| E4 | Lander commit `9b8a6fe7bcc3eeee11c608c8ee9fe406b3f72b9d` | 2026-12-12T04:24:45Z | `git show --stat`: 1 file, +222, `studies/git11-wave28-firstflip-1212.md` only; subject "SL-GOAL study git11-wave28-firstflip-1212 [fill15] (burst agent git11, row t_26121203162220a405)"; committer clock 2026-12-11T23:24:45-05:00. Parent `cad1420e865e` (git26) at 2026-12-12T04:24:43Z; child `90e104939f7c` (git40) at 2026-12-12T04:24:46Z. | G |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_26121203162220a405` = exactly one commit (`9b8a6fe`); `merge-base --is-ancestor 9b8a6fe HEAD` = yes; landed-commit bytes = HEAD bytes = 18938 (`git cat-file -s`), `git diff 9b8a6fe HEAD` on the file = 0 lines, exactly one commit ever touched it. Note: the landed file's own table E5 quoted 18207 bytes for the same commit; re-measured this run it is 18938, so that byte count in the predecessor is not carried forward — the equality (diff 0, one-touch history) is the load-bearing fact and it holds. Tree-level equivalence against the seat branch stays bounded by E3: the branch sha is n/p. | G |
| E6 | Landed file re-measured | measured 2026-12-12 | On the E4 version (byte-identical at HEAD, E5), brief-CHECK grep count = 48 (the count its own Check lines record). | G |
| E7 | LANDED flip of this row | 2026-12-12T04:27:22Z | Done at 2026-12-12T04:27:22Z per the fill22 brief allocation (git11 line), the 13th of the 22 allocated flips; commit->LANDED = 157s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `9b8a6fe7bcc3`), verified in E5. | B + D |
| E8 | Wave frame (git clock) | 2026-12-12T04:24:18Z-04:25:00Z | 25 lander commits in one linear chain off parent `3adb38101f92` (2026-12-12T04:14:26Z, 592s before the first wave commit, D), span 42s (D), mean spacing 42/24 = 1.75s (D), median gap 2s, max gap 3s (D); first `eef03fdcb580` (git32, `t_261212034058a4668c`), subject commit `9b8a6fe` is position 16, last `8cf267b4dfc5` (git23, `t_261212034046e95c76`) at 2026-12-12T04:25:00Z. | G + D |
| E9 | Wave frame (hub clock) | 2026-12-12T04:26:47Z-04:27:41Z | 25 flips in 54s per the brief intent (B); the 22 allocated done times run git32 04:26:47Z, git28 04:26:49Z, git45 04:26:52Z, git38 04:26:54Z, git31 04:26:57Z, git39 04:26:59Z, git13 04:27:01Z, git43 04:27:03Z, git49 04:27:07Z, git50 04:27:09Z, git44 04:27:14Z, git26 04:27:20Z, git11 04:27:22Z, git40 04:27:25Z, git30 04:27:27Z, git27 04:27:29Z, git46 04:27:31Z, git25 04:27:33Z, git35 04:27:35Z, git29 04:27:37Z, git12 04:27:39Z, git23 04:27:41Z — allocated span 54s (D), same endpoints as the 25-wave because first (git32) and last (git23) flips are both allocated. The 3 unallocated wave commits (git positions 11, 13, 14: git8 plan `t_261212035314ef4d4a`, git2 `t_2612120351486f3969`, git9 plan `t_261212035314a0cd39`) have no done instant in this brief: n/p. | B + D |
| E10 | Allocated wave order (n=22) | commit vs hub, this run | Hub order (E9) equals lander-commit order (E8) seat for seat, 0 displacements at n=22 — unlike the predecessor wave, where git9 flipped out of commit order at n=15 (landed file E10). Commit->LANDED offsets over the 22 run 149s-161s, median 156.5s (D); git11's 157s sits at the median. | G + B + D |
| E11 | This row's separate state at freeze | freeze 2026-12-12T04:30:34Z | Brief-supplied at that freeze: 11 READY rows still awaited verdicts; Fill16 rows (16) claimed-stuck BURST brief-404 (mirror lag) — this row's brief was readable, so no BRIEF-MIRROR wait applied here; git15 row: WORKFLOW-PATCH proof landed, FIX closed (fleet main `3adb381`), orchestrator resume pending engine, evidence only — `3adb381` is in-clone the E8 wave parent (G), which corroborates the sha half of that line; HELP-blocked 7 still blocked. No separate blocked row is named for git11 in this brief (contrast git13/git28/git29 allocations). Landing E7 does not release any of these. | B (sha half G) |
| E12 | This slug / tree state at writing | 2026-12-12 | `studies/git11-wave32-landing-1212.md` absent before this edit; 302 entries in `studies/`; HEAD `f4ea304727ec` at 2026-12-12T04:53:05Z. The harness `opencode.json` edit in this worktree is present, unstaged, pre-existing, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-159`): land only when the newest READY has a SEEN before it, no FIX after it (`:134-137`), and (when given) a sha matching the branch head with prefix allowed (`:139-143`); READY form `READY <branch> <sha>` at `:43-47`. | G code |

## Stage table — git11 row, computed this run (D)

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T03:16:22Z -> 2026-12-12T04:24:45Z | 4103s | 96.3% |
| Lander commit -> hub LANDED | 2026-12-12T04:24:45Z -> 2026-12-12T04:27:22Z | 157s | 3.7% |
| Filed -> LANDED (total) | 2026-12-12T03:16:22Z -> 2026-12-12T04:27:22Z | 4260s | 100% |
| LANDED -> leader probe | 2026-12-12T04:27:22Z -> 2026-12-12T04:30:34Z | 192s | — |
| READY -> LANDED | n/p -> 2026-12-12T04:27:22Z | cannot be split (E2) | — |

The filed->commit leg is clock time, not measured work time: it contains the
seat's build, its READY/SEEN notes (E2, n/p), and the wait for the lander drain
whose previous commit sits 592s before the wave (E4/E8). Nothing in this clone
splits it further.

## Wave-order test — does flip order track commit order? (D, n=22 of n=25)

For all 22 allocated rows, hub LANDED order (E9, B) equals lander-commit order
(E8, G) seat for seat, with 0 displacements. Commit->LANDED offsets over those
22 run 149s-161s, median 156.5s (D). Readings:

1. **Mid-wave position carries no speed signal.** git11 committed 16th of 25
   (2026-12-12T04:24:45Z, G) and flipped 13th of the 22 allocated (B); its 157s
   offset is within 0.5s of the band median 156.5s (D). Position in either pass
   is drain order, not per-seat pace.
2. **This wave's offsets expand; the predecessor wave's compressed.** Here the
   hub span (54s, E9) is wider than the git span (42s, E8), so offsets grow
   149s -> 161s across the wave (D). In the wave28 audit they compressed
   234s -> 201s (landed file E10). The sign of the drift is a property of the
   two passes' relative spans that wave, not of any seat.
3. **Exact order agreement at n=22 is new evidence, still not proof for n=25.**
   The 3 unallocated commits (E9) sit at git positions 11, 13, 14 — mid-block,
   where a displacement would be visible only if their hub instants existed.
   They are n/p here, so the claim is: order proven for the allocated 22,
   unproven for the interleaved 3.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX
   for this row, and exactly one lander commit exists for it (E5, G). But FIX
   notes are hub-side (E2): absence in the brief is brief-tier evidence, not a
   clone-proven first try — the predecessor-wave rule stands
   (`studies/git11-wave25-landing-1212.md:176-187`: ROUND-2 rows also land as
   single commits). Provably first-try 0/1 in-clone, bound [0/1, 1/1]; and
   mid-wave flip order (reading 1) says nothing about try count either way.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill22 brief (cycle138) + leader probe it quotes: 25 flips 2026-12-12T04:26:47Z-04:27:41Z, 22 allocations with done times, probe 2026-12-12T04:30:34Z OPEN=0, 11 READY awaiting verdicts, Fill16 brief-404 stuck, git15 FIX closed at main `3adb381`, HELP-blocked 7 | 2026-12-12 | E7, E9, E11; freeze |
| S2 | Lander commit `9b8a6fe7bcc3` in this clone: `git show --stat` (1 file, +222, parent, subject), byte equality vs HEAD, 1-commit file history | 2026-12-12 | E4, E5, E6 commit facts, squash verdict |
| S3 | Landed file `studies/git11-wave28-firstflip-1212.md` at E4 commit and at HEAD: STUDY note, NIC rows 4-6 precedent, first-try counterexample lines 176-187, Check lines grep 48 | 2026-12-12 | E2, E6 re-measurement; two-rows disambiguation |
| S4 | Wave commits `3adb38101f92..8cf267b4dfc5` (25) + parent, measured via `git log` this run | 2026-12-12 | E8 git span/order/gaps; E10 positions; E11 sha-half corroboration |
| S5 | `studies/git13-wave27-firstflip-1212.md` (git13, first flip of the wave27 25-wave) | 2026-12-12 | First-flip method, three-clock discipline, squash recipe |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id decode definition, validated 2026-12-10) | 2026-12-10 | E1 filing instant |
| S7 | `superleader/land_gate.py:110-159`, read in this checkout (last commit 2026-12-09) | 2026-12-09 | E13 gate terms |
| S8 | `studies/git9-first-flip-1212.md` (git9, first flip of the n=23 wave) + `studies/git42-firstflip-1212.md` (n=24 replay form) | 2026-12-12 | First-flip precedent at n=23/n=24; STUDY-note door-absence precedent |
| S9 | Live workspace measurement this run: slug absent, 302 `studies/` entries, seat-branch ref absent, HEAD `f4ea304727ec` | 2026-12-12 | E3, E12 stand-down and equivalence bound |

Dated sources inside thresholds: S1-S9 = 9 (S1-S5, S8-S9 are 2026-12-12, S6 is
2026-12-10, S7 is 2026-12-09; all inside 60 days of the 2026-12-12 study date
per `tools/study_freshness_check.py`; the subtractions above are proven math,
any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX state) with every wave readout.**
   This audit's central quantity — READY->LANDED latency for the subject row —
   is n/p in-clone (E2) for the fourth consecutive git11 wave audit (S3, S5, S8):
   the READY/SEEN notes live only on the hub. One readout line per row (READY
   at/by/sha12, FIX count, LANDED at) closes the hole with no new instrumentation
   and makes first-try decidable instead of brief-tier.
2. **Quote wave latencies as a band with n, never as one seat's number.**
   Commit->LANDED offsets here run 149s-161s at n=22 (median 156.5s, D) and the
   drift sign flips between waves (reading 2). git11's 157s is the median
   wearing a name tag; a report that credits or blames a position manufactures
   a speed fact the clocks do not contain.
3. **Verify landed shas in-clone before citing the lander's note text, and
   re-measure byte counts, do not carry them.** Recipe used here: `git log
   --all --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes),
   `git show --stat` (1 file, +222), landed-bytes == HEAD-bytes (18938, diff 0),
   landed-version grep re-measured (48, E6). The predecessor file's own byte
   count (18207) did not survive re-measurement (E5); the equality did. The
   seat-branch sha stays n/p (E3); state that bound instead of claiming a tree
   diff this clone cannot perform.
4. **Keep the three clocks apart and label every latency with its endpoints
   and allocation n.** "157s" here is lander-commit -> hub-flip spacing inside
   a 149s-161s band (D, n=22 of n=25), not builder latency and not
   READY->LANDED. Order agreement is proven only for the allocated 22 (E10,
   reading 3); the 3 interleaved unallocated flips are n/p and must stay out
   of any "the wave flipped in commit order" sentence without its n.
5. **Seat-free is not row-released.** At the 2026-12-12T04:30:34Z probe git11
   is OPEN=0 (E11) while 11 READY rows await verdicts, the git15 row sits with
   its FIX closed but orchestrator resume pending engine, Fill16 seats stay
   claimed-stuck on mirror lag, and the HELP-blocked 7 persist. A landing wave
   restores seats (this fill22 exists for that, 22 studies for 22 zeroed
   seats), but blocked rows still need their own release path; never read a
   seat gauge as a row verdict. Note also what did corroborate in-clone: the
   brief's git15 sha `3adb381` is exactly this wave's parent commit (E8/E11)
   — brief shas are checkable, brief clocks are not; use each at its tier.

## First executable step

On the next landing wave this seat observes: write one readout line per row —
filed (row-id decode), READY at/by/sha12, FIX state, lander-commit time,
LANDED time — then apply lesson 2 (band + n) before any per-seat comment.
Check: the readout reproduces this file's table from hub notes + `git log`
alone (git11: 4260s = 4103s + 157s; order match 22 of 22 allocated offsets
149s-161s; READY->LANDED split filled instead of n/p).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX state) are brief-supplied;
  only filed/commit/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E7/E9/E11 and every D leg using them must be
  re-issued, not patched silently.
- The 3 unallocated wave commits (E9) have no done instant here, so mid-block
  hub order for git positions 11/13/14 rests on nothing; flip order is proven
  only for the allocated 22 (all 22 happen to keep the wave endpoints).
- First-try is a tier-B absence (E2/reading 4), not a proven negative: a hub
  FIX note this clone cannot see would overturn it without changing any git fact.
- Single-seat audit of one wave (n=1 subject row; order test n=22): lesson 1 is
  the prerequisite for stronger claims on the next wave, per S3/S5/S8's identical
  hole. The E5 byte-count discrepancy is left visible, not silently corrected
  in the predecessor, which this row must not rewrite.

## FILES

studies/git11-wave32-landing-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave32-landing-1212.md` -> `45` (exit 0; >= 5 required; checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave32-landing-1212.md` -> `dated=17 oldest=2026-12-09 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> last line recorded on the row note with the READY (checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_261212043044b20022`; tip sha on the row note (supervisor pushes).
One new file: `studies/git11-wave32-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
