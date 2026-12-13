# git32 wave252 landing 2026-12-13: this seat's own fill20b row `t_261213021032a8729c` landed 1st of 15 allocated in the 02:43:41Z-02:44:22Z sweep (landed commit `358144a`, git 02:40:26Z) with a measured READY->LANDED of 984 s — 789 s READY->commit + 195 s commit->note — because all 789 s was batch-wait for the second batch that started at its own commit and 0 s was in-batch queue position: earliest READY in the cohort pays the longest landing leg again, 50.5% of its age still precedes READY, and one cohort READY second relayed by the brief (`git43` 01:30:19Z) precedes that row's own filing by 2426 s and must be excluded before any cohort statistic is computed

Slug: `git32-wave252-landing-1212` · Study date: 2026-12-13 · Seat: git32 ·
Subject row: `t_261213021032a8729c` (SL-GOAL study fill20b, cycle249
replacements — this seat's own just-landed row, hub done
2026-12-13T02:43:41Z) · This row: `t_2612130252325b7b8f` (SL-GOAL fill15,
cycle252 replacements, filed 2026-12-13T02:52:32Z decoded).

FILES: studies/git32-wave252-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git32-wave252-landing-1212.md` was absent in this worktree
  (measured this run) and
  `git log --all --oneline -- studies/git32-wave252-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. This seat
  does not stand down.
- Brief CHECK red first (this run, before this write): `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave252-landing-1212.md` exits 2
  (no such file). The measured count on the READY note below is the green run.
- The subject's landing is clean: exactly one `--all --grep` hit for the
  subject row id (`358144a`, this run), one file in that commit. This brief's
  other-open-rows context names only BURST rows on the 404-mirror
  (fill20b/fill3g/fill22 briefs) — no FIX round and no BURST-404 /
  BRIEF-MIRROR wait is named for git32.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit, never staged by
  this row (same exclusion as the seat's landed predecessors).

## Freezes (stated, never smoothed)

- Second-batch git clock (tier M, this run): first-parent commits
  2026-12-13T02:40:26Z-02:41:29Z (63 s span, 15 commits, exactly the fifteen
  allocated rows, contiguous: each commit's parent is the previous allocated
  commit); the subject `358144a` is batch position 1 of 15.
- Mini-batch before it (tier M, this run): `55b3ee0` (git29-wave249) at
  02:26:57Z and `50e7c3a` (git50-wave249) at 02:27:00Z, then an 786 s gap to
  the second batch at 02:40:26Z; the subject's parent is `50e7c3a`. Why the
  wave249 cohort split 2 + 15 across those two starts: NIC (F3).
- Hub clock (tier B, this brief): hub done 02:43:41Z-02:44:22Z (41 s span),
  fifteen allocated seats; the subject is 1st at 02:43:41Z. Hub-vs-git
  offset for the subject: 195 s (D).
- Leader recount after the sweep (tier B): probes 02:47:23Z + 02:49:52Z,
  OPEN=0 on each of the fifteen seats (identical zero-set on both probes).
- Clone HEAD freeze: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z (tier M); every M cell
  below was read at that HEAD.
- My own row filed 2026-12-13T02:52:32Z (row-id decode, tier D) — after the
  subject's flip, which is why this study exists. Audit freeze
  2026-12-13T03:04:40Z (`date -u`, this run).
- Everything below is true only at its stated freeze. The brief's other
  open-row context (BURST rows claimed/todo on the 404-mirror; scoped
  landed >=1140 cycle252; restore targets open >=50, every-seat >=1) is
  tier B, quoted and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that
path does not exist here (`ls tools/test_study_door.py` exit 2, this run;
`tools/` carries only `study_freshness_check.py`), so per the seat precedent
the note ships inside the deliverable. It is not claimed that the named door
test passes.

- **ASKS:** fill15 git32 allocation: audit this seat's own just-landed row
  `t_261213021032a8729c` (hub done 2026-12-13T02:43:41Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first).
- **BEST:** Extend this seat's own audit chain (wave216 -> wave231 ->
  wave241 -> wave249 -> this cut) instead of rebuilding the method. The
  subject's landed artefact `studies/git32-wave249-landing-1212.md` is the
  previous cut of this same chain and measured the wave241 landing's
  batch-wait split (1545 s wait + 22 s in-batch). New question this cut
  leaves open: this cohort READY'd 02:27:17Z-02:32:09Z, after a two-commit
  mini-batch at 02:26:57Z-02:27:00Z and 789 s-560 s before the second batch
  at 02:40:26Z — is READY->LANDED still a function of READY instant vs one
  batch start, does the subject (earliest valid READY, first commit) still
  pay the longest leg, and is every relayed READY second in the brief
  itself valid against the decoded filing instant?
