# git15 wave242 landing audit: a 2-squash pass in 5 s zeroed git15+git42 — READY->squash 729 s is 747 s of sweep phase minus an 18 s post-pass READY, the squash->done lag fell to 124 s (prior wave: 185-195 s), and the dominant wait is again pre-READY (8576 s, 10.05x the landing)

Slug: `studies/git15-wave242-landing-1212.md` · Study date: 2026-12-13 · Seat: git15
This row: `t_261213004955492a39` (SL-GOAL fill2e, cycle242 replacement; filed
2026-12-13T00:49:55Z by row-id decode). Subject row: `t_261212220510c9e559`
(SL-GOAL fill13, cycle230 replacement; filed 2026-12-12T22:05:10Z by row-id
decode), which delivered `studies/git15-wave230-landing-1212.md` and landed as
squash `196ca4986e748ab563367ccd9975d0327d40558c` (committer
2026-12-13T00:40:15Z, converted from the stored `-05:00`).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days
before the study date); method sources after 2024-12-13 (2 years); proven math
flagged any age and not counted in the dated tally.

FILES: `studies/git15-wave242-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree, present before this row's first edit and not row work (measured
by `git status` at row start; in-tree precedent
`studies/git15-wave230-landing-1212.md:21-26`); it is neither committed nor
reverted here. This row's commits add the study file by explicit path, never
`git add -A`. After this row's commits the branch diff vs base lists exactly
one path, this file.

## Freeze times (stated once, never pooled)

- **Hub/brief freeze (tier B):** subject done `00:42:19Z`, SEEN+READY in todo
  `00:28:06Z` sha `504fe254a04e`, paired git42 done `00:42:26Z` / READY
  `00:30:20Z` sha `4c671965d222`, leader probes `00:45:30Z` + `00:47:37Z`
  (OPEN=0 each, identical), scoped landed >=1048 (cycle242). The brief gives
  times without a date; the date 2026-12-13 is inferred from sequence
  (READY < squash < done < probes < this row's 00:49:55Z filing, all on the
  same morning) and confirmed by the git committer date of the squash (tier
  M). No finding rests on the scoped-landed total.
- **Git freeze (tier M):** HEAD `515968e353b54325358e1757e39c21c7df61283f`,
  committer 2026-12-13T01:10:19Z (converted from `2026-12-12T20:10:19-05:00`).
- **Wall-clock freeze (tier M):** first measurement this session
  2026-12-13T01:18:38Z (`date -u`); every git measurement below was taken at
  or after that freeze on this worktree.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file; `tools/test_study_door.py` named by the kit preamble does not exist in this checkout — `ls tools/` shows only `study_freshness_check.py`, the same gap the wave230 predecessor rides at `studies/git15-wave230-landing-1212.md:28,464-467`)

- **ASKS:** one new study, one question end to end: by what chain did git15's
  own row `t_261212220510c9e559` (SL-GOAL fill13) land in the 2026-12-13T00:42Z
  burst_lander wave and zero the seat; its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line + READY at/by/sha -> LANDED note
  sha/at) with per-leg clock tiers; READY->LANDED latency; first-try or
  FIX-rounds; >=5 dated sources; ranked fleet lesson, first = do first.
  Done-when: evidence table with row ids + timestamps + LANDED sha; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave242-landing-1212.md`
  >= 5; `git status` shows only this file added by this row; READY note with
  branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The tier discipline (M/B/D/S/NIC), the
  row-id decode, the two-clock decomposition (sweep phase + in-pass offset +
  squash->done lag) and the ranked-conclusion form come from the same-seat
  landed predecessor `studies/git15-wave230-landing-1212.md` (2026-12-13,
  commit `196ca49` — the very artifact this row's subject delivered) and the
  paired-seat landing `studies/git42-wave228-landing-1212.md` (2026-12-13,
  commit `7018b61`). No prior study owns this slug or the wave242 pass:
  `test -e studies/git15-wave242-landing-1212.md` failed and
  `ls studies/*wave242*` = 0 files, measured before the first edit, so no
  sibling landing stands this row down.
- **DATA (measured 2026-12-13 on this worktree, branch
  `burst/t_261213004955492a39`, before any edit):** the landed squash
  `196ca4986e748ab563367ccd9975d0327d40558c`, parent
  `a4e7b78a098650b7023affbcb6b48c713e0e7f8f`, 1 file, 503 insertions, committer
  2026-12-13T00:40:15Z (stored `-05:00`, converted); blob
  `91e2b7621a3e806a7a5b6e57b27245eb4e5ceab8` identical at the squash, at HEAD
  and by `git hash-object` this session; exactly one commit in all refs names
  row `t_261212220510c9e559` (`git log --all --grep`) and it is the squash; 0
  refs name the row's branch; both the brief READY sha `504fe254a04e` and the
  artifact-internal builder sha (`studies/git15-wave230-landing-1212.md:498`)
  are absent from this clone (`git cat-file -t` fails on both). The landing
  pass is 2 squashes in 5 s (00:40:15Z git15, 00:40:20Z git42), preceded by a
  20-squash pass ending 00:27:48Z (125 s) and followed by singleton passes at
  00:55:45Z and 01:10:19Z; inter-pass gaps over the last 80 first-parent
  commits (break at >300 s, n=14 gaps) have median 855.5 s, range 314-925 s.
  Brief clocks (label B): done 00:42:19Z, SEEN+READY 00:28:06Z sha
  `504fe254a04e`, probes 00:45:30Z + 00:47:37Z. Row-id instants are decoded
  (label D): subject 2026-12-12T22:05:10Z, this row 2026-12-13T00:49:55Z.
  Hub-side claim/BURST-404/mirror/pulse instants and the hub FIX ledger are
  NIC: `.superleader/` is gitignored (`.gitignore:8`) and no board artefact
  exists in this clone.
- **PLAN:** (1) stand-down + DECIDED lines; (2) replay the squash and the
  surrounding passes on the first-parent chain; (3) grade every chain leg
  M/B/D/S/NIC, interior legs as censor bounds with named anchors; (4) decompose
  READY->LANDED exactly on both stated rows (git15 + paired git42); (5) answer
  first-try from the in-clone measures; (6) ranked conclusion reusing the
  predecessor criteria with a stated tiebreak, winner first; (7) checker
  sub-agent re-runs the brief CHECK, the freshness tool and the full suite.
  No code is written on this row.
- **DONE-10/10:** (1) stand-down measured before the first edit, file absent,
  0 wave242 slugs; (2) evidence table carries the subject row id, the LANDED
  squash sha with its committer second, and every leg graded; (3) >=5 dated
  sources inside thresholds, tallied; (4) ranked conclusion has criteria
  before scoring, an arithmetic line, a winner and a cross-cycle check;
  (5) interior legs reported as bounds, never invented instants; (6)
  READY->LANDED decomposed exactly on both stated rows; (7) first-try answered
  with the in-clone measures and the NIC boundary named; (8) the brief CHECK
  >= 5 and freshness exit 0; (9) `git status` after this row's commits lists
  only this file by this row; (10) no key, token, person, account or company
  name written anywhere.

## Stand-down and brief conditionals (DECIDED lines, decided in-clone — no person asked)

Done-when 0: target file absent on this base — `test -e
studies/git15-wave242-landing-1212.md` failed and `ls studies/*wave242*`
returned 0 files, both measured before the first edit — so no sibling landing
stands this row down and this row writes.

- **DECIDED: mirror-404 conditional — not applicable, proceed.** The brief
  says BURST rows claimed on the 404-mirror are watch-only and, if this row's
  brief showed 404, to wait for BRIEF-MIRROR or a leader slice. My brief is
  readable and allocates the subject row as done 00:42:19Z with its SEEN+READY
  second stated; the landed squash `196ca49` exists in-clone. The 404-mirror
  is other rows' state, not this row's, so no wait and no rebuild.
- **DECIDED: other open rows — read as context, never touched.** The brief's
  "Scoped landed >=1048 (cycle242)" is a relayed census number (tier B); no
  finding rests on it. This study touches no other row's state.

## Question

The 2026-12-13T00:42Z burst_lander wave zeroed git15's seat for the fourth
time in the visible chain (fill6/wave216b subject, fill13/wave230 subject,
this fill2e/wave242 subject — each time the seat's own study row landed and a
replacement was filed minutes later). **By what chain did row
`t_261212220510c9e559` land in the 00:42Z wave, how long was its
READY->LANDED on stated clocks, was it first-try, and which fleet lesson
ranks first?**

## Evidence boundary (read before the tables)

**M (measured in git/code this run, 2026-12-13):** squash identities,
committer seconds, parents, stats, blob equality, ref/sha absence, pass
composition and cadence gaps on the first-parent chain, in-tree constants
and module line refs.

**B (brief/hub-stated, 2026-12-13):** the two done seconds, the two
SEEN+READY seconds and READY shas, the OPEN=0 probes, the scoped-landed
total. These come from the brief as delivered (a mirror); no board artefact
exists in this clone.

**S (measured by a prior study at its own freeze):** the wave230 two-clock
decomposition and its 185-195 s lag band (n=13);
`studies/wave-landing-order-1210.md`'s ordering rule;
`studies/claim-lease-lifecycle-1210.md`'s pulse mechanism;
`studies/first-seen-duration-drivers-1210.md`'s SEEN semantics.

**D (decoded/derived):** row-id first-12-digits `YYMMDDHHMMSS` UTC instants
(subject 2026-12-12T22:05:10Z, this row 2026-12-13T00:49:55Z, paired git42 row
2026-12-12T21:46:42Z), and every arithmetic span below, computed with stdlib
`datetime` this session.

**NIC (not in clone; absence reported, never filled):** the claim instant,
the BURST-404 instant (not stated for this row in this brief — contrast the
wave230 subject, whose brief named the leg), the BRIEF-MIRROR instant, the
AGENT-PULSE flip instant, the hub FIX ledger, the lander pass's queue
collection snapshot second. Each interior leg is reported as a censor bound
with its anchors named, never as a point.

## Evidence table — git15 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_261212220510c9e559` filed (SL-GOAL fill13) | 2026-12-12T22:05:10Z | 8576 s (2 h 22 m 56 s) before E6 | D: row id first 12 digits |
| E2 | Claim of the subject row | instant NIC; bounded to (E1, E6) | width 8576 s — interior undecided | M-negative/B: no board artefact in clone; the brief names no claim second for this row |
| E3 | BURST-404: brief unreadable on the 404 mirror | instant NIC; not stated for this row in this brief; bounded to (E1, E5) | duration unknown, bounded to [0, 8576] s | B-negative: this brief allocates the row as done with READY stated; the 404-mirror lines concern other rows |
| E4 | BRIEF-MIRROR: brief arrives through the mirror | instant NIC; bounded to (E1, E6) | — | B: this row's own brief is itself a mirror delivery |
| E5 | AGENT-PULSE: row flips to `todo` | instant NIC; bounded to (E2, E6); the allocation phrasing "SEEN+READY in todo" (B) states the row was in todo at E6 | — | B + S: pulse mechanism `studies/claim-lease-lifecycle-1210.md:227-235` per predecessor |
| E6 | SEEN + READY posted while the row is in `todo`; READY sha `504fe254a04e` | 2026-12-13T00:28:06Z | 729 s (12 m 09 s) before E7; 853 s (14 m 13 s) before E8; 18 s after the previous pass's last squash (mixed B/M) | B: this brief, git15 allocation line; sha absent in clone (M-negative, `git cat-file -t` fails) |
| E7 | LANDED: squash `196ca4986e748ab563367ccd9975d0327d40558c`, 1 file, 503 insertions, parent `a4e7b78a` | 2026-12-13T00:40:15Z | 124 s before E8; first squash of a 2-squash, 5 s pass | M: `git show 196ca49` this session |
| E8 | Row done at the hub (the LANDED note's at-second) | 2026-12-13T00:42:19Z | 124 s after E7; 853 s after E6 | B: this brief, git15 allocation line |
| E9 | Seat zeroed; leader probes | 2026-12-13T00:45:30Z and 00:47:37Z, OPEN=0 each, identical | 191 s / 184 s after E8 (for the two done seconds, 00:42:19Z / 00:42:26Z); probes 127 s apart | B: brief Intent line |
| E10 | This fill2e replacement row filed `t_261213004955492a39` | 2026-12-13T00:49:55Z | 138 s after the second probe; 456 s after E8 | D: this row id |
| E11 | Paired comparator git42: row `t_2612122146425ec989` filed 2026-12-12T21:46:42Z (D); SEEN+READY 2026-12-13T00:30:20Z sha `4c671965d222` (B, sha absent in clone M-negative); squash `7018b615f8d8649330409e3b34e1054b785faf3b` 2026-12-13T00:40:20Z, 1 file, 101 insertions (M); done 2026-12-13T00:42:26Z (B) | see left | READY->squash 600 s; squash->done 126 s; READY->done 726 s; filed->READY 9818 s | D+B+M as labelled per leg; `git show 7018b61` this session |

Chain reading: the only hard clocks on the subject row are the filing decode
(E1), the READY second (E6, B) and the squash second (E7, M); everything
between E1 and E6 is NIC, so the pre-READY span 8576 s is measured while its
cause is named in form (claim/404/mirror/pulse) but not timed. The landing
half (E6->E8, 853 s) is 10.05x shorter than the pre-READY half (E1->E6,
8576 s): the row spent 2 h 22 m 56 s getting to a live READY and 14 m 13 s
being landed.

## Cohort/pass table — the wave242 pass on two clocks (git M vs board B)

The pass is exactly the two squashes this brief allocates, in order. The
preceding pass (20 squashes, 2026-12-13T00:25:43Z-00:27:48Z, 125 s) and the
following singleton passes (00:55:45Z `982aaeea`, 01:10:19Z `515968e3`, the
clone HEAD) frame it; pass boundaries are first-parent gaps >300 s.

| # | Seat | Row | Squash (M) | Squash second (M) | Done second (B) | Lag squash->done (M+B) | READY second (B) | READY->done (B+B) |
|---|---|---|---|---|---|---|---|---|
| 1 | git15 | `t_261212220510c9e559` | `196ca498` | 00:40:15Z | 00:42:19Z | 124 s | 00:28:06Z | 853 s (14 m 13 s) |
| 2 | git42 | `t_2612122146425ec989` | `7018b615` | 00:40:20Z | 00:42:26Z | 126 s | 00:30:20Z | 726 s (12 m 06 s) |

Wave arithmetic, derived this session (stdlib `datetime`): the pass is 2
squashes in 5 s (00:40:15Z-00:40:20Z); the done seconds are 7 s apart
(00:42:19Z-00:42:26Z) in the same order (0 inversions, n=2 — trivial, stated
for completeness, not as evidence); the squash->done lag is 124-126 s (n=2,
spread 2 s), below the wave230 band of 185-195 s (n=13, S). Inter-pass gaps
around this wave: 747 s into this pass (00:27:48Z -> 00:40:15Z), 925 s out
(00:40:20Z -> 00:55:45Z), 874 s to the next. Over the last 80 first-parent
commits the n=14 inter-pass gaps (break >300 s) have median 855.5 s, range
314-925 s — the same ~14-15 min sweep the wave230 audit measured (median
876.0 s, n=59 on 2026-12-12, S), and no in-tree constant sets it
(`burst/supervisor.py:33` NAP_S = 60 is the empty-queue re-ask).
Decomposition, exact with zero residual on both rows whose READY second the
brief states:

| Seat | READY (B) | pass start 00:40:15Z − READY | in-pass offset | lag | sum | measured READY->done |
|---|---|---|---|---|---|---|
| git42 | 00:30:20Z | 595 s | 5 s | 126 s | 726 s | 726 s |
| git15 | 00:28:06Z | 729 s | 0 s | 124 s | 853 s | 853 s |

Phase anchor (mixed B/M, labelled): the previous pass's last squash is at
00:27:48Z (M); git15's READY at 00:28:06Z (B) is 18 s after it and git42's at
00:30:20Z is 152 s after it, so neither READY can have been in that pass and
both waited for the next one — 747 s after the previous pass end, of which
729 s (git15) / 595 s (git42) remained after their READYs. The queue
collection snapshot second inside a pass is NIC, so "missed by 18 s" is
bounded to the last-squash anchor, not claimed against the snapshot.

## Prior work read (named; consumed, not duplicated)

1. `studies/git15-wave230-landing-1212.md:1-26,28-101,160-181,206-225,421-445`
   (2026-12-13, commit `196ca49`) — the subject artifact and this row's direct
   predecessor: owns the M/B/S/D/NIC legend, the two-clock decomposition, the
   185-195 s lag band (n=13) this wave re-measures at n=2, and the
   `opencode.json` scope-note precedent.
2. `studies/git42-wave228-landing-1212.md:1-34` (2026-12-13, commit
   `7018b61`) — the paired seat's prior landing audit and the delivery of the
   comparator row's file; owns that seat's wave228 chain form.
3. `studies/git12-zero-recovery-landing-1212.md` (2026-12-12, commit
   `3f45433`) — owns the `LANDED.sha != READY.sha` normal case and the refill
   trigger shape (per predecessor).
4. `studies/wave-landing-order-1210.md` (2026-12-11, commit `267a088`) —
   owns in-batch landing order and its anchor
   `superleader/landing_process.py:972-990` (re-verified this session at
   `:973-992`, records processed in stored order).
5. `studies/claim-lease-lifecycle-1210.md` (2026-12-11, commit `7943a8e`) —
   owns the pulse as the flip/re-claim pair (per predecessor).
6. `studies/first-seen-duration-drivers-1210.md` (2026-12-11, commit
   `3b2fb98`) — owns SEEN semantics: `notes_of` drops the event `at`
   (re-verified this session at `burst/supervisor.py:102-105`), so SEEN
   timing is not reconstructable in-clone beyond the brief's second.
7. `studies/done-taxonomy-1210.md` (2026-12-11, commit `5c57765`) — owns
   LANDED-note semantics (per predecessor).
8. `superleader/land_gate.py:140-159` (last touch `2bc5454`, 2026-12-09) —
   the gate that lands on SEEN-before-READY with no intervening FIX.
9. `superleader/landing_process.py:917,973-992` (last touch `07cb77c`,
   2026-12-10) — one landing pass, records in stored order, no re-sort.
10. `tools/study_freshness_check.py:1-13` (last touch `1a4a4c6`,
    2026-12-10) — the dated-source freshness rule (tool 60 d / method 2 y).

## Foundational methods (proven math, any age — flagged, not counted in the dated tally)

- Interval subtraction on a single clock (UTC seconds): every delta above is
  a stdlib `datetime` difference of two instants, never of two clocks; spans
  mixing B and M are labelled mixed where used.
- Censor bounds: legs whose interior instants are absent (E2-E5) are reported
  as bounds with anchors named, never as points.
- Queueing decomposition: READY->done = wait-to-pass-start (sweep phase) +
  in-pass offset + squash->done reporting lag; exact, zero residual, n=2.
- Median of a small sample reported with n and range (n=14 gaps), because a
  mean alone hides the 314 s short gap and the 925 s tail.

## Findings

- **F1. A 2-squash pass in 5 s zeroed both seats; the done seconds are a later
  scan of the same two rows.** Squashes 00:40:15Z/00:40:20Z (M), dones
  00:42:19Z/00:42:26Z (B) in the same order. The wave this brief describes is
  this pass and nothing else (pass boundaries on the first-parent chain,
  >300 s breaks this session).
- **F2. The squash->done lag this wave is 124-126 s (n=2) — below the wave230
  band of 185-195 s (n=13, S), so that band is a per-wave measurement, not a
  constant.** n=2 is too small to claim a new band; what holds in both waves
  is the structure: `done` trails the squash by minutes and carries no
  landing information the squash second does not carry first. On the subject
  row the lag is 124 s of its 853 s READY->done (14.5 %).
- **F3. READY->done is sweep phase + queue position + lag — exact, zero
  residual, on both stated rows.** The 595-729 s sweep-phase term (READY to
  pass start) is 82.6-85.5 % of each row's READY->done; the row contributes
  nothing to its own wait beyond being in the queue.
- **F4. Both READYs posted just after the previous pass ended — 18 s (git15)
  and 152 s (git42) after its last squash (mixed B/M) — and therefore waited
  a full sweep.** This is a phase illustration anchored to the last-squash
  second, not to the NIC collection snapshot: even a READY landing seconds
  after a pass pays the whole ~747 s inter-pass gap.
- **F5. The dominant wait is again before the first READY, and larger than
  last cycle's ratio.** Filing -> READY is 8576 s (2 h 22 m 56 s) on the
  subject row = 10.05x its READY->done (853 s); the paired row is 9818 s =
  13.52x its READY->done (726 s). Wave230 measured 7673 s / 7.28x on its
  subject row. The interior legs (claim/404/mirror/pulse) are NIC on this
  row, so no leg's share is claimed; the span itself is measured (D->B).
- **F6. First-try on every in-clone measure; the hub FIX ledger is NIC.**
  Exactly one commit in all refs names the row and it is the squash (1 file,
  503 insertions, no merges); blob identical at squash, HEAD and hash-object;
  0 refs name the row's branch; the brief READY sha `504fe254a04e` and the
  artifact-internal builder sha are both absent from this clone. The subject
  artifact's own check block records a single green run with no FIX round
  (`studies/git15-wave230-landing-1212.md:479-494`). No FIX claim is made
  from the hub side — this is a bounded negative, not an affirmative verdict
  on hub notes.
- **F7. The sweep persists at ~855 s median (n=14, range 314-925 s) and the
  passes around this wave shrink to 2, then 1, then 1 squashes.** No constant
  in this clone sets the cadence (`burst/supervisor.py:33` NAP_S = 60). The
  shrinking tail is a count of queued READYs at those sweeps (M), not a
  claimed cause.
- **F8. The refill reaction is fast and probe-driven.** From the second done
  (00:42:26Z, B) to probe 1 is 184 s, probe 2 follows 127 s later, and this
  replacement row is filed 138 s after probe 2 (456 s after the subject's
  done). The seat was re-filled by a row whose filing decode is itself the
  evidence (D).

## Ranked conclusion (first = do first)

Criteria, stated before scoring, each 1-5 with 5 best (reused from the
wave230 predecessor, `studies/git15-wave230-landing-1212.md:344-349`):
**CUT** — removes a dominant measured wait; **EVID** — decidable from clocks
and files in this clone; **COST** — cheap to adopt (5 = mechanism already
present, change is a note or a discipline); **CHECK** — verifiable at the
next freeze. Stated tiebreak: on equal totals the option a lead can apply
this wave, with no code and no other team's runner, ranks first.

| Rank | Option | CUT | EVID | COST | CHECK | Total /20 |
|---|---|---|---|---|---|---|
| A | **Stamp the squash clock: every LANDED note carries the squash sha and its committer second, and `done` is reported as a separate field — never as the landing second.** | 2 | 5 | 5 | 5 | **17** |
| B | **Drain the landing queue on READY instead of on a ~855 s sweep: a READY row waits for the next pass, not for its own turn.** | 5 | 5 | 2 | 5 | **17** |
| C | **Serve the brief at claim time and alarm on an unreadable one: no claimed row waits hours for a mirror.** | 4 | 3 | 3 | 4 | **14** |
| D | **REJECTED: export hub note timestamps into the worktree so audits stop needing NIC bounds.** | 1 | 2 | 1 | 2 | **6** |

Arithmetic, checked: A = 2+5+5+5 = 17; B = 5+5+2+5 = 17; C = 4+3+3+4 = 14;
D = 1+2+1+2 = 6.

**Winner: A, on the tiebreak — re-measured, not inherited.** Wave230 ranked
the same option first on a 1054 s row; this wave re-derives it on an 853 s
row where the lag is 124 s (14.5 % of READY->done) instead of 191 s. The
mechanism is already present (the pass produces the squash in stored order,
`superleader/landing_process.py:973-992`; the gate lands on SEEN+READY,
`superleader/land_gate.py:146-159` per the lines read this session), so only
the note text and reporting discipline change: COST = 5, and a lead can apply
it this wave with no code. Reporting READY->squash (729 s here) instead of
READY->done (853 s) removes the misattribution term entirely.

**B is the larger cut and loses only the tiebreak.** It attacks the 595-729 s
sweep-phase term (F3, exact on 2/2 rows; 82.6-85.5 % of READY->done) and
COST = 2 because no constant in this clone sets the pass cadence (F7). Second,
not rejected: its evidence is the strongest in the table.

**C is third** because its target span is the largest measured one (8576 s,
F5) but its interior attribution is NIC on this row (E2-E5); the 404 leg is
not even stated for this subject row in this brief, so its share is bounded
to [0, 8576] s and cannot be scored above EVID = 3.

### Winner recipe (lead practice; first step first)

1. On the LANDED note write `LANDED <squash sha> <committer second>` and keep
   the row's `done` second as its own named field.
2. Report landing latency as READY->squash; keep READY->done only as a
   labelled two-clock span; never average the two.
3. On every refill row record the pre-READY span (filing decode -> first
   READY) with interior legs NIC-marked, so the censor bound survives.
4. Carry the decomposition into the next wave per row with n, as in the
   cohort table above.
5. Escalate B with F3's term and file C as its own row (a brief-mirror
   alarm), citing these measured numbers.

### First executable step (next landing, no new code)

Post SEEN and READY exactly as today; when the squash appears add one note:
`LANDED <squash sha> <committer second>`; report latency as READY->squash.
**Red/green:** a latency quoted as READY->done, or a LANDED note without a
squash sha, fails by its own stamps.

### Measurable check (next wave)

- The squash->done lag: this wave 124-126 s (n=2) vs wave230's 185-195 s
  (n=13, S). A next-wave lag landing in either band, or a third, decides
  whether the band is per-wave noise or a moved constant — report n with it.
- The sweep-phase term (595-729 s here) shrinks toward the in-pass offset
  alone (0-5 s here) if the pass is triggered by READY.
- Inter-pass median stays near 855.5 s (n=14 here) or moves if the cadence
  changes; the 18 s phase-miss cost (F4) is the per-row price of the sweep.
- The pre-READY span stays measured with NIC interiors (8576 s here) — no
  invented instant appears in any future audit.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:1-13`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill2e brief — allocation lines, done/READY seconds, READY shas, OPEN=0 probes | 2026-12-13 | row `t_261213004955492a39` brief | tool | E6, E8, E9, E11; every B clock |
| S2 | Landed-commit and pass replay in-clone this session (squash identities, committer seconds, parents, stats, blob equality, ref/sha absence, pass composition, cadence gaps) | 2026-12-13 | `git log`/`git show` this session, freeze 2026-12-13T01:18:38Z | tool | F1, F2, F6, F7; the cohort table |
| S3 | Direct predecessor — `studies/git15-wave230-landing-1212.md` | 2026-12-13 | commit `196ca49` | tool | tier legend; lag band (S); scope-note precedent; F6 check block |
| S4 | Paired-seat delivery — `studies/git42-wave228-landing-1212.md` | 2026-12-13 | commit `7018b61` | tool | E11 comparator legs |
| S5 | Fill21 meta-audit — `studies/git12-zero-recovery-landing-1212.md` | 2026-12-12 | commit `3f45433` | tool | LANDED/READY sha distinction |
| S6 | In-batch landing order — `studies/wave-landing-order-1210.md` | 2026-12-11 | commit `267a088` | tool | order ownership; F1 |
| S7 | Pulse as flip/re-claim — `studies/claim-lease-lifecycle-1210.md` | 2026-12-11 | commit `7943a8e` | tool | E5 mechanism |
| S8 | SEEN semantics (`notes_of` drops `at`) — `studies/first-seen-duration-drivers-1210.md` | 2026-12-11 | commit `3b2fb98` | tool | E6; why SEEN timing is B-only |
| S9 | DONE taxonomy, LANDED note shape — `studies/done-taxonomy-1210.md` | 2026-12-11 | commit `5c57765` | tool | A; the LANDED note contract |
| S10 | Landing pass — one pass, records in stored order | 2026-12-10 | `superleader/landing_process.py:917,973-992` (last touch `07cb77c`) | tool | F1, F7; the pass mechanism |
| S11 | Landing gate — SEEN before READY, no intervening FIX | 2026-12-09 | `superleader/land_gate.py:140-159` (last touch `2bc5454`) | tool | F6; the gate's land rule |
| S12 | Burst supervisor — NAP_S queue poll, `notes_of` | 2026-12-12 | `burst/supervisor.py:33,102-105` (last touch `d5cdeba`) | tool | F7; E6 NIC boundary |
| S13 | Freshness rule (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py:1-13` (last touch `1a4a4c6`) | tool | this section's threshold |

Dated sources inside their class: S1-S13 = 13 tool sources (all dated
2026-12-09 or later, inside 60 d of 2026-12-13). Total 13 dated sources;
proven math is listed above and not counted here.

## Risks and honest negatives

- **Only n=2 rows in this wave have both clocks stated.** The decomposition
  is exact on those two; no fleet-wide lag band is claimed from n=2 (F2).
- **READY->squash spans mix B and M clocks; READY->done spans are B+B.** The
  729 s / 124 s figures are labelled mixed and used because the mixing is the
  finding (F2, F4).
- **The claim/404/mirror/pulse instants are NIC, and the 404 leg is not
  stated for this row at all.** The 8576 s pre-READY span is measured; its
  interior attribution is bounded, never pointed. No FIX round is inferred
  from the hub side (F6 is a bounded negative).
- **The brief's bare times carry no date.** 2026-12-13 is inferred from
  sequence plus the squash committer date (stated in Freeze times); if the
  hub date differed, every delta here is date-invariant except E1/E10/E11
  filing spans, which are decode-anchored.
- **Pass boundaries depend on the >300 s break rule** stated in the cohort
  section; the 314 s gap in the n=14 set shows a possible mid-pass split.
  The median is reported with range and n for that reason.
- **`tools/test_study_door.py`, named by the kit preamble, does not exist in
  this checkout** (`ls tools/` shows only `study_freshness_check.py`) — the
  same gap the wave230 predecessor rides. The FIRST-GO note lives on this
  row's only file accordingly.
- **`opencode.json` is a pre-existing unstaged harness edit**, present before
  this row's first edit and disowned above; it is neither committed nor
  reverted here.
- **No board artefact exists in this clone** (`.superleader/` is gitignored,
  `.gitignore:8`), so every hub-side instant is B or NIC.

## FILES

`studies/git15-wave242-landing-1212.md` (new, this file only).

## Check lines

- `test -e studies/git15-wave242-landing-1212.md` before this row's first edit
  -> absent (exit 1); `ls studies/*wave242*` -> 0 files (stand-down,
  done-when 0).
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave242-landing-1212.md`
  -> `57` (exit 0; floor >= 5 met; the Sources table alone carries 13 dated
  sources).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave242-landing-1212.md --today 2026-12-13`
  -> `studies/git15-wave242-landing-1212.md: dated=16 oldest=2026-12-09 reference=2026-12-13`
  (exit 0; no STALE — the oldest dated source is 4 days before the reference).
- Commit scope: `git show --stat` on this row's commits -> exactly one path,
  this file; `git status --porcelain` -> only the pre-existing
  `opencode.json` harness edit (disowned above, never committed).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 164.77s (0:02:44)`
  (exit 0, checker sub-agent run at the first commit; a study row changes no
  code, so this is the baseline's own suite).

## READY line

`READY burst/t_261213004955492a39 05a6700411ecb6913fbdde8469948e85abd423a9`

(the sha above is this study's first commit on the branch; this READY line
lands in the follow-up commit, the in-tree precedent of
`studies/git15-wave230-landing-1212.md:496-503`. CHECK outputs recorded
above: grep count 57, freshness dated=16 exit 0, pytest 5093 passed /
4 skipped / 312 xfailed.)
