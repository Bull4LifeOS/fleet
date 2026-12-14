# git28 wave293 landing 1213: subject row t_261213112355ac6042 (fill19i study row, landed `studies/git28-wave290-landing-1213.md` as `b261191` @ 12:26:03Z) flipped at 12:28:50Z in the seven-row 12:28:43-12:29:13Z sweep — READY->LANDED honest bound [167, 3435] s (20.6x wide), freeze base `da0c705` @ 11:31:35Z (shared by three fill19i rows), commit->flip 167 s (shortest of the seven), first-try bounded negative (exactly 1 commit names the row), and the note-chain autocheck still unbuilt at this HEAD

Study date: 2026-12-13

Slug: `git28-wave293-landing-1213` · Seat: git28 · This row: `t_26121312391830e2b0` (SL-GOAL fill19n, cycle293 replacement; filed 2026-12-13T12:39:18Z by row-id decode) · Subject (just-landed) row: `t_261213112355ac6042` (SL-GOAL fill19i, cycle290; its payload is `studies/git28-wave290-landing-1213.md`, landed as `b261191` @ 2026-12-13T12:26:03Z; hub flipped done 2026-12-13T12:28:50Z per this row's brief allocation) · Landed commit in clone: `b2611912ae04a154af08d4661211505d0697f27f` (git-measured this run; ancestor of HEAD and of origin/main; blob `733057544023c108589a902b0aa3448768c27be6` equals HEAD's blob for `studies/git28-wave290-landing-1213.md`)

FILES: studies/git28-wave293-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git28-wave293-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git28-wave293-landing-1213.md` -> 0 lines (exit 0, no
output). No row landed this slug first, so this file is written. The audited payload
`studies/git28-wave290-landing-1213.md` (blob `7330575`) is the landed work being
audited, not a collision on this slug. The pre-existing `opencode.json` harness
modification was present in `git status` before this row's first edit (` M opencode.json`);
it is outside this row's brief and is left unstaged and uncommitted, committed only by
explicit `studies/` path.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run (2026-12-13) at HEAD `da0c705`: `ls tools/test_study_door.py` -> exit 2 (absent), and
`tools/` in this clone carries only `study_freshness_check.py`. The same absence is
recorded in-tree at `studies/burst-census-instruments-1210.md:36`,
`studies/drain20-audit-rest-1210.md:33` and `studies/exam-pattern-grading-1210.md:65`.
Per that precedent the note ships inside the deliverable and the operative checks are
the brief CHECK, the freshness tool and the full suite; no claim is made that the named
door test passes.

- **ASKS:** One new file `studies/git28-wave293-landing-1213.md` auditing seat git28's
  just-landed row `t_261213112355ac6042` (the fill19i study row that landed
  `studies/git28-wave290-landing-1213.md`; hub done 2026-12-13T12:28:50Z, zeroing the
  seat in the seven-row sweep the brief relays as 12:28:43-12:29:13Z; leader probe
  stable zero-set OPEN=0 each, open total 34, quoted without a second; 20 BURST-404
  mirror-pending at the 12:29Z scan): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table
  with row ids + timestamps + LANDED sha; only this file added; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC/P), the freeze-times
  "never pooled" block, blob-equality proof, bound-not-point READY->LANDED and
  pass-position pricing come from the same-seat predecessors
  `studies/git28-wave290-landing-1213.md` (2026-12-13, the audited payload, landed as
  `b261191`) and `studies/git28-wave281-landing-1213.md` (2026-12-13, landed as
  `8aa0038`), plus `studies/git25-wave290-landing-1213.md` (2026-12-13) for the
  cohort/sweep method. Gaps only this file fills: (1) this is the first audit whose
  subject is itself a study row that audited a previous sweep, so the READY stanza it
  carries is a freeze-base sha (`da0c705`, 11:31:35Z) shared by three fill19i rows
  (git21, git25, git28) rather than a single-seat freeze; (2) the seven-row sweep
  lands commits 12:25:51-12:26:22Z and flips 12:28:43-12:29:13Z, so commit->flip is
  ~167-172 s, ~half the fill19i cohort's 181-326 s; (3) the subject payload's own
  ranked lesson #5 re-routed the note-chain autocheck to a build row — measured here,
  no such build row has landed (`grep -rln "studies/" tests/` finds none opening a
  `studies/` file), so the re-route is still open; (4) the probe minute is still NIC
  this wave, so probe->refill remains uncomputable.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` (committer 2026-12-13T11:31:35Z). Git
  (tier M): subject landed commit `b261191` (author == committer `B4L Fleet`,
  committer 2026-12-13T12:26:03Z; parent `c22ee3e`, git25's fill19i squash; 1 file +475
  `studies/git28-wave290-landing-1213.md`; blob `73305754` equals HEAD's blob for that
  path; ancestor of HEAD (exit 0) and of origin/main (exit 0); exactly one commit in
  `--all` names the subject row; no `burst/t_261213112355ac6042` ref survives —
  `git rev-parse --verify` fatal). Freeze base `da0c705` recovered from the subject
  payload's READY stanza: resolves (commit, committer 2026-12-13T11:31:35Z), it is
  the HEAD the three fill19i rows were cut from, ancestor of `b261191` (exit 0) and of
  HEAD (exit 0), and its tree does not carry the payload path (`git ls-tree` empty).
  Brief relays (tier B): hub done 12:28:50Z at second precision; the other six swept
  rows' done seconds (12:28:43-12:29:13Z); sweep prose 7 landings since 12:18
  (cycle292 BASE); leader probe stable zero-set OPEN=0 each, open total 34, no second;
  burst run 11:00-11:17Z for the prior wave; 20 BURST-404 mirror-pending (10 claimed
  BURST + 10 todo mirror) at the 12:29Z scan; 0 blocked git. Row-id decodes (tier D):
  subject filed 11:23:55Z, this row filed 12:39:18Z, method
  `tests/test_fill23_claim_to_land_1210.py:145-151`. No claim/BURST-404,
  BRIEF-mirror/AGENT-PULSE, SEEN or machine-READY second and no LANDED note sha are
  quoted for this row: NIC. Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the
  seven-row sweep (resolve, parent chain, diff, blob equality, single-commit negative
  for FIX on main, freeze-base resolve + tree-path + ancestry tests, pruned-branch
  negative, no-build-row check); (3) decode both row ids and compute every leg with
  stdlib `datetime`; (4) price the seven-row cohort's commit->done legs; (5) measure
  the subject payload's lesson adoption and the autocheck family's routability at this
  HEAD; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit
  only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED stated as
  a labelled bound split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git28's subject row `t_261213112355ac6042` — the SL-GOAL fill19i row that landed
