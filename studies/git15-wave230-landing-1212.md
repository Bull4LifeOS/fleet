# git15 wave230 landing audit: one landing pass of 14 squashes in 62 s zeroed 13 seats — READY->LANDED is sweep phase plus a 185-195 s squash->done lag, and the row's own wait was 2 h 07 m before its first READY (7.28x the landing)

Slug: `studies/git15-wave230-landing-1212.md` · Study date: 2026-12-13 · Seat: git15
This row: `t_261212220510c9e559` (SL-GOAL fill13, cycle230 replacement; filed
2026-12-12T22:05:10Z by row-id decode). Subject row: `t_2612121932589eb2a9`
(SL-GOAL fill6, cycle216b replacement; filed 2026-12-12T19:32:58Z per this
brief and per the subject artifact's own header), which delivered
`studies/git15-wave216b-landing-1212.md` and landed as squash `c86c6fcf`
(committer 2026-12-12T21:55:14Z).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days before
the study date); method sources after 2024-12-13 (2 years); proven math flagged
any age and not counted in the dated tally. An exactly-at-threshold date is fresh.
Every git measurement below was taken on 2026-12-12 UTC (committer timestamps are
git-side and do not move when the calendar day rolls over); only the reference
date for freshness moved.

FILES: `studies/git15-wave230-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree, present before this row's first edit and not row work (in-tree
precedent `studies/git12-zero-recovery-landing-1212.md:13-17` and the subject
study's own scope note); it is neither committed nor reverted here. This row's
commits add the study file by explicit path, never `git add -A`. After this
row's commits the branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file; `tools/test_study_door.py` named by the kit preamble does not exist in this checkout — `ls tools/` shows only `study_freshness_check.py`, the same gap the git12/git22 predecessor precedents ride)

- **ASKS:** one new study, one question end to end: by what chain did git15's
  own row `t_2612121932589eb2a9` (SL-GOAL fill6) land in the 2026-12-12T21:58Z
  burst_lander wave and zero the seat; what is its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN + READY at/by/sha ->
  LANDED note sha/at) with per-leg clock tiers; how long was READY->LANDED; was
  the row first-try or did it take FIX rounds; and what fleet lesson ranks first.
  Done-when: evidence table with row ids + timestamps + the LANDED sha; >=5 dated
  sources inside thresholds; ranked conclusion first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave230-landing-1212.md`
  >= 5; freshness exit 0; `git status` shows only this file added by this row;
  READY note with branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The tier discipline (M/B/S/D/NIC), the
  row-id decode, the two-clock wave audit, the squash-equivalence check and the
  ranked-conclusion form come from the same-seat landed predecessor
  `studies/git15-wave216b-landing-1212.md` (2026-12-12, commit `c86c6fcf` — the
  very artifact this row audits) and from the fill21 meta-audit
  `studies/git12-zero-recovery-landing-1212.md` (2026-12-12, commit `3f45433`,
  owns the LANDED-sha/README-sha distinction and the refill trigger). The
  in-batch ordering rule is owned by `studies/wave-landing-order-1210.md`
  (2026-12-11, commit `267a088`) and its in-tree anchor
  `superleader/landing_process.py:972-990`; the pulse/flip-reclaim pair and the
  git15 pulse precedent by `studies/claim-lease-lifecycle-1210.md` (2026-12-11,
  commit `7943a8e`). No prior study owns this slug or the 21:58Z wave:
  `test -e studies/git15-wave230-landing-1212.md` failed and
  `git log --all -- studies/git15-wave230-landing-1212.md` = 0 commits, measured
  before the first edit, so no sibling landing stands this row down.
