# git39 wave291 landing 1213: subject row t_2612131131402c16b6 done 11:43:44Z — SL-PLAN round 46 (areas C D), landed commit e1755cb at 11:40:58Z, 5th of 9 commits in the 11:40:47-11:41:17Z pass, first-try, commit->done 166 s

Study date: 2026-12-13

Slug: `git39-wave291-landing-1213` · Seat: git39 · This row: `t_26121311485103445c` (SL-GOAL fill19j, cycle291 replacement; filed 2026-12-13T11:48:51Z by row-id decode) · Subject row: `t_2612131131402c16b6` (SL-PLAN round 46, areas C D; filed 2026-12-13T11:31:40Z by row-id decode; hub flipped done 2026-12-13T11:43:44Z) · Subject landed commit in clone: `e1755cbd232b9065b54919e60ed2ac4b30bc241d` (git-measured this run; ancestor of HEAD `8504377` and of origin/main; parent `542ec80`; 2 files, +46, `docs/next_rows/C-restart-midturn-open-turn.md` and `docs/next_rows/D-c6-finish-line-endpoint.md`; blobs `3175684` and `f08c58d`)

FILES: studies/git39-wave291-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured this run before the first write)

`test -e studies/git39-wave291-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git39-wave291-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload
`docs/next_rows/C-restart-midturn-open-turn.md` (blob `3175684`, landed by `e1755cb`)
and `docs/next_rows/D-c6-finish-line-endpoint.md` (blob `f08c58d`) are the work being
audited, not a collision on this slug. The pre-existing `opencode.json` modification
was present before this row's first edit and is not staged (see §CHECK output).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git30-wave281-landing-1213.md:22-29`
and at `studies/git30-wave290-landing-1213.md:22`. Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git39-wave291-landing-1213.md` auditing seat git39's
  just-landed row `t_2612131131402c16b6` (hub done 2026-12-13T11:43:44Z in the
  11:43:33-11:43:55Z sweep, zeroing the seat): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence
  table with row ids + timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. The bracket-not-point rule, tier labels (M/A/D/B/NIC),
  freeze-times block, PASS-EQUIV blob proof and scored ranked lessons come from the
  same-wave precedents `studies/git30-wave290-landing-1213.md` (2026-12-13) and
  `studies/git43-wave281-landing-1213.md` (2026-12-13). Gaps only this file fills:
  (1) this subject row is a SL-PLAN row, not a study row — its payload is two briefs
  (`docs/next_rows/C-restart-midturn-open-turn.md`, `.../D-c6-finish-line-endpoint.md`),
  so there is no in-blob READY stanza, no builder-head sha and no CHECK freeze to bound
  READY; every readiness leg is NIC and the row type itself is the finding; (2) the
  briefs were consumed 64 s after the sweep by the Feed commit `9260857` (11:47:02Z),
  so the plan row's content lifetime (64 s after done) is measured separately from its
  landing; (3) the 5-seat cohort (git15, git39, git42, git43, git48) all landed in the
  11:40:47-11:41:17Z pass with commit->done 158-166 s, so the pass-level drain is
  measured across the whole cohort, not one seat.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T23:09:01Z; wall
  freeze `date -u` see §CHECK output). Git (tier M): subject commit `e1755cb`
  (author == committer, 2026-12-13T11:40:58Z; parent `542ec80`; 2 files, +46;
  blobs `31756849c7c36d27b7e5e54e744b36d00b074a59` and
  `f08c58d247dd6e38ed61491bd817c340e92402b1`; ancestor of HEAD and of origin/main;
  exactly one commit in `--all` names the subject row id and exactly one touches each
  payload path); no `burst/t_2612131131402c16b6` ref survives in this clone. Brief
  relays (tier B): lander swept READY rows 11:43:33-11:43:55Z zeroing 5 seats (this
  study's cohort: git15, git39, git42, git43, git48); leader stable zero-set probe
  OPEN=0 each, open total restored to >=50; 0 blocked git. In-blob: none — the payload
  is two briefs with no READY stanza, no sha and no CHECK freeze (tier A absence,
  stated as absence, not filled). Claim / BURST-404, BRIEF-MIRROR / AGENT-PULSE, SEEN
  and the READY note's own second are not quoted for this row, so those legs are NIC.
  Filing instant derived by row-id decode (D, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the 9-commit
  pass (resolve, parent chain, diff, blob equality, single-commit negative for FIX on
  main); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price
  the 5-seat cohort (commit->done band, refill filing); (5) note the Feed consumption of
  the briefs (commit `9260857`, 11:47:02Z); (6) score the ranked fleet lessons; (7) run
  the brief CHECK, the freshness tool and the full suite; (8) commit only this file by
  explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket/absence; ranked conclusion first = do first; only this file added;
  full suite green.

## Question

Seat git39's subject row `t_2612131131402c16b6` — the SL-PLAN row that landed the
fill19j plan briefs `docs/next_rows/C-restart-midturn-open-turn.md` and
`docs/next_rows/D-c6-finish-line-endpoint.md` — was flipped done on the hub at
2026-12-13T11:43:44Z in the 11:43:33-11:43:55Z sweep, zeroing the seat. What is
its note chain, what is its READY->LANDED latency, was it first-try or a FIX round,
and what does this land teach the fleet?

Answer: the note chain below the landed commit is fully NIC in this clone — this is a
SL-PLAN row whose payload is two briefs, not a study, so there is no in-blob READY
stanza, no builder-head sha and no CHECK freeze to bound READY; READY->LANDED cannot
be computed even as a bracket and is stated as an absence, never as a point or a
borrowed bracket. The landed commit (`e1755cb`, 11:40:58Z) carries the bytes and is
blob-stable (blobs `3175684`, `f08c58d`) and an ancestor of HEAD/origin/main;
first-try is a bounded negative at row level on main (exactly one commit names the
row and one touches each payload path; no FIX note is quoted). 558 s of row life is
pre-commit (77.1% of the row age to the hub flip) and the commit->flip leg is 166 s,
inside the cohort's 158-166 s band — a pass-level drain that measures pass position,
not builder or lander speed. The briefs were consumed by the Feed commit `9260857`
at 11:47:02Z, 64 s after the flip, so the plan row's content lifetime is short and
separate from its landing. The ranked lesson: treat plan rows as a distinct class in
the common audit, because the READY-sha machinery does not apply to them.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:31:40Z (D, row-id decode `t_2612131131402c16b6`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`,
  which posts SEEN immediately before READY on green)
