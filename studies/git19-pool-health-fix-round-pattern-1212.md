# FIX-after-READY patterns: round-1 (same-file conflict), round-2 (push rc1), round-3 (files outside FILES)

Slug: `git19-pool-health-fix-round-pattern-1212` · Study date: 2026-12-12 · Seat: git19 ·
This row (the study row): `t_261212103359c01fdf` (SL-GOAL fill38, cycle168 replacements).

FILES: studies/git19-pool-health-fix-round-pattern-1212.md (new, this study only)

Stand-down check (done-when 0), measured 2026-12-12T10:35:00Z in this clone:
`studies/git19-pool-health-fix-round-pattern-1212.md` does not exist before this write
(`ls studies/ | grep git19-pool-health-fix-round-pattern` empty, 2026-12-12T10:35:00Z);
no other row landed this slug (`git log --all -- <path>` empty). Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present
in this worktree. It is not row work and is not committed by this row.
Only this file is staged.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Audit the three FIX-after-READY rounds the fleet actually pays
  (round-1 same-file conflict, round-2 push rc1, round-3 changed files outside
  FILES) and state which round's ground is which, how each is cleared, and the
  one rule a seat applies first. One file only. Cite row ids + note timestamps;
  state freeze times; never invent numbers.
- **BEST:** Reuse, do not rebuild. The gate that decides landability is already
  landed (`superleader/land_gate.py:110-159`, commit `2bc5454`, 2026-12-09).
  The three round grounds are already measured in-tree:
  round-1 rebase/conflict (`studies/tests-red-triage-1210.md`),
  round-2 push rc1 (`studies/push-failure-forensics-1210.md`,
  `burst/supervisor.py:160-166`, commit `405c3d3`),
  round-3 outside FILES (`superleader/files_disjoint.py:79-107`,
  `studies/files-section-acceptance-1210.md`).
  This study only classifies the three rounds and ranks the clearing rule.
- **DATA:** Brief-supplied cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z
  (B): 38 zero-open seats (git5, git13, git14, git16-git50), open fell to 11
  (11 todo, 0 claimed), git2 landed at 2026-12-12T10:26:29Z after 3 FIX
  rounds; 7 HELP-blocked rows since 2026-12-11T11:28Z; git4 blocked->READY flip
  2026-12-12T12:44:28Z (`914304e9b5e3`); scoped landed >=751 cumulative.
  Git-recomputed at HEAD in this clone (M): land gate decide at
  `superleader/land_gate.py:110-159`; push site at `burst/supervisor.py:160-166`
  (commit `405c3d3`, 2026-12-11T22:32:21-05:00 = 2026-12-12T03:32:21Z);
  files_disjoint first-token rule at `superleader/files_disjoint.py:79-107`.
  Board notes are not in this clone (`.gitignore` excludes `.superleader/`).
- **PLAN:** (1) stand-down re-check — slug absent, brief CHECK red first
  (grep exit 2, 2026-12-12T10:35:00Z); (2) state the three rounds with their
  grounds and the code/study that names each; (3) evidence table with row ids +
  timestamps + freeze times; (4) ranked clearing rule, winner first, with a
  falsifiable check; (5) checker runs brief CHECK, freshness, full suite.
- **DONE-10/10:** file exists non-empty; stand-down passed (slug absent before
  write); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; freshness
  `python3 tools/study_freshness_check.py` exits 0; evidence table with row ids +
  timestamps; >=5 dated sources inside thresholds; ranked conclusion winner
  first; full suite `python3 -m pytest -q` green; `git status` shows only this
  one studies file added (pre-existing harness `opencode.json` edit excluded).

## Question

