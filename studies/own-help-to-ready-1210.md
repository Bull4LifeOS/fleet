# Own HELP-to-READY flip: git4 tests-red ground, HELP 11:23:39Z -> READY 12:44:28Z

Slug: `own-help-to-ready-1210` · Study date: 2026-12-12 · Seat: git4 · Row: t_2612120048278985d0 (SL-GOAL fill19, cycle114)

FILES: studies/own-help-to-ready-1210.md (create only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Reconstruct git4's HELP->READY flip (blocked HELP 11:23:39Z ->
  READY 12:44:28Z, sha `914304e9b5e3`, tests-red ground) as a stage table:
  how was the tests-red ground cleared? Done when: an evidence table
  (row ids + timestamps / artifact + at-time), >=5 dated sources, and a
  ranked conclusion (first = do first) are in this one file; `git status`
  shows only this file added; the READY note names branch/sha + CHECK output.
- **BEST:** Reuse after audit, research only the gap. The mechanism pieces
  already exist: the triage signal table S1-S6
  (`studies/tests-red-triage-1210.md:162-174`), the three conditions for a
  doc-line patch to clear tests-red (`studies/s03-readypatch-pattern-1210.md:129-158`),
  the repair definition (`studies/git16-help-escalation-threshold-1210.md:20-24`),
  and the coded land gate (`superleader/land_gate.py:110-159`). The gap no
  prior study holds: this seat's own flip replayed from the git object itself.
- **DATA:** Measured live 2026-12-12T00:55:51Z in this checkout (HEAD
  `bdd9f42ca994`): `git cat-file -t 914304e9b5e3` -> `commit`;
  `git show -s` -> full sha `914304e9b5e3c92cb2893421f50809d20b2b9cce`,
  committer `2026-12-11T12:43:00Z`, author git4, subject naming row
  `t_261211022142176eae`; parent `4db478d` at `2026-12-11T07:31:04-05:00`;
  diff = 1 file (`studies/ready-wave-composition-1210.md`, 217 insertions).
  File-grep for `914304e` / `11:23:39` / `12:44:28` in `*.py`/`*.md` = 0 hits
  (the sha lives in git history, not in tree text). The HELP/READY clock
  times are prompt-supplied by the fill19 brief; their calendar day is pinned
  below by the commit at-time, not by the brief. Freeze: census
  2026-12-12T00:47Z (brief); live reads frozen 2026-12-12T00:55:51Z.
