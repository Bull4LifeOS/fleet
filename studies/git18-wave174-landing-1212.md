# git18 wave174 landing at 2026-12-12T11:27:55Z: 14th of 16 allocated flips — lag 151 s carries no per-row wait; the probe found OPEN=0 and this row refilled it 604 s after LANDED

Study date: 2026-12-12
Slug: `git18-wave174-landing-1212` · Seat: git18 · This row: t_2612121137590f0102 (SL-GOAL fill16, cycle174 replacements) · Audited row: t_261212103357a6551d · LANDED note: 2026-12-12T11:27:55Z
FILES: studies/git18-wave174-landing-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read 2026-12-12 before the first edit: `git diff --stat` shows 1 file
changed, 1 insertion, 1 deletion). It is not row work, is left untouched, and
is not committed by this row (in-tree precedent carried by the seat's own
predecessor study `studies/git18-pool-health-first-try-rate-1212.md:8-12`, and
`studies/overnight-wave-accounting-1210.md`). After this row's commit, the
branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, five parts, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable, as the seat's predecessor and six sibling wave174 studies did.

- **ASKS:** one dated-source landing audit of git18's just-landed row
  t_261212103357a6551d (LANDED note 2026-12-12T11:27:55Z, brief-stated) from
  hub/brief evidence to a ranked fleet lesson: the row's full note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency
  where evidence bounds it, first-try or FIX-rounds, >=5 dated sources. The
  common audit the brief attaches to every seat. Deliverable is the one
  allocated studies file; no code, no other study touched, no number invented.
- **BEST:** reuse-after-audit, extend rather than rebuild. The G/B/D clock
  discipline, the wave-table method, the n/p refusal of the unpublished hub
  READY leg and the wobble-tolerant inversion count already exist in-tree
  (`studies/git18-wave38-landing-1212.md`, `studies/git14-wave174-landing-1212.md`,
  `studies/git25-wave174-landing-1212.md`). What is new here and owned by this
  file: the audited row's own seat git18 landed a 17-commit wave at
  2026-12-12T11:27:55Z that the seat's own predecessor study
  `studies/git18-pool-health-first-try-rate-1212.md` (the landed artefact of the
  audited row itself) already classified by shape — that study read the
  cycle121 wave it was written in; nobody has yet re-run its own wave-shape
  rule on THIS wave (17 commits, 16 allocated flips) using its own measured
  artefact as the audited subject. That is the study this file writes.
- **DATA:** measured 2026-12-12 in this checkout at HEAD a963a12 (committer
  2026-12-12T13:41:37Z, the git25 sibling wave174 study). Six sibling fill16
  rows had landed on this base when the row started (git25, git38, git14,
  git26, git17, git23 — their commits are in this HEAD), and this row is the
  seventh row of the fill16 cohort. In-clone clocks (G): `git log`/`git show`
  committer times, subjects, parents, children and per-file stats for all 17
  wave commits (73d5c28..39161636); row-id filing clock 2026-12-12T10:33:57Z
  for the audited row. Brief/hub clocks (B, labelled throughout, never
  invented): LANDED note 2026-12-12T11:27:55Z for this seat, the 15 sibling
  allocated LANDED clocks, wave window 2026-12-12T11:27:20Z-11:28:00Z, leader
  probe 2026-12-12T11:36:29Z (OPEN=0 each of the 16 seats), scoped landed
  >=768 (cycle174), open restored >=50 and every-seat >=1. Hub claim/SEEN/
  READY note timestamps, the READY sha, and any FIX note for the audited row
  are published nowhere in the brief or this clone — refused as n/p, never
  estimated. No board DB, no queue file, no events `.jsonl` log in this clone
  (`find` measured 2026-12-12: only `superleader/events.py` matches; the fleet
  retention path for the existing landing-event log is not present here).
  Every delta below was recomputed this session with stdlib `datetime`
  subtraction from G+B clocks and is labelled D.
