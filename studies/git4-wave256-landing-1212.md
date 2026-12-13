# git4 wave256 landing 1212: audited row t_2612130316211fa328 done 03:50:09Z — fill22b replacement study for seat zeroed by the 03:48-03:50Z sweep

Study date: 2026-12-13

Slug: `git4-wave256-landing-1212` · Seat: git4 · Allocation row: `t_2612130356560b5439` (SL-GOAL fill22b, cycle256 replacement; filed 2026-12-13T03:56:56Z by row-id decode) · Subject row: `t_2612130316211fa328` (SL-PLAN round 40, areas E F; payload two `docs/next_rows/` briefs at landed squash `c4dedcc02c0c04edb59cb86caf07a286a3a16fb8`; hub done 2026-12-13T03:50:09Z per this row's brief allocation) · Landed sha: `c4dedcc02c0c04edb59cb86caf07a286a3a16fb8` (git-measured this run; ancestor of HEAD and of `main` at this freeze)

FILES: studies/git4-wave256-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`ls studies/git4-wave256-landing-1212.md` -> absent before this write (exit 2).
No row landed this slug first, so this file is written. The twenty-one sibling
wave256 studies (`studies/git*-wave256-landing-1212.md` for other seats) are
different slugs and are sources here, not stand-downs.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence
recorded at `studies/git44-wave256-landing-1212.md:17`. Per that precedent the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door test
passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2
allows only this one studies file in git status, so the gates live in this note
and in §CHECK output, as in `studies/git44-wave256-landing-1212.md:17`. This row
adds no code, so the brief CHECK grep is the red/green test: red = file absent
(above), green = count >= 5 with the evidence table present.

- **ASKS:** One new file `studies/git4-wave256-landing-1212.md` auditing seat
  git4's just-landed row `t_2612130316211fa328` (SL-PLAN round 40, done
  03:50:09Z, zeroing the seat in the 03:48-03:50Z sweep; leader probes
  03:51:09Z + 03:54:02Z OPEN=0): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated
  sources + ranked fleet lesson (first = do first). Done-when: stand-down
  measured; evidence table with row ids + timestamps + LANDED sha; only this
  file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze
  block, blob/ancestor proofs and scored ranked lessons come from
  `studies/git44-wave256-landing-1212.md` (2026-12-13, same sweep) and this
  seat's `studies/git4-wave246-landing-1212.md` (2026-12-13). The gaps only
  this file fills: (1) git4 is the anomaly seat of the twenty-two — the only
  SL-PLAN (non-study) payload and the only allocation line relaying no
  SEEN/READY second at all (`studies/git41-wave256-landing-1212.md:163-170`,
  `studies/git39-wave256-landing-1212.md` F1), so SEEN and READY legs are NIC
  here, not point values; (2) its payload carries no CHECK/READY stanza — the
  two `docs/next_rows/` briefs name a future row's `python3 -m pytest -q`,
  not this row's result — so the payload cannot bound READY the way study
  payloads do; (3) the payload files were already removed by the feeder
  (`b921d1c`, 2026-12-13T04:17:20Z) before this audit, so the audit must read
  them at the squash sha, never at HEAD.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` (committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z), wall freeze `date -u`
  2026-12-13T05:04:41Z. Git: landed squash
  `c4dedcc02c0c04edb59cb86caf07a286a3a16fb8` (author == committer == landing
  bot, 2026-12-12T22:46:56-05:00 = 2026-12-13T03:46:56Z; parent
  `4697ed753ee4232b7acd443dc3ff75112c297a23`; 2 files +30/-0:
  `docs/next_rows/E-c6-finish-line-endpoint.md` and
  `docs/next_rows/F-c13-one-goal-one-source.md`, 15 lines each at
  `c4dedcc`); ancestor of HEAD and of `main`; exactly one commit in `--all`
  names the subject row id in this clone; no `burst/t_2612130316211fa328` ref
  survives (`git for-each-ref` grep -> none). Sibling-reported (tier M in its
  clone, NIC here): builder commit 2026-12-13T03:20:01Z
  (`studies/git41-wave256-landing-1212.md:167`) — a builder-commit second is
  not a READY second and is never substituted. Brief relays (tier B): hub
  done 03:50:09Z; sweep window 03:48:50Z-03:50:09Z; probes 03:51:09Z +
  03:54:02Z identical zero-set, OPEN=0 each; scoped landed >=1192 (cycle256).
  No claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN or READY second/sha is
  quoted for this row in the allocation. The pre-existing `opencode.json`
  modification is harness-written environment config present before this
  row's first edit; it is outside the brief and will not be staged.

- **PLAN:** (1) stand-down check (above); (2) replay the subject squash
  (resolve, parent, stat, payload read at the sha, ancestor checks,
  single-commit negative for FIX, sibling builder-commit claim labelled);
  (3) decode both row ids and compute every leg with stdlib `datetime`,
  bounding READY->LANDED from filed and from the sibling builder second
  instead of inventing a READY point; (4) price the sweep position (last of
  the 24-commit segment, last flip) and the feeder-removal lifecycle;
  (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness
  tool and the full suite (checker sub-agent); (7) commit only this file by
  explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED bounded and labelled (not pointed); ranked conclusion
  first = do first; only this file added; full suite green.

## Question

Seat git4's subject row `t_2612130316211fa328` — SL-PLAN round 40 (areas E F),
whose payload is two `docs/next_rows/` planning briefs — was flipped done on
the hub at 2026-12-13T03:50:09Z, the last flip of the sweep window
(03:48:50Z-03:50:09Z) that zeroed twenty-two seats (leader probes 03:51:09Z
and 03:54:02Z, identical zero-set, OPEN=0 each). Unlike twenty-one sibling
lines, its allocation quotes no SEEN/READY second and no READY sha. What is
its note chain, what is its READY->LANDED latency, was it first-try or a FIX
round, and what does the cycle say about the lander?

Answer: The landed content is stable on `main` (commit
`c4dedcc02c0c04edb59cb86caf07a286a3a16fb8`, ancestor of HEAD and of `main`;
2 files, +30). READY->LANDED is **not a point value for this row** — no
READY second exists in the allocation or the clone — but it is a labelled
bracket **[193, 2028] s** from this clone's clocks (floor: squash->hub
193 s; ceiling: filed-decode -> hub done 2028 s), tightening to
**[193, 1808] s** only if the sibling-reported builder commit
2026-12-13T03:20:01Z (`studies/git41-wave256-landing-1212.md:167`) is
accepted as the READY lower anchor — it is marked sibling-reported wherever
used, never as a measured READY. First-try holds only as a bounded negative
for FIX (exactly one `--all` commit names the row here; no FIX in the brief
chain). Git4 landed last in both orders: last squash of the 24-commit
segment `6d0fb38f..c4dedcc0` and last hub flip of the allocated twenty-two —
its 193 s lag is segment-end position, not seat speed.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:16:21Z (D, row-id decode `t_2612130316211fa328`)
- Builder commit: 2026-12-13T03:20:01Z (sibling-reported M, `studies/git41-wave256-landing-1212.md:167`; ref absent in this clone — NIC here, never a READY second)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN note -> READY note: no seconds, no byline, no sha quoted for this row in the allocation (B ordering only, NIC seconds)
- Landed squash commit `c4dedcc0`: 2026-12-13T03:46:56Z (M; git stores 2026-12-12T22:46:56-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T03:50:09Z (B)
- Sweep window: 2026-12-13T03:48:50Z-03:50:09Z, twenty-two seats zeroed (B); allocated first/last flips 03:48:52Z / 03:50:09Z
- Leader zero-open probes: 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z, identical zero-set, OPEN=0 each (B)
- Feeder removal of payload: commit `b921d1c79506f950f380c9e3154b9e717bceafb6` at 2026-12-13T04:17:20Z (M)
- This study row filed: 2026-12-13T03:56:56Z (D, row-id decode `t_2612130356560b5439`)
- This worktree HEAD: `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 2026-12-13T04:44:37Z); wall freeze 2026-12-13T05:04:41Z by `date -u` at stand-down

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **NIC** = not in this clone / not quoted, named and
never filled. Sibling-reported seconds stay labelled as such.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:16:21Z | D | The row existed by this instant | When git4 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | no seconds quoted; no opening class named for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Any claim, mirror or pulse instant; filed->build leg stays unpriced beyond E1/E5 |
| E3 | SEEN pytest line | no SEEN second or text quoted for git4 (sole none-line of the 22); payload carries no pytest result — its briefs' CHECK lines instruct a future row to run `python3 -m pytest -q`; supervisor writes SEEN then READY on green (`burst/supervisor.py:537-538`) | B/NIC + M (code form) | The writer's form only: a green check precedes READY in code order | That this row's SEEN note existed with any particular text/second; no suite count for this row is carried anywhere in the clone |
| E4 | READY at/by/sha | none relayed; payload has no READY stanza (non-study row, `studies/git48-wave256-landing-1212.md` payload table; `studies/git39-wave256-landing-1212.md:295-298`) | B/NIC | READY->LANDED cannot be quoted as a point for this row; bounded in E8 | READY instant, byline, or sha text |
| E5 | Builder commit (sibling-reported) | 2026-12-13T03:20:01Z | sibling-M / NIC here | A build existed 220 s after filing decode (sibling clone claim, `studies/git41-wave256-landing-1212.md:167`); if accepted, tightens E8's ceiling to 1808 s | Anything in this clone: `git log --all --grep=t_2612130316211fa328` returns only the squash; no builder ref survives here; builder->squash blob equivalence is NIC here |
| E6 | Landed squash commit `c4dedcc0` | 2026-12-13T03:46:56Z; parent `4697ed75` (git11); 2 files +30/-0 (`docs/next_rows/E-c6-finish-line-endpoint.md`, `docs/next_rows/F-c13-one-goal-one-source.md`, 15 lines each, read at the sha); author == committer == landing bot; ancestor of HEAD and of `main` | M | The content `main` carries; last commit of the 24-commit segment | The hub READY/LANDED notes' text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T03:50:09Z; commit->flip 193 s (derived M+B); last allocated flip of the sweep | B | Flip instant at window end; squash->done floor for E8 | Per-seat READY->LANDED point value |
| E8 | READY->LANDED latency | bracket **[193, 2028] s** in this clone's clocks; **[193, 1808] s** with the sibling-reported builder second (E5) accepted as lower anchor | D/M+B (derived) | A labelled bound, never a point: READY is after filing (E1) and — under the land-gate order, newest READY decides before landing (`superleader/land_gate.py:110-137`) — no later than the squash; floor is E7's 193 s | A point value; substituting E5's builder second for READY (would invent 1808 s as a point) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130316211fa328` = exactly 1 commit (the squash) in this clone; no FIX in brief chain | M + B | Bounded negative: no FIX round after READY is evidenced at row level (gate holds on post-READY FIX, `superleader/land_gate.py:134-137`) | A hub FIX note with no git trace; builder-round count (E5 is NIC here) |
| E10 | Payload lifecycle (feeder) | feeder commit `b921d1c` 2026-12-13T04:17:20Z removes both payload files (15 lines each, 230 deletions across 7 briefs) after filing them as board rows; `docs/next_rows/README.md:3-4` states the feeder reads briefs after landing and removes the file | M | HEAD absence of the payload paths on 2026-12-13 is the expected lifecycle, not data loss; squash->feeder 1824 s | The filed board rows' contents (out of clone scope) |
| E11 | Sweep position + zero->refill | squash position 22/22 allocated (24-commit segment `6d0fb38f..c4dedcc0`, 03:41:50Z-03:46:56Z, span 306 s); flips 03:48:52Z-03:50:09Z (span 77 s, span difference -229 s); this row lag 193 s; probes 03:51:09Z + 03:54:02Z OPEN=0; this study row filed 03:56:56Z | M + B + D | One lander pass: git4 last on commits and last on flips; LANDED->probe1 60 s, probe2->refill-filing 174 s, LANDED->this row filed 407 s | Any individual READY->LANDED point (E8); leader intent |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> builder commit (sibling-reported E5) | 03:16:21Z -> 03:20:01Z (2026-12-13) | **220** |
| builder -> landed squash (sibling anchor) | 03:20:01Z -> 03:46:56Z | **1615** |
| filed -> landed squash | 03:16:21Z -> 03:46:56Z | **1835** |
| landed squash -> hub LANDED | 03:46:56Z -> 03:50:09Z | **193** |
| filed -> LANDED (total) | 03:16:21Z -> 03:50:09Z | **2028** |
| READY->LANDED (bounded, E8) | READY in (03:16:21Z, 03:46:56Z] -> hub LANDED 03:50:09Z | **[193, 2028]** |
| READY->LANDED (builder-anchored, sibling E5) | READY in (03:20:01Z, 03:46:56Z] -> hub LANDED | **[193, 1808]** |
| landed squash -> feeder removal | 03:46:56Z -> 04:17:20Z | **1824** |
| sweep: squash span / flip span / span difference | 03:41:50Z–03:46:56Z / 03:48:52Z–03:50:09Z / 77 - 306 | **306 / 77 / -229** |
| LANDED -> probe 1 / probe 2 | 03:50:09Z -> 03:51:09Z / 03:54:02Z | **60 / 233** |
| probe 1 -> probe 2 | 03:51:09Z -> 03:54:02Z | **173** |
| probe 2 -> this row filed | 03:54:02Z -> 03:56:56Z | **174** |
| LANDED -> this row filed | 03:50:09Z -> 03:56:56Z | **407** |

