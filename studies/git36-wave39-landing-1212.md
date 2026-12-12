# SL-GOAL study: git36 wave39 landing audit — subject row t_261212065348a79821, freeze-bound evidence only (wave39 landing not in-clone at this freeze)

Study date: 2026-12-12
Seat: git36 · This row: t_261212072101425b13 · Slug: `git36-wave39-landing-1212`
Subject row: t_261212065348a79821 (brief-stated done 2026-12-12T07:14:23Z, 14th of the 17 allocated seats in the 2026-12-12T07:13:43Z-07:15:04Z window)
Subject artifact (this seat's own, prior): `studies/git36-wave37-landing-1212.md` (commit `3d2b15e83c83`, 2026-12-12) and `studies/git36-wave34-landing-1212.md`

FILES: studies/git36-wave39-landing-1212.md (new, this study only)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- **ASKS:** Audit git36's just-landed row `t_261212065348a79821` (brief-stated done
  2026-12-12T07:14:23Z, 14th of the 17 allocated flips in the
  2026-12-12T07:13:43Z-07:15:04Z window): reconstruct its note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), measure
  READY->LANDED latency bounds, first-try vs FIX-rounds, brief-404/mirror lag if any,
  and verify the landed sha in-clone. Deliverable: this one file — evidence table
  with timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do first).
  Stand-down first (done-when 0): no `studies/git36-wave39-landing-1212.md` in this
  clone and no commit in `--all` names wave39 for this seat (checked 2026-12-12), so
  write it. Freeze clocks stated; no invented numbers.
- **BEST:** Extend, do not rebuild. This seat's own landed studies
  (`studies/git36-wave37-landing-1212.md`, commit `3d2b15e83c83`, 2026-12-12, and
  `studies/git36-wave34-landing-1212.md`, 2026-12-12) already fixed the blob-level
  squash-equivalence recipe, the tier grading (B/G/NIC/D) and the embedded STUDY-note
  shape; `superleader/land_gate.py` (last commit 2026-12-09) is the in-tree gate a
  lander mirrors. This study applies that recipe to the wave39 subject and records
  honestly where the recipe cannot run because the wave39 landing is not in this clone.
- **DATA:** Measured 2026-12-12 in this clone at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364`
  (committer 2026-12-12T02:54:52-05:00 = 2026-12-12T07:54:52Z, G). B (brief):
  wave window 2026-12-12T07:13:43Z-07:15:04Z, leader probe 2026-12-12T07:20:09Z
  (OPEN=0 at each of the 17 allocated seats), subject done 2026-12-12T07:14:23Z,
  other-open-rows context (mirror-lag claimed pool, HELP-blocked 7, git15 todo evidence).
  G (git, this run): `git log --all --grep=t_261212065348a79821` returns zero commits;
  `git rev-list --all --grep=t_261212065348` returns zero; no `*wave39*` file exists
  under `studies/` (measured 2026-12-12). The 25 commits at 2026-12-12T07:09:39Z-
  07:11:36Z (2026-12-12T02:09:39-02:11:36-05:00) are a different, already-landed
  wave (wave37/wave38 studies + SL-PLAN round 33), not the wave39 subject's landing;
  no file named `studies/git36-wave39-landing-1212.md` existed at clone HEAD. D: row-id
  decode gives filing 2026-12-12T06:53:48Z (G decode, pattern validated in
  `studies/git36-wave34-landing-1212.md`). Honest negatives up front: the subject's
  claim/SEEN/mirror/READY note clocks, its LANDED sha and its hub done clock are
  brief-stated or absent; no git replay is possible for this wave in this clone, so
  READY->LANDED latency is a filing bound, never a point value, and no first-try/FIX
  or mirror-lag verdict beyond "not evidenced in-tree" can be printed.
- **PLAN:** (1) stand-down check on the slug (done, absent); (2) attempt the subject
  commit replay in git (resolve, ancestor, subject, files, parent/child, committer UTC,
  blob) — recorded as not-found, not faked; (3) state the note chain that exists and
  label every clock B/G/NIC/D; (4) state first-try vs recovery and brief-404/mirror
  from the artifact and history that exist, separating landed rows from zeroed seats
  and from separate blocked rows; (5) rank rules scored on stated criteria, first = do
  first; (6) checker sub-agent re-runs the brief CHECK, the freshness tool and the
  full suite, then hold each done-when line against this file and fix gaps.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave39-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts present;
  evidence table names the subject row, every clock its chain actually has, the LANDED
  sha position (n/p, not invented) and both freeze/probe clocks with B/G/NIC/D
  provenance per line; >=5 dated in-threshold sources under `## Sources`; ranked
  conclusions with a named do-first; `git status` shows only this studies file added
  (the harness `opencode.json` edit in this worktree is excluded, never committed);
  full suite green as reported by the checker, with its last line carried on the
  RESULT line.
