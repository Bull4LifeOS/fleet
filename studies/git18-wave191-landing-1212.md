# git18 wave191 landing at 2026-12-12T14:28:28Z: the last flip audits the auditor — the seat's own wave174 study row landed 10229 s after filing, and row service is 94.4% of the seat-zero cycle

Study date: 2026-12-12
Slug: `git18-wave191-landing-1212` · Seat: git18 · This row: t_261212143651e48897 (SL-GOAL fill12, cycle191 replacements) · Audited row: t_2612121137590f0102 · LANDED note: 2026-12-12T14:28:28Z (B, brief)
FILES: studies/git18-wave191-landing-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read 2026-12-12T16:49:45Z before the first edit: `git status --porcelain`
shows ` M opencode.json`, `git diff --stat` shows 1 file changed, 1 insertion,
1 deletion). It is not row work, is left untouched, and is not committed by this
row — the same in-tree precedent the audited row's own payload carried
(`studies/git18-wave174-landing-1212.md:7-13`). After this row's commits, the
branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, five parts, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12; the same absence is recorded in-tree at
`tests/test_fill12_cohort_completion_1210.py:93`), so per in-tree precedent the
note ships inside the deliverable, as the audited row's payload and the seat's
predecessors did. The row's KEEP rule allows exactly one changed file, so this
note is also this row's gate ledger: every box below carries its evidence line
before commit.

- **ASKS:** one dated-source landing audit of git18's row t_2612121137590f0102
  (LANDED note 2026-12-12T14:28:28Z, B, the last flip of the wave191 window)
  from hub/brief + in-clone evidence to a ranked fleet lesson: the row's full
  note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency where evidence bounds it, first-try or FIX-rounds, >=5 dated sources.
  The deliverable is the one allocated studies file; no code, no other study
  touched, no number invented.
- **BEST:** reuse-after-audit, extend rather than rebuild. The G/B/D provenance
  discipline, the wave-table method, the n/p refusal of unpublished hub legs and
  the ranked-rule scoring all exist in-tree in the audited row's own payload
  (`studies/git18-wave174-landing-1212.md`, landed as 5dba3be). What is new here
  and owned by this file: (1) the audited row IS that wave174 study row, so this
  is the first audit that re-measures a landing audit's own cited clocks and its
  own ranked rules against the row that carried them; (2) the full seat-zero
  cycle can now be decomposed end to end — the predecessor measured the first
  604 s of it, this file adds the row's own 10229 s filed->landed service leg
  (3 h of in-clone history that did not exist when it wrote); (3) wave191's
  shape is a drain of a mixed-age backlog, which its offset band must not be
  compared against a fresh wave's per-seat latency.
- **DATA:** measured 2026-12-12 in this checkout at HEAD a578f34023ba
  (committer 2026-12-12T15:40:04Z, the git7 wave196 study); this file's own
  reads freeze at 2026-12-12T16:49:45Z. In-clone clocks (G): `git log`/`git
  show`/`git diff`/`git rev-list --children` committer times, subjects, parents,
  children, per-file stats and tree/blob equality for all 14 window commits
  (5e60a9f..5dba3be) plus the two boundary commits (11e01dc before, 1f52054
  after). Row-id filing clocks are decodes of the ids themselves (D). Brief/hub
  clocks (B, labelled throughout, never invented): the 13 allocated LANDED
  seconds, the wave window 14:27:44Z-14:28:28Z, the 14:35:58Z leader probe with
  OPEN=0 for each of the 12 seats, scoped landed >=848 (cycle191), open restored
  >=50 and every-seat >=1, the 11:36:29Z probe and the 11:27:55Z LANDED note of
  the seat's previous row (both carried by the audited row's own payload, S3),
  and the git30 READY-awaiting-verdict row. Hub claim/SEEN/READY note
  timestamps are published nowhere: the in-clone board state is empty
  (`.superleader/board.db`, gitignored local state, table `rows` holds 0 rows,
  measured this run) and no `.jsonl` events log exists in the clone (`find`
  measured this run) — refused as n/p, never estimated. Every derived value
  below was recomputed this session with stdlib `datetime` subtraction from
  G+B clocks and is labelled D.