squash->hub is 193 / 2028 = 9.5% of filed->LANDED; 90.5% (1835 s) elapsed
before the squash existed. Accepting the sibling builder second narrows the
READY->LANDED bracket width from 1835 s to 1615 s (220 s narrower, 12.0%) —
but only as a labelled sibling-tier anchor, because the builder ref is not
resolvable in this clone at this freeze. Borrowing a neighbour's READY
second would land inside the bracket and still be invented.

## Findings

1. **PASS-EQUIV holds for the landed squash: `c4dedcc0` is an ancestor of
   HEAD and of `main`**, 2 files +30/-0, parent `4697ed75` (git11), and is
   the last commit of the consecutive 24-commit segment
   `6d0fb38f..c4dedcc0` (03:41:50Z-03:46:56Z) (E6, E11).

2. **Git4 is the sweep's sole non-study, no-READY row.** Twenty-one of
   twenty-two allocated squashes land one `studies/*.md` file; git4's lands
   two `docs/next_rows/` briefs (`studies/git39-wave256-landing-1212.md`
   F8), and its allocation line is the only one relaying no SEEN/READY
   second (E3, E4). Every cohort READY statistic in the sibling studies
   excludes git4 for exactly this reason (regular set n=19 plus git7-todo
   and git37-SEEN-only quarantines, `studies/git48-wave256-landing-1212.md`
   cohort notes).