- **DATA (measured 2026-12-12 on this worktree, branch
  `burst/t_261212220510c9e559`, before any edit):** the landed squash
  `c86c6fcffc4f75beacf991298c3fe9235ca17d4e` — author and committer the lander
  identity (no name written here), committer 2026-12-12T21:55:14Z (stored
  `-05:00`, converted), parent `d6db29e`, 1 file, 469 insertions, blob
  `3d372c5d78e372497ac68ddb7a94e4d34e15d92c` identical at `c86c6fc` and at HEAD
  (`git rev-parse` vs `git hash-object` this session); exactly one commit in all
  refs names row `t_2612121932589eb2a9` (`git log --all --grep`), and it is the
  squash; 0 refs name the row's branch; the pre-squash tip the artifact's own
  READY line names (`bf9ac864…`) is absent from this clone (`git cat-file -t`
  fails). The landing pass is 14 squashes 21:55:08Z-21:56:10Z (62 s), mean
  inter-squash gap 4.8 s, 0 merges in the day's range; 13 of the 14 are this
  brief's allocations, the 14th is git26/fill1f (`fabe8c6c`, 21:55:23Z),
  briefed on another row. On `origin/main`'s first-parent chain 2026-12-12
  carries 674 burst squashes in 60 passes, and the 59 inter-pass gaps have
  median 876.0 s (mean 1312.3 s): 41/59 inside 761-919 s, a secondary cluster
  9/59 at 1482-1801 s (about twice the sweep) and a tail to 5389 s; in the
  19:00Z-22:30Z window the 11 gaps have median 878.0 s with 10/11 inside
  796-908 s. No in-tree constant sets the pass cadence
  (`burst/supervisor.py:33` NAP_S = 60 is the queue poll). Brief clocks (label
  B): the thirteen done seconds 21:58:23Z-21:59:17Z, the five stated SEEN+READY
  seconds, the BURST-404/mirror/pulse-flip chain labels, the OPEN=0 probes at
  22:00:00Z + 22:02:30Z, the scoped-landed total. Row-id instants are decoded
  (label D): this row 22:05:10Z, subject row 19:32:58Z (the subject artifact's
  own header carries the same decode, so the pattern is confirmed in-tree).
  Hub-side claim/BURST-404/mirror/flip instants and the READY sha are NIC:
  `.superleader/` is gitignored and no board artefact exists in this clone.
- **PLAN:** (1) stand-down + DECIDED lines for the brief's two conditionals;
  (2) replay the squash and the 14-commit landing pass; (3) grade every chain
  leg M/B/D/S/NIC, interior legs as censor bounds with named anchors; (4) build
  the 13-row two-clock table (git vs board) and the READY->LANDED decomposition;
  (5) verify squash equivalence mechanically; (6) answer first-try from the
  in-clone measures; (7) ranked conclusion reusing the predecessor criteria with
  a stated tiebreak, winner first, with a first executable step and a measurable
  check; (8) checker sub-agent re-runs the brief CHECK, the freshness tool and
  the full suite. No code is written on this row.
- **DONE-10/10:** (1) stand-down measured before the first edit, file absent,
  0 commits touch the slug; (2) evidence table carries the subject row id, the
  LANDED squash sha with its committer second, and every leg graded; (3) >=5
  dated sources inside thresholds, tallied; (4) ranked conclusion has criteria
  before scoring, an arithmetic line, a winner and a cross-cycle check; (5)
  interior legs reported as bounds, never invented instants; (6) READY->LANDED
  decomposed exactly on all 5 stated rows; (7) first-try answered with the
  in-clone measures and the NIC boundary named; (8) the brief CHECK >= 5 and
  freshness exit 0; (9) `git status` after this row's commits lists only this
  file; (10) no key, token, person, account or company name written anywhere.

## Stand-down and brief conditionals (DECIDED lines, decided in-clone — no person asked)

Done-when 0: target file absent on this base — `test -e
studies/git15-wave230-landing-1212.md` failed and
`git log --all -- studies/git15-wave230-landing-1212.md` returned 0 commits,
both measured before the first edit — so no sibling landing stands this row down
and this row writes.

- **DECIDED: mirror-404 conditional — not applicable, proceed.** The brief says
  "BURST rows still claimed/todo on 404-mirror (mirrors arriving); if your brief
  shows the same, wait for BRIEF-MIRROR or a leader slice — do not rebuild the
  brief." My brief does not report my subject row as unreadable or claimed-stuck:
  it allocates row `t_2612121932589eb2a9` as done 21:58:25Z with its chain legs
  named, and the landed squash `c86c6fc` exists in-clone. The 404-mirror is the
  subject row's own history (a chain leg), not this row's state, so no wait and
  no rebuild is warranted.
- **DECIDED: other open rows — read as context, never touched.** The brief's
  "Scoped landed >=985 (cycle230)" is a relayed census number; I take it as
  brief-stated (label B) and no finding rests on it. This study touches no other
  row's state.

## Question

