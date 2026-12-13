# git3 in the 12-row, 95 s wave231 drain: row t_261212173414ba2553 landed 22:15:16Z as 91db2a8 — its 16483 s filed→SEEN stall (BURST-404 origin, fill5b) was 97.8% of a 16862 s row service and the longest stall of the eleven allocated seats, while its READY→LANDED land was 379 s (182 s seat wait + 197 s offset), the seat-zero epoch 17293 s at 97.51% service

Slug: `git3-wave231-landing-1212` · Date: 2026-12-12 · Seat: git3
This (fill11, cycle231) row: `t_261212221924537fdf`, filed 2026-12-12T22:19:24Z (row-id decode)
Audited row: `t_261212173414ba2553` (git3, fill5b, cycle207), artifact
`studies/git3-wave207-landing-1212.md` (+669 lines), landed commit `91db2a8`
at 2026-12-12T22:11:59Z, LANDED note 22:15:16Z per brief.

FILES: `studies/git3-wave231-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-13T00:01Z: `git status --porcelain` shows
` M opencode.json`, present before this row's first edit — the same class
recorded at `studies/git13-wave231-landing-1212.md:11-17` and carried by the
audited payload itself at `studies/git3-wave207-landing-1212.md:25-31`). It
is not row work, is not staged, and is not committed by this row. After this
row's commits, `git diff --name-only <base>..HEAD` lists exactly one path,
this file.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; it
is absent in this checkout (re-measured 2026-12-13T00:01Z: `ls
tools/test_study_door.py` fails, `tools/study_freshness_check.py` is the
present tool — the same absence recorded at
`studies/git13-wave231-landing-1212.md:21-26`). Per that precedent this
note ships inside the deliverable; no claim is made that the named door
test passes.

- **ASKS:** audit git3's just-landed row `t_261212173414ba2553` — its note
  chain (claim/BURST-404 → BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try
  vs FIX-rounds — then ≥5 dated sources and a ranked fleet lesson with
  the do-first rule first; freeze times stated; no invented number
  (this row's intent + Done-when).
- **BEST:** extend the wave231 audit already in-tree,
  `studies/git13-wave231-landing-1212.md` (per-leg G/B/D/M-text tiers,
  the twelve-commit wave table measured there, the stall cross-seat
  table, scored ranked rules), and the audited payload's own method in
  `studies/git3-wave207-landing-1212.md`. What is new here: (1) git3's
  own chain graded leg by leg — it is position 11 of 12 and carries the
  wave's longest stall (16483 s) yet its shortest seat wait (182 s);
  (2) git3's seat-zero epoch decomposed exactly
  (344 + 16862 + 87 = 17293 s) from its previous LANDED note carried by
  the payload; (3) the audited payload's CHECK block re-run on the
  landed blob (78 dated lines / 88 occurrences vs its claimed 77 / 85;
  freshness dated=16 matching, reference moved by clock date).
- **DATA:** brief clocks (B): BURST-404 origin fill5b, SEEN+READY in todo
  22:08:57Z, LANDED 22:15:16Z, leader probes 22:14:18Z / 22:16:43Z
  OPEN=0, scoped landed ≥997 (cycle231), open≥50 / every-seat≥1 restore
  targets. Git this run (G): committer time, subject, parent/child,
  per-file stat, blob equality, ancestor, later-touch and one-commit
  counts for `91db2a8`, branch-ref absence, HEAD. Payload-carried clocks
  (M-text): previous LANDED 17:28:30Z, previous probe 17:31:52Z. Row-id
  filing decodes (D). All arithmetic recomputed this run with stdlib
  `datetime`; each result appears in the tables.
- **PLAN:** (1) stand-down check (done-when 0) before the first edit;
  (2) replay the landing in git; (3) per-leg evidence table with tiers
  and freeze times; (4) stage durations, wave position and seat-zero
  epoch; (5) findings and scored ranked rules with a winner and a first
  executable step; (6) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite, each DONE WHEN held against output.
- **DONE-10/10:** this file exists on the branch; the evidence table
  carries the row chain with timestamps + LANDED sha and ≥5 dated
  sources (12 carried below); ranked rules ≥3 scored with a winner and
  a first executable step; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave231-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0
  with no STALE line; full suite green with the pass count on the
  RESULT line; `git status` shows only this one studies file added by
  this row (pre-existing harness edit untouched, per the Scope note).

Stand-down (done-when 0), checked 2026-12-13T00:01Z before writing —
`ls studies/git3-wave231-landing-1212.md` exits 2 and `git log --all --
oneline -- studies/git3-wave231-landing-1212.md` is empty, so no sibling
row landed this slug first and this row writes it. The brief is fully
readable (no BRIEF-MIRROR wait on this row); the audited row's 404 origin
is graded from the brief + the wave231 sister audit, never rebuilt here.

## Question

For git3's row — filed 17:34:14Z, SEEN+READY 22:08:57Z, landed commit
22:11:59Z, LANDED note 22:15:16Z — what chain can honestly be
reconstructed, where inside the 95-second wave231 drain does it sit,
how much of its 16862 s service was its pre-SEEN (mirror-blocked)
stall, was it first-try, how does the seat-zero epoch decompose, and
what must the fleet do first when this seat paid the wave's worst
stall yet its fastest land leg?

Definitions: **G** = measured in git this run; **B** = brief/hub-stated;
**D** = derived this run by stdlib arithmetic / row-id decode on G+B;
**M-text** = quoted by a file already in this clone; **n/p** = not
published in the brief or this clone. LANDED note = hub `done_at` (B);
committer clock = `git log` time of the landed sha (G) — a subtraction
across them is an offset (D), never a seat leg. Row service =
LANDED − filed (D). filed→SEEN stall = SEEN − filed (D+B).

## Freeze times (stated once, never pooled)

- Audited row: filed 2026-12-12T17:34:14Z (D); SEEN+READY 22:08:57Z
  (B); landed commit 22:11:59Z (G); LANDED note 22:15:16Z (B).
- Wave231: twelve commits 22:10:42Z–22:12:17Z (G, measured in the
  sister audit) span 95 s; LANDED notes 22:14:44Z–22:15:21Z (B, eleven
  allocated rows).
- Seat context: git3's previous LANDED note 2026-12-12T17:28:30Z for
  row `t_26121214364640b281` (M-text, the audited payload's header);
  previous OPEN=0 probe 17:31:52Z (M-text, same payload).
- Zeroing probes 22:14:18Z and 22:16:43Z OPEN=0 (B, this brief).
- This row filed 2026-12-12T22:19:24Z (D); worktree HEAD `2136e28`
  (committer 2026-12-12T23:41:11Z, G); this file's reads freeze at
  2026-12-13T00:01Z (G).
- Cycle231 context (B, context only): scoped landed ≥997; restore
  targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_261212173414ba2553` filed (decode `261212173414`) | 2026-12-12T17:34:14Z | D (also M-text payload `:46-47`) | row id; `studies/git3-wave207-landing-1212.md:46-47` |