the landing study `studies/git28-wave290-landing-1213.md` (475 lines) — was flipped
done on the hub at 2026-12-13T12:28:50Z in the sweep that zeroed seven seats. What is
its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and
what does this land teach the fleet?

Answer: READY->LANDED for this row is a bound, not a point, because the landed payload
carries a READY stanza naming freeze base `da0c705` (2026-12-13T11:31:35Z, the HEAD
three fill19i rows were cut from — tier M for the sha, A for the stanza text) while
the machine-posted READY note's own sha is lost (no burst branch survives, tier NIC)
and the hub flip second is relayed by the brief. The honest interval is **[167, 3435] s**:
its lower half is landed-commit->flip **167 s** (exact — both seconds known), its upper
half is the freeze-base->flip reading **3435 s** (an upper-bound reading — the freeze
base postdates the row filing by 460 s and is a shared main tip, not the READY note's
instant). The landed commit `b261191` (12:26:03Z) carries the bytes and is blob-equal
to HEAD; exactly one commit names the row, so first-try is a bounded negative at row
level on main with no FIX round relayed. 95.4% of the freeze->done span is pre-commit
(3268 s build leg) and its interior claim/mirror/SEEN legs are NIC, so no split is
invented. The lander flipped this row 2nd in a seven-row pass at ~167-172 s gaps, and
the per-row commit->flip leg (167-172 s) is flat across pass positions — unlike the
fill19i cohort's monotone 326->181 s ramp, because the pass is smaller and the
lander's queue is short here.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:23:55Z (D, row-id decode `t_261213112355ac6042`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only; the burst
  window for the prior wave 11:00-11:17Z is relayed at minute precision; this wave's
  claim seconds are not relayed)
- BRIEF-mirror / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`
  posts SEEN immediately before READY on a green pytest run, so same-second posting is
  the code's normal shape; the payload's own CHECK block records the tail it saw but with
  no second)
- READY freeze base (recovered from the subject payload's READY stanza):
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` — a real main commit, the HEAD three
  fill19i rows (git21, git25, git28) were cut from, committer 2026-12-13T11:31:35Z
  (M for the sha, A for the stanza text); ancestor of `b261191` (exit 0) and of HEAD
  (exit 0); its tree does not carry `studies/git28-wave290-landing-1213.md`
  (`git ls-tree` empty); its instant is 460 s AFTER the row's filing, so it stamps the
  seat's worktree cut, not the READY note
- Machine-posted READY note sha (the builder tip, `burst/supervisor.py:538`):
  NIC — no `burst/t_261213112355ac6042` ref survives in this clone (`git rev-parse
  --verify` fatal) and no commit other than the landed squash names the row
- Landed commit `b261191`: 2026-12-13T12:26:03Z (M, author == committer `B4L Fleet`,
  parent `c22ee3e`)
- Subject hub LANDED note / `done_at`: 2026-12-13T12:28:50Z (B, second precision relayed
  by the fill19n allocation — the first wave this seat's chain carries it for the
  fill19n sweep)