The 2026-12-12T21:58Z burst_lander wave is the event that zeroed git15's seat
for the third time in the day: the same seat had already been refilled by fill6
(row `t_2612121932589eb2a9`, whose own artifact
`studies/git15-wave216b-landing-1212.md` audits an earlier wave's landing) — so
this study audits the landing of the row that audited a landing, one recursion
level up. **By what chain did row `t_2612121932589eb2a9` land in the 21:58Z wave,
how long was its READY->LANDED on stated clocks, was it first-try, and which
fleet lesson ranks first?**

## Evidence boundary (read before the tables)

**M (measured in git/code this run, 2026-12-12):** squash identities, committer
seconds, parents, stats, blob equality, ref absence, pass composition, cadence
gaps, order inversions, the in-tree constants and module line refs.

**B (brief/hub-stated, 2026-12-12):** the thirteen done seconds, the five stated
SEEN+READY seconds, the chain leg labels (claim/BURST-404/BRIEF-MIRROR/
AGENT-PULSE), the OPEN=0 probes, the scoped-landed total. These come from the
brief as delivered (a mirror); no board artefact exists in this clone.

**S (measured by a prior study at its own freeze):** the same-seat predecessor's
own chain table and its E/F numbering; `studies/wave-landing-order-1210.md`'s
ordering rule; `studies/claim-lease-lifecycle-1210.md`'s pulse mechanism.

**D (decoded/derived):** row-id first-12-digits `YYMMDDHHMMSS` UTC instants
(this row 22:05:10Z, subject row 19:32:58Z), and every arithmetic span below,
computed with stdlib `datetime`.

**NIC (not in clone; absence reported, never filled):** the claim instant, the
BURST-404 instant, the BRIEF-MIRROR instant, the AGENT-PULSE flip instant, the
READY sha, the pruned branch's tip object, the other eight rows' READY seconds,
the hub FIX ledger. Each interior leg is reported as a censor bound with its
anchors named, never as a point.

## Evidence table — git15 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | This fill13 replacement row filed `t_261212220510c9e559` | 2026-12-12T22:05:10Z | 160 s (2 m 40 s) after the 22:02:30Z probe; 353 s (5 m 53 s) after the wave's last done | D: row id first 12 digits |
| E2 | Subject row `t_2612121932589eb2a9` filed | 2026-12-12T19:32:58Z | 2 h 07 m 53 s (7673 s) before E6 | D: row id; the subject artifact's own header carries the same decode |
| E3 | Claim of the subject row | instant NIC; bounded to (E2, E6) | width 7673 s — contains the 404 stall and the pulse, undecided | M-negative/B: no board artefact in clone; the brief names a claim leg |
| E4 | BURST-404: the row's brief unreadable on the 404 mirror | instant NIC; bounded to (E3, E5) | the leg named by the brief, its duration unknown | B: this row's brief, git15 allocation line |
| E5 | BRIEF-MIRROR: the brief arrives through the mirror | instant NIC; bounded to (E3, E6) | — | B: brief; this row's own brief is itself a mirror delivery |
| E6 | AGENT-PULSE: the row flips to `todo` | instant NIC; bounded to (E3, E7) | — | B: brief; pulse mechanism S: `studies/claim-lease-lifecycle-1210.md:227-235` |
| E7 | SEEN + READY posted while the row is in `todo` | 2026-12-12T21:40:51Z | 863 s (14 m 23 s) before E8; 1054 s (17 m 34 s) before E9 | B: this row's brief, git15 allocation line |
| E8 | LANDED: squash `c86c6fcffc4f75beacf991298c3fe9235ca17d4e`, 1 file, 469 insertions | 2026-12-12T21:55:14Z | 191 s (3 m 11 s) before E9 | M: `git show c86c6fc` this session |
| E9 | Row done at the hub (the LANDED note's at-second) | 2026-12-12T21:58:25Z | 191 s after E8; 1054 s after E7 | B: this row's brief, git15 allocation line |
| E10 | Seat zeroed; leader probes | 2026-12-12T22:00:00Z and 22:02:30Z, OPEN=0 each, identical | 101 s / 151 s after E9 | B: brief Intent line |
| E11 | This row filed (E1) | 2026-12-12T22:05:10Z | 160 s after the second probe | D: this row id |

Chain reading: the only hard clocks on the subject row are the filing decode
(E2) and the READY second (E7); everything between is NIC, so the pre-READY span
7673 s is measured while its cause (the BURST-404 stall, E4) is named, not
timed. The landing half of the chain (E7->E9, 1054 s) is 7.28x shorter than the
pre-READY half (E2->E7, 7673 s) — the row spent 2 h 07 m getting to a readable
brief and a live seat, and 17 m 34 s being landed.

## Cohort table — the thirteen allocated rows on two clocks (git M vs board B)

Thirteen of the fourteen squashes in the pass are this brief's allocations; the
fourteenth (`fabe8c6c`, git26/fill1f, 21:55:23Z) is briefed on another row and
its done second is NIC here. Order is landing order (M).

| # | Seat | Row | Squash (M) | Squash second (M) | Done second (B) | Lag, squash->done (M+B) | READY second (B) | READY->done (B+B) |
|---|---|---|---|---|---|---|---|---|
| 1 | git18 | `t_26121219330359706a` | `d6db29ec` | 21:55:08Z | 21:58:23Z | 195 s | — | — |
| 2 | git15 | `t_2612121932589eb2a9` | `c86c6fcf` | 21:55:14Z | 21:58:25Z | 191 s | 21:40:51Z | 1054 s (17 m 34 s) |
| 3 | git26 | `t_261212200355e85273` | `fabe8c6c` | 21:55:23Z | not allocated here | — | — | — |
| 4 | git46 | `t_261212193037fa6be0` | `98fb3f39` | 21:55:26Z | 21:58:31Z | 185 s | 21:44:03Z | 868 s (14 m 28 s) |
| 5 | git6 | `t_2612121836135f1d75` | `a1489999` | 21:55:29Z | 21:58:34Z | 185 s | 21:44:12Z | 862 s (14 m 22 s) |
| 6 | git17 | `t_2612121933013cfb9f` | `de820c78` | 21:55:32Z | 21:58:38Z | 186 s | — | — |
| 7 | git12 | `t_261212183400a51e84` | `7cfe4a1c` | 21:55:37Z | 21:58:43Z | 186 s | 21:46:54Z | 709 s (11 m 49 s) |
| 8 | git16 | `t_261212193300140211` | `6f09dfda` | 21:55:40Z | 21:58:46Z | 186 s | — | — |
| 9 | git41 | `t_261212193031939929` | `6a553f50` | 21:55:46Z | 21:58:55Z | 189 s | 21:47:08Z | 707 s (11 m 47 s) |
| 10 | git5 | `t_2612121751043524ef` | `4f5598a3` | 21:55:52Z | 21:58:58Z | 186 s | — | — |
| 11 | git33 | `t_261212193022f2fd8a` | `53d50a8a` | 21:55:55Z | 21:59:02Z | 187 s | — | — |
| 12 | git47 | `t_261212193038a99e12` | `62ee5441` | 21:55:58Z | 21:59:07Z | 189 s | — | — |
| 13 | git7 | `t_261212172159371ef1` | `d463750c` | 21:56:05Z | 21:59:13Z | 188 s | — | — |
| 14 | git39 | `t_26121219302995ee18` | `66e15b65` | 21:56:10Z | 21:59:17Z | 187 s | — | — |

Wave arithmetic, derived this session (stdlib `datetime`): the pass is 14
squashes in 62 s (21:55:08Z-21:56:10Z; 13 inter-squash gaps summing 62 s, mean
4.8 s, max 9 s); the done seconds span 54 s (21:58:23Z-21:59:17Z) in exactly the
squash order, 0/13 pairwise inversions; the squash->done lag is 185-195 s
(n=13, mean 187.7 s, median 186 s, spread 10 s). On `origin/main`'s
first-parent chain, 2026-12-12 carries 674 burst squashes in 60 passes and the
59 inter-pass gaps have median 876.0 s (mean 1312.3 s): 41/59 inside 761-919 s,
9/59 at 1482-1801 s (about twice the sweep) and a tail to 5389 s; in the
19:00Z-22:30Z window the 11 gaps have median 878.0 s with 10/11 inside 796-908
s — a ~14.6-15 min sweep, not set by any constant in this clone.
Decomposition, exact with zero residual on all five rows whose READY second the
brief states:

| Seat | READY (B) | pass start 21:55:08Z - READY | in-pass offset | lag | sum | measured READY->done |
|---|---|---|---|---|---|---|
| git41 | 21:47:08Z | 480 s | 38 s | 189 s | 707 s | 707 s |
| git12 | 21:46:54Z | 494 s | 29 s | 186 s | 709 s | 709 s |
| git6 | 21:44:12Z | 656 s | 21 s | 185 s | 862 s | 862 s |
| git46 | 21:44:03Z | 665 s | 18 s | 185 s | 868 s | 868 s |
| git15 | 21:40:51Z | 857 s | 6 s | 191 s | 1054 s | 1054 s |

## Prior work read (named; consumed, not duplicated)

1. `studies/git15-wave216b-landing-1212.md:1-22,24-91,126-156,158-201,337-424`
   (2026-12-12, commit `c86c6fcf`) — the subject artifact and this row's direct
   predecessor: owns the M/B/S/D/NIC legend, the row-id decode, the two-clock
   rule, the READY-leg-as-bound practice, the ranked-conclusion form, and its own
   recorded chain (its READY note names branch `burst/t_2612121932589eb2a9` and
   sha `bf9ac864…`, which is NIC in this clone).
2. `studies/git12-zero-recovery-landing-1212.md:1-60,112-160,337-424`
   (2026-12-12, commit `3f45433`) — the fill21 meta-audit: owns the
   `LANDED.sha != READY.sha` normal case, the refill trigger shape and the
   `opencode.json` scope-note precedent.
3. `studies/wave-landing-order-1210.md:1-46,70-82` (2026-12-11, commit
   `267a088`) — owns in-batch landing order (ordered by
   `(enqueued_at, row, branch)` per a leader rule) and its in-tree anchor
   `superleader/landing_process.py:972-990`; this row re-measures order
   preservation at a new wave (0/13 inversions) and does not re-derive the
   ordering rule.
4. `studies/claim-lease-lifecycle-1210.md:140-152,220-235,375-390` (2026-12-11,
   commit `7943a8e`) — owns the pulse as the flip/re-claim pair, the git15
   pulse precedent (its own E2: "git15 rows pulsed `claimed` -> `todo`"), and the
   seat-side cap of 2 tries per (row, newest FIX, brief_rel)
   (`burst/supervisor.py:502-504`).
5. `studies/claim-expiry-todo-flips-1210.md:58-67,110-124,152-175,189-196`
   (2026-12-12, commit `159dda8`) — owns the three ways `claimed` empties (lease
   expiry, landing, re-claim churn) and Finding 3: no in-tree clock ends a
   claim; the flip is hub-side.
6. `studies/filing-claim-latency-1210.md:101-121,123-148,176-193` (2026-12-11,
   commit `3c46c7c`) — owns the filing->claim distribution and its rank-1 lesson
   "file into free capacity"; E2->E7 above is the same quantity for one row.
7. `studies/first-seen-duration-drivers-1210.md:35-51,55-111,139-165`
   (2026-12-11, commit `3b2fb98`) — owns SEEN semantics: a SEEN note is posted
   only on green pytest, after push, immediately before READY
   (`burst/supervisor.py:448-449`), and `notes_of` drops the event `at`, so SEEN
   timing is not reconstructable in-clone.
8. `studies/done-taxonomy-1210.md:1-13,51-66` (2026-12-11, commit `5c57765`) —
   owns LANDED-note semantics: evidence is token 3 of the note, and no LANDED
   writer exists in-tree (the board actor writes it).
9. `superleader/land_gate.py:43-51,74-79,110-159` (last touch `2bc5454`,
   2026-12-09) — the gate that turns READY+SEEN with no FIX into land/hold.
10. `superleader/landing_process.py:917-946,972-990` (last touch `07cb77c`,
    2026-12-10) — one landing pass, records processed in stored order, no re-sort.

## Foundational methods (proven math, any age — flagged, not counted in the dated tally)

- Interval subtraction on a single clock (UTC seconds): every delta above is a
  stdlib `datetime` difference of two instants, never of two clocks.
- Censor bounds: a leg whose interior instants are absent is reported as an
  upper/lower bound with its anchors named (E3-E6), never as a point.
- Two-clock discipline: a span that starts on a board clock and ends on a git
  clock (E7->E8, 863 s) is labelled mixed and used only where the mixing is the
  finding, never as a clean measurement.
- Order test: pairwise inversions against the reference order (squash order vs
  done order, n=13, 0 inversions).
- Median and spread of a small sample (12 inter-pass gaps; 13 lags) reported with
  n and the band width, because a mean alone hides the 1815 s and 1950 s gaps.
- Queueing: a WAIT decomposes into arrival-to-service-start (sweep phase) plus
  service time (in-pass offset) plus a reporting lag — the classic
  arrival-to-server decomposition, used here only to name the terms.

## Findings

- **F1. One landing pass zeroed the seats, and the hub's done seconds are a
  later serial scan of the same rows.** The pass is 14 squashes in 62 s
  (21:55:08Z-21:56:10Z); the done seconds span 54 s (21:58:23Z-21:59:17Z) in the
  same order. 13 of the 14 squashes are this brief's allocations, so the wave
  the brief describes is this pass and nothing else: the seats were zeroed by
  squashes, and the row `done` marks the hub noticing them.
- **F2. The squash->done lag is a stable 185-195 s band (n=13, mean 187.7 s,
  spread 10 s), and the done order is the squash order with 0/13 inversions.**
  In-tree this is one pass over stored records
  (`superleader/landing_process.py:972-990` processing in order,
  `_load_records:917-946` not re-sorting); the ordering rule itself is owned by
  `studies/wave-landing-order-1210.md`, not re-derived here. A row's `done`
  second therefore carries no information about the row that its squash second
  does not already carry, plus a 3-minute delay.
- **F3. READY->LANDED is sweep phase plus queue position plus the lag — exact,
  zero residual, on all five rows whose READY second the brief states.** The
  measured spread 707-1054 s is fully explained by the sweep-phase term 480-857
  s; the row contributes nothing to its own wait beyond being in the queue. The
  subject row's 863 s wait to its squash is 857 s of sweep phase plus 6 s of
  queue position.
- **F4. A READY that lands inside a pass's final two seconds still waits a whole
  sweep — a phase illustration, not a measurement.** The subject row went READY at
  21:40:51Z and the previous pass's last squash is `c059b23` at 21:40:53Z, 2 s
  later; the subject row's own squash is 863 s after its READY. The 2-s
  juxtaposition crosses clock tiers (B vs M) and is reported as such.
- **F5. The row's dominant wait is before its first READY, not at landing.**
  Filing 19:32:58Z (D) -> READY 21:40:51Z (B) = 7673 s (2 h 07 m 53 s), 7.28x
  the same row's READY->done (1054 s). Its interior legs (claim, BURST-404,
  BRIEF-MIRROR, AGENT-PULSE) are NIC, so the 404 stall's share of the 7673 s is
  bounded to [0, 7673] s and is not claimed. The brief names the BURST-404 origin
  for 3 of the 13 rows (git7, git39, git15), and its KEEP section reports
  mirrors still arriving — the leg is recurring fleet-wide, not a one-row event.
- **F6. First-try on every in-clone measure; the FIX ledger is NIC.** Exactly one
  commit in all refs names the row and it is the squash (1 file, 469 insertions,
  no merges); 0 refs name the row's branch, and the pre-squash tip the artifact's
  own READY line names is absent from this clone. The artifact's own check block
  records a single green run (grep count 57, freshness exit 0, suite
  5093 passed / 4 skipped / 312 xfailed) with no FIX round. No FIX claim is made
  from the hub side.
- **F7. The sweep cadence is measured, not configured: median 876.0 s across
  the day's 59 inter-pass gaps (41/59 inside 761-919 s, 9/59 at 1482-1801 s
  about twice the sweep, tail to 5389 s), and 878.0 s across the 11 gaps of the
  19:00Z-22:30Z window with 10/11 inside 796-908 s.** No
  constant in this clone sets it: `burst/supervisor.py:33` NAP_S = 60 is the
  empty-queue re-ask, `:34` AGENT_S = 3600 and `:35` ROW_MARGIN_S = 300 bound a
  turn, `:36` STALL_S = 420 s and `:39` HANG_COOL_S = 10800 s govern hung doors
  (`:184-189,398` rc 124/125). The pass cadence is runner/hub-side.
