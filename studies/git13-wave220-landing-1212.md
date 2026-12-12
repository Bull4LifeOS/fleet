# git13 wave220 landing 2026-12-12: the HELP7-released row t_26121102215729bced landed 2026-12-12T20:10:13Z as the lander squash 68470f1ecde0 (LANDED note 20:12:11Z) — 96.7% of its 41h50m14s filed→LANDED span was pre-claim stall, the re-claim rebuild was 1h18m47s, the land 242 s, and the READY sha be03774dd1ec is not in this clone

Slug: `git13-wave220-landing-1212` · Date: 2026-12-12 · Seat: git13
This (fill1g, cycle220) row: t_261212201808471538, filed 2026-12-12T20:18:08Z (row-id decode)
Audited row: `t_26121102215729bced` (git13, fill24), artifact `studies/queue-drain-rate-1210.md`,
landed 2026-12-12T20:12:11Z per its brief; landed commit `68470f1ecde07053175a969cec63e1d484d80b07`
at 2026-12-12T20:10:13Z, measured this run.

FILES: studies/git13-wave220-landing-1212.md (new file only)

Scope note: this row is studies-only per its CHANGE-ONLY scope; the single diff is this file.
`git status` also carries a pre-existing unstaged `opencode.json` harness edit (provider/model
config written by this seat's environment before this row's first edit) — observed at claim time,
not made by this row, left uncommitted per the KEEP line.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

- **ASKS:** audit the audited row's note chain (claim/SEEN → READY at/by/sha → LANDED sha/at), its
  READY→LANDED latency, first-try vs FIX-rounds, then ≥5 dated sources and a ranked fleet lesson;
  freeze times stated; no invented numbers (row t_261212201808471538 intent + Done-when).
- **BEST:** a per-leg graded evidence table (M measured / B brief / D row-id decode / M-text,
  B-text = quoted by a file in this clone / NIC not-in-clone), the `git13-wave174-landing-1212.md`
  house shape, with the release-day conflict named rather than picked.
- **DATA:** brief chain (B); the landed artifact's own re-dispatch note (M-text); git measurements
  this run (`git show -s`, `git ls-tree`, `git cat-file`, `git hash-object`, `git merge-base`);
  supervisor.py PICKUP-RELEASE notes; three sibling studies read at file:line.
- **PLAN:** write this file in one pass → measure grep/freshness/pytest → commit → append the
  READY/SEEN block (commit-1 sha) in the follow-up commit → re-verify → checker re-runs the suite.
- **DONE-10/10:** all three Done-when lines met with output on the row: evidence table + LANDED sha,
  11 dated sources, ranked conclusion; `git status` shows only this file added; the READY note
  carries branch/sha + CHECK output.

## Question

The audited row was one of the 7 HELP7 rows RELEASEd back to todo on 2026-12-12 (the row is git13's
member; membership per `studies/git40-pool-health-decisive-class-1212.md:39`, brief-supplied). Its
full life — filed 2026-12-11T02:21:57Z, three FIX rounds, a HELP7 hold, a RELEASE, a re-claim, a
second READY, and a land — is one stall+recovery sequence. Which legs actually cost time, what does
the land prove, and what must the fleet do first?

## Freeze times, stated once

- Chain (all UTC; tier per the table below): filed 2026-12-11T02:21:57Z; first attempt `3e49d18`
  2026-12-11T03:57:07Z; r13 2026-12-11T06:26:49Z; r14 latest 2026-12-11T11:28:21Z; block from
  2026-12-11T11:28Z; RELEASE 14:07:35Z (day conflict, E5); claim 2026-12-12T18:49:22Z; SEEN+READY
  2026-12-12T20:08:09Z (tip `be03774dd1ec`); landed commit `68470f1ecde0` 2026-12-12T20:10:13Z;
  LANDED note 2026-12-12T20:12:11Z; reader census OPEN=0 2026-12-12T20:13:43Z.
- Repo freeze: HEAD `6f0e39b2f01f` at 2026-12-12T20:40:25Z (measured, `git log -1`), the fifth and
  last commit of the cycle220 pass visible at this HEAD. Scoped landed ≥955 (cycle220) per the
  brief — cited as state at the freeze only, never as current state.
- This study written 2026-12-12T21:40Z (this run).

## Evidence boundary (read before the tables)

The board is hub-side: row notes/events live on the board REST API, and the one local board path
is gitignored (`.gitignore:7-8`; `docs/OPERATING_MODEL.md:28-31`). In-tree, `notes_of` reads note
text and drops the event `at` second (`burst/supervisor.py:102-106`). So every hub-side second for
this row is tier B (brief) or tier M-text (a file in the clone quoting it), never re-measurable
here; three shas the chain names (`3e49d18`, `8936f0b`, `be03774dd1ec`) are absent from this clone
(`git cat-file` rc=128 each, this run) — named, never interpolated.

