git40 wave204 landing, 16:43:02Z wave: the first flip of a 21-row two-wave drain — its 186 s relay is the cohort maximum, the landed artefact's READY block carries a placeholder sha, and the same seat audits its own audit a third time

Study date: 2026-12-12
Seat: git40 · This row: t_2612121700565062f1 (SL-GOAL fill10, cycle204 replacements)
· Slug: `git40-wave204-landing-1212`
Audited row: t_261212143701a02051 (SL-GOAL fill12, cycle191) — landed
`studies/git40-wave191-landing-1212.md` as commit
`df2eadbba92d0bc1550e8b1022981b7882514a21`, board done_at
2026-12-12T16:43:02Z (the first flip of the wave window).

FILES: studies/git40-wave204-landing-1212.md (new; this file only)

Scope and stand-down (Done-when 0): `studies/git40-wave204-landing-1212.md`
was absent at build start on 2026-12-12 (`ls studies/git40-wave204*` exits 2;
`git log --all --oneline -- studies/git40-wave204-landing-1212.md` empty;
`git log --all --oneline --grep=wave204` empty), so no sibling row landed this
slug first and nothing is stood down. This row changes only its one allocated
file; the worktree's `opencode.json` modification was already present before
the first edit (harness seat configuration) and is not staged, not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
measured 2026-12-12; the same absence is recorded in-tree at
`tests/test_fill12_cohort_completion_1210.py`, last commit `901f854`
2026-12-11), so per in-tree precedent
(`studies/git12-wave208-landing-1212.md:16-21`) the note ships inside the
deliverable:

- ASKS: audit git40's own wave204 landing — audited row
  t_261212143701a02051's chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency (or an honest bound), first-try vs FIX-rounds,
  then >=5 dated sources and a ranked fleet lesson, winner first. The LANDED
  sha is verified from git, never assumed from a note. Deliverable is one new
  file, `studies/git40-wave204-landing-1212.md`.
- BEST: extend the two-clock method of git40's landed wave191 study
  (`studies/git40-wave191-landing-1212.md:113-185`) to the next wave, adding
  what only wave204 shows: (1) the 21-row two-wave census (9 commits 16:39-
  16:41Z, 12 commits 16:55-16:56Z) against 10 relayed hub notes — the
  three-denominator problem in a new shape; (2) the READY leg bounded
  mechanically from a surviving sibling branch tip quoted in
  `studies/git39-wave191-landing-1212.md:189` instead of refused as n/p; (3)
  the seat-zero cycle decomposed exactly (494 + 63 + 7561 = 8118 s), the
  identity method taken from `studies/git12-wave208-landing-1212.md:216-217`;
  (4) the landed artefact's own READY/CHECK block re-run against its named
  commands, grading done-when 3 on evidence.
- DATA: git-measured this session on 2026-12-12 at freeze HEAD `030eacf`
  (committer 2026-12-12T18:11:18Z): audited commit `df2eadb` at 16:39:56Z
  (1 file / 449 insertions), parent `17437a3` (KIT-REACH-BURST, 16:08:00Z),
  child `1fabdee` (git27, 16:40:02Z), ancestor of HEAD, blob
  `7ee96e1` identical to HEAD's, `git diff df2eadb HEAD` for that path 0 bytes;
  chunk census 21 commits over 21 seats (9 wave-1, 12 wave-2), the three
  SL-PLAN rows among them; hub LANDED notes relaid by the brief for 10 of the
  21 (8 wave-1, 2 wave-2); probe 16:57:51Z OPEN=0 at the ten seats; this
  refill row filed 17:00:56Z. All brief times are tier B, dated in Sources.
  Claim/SEEN/READY instants, the hub READY sha and any FIX text appear in no
  carrier read, so every leg touching them is reported absent or bounded, and
  the READY leg is bounded from a third-party sibling sha whose object is
  absent here. Deltas are stdlib `datetime` subtraction computed 2026-12-12.
- PLAN: (1) stand-down check (done above); (2) census the two chunks and the
  21 relayed-vs-unrelayed notes apart; (3) evidence table with one clock and
  one tier per stamp; (4) squash-equivalence verification; (5) READY->LANDED
  bounded, never invented; (6) first-try verdict as labelled inference;
  (7) findings F1-F7; (8) ranked fleet lessons with weights stated first;
  (9) checker sub-agent runs the brief CHECK, the freshness tool and the full
  pytest, and its output is pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + landed sha) with freeze
  times stated; >=5 dated sources inside thresholds (freshness tool exits 0);
  ranked conclusion, winner first; `git status` shows only this studies file
  added by this row; full `python3 -m pytest -q` green with its last line on
  the RESULT line. Stand-down checked above.

## Question