- **PLAN:** (1) stand-down check: `studies/own-help-to-ready-1210.md` absent
  and no landed commit for it (`git log --all -- <path>` empty) before writing;
  (2) replay the flip from git objects + brief clocks, labelled per source;
  (3) grade each candidate clearing mechanism against the diff; (4) checker
  runs the brief CHECK, the freshness tool and the full suite; (5) hold each
  DONE-WHEN line against the file and fix gaps. No other file is edited.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-to-ready-1210.md`
  >= 5 with the count recorded in Check lines; every dated source in the
  Sources table inside its age class per `tools/study_freshness_check.py`
  (exit 0, no STALE); evidence table carries row ids/timestamps or
  artifact+at-time with prompt-supplied items labelled; stage table present;
  ranked conclusion with named winner and first executable step; commit diff
  lists this one file only; full suite output recorded verbatim.

One-sentence answer: **the flip was a repair, not a re-post: a fresh
docs-only commit on a 12-minute-old main tip at 2026-12-11T12:43:00Z, READY
88 s later naming that sha — the S3/S4 route (rebase-on-tip + clean rerun +
fresh SEEN/READY), with code-fix and de-xfail routes refuted by the diff.**

## Question

Git4's row was HELP-blocked on a tests-red ground at 11:23:39Z and READY at
12:44:28Z naming sha `914304e9b5e3`. What cleared the ground, in what stages,
and in what rank order should a seat do the same next time?

Terms that decide the answer:

- **Repair**: a state change on the row that answers the ask — a new tested
  sha, a note carrying evidence, a landed artifact
  (`studies/git16-help-escalation-threshold-1210.md:21`). A re-worded ask or a
  same-sha re-post is not a repair.
- **HELP is not a gate kind**: the note parser recognises READY/LANDED/SEEN/FIX
  only (`superleader/ready_note.py:96-104`); HELP is a DM ask word
  (`superleader/dm_rules.py:12`). HELP->READY is therefore a newest-note
  supersession after a repair, not a coded gate transition
  (`superleader/land_gate.py:110-159` never reads HELP).

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | t_2612120048278985d0 (this row, seat git4, fill19 cycle114) | census freeze 2026-12-12T00:47Z | Allocation: `studies/own-help-to-ready-1210.md` only; "blocked HELP 11:23:39Z -> READY 12:44:28Z sha 914304e9b5e3 (tests-red ground cleared how?)" | prompt-supplied hub brief |
| E2 | HELP note (git4, tests-red ground) | 11:23:39Z (day pinned by E4/E5) | Row blocked on tests-red; brief's other-open line: "git4 flipped READY 12:44:28Z after tests-red HELP" | prompt-supplied hub brief |
| E3 | READY note (git4) | 12:44:28Z | Names sha `914304e9b5e3` — 12 chars, the `sha[:12]` form of `superleader/ready_note.py:65` | prompt-supplied hub brief; form in-tree |
| E4 | Commit `914304e9b5e3c92cb2893421f50809d20b2b9cce` | 2026-12-11T12:43:00Z | Author git4; subject `t_261211022142176eae: study ready-wave composition at burst ON`; `git cat-file -t` -> commit (measured 2026-12-12T00:55:51Z) | measured artifact, this run |
| E5 | Commit parent `4db478d` | 2026-12-11T07:31:04-05:00 (= 12:31:04Z) | Tip of first-parent history at commit time; commit follows it by 716 s (derived) | measured artifact, this run |
| E6 | Commit diff | 2026-12-11T12:43:00Z | 1 file, 217 insertions: `studies/ready-wave-composition-1210.md`; no code, no test file | measured artifact, this run |
| E7 | Earlier git4 flip (contrast, identity unproven) | READY 2026-12-11T05:47:15Z -> HELP 2026-12-11T06:25:39Z | 2304 s, tests-red ground (`tests/test_two_row_divergence_1210.py:245`; `tests/test_longest_ready_wait_landed_1210.py:216` — row id + sha not in brief/clone there). Direction is opposite (READY->HELP); kept separate, never merged into E2-E5 | in-tree artifact, 2026-12-11 |
| E8 | Coded gate, this checkout | read 2026-12-12, HEAD `bdd9f42ca994` | `land_gate.decide` (`superleader/land_gate.py:110-159`): newest READY + SEEN-before + no FIX-after + sha prefix = land. HELP not consulted | in-tree artifact |
| E9 | Tree-text grep | 2026-12-12T00:55:51Z | `914304e`, `11:23:39`, `12:44:28`: 0 hits in `*.py`/`*.md` — the flip's clocks exist only as brief facts + git objects | measured artifact, this run |

## Stage table (the flip, replayed)

| Stage | Event | At-time (UTC) | Elapsed | Evidence |
|---|---|---|---|---|
| S0 | Row `t_261211022142176eae` filed (row-id prefix decoded; proxy convention per the row's own study E1 method) | 2026-12-11T02:21:42Z | — | derived from row id |
| S1 | HELP blocked, tests-red ground | 2026-12-11T11:23:39Z | 32517 s after S0 (derived) | E2 (brief; day pinned by E4) |
| S2 | Repair interval: classify + fix + test on the seat | 11:23:39Z -> 12:43:00Z | 4761 s (79m21s, derived) | bounded by E2 and E4 |
| S3 | Commit `914304e9b5e3` on parent `4db478d` | 2026-12-11T12:43:00Z | 716 s after parent (derived) | E4, E5, E6 |
| S4 | READY naming `914304e9b5e3` | 2026-12-11T12:44:28Z | 88 s after commit; 4849 s (80m49s) after HELP (derived) | E3 |
| S5 | Census: seat at zero open goals | 2026-12-12T00:47Z | — | E1 (brief) |

## How the tests-red ground was cleared (graded, not asserted)

The triage table (`studies/tests-red-triage-1210.md:162-169`) gives six
classes; the diff (E6) grades three candidate routes for this sha:

1. **S3/S4 route — rebase-on-tip + clean rerun + fresh SEEN/READY: best
   supported.** The payload is docs-only, so no behaviour defect was fixed
   by it; the parent was 716 s old at commit time (E5), i.e. the seat built
   on the current tip, reran, and posted READY 88 s after committing (E3/E4).
   The prescribed tail is exactly "push the new sha, fresh SEEN for that head,
   then a new READY" (`studies/tests-red-triage-1210.md:171-174`).
2. **S1 route — XPASS(strict) de-xfail: unsupported.** De-xfailing edits a
   test file; E6 contains no test file. (S03's three conditions,
   `studies/s03-readypatch-pattern-1210.md:134-153`, also require the failing
   tests to pin the patched file by shape — no such test is in this diff.)
3. **S2 route — content-red code fix: refuted at this sha.** A behaviour
   defect stays red until named code fixes land
   (`studies/tests-red-triage-1210.md:165`); E6 changes no code.

Bound on the claim: the original failing nodeid and the HELP note text are
not in this clone (E9), so *which* of S3/S4 fired on 2026-12-11 is not
readable here. What is proven: the clearing event was a new sha on a fresh
tip with a docs-only diff, followed within 88 s by a READY naming it —
a repair by the git16 definition, not a same-sha re-post (which the land
gate would still accept only with its earlier SEEN intact and no FIX after,
`superleader/land_gate.py:149-157`).

## Sources

Reference date is the study date at the top of this file. Age classes:
tool/API sources within 60 days; method sources within 2 years.

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects for the flip commit and parent | 2026-12-11 | `914304e9b5e3c92cb2893421f50809d20b2b9cce` at 2026-12-11T12:43:00Z; `git cat-file` / `git show` run 2026-12-12 | tool (60d) | E4/E5/E6, stages S2-S4 |
| 2 | tool, tests-red triage study (S1-S6 signal table + SEEN/READY tail) | 2026-12-11 | `studies/tests-red-triage-1210.md:162-174` | tool (60d) | Clearing-route grading |
| 3 | method, S03 READY-PATCH pattern (doc-line conditions) | 2026-12-10 | `studies/s03-readypatch-pattern-1210.md:129-158` | method (2y) | Why S1 de-xfail does not fit E6 |
| 4 | tool, HELP escalation threshold (repair definition) | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,20-24` | tool (60d) | Repair vs re-post |
| 5 | tool, HELP-hold release checklist (fill17 predecessor) | 2026-12-11 | `studies/help-hold-release-1210.md:83-86,155-163` | tool (60d) | Release-evidence shape reused here |
| 6 | tool, pytest 9.2.0 release + skip/xfail docs (strict XPASS fails the suite) | 2026-10-27 | via `studies/tests-red-triage-1210.md:180-181` | tool (60d) | S1 class definition |
| 7 | tool, earlier git4 READY->HELP flip record | 2026-12-11 | `tests/test_two_row_divergence_1210.py:245` | tool (60d) | E7 contrast, kept separate |
| 8 | tool, the row's own landed study at the flip commit | 2026-12-11 | `914304e9b5e3:studies/ready-wave-composition-1210.md` | tool (60d) | E6 payload identity |

