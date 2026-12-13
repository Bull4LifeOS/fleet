# git24 wave282 landing 1213: subject row t_2612130914321f948f done 2026-12-13T09:57:50Z — READY->LANDED ≈1819 s (README freeze A-tier, 92.7% pre-commit), commit b06ae75 at 09:55:37Z, position 1 of 4 in the pass, branch tip absent (no renewal commit), payload READY sha is WRONG-ROW (3ab064f names git33's row), landing study fill19c payload 396 lines

Study date: 2026-12-13

Slug: `git24-wave282-landing-1213` · Seat: git24 · This row: `t_261213100740ded474` (SL-GOAL fill19f, cycle282 replacement; filed 2026-12-13T10:07:40Z by row-id decode) · Subject row: `t_2612130914321f948f` (SL-GOAL landing study fill19c; hub done 2026-12-13T09:57:50Z per this row's brief allocation) · Landed commit in clone: `b06ae75e7744176ab25a70ccaa3c40650f8c0a93` (git-measured this run; ancestor of HEAD and of origin/main; blob `a5e64324` equals HEAD's blob for `studies/git24-wave279-landing-1213.md`)

FILES: studies/git24-wave282-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git24-wave282-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git24-wave282-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git24-wave279-landing-1213.md` is the subject payload being audited
(landed by the subject row), not a collision on this slug. The pre-existing
harness `opencode.json` modification was present before this row's first edit;
it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/` -> only `study_freshness_check.py`
(`tools/test_study_door.py` absent, exit 2), the same absence recorded in-tree at
`studies/git1-wave246-landing-1212.md:17` and `studies/git10-wave266-landing-1212.md:37`.
Per that precedent the note ships inside the deliverable and the operative checks
are the brief CHECK, the freshness tool and the full suite; no claim is made that
the named door test passes.

- **ASKS:** One new file `studies/git24-wave282-landing-1213.md` auditing seat git24's
  just-landed row `t_2612130914321f948f` (done 2026-12-13T09:57:50Z in the
  09:57:50-09:57:57Z landing wave that zeroed four seats git21/22/24/27): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only
  this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full
  suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, PASS-EQUIV
  blob proof, sweep-position pricing and scored ranked lessons come from the subject
  payload itself `studies/git24-wave279-landing-1213.md` (2026-12-13, blob `a5e64324`)
  and the latest sibling cut `studies/git29-wave281-landing-1213.md` (2026-12-13).
  Gaps only this file fills: (1) unlike wave281, this allocation names the subject row
  id AND its done second on the allocation line, so the chain is auditable end-to-end
  and wave281's lesson 1 is measured as adopted — the two waves must not be pooled;
  (2) the payload carries a recoverable READY sha (blob line 385) that resolves but
  names ANOTHER row — the first in-payload wrong-row instance the fleet has measured,
  so the READY-hygiene scan has a red sample at last; (3) the wave is a four-seat
  micro-sweep (6 s commit span), not the twenty-five-commit pass of wave279, so sweep
  pricing is re-measured at small n.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main` tip; committer
  2026-12-13T09:55:43Z; wall freeze by `date -u` see §CHECK output). Git (tier M):
  landed commit `b06ae75` (author == committer, 2026-12-13T09:55:37Z; parent
  `fdf552f`, git30's fill19d land at 09:41:19Z; 1 file, +396, 0 deleted,
  `studies/git24-wave279-landing-1213.md`; blob `a5e64324` equals HEAD's blob for
  that path; ancestor of HEAD and of origin/main; exactly one commit in `--all` names
  the subject row id; no `burst/t_2612130914321f948f` ref survives, so no renewal
  commit and no branch-tip candidate for a row-specific READY sha). The payload's
  READY stanza (blob line 385) quotes `3ab064fe872e41e08d0103517c9f25ce1c3247c9`
  (A-tier): it resolves (M), committer 2026-12-13T08:12:26Z, subject names git33's
  row `t_261213065445d6647d` (fill15b) — wrong-row — and it IS an ancestor of the
  landed commit (M). The payload's pytest line (blob line 379) reads 5093 passed,
  4 skipped, 312 xfailed in 77.46s (A); re-measured this freeze: identical counts in
  69.35s (M). Brief relays (tier B): subject done 09:57:50Z; 20 claimed BURST-404
  (all mirror-pending, 0 conversions this cycle), 31 todo, 0 blocked git, 0 zero
  before this filing; 4 landings since 09:57 (git21/22/24/27). No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second and no LANDED sha is quoted for this
  row, so those hub-note legs are NIC (ordering only). Intervals derived with stdlib
  `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the landed commit and the
  four-commit pass (resolve, parent chain, shortstat, blob equality, single-commit
  negative for FIX, READY-sha resolve+row+ancestry tests); (3) decode both row ids
  and compute every leg with stdlib `datetime`; (4) price the four-seat sweep and the
  READY-stanza form distribution across the cohort; (5) score the ranked fleet
  lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit
  only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED
  as a labelled approximation split into measured legs; ranked conclusion first = do
  first; only this file added; full suite green.

