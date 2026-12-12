# First flip of the wave27 25-wave: git13's landing `dc13aadde8de` — 2026-12-12

Study date: 2026-12-12
Seat: git13 · Own row studied: `t_2612120133104b2e1c` (SL-GOAL fill17, cycle119 replacements) · Slug: `git13-wave27-firstflip-1212` · This row: `t_26121202345391d303` (SL-GOAL fill20, cycle125 replacements)
Question: the note chain claim/SEEN -> READY -> LANDED for git13's row landed
2026-12-12T02:27:41Z, the FIRST flip of the 25-row burst_lander wave, its
READY->LANDED latency and first-try status, with >=5 dated sources and a ranked
fleet lesson (first = do first).

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git13-wave27-firstflip-1212.md`
  is absent in this worktree, no `*wave27*` slug exists in `studies/` (210 entries), and
  `git log --all --oneline -- studies/git13-wave27-firstflip-1212.md` is empty, so no
  other row landed this file first. This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12T02:34:33Z (OPEN=0 for this seat, B);
  clone HEAD freeze = `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` at 2026-12-12T02:53:28Z
  (G). Every count below is true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run.
  Missing clocks are written n/p (not published), never borrowed from a sibling row.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: audit git13's own landed row `t_2612120133104b2e1c` (done 2026-12-12T02:27:41Z,
  FIRST flip of the 25-wave): its note chain claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at, READY->LANDED latency, first-try or FIX-rounds; verify the lander's
  squash sha myself; cite the other open rows at the freeze; note git13's separate
  blocked row; end with >=5 dated sources and a ranked conclusion.
- BEST: reuse the first-flip method of the n=23 precedent (`studies/git9-first-flip-1212.md`)
  and the tier discipline of the landed file itself (`studies/git13-h19-landing-1212.md`);
  keep the three clocks apart (row-id filing, lander commit, hub LANDED); prove the
  landed sha with `--grep` + ancestor + `--stat` in-clone; leave hub-only notes n/p.
- DATA: filed 2026-12-12T01:33:10Z (G decode of the row id); lander commit
  `dc13aadde8de97c55ac71a039c9d811abae931b0` 2026-12-12T02:24:12Z, 1 file +331 (G);
  LANDED done 2026-12-12T02:27:41Z (B, brief allocation); wave = 25 commits
  2026-12-12T02:24:12Z-02:25:20Z (G) / 25 hub flips 2026-12-12T02:27:41Z-02:28:38Z (B).
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds only
  `study_freshness_check.py`), so this note ships inside the deliverable, per the
  precedent in the landed file itself (`studies/git13-h19-landing-1212.md:49-52`).
- PLAN: (1) stand-down + predecessor reads; (2) evidence table with row ids +
  at-times and tiers; (3) verify squash equivalence in-clone; (4) stage table,
  recomputed; (5) wave-order test (commit order vs LANDED order, n=20 allocated
  done times of n=25 commits); (6) ranked lessons; (7) CHECK grep + freshness +
  full suite via the checker sub-agent; commit this file only.
- DONE-10/10: stand-down clean; evidence table with timestamps + LANDED sha;
  >=5 dated sources under Sources; every number labelled B, G or D with n stated;
  READY instant and any FIX state stay n/p where the clone cannot see them;
  `git status` shows only this one studies file; READY note carries branch/sha +
  CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git13-h19-landing-1212.md` (this seat, the landed file itself) — owns the
  predecessor chain into the 2026-12-12T01:27:17Z landing and the first-try citation
  recipe; this study audits that file's own landing at the next wave, it does not
  re-derive the predecessor chain.
- `studies/git9-first-flip-1212.md` (git9) — owns the first-flip stage-table method,
  the squash-verification recipe and the commit-order reading at n=23; re-tested
  here at n=25 commits / n=20 allocated done times, on a head row with no BURST
  window named.
- `studies/own-help-blocked-update-1210.md` (git13) — owns the separate blocked
  row's clocks (r13 re-post 2026-12-11T06:26:49Z, r14 latest 2026-12-11T11:28:21Z);
  cited here only to keep that row distinct from the studied row.
