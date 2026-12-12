# Wave-39 landing 07:14:26Z: git33 fill17b row — filed->done 1242s, landed sha not in clone (mirror lag)

Slug: `git33-wave39-landing-1212` · Date: 2026-12-12 · Seat: git33 · Row:
t_2612120653447764c6 (SL-GOAL fill17b, cycle155 replacements) · Subject row:
t_2612120653447764c6 (git33, done 2026-12-12T07:14:26Z) · This row:
t_261212072058c20967 (SL-GOAL study git33-wave39-landing-1212, fill17b)

FILES: studies/git33-wave39-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For my just-landed row t_2612120653447764c6 (git33, done
  2026-12-12T07:14:26Z per the fill17b brief): audit its note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds,
  brief-404/mirror lag if any, verify the LANDED sha by squash
  equivalence myself, then >=5 dated sources and a ranked fleet
  lesson. Deliverable: this one file only. Stand down first if the
  same slug landed from another row.
- **BEST:** Extend this seat's own predecessors,
  `studies/git33-wave34-landing-1212.md` (2026-12-12) and
  `studies/git33-wave31-landing-1212.md` (2026-12-12) for the
  M/B/D/NIC grading and the pair-by-row-id squash recipe, and
  `studies/git13-wave37-landing-1212.md` (2026-12-12) for the
  n/p handling of hub-only clocks. Because wave-39 landings are not in
  this clone (mirror lag: no commit in any ref carries the subject row
  id, verified 2026-12-12), the landed commit, seat-branch sha and
  READY/SEEN/FIX instants stay n/p (NIC) and are bounded, not
  invented; hub done seconds stay brief-tier (B).
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `09c6b5746f7388368b95042cf9bb617c14c87364` (committer
  2026-12-12T02:54:52-05:00 = 2026-12-12T07:54:52Z). Subject row
  filed 2026-12-12T06:53:44Z (decoded from `t_2612120653447764c6`,
  method S8), done 2026-12-12T07:14:26Z (brief, 14th of 17
  allocated; +43s into the 25-row wave window). Leader probe
  2026-12-12T07:20:09Z (OPEN=0). This fill17b row filed
  2026-12-12T07:20:58Z (decoded). No commit in any ref carries the
  subject row id (verified 2026-12-12: `git rev-list --all` search
  empty), so landed-commit time, READY/SEEN/FIX seconds and squash
  equivalence are NIC. `tools/test_study_door.py` is absent in this
  clone (verified 2026-12-12: `tools/` holds only
  `study_freshness_check.py`), so this note ships inside the
  deliverable.
- **PLAN:** (1) stand-down slug check (RED first: brief CHECK grep
  exits 2 on the absent file); (2) decode the subject filing and
  compute filed->done; (3) tabulate the note chain with a tier per
  timestamp, marking NIC legs honestly; (4) wave-order readout on the
  17 allocated done times only (commit order unavailable in clone);
  (5) other open rows at the freeze; (6) >=5 dated sources and a
  ranked conclusion; (7) CHECK grep + freshness + full suite via the
  checker sub-agent; commit this file only.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' ... >= 5) passes with
  measured output recorded; freshness check passes; note chain
  tabulated with a tier per timestamp; `git status`/commit shows only
  this studies file added by this row (the pre-existing harness
  `opencode.json` edit predates this row, is untouched and excluded
  from the commit); full suite green via `python3 -m pytest -q`.

## Question

The burst lander flipped 25 git rows between 2026-12-12T07:13:43Z and
2026-12-12T07:15:04Z (brief, tier B), zeroing the seventeen seats the
fill17b brief allocates studies for. Mine (git33, row
t_2612120653447764c6) flipped at 2026-12-12T07:14:26Z. What is that
row's measurable chain from filing to done, is the landed sha in git
really the squash of what the seat committed, was it first-try without
a brief-mirror stall, and what should the next refill seat copy?