## Question

Seat git24's subject row `t_2612130914321f948f` — the SL-GOAL row that landed the
landing study `studies/git24-wave279-landing-1213.md` (fill19c) — was flipped done on
the hub at 2026-12-13T09:57:50Z, zeroing the seat in the 09:57:50-09:57:57Z wave
(git21/22/24/27). What is its note chain, what is its READY->LANDED latency, was it
first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is ≈1819 s, anchored on the payload's own `date -u` freeze
(2026-12-13T09:27:31Z, A-tier) because the hub READY second is dropped from notes
(`burst/supervisor.py:102-106`): filed->freeze 779 s, freeze->commit 1686 s (92.7% of
the READY->LANDED leg — queue/push dwell before the sweep), commit->flip 133 s (7.3%).
The landed commit `b06ae75` carries the bytes and is blob-equal to HEAD; no burst
branch survives for the row, so no row-specific READY sha candidate exists, and the
sha the payload's READY stanza does quote (`3ab064f`) resolves but names git33's row
`t_261213065445d6647d` — the first in-payload wrong-row instance measured. First-try
is a bounded negative at row level on main (one landed commit names the row; no FIX
note is quoted). Row life filed->done is 2598 s, 57% shorter than the wave279 subject's
6054 s; the lander took this row first in a four-commit pass spanning 6 s.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:14:32Z (D, row-id decode `t_2612130914321f948f`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only); fleet
  context at brief freeze: 20 claimed BURST-404, all mirror-pending, 0 conversions
  this cycle (B)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no hub second quoted (B/NIC); the pytest tail it would
  carry is recoverable in-payload (A, blob line 379): `5093 passed, 4 skipped, 312
  xfailed in 77.46s`; re-measured this freeze (M): identical counts in 69.35s
- Payload CHECK freeze (`date -u` in-payload, blob line 350): 2026-12-13T09:27:31Z
  at HEAD `3ab064f` (A) — the READY bound used below
- READY stanza (A, blob line 385): `READY: branch burst/t_2612130914321f948f @
  3ab064fe872e41e08d0103517c9f25ce1c3247c9`; the sha resolves (M), committer
  2026-12-13T08:12:26Z, subject `SL-GOAL study git33-wave268-landing-1212 [fill15b]
  (burst agent git33, row t_261213065445d6647d)` (M) — wrong-row; it is an ancestor of
  the landed commit (M); the branch named survives nowhere (M)
- Renewal commit on branch: none — `git log --all --grep=t_2612130914321f948f` returns
  exactly one commit (M)