3. **READY->LANDED is a bracket with two labelled widths, not a point.**
   In this clone's own clocks: [193, 2028] s. With the sibling-reported
   builder commit (2026-12-13T03:20:01Z) accepted: [193, 1808] s. Quoting
   1808 s (builder->done) or 193 s (squash->done) as READY->LANDED would
   each invent a READY second the records do not carry (E4, E5, E8).

4. **The payload cannot carry its own SEEN/READY evidence — by design.**
   The two briefs are instructions to future rows (each CHECK line is
   `python3 -m pytest -q` for the row that will edit the named reference
   file), so there is no suite line, no freeze line and no READY stanza to
   audit inside the payload. Hub-note seconds are NIC in-clone by
   construction: `notes_of` drops `at` (`burst/supervisor.py:102-106`).
   For non-study rows the allocation line is the only possible carrier of
   the READY second (E3, E4).

5. **First-try is a bounded negative at row level, with builder evidence
   decayed.** Exactly one `--all` commit names the row here and the brief
   chain names no FIX (consistent with `superleader/land_gate.py:134-137`
   holding on a post-READY FIX). The sibling builder commit exists in
   `studies/git41-wave256-landing-1212.md:167`'s clone but its ref does not
   survive in this clone at this freeze, so builder-round count and
   builder->squash blob equivalence are NIC here — resolvability is a
   time-sensitive property of the audit clone, not of the row (E5, E9).