Did git40's fill12 study land cleanly in the 16:43Z wave1 — one file, one
commit, same tree as HEAD — and what does its position in a two-wave, 21-row
drain say that a LANDED note alone cannot? The brief relays done_at
16:43:02Z, the earliest of the wave, so the audit asks: is "first flip" a
speed property or only a hub-order property, how long was the READY->LANDED
leg, was this first-try, how much of the seat's zero-cycle is the row's own
service, and why is the LANDED sha readable from git while the artefact's own
READY block is not?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed audited study itself,
   `studies/git40-wave191-landing-1212.md` (449 newline-terminated lines, 449
   insertions, fill12, cycle191; landed as `df2eadb`): two-clock method
   `:113-185`, wave table `:187-239`, first-try wording `:224-231`, its own
   in-file READY paragraph `:434-449`, its CHECK section `:412-428`. Its inner
   layer is wave191 (14:27Z), not this landing; its READY names no sha, which
   is the basis of F2 here. Its two re-measurable CHECK parts were re-run this
   session and are reported in the CHECK section.
2. `studies/git12-wave208-landing-1212.md` (git12, 2026-12-12) — the seat-zero
   cycle identity `529 + 83 + 21927 = 22539 s` `:216-217`, the same audit
   shape at the next cycle, and the finding that a landed artefact's READY
   block can carry numbers its named commands do not reproduce `:293-303`.
   Reused for the identity and for grading done-when 3 on evidence.
3. `studies/git39-wave191-landing-1212.md:189,277` — quotes the sibling branch
   tip `4b9254dc66ba8a6c2cd06e03eba6dae3715f45ac` on
   `burst/t_261212143701a02051`, committer 2026-12-12T16:24:23Z, not an
   ancestor of that study's HEAD. This is the only carrier in this clone that
   bounds the audited row's READY leg; it is a third-party measurement, not a
   hub note, and its object is absent here (F3).
4. Code re-read 2026-12-12 at freeze HEAD: `land_gate.decide` still requires
   the newest READY + sha prefix-match + SEEN before READY + no later FIX and
   never inspects the note's CHECK text (`superleader/land_gate.py:110-159`,
   last commit `2bc5454` 2026-12-09); the supervisor still salvages, runs
   `pytest -q`, then posts `SEEN: pytest on the branch: <tail>` and
   `READY <branch> <sha12>` (`burst/supervisor.py:515-537`, last commit
   `d5cdeba` 2026-12-12); `notes_of` still keeps only `{by, note}` and drops
   `at` (`burst/supervisor.py:102-105`). The instrument gap behind F4 is
   unchanged at this HEAD.
5. `tools/study_freshness_check.py:4-8,60-140` — dated-source classes (tool
   60 days, method 2 years, dates outside the Sources heading are skipped);
   thresholds applied in Sources below (last commit `1a4a4c6` 2026-12-10).
6. fill10 brief (this row t_2612121700565062f1, git40 allocation): audited row
   done 16:43:02Z, two wave windows 16:43:02Z-16:43:25Z and
   16:58:30Z-16:59:10Z, 21 git rows landed / ten seats zeroed, probe
   16:57:51Z OPEN=0, other-open-rows state, scoped landed >=882 — read
   2026-12-12, quoted as tier B.

## Method (clocks labelled; absence reported, never filled)

Per stamp position, one clock and one tier is recorded: `commit_at` (committer
UTC from `git show`, G), `landed_at` (hub LANDED note relaid by the brief, B),
`filed_at` (decoded from the row id's `t_YYMMDDHHMMSS` prefix, D — minting is
hub-side, so D is a labelled inference no finding rests on alone), a
third-party sibling quote of a branch-tip committer time (Q, a dated source
outside the hub), and gate-coded existence (G-code: `land_gate.decide` proves
a SEEN and a READY existed before the squash, without giving their instants).
Claim/SEEN/READY instants, the hub READY sha and any FIX text appear in no
carrier read (grep 2026-12-12: the audited row id occurs in-tree only in
`studies/git40-wave191-landing-1212.md` and `studies/git39-wave191-landing-1212.md`),
so every leg touching them is reported absent or bounded. Deltas are stdlib
datetime subtraction computed 2026-12-12.

## Freeze times (stated once, used everywhere below)

- Git chunk freeze: wave1 commits 2026-12-12T16:39:56Z-16:40:43Z (47 s, 9
  commits); wave2 commits 2026-12-12T16:55:00Z-16:56:19Z (79 s, 12 commits).
- Hub done windows (tier B, relaid by the fill10 brief): wave1
  16:43:02Z-16:43:25Z (23 s); wave2 16:58:30Z-16:59:10Z (relayed notes
  16:58:37Z-16:59:04Z).
- Leader probe (B): 16:57:51Z, OPEN=0 at the ten zeroed seats.
- This refill row filed (D): 17:00:56Z.
- Repo freeze: HEAD `030eacf` committer 2026-12-12T18:11:18Z; this study's git
  reads were taken 2026-12-12T18:16Z-18:52Z, the final CHECK run at 18:52Z.
