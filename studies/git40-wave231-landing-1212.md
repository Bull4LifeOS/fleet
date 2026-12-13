# git40 wave231 landing: filed 19:58:12Z, SEEN+READY at 22:03:24Z — 7512 s (91.4% of its 8217 s service) sat before pickup, then READY->LANDED in 705 s (squash `bbda4ad` 22:11:31Z, lag 218 s, position 9/12 of the drain); the READY-named sha `d32b6fd061fc` is again a pruned object, so the READY point is todo-tier, not git-tier; and the 22:14:18Z leader probe falls 121 s after the drain's last squash and 26 s before its first hub note, inside the flush tail

Slug: `git40-wave231-landing-1212` · Seat: git40 ·
Study date: 2026-12-12
This row: `t_261212221943b0053b` (SL-GOAL fill11, cycle231 replacements: study
git40-wave231-landing-1212, seat git40) · Audited row: `t_26121219581218e68d`
(SL-GOAL fill4b, cycle218 replacements: study git40-wave218-landing-1212,
seat git40) · Landed sha: `bbda4ad7198e1f0a447088776240c1845545bae5`
(git-measured this run, full 40-hex read from the object; ancestor of HEAD) ·
LANDED note: 2026-12-12T22:15:09Z (brief-relayed hub clock).
FILES: studies/git40-wave231-landing-1212.md (new; this file only).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured 2026-12-13T00:04:07Z: `git status --porcelain` shows
` M opencode.json`, a model/mcp/permission block differing from HEAD, present
before this row's first edit). It is not row work, is left untouched and is not
staged or committed by this row — the precedent this seat recorded at
`studies/git40-wave218-landing-1212.md:13-20`. After this row's commits the
branch diff vs its base lists exactly one path, this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file
is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only for studies; the same absence is recorded at
`studies/git40-wave218-landing-1212.md:24-31`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git40's row
  `t_26121219581218e68d` (LANDED note 2026-12-12T22:15:09Z, one of the eleven
  seats zeroed by the 22:14Z landing wave): its note chain (claim/BURST ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX-rounds, >=5 dated
  sources, and a ranked fleet lesson with the do-first rule first. One new
  file only, this slug; no code, no other study touched, no number invented.
- **BEST:** extend, do not rebuild. The method is this seat's own proven chain
  across the wave27/29/32/35/37/39/175/191/204/218 cuts, most recently
  `studies/git40-wave218-landing-1212.md` — which is this audit's payload, so
  its shape, two-clock rule (git committer clock vs brief-relayed hub clock,
  never pooled), tiered evidence table and scored ranking are reused cell for
  cell. The three wave231 sibling cuts landed this same drain from seats
  git13/git14/git19 (`studies/git13-wave231-landing-1212.md`,
  `studies/git14-wave231-landing-1212.md`,
  `studies/git19-wave231-landing-1212.md`) and are used here only as dated
  cross-checks; every number below was re-measured from git objects, the
  brief, or stdlib arithmetic this run, not relayed from them. What is new
  here, owned by this file: (1) the stall share stated for this row —
  filed->SEEN+READY is 7512 s of an 8217 s service, 91.4%, with the lander's
  whole READY->LANDED leg 705 s (8.6%); (2) the fill4b trio filed within 3 s
  of each other (19:58:09Z/19:58:10Z/19:58:12Z) and reached SEEN+READY within
  8 s of each other (22:03:16Z/22:03:20Z/22:03:24Z) — batch pickup, not
  per-row pickup, visible because all three clocks survive; (3) the READY
  sha named by the payload (`d32b6fd061fc`) is pruned again, so the READY
  point this cut uses is the todo timestamp (brief tier) and is labelled as
  such, where the wave218 cut could only bracket; (4) the two leader probes
  placed against the drain: the 22:14:18Z probe inside the flush tail
  (121 s after the last squash, 26 s before the first note), the 22:16:43Z
  probe 82 s after the last note, settled.
- **DATA:** measured 2026-12-12/2026-12-13 in this checkout. Git clocks are
  committer stamps (every squash in the drain carries a `-05:00` local stamp;
  converted to UTC once, stated here, never pooled with hub clocks). Hub
  clocks are brief-relayed: the fill11 brief states this row's LANDED note
  (22:15:09Z), the combined SEEN+READY todo stamp (22:03:24Z), the eleven
  zeroed seats, the two probes (22:14:18Z and 22:16:43Z, OPEN=0 each) and
  scoped landed >=997 at cycle231. No board state exists in this clone, so
  claim, BRIEF-MIRROR/AGENT-PULSE, the SEEN pytest line's own instant and the
  READY-by are n/p (not published) and are never interpolated; `notes_of`
  still drops the event `at` (`burst/supervisor.py:102-106`, re-read this run).
- **PLAN:** (1) stand-down check; (2) verify the landed.sha three ways and
  re-run the payload's CHECK parts; (3) build the evidence table leg by leg
  with provenance per cell; (4) stage durations from filed (row-id decode) +
  brief todo/note clocks + git squash clock only; (5) replay the drain with
  the fill4b trio singled out and the lag identity re-checked; (6) place both
  probes; (7) score the ranked lessons; (8) run the brief CHECK, the
  freshness tool and the full suite, then record them in a follow-up commit
  so the READY line and the sha it names are never the same object.
- **DONE-10/10:** this file exists on the branch and no other path changes;
  the evidence table carries the audited row id, every leg of the note chain
  (NIC where the brief/objects do not publish it, said so), the git-measured
  timestamps and the landed sha `bbda4ad7198e1f0a447088776240c1845545bae5`;
  READY->LANDED ships as 705 s with its tier stated (todo-stamp B point minus
  git squash, READY-named sha pruned); the first-try verdict is stated in the
  only form the record supports; the cohort table carries spans, the lag
  identity and the trio; >=5 dated sources (12 carried); a ranked conclusion
  with a scored winner and a first executable step; the brief CHECK count on
  the READY line; the freshness tool exits 0 with no STALE line;
  `python3 -m pytest -q` last line carried on the RESULT line.

Stand-down (done-when 0), measured 2026-12-13T00:04:07Z before the first body
line: `studies/git40-wave231-landing-1212.md` does not exist (`ls` exits 1);
`studies/*wave231*` holds only git13/git14/git19, and `studies/*fill4b*` is
empty, so no sibling row has landed this slug first and this row writes. The
audited row `t_26121219581218e68d` is this seat's own just-landed row, not a
row this study would rewrite.

## Question

Seat git40's row `t_26121219581218e68d` — the fill4b study
`studies/git40-wave218-landing-1212.md` — was flipped done on the hub at
2026-12-12T22:15:09Z inside the 22:14Z landing wave that zeroed eleven seats.
What was the row's note chain, how long did READY->LANDED actually take, was
it first-try, where did the time actually go, and what do the two probes
around the flush prove?

Answer the stamps force, in five lines. The landing is on `main`, an ancestor
of HEAD, byte-identical to HEAD's tree for that path, and exactly one commit
in any ref names the row (F1). Of the row's 8217 s service, 7512 s (91.4%)
elapsed before SEEN+READY ever appeared in the todo at 22:03:24Z; the whole
READY->LANDED leg is 705 s (8.6%) — 487 s to the squash at 22:11:31Z and a
218 s commit->note lag (F2/F3). The READY point is the brief-relayed todo
stamp, not a git object: the sha the payload's READY note names
(`d32b6fd061fc`) is pruned, verified fatal this run (F3). It landed 9th of 12
in a 95 s squash drain whose lag band falls 242 s -> 184 s exactly as
note_span - squash_span = 37 - 95 = -58 s dictates, and it did so as the tail
of the fill4b trio filed 3 s apart and picked up 8 s apart (F4). The first
leader probe (22:14:18Z) sits inside the flush tail — after every squash,
before any note — while the second (22:16:43Z) is settled 82 s after the last
note (F5).

Definitions (provenance per value: **G** = git-measured, commit objects read
this session and converted to UTC; **B** = brief-relayed, this row's fill11
brief states it, the hub board is not in this clone; **D** = derived, row-id
first-12-digits `YYMMDDHHMMSS` UTC decode or stdlib `datetime` subtraction;
**A** = artifact-stated, text inside the audited payload itself; **NIC** =
not in clone / not published, searched for, absent, never interpolated):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row.
- **Squash clock** = the landing commit's committer stamp.
- **Flush tail (lag)** = squash clock -> hub LANDED note, per row.
- **Stall** = filed -> SEEN+READY todo stamp, for this row the combined stamp
  the brief quotes (SEEN and READY are not separately stamped in the brief).
- **Seat wait** = SEEN+READY todo stamp -> squash clock.
- **Refiled row** = a row filed in an earlier cycle and landed in this one.

## Freeze times (stated once, never pooled)

- Drain squash clocks 2026-12-12T22:10:42Z-22:12:17Z (12 commits, G; all
  `-05:00` converted); hub LANDED notes 2026-12-12T22:14:44Z-22:15:21Z for
  the eleven allocated seats (B); the audited row's note is 22:15:09Z, the
  9th of the eleven.
- Leader probes 2026-12-12T22:14:18Z and 2026-12-12T22:16:43Z, OPEN=0 for
  each allocated seat at both (B).
- Audited row: filed 2026-12-12T19:58:12Z (D, id decode `261212195812`);
  SEEN+READY todo stamp 22:03:24Z (B); land squash `bbda4ad` 22:11:31Z (G);
  LANDED note 22:15:09Z (B).
- Git reads this run at HEAD `ba8c4b8` (git14's wave231 study, committer
  2026-12-12T18:57:45-05:00 = 23:57:45Z, G); this file's own reads freeze at
  2026-12-13T00:04:07Z (`date -u`, G-clock of the host), 4476 s after the
  audited squash.

## Evidence table (2026-12-12, UTC; provenance per cell)

Audited row `t_26121219581218e68d`, seat git40, artefact
`studies/git40-wave218-landing-1212.md`:

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (id encoding `261212195812`) | 2026-12-12T19:58:12Z | D — id decode; method `tests/test_fill23_claim_to_land_1210.py:147` |
| E2 | Claim note | NIC | hub-only; no board state in this clone |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | NIC for this row | the fill11 brief states a BURST-404 origin for git3/git19 only, not git40; hub legs unpublished in-clone |
| E4 | SEEN note (own instant + pytest text) | NIC separately | brief quotes only the combined SEEN+READY todo stamp (E5); notes_of drops `at` |
| E5 | SEEN+READY in todo | 2026-12-12T22:03:24Z | B — this row's fill11 brief allocation line for git40 |
| E6 | READY-named sha (payload's own READY note) | `d32b6fd061fc` — **pruned object** | A — `studies/git40-wave218-landing-1212.md:563`; `git cat-file -t d32b6fd061fc` fatal this run |
| E7 | Land squash `bbda4ad7198e1f0a447088776240c1845545bae5` on `main` | 2026-12-12T22:11:31Z | G — committer `17:11:31-05:00` converted; parent `60b43ae` (git37's squash) |
| E8 | LANDED note | 2026-12-12T22:15:09Z | B — fill11 brief (`done_at`); commit->note lag 218 s (D) |
| E9 | Commits in ANY ref naming the row id | **1** (the squash itself) | G — `git log --all --grep=t_26121219581218e68d` = 1 hit, this run |
| E10 | Blob identity `bbda4ad:<path>` == HEAD `<path>` | `f1a3f07df660ad06864c66f528490fb5fdf15b0e` | G — `git rev-parse` both refs; `git diff bbda4ad HEAD -- <path>` = 0 bytes |
| E11 | Ancestry | `bbda4ad` is an ancestor of HEAD | G — `git merge-base --is-ancestor bbda4ad HEAD` exits 0 |

Note-chain summary for the audited row: filed 19:58:12Z (E1, D) -> claim /
mirror / pulse legs NIC (E2-E4) -> SEEN+READY in todo 22:03:24Z (E5, B) ->
READY sha named in the payload but pruned (E6, A) -> land squash `bbda4ad`
22:11:31Z (E7, G) -> LANDED note 22:15:09Z (E8, B). Every hub leg is labelled
B and no hub leg is subtracted into a git leg; the only subtraction mixing
clocks is the lag, which is defined as that mix and stated as such.

## Stage durations (stdlib `datetime` from E1, E5, E7, E8; all D)

| Leg | From -> To | Duration | Share of service |
|---|---|---:|---:|
| filed -> SEEN+READY (stall) | 19:58:12Z -> 22:03:24Z | **7512 s = 2h05m12s** | **91.4%** |
| SEEN+READY -> squash (seat wait) | 22:03:24Z -> 22:11:31Z | **487 s = 0h08m07s** | 5.9% |
| squash -> LANDED note (flush tail) | 22:11:31Z -> 22:15:09Z | **218 s = 0h03m38s** | 2.7% |
| **READY -> LANDED** | 22:03:24Z -> 22:15:09Z | **705 s = 0h11m45s** | 8.6% |
| filed -> squash | 19:58:12Z -> 22:11:31Z | 7999 s = 2h13m19s | — |
| **filed -> LANDED note (row service)** | 19:58:12Z -> 22:15:09Z | **8217 s = 2h16m57s** | 100% |

Two exact identities, stated rather than felt: 7512 + 487 = 7999
(filed->squash) and 7999 + 218 = 8217 (filed->LANDED); and 487 + 218 = 705
(READY->LANDED). The READY leg's tier: its start is a B stamp (todo), its end
a B stamp (hub note), its middle a G stamp (squash) — so 705 s is a
brief-clock point with a git-measured middle, and it is reported as a point
because both endpoints are published stamps, while the git-object leg that
would corroborate the READY instant independently is pruned (E6). That is a
weaker footing than a G-or-G point and is labelled B+D wherever used below.

## The drain — 12 commits in 95 s, and the fill4b trio inside it

Git-measured order (G clocks), joined to brief hub seconds (B) and derived
legs (D). Positions are parent-chain order on `main`, measured this run:
`3a08b5a`(git14) -> `629e4e1`(git13) -> `0340e38`(git25) -> `6e65602`(git31)
-> `f7e9a0f`(git30) -> `a117055`(git19) -> `190c64a`(git36) -> `60b43ae`(git37)
-> **`bbda4ad`(git40)** -> `5ce9b4c`(git1) -> `91db2a8`(git3) -> `3d33a76`(git32).
The parent of `bbda4ad` is `60b43ae` and `bbda4ad` is an ancestor of HEAD (E7/E11).

| Pos | Seat | Squash (G, UTC) | SEEN+READY (B) | LANDED note (B) | Lag (D) | Seat wait (D) |
|---:|---|---|---|---|---:|---:|
| 1 | git14 | 22:10:42Z | 21:56:24Z | 22:14:44Z | 242 s | 858 s |
| 2 | git13 | 22:10:46Z | 21:56:41Z | 22:14:47Z | 241 s | 845 s |
| 3 | git25 | 22:10:53Z | 22:02:14Z | 22:14:49Z | 236 s | 519 s |
| 4 | git31 | 22:10:59Z | 22:02:16Z | 22:14:53Z | 234 s | 523 s |
| 5 | git30 | 22:11:04Z | 22:02:23Z | 22:14:57Z | 233 s | 521 s |
| 6 | git19 | 22:11:08Z | 22:02:44Z | 22:15:01Z | 233 s | 504 s |
| 7 | git36 | 22:11:13Z | 22:03:16Z | 22:15:04Z | 231 s | 477 s |
| 8 | git37 | 22:11:20Z | 22:03:20Z | 22:15:06Z | 226 s | 480 s |
| 9 | **git40 (audited)** | **22:11:31Z** | **22:03:24Z** | **22:15:09Z** | **218 s** | **487 s** |
| 10 | git1 | 22:11:46Z | NIC | NIC | NIC | NIC |
| 11 | git3 | 22:11:59Z | 22:08:57Z | 22:15:16Z | 197 s | 182 s |
| 12 | git32 | 22:12:17Z | 22:09:12Z | 22:15:21Z | 184 s | 185 s |

Derived drain numbers (stdlib, recomputed this run). Paired eleven (git1's
hub seconds are NIC in the brief): squash span 95 s
(22:10:42Z->22:12:17Z), note span 37 s (22:14:44Z->22:15:21Z), lag band
184-242 s, mean 225.0 s, median 233 s, strictly non-increasing with position
(one tie, 233 s at positions 5-6). Lag slope first->last = 184 - 242 = -58 s,
and note_span - squash_span = 37 - 95 = **-58 s**: equal, the seat's own
expansion identity holding again (prior art `studies/git40-wave218-landing-1212.md`
wave table; re-derived here from the raw stamps, not relayed). Seat waits
run 182-858 s, sum 5581 s, mean 507 s. The pass is READY-FIFO: of the 55
pairs among the eleven stated SEEN+READY stamps, 55 are concordant with
commit order and 0 invert it (recomputed this run).

**The fill4b trio** (positions 7-9, contiguous): filed 19:58:09Z (git36),
19:58:10Z (git37), 19:58:12Z (git40) — a 3 s spread; SEEN+READY 22:03:16Z /
22:03:20Z / 22:03:24Z — an 8 s spread; squashes 22:11:13Z / 22:11:20Z /
22:11:31Z — an 18 s spread; notes 22:15:04Z / 22:15:06Z / 22:15:09Z — a 5 s
spread; lags 231 / 226 / 218 s. Three rows filed three seconds apart waited
~7510 s each (7507 / 7510 / 7512 s) and were picked up eight seconds apart:
pickup for this trio was a batch event at ~22:03Z, not a per-row response to
filing. Their services are 8215 / 8216 / 8217 s — the 1 s and 2 s differences
are the filing offsets carried through unchanged, which is what a batch
pickup followed by a FIFO drain must produce.

## Findings

**F1 — Identity is measured, not asserted (E7, E9, E10, E11).** Exactly one
commit in any ref names the row id — the squash `bbda4ad` itself. It is an
ancestor of HEAD, its parent is git37's squash `60b43ae` (position 8, its
trio sibling), the blob `f1a3f07d` for `studies/git40-wave218-landing-1212.md`
is identical at `bbda4ad` and at HEAD, and `git diff bbda4ad HEAD` for that
path is 0 bytes: what landed is byte-identical at this freeze and nothing
later rewrote it. The audited payload's own re-measurable CHECK parts
reproduce at this freeze: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on it
returns **60** (it claims 60, A) and `python3
tools/study_freshness_check.py` on it exits 0 with `dated=21
oldest=2026-12-10` (it claims dated=21; its stated reference is 2026-12-12,
this run's tool derives the reference from the file's own Study date line —
see Sources). All re-measured, not relayed.

**F2 — The stall is the service: 7512 s before pickup, 705 s after (stage
table).** filed->SEEN+READY is 91.4% of this row's 8217 s filed->LANDED;
READY->LANDED is 8.6%, and the flush tail alone is 2.7%. No lander setting
moves the stall leg: it ended when the seat picked the row up at the 22:03Z
batch (the trio evidence), over two hours after filing. Any fleet metric
that reports "landing latency" from READY is measuring the smallest leg of
the row's life and missing ~11/12 of it; the honest denominator is filed->
LANDED with the stall leg broken out. This row is not an outlier in kind:
recomputed stalls for the eleven paired seats run 4690-16483 s (mean ~8705 s
in the sibling cuts), every one of them dwarfing its own READY->LANDED leg
(369-1100 s) — the stall is the drain's dominant term for the whole cohort,
not a git40 defect.

**F3 — READY is a todo-tier point this cut, and the git corroboration is
pruned again (E5, E6).** The payload's READY note names sha `d32b6fd061fc`
as the first commit carrying the file complete (A); that object is absent
from every ref in this clone (`git cat-file -t` fatal, checked this run), so
no committer stamp can be read from it. The READY leg therefore stands on
the brief's todo stamp 22:03:24Z (B), giving READY->squash 487 s (B->G) and
READY->LANDED 705 s (B->B), labelled as such throughout. This is the same
censor the wave218 cut recorded for this seat's previous row, where the
named sha `10a4e389a9ac` was likewise pruned and only a bracket survived;
here the brief happens to publish the todo stamp, which buys a point at B
tier instead of a bracket — an accident of the brief, not a fix. The standing
instrument gap is unchanged: a READY leg measurable from git objects exists
only between a row's squash and its branch's pruning.

**F3b — First-try verdict, in the only form the record supports (E9, E6).**
Exactly one commit in any ref names the row (the squash). The payload's own
READY note anticipates a follow-up commit carrying its measured CHECK
numbers — the stated wave35/175/191/204/218 precedent that the READY line and
the sha it names are never the same object (A,
`studies/git40-wave218-landing-1212.md:563-566`) — which is process, not a
defect FIX, and no FIX-after-READY defect round is named anywhere in the
payload (its FIX sentences discuss its own subject row, the previous cut).
So: no defect-FIX round is visible, and the row landed on its planned
follow-up. The limit is stated plainly: the branch commits are pruned, so a
defect-FIX count of zero cannot be proven from this clone — "none visible" is
the verdict, and K05's new-READY-after-FIX question is vacuous on the visible
record (no FIX note exists to answer).

**F4 — Position 9/12, lag 218 s, and the band's slope is still the two spans
(drain table).** The audited row's lag (218 s) sits inside the drain's
falling 242 -> 184 s band, below its 225.0 s mean and 233 s median, exactly
where position 9 of a -58 s slope puts it. The identity re-derives from the
raw stamps: slope 184 - 242 = -58 = note_span 37 - squash_span 95. The
consequence is unchanged from the wave218 cut and worth restating because
the band is quoted without it constantly: a falling lag here means the hub
posted 11 notes in 37 s (3.4 s/note) while squashing 12 rows in 95 s
(8.6 s/row) — the note queue drained, and each later row's lag is smaller by
construction, not by improvement. READY-FIFO holds 55/55 with 0 inversions
(recomputed), so commit order is the READY order, never the filing order:
the oldest-filed rows (git1/git3, 17:34Z) committed 10th/11th.

**F5 — The first probe is inside the flush tail; the second is settled
(freeze times, drain table).** Probe 1 at 22:14:18Z is 121 s after the last
squash (22:12:17Z), 26 s before the first hub note (22:14:44Z) and 51 s
before this row's note (22:15:09Z) — every row's content was on `main` and
no allocated LANDED note existed yet. The brief reports OPEN=0 at that probe
for the eleven seats; whatever column that reading came from, it cannot have
been the LANDED-note column, none of whose eleven stamps had posted. Probe 2
at 22:16:43Z is 82 s after the last note (22:15:21Z) and reads settled.
Rule the two probes jointly prove: a probe taken inside the tail (between
last squash and first note) and a probe taken after it are indistinguishable
in the probe's own output, so seat-freeness for refill decisions must be
read from the git chain plus the note stamps, never from a probe alone.

## Ranked fleet lessons (scored; winner first = do first)

Weights: latency cut 0.40, cost/risk 0.30, measurability 0.30 (the git13
wave231 sibling's weights, carried for comparability across this drain's
cuts). Scores 1-5, each justified by its F-finding.

| Rank | Lesson | Latency | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Report and attack the stall leg, not the landing leg: filed->SEEN+READY was 7512 s of this row's 8217 s service (91.4%) against a 705 s READY->LANDED.** Justification: F2 — every cohort row shows the same shape (stalls 4690-16483 s vs READY legs 369-1100 s), and the trio proves pickup is batch-shaped (filed 3 s apart, picked up 8 s apart after ~7510 s), so the fix is pickup cadence/logging, not lander speed. First step: emit filed->SEEN per row into the seat report before any threshold is set. | 5 | 4 | 4 | **4.40** |
| 2 | **Publish the lag band only with its two spans: slope = note_span - squash_span is exact (-58 = 37 - 95 here), so a falling band means the note queue drained, never that the lander got faster.** Justification: F4 — re-derived from raw stamps this run, sixth consecutive wave on this seat's series to satisfy it; one derived field beside the existing lag. | 3 | 5 | 4 | **3.90** |
| 3 | **Stamp the READY sha's committer time into the LANDED note (or retain the branch until the note posts), so the READY leg is git-tier instead of todo-tier.** Justification: F3 — `d32b6fd061fc` pruned, second consecutive cut on this seat whose READY object is gone; this cut's 705 s point exists only because the brief happened to quote the todo stamp. Red test first: prune a synthetic READY-named branch, assert the leg is measurable — red today on E6. | 2 | 5 | 5 | **3.80** |
| 4 | **Take OPEN probes against the last squash clock and the first note stamp, so a probe inside the flush tail is flagged unsettled.** Justification: F5 — probe 1 (22:14:18Z) sat 121 s after the last squash and 26 s before the first note yet reported the same OPEN=0 as the settled probe 82 s after the last note. One comparison at probe time. | 3 | 4 | 4 | **3.60** |
| 5 (REJECTED) | **Grade a landed row by re-running its payload's CHECK commands.** Refuted by F1: grep 60 and freshness dated=21 both reproduced, but that grades the payload author's honesty, not the lander — and its fourth leg (the READY object) is pruned, so the check that would matter cannot run (F3). Evidence, not a gate. | 2 | 4 | 2 | **2.60** |

**Winner: rule 1 (4.40).** DO THIS FIRST: as its own builder row (no code in
this study row), add two fields to the seat/lander report — per-row
filed->SEEN stall and its share of filed->LANDED — and run it over one full
drain before choosing any pickup threshold; this row's cohort already shows
stalls are batch-shaped (all eleven SEEN stamps land in a 22:03Z-22:09Z
burst plus an earlier 21:56Z pair), so a per-row SLA set before the log
exists would grade the batching, not the seats. Rule 3 is the same row's
second half (stamp the READY time); rules 2 and 4 are one-line derived
fields once the stamps are logged.

## Sources

Age classes per the brief: tool/data sources within 60 days of the study
date; method sources within 2 years; proven arithmetic flagged in prose and
excluded from the count. Reference date: the Study date line above
(2026-12-12).

- S1 (tool): this row's fill11 brief — allocation of git40 to
  `studies/git40-wave231-landing-1212.md`, audited row `t_26121219581218e68d`
  done 22:15:09Z, SEEN+READY in todo 22:03:24Z [fill4b], the eleven zeroed
  seats, leader probes 22:14:18Z + 22:16:43Z OPEN=0, scoped landed >=997
  (cycle231) — 2026-12-12 — E5, E8, freeze times, F5's probe stamps.
- S2 (tool): the audited payload `studies/git40-wave218-landing-1212.md` at
  `bbda4ad7198e1f0a447088776240c1845545bae5` and HEAD — 2026-12-12 — its READY
  note naming `d32b6fd061fc` (E6), its CHECK claims grep=60 / dated=21 /
  suite line (F1 re-measure), its follow-up-commit precedent (F3b).
- S3 (tool): the twelve drain commit objects `3a08b5a` … `bbda4ad` …
  `3d33a76` read with `git show -s` — 2026-12-12 — every G squash clock,
  parent chain, E7/E9/E10/E11.
- S4 (tool): `studies/git14-wave231-landing-1212.md` (git14, landed as
  `ba8c4b8`) — 2026-12-12 — cohort table cross-check (position 9 row,
  218 s / 487 s / 705 s) and the git1 NIC cell.
- S5 (tool): `studies/git13-wave231-landing-1212.md` (git13, landed as
  `2136e28`) — 2026-12-12 — drain chain order and the stall column
  cross-check (git40 stall 7512 s).
- S6 (tool): `studies/git19-wave231-landing-1212.md` (git19, landed as
  `ff8bd8b`) — 2026-12-12 — third sibling cut of the same drain, used for
  the fleet-pattern check in F2.
- S7 (tool): `tools/study_freshness_check.py:1-11,73-77` — read 2026-12-12 —
  the 60-day / 2-year classes, the reference-date rule (first `Study date:`
  line; a mid-line mention does not match, which is why the payload re-run
  in F1 reported today's date as reference) and the `dated=` report line.
- S8 (method): `burst/supervisor.py:102-106` — read at freeze 2026-12-12 —
  `notes_of` keeping only `by`/`note` and dropping `at`, the standing censor
  behind E2-E4 NIC.
- S9 (method): `superleader/land_gate.py:134-137` — read at freeze
  2026-12-12 — the `'FIX after READY'` hold F3b maps the payload's text onto.
- S10 (method): `tests/test_fill23_claim_to_land_1210.py:147` — 2026-12-10 —
  the row-id first-12-digits YYMMDDHHMMSS UTC decode behind E1.
- S11 (tool): `studies/git40-wave218-landing-1212.md` two-clock method,
  tier table and expansion identity (note_span - squash_span), carried from
  `studies/git40-wave204-landing-1212.md` — 2026-12-12 — the method reused
  here and re-derived in F4 from raw stamps.
- S12 (method): the in-tree record that `tools/test_study_door.py` is absent
  and the embedded STUDY note is the FIRST-GO record —
  `studies/git40-wave218-landing-1212.md:24-31` — 2026-12-12.

Dated sources inside their class: S1-S12 = 12. Interval, span, gap, median,
mean, share, ratio, FIFO-concordance and identity arithmetic over the dated
git + brief clocks above is proven math, flagged here and excluded from that
count. No claim above rests on an invented stamp: claim, BURST-404 /
BRIEF-MIRROR / AGENT-PULSE instants, the SEEN note's own instant and pytest
text, the READY-by, the READY-named sha's committer stamp and git1's hub
seconds are NIC and never interpolated.

## Risks / what would refute this study

- If the audited row's branch `burst/t_26121219581218e68d` is recovered (reflog,
  second clone, bundle), E6's pruned sha resolves, F3's todo-tier point is
  replaced by a git point, and rule 3 loses its justification on this row.
- If a hub export publishes this row's claim/SEEN/READY instants separately,
  E2-E4 fill in: the 7512 s stall could split into claim delay, mirror delay
  and seat pickup delay, and F2's "batch pickup" reading (which rests on the
  trio's 8 s SEEN+READY spread) would be tested against the true SEEN leg.
- If the brief's todo stamp 22:03:24Z proves to be the todo's flip-detection
  time rather than the READY post time, the 487 s / 705 s READY legs shift by
  that detection lag; the stall share (91.4%) moves by <1% for any detection
  lag under ~10 min, so F2 survives, F3's exact legs do not.
- If git1's hub note second is published, the paired-eleven spans gain a
  twelfth point inside the 22:15:09Z-22:15:16Z window the siblings derive;
  the slope identity is unaffected (endpoints unchanged).
- If a sibling row lands this slug first (stand-down), this file is the
  stand-down loser and writes nothing more; measured absent at build start
  (2026-12-13T00:04:07Z).

## CHECK output (measured 2026-12-12/2026-12-13; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git40-wave231-landing-1212.md` -> **39** (>= 5, Done-when 1; this
  file carries 12 dated sources, S1-S12; measured on the final text).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git40-wave231-landing-1212.md` -> exit 0, no STALE line;
  `dated=13 oldest=2026-12-10 reference=2026-12-12` (13 date occurrences
  inside the Sources heading on 12 source lines; reference taken from this
  file's line-start `Study date:` line, S7).
- Audited payload re-measured (F1): `grep -cE` on
  `studies/git40-wave218-landing-1212.md` -> **60** (it claims 60);
  `python3 tools/study_freshness_check.py studies/git40-wave218-landing-1212.md`
  -> exit 0, `dated=21 oldest=2026-12-10 reference=2026-12-13` this run (its
  mid-line Study date does not match the tool's line-start rule, S7; it
  claims dated=21 oldest=2026-12-10 reference=2026-12-12 — the dated/oldest
  pair reproduces, the reference is today).
- Full suite: `python3 -m pytest -q` -> exit 0, last line
  **`5093 passed, 4 skipped, 312 xfailed in 212.92s (0:03:32)`** (measured
  with this file present at commit `8e0f6bb`, run by the checker sub-agent;
  the pass/skip/xfail counts are identical to the audited payload's claimed
  `5093 passed, 4 skipped, 312 xfailed`, F1). This row adds one markdown file
  and changes no code, no test and no module.
- `git status --porcelain=v1`: the pre-existing ` M opencode.json` harness
  edit (Scope note, untouched, unstaged) and this row's one allocated file.
  The branch-added path set is exactly one:
  `git diff --name-only $(git merge-base HEAD origin/main) HEAD` will list
  only `studies/git40-wave231-landing-1212.md` (verified at commit time).
- Derived-number audit (stdlib, recomputed this freeze): stall 7512 s;
  seat wait 487 s; lag 218 s; READY->LANDED 705 s; filed->squash 7999 s;
  service 8217 s; identities 7512+487=7999, 7999+218=8217, 487+218=705;
  stall share 91.4%, READY share 8.6%; drain spans 95 s / 37 s, slope -58 =
  37-95; lag mean 225.0 s, median 233 s, band 184-242 s; seat-wait sum
  5581 s; READY-FIFO 55/55 concordant, 0 inversions; trio spreads filed 3 s,
  SEEN+READY 8 s, squash 18 s, note 5 s; probe 1 at +121 s after last squash,
  -26 s before first note, -51 s before this row's note; probe 2 at +82 s
  after last note. All match the tables above.

## READY note (for row t_261212221943b0053b)

READY: branch `burst/t_261212221943b0053b`, sha
`8e0f6bbe65f080f989e6f3dd41f72453dd5d1cb4` = the first commit carrying this
file complete (the wave35/175/191/204/218 precedent: the line and the sha it
names are never the same object, so the measured CHECK numbers land in the
follow-up commit). Only `studies/git40-wave231-landing-1212.md` added by this
row. CHECK output: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git40-wave231-landing-1212.md` = **39** (>= 5, final text); freshness `python3
tools/study_freshness_check.py studies/git40-wave231-landing-1212.md` exit 0,
`dated=13 oldest=2026-12-10 reference=2026-12-12`, no STALE line; full suite
`python3 -m pytest -q` -> exit 0, last line **`5093 passed, 4 skipped, 312
xfailed in 212.92s (0:03:32)`** (checker-run at the first commit).

## Row handoff note (for row t_261212221943b0053b)

- Chain for the audited row `t_26121219581218e68d`: filed 19:58:12Z (D) ->
  claim/mirror/pulse/SEEN-alone NIC -> SEEN+READY todo 22:03:24Z (B) -> land
  squash `bbda4ad7198e1f0a447088776240c1845545bae5` 22:11:31Z (G) -> LANDED
  note 22:15:09Z (B). READY->LANDED 705 s (487 + 218), todo-tier point: the
  payload's READY sha `d32b6fd061fc` is pruned.
- Where the time went: stall 7512 s = 91.4% of the 8217 s service; the trio
  (git36/git37/git40, filed 3 s apart) was picked up 8 s apart at 22:03Z —
  batch pickup. Lag 218 s at position 9/12 of a 95 s drain; band slope -58 =
  37 - 95 exactly. Probe 1 (22:14:18Z) inside the flush tail, probe 2
  (22:16:43Z) settled +82 s after the last note.
- Ranked lesson: rule 1 — log filed->SEEN stall + share per row before any
  threshold (4.40); rule 2 publishes lag with both spans (3.90); rule 3
  stamps the READY committer time into the note (3.80); rule 4 flags probes
  inside the tail (3.60). First executable step: stall/share fields in the
  seat report, run over one full drain.
- This row's own landing proof, carried for the next cut: branch
  `burst/t_261212221943b0053b`, first-commit sha
  `8e0f6bbe65f080f989e6f3dd41f72453dd5d1cb4`, brief CHECK 39, freshness
  exit 0 (`dated=13 oldest=2026-12-10 reference=2026-12-12`), suite
  `5093 passed, 4 skipped, 312 xfailed` (exit 0, checker-run).
- Only file changed: `studies/git40-wave231-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted.

## FILES

- `studies/git40-wave231-landing-1212.md` (new; the only file this row adds).