6. **HEAD absence of the payload is lifecycle, proved by the feeder.**
   Feeder commit `b921d1c` (2026-12-13T04:17:20Z, 1824 s after the squash)
   deletes both files after filing their briefs as board rows, exactly as
   `docs/next_rows/README.md:3-4` describes. Auditing a planner payload at
   HEAD path instead of at the squash sha would falsely report data loss
   (E10).

7. **Zero->refill legs split cleanly.** LANDED 03:50:09Z (last flip) ->
   probe OPEN=0 at +60 s and +233 s -> this fill22b row filed at +407 s
   (174 s after probe 2) (E11).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the READY at/by/sha on every allocation line, including non-study (SL-PLAN) rows.** This sweep relayed a second for 21 of 22 seats; git4 alone relayed none, forcing a [193, 2028] s bracket where twenty siblings read as points. One second + sha per line collapses the bracket and is decidable from the hub note the lander already acted on (F2, F4). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Publish READY->LANDED as a labelled bracket when no READY second is relayed, and name which builder objects resolve at the audit freeze.** Quote [193, 2028] s (own-clone clocks) and [193, 1808] s (sibling builder anchor) as such — never substitute the builder-commit second (2026-12-13T03:20:01Z) for READY, and record that its ref had already decayed in this clone (F3, F5). | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Quote sweep position before lag: git4 is last squash and last flip of the segment, its 193 s lag sitting at the end of a -229 s span-difference falling band (306 s squash span, 77 s flip span).** Position, not seat speed — and exclude the no-READY seat from READY statistics while keeping its labelled lag leg (F1, F2). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Audit planner payloads at the squash sha, never at HEAD.** The feeder removes `docs/next_rows/` briefs after filing them (`b921d1c`, 2026-12-13T04:17:20Z); HEAD absence at audit time is the designed lifecycle (F6). | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 | **Track probe legs separately: LANDED->probe-1 (+60 s here, smallest because git4 flipped last) and probe-2->refill-filing (+174 s).** The total (+407 s to this row) hides which queue stage moves (F7). | 3 | 5 | 5 | 5 | 4 | **22** |