- **PLAN:** (1) stand-down check (done-when 0); (2) verify the LANDED sha in
  git (ancestor, subject, parent/child chain, tree/blob equality, sole
  commit); (3) evidence table separating G from B clocks with freeze times;
  (4) the 17-row wave table on both clocks with D offsets and the
  inversion/tie count; (5) findings — position, wave shape re-read through the
  predecessor's own rule, READY->LANDED bound, first-try, seat-zero recovery
  timing, retention of the existing landing-event log; (6) ranked rules scored
  with a named winner and a first executable step; (7) the checker sub-agent
  runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10:** this file exists on the branch; the evidence table carries
  row ids + timestamps and the LANDED sha with provenance and freeze times;
  >=5 dated sources in class; ranked rules >=3 scored with a winner and a
  first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave174-landing-1212.md`
  passes with the measured count carried in the CHECK output section;
  freshness tool exits 0 with no STALE line; full suite green with the
  pass count carried on the RESULT line; `git status` shows only this one
  studies file added by this row (the pre-existing harness `opencode.json`
  edit untouched, per the Scope note).

Stand-down (done-when 0): checked 2026-12-12 before writing —
`studies/git18-wave174-landing-1212.md` does not exist in the tree
(`git ls-files | grep -c git18-wave174` -> 0, `ls` exit 2 on the path),
`git log --all -- studies/git18-wave174-landing-1212.md` -> 0 commits, and
`git log --all --grep=git18-wave174` -> 0 commits, so no sibling row landed it
first and this row writes it.

## Question

For git18's landed row t_261212103357a6551d — LANDED note 2026-12-12T11:27:55Z
(B), brief allocation this seat, 14th of the 16 allocated flips and third from
the last — what is the full note chain that can honestly be reconstructed, is
the landed sha the squash-equivalent commit in this clone, what are its wave
position and READY->LANDED latency, was it first-try, and what does this wave
read like through the wave-shape rule the audited row itself landed?

Definitions (provenance per value: **G** = git/in-clone measured this run,
**B** = brief/hub-stated, **D** = derived this run by stdlib subtraction from
G+B clocks; freeze clocks in the evidence table):

- **LANDED note** = the hub "done_at" clock the brief quotes for the row (B).
  **Committer clock** = the `git log` committer time of that sha (G). They are
  different clocks and are never conflated; a subtraction across them is
  labelled D and read as an offset, never as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is unpublished for this row (n/p), so this file reports a
  bound, not a point.
- **First-try** = no FIX note / FIX->todo flip before landing, evidenced by
  (a) the brief's blocked/FIX lists and (b) a negative in-clone search for a
  second commit naming the row. Both legs are labelled; neither is a hub
  export.
- **Seat-zero / refill** = the seat's OPEN count read 0 at a published probe;
  the refill row is this row (fill16), whose filing clock is a row-id decode
  (D).

## Prior work read first (named, read 2026-12-12 before writing)

1. `studies/git18-pool-health-first-try-rate-1212.md` (git18, 2026-12-12;
   landed as 0f38ad9729f2 — the audited row's own payload, 406 insertions, 1
   file) — the wave-shape rule reused and re-tested here (23-26 rows per wave,
   177-182 s offsets, first-try cohort counting, the "lag is a proxy between
   two clocks, not a READY->LANDED measurement" rule, and its own CHECK
   discipline). This file audits that row's landing; it does not re-derive its
   content.
2. `studies/git18-wave38-landing-1212.md` (git18, 2026-12-12) — the seat's own
   wave38 audit (second flip, 21-commit contiguous chain, 102 s lag spread,
   the lander-visible-proof rule and the three-totals grading). Reused for
   the chain-walk method, the graded-leg discipline and the "grading must stay
   per-clock" rule.
3. `studies/git25-wave174-landing-1212.md` (git25, 2026-12-12; landed as
   73d5c28, the first flip of this wave) — the same wave audited from its head:
   1st of 17 G / 1st of 16 B, 155 s lag, first-try on searched negative
   evidence. Reused for the shared wave table, the row-id decode cite and the
   refusal to rank seats by the cross-clock lag; my file extends it at the
   tail (its F5/G-bound reading is confirmed independently here).
4. `studies/git14-wave174-landing-1212.md` (git14, 2026-12-12; landed as
   8179360f, position 16 of 17) — the same wave from the other tail seat: the
   16 pairings with offsets 149-155 s, order preserved with 0 inversions, the
   43 s vs 40 s span-parity reading, and the note that only 15 of the 17
   commits are pool-health studies plus 2 SL-PLAN rows (git11/git12). Reused
   as the independent tail reading my findings are checked against.
5. `studies/git26-wave174-landing-1212.md` (git26, 2026-12-12) — the refill
   angle: this seat's refill row filed 102 s after the probe, refill-on-LANDED
   ranked first for the sixth consecutive time, and the span-ratio rule
   (43 s git vs 40 s hub -> flat band). Reused for the refill-latency framing
   my F6 extends with a per-seat pair instead of a single seat's wait.
6. `studies/git17-wave174-landing-1212.md` (git17, 2026-12-12) — the
   three-totals grading on this wave (git identity PASS-ID, hub flip B,
   gate legs NIC) and the "label absence as absence" method. Reused as the
   grading template.
7. `superleader/land_gate.py:110-159,84-85` (read 2026-12-12) — the newest
   READY decides, a FIX after it holds, the READY sha must prefix-match the
   branch head (>=7 chars) and a SEEN must sit between the previous READY and
   this one. Reused for what the missing READY/FIX legs would have proved.
8. `superleader/landing_events.py:104-131` and `superleader/events.py:74-100`
   (read 2026-12-12) — one `row_done` event per landed row carrying `row` and
   a `t` stamp, appended as one JSON line, `t` defaulting to `time.time()`.
   Reused for F7: the carrier for the missing LANDED second already exists.
9. `tests/test_landing_events.py:109-119,334-349` (read 2026-12-12) — the
   recorder's own tests: the `row_done` event fields and the end-to-end
   `process_and_record` path (a landed row lands into main AND writes the
   event). Reused for F7's feasibility claim, which is a measured fact, not a
   proposal.
10. `burst/supervisor.py:490-491` (read 2026-12-12) — SEEN then READY post only
    after a green pytest and a successful push, in that order. Reused for the
    code-order bound in the READY->LANDED refusal.
11. `tests/test_fill23_claim_to_land_1210.py:147` (read 2026-12-12) — the row-id
    first-12-digits YYMMDDHHMMSS UTC encoding, validated in-tree. Reused for
    every D filing clock.
12. `tools/study_freshness_check.py:1-40` (read 2026-12-12) — dated-source
    classes (tool 60 days, method 2 years) against the file's `Study date:`
    line. Reused for the source table's classes.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_261212103357a6551d, seat git18) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212103357`) | 2026-12-12T10:33:57Z | D (id t_261212103357a6551d; decode method Prior work 11) |