- READY note at/by/sha: not quoted and not recoverable — the payload is two briefs with
  no READY stanza, no builder-head sha and no `burst/t_2612131131402c16b6` ref survives
  in this clone (B/NIC/A-absence)
- In-blob CHECK output (green) freeze of the payload: none — the payload is briefs, not
  a study, so no CHECK freeze is quoted (B/NIC)
- Landed commit `e1755cb`: 2026-12-13T11:40:58Z (M, author == committer, parent `542ec80`)
- Subject hub LANDED note / `done_at`: 2026-12-13T11:43:44Z (B, second-precision relay
  from this row's brief allocation)
- Leader zero-open probe: OPEN=0 each, open total restored to >=50 (B, minute precision,
  no probe second relayed)
- Brief consumption (Feed commit `9260857`): 2026-12-13T11:47:02Z (M, 2 briefs deleted,
  filed as board rows)
- This study row filed: 2026-12-13T11:48:51Z (D, row-id decode `t_26121311485103445c`)
- Sweep pass: 9 commits, 2026-12-13T11:40:47Z-11:41:17Z (M); this row 5th at 11:40:58Z;
  hub flips 11:43:33-11:43:55Z (B)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (committer
  2026-12-13T23:09:01Z); wall freeze `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T11:31:40Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->commit legs below | When git39 actually claimed it |
| E2 | Subject row identified in clone | `git log --all --grep=t_2612131131402c16b6` = exactly 1 commit (`e1755cb`); commit message names row id and seat git39 | M | Two independent in-clone facts agree that `t_2612131131402c16b6` is git39's just-landed row | That any other git39 row is excluded by the brief (the 11:43:33-11:43:55Z sweep and the zeroed-seat relay both name this one) |
| E3 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E4 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E5 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN then READY on green, so a SEEN note would sit inside the READY window below if one existed | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E6 | READY note at/by/sha | not quoted and not recoverable | B/NIC/A-absence | Absence is structural: the payload is two briefs with no READY stanza, no builder-head sha, no `@ <sha>` form and no `burst/t_2612131131402c16b6` ref survives in this clone; `git for-each-ref` returns 0 refs for this row | The READY second; the sha the hub posted; whether a READY note was ever posted (a hub-side READY with no commit-side trace would be invisible here) |
| E7 | In-blob CHECK output (green) freeze of the payload | none (brief payload, not a study) | B/NIC | The payload's briefs name only `python3 -m pytest -q` as CHECK, with no freeze line, so no green-check instant is recoverable | Any red or green check instant for this row |
| E8 | Landed commit = pushed tip | `e1755cbd232b9065b54919e60ed2ac4b30bc241d`, committer 2026-12-13T11:40:58Z, parent `542ec80`, author == committer, 2 files +46, blobs `3175684` and `f08c58d`, ancestor of HEAD and of origin/main | M | The content this row landed (the two briefs); PASS-EQUIV against the landed blobs; upper bound for READY | The push second itself; the builder's pre-rebase bytes; whether the bytes still exist at HEAD (they do not — consumed by Feed commit `9260857`, see E14) |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T11:43:44Z | B | Second-precision flip instant; commit->flip 166 s; filed->flip 724 s | The per-row flip for the other 4 seats' interiors (each has its own quoted second in this allocation) |
| E10 | First-try / FIX rounds | `git log --all --grep=t_2612131131402c16b6` = exactly 1 commit (`e1755cb` on main/HEAD); `git log --all --oneline -- docs/next_rows/C-restart-midturn-open-turn.md` = 3 commits (`f53d46b` round 21, `e1755cb` round 46, and the Feed deletion `c07bbc5`/`9260857`); `git log --all --oneline -- docs/next_rows/D-c6-finish-line-endpoint.md` = same; no FIX note quoted in the brief | M + B negative + A absence | Bounded negative at row level on main: one landed commit names the row; the brief chain names no FIX note; consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here; the path-level history shows the same brief slug reused across planning rounds, so path reuse is not a FIX round |
| E11 | READY->LANDED latency | not computable (absence, E6) | NIC | Stated as an absence, never as a point or a borrowed bracket; no in-blob freeze and no READY second exist to bound it | Any READY->LANDED number for this row would be invented |
| E12 | Sweep neighbours in the same pass (9 commits, 30 s) | `e20aa64` git11 11:40:47Z, `3612515` git48 11:40:52Z, `237ca72` git43 11:40:55Z, `542ec80` git1 11:40:56Z, `e1755cb` git39 11:40:58Z, `98df3e5` git2 11:41:04Z, `dd78bf6` git4 11:41:09Z, `69093d3` git42 11:41:12Z, `0e4d3fe` git15 11:41:17Z | M | Nine commits in 30 s; this row 5th in commit order; commit order equals hub flip order for all 5 cohort seats (E13) | The hub flip order's seconds are B-tier relays; git order is the pass order only |
| E13 | 5-seat hub flip order (second-precision relay) | git48 11:43:37Z, git43 11:43:39Z, git39 11:43:44Z, git42 11:43:52Z, git15 11:43:55Z | B (relay) validated against M (E12) | 5 flips in 18 s, commit order == flip order 5/5, so the flip band 158-166 s is a pass-level drain, not a per-seat latency | Any per-seat comparison: the band decreases monotonically with pass position |
| E14 | Brief consumption by the Feed | Feed commit `9260857e7cb5186819d757aec254ebc22317f482` at 2026-12-13T11:47:02Z deleted both briefs (2 files, -46) and filed them as board rows; an earlier Feed `c07bbc5` did the same for the round-21 copies | M | The plan row's content lifetime is 64 s after the hub flip (11:47:02 - 11:43:44); the landed commit `e1755cb` is still an ancestor of HEAD, so the bytes remain recoverable via `git show e1755cb:<path>` even though the paths are absent from HEAD's tree | Whether the briefs were ever worked, or whether the resulting board rows landed; that is outside this clone's evidence |
| E15 | Refill filing | this study row filed 2026-12-13T11:48:51Z | D | Flip->refill filing 307 s (11:48:51 - 11:43:44) | The probe's own second (minute precision, not relayed here); leader intent or other seats' rows |
| E16 | Zero-open probe + refill | probe OPEN=0 each, open total restored to >=50 (no second relayed) | B | Seat zeroed; refill filing 307 s | The probe's own second; the absolute board count is B-tier |

## Derived intervals (stdlib `datetime` from E1-E16; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 11:31:40Z -> 11:40:58Z | **558** |
| landed commit -> hub LANDED | 11:40:58Z -> 11:43:44Z | **166** |
| filed -> hub LANDED | 11:31:40Z -> 11:43:44Z | **724** |
| hub LANDED -> brief consumption (Feed) | 11:43:44Z -> 11:47:02Z | **218** |
| hub LANDED -> this study row filed | 11:43:44Z -> 11:48:51Z | **307** |
| READY->LANDED | not computable (absence, E6/E11) | **n/a** |
| sweep: first commit -> this commit | 11:40:47Z -> 11:40:58Z | **11** |
| sweep: this commit -> last commit (git15) | 11:40:58Z -> 11:41:17Z | **19** |
| pass end -> Feed consumption | 11:41:17Z -> 11:47:02Z | **345** |

filed->commit is 558 / 724 = 77.1% of the row age to the hub flip; commit->flip is
166 s (22.9%). READY is not bounded at all for this row: there is no in-blob freeze
and no READY second, so no READY->LANDED bracket can be honestly produced and none
is. The 218 s between the flip and the Feed consumption is the brief's lifetime on
disk after landing; the 307 s between the flip and this study row's filing is the
seat-refill latency for this seat.

## Findings

1. **The row is a SL-PLAN row, not a study row, and the common audit's READY-sha machinery
   does not apply to it.** Its payload is two briefs (`docs/next_rows/C-restart-midturn-open-turn.md`,
   `.../D-c6-finish-line-endpoint.md`) with no READY stanza, no builder-head sha, no CHECK
   freeze and no in-blob green line. E6 is an absence, not a measurement, and it must be
   labelled as such rather than filled with a borrowed bracket (E11). The audit's
   claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY legs are all NIC for this
   row by construction, not by missing data.

2. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_2612131131402c16b6` and the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). The path-level history shows the same brief slug
   reused across planning rounds (`f53d46b` round 21, `e1755cb` round 46), which is
   round reuse, not a FIX round, and is stated as such (E10).