**Winner: lesson 1 first — relay the READY at/by/sha on every allocation
line, including SL-PLAN rows.** It is the only move that converts this
row's 1835 s-wide bracket into a point value next cycle, it costs one
quoted second per seat, and git4 proves the omission is systematic for
non-study rows (sole none-line of 22), not a one-off typo.

**REJECTED:** quoting 1808 s (sibling builder->done) or 193 s
(squash->done) as READY->LANDED; borrowing a neighbour seat's READY
second; importing another wave's span difference; treating HEAD absence
of the `next_rows` payload as data loss.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22b brief allocation: git4 subject `t_2612130316211fa328` done 03:50:09Z (no SEEN/READY relayed); sweep window 03:48:50Z-03:50:09Z; probes 03:51:09Z + 03:54:02Z identical OPEN=0; scoped landed >=1192 (cycle256) | 2026-12-13 | data (0d) | E2-E4, E7, E11 |
| S2 | Landed squash `c4dedcc02c0c04edb59cb86caf07a286a3a16fb8` (`git show -s`, `--stat`, parent, `merge-base --is-ancestor` HEAD and `main`, single-commit grep, this clone); segment `6d0fb38f..c4dedcc0` = 24 commits | 2026-12-13 | tool/git (0d) | E6, E9, E11, F1 |
| S3 | Payload read at `c4dedcc0`: `docs/next_rows/E-c6-finish-line-endpoint.md` + `docs/next_rows/F-c13-one-goal-one-source.md` (15 lines each; CHECK lines are future-row instructions) | 2026-12-13 | tool (0d) | E3, E4, F4 |
| S4 | Feeder commit `b921d1c79506f950f380c9e3154b9e717bceafb6` (2026-12-13T04:17:20Z) removing both payload files; `docs/next_rows/README.md:3-4` (feeder reads after landing, then removes) | 2026-12-13 | tool/git (0d) | E10, F6 |
| S5 | Sibling wave256 cohort studies: git4 n/p READY + builder-commit note (`studies/git41-wave256-landing-1212.md:163-170`), cohort table + segment (`studies/git18-wave256-landing-1212.md:99`), payload identity + regular-set exclusions (`studies/git48-wave256-landing-1212.md`, `studies/git39-wave256-landing-1212.md` F1/F8) | 2026-12-13 | tool (0d) | E4, E5, F2, F3 |
| S6 | `burst/supervisor.py` (last commit 2026-12-12): `:102-106` `notes_of` drops `at`; `:537-538` SEEN-then-READY writers on green pytest | 2026-12-12 | tool (1d) | E3, F4 |
| S7 | `superleader/land_gate.py:110-137` (last commit 2026-12-09) — newest READY decides; FIX after READY holds | 2026-12-09 | tool (4d) | E8, E9 |
| S8 | `tests/test_fill23_claim_to_land_1210.py` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E11 |
| S9 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day tool / 2-year method age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition, bracket widths and sweep-span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1–S9 = 9 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per
the brief.