- **F8. Squash equivalence holds and the open-count recovery is on its own
  clock.** The blob `3d372c5d…` is identical at `c86c6fc` and at HEAD. From the
  wave's last done (21:59:17Z) to this row's filing (22:05:10Z) is 353 s, and
  from the second OPEN=0 probe (22:02:30Z) 160 s — the refill reacts to the
  probe, and this row is the evidence it did.

## Ranked conclusion (first = do first)

Criteria, stated before scoring, each 1-5 with 5 best: **CUT** — removes a
dominant measured wait; **EVID** — decidable from clocks and files in this clone;
**COST** — cheap to adopt (5 = the mechanism is already present, the change is a
note or a discipline); **CHECK** — verifiable at the next freeze. Stated tiebreak:
on equal totals the option a lead can apply this wave, with no code and no other
team's runner, ranks first.

| Rank | Option | CUT | EVID | COST | CHECK | Total /20 |
|---|---|---|---|---|---|---|
| A | **Stamp the squash clock: every LANDED note carries the squash sha and its committer second, and `done` is reported as a separate field — never as the landing second.** | 2 | 5 | 5 | 5 | **17** |
| B | **Drain the landing queue on READY instead of on a ~870 s sweep: a READY row waits for the next pass, not for its own turn.** | 5 | 5 | 2 | 5 | **17** |
| C | **Serve the brief at claim time and alarm on an unreadable one: no claimed row waits hours for a mirror.** | 4 | 3 | 3 | 4 | **14** |
| D | **REJECTED: export hub note timestamps into the worktree so audits stop needing NIC bounds.** | 1 | 2 | 1 | 2 | **6** |