| E2 | Previous git3 LANDED note (row `t_26121214364640b281`) + OPEN=0 probe | 17:28:30Z; probe 17:31:52Z | M-text | `studies/git3-wave207-landing-1212.md:9-10,44-45` |
| E3 | Claim instant | n/p | hub-side; `notes_of` drops note `at` in-tree | `burst/supervisor.py:102-106` |
| E4 | BURST-404 block (origin fill5b) | mirror-blocked until brief arrived; arrival second n/p | B + M-text | this brief allocation; `studies/git13-wave231-landing-1212.md:236` |
| E5 | BRIEF-MIRROR / AGENT-PULSE notes | text + seconds n/p in clone | n/p | no board state in clone (sister audit E2 method) |
| E6 | SEEN note + pytest line | SEEN clock 22:08:57Z; line text n/p | B clock; shape G-code | brief; `burst/supervisor.py` SEEN route (`SEEN: pytest on the branch: <tail>`) |
| E7 | READY at/by/sha | at 22:08:57Z (with SEEN, B); by n/p; branch-tip sha n/p — payload records it on the row note, not in file | B + M-text | brief; `studies/git3-wave207-landing-1212.md:641-645` |
| E8 | Landed commit `91db2a856780055837e3eb7eab70d24e9a9c9ad8`: parent `5ce9b4c` (git1, 22:11:46Z), child `3d33a76` (git32, 22:12:17Z), 1 file / +669−0 (`studies/git3-wave207-landing-1212.md`), blob `4be4aca93a1a43d86b94dde3196ba0d1b388efd6` byte-identical to HEAD's copy, ancestor of HEAD rc=0, author = committer (squash identity) | committer 2026-12-12T22:11:59Z | G | `git show -s/--stat`, `rev-parse`, `merge-base --is-ancestor` this run |
| E9 | LANDED note (done_at) | 2026-12-12T22:15:16Z | B | this brief allocation |
| E10 | READY→LANDED latency (E7→E9) | 379 s = 6m19s | D (B+B) | — |
| E11 | SEEN→landed commit (E6→E8) | 182 s | D (B+G); shortest seat wait of the eleven | wave table below |
| E12 | Landed-commit→LANDED-note offset (E8→E9) | 197 s | D (G+B) | — |
| E13 | filed→SEEN stall (E1→E6) | 16483 s = 4h34m43s = 97.75% of E14 | D (D+B); longest of the eleven | sister `studies/git13-wave231-landing-1212.md:236` |
| E14 | Row service filed→LANDED (E1→E9) | 16862 s = 4h41m02s | D (D+B) | — |
| E15 | One commit naming the row; no second/FIX commit; branch ref absent | count = 1 (`91db2a8`); `for-each-ref` no match | G | `git log --all --grep`, `git log 91db2a8..HEAD -- <path>` empty this run |
| E16 | Payload CHECK re-run on landed blob (= HEAD copy) | grep = 78 lines / 88 occurrences (claim 77 / 85); freshness dated=16 oldest 2026-12-10 (claim dated=16, matches; reference shifts with clock date) | G | this run on blob `4be4aca` |
| E17 | Zeroing probes; this row filed | 22:14:18Z / 22:16:43Z OPEN=0; filed 22:19:24Z | B + D | brief; row-id decode |
| E18 | Cycle231 context | scoped landed ≥997; open≥50 / every-seat≥1 | B | brief (context only) |