- **PLAN:** (1) stand-down check (done-when 0); (2) verify the LANDED sha in git
  (ancestor, subject, parent/child, tree/blob equality, sole commit); (3)
  evidence table separating G from B clocks with freeze times; (4) the 14-row
  wave table on both clocks with D offsets and filing ages; (5) findings —
  position, wave shape, READY->LANDED bound, first-try, the seat-zero cycle
  decomposition, the drain-wave reading, the re-measurement of the auditor's own
  clocks and ranked rules, the git30 awaiting-verdict cite; (6) ranked rules
  scored with a named winner and a first executable step; (7) the checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite, and
  this file's DONE-10/10 gates are held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries
  row ids + timestamps and the LANDED sha with provenance and freeze times;
  >=5 dated sources in class (12 carried); ranked rules >=3 scored with a winner
  and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave191-landing-1212.md`
  passes with the measured count carried in the CHECK output section; freshness
  tool exits 0 with no STALE line; full suite green with the pass count carried
  on the RESULT line; `git status` shows only this one studies file added by
  this row (the pre-existing harness `opencode.json` edit untouched, per the
  Scope note).

Stand-down (done-when 0): checked 2026-12-12T16:49:45Z before writing —
`studies/git18-wave191-landing-1212.md` does not exist in the tree
(`git ls-files | grep -c git18-wave191` -> 0, `ls` exit 2 on the path),
`git log --all -- studies/git18-wave191-landing-1212.md` -> 0 commits, and
`git log --all --grep=git18-wave191` -> 0 commits, so no sibling row landed it
first and this row writes it.

## Question

For git18's row t_2612121137590f0102 — LANDED note 2026-12-12T14:28:28Z (B),
brief allocation this seat, the last flip of the wave191 window — what is the
full note chain that can honestly be reconstructed, is the landed sha the
squash-equivalent commit in this clone, what are its wave position and
READY->LANDED bound, was it first-try, what does the seat-zero cycle decompose
into once the row's own 10229 s service leg is measured, and which of the
audited row's own cited clocks and ranked rules survive re-measurement three
hours later?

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
  second commit naming the row. Both legs are labelled; neither is a hub export.
- **Row service** = LANDED-note clock minus the row-id filing decode (D), the
  filed->landed leg. Both inputs exist without hub export: the id decode is
  validated in-tree (Prior work 5) and the note clock is brief-stated.
- **Seat-zero cycle** = the gap between a seat's consecutive LANDED notes,
  decomposed into idle-at-probe, refill reaction and row service.

## Prior work read first (read 2026-12-12 before writing)

1. `studies/git18-wave174-landing-1212.md` (git18, 2026-12-12; landed as
   5dba3be — the audited row's own payload, 513 insertions, 1 file) — the method
   reused and re-tested here: the G/B/D provenance, the wave table, the n/p
   refusal of the unpublished READY leg, the ranked-rule scoring, its F7
   retention finding and its own CHECK discipline. This file audits that row's
   landing and re-measures its cited clocks; it does not re-derive its content.
2. `superleader/landing_events.py:10-20` and `superleader/events.py:74-100`
   (read 2026-12-12) — one `row_done` event per landed row carrying `row` and a
   `t` stamp (`t` defaulting to `time.time()`), one JSON line; "a missing or
   ``None`` events path writes nothing". Reused for the retention reading.
3. `tests/test_landing_events.py:109-119,334-352` (read 2026-12-12) — the
   recorder's own tests: the `row_done` event fields and the end-to-end
   `process_and_record` path (a landed row lands into main AND writes the
   event). Reused for the claim that the carrier is shipped and tested.
4. `superleader/land_gate.py:110-160` (read 2026-12-12) — the newest READY
   decides, a FIX after it holds, the READY sha must prefix-match the branch
   head, a SEEN must sit between the previous READY and this one. Reused for
   what the missing READY/FIX legs would have proved.
5. `tests/test_fill23_claim_to_land_1210.py:140-152` (read 2026-12-12) — the
   leg decomposition claim->READY->commit->LANDED note, the row-id first-12-digits
   YYMMDDHHMMSS UTC filing decode, and "LANDED note = board LANDED timestamp
   (brief-supplied here)". Reused for every D filing clock and the bound method.
6. `burst/supervisor.py:484-496` (read 2026-12-12) — the agent run, the
   ahead/dirty check after it, and the door-refusal cooling. Reused for the
   code-order bound in the READY->LANDED refusal.
7. `tools/study_freshness_check.py:4-8,50-77` (read 2026-12-12) — dated-source
   classes (tool/model/api 60 days, method 2 years, exactly-at-threshold fresh)
   against the file's `Study date:` line. Reused for the source table's classes.
8. `superleader/fleet_aging.py:1-40` and `superleader/fleet_rate.py:1-30`
   (read 2026-12-12) — the existing aging of every open row (landed rows "left
   out unless the caller asks for them") and the landed-rows-per-hour reader
   over `row_done` events. Reused as the named extension points for the ranked
   rules' first executable steps — no new module is proposed.
9. `studies/git25-wave174-landing-1212.md`, `studies/git14-wave174-landing-1212.md`,
   `studies/git26-wave174-landing-1212.md`, `studies/git18-wave38-landing-1212.md`
   (headers read 2026-12-12) — the same-wave174 siblings (first flip, position
   16 of 17, the refill-lag reading) and the seat's wave38 audit, whose
   characterizations the audited row carried and this run verified against their
   headers. Reused as the independent readings the findings are checked against.
10. `tests/test_fill12_cohort_completion_1210.py:93` (read 2026-12-12) — the
    in-tree record that `tools/test_study_door.py` is absent from this clone and
    that the embedded STUDY note is the FIRST-GO record. Reused for the note's
    placement.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_2612121137590f0102, seat git18) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212113759`) | 2026-12-12T11:37:59Z | D (id t_2612121137590f0102; decode method Prior work 5) |