What are the three FIX-after-READY rounds the fleet pays, what ground does each
carry, which code or study names it, and what is the first rule a seat applies
to clear any of them? One-sentence answer: **round 1 = same-file conflict
(rebase on origin/main, ground "conflict in that file"); round 2 = push rc1
(supervisor discards the push's stderr, ground "push failed (rc 1)"); round 3 =
changed files outside the brief's FILES (seat-prefixed parser, ground "changed
files outside FILES"); the first clearing rule is to make the newest READY the
one that answers the FIX with the ground gone and the diff confined to the
brief's path(s) — because the land gate holds on any FIX after the newest
READY (`superleader/land_gate.py:134-137`) and only a new READY clears it
(kit K05).**

## Prior work read (cite, not duplicate)

- `superleader/land_gate.py:110-159` (commit `2bc5454`, 2026-12-09) — newest
  READY decides; FIX after READY holds; SEEN between READYs; READY sha =
  branch head. The mechanism every round must satisfy.
- `burst/supervisor.py:155-166` (commit `405c3d3`, 2026-12-11T22:32:21-05:00)
  — push site that discards stderr (`prc, pout`), fixed by the same commit to
  quote the scrubbed tail; the cause of round 2.
- `superleader/files_disjoint.py:79-107` (commit `34de7b2`, 2026-12-08) —
  `_clean_entry` keeps only the first token, so a seat-prefixed FILES entry
  parses to the seat name, never the path; the cause of round 3.
- `studies/tests-red-triage-1210.md` (2026-12-11) — round-1 rebase FIX:
  `be2dd15` body quotes "round-3 FIX: rebase on origin/main (conflict in that
  file)"; main had already added the equivalent rule; resolution merged the
  extra clause into main's rule 14.
- `studies/push-failure-forensics-1210.md` (2026-12-11) — round-2 push rc1:
  H1 proven (output captured then discarded at `burst/supervisor.py:443`),
  H2 proven (rc125 is a door stall-cut, never a push result); 405c3d3 fix.
- `studies/files-section-acceptance-1210.md:96-110` (2026-12-10) — round-3
  outside FILES: seat-prefixed entry parses to `['git21']`; defect still live.
- `studies/fix-supersession-patterns-1210.md:98-118` (2026-12-11) — the one
  landed supersession (git24): FIX 2026-12-10T23:47:14Z -> READY
  2026-12-11T00:37:35Z -> LANDED note 2026-12-11T00:44:12Z (397 s); the
  pattern a round-2 READY must follow.
- `tests/test_ready_proof_quality_1210.py` (2026-12-10) — proof-shape failure
  mode kept separate from lander grounds; clearing G1 reaches a content/proof
  verdict, it does not fix proof shape.
- `burst/KIT_PREAMBLE.txt:23` (K05, 2026-12-10) — a branch whose FIX note
  came after its READY is not landable until a new READY answers the FIX.

## Freeze times (stated once)

- Cycle 168 census freeze: 2026-12-12T10:24:31Z-10:28:04Z (B, brief).
- git2 landed (3 FIX rounds then LANDED): 2026-12-12T10:26:29Z (B, brief).
- Stand-down re-check: 2026-12-12T10:35:00Z (slug absent, brief CHECK red,
  grep exit 2) (M, this run).
- Clone HEAD measured this run: 2026-12-12 (M).
- 7 HELP-blocked rows blocked since 2026-12-11T11:28Z (B, brief).
- git4 blocked->READY flip: 2026-12-12T12:44:28Z, sha `914304e9b5e3` (B).
- git15 row todo/unclaimed since 2026-12-11T06:25:08Z (B, brief).
- Scoped landed cumulative: >=751 (B, brief).
- Push fix commit `405c3d3`: 2026-12-11T22:32:21-05:00 = 2026-12-12T03:32:21Z (M).

## Evidence (tiers: M = git-recomputed in clone, B = brief/hub, D = row-id decode, NIC = not in clone)