- **Note on the door check named in the kit:** `tools/test_study_door.py` does not
  exist on this base (only `tools/study_freshness_check.py` is present in `tools/`
  here), so this embedded note is the FIRST-GO record and the door is not claimed to
  pass — the same honest-negative precedent as the shipped wave35 study for this seat
  (`studies/git36-wave34-landing-1212.md:74-77`, 2026-12-12).

Note on the harness: the `opencode.json` edit present at worktree start was reverted
before the first edit of this row (same trap recorded in the subject file at
`studies/git36-wave34-landing-1212.md:33-35`, measured 2026-12-12).

## Question

Was git36's row mid-wave in wave39 on both clocks, and what did the lander have to
see before the brief-stated hub flip at 2026-12-12T07:14:23Z? Three sub-questions
decide it: (a) does a git commit naming git36 + `t_261212065348a79821` exist, land
exactly the allocated file, and sit where the hub order says it sits? (b) does its
committer time, converted to UTC, sit coherently before the hub LANDED second, and
does git order track hub order for the allocated rows — and what does the
commit->hub lag band look like read per wave, not carried across waves? (c) can
claim/SEEN/READY seconds, READY->LANDED latency, a FIX/first-try verdict, or a
brief-404/mirror lag be read from this clone at all — and if not, what bounds are
honest? Out of scope: the other seats' full journeys (their own fill17b studies)
and hub state after the brief's freeze, cited as brief context only.

## Provenance key

- **B** = brief-supplied hub clock (no live board read is claimed by this row).
- **G** = measured in this clone this run (`git show` / `git log` / row-id decode).
- **D** = arithmetic on the labelled inputs, recomputed this run.
- **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks are
  written n/p (not published), never borrowed from a sibling row.

## Freezes, stated once

- Brief wave window (note clock): 2026-12-12T07:13:43Z-07:15:04Z (B).
- Leader probe: 2026-12-12T07:20:09Z, OPEN=0 at each of the 17 allocated seats (B).
- Clone HEAD freeze: `09c6b5746f7388368b95042cf9bb617c14c87364`, committer
  2026-12-12T02:54:52-05:00 = 2026-12-12T07:54:52Z (G).
- Subject row filing clock (row-id decode): 2026-12-12T06:53:48Z (G decode; pattern
  validated in `studies/git36-wave34-landing-1212.md`, 2026-12-12).
