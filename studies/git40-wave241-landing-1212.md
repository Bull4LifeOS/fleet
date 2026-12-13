# git40 wave241 landing: filed 22:19:43Z, SEEN+READY at 00:13:03Z — 6800 s (86.5% of its 7858 s service) sat before pickup, then READY->LANDED in 1058 s (squash `be2afde` 00:26:42Z, lag 239 s, position 9/20 of the drain); the READY-named sha `8e0f6bbe65f0` is again a pruned object, so the READY point is todo-tier, not git-tier; and both leader probes (00:33:53Z, 00:36:34Z) fall after the drain's last note (00:31:39Z), settled

Slug: `git40-wave241-landing-1212` · Seat: git40 ·
Study date: 2026-12-13
This row: `t_261213003951c46623` (SL-GOAL fill20, cycle241 replacements: study
git40-wave241-landing-1212, seat git40) · Audited row: `t_261212221943b0053b`
(SL-GOAL fill11, cycle231 replacements: study git40-wave231-landing-1212,
seat git40) · Landed sha: `be2afdefd0c3116143a7f9ccb9b3fd0b4b4c599f`
(git-measured this run, full 40-hex read from the object; ancestor of HEAD) ·
LANDED note: 2026-12-13T00:30:41Z (brief-relayed hub clock).
FILES: studies/git40-wave241-landing-1212.md (new; this file only).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured 2026-12-13T01:18:45Z: `git status --porcelain` shows
` M opencode.json`, present before this row's first edit). It is not row work,
is left untouched and is not staged or committed by this row — the precedent
this seat recorded at `studies/git40-wave231-landing-1212.md:13-19`. After this
row's commits the branch diff vs its base lists exactly one path, this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file
is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only for studies; the same absence is recorded at
`studies/git40-wave231-landing-1212.md:23-29`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git40's row
  `t_261212221943b0053b` (LANDED note 2026-12-13T00:30:41Z, one of the twenty
  seats zeroed by the 00:29-00:31Z mass landing wave): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, >=5 dated sources, and a ranked fleet lesson with the do-first
  rule first. One new file only, this slug; no code, no other study touched,
  no number invented.
- **BEST:** extend, do not rebuild. The method is this seat's own proven chain
  across the wave27/29/32/35/37/39/175/191/204/218/231 cuts, most recently
  `studies/git40-wave231-landing-1212.md` — which is this audit's payload, so
  its shape, two-clock rule (git committer clock vs brief-relayed hub clock,
  never pooled), tiered evidence table and scored ranking are reused cell for
  cell. What is new here, owned by this file: (1) the stall share stated for
  this row — filed->SEEN+READY is 6800 s of a 7858 s service, 86.5%, with the
  whole READY->LANDED leg 1058 s (13.5%); (2) the drain is twenty rows, not
  twelve — squash span 125 s, note span 102 s, lag band 231-254 s with slope
  -23 = 102 - 125 exactly, and READY-FIFO concordant 190/190 pairs with 0
  inversions; (3) the five fill11 seats filed within 6 s (22:19:37Z-22:19:43Z)
  but reached SEEN+READY 215 s apart and squashed at positions 7/9/13/16/18 —
  filing is a batch, pickup is fleet-wide, the drain interleaves cohorts;
  (4) both leader probes are settled this wave (+134 s and +295 s after the
  last note), where the wave231 cut's first probe sat inside the flush tail;
  (5) the READY sha named by the payload (`8e0f6bbe65f0`) is pruned again —
  the third consecutive cut on this seat — so the READY point is the brief's
  todo stamp (brief tier) and is labelled as such.
- **DATA:** measured 2026-12-13 in this checkout. Git clocks are committer
  stamps (every squash in the drain carries a `-05:00` local stamp; converted
  to UTC once, stated here, never pooled with hub clocks). Hub clocks are
  brief-relayed: the fill20 brief states this row's LANDED note (00:30:41Z),
  the combined SEEN+READY todo stamp (00:13:03Z), the twenty zeroed seats
  with their READY/done stamps, the two probes (00:33:53Z and 00:36:34Z,
  OPEN=0 each) and scoped landed >=1046 at cycle241. No board state exists in
  this clone, so claim, BRIEF-MIRROR/AGENT-PULSE, the SEEN pytest line's own
  instant and the READY-by are n/p (not published) and are never interpolated;
  `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`,
  re-read this run per the wave231 cut).
- **PLAN:** (1) stand-down check; (2) verify the landed sha three ways and
  re-run the payload's CHECK parts; (3) build the evidence table leg by leg
  with provenance per cell; (4) stage durations from filed (row-id decode) +
  brief todo/note clocks + git squash clock only; (5) replay the twenty-row
  drain with the fill11 five singled out and the lag identity re-checked;
  (6) place both probes; (7) score the ranked lessons; (8) run the brief
  CHECK, the freshness tool and the full suite, then record them in a
  follow-up commit so the READY line and the sha it names are never the same
  object.