- `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — owns the 7 HELP-blocked
  seat list (git13/21/28/29/41/5/6) as board state; cited at this freeze only.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git13 row `t_2612120133104b2e1c` (SL-GOAL fill17) | 2026-12-12T01:33:10Z | Filed (row-id decode `261212013310`, the house decode validated in S5). Seat git13's allocated file was `studies/git13-h19-landing-1212.md`. | G |
| E2 | Claim/SEEN -> READY notes on this row | n/p | The SEEN/READY hub notes, their authors and instants, and the READY sha text are not in this clone (no board export is committed; the landed file defers them: `studies/git13-h19-landing-1212.md:330-331`). Grep of the row id in-tree hits only that landed file. READY->LANDED latency therefore cannot be split out below; only commit->LANDED (209s, D) is measurable. | — |
| E3 | Pre-land seat-branch commit | n/p | `refs/remotes/origin/burst/t_2612120133104b2e1c` is absent from local refs (measured this run), so the seat-branch sha the lander squashed from is not published in-clone. | G |
| E4 | Lander commit `dc13aadde8de97c55ac71a039c9d811abae931b0` | 2026-12-12T02:24:12Z | `git show --stat`: 1 file, +331, `studies/git13-h19-landing-1212.md` only; subject "SL-GOAL study git13-h19-landing-1212 [fill17] (burst agent git13, row t_2612120133104b2e1c)"; author/committer `B4L Fleet`, git-clock 2026-12-11T21:24:12-05:00. Parent `02e686ebcb7e` (git32) at 2026-12-12T02:10:27Z, 825s before the wave (D). | G |
| E5 | Squash-equivalence check (this run) | measured 2026-12-12 | `git log --all --grep=t_2612120133104b2e1c` = exactly one commit (`dc13aad`); `merge-base --is-ancestor dc13aad HEAD` = yes; child is `1c5f831e2c20` (git21, 2026-12-12T02:24:14Z). The landed commit is a real mainline ancestor, not a second copy. Tree-level equivalence against the seat branch stays bounded by E3: the branch sha is n/p, so equivalence is proven for the landed commit itself, not diffed against its source. | G |
| E6 | Landed file re-measured | measured 2026-12-12 | On the E4 version, brief-CHECK grep count = 54, matching the file's own Check line (`studies/git13-h19-landing-1212.md:324`); `git diff dc13aad HEAD` on the file = 0 lines and exactly one commit ever touched it, so the landed version is the version at HEAD. | G |
| E7 | LANDED flip of this row | 2026-12-12T02:27:41Z | Done at 2026-12-12T02:27:41Z per the fill20 brief allocation (git13 line), the FIRST flip of the 25-wave; commit->LANDED = 209s (D). The LANDED note text/sha lives on the hub row, not in this tree; the sha it must name is E4 (prefix `dc13aadde8de`), verified in E5. | B + D |
| E8 | Wave frame (git clock) | 2026-12-12T02:24:12Z-02:25:20Z | 25 lander commits, span 68s (D), mean spacing 68/24 = 2.83s (D); first `dc13aad` (git13), last `e89b71a9dc28` (git2, row `t_2612120150105edabc`). One internal commit gap of 19s (git23 at 02:24:52Z -> git8 at 02:25:11Z, D); all other gaps are 1-3s. | G + D |
| E9 | Wave frame (hub clock) | 2026-12-12T02:27:41Z-02:28:38Z | 25 flips, span 57s (D), mean spacing 57/24 = 2.38s (D). The 20 allocated done times run git13 02:27:41Z, git21 02:27:44Z, git19 02:27:46Z, git28 02:27:49Z, git12 02:27:53Z, git39 02:27:55Z, git40 02:28:01Z, git31 02:28:03Z, git10 02:28:06Z, git24 02:28:10Z, git26 02:28:12Z, git9 02:28:15Z, git22 02:28:17Z, git29 02:28:19Z, git25 02:28:23Z, git27 02:28:26Z, git23 02:28:28Z, git8 02:28:30Z, git30 02:28:36Z, git2 02:28:38Z. The 5 unallocated commits (git1 double-landing, git3/git4/git5/git6 round-28 plans) have no done instant in this brief: n/p. | B + D |
| E10 | git13's separate blocked row | filed 2026-12-11T02:21:42Z; r14 latest 2026-12-11T11:28:21Z | A different git13 row: the fill24 HELP-blocked row, row id not quoted in brief/repo (`tests/test_help_blocked_release_1210.py:133`); r13 re-post 2026-12-11T06:26:49Z -> r14 latest 2026-12-11T11:28:21Z (`studies/own-help-blocked-update-1210.md:66-75`). Still one of the 7 HELP-blocked rows at the 2026-12-12T02:34:33Z probe freeze (S1, S8). Landing E7 does not release it. | P + B |
| E11 | Other open rows at the brief freeze | freeze 2026-12-12T02:34:33Z | Brief-supplied at that freeze: 5 READY rows still await lander verdicts (git1/git3/git4/git5/git6, READYs 2026-12-12T02:11Z-02:14Z; git5 is the round-2 FIX recovery); Fill24 leaves 23 rows todo unclaimed at cycle125 (do not duplicate them); git15's row `t_261212021054a428f4` is PAUSED-note/FIX-row with engine_helper2 (evidence only, do not touch); HELP-blocked 7 still blocked (git13/21/28/29/41/5/6); git4's old READY row stands still blocked. These are rows distinct from the wave commits of the same seats. | B |
| E12 | This slug / tree state at writing | 2026-12-12T02:57:35Z | `studies/git13-wave27-firstflip-1212.md` absent before this edit; 210 entries in `studies/`; HEAD `a6c08562fa2b` at 2026-12-12T02:53:28Z. The harness `opencode.json` edit in this worktree is present, unstaged, and never staged by this row. | G |
| E13 | Coded gate + note kinds, this checkout | read 2026-12-12 | `land_gate.decide` (`superleader/land_gate.py:110-118`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. `ready_note` (`superleader/ready_note.py:96-104`): kinds READY/LANDED/SEEN/FIX only. | G code |

## Stage table — git13 row, computed this run (D)

| Stage | From → to | Duration | Share of filed→LANDED |
|---|---|---|---|
| Filed → lander commit | 2026-12-12T01:33:10Z → 2026-12-12T02:24:12Z | 3062s | 93.6% |
| Lander commit → hub LANDED | 2026-12-12T02:24:12Z → 2026-12-12T02:27:41Z | 209s | 6.4% |
| Filed → LANDED (total) | 2026-12-12T01:33:10Z → 2026-12-12T02:27:41Z | 3271s | 100% |
| LANDED → leader probe | 2026-12-12T02:27:41Z → 2026-12-12T02:34:33Z | 412s | — |
| READY → LANDED | n/p → 2026-12-12T02:27:41Z | cannot be split (E2) | — |

The filed→commit leg is clock time, not measured work time: it contains the
seat's build, its READY/SEEN notes (E2, n/p), and the wait for the lander drain
whose previous commit sits 825s before the wave (E4/E8). Nothing in this clone
splits it further.

## Wave-order test — does first flip track commit order? (D, n=20 of n=25)

For all 20 allocated rows, hub LANDED order (E9, B) equals lander-commit order
(E8, G) seat for seat, with no inversions. Commit→LANDED offsets over those 20
run 198s-217s, median 212s (D); git13's 209s offset is tied-4th smallest, not the
fastest — the fastest offsets are the last rows (git30 and git2, 198s). Readings:

1. **First flip = earliest lander commit, by 2s.** git13 committed at
   2026-12-12T02:24:12Z, git21 two seconds later (G), and flipped first at
   2026-12-12T02:27:41Z (B). First position is a drain-order fact about one
   pass, as at n=23 in S5 — now confirmed on a second wave.
2. **First flip is not the shortest latency, and not a speed credit.** git13's
   209s sits inside a 19s offset band (198s-217s, D) produced by near-uniform
   ~2-3s hub spacing. Crediting the head seat with speed inverts the evidence:
   every row waited out the same ~3.5-minute drain spacing.
3. **The 19s commit gap leaves no hub gap.** Commits pause 19s before git8
   (E8, G) yet hub flips continue at 2s spacing (git23 02:28:28Z -> git8
   02:28:30Z, B), so offsets compress 217s -> 199s across the gap (D). The hub
   clock is paced by the flip loop, not by commit arrival — offsets measure
   queue position in two different passes, not per-row work.
4. **First-try status: no FIX evidence, tier B only.** The brief names no FIX
   and no BURST window for this row (contrast S5's head row, which had a
   pre-READY BURST window), and exactly one lander commit exists for the row
   (E5, G). But FIX/BURST notes are hub-side (E2): absence in the brief is
   brief-tier evidence, not a clone-proven first try. First flip and first try
   stay separate columns.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill20 brief (cycle125) + leader probe it quotes: 25 flips 2026-12-12T02:27:41Z-02:28:38Z, 20 allocations with done times, probe 2026-12-12T02:34:33Z OPEN=0, 5 READY awaiting verdicts, Fill24 23 todo, git15 row, HELP-blocked 7 | 2026-12-12 | E7, E9, E10, E11; freeze |
| S2 | Lander commit `dc13aadde8de` in this clone: `git show --stat` (1 file, +331, parent, subject) | 2026-12-12 | E4, E5 commit facts, squash verdict |
| S3 | Landed file `studies/git13-h19-landing-1212.md` at E2 commit and at HEAD: own Check line, READY deferral lines 330-331 | 2026-12-12 | E2, E6 re-measurement (grep 54) |
| S4 | Wave commits `02e686ebcb7e..e89b71a9dc28` (25) + parent, measured via `git log` this run | 2026-12-12 | E8 git span/order/gap; wave-order test |
| S5 | `studies/git9-first-flip-1212.md` (git9, first flip of the n=23 wave) | 2026-12-12 | First-flip method, three-clock discipline, squash recipe, n=23 precedent |
| S6 | `studies/own-help-blocked-update-1210.md` (git13 blocked-row update) + `tests/test_help_blocked_release_1210.py:133` | 2026-12-12 | E10 separate blocked row clocks; row-id-not-quoted finding |
| S7 | `superleader/land_gate.py:110-118` + `superleader/ready_note.py:96-104`, read in this checkout (last commits 2026-12-09 and 2026-12-08) | 2026-12-12 | E13 gate/note-kind terms |
| S8 | `studies/fill19-fill27-landed-rate-1212.md:74` (git19) — 7 HELP-blocked seats list | 2026-12-12 | E10/E11 blocked-7 frame at earlier freeze |
| S9 | Live workspace measurement this run: slug absent, 210 `studies/` entries, seat-branch ref absent, HEAD `a6c08562fa2b` | 2026-12-12 | E3, E12 stand-down and equivalence bound |

Dated sources inside thresholds: S1-S9 = 9 (all 2026-12-12, inside 60 days of the
2026-12-12 study date per `tools/study_freshness_check.py`; the subtractions above
are proven math, any age, and are not counted).

## Ranked lessons (first = do first)

1. **Export the READY instant (and any FIX/BURST state) with every wave readout.**
   This audit's central quantity — READY->LANDED latency for the head row — is
   n/p in-clone (E2): the READY/SEEN notes live only on the hub, and the landed
   file itself defers its sha to the row note (`studies/git13-h19-landing-1212.md:330-331`).
   One readout line per row (READY at/by/sha12, FIX count, LANDED at) closes the
   hole with no new instrumentation and makes first-try decidable instead of
   brief-tier.
2. **Read first-flip as drain order: check commit order before crediting any seat.**
   At n=20 allocated of n=25 commits the LANDED order equals lander-commit order
   seat for seat, and the head offset (209s) is not the fastest (198s, last rows).
   A first-flip report that prints no commit times credits speed where the clocks
   show queue position — the second wave in a row showing this (S5 at n=23).
3. **Verify landed shas in-clone before citing the lander's note text.** Recipe
   used here: `git log --all --grep=<row>` (exactly one hit), `merge-base
   --is-ancestor` (yes), `git show --stat` (1 file, +331), landed-version grep
   re-measured (54 = claimed, E6). The seat-branch sha stays n/p (E3); state that
   bound instead of claiming a tree diff this clone cannot perform.
4. **Keep the three clocks apart and label every latency with its endpoints.**
   "209s" here is lander-commit -> hub-flip spacing in a 198s-217s band (D), not
   builder latency and not READY->LANDED. The builder-visible leg is
   filed->commit = 3062s of clock time including drain wait (E4, 825s quiet
   before the wave). A latency quoted without its two clock names manufactures
   speed or slowness.
5. **Seat-free is not row-released.** At the 2026-12-12T02:34:33Z probe git13 is
   OPEN=0 (E11) while its separate HELP-blocked row persists (E10), 5 READY rows
   await verdicts, and 23 Fill24 rows sit todo unclaimed. A landing wave restores
   seats (this fill20 exists for that), but blocked rows still need their own
   quoted-ground release path; never read a seat gauge as a row verdict.

## First executable step

On the next landing wave this seat observes: write one readout line per row —
filed (row-id decode), READY at/by/sha12, FIX/BURST state, lander-commit time,
LANDED time — then apply lesson 2 (commit order vs LANDED order) before any
per-seat comment. Check: the readout reproduces this file's table from hub notes
+ `git log` alone (git13: 3271s = 3062s + 209s; order match n=20 of n=25;
offsets 198s-217s; READY->LANDED split filled instead of n/p).

## Risks

- Hub clocks (done times, probe freeze, READY/FIX/BURST state) are brief-supplied;
  only filed/commit/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, E7/E9/E11 and every D leg using them must be
  re-issued, not patched silently.
- The 5 unallocated wave commits (E9) have no done instant here, so the hub span
  57s and last-flip position of git2 rest on the brief's wave totals (25 flips,
  2026-12-12T02:27:41Z-02:28:38Z), with git order proven only for the allocated 20.
- First-try is a tier-B absence (E2/D-reading 4), not a proven negative: a hub
  FIX note this clone cannot see would overturn it without changing any git fact.
- Single-seat audit of one wave (n=1 head row; order test n=20): lesson 1 is the
  prerequisite for stronger claims on the next wave, per S5's identical hole.

## FILES

studies/git13-wave27-firstflip-1212.md (new — this row's only changed file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave27-firstflip-1212.md` -> `45` (exit 0; >= 5 required; checker sub-agent, final file).
- Freshness: `python3 tools/study_freshness_check.py studies/git13-wave27-firstflip-1212.md` -> `studies/git13-wave27-firstflip-1212.md: dated=15 oldest=2026-12-08 reference=2026-12-12` (exit 0; no STALE).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 124.74s` (exit 0; checker sub-agent; this row adds no code).

## READY

READY: branch `burst/t_26121202345391d303`; tip sha on the row note (supervisor pushes).
One new file: `studies/git13-wave27-firstflip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