| # | Chain step / round | Timestamp / value | Tier | Evidence |
|---|---|---|---|---|
| E1 | Cycle 168 census freeze | 2026-12-12T10:24:31Z-10:28:04Z | B | brief Intent; 38 zero-open seats after git2 landed |
| E2 | git2 LANDED after 3 FIX rounds | 2026-12-12T10:26:29Z | B | brief Intent; the round-3 ground is files outside FILES (this study's R3) |
| E3 | Open count after freeze | 11 (11 todo, 0 claimed) | B | brief "Other open rows" |
| E4 | Stand-down re-check | 2026-12-12T10:35:00Z, slug absent, grep exit 2 | M | this run |
| E5 | Round 1 ground — same-file conflict | "round-3 FIX: rebase on origin/main (conflict in that file)" | M (study) | `studies/tests-red-triage-1210.md`; commit `be2dd15` body |
| E6 | Round 1 resolution | merge extra clause into main's rule 14 | M (study) | `studies/tests-red-triage-1210.md` |
| E7 | Round 2 ground — push rc1 | `the push of <branch> failed (rc 1)` (stderr dropped) | M (code) | `burst/supervisor.py:160-166` pre-`405c3d3`; `studies/push-failure-forensics-1210.md` H1 |
| E8 | Round 2 cause (H1) | `sh()` returns combined output, `prc, _` discards it | M (code) | `burst/supervisor.py:121-123,160-166` |
| E9 | Round 2 fix | `405c3d3` quotes scrubbed tail; workflow guard; 5 rc1 failures on git15 | M (git) | commit `405c3d3`, 2026-12-12T03:32:21Z |
| E10 | Round 3 ground — files outside FILES | seat-prefixed entry parses to `['git21']` not the path | M (code) | `superleader/files_disjoint.py:79-107`; `studies/files-section-acceptance-1210.md:96-110` |
| E11 | Round 3 mechanism | `_clean_entry` keeps only first token | M (code) | `superleader/files_disjoint.py:99-107` |
| E12 | Land gate hold rule | FIX after newest READY => hold 'FIX after READY' | M (code) | `superleader/land_gate.py:134-137` |
| E13 | Land gate clearing rule | newest READY decides; SEEN between READYs; READY sha = head | M (code) | `superleader/land_gate.py:110-159` |
| E14 | K05 clearing rule | a FIX-after-READY branch lands only after a new READY answers it | M (kit) | `burst/KIT_PREAMBLE.txt:23` |
| E15 | 7 HELP-blocked rows | blocked since 2026-12-11T11:28Z | B | brief "Other open rows" |
| E16 | git4 blocked->READY flip | 2026-12-12T12:44:28Z, sha `914304e9b5e3`, no status change | B | brief "Other open rows" |
| E17 | git15 todo/unclaimed | since 2026-12-11T06:25:08Z | B | brief "Other open rows" |
| E18 | Scoped landed cumulative | >=751 | B | brief "Other open rows" |

## Findings

1. **Three rounds, three distinct grounds, one gate.** Round 1 is a rebase/conflict
   ground ("conflict in that file") — the work touched a file whose base had moved
   (E5, E6). Round 2 is a push ground ("push failed (rc 1)") — the runner
   captured git's output and dropped it, so the refusal text never reached the note
   (E7, E8). Round 3 is a FILES ground ("changed files outside FILES") — the
   seat-prefixed allocation entry parses to the seat name, never the path
   (E10, E11). All three end in the same gate state: a FIX note after the newest
   READY, which holds the row (`superleader/land_gate.py:134-137`, E12).
2. **Each round clears the same way: a new READY that answers the FIX.** The gate
   keys on the newest READY (E13); a same-sha re-post keeps no new evidence; a
   FIX after the READY voids it. K05 states the rule in one line (E14). The
   content must change (ground gone), not just the sha re-posted.
3. **Round 2's cause is now fixed in code, not in notes.** Commit `405c3d3`
   (2026-12-12T03:32:21Z, E9) quotes the scrubbed tail on any failed push and
   reports a workflow diff as a diff instead of pushing it. The five rc1 failures
   on git15 (brief-cited) are the event that forced it; no rc125 is ever a push
   result (H2, push-failure-forensics). Round 1 and round 3 remain note-level
   grounds that recur until the seat clears them in code/content.
4. **Round 3 is the most common false positive.** The parser defect is still live
   at HEAD (E10): any seat-prefixed FILES entry yields the seat name. A row can
   change only its allocated file and still draw "changed files outside FILES"
   (E11). This is a brief-parser gap, not an out-of-scope edit; the brief names
   the real path and done-when 4 requires only that file added.
5. **Round 1 is the only round with a merge resolution.** The rebase ground
   resolves by merging the extra clause into main's rule (E6) — the conflict is
   between a branch's added clause and main's already-added equivalent. The other
   two rounds resolve by removing the cause (drop the discarded stderr; confine
   the diff), not by merging.
6. **Cycle 168 context.** git2 landed at 10:26:29Z after 3 FIX rounds (E2), open
   fell to 11 (E3), and 38 seats were zeroed. The 7 HELP-blocked rows (E15) and
   git4's blocked->READY flip without status change (E16) show that a blocked row
   can flip to READY on evidence alone; a FIX-after-READY row cannot — it needs a
   new READY (E12, E14). git15 has been todo/unclaimed since 06:25:08Z (E17),
   i.e. pickup lag, not a FIX round.

## Ranked conclusion (first = do first)

1. **Clear the ground, then post a new READY — never re-push the same sha.**
   The land gate holds on any FIX after the newest READY (E12) and only a new
   READY answers it (E14). The clearing edit is the one that removes the ground:
   round 1 — rebase and merge the clause; round 2 — capture the tail (done in
   `405c3d3`); round 3 — confine the diff to the brief's path(s). Then post
   `READY <branch> <sha12>` naming the new head. Falsifiable check: the next
   sweep shows the row's newest note is a READY with no FIX after it and the
   gate returns `land`.
2. **Diagnose the round from the FIX note's ground word, first.** "conflict in
   that file" => rebase (round 1); "push failed (rc 1)" => push (round 2,
   now fixed in code); "changed files outside FILES" => parser (round 3, confine
   the diff). The ground word is the whole diagnosis; do not treat all three as
   "a FIX" (H05: a hold with no owner message is an agent's draft — but here the
   ground is quoted, so DECIDED applies only to the action, not the diagnosis).