- **DONE-10/10:** this file exists on the branch and no other path changes;
  the evidence table carries the audited row id, every leg of the note chain
  (NIC where the brief/objects do not publish it, said so), the git-measured
  timestamps and the landed sha `be2afdefd0c3116143a7f9ccb9b3fd0b4b4c599f`;
  READY->LANDED ships as 1058 s with its tier stated (todo-stamp B point,
  READY-named sha pruned); the first-try verdict is stated in the only form
  the record supports; the cohort table carries spans, the lag identity and
  the fill11 five; >=5 dated sources (12 carried); a ranked conclusion with a
  scored winner and a first executable step; the brief CHECK count on the
  READY line; the freshness tool exits 0 with no STALE line;
  `python3 -m pytest -q` last line carried on the RESULT line.

Stand-down (done-when 0), measured 2026-12-13T01:18:45Z before the first body
line: `studies/git40-wave241-landing-1212.md` does not exist; `studies/*wave241*`
is empty and repo-wide `wave241` has 0 hits, so no sibling row has landed this
slug first and this row writes. The audited row `t_261212221943b0053b` is this
seat's own just-landed row, not a row this study would rewrite.

## Question

Seat git40's row `t_261212221943b0053b` — the fill11 study
`studies/git40-wave231-landing-1212.md` — was flipped done on the hub at
2026-12-13T00:30:41Z inside the 00:29-00:31Z mass landing wave that zeroed
twenty seats. What was the row's note chain, how long did READY->LANDED
actually take, was it first-try, where did the time actually go, and what do
the two probes after the flush prove?

Answer the stamps force, in five lines. The landing is on `main`, an ancestor
of HEAD, byte-identical to HEAD's tree for that path, and exactly one commit
in any ref names the row (F1). Of the row's 7858 s service, 6800 s (86.5%)
elapsed before SEEN+READY ever appeared in the todo at 00:13:03Z; the whole
READY->LANDED leg is 1058 s (13.5%) — 819 s to the squash at 00:26:42Z and a
239 s commit->note lag (F2/F3). The READY point is the brief-relayed todo
stamp, not a git object: the sha the payload's READY note names
(`8e0f6bbe65f0`) is pruned, verified fatal this run (F3). It landed 9th of 20
in a 125 s squash drain whose lag band runs 231-254 s with slope -23 s exactly
as note_span - squash_span = 102 - 125 dictates, and it did so inside the
fill11 five filed 6 s apart (F4). Both leader probes sit after the last hub
note — settled, unlike the wave231 cut's in-tail probe (F5).