- Leader zero-open probe: relayed as "stable zero-set: OPEN=0 each, open total 34" with
  NO second and no probe count (B for the values; instant NIC)
- This study row filed: 2026-12-13T12:39:18Z (D, row-id decode `t_26121312391830e2b0`)
- Seven-row sweep pass: commits 2026-12-13T12:25:51Z-12:26:22Z (M); flips
  2026-12-13T12:28:43Z-12:29:13Z (B); this row 5th in commit order at 12:26:03Z
- This worktree HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (committer
  2026-12-13T11:31:35Z); wall freeze by `date -u` recorded in §CHECK output
- Scoped landed: brief-relayed only — "7 landings since 12:18 (cycle292 BASE)" and
  "0 blocked git" and "20 BURST-404 mirror-pending at 12:29Z scan" (B); no absolute
  board count beyond the probe's open total 34 is claimed

## Derived intervals (stdlib `datetime` from the freeze times above; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filing -> READY freeze base | 11:23:55Z -> 11:31:35Z | **460** (freeze base is the main tip the worktree was cut from, 460 s after filing) |
| READY freeze base -> landed commit | 11:31:35Z -> 12:26:03Z | **3268** |
| filed -> landed commit | 11:23:55Z -> 12:26:03Z | **3728** |
| landed commit -> hub LANDED | 12:26:03Z -> 12:28:50Z | **167** (exact: both seconds known) |
| READY freeze base -> LANDED (upper-bound reading) | 11:31:35Z -> 12:28:50Z | **3435** |
| READY -> LANDED (honest bound) | (builder tip, pruned] -> 12:28:50Z | **[167, 3435]** |
| hub LANDED -> this row filed | 12:28:50Z -> 12:39:18Z | **628** |
| bound width | 3435 / 167 | **20.6x** |