- **DATA:** Measured this run at HEAD `fead2d0` (committer 02:41:29Z).
  Subject landed commit `358144af5c933367b9af9ac92ecbc994e0e3b092`
  (committer 2026-12-13T02:40:26Z), parent `50e7c3a` (git50, last mini-batch
  commit), one file `studies/git32-wave249-landing-1212.md` +464/-0, blob
  `e81f019fb87130d6ee61c688e315cea066f1675c` identical at the sha and at
  HEAD, ancestor of HEAD (exit 0), exactly one `--all --grep` hit. The
  builder sha named in the brief, `8051b83c575f`, is not an object in this
  clone (`git show` exit 128, this run) — the landed sha is the squash
  `358144a`, never the builder sha (S9). Second-batch replay this run:
  15 first-parent commits 02:40:26Z-02:41:29Z, one file each, contiguous
  (`358144a`..`fead2d0`). Row-id decodes: first 12 digits as YYMMDDHHMMSS
  UTC (method `tests/test_fill23_claim_to_land_1210.py`, present this run).
  All leg arithmetic computed this run in stdlib `datetime` on labelled
  inputs. Hub seconds come from this brief only — tier B, never re-measured
  here, and validated against the filing decode before use (F1: one fails).
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) verify the landing
  five ways (grep count, stat, ancestor, blob-at-sha vs HEAD, parent);
  (3) grade the chain per leg with a tier per cell, using the landed
  payload's own READY/CHECK legs as tier P; (4) validate each relayed READY
  second against its decoded filing instant, compute the legs, split
  READY->commit into batch-wait + in-batch offset, and measure the stated
  cohort over the rows whose READY second survives validation; (5)
  findings, >=5 dated sources, ranked conclusion with the winner's first
  executable step; (6) brief CHECK + freshness + full suite via the checker
  sub-agent.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave252-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and LANDED sha `358144a` (M); READY->LANDED stated as
  the measured 984 s with both terms and the batch split; cohort
  distribution with n, positions and both clock spans, invalid seconds
  excluded by name; >=5 dated sources inside thresholds (freshness exit 0);
  ranked conclusion winner first; committed diff lists only this studies
  file; full suite green with its count on the READY note.

## Question

The subject row is this seat's own fill20b row, READY at 2026-12-13T02:27:17Z
(brief, combined SEEN+READY, builder sha `8051b83c575f`) and flipped done at
2026-12-13T02:43:41Z (brief) as the 1st flip of fifteen allocated seats in
the sweep whose second git batch ran 02:40:26Z-02:41:29Z (15 commits) after
a two-commit mini-batch at 02:26:57Z-02:27:00Z, and whose hub clock ran
02:43:41Z-02:44:22Z. What is its true note chain, what is its honest
READY->LANDED, was it first-try, where did its 1989 s of age actually go,
and is every READY second this brief relays itself valid?