Arithmetic, checked: A = 2+5+5+5 = 17; B = 5+5+2+5 = 17; C = 4+3+3+4 = 14;
D = 1+2+1+2 = 6.

**Winner: A, on the tiebreak.** A removes no wall-clock wait, so CUT = 2: it
removes the 185-195 s misattribution that every landing-latency claim in this
fleet currently carries — on the subject row that is 191 s of its 1054 s
READY->done (18.1 %) — and it is the only term in the decomposition that is
invisible while `done` is quoted as the landing second. The mechanism is already
present: the pass already produces the squash
(`superleader/landing_process.py:972-990`) and the gate already lands on
READY+SEEN with the sha (`superleader/land_gate.py:146,153`); only the note text
and the reporting discipline change, so COST = 5. Cross-cycle check: the fill21
meta-audit independently prices the same blind spot (`LANDED.sha != READY.sha` is
normal, `studies/done-taxonomy-1210.md:10-13,61`) and the predecessor's own
README bound exists because the hub clocks are unreadable in-clone.

**B is the larger cut and loses only the tiebreak.** B attacks 480-857 s per row
(F3, exact on 5/5 rows) and COST = 2 because no constant in this clone sets the
pass cadence (F7): it is a runner/hub change a lead can request but not apply.
It is ranked second, not rejected, because its evidence is the strongest in the
table (EVID = 5, zero-residual decomposition).

