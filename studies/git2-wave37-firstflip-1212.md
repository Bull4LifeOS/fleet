# First flip of the wave37 landing: git2's row `t_261212055254c35898` — 2026-12-12

Slug: `git2-wave37-firstflip-1212` · Date: 2026-12-12 · Seat: git2 · This row: `t_26121206231543dd9a`
Subject row: `t_261212055254c35898` (`SL-X CHECK (burst agent git2, row t_261212055254c35898)`,
brief-stated done 2026-12-12T06:18:08Z — the FIRST flip counted in the wave37 landing)

FILES: studies/git2-wave37-firstflip-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git2-wave37-firstflip-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git2-wave37-firstflip-1212.md`
  returns 0 lines, so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git2-wave37-firstflip-1212.md` -> grep exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T06:23:03Z (OPEN=0 for each allocated
  seat, brief tier B, 295 s after the subject LANDED second); clone HEAD freeze =
  `406e28280acd` at 2026-12-12T06:53:20Z (git, tier G; stamp `2026-12-12T01:53:20-05:00`
  converted). Every count below is true only at its stated freeze; brief context at
  the probe (~26 claimed git rows still open post-wave on the pre-wave snapshot;
  fill16b/fill5b rows claimed-stuck BURST brief-404 on mirror lag, wait for
  BRIEF-MIRROR; git15 row todo re-offered with FIX closed at main `3adb381` and
  orchestrator resume pending engine, evidence only; 7 HELP-blocked rows still
  blocked, with separate blocked rows for the git13/git28 seats) is tier B at
  2026-12-12T06:23:03Z and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill23b git2 allocation: audit the just-landed row
  `t_261212055254c35898` (brief-stated done 2026-12-12T06:18:08Z, FIRST flip counted
  in the wave37 landing brief-stated 2026-12-12T06:18:08Z-06:20:17Z over 23 allocated
  seats): reconstruct its note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED
  note sha/at), measure READY->LANDED latency and first-try vs FIX-rounds, and
  check brief-404/mirror lag. Deliverable: this one file — evidence table with
  timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do first).
  Nothing else changes.