Answer, up front: the landing is on main and verified five ways (F2); the
chain is complete at the ends and combined in the middle — filed
2026-12-13T02:10:32Z, SEEN+READY 02:27:17Z, landed commit 02:40:26Z, LANDED
02:43:41Z, with the SEEN's own second and any claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE legs NIC in this clone (F4); **READY->LANDED is a
measured 984 s (16m24s), the longest of the 14 valid cohort rows against a
median of 838 s**, split 789 s READY->commit + 195 s commit->note, and the
789 s is entirely batch-wait with 0 s in-batch because the subject is the
batch's first commit (F3); the row is **first-try** (F5); **50.5% of its age
precedes READY** (F6); and one cohort READY second is invalid — git43's
01:30:19Z precedes its filing by 2426 s and is excluded by name from every
cohort READY statistic (F1).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `fead2d0`),
**B** (brief-relayed: this row's fill15 brief; the hub board is not in this
clone), **D** (derived: row-id decode, or stdlib `datetime` subtraction on
labelled inputs), **P** (quoted by the landed payload itself) or **NIC**
(searched for, not found; never interpolated). Two clocks are kept apart:
`commit_at` (committer UTC, M) and `note_at` (hub note, B). Landing
equivalence is tested five ways: `--all --grep` hit count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the sha vs at HEAD, parent identity.
Before any B READY second is used, it is validated against the D filing
instant of the same row: a READY second earlier than filing is impossible
and is excluded by name, not averaged in (F1).

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261213021032a8729c` (id digits `261213021032`) | 2026-12-13T02:10:32Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE legs | NIC in this clone (board not in clone, `.gitignore` covers `.superleader/`; no note text for this row readable this run) | NIC | Nothing — stated, not interpolated | Seat start; whether a 404-mirror wait occurred (F4) |
| 3 | SEEN note (pytest line, posted by the push path) | not separated from READY in this brief; one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 02:27:17Z; the push path posts `SEEN:` then `READY` itself (`burst/supervisor.py:537-538`, read this run) | The SEEN's own second, hence claim-wait vs work split |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git32-wave249-landing-1212.md:60-117`) | P (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent here |
| 5 | READY note (at/by/sha) | **at 2026-12-13T02:27:17Z** (B); by the git32 seat; builder sha `8051b83c575f` named in this brief; payload READY paragraph names branch `burst/t_261213021032a8729c` and states the sha is read live at push time, never copied into the file (`studies/git32-wave249-landing-1212.md:453-460`); payload CHECK legs record suite tail `5093 passed, 4 skipped, 312 xfailed` (`:440-443`) | B (at/sha) / P (legs) | The row self-flagged READY naming its branch, 789 s before its landed commit (D); the READY second validates against filing (1005 s after, D) | The builder sha from this clone — object absent here (row 7); the landed sha from the payload — by design there |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row (its other-open-rows context names only 404-mirror BURST rows); exactly one mainline commit names the row id (M) | B negative / M negative | No hold condition fired for this row at the 03:04:40Z freeze | A first-try PASS by itself — see F5 for the full evidence set |
| 7 | Landed commit naming seat git32 + row id | **`358144af5c933367b9af9ac92ecbc994e0e3b092`**, exactly one `--all --grep` hit, committer 2026-12-13T02:40:26Z, parent `50e7c3a` (git50, last mini-batch commit), one file `studies/git32-wave249-landing-1212.md` +464/-0 | M | This wave's landing commit for this row exists in the clone | Any note-leg second; the builder object `8051b83c575f` (absent in this clone: NIC) |
| 8 | Squash equivalence of the landed sha | blob `e81f019fb87130d6ee61c688e315cea066f1675c` identical at `358144a:studies/git32-wave249-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Batch membership of the landed commit | second batch 02:40:26Z-02:41:29Z, 15 first-parent commits, contiguous (first `358144a` git32, last `fead2d0` git34), preceded by mini-batch 02:26:57Z-02:27:00Z (git29, git50) and an 786 s gap; subject is batch position 1 of 15 | M | The commit's lander sweep and its in-batch offset (0 s after batch start, D) | Why the cohort split 2 + 15, or which READYs each batch's snapshot cut included (F3) |
| 10 | Hub LANDED flip | 2026-12-13T02:43:41Z — **1st of 15 allocated** flips (git32 first, git34 last 02:44:22Z) | B (brief) | Position on the hub clock; commit->note 195 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `358144a` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity; it is not the builder sha `8051b83c575f` (S9) | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0), recorded in the landed file's own CHECK output (`studies/git32-wave249-landing-1212.md:440-443`) | P (in blob) | The row landed green; a pre-land FIX round would have shown as a second commit or a hold — none exist | A count at an arbitrary later commit |
| 13 | Leader OPEN=0 probes | 02:47:23Z and 02:49:52Z, OPEN=0 on each of the fifteen seats (both stated as seconds) | B | The seat was zeroed by this sweep, hence this fill15 study exists | Scope beyond the fifteen seats |
| 14 | Audit freeze for this study | HEAD `fead2d0` committer 02:41:29Z; audit freeze 2026-12-13T03:04:40Z | M | The state every M cell above was read at | Any hub-side state after 02:43:41Z |

Read strictly: rows 7-9 are the strongest facts (M). Row 5's legs are tier
P — the payload quoting itself — with one deliberate omission: no sha in
the body (F7). Row 3 is the weak leg: one combined second for two distinct
notes the push path posts separately (`burst/supervisor.py:537-538`).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 5) | **1005 s (16m45s)** | D -> B | D; the pre-READY interval, internally unsplit (row 3); validates (READY after filing) |
| READY -> batch start (5 -> 9) | **789 s (13m09s)** | B -> M | D; wait for the 02:40:26Z second batch — the entire READY->commit leg |
| batch start -> landed commit (9 -> 7) | **0 s** | M -> M | D; in-batch queue offset (position 1 of 15) |
| READY -> landed commit (5 -> 7) | **789 s (13m09s)** | B -> M | D; 789 s batch-wait + 0 s in-batch |
| landed commit -> LANDED note (7 -> 10) | **195 s (3m15s)** | M -> B | D; the sweep leg |
| **READY -> LANDED (total, 5 -> 10)** | **984 s (16m24s)** | B -> B | **measured** — both seconds stated (5, 10); longest of the 14 valid rows, median 838 s |
| filed -> LANDED note (1 -> 10) | 1989 s (33m09s) | D -> B | D; a total, not a work time |

The subject's landing leg is batch-wait in pure form: 789 s of its 789 s
READY->commit leg (100%) elapsed before the second batch started, and the
batch itself crossed 15 commits in 63 s. This is the wave249 split driven
to its limit: there the subject was batch position 5 of 24 (22 s in-batch,
1545 s wait); here it is position 1 of 15 (0 s in-batch, 789 s wait), so
position inside the batch is worth nothing and READY instant vs batch
start is worth everything. The queue term is 80.2% of this row's
READY->LANDED only if batch-wait is counted as queue — split out, the
terms are 80.2% batch-wait, 0.0% in-batch, 19.8% sweep (D).

Pre-READY share: 1005 / 1989 = 50.5% of the subject's age precedes READY;
the landing leg is 49.5%. The share fell again on both legs moving:
filed->READY shrank from the wave249 subject's 3000 s to 1005 s (and from
the wave241 subject's 6842 s), while READY->LANDED shrank from 1832 s to
984 s on a shorter batch-wait (F3/F6).

## Cohort — the fifteen stated rows of cycle252 (hub seconds B; git seconds M; filed D)

Fourteen rows carry a SEEN+READY second that validates against filing
(READY >= filed). The fifteenth, git43, is stated in this brief as
"SEEN+READY in todo 01:30:19Z" — a second that precedes its own filing
(2026-12-13T02:10:45Z, D) by 2426 s and is identical to git43's READY
second in the previous tranche's table
(`studies/git32-wave249-landing-1212.md:240`): a stale relay, not a
measurement. Git43 is therefore excluded by name from every READY-leg
statistic below (n=14 stated-valid) and enters only the commit/hub
positions and the commit->note leg, where its seconds are valid.
Including it would move the READY->LANDED mean from 847.4 s to 1085.3 s
and filed->READY mean from 1154.6 s to 915.9 s (D) — the validation is
not cosmetic.

Over the 14 valid rows: READY->LANDED min 733 s (git34, READY last at
02:32:09Z), median 838 s, mean 847.4 s, max 984 s (the subject, READY
first among the valid at 02:27:17Z). Filed->READY over the 14: min 1005 s
(the subject), median 1165 s, mean 1154.6 s, max 1295 s (git34). The
subject's 1005 s is the shortest valid filed->READY. READY->commit over
the 14: min 560 s (git34), median 665.5 s, max 789 s (the subject) —
every row's batch-wait term is its READY->commit minus its in-batch
offset (0 s to 63 s across the batch), so batch-wait alone spans 560 s to
789 s. Commit->note over all 15 allocated rows: median 173 s, range
172 s-195 s; the subject's 195 s is the maximum, and the leg declines
monotonically-ish across the batch from 195 s (first commit) to 172 s-173 s
(the rest) — the first commit in a sweep waits longest for its hub flip
by construction.

The load-bearing cohort fact, third consecutive cut on this seat:
**READY order, commit order and hub-flip order are the same sequence for
every row that carries all three valid seconds** (14/14; git43, excluded
from READY legs, keeps commit/hub concordance at position 5 — its invalid
READY second is the only discordant cell in the table). But the spread is
again not position-inside-the-cluster: the git batch crosses in 63 s while
READY->LANDED spans 733 s-984 s over the valid rows, so the leg is a
function of READY instant vs the fixed second-batch start — earliest READY
(the subject) pays the longest wait, latest READY (git34) the shortest.
Any per-seat speed reading of the raw leg, without the READY instant and
the batch start beside it, is the pacing identity mistaken for
performance. The new sub-question this cut surfaces and cannot close: the
wave249 cohort split into a two-commit mini-batch at 02:26:57Z-02:27:00Z
(git29, git50 — neither in this brief's allocation, so their READY seconds
are NIC here) and the fifteen-commit second batch 786 s later; the
subject's READY at 02:27:17Z is 17 s after the mini-batch's last commit.
No snapshot/cutoff record is readable in this clone, so the split cause
stays NIC; what is measured is only that these fifteen READYs were in the
02:40:26Z batch and not in the 02:27:00Z one.

| Seat | filed (D) | SEEN+READY (B) | commit (M) | LANDED (B) | filed->READY (D) | READY->LANDED (D) |
|---|---|---|---|---|---|---|
| **git32 (subject)** | **02:10:32Z** | **02:27:17Z** | **02:40:26Z** | **02:43:41Z** | **1005 s** | **984 s** |
| git40 | 02:10:42Z | 02:27:39Z | 02:40:32Z | 02:43:45Z | 1017 s | 966 s |
| git39 | 02:10:40Z | 02:28:06Z | 02:40:37Z | 02:43:50Z | 1046 s | 944 s |
| git37 | 02:10:37Z | 02:29:14Z | 02:40:46Z | 02:43:53Z | 1117 s | 879 s |
| git43 | 02:10:45Z | 01:30:19Z (invalid, F1) | 02:41:00Z | 02:43:55Z | — (excluded) | — (excluded) |
| git31 | 02:10:30Z | 02:29:48Z | 02:41:06Z | 02:43:58Z | 1158 s | 850 s |
| git41 | 02:10:43Z | 02:30:02Z | 02:41:09Z | 02:44:01Z | 1159 s | 839 s |
| git47 | 02:10:52Z | 02:30:03Z | 02:41:11Z | 02:44:04Z | 1151 s | 841 s |
| git38 | 02:10:38Z | 02:30:09Z | 02:41:13Z | 02:44:06Z | 1171 s | 837 s |
| git44 | 02:10:47Z | 02:30:30Z | 02:41:17Z | 02:44:09Z | 1183 s | 819 s |
| git45 | 02:10:49Z | 02:30:37Z | 02:41:19Z | 02:44:11Z | 1188 s | 814 s |
| git36 | 02:10:35Z | 02:30:55Z | 02:41:21Z | 02:44:14Z | 1220 s | 799 s |
| git48 | 02:10:53Z | 02:31:08Z | 02:41:23Z | 02:44:16Z | 1215 s | 788 s |
| git46 | 02:10:50Z | 02:31:29Z | 02:41:27Z | 02:44:20Z | 1239 s | 771 s |
| git34 | 02:10:34Z | 02:32:09Z | 02:41:29Z | 02:44:22Z | 1295 s | 733 s |

All instants are 2026-12-13 (D decode for filed; B for READY/LANDED; M for
commit). Table order is hub-done order, which equals READY order (14 valid
rows) and commit order (15/15 allocated) — the concordance stated above.
Git column read this run from the batch `git log` (15 commits,
02:40:26Z-02:41:29Z, contiguous first-parent).

## Findings

**F1 — One relayed READY second is invalid, and validating against filing
is load-bearing.** Git43's brief-relayed SEEN+READY (01:30:19Z, B)
precedes its decoded filing (02:10:45Z, D) by 2426 s — impossible for a
READY note on a row not yet filed — and matches git43's READY second from
the previous tranche verbatim. Read naively, it would make git43 the
cohort's longest READY->LANDED (4416 s, 4.5x the subject's) and shortest
filed->READY (-2426 s), and would move both cohort means by hundreds of
seconds (D). Excluded by name, the remaining fourteen validate cleanly
(READY 1005 s-1295 s after filing). No other allocation in this brief
fails validation. A relay that carries a stale second forward is
indistinguishable from a real one until checked against an independent
clock — the filing decode is that clock, and it already exists in the
repository (S6).

**F2 — The landing is verified five ways, and the subject sits 1st of 15
allocated on both clocks (1st of 15 in its batch).** One `--all --grep`
hit (`358144a`), one file +464/-0, parent `50e7c3a` (git50, last
mini-batch commit), blob `e81f019f` identical at the sha and at HEAD
`fead2d0`, ancestor of HEAD (exit 0). Hub flip 02:43:41Z is 1st of 15
allocated, commit 02:40:26Z is 1st of 15 in the second batch — the pairing
rests on the row id in the commit subject, not on clock proximity. The
builder sha `8051b83c575f` named in the brief is absent from this clone
(this run); the landed sha `358144a` is a different object, and no cell in
this study treats the builder sha as the landed sha (S9).

**F3 — READY->LANDED is a measured 984 s, split 789 s batch-wait + 0 s
in-batch + 195 s sweep, and the split is the batch start, not speed.** The
cohort proves the identity a third consecutive cut: READY/commit/hub
orders are the same sequence for all 14 valid rows; the leg extremes are
the READY-instant extremes (first valid READY = the subject, longest at
984 s; last READY git34 shortest at 733 s); and the whole READY->commit
spread (560 s-789 s) is explained by READY instant vs the single
second-batch start 02:40:26Z, since the batch itself crosses in 63 s. The
open sub-question this cut surfaces and cannot close: the cohort split
2 + 15 across mini-batch (02:26:57Z-02:27:00Z) and second batch
(02:40:26Z), an 786 s gap, and the subject READY'd 17 s after the
mini-batch ended. No snapshot/cutoff record is readable in this clone, so
the split cause stays NIC. Rewarding "shortest READY->LANDED" would reward
READYing just before a batch snapshot — git34's 733 s is that artefact;
rewarding it here would equally punish the subject for READYing first.

**F4 — The chain is complete at the ends, combined in the middle, and its
front legs are NIC in this clone.** Filed 2026-12-13T02:10:32Z (D),
SEEN+READY one combined second 02:27:17Z (B), landed commit 02:40:26Z (M),
LANDED 02:43:41Z (B). The push path posts SEEN and READY as two notes
(`burst/supervisor.py:537-538`), so the combined second is a relay loss, not
a single event: the SEEN second is NIC and the 1005 s pre-READY interval
cannot be split into claim wait vs seat work from any record this seat can
read. `notes_of` dropping the event `at` (`burst/supervisor.py:102-106`)
is the in-clone form of the same loss. The claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE legs are likewise NIC (row 2): the board is not in
this clone, and the subject's own brief survives here only as its landed
payload. This is the fifth consecutive cut on this seat (wave216, wave231,
wave241, wave249, this one) reporting the identical SEEN gap.

**F5 — First-try, on four independent legs.** (a) Exactly one mainline
commit names the row id; (b) the landed blob's own CHECK output records a
single suite tail (`5093 passed, 4 skipped, 312 xfailed`, P) with no FIX
restated for this row anywhere in the payload; (c) this brief names no FIX
round for git32 — its only other-open-rows context is the 404-mirror BURST
rows, different seats; (d) the payload carries its READY paragraph in the
sha-free standing form (`:453-460`) and landed as a single 464-line blob
with no second commit — no self-amendment tail was needed (F7). Caveat: a
FIX that never reached a commit would leave no git trace; the claim is "no
FIX evidence on any store this seat can read", which is the same standard
the brief uses.

**F6 — 50.5% of the age is pre-READY, and its interior is still NIC.**
Filed->READY 1005 s vs READY->LANDED 984 s (1.02x). Cohort median
filed->READY is 1165 s against median READY->LANDED 838 s (1.39x, n=14) —
the pre-READY leg is still the larger leg in median, but the subject's two
legs are now near-equal, against wave249's 3000 s vs 1832 s (1.64x) and
wave241's 6842 s vs 1044 s. The trend across three cuts on this seat is
the pre-READY share falling (86.8% -> 62.1% -> 50.5%) as filed->READY
shrinks toward READY->LANDED. But the one measurement that would split the
1005 s into pickup wait vs seat work — the SEEN second — remains the
combined relay of F4, unchanged for the fifth cut on this seat.
Optimising either leg while its interior is unsplit is optimising the
measured share only.

**F7 — The sha-free payload form worked a third time: legs rode in the
blob, the sha stayed out, and the landing needed no amendment tail.** The
audited row's READY paragraph (`studies/git32-wave249-landing-1212.md:453-460`)
names the branch and states the push path reads the sha live at push time,
so the file cannot carry a stale sha; its CHECK legs (`:434-443`) carried
the auditable numbers instead. Result: the landed blob is exactly the
single 464-line commit `358144a` — no sha-restatement tail. The sha
remains pinnable without the payload: the commit subject carries seat +
row id, and the five-way identity of F2 pins `358144a` (M). The builder
sha in the brief (`8051b83c575f`) is a ninth hour's reminder of the
companion rule (S9): builder and landed are different objects, and this
clone holds only the latter. This file's own READY paragraph follows the
same form.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (the seat's standing form): **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence;
**M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 =
re-formed). Ties break on **G**. Scores are judgement on stated criteria,
not measurements; the measurements behind them are F1-F7.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Validate every relayed READY second against the decoded filing instant before it enters any statistic — exclude by name, never average in.** F1: git43's stale 01:30:19Z precedes its filing by 2426 s, would crown it the cohort's slowest landing at 4416 s, and moves both cohort means by 238 s-355 s. The check needs no new record: filing decode (S6) and READY second are both in hand at relay time. A negative or pre-filing READY leg is a relay bug, and printing it beside the cohort table costs one line. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Split READY->commit into batch-wait + in-batch offset in every landing relay line — retire the raw READY->LANDED total as a per-seat number.** F3, third consecutive cut: the subject's 789 s is 789 s wait-for-batch + 0 s in-batch; the cohort's whole 560 s-789 s READY->commit spread is READY-instant vs one batch start, while the batch crosses in 63 s. Wave249's lesson 1 survives unchanged in substance, so it carries the repeat penalty (N=2, re-formed only by the 0 s corner). All three inputs exist at relay time — no hub code change is required to *print* them, only to relay them. | 3 | 5 | 5 | 5 | 2 | **20** |
| 3 | **Export SEEN and READY as two stamped seconds in the relay — the wave231 lesson 1, still open on the fifth consecutive cut.** F4/F6: a 1005 s interval (50.5% of age) unsplittable into pickup wait vs seat work, fifth cut running on this seat. Scored with the repeat penalty stated: N=1 because the ask is unchanged for the fifth time, not because the value dropped — the value is proven by repetition. It carries the table's joint-highest G (4); the repeat penalty, not the value, places it third. | 4 | 5 | 5 | 4 | 1 | **19** |
| 4 | **Record the sweep snapshot cutoff when a READY cohort splits across batches.** F3: the wave249 cohort split 2 + 15 across starts 786 s apart, the fifteen READYing 02:27:17Z-02:32:09Z — 17 s to 309 s after the mini-batch ended — yet all fifteen waited for the 02:40:26Z batch; no record this seat can read states the cutoff, so the split and the 789 s batch-wait term cannot be attributed to snapshot timing vs queue overflow vs checker-close order. Printing one field — the snapshot instant the batch was built from — beside each batch start makes the next split decidable from records that exist today. | 3 | 4 | 3 | 4 | 4 | **18** |
| 5 | **Keep the sha out of the study payload body; carry branch + suite legs in the blob and pin the sha from git.** F7: third consecutive landing in this form (`358144a`, single 464-line blob, no amendment tail), sha pinned five ways from the commit alone; the brief's builder sha `8051b83c575f` is absent from this clone and is not the landed sha (S9). Standing form: READY paragraph names branch, states sha read live at push; CHECK legs carry the numbers. This file's own READY paragraph below follows it. | 3 | 4 | 5 | 5 | 2 | **19** |

**Winner: lesson 1 first — validate relayed READY seconds against filing.**
First executable step: in the writer that emits the per-seat allocation /
landing lines of a refill brief, assert `READY >= filed` per row (filing
from the row-id decode, S6) and print `INVALID` beside any row that fails,
with the negative leg in seconds; red first: a synthesised cohort carrying
one stale READY second from a prior tranche must fail validation and be
excluded by name from the printed medians, not averaged in. Lesson 2's
batch-wait split is the standing form for the landing leg itself; lesson
3's two-stamped-seconds fix is the remaining hub-side change and stays a
joint-highest-G ask; it ranks third only on the stated repeat penalty
(N=1, fifth consecutive cut). Lesson 5 is builder-side standing form,
effective on the next study this seat writes — including this one, whose
READY paragraph below follows it. This study itself is evidence, not
shipped gain (C14): the gain is the next wave measured with validated
seconds and batch starts printed, on weeks no test here saw.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15 brief (t_2612130252325b7b8f): fifteen allocations with SEEN+READY and hub done seconds (git32 done 2026-12-13T02:43:41Z, SEEN+READY 02:27:17Z, builder sha `8051b83c575f`); git43 SEEN+READY stated as in-todo 01:30:19Z; probes 2026-12-13T02:47:23Z + 02:49:52Z OPEN=0; scoped landed >=1140 cycle252 | 2026-12-13 | data (0d) | Rows 3, 5, 10, 13; cohort hub seconds; freezes; F1 |
| S2 | Landed squash `358144af5c933367b9af9ac92ecbc994e0e3b092` (git show / ls-tree / merge-base / --grep, this run): parent `50e7c3a`, committer 2026-12-13T02:40:26Z, 1 file +464/-0, blob `e81f019f` == blob at HEAD `fead2d0`, ancestor exit 0 | 2026-12-13T02:40:26Z | tool/git (0d) | Rows 7-8, 11; F2, F3, F7 |
| S3 | Landed payload `studies/git32-wave249-landing-1212.md` (blob `e81f019f`, 464 lines): STUDY note (`:60-117`), CHECK output + suite tail (`:434-449`), READY paragraph with sha-read-live form (`:453-460`); its own cohort table carries git43 READY 01:30:19Z at `:240` | 2026-12-13 | tool (0d) | Rows 4, 5, 12; F1, F5, F7 |
| S4 | Batch replay this run: `git log` second batch 2026-12-13T02:40:26Z-02:41:29Z = 15 first-parent commits, one file each, contiguous (first `358144a`, last `fead2d0`); mini-batch 02:26:57Z (`55b3ee0`) + 02:27:00Z (`50e7c3a`) on the same history, 786 s gap | 2026-12-13 | tool/git (0d) | Freezes; cohort git seconds; F2, F3 |
| S5 | Push-path + listener code read this run: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); SEEN then READY posted by the push path (`:537-538`) | 2026-12-13 (read this run) | tool (0d) | Rows 3, 5; F4; lesson 3 |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method in `tests/test_fill23_claim_to_land_1210.py` (present this run), validated 2026-12-10 | 2026-12-10 | method (2y) | Every filed instant (row 1); cohort filed column; F1 validation |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds), in tree at HEAD `fead2d0` | 2026-12-13 (in tree) | tool (0d) | Age classes; CHECK |
| S8 | Sibling wave249 cut `studies/git48-wave249-landing-1212.md` (Study date 2026-12-13): same tiered-table form, sweep-window + probe freezes, ranked-lesson scoring | 2026-12-13 | data (0d) | Form precedent; F3 batch-window comparison |
| S9 | SHA discipline `studies/evidence-sha-discipline-1210.md`: a landed commit's SHA is never the READY/builder SHA; three-sha rule (builder / READY / landed kept apart) | 2026-12-11 | tool (60d) | Rows 5, 11; F2, F7; lesson 5 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (freshness run this run,
CHECK output below). Proven math (not counted as a source): all durations,
shares (50.5%, 49.5%, 80.2%, 19.8%), ratios (1.02x, 1.39x), and the cohort
min/median/mean/max over the fourteen valid rows (fifteen for commit->note).

## Risks

- Hub instants (SEEN+READY, LANDED, probes, other-open-rows, scoped landed)
  are brief-relayed (tier B), never read from a live board this run; every
  hub leg inherits that tier. One brief-relayed second (git43's) was
  demonstrably stale (F1); the validation that caught it exists only
  because filing decode is independent — hub seconds with no independent
  clock keep their tier-B risk.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second and the claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE legs
  are NIC (rows 2-3): the 1005 s pre-READY leg cannot be split into pickup
  wait vs seat work, and no branch-create marker was read this run.
- Git43's READY legs are excluded (n=14 valid), not interpolated; its
  true SEEN/READY seconds are NIC in this clone, so its filed->READY leg
  is unknown, not -2426 s. Its commit->note leg (175 s) is measured.
- The 2 + 15 batch split (F3) has no readable cause: snapshot cutoff,
  queue overflow and checker-close order are all consistent with the
  records this seat can read, so none is asserted. Lesson 4 exists because
  of this gap. Git29/git50 READY seconds are likewise NIC here (neither
  is in this brief's allocation).
- The READY legs are tier P (payload quoting itself) and the payload
  deliberately omits the sha (F7); the landed sha rests on M-tier git
  identity instead. A commit-subject/row pairing error would falsify
  rows 7-11 together — the five-way identity is the mitigation.
- "First-try" (F5) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave252-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave252-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave252-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only
  this file added by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave252-landing-1212.md`
  -> **33**, exit 0 (floor >= 5 satisfied, Done-when 1; RED before the
  write: exit 2, file absent — measured this run, checker sub-agent run).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave252-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git32-wave252-landing-1212.md:
  dated=16 oldest=2026-12-10 reference=2026-12-13` (checker sub-agent run).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 184.79s (0:03:04)**, exit 0 (checker sub-agent run this run, verbatim;
  this study adds no code, so the result is the baseline suite, and no check
  was weakened, skipped or re-run to obtain it).
- `git status --porcelain` read beside those runs shows the pre-existing
  unstaged harness `opencode.json` edit (left unstaged, named in Risks) and
  this studies file as this row's only added file. This file is the only
  file this row adds; the authoritative artifact is the committed blob, to
  be verified equal at the squash and at HEAD after landing (the row-8
  check above).

## READY

READY: branch `burst/t_2612130252325b7b8f`; the pushed sha is read live at
push time (`git rev-parse HEAD`, supervisor form `READY burst/<rid> <sha12>`,
`burst/supervisor.py:537-538`) and is never copied into this file, so this
note cannot carry a stale sha (lesson 5 standing form). The study file
`studies/git32-wave252-landing-1212.md` is the only file this row adds; the
brief CHECK, freshness and suite outputs above go on the row note with this
READY, per Done-when 3. Stand-down (Done-when 0): the slug did not exist on
any ref at claim time and no sibling row landed it first.

## FILES

studies/git32-wave252-landing-1212.md (new — this file only)