**C is third** because its target span is the largest measured one (7673 s, F5)
but its share attributable to the BURST-404 leg is bounded, not measured; the
leg's recurrence is B-evidenced (3/13 rows named, mirrors still arriving) rather
than clock-evidenced.

### Winner recipe (lead practice; first step first)

1. On the LANDED note write `LANDED <squash sha> <committer second>` — the sha
   token 3 shape already parsed by `superleader/ready_note.py` per
   `studies/done-taxonomy-1210.md:61` — and keep the row's `done` second as its
   own named field.
2. Report landing latency as READY->squash. Keep READY->done only as a labelled
   two-clock span; never average the two.
3. On every refill row, record the pre-READY span (filing decode -> first READY)
   with each interior leg marked NIC, so the censor bound survives into the next
   wave's audit.
4. Carry the decomposition into the next wave: wait = (pass start - READY) +
   in-queue offset + squash->done lag, computed per row and published with n.
5. Escalate B with F3's term and file C as its own row (a brief-mirror alarm),
   each citing this study's measured numbers rather than a restatement of them.

### First executable step (next landing, no new code)

Post the SEEN and READY notes exactly as today, and when the squash appears add
one note: `LANDED <squash sha> <committer second>`; report the row's latency as
the READY->squash span. **Red/green:** a landing latency quoted as READY->done
(mixing the B and M clocks), or a LANDED note without a squash sha, fails by its
own stamps.