## Evidence table — the audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B = brief/hub-stated; D = row-id decode;
M-text / B-text = quoted by a file in this clone; NIC = not in clone.

| # | Chain step | At-time (UTC) / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row filed `t_26121102215729bced` | 2026-12-11T02:21:57Z (brief range 02:21:42–02:21:57Z) | D + B | Issue-time bound for every later leg | The claim instant |
| E2 | First attempt `3e49d18` on `origin/burst/t_26121102215729bced`: wrote the slug, answered the round-3 FIX ("changed files outside the brief's FILES") with a standalone `FILES:` line | 2026-12-11T03:57:07Z | M-text (`queue-drain-rate-1210.md:22-30`); object rc=128 | The row's build predates its landing by 144,904 s (1d16h15m04s) | The commit's own tree (object gone) |
| E3 | FIX rounds 1–3 before the hold: r13 re-post, r14 latest (round-1 same-file conflict; round-2 push rc=1; round-3 files outside FILES) | r13 2026-12-11T06:26:49Z; r14 2026-12-11T11:28:21Z | M-text (`git13-pool-health-blocked-row-triage-1212.md:113-127`) | Not first-try; 3 FIX rounds; the row sat at r14 when the hold closed | Round seconds between E2 and r13 |
| E4 | HELD / blocked (HELP7): 7 rows since 2026-12-11T11:28Z (git13/21/28/29/41/5/6) | from 2026-12-11T11:28Z | B-text (`git40-pool-health-decisive-class-1212.md:39`) | The hold exists and covers this row | This row's exact block second |
| E5 | RELEASE to todo | 14:07:35Z — DAY CONFLICT: 2026-12-11 per the artifact's own re-dispatch note (`queue-drain-rate-1210.md:17-18`, crediting engine `6844a1588`); 2026-12-12 per the brief chain, the sibling audit's Round 4 (`ready-but-todo-anomaly-1210.md:22-26`, same 14:07Z engine batch) and the batch note (`supervisor.py:114-116`); the crediting engine fix `6844a1588` is NIC in clone | B + M-text | The release second 14:07:35Z, and that both day readings exist in-tree | The calendar day (carried both ways below) |
| E6 | Re-claim (re-dispatch) while seat git13 held no other open row | 2026-12-12T18:49:22Z | B (brief) | Pickup happened after the PICKUP-RELEASE fix | Anything in-clone |
| E7 | SEEN + READY at/by + branch tip | 2026-12-12T20:08:09Z; sha `be03774dd1ec` | B (brief); the sha object is absent (M-negative, rc=128) | The READY leg and its second | That the READY sha survived anywhere |
| E8 | Landed commit `68470f1ecde07053175a969cec63e1d484d80b07`, parent `ffdeb99` (git11 SL-X row `t_26121217004707623f`, 2026-12-12T19:55:05Z), 1 file `studies/queue-drain-rate-1210.md` +476/−0, blob `f0d5ec4bb5ccee4a16c20b71d34489a5be2510ed` = the worktree blob (`git hash-object`), ancestor of HEAD (`git merge-base --is-ancestor` rc=0), author = committer `B4L Fleet <fleet@b4l.invalid>` | committer 2026-12-12T20:10:13Z (15:10:13 −0500) | M (this run) | The READY'd work landed as exactly its allocated file, byte-identical to the file on disk now | That the LANDED second (E9) equals this commit's second |
| E9 | LANDED note done_at | 2026-12-12T20:12:11Z | B (brief) | The seat drained at this second | Nothing else |
| E10 | Reader census OPEN=0 for git13 ("every-seat ≥1 restored") | 2026-12-12T20:13:43Z | B (brief); no such second anywhere in the clone (grep `20:13:43`: 0 hits, this run) | The landing drained the seat | State after 2026-12-12T20:13:43Z |

### Latency (derived 2026-12-12T21:40Z, python3 this run; identical under both E5 day readings unless said)