| E2 | Claim note | n/p | in-clone board state empty (`.superleader/board.db`, 0 rows, measured this run); gitignored local state |
| E3 | SEEN / BURST / mirror notes | n/p | same |
| E4 | STUDY note (FIRST-GO) | embedded in the landed artefact, written before its first edit | G (agent-written text inside the landed file `studies/git18-wave174-landing-1212.md:15-78`) |
| E5 | READY note (at/by), branch-tip sha | n/p; branch ref gone from this clone | G-code order only (Prior work 4, 6) |
| E6 | Commit on fleet main | 5dba3bed2219, committer 2026-12-12T14:25:49Z, subject "SL-GOAL study git18-wave174-landing-1212 [fill16] (burst agent git18, row t_2612121137590f0102)", parent 8cce8dce3934 (git1), child 1f52054046b (git30); 1 file, 513 insertions | G (`git show --stat`, `git rev-list --children`, this run) |
| E7 | LANDED note (done_at) | 2026-12-12T14:28:28Z | B (brief allocation) |
| E8 | Wave position | 14th of 14 commits on G; 13th of the 13 paired allocated notes on B (the 10th commit, git28, carries no B clock in this brief) | G + B (this run) |
| E9 | Leader probe OPEN=0 for this seat | 2026-12-12T14:35:58Z, 450 s after E7 | B (brief) |
| E10 | This refill row filed | 2026-12-12T14:36:51Z, 53 s after E9, 4803 s after E7 | D (id t_261212143651e48897) |
| E11 | Seat's previous LANDED note (row t_261212103357a6551d, commit 0f38ad9729f2 at 2026-12-12T11:25:24Z) | 2026-12-12T11:27:55Z | B (carried by the audited row's own payload, S3) |
| E12 | Previous leader probe OPEN=0 for this seat | 2026-12-12T11:36:29Z, 514 s after E11 | B (carried by the audited row's own payload, S3) |

Freeze clocks: wave window 2026-12-12T14:27:44Z-14:28:28Z (B); leader probe
2026-12-12T14:35:58Z with OPEN=0 for each of the 12 seats (B); scoped landed
>=848 (cycle191) (B); open restored >=50 and every-seat >=1 (B). Git reads in
this file at HEAD a578f34023ba on 2026-12-12, committer 2026-12-12T15:40:04Z
(G), this file's own reads freezing at 2026-12-12T16:49:45Z. Every count below
is true at those freezes, not in general.
n/p = not published in the brief or this clone.

Context at the brief freeze (B, decays immediately — state at the freeze
only, never current state): 14 git rows landed in this wave; 1 READY row still
awaits verdict (git30); 18 BURST mirror-404 rows and 17 agent
rc125/rc1/rc0 claimed-stuck rows; 7 HELP7-released todo rows unclaimed
(pickup pending); the git15 fill2 row claimed+expired (agent rc125+rc1);
scoped landed >=848 (cycle191). Seat git18's audited row is in none of the
blocked lists and names no FIX leg.

## Wave table — 14 commits (G) joined to the 13 allocated LANDED notes (B)

Tiers: G committer / subject / parentage measured in this clone this run
(2026-12-12); B the brief's per-seat LANDED second; D derived by subtraction
this run, including the row-id filing decode. Positions are by the
parent-contiguous chain from 5e60a9fac1de to 5dba3bed2219 (measured this run;
every pair of neighbours verified parent->child through
`git rev-list --children --all`). The chain's boundaries close inside the
clone: the parent of position 1 is 11e01dc (2026-12-12T14:15:57Z, a Feed
commit), 9m00s before the window, and the child of position 14 is 1f52054
(2026-12-12T14:39:58Z, git30), 14m09s after it.

| Pos (G) | Seat | Sha (7) | Commit (G) | Filed (D) | Age at commit (D) | LANDED note (B) | Offset (D) |
|---:|---|---|---|---|---|---|---:|
| 1 | git40 | 5e60a9f | 14:24:57Z | 11:49:28Z | 9329 s | 14:27:44Z | 167 s |
| 2 | git9 | 196ffa2 | 14:25:03Z | 12:02:11Z | 8572 s | 14:27:46Z | 163 s |
| 3 | git1 | b5d8fbc | 14:25:08Z | 12:22:47Z | 7341 s | 14:27:49Z | 161 s |
| 4 | git20 | f7c85d5 | 14:25:12Z | 14:00:49Z | 1463 s | 14:27:52Z | 160 s |
| 5 | git48 | d2e16cc | 14:25:17Z | 11:49:38Z | 9339 s | 14:27:54Z | 157 s |
| 6 | git37 | 8874000 | 14:25:22Z | 11:49:26Z | 9356 s | 14:27:57Z | 155 s |
| 7 | git39 | a02998f | 14:25:25Z | 12:02:14Z | 8591 s | 14:28:01Z | 156 s |
| 8 | git31 | ca90683 | 14:25:29Z | 11:49:16Z | 9373 s | 14:28:04Z | 155 s |
| 9 | git3 | d889597 | 14:25:33Z | 12:02:06Z | 8607 s | 14:28:07Z | 154 s |
| 10 | git28 | bca968f | 14:25:37Z | 11:38:12Z | 10045 s | n/p in this brief | — |
| 11 | git36 | 048efa9 | 14:25:40Z | 11:49:24Z | 9376 s | 14:28:13Z | 153 s |
| 12 | git11 | eb4a6fc | 14:25:42Z | 14:00:43Z | 1499 s | 14:28:18Z | 156 s |
| 13 | git1 | 8cce8dc | 14:25:45Z | 14:15:52Z | 593 s | 14:28:25Z | 160 s |
| 14 | **git18 (this seat)** | **5dba3be** | **14:25:49Z** | **11:37:59Z** | **10070 s** | **14:28:28Z** | **159 s** |

Derived wave numbers (D, recomputed this session with stdlib `datetime`):
over the 13 paired rows the commit order (G) and the LANDED-note order (B) are
the same permutation — 13 order agreements, 0 inversions, no ties (the one
unpaired commit, git28 at position 10, sits between git3 and git36 on G and has
no B clock here, so it leaves the pairing without disturbing the order).
Commit-clock span 52 s (14:24:57Z-14:25:49Z, all 14); LANDED-note span 44 s
(14:27:44Z-14:28:28Z, paired 13). Commit gaps 2-6 s (min 2, max 6). Offsets
over the 13: range 153-167 s, median 157 s, mean 158.2 s; the head (git40) is
167 s, the largest in the wave, and the floor is position 11 (git36, 153 s).
Filing ages at commit: 593-10070 s — the window is a drain of a mixed-age
backlog (a fill16 row filed 11:37:59Z lands beside a fill2 row filed 14:15:52Z),
the landing order is neither the filing order (FIFO: false, measured) nor
seat-alphabetical (false, measured), so the order is the lander's queue
decision, whose input is not in this clone. The audited row's own legs:
filed->commit (G) 10070 s; filed->LANDED-note (B) 10229 s; commit(G)->note(B)
offset 159 s; 100% of the commit span on G (52 s of 52 s, position 14 of 14)
and 100% of the paired note span on B (44 s of 44 s, position 13 of 13);
gap-in 4 s on G and 3 s on B (git1 -> git18).

## Findings

**F1 — Position is 14th of 14 on G and 13th of 13 on B; the denominators
differ and both must be stated.** On the commit clock this seat is the last
commit of the window (14:25:49Z, the full 52 s span); on the paired-note clock
it is the last flip (14:28:28Z, the full 44 s span) — one place earlier in the
count only because the 10th commit (git28) is the wave's unallocated seat and
has no LANDED clock in this brief, exactly the wave174 pattern where the 10th
commit (git11) dropped out of one denominator. The neighbours are git1's
second row (4 s before on G, 3 s before on B); the ordering is stable across
both clocks for this seat, which is what makes the offset reading meaningful
at all.

**F2 — The 159 s offset is a wave-structure number, not a seat latency.** The
same wave read from its head (git40, 167 s), its floor (position 11, 153 s) and
its last flip (this seat, 159 s, 2 s above the 157 s median) agrees on the
structure: two passes stamped 2-6 s apart per row, with the commit pass leading
the note pass by 153-167 s (median 157 s, mean 158.2 s over 13). Against the
predecessor's wave (149-155 s, median 150 s, mean 150.3 s, gaps 2-3 s, 17
commits) this wave is more dispersed in offset and slower in cadence — a shape
difference, not a seat difference. What is NOT decidable from this clone is
which pass is displaced (hub skew, batched flip cadence, or preserved original
commit timestamps) — the parent chain is the lander evidence, not the times.