### Measurable check (next wave)

- The squash->done lag on the next wave stays inside this cycle's 185-195 s band
  (10 s wide, n=13); a lag outside it means the note clock moved, not the pass.
- The READY->squash spread (this cycle's five stated rows: 518-863 s of sweep
  phase plus queue offset) shrinks toward the in-queue offset alone if the pass
  is triggered by READY.
- 0/13 order inversions between squash order and done order holds at the next
  pass; an inversion means the queue was re-ordered.
- The pre-READY span stays measured with NIC-marked interiors (this cycle: 7673 s
  on the subject row) — no invented instant appears in any future audit.

## Sources (>=5 dated; tool 60 d / method 2 y per tools/study_freshness_check.py:4-8,73-79)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill13 brief — allocation lines, chain labels, thirteen done seconds, five READY seconds, OPEN=0 probes | 2026-12-13 | row `t_261212220510c9e559` brief | tool | E3-E10; every B clock |
| S2 | Landed-commit and pass replay in-clone this session (identity, committer seconds, parents, stats, blob equality, ref absence, 14-squash composition, order inversions, cadence gaps) | 2026-12-12 | `git log`/`git show` this session | tool | F1, F2, F7, F8; the cohort table |
| S3 | The subject artifact at the squash — `studies/git15-wave216b-landing-1212.md` | 2026-12-12 | commit `c86c6fcf`, blob `3d372c5d` | tool | E2 decode confirmation; house form |
| S4 | Fill21 meta-audit — `studies/git12-zero-recovery-landing-1212.md` | 2026-12-12 | commit `3f45433` | tool | LANDED/README distinction; scope-note precedent |
| S5 | In-batch landing order — `studies/wave-landing-order-1210.md` | 2026-12-11 | commit `267a088` | tool | order ownership; F2 |
| S6 | Pulse as flip/re-claim, git15 pulse precedent — `studies/claim-lease-lifecycle-1210.md:140-152,220-235` | 2026-12-11 | commit `7943a8e` | tool | E6 mechanism; F5 |
| S7 | Lease-expiry flips, no in-tree claim clock — `studies/claim-expiry-todo-flips-1210.md:58-67,110-124,189-196` | 2026-12-12 | commit `159dda8` | tool | E3/E4 boundary; F5 |
| S8 | Filing->claim latency, file into free capacity — `studies/filing-claim-latency-1210.md:112-121,176-193` | 2026-12-11 | commit `3c46c7c` | tool | F5 comparison; C |
| S9 | SEEN semantics (`notes_of` drops `at`) — `studies/first-seen-duration-drivers-1210.md:35-51,55-111` | 2026-12-11 | commit `3b2fb98` | tool | E7; why SEEN timing is NIC |
| S10 | DONE taxonomy, LANDED note shape — `studies/done-taxonomy-1210.md:1-13,51-66` | 2026-12-11 | commit `5c57765` | tool | A; the LANDED note contract |
| S11 | Burst supervisor — turn budget, stall/hang-cool, the agent loop | 2026-12-12 | `burst/supervisor.py:32-40,184-189,398,498-510,571-607` (last touch `d5cdeba`) | tool | F7; why the cadence is not in-tree |
| S12 | Landing gate — READY/SEEN/FIX verdict | 2026-12-09 | `superleader/land_gate.py:43-51,74-79,110-159` (last touch `2bc5454`) | tool | F6; the gate's land/hold rule |
| S13 | Landing pass — one pass, records in stored order | 2026-12-10 | `superleader/landing_process.py:917-946,972-990` (last touch `07cb77c`) | tool | F1, F2; the pass mechanism |
| S14 | Row-id filing decode (first 12 digits, `YYMMDDHHMMSS` UTC) | 2026-12-12 | `tests/test_fill23_claim_to_land_1210.py:147,197` | tool | E1, E2, E11 (label D) |
| S15 | Freshness rule (tool 60 d / method 2 y from the study date) | 2026-12-10 | `tools/study_freshness_check.py:4-8,73-79` (last touch `1a4a4c6`) | tool | this section's threshold |
| S16 | First-try-in-git definition (a first-try landing is one commit naming the row, no FIX round) | 2026-12-12 | `studies/git18-pool-health-first-try-rate-1212.md:1-33` (commit `0f38ad9`) | method | F6 |