Definitions (provenance per value: **G** = git-measured, commit objects read
this session and converted to UTC; **B** = brief-relayed, this row's fill20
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

- Drain squash clocks 2026-12-13T00:25:43Z-00:27:48Z (20 commits, G; all
  `-05:00` converted); hub LANDED notes 2026-12-13T00:29:57Z-00:31:39Z for
  the twenty allocated seats (B); the audited row's note is 00:30:41Z, the
  9th of the twenty.
- Leader probes 2026-12-13T00:33:53Z and 2026-12-13T00:36:34Z, OPEN=0 for
  each allocated seat at both (B).
- Audited row: filed 2026-12-12T22:19:43Z (D, id decode `261212221943`);
  SEEN+READY todo stamp 2026-12-13T00:13:03Z (B); land squash `be2afde`
  00:26:42Z (G); LANDED note 00:30:41Z (B).
- Git reads this run at HEAD `515968e` (committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z, G); this file's own reads
  freeze at 2026-12-13T01:19:16Z (`date -u`, G-clock of the host), 3154 s
  after the audited squash.

## Evidence table (2026-12-13, UTC; provenance per cell)

Audited row `t_261212221943b0053b`, seat git40, artefact
`studies/git40-wave231-landing-1212.md`:

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (id encoding `261212221943`) | 2026-12-12T22:19:43Z | D — id decode; method `tests/test_fill23_claim_to_land_1210.py:147` |
| E2 | Claim note | NIC | hub-only; no board state in this clone |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | NIC for this row | the fill20 brief states a BURST-404 origin for fill5e/fill1i/fill7d rows only, not git40; hub legs unpublished in-clone |
| E4 | SEEN note (own instant + pytest text) | NIC separately | brief quotes only the combined SEEN+READY todo stamp (E5); notes_of drops `at` |
| E5 | SEEN+READY in todo | 2026-12-13T00:13:03Z | B — this row's fill20 brief allocation line for git40 |
| E6 | READY-named sha (payload's own READY note) | `8e0f6bbe65f0` — **pruned object** | A — `studies/git40-wave231-landing-1212.md:468-470`; `git cat-file -t 8e0f6bb` fatal this run |
| E7 | Land squash `be2afdefd0c3116143a7f9ccb9b3fd0b4b4c599f` on `main` | 2026-12-13T00:26:42Z | G — committer `2026-12-12T19:26:42-05:00` converted; parent `fe54a02` (git8's squash) |
| E8 | LANDED note | 2026-12-13T00:30:41Z | B — fill20 brief (`done_at`); commit->note lag 239 s (D) |
| E9 | Commits in ANY ref naming the row id | **1** (the squash itself) | G — `git log --all --grep=t_261212221943b0053b` = 1 hit, this run |
| E10 | Blob identity `be2afde:<path>` == HEAD `<path>` | `1be7d812393c63d24cb6947cb26936ee086d9bc4` | G — `git rev-parse` both refs; identical this run |
| E11 | Ancestry | `be2afde` is an ancestor of HEAD | G — `git merge-base --is-ancestor be2afde HEAD` exits 0 |

Note-chain summary for the audited row: filed 22:19:43Z (E1, D) -> claim /
mirror / pulse legs NIC (E2-E4) -> SEEN+READY in todo 00:13:03Z (E5, B) ->
READY sha named in the payload but pruned (E6, A) -> land squash `be2afde`
00:26:42Z (E7, G) -> LANDED note 00:30:41Z (E8, B). Every hub leg is labelled
B and no hub leg is subtracted into a git leg; the only subtraction mixing
clocks is the lag, which is defined as that mix and stated as such.

## Stage durations (stdlib `datetime` from E1, E5, E7, E8; all D)

| Leg | From -> To | Duration | Share of service |
|---|---|---:|---:|
| filed -> SEEN+READY (stall) | 22:19:43Z -> 00:13:03Z | **6800 s = 1h53m20s** | **86.5%** |
| SEEN+READY -> squash (seat wait) | 00:13:03Z -> 00:26:42Z | **819 s = 0h13m39s** | 10.4% |
| squash -> LANDED note (flush tail) | 00:26:42Z -> 00:30:41Z | **239 s = 0h03m59s** | 3.0% |
| **READY -> LANDED** | 00:13:03Z -> 00:30:41Z | **1058 s = 0h17m38s** | 13.5% |
| filed -> squash | 22:19:43Z -> 00:26:42Z | 7619 s = 2h06m59s | — |
| **filed -> LANDED note (row service)** | 22:19:43Z -> 00:30:41Z | **7858 s = 2h10m58s** | 100% |

Two exact identities, stated rather than felt: 6800 + 819 = 7619
(filed->squash) and 7619 + 239 = 7858 (filed->LANDED); and 819 + 239 = 1058
(READY->LANDED). The READY leg's tier: its start is a B stamp (todo), its end
a B stamp (hub note), its middle a G stamp (squash) — so 1058 s is a
brief-clock point with a git-measured middle, and it is reported as a point
because both endpoints are published stamps, while the git-object leg that
would corroborate the READY instant independently is pruned (E6). That is a
weaker footing than a G-or-G point and is labelled B+D wherever used below.

## The drain — 20 commits in 125 s, and the fill11 five inside it

Git-measured order (G clocks), joined to brief hub seconds (B) and derived
legs (D). Positions are parent-chain order on `main`, measured this run:
`9f0d767`(git49) -> `e093986`(git17) -> `a1a6199`(git33) -> `65f62a8`(git9) ->
`46266df`(git10) -> `5cd7b1c`(git39) -> `bffab25`(git36) -> `fe54a02`(git8) ->
**`be2afde`(git40)** -> `5015080`(git5) -> `751a3a6`(git35) -> `c6555f0`(git7) ->
`deb3ac4`(git32) -> `e300976`(git6) -> `200a47f`(git34) -> `8a046ff`(git31) ->
`b91100e`(git38) -> `49e1b2f`(git37) -> `a7946bc`(git23) -> `a4e7b78`(git41).
The parent of `be2afde` is `fe54a02` and `be2afde` is an ancestor of HEAD
(E7/E11).

| Pos | Seat | Squash (G, UTC) | SEEN+READY (B) | LANDED note (B) | Lag (D) | Seat wait (D) |
|---:|---|---|---|---|---:|---:|
| 1 | git49 | 00:25:43Z | 00:10:04Z | 00:29:57Z | 254 s | 939 s |
| 2 | git17 | 00:25:50Z | 00:11:35Z | 00:30:01Z | 251 s | 855 s |
| 3 | git33 | 00:26:09Z | 00:11:51Z | 00:30:06Z | 237 s | 858 s |
| 4 | git9 | 00:26:16Z | 00:12:09Z | 00:30:11Z | 235 s | 847 s |
| 5 | git10 | 00:26:25Z | 00:12:16Z | 00:30:19Z | 234 s | 849 s |
| 6 | git39 | 00:26:31Z | 00:12:39Z | 00:30:23Z | 232 s | 832 s |
| 7 | git36 | 00:26:34Z | 00:12:54Z | 00:30:28Z | 234 s | 820 s |
| 8 | git8 | 00:26:39Z | 00:12:59Z | 00:30:35Z | 236 s | 820 s |
| 9 | **git40 (audited)** | **00:26:42Z** | **00:13:03Z** | **00:30:41Z** | **239 s** | **819 s** |
| 10 | git5 | 00:26:48Z | 00:13:14Z | 00:30:47Z | 239 s | 814 s |
| 11 | git35 | 00:26:56Z | 00:13:16Z | 00:30:49Z | 233 s | 820 s |
| 12 | git7 | 00:27:02Z | 00:13:21Z | 00:30:54Z | 232 s | 821 s |
| 13 | git32 | 00:27:09Z | 00:13:41Z | 00:31:05Z | 236 s | 808 s |
| 14 | git6 | 00:27:16Z | 00:14:14Z | 00:31:10Z | 234 s | 782 s |
| 15 | git34 | 00:27:23Z | 00:14:46Z | 00:31:16Z | 233 s | 757 s |
| 16 | git31 | 00:27:27Z | 00:15:07Z | 00:31:23Z | 236 s | 740 s |
| 17 | git38 | 00:27:32Z | ~00:15:31Z | 00:31:28Z | 236 s | 721 s |
| 18 | git37 | 00:27:37Z | 00:16:29Z | 00:31:34Z | 237 s | 668 s |
| 19 | git23 | 00:27:42Z | 00:16:36Z (re-READY) | 00:31:36Z | 234 s | 666 s |
| 20 | git41 | 00:27:48Z | 00:24:34Z | 00:31:39Z | 231 s | 194 s |

Derived drain numbers (stdlib, recomputed this run): squash span 125 s
(00:25:43Z->00:27:48Z), note span 102 s (00:29:57Z->00:31:39Z), lag band
231-254 s, mean 236.7 s, median 235.5 s. Lag slope first->last = 231 - 254 =
-23 s, and note_span - squash_span = 102 - 125 = **-23 s**: equal, the seat's
own expansion identity holding again (prior art
`studies/git40-wave231-landing-1212.md` drain table; re-derived here from the
raw stamps, not relayed). The band is not strictly falling this drain
(232 -> 234 -> 236 -> 239 s across positions 6-9): the squashes ran at
6.25 s/row while the notes posted at 5.1 s/note, so mid-drain lags wobble
even as the endpoints satisfy the identity. Seat waits run 194-939 s, sum
15430 s, mean 771.5 s (git41's 194 s is its late 00:24:34Z READY, not speed).
The pass is READY-FIFO: of the 190 pairs among the twenty stated SEEN+READY
stamps, 190 are concordant with commit order and 0 invert it (recomputed
this run; squash order, READY order and note order are the same sequence).

**The fill11 five** (positions 7/9/13/16/18, interleaved): filed 22:19:37Z
(git31), 22:19:39Z (git32), 22:19:40Z (git36), 22:19:42Z (git37), 22:19:43Z
(git40) — a 6 s spread; SEEN+READY 00:15:07Z / 00:13:41Z / 00:12:54Z /
00:16:29Z / 00:13:03Z — a 215 s spread; squashes 00:27:27Z / 00:27:09Z /
00:26:34Z / 00:27:37Z / 00:26:42Z; notes 00:31:23Z / 00:31:05Z / 00:30:28Z /
00:31:34Z / 00:30:41Z; lags 236 / 236 / 234 / 237 / 239 s. Five rows filed six
seconds apart waited 6794-7007 s each (git36 6794 s, git40 6800 s, git32
6842 s, git31 6930 s, git37 7007 s) and reached SEEN+READY 215 s apart inside
the fleet-wide 00:10Z-00:16Z pickup burst: filing was a batch event, pickup
was fleet-wide, and the drain interleaved the cohorts in READY order. Their
services are 7848 / 7858 / 7886 / 7906 / 7912 s.

Cohort stalls (same derivation, all twenty): 1064-9638 s, mean 7053.6 s,
median 7588 s; READY->LANDED legs 425-1193 s, mean 1008.1 s, median 1053 s.
Nineteen of twenty READY stamps land in 00:10:04Z-00:16:36Z (392 s); git41
(00:24:34Z) is the lone late pickup. The stall is the drain's dominant term
for the whole cohort, not a git40 defect — and its shortest case (git38,
1064 s, filed 23:57:47Z) is the row filed closest to the burst.

## Findings

**F1 — Identity is measured, not asserted (E7, E9, E10, E11).** Exactly one
commit in any ref names the row id — the squash `be2afde` itself. It is an
ancestor of HEAD, its parent is git8's squash `fe54a02` (position 8, its
READY-order predecessor), the blob `1be7d812` for
`studies/git40-wave231-landing-1212.md` is identical at `be2afde` and at HEAD:
what landed is byte-identical at this freeze and nothing later rewrote it.
The audited payload's own re-measurable CHECK parts reproduce at this freeze:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on it returns **39** (it claims 39, A)
and `python3 tools/study_freshness_check.py` on it exits 0 with `dated=13
oldest=2026-12-10 reference=2026-12-12` (it claims dated=13 oldest=2026-12-10
reference=2026-12-12; this run derives the same reference from the payload's
own line-start Study date line — see Sources). All re-measured, not relayed.

**F2 — The stall is the service: 6800 s before pickup, 1058 s after (stage
table).** filed->SEEN+READY is 86.5% of this row's 7858 s filed->LANDED;
READY->LANDED is 13.5%, and the flush tail alone is 3.0%. No lander setting
moves the stall leg: it ended when the seat picked the row up inside the
00:10Z-00:16Z fleet burst, about two hours after filing. Any fleet metric
that reports "landing latency" from READY is measuring the smallest leg of
the row's life and missing ~6/7 of it; the honest denominator is
filed->LANDED with the stall leg broken out. This row is not an outlier in
kind: recomputed stalls for the twenty seats run 1064-9638 s (mean 7053.6 s,
median 7588 s), every one dwarfing its own READY->LANDED leg (425-1193 s) —
the stall is the drain's dominant term for the whole cohort, and the fill11
five's near-identical ~6800-7007 s stalls show pickup responding to the burst,
never to filing time.

**F3 — READY is a todo-tier point this cut, and the git corroboration is
pruned again (E5, E6).** The payload's READY note names sha
`8e0f6bbe65f080f989e6f3dd41f72453dd5d1cb4` as the first commit carrying the
file complete (A); that object is absent from every ref in this clone
(`git cat-file -t 8e0f6bb` fatal, checked this run), so no committer stamp
can be read from it. The READY leg therefore stands on the brief's todo
stamp 00:13:03Z (B), giving READY->squash 819 s (B->G) and READY->LANDED
1058 s (B->B), labelled as such throughout. This is the same censor the
wave218 and wave231 cuts recorded for this seat's previous rows, where the
named shas `10a4e389a9ac` and `d32b6fd061fc` were likewise pruned: three
consecutive cuts whose READY object is gone before the next audit. The
standing instrument gap is unchanged: a READY leg measurable from git
objects exists only between a row's squash and its branch's pruning.

**F3b — First-try verdict, in the only form the record supports (E9, E6).**
Exactly one commit in any ref names the row (the squash). The payload's own
READY note anticipates a follow-up commit carrying its measured CHECK
numbers — the stated wave35/175/191/204/218/231 precedent that the READY line
and the sha it names are never the same object (A,
`studies/git40-wave231-landing-1212.md:468-478`) — which is process, not a
defect FIX, and no FIX-after-READY defect round is named anywhere in the
payload. The cohort's one FIX-round row is git23's (RED-push 22:56:15Z ->
pulse flip 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z ->
re-READY 00:16:36Z -> LANDED `a7946bcb412f`, brief tier, S5) — a different
seat, and its chain is complete, so K05 is satisfied there by the re-READY.
For the audited row: no defect-FIX round is visible, and it landed on its
planned follow-up. The limit is stated plainly: the branch commits are
pruned, so a defect-FIX count of zero cannot be proven from this clone —
"none visible" is the verdict, and K05's new-READY-after-FIX question is
vacuous on the visible record (no FIX note exists to answer).

**F4 — Position 9/20, lag 239 s, and the band's slope is still the two spans
(drain table).** The audited row's lag (239 s) sits inside the drain's
231-254 s band, above its 236.7 s mean and 235.5 s median, exactly where
position 9 of a -23 s slope puts it. The identity re-derives from the raw
stamps: slope 231 - 254 = -23 = note_span 102 - squash_span 125. The
consequence is unchanged from the wave218/wave231 cuts and worth restating
because the band is quoted without it constantly: a falling lag here means
the hub posted 20 notes in 102 s (5.1 s/note) while squashing 20 rows in
125 s (6.25 s/row) — the note queue drained slightly faster than the squash
queue fed it, and each later row's lag is smaller by construction, not by
improvement. The mid-drain wobble (232 -> 239 s, positions 6-9) is the same
arithmetic at smaller scale. READY-FIFO holds 190/190 with 0 inversions
(recomputed), so commit order is the READY order, never the filing order:
the earliest-filed rows (git8 21:32:21Z, git9/git10 21:46:31Z) committed
8th/4th/5th.

**F5 — Both probes are settled this wave; the wave231 in-tail case did not
recur (freeze times, drain table).** Probe 1 at 00:33:53Z is 134 s after the
last hub note (00:31:39Z) and 192 s after this row's note (00:30:41Z);
probe 2 at 00:36:34Z is 295 s and 353 s after respectively. Every allocated
LANDED note had posted before either probe, and the brief reports OPEN=0 at
both — consistent with a reading taken from the note column. Contrast the
wave231 cut, where probe 1 (22:14:18Z) sat 121 s after the last squash and
26 s before the first note, inside the flush tail, yet read the same OPEN=0.
The two drains jointly prove the probe rule: a probe's OPEN=0 is only
settled evidence when it is taken after the first LANDED note, and the
position against the squash/note clocks must be stated with the reading.
This wave's probes pass that test; the wave231 probe did not, and the probe
output alone could not tell the difference.

## Ranked fleet lessons (scored; winner first = do first)

Weights: latency cut 0.40, cost/risk 0.30, measurability 0.30 (the git13
wave231 sibling's weights, carried for comparability across this drain's
cuts). Scores 1-5, each justified by its F-finding.

| Rank | Lesson | Latency | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Report and attack the stall leg, not the landing leg: filed->SEEN+READY was 6800 s of this row's 7858 s service (86.5%) against a 1058 s READY->LANDED.** Justification: F2 — every cohort row shows the same shape (stalls 1064-9638 s vs READY legs 425-1193 s), and eleven prior cuts on this seat's series now show pickup is burst-shaped (nineteen READY stamps in 392 s this drain), so the fix is pickup cadence/logging, not lander speed. First step: emit filed->SEEN per row into the seat report before any threshold is set. | 5 | 4 | 4 | **4.40** |
| 2 | **Publish the lag band only with its two spans: slope = note_span - squash_span is exact (-23 = 102 - 125 here), so a falling band means the note queue drained, never that the lander got faster — and a mid-drain wobble (232 -> 239 s) is the same arithmetic, not noise.** Justification: F4 — re-derived from raw stamps this run, seventh consecutive wave on this seat's series to satisfy it; one derived field beside the existing lag. | 3 | 5 | 4 | **3.90** |
| 3 | **Stamp the READY sha's committer time into the LANDED note (or retain the branch until the note posts), so the READY leg is git-tier instead of todo-tier.** Justification: F3 — `8e0f6bbe65f0` pruned, third consecutive cut on this seat whose READY object is gone; this cut's 1058 s point exists only because the brief happened to quote the todo stamp. Red test first: prune a synthetic READY-named branch, assert the leg is measurable — red today on E6. | 2 | 5 | 5 | **3.80** |
| 4 | **Take OPEN probes against the last squash clock and the first note stamp, so a probe inside the flush tail is flagged unsettled.** Justification: F5 — this wave's probes (+134 s, +295 s after the last note) read settled, the wave231 probe 1 (26 s before the first note) did not, and the two read identically in probe output. One comparison at probe time. | 3 | 4 | 4 | **3.60** |
| 5 (REJECTED) | **Grade a landed row by re-running its payload's CHECK commands.** Refuted by F1: grep 39 and freshness dated=13 both reproduced, but that grades the payload author's honesty, not the lander — and its fourth leg (the READY object) is pruned, so the check that would matter cannot run (F3). Evidence, not a gate. | 2 | 4 | 2 | **2.60** |

**Winner: rule 1 (4.40).** DO THIS FIRST: as its own builder row (no code in
this study row), add two fields to the seat/lander report — per-row
filed->SEEN stall and its share of filed->LANDED — and run it over one full
drain before choosing any pickup threshold; this drain already shows stalls
are burst-shaped (nineteen SEEN stamps in a 392 s burst, median stall
7588 s), so a per-row SLA set before the log exists would grade the batching,
not the seats. Rule 3 is the same row's second half (stamp the READY time);
rules 2 and 4 are one-line derived fields once the stamps are logged.

## Sources

Age classes per the brief: tool/data sources within 60 days of the study
date; method sources within 2 years; proven arithmetic flagged in prose and
excluded from the count. Reference date: the Study date line above
(2026-12-13).

- S1 (tool): this row's fill20 brief — allocation of git40 to
  `studies/git40-wave241-landing-1212.md`, audited row `t_261212221943b0053b`
  done 00:30:41Z, SEEN+READY in todo 00:13:03Z [fill11], the twenty zeroed
  seats with their READY/done stamps, leader probes 00:33:53Z + 00:36:34Z
  OPEN=0, scoped landed >=1046 (cycle241) — 2026-12-13 — E5, E8, freeze
  times, F5's probe stamps.
- S2 (tool): the audited payload `studies/git40-wave231-landing-1212.md` at
  `be2afdefd0c3116143a7f9ccb9b3fd0b4b4c599f` and HEAD — 2026-12-12 — its READY
  note naming `8e0f6bbe65f0` (E6), its CHECK claims grep=39 / dated=13 /
  suite line (F1 re-measure), its follow-up-commit precedent (F3b).
- S3 (tool): the twenty drain commit objects `9f0d767` … `be2afde` …
  `a4e7b78` read with `git show -s` — 2026-12-13 — every G squash clock,
  parent chain, E7/E9/E10/E11.
- S4 (tool): `studies/git14-wave231-landing-1212.md` (git14, landed as
  `ba8c4b8`) — 2026-12-12 — prior-drain lag-band method cross-check.
- S5 (tool): this row's fill20 brief, git23 chain — RED-push 22:56:15Z ->
  pulse flip todo 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z
  -> re-READY 00:16:36Z sha `11d5ce2b7de5` -> LANDED `a7946bcb412f` —
  2026-12-13 — F3b's cohort FIX contrast (brief tier; git object `a7946bc`
  committer 00:27:42Z agrees, S3).
- S6 (tool): `studies/git13-wave231-landing-1212.md` (git13, landed as
  `2136e28`) — 2026-12-12 — ranking weights carried for comparability.
- S7 (tool): `tools/study_freshness_check.py:1-11,73-77` — read 2026-12-13 —
  the 60-day / 2-year classes, the reference-date rule (first `Study date:`
  line at line start) and the `dated=` report line.
- S8 (method): `burst/supervisor.py:102-106` — read at freeze 2026-12-13 —
  `notes_of` keeping only `by`/`note` and dropping `at`, the standing censor
  behind E2-E4 NIC.
- S9 (method): `superleader/land_gate.py:134-137` — read at freeze
  2026-12-13 — the `'FIX after READY'` hold F3b maps the payload's text onto.
- S10 (method): `tests/test_fill23_claim_to_land_1210.py:147` — 2026-12-10 —
  the row-id first-12-digits YYMMDDHHMMSS UTC decode behind E1.
- S11 (tool): `studies/git40-wave231-landing-1212.md` two-clock method,
  tier table and expansion identity (note_span - squash_span), carried from
  `studies/git40-wave218-landing-1212.md` — 2026-12-12 — the method reused
  here and re-derived in F4 from raw stamps.
- S12 (method): the in-tree record that `tools/test_study_door.py` is absent
  and the embedded STUDY note is the FIRST-GO record —
  `studies/git40-wave231-landing-1212.md:23-29` — 2026-12-12.

Dated sources inside their class: S1-S12 = 12. Interval, span, gap, median,
mean, share, ratio, FIFO-concordance and identity arithmetic over the dated
git + brief clocks above is proven math, flagged here and excluded from that
count. No claim above rests on an invented stamp: claim, BURST-404 /
BRIEF-MIRROR / AGENT-PULSE instants, the SEEN note's own instant and pytest
text, the READY-by and the READY-named sha's committer stamp are NIC and
never interpolated; git38's READY stamp is brief-approximate (~00:15:31Z)
and its seat-wait leg is labelled as such.

## Risks / what would refute this study

- If the audited row's branch `burst/t_261212221943b0053b` is recovered (reflog,
  second clone, bundle), E6's pruned sha resolves, F3's todo-tier point is
  replaced by a git point, and rule 3 loses its justification on this row.
- If a hub export publishes this row's claim/SEEN/READY instants separately,
  E2-E4 fill in: the 6800 s stall could split into claim delay, mirror delay
  and seat pickup delay, and F2's "burst pickup" reading (which rests on the
  392 s fleet-wide READY spread) would be tested against the true SEEN leg.