## Findings

1. **The sha was the missing clock.** Brief times alone float (no date, no
   row id); one `git cat-file -t` turned them into a dated chain: HELP ->
   (4761 s) -> commit on a 716 s-old tip -> (88 s) -> READY. Any future
   flip study should resolve the sha first; file-grep misses git history (E9).
2. **Docs-only + fresh tip grades the route.** A tests-red ground cleared by
   a 1-file docs diff on a current tip cannot be a code fix (S2 refuted) and
   carries no de-xfail (S1 unsupported); what remains is the S3/S4 tail —
   rebase, clean rerun, fresh SEEN, new READY. The grade is about this sha,
   not about the unknown original nodeid.
3. **HELP->READY needs no gate transition.** HELP is unparsed (dm_rules /
   ready_note terms above); the gate sees only the newest READY. So the
   recovery work is entirely seat-side (repair event) plus note discipline
   (SEEN before the new READY, sha prefix matching), never a lander change.
4. **The earlier flip is a different event.** E7 (READY 05:47:15Z -> HELP
   06:25:39Z, 2304 s) runs the opposite direction on the same ground class.
   Seat + ground match, row identity is unproven in-tree; merging them
   would invent a 9-hour single-row saga the clone cannot support.

## Proven math (flagged, any age — bare years, not dated sources)

- Interval arithmetic only: 4849 s = 80m49s; 4761 s = 79m21s; all stage
  gaps recomputed from the quoted clocks (settled arithmetic, any age).

## Ranked recipe (first = do first)

Criteria (stated before scoring, 1-5 per criterion, 5 best): **C1**
false-release avoided (0.35) · **C2** true-release latency (0.25) · **C3**
evidence left on the row (0.25) · **C4** falsifiability (0.15).