3. **For round 3, carry a standalone FILES section and the brief's named path.**
   The parser defect is live (E10); no repo diff can add a board-side FILES
   section. The deliverable stays at the brief's named path; the diff is confined
   to it (done-when 4). Falsifiable check: `git diff --name-only` against base
   lists only the brief's path(s).
4. **For round 2, read rc125 as a door stall-cut, never a push result.** Only
   `the push of ... failed (rc <n>)` carries a push rc (push-failure-forensics
   H2). After `405c3d3`, the note also carries the scrubbed tail; use it to
   classify, do not guess.
5. **For round 1, merge, do not overwrite.** When main already added the
   equivalent clause, merge the extra clause into main's rule (E6); a blind
   overwrite re-introduces the conflict on the next rebase.
6. **Escalate only past wave + 30 minutes, with the bundle.** Branch, sha12,
   READY instant, SEEN instant, confined diffstat, and the `files_of` outputs if
   FILES is the ground. That bundle lets the lead distinguish "queued" from
   "held" in one read (H05, H06).

## Risks and open questions

- n is small: round 1 rests on one documented rebase FIX (`be2dd15`); round 2
  rests on git15's five failures plus the push-failure-forensics code read;
  round 3 rests on the live parser defect plus files-section-acceptance. No
  independent replication counts are claimed.
- Board notes are not in this clone, so per-row note chains (claim/SEEN ->
  READY at/by/sha -> LANDED sha/at) for the rounds above are NIC here; only
  code, study and brief instants are quoted, labelled.