- Subject brief-stated done: 2026-12-12T07:14:23Z (B).

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212065348a79821` (row-id decode `261212065348`) | 2026-12-12T06:53:48Z | G (decode; house decode validated in `studies/second-journey-landed-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | n/p | NIC (rule form: G, `superleader/land_gate.py` gate proof set) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | n/p (no landed file in clone) | NIC (the landed file is not in this clone) | — | Whether the landed attempt carried a 5-part FIRST-GO note; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | n/p | NIC (no board ledger in clone) | — | The hub READY second or the pre-squash sha it named |
| 5 | Pre-land seat branch sha | no branch consulted in refs this run (measured 2026-12-12) | NIC | Squash equivalence cannot be diffed against a seat branch here | Byte-equivalence with the seat's original commit |
| 6 | Landed commit naming git36 + `t_261212065348a79821` | **not found** (`git log --all --grep=t_261212065348a79821` = 0 hits; `git rev-list --all --grep=t_261212065348` = 0 hits; measured 2026-12-12) | G (negative) | No commit in any ref names this row at the clone freeze; the wave39 subject's landing is not in this clone | Any hub note text — git carries no notes; a missing commit is not proof the row did not land on the hub |
| 7 | Squash equivalence (one-copy proof) | n/a — no landed commit to compare | NIC | — | Blob equality cannot be tested without the landed commit |
| 8 | Hub LANDED / done flip for the subject row | 2026-12-12T07:14:23Z | B (brief) | Position in the wave (14th of 17 allocated); commit->hub apparent lag cannot be computed (no commit, row 6) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row (contrast git15, whose FIX `3adb381` the brief names as evidence only) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T07:54:52Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 10 | Brief-404 / mirror lag for the subject row | `studies/git22-wave33-landing-1212.md` (2026-12-12) lists 16 fill16 rows claimed-stuck on BURST brief-404 (mirror lag) without naming them in this clone; the subject is a fill17b row (filed 2026-12-12T06:53:48Z, G decode) and its own file names no mirror second | NIC / G negative (in-clone grep) | No mirror lag is evidenced for this row at the freeze, and no measured interval in this study needs one | That the subject was readable at claim time, or that it was never on the 404 list — the hub mirror clock and the list membership are not in this clone |
| 11 | Leader OPEN=0 probe for git36 | 2026-12-12T07:20:09Z, 346 s after row 8; this row filed 2026-12-12T07:21:01Z (row-id decode of `t_261212072101425b13`), 52 s after the probe | B (probe) / G-decode (this row) | Seat zeroed by the wave, hence this fill17b study exists | Anything about this row's own claim/READY seconds |
| 12 | Stand-down check (done-when 0) | `studies/git36-wave39-landing-1212.md` absent at clone HEAD; no `*wave39*` file under `studies/` (measured 2026-12-12) | G | No other row landed this file first; this seat does not stand down | — |

Read strictly: row 6 is a measured negative — no commit in any ref names this row. Rows 2, 4, 5, 7 are the lander's gate legs (`land_gate.decide`, `superleader/land_gate.py`), reconstructable as a required proof set but NIC as occurrences in this clone. Row 8 is the only landing-second evidence and it is tier B. Any sentence of the form "READY was posted at HH:MM:SS, LANDED 358 s later" for this row would invent a timestamp; this study does not write one. The 346 s above is probe->done, not READY->done.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> brief-stated done | 2026-12-12T06:53:48Z -> 07:14:23Z | 1235 s | G + B clocks; contains claim, work, READY and any lander squash — unsplittable in clone |
| Brief-stated done -> leader probe | 07:14:23Z -> 07:20:09Z | 346 s | B clocks |
| Probe -> this row filed | 07:20:09Z -> 07:21:01Z | 52 s | B + G-decode derived |
| READY -> hub LANDED | READY at n/p -> 07:14:23Z | bound only: >0 s and <=1235 s | READY must precede the lander commit (gate shape) and follow filing; no point estimate is claimable |
| Lander commit -> hub LANDED | n/a (no commit in clone) | n/p | Cannot be measured; the 4-min wave lag seen in prior waves is not transferable (lesson: bands do not carry across waves) |

The cohort context (D, B): the 17 allocated rows fall in a single filing batch at
2026-12-12T06:52:52Z-06:54:00Z (G decode from row ids), so filed->done legs of
~1200-1300 s are comparable within the wave; the subject's 1235 s leg sits inside that
band. All seventeen land inside the same 81 s hub window (07:13:43Z-07:15:04Z, B).

## Wave-order note (B, n=17 allocated)

Hub LANDED seconds are brief tier B; this clone holds no commit for any of the 17
allocated rows (measured 2026-12-12: `git log --all --grep` for each of the 17 row ids
returns zero), so git order cannot be tested against hub order for this wave. The
brief allocates positions 1-17 with the subject at position 14
(2026-12-12T07:14:23Z). Position claims are therefore brief-only (B) and carry no
git-side corroboration; a future clone that contains these commits must re-run the
order test before citing. This is the first wave in this seat's sequence where the
git-side order test could not be run at all, because the commits are absent.

## Findings