| Option | C1 0.35 | C2 0.25 | C3 0.25 | C4 0.15 | Weighted |
|---|---|---|---|---|---|
| A. Classify (one probe) -> repair on fresh tip -> fresh SEEN -> new READY new sha (winner) | 5 | 5 | 4 | 5 | **4.75** |
| B. Re-post READY for the same sha | 1 | 4 | 1 | 2 | 1.90 |
| C. Blind seat rework without a probe | 3 | 3 | 2 | 2 | 2.60 |
| D. Hold for lead adjudication ad hoc | 5 | 1 | 4 | 3 | 3.45 |
| E. Auto-release on any new READY note | 1 | 5 | 1 | 2 | 2.15 |

Arithmetic: A = 1.75+1.25+1.00+0.75 = 4.75. B = 0.35+1.00+0.25+0.30 = 1.90.
C = 1.05+0.75+0.50+0.30 = 2.60. D = 1.75+0.25+1.00+0.45 = 3.45.
E = 0.35+1.25+0.25+0.30 = 2.15.

**Winner: Option A.** It is the only option that answers the ground as
written (Finding 2), leaves a dated repair chain a reader can replay
(Finding 1), and satisfies the coded gate's SEEN-before-newest-READY rule
(E8). B fails C1/C3: a same-sha re-post carries no repair and, after a FIX,
the gate's re-post allowance dies with the invalidated SEEN
(`superleader/land_gate.py:149-157`). D is the fallback when the probe
cannot classify the failure (keep the hold, name the missing evidence);
C and E spend seat cycles guessing at the ground.

### Winner checklist (do in this order, per tests-red HELP row)

1. **Resolve the sha first.** `git cat-file -t <sha>` + `git show -s` —
   dates and parentage come from git objects, never from brief paraphrase.
2. **Classify with one probe** (S1-S6 table): rerun the named nodeids plain;
   `--runxfail` separates S1 from S2; `git merge-tree` / marker grep
   separates S3. No edit before the class is named.
3. **Repair on the current tip.** Rebase/merge newest main first (S3), apply
   only the class's route (de-xfail-only for S1; code fix for S2; clean
   rerun evidence for S4), in FILES scope.
4. **Fresh SEEN for the new head, then new READY naming the new sha.**
   88 s commit->READY (S4) is the observed cadence; the gate requires
   SEEN-before + sha prefix + no FIX-after (E8).
5. **Quote the chain on the row**: nodeid, probe command + exit, parent sha,
   new sha, SEEN/READY at-times. Off-row evidence releases nothing.

### Measurable check (proves the recipe, for the follow-up builder row)

Replay E4-E6 bundles: (docs-only diff on <=3600 s-old parent + SEEN + READY)
-> `release-A`; (same-sha READY re-post after FIX) -> `hold`; (docs-only
diff, no SEEN) -> `hold`; (code diff, `--runxfail` still red) -> `hold-S2`.
Rates asserted: false-release on hold bundles = 0; verdict identical under
shuffled note order; weakening the SEEN rule to "any prior SEEN" must turn
bundle 2 red.

## First executable step

Immediate (this seat, this cycle): none on the flipped row — it is READY
and out of this study's scope. Follow-up builder row: encode the measurable
check above as a synthetic-bundle test beside the land-gate tests (stdlib
only, no network); CHECK `python3 -m pytest -q` green with the new tests.
This row changes no code: its deliverable is this stage replay.

## Risks and open questions

- **Original nodeid unknown.** The HELP note text and failing tail are not
  in this clone (E9); S3-vs-S4 for the original failure is graded inference
  from E5/E6, labelled as such. A board-notes export would settle it.
- **E7 identity unproven.** If the 05:47:15Z->06:25:39Z flip is the same
  row, the full saga is READY->HELP (2304 s) then HELP->READY (4849 s);
  if not, two rows share seat+ground. Either reading leaves the ranked
  recipe unchanged.
- **Parent freshness is time-relative.** "716 s-old tip" held at
  2026-12-11T12:43:00Z; recompute against the then-tip on any replay.

## FILES

- studies/own-help-to-ready-1210.md (new; this row's only file)

## Check lines

Filled at commit time on this branch (outputs quoted verbatim):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-to-ready-1210.md` -> `29` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/own-help-to-ready-1210.md` -> `studies/own-help-to-ready-1210.md: dated=10 oldest=2026-10-27 reference=2026-12-12` (exit 0; no STALE).
- Commit scope: `git diff --name-only HEAD~1 HEAD` -> `studies/own-help-to-ready-1210.md` only.
- Full suite: `python3 -m pytest -q` -> `5060 passed, 4 skipped, 309 xfailed in 271.22s` (exit 0). This row changes no code.

## READY

READY burst/t_2612120048278985d0 a57e0800ae02

(The sha names the commit carrying this study; the final commit on this
branch adds only these Check lines and this READY line.)