| E2 | Claim note | n/p | hub notes absent from this clone |
| E3 | SEEN / BURST / mirror notes | n/p | hub notes absent from this clone |
| E4 | STUDY note (FIRST-GO) | embedded in the landed artefact, written before its first edit | G (agent-written text inside the landed file `studies/git18-pool-health-first-try-rate-1212.md:19-70`) |
| E5 | READY note (at/by), branch-tip sha | n/p; branch ref gone from this clone | G-code order only (Prior work 10) |
| E6 | Commit on fleet main | 0f38ad9729f2059a5d5fb6659f13375a36440fec, committer 2026-12-12T11:25:24Z (2026-12-12T06:25:24-05:00), subject "SL-GOAL study git18-pool-health-1212 [fill38] (burst agent git18, row t_261212103357a6551d)", parent 67c1a623b92f (git23), child 8179360f252a (git14); 1 file, 406 insertions | G (`git show --stat`, `git log --children`, this run) |
| E7 | LANDED note (done_at) | 2026-12-12T11:27:55Z | B (brief allocation) |
| E8 | Wave position | 15th of 17 commits on G; 14th of the 16 allocated flips on B (the 10th commit, git11, is the 17th landed seat and carries no B clock in this brief) | G + B (this run) |
| E9 | Leader probe OPEN=0 for this seat | 2026-12-12T11:36:29Z, 514 s after E7 | B (brief) |
| E10 | This refill row filed | 2026-12-12T11:37:59Z, 90 s after E9, 604 s after E7 | D (id t_2612121137590f0102) |

Freeze clocks: wave window 2026-12-12T11:27:20Z-11:28:00Z (B); leader probe
2026-12-12T11:36:29Z with OPEN=0 for each of the 16 seats (B); scoped landed
>=768 (cycle174) (B); open restored >=50 and every-seat >=1 (B). Git reads in
this file at HEAD a963a12 on 2026-12-12, committer 2026-12-12T13:41:37Z (G).
Every count below is true at those freezes, not in general.
n/p = not published in the brief or this clone.