- Two clocks stay apart throughout: committer UTC (`git show %cI`, label G)
  and hub-note UTC (brief-relaid, label B). Row-id filing times (the
  `t_YYMMDDHHMMSS` decode) are label D, a labelled inference subordinate to
  both. A sibling-quoted branch-tip time is label Q.

## Evidence table (computed 2026-12-12; freeze HEAD 030eacf, 18:11:18Z)

Audited row t_261212143701a02051 (seat git40) — its own landing layer:

| # | Stamp | Time (UTC, 2026-12-12) | Clock/tier | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 14:37:01Z | derived (D) | id `t_261212143701a02051` (`261212143701` digits) |
| 2 | Claim / SEEN notes for this row | no second in brief or tree (absent, NIC) | hub note | grep 2026-12-12: row id in-tree only in the audited file and the git39 sibling |
| 3 | READY note (in-file, no instant, no sha): branch `burst/t_261212143701a02051`, commit `<filled after commit>` | no clock, no sha (NIC) | builder note in tree | audited file `:434-449`; `git branch -a` and `git for-each-ref` hold no such ref (0 matches, measured) |
| 4 | READY branch tip `4b9254dc66ba8a6c2cd06e03eba6dae3715f45ac` (adds the audited slug, not an ancestor of any HEAD read) | 16:24:23Z | third-party quote (Q) | `studies/git39-wave191-landing-1212.md:189,277`; object absent here (`git cat-file -t` fatal) |
| 5 | Commit `df2eadbba92d0bc1550e8b1022981b7882514a21`, msg `SL-GOAL study git40-wave191-landing-1212 [fill12] (burst agent git40, row t_261212143701a02051)` | 16:39:56Z | committer (G) | `git show df2eadb` 2026-12-12 (`2026-12-12T10:39:56-05:00`) |
| 6 | LANDED note, done_at 16:43:02Z (burst_lander text relaid by brief) | 16:43:02Z | hub note (B) | fill10 brief, git40 allocation |
| 7 | Leader probe: OPEN=0 at the ten seats | 16:57:51Z | hub probe (B) | fill10 brief, Intent |
| 8 | This refill row t_2612121700565062f1 filed (id-stamped) | 17:00:56Z | derived (D) | this row's id; deltas vs B/G clocks |

Gate-coded existence (G-code, not an instant): `land_gate.decide` lands only a
newest READY with a SEEN before it and no later FIX
(`superleader/land_gate.py:110-159`), so a SEEN and a READY existed before the
squash even though their seconds are absent here.

