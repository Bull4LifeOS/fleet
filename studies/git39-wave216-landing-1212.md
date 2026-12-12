# git39 wave216 landing: the seat audits its own fill17 row t_261212172222e3c08c — landed verbatim
# as squash 830315a at 19:25:09Z with hub note 19:28:12Z (183 s), a FIX round 81 s after its READY
# commit and a 1008 s land wait, a READY sha 6eeaf26d that survived under one hour and is now
# unreachable (0 of 19 wave branches alive vs 8 at 20:03:39Z), a wave-1 done_at second that two of
# three fill19 briefs read 19:13:33Z and one landed study mis-read 19:13:24Z, and a payload CHECK
# claim (71) that does not reproduce on its own landed blob (73)

Slug: `git39-wave216-landing-1212` · Study date: 2026-12-12 · Seat: git39 ·
This row: `t_26121219302995ee18` (SL-GOAL fill19, cycle216 replacements: nineteen studies for the
nineteen seats zeroed by the 19:13Z+19:28Z landing waves) · Audited row:
`t_261212172222e3c08c` (SL-GOAL fill17, cycle206 replacements: study
`studies/git39-wave206-landing-1212.md`, seat git39 — this seat's own just-landed row, whose
payload is the study this seat wrote one cycle earlier) · Landed sha `830315a`
(git-measured, `git rev-parse 830315a`; the squash on `main`, an ancestor of HEAD — HEAD was
`6f0e39b` at this row's freeze) · LANDED note 2026-12-12T19:28:12Z (brief-relayed).

FILES: studies/git39-wave216-landing-1212.md (new; this file only).

Goal (quoted from this row's own brief, the board's source for both title and rules, per C13):
"SL-GOAL fill19 (cycle216 replacements): nineteen studies for seats zeroed by the
19:13Z+19:28Z landing waves … Each takes ONE study (15-60 min) from hub row/note evidence to
dated sources + ranked conclusion. Restores open >=50 and every-seat >=1. Cite row ids + note
timestamps; state freeze times; never invent numbers." KEEP: fleet repo only; ONLY this seat's
allocated studies/ file; date sources (60d / 2y / proven math any age, named).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(measured 2026-12-12T21:03:39Z: `git status --porcelain` shows ` M opencode.json`, present before
this row's first edit and identical at every read this session). It is not row work, is left
untouched, and is not staged or committed by this row — the same in-tree precedent this seat
recorded at `studies/git39-wave206-landing-1212.md:11-16` and its predecessors
(`studies/git39-wave191-landing-1212.md:7-10`, `studies/git39-wave176-landing-1212.md:7-10`,
2026-12-12) and that sibling seats carried the same evening
(`studies/git31-wave216-landing-1212.md:14-23`, 2026-12-12). After this row's commits the branch
diff vs its base lists exactly one path, this file (`git diff --name-only`, measured at this
freeze).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in
this checkout (measured 2026-12-12T21:03:39Z: `ls tools/` holds `study_freshness_check.py` only;
the same absence is recorded in-tree at `tests/test_fill23_claim_to_land_1210.py` surroundings
and `tests/test_help_expansion_grounds_1210.py`). Per that precedent the note ships inside the
deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite;
no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of seat git39's own row `t_261212172222e3c08c`
  (LANDED note 2026-12-12T19:28:12Z, the 2nd of the 9 seats this row's brief allocates to the
  19:28:05Z-19:29:20Z wave, by the land's own squash order): its note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency or an honest bound, first-try vs FIX-rounds, the chunk it landed
  inside, >=5 dated sources, and a ranked fleet lesson with the do-first rule first. One new file
  only, this slug; no code, no other study touched, no number invented.
- **BEST:** extend, do not rebuild. The tier method (M measured / B brief-or-payload-stated /
  D derived / NIC not-in-clone), the two-clock pairing by row id, the evidence-table shape, the
  bounding rule for the READY leg and the scored-lesson weights (C1-C5) are proven for this seat
  across the wave27/29/32/35/37/38/39/175/176/191/206 cuts; the audited payload
  `studies/git39-wave206-landing-1212.md` is the immediate predecessor and its method is reused
  cell for cell. What is new here and owned by this file: (1) the seat audits its OWN landing,
  so the payload's own claims (freeze, READY sha, CHECK counts) are re-measured against the
  landed blob instead of relayed — and its CHECK count fails to reproduce (F7); (2) the READY
  witness is measured DYING: the branch git31's landed study read alive at 20:03:39Z is pruned
  by this 21:03:39Z freeze, and the seat's own "stays resolvable" protocol is shown false inside
  one hour (F2); (3) two fill19 briefs and one landed study disagree on one hub second (git22's
  19:13:24Z vs 19:13:33Z), adjudicated here 2-of-3 with both consequences carried (F6); (4) the
  span-difference identity, proven at n=17 in the seat's fill17 study, re-confirmed on BOTH of
  this evening's clusters at n=9 and n=10 (F5); (5) the pooled 19-row lag series (mean 188.47 s,
  median 187 s) reproduces git23's landed study exactly at a third freeze (F4).
- **DATA:** measured 2026-12-12 in this checkout at HEAD `6f0e39b` (committer
  2026-12-12T20:40:25Z, git-measured). Read clocks: the landing squash `830315a` (its first
  parent `8794594`), the full `--all` object graph, and every surviving ref (139 `origin/burst/`
  branches). The clone is full-depth (`git rev-parse --is-shallow-repository` = false) and holds
  0 unreachable and 0 dangling objects (`git fsck`), so every "absent" claim below is a clean
  negative, not a shallow-clone or gc-grace artifact. The lander stamps its squashes in local
  time: every `-05:00` stamp below is converted to UTC before any subtraction, and the
  conversion is stated once at F1 rather than repeated. No board file, no `.superleader/` db and
  no hub event export exists in this clone, so claim/SEEN instants and the READY note's own
  second are n/p and never interpolated.
- **PLAN:** (1) stand-down check (below, before the first body line); (2) replay the subject
  squash and test identity three ways (ancestor, parent chain, blob); (3) re-measure the
  payload's own in-file claims against the landed blob; (4) replay both evening wave clusters
  from `--all`, joined to this row's brief-relayed LANDED notes; (5) derive the lag series, both
  spans and the identity; (6) measure the READY witness's survival against the sibling study's
  20:03:39Z replay; (7) adjudicate the git22 second across the three dated records; (8) score
  the ranked lessons; (9) run the brief CHECK, the freshness tool and the full suite, then
  record them in a follow-up commit so the READY line and the sha it names are never the same
  object.
- **DONE-10/10:** this file exists on the branch and no other path changes; the evidence table
  carries the audited row id + every git-measured timestamp + the landed sha `830315a` with
  provenance per cell (claim/SEEN n/p, said so); READY->LANDED is carried as a sibling-derived
  bound with the naming conflict between the two dated records stated, never pooled; the FIX
  round is recorded from the sibling replay with its two clocks; both wave tables carry spans,
  gaps, ratios and the identity; >=5 dated sources (16 carried); a ranked conclusion with a
  scored winner and a first executable step; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave216-landing-1212.md` carries its
  measured count (>= 5) on the READY line; the freshness tool exits 0 with no STALE line;
  `python3 -m pytest -q` last line is carried on the RESULT line and re-run after the follow-up
  commit.

Stand-down (done-when 0), measured 2026-12-12T21:03:39Z before the first body line:
`studies/git39-wave216-landing-1212.md` does not exist (`ls` exits 1); `git log --all --
'studies/git39-wave216-landing-1212.md'` returns 0 commits; `git log --all --grep=git39-wave216`
returns 0 commit messages. No sibling row has landed this slug first and this row writes. The
audited row `t_261212172222e3c08c` is this seat's own just-landed row: this study audits its
landing, it does not rewrite it.

## Question

Seat git39's row `t_261212172222e3c08c` — the fill17 study
`studies/git39-wave206-landing-1212.md` — was flipped done on the hub at 2026-12-12T19:28:12Z
inside the second of the burst lander's two waves. What was the row's own note chain, how long
did READY->LANDED actually take, was it first-try, what chunk did it land in, and what does that
chunk say about the lander — now that the branch that could have answered the READY leg is gone?

Answer the stamps force, in six lines. The landing is on `main`, an ancestor of HEAD,
verbatim (author == committer, one parent, one file) and byte-identical to the file this clone
still holds (F1). READY->LANDED is NOT a point at this freeze: the READY sha `6eeaf26d` the
payload names is unreachable, and the sibling replay that measured the branch alive at
20:03:39Z names a different READY commit than the payload does — so the leg ships as a
sibling-derived bracket with the conflict stated, 1089-1272 s on the sibling's reading (F2/F3).
The row was not first-try: a follow-up commit ("tighten READY-line wording") sits 81 s after
the branch's READY commit and the land waited 1008 s past it (F3). It landed inside a 32 s,
15-squash wave-2 cluster whose lag rises monotonically 178 -> 221 s where wave 1's ten-row
cluster held a flat 169-190 s band — the span-difference identity holds on both (43 = 75-32;
16 = 46-30) (F4/F5). Two of three fill19 briefs read git22's hub second as 19:13:33Z; the third
record, git31's landed study, mis-attributes git47's 19:13:24Z to git22 and its wave-1 "order
inversion" is the artefact (F6). The payload's own brief-CHECK claim does not reproduce: 71
claimed, 73 measured on the identical landed blob (F7).

Definitions (provenance per value: **git-measured** = objects read this session with
`git show -s --date=iso-strict` and converted to UTC; **brief-relayed** = this row's fill19
brief, or a landed study quoting its own brief — the hub board is not in this clone;
**derived** = row-id first 12 digits as YYMMDDHHMMSS UTC or stdlib `datetime` subtraction;
**payload-stated** = the audited study's own in-file claim, re-measured where reproducible;
**sibling-measured** = git31's landed `studies/git31-wave216-landing-1212.md` (2026-12-12,
freeze 20:03:39Z) quoting git objects alive at ITS freeze;
**not-published (n/p)** = searched for, absent, never interpolated):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row.
- **Squash clock** = the landing commit's committer stamp, the lander's own record of when the
  branch content reached `main`.
- **Flush tail** = squash clock -> hub LANDED note, the lander's own note-posting delay,
  measured per row.

## Prior work read first (dated; read in this clone this run)

1. `studies/git39-wave206-landing-1212.md` (git39, 2026-12-12; landed as `830315a`, the audited
   payload itself) — the immediate predecessor: tier method, evidence table, 19-commit wave
   replay, scored lessons, the READY bracket rule and the "stays resolvable" READY-line protocol
   this row re-measures (F2/F7).
2. `studies/git39-wave191-landing-1212.md` (git39, 2026-12-12) — its subject's 8747 s service
   and its READY bound `(156, 1289) s`, the prior states of the series F8 differences against.
3. `studies/git39-wave176-landing-1212.md` (git39, 2026-12-12) — the 5022 s service and the
   not-computable READY leg, the series' floor.
4. `studies/git31-wave216-landing-1212.md` (git31, 2026-12-12; landed as `93a599c`) — the same
   wave at freeze 20:03:39Z: 8-of-19 branch survival, this row's branch commits `ac95807` /
   `8a7ac4e`, the wave-2 lag series, and the git22 second this row adjudicates (F2/F3/F6).
5. `studies/git23-wave216-landing-1212.md` (git23, 2026-12-12; landed as `f3f9d4b`) — the same
   wave at freeze 19:58:34Z: the pooled 19-lag series (mean 188.47 s, median 187 s), git22 =
   19:13:33Z, and an independent 7550 s service figure for this audited row (F4/F6/F8).
6. `superleader/land_gate.py:110-160,134-137` (code read at freeze, 2026-12-12) — the landing
   gate, whose hold reason `'FIX after READY'` is exactly the state this row's own branch was in
   for 1008 s (F3).
7. `burst/supervisor.py:102-106` (code read at freeze, 2026-12-12) — `notes_of` keeps only `by`
   and `note`, dropping the event's `at`: the standing censor on every READY->LANDED point
   measurement, re-measured here at this freeze.
8. `superleader/branch_prune.py:1-19,317-365` (code read at freeze, 2026-12-12) — the in-tree
   prune policy: ancestor-only, `-d` only. A squash-rewritten row branch is never an ancestor,
   so this policy cannot be what deleted the wave branches — the deletion path is remote-side
   and n/p in clone (F2).
9. `tests/test_fill23_claim_to_land_1210.py:147-148,196-199` (2026-12-10/2026-12-11 file dates;
   read 2026-12-12) — the row-id first-12-digits YYMMDDHHMMSS UTC filing decode, the only
   source of E1.
10. `tools/study_freshness_check.py:4-8,30,73-77,191-207` (2026-12-12) — the 60-day / 2-year
    age classes this study's Sources are graded by, and the CLI it is checked with.
11. `studies/ready-to-landed-latency-1210.md` (2026-12-10) and
    `studies/zero-seat-recovery-1210.md` (2026-12-10) — the standing lag-is-cadence lesson and
    the seat-zero cycle context, kept out of the subject's evidence.
12. The surviving-ref census read this run (2026-12-12): 139 `origin/burst/` branches, the
    newest tip `2f0b54a` (row `t_26121210371575954c`, committer 2026-12-12T11:31:42Z — a UTC
    stamp; not every evening stamp is `-05:00`, but all 25 squash stamps are), exactly
    ONE branch for a row filed 2026-12-12 — F2's retention contrast.

## Freeze times (stated once, never pooled)

- Wave 1 note window 2026-12-12T19:12:57Z-19:13:43Z (10 seats, brief-relayed); wave 2 note
  window 2026-12-12T19:28:05Z-19:29:20Z (9 seats, brief-relayed).
- Leader probe 2026-12-12T19:27:43Z, OPEN=0 for each allocated seat (brief-relayed).
- Land squash clocks 2026-12-12T19:10:08Z-19:10:38Z (wave 1, 10 commits) and
  2026-12-12T19:25:07Z-19:25:39Z (wave 2, 15 commits), all git-measured and all `-05:00`
  converted.
- Audited row: filed 2026-12-12T17:22:22Z (derived); payload-stated freeze 18:55:00Z; land
  squash 19:25:09Z (git-measured); LANDED note 19:28:12Z (brief-relayed).
- Sibling replay freeze 2026-12-12T20:03:39Z (git31's landed study, brief-adjacent: its own
  brief-relayed + git-measured clocks at that instant) — the last instant the audited row's
  branch was readable.
- Git reads at HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z, git-measured; that HEAD was
  `origin/main` at this freeze, and `830315a` is its ancestor); this file's own reads freeze at
  2026-12-12T21:03:39Z-21:27:39Z (git-measured, `date -u`).

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row `t_261212172222e3c08c`, seat git39) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212172222`) | 2026-12-12T17:22:22Z | derived (id decode; method `tests/test_fill23_claim_to_land_1210.py:147-148`; corroborated by the payload's own decode of its filing at `studies/git39-wave206-landing-1212.md:217-218`) |
| E2 | Claim note | n/p | hub-only; no board state in this clone |
| E3 | SEEN note | n/p | hub-only; `burst/supervisor.py:102-106` drops `at` even where a note exists |
| E4 | Payload freeze (body + CHECK lines exist) | 2026-12-12T18:55:00Z | payload-stated (`studies/git39-wave206-landing-1212.md:18,433`); its HEAD `030eacf` is an ancestor of `main` (git-measured) |
| E5 | READY line in the landed body: `READY burst/t_261212172222e3c08c 6eeaf26da6a184aeca0ce193fe490080ad0069c8` | at/by seconds n/p; head `6eeaf26d` ABSENT from this full-depth clone (`git cat-file -t` fails) | git-measured (form, in landed body) + negative (absence); the sha is unresolvable from any ref at this freeze |
| E6 | Branch follow-up / FIX round | `8a7ac4e` "tighten READY-line wording", 81 s after READY commit `ac95807`; branch head commits derived at 19:07:00Z / 19:08:21Z | sibling-measured (git31's landed study, freeze 2026-12-12T20:03:39Z); both shas ABSENT at this freeze (git-measured negative) |
| E7 | Land squash `830315a` on `main` | 2026-12-12T19:25:09Z | git-measured (committer `14:25:09-05:00`, converted); parent `8794594` (git24's wave-2 squash) |
| E8 | LANDED note | 2026-12-12T19:28:12Z | brief-relayed (this row's fill19 brief; git23's landed study carries the same second at its row table) |
| E9 | Blob identity `830315a:studies/git39-wave206-landing-1212.md` == this clone's working file | `30597ed70f0a36b951d6ed501238d41e395ca0a9` | git-measured — `git hash-object` on the worktree file returns the same object; `diff` reports IDENTICAL |
| E10 | All-refs footprint of the row id | exactly 1 commit (`830315a`) carries `t_261212172222e3c08c`; 0 branches survive for it | git-measured (`git log --all --grep`, `git branch -r`) |

Note-chain summary for the audited row: filed 17:22:22Z (E1, derived) -> claim/SEEN n/p (E2/E3)
-> payload freeze 18:55:00Z (E4, payload-stated) -> READY sha `6eeaf26d` at an n/p second, the
sha itself absent (E5) -> branch follow-up 81 s after the READY commit, name contested between
E5 and E6 (F3) -> squash 19:25:09Z (E7) -> hub note 19:28:12Z (E8). The hub legs (claim, SEEN,
READY post, FIX post, LANDED post) are board-side and absent from this clone; the git legs are
complete and are the only clocks subtracted below.

## Stage durations (stdlib `datetime` from E1, E4-E8; all derived unless labelled)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> payload freeze | 17:22:22Z -> 18:55:00Z | **5558 s = 1h32m38s (73.6% of service)** | derived (E1 + E4) |
| payload freeze -> land squash | 18:55:00Z -> 19:25:09Z | 1809 s = 0h30m09s (24.0%) | derived (E4 + E7) |
| **land squash -> hub LANDED note** | 19:25:09Z -> 19:28:12Z | **183 s = 0h03m03s (2.4%)** | derived (E7 + E8) |
| **filed -> LANDED note (row service)** | 17:22:22Z -> 19:28:12Z | **7550 s = 2h05m50s** | derived (E1 + E8); independently reproduced by git23's landed study at its row table (sibling-derived there) |
| READY commit -> branch follow-up | 19:07:00Z -> 19:08:21Z | **81 s** | derived (E6, sibling clocks) |
| branch follow-up -> land squash | 19:08:21Z -> 19:25:09Z | **1008 s = 0h16m48s (the land wait)** | derived (E6 + E7) |
| **READY commit -> land squash** | 19:07:00Z -> 19:25:09Z | **1089 s = 0h18m09s — a POINT only on the sibling's reading** | derived (E6 + E7); the READY commit's identity is contested (F3), so this is sibling-derived, not this row's own point |
| **READY commit -> hub LANDED note** | 19:07:00Z -> 19:28:12Z | **1272 s = 0h21m12s** | derived (E6 + E8); same caveat |
| filed -> land squash | 17:22:22Z -> 19:25:09Z | 7367 s = 2h02m47s | derived (E1 + E7) |

The READY leg is NOT a point at this freeze. Its two candidate clocks disagree on which commit
was the READY commit (E5 names `6eeaf26d`; E6 names `ac95807`), neither resolves, and the note's
own second is hub-side. What survives is the pair of sibling-derived bounds above plus the hard
git legs, labelled per cell. The 183 s squash->note leg is lander cadence, explicitly not a
READY latency.

## Wave table — both evening clusters replayed from `--all` at this freeze (git-measured) joined to this row's brief-relayed LANDED notes

Wave 1 (19:10Z squash cluster, 10 seats — all 10 are this row's brief's wave-1 allocation):

| Pos | Seat | Squash | Squash UTC | LANDED note (brief) | Lag s |
|---:|---|---|---|---|---:|
| 1 | git35 | `0cb2b2e` | 19:10:08Z | 19:12:57Z | 169 |
| 2 | git25 | `22f5a1d` | 19:10:12Z | 19:13:06Z | 174 |
| 3 | git50 | `474470d` | 19:10:14Z | 19:13:10Z | 176 |
| 4 | git47 | `cca7aaf` | 19:10:16Z | 19:13:24Z | 188 |
| 5 | git46 | `29fded9` | 19:10:18Z | 19:13:28Z | 190 |
| 6 | git33 | `06e42b8` | 19:10:25Z | 19:13:30Z | 185 |
| 7 | git22 | `463ffa0` | 19:10:27Z | 19:13:33Z | 186 |
| 8 | git32 | `2509cec` | 19:10:29Z | 19:13:36Z | 187 |
| 9 | git41 | `e5aae85` | 19:10:32Z | 19:13:39Z | 187 |
| 10 | git34 | `029d793` | 19:10:38Z | 19:13:43Z | 185 |

Wave 2 (19:25Z squash cluster, 15 squashes — 9 allocated by this row's brief, 6 unnamed):

| Pos | Seat | Squash | Squash UTC | LANDED note (brief) | Lag s | In brief's 9? |
|---:|---|---|---|---|---:|---|
| 1 | git24 | `8794594` | 19:25:07Z | 19:28:05Z | 178 | yes |
| **2** | **git39 (audited)** | **`830315a`** | **19:25:09Z** | **19:28:12Z** | **183** | **yes** |
| 3 | git38 | `46256f9` | 19:25:11Z | 19:28:18Z | 187 | yes |
| 4 | git31 | `93a599c` | 19:25:15Z | 19:28:23Z | 188 | yes |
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

Derived wave numbers (all stdlib, this run). **Wave 2, 9 paired seats:** squash span 32 s
(19:25:07Z-19:25:39Z), gaps `[2, 2, 4, 2, 3, 2, 15, 2]` (median 2 s, mean 4.00 s); note span
75 s (19:28:05Z-19:29:20Z); lag **min 178, median 191, mean 194.9, max 221 s, strictly monotone
rising across all 9 seats**; 9.38 s per note against 4.00 s per squash, a **2.34x** divergence,
and **4.10x** against the full 15-commit cluster's 2.29 s per squash. **Wave 1, 10 paired
seats** (same method): squash span 30 s (19:10:08Z-19:10:38Z), gaps `[4, 2, 2, 2, 7, 2, 2, 3, 6]`
(median 2 s, mean 3.33 s); note span 46 s (19:12:57Z-19:13:43Z); lag min 169, median 185.5,
mean 182.7, max 190 s, **not monotone** (one 5 s dip at positions 5-6); 5.11 s per note against
3.33 s per squash, a **1.53x** divergence. Order: both waves' note orders equal their squash
orders exactly (wave 1 10/10, wave 2 9/9). Flush gap (last squash -> first note): wave 1 139 s,
wave 2 146 s. Wave 1's last note (19:13:43Z) to wave 2's first squash (19:25:07Z): 684 s.
Pooled across both waves (19 paired seats): lags
`169,174,176,178,183,185,185,186,187,187,187,188,188,190,191,194,196,216,221`, mean 188.47 s,
median 187 s — identical to git23's landed-study series at its 19:58:34Z freeze.

## Findings

**F1 — Identity and verbatim land are measured three ways (E7/E9/E10).** The landed sha
`830315a` is on `main` and an ancestor of HEAD (`git merge-base --is-ancestor 830315a HEAD`
exits 0; HEAD was `6f0e39b` at this freeze). It is a squash, not a merge: exactly one parent
(`8794594`, git24's wave-2 squash), and exactly one commit in all refs carries the row id — the
row's own branch head is not an ancestor. The decisive cell is the blob:
`830315a:studies/git39-wave206-landing-1212.md` and this clone's working file are the same
object `30597ed7` (`git hash-object` equal, `diff` IDENTICAL), so what landed is still here,
byte for byte, and still ancestors-descendant-verifiable. Author time equals committer time
(19:25:09Z), one file, +465/-0. Every squash in both waves carries a `-05:00` local stamp; the
whole wave table above is that conversion applied once, stated here so no cell repeats it.

**F2 — The READY witness survived under one hour, and the seat's own protocol is now measured
false (E5/E6/E10, Prior work 4/12).** The payload's READY line names `6eeaf26d` and argues it
"stays resolvable in a full-depth clone — the contrast this study's own finding 1 asks of the
next row: the subject's `d202b0b6` was rebased away, this one is not"
(`studies/git39-wave206-landing-1212.md:460-465`). At this freeze it does NOT resolve:
`git cat-file -t 6eeaf26d` fails in a full-depth clone (`is-shallow` = false) whose fsck holds
0 unreachable and 0 dangling objects — the sha is not merely dereferenced, it is collected. The
sibling replay froze at 20:03:39Z with the branch alive: 3 commits off `main`, READY commit
`ac95807`, follow-up `8a7ac4e` 81 s later, last commit 1008 s before the squash — and `24076de`,
git31's own READY sha that WAS resolvable at that instant, is absent here too. Branch survival
for the 19 wave rows: 8 of 19 at 20:03:39Z (sibling-measured), **0 of 19 at 21:03:39Z**
(git-measured); the only surviving branch for any row filed 2026-12-12 is the morning fill38
row `2f0b54a` (tip committer 11:31:42Z, UTC-stamped), and 122 of the 139 surviving
`origin/burst/` branches
are 2026-12-06 rows. The in-tree prune policy cannot be the deleter: `branch_prune.py` deletes
only ancestors of `main`, with `-d` only (`superleader/branch_prune.py:1-19,317-365`), and a
squash-rewritten row branch is never an ancestor — so the deletion path is remote-side and n/p
in this clone. Consequence: the seat's resolvable-READY-sha protocol has a measured retention
of **under one hour**, and every READY point measurement in this wave is now a bound. The
protocol needs a durable record (the head's sha + commit time carried into the LANDED note, or a
tag), not a push.

**F3 — The row was not first-try, and the two dated records disagree on WHICH commit was READY
(E5/E6).** Both records agree a follow-up commit exists after the READY-named head: the sibling
replay measured `8a7ac4e` ("tighten READY-line wording") 81 s after `ac95807`
(`studies/git31-wave216-landing-1212.md` post-READY follow-up table, freeze 20:03:39Z), and the
payload itself states "the one final amending commit only fills this sha in". `land_gate.decide`
holds a row on exactly this state — `'FIX after READY'`, `superleader/land_gate.py:134-137`,
"no FIX came after that READY" — so the row was unlandable between the follow-up and the
squash, and the lander's behaviour matches: it squashed at 19:25:09Z, 1008 s after the branch's
last measured commit and 1089 s after its READY commit (sibling clocks). What the two records
CANNOT settle is which commit the READY line's sha names: the payload names `6eeaf26d`, the
sibling replay names `ac95807`/`8a7ac4e`, neither resolves at this freeze, and the pre-final
file versions are not in the clone (n/p). The 1089/1272 s figures are therefore carried as
sibling-derived with the conflict stated, never as this row's own point. A FIX round is the
wave's normal case: 5 of the 8 branches the sibling replay could still read showed a commit
after their READY-sha commit.

**F4 — The wave-2 lag series is monotone at a third freeze; the probe read the board mid-flush
(wave table, Freeze times).** Wave 2 squashes at a median 2 s per row but posts its hub notes
at 9.38 s per row — 2.34x the squash rate of the 9 paired rows, 4.10x against the full
15-commit cluster — so the flush queue grows through the cluster and the lag climbs 178, 183,
187, 188, 191, 194, 196, 216, 221 s: strictly rising, +43 s end to end, with this audited row at
position 2 (183 s). Wave 1 posts at 5.11 s per row against 3.33 s per squash (1.53x), so its
queue does not build and its lag stays in a flat 169-190 s band (mean 182.7 s). Nothing here
says the lander slowed; both rates and both spans are measured, and the pooled 19-row series
reproduces git23's landed study (mean 188.47 s, median 187 s) exactly at an independent freeze
— the L02 check on the returned output, done. The 19:27:43Z probe sits inside the flush: every
wave-2 squash was complete 124 s before it, while all nine wave-2 hub notes postdate it by
22-97 s (this row's by 29 s). OPEN=0 per seat is a mid-flush reading — git had the content, the
hub had not yet flipped `done_at`.

**F5 — The span-difference identity holds on BOTH evening clusters (wave table).** Wave 2: note
span 75 s minus squash span 32 s = 43 s = lag(last) - lag(first) = 221 - 178. Wave 1: 46 - 30 =
16 s = 185 - 169. This is the relation the audited payload proved at n=17 in the previous wave
(60 s == 110 - 50, `studies/git39-wave206-landing-1212.md` §Wave position), now re-confirmed at
two more cluster depths (n=9, n=10) in the same evening. A lag band printed without both spans
is a seat-latency claim it cannot support; with both spans it is cadence arithmetic. Wave 1's
one 5 s dip (positions 5-6) is the mid-cluster blip the identity permits — it cannot widen the
band beyond the span difference because the extremes sit at the ends.

**F6 — Two of three fill19 briefs read git22's hub second as 19:13:33Z; the third record
mis-attributes git47's 19:13:24Z (wave table, Prior work 4/5).** This row's brief and git23's
landed study (`studies/git23-wave216-landing-1212.md:189`, freeze 19:58:34Z) both carry git22 =
19:13:33Z, and git23's table separately carries git47 = 19:13:24Z — no tie. git31's landed
study (`studies/git31-wave216-landing-1212.md:258`, freeze 20:03:39Z) reads git22's note as
19:13:24Z "tied" with git47's and builds a wave-1 order inversion on it. The adopted reading is
the 2-of-3 one: under it wave 1's note order equals its squash order 10/10 and git22's lag is
186 s (mean 182.7 s); under git31's reading git22's lag is 177 s (mean 181.8 s) with one
inversion. Neither reading moves F5's identity (16 s both ways), the wave-2 series, or any
ranked lesson below — but a wave-note that re-derives from git31's text inherits a hub second
that two other dated records contradict. A hub export settles it; until then the cell is
carried with both provenances and no interpolation.

**F7 — The payload's own brief-CHECK claim does not reproduce on its landed blob (E9).** The
audited study's CHECK section states `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git39-wave206-landing-1212.md` = 71 (`studies/git39-wave206-landing-1212.md:435-436`).
Re-measured at this freeze on the byte-identical landed blob `30597ed7`, the same command
returns **73**. The >=5 requirement is met either way, but the claim is stale by two
date-bearing lines, and the two lines cannot be individuated because the pre-final file version
is not in the clone (n/p) — the sibling convention of measuring the FINAL file and pasting that
value (git23's CHECK section) is what failed here. The payload's freshness claim DOES reproduce
exactly: `python3 tools/study_freshness_check.py studies/git39-wave206-landing-1212.md` exits 0
with `dated=19 oldest=2026-12-08 reference=2026-12-12`. A landed study's in-file numbers are
claims until re-run; this study re-runs its own (CHECK section below).

**F8 — Row service shrank 1892 s against the row this study audited, and it is still queueing
(stage table).** Service here is 7550 s (2h05m50s) against the wave206 subject's 9442 s
(2h37m22s) — 20% shorter — and against the seat's earlier 8747 s (wave191 subject) and 5022 s
(wave176 subject). The whole saving sits in the filed->work legs, not the landing legs:
filed->payload freeze is 73.6% of service here, freeze->squash 24.0%, squash->note 2.4%. The
landing machinery (1089-1272 s READY leg, 183 s flush tail) is queue-independent; the queue was
shorter. git23's landed study independently derived the same 7550 s for this row at its row
table — the figure is twice-derived, once here and once there.

## Ranked fleet lessons (scored; winner first = do first)

Weights, carried from this seat's series for comparability (truth of the gate leg, cadence
honesty, cost, no invented instants, layer safety):

| Criterion | Weight | What 5 means |
|---|---:|---|
| C1 Gate-leg resolvability | 0.30 | READY->LANDED is a subtraction, not a bound; the quoted head exists in refs |
| C2 Cadence honesty | 0.25 | Lag band printed with both spans and order agreement; never quoted as seat latency |
| C3 Cost and latency | 0.10 | One `git log` replay + brief hub list; no new service |
| C4 No invented instants | 0.20 | Tier-labelled; hub note seconds and absent rows refused, never filled |
| C5 Layer safety | 0.15 | Every number keyed by row id across audit layers, never by seat |

| Option | C1 (0.30) | C2 (0.25) | C3 (0.10) | C4 (0.20) | C5 (0.15) | Weighted total |
|---|---:|---:|---:|---:|---:|---:|
| A. Durable READY witness: the lander writes the builder head's sha + commit time into the LANDED note (or tags the head) in the squash pass, before any prune; red check first | 5 | 4 | 4 | 5 | 5 | **4.65** |
| B. Cross-check hub note seconds across the wave's briefs before publishing an order/lag reading (2-of-3 rule, hub export as tiebreak) | 2 | 5 | 5 | 5 | 4 | **3.95** |
| C. Re-run a landed payload's in-file CHECK lines before citing them (S01 discipline) | 2 | 4 | 5 | 5 | 3 | **3.55** |
| D. Two-span lag ledger beside every wave table (predicted band = span difference) | 1 | 5 | 5 | 4 | 3 | **3.30** |
| E (REJECTED). Quote the sibling-measured point as this row's READY latency | 1 | 2 | 5 | 1 | 2 | **1.80** |

Rationale: A is the only option that closes F2 — the fault is now measured (a protocol that
claimed durability and lasted under an hour), so per S07 it needs a red check, not another
sentence. B closes F6's class of error at zero code cost. C closes F7 at zero code cost. D is
honest and replayable but leaves the gate leg a bound. E is refuted by F2/F3: it launders
another row's branch reading into this row's claim, and both named shas are already gone.

**Winner: rule A (4.65).** DO THIS FIRST: as its own builder row (no code in this study row),
have the burst lander record, in the LANDED note it posts, the squashed branch head's sha and
committer time (or create a tag at squash time) — a red test first on READY-leg resolvability
for a synthetic landed payload whose READY sha is absent (fixtures `6eeaf26d` and `24076de`,
both unreachable at this freeze), green when the check labels the leg NIC and emits the recovery
action. Rule B is the brief-writer's half and needs no code: replay the hub second list across
the wave's submitted briefs before allocating. Rule C is the auditor's half: re-run, then cite.
Rule D rides along with any wave note.

## Sources

Age classes per the brief: tool/data sources within 60 days of 2026-12-12; method sources within
2 years; proven arithmetic flagged in prose and excluded from the count. Reference date: the
`Study date:` line above (2026-12-12).

- S1 (tool): this row's fill19 brief — 2026-12-12 — the 19-row allocation, both wave windows
  (19:12:57Z-19:13:43Z, 19:28:05Z-19:29:20Z), the 19:27:43Z probe and the 19 per-seat LANDED
  note seconds used as the hub clock — the row's own brief text.
- S2 (tool): the audited payload `studies/git39-wave206-landing-1212.md`, landed blob
  `30597ed70f0a36b951d6ed501238d41e395ca0a9` at `830315a` — 2026-12-12 — the subject's own
  freeze 18:55:00Z, its READY line sha `6eeaf26d`, its CHECK claims (71 / dated=19) and its
  subject's 9442 s service.
- S3 (tool): this run's git replay — 2026-12-12, reads frozen 2026-12-12T21:03:39Z-21:27:39Z at
  HEAD `6f0e39b` — the squash, its parent, the blob identity, every absence (`git cat-file`,
  fsck), the branch census and both cluster replays; every git-measured number in this file.
- S4 (tool): the 24 sibling evening squashes `0cb2b2e`, `22f5a1d`, `474470d`, `cca7aaf`,
  `29fded9`, `06e42b8`, `463ffa0`, `2509cec`, `e5aae85`, `029d793` (wave 1) and `8794594`,
  `46256f9`, `93a599c`, `3542865`, `b4aa260`, `b440e44`, `d90e916`, `e3e8f9f`, `01e6b5f`,
  `5abdd49`, `b36cf91`, `889e9b1`, `5a2354c`, `3a45066` (wave 2), read this session —
  2026-12-12 — cluster membership, spans, gaps and order.
- S5 (tool): `studies/git31-wave216-landing-1212.md` (git31, landed as `93a599c`) —
  2026-12-12, its freeze 20:03:39Z — the 8-of-19 branch survival, this row's branch commits
  `ac95807` / `8a7ac4e`, the wave-2 lag series, and the 19:13:24Z reading F6 adjudicates.
- S6 (tool): `studies/git23-wave216-landing-1212.md` (git23, landed as `f3f9d4b`) —
  2026-12-12, its freeze 19:58:34Z — the pooled 19-lag series (mean 188.47 s, median 187 s),
  git22 = 19:13:33Z, and an independent 7550 s service figure for this audited row.
- S7 (tool): `studies/git39-wave191-landing-1212.md` — 2026-12-12 — the subject's 8747 s
  service and its READY bound `(156, 1289) s`.
- S8 (tool): `studies/git39-wave176-landing-1212.md` — 2026-12-12 — the subject's 5022 s
  service and its not-computable READY leg.
- S9 (method): `superleader/land_gate.py:110-160,134-137` — read at freeze 2026-12-12, code
  last touched 2026-12-09 — the `decide()` gate and its `'FIX after READY'` hold.
- S10 (method): `burst/supervisor.py:102-106` — read at freeze 2026-12-12 — `notes_of`
  dropping the event `at`, the censor on READY point measurements.
- S11 (method): `superleader/branch_prune.py:1-19,317-365` — read at freeze 2026-12-12 — the
  ancestor-only, `-d`-only prune policy F2 shows cannot have deleted the wave branches.
- S12 (tool): `tests/test_fill23_claim_to_land_1210.py:147-148,196-199` — 2026-12-10 /
  2026-12-11 file dates — the row-id first-12-digits YYMMDDHHMMSS UTC decode behind E1.
- S13 (tool): `tools/study_freshness_check.py:4-8,30,73-77,191-207` — 2026-12-12 — the 60-day
  / 2-year age classes and the CLI this study is graded and checked with.
- S14 (tool): `studies/ready-to-landed-latency-1210.md` — 2026-12-10 — the standing
  lag-is-cadence lesson this evening re-confirms at two depths.
- S15 (tool): `studies/zero-seat-recovery-1210.md` — 2026-12-10 — the seat-zero cycle context
  for the fill19 goal, kept out of the subject's evidence.
- S16 (tool): the surviving-ref census — 2026-12-12 — 139 `origin/burst/` branches, newest tip
  `2f0b54a` (committer 11:31:42Z), 122 of them rows filed 2026-12-06, exactly one for a row
  filed 2026-12-12 — F2's retention contrast.

Dated sources inside their class: S1-S16 = 16. Interval, span, gap, median, mean, share and
rate arithmetic over the dated git + brief clocks above is proven math, flagged here and
excluded from that count. No claim above rests on an invented stamp: claim/SEEN instants, the
READY note's own second, the six unnamed seats' LANDED notes, and the two conflicting
date-carrying lines of the payload's pre-final version are n/p and never interpolated.

## Foundational methods (not counted in the dated tally above)

- Proven math, any age: with two order-isomorphic time series, the difference of the first and
  last lags equals the difference of the two spans; a mid-wave non-monotone lag can widen the
  band only inside the span difference when the extremes sit at the ends. Definition, not a
  dated claim.
- The 2-of-3 adjudication rule: where dated records disagree on one hub second, carry the
  reading two independent records share, print the dissent, and let a hub export be the
  tiebreak — never average, never pick by recency.
- Units discipline: a lag band is printed with its n, its clock pair and both spans; extending
  it to unnamed cluster rows would be a scope error.

## Risks / what would refute this study

- If a hub export publishes this row's claim/SEEN/READY/FIX post instants and resolves the
  `6eeaf26d` vs `ac95807` conflict, F3's sibling-derived 1089/1272 s figures could be replaced
  by this row's own point (or refuted); the git legs and the 183 s cadence leg stand either
  way.
- If the wave-row branches are recovered from the remote before its next gc, `6eeaf26d` and
  `ac95807` could resolve and F2's "under one hour" becomes a lower bound on retention, not the
  retention itself; 0-of-19 at this freeze stays as measured.
- If the remote-side branch deletion is proven to be `branch_prune` running with force flags
  the in-tree policy disclaims, F2's "the in-tree policy cannot be the deleter" needs
  restating; the measurement (0 of 19) stands.
- If git31's 19:13:24Z reading came from a LATER hub correction rather than a mis-attribution,
  F6's adjudication flips and wave 1 carries one order inversion; both readings are carried
  above so the flip costs nothing.
- If a sibling row lands this slug first (stand-down), this file is the stand-down loser and
  writes nothing more; measured absent at build start (2026-12-12T21:03:39Z) and at this freeze.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave216-landing-1212.md`
  -> **74** (>= 5, Done-when 1; measured on the committed content in the follow-up commit, the
  git23 convention: the pasted value is the final file's).
- Audited-payload reproduction (measured 2026-12-12T21:03:39Z this session on the landed blob):
  same CHECK command on `studies/git39-wave206-landing-1212.md` -> **73** against the payload's
  claimed 71 (F7); `python3 tools/study_freshness_check.py
  studies/git39-wave206-landing-1212.md` -> exit 0, `dated=19 oldest=2026-12-08
  reference=2026-12-12`, reproducing the payload's claim exactly.
- Full suite: `python3 -m pytest -q` -> **`5093 passed, 4 skipped, 312 xfailed in 101.97s
  (0:01:41)`** (exit 0, captured explicitly; builder run this session, verbatim last line). This
  row adds one markdown file and changes no code, no test and no module; no test in the suite
  globs `studies/`.
- `git status` -> only this one studies file added by this row (the pre-existing harness
  `opencode.json` edit untouched, per the Scope note).
- Derived-number audit (stdlib, recomputed at this freeze): squash->note 183 s; service 7550 s;
  filed->freeze 5558 s; freeze->squash 1809 s; READY->follow-up 81 s; follow-up->squash 1008 s;
  READY->squash 1089 s; READY->note 1272 s; wave-2 lag series
  178,183,187,188,191,194,196,216,221 s (mean 194.9, strictly rising); wave-1 lag series
  169,174,176,188,190,185,186,187,187,185 s (mean 182.7); identities 43 = 75-32 and 16 = 46-30;
  pooled mean 188.47 s, median 187 s. All match the tables above.

## READY note (for row t_26121219302995ee18)

READY: branch `burst/t_26121219302995ee18`, sha `88c771419c9b512c3cbd3ee56ce4980e46ec6d7f` = the
first commit carrying this file complete (the seat's wave35/wave175/wave191/wave206 precedent:
the line and the sha it names are never the same object, so the measured CHECK numbers land in
this follow-up commit). Only `studies/git39-wave216-landing-1212.md` added by this row. CHECK
output: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git39-wave216-landing-1212.md` = **74** (>= 5); freshness `python3
tools/study_freshness_check.py studies/git39-wave216-landing-1212.md` exit 0, `dated=23
oldest=2026-12-06 reference=2026-12-12`, no STALE line; full suite `python3 -m pytest -q` last
line **`5093 passed, 4 skipped, 312 xfailed in 101.97s (0:01:41)`** (exit 0, captured
explicitly).