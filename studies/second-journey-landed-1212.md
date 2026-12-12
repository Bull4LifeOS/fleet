# SL-GOAL study: second-journey landed — git36 fill27 row `t_261212004546ab6b18` (done 2026-12-12T01:27:04Z, brief; evid `4eaeb16a6e01`) and the chain it closes

Study date: 2026-12-12
Seat: git36 · Row: t_261212012820a548f9 · Slug: `studies/second-journey-landed-1212.md`

Board goal title quoted from this row's own brief (C13): "SL-GOAL fill8
(cycle118 replacements): eight studies for seats zeroed by the 01:26Z landing
wave" — git36's allocation is "Your second-row journey incl. today's landing
(done 01:27:04Z): full note chain with timestamps, ranked lessons."
Evidence freeze: clone scan at HEAD `73d19559f212` on 2026-12-12T01:57:21Z
(`date -u`, `git log`); instants not in the clone are labelled brief-supplied,
never repo-verified. Stand-down check: this slug was absent from `studies/`
at freeze (`ls studies/second-journey-landed-1212.md` fails), so no other
row landed it first.

FILES: studies/second-journey-landed-1212.md (new)

Scope note: this worktree carried the pre-existing unstaged `opencode.json`
harness edit at turn start (1 insertion, 1 deletion). It was reverted before
the first edit (`git checkout -- opencode.json`, status clean after) — the
exact handling this seat's earlier rows recorded for themselves
(`studies/second-journey-update-1210.md:18-23`). No other file is created
or changed.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: Reconstruct git36's second-journey chain including today's landing:
  the fill27 row `t_261212004546ab6b18` that the brief states as done
  2026-12-12T01:27:04Z, evidenced, repo-verified, by commit `4eaeb16a6e01`
  (`studies/second-journey-update-1210.md`, 278 insertions, author
  2026-12-11T20:24:30-05:00 = 2026-12-12T01:24:30Z). Tabulate the full
  SEEN/FIX/READY/LANDED chain for the two earlier compared rows plus today's
  row, test the brief's `01:27:04Z` instant against its evid commit (the
  predecessor's R1 check, S2), and rank lessons for the next seat. Done-when:
  this file exists; evidence table with row ids + timestamps and a source
  class per row; >=5 dated sources in threshold; ranked conclusion; brief
  CHECK passing; only this file changed.
- BEST: Reuse, do not rebuild. The two-row compare and its correction of the
  `04:11:48Z` git20 conflation are already measured (S2, re-verified there at
  a 2026-12-12 freeze; S3, S4). The only honest update is: verify today's
  brief instant against its evid commit subject and lag, extend the chain to
  this row (filed 2026-12-12T01:28:20Z derived, 76 s after the done note),
  and re-rank. Row identifiers are used instead of ordinals wherever the
  allocation's "second-row" wording could be miscounted (see F2).