Squash-equivalence verification (2026-12-12, this session — the brief's
"verify yourself", not the lander's word):

| Check | Result |
|---|---|
| `git show --stat df2eadb` | 1 file, 449 insertions: `studies/git40-wave191-landing-1212.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `df2eadb` (16:39:56Z) |
| `git log --all --grep=t_261212143701a02051` | exactly one commit: `df2eadb` |
| `git diff df2eadb HEAD -- <that path>` | empty (0 bytes) — landed tree == HEAD tree for the file |
| Blob at landed vs HEAD | same object `7ee96e12068420e4a941bdb76f61f73532ebf6fb` |
| Ancestor of HEAD | yes (`git merge-base --is-ancestor`) |
| Parent / child | parent `17437a3` (KIT-REACH-BURST, 16:08:00Z); child `1fabdee` (git27, 16:40:02Z) — a link in one linear chain |
| READY branch object | `git branch -a` and `git for-each-ref` have no `burst/t_261212143701a02051` (absent in clone, measured 2026-12-12); no READY-tree diff possible here |
| READY-named commit | none in-file (`<filled after commit>`); the sibling-quoted tip `4b9254dc` is not an object: `git cat-file -t` fatal |
| Pin test for the subject file | none: no `tests/` file references the path (grep 2026-12-12) |

The in-file READY paragraph names no commit at all: `commit <filled after
commit>`. The landed sha is `df2eadb` with 449 insertions. Whether the hub
READY carried the post-fill sha is not readable here — report the
placeholder, not a gate verdict.

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing (14:37:01Z) -> commit (16:39:56Z) | 7375 s (2h02m55s) | D->G | measured, labelled derived (row 1) |
| commit -> LANDED (16:43:02Z) | **186 s (3m06s)** | G->B | measured, tiers labelled |
| READY -> LANDED | ABSENT (no READY instant) | note->note | **unmeasured; bounded 186 s < x <= 1119 s** (rows 4,6) |
| READY tip quote -> commit | 933 s (15m33s) | Q->G | measured, third-party quote (row 4) |
| derived filing -> LANDED | 7561 s (2h06m01s) | D->B | measured, labelled derived |
| LANDED -> probe | 889 s (14m49s) | B->B | measured |
| probe -> this row filed | 185 s (3m05s) | B->D | measured |
| LANDED -> this row filed | 1074 s (17m54s) | B->D | measured |

The READY bound: publishing a READY requires the row's work to exist on its
branch, and the row's branch tip is quoted at 16:24:23Z (Q), so the READY
falls after that and before the squash it landed with (16:39:56Z);
conditional on that ordering READY->LANDED is strictly between 186 s and
1119 s. A point value would be invented; the visible relay (186 s) is 2.5% of
the row's 7561 s service, so the bound is the honest form.

## Wave position — three denominators kept apart (measured 2026-12-12)

| Fact | Value |
|---|---|
| Chunk census (`git log --first-parent`, both landing windows) | **21 commits**, 16:39:56Z-16:40:43Z (47 s, wave1, 9) and 16:55:00Z-16:56:19Z (79 s, wave2, 12), one linear first-parent chain per wave |
| Distinct seats in the 21 | **21** (no seat twice) |
| Relayed hub notes in the brief | **10 rows** (8 wave1, 2 wave2) |
| Seats zeroed (probe OPEN=0) | **10** |
| Chunk members without a relayed hub note | 11 rows, wave1 `f6e0620` (git8) plus the whole wave2 except git32/git43 — present in the chain, absent from the allocation table (tier NIC) |
| Non-study kit rows inside the pass | git27 `1fabdee`, git16 `f494128`, git22 `316dfb1` (three SL-PLAN round-37 planner rows) |
| Git40, chunk rank | **1/21** (first parent link of wave1; parent `17437a3`, child `1fabdee`) |
| Git40, relayed rank | **1/10 in hub-note order** — the first flip, 16:43:02Z |
| Git40 commit->note lag | **186 s, the cohort maximum** (n=10; range 162-198 s, median 178.5 s, mean 179.00 s) |
| Wave1 vs wave2 lag | wave1 offsets 162-186 s (median 178.5, mean 177.125); wave2 175 and 198 — the drain is not one process |
| Note span relation | wave1: commit span 47 s -> note span 23 s (**-24 s compression**, 8 relayed notes only); wave2: 79 s -> 27 s (**-52 s**, 2 relayed notes only) |
| Gap between the two waves | 857 s (14m17s) from wave1's last commit (16:40:43Z) to wave2's first (16:55:00Z) |
| Oldest filing vs landing | git21 filed 11:38:03Z, committed 16:55:36Z (19053 s = 5h17m33s), no relayed note — not the first flip; the oldest relayed row, git45 (11:49:32Z), landed 16:43:13Z (4th of wave1) |

Cohort table (commits measured G; done times brief B; filings derived D; rows
without a relayed note carry their commit only):

| # | Seat | Sha | Row id | Filed (D) | Commit (G) | Done (B) | Lag |
|---|---|---|---|---|---|---|---|
| 1 | git40 | `df2eadb` | t_261212143701a02051 | 14:37:01Z | 16:39:56Z | 16:43:02Z | 186 s |
| 2 | git27 | `1fabdee` | t_26121215153550ad7f | 15:15:35Z | 16:40:02Z | 16:43:05Z | 183 s |
| 3 | git25 | `5f65f5e` | t_261212134756c3c597 | 13:47:56Z | 16:40:07Z | 16:43:10Z | 183 s |
| 4 | git45 | `5fd686b` | t_261212114932166abf | 11:49:32Z | 16:40:11Z | 16:43:13Z | 182 s |
| 5 | git8 | `f6e0620` | t_2612121347508948c4 | 13:47:50Z | 16:40:15Z | — (no note) | — |
| 6 | git36 | `107fea8` | t_26121214365657b6d9 | 14:36:56Z | 16:40:23Z | 16:43:18Z | 175 s |
| 7 | git49 | `3d8805f` | t_2612121149397dec65 | 11:49:39Z | 16:40:27Z | 16:43:21Z | 174 s |
| 8 | git48 | `dd7d5ec` | t_2612121437031b0af4 | 14:37:03Z | 16:40:31Z | 16:43:23Z | 172 s |
| 9 | git46 | `d33d7e1` | t_261212145103d4f533 | 14:51:03Z | 16:40:43Z | 16:43:25Z | 162 s |
| 10 | git11 | `625406c` | t_26121214365018a8d9 | 14:36:50Z | 16:55:00Z | — (no note) | — |
| 11 | git15 | `c819423` | t_261212122248f710d1 | 12:22:48Z | 16:55:13Z | — (no note) | — |
| 12 | git32 | `cee463e` | t_2612121348019393a8 | 13:48:01Z | 16:55:19Z | 16:58:37Z | 198 s |
| 13 | git19 | `6eefd2d` | t_261212145100a08b5d | 14:51:00Z | 16:55:24Z | — (no note) | — |
| 14 | git21 | `a243bd9` | t_261212113803e0c9ae | 11:38:03Z | 16:55:36Z | — (no note) | — |
| 15 | git6 | `bc0c48d` | t_261212120209babea2 | 12:02:09Z | 16:55:43Z | — (no note) | — |
| 16 | git1 | `45bd242` | t_261212143645f4eadb | 14:36:45Z | 16:55:49Z | — (no note) | — |
| 17 | git16 | `f494128` | t_261212151535750a40 | 15:15:35Z | 16:55:56Z | — (no note) | — |
| 18 | git20 | `00bf1f2` | t_2612121436534127a1 | 14:36:53Z | 16:56:03Z | — (no note) | — |
| 19 | git43 | `276d5b2` | t_26121213480875c30c | 13:48:08Z | 16:56:09Z | 16:59:04Z | 175 s |
| 20 | git22 | `316dfb1` | t_26121215153597d9c9 | 15:15:35Z | 16:56:14Z | — (no note) | — |
| 21 | git9 | `447b106` | t_261212143648fe4513 | 14:36:48Z | 16:56:19Z | — (no note) | — |

Filings split into a morning batch (11:38-11:49Z: git21, git45, git49), a
midday batch (12:02-12:22Z: git6, git15) and an afternoon batch (13:47-15:15Z:
eleven rows). Among the ten relayed rows the first flip is an afternoon row;
the oldest morning rows are mid-pack (git45 4th) or unrelayed (git21, wave2).

First-try verdict: **first-try-visible, not first-try-proven (labelled
inference).** The fill10 brief names no FIX round for this audited row; the
path log and row-grep above show exactly one commit for
`t_261212143701a02051`, so no re-attempt exists in-tree. A hub-side FIX before
the squash cannot be excluded from this clone, so "no FIX" is an evidence
statement, not a hub fact. The landed file's own CHECK (`:412-428`) ships
`PENDING` lines, so the artefact is not self-evidence; its two re-measurable
parts were re-run this session and are reported in the CHECK section.

Other open rows at this freeze (brief tier B, cited as state at the stated
freeze, not measured): READY rows still pending may land any cycle; BURST rows
mirror-404 claimed-stuck — wait for BRIEF-MIRROR; HELP7-released rows: 7 todo
unclaimed (pickup pending ~3h) — evidence only; scoped landed >=882
(cycle204).

## Seat-zero cycle (exact identity, measured 2026-12-12)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| this seat's previous LANDED (row t_2612121149286e3089, its wave175 study) | 14:27:44Z | — | B (carried by the audited payload `:205`) |
| idle at the previous probe | 14:27:44Z -> 14:35:58Z | 494 s (8m14s) | B+B |
| refill reaction | 14:35:58Z -> 14:37:01Z | 63 s (1m03s) | B+D |
| row service (this audited row) | 14:37:01Z -> 16:43:02Z | **7561 s (2h06m01s)** | D |
| probe -> this refill row filed | 16:57:51Z -> 17:00:56Z | 185 s (3m05s) | B+D |
| **cycle 494 + 63 + 7561** | 14:27:44Z -> 16:43:02Z | **8118 s (2h15m18s)** | exact identity |

Inside the 7561 s of service, 7375 s (97.54%) precede any commit this clone
holds and 186 s (2.46%) is the visible relay. The 185 s refill reaction is
2.28% of the cycle. The fast legs (refill, relay) are already sub-minute to
three-minute; the seat-zero problem is not there.

## Findings

F1. **Four denominators, not one: 21 commits, 21 seats, 10 relayed notes, 10
zeroed seats.** The first-parent census of the two windows shows 21 commits
over 21 distinct seats, of which the brief relays a done time for 10 — the
ten seats the probe found at OPEN=0. Eleven landings (wave1's git8 `f6e0620`
and wave2's nine rows except git32/git43) sit in the chain with no relayed
note, so a census that quotes one bare number silently drops them. The pass
also carries three SL-PLAN planner rows (git27, git16, git22), which is why
"21 git rows" is not "21 studies" and not "10 seats".

F2. **The in-file READY block carries no sha, and it is not a trustworthy
carrier — but worse: it carries a placeholder.** The audited row's READY
paragraph names branch `burst/t_261212143701a02051` and the literal token
`commit <filled after commit>`; its CHECK section ships three `PENDING`
lines. In this clone the branch does not exist, the sibling-quoted tip
`4b9254dc` is not an object, and the landed object is `df2eadb` (449
insertions). A note-only audit would cite a sha no machine can resolve and
would report done-when 3 as met when the file's own record of it is unfilled.
The LANDED sha must be read from git; the artefact's READY block is the claim
being audited, not evidence for it.

F3. **READY->LANDED is now bounded mechanically, not refused — 186 s < x <=
1119 s.** The only in-clone carrier of a pre-squash clock for this row is a
third-party sibling quote of the branch tip at 16:24:23Z (Q,
`studies/git39-wave191-landing-1212.md:189`), and the supervisor's route puts
the READY after the branch's commits and before the squash
(`burst/supervisor.py:515-537`). So the READY falls inside (16:24:23Z,
16:39:56Z] and its latency to LANDED inside (186, 1119] s. The hub READY sha
itself is published nowhere readable (F4), so this is the tightest honest
form: an improvement on wave191's 167 s < x < 9496 s, still not a point.

F4. **The READY leg's instrument gap is unchanged, and the third-party quote
is the only bridge.** `land_gate.decide` proves a SEEN and a READY existed
before the squash, but their instants and the hub READY sha are in no carrier
read, and the defect is unchanged at this HEAD: `notes_of` drops `at`
(`burst/supervisor.py:102-105`, last commit `d5cdeba` 2026-12-12) and the
landed READY text is written by the agent, not by the supervisor's
`READY <branch> <sha12>` note (`burst/supervisor.py:536-537`). What the hub
holds is not what the tree holds; the tree holds a placeholder.

F5. **First-try-visible; no FIX named for this row.** No FIX round for
`t_261212143701a02051` appears in the brief allocation or the clone, and the
row-grep shows a single commit (evidence table). The in-file CHECK ships
`PENDING` lines, so the only self-evidence is the re-measurable pair, re-run
this session. The verdict is absence-of-FIX evidence — weaker than a stamped
hub READY, which is the gap F3/F4 record.

F6. **"First flip" is hub order, not speed: git40 carries the cohort's
largest lag in a two-wave drain.** git40 has the earliest commit (16:39:56Z)
and the earliest relayed note (16:43:02Z), but its 186 s commit->note lag is
the maximum of the ten relayed rows (range 162-198 s, median 178.5 s, mean
179.00 s). Wave1 compresses a 47 s commit span into a 23 s note span and
wave2 a 79 s span into 27 s, so flip order tracks commit order under a
roughly fixed relay, not row quality or builder speed; a leader who reads the
first flip as "fastest" misranks the wave. The 857 s gap between the waves
says the lander drained a standing READY queue twice, not that it filled ten
fresh seats in one pass.

F7. **The wave is not FIFO, and the seat-zero cycle is 93.14% row service.**
Filings span 11:38:03Z-15:15:35Z and the relayed first flip is a 14:37Z row;
the oldest relayed row (git45, 11:49:32Z) lands 4th and the oldest row
overall (git21, 11:38:03Z) is wave2 and unrelayed. Meanwhile git40's own
cycle decomposes exactly: 494 s idle + 63 s refill + 7561 s service = 8118 s,
and 7375 s of that service precede any commit. Ordering inside the squash is
commit/queue order, not filing age, so the rows that waited longest are not
the rows that flip first, and the 93% is the part no lander setting moves.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from git40's landed wave191 study so scores stay comparable
across this seat's waves): latency cut 0.35, cost/risk 0.25, measurability
0.20, board load 0.15. Scores 1-5, justified by F1-F7.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Carry the READY branch tip's sha and time in the LANDED note, or publish the ref until the squash is verified**: one extra stamped line in the lander's note turns the READY leg from unmeasurable-or-third-party into measured, and it is the only instrument that separates the 7375 s of pre-commit queue from the 186 s relay (F3, F4). Costs one note field; the branch tip `4b9254dc` already exists at LANDED time and is lost today because no ref survives | 5 | 5 | 5 | 4 | **4.35** |
| 2 | **Census the squash chunks before counting the wave, and state every denominator**: one `git log --first-parent` pass over both windows gives the true population (21 here, 21 seats) including the eleven landings the brief does not relay (git8 `f6e0620` and nine wave2 rows); report git40 as chunk 1/21 *and* relayed 1/10 *and* zeroed-seat 1/10, never one number bare. Costs minutes and keeps "21 rows", "10 notes" and "10 seats" from describing the same thing (F1) | 4 | 5 | 5 | 5 | **4.30** |
| 3 | **Never accept a placeholder in a landed artefact's READY or CHECK block**: the audited row shipped `commit <filled after commit>` and three `PENDING` lines and still landed, because `land_gate.decide` reads note structure, never the text's evidence (`superleader/land_gate.py:110-159`). A hold reason for a placeholder token, or a gate that reads the note body, costs one branch in the same function the gate already runs (F2) | 4 | 5 | 5 | 4 | **4.25** |
| 4 | **Report flip order with its commit->note lag, never as speed**: git40 is first by note and last by lag (186 s vs median 178.5 s), and the two waves compress 47 s -> 23 s and 79 s -> 27 s; publish the lag beside every flip so a leader does not reward hub order (F6) | 4 | 5 | 4 | 5 | **4.05** |
| 5 | **Sort the land queue oldest-READY-first while the squashes stay linear**: git21 waited 5h17m33s and is unrelayed in wave2, git45 waited 4h50m39s and landed 4th, git40 waited 2h02m55s and landed first; a filing-age key ends starvation at no extra lander pass (F7) | 5 | 4 | 3 | 4 | **3.95** |
| 6 (REJECTED) | Count the wave from the hub's relayed notes alone and rank seats inside it — the exact assumption that hides eleven landings from every census and lets a placeholder READY block stand as landed; measurability 1 because the note is the claim being audited (F1, F2) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the cheapest step that makes rule 3 and F3's bound
checkable by anyone: a stamped READY-branch tip in the LANDED note is one
field, it already exists at land time, and without it the READY leg for
git40 rests on a third-party sibling study that may itself age out. Rule 2
(4.30) is the census floor that keeps the wave countable at all; rule 3
(4.25) is the gate change that stops a placeholder from landing; rule 4
(4.05) is what stops flip order from being read as speed; and F2 shows none
of these are optional.

First executable builder step (rules 1+3, as their own row — not this row,
which may touch only its one studies file): (a) in the lander's note writer,
add the READY branch tip's sha and committer time to the LANDED note text
(the tip is at hand before the squash); its test fails red first on a LANDED
note with no READY tip and green on one carrying `READY-tip <sha> <iso8601>`;
(b) in `superleader/land_gate.py`, extend `decide` (or a sibling checker)
with a hold reason for a READY note body containing a placeholder token or no
7+ hex sha, with the test red on the audited row's READY block
(`<filled after commit>`) and green on the supervisor's
`READY <branch> <sha12>` text. Check: `python3 -m pytest -q
tests/test_land_gate.py` plus the full suite.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are
within 60 days of the reference date; method-class within 2 years; proven
calendar arithmetic (datetime subtraction) is named in Proven math and not
counted.

- tool: 2026-12-12 — fill10 brief, this row t_2612121700565062f1 (git40
  allocation: audited row t_261212143701a02051 done 16:43:02Z; two wave
  windows 16:43:02Z-16:43:25Z and 16:58:30Z-16:59:10Z; 21 git rows landed /
  ten seats zeroed; probe 16:57:51Z OPEN=0; READY rows pending; BURST
  mirror-404; 7 HELP7 todo; scoped landed >=882), brief text read 2026-12-12
- tool: 2026-12-12 — landed commit
  `df2eadbba92d0bc1550e8b1022981b7882514a21` (committer 16:39:56Z, parent
  `17437a3`, child `1fabdee`, 1 file / 449 insertions, sole path commit, sole
  row-grep commit, 0-byte diff to HEAD, same blob `7ee96e1`, ancestor of
  HEAD), `git show`/`git log`/`git merge-base`/`git rev-parse` read
  2026-12-12 (this repo)
- tool: 2026-12-12 — two-chunk cohort census: 21 commits 16:39:56Z-16:40:43Z
  and 16:55:00Z-16:56:19Z over 21 seats; 10 relayed hub notes (8 + 2); the 11
  unrelayed landings (git8 `f6e0620`, wave2 nine); the three SL-PLAN rows
  `1fabdee`/`f494128`/`316dfb1`, `git show` read 2026-12-12 (this repo)
- tool: 2026-12-12 — audited payload
  `studies/git40-wave191-landing-1212.md` (449 lines at HEAD; READY block
  `:434-449` naming branch `burst/t_261212143701a02051` and the placeholder
  `commit <filled after commit>`; CHECK `:412-428` with three `PENDING`
  lines; wave table `:187-239`), read 2026-12-12 (this repo)
- tool: 2026-12-12 — sibling quote of the READY branch tip
  `4b9254dc66ba8a6c2cd06e03eba6dae3715f45ac`, committer 16:24:23Z, not an
  ancestor — `studies/git39-wave191-landing-1212.md:189,277`; object absent
  here (`git cat-file -t` fatal), read 2026-12-12 (this repo)
- tool: 2026-12-12 — READY-named objects absent: `git branch -a` and
  `git for-each-ref` hold no `burst/t_261212143701a02051` (0 matches);
  `4b9254dc` not an object, measured 2026-12-12 (this repo)
- tool: 2026-12-12 — the audited study's own re-measurable CHECK:
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave191-landing-1212.md`
  -> 59; `python3 tools/study_freshness_check.py
  studies/git40-wave191-landing-1212.md` -> `dated=29 oldest=2026-12-09
  reference=2026-12-12`, exit 0, measured 2026-12-12 (this repo)
- tool: 2026-12-09 — lander-gate rule (newest READY, sha prefix-match, SEEN
  before READY, no later FIX; no read of the note's CHECK text) —
  `superleader/land_gate.py:110-159` (this repo; last commit `2bc5454`
  2026-12-09)
- tool: 2026-12-12 — supervisor route: salvage commit, `pytest -q`, then
  `SEEN: pytest on the branch: <tail>` and `READY <branch> <sha12>`; `notes_of`
  keeps `{by, note}` and drops `at` — `burst/supervisor.py:102-105,515-537`
  (this repo; last commit `d5cdeba` 2026-12-12)
- tool: 2026-12-12 — seat-zero cycle identity method and the
  placeholder-READY finding at the adjacent cycle —
  `studies/git12-wave208-landing-1212.md:216-217,293-303` (this repo)
- tool: 2026-12-10 — freshness thresholds (60 d tool / 2 y method; dates
  outside a Sources heading are skipped) —
  `tools/study_freshness_check.py:4-8,60-140` (this repo; last commit `1a4a4c6`
  2026-12-10)
- tool: 2026-12-11 — the in-tree record that `tools/test_study_door.py` is
  absent and the embedded STUDY note is the FIRST-GO record —
  `tests/test_fill12_cohort_completion_1210.py` (this repo; last commit
  `901f854` 2026-12-11)

In-threshold dated sources: 13 (>= 5 required), oldest 2026-12-09, newest
2026-12-12 — every source inside its threshold at the 2026-12-12 reference.

## Proven math (any age, not counted above)

- Arithmetic: filing(D)->commit 7375 s = 16:39:56 - 14:37:01 = 2 h 02 min
  55 s; commit->LANDED 186 s; filing->LANDED 7561 s = 2 h 06 min 01 s;
  LANDED->probe 889 s; probe->refill filing 185 s; LANDED->refill filing
  1074 s; cycle 494 + 63 + 7561 = 8118 s = 2 h 15 min 18 s.
- Cohort lag stats: n=10, min 162 s, max 198 s, median 178.5 s, mean
  1790/10 = 179.00 s; wave1 offsets 162-186 s (median 178.5 s, mean 1417/8 =
  177.125 s); wave2 175 and 198; wave1 commit span 47 s -> note span 23 s
  (-24 s); wave2 79 s -> 27 s (-52 s); inter-wave gap 857 s.
- Little's law: one lander pass serving 21 READY rows makes a seat's
  filing->done time dominated by queue age at batch time; the pre-commit legs
  span 5067-19053 s while the relay stays 162-198 s, so filed->done grades
  the queue, not the seat.
- Rule of three: with two landing batches (n=21 commits, two passes) the
  162-198 s band is an observation on these batches, not a distribution.

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave204-landing-1212.md`
  -> **66** (>= 5 required), exit 0.
- Freshness: `python3 tools/study_freshness_check.py studies/git40-wave204-landing-1212.md`
  -> exit 0, no STALE line: `dated=29 oldest=2026-12-09
  reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` -> exit 0, last line
  `5093 passed, 4 skipped, 312 xfailed` (2026-12-12, this session; the
  wall-clock figure is deliberately not quoted, since it varies run to run
  while the counts do not).
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git40-wave204-landing-1212.md`
  empty at build start; file absent at build start (checked 2026-12-12).
- Squash checks re-run: full sha `df2eadb…`, parent `17437a3…`, child
  `1fabdee…`, 1 file / 449 insertions, sole path commit, sole row-grep
  commit, `git diff df2eadb HEAD -- studies/git40-wave191-landing-1212.md`
  = 0 bytes, same blob `7ee96e1…`, ancestor of HEAD; READY branch absent from
  all refs; sibling-quoted tip `4b9254dc` not an object.
- `git status --porcelain=v1` at build: ` M opencode.json` (pre-existing
  harness edit, not staged, not committed) and
  `?? studies/git40-wave204-landing-1212.md` (this file, only addition).

## FILES

studies/git40-wave204-landing-1212.md (new)

## READY note (Done-when 3; hub row t_2612121700565062f1, branch
burst/t_2612121700565062f1)

READY: branch `burst/t_2612121700565062f1`; the commit that first carried
this file with its CHECK output measured is
`10a4e389a9accc875e213efdb99ba813f249becf` (sha12 `10a4e389a9ac`,
`t_2612121700565062f1: git40 wave204 landing audit study (SL-GOAL fill10)`),
and the follow-up commit on the branch refines this READY block's sha
wording. The authoritative sha for the row's own READY note is the branch
head at push, taken from the supervisor's `READY <branch> <sha12>` route
(`burst/supervisor.py:536-537`), never a token written here. 1 file —
`studies/git40-wave204-landing-1212.md` only; the worktree's pre-existing
`opencode.json` harness edit is not staged and not committed. CHECK output
(2026-12-12, all exit 0): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-wave204-landing-1212.md`
-> **66** (>= 5); `python3 tools/study_freshness_check.py
studies/git40-wave204-landing-1212.md` -> exit 0 (`dated=29
oldest=2026-12-09 reference=2026-12-12`, no STALE line); full suite
`python3 -m pytest -q` -> exit 0, last line
`5093 passed, 4 skipped, 312 xfailed` (exit 0). Branch pushed by the
supervisor.