## FILES

studies/git4-wave256-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave256-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git4-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130316211fa328 --oneline` (1 line in this clone); `git merge-base --is-ancestor c4dedcc02c0c04edb59cb86caf07a286a3a16fb8 HEAD` and `--is-ancestor c4dedcc02c0c04edb59cb86caf07a286a3a16fb8 main` (exit 0); `git show c4dedcc02c0c04edb59cb86caf07a286a3a16fb8:docs/next_rows/E-c6-finish-line-endpoint.md` (payload at sha, not HEAD)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:04:41Z at HEAD `aa0879d1`, checker sub-agent run filled after verification)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave256-landing-1212.md
47
# counted on final file state after this block was filled (pre-fill read 46; the freshness output line below adds one dated line)

$ python3 tools/study_freshness_check.py studies/git4-wave256-landing-1212.md
studies/git4-wave256-landing-1212.md: dated=18 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_2612130316211fa328 --oneline
c4dedcc SL-PLAN round 40 (areas E F): plan the next 20 rows (burst agent git4, row t_2612130316211fa328)
# exactly one commit names the subject row in this clone -> no FIX round evidenced (E9); merge-base --is-ancestor vs HEAD and main both exit 0 (E6)
# independent datetime recomputation of every Derived interval leg: all match (220 / 1615 / 1835 / 193 / 2028 / 1824 / 306 / 77 / -229 / 60 / 233 / 173 / 174 / 407 s)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 185.14s (0:03:05)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130356560b5439` @ `aa0879d1fec5106a736b54768d82127ce755d83f` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git4-wave256-landing-1212.md`). Subject landed sha `c4dedcc02c0c04edb59cb86caf07a286a3a16fb8` (git-measured, ancestor of HEAD and of `main`). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git4-wave256-landing-1212.md (new — this file only)