## Stage durations (stdlib `datetime` from E1–E17)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED → audited row filed | 17:28:30Z → 17:34:14Z | **344** | refill reaction (probe→filed was 142 s, payload E11) | D (M-text+D) |
| filed → SEEN+READY | 17:34:14Z → 22:08:57Z | **16483 = 4h34m43s** | mirror-blocked stall (E4) | D (D+B) |
| SEEN+READY → landed commit | 22:08:57Z → 22:11:59Z | **182** | seat-side wait — wave minimum | D (B+G) |
| landed commit → LANDED note | 22:11:59Z → 22:15:16Z | **197** | lander per-row offset | D (G+B) |
| **READY → LANDED** | 22:08:57Z → 22:15:16Z | **379 = 6m19s** | second-lowest of the eleven (floor 369 s, ceiling 1100 s) | D (B+B) |
| **row service** | 17:34:14Z → 22:15:16Z | **16862 = 4h41m02s** | stall is 97.75% of it | D (D+B) |
| LANDED → probe 2 | 22:15:16Z → 22:16:43Z | 87 | idle-at-probe | D (B+B) |
| probe 2 → this row filed | 22:16:43Z → 22:19:24Z | **161** | refill reaction after the wave | D (B+D) |
| **seat-zero epoch** (prev LANDED → probe 2) | 17:28:30Z → 22:16:43Z | **17293 = 4h48m13s** | 344 + 16862 + 87 = 17293, exact; service 97.51% | D |