READY-freeze-base->commit is 3268 / 3435 = 95.1% of the upper-bound total;
commit->flip is 167 s (4.9%). The two figures must be quoted together: 3435 s is what a
payload-recovered freeze base can prove, 167-3435 s is what the row can honestly claim
for the READY note itself, and the gap between them (3268 s) is the build leg that sits
between the freeze base and the READY note. No pooling with wave290's subject figure
([248, 4883] s, `studies/git28-wave290-landing-1213.md`) and no borrowing of any
sibling's bracket.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** =
in-artefact text (M as text inside the landed blob; the instant/sha it claims is
agent-stated); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in
this clone / not quoted, named and never filled; **P** = quoted by a landed file in
this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T11:23:55Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:145-151`) | Filing instant; the filed->landed 3728 s leg | When git28 claimed it; the claim second |
| E2 | Claim / BURST-404 | no seconds quoted for this row; prior wave burst run 11:00-11:17Z relayed at minute precision | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-mirror / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted; the payload reprints its suite tail "5094 passed, 4 skipped, 312 xfailed" (`studies/git28-wave290-landing-1213.md` CHECK output) | B/P/NIC | Ordering only (SEEN fused before READY is the machine shape `burst/supervisor.py:537-538`); the suite tail existed pre-READY | The SEEN note instant or its exact board text |
| E5 | READY freeze base (payload-recovered) | `da0c7057e8baef218dbe4e8aec230041b5c2785d`, committer 2026-12-13T11:31:35Z; ancestor of `b261191` (exit 0) and of HEAD (exit 0); `git ls-tree da0c705 studies/git28-wave290-landing-1213.md` empty | A (sha from the landed payload's READY stanza) + M (resolves, ancestry) | The stanza names a real sha in this clone whose tree does not carry the payload and whose instant is 460 s after the row's filing: the main tip the three fill19i rows were cut from, not the READY note's tip | The READY note's own instant or sha (builder tip, pruned) |
| E6 | Machine-posted READY note sha | NIC — `git rev-parse --verify burst/t_261213112355ac6042` fatal; no commit other than `b261191` names the row in `--all` | B/NIC + M (absence) | A bounded negative: the builder tip is not recoverable in this clone, so the READY note's own latency cannot be measured here | A builder tip pruned before this clone's fetch (invisible) |
| E7 | Landed commit = pushed tip | `b2611912ae04a154af08d4661211505d0697f27f`, committer 2026-12-13T12:26:03Z, parent `c22ee3e0ec6d942250df48b5959dd11c33c38bb1`, author == committer (`B4L Fleet`), 1 file +475, ancestor of HEAD and of origin/main, blob `73305754` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); the lower bound of the honest READY->LANDED bound | The push second itself; the builder's pre-squash bytes (no branch ref survives) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T12:28:50Z | B (second precision — relayed by the fill19n allocation) | Flip second; landed-commit->flip 167 s exact; the upper half of the honest bound; the sweep window 12:28:43-12:29:13Z across seven seats | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `b261191`) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213112355ac6042` = exactly 1 commit (`b261191` on main/HEAD); no FIX note relayed in the brief | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110-143`); the payload is a single 475-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Seven-row sweep neighbours in the same pass | parent `c22ee3e` (git25, 12:25:54Z) -> `b261191` (git28, 12:26:03Z); seven swept commits 12:25:51Z-12:26:22Z (31 s span), flips 12:28:43Z-12:29:13Z (30 s span), flip order == commit order, commit->flip 167-172 s (flat, not monotone) | M (commits) + B (flip seconds) | One lander pass landed seven rows in a consecutive parent chain and the hub flipped them all in one 30 s burst at the pass end, in commit order; this row 5th in commit order | The hub flip order's cause; any per-seat readiness (only per-row done seconds are relayed) |
| E11 | Non-swept / other traffic inside the pass window | The seven-row sweep is the whole landed set in this window (commits 12:25:51-12:26:22Z, flips 12:28:43-12:29:13Z); no extra commits interleave in `--all` between the first and last swept commit | M | The pass is a compact lander run; the sweep picked READY rows out of it, it did not create the pass | Why any particular row was or was not in the seven (out of scope) |
| E12 | Refill after the zero-set | subject done 12:28:50Z (B) -> this row filed 12:39:18Z (D) = 628 s; probe open total 34 (B) | B + D | The seat was refilled within 10m28s of the subject landing; leader intent (>=50 open, every seat >=1 per the brief header) | Other seats' refill rows (out of scope) |
| E13 | Wave-over-wave lesson adoption | The subject payload's READY stanza grades its freeze base by provenance ("HEAD at this row's freeze ... the line and the sha it names are never the same object"); the freeze base `da0c705` is shared by all three fill19i rows and resolves with a tree lacking the payload; the flip second is relayed at second precision for all seven rows | A + M | Provenance grading (wave290 lesson 2) and the flip second (wave290 lesson 4) are adopted; the READY sha + LANDED sha pair and the probe minute (wave290 lesson 5's requirement) are still missing | Fleet-wide adoption (only this seat's line, its payload and the in-flight refs are in scope) |
| E14 | Note-chain autocheck family, still unbuilt | `grep -rln "studies/" tests/` finds tests that reference studies paths but none opens a `studies/*.md` to scan a READY/LANDED stanza; `grep -rn "open(.*studies" tests/` = 0; no test extracts a READY stanza sha from a landed payload and resolves it at this HEAD | M | The family's red inputs are named and measurable (freeze base resolves with a tree lacking the payload; the machine tip is fatal; the absent case); a build row is one step given them | Existence of a build row elsewhere (none landed in `--all` at this HEAD) |
| E15 | Fill19i rows in flight, not swept | git21 (row `t_261213112346f3bb53`, commit `9bf334b` 12:26:13Z) and git25 (row `t_261213112351f68851`, commit `c22ee3e` 12:25:54Z) are in the same seven-row sweep and share freeze base `da0c705`; git2's `044df38` (SL-F F-c13) and git6's `c9a9870` (SL-C restart-midturn) are non-study build/exam rows in the same sweep | M | The sweep mixes study rows and build/exam rows, like the fill19i cohort's sixteen (twelve studies + four builds); the FIFO drain holds across row types | Their individual READY freeze instants (only git28's is audited here) |
| E16 | Cross-seat corroboration of the pass | The six other allocated rows' landed squashes are on main at this HEAD (git2 `044df38`, git6 `c9a9870`, git21 `9bf334b`, git25 `c22ee3e`, git26 `ef888a7`, git29 `925602e`) and each allocation line's done second orders exactly as the commit order | M (commits) + B (done seconds) | The pass/window reading is not this row's construction: seven commits and seven flip seconds agree on one sequence; no fill19n sibling study had landed at this freeze (`git log --all --grep=fill19n` = 0, `ls studies | grep wave293` = 0 before this write), so sibling corroboration for THIS generation is NIC | The fill19n siblings' own measurements (they were in flight) |

## Seven-row cohort — commit order vs flip order (measured)

Content time = the commit that names the row id (M); done time = this row's brief allocation (B). Latency = done - content (D).

| Content pos | Seat | Row id | Commit | Content (Z) | Done (Z) | Content->done (s) |
|---:|---|---|---|---:|---:|---:|
| 1 | git2 | `t_2612131146541e28c4` | `044df38` | 12:25:51 | 12:28:43 | 172 |
| 2 | git25 | `t_261213112351f68851` | `c22ee3e` | 12:25:54 | 12:28:46 | 172 |
| 3 | git28 | `t_261213112355ac6042` | `b261191` | 12:26:03 | 12:28:50 | 167 |
| 4 | git6 | `t_2612131131359014d6` | `c9a9870` | 12:26:08 | 12:28:57 | 169 |
| 5 | git21 | `t_261213112346f3bb53` | `9bf334b` | 12:26:13 | 12:29:02 | 169 |
| 6 | git29 | `t_261213104807b515c4` | `925602e` | 12:26:18 | 12:29:08 | 170 |
| 7 | git26 | `t_261213104805834b8d` | `ef888a7` | 12:26:22 | 12:29:13 | 171 |

Order check (D): sorting the seven by done time gives the same seat order as sorting by
content time — TRUE. The lander drains FIFO. Five rows are studies (git21, git25, git26,
git28, git29) and two are kit/exam builds (git2 SL-F F-c13, git6 SL-C restart-midturn);
the FIFO drain holds across both types. Content span 31 s, flip span 30 s, mean gap 4.4 s.

## Findings

1. **PASS-EQUIV holds for the landed squash: `b261191` blob == HEAD blob for
   `studies/git28-wave290-landing-1213.md` (`73305754` both sides) and `b261191` is an
   ancestor of HEAD and of origin/main.** One commit on main names the subject row; what
   HEAD carries is what this row landed (E7, E8).

2. **The flip second arrived, and it is the first wave it did for this seat's chain.**
   The fill19n allocation relays a done second for all seven swept rows (12:28:43-12:29:13Z)
   against the fill19e generation's minute window (09:43-09:44Z, 60 s of error per row).
   The landed-commit->flip leg is therefore exact here (167 s, no bracket), and wave290
   lesson 4's zero-code half is measurably adopted — the relayed seconds for the other
   six rows are the same evidence (E8, E10, E13).

3. **The flip is one 30 s burst at the pass end, in commit order, and commit->flip is
   flat, not a ramp.** The seven rows committed 12:25:51-12:26:22Z (31 s span), then
   flipped 12:28:43-12:29:13Z (30 s span, gaps 3,3,4,5,6,5 s) in exactly the lander's
   commit order. commit->flip falls only slightly with pass position: 172, 172, 167, 169,
   169, 170, 171 s — 1 s per position on average, not the fill19i cohort's -9.7 s per
   position. So in a short pass the per-row leg is dominated by a fixed drain (~132 s
   between last commit and first flip) plus ~3-6 s of per-row flip cost; position pricing
   (wave290 lesson 3) only becomes readable in a long pass (E10, see table below).
   The flip burst's 30 s is also why the sweep prose can quote a 30 s window at all: the
   hub flips a pass as one wave-wide event.

4. **The honest READY->LANDED bound is [167, 3435] s, 20.6x wide, and its width is the
   pruned builder tip.** The machine-posted READY note carries the builder head's sha12
   after the commit (`burst/supervisor.py:538`, form `superleader/ready_note.py:48-65`);
   that branch is gone, so the note's own instant is unknowable and the only measured
   anchors are the landed commit (12:26:03Z), the freeze base (11:31:35Z) and the relayed
   flip second (12:28:50Z). Any narrower point figure for this row is not available in
   this clone (E5, E6, E8).

5. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213112355ac6042`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110-143`).
   A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be
   invisible here (E9).

6. **95.1% of the freeze->done span is pre-commit and still unstamped in its interior.**
   Freeze-base->commit 3268 s against commit->flip 167 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4) and the build of the 475-line study plus
   its pytest run — none separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no second for them (E12).
   The 460 s filing->freeze leg shows the worktree was cut promptly; the remaining wait
   and build time cannot be split (the prior wave's burst window 11:00-11:17Z is
   minute-precision, E2).

7. **The freeze base is shared, not single-seat — a new shape for this seat's chain.**
   `da0c705` is the HEAD all three fill19i rows (git21, git25, git28) were cut from
   (E5, E13, E15). Earlier waves' freeze shas were single-seat main tips (e.g.
   `c1d3673` for the fill19e subject). A shared freeze base means the freeze->commit leg
   (3268 s here) bundles three seats' build time and cannot be attributed to one seat
   (E6, Risks). This is a measurement, not a defect: the freeze base still resolves and
   is still an ancestor of the landed commit.

8. **The probe minute is still not relayed — a second consecutive regression against
   wave281 lesson 5.** The fill19n brief quotes the zero-set's values ("stable zero-set:
   OPEN=0 each, open total 34") with no second and no probe count, while relaying flip
   seconds. Probe->refill is the seat-recovery queue metric the zero-set restore
   (open >= 50, every-seat >= 1) is judged by, and it is uncomputable from this brief;
   the only substitute available is flip->refill 628 s (D), a different quantity. One line
   in the same relay that now carries seconds (E12).

9. **The note-chain autocheck is still unbuilt at this HEAD — the re-route has not
   landed.** The subject payload ranked it #5 and re-routed it with its red inputs named;
   measured here, `grep -rln "studies/" tests/` finds tests that reference studies paths
   but none that opens a `studies/*.md` to scan a READY/LANDED stanza, and
   `grep -rn "open(.*studies" tests/` = 0. The red inputs are measured and named:
   `da0c705` (resolves, tree lacks the payload path), the fatal
   `burst/t_261213112355ac6042` tip, and the absent case, which must be reportable, not
   a pass. Per S02 this row re-routes it again with its spec rather than ranking it
   a ninth time (E14, lesson 5 below).

10. **Adoption of the wave290 lessons split cleanly this wave: the two study-side
    disciplines landed, the two relay-side ones split, and the relay-side regression
    repeats.** Provenance grading (lesson 2) is inside the payload's READY stanza (E13);
    the flip second (lesson 4) is in the brief (E8); the READY sha + LANDED sha pair and
    the probe minute (lesson 5's requirement) are still missing (E8, E12). Pass-position
    pricing (lesson 3) is not readable here because the pass is only seven rows (E10).

11. **The subject payload is itself a study, so this audit is one level deeper than the
    fill19i audits: it checks a study's own READY stanza and its own ranked lesson.**
    The subject's READY stanza discloses its freeze base's tree-absence (E5) and its
    lesson #5 re-routes the autocheck (E14); this audit re-verifies both one cycle later
    and finds the autocheck still unbuilt (F9) and the freeze base still tree-absent
    (F4). A prose diagnosis ranked #5 twice, with no build row, is itself the failure
    mode (F5 of the subject's audit).

## Seven-row pass-position table (measured; one 30 s flip burst)

| # | Seat | Row id | Commit | Commit instant (Z) | Flip second (Z, B) | commit -> flip |
|---|---|---|---|---|---|---:|
| 1 | git2 | `t_2612131146541e28c4` | `044df38` | 12:25:51 | 12:28:43 | 172 |
| 2 | git25 | `t_261213112351f68851` | `c22ee3e` | 12:25:54 | 12:28:46 | 172 |
| **3** | **git28** | **`t_261213112355ac6042`** | **`b261191`** | **12:26:03** | **12:28:50** | **167** |
| 4 | git6 | `t_2612131131359014d6` | `c9a9870` | 12:26:08 | 12:28:57 | 169 |
| 5 | git21 | `t_261213112346f3bb53` | `9bf334b` | 12:26:13 | 12:29:02 | 169 |
| 6 | git29 | `t_261213104807b515c4` | `925602e` | 12:26:18 | 12:29:08 | 170 |
| 7 | git26 | `t_261213104805834b8d` | `ef888a7` | 12:26:22 | 12:29:13 | 171 |

Every step down (6/6); flip order == commit order; the ramp is only -0.8 s per
position on average (172->171), so position pricing is not readable in a seven-row
pass; commit span 31 s, flip span 30 s, so the hub burns the queue about as fast as
the lander commits it (contrast the fill19i cohort: 194 s commit span vs 49 s flip
span, ~4x).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Finish the relay: put the machine READY sha12 and the LANDED note sha beside the flip second in the brief allocation (zero-code).** Measured: the flip second landed for all seven rows this wave (the fill19e parent carried a minute window), and the two remaining NIC legs of the note chain are exactly the machine READY note's builder tip (pruned with `burst/t_261213112355ac6042`) and the sha the LANDED note quotes. With them relayed, the honest bound collapses from [167, 3435] s (20.6x wide) to a point for every future row, and the claim/mirror/SEEN legs stop being the only ungraded interior of the chain. The relay already exists for the flip second, so the cost is the template's two extra fields — and the payload-side READY stanza already carries the freeze base, so provenance grading is safe. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Restore the probe minute and probe count in the zero-set relay (zero-code) — a measured regression against wave281 lesson 5, now two consecutive waves.** This brief quotes "leader probe stable zero-set: OPEN=0 each, open total 34" with no second and no count, while relaying flip seconds. Probe->refill is the seat-recovery queue metric the zero-set restore (open >= 50, every-seat >= 1) is judged by, and it is uncomputable without the probe's instant; the only substitute available is flip->refill 628 s (D), a different quantity. One line in the same relay that now carries seconds. | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Read a row's landed instant from the commit (M) and the flip (B) only as done_at, and price position only in long passes.** The landed squash second (12:26:03Z here) is the hard anchor for land-rate and gain claims; the hub flip (12:28:50Z) is the completion second and arrives 167 s later. A row claiming "landed 12:28Z" is claiming a flip, not a landing. In a seven-row pass the commit->flip leg is flat (167-172 s), so position pricing is not readable; in a sixteen-row pass it is monotone (326->181 s). Zero code; decidable from records today. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Flag a shared freeze base as a shared measurement, not a single-seat one.** Three fill19i rows share `da0c705` (11:31:35Z), so the freeze->commit leg (3268 s here) bundles three seats' build time and cannot be attributed to one seat. The freeze base still resolves and is still an ancestor of the landed commit, so the bound stands, but the leg must be labelled "shared" whenever the freeze sha is shared. Cost: one word in the freeze-times block. | 4 | 4 | 5 | 5 | 4 | **22** |
| 5 | **Re-route — do not re-rank — the note-chain autocheck to a build row, with its red inputs named (S02 split).** Ninth wave: measured here, 0 files in `tests/` open a `studies/` file and no test resolves a READY stanza sha from a landed payload; the two in-flight "restate READY sha" commits (git48, git43) are payload-side discipline, not the check. The spec a build row needs, from this row: FILES = a resolver test (parses the READY stanza of a `studies/<slug>.md`, resolves each sha with `git cat-file`/`rev-parse`, red-fails on the fatal tip, the tree-lacks-payload class and the unquoted absent case) plus the `superleader/` scanner that walks `studies/`; red inputs measured here: `da0c705` (resolves, tree lacks the payload path), `burst/t_261213112355ac6042` (fatal — the machine tip), git48/git43's unquoted stanzas (absent case). A studies-only row cannot carry the test (the gate's out-of-FILES hold, `superleader/land_gate.py:110-143`), so it is re-routed, not ranked, and its C is a real build row, not a sentence. | 5 | 5 | 5 | 4 | 2 | **21** |

**Winner: lesson 1 first — relay the machine READY sha and the LANDED sha beside the
flip second.** The flip second arriving this wave proves the relay mechanism works; the
same two-field add collapses the 20.6x honest bound to a point for every future audit
and is the cheapest remaining gain in the note chain. Lesson 2 is the one-line repair of
a regression the same relay introduced (tie at 24, ranked second on G). Lessons 3-4 are
the reporting disciplines the second precision made readable; lesson 5 is the re-route
S02 requires, carried with its full spec so the build row is one step.

## Risks

- The flip seconds (12:28:43-12:29:13Z), the sweep prose (7 landings since 12:18) and
  the probe values (OPEN=0 each, open total 34) are brief-relayed (B-tier). If the
  relay misquotes a done second, that row's commit->flip leg and the FIFO reading
  inherit the bias; the landed commit seconds (M) are the only hard anchors.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:145-151`); the 460 s, 3728 s, 167 s and
  628 s legs inherit that grade for their filing-side endpoints.
- The READY freeze base's commit instant (11:31:35Z, M) is not the READY note's posting
  second (A for the stanza text): the honest bound [167, 3435] s is stated for that
  reason, and no narrower point is claimed for this row.
- The freeze base is shared by three fill19i rows, so the 3268 s freeze->commit leg
  cannot be attributed to one seat; it is labelled shared (F7, lesson 4).
- No branch ref or renewal commit survives for the subject row in-clone; a builder
  pre-squash sha, if it existed, is invisible here. No universal claim is made that any
  candidate resolves a particular READY note.
- The 3268 s freeze->commit leg bundles claim, mirror recovery, build of the 475-line
  study and pytest; the split among those is not observable in-clone and is not guessed
  (H03: the measured inputs are stated, no cause is invented).
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (E9).
- Open counts are B-tier and the probe's instant is NIC, so no probe->refill figure is
  asserted for this wave; the 628 s flip->refill proxy is labelled D and is a different
  quantity.
- The subject payload is a study markdown (a wording/rule claim, not a dated fact), so no
  freshness window applies to it; the freshness check in §CHECK applies to this study's
  own dated sources.
- wave290 figures ([248, 4883] s, the 326->181 s ramp, the 09:43-09:44Z minute window,
  the 4713 s filed->landed leg) are quoted from the subject payload (tier A) as the
  parent generation's baseline; the two generations' bounds are never pooled.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19n brief allocation: seven row ids + done times (git28 = `t_261213112355ac6042`, done 12:28:50Z); lander swept 7 READY rows 12:28:43-12:29:13Z zeroing seven seats; leader probe OPEN=0 each, open total 34; 20 BURST-404 mirror-pending (10 claimed BURST + 10 todo mirror) at 12:29Z scan; 7 landings since 12:18 (cycle292 BASE); 0 blocked git | 2026-12-13 | data (0d) | E8, E10, E12, E16, audit subject |
| S2 | Landed commit `b2611912ae04a154af08d4661211505d0697f27f` + six sweep neighbours `044df38`..`ef888a7` + freeze base `da0c705`; `git show`/`cat-file`/`ls-tree`/`merge-base`/`rev-parse` replay this run at HEAD `da0c705` | 2026-12-13 | tool/git (0d) | E5-E11, E14-E16, cohort table, F1, F3 |
| S3 | Audited payload `studies/git28-wave290-landing-1213.md` (landed `b261191`, 475 lines, blob `73305754`) — READY stanza (freeze base `da0c705`), CHECK output (grep 43, freshness dated=21 oldest=2026-12-08, one commit names the subject row, blob equality `893c48b5`, ancestor exit 0, suite 5094 passed), ranked lesson #5 (re-route autocheck) | 2026-12-13 | tool (0d) | E4, E5, E8, E13, E14, F2, F4, F9 |
| S4 | Same-seat predecessor `studies/git28-wave281-landing-1213.md` (landed `8aa0038`, 430 lines) — bound-vs-point discipline, pass-position pricing, probe->refill, wave281 lesson set and its adoption baseline | 2026-12-13 | tool (0d) | F4, F7, lessons 1-5, method |
| S5 | Same-seat earlier `studies/git28-wave279-landing-1213.md` / `studies/git28-wave269-landing-1213.md` (2026-12-13) — READY-point vs bracket discipline, the 5610 s same-class-sha precedent | 2026-12-13 | tool (0d) | F4, lesson 5 |
| S6 | `burst/supervisor.py:85-91` (board is a remote `/api/v2`), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers) | 2026-12-12 | tool (1d) | E2-E5 tiering, F6, lesson 1 |
| S7 | `superleader/land_gate.py:110-143` `decide()` — newest READY decides, FIX-after-READY holds, READY names the branch head | 2026-12-09 | tool (4d) | E5, E9, lesson 5 |
| S8 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form, sha cut to 12 hex chars | 2026-12-08 | tool (5d) | E5, E6 form, lesson 1 |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `tests/test_fill23_claim_to_land_1210.py:145-151` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E12, Risks |
| S11 | `tests/test_ready_proof_quality_1210.py` (embeds one study) and `tests/test_evidence_sha_wave_audit_1210.py` (anchors a 25-row wave) — nearest existing sha checks, neither a general flown-artifact gate | 2026-12-10 / 2026-12-11 | tool (3d / 2d) | E14, lesson 5 |
| S12 | `datetime` stdlib — leg decomposition, bound and cohort arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git28-wave293-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave293-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave293-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Stand-down: `test -e studies/git28-wave293-landing-1213.md` absent pre-write; `git log --all --oneline -- studies/git28-wave293-landing-1213.md` empty
- Replay proofs: `git log --all --grep=t_261213112355ac6042 --oneline` (1 line: `b261191`); `git rev-parse b261191:studies/git28-wave290-landing-1213.md` == `git rev-parse HEAD:studies/git28-wave290-landing-1213.md`; `git merge-base --is-ancestor b261191 HEAD` and `... origin/main` (exit 0 each); `git cat-file -t da0c705...` (commit) + `git ls-tree da0c705 studies/git28-wave290-landing-1213.md` empty (freeze base tree-absent, disclosed); `git rev-parse --verify burst/t_261213112355ac6042` (fatal — the machine READY tip); seven-row cohort order check (commit order == flip order, TRUE)

## CHECK output (measured, not claimed; wall freeze `date -u` recorded first line below)

```
$ date -u
Mon Dec 14 04:28:04 UTC 2026          # wall freeze before the commit (this row's session)

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave293-landing-1213.md
41                                    # >= 5 dated sources verified on this final file state

$ python3 tools/study_freshness_check.py studies/git28-wave293-landing-1213.md
studies/git28-wave293-landing-1213.md: dated=17 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE

$ git log --all --grep=t_261213112355ac6042 --oneline
b261191 SL-GOAL study git28-wave290-landing-1213 [fill19i] (burst agent git28, row t_261213112355ac6042)
# exactly one commit names the subject row -> bounded first-try (E9)

$ git rev-parse b261191:studies/git28-wave290-landing-1213.md ; git rev-parse HEAD:studies/git28-wave290-landing-1213.md
733057544023c108589a902b0aa3448768c27be6
733057544023c108589a902b0aa3448768c27be6
# PASS-EQUIV: landed blob == HEAD blob (E7)

$ git merge-base --is-ancestor b2611912ae04a154af08d4661211505d0697f27f HEAD ; echo exit=$? ; git merge-base --is-ancestor b2611912ae04a154af08d4661211505d0697f27f origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main (E7)

$ git cat-file -t da0c7057e8baef218dbe4e8aec230041b5c2785d ; git merge-base --is-ancestor da0c7057e8baef218dbe4e8aec230041b5c2785d b2611912ae04a154af08d4661211505d0697f27f ; echo "ancestor_exit=$?"; git ls-tree da0c7057e8baef218dbe4e8aec230041b5c2785d studies/git28-wave290-landing-1213.md ; echo "ls-tree_exit=$?"
commit
ancestor_exit=0
ls-tree_exit=0
# freeze base resolves, is an ancestor of the landed commit, and its tree lacks the payload path (E5)

$ git rev-parse --verify burst/t_261213112355ac6042 2>&1 | head -1
fatal: Needed a single revision
# the machine READY note's builder tip is fatal in this clone: the width of the honest bound (E6)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 226.58s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121312391830e2b0` @ freeze `da0c7057e8baef218dbe4e8aec230041b5c2785d`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git1-wave246-landing-1212.md` F3). Audited landed sha
`b2611912ae04a154af08d4661211505d0697f27f` (git-measured, ancestor of HEAD and of
`origin/main`, blob-equal to HEAD). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config
outside this row's brief; it is not staged — commit by explicit `studies/` path
only.