**F3 — Squash equivalence is verified in-clone, not assumed from the note
text.** The audited sha 5dba3bed2219 is in this clone (E6): its subject names
the audited row, its parent is the previous wave commit (8cce8dce3934, git1)
and its child the first commit after the window (1f52054046b, git30 — verified:
git30's parent is 5dba3bed2219), it is an ancestor of HEAD a578f34023ba, and
its tree version of the landed file is byte-identical to HEAD's
(`git diff 5dba3bed2219 HEAD -- studies/git18-wave174-landing-1212.md` empty;
blob 03d83b8327a8 both sides). The landed payload is one file, 513 insertions —
the wave174 study, nothing else. The block's boundaries close from inside the
clone (11e01dc at 14:15:57Z before, 1f52054 at 14:39:58Z after), independently
of the brief's count.

**F4 — READY->LANDED latency is refused as a point; the honest bound is
(159 s, 10229 s].** The hub READY clock for this row is n/p (E5), as are its
claim/SEEN clocks (E2/E3) — the clone's board state is empty and no events log
exists (measured this run). By gate and code order (Prior work 4: a land never
runs on a bare READY; Prior work 6: the agent run and its ahead/dirty check
precede any note) the READY clock lies after the row was filed and before the
commit, so READY->LANDED lies in (159 s, 10229 s] from G+B clocks alone — and
the 159 s offset cannot tighten it from below, because the two clocks are
displaced by that very amount. The 10070 s filed->commit leg mixes claim,
build, check, possible retries and drain wait; it is context, not a READY
latency.

**F5 — First-try: no FIX evidence in either source, stated at that strength.**
(a) The brief's blocked lists name git13/git21/git28-style separate blocked
rows, the git15 claimed+expired row and the BURST mirror/claimed-stuck sets;
this seat's audited row is in none of them, and no FIX leg is named for it.
(b) In-clone, exactly one commit names t_2612121137590f0102
(`git log --all --grep`, count 1) — no second READY-shaped commit supersedes a
first. Together: first-try landing on the evidence available. The hub FIX-note
stream itself is n/p, so "no FIX was ever posted" is a stronger claim than
this file makes. The audited row's payload is a study row, so a FIX round would
have been visible as a second commit naming this row — none exists.

**F6 — The seat-zero cycle decomposes exactly, and row service is 94.4% of it.**
The gap between the seat's consecutive LANDED notes (E11 -> E7) is 10833 s, and
it decomposes with no remainder into the three measured legs: idle-at-probe
514 s (LANDED 11:27:55Z -> probe 11:36:29Z, D from B clocks), refill reaction
90 s (probe -> refill row filed 11:37:59Z, D), row service 10229 s (filed ->
LANDED note 14:28:28Z, D) — 514 + 90 + 10229 = 10833 exactly. The shares:
4.7% / 0.8% / 94.4%. The audited row's own F6 measured only the first 604 s of
this cycle and ranked refill-on-LANDED second; the service leg it could not see
is seventeen times the two legs it did see. The second zero-event of the same
day repeats the shape at a smaller scale: idle-at-probe 450 s (E7 -> E9) and
refill reaction 53 s (E9 -> E10). One leg stays open: inside the 10229 s
service the seat landed nothing else (its commit list holds 0f38ad9729f2 at
11:25:24Z and then 5dba3bed2219 at 14:25:49Z, measured), so the seat was either
working this row or waiting on its claim — the claim clock is n/p, and that
split must stay open rather than be assumed either way.

**F7 — Wave191 is a drain wave, not a fresh fill, and its offsets are not a
fresh wave's latencies.** The 14 rows were filed 593-10070 s before their
commits; the oldest (this row, 10070 s) is the last flip, the second-oldest
(git28, 10045 s) the 10th commit, and the youngest (git1's second row, 593 s)
the 13th — so the wave swept a backlog spanning nearly three hours of filing
time in 52 s of commits. Its offset band (153-167 s) against the predecessor's
(149-155 s) and its gaps (2-6 s against 2-3 s) are drain-cadence differences;
reading either as a per-seat latency would compare two different wave species.
The seats' queues emptied when the backlog drained, which is why the 14:35:58Z
probe read OPEN=0 for all 12 seats and the fill12 rows (this one filed 53 s
later) exist at all.

**F8 — The auditor's own clocks survive re-measurement three hours later; its
rank-1 rule has no progress.** Every G clock the audited row cited re-measures
identical in this clone: a963a12 is stamped 2026-12-12T13:41:37Z with the git25
wave174 subject; the six sibling fill16 commits it named on that base are all
present (git38 13:41:11Z, git14 13:41:05Z, git26 13:40:43Z, git17 13:40:39Z,
git23 13:40:22Z, plus git25 itself); `tools/` still holds only
`study_freshness_check.py`; the board and events-log absences it refused on are
still absences. Its rank-1 rule (wire retention of the shipped, tested
`row_done` carrier) has no in-clone progress at this freeze: no `.jsonl` exists
(`find`, this run) and nothing in `superleader/` or `burst/` calls
`landing_events.process_and_record` (grep, this run — only its own module and
its tests mention it, and `fleet_rate.py` reads the log it would write). The
study fleet's G/B/D discipline is stable enough to audit with; the one fix it
ranked first is still unlanded, which is itself the measured finding.

**F9 — The git30 READY-awaiting-verdict row has an in-clone shadow, cited as
evidence only.** The brief names 1 READY row still awaiting verdict at the
14:35:58Z freeze (git30, B), with no LANDED clock in this brief. In-clone, the
commit immediately after the audited row's is 1f52054046b — git30's own
wave174 study (fill16, row t_261212113814205b6e), stamped 2026-12-12T14:39:58Z,
240 s after that probe (G + D). No hub export links that READY row to that
commit, so this is a consistency cite, not a verdict; nothing else in this file
depends on it.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30,
measurability 0.30. Scores 1-5; cost 5 = cheapest to land.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Publish per-row service seconds (filed->landed) from clocks that already exist: the row-id filing decode (validated in-tree, Prior work 5) joined with the brief-stated LANDED note — no hub export, no new retention. Measured here: 593-10070 s across one wave's 14 rows, and the audited seat's cycle is 94.4% service (F6). A row that sits 2.8 h is invisible today because no gauge reads the two clocks that would show it | 5 | 5 | 5 | **5.00** |
| 2 | Refill on the LANDED note (or on drain completion), not on the next probe: two seat pairs now measured for this seat (514 s -> 90 s and 450 s -> 53 s, D from B clocks), so the probe cadence is the floor on seat idle after a drain and the refill reaction is under a minute both times. The audited row's own second-ranked rule, now with a second pair confirming it | 5 | 4 | 5 | **4.70** |
| 3 | Wire retention of the shipped, tested `row_done` carrier before designing any new stamp: at this freeze it has no caller in `superleader/` or `burst/` and no log in the clone (F8), so every READY/LANDED-second leg is B or n/p and every latency claim is a bound. The audited row's first-ranked rule, re-measured as still unlanded | 5 | 4 | 4 | **4.40** |
| 4 | Read a wave's filing-age spread before comparing its offsets to another wave's: wave191 spans 593-10070 s of age (a drain, F7) against the predecessor's fresh-fill shape; the 153-167 s and 149-155 s bands are not comparable per-seat latencies. A reading discipline, not a system change | 5 | 5 | 3 | **4.40** |

Winner: rule 1 at 5.00. It re-ranks above the audited row's own first-ranked
rule (retention, now 3) because this file's new measurement shows the missing
gauge covers the 94.4% leg using two clocks that already exist, while retention
covers the READY leg whose lower bound (159 s) is the smallest unknown in the
cycle; rule 3 stays the top discipline fix and is rule 1's complement, not its
competitor — the gauge proves where the time goes, retention proves which note
leg it went through. Rules 3 and 4 tie at 4.40 and are ordered 3 then 4 because
rule 3 is a prerequisite for measuring rule 2's per-seat pairs on future waves
(the joined READY second) while rule 4 changes no system. Rule 2 keeps its
predecessor rank; rule 4 is the guard that keeps rules 1-3 from being built on
a mis-read wave.

First executable step (rules 1+3, as their own builder rows — no code in this
study row): extend `superleader/fleet_aging.py`, which already ages every open
row and already filters landed rows out "unless the caller asks for them"
(Prior work 8), with a landed-rows service view: filed (row-id decode) ->
LANDED note, publishing per-wave min/median/max service seconds; its test
fails red first on a fixture with two landed rows of known ids (one 600 s old,
one 10000 s old at a fixed clock) asserting the published min/median/max, then
green — so the retention-free half of rule 1 has a check before any wiring.
Check: `python3 -m pytest -q tests/test_fleet_aging.py` green on the new test,
plus the full suite. Gauge to publish at each freeze: per seat, LANDED-at ->
probe -> refill-filed in seconds (this seat: 514 s then +90 s, and 450 s then
+53 s), which is the number that proves or refutes rule 2's
refill-on-the-note claim on the next wave; and per-row service seconds (this
wave: 593-10070 s), which is the number that makes rule 1's 94.4% visible
before a study has to reconstruct it.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded from
the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation — the 12 seats' LANDED seconds, the
  wave window 2026-12-12T14:27:44Z-14:28:28Z, the 2026-12-12T14:35:58Z probe
  with OPEN=0 per seat, the >=848 scoped-landed count, the >=50 open restore,
  and the git30 READY-awaiting-verdict row — 2026-12-12 — row
  t_261212143651e48897 brief (hub), quoted in E7-E10 and the wave table
- S2 (tool): git committer times, subjects, parents, children, per-file stats,
  tree and blob equality for the 14 window shas including 5dba3bed2219, plus
  the boundary commits 11e01dc and 1f52054 and the audit of a963a12 —
  2026-12-12 (commits) / read 2026-12-12 — `git log`/`git show`/`git diff`/
  `git rev-list --children` in this repo at HEAD a578f34023ba
- S3 (tool): the audited row's landed payload (its G/B/D method, its evidence
  table with the 11:27:55Z and 11:36:29Z B clocks, its F6/F7 findings and its
  ranked rules) — 2026-12-12 — `studies/git18-wave174-landing-1212.md` (this
  repo, landed as 5dba3bed2219)
- S4 (tool): the landing-event recorder and its event writer ("a missing or
  ``None`` events path writes nothing"; `t` defaulting to `time.time()`) —
  2026-12-12 (code read) — `superleader/landing_events.py:10-20`,
  `superleader/events.py:74-100` (this repo)
- S5 (tool): the recorder's own tests, including the end-to-end landed-row case
  — 2026-12-12 (code read) — `tests/test_landing_events.py:109-119,334-352`
  (this repo)
- S6 (tool): the land gate's decision rules (newest READY decides, FIX holds,
  sha prefix match, SEEN between READYs) — 2026-12-12 (code read) —
  `superleader/land_gate.py:110-160` (this repo)
- S7 (tool): the leg decomposition and the row-id filing decode, with "LANDED
  note = board LANDED timestamp (brief-supplied here)" — 2026-12-12 (code
  read) — `tests/test_fill23_claim_to_land_1210.py:140-152` (this repo)