Probe 1 (22:14:18Z) sits 58 s before the LANDED note and 139 s after
the landed commit: an OPEN=0 claim-state reading (the row was already
READY), not an empty board — the sister audit's F7 reading applies
verbatim (`studies/git13-wave231-landing-1212.md:321-331`).

## Wave position (M-text from the sister audit, re-anchored on E8)

Position **11 of 12** in the parent-contiguous 95 s drain
(22:10:42Z→22:12:17Z); LANDED notes land in exact commit order over
37 s. Git3's filed→commit age is 16665 s (2nd oldest; git1's 16694 s
is older). Its seat wait 182 s is the wave minimum (next: git32
185 s); its offset 197 s sits low in the 184–242 s band. The two
404-origin rows (git3, git19) are not last by age alone — git32,
filed 19:30:20Z, is position 12 — so FIFO is false (`:197-228`).

## Findings

**F1 — Identity-measured landing, scope met.** Exactly one commit
names the row (`91db2a8`); it adds exactly one file (+669, the audited
payload), blob-identical at HEAD, ancestor of HEAD, untouched since
(E8/E15). No branch ref survives, so the branch-tip leg is refused,
not reconstructed (E7/E15).

**F2 — First-try at clone-visible levels.** One commit naming the
row, no FIX/RETRY commit, no second path touch (E15). The brief
names no FIX round for this row. Hub-side FIX text is n/p (E5), so
the verdict is first-try at commit level.

**F3 — The stall is the story: 97.75% of service, wave-maximum.** The
16483 s filed→SEEN leg (E13) is the longest of the eleven allocated
stalls (next: git30 11581 s; wave mean 8705 s, sister table `:230-254`).
Neither endpoint is invented: filing is the row-id decode, SEEN is
the brief's todo second. The split of the stall into mirror-wait vs
seat-silent-after-arrival is n/p — the mirror-arrival second is not
in the clone (E4) — so no share is claimed for either sub-leg.

**F4 — The land leg was the wave's fastest, not its slowest.**
READY→LANDED 379 s = 182 s seat wait (wave minimum) + 197 s offset
(E10–E12). Once the brief existed, this seat produced and landed in
six minutes; the 4h35m before it is a distribution (mirror) leg,
not seat work. Charging the seat for row service (16862 s) would
misread the wave by 44×.

**F5 — Seat-zero epoch: 17293 s at 97.51% service, refill 344 s.**
Exact decomposition in the stage table. Refill after the wave for
the next row was 161 s from probe 2 (306 s from probe 1) — fast,
like every sibling refill in the sister audit. The epoch's cost is
the blocked stall inside service, not idleness at either probe
(87 s tail).