- If the brief's todo stamp 00:13:03Z proves to be the todo's flip-detection
  time rather than the READY post time, the 819 s / 1058 s READY legs shift
  by that detection lag; the stall share (86.5%) moves by <1% for any
  detection lag under ~10 min, so F2 survives, F3's exact legs do not.
- If git38's READY stamp is corrected from its brief-approximate ~00:15:31Z,
  its seat-wait leg (721 s) moves; FIFO concordance is unaffected unless the
  correction crosses a neighbour stamp (00:15:07Z git31 / 00:16:29Z git37).
- If a sibling row lands this slug first (stand-down), this file is the
  stand-down loser and writes nothing more; measured absent at build start
  (2026-12-13T01:18:45Z).

## CHECK output (measured 2026-12-13; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git40-wave241-landing-1212.md` -> **39** (>= 5, Done-when 1;
  this file carries 12 dated sources, S1-S12; measured on the final text).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git40-wave241-landing-1212.md` -> exit 0, no STALE line;
  `dated=13 oldest=2026-12-10 reference=2026-12-13` (reference taken from
  this file's line-start `Study date:` line, S7).
- Audited payload re-measured (F1): `grep -cE` on
  `studies/git40-wave231-landing-1212.md` -> **39** (it claims 39);
  `python3 tools/study_freshness_check.py
  studies/git40-wave231-landing-1212.md` -> exit 0, `dated=13
  oldest=2026-12-10 reference=2026-12-12` this run (reference from the
  payload's own line-start Study date line, S7; both reproduce exactly).
- Full suite: `python3 -m pytest -q` -> exit 0, last line
  **`5093 passed, 4 skipped, 312 xfailed in 237.41s (0:03:57)`** (measured
  with this file present at the first commit, run by the checker sub-agent).
  This row adds one markdown file and changes no code, no test and no module.
- `git status --porcelain=v1`: the pre-existing ` M opencode.json` harness
  edit (Scope note, untouched, unstaged) and this row's one allocated file.
  The branch-added path set is exactly one:
  `git diff --name-only $(git merge-base HEAD origin/main) HEAD` will list
  only `studies/git40-wave241-landing-1212.md` (verified at commit time).
- Derived-number audit (stdlib, recomputed this freeze): stall 6800 s; seat
  wait 819 s; lag 239 s; READY->LANDED 1058 s; filed->squash 7619 s; service
  7858 s; identities 6800+819=7619, 7619+239=7858, 819+239=1058; stall share
  86.5%, READY share 13.5%; drain spans 125 s / 102 s, slope -23 = 102-125;
  lag mean 236.7 s, median 235.5 s, band 231-254 s; seat-wait sum 15430 s;
  READY-FIFO 190/190 concordant, 0 inversions; fill11 five filed spread 6 s,
  READY spread 215 s; cohort stall mean 7053.6 s median 7588 s; probe 1 at
  +134 s after last note, probe 2 at +295 s. All match the tables above.

## READY note (for row t_261213003951c46623)

READY: branch `burst/t_261213003951c46623`, sha
`86470e3dc0609676258d4bfbb73aee3843028065` = the first commit carrying this
file complete (the wave35/175/191/204/218/231 precedent: the line and the sha
it names are never the same object, so the measured CHECK numbers land in the
follow-up commit). Only `studies/git40-wave241-landing-1212.md` added by this
row. CHECK output: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git40-wave241-landing-1212.md` = **39** (>= 5, final text); freshness
`python3 tools/study_freshness_check.py studies/git40-wave241-landing-1212.md`
exit 0, `dated=13 oldest=2026-12-10 reference=2026-12-13`, no STALE line;
full suite `python3 -m pytest -q` -> exit 0, last line **`5093 passed, 4
skipped, 312 xfailed in 237.41s (0:03:57)`** (checker-run at the first
commit).

