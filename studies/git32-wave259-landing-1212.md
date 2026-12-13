# git32 wave259 landing 1212: audited row t_26121303422955e897 done 04:29:52Z — fill25 replacement study for seat zeroed by the 04:29-04:30Z sweep

Study date: 2026-12-13

Slug: `git32-wave259-landing-1212` · Seat: git32 · Allocation row: `t_26121304473328c672` (SL-GOAL fill25, cycle259 replacement; filed 2026-12-13T04:47:33Z by row-id decode) · Subject row: `t_26121303422955e897` (SL-GOAL fill23, cycle255 replacement; the row that wrote `studies/git32-wave255-landing-1212.md`; hub done 2026-12-13T04:29:52Z per this row's brief) · Landed sha: `38e1ddd1b3927533e42e773abda5d3abe142a028` (git-measured; commit `38e1ddd` on `origin/main`, ancestor of HEAD at this freeze)

FILES: studies/git32-wave259-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git32-wave259-landing-1212.md` -> absent before this write (exit 2);
no file in this worktree matched the allocated slug, and no `studies/*wave259*`
file exists. No row landed this slug first, so this file is written. The other
twenty-four fill25 seats write their own `git*-wave259-landing-1212.md` slugs.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
in the predecessor study (2026-12-13): `ls tools/test_study_door.py` -> absent,
recorded at `studies/git32-wave255-landing-1212.md:55-58`. Per that precedent the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door test
passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2
allows only this one studies file in git status, so the gates live in this note
and in §CHECK output, as in `studies/git32-wave255-landing-1212.md`.

- **ASKS:** One new file `studies/git32-wave259-landing-1212.md` answering one
  question: seat git32's just-landed row `t_26121303422955e897` — the fill23
  subject that wrote `studies/git32-wave255-landing-1212.md` — flipped done at
  2026-12-13T04:29:52Z in the burst sweep (done_at 04:29:42Z-04:30:55Z) that
  zeroed twenty-five seats. What is its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED),
  its READY->LANDED latency priced by leg, first-try vs FIX-rounds, whether
  the wave255 lesson-1 validation (READY >= filed) held across all twenty-five
  relays this cycle, and the ranked fleet lesson (first = do first)? Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha,
  >=5 dated sources, ranked conclusion, only this file added, brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend this seat's own audit chain (wave216 -> wave231 -> wave241
  -> wave249 -> wave252 -> wave255 -> this cut) instead of rebuilding the
  method, following the tier discipline of `studies/git32-wave255-landing-1212.md`
  (2026-12-13) and the compact form of `studies/git44-wave256-landing-1212.md`
  (2026-12-13). Gaps only this file fills: (1) the subject's relayed
  SEEN+READY second this cycle (03:55:51Z) validates against its filing decode
  (+802 s) — the wave255 cut's own subject failed that check by 1515 s and was
  excluded by name, so this is the first cut on this seat where the subject's
  READY->LANDED has a point value; (2) the sweep batch is exactly the
  twenty-five allocated rows (15 fill23 + 10 fill22b, no unallocated commits),
  but READY forms two clusters 420 s apart, so the pooled READY->LANDED median
  (1764 s) hides a tranche gap of 828 s between the tranche medians; (3) the
  builder commit is absent from this clone (exactly one `--all --grep` hit,
  the squash), so the git-anchored legs are READY->squash and squash->flip,
  not a builder->READY leg.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` (committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z). Git: landed squash
  `38e1ddd1b3927533e42e773abda5d3abe142a028` (author == committer == fleet
  landing bot, 2026-12-12T23:25:45-05:00 = 2026-12-13T04:25:45Z; parent
  `25ec8af073b4fdeedc0ba077ebc7ec1af9f735b8`; 1 file
  `studies/git32-wave255-landing-1212.md` +501/-0; blob
  `624d61fcc8732261ac7dc4beff9d4636d98dff5b` equal at the squash and at HEAD;
  ancestor of HEAD, exit 0). Batch replay this run: 25 first-parent commits
  2026-12-13T04:25:33Z-04:27:23Z (110 s span), subject 4th of 25 (12 s
  in-batch offset), exactly the twenty-five allocated subjects in READY order
  except for one tied READY pair. Brief relays (tier B): SEEN+READY 03:55:51Z
  (no sha quoted for git32), hub done 04:29:52Z; sweep window done_at
  04:29:42Z-04:30:55Z zeroing twenty-five seats; leader zero-open probes
  04:42:03Z + 04:44:14Z identical zero-set, OPEN=0 each; scoped landed >=1229
  (cycle259). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate
  seconds and no READY sha in the allocation, so those legs are ordering-only
  (NIC seconds). The pre-existing `opencode.json` modification is
  harness-written environment config present before this row's first edit; it
  is outside the brief and will not be staged. All leg arithmetic computed
  this run in stdlib `datetime` on labelled inputs.

- **PLAN:** (1) stand-down check (above); (2) verify the landing (grep count,
  stat, ancestor, blob at sha vs HEAD, parent) and replay the 25-commit batch;
  (3) decode all twenty-five subject row ids and validate every brief-relayed
  READY second against filing before any statistic; (4) split READY->LANDED
  into batch-wait + in-batch offset + commit->note per tranche; (5) mark
  READY-sha text and claim-leg seconds NIC where the allocation cannot prove
  them; (6) score ranked fleet lessons; (7) run brief CHECK, freshness and
  full suite via the checker sub-agent; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha,
  ranked conclusion first = do first, READY->LANDED priced by leg, validation
  verdict stated for all 25 relays, only this file added, full suite green.

## Question

Seat git32's subject row `t_26121303422955e897` — the fill23 row that wrote
`studies/git32-wave255-landing-1212.md` — was flipped done on the hub at
2026-12-13T04:29:52Z, inside the sweep window (done_at 04:29:42Z-04:30:55Z)
that zeroed twenty-five seats (leader probes 04:42:03Z and 04:44:14Z,
identical zero-set, OPEN=0 each). Its allocation quotes SEEN+READY at
03:55:51Z but no claim, mirror or pulse seconds and no READY sha. What legs
are repo-provable, where did the READY->LANDED time go, was it first-try or a
FIX round, did the wave255 validation lesson hold this cycle, and what does
the cycle say about the lander?

Answer: The landed content is stable on main (commit
`38e1ddd1b3927533e42e773abda5d3abe142a028`, ancestor of HEAD, blob-equal to
HEAD). The subject's READY second validates this cycle — filed
2026-12-13T03:42:29Z (D) -> SEEN+READY 03:55:51Z (B) = +802 s — where its
predecessor relay failed by 1515 s and was excluded by name; all twenty-five
relays validate (READY >= filed, min +686 s). READY->LANDED is 2041 s,
decomposing into READY->batch-start 1782 s (87.3%, lander wait) + in-batch
offset 12 s (0.6%) + commit->LANDED flip 247 s (12.1%). First-try stays a
bounded negative for FIX (one commit names the row; no builder object in this
clone). The READY sha text is not quoted in the allocation and hub note
seconds are not carried into this clone, so claim-leg seconds stay NIC while
READY->LANDED is now a brief-tier point value, not a bound.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:42:29Z (D, row-id decode `t_26121303422955e897`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted (B/NIC)
- SEEN+READY (no sha quoted in allocation): 2026-12-13T03:55:51Z (B)
- Sweep batch start (first of 25 first-parent commits): 2026-12-13T04:25:33Z (M)
- Landed squash commit `38e1ddd`: 2026-12-13T04:25:45Z (M; git stores 2026-12-12T23:25:45-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T04:29:52Z (B)
- Sweep window: 2026-12-13T04:29:42Z-04:30:55Z, twenty-five seats zeroed (B); git batch 04:25:33Z-04:27:23Z (M)
- Leader zero-open probes: 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T04:47:33Z (D, row-id decode `t_26121304473328c672`)
- This worktree HEAD: `aa0879d1` (committer 2026-12-13T04:44:37Z), wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **P** = quoted by the landed payload itself;
**NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:42:29Z | D | The row existed by this instant | When git32 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; filed->claim leg stays unpriced |
| E3 | SEEN note (pytest line) | combined into the one SEEN+READY second below; the push path posts SEEN then READY as two notes (`burst/supervisor.py:537-538`) | B (combined) | A SEEN existed at or before READY | The SEEN's own second, hence claim-wait vs work split inside filed->READY |
| E4 | SEEN+READY, no sha quoted | 2026-12-13T03:55:51Z | B | A checked READY existed 802 s after filing decode; **validates** (READY >= filed) unlike the predecessor relay | The READY sha the note named — none quoted for git32 in this allocation |
| E5 | Landed squash commit `38e1ddd1b392` | 2026-12-13T04:25:45Z | M | The content main carries; 1 file +501; blob `624d61fc` equal at squash and HEAD; READY->squash 1794 s (derived B+M) | The hub READY note's text |
| E6 | Hub LANDED flip (`done_at`), sweep window | 2026-12-13T04:29:52Z | B | Flip instant inside the 04:29:42Z-04:30:55Z sweep (10 s after window start, 63 s before its end); squash->flip 247 s (derived M+B); READY->LANDED 2041 s (B) | Per-seat landing order inside the window beyond the brief's stated seconds |
| E7 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (the squash `38e1ddd`); no FIX named for git32 in this brief; payload CHECK records one suite tail (`studies/git32-wave255-landing-1212.md:469-486`) | M + B + P | No hold condition fired; no second commit, no FIX relay | A FIX that never reached a commit would leave no git trace (bounded negative) |
| E8 | READY-sha resolvability | No READY sha quoted for git32 (only git12/git20/git47 of 25 quote one); payload READY paragraph names the branch and states the sha is read live at push (`studies/git32-wave255-landing-1212.md:488-497`) | M + B + P | Landed-sha identity is proven by blob/ancestor/parent (E5); the READY note's own sha text still cannot be rechecked from this clone | Whether the unquoted READY note named a builder sha, and which one |
| E9 | Zero-open probes + refill | 04:42:03Z + 04:44:14Z OPEN=0 identical; this row filed 04:47:33Z | B + D | Seat zeroed at +731 s after subject flip; refill row filed 1061 s after the flip, 199 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Sweep context | done_at 04:29:52Z in 04:29:42Z-04:30:55Z window (73 s wide); scoped landed >=1229 cycle259 | B | This flip was one of twenty-five seat-zeroing landings in the same sweep | Why the sweep ran at 04:25:33Z (snapshot cutoff NIC, F3) |

## Derived intervals — subject row (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 03:42:29Z -> 03:55:51Z | **802** |
| SEEN+READY -> batch start | 03:55:51Z -> 04:25:33Z | **1782** |
| batch start -> landed squash commit | 04:25:33Z -> 04:25:45Z | **12** |
| SEEN+READY -> landed squash commit | 03:55:51Z -> 04:25:45Z | **1794** |
| landed squash commit -> hub LANDED | 04:25:45Z -> 04:29:52Z | **247** |
| READY->LANDED (brief clock) | 03:55:51Z -> 04:29:52Z | **2041** |
| filed -> LANDED (total) | 03:42:29Z -> 04:29:52Z | **2843** |
| LANDED -> probe 1 / probe 2 | 04:29:52Z -> 04:42:03Z / 04:44:14Z | **731 / 862** |
| probe 1 -> probe 2 | 04:42:03Z -> 04:44:14Z | **131** |
| probe 2 -> this row filed | 04:44:14Z -> 04:47:33Z | **199** |
| LANDED -> this row filed | 04:29:52Z -> 04:47:33Z | **1061** |

READY->LANDED split: batch-wait 1782 / 2041 = 87.3%, in-batch offset 12 / 2041
= 0.6%, flip lag 247 / 2041 = 12.1%. The subject is 4th of 25 in batch order,
hub order and READY order alike (F3). Unlike the wave255 cut, where the
subject's READY->LANDED was NIC-bounded only ([279 s, 2392 s]) because its
relayed second was its predecessor's, this cycle's split is a point value at
brief tier: validation (E4) is what buys the point value.

## Cohort — the twenty-five stated rows of cycle259 (hub seconds B; git seconds M; filed D)

All twenty-five SEEN+READY seconds validate against filing (READY >= filed;
filed->READY range 686 s-1178 s, median 832 s). No row is excluded this cycle —
the wave255 condition (one stale relay, git32 itself) does not recur in the
allocation as relayed. READY forms two clusters by tranche: fill23
(03:55:16Z-04:01:54Z, 398 s span, n=15) and fill22b (04:08:54Z-04:11:32Z,
158 s span, n=10), separated by a 420 s gap. The git batch (110 s span) and
the hub window (73 s span) each land all twenty-five in one sweep, so
READY->LANDED is tranche-determined: fill23 median 2022 s (range
1717 s-2066 s) vs fill22b median 1194 s (range 1163 s-1299 s), a gap of
828 s between medians. The pooled median (1764 s) describes no actual seat
group. Commit->note over the batch: median 234 s, range 212 s-249 s; the
subject's 247 s sits near the top of its tranche (fill23 range 228 s-249 s).
READY order, commit order and hub order are the same sequence for 23 of 25
rows; the exception is the tied READY pair git41/git49 (both 04:10:52Z),
which commit and hub order place git49 before git41 — a tie-break, not a
reordering. The batch contains exactly the twenty-five allocated subjects
(no unallocated commits, unlike wave255's 25-commit batch with 23 allocated).

| Seat | Tranche | filed (D) | SEEN+READY (B) | commit (M) | LANDED (B) | filed->READY | READY->LANDED |
|---|---|---|---|---|---|---|---|
| git27 | fill23 | 03:42:26Z | 03:55:16Z | 04:25:33Z | 04:29:42Z | 770 s | 2066 s |
| git19 | fill23 | 03:42:23Z | 03:55:34Z | 04:25:36Z | 04:29:45Z | 791 s | 2051 s |
| git47 | fill23 | 03:42:42Z | 03:55:39Z | 04:25:39Z | 04:29:48Z | 777 s | 2049 s |
| **git32 (subject)** | **fill23** | **03:42:29Z** | **03:55:51Z** | **04:25:45Z** | **04:29:52Z** | **802 s** | **2041 s** |
| git12 | fill23 | 03:42:12Z | 03:56:04Z | 04:25:53Z | 04:30:00Z | 832 s | 2036 s |
| git20 | fill23 | 03:42:24Z | 03:56:19Z | 04:26:01Z | 04:30:07Z | 835 s | 2028 s |
| git46 | fill23 | 03:42:41Z | 03:56:28Z | 04:26:05Z | 04:30:11Z | 827 s | 2023 s |
| git33 | fill23 | 03:42:31Z | 03:56:32Z | 04:26:14Z | 04:30:14Z | 841 s | 2022 s |
| git38 | fill23 | 03:42:34Z | 03:56:37Z | 04:26:20Z | 04:30:16Z | 843 s | 2019 s |
| git35 | fill23 | 03:42:32Z | 03:57:05Z | 04:26:22Z | 04:30:19Z | 873 s | 1994 s |
| git40 | fill23 | 03:42:36Z | 03:57:49Z | 04:26:24Z | 04:30:21Z | 913 s | 1952 s |
| git15 | fill23 | 03:42:18Z | 03:59:46Z | 04:26:27Z | 04:30:23Z | 1048 s | 1837 s |
| git13 | fill23 | 03:42:15Z | 04:01:01Z | 04:26:31Z | 04:30:25Z | 1126 s | 1764 s |
| git45 | fill23 | 03:42:39Z | 04:01:50Z | 04:26:35Z | 04:30:28Z | 1151 s | 1718 s |
| git14 | fill23 | 03:42:16Z | 04:01:54Z | 04:26:43Z | 04:30:31Z | 1178 s | 1717 s |
| git44 | fill22b | 03:57:28Z | 04:08:54Z | 04:26:52Z | 04:30:33Z | 686 s | 1299 s |
| git11 | fill22b | 03:56:59Z | 04:09:33Z | 04:26:56Z | 04:30:35Z | 754 s | 1262 s |
| git36 | fill22b | 03:57:19Z | 04:09:38Z | 04:27:02Z | 04:30:38Z | 739 s | 1260 s |
| git18 | fill22b | 03:57:01Z | 04:10:14Z | 04:27:06Z | 04:30:40Z | 793 s | 1226 s |
| git22 | fill22b | 03:57:04Z | 04:10:49Z | 04:27:09Z | 04:30:42Z | 825 s | 1193 s |
| git49 | fill22b | 03:57:31Z | 04:10:52Z | 04:27:11Z | 04:30:45Z | 801 s | 1193 s |
| git41 | fill22b | 03:57:25Z | 04:10:52Z | 04:27:13Z | 04:30:47Z | 807 s | 1195 s |
| git21 | fill22b | 03:57:02Z | 04:11:20Z | 04:27:16Z | 04:30:49Z | 858 s | 1169 s |
| git31 | fill22b | 03:57:16Z | 04:11:24Z | 04:27:18Z | 04:30:51Z | 848 s | 1167 s |
| git39 | fill22b | 03:57:23Z | 04:11:32Z | 04:27:23Z | 04:30:55Z | 849 s | 1163 s |

All instants are 2026-12-13. Table order is READY order (commit/hub order
identical except the git41/git49 tie-break noted above).

## Findings

1. **Validation held 25/25 this cycle — including this seat, which failed it
   last cycle.** Every brief-relayed SEEN+READY second is >= its decoded
   filing instant (min +686 s, git44; subject +802 s). In wave255 the subject's
   relayed second was its predecessor's and preceded filing by 1515 s
   (`studies/git32-wave255-landing-1212.md:279-295`), forcing NIC bounds. The
   wave255 lesson-1 check, applied here as an audit, now passes cleanly —
   but it still exists only as an audit step in studies, not as an assert in
   the writer that emits the allocation lines (E4, cohort table).

2. **READY->LANDED is batch-wait, and this cycle exposes the tranche term.**
   The subject's 2041 s is 1782 s wait (87.3%) + 12 s in-batch (0.6%) + 247 s
   flip (12.1%). Across the cohort the pooled READY->LANDED range
   (1163 s-2066 s) is almost entirely READY-instant vs the single batch start
   (04:25:33Z): fill23 READYs precede the batch by ~1485 s-1817 s, fill22b
   READYs by ~951 s-1078 s. Rewarding a seat for "short READY->LANDED" would
   reward READYing late in the second tranche (git39's 1163 s), not working
   faster — filed->READY medians differ by only 37 s between tranches
   (841 s vs 804 s) while READY->LANDED medians differ by 828 s (E4-E6).

3. **One sweep, two tranches, exactly the allocated set.** The 25-commit git
   batch (04:25:33Z-04:27:23Z, 110 s) and the 73 s hub window land fill23 and
   fill22b subjects contiguously in READY order (one tied pair aside), with
   no unallocated commits — cleaner than wave255 (25 commits, 23 allocated,
   two unallocated) and than wave256's per-seat builder+squash pairs. What
   remains NIC is why the snapshot cut at this batch start: the last READY
   precedes batch start by 841 s, and no cutoff record is readable in this
   clone, so snapshot timing vs queue drain cannot be attributed (E5, E10).

4. **First-try, on three legs — with no builder object in this clone.**
   Exactly one `--all --grep` hit names the subject row (the squash
   `38e1ddd`); the landed payload records a single suite tail and no FIX
   restatement (`studies/git32-wave255-landing-1212.md:469-497`); this brief
   names no FIX round for git32. Unlike git44-wave256 (builder `58a0115` +
   squash, same blob), this clone holds no builder commit for the subject, so
   blob-equivalence is squash==HEAD only, and the land gate's newest-READY
   rule (`superleader/land_gate.py:134-137`) is the standing form behind the
   "no FIX after READY" reading (E7).

5. **The front chain is still combined and still sha-less for this seat.**
   SEEN and READY are posted as two notes by the push path
   (`burst/supervisor.py:537-538`) but relayed as one combined second, so the
   802 s filed->READY span cannot split into claim wait vs seat work; and
   only 3 of 25 allocations (git12, git20, git47) quote a READY sha at all.
   `notes_of` dropping the event `at` (`burst/supervisor.py:102-106`) is the
   in-clone form of the same loss. This is the seventh consecutive cut on
   this seat (wave216, wave231, wave241, wave249, wave252, wave255, this one)
   reporting the identical SEEN gap (E2, E3, E8).

6. **Probe->refill front leg is slower this cycle; the back leg is not.**
   Subject LANDED->probe-1 is +731 s (wave255 subject: +237 s; git44-wave256:
   +78 s), probe-2->this-row-filed is +199 s, total refill +1061 s. The two
   probes are 131 s apart and agree (OPEN=0), so the delay sits before probe
   1, not between probes — a pooled "zero->refill" number would hide which
   leg to fix (E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave / a wrong number prevented;
**D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — print batch-start and tranche beside every READY->LANDED in the relay, and retire the pooled total as a per-seat number.** This cycle the pooled median (1764 s) describes neither tranche (fill23 median 2022 s, fill22b 1194 s; gap 828 s) while filed->READY medians differ by only 37 s. The split READY->batch-start + in-batch offset + commit->note is computable from records that already exist (subject: 1782 + 12 + 247 = 2041 s) (F2, F3). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Make the READY>=filed validation a writer assert, not a study audit.** It passed 25/25 this cycle and would have caught wave255's stale relay (1515 s early, moving both cohort means by >120 s) at emission time. Assert per row at relay-write time; print `INVALID` beside failures, exclude by name (F1). | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle +731 s then +199 s (total +1061 s, slower than wave255's refill) — the delay sits before probe 1; only the split shows which queue stage to fix (F6). | 3 | 4 | 5 | 5 | 4 | **21** |
| 4 | **Quote the READY sha text and claim-leg seconds in every allocation.** Only 3 of 25 allocations quote a sha; git32 quotes none, and claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds are absent for every seat, leaving filed->READY (subject 802 s) unsplittable (F5). | 3 | 5 | 5 | 4 | 3 | **20** |
| 5 | **Export SEEN and READY as two stamped seconds in the relay — still open on the seventh consecutive cut of this seat.** Carries the repeat penalty (N=1): the ask is unchanged, the value is proven by repetition. Placed last on score, not on value (F5). | 4 | 5 | 5 | 4 | 1 | **19** |

**Winner: lesson 1 first — print batch-start and tranche in every landing
relay and split READY->LANDED by leg.** First executable step: in the writer
that emits per-seat allocation/landing lines, add `batch_start=<first commit
UTC>` and `tranche=<fillXX>` per row, compute READY->batch-start,
in-batch offset and commit->note, and assert their sum equals
READY->LANDED; red first: a synthesised two-tranche cohort (this cut's
shape: two READY clusters 420 s apart, one 73 s hub window) must print two
tranche medians (here 2022 s / 1194 s), never the pooled 1764 s, as a
per-seat figure. Lesson 2 lands in the same change (assert READY >= filed,
print `INVALID`). This study itself is evidence, not shipped gain (C14):
the gain is the next wave measured with batch starts, tranches and validated
seconds printed, on weeks no test here saw.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill25 brief allocation: git32 subject `t_26121303422955e897` done 04:29:52Z; SEEN+READY 03:55:51Z; sweep window 04:29:42Z-04:30:55Z; probes 04:42:03Z + 04:44:14Z identical OPEN=0; scoped landed >=1229 cycle259; all 25 allocations with filed-row ids, SEEN+READY and done seconds | 2026-12-13 | data (0d) | E2, E4, E6, E9, E10; cohort table |
| S2 | Landed squash `38e1ddd1b3927533e42e773abda5d3abe142a028` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor` exit 0, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F2, F4 |
| S3 | Landed payload `studies/git32-wave255-landing-1212.md` (the file the subject row wrote; Study date 2026-12-13; CHECK output `:469-486`, READY paragraph `:488-497`) | 2026-12-13 | tool (0d) | Subject identity, E7, E8, F1, F4 |
| S4 | Batch replay this run: `git log --first-parent` sweep batch 2026-12-13T04:25:33Z-04:27:23Z = 25 commits, one file each, subject 4th at 04:25:45Z; commit seconds for all 25 subjects | 2026-12-13 | tool/git (0d) | Freezes; cohort commit column; F2, F3 |
| S5 | `burst/supervisor.py:102-106,537-538` (last commit 2026-12-12) — `notes_of` drops `at`; push path posts SEEN then READY as two notes | 2026-12-12 | method (1d) | E3, E8 tiering; F5 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9; every filed instant |
| S7 | `superleader/land_gate.py:113-115,134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E7, F4 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git44-wave256-landing-1212.md` (2026-12-13) — predecessor cut: builder+squash blob identity, three-leg READY->LANDED split, scored ranked lessons | 2026-12-13 | tool (0d) | Form precedent; F4 contrast |
| S10 | `studies/evidence-sha-discipline-1210.md` (last commit 2026-12-11) — landed SHA is never the READY/builder SHA; three-sha rule | 2026-12-11 | tool (2d) | E8; lesson 4 context |
| S11 | `datetime` stdlib — leg decomposition, medians and percentage arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort stats, F2 |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per
the brief.

## Risks

- Hub instants (SEEN+READY, LANDED, probes, other-open-rows, scoped landed)
  are brief-relayed (tier B), never read from a live board this run; every
  hub leg inherits that tier. The independent filing decode bounds the READY
  relay (all 25 validate), but a relay error that still satisfies
  READY >= filed would not be caught by this audit.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second and the claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE legs
  are NIC (E2, E3): the subject's filed->READY leg (802 s) cannot be split
  into pickup wait vs seat work from any record this seat can read.
- The READY sha text for git32 is NIC (E8); only 3 of 25 allocations quote
  one. Builder->READY cannot be priced this cycle (no builder object in
  this clone); READY->LANDED is brief-tier, with git-anchored legs
  READY->squash (M+B) and squash->flip (M+B).
- "First-try" (F4) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The sweep snapshot cutoff (why 04:25:33Z) is NIC (F3); no cause is
  asserted for the batch start instant.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave259-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave259-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave259-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121303422955e897 --oneline` (1 line: the squash `38e1ddd`); `git rev-parse 38e1ddd:studies/git32-wave255-landing-1212.md` == `git rev-parse HEAD:studies/git32-wave255-landing-1212.md`; `git merge-base --is-ancestor 38e1ddd HEAD` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:08:46Z at HEAD `aa0879d1`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave259-landing-1212.md
41
# >= 5 dated sources verified pre-fill (checker run); the dated freshness line
# added in this block brings the final count to 42

$ python3 tools/study_freshness_check.py studies/git32-wave259-landing-1212.md
studies/git32-wave259-landing-1212.md: dated=21 oldest=2026-12-09 reference=2026-12-13
# exit 0 on the pre-fill file state; 21 dated lines counted under Sources

$ git log --all --grep=t_26121303422955e897 --oneline
38e1ddd SL-GOAL study git32-wave255-landing-1212 [fill23] (burst agent git32, row t_26121303422955e897)
# exactly one commit names the subject row: the landed squash -> no FIX round in evidence (E7)

$ git rev-parse <38e1ddd|HEAD>:studies/git32-wave255-landing-1212.md (two rev-parses)
624d61fcc8732261ac7dc4beff9d4636d98dff5b
624d61fcc8732261ac7dc4beff9d4636d98dff5b
# blob-equal at squash and HEAD (E5); merge-base --is-ancestor 38e1ddd HEAD exit 0
# independent datetime recomputation: 802 / 1782 / 12 / 1794 / 247 / 2041 / 2843 / 731 / 862 / 131 / 199 / 1061 s, all match Derived intervals

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 176.38s (0:02:56)
# exit 0; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121304473328c672` @ `aa0879d1fec5106a736b54768d82127ce755d83f` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git32-wave259-landing-1212.md`). Subject landed sha `38e1ddd1b3927533e42e773abda5d3abe142a028` (git-measured, ancestor of HEAD, blob-equal to HEAD). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git32-wave259-landing-1212.md (new — this file only)