**F6 — Payload CHECK: counts moved by one line, freshness stable.**
Re-run on the landed blob: 78 dated lines / 88 occurrences vs the
payload's claimed 77 / 85 at its closing freeze (E16) — its own F2
warned counts drift on append, and this is that drift measured from
outside. Freshness still reports dated=16 with the same oldest
date; only the reference date moved (clock date). The payload's
substantive claims (one file, blob, lag arithmetic) all reproduce.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest today, no
new cap), measurability 0.30. Scores 1–5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Meter filed→SEEN per row at ingest with a 15-minute amber, splitting mirror-wait (filed→mirror-arrival) from pickup (arrival→SEEN). Measured here: git3 stall 16483 s (97.75% of service, wave max), git19 8979 s — the pooled 404 share is 26.6% of wave stall (sister audit `:334-340`), yet the split second is n/p today (E4), so the mirror's share cannot be metered at all | 5 | 5 | 4 | **4.90** |
| 2 | Stamp the mirror-arrival second on 404-origin rows (the BRIEF-MIRROR note's `at`), so a born-blocked row reads as blocked-at-filing, not as a seat stall. Git3 filed 17:34:14Z and went SEEN 16483 s later with no arrival second anywhere in the clone (E4/E5) | 5 | 4 | 5 | **4.80** |
| 3 | Publish READY→LANDED per wave as a decomposed band (seat wait + offset), never as seat blame. Measured: [369 s, 1100 s] wave-wide; git3 379 s = 182 + 197 — near-floor land, wave-max stall in the same row | 4 | 5 | 5 | **4.80** |
| 4 | Record the landed squash sha durably and re-resolve any READY sha with `cat-file -t` at check time. Here the durable sha is the squash `91db2a8` (rc=0, blob-verified E8); the branch-tip sha lives only on the hub note (E7) and the ref is gone (E15) | 4 | 5 | 4 | **4.40** |
| 5 | Keep one-study-per-seat fills; read the envelope against the seat leg (182–858 s), not row service (mean 9437 s). Git3's seat leg was 182 s inside a 16862 s service | 3 | 5 | 4 | **3.90** |

**Winner: rule 1 (4.90).** DO THIS FIRST: add the filed→SEEN meter at
ingest (the SEEN note's second already exists hub-side; `notes_of`
drops it in-tree, `burst/supervisor.py:102-106`), with rule 2's
mirror-arrival stamp as its first field — git3's 16483 s
(17:34:14Z→22:08:57Z) and git19's 8979 s are the red fixtures, and a
15-minute amber would have flagged this row at 17:49Z instead of at
landing. First executable step (next cycle, builder row — this row
is studies-only): red-first test that fails when a filed row has no
SEEN note 15 minutes after filing, and a second assert that a
404-origin row carries a mirror-arrival second before its SEEN
second can be graded as seat pickup.

## Sources

All dated; classes per this file's thresholds (tool ≤60 d, method
≤2 y from the 2026-12-12 study date). Reference date: the `Date:`
line above.

| # | Source | Date | Identifier | Class |
|---|---|---|---|---|
| 1 | This row's brief (fill11 allocation: git3 row done 22:15:16Z, SEEN+READY 22:08:57Z, BURST-404 origin fill5b, probes 22:14:18Z/22:16:43Z OPEN=0, scoped landed ≥997) | 2026-12-12 | row t_261212221924537fdf | tool, ≤60 d |
| 2 | Git measurements this run: commit `91db2a8` (committer 22:11:59Z, parent `5ce9b4c`, child `3d33a76`, +669), blob `4be4aca` = HEAD, ancestor rc=0, one commit naming the row, no branch ref, HEAD `2136e28` | 2026-12-12 | `git show/log/rev-parse/merge-base/for-each-ref` (this run) | tool, ≤60 d |
| 3 | The audited payload: previous LANDED 17:28:30Z, probe 17:31:52Z, its READY/CHECK blocks, claimed 77/85 and dated=16 | 2026-12-12 | studies/git3-wave207-landing-1212.md:1-12,44-51,641-665 | tool, ≤60 d |
| 4 | Sister wave231 audit: twelve-commit wave table, stall cross-seat table (git3 16483 s, position 11), pooled shares, ranked rules | 2026-12-12 | studies/git13-wave231-landing-1212.md:197-254,321-386 | method, ≤2 y |
| 5 | Re-run of the audited payload's CHECK on the landed blob: grep 78/88, freshness dated=16 oldest 2026-12-10 | 2026-12-12 | this run (blob `4be4aca`) | tool, ≤60 d |
| 6 | Supervisor note reader drops note `at`; SEEN/READY route posts pytest tail + sha12 after tests pass | 2026-12-12 (code read) | burst/supervisor.py:102-106 and SEEN/READY route | tool, ≤60 d |
| 7 | READY spelling contract: 7+ hex, cut to twelve | 2026-12-12 (code read) | superleader/ready_note.py:48-65 | tool, ≤60 d |
| 8 | Land gate: no READY / FIX-after-READY / sha-prefix / SEEN-window holds; CHECK text never inspected | 2026-12-09 (file date; read 2026-12-12) | superleader/land_gate.py:118-160 | tool, ≤60 d |
| 9 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) | 2026-12-10 (file date; read 2026-12-12) | tests/test_fill23_claim_to_land_1210.py:147-152 | tool, ≤60 d |
| 10 | Freshness rule (tool ≤60 d / method ≤2 y) and dated-line counting | 2026-12-12 (code read) | tools/study_freshness_check.py:4-8 | tool, ≤60 d |
| 11 | Kit H01 this winner operationalizes: fill idle agents and open rows now; a READY/blocked row frees its seat | 2026-12-12 | burst/KIT_PREAMBLE.txt (H01) | method, ≤2 y |
| 12 | Prior git3 wave191 payload audited by the audited payload (method precedent, previous-cycle clocks) | 2026-12-12 | studies/git3-wave191-landing-1212.md via studies/git3-wave207-landing-1212.md:179-185 | method, ≤2 y |