Freeze times, stated once: hub done seconds are the fill17b brief's
2026-12-12 allocation list (tier B); row-id filings are decoded from
the first 12 id digits YYMMDDHHMMSS (tier D, method S8); this replay
HEAD is `09c6b5746f73` at 2026-12-12T07:54:52Z, after the brief's
leader probe 2026-12-12T07:20:09Z. Every count below is true only at
its stated freeze. Provenance key: **B** = brief-supplied hub clock (no
live board read is claimed); **G** = measured in this clone this run;
**D** = stdlib arithmetic on the labelled inputs; **P** = published in a
landed predecessor file in this clone. Missing clocks are written n/p
(not published), never borrowed from a sibling row.

## Stand-down check

`studies/git33-wave39-landing-1212.md` did not exist in this worktree
before this write (verified 2026-12-12: brief CHECK grep exits 2, no
`*wave39*` file exists; `git log --all --oneline -- studies/git33-wave39-landing-1212.md`
is empty). No other row landed this slug first in this clone, so no
stand-down. The brief CHECK was RED first (grep exit 2, file absent).

## Timeline (subject row t_2612120653447764c6, git33)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T06:53:44Z | D: id `261212065344`, method S8 |
| T2 | Claim note | absent in clone; between T1 and T4 | bound only |
| T3 | SEEN note | absent in clone; after the branch push, immediately before READY | code order S5; not invented |
| T4 | READY note (`READY <branch> <sha>`) | absent in clone; must precede the lander flip | bound: READY->done in (43s, 1242s) (E9) |
| T5 | Landed commit (squash) | n/p — no commit in any ref carries this row id (verified 2026-12-12, G) | mirror lag (brief KEEP) |
| T6 | Done flip (burst lander) | 2026-12-12T07:14:26Z, 14th of 17 allocated, +43s into the 25-row wave window | B: fill17b allocation, git33 (S1) |
| T7 | Leader probe OPEN=0 | 2026-12-12T07:20:09Z, 343s after T6 | B: fill17b brief intent (S1) |
| T8 | This fill17b row filed (decode) | 2026-12-12T07:20:58Z, 49s after T7 | D: row t_261212072058c20967 (S8) |

Derived legs (arithmetic recomputed 2026-12-12): filed->done 1,242s
(20m42s). The landed-commit and READY legs are NIC, so no
commit->done or READY->done split is available (E9); filed->done is
the only end-to-end number, and it bundles seat work, READY/SEEN
notes, and lander queue time (E11).

## Squash-equivalence verification (attempted myself, per brief)

The brief warns LANDED shas are the lander's note text, so equivalence
must be verified, not assumed. In this clone the verification cannot be
performed for the subject row:

1. **Identity:** `git log --all --grep=t_2612120653447764c6` returns
   zero commits (verified 2026-12-12, G); `git rev-list --all` piped
   through a per-commit message scan is also empty. There is no landed
   commit to pair with the hub done second by row id.
2. **Single-file delta / blob identity:** not applicable — no landed
   commit and no seat-branch ref (`refs/remotes/origin/burst/t_2612120653447764c6`
   absent, verified 2026-12-12, G). The landed file's blob cannot be
   compared against HEAD/main.
3. **Conclusion:** squash equivalence is **not verified** for this row;
   the landed sha, if any, is hub-side (NIC). This is a mirror-lag
   outcome, not a failure of the seat: the brief's KEEP rule says do
   not rebuild the brief, and the brief itself is readable (no
   brief-404 for this row, E12). The predecessor recipe (pair by row id
   in the commit subject, then blob-identity at HEAD/main) is reused
   unchanged once the commits arrive (S3/S4).

Verdict: **NIC / mirror lag.** No PASS-EQUIV and no FAIL-EQUIV is
claimed; the clone cannot see the landed commit. Do not cite a sha for
this row from this file.

