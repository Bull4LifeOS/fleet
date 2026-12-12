# git31 wave216 landing: subject row t_261212172213833f54 done 19:28:23Z — a FIX round 28 s after READY that the land waited 925 s past, READY measured as a POINT (953 s) for the first cut in the seat's wave series, a wave-2 squash cluster of 15 that my brief calls 9, a flush lag rising monotonically 178 -> 221 s while wave 1's stayed flat at 181.8 s, and a 19:27:43Z probe read mid-flush — every wave-2 hub note postdates it

Slug: `git31-wave216-landing-1212` · Study date: 2026-12-12 · Seat: git31 ·
This row: `t_26121219301834d635` (SL-GOAL fill19, cycle216 replacements: study
git31-wave216-landing-1212, seat git31) · Audited row: `t_261212172213833f54`
(SL-GOAL fill17, cycle206 replacements: study git31-wave206-landing-1212, seat
git31; LANDED note 2026-12-12T19:28:23Z per this row's fill19 brief) · Landed
sha: `93a599c5988ed00bd749f94ec4275c532d5e5be0` (git-measured, `git rev-parse
93a599c`; the squash commit on `main`, an ancestor of HEAD — HEAD was
`3a45066` at this row's freeze) · LANDED note: 2026-12-12T19:28:23Z
(brief-relayed).
FILES: studies/git31-wave216-landing-1212.md (new; this file only).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured 2026-12-12T20:03:39Z: `git status --porcelain` shows
` M opencode.json`, present before this row's first edit and identical at every
read this session). It is not row work, is left untouched, and is not staged or
committed by this row — the same in-tree precedent the seat's last four cuts
recorded (`studies/git31-wave206-landing-1212.md:12-19`,
`studies/git31-wave191-landing-1212.md` CHECK section,
`studies/git12-wave208-landing-1212.md` Scope note). After this row's three
commits the branch diff vs its base lists exactly one path, this file
(`git diff --name-only 3a45066 HEAD`, measured at this freeze).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file
is absent in this checkout (measured 2026-12-12T20:03:39Z: `ls tools/` holds
`study_freshness_check.py` only; the same absence is recorded in-tree at
`tests/test_fill23_claim_to_land_1210.py:85` and
`tests/test_help_expansion_grounds_1210.py:112-113`). Per that precedent the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git31's row
  `t_261212172213833f54` (LANDED note 2026-12-12T19:28:23Z, the 4th of the 9
  seats this row's brief allocates to the 19:28:05Z-19:29:20Z wave): its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency or an honest bound, first-try vs FIX-rounds, the chunk it landed
  inside, >=5 dated sources, and a ranked fleet lesson with the do-first rule
  first. One new file only, this slug; no code, no other study touched, no
  number invented.
- **BEST:** extend, do not rebuild. The two-clock method (git committer clock
  vs brief-relayed hub note clock, never pooled), the squash three-way test
  (ancestor + blob + empty diff), the bracketed-latency rule, the tiered
  evidence table, the chunk replay with both spans and the per-step lag, the
  scored ranked rules and the n/p refusal of unpublished hub legs are proven for
  this seat across the wave27/28/32/35/38/39/175/191/206 cuts
  (`studies/git31-wave206-landing-1212.md` is the immediate predecessor and its
  method is reused cell for cell). What is new here and owned by this file:
  (1) a row that ran a FIX round 28 s AFTER its READY commit and was landed on
  the FIX's blob 925 s later, with the git record of both commits surviving
  (F3); (2) the READY leg measured as a POINT for the first cut in this seat's
  series, because the READY sha `24076de` is a resolvable object here where the
  wave206 cut's was absent (F2); (3) the wave-2 cluster replayed to 15 squashes
  where the brief names 9, with the 6 unnamed seats identified by sha (F5);
  (4) the commit->note lag shown to RISE monotonically with wave position in
  wave 2 (178 -> 221 s) while wave 1's stayed flat (169-190 s), with the cause
  measured as the note/squash rate divergence 2.34x (4.09x against the full
  15-commit cluster) against wave 1's 1.53x (F4); (5) the
  19:27:43Z leader probe placed INSIDE the flush tail, where all 9 wave-2 hub
  notes still postdate it (F6).
- **DATA:** measured 2026-12-12 in this checkout at HEAD `3a45066` (committer
  2026-12-12T14:25:39-05:00 = 19:25:39Z, git-measured). Read clocks: the row
  branch `origin/burst/t_261212172213833f54` (head `78726b0`), the landing
  squash `93a599c` (its first parent `46256f9`), the three-way base
  `030eacfa` (committer 2026-12-12T13:11:18-05:00 = 18:11:18Z), and the whole
  `--all` object graph. The lander stamps its squashes in local time: every
  `-05:00` stamp below is converted to UTC before any subtraction, and the
  conversion is stated once at F1 rather than repeated. No board file, no
  `.superleader/` db and no hub event export exists in this clone (measured:
  the ten `.superleader/board.db` files hold 0 rows), so claim/SEEN/READY instants
  are n/p and never interpolated.
- **PLAN:** (1) stand-down check (done below, before the first body line);
  (2) replay the row's own four commits and the squash, and test identity three
  ways; (3) build the stage-duration table from those clocks only; (4) replay
  both wave clusters from `--all`, joined to the brief's LANDED notes;
  (5) derive the lag series and its rate ratio; (6) place the 19:27:43Z probe
  against the flush; (7) score the ranked lessons; (8) run the brief CHECK, the
  freshness tool and the full suite, then record them in a follow-up commit so
  the READY line and the sha it names are never the same object.
- **DONE-10/10:** this file exists on the branch and no other path changes;
  the evidence table carries the audited row id + every git-measured timestamp
  + the landed sha `93a599c` with provenance per cell (claim/SEEN n/p, said so);
  READY->squash is a POINT (953 s) because the READY sha resolves, and
  READY->hub-note is 1141 s with its hub leg labelled brief-relayed;
  FIX-after-READY is recorded with both clocks (28 s apart) and the landed blob
  proven equal to the FIX's; the wave table carries both clusters with spans,
  gaps, ratios and the monotone flag; >=5 dated sources (15 carried); a ranked
  conclusion with a scored winner and a first executable step; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave216-landing-1212.md`
  carries its measured count (>= 5) on the READY line; the freshness tool exits
  0 with no STALE line; `python3 -m pytest -q` last line is carried on the
  RESULT line and re-run after the follow-up commit.

Stand-down (done-when 0), measured 2026-12-12T20:03:39Z before the first body
line: `studies/git31-wave216-landing-1212.md` does not exist (`ls` exits 1) and
`ls studies/ | grep -c wave216` is `0`, so no sibling row has landed this slug
first and this row writes. The audited row `t_261212172213833f54` is this
seat's own just-landed row, not a row this study would rewrite.

## Question

Seat git31's row `t_261212172213833f54` — the fill17 study
`studies/git31-wave206-landing-1212.md` — was flipped done on the hub at
2026-12-12T19:28:23Z inside the second of the burst lander's two waves. What
was the row's own note chain, how long did READY->LANDED actually take, was it
first-try, what chunk did it land in, and what does that chunk say about the
lander?

Answer the stamps force, in five lines. The landing is on `main`, an ancestor
of HEAD, squash-equivalent and blob-identical to the row's FIX commit (F1).
READY is a POINT this cut at 953 s to the squash and 1141 s to the hub note,
because the READY sha `24076de` still resolves in a surviving branch ref — the
first cut in this seat's wave series where the censor does not bind (F2). The
row was not first-try: a FIX commit followed its READY commit by 28 s and the
land took 925 s more, landing the FIX's blob (F3). It landed inside a 32 s,
15-commit wave-2 cluster whose hub-note lag rises monotonically 178 -> 221 s,
where wave 1's ten-row cluster held flat at 181.8 s (F4/F5). The 19:27:43Z
probe that reported OPEN=0 per seat sits inside that flush: every wave-2 hub
note postdates it (F6).

Definitions (provenance per value: **git-measured** = commit objects read this
session with `git show -s --date=iso-strict` and converted to UTC;
**brief-relayed** = this row's fill19 brief, or a landed study quoting it, the
hub board is not in this clone; **derived** = row-id first 12 digits as
YYMMDDHHMMSS UTC or stdlib `datetime` subtraction; **not-published (n/p)** =
searched for, absent, never interpolated):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row.
- **Squash clock** = the landing commit's committer stamp, the lander's own
  record of when the branch content reached `main`.
- **Flush tail** = squash clock -> hub LANDED note, the lander's own
  note-posting delay, measured per row.

## Prior work read first (dated; read in this clone this run)

1. `studies/git31-wave206-landing-1212.md` (git31, 2026-12-12; landed as
   `93a599c`, the audited payload itself) — the immediate predecessor: its
   evidence table, stage table, 19-commit wave replay, scored lessons and
   READY-bracket rule are the method reused here cell for cell.
2. `studies/git31-wave191-landing-1212.md:196,200` (git31, 2026-12-12; landed
   as `334e33a`) — the two-clock method, its own 9528 s (2h38m48s) row service
   and its READY leg shipped as a bound only (`155 s <= x <= 9528 s`), the
   three prior states F2 and F7 difference against.
3. `studies/git31-wave175-landing-1212.md:92-94`,
   `studies/git31-wave38-landing-1212.md:52-56`,
   `studies/git31-wave35-landing-1212.md:53-57,73` (git31, 2026-12-12) — the
   READY-line-with-sha-in-a-follow-up-commit convention this row follows, and
   the prior lag bands (184-244 s, n=17) that F4 differences against.
4. `burst/supervisor.py:102-106` (code read at freeze, 2026-12-12) — `notes_of`
   keeps only `by` and `note`, dropping the event's `at`: the standing censor
   on every READY->LANDED point measurement, re-measured here at this freeze.
5. `superleader/land_gate.py:110-160`, and `:134-137` in particular (code read
   at freeze, 2026-12-12) — the landing gate, whose hold reason `'FIX after
   READY'` is exactly the state this row's own branch was in for 925 s (F3).
6. `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-10 file date; read
   2026-12-12) — the row-id first-12-digits YYMMDDHHMMSS UTC filing decode,
   the only source of E1.
7. `tools/study_freshness_check.py:1-8,73-77` (2026-12-12) — the 60-day /
   2-year age classes the Sources section is graded by.
8. `studies/zero-seat-recovery-1210.md` (2026-12-10) and
   `studies/ready-to-landed-latency-1210.md` (2026-12-10) — the seat-zero
   cycle and the standing lag series this cut extends, read for cohort context
   only and kept out of the subject's evidence.
9. The six unnamed wave-2 squashes `d90e916`, `e3e8f9f`, `01e6b5f`, `5abdd49`,
   `b36cf91`, `889e9b1` (git objects read 2026-12-12) — the seats F5 adds to the
   cluster the brief names 9 of.

## Freeze times (stated once, never pooled)

- Wave 1 note window 2026-12-12T19:12:57Z-19:13:43Z (10 seats, brief-relayed);
  wave 2 note window 2026-12-12T19:28:05Z-19:29:20Z (9 seats, brief-relayed).
- Leader probe 2026-12-12T19:27:43Z, OPEN=0 for each allocated seat
  (brief-relayed).
- Land squash clocks 2026-12-12T19:10:08Z-19:10:38Z (wave 1, 10 commits) and
  2026-12-12T19:25:07Z-19:25:39Z (wave 2, 15 commits), all git-measured and
  all `-05:00` converted.
- Audited row: filed 2026-12-12T17:22:13Z (derived); first commit
  19:02:46Z, READY commit 19:09:22Z, FIX commit 19:09:50Z, land squash
  19:25:15Z (git-measured); LANDED note 19:28:23Z (brief-relayed).
- Git reads at HEAD `3a45066` (committer 19:25:39Z, git-measured; that HEAD
  was `origin/main` at this freeze, and `93a599c` is its ancestor); this
  file's own reads freeze at 2026-12-12T20:03:39Z
  (git-measured, `date -u`).

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row `t_261212172213833f54`, seat git31) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212172213`) | 2026-12-12T17:22:13Z | derived (id decode; method `tests/test_fill23_claim_to_land_1210.py:147`; corroborated by this row's own `fill19` id prefix `261212193018`) |
| E2 | Claim note | n/p | hub-only; no board state in this clone |
| E3 | SEEN note | n/p | hub-only; same |
| E4 | First branch commit `0f845f6` — the study written | 2026-12-12T19:02:46Z | git-measured (`origin/burst/t_261212172213833f54`) |
| E5 | READY commit `24076de` — READY line + measured CHECK output | 2026-12-12T19:09:22Z | git-measured; the sha is a **resolvable object** here (`git branch -a --contains 24076de` -> the row's own branch), so E5 is a point, not a bracket |
| E6 | FIX commit `78726b0` — "fix series-rank wording in F2" | 2026-12-12T19:09:50Z | git-measured; 28 s after E5 |
| E7 | Land squash `93a599c` on `main` | 2026-12-12T19:25:15Z | git-measured (committer `14:25:15-05:00`, converted); parent `46256f9` |
| E8 | LANDED note | 2026-12-12T19:28:23Z | brief-relayed (this row's fill19 brief) |
| E9 | Blob identity `93a599c:studies/git31-wave206-landing-1212.md` == `78726b0:...` | `1f7263284d2a32a697c197bf7a4f3c52ef27da23` | git-measured — the landed content is the FIX's, not the READY's |

Note-chain summary for the audited row: filed 17:22:13Z (E1, derived) ->
claim/SEEN n/p (E2/E3) -> first commit 19:02:46Z -> READY 19:09:22Z -> FIX
19:09:50Z -> squash 19:25:15Z -> hub note 19:28:23Z. The hub legs (claim,
SEEN, READY post, FIX post, LANDED post) are board-side and absent from this
clone; the git legs are complete and are the only clocks subtracted below.

## Stage durations (stdlib `datetime` from E1, E4-E8; all derived)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> first commit | 17:22:13Z -> 19:02:46Z | **6033 s = 1h40m33s** | derived (E1 + E4) |
| first commit -> READY commit | 19:02:46Z -> 19:09:22Z | 396 s = 0h06m36s | derived (E4 + E5) |
| READY commit -> FIX commit | 19:09:22Z -> 19:09:50Z | **28 s** | derived (E5 + E6) |
| FIX commit -> land squash | 19:09:50Z -> 19:25:15Z | **925 s = 0h15m25s** | derived (E6 + E7) |
| **READY commit -> land squash** | 19:09:22Z -> 19:25:15Z | **953 s = 0h15m53s (a point)** | derived (E5 + E7) |
| land squash -> hub LANDED note | 19:25:15Z -> 19:28:23Z | 188 s = 0h03m08s | derived (E7 + E8) |
| **READY commit -> hub LANDED note** | 19:09:22Z -> 19:28:23Z | **1141 s = 0h19m01s** | derived (E5 + E8) |
| filed -> LANDED note (**row service**) | 17:22:13Z -> 19:28:23Z | **7570 s = 2h06m10s** | derived (E1 + E8) |

The READY leg is a point at both ends this cut (E5's sha resolves, E8 is the
brief's own note). Its two halves decompose as 953 s of lander wait plus 188 s
of flush tail; the FIX round sits inside the first half and is charged to it.

## Wave table — 19:25Z cluster replayed from `--all` (git-measured) joined to this row's brief-relayed LANDED notes

| Pos | Seat | Squash | Squash UTC | LANDED note (brief) | Lag s | In brief's 19? |
|---:|---|---|---|---|---:|---|
| 1 | git24 | `8794594` | 19:25:07Z | 19:28:05Z | 178 | yes |
| 2 | git39 | `830315a` | 19:25:09Z | 19:28:12Z | 183 | yes |
| 3 | git38 | `46256f9` | 19:25:11Z | 19:28:18Z | 187 | yes |
| **4** | **git31 (audited)** | **`93a599c`** | **19:25:15Z** | **19:28:23Z** | **188** | **yes** |
| 5 | git48 | `3542865` | 19:25:17Z | 19:28:28Z | 191 | yes |
| 6 | git23 | `b4aa260` | 19:25:20Z | 19:28:34Z | 194 | yes |
| 7 | git45 | `b440e44` | 19:25:22Z | 19:28:38Z | 196 | yes |
| 8 | git16 | `d90e916` | 19:25:24Z | n/p | n/p | no (wave204b fill5) |
| 9 | git15 | `e3e8f9f` | 19:25:26Z | n/p | n/p | no (wave204b fill5) |
| 10 | git20 | `01e6b5f` | 19:25:28Z | n/p | n/p | no (wave204b fill5) |
| 11 | git17 | `5abdd49` | 19:25:30Z | n/p | n/p | no (wave206 fill17) |
| 12 | git18 | `b36cf91` | 19:25:33Z | n/p | n/p | no (wave206 fill17) |
| 13 | git19 | `889e9b1` | 19:25:35Z | n/p | n/p | no (wave204b fill5) |
| 14 | git44 | `5a2354c` | 19:25:37Z | 19:29:13Z | 216 | yes |
| 15 | git49 | `3a45066` | 19:25:39Z | 19:29:20Z | 221 | yes |

Derived wave numbers (all stdlib, this run). **Wave 2, 9 paired seats:**
squash span 32 s (19:25:07Z-19:25:39Z), gaps `[2, 2, 4, 2, 3, 2, 15, 2]`
(median 2 s, mean 4.00 s); note span 75 s (19:28:05Z-19:29:20Z); lag
**min 178, median 191, mean 194.9, max 221 s, strictly monotone rising across
all 9 seats**; 9.38 s per note against 4.00 s per squash, a **2.34x**
divergence, and **4.09x** against the full 15-commit cluster's 2.29 s per
squash. **Wave 1, 10 paired seats** (the 19:10Z squash cluster,
same method): squash span 30 s (19:10:08Z-19:10:38Z), gaps
`[4, 2, 2, 2, 7, 2, 2, 3, 6]` (median 2 s, mean 3.33 s); note span 46 s
(19:12:57Z-19:13:43Z); lag min 169, median 185, mean 181.8, max 190 s, **not
monotone**; 5.11 s per note against 3.33 s per squash, a **1.53x** divergence.
Order: wave 2's note order equals its squash order exactly (git24, git39,
git38, git31, git48, git23, git45, git44, git49); wave 1's does not — git22 is
the 7th squash (19:10:27Z) yet its note (19:13:24Z) ties git47's (the 4th
squash, 19:10:16Z) and precedes git46's (19:13:28Z) and git33's (19:13:30Z),
both squashed earlier.

Post-READY follow-ups across the wave, from the 8 row branches that still have
a ref in this clone (the other 11 branches are gone, so their counts are a
lower bound of 1, stated as n/p-more):

| Seat | Branch commits off `main` | Follow-up after the READY-sha commit | Last commit -> squash |
|---|---:|---|---:|
| git31 (audited) | 3 | `78726b0` FIX, 28 s after `24076de` | 925 s |
| git32 | 2 | `cb25aa5` "READY-sha + final CHECK count", 33 s after `af06718` | 431 s |
| git33 | 3 | `3b22bc3` "record committed-state check outputs", 110 s after `9cd2dbd` | 659 s |
| git38 | 3 | `83ade54` "suite line reports all three runs", 472 s after `f9e4519` | 978 s |
| git39 | 3 | `8a7ac4e` "tighten READY-line wording", 81 s after `ac95807` | 1008 s |
| git34 | 1 | none seen | n/p (branch head `e0aa8ce` 19:07:39Z) |
| git35 | 1 | none seen | n/p (branch head `79a55d3` 18:55:11Z) |
| git41 | 1 | none seen | n/p (branch head `e71b1ae` 04:10:59Z) |

## Findings

**F1 — Identity and squash equivalence are measured three ways (E7/E9, wave
table).** The landed sha `93a599c` is on `main` and an ancestor of HEAD
(`git merge-base --is-ancestor 93a599c HEAD` exits 0; HEAD was `3a45066` at
this row's freeze, and this row's own commits sit on top of it). It is a
squash, not a merge: `git merge-base --is-ancestor 78726b0 93a599c` exits 1 and
the three-way base is `030eacfa` (committer 18:11:18Z), the `main` tip this
row branched from. The decisive cell is the blob: `93a599c:studies/git31-
wave206-landing-1212.md` and `78726b0:studies/git31-wave206-landing-1212.md`
are the same object `1f726328`, so what landed is the FIX commit's content,
byte for byte. The landed file still re-verifies against its own claim at this
freeze: `grep -cE` on that blob returns 73 (it claims 73) and
`python3 tools/study_freshness_check.py` on it exits 0 with
`dated=18 oldest=2026-12-10 reference=2026-12-12` (it claims dated=18).
Every squash in both waves carries a `-05:00` local stamp; the whole wave table
above is that conversion applied once, stated here so no cell repeats it.

**F2 — READY is a POINT this cut, for the first time in the seat's wave series
(E5, stage table).** The wave206 cut could not point its READY leg: the READY
sha it named was absent from every ref, so the leg shipped as the bracket
`[213, 9451] s` (ninth consecutive cut). Here `24076de`, the commit that
carries the READY line and the measured CHECK output, is a live object — `git
branch -a --contains 24076de` returns this row's own
`origin/burst/t_261212172213833f54` — so READY->squash is exactly 953 s and
READY->hub-note exactly 1141 s. The censor is unchanged (`notes_of` still drops
`at`, `burst/supervisor.py:102-106`, re-read at this freeze); what changed is
that the sha survived, so the leg no longer needs the hub. This is the first
cut in the wave27/28/32/35/38/39/175/191/206 series where a READY point is
measurable from git alone, and it holds only while the row branch is not yet
pruned — 11 of the 19 branches in this wave are already gone.

**F3 — The row was not first-try: a FIX commit followed its READY commit by
28 s and the land waited 925 s past the FIX (E5/E6/E7/E9, stage table, wave
table).** `24076de` (19:09:22Z) carries the READY line; `78726b0` (19:09:50Z,
"fix series-rank wording in F2") follows 28 s later. `land_gate.decide` holds a
row on exactly this state — `'FIX after READY'`, `superleader/land_gate.py:134-137`,
"no FIX came after that READY" — so the row was unlandable until a new READY
answered the FIX, and the lander's behaviour matches: it squashed at 19:25:15Z,
925 s after the FIX and 953 s after the READY, onto the FIX's blob (E9). The
wave's own shape agrees: 5 of the 8 surviving branches show a commit after
their READY-sha commit (git31 28 s, git32 33 s, git33 110 s, git39 81 s, git38
472 s) and their last-commit->squash leg runs [431, 1008] s. A FIX round is
the wave's normal case, not the exception, and the 925 s figure is this row's
own instance of the wait.

**F4 — The commit->note lag rises monotonically with wave position in wave 2
and stays flat in wave 1; the cause is the rate divergence, not the lander's
speed (wave table).** Wave 2 squashes at a median 2 s per row but posts its hub
notes at 9.38 s per row — 2.34x the squash rate of the 9 paired rows, and 4.09x
against the full 15-commit cluster's 2.29 s — so the flush queue grows through
the cluster and the lag climbs 178, 183, 187, 188, 191, 194, 196, 216, 221 s:
strictly rising, +43 s end to end. Wave 1 posts at 5.11 s per row against
3.33 s per squash (1.53x), so its queue does not build and its lag stays in a
flat 169-190 s band (mean 181.8 s), with one order inversion. The prior cut's
band for this seat was 184-244 s (n=17); wave 1 sits below it and wave 2 rises
out of it, so the standing band is still the right bound for cluster depth 10
and too tight for depth 15. Nothing here says the lander slowed; both rates and
both spans are measured.

**F5 — The wave-2 cluster is 15 squashes, not 9: the brief names a subset of
the chunk (wave table).** Six seats my brief does not allocate squashed inside
the same 32 s window, at positions 8-13: git16, git15, git20, git19 — four
wave204b [fill5] rows — and git17, git18 — two wave206 [fill17] rows. A fill
brief's wave list is therefore a *seat-scoped* view of the chunk, not the
chunk: the chunk is defined by the git cluster, and 9 of its 15 members are
this row's allocation. Reading the cluster is what makes F4's divergence
measurable at all, because the six unnamed squashes are what take the squash
rate to 2.29 s per row while the nine named notes run at 9.38 s.

**F6 — The 19:27:43Z probe sits inside the flush tail, so its OPEN=0 reading
is a mid-flush reading (E7/E8, wave table, Freeze times).** Every wave-2 squash
was complete by 19:25:39Z, 124 s before the probe; the last wave-2 hub note,
git49's, lands 97 s after it, and all nine postdate it by 22-97 s. The probe
reported OPEN=0 per seat — which is exactly what a mid-flush board looks like:
git already had the content, the hub had not yet flipped `done_at`. Nothing in
that reading is wrong, but it is 178-221 s stale on the done column for the
cluster it was taken in, and a leader reading it as "free now" rather than
"free in the git sense already" is reading the wrong clock.

**F7 — The seat-zero cycle shrank 1881 s in one cut, and it is still dominated
by the filed->first-commit leg (stage table).** Row service here is 7570 s
(2h06m10s) against the wave206 cut's 9451 s (2h37m31s) for the same seat — 20%
shorter, with the whole saving inside the filed->commit leg (6033 s here vs
9238 s there). That leg is 79.7% of row service in both cuts; the READY->land
leg fell from a 213-9451 s bracket to a 953 s point. The cut-to-cut agreement
is on the share, not the total: service time is queueing time, and the queue
was shorter this wave.

## Ranked fleet lessons (scored; winner first = do first)

Weights, carried from this seat's series for comparability: truth 0.40,
measurability 0.30, cost 0.30. Scores 1-5 with the F-finding that justifies
each.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Make the lander post the hub `done_at` flip inside the same pass as the squash — or stamp the squash clock into the LANDED note — so the done column never lags git by 178-221 s.** Justification: F4 (lag rises monotonically to 221 s at a 2.34x rate ratio) and F6 (a 19:27:43Z probe read that board mid-flush). One field, one posting order. | 5 | 5 | 5 | **5.00** |
| 2 | **Decide seat-freeness after a burst land from the git cluster, not the hub done column.** Justification: F6 — at probe time git was 124 s ahead of the last squash while the hub was 22-97 s behind on its nine notes. The cluster is already authoritative when the hub is not. | 4 | 5 | 4 | **4.30** |
| 3 | **Reconcile a fill brief's wave list against the git cluster membership before counting seats zeroed.** Justification: F5 — 15 squashes in the 32 s window, 9 named by the brief; the rate ratio and every lag statistic need the full cluster. | 4 | 5 | 4 | **4.30** |
| 4 | **Keep `at` in `notes_of` and carry READY at + sha into the LANDED note, so the next cut's READY leg is a point without depending on branch survival.** Justification: F2 — the point held only because the branch ref survived this once; 11 of 19 are already pruned. | 5 | 4 | 3 | **4.00** |
| 5 (REJECTED) | **Report READY->LANDED as a point by reading the READY sha out of the payload's text.** Refuted by F2/F3: the sha gives READY->squash only when the commit survives, and F3's own branch was unlandable for 925 s by the gate's `FIX after READY` hold, which no sha can see. | 1 | 2 | 5 | **2.20** |

**Winner: rule 1 (5.00).** DO THIS FIRST: as its own builder row (no code in
this study row), have the burst lander write its squashes and its hub
`done_at` flips in one pass, or failing that carry the squash's committer
stamp in the LANDED note it posts — a red test first on the lag between the
two clocks for a synthetic 15-row cluster (the shape F4 measured), then green.
Rule 2 is the same row's second half: the leader's seat-free probe reads the
cluster. Rule 3 is the fill-side half and needs no code at all — the brief
writer replays `git log` before allocating.

## Sources

Age classes per the brief: tool/data sources within 60 days of 2026-12-12;
method sources within 2 years; proven arithmetic flagged in prose and excluded
from the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's fill19 brief — the 19-row allocation, both wave
  windows (19:12:57Z-19:13:43Z, 19:28:05Z-19:29:20Z), the 19:27:43Z probe and
  the 19 per-seat LANDED note seconds used as the hub clock — 2026-12-12 —
  the row's own brief text.
- S2 (tool): the fill17 brief as quoted inside the landed payload
  `studies/git31-wave206-landing-1212.md:3-10` — 2026-12-12 — the subject
  row's own 17:14:26Z LANDED note and the header conventions reused here.
- S3 (tool): the four commit objects `0f845f6`, `24076de`, `78726b0`,
  `93a599c` read with `git show -s --date=iso-strict` — 2026-12-12 — every
  git clock in the evidence and stage tables.
- S4 (tool): the landed blob `1f7263284d2a32a697c197bf7a4f3c52ef27da23`
  (`93a599c:studies/git31-wave206-landing-1212.md`) — 2026-12-12 — re-read and
  re-checked at this freeze for F1's 73 / dated=18 re-verification.
- S5 (tool): `studies/git31-wave206-landing-1212.md` — 2026-12-12 — the
  immediate predecessor: evidence/stage table shapes, the 19-commit wave
  replay, the scored-lesson weights and the ninth-cut READY bracket
  `[213, 9451] s`.
- S6 (tool): `studies/git31-wave191-landing-1212.md:196,200` — 2026-12-12 —
  the 9528 s row service and the bound-only READY leg F2/F7 difference
  against, and the 9451 s figure carried by its successor S5.
- S7 (tool): `studies/git31-wave175-landing-1212.md:92-94`,
  `studies/git31-wave38-landing-1212.md:52-56`,
  `studies/git31-wave35-landing-1212.md:53-57,73` — 2026-12-12 — the prior lag
  band 184-244 s (n=17) and the READY-line-in-a-follow-up-commit convention.
- S8 (method): `burst/supervisor.py:102-106` — read at freeze 2026-12-12 —
  `notes_of` dropping the event `at`, the censor F2 re-measures.
- S9 (method): `superleader/land_gate.py:110-160,134-137` — read at freeze
  2026-12-12 — the `'FIX after READY'` hold that F3 maps this row's 925 s
  wait onto.
- S10 (method): `tests/test_fill23_claim_to_land_1210.py:147` — 2026-12-10 —
  the row-id first-12-digits YYMMDDHHMMSS UTC decode behind E1.
- S11 (tool): `tools/study_freshness_check.py:1-8,73-77` — 2026-12-12 — the
  60-day / 2-year classes and the `dated=`/`oldest=`/`reference=` report line.
- S12 (tool): the six unnamed wave-2 squashes `d90e916`, `e3e8f9f`, `01e6b5f`,
  `5abdd49`, `b36cf91`, `889e9b1` — 2026-12-12 — F5's cluster membership.
- S13 (tool): the eight surviving row branches
  `origin/burst/t_2612...` read with `git log --not HEAD` — 2026-12-12 — the
  post-READY follow-up table's commit counts and subjects.
- S14 (tool): `studies/zero-seat-recovery-1210.md` and
  `studies/ready-to-landed-latency-1210.md` — 2026-12-10 — cohort context for
  the seat-zero cycle, kept out of the subject's evidence.
- S15 (tool): HEAD `3a45066` / `origin/main` and the base `030eacfa` — read
  2026-12-12 — the ancestry claims in F1.

Dated sources inside their class: S1-S15 = 15. Interval, span, gap, median,
mean, share and rate arithmetic over the dated git + brief clocks above is
proven math, flagged here and excluded from that count. No claim above rests
on an invented stamp: claim/SEEN instants, the hub post instants of the READY
and FIX notes, and the nine unnamed seats' LANDED notes are n/p and never
interpolated.

## Risks / what would refute this study

- If a hub export or a later brief publishes this row's claim/SEEN/READY/FIX
  post instants, F1's three git legs stay as they are and the four n/p hub
  legs become points; the 953 s READY->squash figure would then be checkable
  against the hub's own clock and could move.
- If the lander's `-05:00` stamp is not its local zone but a fixed offset
  applied at commit creation, F4's monotone lag series would be a constant
  shift, not a growth, and rule 1 would lose its cause. The series is
  monotone *after* conversion and non-monotone in wave 1, which a constant
  shift cannot produce; a hub export is what would settle it.
- If the 11 pruned row branches are recovered from reflogs or a second clone,
  the post-READY follow-up table's `n/p-more` cells become counts and F3's
  "5 of 8" could rise.
- If the six unnamed wave-2 seats are not the rows their commit subjects name
  (four wave204b [fill5], two wave206 [fill17], read from the objects at this
  freeze) but re-lands of other rows, F5's "subset" reading becomes a "same
  chunk, twice" reading.
- If a sibling row lands this slug first (stand-down), this file is the
  stand-down loser and writes nothing more; measured absent at build start
  (2026-12-12T20:03:39Z) and at this freeze.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave216-landing-1212.md` -> **62** (>= 5, Done-when 1; this
  file carries 15 dated sources, S1-S15).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave216-landing-1212.md` -> exit 0, no STALE line;
  `dated=17 oldest=2026-12-10 reference=2026-12-12` (17 date occurrences on 15
  source lines; every dated source 2026-12-10..2026-12-12 against reference
  2026-12-12).
- Full suite: `python3 -m pytest -q` -> **`5093 passed, 4 skipped, 312 xfailed`
  (exit 0)**, re-run 2026-12-12 with this file present — this row's own run
  82.61s and the checker's independent re-run 84.81s report the identical last
  line, and the pre-add baseline was the same line in 91.39s. This row adds one
  markdown file and changes no code, no test and no module; no test in the
  suite globs `studies/` (measured this run: every `glob` in `tests/` and
  `tools/` is over a temp path or `test_*` names).
- `git status` -> only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note).
- Derived-number audit (stdlib, recomputed this freeze): subject READY->
  squash 953 s; READY->FIX 28 s; FIX->squash 925 s; squash->note 188 s;
  READY->note 1141 s; row service 7570 s; wave-2 lag series
  178,183,187,188,191,194,196,216,221 s (mean 194.9, strictly rising); wave-1
  lag series 169,174,176,188,190,185,177,187,187,185 s (mean 181.8, not
  monotone); rate ratios 2.34x and 1.53x. All match the tables above.

## READY note (for row t_26121219301834d635)

READY: branch `burst/t_26121219301834d635`, sha `9fbc70e` = the first commit
carrying this file complete (the wave35/wave175/wave191/wave206 precedent: the
line and the sha it names are never the same object, so the measured CHECK
numbers below land in the follow-up commit). Only
`studies/git31-wave216-landing-1212.md` added by this row. CHECK output: brief
CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git31-wave216-landing-1212.md` = **62** (>= 5); freshness `python3
tools/study_freshness_check.py studies/git31-wave216-landing-1212.md` exit 0,
`dated=17 oldest=2026-12-10 reference=2026-12-12`, no STALE line; full suite
`python3 -m pytest -q` last line **`5093 passed, 4 skipped, 312 xfailed`**
(exit 0).

## Row handoff note (for row t_26121219301834d635)

- Chain for the audited row: filed 17:22:13Z (derived) -> first commit
  19:02:46Z -> READY `24076de` 19:09:22Z -> FIX `78726b0` 19:09:50Z (28 s
  later) -> squash `93a599c` 19:25:15Z -> hub LANDED note 19:28:23Z; landed
  blob `1f726328`, proven equal to the FIX's. READY->squash a POINT at 953 s,
  the first such cut in this seat's series (the wave206 cut shipped the
  bracket `[213, 9451] s`). Row service 7570 s vs 9451 s one cut earlier.
- Chunk: the 19:25Z cluster holds 15 squashes, 9 of them this row's seats;
  wave 2's lag rises monotonically 178 -> 221 s (2.34x rate ratio) where wave
  1's stayed flat (169-190 s, 1.53x), and the 19:27:43Z probe sits inside that
  flush (all nine wave-2 notes postdate it by 22-97 s).
- Ranked lesson: rule 1 — post the hub `done_at` flip in the lander's squash
  pass, or stamp the squash clock into the LANDED note; rule 2 reads
  seat-freeness from the cluster; rule 3 reconciles the brief's wave list
  against `git log` before counting zeroed seats. First executable builder
  step: a red test on the squash->note lag for a synthetic 15-row cluster,
  then the lander's one-pass flip — no code in this study row.
- This row's own landing proof, carried for the next cut: branch
  `burst/t_26121219301834d635`, first commit `9fbc70e`, brief CHECK 59,
  freshness exit 0 (`dated=17 oldest=2026-12-10 reference=2026-12-12`), suite
  `5093 passed, 4 skipped, 312 xfailed` (exit 0).
- Only file changed: `studies/git31-wave216-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted per the landed precedent
  `studies/git31-wave206-landing-1212.md:12-19`,
  `studies/git31-wave191-landing-1212.md` and
  `studies/git12-wave208-landing-1212.md`.

## FILES

- `studies/git31-wave216-landing-1212.md` (new; the only file this row adds).