- DATA: (a) brief-supplied instants, labelled B: the 8-flip wave
  2026-12-12T01:26:49Z-01:27:04Z; git36 done 2026-12-12T01:27:04Z; per-seat
  done instants git33 2026-12-12T01:26:53Z, git40 2026-12-12T01:27:00Z,
  git45 2026-12-12T01:27:02Z (this brief's allocation list); leader probe
  2026-12-12T01:27:55Z with OPEN=0 per seat. (b) repo-verified this run at
  HEAD `73d19559f212`, freeze 2026-12-12T01:57:21Z (R): commit `4eaeb16a6e01`
  1 file / 278 insertions, subject names row `t_261212004546ab6b18` and
  seat git36, ancestor of HEAD; control commits `299c8c6af39f` (git33,
  2026-12-12T01:24:22Z), `4595c56ec63c` (git40, 01:24:27Z), `44b56b0eac08`
  (git45, 01:24:28Z), each subject naming its own row; earlier evid commits
  `4a907e63288a`, `1bf7c051e997`, `db29cc7164aa` all ancestors of HEAD;
  filing instants derived from the row-id encoding (first 12 digits
  YYMMDDHHMMSS UTC, S2 `:55-56`), labelled D; every interval recomputed
  with `python3` this run. No number is invented; a field no source carries
  is written "not recorded".
- PLAN: (1) confirm the slug is unused (done above); (2) read S2/S3/S4/S5;
  (3) re-verify today's evid commit + the three control commits at HEAD;
  (4) tabulate all three rows per stage with source class; (5) test the
  `01:27:04Z` attribution (subject match + lag + wave cluster); (6) rank
  lessons on criteria stated before scoring; (7) checker re-runs the brief
  CHECK, the freshness checker and the full suite.
- DONE-10/10: File exists non-empty; evidence table with row ids +
  timestamps and a source class per row; >=5 dated sources in threshold;
  ranked recipe with a named winner, measurable check and first executable
  step; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` exits 0 with
  count >= 5; freshness checker exits 0; `git status` shows only this
  studies file; full suite green. (`tools/test_study_door.py` does not exist
  in this clone — `tools/` holds only `study_freshness_check.py`, measured
  2026-12-12 — so FIRST-GO is discharged by this note in the file, as in S2.)

## Question

For seat git36, whose fill27 compare row landed in the 2026-12-12T01:26Z
wave: does the brief's done instant `01:27:04Z` verify against the commit
its subject names, what is the full note chain for the two earlier compared
rows and for today's row with a source class per stage, and what should the
next seat do first?

## Prior work read (named predecessors; only the update gap is studied here)

| Predecessor | What it already settles | Gap this study adds |
|---|---|---|
| Second-journey update (S2, `studies/second-journey-update-1210.md:1-278`, commit `4eaeb16a6e01`) | Row A / Row B side-by-side chain; `04:11:48Z` is git20's, not git36's; winner R1 "check every brief instant against its evid commit" | Whether R1 now passes on this brief's instant; the Row C (today) stage chain; seat refill done -> probe -> this row filed |
| Two-row compare embedded (S3, `tests/test_second_row_journey_1210.py:49-365`, frozen 2026-12-11T06:55:39Z) | The original compare and its ranked recipe | nothing re-derived; cited as S2's baseline |
| Row B own-journey embedded (S4, `tests/test_fix_to_land_journey_1210.py:42-348`, landed `1bf7c051e997` 2026-12-11T05:15:15Z) | Row A's stage instants (SEEN/FIX/READY) and Row B's `files_of` FIX ground | Row A rows here cite S4 directly |
| Drain-20 proof audit (S5, `tests/test_drain20_proof_audit_1210.py:174-188`) | Row B evid == LANDED commit, lag 240 s, SEEN second not in brief | independent corroboration pattern reused for Row C in F1 |
| Land gate (S6, `superleader/land_gate.py:110-159`) | Newest READY decides; FIX after READY holds; SEEN between previous READY and it | the gate sequence each row's chain is read against |

## Evidence table (three rows; source class stated per cell)

Classes: **R** = repo-verified this run at HEAD `73d19559f212`, 2026-12-12;
**B** = brief-supplied (this row's brief or a predecessor's brief label via
S2/S4); **D** = derived by `python3` recomputation from quoted instants.

| Stage | Row A `t_2612102119507a8baa` (earlier compare row) | Row B `t_261211024609a62807` (fill23 own-journey row) | Row C `t_261212004546ab6b18` (fill27 update row, landed today) |
|---|---|---|---|
| Filed | 2026-12-10T21:19:50Z (D, row-id encoding) | 2026-12-11T02:46:09Z (D) | 2026-12-12T00:45:46Z (D) |
| SEEN | 2026-12-10T22:58:14Z (B, via S4 `:147`) | not recorded (S5: "exact second not in brief") | not recorded (no clone or brief source; F5) |
| FIX | 2026-12-10T23:15:39Z (B, S4 `:148`), ground: `opencode.json` outside FILES | round-1 FIX (B, via S2), ground: `files_of` on the seat-prefixed brief returns `['git36']`, never the path; instant not recorded | not recorded (no FIX stated in this brief for Row C; absence of a record is not proof none occurred) |
| Landed commit | 2026-12-11T02:31:48Z (R, author `2026-12-10T21:31:48-05:00`, subject names Row A) | 2026-12-11T05:15:15Z (R, author `2026-12-11T00:15:15-05:00`, subject names Row B) | 2026-12-12T01:24:30Z (R, author `2026-12-11T20:24:30-05:00`, subject names Row C, 1 file / 278 insertions) |
| LANDED / done note | 2026-12-11T02:37:59Z (B, evid `4a907e63288a` matches R commit) | 2026-12-11T05:19:15Z (B, evid `1bf7c051e997` matches R commit) | 2026-12-12T01:27:04Z (B, this brief; evid `4eaeb16a6e01` matches R commit) |
| Landed path shape | the `studies/` file itself (216 insertions) | a test carrier embedding the study (412 insertions) | the `studies/` file itself (278 insertions) |

Separate READY-note instants: Row A's post-FIX READY is
2026-12-11T02:06:41Z (B, S4 `:150`, sha `43afcfcedaf4`, object absent from
this clone, R check via S2). Row B and Row C carry no separate READY-note
instant in any clone or brief source read this run — written "not recorded"
rather than inferred from their commit times.

Derived intervals (D, recomputed this run from the quoted instants):

- Row A: filing -> SEEN 5904 s; SEEN -> FIX 1045 s; FIX -> READY 10262 s;
  READY -> landed commit 1507 s; commit -> LANDED note 371 s;
  filing -> LANDED note 19089 s; SEEN -> LANDED 13185 s.
- Row B: filing -> LANDED note 9186 s; round-2 commit -> LANDED note 240 s
  (S5 agrees). Its SEEN/FIX legs cannot be derived (instants not recorded).
- Row C: filing -> landed commit 2324 s; commit -> done note 154 s;
  filing -> done note 2478 s.
- Wave and refill (B wave/probe instants, D intervals): wave span
  2026-12-12T01:26:49Z -> 01:27:04Z = 15 s for 8 flips; git36 done -> leader
  probe (OPEN=0) 51 s; probe -> this row filed 2026-12-12T01:28:20Z (D) 25 s;
  git36 done -> this row filed 76 s.
- Cross-row: Row A LANDED -> Row B LANDED 9676 s; Row B LANDED -> Row C
  done 72469 s; Row A LANDED -> Row C done 82145 s (all D).

## The `01:27:04Z` instant, tested at this freeze (predecessor's R1 applied)

S2's winner (R1) requires: `git show` the evid commit, compare the subject's
row id and the author instant with the asserted instant and seat. Applied
here: commit `4eaeb16a6e01` (R this run) has subject "SL-GOAL study
second-journey-update-1210 [fill27] (burst agent git36, row
t_261212004546ab6b18)" and author 2026-12-11T20:24:30-05:00 =
2026-12-12T01:24:30Z. Subject row + seat match the brief's git36 allocation;
author -> brief done lag is 154 s (D). Control seats named in the same
allocation list show the same shape (R commits, B done notes, D lags):
git33 commit 01:24:22Z -> done 01:26:53Z = 151 s; git40 01:24:27Z ->
01:27:00Z = 153 s; git45 01:24:28Z -> 01:27:02Z = 154 s. The four lags
cluster in 151-154 s and the done order follows the commit order for these
four (D from B+R). Verdict: **pass** — `01:27:04Z` is git36's, unlike the
`04:11:48Z` instant S2 refuted as git20's (D there: 4047 s misdating).

## Findings

**F1 — Today's instant passes the check its predecessor failed.**
`01:27:04Z` survives subject match, a 154 s commit->done lag, and a tight
151-154 s four-seat cluster (above). The 154 s lag is shorter than Row A's
371 s and Row B's 240 s (both D via S2/S5), consistent with a batched wave
(8 flips in 15 s, B/D) rather than eight independent lander cycles — stated
as shape, not as a lander mechanism claim, which this clone cannot read.

**F2 — Ordinal wording is still the hazard; row ids are not.**
This allocation calls the chain "your second-row journey," yet the clone
shows git36 landed commits across many rows (R `git log --grep=git36`:
13 commits from 2026-12-06 to 2026-12-12), and S2 already compares two
landed rows before Row C. Counting ordinals would mislabel Row C. This
study therefore names rows by id (A/B/C are local labels for the three
compared rows only) and treats "second-journey" as the allocation's slug
name, not a count. S2's F2 propagation (a wrong instant surviving into the
next brief) did not recur in the instant itself this cycle (F1 pass), but
the ordinal wording shows the same prose-carries-it mechanism.

**F3 — The chain length collapsed, but the legs that remain are unseparated.**
Filing -> done: Row A 19089 s, Row B 9186 s, Row C 2478 s (D). Row C's
2324 s filing -> commit leg has no SEEN/READY instants to
split work from queue time (F5), so the honest statement is the per-leg
table above, not "Row C was faster work." Row A's own split (S2/S4) showed
5724 s of its FIX -> READY wait preceded sweep pickup; Row C may hide the
same shape inside 2324 s.

**F4 — Seat refill after the wave is seconds-scale at board level.**
Done 2026-12-12T01:27:04Z (B) -> probe OPEN=0 at 01:27:55Z (B, 51 s D) ->
this row filed 01:28:20Z (D, 25 s after probe, 76 s after done). Whatever
the builder's pickup lag (this turn's freeze is 2026-12-12T01:57:21Z, R
`date -u`), the board refilled the zeroed seat in 76 s. A seat ranked READY
or done frees its seat immediately in this wave's evidence; the next-seat
lesson is to expect the replacement row to already exist.

**F5 — Honest negatives (re-checked this run).**
Hub/board notes are not in this clone (no board DB in tree; S2 `:251-254`
agrees). Row C's SEEN, FIX and separate READY-note instants, and Row B's
SEEN and round-1 FIX instants, are not recorded in any source read here.
Row A's READY sha discrepancy (`43afcfcedaf4` brief vs `6eda37a9...`
file-internal, neither in clone) is inherited from S2/S4 and unresolved.
Row C's landed diff is clean (R: 1 `studies/` file, no `opencode.json`), so
no FIX ground is visible in the landed commit — that is a diff fact, not a
claim that no FIX note occurred.

**F6 — Landed path shape follows the brief's FILES shape, twice measured.**
Row A landed its `studies/` file directly; Row B landed a test carrier
because `files_of` on its seat-prefixed brief shape returned `['git36']`
(S4 `:61-66` via S2); Row C landed its `studies/` file directly under a
standalone `## FILES` path. Same seat, three shapes, decided by brief text
— check `files_of(brief)` before choosing the carrier (R2 below).

## Sources

Reference date: the study date above (2026-12-12). Age classes per this
row's brief: tool sources within 60 days of the reference date (after
2026-10-13); method sources within 2 years (after 2024-12-12). Every row is
an in-repo artifact read or re-executed live this run at HEAD `73d19559f212`;
the brief row is labelled brief-class in the table above.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill8 allocation; wave, per-seat done instants, 2026-12-12T01:27:55Z probe) | 2026-12-12 | row `t_261212012820a548f9`, filed 2026-12-12T01:28:20Z (D) | method, within 2y | Row C done instant; wave span; refill probe (B class) |
| S2 | Second-journey update study (Row A/B chain, `04:11:48Z` refutation, R1 winner) | 2026-12-12 | `studies/second-journey-update-1210.md:1-16,98-121,150-161,207-227`, commit `4eaeb16a6e01` (2026-12-12T01:24:30Z) | method, within 2y | prior chain; the R1 check applied in F1; filing-encoding method `:55-56` |
| S3 | Two-row compare embedded (predecessor compare, frozen 2026-12-11T06:55:39Z) | 2026-12-11 | `tests/test_second_row_journey_1210.py:49-365`, commit `db29cc7164aa` (2026-12-11T11:46:51Z) | method, within 2y | original compare baseline |
| S4 | Row B own-journey embedded study (Row A SEEN/FIX/READY instants; `files_of` measurement) | 2026-12-11 | `tests/test_fix_to_land_journey_1210.py:42-66,147-150`, commit `1bf7c051e997` (2026-12-11T05:15:15Z) | method, within 2y | Row A chain; Row B FIX ground (F6) |
| S5 | Drain-20 proof audit (Row B evid == LANDED, lag 240 s, SEEN second not in brief) | 2026-12-11 | `tests/test_drain20_proof_audit_1210.py:174-188`, commit `8abfca3` (2026-12-11T11:47:11Z) | method, within 2y | independent corroboration pattern; Row B negatives |
| S6 | Land gate `decide` (newest READY decides; FIX-after-READY hold; SEEN rule) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit `2bc54545dafc` (2026-12-09) | tool, within 60d | gate sequence all three chains are read against |
| S7 | Study freshness checker (dated-source counting in `## Sources`) | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` (2026-12-10T19:27:49Z) | tool, within 60d | CHECK method for the >=5 dated-source rule |

## Ranked recipe for the next seat (criteria before scoring)

Criteria (stated before scoring; 5 = best), carried from S2 for
comparability: **C1** prevents a wrong instant or ground entering the
compare (0.35) · **C2** evidence in the table above or S1-S7 (0.25) ·
**C3** measurability at the next sweep (0.20) · **C4** adds no cap, quota
or limit of its own (0.10) · **C5** seat cost, inverse (0.10).

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Check every brief-supplied instant against its evid commit (subject row id + author instant + lag) before tabulating — Row C passes (subject match, 154 s, 151-154 s control cluster); the `04:11:48Z` case fails it (subject names git20) | 5 | 5 | 5 | 5 | 4 | 4.90 |
| R2. Split the FIX ground before any re-push: `git diff --name-only` lists a stray path? and `files_of(brief)` returns a path? Own-target -> confine the diff; brief-shape -> READY-PATCH carrier (Row A vs Row B, F6) | 5 | 4 | 4 | 5 | 4 | 4.45 |
| R3. Quote waits per leg with the clock named (commit vs done note vs probe vs derived filing), never as one pooled total — Row C's 2324 s / 154 s / 76 s legs say different things (F3, F4) | 3 | 5 | 4 | 5 | 5 | 4.10 |
| R4. At landing, record SEEN/FIX/READY/LANDED instants + evid sha + landed path shape on the row, so the next compare is a lookup (Row B and Row C missing instants are the cost, F5) | 3 | 4 | 5 | 5 | 4 | 3.95 |

**Winner: R1 first** — re-confirmed, now with a pass case: this brief's
`01:27:04Z` is correct precisely because it survives the two-command evid
check, and the check is what separates it from the `04:11:48Z` conflation
S2 measured. R2 remains the FIX-time winner for any new row whose diff
draws a FIX; R3/R4 ride on R1's landing note at no extra commit.

### First executable step (for the next seat, today)

For each instant the allocation text asserts, run
`git show -s --format='%aI %s' <evid-sha>` and compare the subject's row id
and seat with the asserted row, and the author instant (converted to UTC)
with the asserted done instant. Match -> accept as brief class with the lag
stated. Mismatch -> treat the instant as a control row's and say so.

### Measurable check

- Before the compare is written: every brief instant carries either a
  matching evid-commit subject row id or the label "not recorded / control".
- Outcome measure: allocation instants misattributed to the wrong seat in
  same-seat compares -> 0 at the next census (S2 found 1, `04:11:48Z`;
  this study tested 4 per-seat done instants and found 0).
- At sweep: a journey compare producible from row notes alone (four
  instants + evid + path shape) — Row C today still fails this (F5).

## Risks and open questions

- Hub/board notes are not in this clone. Row C's done note and missing
  SEEN/FIX/READY instants rest on brief class / absence, stated per cell
  above; if the hub publishes Row C's note chain, F5 is the finding to
  re-open.
- The 151-154 s lag cluster (F1) is four seats from one brief's allocation
  list; whether the remaining four flips of the wave share it is covered by
  the sibling flip-order study, not claimed here.
- Row A's two READY shas remain unresolved (F5), inherited from S2/S4.

## FILES

studies/second-journey-landed-1212.md (new)

## CHECK output (measured, not claimed)

- Brief CHECK:
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/second-journey-landed-1212.md`
  -> recorded here after the checker run (see READY note for this row).
- Freshness: `python3 tools/study_freshness_check.py studies/second-journey-landed-1212.md`
  -> recorded here after the checker run (see READY note for this row).
- Suite: full `python3 -m pytest -q` run by the checker sub-agent; its last
  line is quoted in the READY note for this row.
- Scope: `git status --porcelain` shows only
  `studies/second-journey-landed-1212.md` added (the harness
  `opencode.json` edit was reverted before the first edit, per the scope
  note above). Frozen at HEAD `73d19559f212` on 2026-12-12T01:57:21Z.