| Leg | Seconds | Reading |
|---|---|---|
| READY 20:08:09Z → landed commit 20:10:13Z | 124 | M+B |
| Landed commit → LANDED note 20:12:11Z | 118 | M+B |
| **READY → LANDED (the brief's latency line)** | **242 (4m02s)** | M+B |
| LANDED note → census OPEN=0 20:13:43Z | 92 | B |
| claim 18:49:22Z → READY 20:08:09Z (re-claim rebuild) | 4,727 (1h18m47s) | B |
| RELEASE → claim, 12-12 reading | 16,907 (4h41m47s) | B |
| RELEASE → claim, 12-11 reading | 103,307 (1d4h41m47s) | B+M-text |
| block 2026-12-11T11:28Z → RELEASE, 12-12 reading | 95,954 (1d2h39m14s) | B |
| block → RELEASE, 12-11 reading | 9,554 (2h39m14s) | B+M-text |
| **filed → LANDED (whole life)** | **150,614 (1d17h50m14s)** | D+B |

Share of the 150,614 s filed→LANDED span (the split of the pre-claim total between hold and todo
moves with E5's day; the total does not — exact sum check, python3 this run):

| Segment | 12-12 reading | 12-11 reading |
|---|---|---|
| First dispatch (filed → r14/block) | 32,784 s (21.8%) | 32,784 s (21.8%) |
| HELP7 hold (block → RELEASE) | 95,954 s (63.7%) | 9,554 s (6.3%) |
| Todo stall (RELEASE → claim) | 16,907 s (11.2%) | 103,307 s (68.6%) |
| **Pre-claim total** | **145,645 s (96.7%)** | **145,645 s (96.7%)** |
| Re-claim rebuild (claim → READY) | 4,727 s (3.1%) | 4,727 s (3.1%) |
| Land (READY → LANDED) | 242 s (0.2%) | 242 s (0.2%) |

### First-try status

Not first-try. Three FIX rounds on 2026-12-11 (E3): round-1 same-file conflict, round-2 push
rc=1, round-3 "changed files outside the brief's FILES", answered by `3e49d18` adding the
standalone `FILES:` line (E2). After the release the row landed on its **first post-release READY
with no new FIX round**: the re-run re-ran the suite, re-landed one studies file, and re-measured
("the study re-measured against evidence that landed after the first attempt",
`queue-drain-rate-1210.md:19-21`). The land gate's rule made a new READY mandatory: a FIX after
the newest READY holds the branch until a new READY answers it (`superleader/land_gate.py:134-137`,
read this run) — which is why the stall ended in a second READY, not in the first one.

## Findings

**F1 — The stall was pickup, not build.** 145,645 s of the row's 150,614 s life (96.7%) elapsed
before the re-claim; the re-claim rebuild was 4,727 s (3.1%) and the land 242 s (0.2%). The
mechanism is named in-tree: after a seat READY, only a FIX-prefixed note reopened the row, so a
lander HELP, a BLOCKER, a RELEASE or a RE-DISPATCH left the seat's READY as the last word —
"Before: the READY stayed the last word and 7 rows sat 3 h" (`burst/supervisor.py:109-120`, the
live shape at `:804-813`: READY → 28 'HELP: 3 FIX rounds failed' notes → BLOCKER → RELEASE →
RE-DISPATCH, git28, 2026-12-11T04:00Z–2026-12-12T16:42Z). This row's claim at 18:49:22Z is a
measured instance of the fixed rule: the row re-opened only after the PICKUP-RELEASE fix.

**F2 — The land was the fastest leg in the chain and left no ghost.** READY→LANDED 242 s (124 s to
the commit) sits inside the published wave216 band [194 s, 1,201 s]
(`studies/git23-wave216-landing-1212.md:1`, B-text), 48 s above its floor — the lander was not this
row's bottleneck. The landed object is the lander's squash of the seat branch (`8936f0b` plus its
note follow-up per `queue-drain-rate-1210.md:441-449`); its blob is byte-identical to the worktree
file (M). The READY tip it names does not exist here (rc=128) — the wave174 failure mode, repeated.

**F3 — Three shas of this chain are ghosts; one is real.** `3e49d18` (first attempt), `8936f0b`
(Dec-11 READY) and `be03774dd1ec` (post-release READY tip) are all absent (`git cat-file` rc=128);
the branch ref `origin/burst/t_26121102215729bced` is gone from `refs/remotes/origin/burst/` (145
refs there this run, nearest `t_261211022144710a13`). Only the squash `68470f1ecde0` survives, and
only it should ever be quoted as this row's landed sha.

**F4 — The release day is not decidable in-clone, and the lesson does not need it.** The artifact
says 2026-12-11T14:07:35Z; the brief's chain, the sibling audit's Round-4 and the supervisor batch
note put the batch at 2026-12-12T14:07Z; the crediting engine fix `6844a1588` is NIC. Under 12-12
the stall reads hold 63.7% + todo 11.2%; under 12-11 it reads hold 6.3% + todo 68.6%. Both readings
give the same pre-claim total (145,645 s, 96.7%) and the same conclusion: bill the pickup.

**F5 — The cycle220 pass is visible at this HEAD and this row opened it.** Five commits,
2026-12-12T20:10:13Z–20:40:25Z (span 1,812 s): `68470f1` (this audited row) → `e440654`
(KIT-REACH-BURST) → `0d7f0c1` (git43, wave204) → `f3f9d4b` (git23, wave216) → `6f0e39b` (git31,
wave216). The reader census OPEN=0 at 20:13:43Z (B) is 334 s after READY and 92 s after the LANDED
note: the seat zeroed inside the same pass that landed it, and the refill followed in 265 s (this
row, filed 2026-12-12T20:18:08Z, D) — the wave174 pattern (refill 84 s after the probe) with a
larger gap.

**F6 — The brief's envelope was exceeded on the re-claim, not on the content.** The fill envelope
is a 15–60 min study; the re-claim took 1h18m47s for content written 139,935 s (1d14h52m15s)
earlier (`3e49d18` 2026-12-11T03:57:07Z → claim 2026-12-12T18:49:22Z). The re-run was
re-verification and re-measurement ("the file's substance is unchanged" is the same recovery
pattern the sibling audit records, `ready-but-todo-anomaly-1210.md:27-29`), which is what a stalled
row should cost — but it is invisible unless the chain seconds are quoted.

## Ranked conclusion (first = do first)

1. **Bill the pickup, not the build.** Meter RELEASE→claim per RELEASEd row and alarm past 60 min.
   On this row the pre-claim span is 145,645 s (96.7%) and its largest segment existed only because
   a RELEASE did not reopen the row (F1). The board carries note `at` seconds hub-side; `notes_of`
   drops them in-tree (`burst/supervisor.py:102-106`), so the meter belongs at ingest, not in a
   study. Cost: one derived field at ingest; gain: this whole stall class turns visible at minute
   60 instead of at landing — the exact class the brief's 15–60 min envelope assumes away.
2. **Pin this row's chain as the red-first fixture for the reopen rule.** `supervisor.py:804-813`
   already carries the live shape, but no fixture carries a real row's release→claim seconds (the
   `at` field is dropped in-tree). Fixture: RELEASE 14:07:35Z → claim 18:49:22Z → READY 20:08:09Z
   → LANDED 20:12:11Z, asserting that a RELEASE/RE-DISPATCH/HELP-prefixed lead note reopens a
   seat-READY row. A regression then fails red instead of parking 7 rows again (S07).
3. **Quote the landed sha, never the READY sha.** `git cat-file -t` both shas, `git show -s` plus
   `git show --stat` the landed commit, blob-equality against the worktree — three commands —
   before any clock is built on them. For this row the READY tip is a ghost and the squash is real
   (F3); the same check caught the wave174 ghost and would have caught this one.
4. **On re-dispatch, carry the artifact forward.** Content predates a stall by 139,935 s; a
   re-READY that names the prior artifact sha turns the re-dispatch into a re-check (F6). The
   4,727 s rebuild is the honest cost of re-verification, and a re-dispatch path that reuses the
   prior READY's sha takes it to ~0 for the pinned-artifact case.

First executable step (this cycle, no behaviour change): a future builder row adds the
RELEASE→claim meter at ingest with 14:07:35Z→18:49:22Z as its first fixture. This row is
studies-only per its CHANGE-ONLY scope, so the step is written down, not built here.

## Sources

All rows dated; age class per this file's thresholds (tool/data ≤60 d, method ≤2 y from the
2026-12-12 study date; proven math not used). In-threshold dated sources: 11.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill1g allocation; audited chain RELEASE 14:07:35Z → claim 18:49:22Z → SEEN+READY 20:08:09Z `be03774dd1ec` → LANDED 20:12:11Z; census 20:13:43Z OPEN=0; scoped landed ≥955 cycle220) | 2026-12-12 | row t_261212201808471538 | tool, within 60 d |
| 2 | The audited row's landed artifact: header, re-dispatch note (RELEASE 2026-12-11T14:07:35Z, engine `6844a1588`; first attempt `3e49d18` 2026-12-11T03:57:07Z; READY `8936f0b`; suite 5093 passed) | 2026-12-12 (study date 2026-12-11, re-run 2026-12-12) | studies/queue-drain-rate-1210.md:1-30,434-449 | tool, within 60 d |
| 3 | Git measurements this run: landed commit `68470f1` (author = committer 2026-12-12T20:10:13Z, parent `ffdeb99`, 1 file +476/−0), blob equality `f0d5ec4b`, ancestor-of-HEAD rc=0; ghost-object rc=128 for `be03774dd1ec` and `3e49d18` | 2026-12-12 | `git show -s`, `git ls-tree`, `git cat-file`, `git hash-object`, `git merge-base` (this run) | tool, within 60 d |
| 4 | PICKUP-RELEASE mechanism and the git28 live shape (READY → 28 HELP notes → BLOCKER → RELEASE → RE-DISPATCH; "7 rows sat 3 h"); `notes_of` drops the note `at` | 2026-12-12 | burst/supervisor.py:102-120,804-815 | tool, within 60 d |
| 5 | Sibling audit, Round 4: the round-3 refusal was the lander's; SEAT-ALLOC-FILES `6844a1588`; "the row was released back to todo on 2026-12-12"; the same-recovery pattern | 2026-12-12 | studies/ready-but-todo-anomaly-1210.md:15-30 | method, within 2 y |
| 6 | This row's blocked-row audit: filed 2026-12-11T02:21:42Z, r13 06:26:49Z, r14 latest 11:28:21Z; 3 FIX rounds; "LANDED: none" at that time | 2026-12-12 | studies/git13-pool-health-blocked-row-triage-1212.md:113-127 | method, within 2 y |
| 7 | HELP7 membership and block start (7 rows since 2026-12-11T11:28Z: git13/21/28/29/41/5/6) | 2026-12-12 | studies/git40-pool-health-decisive-class-1212.md:39 | method, within 2 y |
| 8 | Wave216 landing study: READY→LANDED band [194 s, 1,201 s]; pass-2 ordering; a census measured 2026-12-12T20:12:47Z | 2026-12-12 | studies/git23-wave216-landing-1212.md:1-7,420-435 | method, within 2 y |
| 9 | Land gate rule: a FIX after the newest READY holds until a new READY answers it | 2026-12-12 | superleader/land_gate.py:134-137 (read this run) | tool, within 60 d |
| 10 | READY/SEEN note writer: the exact spelling the lander and lead parsers read | 2026-12-12 | superleader/ready_note.py:48-65,68-81 | tool, within 60 d |
| 11 | Study freshness rule this file is judged by (tool ≤60 d, method ≤2 y) | 2026-12-12 | tools/study_freshness_check.py:2-9,65-77 | tool, within 60 d |