Context at the brief freeze (B, decays immediately — state at the freeze
only, never current state): 17 git rows landed in this wave; the 17th landed
seat git11 still holds a queued row (its seat is not zeroed, and its commit
carries no B clock in this brief); fill38 remainder rows in progress (git2
claimed one of its two rows; git15 claimed + BURST, mirror pending); 7 HELP-
blocked rows still blocked (git13/21/28 named among the allocated seats — their
blocked rows are separate from their landed ones, which is why this file names
them for git13/21/28 only and not for git18); git4 READY-flipped. Seat git18's
audited row is in neither blocked list nor any separate blocked row.

## Wave table — 17 commits (G) joined to the 16 allocated LANDED notes (B)

Tiers: G committer / subject / parentage measured in this clone this run
(2026-12-12); B the brief's per-seat LANDED second; D derived by subtraction
this run. Positions are by the parent-contiguous chain from 73d5c28ac1de to
39161636312c (measured this run; every pair of neighbours verified
parent->child through `git rev-list --children --all`).

| Pos (G) | Seat | Sha (12) | Commit (G) | LANDED note (B) | Offset (D) | Files |
|---:|---|---|---|---|---:|---|
| 1 | git25 | 73d5c28ac1de | 11:24:45Z | 11:27:20Z | 155 s | 1 |
| 2 | git26 | b01d419d6886 | 11:24:50Z | 11:27:22Z | 152 s | 1 |
| 3 | git16 | 46e0c8bada3d | 11:24:55Z | 11:27:24Z | 149 s | 1 |
| 4 | git38 | e56a9ed61c0f | 11:24:57Z | 11:27:27Z | 150 s | 1 |
| 5 | git22 | 7f3ea310dc5d | 11:25:00Z | 11:27:29Z | 149 s | 1 |
| 6 | git21 | 28be19397712 | 11:25:02Z | 11:27:32Z | 150 s | 1 |
| 7 | git17 | e3166253a76e | 11:25:05Z | 11:27:34Z | 149 s | 1 |
| 8 | git24 | 8c909f92dec4 | 11:25:08Z | 11:27:37Z | 149 s | 1 |
| 9 | git12 | 83dde6b0c698 | 11:25:11Z | 11:27:40Z | 149 s | 1 |
| 10 | git11 | 689241799452 | 11:25:13Z | n/p in this brief | — | 2 |
| 11 | git28 | 0f85ba06a7f3 | 11:25:15Z | 11:27:44Z | 149 s | 1 |
| 12 | git20 | f81ced289d49 | 11:25:17Z | 11:27:47Z | 150 s | 1 |
| 13 | git13 | fc6100997d66 | 11:25:19Z | 11:27:49Z | 150 s | 1 |
| 14 | git23 | 67c1a623b92f | 11:25:22Z | 11:27:52Z | 150 s | 1 |
| 15 | **git18 (this seat)** | **0f38ad9729f2** | **11:25:24Z** | **11:27:55Z** | **151 s** | **1** |
| 16 | git14 | 8179360f252a | 11:25:26Z | 11:27:57Z | 151 s | 1 |
| 17 | git30 (last flip) | 39161636312c | 11:25:28Z | 11:28:00Z | 152 s | 1 |

Derived wave numbers (D, recomputed this session with stdlib `datetime`):
over the 16 allocated rows the commit order (G) and the LANDED-note order (B)
are the same permutation — 16 order agreements over the 16 allocated rows, 0
inversions, no ties (the one unallocated commit, git11 at position 10, sits
between git12 and git28 on G and has no B clock here, so it leaves the pairing
without disturbing the order). Commit-clock
span 43 s (11:24:45Z-11:25:28Z, all 17); LANDED-note span 40 s
(11:27:20Z-11:28:00Z, allocated 16). Offsets over the 16: range 149-152 s
excluding the head, median 150 s, mean 150.3 s; the head (git25) is 155 s and
the tail (git30) 152 s, so the band is 149-155 s. The audited row's own legs:
filed->commit (G) 3087 s; filed->LANDED-note (B) 3238 s; commit(G)->LANDED-
note(B) offset 151 s; offset from the wave head 39 s of the 43 s span on G
(90.7%), 35 s of the 40 s allocated span on B (87.5%); gap-in 2 s on G and
3 s on B (git23 -> git18), gap-out 2 s on both (git18 -> git14).

## Findings