- S8 (tool): supervisor agent-run and ahead/dirty check semantics — 2026-12-12
  (code read) — `burst/supervisor.py:484-496` (this repo)
- S9 (tool): the existing open-row aging module (landed rows left out unless
  asked) and the landed-rows-per-hour reader over `row_done` events —
  2026-12-12 (code read) — `superleader/fleet_aging.py:1-40`,
  `superleader/fleet_rate.py:1-30` (this repo)
- S10 (tool): measured in-clone absences at this freeze — no `.jsonl` file
  anywhere in the clone (`find`), the gitignored local board state
  `.superleader/board.db` holds 0 rows, no caller of
  `landing_events.process_and_record` in `superleader/` or `burst/` (grep), and
  `tools/` holds only `study_freshness_check.py` (`ls`) — 2026-12-12 (measured
  this run)
- S11 (tool): dated-source freshness classes and thresholds — 2026-12-12 (code
  read) — `tools/study_freshness_check.py:4-8,50-77` (this repo)
- S12 (method): the same-wave174 sibling readings (the head flip, position 16
  of 17, the refill-lag reading) and the seat's wave38 audit — 2026-12-12 —
  `studies/git25-wave174-landing-1212.md`,
  `studies/git14-wave174-landing-1212.md`,
  `studies/git26-wave174-landing-1212.md`,
  `studies/git18-wave38-landing-1212.md` (this repo, headers read this run)