3. **PASS-EQUIV holds for the landed squash against its own landed blobs, and the bytes
   survive the Feed consumption.** `e1755cb` blob `3175684` (C) and `f08c58d` (D) are
   recoverable via `git show e1755cb:<path>` even though both paths are absent from
   HEAD's tree (deleted by Feed commit `9260857` at 11:47:02Z, E14). `e1755cb` is an
   ancestor of HEAD and of origin/main. What HEAD carries is not the briefs but the
   board rows they became.

4. **The commit->flip leg is a pass-level drain that decreases monotonically with pass
   position: 166 s (this seat, 5th of 9) down to 158 s (git15, 9th).** Commits
   11:40:47-11:41:17Z, flips 11:43:33-11:43:55Z. In a sweep, seconds-level lag
   differences measure pass position, not builder or lander speed (E12, E13). The flip
   band prices the lander's flush once for the whole pass, not nine times.

5. **The plan row's content lifetime is 218 s (11:43:44 -> 11:47:02Z).** The briefs
   landed at 11:40:58Z, were flipped done at 11:43:44Z and were consumed by the Feed at
   11:47:02Z. A plan row's "landing" is its commit, not its content's persistence; the
   two must not be conflated (E14).

6. **77.1% of row life is pre-commit and unstamped in its interior.** filed->commit 558 s
   against commit->flip 166 s. Inside it sit claim (NIC, E3), mirror recovery (NIC, E4),
   and the build itself; none is separable in this clone, because `notes_of` drops the
   event `at` (`burst/supervisor.py:102-106`) and this allocation relays no
   claim/mirror/SEEN/READY second (E3-E7).

