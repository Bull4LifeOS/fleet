# git30 wave174 landing at 11:28:00Z: filed-to-LANDED 3222 s, commit-to-LANDED 152 s, 16th (last flip) of 16 enumerated

Slug: `git30-wave174-landing-1212` · Date: 2026-12-12 · Seat: git30 · Study row: t_261212113814205b6e
Subject row: t_261212103418b6c5a3 (git30, fill38; landed file `studies/git30-pool-health-landing-wave-1212.md`,
commit `39161636312c11e182df09ee1edf844a9ce186a8`, done 2026-12-12T11:28:00Z)

Date: 2026-12-12

FILES: studies/git30-wave174-landing-1212.md (new, this study only)

Stand-down (Done-when 0): `studies/git30-wave174-landing-1212.md` was absent before this
file was written (verified 2026-12-12: `ls` on the path exits 2; `git log --all --
studies/git30-wave174-landing-1212.md` is empty, 0 lines; no in-tree `.md` references
the slug) — not landed first from another row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does not exist
in this checkout (measured 2026-12-12: `tools/` holds `study_freshness_check.py` only),
so per in-tree precedent (`studies/git30-wave39-landing-1212.md` STUDY note,
`studies/git38-wave174-landing-1212.md:13-18`) the note ships inside the deliverable.
It is not claimed that the named door test passes.