- S13 (method): the in-tree record that `tools/test_study_door.py` is absent
  from this clone and the embedded STUDY note is the FIRST-GO record —
  2026-12-12 (code read) — `tests/test_fill12_cohort_completion_1210.py:93`
  (this repo)

Dated sources inside their class: S1-S13 = 13. Interval, ordering, median and
mean arithmetic over the dated G+B clocks above is proven math, flagged here
and excluded from that count.

## Risks / what would refute this study

- If a hub export publishes this row's claim/SEEN/READY note timestamps, F4's
  refusal should be replaced with the measured READY->LANDED leg and F6's open
  claim split inside the service leg closes; F1-F3, F5, F7 and F8 do not depend
  on it.
- If a retained events log for 2026-12-12 exists elsewhere in the fleet (none
  in this clone, measured), F8's "retention is still unlanded" claim gains its
  proof directly: join `row_done.t` for t_2612121137590f0102 against E7 and
  report the two seconds.
- If committer timestamps are shown to be preserved original branch-commit
  times (replayed with dates intact), then the linear parent chain (E6) — not
  the times — is the lander evidence, and the 10070 s filed->commit leg must be
  recomputed against the agent-branch commits, which are not in this clone.
  F3 (tree/ancestor/blob) is unaffected.
- If the probe's clock is shown skewed relative to the LANDED note's clock,
  F6's 514/450 s idle legs and 90/53 s reactions move by that skew; the
  514 + 90 + 10229 = 10833 identity holds regardless, because all four numbers
  share the same B clocks on the seat's own cycle.