## CHECK

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave220-landing-1212.md` → 49 (Done-when 1: ≥5; every date is a chain second or a Sources date, none invented)
- `python3 tools/study_freshness_check.py studies/git13-wave220-landing-1212.md` → exit 0, no STALE line, summary `dated=21 oldest=2026-12-11 reference=2026-12-12` (21 dated lines across the 11 source rows)
- `python3 -m pytest -q` → 5093 passed, 4 skipped, 312 xfailed in 94.22s (checker sub-agent, final state)

## Row note (for row t_261212201808471538)

Stand-down check (Done-when 0): the slug is not landed from another row — `git log --all --
studies/git13-wave220-landing-1212.md` and `git ls-files studies/git13-wave220-landing-1212.md`
are both empty (measured 2026-12-12T21:40Z), and this brief is fully readable (no BRIEF-MIRROR
needed). Proceeded. The HELP7 saga is closed: this audited row is one of its 7 released rows,
picked and landed — evidence only.

Chain in one line: filed 2026-12-11T02:21:57Z → 3 FIX rounds → HELP7 hold from 11:28Z → RELEASE
14:07:35Z (day conflict named, E5) → claim 18:49:22Z → SEEN+READY 20:08:09Z `be03774dd1ec` →
landed commit `68470f1ecde0` 20:10:13Z → LANDED note 20:12:11Z → census OPEN=0 20:13:43Z.
Pre-claim 145,645 s (96.7%); rebuild 1h18m47s; land 4m02s.

Lesson ranked 1st: meter RELEASE→claim per row and alarm past 60 min — the stall class is pickup
latency, and this row paid 145,645 s of it before anyone re-claimed it.

READY note (spelling from `superleader/ready_note.py`, the queue-drain-rate precedent — the note
lands in the follow-up commit so the sha it names is this study's first commit):

```
READY burst/t_261212201808471538 151306f4b978
SEEN: grep -cE date = 49; freshness exit 0 (no STALE); pytest 5093 passed 4 skipped 312 xfailed; ghost check be03774dd1ec rc=128; blob f0d5ec4b == worktree
```

Posting is lead-side: the board transport is network-only and this row's environment allows no
network call, so the note is written here verbatim rather than claimed as posted. The sha above
is this study's first commit on the branch; this note block lands in the follow-up commit.

## FILES

`studies/git13-wave220-landing-1212.md` (new file only; one file per the CHANGE-ONLY scope)