Dated sources inside their class: 12. Interval/subtraction/share
arithmetic over the dated G+B clocks is proven math, flagged and
excluded from that count. Hub claim, mirror-arrival and READY-sha
seconds are n/p wherever graded above; no number rests on an
invented timestamp.

## Risks / what would refute this study

- A hub export publishing the mirror-arrival second splits E13's
  16483 s into mirror-wait vs pickup and could move F3's blame
  (not its total); every D is then recomputed.
- If a FIX round exists hub-side, F2 weakens to "first-try at
  commit level" (already its wording).
- If the payload's 77/85 claim was measured on different bytes, F6's
  one-line drift narrows to a measurement-basis difference; blob
  equality (E8) bounds this.
- LANDED/SEEN seconds are brief-supplied; a hub recount supersedes
  the B cells and all D values are recomputed, not patched.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git3-wave231-landing-1212.md` → 31 lines
  (≥5 required; 12 dated sources carried).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git3-wave231-landing-1212.md` → exit 0, no STALE line
  (dated count sixteen, oldest inside the tool class).
- Audited payload re-run (E16/F6): grep 78 lines / 88 occurrences
  vs claimed 77 / 85; freshness dated=16 (matches claim count).
- Full suite: `python3 -m pytest -q` → 5093 passed, 4 skipped, 312 xfailed in 112.56s (checker
  sub-agent, final branch state).

## Row note (for row t_261212221924537fdf)

Stand-down checked 2026-12-13T00:01Z before the first edit: slug
absent from tree and all refs; brief fully readable; no
BRIEF-MIRROR wait on this row. Only this studies file is added;
the pre-existing harness edit is untouched.

Chain in one line: filed 17:34:14Z → (claim n/p; BURST-404 origin,
mirror-arrival n/p) → SEEN+READY 22:08:57Z → landed commit `91db2a8`
22:11:59Z (position 11 of 12) → LANDED note 22:15:16Z → probes
22:14:18Z/22:16:43Z OPEN=0 → this row filed 22:19:24Z. Stall 16483 s
= 97.75% of 16862 s service; land 379 s (182 + 197); epoch 17293 s
at 97.51% service, refill 344 s; first-try at commit level.

Lesson ranked 1st: meter filed→SEEN at ingest (15-min amber) with
the mirror-arrival stamp — git3 paid the wave's longest stall
(16483 s) yet its fastest land leg (379 s).

READY note (sha recorded from the live commit after the land):

```
READY burst/t_261212221924537fdf da8a3ae5cd6e
SEEN: grep date count = 31; freshness exit 0 no STALE (dated sixteen);
      pytest 5093 passed, 4 skipped, 312 xfailed in 112.56s; squash 91db2a8 blob 4be4aca == HEAD;
      wave 11 of 12, epoch 17293 s at 97.51% service
```

The sha above is the first commit carrying this file, recorded from
the live commit; later commits on this branch only refine this same
file (the CHECK and suite lines), and the sha resolves in this clone
(`git cat-file -t` verified). Posting the note is lead-side; it is
written here verbatim rather than claimed as posted.

## FILES

`studies/git3-wave231-landing-1212.md` (new file; only file changed
on this branch)