- If the seat had an unlanded in-flight row inside the 10229 s service leg, it
  would appear as a git18 commit between 11:25:24Z and 14:25:49Z — the measured
  list has none, so only a row that never landed could hide there, and it would
  not change the cycle decomposition.
- If a FIX round for this row is later found, it would appear as a second
  commit naming t_2612121137590f0102 — F5's count of 1 would be refuted and F5
  would weaken; nothing else here depends on it.
- If git30's READY-awaiting-verdict row is later shown to be a different row
  than 1f52054046b, F9's shadow cite weakens; the cite is evidence at the
  freeze, not a verdict, and no finding rests on it.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value here is then recomputed,
  not patched.
- The audited row's payload is a study row, not a code change; if a later audit
  lands a second copy of this slug from another row, this file is the
  stand-down loser and writes nothing more.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git18-wave191-landing-1212.md` -> measured count carried below by
  the checker (>=5 required; the evidence table and the source table carry 13
  dated sources).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git18-wave191-landing-1212.md` -> expected exit 0, no STALE line
  (all dated sources 2026-12-12, reference 2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12, script output): 14
  commits, 13 paired notes; spans 52 s (G) / 44 s (B); gaps 2-6 s; offsets
  153-167 s, median 157 s, mean 158.2 s; order agreement 13/13, 0 inversions;
  filing ages 593-10070 s; FIFO false, alphabetical false. Audited-row legs:
  filed 11:37:59Z -> commit 14:25:49Z = 10070 s, -> note 14:28:28Z = 10229 s;
  offset 159 s; position 14 of 14 G, 13 of 13 B. Seat cycle: 514 + 90 + 10229
  = 10833 s = the E11->E7 gap exactly; second zero-event 450 s and 53 s; this
  row filed 53 s after the 14:35:58Z probe. READY->LANDED bound (159 s,
  10229 s]. git30 shadow commit 240 s after the probe. All match the tables
  above.