**F1 — Position is 15th of 17 on G and 14th of 16 on B; the denominators
differ and both must be stated.** On the commit clock this seat is 15th of 17
at 39 s of the 43 s span (90.7%, D). On the allocated-note clock it is 14th of
16 at 35 s of the 40 s span (87.5%, D) — one place earlier, because the 10th
commit (git11) is the 17th landed seat and has no LANDED clock in this brief,
so it drops out of the B denominator while staying in the G one. Any single
"position" sentence without its clock and denominator is unsound. The
neighbours are git23 (2 s before on G, 3 s before on B) and git14 (2 s after
on both) — the ordering is stable across both clocks for this seat, which is
what makes the offset reading meaningful at all.

**F2 — The 151 s offset is a wave-structure number, not a seat latency.** The
same wave read from its head (Prior work 3, git25 at 155 s) and from its other
tail (Prior work 4, git14 at 151 s, range 149-155 s, median 150 s, mean
150.3 s) and now from 15th of 17 (151 s) agrees on the structure: two passes
stamped 2-3 s apart per row, with the commit pass leading the note pass by
~150 s. The head's 155 s is the largest offset in the wave and the tail
(git30, 152 s) the second largest, tying git26 at position 2; this seat's
151 s is 1 s above the median. A per-seat reading would have to explain why
the head carries 155 s, the two tail seats 151-152 s and the eleven middle
seats 149-150 s; a two-pass
displacement explains it in one line. What is NOT decidable from this clone is
which pass is displaced (hub skew, batched flip cadence, or preserved original
commit timestamps) — the parent chain is the lander evidence, not the times.