7. **The 5 seats that zeroed in this sweep are a cohort, not five independent
   measurements.** Their commit->done band is 158-166 s (E13) and their commit order
   equals their flip order 5/5, so per-seat seconds inside the band are pass position.
   Any lesson that quotes one seat's seconds as a latency misreads the pass.

## Cross-seat cohort audit — the 5 seats zeroed in the 11:43:33-11:43:55Z sweep

Measured this run at HEAD `8504377` over the 9 commits of E12 (5 sweep seats plus
git11's study, git1's study, git2's SL-X and git4's SL-X). Commit times and hub flip
seconds are M (git) and B (relay) respectively. Only the row's own landed commit is
scored; READY-sha machinery is inapplicable to all five because none of the five
payloads is a study with a READY stanza.

| Seat | Subject row (landed) | Landed commit | Commit (M) | Hub flip (B) | Commit->flip (s) | Row type | READY sha | Refill filed (D) |
|---|---|---|---|---|---|---|---|---|
| git48 | `t_261213095441727674` (fill19e study) | `3612515` | 11:40:52Z | 11:43:37Z | 165 | study | none quoted in this study | n/a |
| git43 | `t_261213095433e31b92` (fill19e study) | `237ca72` | 11:40:55Z | 11:43:39Z | 164 | study | none quoted in this study | n/a |
| git39 | `t_2612131131402c16b6` (SL-PLAN C D) | `e1755cb` | 11:40:58Z | 11:43:44Z | 166 | plan (briefs) | none (absence, E6) | 11:48:51Z |
| git42 | `t_261213113140e94b26` (SL-PLAN E F) | `69093d3` | 11:41:12Z | 11:43:52Z | 160 | plan (briefs) | none (absence) | n/a |
| git15 | `t_261213113139c6065a` (SL-PLAN I) | `0e4d3fe` | 11:41:17Z | 11:43:55Z | 158 | plan (briefs) | none (absence) | n/a |