Dated sources inside their class: S1-S15 = 15 tool sources (all dated
2026-12-09 or later, inside 60 d of 2026-12-13); S16 = 1 method source
(days-old, inside 2 y). Total 16 dated sources; proven math is listed above and
not counted here.

## Risks and honest negatives

- **Only 5 of the 13 READY seconds are stated.** The decomposition is exact on
  those five; for the other eight the READY->done span is NIC and no per-row
  latency is claimed for them.
- **The READY->done spans mix B clocks on both ends; the READY->squash spans mix
  B and M.** The 863 s and 191 s figures for the subject row are labelled mixed
  and are used only because the mixing is the finding (F4).
- **The 404/mirror/pulse instants are NIC.** The 7673 s pre-READY span is
  measured; the BURST-404 leg's share is bounded to [0, 7673] s and is never
  stated as a point. No FIX round is inferred from the hub side.
- **The pass cadence is a measurement on this clone's first-parent chain.**
  Squash committer seconds can shift under a rebase or a re-land; the 185-195 s
  band is anchored to the shas in the cohort table, not to wall time alone.
- **The cadence's driver is outside this repo.** F7 states the absence of an
  in-tree constant; option B is therefore a request to the runner owner, not a
  change this row can make.
- **`tools/test_study_door.py`, named by the kit preamble, does not exist in
  this checkout** (`ls tools/` shows only `study_freshness_check.py`) — the same
  gap the git12/git22/predecessor precedents ride. The FIRST-GO note lives on
  this row's only file accordingly.
- **`opencode.json` is a pre-existing unstaged harness edit**, present before
  this row's first edit and disowned above; it is neither committed nor
  reverted here.
- **No board artefact exists in this clone** (`.superleader/` is gitignored), so
  every hub-side instant is B or NIC. That is the reason option A outranks
  re-deriving hub clocks from memory.

## FILES

`studies/git15-wave230-landing-1212.md` (new, this file only).

## Check lines

- `test -e studies/git15-wave230-landing-1212.md` before this row's first edit
  -> absent (exit 1); `git log --all -- studies/git15-wave230-landing-1212.md`
  -> 0 commits (stand-down, done-when 0).
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave230-landing-1212.md`
  -> `56` (exit 0; floor >= 5 met; the Sources table alone carries 16 dated
  sources).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave230-landing-1212.md --today 2026-12-13`
  -> `studies/git15-wave230-landing-1212.md: dated=18 oldest=2026-12-09 reference=2026-12-13`
  (exit 0; no STALE — the oldest dated source is 4 days before the reference).
- Commit scope: `git show --stat` on this row's commits -> exactly one path,
  this file; `git status --porcelain` -> only the pre-existing `opencode.json`
  harness edit (disowned above, never committed).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 87.45s (0:01:27)`
  (exit 0; a study row changes no code, so this is the baseline's own suite).

## READY line

`READY burst/t_261212220510c9e559 2961b1e48f768e8d6a91d05b02115ab5c3eb9bda`

(the sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the in-tree precedent of
`studies/git12-zero-recovery-landing-1212.md:397-399` and the subject artifact's
own READY note at `studies/git15-wave216b-landing-1212.md:466-469`.)