- Landed commit `b06ae75`: 2026-12-13T09:55:37Z (M, committer 2026-12-13T04:55:37-05:00,
  parent `fdf552f`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:57:50Z (B, this brief's allocation)
- Landing wave (hub flips, B): git24 09:57:50Z, git21 09:57:52Z, git22 09:57:55Z,
  git27 09:57:57Z — the 09:57:50-09:57:57Z sweep that zeroed four seats
- This row filed: 2026-12-13T10:07:40Z (D, row-id decode `t_261213100740ded474`)
- Pass (commits, M): `b06ae75` (git24, 09:55:37Z) -> `4cf2b4f` (git21, 09:55:39Z) ->
  `7793766` (git22, 09:55:41Z) -> `c1d3673` (git27, 09:55:43Z); gaps 2/2/2 s
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== origin/main tip);
  wall freeze by `date -u` see §CHECK output
- Zero-open probe: none quoted for this wave (NIC); the brief states 0 zero before this
  filing (B)
- Other open rows at brief freeze: 20 claimed BURST-404 (all mirror-pending, 0
  conversions this cycle), 31 todo, 0 blocked git, 0 zero before this filing (B);
  4 landings since 09:57 (git21/22/24/27) (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:32Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git24 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only; fleet context 20 claimed BURST-404 all mirror-pending, 0 conversions (B) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no hub second quoted; in-payload tail `5093 passed, 4 skipped, 312 xfailed in 77.46s` (blob line 379) | B/NIC + A | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green; the tail is falsifiable in-artefact and re-measured identical this freeze (5093/4/312, 69.35s) | The pytest tail's duration at the hub; the SEEN posting second |
| E5 | READY note at/by/sha | stanza (A, blob line 385): branch `burst/t_2612130914321f948f` @ `3ab064fe872e41e08d0103517c9f25ce1c3247c9` | A + M | The sha resolves (M); the branch named is THIS row's branch (correct row id in the stanza); the sha's committer is 2026-12-13T08:12:26Z, 4515 s before the payload freeze | That the sha is this row's: its subject names git33's row `t_261213065445d6647d` (M) — wrong-row; no `burst/t_2612130914321f948f` ref survives (M), so the branch it names cannot be resolved and no row-specific candidate exists |
| E6 | Renewal commit on branch (same blob) | none — `git log --all --grep=t_2612130914321f948f` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `b06ae75` as the only commit naming the row | A renewal commit pruned before this clone's fetch would be invisible here |
| E7 | Landed commit = pushed tip | `b06ae75e7744176ab25a70ccaa3c40650f8c0a93`, committer 2026-12-13T09:55:37Z, parent `fdf552f`, author == committer, 1 file +396 -0, `studies/git24-wave279-landing-1213.md`, ancestor of HEAD and of origin/main, blob `a5e64324` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T09:57:50Z | B | Flip instant; filed->done 2598 s (D); commit->flip 133 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `b06ae75`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130914321f948f` = exactly 1 commit (`b06ae75` on main/HEAD); no FIX note quoted in the allocation or the payload | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep neighbours in the same pass | `fdf552f` (git30 fill19d, 09:41:19Z) -> `b06ae75` (git24, 09:55:37Z) -> `4cf2b4f` (git21, 09:55:39Z) -> `7793766` (git22, 09:55:41Z) -> `c1d3673` (git27, 09:55:43Z); hub flips 09:57:50/52/55/57Z | M + B (flips) | One lander pass landed four commits in a consecutive parent chain: commit span 6 s, this row first in commit order; the quoted flip seconds agree with commit order (4/4) | The hub flip order's seconds are B-tier; any per-seat builder speed |
| E11 | Zero->refill | flip 09:57:50Z -> this row filed 10:07:40Z = 590 s; no probe quoted this wave (NIC); brief: 0 zero before this filing | B + D + NIC | Seat zeroed; the refill row was filed 590 s after the flip, independently of the lander | Probe instants and inter-probe cadence (none relayed); other seats' recovery |
| E12 | Wave281 lesson-1 adoption check | Allocation line names subject row id AND done second for git24 (adopted); claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN second, READY second and LANDED sha still not relayed | B | The wave281 lesson-1 fix (put the subject row id on the allocation line) landed in the fill19f brief — measured adopted; the remaining legs are still absent, so the row's interior stays unsplittable from hub data | Whether adoption holds fleet-wide (only this seat's line is in scope here) |
| E13 | READY hygiene (cohort, n=4) | Four seats, four stanza states: git24 wrong-row sha12; git21 non-row feed-tip sha12 (caveated); git27 branch-only PENDING; git22 no stanza (landed sha `c40d09ed` passes the three-check) | M + A | The READY-sha failure is not one seat's typo: the form is per-seat, and a machine consumer reads four different shapes in one wave; 0 of 4 seats carry a READY sha that both resolves and names its own row | The hub READY notes the land gate consumed (NIC for all four) |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload freeze (READY bound) | 09:14:32Z -> 09:27:31Z | **779** |
| payload freeze -> landed commit | 09:27:31Z -> 09:55:37Z | **1686** |
| landed commit -> hub LANDED | 09:55:37Z -> 09:57:50Z | **133** |
| payload freeze -> hub LANDED (READY->LANDED) | 09:27:31Z -> 09:57:50Z | **1819** (1686 + 133, identity closes) |
| filed -> hub LANDED (total) | 09:14:32Z -> 09:57:50Z | **2598** (779 + 1686 + 133, identity closes) |
| hub LANDED -> this row filed | 09:57:50Z -> 10:07:40Z | **590** |
| quoted READY sha committer -> payload freeze | 08:12:26Z -> 09:27:31Z | **4515** |
| pass gaps | commit n -> commit n+1 | **2, 2, 2** |
| pass span: first -> last commit | 09:55:37Z -> 09:55:43Z | **6** |
| flip span: first -> last flip | 09:57:50Z -> 09:57:57Z | **7** (span difference +1 s) |

freeze->commit is 1686 / 1819 = 92.7% of READY->LANDED; commit->flip is 133 / 1819 = 7.3%.
READY's hub second is dropped (`burst/supervisor.py:102-106`), so the 1819 s is an
approximation bounded by the payload's own freeze instant (A-tier), never a hub
measurement; the quoted READY sha's committer (08:12:26Z) is NOT the READY instant —
it predates the freeze by 4515 s and belongs to another row.

## Findings

1. **PASS-EQUIV holds for the landed squash: `b06ae75` blob == HEAD blob for
   `studies/git24-wave279-landing-1213.md` (`a5e64324` both sides) and `b06ae75`
   is an ancestor of HEAD and of origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E6, E7).

2. **READY->LANDED is ≈1819 s and 92.7% of it is pre-commit queue dwell.** The payload's
   `date -u` freeze (09:27:31Z, A) bounds READY from below; freeze->commit 1686 s vs
   commit->flip 133 s. The wait is not in the lander's flip drain (7.3%, flat at
   133-134 s across the cohort) but in the READY->sweep cadence: this row sat READY
   for ~28 min until the next lander pass. Pooling the two legs into one
   "READY-to-LANDED wait" (the shape wave281 had to call NIC) would hide that the
   owner to shorten is the pass cadence, not the drain (E4, E8, E10).

3. **The payload's READY sha is WRONG-ROW — the first in-payload instance measured,
   and the tenth consecutive measured wave of a READY sha that fails the row check.**
   The stanza's branch is this row's (`burst/t_2612130914321f948f`, correct id) but its
   sha `3ab064f` resolves to git33's fill15b land, subject `... row
   t_261213065445d6647d` (E5). Root cause measured, not guessed: the row's burst branch
   survives nowhere (`git for-each-ref | grep 2612130914321` empty) while a same-cycle
   sibling's does (`origin/burst/t_26121309142588833d`, git17) — branch survival is
   per-row, not per-wave — so no row-specific sha existed to quote and the builder
   stamped the pre-commit main tip instead. The stanza is honest about being the freeze
   HEAD, but a machine row-check fails on it. Prior wrong-row classes sat in brief
   relays (wave232, wave240); this one sits in the landed payload, where an audit or a
   gate can actually read it (E5, E13).

4. **One wave, four seats, four READY-stanza states — the form is per-seat, not
   standardized.** git24: wrong-row sha12; git21: non-row feed-tip sha12, caveated
   in-stanza as the freeze HEAD (== origin/main at measurement); git27: branch with a
   PENDING sha slot and no sha; git22: no READY stanza, its ready-hygiene table passes
   the landed sha through the three-check instead. 0 of 4 carry a READY sha that both
   resolves and names its own row (impossible by construction: a payload cannot contain
   its own commit sha and the branches are pruned). The three-check form has existed in
   prose since wave249 (`studies/git48-wave249-landing-1212.md:100-118`, quoted again in
   git22's fill19d payload this very wave) and is still not a test (E13; re-verified
   this run — no test in `tests/` resolves payload READY stanzas or brief-relayed READY
   shas against git with a row check).

5. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_2612130914321f948f`; no FIX note is quoted in the allocation or
   the payload, consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a
   retry inside a pruned branch, would be invisible here (E9).

6. **Row life halved while the refill leg grew 3.9x — the queue alarm moved.**
   filed->done 2598 s vs the wave279 subject's 6054 s (−57%); flip->this row filed
   590 s vs last cycle's probe->filing 152 s. No zero-open probe is quoted for this
   wave (NIC), so the 590 s is a flip->filing leg, not a probe->filing one, and the two
   cycles must not be pooled on that leg (E11).

7. **The four-seat micro-sweep is as flat as the twenty-five-seat pass.** Commits span
   6 s with 2 s gaps; lags 133/133/134/134 s (band 1 s, order preserved 4/4, span
   difference +1 s). In wave279's 25-commit pass the band was 7 s (169-176 s). Sweep size
   does not move per-seat lag; second-level differences inside a sweep measure pass
   position, not builder or lander speed (E10).

8. **The SEEN pytest line is the one interior leg still falsifiable after the land.**
   The payload carries 5093 passed, 4 skipped, 312 xfailed in 77.46s (A); the suite
   re-measured this freeze returns identical counts in 69.35s (M) — no test landed
   between READY and this audit that would move the count. Claim, mirror and the
   READY hub second remain NIC, so 100% of the row's interior outside this line is
   unrecoverable from the clone (E4, E12).

## Cohort table — this wave's four allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `c1d3673` (== origin/main); tier B
flip seconds are this row's fill19f brief allocation (2026-12-13); READY-stanza states
are A-tier text inside each payload, graded M where git can test them. Pairs matched by
row id inside each commit subject, never by time proximity. These four are the allocated
zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub flip (B) | Lag s | Lines | READY stanza state (A, graded M) |
|---|---|---|---|---|---|---:|---:|---|
| 1 | **git24 (this seat)** | **`t_2612130914321f948f`** | **`b06ae75`** | **09:55:37** | **09:57:50** | **133** | **+396** | branch(this row) + sha `3ab064f` -> resolves, ancestor of landed, **WRONG-ROW** (git33 `t_261213065445d6647d`) |
| 2 | git21 | `t_26121309191773bf97` | `4cf2b4f` | 09:55:39 | 09:57:52 | 133 | +186 | branch(this row) + sha `54a9644` -> resolves, ancestor of landed, non-row feed tip (caveated in-stanza) |
| 3 | git22 | `t_26121309191901ac7c` | `7793766` | 09:55:41 | 09:57:55 | 134 | +317 | no READY stanza; landed sha `c40d09ed` passes resolve+tree+row (landed, never READY) |
| 4 | git27 | `t_26121309143391a00c` | `c1d3673` | 09:55:43 | 09:57:57 | 134 | +427 | branch(this row) + PENDING sha slot, no sha quoted |

Derived cohort numbers (all stdlib, this run): commit span **6 s** (09:55:37-09:55:43),
flip span **7 s** (09:57:50-09:57:57), span difference **+1 s**, lags n=4, min 133 s,
max 134 s, band 1 s, mean 133.5 s, median 133.5 s; order preservation 4/4 (commit order
== flip order). READY-sha states: 1 wrong-row, 1 non-row caveated, 1 absent-no-sha,
1 no-stanza — 0 of 4 pass resolve+names-own-row.

## READY hygiene across the cohort (measured 2026-12-13 this run)

The three-check form (quoted sha resolves in this clone AND its tree carries the payload
path AND its subject names the payload's row) exists in prose since wave249
(`studies/git48-wave249-landing-1212.md:100-118`) and is quoted again in git22's fill19d
payload this wave. Re-measured this run: still no test in `tests/` resolves payload
READY stanzas or brief-relayed READY shas against git with a row check
(`tests/test_evidence_sha_wave_audit_1210.py` is a doc-as-test study, not a scanner).
Tenth consecutive measured wave of absent/wrong-row READY shas: wave232 wrong-row
(relay), wave240 wrong-row (relay), wave249 0 of 20 payloads, wave252 0 of 15, wave256
0 of 10 blob-equal, wave259b 0 of 9, wave266 0 of 12 testable quotes, wave268 0 of 2
brief relays, wave279 0 of 19 quotes (absent by construction), wave281 0 of 16, and
wave282 0 of 4 with the first in-payload wrong-row sha (`3ab064f`, git33's row). A
scanner must classify four states, not two: resolve+own-row (never seen), resolve+other-row
(red sample this wave), resolve+no-row (git21's feed tip, caveated), and no sha12 at all
(git27 PENDING, git22 absent) — the last two are reportable states, never passes.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**, then
on **C**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test ten waves have ranked and none built: scan every landed study payload's READY stanza and every brief-relayed READY sha; fail when the sha does not resolve, its subject names another row, or (for a relayed sha) its tree does not carry that payload's path; classify no-sha12 and branch-only-PENDING as separate reportable states, never as passes.** This wave supplies the first in-payload wrong-row red sample (`3ab064f` -> git33's row, E5) and a four-state cohort (E13); the form has existed in prose since wave249 and is still not a test (S07: a fault corrected twice in prose gets a test — now corrected ten times in prose). Green sample already exists for the landed-sha leg: git22's `c40d09ed` passes resolve+tree+row. Cost 4: one test file, no production change. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the remaining chain legs on the allocation line: claim/BURST-404 second, BRIEF-MIRROR/AGENT-PULSE second, and the LANDED sha/at per seat.** This wave adopted the wave281 lesson-1 fix (subject row id + done second, E12 — measured), but the claim/mirror seconds and the LANDED sha are still absent for all four seats, so the row's interior outside the pytest line stays unsplittable from hub data (F8). Zero code; available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and bound READY by the payload's own `date -u` freeze when the hub second is dropped.** Here 1686 s vs 133 s (92.7% / 7.3%, F2): the queue/push dwell dominates and the flip drain is already flat at cohort level, so the owner to shorten is the pass cadence. The freeze instant is in every payload — use it labeled A-tier, never as a hub second. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Fix the root cause of the wrong-row READY sha: a stanza that cannot own its sha.** Either the lander retains the row's burst branch until the READY note is consumed (a same-cycle sibling's branch survived this wave — git17's `origin/burst/t_26121309142588833d` — so per-row retention is possible), or the READY form (`superleader/ready_note.py:48-65`) gains an explicit non-row marker (freeze-HEAD) so a stale main tip can never pass as the row's own sha. Decidable today from prune and land-gate prefix-match records. | 4 | 4 | 5 | 4 | 4 | **21** |
| 5 | **Track flip->filing as the zero-open queue metric and its probe count.** 590 s this cycle vs 152 s last cycle, with no probe quoted this wave (NIC, E11): a growing refill leg is a queue alarm even when landings look instant, and the two cycles' legs must not be pooled. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after ten measured
waves.** This wave is the first to hand the test a red sample inside a landed payload
(`3ab064f` resolves, is an ancestor of the landed commit, and names git33's row) plus a
four-state cohort, so the test is no longer blocked on sample availability; only on
being written. Lesson 4 (root cause) and lesson 2 (relay the legs) are the zero-or-small
halves and should ship together: the test fails red on the current form until the writer
or the lander changes, and the relayed legs give the hub-side half its seconds. Lesson 3
re-prices the wait correctly (92.7% pre-commit) so the next wave shortens the pass cadence
instead of the drain.

## Risks

- The hub flip seconds, the open counts and the BURST-404/mirror state are brief-relayed
  (B-tier). If the relay names a different row's second, the 133-134 s lags and the 590 s
  refill leg inherit that bias; the landed commit second (M) is the only hard anchor.
- READY->LANDED (1819 s) is bounded by the payload's `date -u` freeze (A-tier), not a
  hub READY note; the hub second is dropped from notes (`burst/supervisor.py:102-106`).
  The quoted READY sha's committer (08:12:26Z) is not the READY instant and belongs to
  another row (E5).
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (779 s,
  2598 s, 590 s) inherits that grade.
- No burst branch survives for the subject row, so there is no row-specific READY-sha
  candidate and no way to pin the kept tip; the wrong-row reading is the only in-clone
  READY evidence.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- The cohort is four allocated seats from this brief's allocation lines, not a complete
  drain census; lags are per-seat pass offsets inside a 6 s sweep until proven otherwise
  (F7).
- Open counts are B-tier; no absolute board count is claimed. Scoped landed counts are
  not quoted for this wave and are cited as NIC, not measured.
- The subject row's content is a study file, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's own
  dated sources.
- The pre-existing `opencode.json` modification is harness-written environment config
  outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19f brief allocation: git24 subject `t_2612130914321f948f` done 09:57:50Z; git21 `t_26121309191773bf97` 09:57:52Z; git22 `t_26121309191901ac7c` 09:57:55Z; git27 `t_26121309143391a00c` 09:57:57Z; 20 claimed BURST-404 all mirror-pending 0 conversions; 31 todo; 0 blocked git; 0 zero before this filing; 4 landings since 09:57 | 2026-12-13 | data (0d) | E2, E8, E10, E11, E12 |
| S2 | Landed commit `b06ae75e7744176ab25a70ccaa3c40650f8c0a93` and pass neighbours `fdf552f` .. `c1d3673`; `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5-E7, E9, E10, F1, F3, F5, F7 |
| S3 | Subject payload `studies/git24-wave279-landing-1213.md` (blob `a5e64324`, 396 lines) — the landed fill19c study; READY stanza line 385, pytest line 379, `date -u` freeze line 350 | 2026-12-13 | tool (0d) | E4, E5, F2, F8 |
| S4 | Cohort payloads `studies/git21-wave279b-landing-1213.md` (+186), `git22-wave279b` (+317), `git27-wave279` (+427) — READY-stanza state distribution; git22's ready-hygiene table quoting the wave249 three-check form and landed sha `c40d09ed` | 2026-12-13 | tool (0d) | E13, F4 |
| S5 | Sibling `studies/git29-wave281-landing-1213.md` — the fill19e template; lesson 1 (subject row id on the allocation line) whose adoption this wave measures | 2026-12-13 | tool (0d) | E12, lesson 2 |
| S6 | `studies/git48-wave249-landing-1212.md:100-118` — the three-check READY-sha form in prose since wave249 (0 of 20 payloads passed) | 2026-12-12 | tool (1d) | E13, lesson 1 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F2, F8 |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E9, lesson 4 |
| S9 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form, lesson 4 |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git24-wave282-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave282-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave282-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130914321f948f --oneline` (1 line: `b06ae75` on main/HEAD); `git rev-parse b06ae75:studies/git24-wave279-landing-1213.md` == `git rev-parse HEAD:studies/git24-wave279-landing-1213.md` (both `a5e64324`); `git merge-base --is-ancestor b06ae75 HEAD` and `... origin/main` (exit 0); `git for-each-ref | grep 2612130914321` (empty — no burst branch survives); `git cat-file -t 3ab064f...` (commit) + its subject (git33's row — wrong-row proof); `git merge-base --is-ancestor 3ab064f... b06ae75` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` and pass counts on the final file state)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave282-landing-1213.md
43
# >= 5 dated sources verified (Done-when 1); `grep -c` counts matching lines, so this
# block's own freshness line adds 1 to the pre-append count of 42

$ python3 tools/study_freshness_check.py studies/git24-wave282-landing-1213.md
studies/git24-wave282-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_2612130914321f948f --oneline
b06ae75 SL-GOAL study git24-wave279-landing-1213 [fill19c] (burst agent git24, row t_2612130914321f948f)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse b06ae75:studies/git24-wave279-landing-1213.md ; git rev-parse HEAD:studies/git24-wave279-landing-1213.md
a5e64324f48dd0a7db870a25da8e89a8ed1915cb
a5e64324f48dd0a7db870a25da8e89a8ed1915cb
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor b06ae75 HEAD ; echo exit=$? ; git merge-base --is-ancestor b06ae75 origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git for-each-ref | grep 2612130914321 || echo "none"
none
# no burst branch survives for the subject row (E5, E6)

$ git log -1 --format="%h %ci %s" 3ab064fe872e41e08d0103517c9f25ce1c3247c9 ; git merge-base --is-ancestor 3ab064fe872e41e08d0103517c9f25ce1c3247c9 b06ae75 ; echo exit=$?
3ab064f 2026-12-13 04:12:26 -0500 SL-GOAL study git33-wave268-landing-1212 [fill15b] (burst agent git33, row t_261213065445d6647d)
exit=0
# the payload's quoted READY sha resolves, is an ancestor of the landed commit,
# and names git33's row t_261213065445d6647d — WRONG-ROW (F3)

$ git for-each-ref | grep 26121309142588833d
be0614ce5a52a535ba369e2f19d21f73af131f66 commit	refs/remotes/origin/burst/t_26121309142588833d
# a same-cycle sibling row's branch DID survive: branch survival is per-row, not per-wave (F3)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 69.35s
# suite passes; identical counts to the subject payload's READY-time line (F8);
# this row adds one studies file and no code

$ date -u
Sun Dec 13 11:01:44 UTC 2026
# freeze at final file state (HEAD c1d3673, branch burst/t_261213100740ded474)
```

## READY

READY: branch `burst/t_261213100740ded474` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3; and
per this study's own F3/F4 a branch-only or freeze-HEAD sha is a reportable state, never
an own-row proof). Subject landed sha `b06ae75e7744176ab25a70ccaa3c40650f8c0a93`
(git-measured, ancestor of HEAD and of origin/main, blob-equal). The pre-existing
`opencode.json` modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by explicit
`studies/` path only.

## FILES

studies/git24-wave282-landing-1213.md (new — this file only)