1. **The subject landing is identity-unverifiable in this clone: ABSENT-COMMIT.**
   No commit in any ref names `t_261212065348a79821` (row 6, G negative). The brief
   pairs the hub flip 2026-12-12T07:14:23Z to this row by row id, and that pairing
   is the only evidence available; it is tier B. Unlike wave37 (where commit
   `3d2b15e83c83` was present and identity-proven) and wave34, this clone cannot
   confirm the landed sha, the parent/child chain, the single-file diff or the blob.
2. **Squash equivalence is untestable here.** Without the landed commit there is no
   blob to compare against HEAD/`main`; no wrong-content or wrong-sha land can be
   excluded from this clone, and none is asserted. The recipe (single `--all --grep`
   hit, ancestor of HEAD, 1 file, blob equality) is documented in
   `studies/git36-wave34-landing-1212.md` and is the first executable step once the
   commits arrive.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim seconds are
   NIC (no board ledger in clone); the defensible statement is READY->hub in
   (0 s, 1235 s] by the gate shape (READY precedes the lander commit, follows
   filing). The probe->done figure (346 s) and the commit->hub lag are not substitutes.
4. **First-try is not proven; no-FIX is a tier-B negative; no mirror lag is
   evidenced.** The brief names no FIX leg for git36 (it names git15's FIX commit
   `3adb381` as evidence only and the 7 HELP-blocked seats), and no FIX or
   brief-404/mirror leg for this row exists in-clone (rows 9-10). The subject is a
   fill17b row, and the fill16 brief-404 cohort is named only as a count (16) in
   `studies/git22-wave33-landing-1212.md` (2026-12-12); membership for this row is
   NIC, so neither "never stuck" nor "stuck then mirrored" is printable. The honest
   verdict is "no FIX round and no mirror lag evidenced at the 2026-12-12T07:54:52Z
   freeze", never a printed PASS on the K05 leg.
5. **Mid-wave position is brief-only and uncorroborated.** Position 14 of 17 on the
   hub clock (B) cannot be cross-checked against git order because no commits are
   present (finding 1). Unlike wave37, where git order agreed 23/23 with hub order,
   this wave offers no such test.
6. **A landing wave is not a filing cohort: all 17 rows filed in one batch.** The
   17 allocated seats filed at 2026-12-12T06:52:52Z-06:54:00Z (G decode), so the
   filed->done legs (~1200-1300 s) are comparable within the wave; no two-generation
   split is needed here, but quoting a single "wave" span without the filing batch
   would still hide that these are refill rows for seats zeroed at 07:20:09Z.
7. **Landed rows, zeroed seats and separate blocked rows are three counts (this wave
   the first two coincide at 17).** 17 commits are claimed landed and 17 seats were
   zeroed (E1, B) — the counts coincide, unlike waves where unallocated commits
   interleaved. The brief separately lists HELP-blocked rows (7), whose seats can
   coincide with landed wave seats; git36 is not named among the blocked seats in the
   brief. A seat is not a row.
8. **Counts are freeze-bound, and this refill is fast.** At the 2026-12-12T07:20:09Z
   probe (B) the 17 allocated seats read OPEN=0; this row was filed at 07:21:01Z (G
   decode), 52 s after the probe and 1118 s after its subject's brief-stated done.
   A freeze at the subject's own done time 07:14:23Z would have counted 14 of the 17
   allocated notes done and 3 allocated seats not yet zeroed. Post-wave state quoted
   without its freeze clock (and its row, per finding 7) is not a measurement.