- **ASKS:** Audit git30's just-landed row `t_261212103418b6c5a3` (done
  2026-12-12T11:28:00Z per fill16 brief): its note chain (claim/SEEN -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, brief-404/
  mirror lag if any, then >=5 dated sources + a ranked conclusion (first = do first).
  Verify the landed sha myself; never invent numbers.
- **BEST:** Extend, do not rebuild. The subject's own landed file
  `studies/git30-pool-health-landing-wave-1212.md` (commit `3916163`, 2026-12-12)
  already settled cycle 168's wave and froze before its own landing existed, as this
  seat's earlier carriers did; `superleader/land_gate.py` (2026-12-09) is the gate a
  lander mirrors. This study adds only the subject row's own 11:24-11:28Z wave landing
  and its position in that wave — a new cohort point, not a rewrite of the frozen file.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a963a122f71fda5170671d0d5bd1a6746c87bc08` (committer 2026-12-12T13:41:37Z), audit
  read 2026-12-12T13:53:31Z (`date -u`). Subject commit
  `39161636312c11e182df09ee1edf844a9ce186a8` (2026-12-12T11:25:28Z) names seat git30 +
  subject row, adds exactly the landed subject file (227 insertions, 1 file), parent
  `8179360f252a` (git14's row commit, 2026-12-12T11:25:26Z), is an ancestor of HEAD.
  Filing 2026-12-12T10:34:18Z from the row-id encoding. Brief-supplied (tier B): LANDED
  2026-12-12T11:28:00Z, allocation window 2026-12-12T11:27:20Z-11:28:00Z, leader probe
  2026-12-12T11:36:29Z OPEN=0, scoped landed >=768 (cycle174). Claim/SEEN/mirror/READY
  instants survive nowhere in this clone and stay brackets.
- **PLAN:** (1) stand-down check (above); (2) replay subject commit in git (resolve,
  ancestor, subject, files, parent, committer UTC, blob at commit vs HEAD, commits
  touching the path, agent-branch ref absence) and confirm squash content; (3) map all
  16 brief-allocated rows to commit times and confirm the segment in
  `git rev-list --first-parent`; (4) recompute every delta with stdlib `datetime`,
  per position, never pooled; (5) checker sub-agent runs brief CHECK, freshness and
  full suite.
- **DONE-10/10:** one new file `studies/git30-wave174-landing-1212.md`; evidence table
  with row ids + timestamps and a tier per timestamp; >=5 dated in-threshold sources;
  ranked conclusion with winner first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only this studies
  file added by this row (pre-existing harness `opencode.json` edit predates this row,
  not committed by this row); full suite green.

## Question

The subject row's own file froze before its own landing existed — at its measurement
time it recorded "no in-repo commit under this row id" and "READY->LANDED not
computable (n=0 publishable)". Where did its 3222 s (filing -> LANDED) go, leg by leg —
and is its 152 s commit->LANDED tail seat work, or the lander's flip cadence at its
wave position (16th, last flip of the window)?
Definitions: filing = row-id encoded time; claim/SEEN/READY = hub notes (not stored in
this clone); landed commit = git commit time; LANDED note = board timestamp
(brief-supplied).

Freeze times (stated once, never pooled): commit window for the 16 allocated rows
2026-12-12T11:24:45Z-11:25:28Z (43 s, tier M); hub flip window for the 16 allocated
rows 2026-12-12T11:27:20Z-11:28:00Z (40 s, tier B; first git25 11:27:20Z, last git30
11:28:00Z — the subject is the window's max); leader probe 2026-12-12T11:36:29Z OPEN=0
for the 16 allocated seats (tier B); replay at HEAD `a963a12` (committer
2026-12-12T13:41:37Z, tier M) with the audit read at 2026-12-12T13:53:31Z (tier M).
Cycle174 freeze: scoped landed >=768 (tier B, context only). Study row
`t_261212113814205b6e` filed 2026-12-12T11:38:14Z (row-id decode, tier M), 105 s after
the probe.

Other open rows at that freeze (brief, tier B, context only — not measured here):
17th landed seat git11 still holds a queued row (its commit `689241799452`
2026-12-12T11:25:13Z, SL-PLAN round 35, row `t_261212095458c9afe1`, sits inside the
commit segment but outside the 16-seat allocation — measured in git this run);
fill38 remainder (claimed rows in progress; git2 claimed one of its two rows; git15
claimed + BURST mirror pending); HELP-blocked 7 still blocked (git13/21/28 seats:
blocked rows are separate from landed ones — seat git30 has no separate blocked row
stated) + git4 READY-flipped.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git30-pool-health-landing-wave-1212.md` (git30, 2026-12-12, commit `3916163`) | The subject row's own landed file: cycle-168 wave audit (18 rows, 09:47:19Z-09:47:58Z, +25 scoped), READY->LANDED reported not computable (n=0), no in-repo commit under the row id at its measurement time | It froze before the subject row itself landed at 2026-12-12T11:28:00Z; this study supplies that landing and re-checks the gap it recorded |
| `studies/git30-wave39-landing-1212.md` (git30, 2026-12-12) | The wave39 audit: mirror lag measured (landing commits absent at the 07:54:52Z freeze), PARTIAL-NOTE/NIC grading, ranked rule 1 = publish the wave39 landing commits | Commits for wave174 are now present (measured below), so rule 1 is discharged here; the stale-NIC hazard needs its own rule |
| `studies/git30-wave38-landing-1212.md` (git30, 2026-12-12) | PASS-ID method: verify squash landings by blob at HEAD + one commit touching the path; 21/21 order concordance for wave38 | Method applied here; the new row is the subject row, not wave38's |
| `studies/git30-wave35-landing-1212.md` (git30, 2026-12-12) | Seat-tail precedent (203 s commit->hub at its wave) and the label-offset pattern (each wave study audits the previous row) | Cited for the seat-tail line; not re-audited |
| `studies/git38-wave174-landing-1212.md` (git38, 2026-12-12, commit `2a0621a`) | The sibling seat's independent replay of the same wave: span difference -3 s -> flat 149-155 s offset band, "position carries no information" | Cross-seat corroboration: this study re-measures the same band from this seat's row and agrees |
| `superleader/land_gate.py` (2026-12-09) | `decide()` proof set: newest READY decides; hold on any FIX after it; READY sha prefix-match; SEEN in window | Mirror only; no `burst_lander` code or board DB in clone, so hub legs stay NIC |
| `tools/study_freshness_check.py` (2026-12-10) | Study freshness checker (tool 60d / method 2y rule) | Applied here |
| `studies/evidence-sha-discipline-1210.md` (2026-12-11) | Three-sha / blob-equality verification form for landings | Applied to the subject commit |

## Evidence table — subject row note chain

Tiers: **M** = measured in git/code this round (2026-12-12); **B** = brief/hub-stated
2026-12-12, not re-measurable in clone; **NIC** = not in clone; **D** = derived by
stdlib `datetime` this round.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_261212103418b6c5a3` -> 10:34:18) | 2026-12-12T10:34:18Z | M (encoding) | Filing instant; left bracket for claim/SEEN/mirror/READY | Claim instant |
| E2 | Landed commit `39161636312c11e182df09ee1edf844a9ce186a8`, subject names git30 + subject row, adds `studies/git30-pool-health-landing-wave-1212.md` only (227 insertions, 1 file); parent `8179360f252a` (git14's row commit, 11:25:26Z); ancestor of HEAD `a963a12`; blob `75457b29d5f3` identical at the commit and at HEAD; exactly 1 commit touches the path; `git rev-list --first-parent` holds the 16 allocated rows + git11's SL-PLAN row in one contiguous 17-commit run 11:24:45Z-11:25:28Z | 2026-12-12T11:25:28Z | M (`git show -s/--stat`, `rev-parse`, `merge-base --is-ancestor`, `rev-list --first-parent`, path log) | Squash content landed; pair by row id, never by clock | Hub READY/SEEN seconds — git carries no notes |
| E3 | LANDED note for subject row (done_at) | 2026-12-12T11:28:00Z | B | commit->LANDED = 152 s (D); position 16th of 16 enumerated (D) — the last flip, the window's max | Git identity — pairing rests on E2's row id |
| E4 | Claim, SEEN, BURST/mirror, final READY instants (incl. any brief mirror lag for this row) | unknown, inside (E1, E2) | NIC (rule form M, `land_gate.py` proof set) | Nothing alone | Their occurrence/seconds; brackets only (stage table below) |
| E5 | READY form inside landed file: final section "READY burst/t_261212103418b6c5a3 — sha is the commit carrying this file, recorded on the row note with the CHECK and suite outputs above" | file last lines | M (file content) | A READY line existed in the landed carrier and names the branch; branch form survives | The READY note's hub second, by whom, or its sha; no concrete sha or suite count is quoted |
| E6 | Original branch ref `burst/t_261212103418b6c5a3` absent (`git for-each-ref refs/heads/burst/` lists no `103418b6c5a3`, 2026-12-12) | measured 2026-12-12 | M (absence) | Byte-level squash equivalence to the agent-branch commit is unverifiable here | Content equivalence — that is E2, claimed, never sha identity |
| E7 | First-try status: the fill16 brief flags no FIX round for git30's subject row (its blocked-row notes concern git13/21/28 seats and the git15 todo row, neither is this row); landed file carries a single READY line (E5), no FIX text | 2026-12-12 | B (absence in brief) + M (file) | First-try landing at brief level | Board-note level: a hub FIX note would refute; none in clone |
| E8 | Cohort commits: 16 allocated commits 2026-12-12T11:24:45Z-11:25:28Z (43 s, M); the first-parent segment inside that window holds exactly those 16 commits plus one non-allocated commit (git11 SL-PLAN, `689241799452`, 11:25:13Z, M), and the brief intent counts the same 16 landed rows with done_at in 2026-12-12T11:27:20Z-11:28:00Z (B) — allocation = segment here | 2026-12-12 | M (commits) + B (counts) | Subject is 16th of 16 enumerated and last of the segment's commits (LANDED and commits agree in order) | The 17th row's commit->LANDED offset (its LANDED not in allocation) |
| E9 | Cohort offset shape: LANDED flips span 40 s while the 16 allocated commits span 43 s, so offsets are flat by position from 155 s (position 1) to 152 s (position 16), pooled median 150 s (D); LANDED gaps median 3 s, min 2 s, max 4 s; commit gaps median 3 s, max 5 s | 2026-12-12 | M+B, D | Final leg is lander-base-cadence-shaped (~150 s), not seat work; subject 152 s is its position-16 value inside the band | Any single pooled median (150 s) as a per-row claim — the span difference (-3 s), not seat speed, sets the band |
| E10 | Mirror-lag resolution vs the subject's own freeze: the subject file recorded "no in-repo commit under this row id" and "READY->LANDED not computable (n=0)" at its measurement time (~2026-12-12T10:42Z per its DATA note); at this freeze (13:41:37Z HEAD / 13:53:31Z read) the commit, stat, parent, ancestor link and blob are all present (E2) | 2026-12-12 | M (both states, in-file text + git) | A NIC grade is a freeze stamp, not a verdict: wave39's ranked rule 1 (publish the commits) is discharged for wave174 | That the earlier freeze was wrong when written — it was true then |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> mirror -> READY | 10:34:18Z -> unknown in (E1, E2) | bracket 0-3070 s | D (E4) |
| final READY -> landed commit | READY in (E1, E2] -> 11:25:28Z | bracket 0-3070 s | D |
| final READY -> LANDED note | READY in (E1, E2] -> 11:28:00Z | bracket 152-3222 s | D (E2/E3/E4) |
| landed commit -> LANDED note | 11:25:28Z -> 11:28:00Z | 152 s (4.7% of total, D) | M+B |
| filing -> landed commit | 10:34:18Z -> 11:25:28Z | 3070 s = 51m10s | D |
| **filing -> LANDED (total)** | 10:34:18Z -> 11:28:00Z | **3222 s = 53m42s** | D |
| LANDED note -> leader probe | 11:28:00Z -> 11:36:29Z | 509 s = 8m29s | B |
| leader probe -> study row filed | 11:36:29Z -> 11:38:14Z | 105 s | B + M (decode) |

## Wave position — 16 enumerated LANDED seconds

All LANDED seconds tier B (fill16 brief allocation, 2026-12-12); commit seconds tier M
(git replay, 2026-12-12); gaps computed 2026-12-12. Commit order and LANDED order are
identical for the 16 enumerated rows, so position is stated "of 16 enumerated" (which
here equals the segment count, E8). Filing batches differ by cohort: 15 of the 16 rows
filed 2026-12-12T10:33:51Z-10:34:31Z (the pool-health cohort), git12 filed at
09:54:58Z (with git11's non-allocated SL-PLAN row) — so filing time does not determine
position (git12 filed ~40 min before the cohort and landed 9th).

| Pos (of 16) | Seat | Row id | Commit (M) | LANDED (B) | Offset (s) |
|---|---|---|---|---|---|
| 1 | git25 | t_2612121034093c29d4 | 2026-12-12T11:24:45Z | 2026-12-12T11:27:20Z | 155 |
| 2 | git26 | t_2612121034115a433a | 2026-12-12T11:24:50Z | 2026-12-12T11:27:22Z | 152 |
| 3 | git16 | t_261212103354c0ca30 | 2026-12-12T11:24:55Z | 2026-12-12T11:27:24Z | 149 |
| 4 | git38 | t_2612121034311f68ce | 2026-12-12T11:24:57Z | 2026-12-12T11:27:27Z | 150 |
| 5 | git22 | t_2612121034049f1c10 | 2026-12-12T11:25:00Z | 2026-12-12T11:27:29Z | 149 |
| 6 | git21 | t_261212103402a0ede5 | 2026-12-12T11:25:02Z | 2026-12-12T11:27:32Z | 150 |
| 7 | git17 | t_261212103356cbd682 | 2026-12-12T11:25:05Z | 2026-12-12T11:27:34Z | 149 |
| 8 | git24 | t_26121210340888ca06 | 2026-12-12T11:25:08Z | 2026-12-12T11:27:37Z | 149 |
| 9 | git12 | t_261212095458204f65 | 2026-12-12T11:25:11Z | 2026-12-12T11:27:40Z | 149 |
| — | (git11, not allocated) | t_261212095458c9afe1 | 2026-12-12T11:25:13Z | not in allocation | n/p |
| 10 | git28 | t_2612121034149e7551 | 2026-12-12T11:25:15Z | 2026-12-12T11:27:44Z | 149 |
| 11 | git20 | t_2612121034015c8531 | 2026-12-12T11:25:17Z | 2026-12-12T11:27:47Z | 150 |
| 12 | git13 | t_261212103351917d3d | 2026-12-12T11:25:19Z | 2026-12-12T11:27:49Z | 150 |
| 13 | git23 | t_261212103406e45bc2 | 2026-12-12T11:25:22Z | 2026-12-12T11:27:52Z | 150 |
| 14 | git18 | t_261212103357a6551d | 2026-12-12T11:25:24Z | 2026-12-12T11:27:55Z | 151 |
| 15 | git14 | t_261212103352b857a3 | 2026-12-12T11:25:26Z | 2026-12-12T11:27:57Z | 151 |
| **16** | **git30 (subject)** | **t_261212103418b6c5a3** | **2026-12-12T11:25:28Z** | **2026-12-12T11:28:00Z** | **152** |

Commit gaps (16 allocated, D): median 3 s, max 5 s. LANDED gaps (16 enumerated, D):
median 3 s, min 2 s, max 4 s — the flips were compressed into 40 s against a 43 s
commit spread, so offsets stay flat (one band 149-152 s after the head's 155 s)
because the span difference is only -3 s. The rule is the span difference, not a fixed
direction: at ~0 the offset is a lander base cadence (~150 s) independent of position,
and the last flip is no slower than the first.

Seat-tail line for git30 (commit tier M, hub tier B — each wave study audits the
previous row's landing, so labels offset by one; join by row id, never by wave label):

| Subject row | Landed commit (M) | Hub done (B) | commit->LANDED |
|---|---|---|---|
| t_26121203405700a6ce (file `studies/git30-wave29-landing-1212.md`) | `b08d92ba955b` 2026-12-12T04:24:48Z | 2026-12-12T04:27:27Z | 159 s |
| t_2612120430593333dc (file `studies/git30-wave32-landing-1212.md`) | `616c8241301d` 2026-12-12T05:40:54Z | 2026-12-12T05:44:17Z | 203 s |
| t_2612120549352223b6 (file `studies/git30-wave35-landing-1212.md`) | `8c88275df1c5` 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z | 239 s |
| t_261212065340b70543 (wave39 row) | NIC (mirror lag at the 07:54:52Z freeze) | 2026-12-12T07:14:20Z | not computable |
| **t_261212103418b6c5a3 (subject)** | **`39161636312c` 2026-12-12T11:25:28Z** | **2026-12-12T11:28:00Z** | **152 s** |

Commit times for the first three rows were re-measured this run; the hub seconds are
tier B quoted from the in-tree carriers. The tail moves with each wave's span
difference, never with seat speed.

## Findings

1. **The landing is identity-verified at THIS freeze — PASS-ID — and the subject
   file's frozen claims were true then and stale now (E2/E6/E10).** `3916163` exists on
   the HEAD line, names git30 + the subject row, adds exactly the subject file
   (227 insertions, 1 file), has parent `8179360f` (git14's row commit), is an ancestor
   of HEAD, its blob is identical at the commit and at HEAD (`75457b29d5f3`), exactly
   one commit touches the path, and the 16 allocated rows sit in one contiguous
   first-parent run. Byte-level squash equivalence to the agent branch is unverifiable
   (the branch ref is absent, E6) — claim content-level equivalence, never sha identity,
   exactly as the predecessor files ruled. The subject's own E5/E6 ("no in-repo commit
   under this row id", "READY->LANDED not computable, n=0") were written at its own
   freeze and are now superseded: wave39's ranked rule 1 (publish the wave39 landing
   commits) is discharged for wave174, and any reader quoting the subject file alone
   would misreport this landing as unverifiable.
2. **The subject's 152 s tail is lander base cadence at a ~0 s span difference, not
   seat latency (E9).** Offsets stay in a 149-155 s band across all 16 positions
   because the flip span (40 s) is only 3 s shorter than the commit span (43 s). The
   subject, last of the flips, carries 152 s — inside the band, not above it. The
   sibling seat's independent replay of the same wave (`studies/git38-wave174-landing-
   1212.md`, commit `2a0621a`) measures the same band and states the same rule; two
   seats, one conclusion. Quote the span difference before any offset; a pooled median
   (150 s) states nothing per row.
3. **READY->LANDED remains a bracket with a measured floor (E4/E5).** READY precedes
   the landed commit, so the leg is provably 152-3222 s for this row (D). The landed
   carrier's READY line names the branch and defers the sha to the row note — the
   form without a clock. This is the fifth consecutive git30 audit with no usable
   READY instant (wave32, wave35, wave38, wave39, this study); the claim/SEEN/mirror
   instants hide inside the same bracket, and any sentence of the form "SEEN at
   HH:MM:SS" for this row would invent data.
4. **First-try at brief level (E7).** The fill16 brief flags no FIX round for this row;
   the landed carrier holds one READY line and no FIX text. The brief's blocked-row
   notes concern git13/21/28 seats and the git15 todo row, not this row, and seat git30
   has no separate blocked row. Label it brief-level (B), never board-verified.
5. **filing->commit 3070 s is mid-band, not seat work (E1/E2).** The 15 pool-health
   cohort rows were filed 2026-12-12T10:33:51Z-10:34:31Z (40 s) and their filing->
   commit legs run 3026-3094 s; the subject's 3070 s sits inside that band. git12's
   5413 s belongs to the earlier 09:54:58Z cohort (shared with git11's non-allocated
   SL-PLAN row). Two filing cohorts landed in one flip wave, so filing order sets
   nothing: git12 filed ~40 min before the cohort and landed 9th.
6. **The fill16 row-commits land after the wave they audit (M).** Five sibling
   fill16 row commits (git17, git14, git26, git38, git25) are already ancestors of
   HEAD at this freeze, and this study row (filed 2026-12-12T11:38:14Z, 105 s after the
   probe) continues the pattern: the subject landed 11:28:00Z, its audit row was filed
   11:38:14Z. An audit of a wave is itself part of the next wave's commit run.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained, **C2**
replayability (a second reader derives the same legs), **C3** cost (5 = note habit
today), **C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Re-run the identity replay at the audit's own freeze and stamp NIC grades with their freeze second: a NIC verdict is a freeze stamp, not a verdict (the subject file's "no in-repo commit under this row id" was true at ~10:42Z and superseded at 13:41-13:53Z; wave39's rule 1 is discharged here)** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the span difference (flip span minus commit span) before any commit->LANDED offset: at ~0 (this wave: -3 s) offsets are flat (149-155 s) and position carries no information; the last flip is not slower than the first** | 5 | 5 | 5 | 5 | **20** |
| 3 | Publish the READY second with the LANDED note (or keep the bracket): five consecutive git30 audits have READY n/p, so READY->LANDED stays [152, 3222] s; one `READY <at>` field in the lander note makes latency an evidence-table row | 4 | 5 | 4 | 5 | 18 |
| 4 | Verify squash landings by git content (message seat/row + 1-file stat + parent + ancestor + blob at HEAD), noting when the agent branch ref is absent | 5 | 5 | 4 | 5 | 19 |
| 5 | Keep filing cohorts visible in any wave table: filing->commit 3070 s is mid-band (3026-3094 s) of one cohort, git12's 5413 s belongs to another; never rank rows by filing->commit inside one batch | 4 | 5 | 4 | 5 | 18 |
| 6 | Label first-try by level (brief allocation B + file content vs board notes); never upgrade B to fact | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 decides whether the
wave is auditable at all; rule 2 needs rule 1's replay to exist).**
DO THIS FIRST: before quoting any prior study's "NIC / not computable / absent" grade
about a wave, re-run the git replay at the current freeze and re-stamp the grade with
its second. For wave174 the commits were present at 13:41:37Z, so the landing is
PASS-ID and READY->LANDED has a measured 152 s floor; a reader trusting the subject
file's own freeze would report both as unverifiable. Rule 2 follows on the next wave
readout: quote the flip-minus-commit span difference before any offset (here -3 s ->
flat 149-155 s), never a bare pooled median.

## What would refute

- A hub note for `t_261212103418b6c5a3` with claim/SEEN/mirror/READY outside
  [2026-12-12T10:34:18Z, 2026-12-12T11:25:28Z] refutes E1/E2 as brackets.
- A subject LANDED note at any instant other than 2026-12-12T11:28:00Z refutes E3
  and the 152 s leg; the brief pins it and the flat offset band corroborates its shape.
- A preserved agent-branch commit for the subject row whose tree differs from blob
  `75457b29d5f3` refutes Finding 1's content-equivalence claim.
- A board FIX note for the subject row refutes Finding 4's brief-level first-try
  reading (E7 labelled B for exactly this reason).
- A commit between 2026-12-12T11:24:45Z and 11:25:28Z in the segment outside the 16
  allocated rows (or the git11 SL-PLAN row) would refute E8's segment reading.
- A span difference other than -3 s for this wave (recomputed from the 16 commits and
  16 flips) would refute Finding 2's "flat, not falling" reading.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | tool: git replay this run (subject resolve/ancestor/stat/parent/blob/path-log, segment window, 16-commit first-parent run, branch-ref absence, gap/median/offset arithmetic, seat-tail commit re-measurement) at HEAD `a963a122f71fda5170671d0d5bd1a6746c87bc08` | 2026-12-12 | `git log/show/rev-parse/rev-list/for-each-ref` outputs quoted in E2/E6/E8/E9/E10 | tool (60d) |
| S2 | tool: fill16 brief cohort list (16 LANDED seconds, wave window, probe, other-open-rows; tier B throughout) | 2026-12-12 | row `t_261212113814205b6e` (board-side, B) | tool (60d) |
| S3 | tool: landed subject file, this seat this row (cycle-168 wave audit; READY line defers sha; E5/E6 frozen before the landing) | 2026-12-12 | `studies/git30-pool-health-landing-wave-1212.md`, commit `39161636312c` | tool (60d) |
| S4 | tool: predecessor carrier for this seat (mirror-lag measurement, PARTIAL-NOTE/NIC grading, ranked rule 1 = publish the commits) | 2026-12-12 | `studies/git30-wave39-landing-1212.md` | tool (60d) |
| S5 | tool: predecessor carrier for this seat (PASS-ID blob method, order concordance) | 2026-12-12 | `studies/git30-wave38-landing-1212.md` | tool (60d) |
| S6 | tool: predecessor carrier for this seat (seat-tail precedent, label-offset pattern) | 2026-12-12 | `studies/git30-wave35-landing-1212.md` | tool (60d) |
| S7 | tool: sibling seat's independent replay of the same wave (span-difference rule, flat band) | 2026-12-12 | `studies/git38-wave174-landing-1212.md`, commit `2a0621a` | tool (60d) |
| S8 | tool: lander-mirror gate (proof set: newest READY, sha match, SEEN window, no later FIX) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) |
| S9 | method: three-sha / blob-equality verification form for landings | 2026-12-11 | `studies/evidence-sha-discipline-1210.md` | method (2y) |
| S10 | tool: study freshness checker (tool 60d / method 2y rule applied here) | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) |

10 dated sources; tool sources S1-S8 and S10 are within 60 days of 2026-12-12, method
source S9 within 2 years. Hub note seconds (claim/SEEN/mirror/READY) are NIC wherever
graded above; nothing hub-side was re-measured in this clone and no number above rests
on an invented timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave174-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave174-landing-1212.md` exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on READY).
- `git status` shows only this studies file added by this row (the pre-existing harness
  `opencode.json` edit predates this row and is not committed by it).

## READY

READY: branch `burst/t_261212113814205b6e`, sha on this commit (see row note; the
supervisor pushes). Only `studies/git30-wave174-landing-1212.md` added. CHECK output:
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave174-landing-1212.md`
= 83 >= 5 (the count includes this READY line's own date); freshness `python3
tools/study_freshness_check.py studies/git30-wave174-landing-1212.md` exit 0
(`dated=11 oldest=2026-12-09 reference=2026-12-12`, no STALE line); full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed in 65.05s`
(exit 0).

## FILES

- studies/git30-wave174-landing-1212.md (new; only file changed on this branch)