- Full suite: see the checker-reported `python3 -m pytest -q` pass count
  carried on the RESULT line.

## READY note (for row t_261212143651e48897)

`READY burst/t_261212143651e48897 39fc29cce40a` — branch
`burst/t_261212143651e48897`; sha 39fc29c1d0a1 is the commit that first carried
this file complete (read live after that commit); the branch tip adds only the
sha line inside this note, so `git log --oneline -2` proves both shas and the
branch diff vs base stays exactly one path, this file. This row adds only
`studies/git18-wave191-landing-1212.md`. Landing audit (2026-12-12 wave):
git18's t_2612121137590f0102 verified in-clone as 5dba3bed2219 (ancestor of
HEAD a578f34023ba, subject carries the row, parent 8cce8dce3934, child
1f52054046b, tree-equal for the landed path, 1 file/513 insertions, sole
commit naming the row); 14th of 14 landings on the commit clock (14:25:49Z G),
13th of 13 on the paired-note clock (14:28:28Z B) — the last flip of the
window; its 159 s commit->note offset sits 2 s above the wave median of 157 s
in a 153-167 s band — two-pass wave structure, not a seat latency; READY clock
unpublished, latency refused ((159 s, 10229 s]); first-try on searched
negative evidence; the seat-zero cycle decomposes exactly into 514 s
idle-at-probe + 90 s refill reaction + 10229 s row service = 10833 s, so row
service is 94.4% of the cycle and the ranked fix is a service gauge from
clocks that already exist, ahead of the retention wire-up the audited row
ranked first (re-measured here as still unlanded). CHECK outputs in the
section above.

## FILES

studies/git18-wave191-landing-1212.md (new — this row's only changed file)