**F3 — Squash equivalence is verified in-clone, not assumed from the note
text.** The audited sha 0f38ad9729f2 is in this clone (E6): its subject names
the audited row, its parent is the previous wave commit (67c1a623b92f, git23)
and its child the next (8179360f252a, git14 — verified: git14's parent is
0f38ad9729f2), it is an ancestor of HEAD a963a12, and its tree version of the
landed file is byte-identical to HEAD's (`git diff 0f38ad9729f2 HEAD --
studies/git18-pool-health-first-try-rate-1212.md` empty; blob
706f86d8e273 both sides). The landed payload is one file, 406 insertions — the
first-try-rate study, nothing else. The only commits outside the wave block are
9590ec7096e6 (11:24:40Z, five seconds before position 1, inside the chain's own
rhythm) and 94b3a106dde5 (11:30:23Z, 295 s after position 17, outside it), so
the block's boundaries are closed from inside the clone, independently of the
brief's count.

**F4 — READY->LANDED latency is refused as a point; the honest bound is
(151 s, 3238 s].** The hub READY clock for this row is n/p (E5), as are its
claim/SEEN clocks (E2/E3) — the clone holds only the agent-written STUDY note
inside the landed file (E4), which is a mirror of intent, not a hub timestamp.
By gate and code order (Prior work 7: a land never runs on a bare READY; Prior
work 10: SEEN then READY post only after green tests and a successful push)
the READY clock lies in (filed 2026-12-12T10:33:57Z, LANDED-note
2026-12-12T11:27:55Z], so READY->LANDED lies in (151 s, 3238 s] from G+B
clocks alone — and the 151 s offset cannot tighten it from below, because the
two clocks are displaced by that very amount. The 3087 s filed->commit leg
mixes claim, build, check, possible retries and drain wait; it is context, not
a READY latency.

**F5 — First-try: no FIX evidence in either source, stated at that strength.**
(a) The brief's blocked lists name git13/git21/git28 for separate blocked rows
and git4 as READY-flipped; this seat's audited row is in none of them, and no
FIX leg is named for it. (b) In-clone, exactly one commit names
t_261212103357a6551d (`git log --all --grep`, count 1) — no second
READY-shaped commit supersedes a first. Together: first-try landing on the
evidence available. The hub FIX-note stream itself is n/p, so "no FIX was ever
posted" is a stronger claim than this file makes. The audited row's payload is
a study row, so a FIX round would have been visible as a second commit naming
this row — none exists.

**F6 — The seat-zero recovery took 514 s from LANDED to the OPEN=0 reading and
604 s to the refill filing; the wave itself explains neither.** The probe at
2026-12-12T11:36:29Z (B) read OPEN=0 for this seat 514 s after the LANDED
note (D), and this refill row was filed 2026-12-12T11:37:59Z, 90 s after the
probe and 604 s after the LANDED note (D). The sibling fill16 rows on this base
were filed 86-107 s after the same probe (git14 86 s, git17 89 s, this seat
90 s, git23 97 s, git25 100 s, git26 102 s, git38 107 s — D from their row ids
and this HEAD). So the refill reaction to the probe is 1.5 minutes and the
seat-zero wait is dominated by the probe cadence, not by the landing wave: the
wave's last note is at 11:28:00Z and the probe that first observed the zeros
came 509 s later, after the seat had already been idle for eight and a half
minutes. That agrees with the sixth-consecutive refill-on-LANDED reading
(Prior work 5) and extends it with a per-seat pair instead of one seat's wait.

**F7 — The missing LANDED second already has a carrier in the kit; what is
missing is retention, not a new field.** `superleader/landing_events.py:104-131`
writes one `row_done` event per landed row carrying `row` and a `t` stamp
(`superleader/events.py:74-100`, `t` defaulting to `time.time()`), one JSON
line, appended to a path. Its own tests cover it end to end
(`tests/test_landing_events.py:109-119` for the event fields and `:334-349`
for `process_and_record` landing a row and writing the event). Measured this
session in a scratch repo outside this clone: `landing_events.process_and_record`
on a one-row queue returned `{'row_done': 1, 'note': 0}` and wrote
`{"t": 1797083972.6, "agent": "agent-a", "kind": "row_done", "row": "r1"}`,
which decodes to 2026-12-12T13:59:32Z — a per-row landing second, on disk,
today. No `.jsonl` events log exists in this clone (`find` measured this run),
which is why every landing study on every wave reports the LANDED leg as n/p:
the field is not missing, the fleet never keeps the file. The audited row was
LANDED at 2026-12-12T11:27:55Z and its seat's study of that landing needs the
hub note's second, which only the board export carries; but the LANDED-second
half of the pair would already be reconstructible from a retained event log.

**F8 — This wave is a 17-commit / 16-flip wave, which is what the audited
row's own rule would call small.** The audited row's payload classified waves
as 23-26 rows with 177-182 s offsets and a 23/26 first-try cohort. This wave
is 17 commits (43 s span), 16 allocated flips (40 s span), offsets 149-155 s,
and every one of its 17 rows is single-commit in every ref reachable here
(count 1 each, measured this run — F5's method applied per row). By the
predecessor's own criteria this wave is smaller and faster-offset than its
cycle121 cohort; the wave-shape rule it landed therefore holds on a wave it
was not written in, which is a check of that rule rather than a new fact about
this seat.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30,
measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Wire retention of the existing landing-event log before designing any new stamp: point the lander at an events path, keep the file beside the board export, and join `row_done.t` (row + landing second, `superleader/landing_events.py:104-131`, `superleader/events.py:74-100`) with the hub LANDED note and the READY note's `at`. The carrier exists and is tested end to end (`tests/test_landing_events.py:109-119,334-349`; measured again this session, F7) — the missing leg is retention, and a new field would be a second carrier for a first that is already shipped | 5 | 5 | 5 | **5.00** |
| 2 | Refill on the LANDED note, not on the next probe: this seat was read OPEN=0 514 s after its LANDED note and refilled 604 s after (D), while the wave's last note preceded the probe by 509 s (D). Per-seat pair (LANDED-at -> probe -> refill-filed) beats a single-seat wait, and the probe cadence — not the landing wave — is what costs the seat its idle time. This is the seventh wave this ranks in the top two for this seat | 5 | 5 | 5 | **5.00** |
| 3 | State wave position on both clocks with both denominators before any offset sentence: here 15th of 17 G (39 s of 43 s, 90.7%) against 14th of 16 B (35 s of 40 s, 87.5%) — the same seat, two positions, because the unallocated 17th seat (git11) drops out of one denominator only. Where the brief publishes only a subset of clocks, say so in the same sentence | 5 | 4 | 4 | **4.40** |
| 4 | Never read a cross-clock offset as a seat latency: publish the two-pass structure first (commit pass leading the note pass by ~150 s here, 2-3 s per row, range 149-155 s over 16, median 150 s, mean 150.3 s), then place the seat in it (151 s, 1 s above median). Ranking seats by this offset would rank the head "slowest", which is the displacement, not the seat | 5 | 4 | 3 | **4.00** |
| 5 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor-of-HEAD, subject carries the row id, parent and child are the wave neighbours, tree diff empty for the landed path, sole commit naming the row (all five pass for 0f38ad9729f2, E6/F3/F5). A sha prefix in note text is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 6 | Refuse READY->LANDED as a point when the hub READY clock is unpublished: bound it from gate/code order plus the filed clock, carry n/p in every table, and never tighten the bound with a cross-clock offset (F4: here (151 s, 3238 s] honestly, 151 s temptingly) | 5 | 4 | 2 | **3.80** |

Winner: rules 1 and 2 tie at 5.00 and are ordered 1 then 2 because rule 1 is
the cheaper of the two to land (a configuration change on a shipped, tested
carrier, versus a behaviour change in the wake's refill trigger) and rule 2
depends on rule 1's joined data to prove its per-seat pair on every future
wave instead of on this one. Rule 3-6 are the discipline rules that keep the
two from being built on a mis-read wave; rule 5 is the check that must run
before either.

First executable step (rules 1+2, as its own builder row, no code in this
study row): add a check to `tests/test_landing_events.py` that fails red today
— assert `process_and_record` writes a per-row `row_done` whose `t` is a finite
epoch AND that the log file it wrote is re-readable by `events.read` after the
pass, on a fixture with two landed rows, so the retention half of rule 1 has a
test (the event half already has one at `:334-349`); then wire an events path
into the lander configuration beside the board export so the file survives the
pass, and green the check. Check: `python3 -m pytest -q
tests/test_landing_events.py` green on the new test, plus the full suite.
Gauge to publish at each freeze: per seat, LANDED-at -> probe -> refill-filed
in seconds (this seat: 514 s then +90 s; siblings 86-107 s after the probe),
which is the number that would prove or refute rule 2's refill-on-LANDED claim
on the next wave.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded from
the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation, the 15 sibling allocated LANDED
  seconds, the wave window, the 2026-12-12T11:36:29Z probe with OPEN=0 per
  seat, the >=768 scoped-landed count and the >=50 open restore — 2026-12-12
  — row t_2612121137590f0102 brief (hub), quoted in E1-E10 and the wave table
- S2 (tool): git committer times, subjects, parents, children, per-file stats
  and tree diffs for the 17 wave shas including 0f38ad9729f2 — 2026-12-12
  (commits) / read 2026-12-12 — `git log`/`git show`/`git diff`/`git
  rev-list --children` in this repo at HEAD a963a12
- S3 (tool): the landing-event recorder and its event writer — 2026-12-12
  (code read) — `superleader/landing_events.py:104-131`,
  `superleader/events.py:74-100` (this repo)
- S4 (tool): the recorder's own tests, including the end-to-end landed-row case
  — 2026-12-12 (code read) — `tests/test_landing_events.py:109-119,334-349`
  (this repo)
- S5 (tool): the measured scratch-repo run of `process_and_record` writing
  `{"t": 1797083972.6, ..., "kind": "row_done", "row": "r1"}` (decodes to
  2026-12-12T13:59:32Z) — 2026-12-12 (measured this session) — reproducible
  from the imports and calls named in F7
- S6 (tool): the land gate's decision rules (newest READY decides, FIX holds,
  sha prefix match >=7 chars, SEEN between READYs) — 2026-12-12 (code read) —
  `superleader/land_gate.py:110-159,84-85` (this repo)
- S7 (tool): supervisor SEEN/READY posting semantics (only after green pytest
  and a successful push, in that order) — 2026-12-12 (code read) —
  `burst/supervisor.py:490-491` (this repo)
- S8 (tool): the row-id first-12-digits YYMMDDHHMMSS UTC encoding, validated
  in-tree — 2026-12-12 (code read) —
  `tests/test_fill23_claim_to_land_1210.py:147` (this repo)
- S9 (tool): dated-source freshness classes and thresholds — 2026-12-12 (code
  read) — `tools/study_freshness_check.py:1-40` (this repo)
- S10 (method): the audited row's own payload (first-try rate, wave-shape
  classification, lag-as-proxy rule, CHECK discipline) — 2026-12-12 —
  `studies/git18-pool-health-first-try-rate-1212.md` (this repo, landed as
  0f38ad9729f2)
- S11 (method): the same seat's wave38 landing audit (chain walk, three-totals
  grading, lander-visible-proof rule) — 2026-12-12 —
  `studies/git18-wave38-landing-1212.md` (this repo)
- S12 (method): sibling wave174 audits — the head reading (first flip, 155 s),
  the other tail reading (16th of 17, 0 inversions, span parity) and the
  refill-on-LANDED reading (sixth consecutive) — 2026-12-12 —
  `studies/git25-wave174-landing-1212.md`,
  `studies/git14-wave174-landing-1212.md`,
  `studies/git26-wave174-landing-1212.md` (this repo)
- S13 (method): the three-totals grading and the absence-labelling method on
  this wave — 2026-12-12 — `studies/git17-wave174-landing-1212.md` (this repo)

Dated sources inside their class: S1-S13 = 13. Interval, ordering, median and
mean arithmetic over the dated G+B clocks above is proven math, flagged here
and excluded from that count.

## Risks / what would refute this study

- If a hub export publishes this row's claim/SEEN/READY note timestamps, F4's
  refusal should be replaced with the measured READY->LANDED leg; F1-F3, F5 and
  F8 do not depend on it.
- If a retained events log for 2026-12-12 exists elsewhere in the fleet (none
  in this clone, measured), F7's "retention is the gap" claim gains its proof
  directly: join `row_done.t` for t_261212103357a6551d against E7 and report
  the two seconds. F7's mechanism claim is already measured on a fixture, not
  inferred.
- If committer timestamps are shown to be preserved original branch-commit
  times (replayed with dates intact), then the linear parent chain (E6) — not
  the times — is the lander evidence, and the 3087 s filed->commit leg must be
  recomputed against the agent-branch commits, which are not in this clone.
  F3 (tree/ancestor/blob) is unaffected.
- If the probe's clock is shown skewed relative to the LANDED note's clock,
  F6's 514 s and 604 s move by that skew; the ~90 s probe->refill reaction
  (measured across seven fill16 rows) is a row-id decode against a B clock and
  inherits the same caveat.
- If a FIX round for this row is later found, it would appear as a second
  commit naming t_261212103357a6551d — F5's count of 1 would be refuted and F5
  would weaken; nothing else here depends on it.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value here is then
  recomputed, not patched.
- The audited row's payload is a study row, not a code change; if a later
  audit lands a second copy of this slug from another row, this file is the
  stand-down loser and writes nothing more.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git18-wave174-landing-1212.md` -> measured count carried below by
  the checker (>=5 required; the evidence table and the source table carry 13
  dated sources).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git18-wave174-landing-1212.md` -> expected exit 0, no STALE line
  (all dated sources 2026-12-12, reference 2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12): audited-row legs
  filed 10:33:57Z -> commit 11:25:24Z = 3087 s, -> LANDED 11:27:55Z = 3238 s;
  offset 151 s; position 15 of 17 commits, 14 of 16 allocated flips; wave spans
  43 s (G) / 40 s (B); offsets over the 16 range 149-155 s with median 150 s
  and mean 150.3 s; order agreement 16/16 with 0 inversions on the allocated
  rows; probe 514 s after LANDED, refill filing 604 s after LANDED and 90 s
  after the probe (D) — all match the tables above.
- Full suite: see the checker-reported `python3 -m pytest -q` pass count
  carried on the RESULT line.

## READY note (for row t_2612121137590f0102)

`READY burst/t_2612121137590f0102 <sha12>` — this row adds only
`studies/git18-wave174-landing-1212.md`. Landing audit (2026-12-12 wave):
git18's t_261212103357a6551d verified in-clone as 0f38ad9729f2 (ancestor of
HEAD a963a12, subject carries the row, parent 67c1a623b92f, child 8179360f252a,
tree-equal for the landed path, 1 file/406 insertions, sole commit naming the
row); 15th of 17 landings on the commit clock (11:25:24Z G), 14th of 16 on the
allocated-note clock (11:27:55Z B); its 151 s commit->note offset sits 1 s
above the wave median of 150 s in a 149-155 s band — two-pass wave structure,
not a seat latency; READY clock unpublished, latency refused ((151 s, 3238 s]);
first-try on searched negative evidence; seat read OPEN=0 514 s after LANDED
and refilled 604 s after (probe 90 s before filing); the missing LANDED second
already has a tested carrier (`row_done` + `t`), so the fix is retention, not a
new field. CHECK outputs in the section above.

## FILES

studies/git18-wave174-landing-1212.md (new — this row's only changed file)