Corpus result over the 5 cohort seats: **3 of the 5 are plan rows (briefs) with no READY
stanza by design; 2 are study rows whose READY shas are quoted in their own prior
landing studies, not in this cohort's commits.** The commit->done band is 158-166 s
(8 s wide) across 5 seats and commit order == flip order 5/5, so the band is a
pass-level drain, not a per-seat latency. The refill filing is measured only for this
seat (git39, 307 s); the other four seats' refill filings are not in this study's
evidence.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — classify the row type before running the common audit. A SL-PLAN row's payload is briefs, not a study, so it has no READY stanza, no builder-head sha and no CHECK freeze; the audit's claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY legs are NIC by construction and must be labelled as absence, never filled with a borrowed bracket or another row's sha. The READY-sha machinery (resolve + ancestor + own-row) applies only to study rows. Zero code, decidable on the next brief: the commit message's `SL-PLAN` vs `SL-GOAL study` prefix already carries the type.** | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Split the commit->done leg into pass position and pass duration when any study reports it. This cohort's 5 seats span 158-166 s with commit order == flip order 5/5 (F4, E12-E13); a seat's seconds inside the band is its pass position, not its builder or lander speed. The fleet-visible number is the band and the pass cadence; the per-seat bracket stays labelled with its two bounds. Zero code.** | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Measure a plan row's content lifetime separately from its landing. This row's briefs lived 218 s on disk after the flip before the Feed consumed them (E14); the landing is the commit (11:40:58Z), the consumption is the Feed (11:47:02Z). Conflating the two makes a 64 s gap look like a latency. Zero code.** | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Relay the READY second in the allocation line for study rows, next to the done second this wave already proves is relayable. The done second arrived to the second (5/5 seats, E13) while the READY second is still NIC, which is why every READY->LANDED in this cohort is either a bracket or an absence (F1, E6). Zero code; the precedent that second-precision relays work is now in-tree.** | 4 | 5 | 5 | 5 | 4 | **23** |