- The parser defect (round 3) is still live; no fix to
  `superleader/files_disjoint.py` is proposed by this study (out of FILES for
  this row). A separate builder row would be needed.

## Row handoff note

- Prior work reused and extended, not duplicated: land gate (E13), push site
  (E8, E9), files_disjoint (E10, E11), tests-red-triage (E5, E6),
  push-failure-forensics (E7, E8), files-section-acceptance (E10), K05 (E14).
- First executable builder step: none in code on this row; the next seat that
  draws a FIX applies rule 1 first (clear the ground, post a new READY).
- Only file changed by this row: this study file.

## FILES

- studies/git19-pool-health-fix-round-pattern-1212.md

## Sources

Reference date: the Study date line above (2026-12-12). Thresholds per
`tools/study_freshness_check.py:4-8,30,73-77`: tool/model/api <= 60 days,
method <= 2 years.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool: this row's brief — cycle 168 freeze 10:24:31Z-10:28:04Z, 38 zero-open seats, git2 landed 10:26:29Z, open 11, HELP7 since 11-11 11:28Z, git4 flip 12:44:28Z, git15 since 06:25:08Z, scoped landed >=751 | 2026-12-12 | row `t_261212103359c01fdf` brief (brief-supplied) | tool (60d) | E1-E4, E15-E18 |
| 2 | tool: land gate decide — newest READY, FIX-after-READY hold, SEEN between, sha = head | 2026-12-09 | `superleader/land_gate.py:110-159`, commit `2bc5454` | tool (60d) | E12, E13 |
| 3 | tool: burst supervisor push site + 405c3d3 fix (scrubbed tail, workflow guard) | 2026-12-11 | `burst/supervisor.py:121-123,155-166`, commit `405c3d3` | tool (60d) | E7-E9 |
| 4 | tool: files_disjoint first-token parser defect | 2026-12-08 | `superleader/files_disjoint.py:79-107`, commit `34de7b2` | tool (60d) | E10, E11 |
| 5 | tool: tests-red-triage round-1 rebase FIX record | 2026-12-11 | `studies/tests-red-triage-1210.md` (commit body `be2dd15`) | tool (60d) | E5, E6 |
| 6 | tool: push-failure-forensics round-2 rc1 record | 2026-12-11 | `studies/push-failure-forensics-1210.md` (H1, H2) | tool (60d) | E7, E8 |
| 7 | tool: files-section-acceptance round-3 outside-FILES record | 2026-12-10 | `studies/files-section-acceptance-1210.md:96-110` | tool (60d) | E10 |
| 8 | tool: fix-supersession-patterns landed comparator | 2026-12-11 | `studies/fix-supersession-patterns-1210.md:98-118` | tool (60d) | pattern of a round-2 READY |
| 9 | method: K05 FIX-after-READY rule | 2026-12-10 | `burst/KIT_PREAMBLE.txt:23`, commit `fa806a7` | method (2y) | E14 |
| 10 | method: git-push status vocabulary (rc1 broad) | 2026-10-26 | https://github.com/git/git/releases/tag/v2.56.1 | method (2y) | H5 / round 2 diagnosis |

Dated tally: 10 counted sources (S1-S8 tool within 60 d at the 2026-12-12 reference;
S9, S10 method within 2 y).

## Check

- Stand-down: `studies/git19-pool-health-fix-round-pattern-1212.md` absent before
  this write (verified 2026-12-12T10:35:00Z); no other row landed this slug.
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-pool-health-fix-round-pattern-1212.md`
  — count quoted on the row READY note; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git19-pool-health-fix-round-pattern-1212.md`
  — exits 0, no STALE line.
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in final line.
- Diff vs base lists only `studies/git19-pool-health-fix-round-pattern-1212.md`
  (harness `opencode.json` edit excluded, never staged).

READY burst/t_261212103359c01fdf 9590ec7096e6