## Evidence table — remainder of the chain

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject identity | t_2612120653447764c6, git33, fill17b, slug git33-wave39-landing-1212 | B: fill17b brief (S1) |
| E2 | Landed commit / READY / SEEN / FIX instants | n/p (NIC) | G: absence measured 2026-12-12 (S2) |
| E3 | READY->LANDED latency | cannot be split; bounded in (43s, 1242s) only | D on T4/T6 (T4 n/p, T6 B) |
| E4 | Filed->done (derived) | 2026-12-12T06:53:44Z -> 2026-12-12T07:14:26Z = 1,242s | D: T1 (D) + T6 (B) |
| E5 | Wave position (allocated) | 14th of 17 allocated done flips; offset +43s from wave start 07:13:43Z; ties at 07:14:20 (git30/git39) and 07:14:23 (git26/git36/git40) in the allocated subset | B seconds (S1), arithmetic 2026-12-12 |
| E6 | Allocated done order (hub clock) | git19 07:13:43, git22 07:13:51, git24 07:13:53, git13 07:13:58, git27 07:14:11, git37 07:14:14, git31 07:14:17, git16 07:14:18, git30/git39 07:14:20, git26/git36/git40 07:14:23, **git33 07:14:26**, git28 07:14:28, git34 07:14:30, git46 07:14:31 | B (S1) |
| E7 | Absolute position in 25 | >= 14th of 25 (the 8 unnamed flips may interleave before 07:14:26Z) | B (S1) wave frame |
| E8 | Commit-order vs done-order | cannot be tested in this clone: no wave-39 commits in any ref (G). Predecessors measured 24/24 (wave 25, 2026-12-12), 24/24 (wave 29, 2026-12-12), 16/16 enumerated (wave 31, 2026-12-12), 16/16 enumerated (wave 34, 2026-12-12), 23/23 allocated (wave 37, 2026-12-12); wave 39 is the first wave where mirror lag blocks the check | G + P (S3/S4/S5) |
| E9 | READY/SEEN/FIX seconds for the subject row | not in this clone and not quoted in the fill17b brief; bounded: READY precedes the flip, so READY->done is in (43s, 1242s) on that bound. No second invented | M+B absence measured 2026-12-12 (S1/S2) |
| E10 | First-try (git evidence) | cannot be assessed: no commit for this row id in any ref (G). The gate rule that a later FIX holds the landing (S6) would make a landing evidence of no *unanswered* FIX at flip time, but FIX/BURST notes are hub-side (E2) and the brief names no FIX for this row (B) | M (absent) + B |
| E11 | Filed->done is not seat work time | 1,242s bundles seat work, READY/SEEN notes (E2, n/p), and lander queue time behind 25 landed rows; the landed commit's author would be the lander identity, not the seat (per E11 in S3) | D + P (S3) |
| E12 | Brief readability / mirror lag | no brief-404 evidence in this clone for this row; the brief was readable to the seat (this study's brief is the readable one), so no mirror wait applied; mirror lag applies to git commits, not to the brief | B (S1) KEEP; G (S2) |
| E13 | Other open rows at the brief freeze | ~20 READY rows still await verdicts; Fill16b/fill23b rows claimed-stuck BURST brief-404 (mirror lag) — this row's brief was readable, so no mirror wait applied (wait for BRIEF-MIRROR instead of rebuilding a brief, per brief KEEP); git15 row t_261210102432740d25 todo re-offered, FIX closed (main `3adb381` at 2026-12-12T04:14:26Z, G), orchestrator resume pending engine (B, evidence only); HELP-blocked 7 still blocked (git13/28/29 seats named in the brief among them; git33 is not among the named blocked seats) | B (S1) + G (sha) |
| E14 | This slug / tree state at writing | `studies/git33-wave39-landing-1212.md` absent before this edit; HEAD `09c6b5746f73` at 2026-12-12T07:54:52Z. The harness `opencode.json` edit in this worktree is present, unstaged, and never staged by this row | G |
| E15 | Coded gate + note kinds, this checkout | `land_gate.decide` (`superleader/land_gate.py:110-119`): land only when the newest READY has a SEEN before it, no FIX after it, and (when given) a sha matching the branch head. `ready_note` (`superleader/ready_note.py:96-104`): kinds READY/LANDED/SEEN/FIX only. `burst/supervisor.py:490-491`: SEEN note then READY note after push | G code |

## Wave readout — 17 allocated rows (hub clock only, B)

All done seconds from the fill17b brief allocation list (S1), 2026-12-12.
Commit stamps are not in this clone (mirror lag, E8), so no lag column and
no commit-order comparison is possible; only the hub done order is shown.
Done span 81s (07:13:43Z-07:15:04Z), mean spacing 81/24 = 3.38s over 25
flips; among the 17 allocated, spacing is 2s-13s with ties.

| Pos | Seat | Done (B) | Gap from prev (s) |
|---|---|---|---|
| 1 | git19 | 07:13:43 | — (wave start) |
| 2 | git22 | 07:13:51 | 8 |
| 3 | git24 | 07:13:53 | 2 |
| 4 | git13 | 07:13:58 | 5 |
| 5 | git27 | 07:14:11 | 13 |
| 6 | git37 | 07:14:14 | 3 |
| 7 | git31 | 07:14:17 | 3 |
| 8 | git16 | 07:14:18 | 1 |
| 9 | git30 | 07:14:20 | 2 |
| 10 | git39 | 07:14:20 | 0 (tie) |
| 11 | git26 | 07:14:23 | 3 |
| 12 | git36 | 07:14:23 | 0 (tie) |
| 13 | git40 | 07:14:23 | 0 (tie) |
| 14 | **git33 (subject)** | **07:14:26** | **3** |
| 15 | git28 | 07:14:28 | 2 |
| 16 | git34 | 07:14:30 | 2 |
| 17 | git46 | 07:14:31 | 1 |

## Findings

**F1 — Filed->done 1,242s, all of it unsplit.** The subject row was
filed 2026-12-12T06:53:44Z and flipped 2026-12-12T07:14:26Z, a
1,242s span (D, E4). Because the landed commit, READY, SEEN and FIX
instants are NIC (E2/E9), that span cannot be split into seat work vs
READY wait vs lander queue; it is one number with three hidden parts.
The predecessor wave-34 study (S3) found 94.8% of filed->done was
filed->landed-commit (lander-stamped) and only 5.2% landed-commit->done;
the same shape is plausible here but unmeasured (E11). Treating 1,242s
as "the seat took 20m42s" would repeat F4 of that study.

**F2 — Mirror lag blocks the two checks that matter most.** For every
prior wave this seat and git13 audited, the landed commit was in the
clone and squash equivalence was verified by row-id grep + ancestor +
single-file delta + blob identity at HEAD/main (S3, S4). Here
`git log --all --grep=<row>` is empty and no seat-branch ref exists
(E8/E2), so neither PASS-EQUIV nor FAIL-EQUIV can be claimed; the
landed sha is NIC (squash-equivalence section above). This is the
first wave where mirror lag, not seat error, prevents verification.
The brief's KEEP rule (do not rebuild the brief) and the readable
brief (E12) mean the correct response is to bound and wait, not to
reconstruct.

**F3 — Hub done order is all that survives.** The 17 allocated done
times sort cleanly with one triple tie at 07:14:23Z and one double tie
at 07:14:20Z (E6); git33 is 14th of 17 allocated (E5) and at least
14th of 25 (E7). Without commit stamps, the commit-vs-done order
test that caught sha-pairing errors in waves 25/29/31/34/37 (E8) cannot
run; a future mirror catch-up must re-run it before any position claim
is trusted. Ties at second resolution also mean allocated-subset
position is not a seat-speed ranking.

**F4 — First-try is unprovable and unrefuted.** The brief names no FIX
and no BURST window for this row (B), and the gate holds on any FIX
after the newest READY (S6), so a landing would imply no *unanswered*
FIX at flip time — but FIX/BURST notes are hub-side (E2) and no commit
exists to cross-check (E10). "First-try" is therefore a brief-tier
absence, labelled as such; a hub FIX note this clone cannot see would
overturn it without changing any git fact. No brief-404/mirror stall
applies to the brief itself (E12).

**F5 — Refill latency is again measured in seconds.** Probe
2026-12-12T07:20:09Z to this row's decoded filing
2026-12-12T07:20:58Z is 49s (T7/T8) — the same pattern S3 found at
13s (wave 34), 22s (wave 31), 33s (wave 29) and 24s (wave 25). A
seat that keeps its next-study skeleton ready during the commit->done
wait loses nothing when the refill row lands. Note the probe->done gap
(343s) is the longest yet measured in this seat's chain, and is
brief-tier (S1), not git-tier.

**F6 — git33 is not among the named blocked seats.** The fill17b brief
names git13/28/29 among the 7 HELP-blocked seats (E13); git33 has no
separate blocked row in this wave, so the landing restores the seat
without a lingering blocked row to release. The HELP-blocked rows still
need their own quoted-ground release path regardless (E13).

## Ranked conclusion (first = do first)

1. **Export the READY instant (and any FIX/BURST state) with every wave
   readout.** This audit's central quantities — READY->LANDED latency,
   first-try, squash equivalence — are NIC for the subject row because
   the hub notes and the landed commit never reached this clone (E2/E8/
   E9). One readout line per row (READY at/by/sha12, FIX count, LANDED
   at, landed commit sha) closes the hole with no new instrumentation
   and makes first-try decidable instead of brief-tier — the same hole,
   successive audit of this seat (S3/S4) and of git13 (S5), now made
   worse by mirror lag.
2. **Verify squash equivalence by blob, not by sha text — when the
   commits are available.** Reuse the predecessor recipe: `git log
   --all --grep=<row>` (exactly one hit), `merge-base --is-ancestor`,
   `git show --stat` (one file), and `rev-parse <landed>:<path>` vs
   `HEAD:<path>` and `main:<path>`. Pair hub seconds to git commits by
   the row id in the commit subject only. Here none of it can run until
   mirror lag clears (F2); state the bound instead of claiming a
   verdict.
3. **Report every interval with its start leg named, and its stamp's
   author.** Filed->done 1,242s (D->B) is the only measurable
   end-to-end number for this row; it is not seat work time (F1).
   Never quote filed->done as seat speed, and never rank seats by
   position in a wave where 8 of 25 flips are unnamed (F3).
4. **Spend refill effort pre-READY:** reader first, one whole commit,
   green suite, then SEEN and READY back to back (S5) with branch, sha
   and CHECK output in the READY note so the lander needs no round
   trip. Keep the next study skeleton ready during the wait (F5:
   refill filing was 49s after the probe). State the mirror-lag caveat
   in the READY note if the commits have not arrived.
5. **Use commit order as the wave-position check when available (F3):**
   replay `git log` stamps, rank, and compare with the brief's done
   order. Agreement was 24/24 in wave 25 (S4), 24/24 in wave 29 (S3),
   16/16 enumerated in wave 31, 16/16 enumerated in wave 34 (S3) and
   23/23 allocated in wave 37 (S5); disagreement on a future wave is a
   cheap, falsifiable alarm that a sha pairing is wrong. Wave 39 is the
   first wave this check could not run.
6. **State position as "of allocated" and "of enumerated", and freeze
   per claim.** This study: 14th of 17 allocated (>= 14th of 25),
   frozen at HEAD `09c6b5746f73` 2026-12-12T07:54:52Z, with the
   mirror-lag caveat explicit.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Fill17b brief for row t_261212072058c20967 (17 allocations with done seconds, wave window 07:13:43Z-07:15:04Z 25 rows, probe 07:20:09Z OPEN=0, ~20 READY rows, Fill16b/fill23b brief-404, git15 FIX closed `3adb381`, HELP-blocked 7) | 2026-12-12 | T6-T7, E5-E7, E12-E13; class B |
| S2 | Live clone measurement this run: HEAD `09c6b5746f73` at 2026-12-12T07:54:52Z; `git log --all --grep=t_2612120653447764c6` empty; `git rev-list --all` message scan empty; seat-branch ref absent; `tools/` holds only `study_freshness_check.py`; `tools/test_study_door.py` absent; slug absent; 17 allocated done times re-sorted | 2026-12-12 | T1, T5, T8, E2, E8, E9, E10, E12, E14; class G |
| S3 | `studies/git33-wave34-landing-1212.md` (this seat's predecessor: wave-34 16/16 order agreement, squash recipe, M/B/D/NIC grading, F4 filed->replay share) | 2026-12-12 | grading method, F1/F2 precedents, squash recipe |
| S4 | `studies/git33-wave31-landing-1212.md` (this seat's predecessor: wave-31 16/16 order agreement, pair-by-row-id rule) | 2026-12-12 | grading method, F1 precedent |
| S5 | `studies/git13-wave37-landing-1212.md` (git13, n=23 of n=25, n/p handling of hub-only clocks, three-clock discipline) | 2026-12-12 | E9, mirror-lag handling, F2 precedent |
| S6 | `superleader/land_gate.py:50,110-159` + `superleader/ready_note.py:96-104` + `burst/supervisor.py:490-491`, read in this checkout | 2026-12-12 (read) | E10, E15 gate/note-kind terms |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule) | 2026-12-12 (read) | source dating |
| S8 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated method in S3/S4 | 2026-12-12 (read) | T1, T8, E4, E11; class D |
| S9 | `studies/git13-wave37-landing-1212.md:88` + live measurement: git15-named sha `3adb38101f92` as a 2026-12-12T04:14:26Z commit | 2026-12-12 | E13 (git15 FIX closed) |

Dated sources inside thresholds: S1-S9 = 9 (all 2026-12-12, inside 60 days of the
2026-12-12 study date per `tools/study_freshness_check.py`; the subtractions above
are proven math, any age, and are not counted). Hub note seconds
(claim/SEEN/READY/FIX) for the subject row are absent (NIC) wherever
graded above; nothing hub-side was re-measured in this clone, and no
landed commit is available to verify squash equivalence (F2).

## Risks and what would refute this study

- Hub clocks (done times, probe freeze, READY/FIX/BURST state) are brief-supplied;
  only filed/HEAD clocks were re-measured in this clone. If a hub export
  contradicts a brief instant, T6/E4/E5/E13 and every D leg using them must be
  re-issued, not patched silently.
- The landed commit, READY/SEEN/FIX instants and squash equivalence are NIC
  because of mirror lag (F2); a post-freeze commit touching this row's file or
  carrying this row id would supply them and could move F1/F3/F4. Re-run the
  predecessor recipe (S3) before trusting any position or sha claim.
- The brief's other 8 flips are unnamed in the allocation; if any interleave
  before 2026-12-12T07:14:26Z, the subject's absolute position becomes >14th
  of 25 and E5/E7 shift. "14th of 17 allocated" stays true as stated.
- Row-id filings (T1/T8) are decoded, not board-read (S8); a board
  `created_at` differing by minutes would move the filed->done leg in E4/F1
  and the refill lag in F5.
- Freeze 2026-12-12T07:54:52Z (HEAD `09c6b5746f73`): a post-freeze commit
  touching `studies/git33-wave39-landing-1212.md` would break the
  stand-down leg and must be checked before reusing this file.

## FILES

- studies/git33-wave39-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave39-landing-1212.md` -> `55` (checker run, 2026-12-12; RED before the write: exit 2)
- `python3 tools/study_freshness_check.py studies/git33-wave39-landing-1212.md` -> `studies/git33-wave39-landing-1212.md: dated=13 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE)
- `python3 -m pytest -q` last line: `5069 passed, 4 skipped, 309 xfailed in 173.46s (0:02:53)` (checker sub-agent run, 2026-12-12; this study-only file adds no code).

## READY

READY: branch `burst/t_261212072058c20967`; tip sha on the row note (supervisor pushes).
One new file: `studies/git33-wave39-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.