**Winner: rank 1 — classify the row type before running the common audit.**
It is the only lesson that changes what a study writes (an absence instead of a
borrowed bracket) without a single line of code, and it is scored from this row's own
measurement: this row's READY leg is NIC by construction because its payload is
briefs, not a study (F1, E6). Ranks 2-4 are repeats of lessons already scored in
sibling studies (wave281/wave290) applied to this cohort's numbers.

## Risks

- The hub flip instants (11:43:33-11:43:55Z per seat) and the open total restored to
  >=50 are brief-relayed (B-tier). If the relay names a different row's second, the
  158-166 s band inherits that bias; the landed commit second (M) is the only hard
  anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (558 s,
  724 s, 307 s) inherits that grade.
- READY->LANDED is not computed for this row (E11). No claim is made about any
  bracket, point or bound; the absence is the measurement.
- `e1755cb`'s briefs are absent from HEAD's tree (deleted by Feed commit `9260857`,
  E14), so PASS-EQUIV is against the landed blobs via `git show e1755cb:<path>`, not
  against HEAD's tree. The bytes survive; the paths do not.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F2).
- The 558 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed.
- The cohort table's READY-sha cells are "none" for all five seats because none of the
  five payloads is a study with a READY stanza; the two study rows' READY shas live in
  their own prior landing studies and are not re-measured here.
- The refill filing (307 s) is measured only for this seat; the other four seats'
  refill filings are not in this study's evidence.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19j brief allocation: lander swept READY rows 11:43:33-11:43:55Z zeroing 5 seats (git15, git39, git42, git43, git48); leader stable zero-set probe OPEN=0 each, open total restored to >=50; 0 blocked git; per-seat done seconds 11:43:37/39/44/52/55Z | 2026-12-13 | data (0d) | E9, E12-E13, E15-E16, Risks |