- **BEST:** Extend, do not rebuild. The predecessor first-flip study
  `studies/git34-wave35-firstflip-1212.md` (landed commit `c07b04c5f41e`,
  2026-12-12T06:15:02Z) already fixed the blob-proof, wave-order and lag-taper
  forms for a first flip; `studies/git6-wave35-landing-1212.md` (2026-12-12) is the
  prior audit of the same deliverable file the subject row renewed;
  `studies/git2-wave33-landing-1212.md` (2026-12-12) is this seat's own slice
  method; `superleader/land_gate.py` (2026-12-09) is the rule a lander mirrors.
  This study replays only the subject row's git identity and wave37 position, and
  re-tests first-flip at n=23 allocated / 25 commits in the first sub-block. No
  new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (2026-12-12T06:53:20Z). Subject landed
  commit `efb463ecee18ee5e472a4003fa556b00556663dd`: resolves, ancestor of HEAD,
  subject names git2 + `t_261212055254c35898`, 1 file
  (`skills/superleader/references/delegation-briefs.md`, 2 insertions / 2 deletions),
  parent `2a2d6991d561` (2026-12-12T05:54:36Z, pre-wave HEAD); git stamp
  `2026-12-12T01:09:55-05:00` converts to 2026-12-12T06:09:55Z (G);
  `git log --all --grep=t_261212055254c35898` = exactly one commit (G); blob at the
  subject commit equals blob at HEAD,
  `ba8e83809a3c96235784d27d95866a6c58f14f71` (G); pin test
  `tests/audit/test_delegation_briefs_s03.py` re-run this run: 5 passed (G). Hub
  LANDED second 2026-12-12T06:18:08Z, wave window, probe and the other 22 allocated
  done seconds are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded.
  `tools/test_study_door.py` is absent in this checkout (`tools/` holds
  `study_freshness_check.py`, measured this run), so this note ships inside the
  deliverable, per the precedent in `studies/git34-wave35-firstflip-1212.md:28-79`
  and `studies/git2-wave33-landing-1212.md:15-61` (both 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the subject
  commit in git (resolve, ancestor, subject, files, parent, author=committer,
  UTC converted from -05:00, `--all --grep` count, blob equality, later path
  history); (3) replay all 23 allocated wave37 commits the same way and join the
  brief hub seconds (B) as lags (D), plus the 2 unallocated commits inside the
  25-commit first sub-block; (4) stage table filed -> commit -> hub, with READY
  left n/p and READY->LANDED bounded, not invented; (5) wave-order test git vs hub
  (n=23, 253 pairs); (6) FIX/first-try and brief-404/mirror reading against the
  brief and the clone (no FIX named for this row; separate blocked rows for the
  git13/git28 seats and the fill16b/fill5b BURST-404 cohort are distinct rows);
  (7) ranked conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave37-firstflip-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `efb463ecee18`; >=5 dated
  sources; ranked conclusion; `git status` shows only this studies file added by
  this row (pre-existing harness `opencode.json` edit excluded, never committed);
  full suite green with the count on the READY note.

## Question

Was git2's row the first flip of the wave37 landing on both clocks, and what did
the lander have to see before the brief-stated hub flip at 2026-12-12T06:18:08Z?
Three sub-questions decide it: (a) does a git commit naming git2 +
`t_261212055254c35898` exist, land exactly the subject deliverable, and sit first
in the wave's commit order? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order for
the 23 allocated rows? (c) can claim/SEEN/READY seconds, READY->LANDED latency,
or a FIX/first-try verdict be read from this clone at all — and if not, what
bounds are honest?

A naming hazard decides how (a) must be answered: the brief calls this landing
wave37 (cycle149 replacements, fill23b), while the subject commit says only
`SL-X CHECK` with no wave label, and the other landed files in the same block say
wave34/wave35, SL-PLAN round 32, SL-E or SL-X, from fill16b/fill23 cohorts (all
tier G subjects, 2026-12-12). Identity below is paired by row id in the commit
subject, never by wave label and never by clock proximity.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git34-wave35-firstflip-1212.md` (git34, 2026-12-12) | First-flip method: PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer (1st of 23 hub / 1st of 25 git), lag-taper reading, READY bounds discipline | Previous wave (hub 05:43:28Z-05:44:26Z); this wave's head row and n=23 re-test are new |
| `studies/git6-wave35-landing-1212.md` (git6, 2026-12-12) | Audit of the previous `delegation-briefs.md` STUDY-note renewal (`4f75c7b01818`, hub 2026-12-12T05:44:12Z); records a later same-file burst commit prefix `2491a3c7` at 2026-12-12T05:56:34Z for this subject row, not yet merged at its freeze | That row has now landed as `efb463ecee18` (G); this study verifies the landing and grades the conditional bound the recorded prefix would give |
| `studies/git2-wave33-landing-1212.md` (git2, 2026-12-12) | This seat's slice method: commit-order fit, conditional READY bound, stamp-the-clock recipe still unbuilt | Middle flip (6 of 11) there; a head (first) flip here tests the bound at the block edge |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window | The mirror, not the lander: no board DB is in this clone, so its application here is a reconstruction, labelled as such |

## Distinction table (do not conflate successive rows)

| Row | Filed (id decode) | Authored | Landed commit (git) | Hub LANDED (brief) |
|---|---|---|---|---|
| t_261212045305afbb35 (previous same-file renewal, git6) | 2026-12-12T04:53:05Z | `skills/superleader/references/delegation-briefs.md` STUDY note (rule 15 kept) | `4f75c7b01818` 2026-12-12T05:40:41Z | 2026-12-12T05:44:12Z |
| **t_261212055254c35898 (subject of this study, git2)** | **2026-12-12T05:52:54Z** | **`skills/superleader/references/delegation-briefs.md` STUDY note (rule 15 kept)** | **`efb463ecee18` 2026-12-12T06:09:55Z** | **2026-12-12T06:18:08Z (FIRST flip, tier B)** |
| t_26121206231543dd9a (this fill23b row) | 2026-12-12T06:23:15Z | `studies/git2-wave37-firstflip-1212.md` (this file) | not yet landed at freeze | — |

Merging any two of these rows moves every leg by 25-90 minutes; the subject row
renewed the same embedded STUDY note the two rows above it also renewed (inside
`delegation-briefs.md:2-7`), so only the row id in the commit subject separates
them. The last row's filing decode (2026-12-12T06:23:15Z, tier G-derived) is 12 s
after the brief probe second (tier B) — the refill row follows the zeroing probe,
it does not precede it.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212055254c35898` (row-id decode `261212055254`) | 2026-12-12T05:52:54Z | G (decode; house decode in `studies/git34-wave31-landing-1212.md` via `studies/git34-wave35-firstflip-1212.md:100-107`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:50-51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, `skills/superleader/references/delegation-briefs.md:2-7` at the landed commit and at HEAD | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) naming this row, and records the pin test green before its edit (`:5`) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout (measured this run) |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:43-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no branch named `*055254c35898*` in local refs this run; a burst-branch prefix `2491a3c7` at 2026-12-12T05:56:34Z for this row is recorded in `studies/git6-wave35-landing-1212.md:110` (2026-12-12), but that object is absent in this clone (`git cat-file -t 2491a3c7` fails, this run) | NIC here (B-recorded there) | Squash equivalence cannot be diffed against the original seat commit — the object is not in this clone | Byte-equivalence with the seat's original commit (see row 7 for the one-copy proof instead, and Stage table for the conditional bound) |
| 6 | Landed commit `efb463ecee18ee5e472a4003fa556b00556663dd`, subject `SL-X CHECK (burst agent git2, row t_261212055254c35898)`, 1 file (`delegation-briefs.md`, 2 insertions / 2 deletions), parent `2a2d6991d56150c67ccd4ce434e43d6cbd9d9483`, author = committer | committer 2026-12-12T06:09:55Z (`2026-12-12T01:09:55-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `406e28280acd`, single subject file; the diff touches only the STUDY note (`:2` row id, `:5` predecessor added) — rule 15 (`:52`) is word-for-word unchanged; pin test re-run 5 passed this run | Any hub note text — git carries no notes |
| 7 | Squash equivalence of the landed sha | blob `ba8e83809a3c96235784d27d95866a6c58f14f71` at `efb463ecee18` == blob at HEAD `406e28280acd`; `git log efb463e..HEAD -- <path>` empty | G | The landed content is byte-identical to what is on main HEAD and no later commit touched the file — equivalence verified by blob, not by subject-line matching | The original burst-branch sha named in the (absent) READY note |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T06:18:08Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 493 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on the 493 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row; exactly one commit names this row and no later commit touches its file to HEAD | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T06:53:20Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; this fill23b brief was readable at claim this run; the brief's fill16b/fill5b claimed-stuck BURST brief-404 cohort and its separate blocked rows (git13/git28) are distinct rows | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12 |
| 11 | Leader OPEN=0 probe for git2 | 2026-12-12T06:23:03Z, 295 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill23b study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4, 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of the
form "READY was posted at HH:MM:SS" for this row would invent a timestamp; this
study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T05:52:54Z -> 06:09:55Z | 1021 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 06:09:55Z -> 06:18:08Z | 493 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 05:52:54Z -> 06:18:08Z | 1514 s | 493 s is 32.6% of the total — far share-er than the predecessor wave's head row, because this row is a 2-line note renewal, not a new study |
| READY -> hub LANDED | READY at n/p -> 06:18:08Z | >493 s and <=1514 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable. Conditional tightening only: if the burst-branch prefix `2491a3c7` recorded at 2026-12-12T05:56:34Z (`studies/git6-wave35-landing-1212.md:110`, object absent here) is the original commit, READY follows it, giving <=1294 s — labelled conditional, never used as a point |
| Hub LANDED -> leader probe | 06:18:08Z -> 06:23:03Z | 295 s | B clocks |
| Filed -> leader probe | 05:52:54Z -> 06:23:03Z | 1809 s | G-B derived |

## Wave-order test — does first flip track commit order? (D, n=23 allocated)

Replayed 2026-12-12 at HEAD `406e28280acd`: the first sub-block after pre-wave
parent `2a2d6991d561` is 25 commits (2026-12-12T06:09:55Z-06:15:43Z allocated
commits; the 2 unallocated commits sit inside at 06:11:33Z and 06:15:23Z); every
allocated row below resolves to exactly one `--all --grep` commit, an ancestor of
HEAD (verified for all 23, tier G), naming its seat + row and landing exactly one
file, except the two unallocated commits noted (2 files each). Hub LANDED seconds
are brief tier B; lags are derived (D). Positions are allocated rank 1-23; overall
first-parent positions in the 25-commit sub-block are 1-4, 6-22 and 24-25 for the
allocated rows (the two unallocated commits hold overall positions 5 and 23).
Commit shas shown truncated to 12; full subject sha in row 6 above.

| Pos (allocated) | Seat | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|
| 1 | **git2** | **efb463ecee18** | **2026-12-12T06:09:55Z** | **2026-12-12T06:18:08Z** | **493** |
| 2 | git4 | 1dc31dea65e7 | 2026-12-12T06:10:16Z | 2026-12-12T06:18:14Z | 478 |
| 3 | git1 | b3fad8bf223a | 2026-12-12T06:10:40Z | 2026-12-12T06:18:21Z | 461 |
| 4 | git5 | 3b9cfcc74769 | 2026-12-12T06:11:06Z | 2026-12-12T06:18:25Z | 439 |
| 5 | git7 | 204c0454b029 | 2026-12-12T06:12:04Z | 2026-12-12T06:18:42Z | 398 |
| 6 | git33 | 6d693c9f2bb1 | 2026-12-12T06:12:15Z | 2026-12-12T06:18:50Z | 395 |
| 7 | git20 | 308959879395 | 2026-12-12T06:12:21Z | 2026-12-12T06:18:55Z | 394 |
| 8 | git32 | b3bd1a62d644 | 2026-12-12T06:12:26Z | 2026-12-12T06:18:58Z | 392 |
| 9 | git26 | ef4e6254a438 | 2026-12-12T06:12:39Z | 2026-12-12T06:19:02Z | 383 |
| 10 | git28 | b0fa3ec22148 | 2026-12-12T06:12:45Z | 2026-12-12T06:19:08Z | 383 |
| 11 | git13 | 8c4b27b815de | 2026-12-12T06:12:55Z | 2026-12-12T06:19:13Z | 378 |
| 12 | git22 | 18fd2f15791c | 2026-12-12T06:13:11Z | 2026-12-12T06:19:19Z | 368 |
| 13 | git12 | eea772fd2bc4 | 2026-12-12T06:13:24Z | 2026-12-12T06:19:27Z | 363 |
| 14 | git14 | 00f91f0d2f62 | 2026-12-12T06:13:31Z | 2026-12-12T06:19:31Z | 360 |
| 15 | git36 | 3d2b15e83c83 | 2026-12-12T06:13:38Z | 2026-12-12T06:19:36Z | 358 |
| 16 | git16 | bef123b5d8d6 | 2026-12-12T06:13:45Z | 2026-12-12T06:19:42Z | 357 |
| 17 | git19 | ef202ab14162 | 2026-12-12T06:13:53Z | 2026-12-12T06:19:46Z | 353 |
| 18 | git37 | 9d9e9262dd78 | 2026-12-12T06:14:03Z | 2026-12-12T06:19:51Z | 348 |
| 19 | git17 | 9c95806fef0c | 2026-12-12T06:14:25Z | 2026-12-12T06:19:54Z | 329 |
| 20 | git34 | c07b04c5f41e | 2026-12-12T06:15:02Z | 2026-12-12T06:19:58Z | 296 |
| 21 | git23 | 57ae91f210c3 | 2026-12-12T06:15:12Z | 2026-12-12T06:20:06Z | 294 |
| 22 | git39 | 3cf525ba64d0 | 2026-12-12T06:15:35Z | 2026-12-12T06:20:15Z | 280 |
| 23 | git40 | 1bea9e646745 | 2026-12-12T06:15:43Z | 2026-12-12T06:20:17Z | 274 |

Readings (D, G order vs B order):

1. **First on both clocks.** Git topological order over
   `2ca394da9218..1bea9e646745` (the first sub-block) places `efb463ecee18` first,
   its parent is the pre-wave HEAD `2a2d6991d561`, and its hub second
   06:18:08Z is the first of the 23 allocated (brief: "FIRST flip counted"). Git
   order and hub order agree seat-for-seat for all 23 allocated rows (253/253
   concordant pairs, D).
2. **The 2 unallocated commits are named, their hub seconds are not.** git3-PLAN
   `9a4dd8a103e9` (overall pos 5, 2026-12-12T06:11:33Z, 2 files under
   `docs/next_rows/`) and git6-PLAN `375a53e85349` (overall pos 23,
   2026-12-12T06:15:23Z, 2 files under `docs/next_rows/`) sit inside the 25-commit
   sub-block (all tier G) but the fill23b allocation gives no hub second for
   either. So the honest claim is "1st of 23 allocated (hub, B) and 1st of 25
   commits in the sub-block (git, G)" — never a bare "1st of 25" on the hub clock.
   Both sit after pos 1, so neither threatens the first-flip claim itself; only
   mid-block hub ranks are stated out of 23, never out of 25.
3. **The lag tapers monotonically.** Allocated lags run 493 s (pos 1, unique max)
   down to 274 s (pos 23), mean 372.8 s, median 368 s (n=23, D), non-increasing
   throughout with one tie (383 s, git26/git28) and no uptick — unlike the
   predecessor wave's single 1 s uptick (`studies/git34-wave35-firstflip-1212.md:214-221`,
   2026-12-12). The head seat's 493 s does not mean the head row waited longest by
   design: the git commits spread over 348 s while the hub flips compress into
   129 s, so later commits necessarily show shorter commit->hub spans. One median
   (368 s) describes no end row; quote range and direction.
4. **Hub span vs git span.** Allocated hub span 129 s (06:18:08Z-06:20:17Z, gaps
   2-17 s, median 5 s, D) vs allocated git span 348 s (gaps 5-58 s, median 10.5 s,
   D). Again the git clock is the wider clock and the hub clock the dense one (as
   in the predecessor wave, `studies/git34-wave35-firstflip-1212.md:222-227`,
   2026-12-12, and the reverse of the wave before it). Position is evidence
   (253/253 concordance), spacing is not identity.
5. **Boundaries are clean, and there is a second sub-block.** Pre-wave quiet:
   parent `2a2d6991d561` at 2026-12-12T05:54:36Z, 919 s before the block's first
   commit (tier G). The first sub-block ends at allocated-last `1bea9e646745`
   (2026-12-12T06:15:43Z); the next commit `8a57cfb35e2f` is at 2026-12-12T06:24:38Z,
   535 s later, starting a second 21-commit sub-block ending `3ac874c776f5` at
   2026-12-12T06:27:21Z, followed by the single Feed HEAD `406e28280acd` at
   2026-12-12T06:53:20Z, 1559 s after it (all tier G). So `2a2d6991d561..406e28280acd`
   reconciles exactly: 25 (first sub-block) + 21 (second) + 1 (Feed HEAD) = 47
   commits. The brief's "25+ rows, wave may have continued" (tier B) matches: the
   second sub-block's hub seconds are n/p in this allocation, so it is excluded
   from the census above, not merged into it.

## Findings

1. **The subject landing is identity-proven and first: PASS-ID, PARTIAL-NOTE.**
   Commit `efb463ecee18` is the only commit in all refs naming
   `t_261212055254c35898`, is an ancestor of HEAD `406e28280acd`, lands exactly the
   subject file (2 insertions / 2 deletions), its blob equals HEAD's blob
   `ba8e83809a3c`, and it is the first commit after pre-wave parent `2a2d6991d561`
   (all measured 2026-12-12). Its brief hub flip 2026-12-12T06:18:08Z is tier B
   and pairs by row id, never by the 493 s clock proximity.
2. **This landing is a 2-line STUDY-note renewal — the fourth in a serial chain —
   and the rule it carries did not move.** Same-file landings on
   `delegation-briefs.md`: `be6d13583185` (2026-12-12T03:09:35Z), `eda106d96941`
   (2026-12-12T04:09:36Z, +3601 s), `4f75c7b01818` (2026-12-12T05:40:41Z, +5465 s),
   then this row `efb463ecee18` (2026-12-12T06:09:55Z, +1754 s) — each time the
   embedded STUDY note is rewritten to name the new row while rule 15
   (`delegation-briefs.md:52`) and its checklist line (`:98`) stay word-for-word
   (diff at `efb463e` changes only `:2` and `:5`, tier G). The pin test
   `tests/audit/test_delegation_briefs_s03.py` re-runs green at HEAD (5 passed,
   this run, 2026-12-12); without that pin, four serial renewals would be exactly
   where fragment drift hides. The guard held.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim seconds
   are NIC (no board ledger in clone); the defensible statement is READY->hub in
   (493 s, 1514 s] by the gate shape (READY precedes the lander commit, follows
   filing). The 493 s figure is commit->hub sweep lag — quoting it as
   READY->LANDED would manufacture a latency this clone cannot support. The
   tighter <=1294 s bound from the recorded burst prefix `2491a3c7` at
   2026-12-12T05:56:34Z is conditional on a record in another study whose object
   is absent here (Stage table, row 5 of the evidence table): it narrows the
   bound if true, it never becomes a point either way.
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names no
   FIX leg for this row, and no FIX leg for this row exists in-clone — but FIX
   notes live only on the hub. The brief's blocked rows for git13/git28 and its
   fill16b/fill5b BURST-404 cohort are separate rows (tier B) and say nothing
   about this landed row. The honest verdict is "no FIX round evidenced at the
   2026-12-12T06:53:20Z freeze", with filed->commit (1021 s, D) as context, not
   proof. Brief-404/mirror lag for the subject row is likewise NIC (evidence row
   10); this fill23b brief was readable at claim, which proves nothing about the
   subject row's mirror state on 2026-12-12.
5. **Wave labels disagree across sources; row ids do not.** The brief says
   wave37/cycle149/fill23b; the subject commit says `SL-X CHECK` with no wave;
   block-mates say wave34/wave35/SL-PLAN round 32/SL-E/SL-X from fill16b/fill23
   cohorts (all tier G subjects, 2026-12-12). Any join on wave name pairs the
   wrong commits into this census. The row id in each commit subject is the only
   key that survives (subject pair: brief hub second 06:18:08Z <->
   commit `efb463ecee18` via `t_261212055254c35898`, tier B+G).
6. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-12T01:09:55-05:00 local but converts to 2026-12-12T06:09:55Z UTC —
   before conversion it appears to predate its own filing (05:52:54Z) by over
   four hours and land in the wrong position against its parent
   (2026-12-12T05:54:36Z). Convert before any date join, or the head commit
   inverts against the pre-wave HEAD.
7. **The embedded STUDY note is overwritten by the next landing, so git — not the
   file — is the attribution ledger.** At the parent, `delegation-briefs.md`
   carried git6's `t_261212045305afbb35` note; `efb463e` replaced it. Anyone
   reading only HEAD cannot tell rule 15's note was renewed four times in one
   night (2026-12-12); `git log --grep` (or the file's path history) can. A note
   carried inside the artefact it describes is evidence for that landing, never
   a history.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed (row
   id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit kind,
   lander-commit sha/time, hub LANDED second — captured at flip time, row-id
   keyed. This wave proves the cost again: for the head row on 2026-12-12 every
   note leg is NIC forever from clone evidence, READY->LANDED is only bounded
   (493 s, 1514 s], and first-try cannot be separated from a retry.
2. **Join waves by row id, never by wave label.** Brief wave37, subject-file
   `SL-X CHECK` (no wave) and block-mate wave34/wave35/PLAN names (2026-12-12)
   disagree inside one landing block; the commit-subject row id is the only
   stable key. Print both labels beside any wave claim, or the census silently
   mixes cohorts.
3. **Verify squash equivalence by blob at HEAD, not by subject text.** `git
   rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here
   `ba8e83809a3c`, 2026-12-12) plus one-`--grep`-hit + ancestor + single-file
   stat is the strongest identity a clone can state — and for a serially renewed
   file, pair it with the parent diff (only the STUDY-note line moved; rule 15
   unchanged, pin test green at both ends). Make it the standard landed-sha check.
4. **State READY latency only when a READY second exists; otherwise print
   filed->git and filed->hub bounds and label the leg NIC.** Never relabel
   git->hub lag (here 493->274 s, monotonic taper) as READY->LANDED time, and
   never promote a conditional tightening (here <=1294 s on a B-recorded prefix
   whose object is absent) into a measurement.
5. **Report wave lags as range + direction, not one median.** Here 493->274 s
   monotonic (n=23, mean 372.8 s, median 368 s, 2026-12-12) while the predecessor
   wave ran 245->188 s with one 1 s uptick (`studies/git34-wave35-firstflip-1212.md`,
   2026-12-12). A single median across either drift describes no actual end row;
   segment the block (here pos 1: 493 s; pos 22-23: 274-280 s) before quoting
   speed.
6. **Keep hub ranks honest about unallocated commits and later sub-blocks.** Two
   of the 25 first-sub-block git commits (git3 `9a4dd8a103e9` overall pos 5, git6
   `375a53e85349` overall pos 23, 2026-12-12) have no hub second in this brief,
   and a second 21-commit sub-block follows 535 s after the first ends with hub
   seconds n/p here: write "1st of 23 allocated (hub)" and "1st of 25 commits in
   the sub-block (git)", never a bare "1st of 25" — and never merge the second
   sub-block into this census.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-6 become
one-line readouts instead of replays. Rule 2 is the wave-specific addition
this block forced: without row-id joins, even a perfect export would be
filed under the wrong wave name.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill23b brief `t_26121206231543dd9a` (git2 allocation: done 2026-12-12T06:18:08Z first flip; 23 allocated done seconds 06:18:08Z-06:20:17Z; probe 06:23:03Z OPEN=0; ~26 claimed rows post-wave; git15 evidence note; separate blocked rows git13/git28; fill16b/fill5b BURST-404 cohort) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (47-commit range `2a2d6991d561..406e28280acd` = 25 + 21 + 1 Feed; 23 allocated SHAs resolve/ancestor/subject/file; subject blob equality; UTC conversions; order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Landed commit `efb463ecee18ee5e472a4003fa556b00556663dd` (`delegation-briefs.md`, 2 insertions / 2 deletions; parent `2a2d6991d561`; author = committer 2026-12-12T06:09:55Z) | 2026-12-12 | tool (within 60d) |
| S4 | Subject artefact `skills/superleader/references/delegation-briefs.md` (embedded STUDY note `:2-7`, rule 15 `:52`, checklist `:98`; predecessors `be6d13583185`, `eda106d96941`, `4f75c7b01818` in its DATA) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git34-wave35-firstflip-1212.md` (predecessor first-flip method, PASS-ID tiers, allocated-vs-wave disclaimer, lag-taper and READY-bounds discipline) | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git6-wave35-landing-1212.md` (previous same-file renewal audit; records burst prefix `2491a3c7` at 2026-12-12T05:56:34Z for this row at `:110`) | 2026-12-12 | tool (within 60d) |
| S7 | `studies/git2-wave33-landing-1212.md` (this seat's slice method, conditional READY bound, stamp recipe) | 2026-12-12 | tool (within 60d) |
| S8 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 43-51; last commit `2bc5454` 2026-12-09) | 2026-12-09 | tool (within 60d) |
| S9 | Pin test `tests/audit/test_delegation_briefs_s03.py` (landed `82e3764`, 2026-12-11; re-run this run 2026-12-12: 5 passed) and `tools/study_freshness_check.py` (60-day tool threshold; last commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-12 | tool (within 60d) |

9 dated sources; all are within 60 days of 2026-12-12. Hub note seconds
(claim/SEEN/READY/FIX) are absent (NIC/n/p) wherever graded above; nothing
hub-side was re-measured in this clone, and no number above rests on an
invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, blocked-row notes) are
  brief-supplied; only filing/commit/parent clocks were re-measured in this
  clone. If a hub export contradicts a brief instant, the wave table and every
  D lag using it must be re-issued, not patched silently.
- The filed->commit leg (1021 s) mixes claim, work, possible retries and drain
  wait; no work-time or first-try claim is made from it. READY->LANDED stays a
  bound until a note export supplies the READY second (lesson 1), and the
  conditional <=1294 s tightening rests on a burst prefix (`2491a3c7`) whose
  object is absent in this clone — if that record is wrong, the tightening is
  withdrawn and the (493 s, 1514 s] bound stands alone.
- Single wave, n=23 allocated order tests but n=1 head row: the order/lag
  readings rest on n=23 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The 2 unallocated flips' hub seconds (git3 `9a4dd8a103e9`, git6 `375a53e85349`)
  are n/p in the allocation and sit at git overall positions 5 and 23, after the
  subject; if either were in fact flipped before git2 on the hub clock, reading
  2's disclaimer is the only protection — the git-clock first position (G)
  would still stand.
- The second 21-commit sub-block (`8a57cfb35e2f`..`3ac874c776f5`, git clocks
  2026-12-12T06:24:38Z-06:27:21Z) has no hub seconds in this allocation; its
  rows are excluded from every rank above. Merging them would corrupt both
  censuses.
- Wave-name drift (brief wave37 vs subject `SL-X CHECK` with no wave label,
  2026-12-12) is unresolved as a naming convention: this study asserts only
  that the row-id pair is one landing, and flags the label mismatch for the
  lead to settle fleet-wide.

## FILES

studies/git2-wave37-firstflip-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave37-firstflip-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git2-wave37-firstflip-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_26121206231543dd9a`; tip sha on the row note (supervisor pushes).
One new file: `studies/git2-wave37-firstflip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