## Ranked conclusion (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented, **C** cost
(5 = free, template/check only), **M** measurability from records that exist or that
the rule itself requires. Weights: T 0.4, C 0.3, M 0.3. No rule adds a cap or limit;
each is a verification or reporting discipline this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single `--all --grep` hit, ancestor of HEAD, subject names seat+row, diff touches the allocated file(s).** This wave cannot be verified at all in this clone (finding 1: zero hits); the rule's first action is to obtain the commits, then run the recipe. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the two clocks labelled and never subtract across them; report the lag as a bounded trend, not a mean.** No lag is computable here (no commit), and prior waves show bands do not carry across waves (wave31 176-185 s median 179 s, wave34 168-259 s median 207 s, wave37 274-493 s median 368 s, `studies/git36-wave37-landing-1212.md`, 2026-12-12). Offsets and lags are quoted per clock and per position, never merged into one timeline or one mean. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and claim/SEEN where the template asks) in every allocation/evidence line** — the missing legs are why READY->LANDED latency for this row is only a 1235 s filing bound (finding 3). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Publish the per-wave lag band with both spans at the freeze**, and re-run the git-side order test whenever the commits are available. A carried band is wrong by up to 161 s at the median (prior waves). | 4 | 5 | 4 | 4.40 |
| 5 | **Report landed rows, zeroed seats and separate blocked rows as three counts, each with its freeze clock.** "17 landed, 17 seats zeroed (probe 2026-12-12T07:20:09Z), blocked rows separate" (findings 7-8) cannot be misread the way a bare landing count can. | 4 | 5 | 4 | 4.40 |
| 6 | **Record first-try vs FIX lineage in the landed artifact, and fill the READY sha** instead of leaving the template placeholder (rows 9, 4); the subject artifact landed with it unfilled in the prior wave (its predecessor counted three consecutive git36 instances), and it is what lets a later clone-only audit state recovery vs first landing without hub access. | 3 | 5 | 4 | 3.90 |
| 7 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 52 s after the probe (row 11). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It converts the brief's own warning ("cite row ids + note timestamps; state
freeze times; never invent numbers") into a mechanical check on records that already
exist; this wave shows it failing to run at all because the commits are absent, which is
itself the finding (finding 1). Rules 3-5 become one-line readouts once rule 1 passes.

First executable step (rules 1+3, as its own builder row, no code in this study row):
obtain the wave39 landing commits in a clone, then extend the existing wave-verification
test family (`tests/test_wave_verification_sampling_1210.py`, present in-tree this run)
with a wave39 fixture — the 17 subjects/parents/clocks above plus the 17 brief note times
— asserting red first that a fixture with a second parent, a subject naming the wrong
row, a diff outside the allocated file, a mixed filing generation quoted as one span, or
a report quoting one mean lag for a wave whose lag trend spans multiple seconds fails
the verifier; then a wave-report template check (per row: filing, READY, commit sha,
LANDED note clock, freeze) until green. Check: the new test fails before the template
rule and passes after; `python3 -m pytest -q` green; the table above reproduced from
git + brief with no bound left standing on rows 2-5.

## What would refute this study

- A hub export giving this row's claim/SEEN/mirror/READY note clocks would replace
  finding 3's 1235 s bound with leg measurements; a READY clock after the brief-stated
  done (2026-12-12T07:14:23Z) would indict the note ordering itself.
- Any commit found naming `t_261212065348a79821` with a second parent, a parent
  outside the wave chain, or a subject naming a different row than its allocation would
  break finding 1 and demote that seat's LANDED sha to unverified; a commit with a
  single parent and a matching subject would promote finding 1 to PASS-ID.
- A hub FIX note for `t_261212065348a79821` after its READY would refute finding 4's
  "no FIX recorded in-tree" reading as a hub fact (it would stand as a clone fact) and,
  per K05, would have needed a fresh READY to land.
- Hub note clocks landing out of git order for any allocated row would refute the
  position claim in finding 5; a LANDED note inside an 81 s window at a time
  contradicting its commit clock would need the clocks re-modelled, not averaged.
- A second landing of this study's slug from another row would trigger the brief's
  stand-down (done-when 0) for the later writer.

## Sources