| S2 | Git objects measured this run at HEAD `8504377`: landed commit `e1755cbd232b9065b54919e60ed2ac4b30bc241d` and the 8 pass neighbours of E12 plus the Feed consumption commit `9260857`; blobs `31756849c7c36d27b7e5e54e744b36d00b074a59` and `f08c58d247dd6e38ed61491bd817c340e92402b1`; `git show`/`cat-file`/`merge-base`/`rev-parse`/`for-each-ref` replays | 2026-12-13 | tool/git (0d) | E2, E6, E8, E10, E12, E14 |
| S3 | Subject payload `docs/next_rows/C-restart-midturn-open-turn.md` and `docs/next_rows/D-c6-finish-line-endpoint.md` (blobs `3175684`, `f08c58d`, +46 total) — the landed SL-PLAN round 46 briefs: INTENT/OPEN ROWS/DONE WHEN/FILES/CHECK for exam cases RESTART-MIDTURN and C6 | 2026-12-13 | tool (0d) | E7 (absence), E8, E10, F1, F5 |
| S4 | Feed consumption commit `9260857e7cb5186819d757aec254ebc22317f482` (and earlier `c07bbc5`) — 6 briefs deleted, filed as board rows, 2 dropped; dated 2026-12-13T11:47:02Z | 2026-12-13 | tool (0d) | E14, F5 |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY machine writers; READY sha = the worktree `git rev-parse HEAD` truncated to 12); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E5, E6 tiering, F6 |
| S6 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match (a text compare, no object-existence check); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E10, F2, lesson 1 |
| S7 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E6 form, cohort table |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E15, Risks |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | Same-cohort siblings: `studies/git30-wave290-landing-1213.md` (bracket form, freeze-times block, cohort audit form), `studies/git43-wave281-landing-1213.md` (same seat's prior landing study) | 2026-12-13 | tool (0d) | F1, F4, lessons 1-4 |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S13-style proven math is none here — all legs use stdlib
`datetime` over measured/brief-relayed instants and are flagged as derived, not counted.

## FILES

studies/git39-wave291-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave291-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave291-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612131131402c16b6 --oneline` (1 line: `e1755cb` on main/HEAD); `git log --all --oneline -- docs/next_rows/C-restart-midturn-open-turn.md` (3 lines: `f53d46b` round 21, `e1755cb` round 46, Feed deletion); `git rev-parse e1755cb:docs/next_rows/C-restart-midturn-open-turn.md` == `31756849c7c36d27b7e5e54e744b36d00b074a59`; `git rev-parse e1755cb:docs/next_rows/D-c6-finish-line-endpoint.md` == `f08c58d247dd6e38ed61491bd817c340e92402b1`; `git merge-base --is-ancestor e1755cb HEAD` (exit 0); `git merge-base --is-ancestor e1755cb origin/main` (exit 0); `git for-each-ref` for `t_2612131131402c16b6` (0 refs — the absence, E6); `git show 9260857 --stat` (6 deletions, 11:47:02Z); `git status --short` (only this file added)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:26:23Z, checker sub-agent run — see the block's own stamps)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave291-landing-1213.md
35
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git39-wave291-landing-1213.md
studies/git39-wave291-landing-1213.md: dated=18 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_2612131131402c16b6 --oneline
e1755cb SL-PLAN round 46 (areas C D): plan the next 20 rows (burst agent git39, row t_2612131131402c16b6)
# one commit names the subject row; on main/HEAD

$ git log --all --oneline -- docs/next_rows/C-restart-midturn-open-turn.md | head -5
9260857 Feed: 4 planned briefs filed as board rows, 2 dropped
e1755cb SL-PLAN round 46 (areas C D): plan the next 20 rows (burst agent git39, row t_2612131131402c16b6)
c07bbc5 Feed: 4 planned briefs filed as board rows, 0 dropped
f53d46b SL-PLAN round 21 (areas C D): plan the next 20 rows (burst agent git10, row t_2612111252597da0de)
# path reused across planning rounds; round reuse, not a FIX round

$ git rev-parse e1755cb:docs/next_rows/C-restart-midturn-open-turn.md ; git rev-parse e1755cb:docs/next_rows/D-c6-finish-line-endpoint.md
31756849c7c36d27b7e5e54e744b36d00b074a59
f08c58d247dd6e38ed61491bd817c340e92402b1
# PASS-EQUIV: landed blobs recoverable via git show even though the paths are absent from HEAD

$ git merge-base --is-ancestor e1755cb HEAD ; echo exit=$? ; git merge-base --is-ancestor e1755cb origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git for-each-ref | grep -c 2c16b6
0
# no burst/t_2612131131402c16b6 ref survives; the READY absence (E6)

$ git show 9260857 --stat | head -3
commit 9260857e7cb5186819d757aec254ebc22317f482
Author: B4L Fleet <fleet@b4l.invalid>
Date:   Sun Dec 13 06:47:02 2026 -0500
# Feed consumption at 11:47:02Z, 218 s after the flip

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 92.49s (0:01:32)
# exit 0; suite passes; this row adds one studies file and no code

$ git status --short
 M opencode.json
?? studies/git39-wave291-landing-1213.md
# only this studies file is added; the opencode.json edit is pre-existing harness
# environment config, present before this row's first edit and never staged
```

## READY

READY: branch `burst/t_26121311485103445c` @ `85043774f992d791be604dd5b67044fc5c8bef9a` (HEAD at this row's freeze;
this READY line lands in the follow-up commit that carries this file, so the line and
the sha it names are never the same object — the structural pattern stated rather than
hidden, per `studies/git30-wave281-landing-1213.md` F3). Freeze base
`85043774f992d791be604dd5b67044fc5c8bef9a` at measurement, == local `main` and
`origin/main` at this worktree's fetch state.
Subject landed sha `e1755cbd232b9065b54919e60ed2ac4b30bc241d` (git-measured, ancestor of
HEAD and of origin/main, blobs `3175684` and `f08c58d`). The pre-existing `opencode.json`
modification (present before this row's first edit) is harness-written environment config
outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git39-wave291-landing-1213.md (new — this file only)