## Row handoff note (for row t_261213003951c46623)

- Chain for the audited row `t_261212221943b0053b`: filed 22:19:43Z (D) ->
  claim/mirror/pulse/SEEN-alone NIC -> SEEN+READY todo 00:13:03Z (B) -> land
  squash `be2afdefd0c3116143a7f9ccb9b3fd0b4b4c599f` 00:26:42Z (G) -> LANDED
  note 00:30:41Z (B). READY->LANDED 1058 s (819 + 239), todo-tier point: the
  payload's READY sha `8e0f6bbe65f0` is pruned.
- Where the time went: stall 6800 s = 86.5% of the 7858 s service; the fill11
  five (filed 6 s apart) was picked up 215 s apart inside the fleet-wide
  00:10Z-00:16Z burst. Lag 239 s at position 9/20 of a 125 s drain; band
  slope -23 = 102 - 125 exactly. Both probes (00:33:53Z, 00:36:34Z) settled,
  +134 s / +295 s after the last note.
- Ranked lesson: rule 1 — log filed->SEEN stall + share per row before any
  threshold (4.40); rule 2 publishes lag with both spans (3.90); rule 3
  stamps the READY committer time into the note (3.80); rule 4 flags probes
  inside the tail (3.60). First executable step: stall/share fields in the
  seat report, run over one full drain.
- Only file changed: `studies/git40-wave241-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted.

## FILES

- `studies/git40-wave241-landing-1212.md` (new; the only file this row adds).