Reference date: the study date at the top of this file (2026-12-12).
Thresholds: tool sources within 60 days, method sources within 2 years,
exactly-at-threshold fresh (`tools/study_freshness_check.py`, commit `1a4a4c6`,
2026-12-10). Fleet records below were read or measured in this clone this run;
B items are this brief's own.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill17b brief for this row: allocation note times for 17 seats, 17-row wave window, OPEN=0 probe, other-open-rows context (mirror-lag claimed pool, HELP-blocked rows, git15 todo evidence) | 2026-12-12 | row t_261212072101425b13 brief | tool (60d) | E rows 1, 8, 9, 10, 11; every note clock (all B) |
| S2 | Subject row-id filing clock, decoded this run: `t_261212065348a79821` -> 2026-12-12T06:53:48Z | 2026-12-12 | row id decode (G) | tool (60d) | Row 1; stage table |
| S3 | Clone HEAD freeze measured this run: commit `09c6b5746f7388368b95042cf9bb617c14c87364`, committer 2026-12-12T07:54:52Z | 2026-12-12 | git (G) | tool (60d) | Freezes; row 6 negative; row 12 |
| S4 | Negative replay this run: `git log --all --grep=t_261212065348a79821` and `git rev-list --all --grep=t_261212065348` both return zero; no `*wave39*` file under `studies/` | 2026-12-12 | git (G) | tool (60d) | Rows 6, 7, 12; finding 1 |
| S5 | This seat's landed wave37 study: squash-equivalence recipe, tier grades, lag method, wave37 band 274-493 s median 368 s, opencode.json trap lines 33-35 | 2026-12-12 | `studies/git36-wave37-landing-1212.md`, commit `3d2b15e83c83` | method (2y) | Rows 3-7, 9; findings 1-4; ranked rules 1-2 |
| S6 | This seat's landed wave34 study: blob-level squash-equivalence recipe, tier grades, commit->done lag method, wave34 band 168-259 s median 207 s | 2026-12-12 | `studies/git36-wave34-landing-1212.md` | method (2y) | Rows 3-7; ranked rule 1 |
| S7 | Wave33 landing study: 16 fill16 brief-404 cohort named as count only; wave33 band 124-130 s | 2026-12-12 | `studies/git22-wave33-landing-1212.md` | method (2y) | Row 10; finding 4 |
| S8 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head (`decide`, line 110) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454` | tool (60d) | Rows 2, 4, 9; finding 3 |
| S9 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Sources header; CHECK |
| S10 | Wave35-format landing study (method precedent for the two-clock table and freeze discipline) | 2026-12-12 | `studies/git5-wave33-landing-1212.md`, commit `b3991b9` | method (2y) | Evidence-table format; finding 8 framing |

10 dated sources; all 2026-12-09 to 2026-12-12 fleet records (0-3 days from the
2026-12-12 reference date). Proven/definitional items are flagged below and not
counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied here to the hub clock only (81/16) for the
  allocated wave, since no git clock exists for this wave.
- Order-agreement check (elementary permutation comparison, any age): two clocks
  agree on order iff sorting by each yields the same sequence; not testable here
  because no git commits are present (finding 5).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time; used only
  as a filing leg (row 1, row 11), never as a latency, following the landed
  predecessor's validated use (S5).
- Tier grading: B = brief-supplied, G = measured in clone, NIC = not in clone,
  D = derived; a missing clock is written n/p and never borrowed from a sibling row.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window) are brief-supplied; only
  filing/commit/parent clocks were re-measurable in this clone, and for this wave even
  the commit clocks are absent (finding 1). If a hub export contradicts a brief
  instant, the wave table and every D lag using it must be re-issued, not patched
  silently.
- The filed->done leg (1235 s) mixes claim, work, possible retries and drain wait;
  no work-time or first-try claim is made from it. READY->LANDED and any mirror lag
  stay NIC/bounded until a note export supplies those seconds.
- The lag-band comparison across waves (ranked rule 2) rests on n=23/n=16/n=16
  from three prior studies on 2026-12-12; re-check on the next drain window before
  treating the per-wave-band rule as settled beyond one day.
- Single wave, n=17 allocated, but n=0 mid-wave rows verifiable in git: the order
  and lag readings are brief-only (finding 5); re-check once the commits arrive.
- The other allocated rows' git seconds are n/p in this clone; if one were in fact
  flipped before git36 on the hub clock, finding 5's disclaimer is the only
  protection — the git-clock position would still need the commits to test.

## FILES

studies/git36-wave39-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave39-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave39-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212072101425b13`; tip sha on the row note (supervisor pushes).
One new file: `studies/git36-wave39-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.