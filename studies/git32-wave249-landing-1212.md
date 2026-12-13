# git32 wave249 landing 2026-12-13: this seat's own fill20 row `t_261213003939c31896` landed 3rd of 20 allocated in the 02:00:00Z-02:01:02Z tranche-2 sweep (commit `b983563`, git 01:55:46Z) with a measured READY->LANDED of 1832 s — 1567 s READY->commit + 265 s commit->note — because 1545 s of the 1567 s was batch-wait for the 01:55:24Z lander batch and only 22 s was in-batch queue position: the landing leg is wait-for-next-batch, not seat speed, and 62.1% of the row's age still precedes READY

Slug: `git32-wave249-landing-1212` · Study date: 2026-12-13 · Seat: git32 ·
Subject row: `t_261213003939c31896` (SL-GOAL study fill20, cycle241
replacements — this seat's own just-landed row, hub done
2026-12-13T02:00:11Z) · This row: `t_261213021032a8729c` (SL-GOAL fill20b,
cycle249 replacements, filed 2026-12-13T02:10:32Z decoded).

FILES: studies/git32-wave249-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git32-wave249-landing-1212.md` was absent in this worktree
  (measured this run) and
  `git log --all --oneline -- studies/git32-wave249-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. This seat
  does not stand down.
- Brief CHECK red first (this run, before this write): `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave249-landing-1212.md` exits 2
  (no such file). The measured count on the READY note below is the green run.
- The subject's landing is clean: exactly one `--all --grep` hit for the
  subject row id (`b983563`, this run), one file in that commit. This brief's
  other-open-rows context names only git5 (READY 01:55:35Z, sole tranche-2
  remainder at checker close) — no FIX round and no BURST-404 /
  BRIEF-MIRROR wait is named for git32. The brief's 404-mirror warning
  concerns fill3g seats git1/git4/git21 and arriving fill20 mirrors — other
  rows, cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit, never staged by
  this row (same exclusion as the seat's landed predecessors).

## Freezes (stated, never smoothed)

- Tranche-2 git batch, git clock (tier M, this run): first-parent commits
  2026-12-13T01:55:24Z-01:57:47Z (143 s span, 24 commits: the 20 allocated
  rows plus interleaved git18, git27, git25, git28); the subject `b983563`
  is batch position 5 of 24, allocated position 3 of 20.
- Tranche-2 hub clock (tier B, this brief): hub done 02:00:00Z-02:01:02Z
  (62 s span), twenty allocated seats, git29 first at 02:00:00Z and git3
  last at 02:01:02Z; the subject is 3rd at 02:00:11Z. Hub-vs-git offset for
  the subject: 265 s (D).
- Leader recount after the sweep (tier B): probes 02:04:48Z + 02:07:27Z,
  OPEN=0 on each of the twenty seats (identical zero-set on both probes).
- Earlier same-cycle git batches on this clone's first-parent history
  (tier M, this run): batch starts 01:25:43Z, 01:40:22Z and 01:55:24Z —
  the cohort's READYs (01:28:55Z-01:32:36Z, plus git44 at 01:39:39Z) precede
  the 01:40:22Z batch start, yet no allocated row is in that batch (why:
  NIC, F3).
- Clone HEAD freeze: `5134f49200b3c7dba49794e5ae25cb9c43a658cf`, committer
  2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z (tier M); every M cell
  below was read at that HEAD.
- My own row filed 2026-12-13T02:10:32Z (row-id decode, tier D) — after the
  subject's flip, which is why this study exists. Audit freeze
  2026-12-13T02:18:44Z (`date -u`, this run).
- Everything below is true only at its stated freeze. The brief's other
  open-row context (git5 READY pending lander 01:55:35Z; scoped landed
  >=1098 cycle249; restore targets open >=50, every-seat >=1) is tier B,
  quoted and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that
path does not exist here (`ls tools/test_study_door.py` exit 2, this run;
`tools/` carries only `study_freshness_check.py`), so per the seat precedent
the note ships inside the deliverable. It is not claimed that the named door
test passes.

- **ASKS:** fill20b git32 allocation: audit this seat's own just-landed row
  `t_261213003939c31896` (hub done 2026-12-13T02:00:11Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first).
- **BEST:** Extend this seat's own audit chain (wave216 -> wave231 ->
  wave241 -> this cut) instead of rebuilding the method. The subject's
  landed artefact `studies/git32-wave241-landing-1212.md` is the previous
  cut of this same chain and its payload form (branch + suite legs in the
  blob, sha read live at push, `:406-415`) is the standing form this cut
  re-tests. New question the wave241 cut leaves open: wave241 proved
  READY->LANDED is a FIFO pacing identity (READY/commit/hub orders
  identical 20/20) with the queue term inside the commit cluster. This
  cut's cohort READY'd in a tight cluster (01:28:55Z-01:32:36Z for 16 of
  17 stated rows) but its git batch did not start until 01:55:24Z — does
  the READY->commit leg split into wait-for-next-batch vs in-batch
  position, and which term dominates?
- **DATA:** Measured this run at HEAD `5134f49` (committer 02:16:05Z).
  Subject commit `b983563fd84917b06d8d88cc1066af1838df0c1b` (committer
  2026-12-13T01:55:46Z), parent `7e2b584` (git27, batch position 4 of 24),
  one file `studies/git32-wave241-landing-1212.md` +419/-0, blob
  `31f2e99867dbb7eb741c1f84d3dbc8e0f6935413` identical at the sha and at
  HEAD, ancestor of HEAD (exit 0), exactly one `--all --grep` hit.
  Tranche-2 replay this run: 24 first-parent commits 01:55:24Z-01:57:47Z,
  one file each, contiguous; all 20 allocated row ids found in the window.
  Row-id decodes: first 12 digits as YYMMDDHHMMSS UTC (method
  `tests/test_fill23_claim_to_land_1210.py`, present this run). All leg
  arithmetic computed this run in stdlib `datetime` on labelled inputs.
  Hub seconds come from this brief only — tier B, never re-measured here.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) verify the landing
  five ways (grep count, stat, ancestor, blob-at-sha vs HEAD, parent);
  (3) grade the chain per leg with a tier per cell, using the landed
  payload's own READY/CHECK legs as tier P; (4) compute the legs, split
  READY->commit into batch-wait + in-batch offset, and measure the stated
  cohort (READY->LANDED over the 17 rows whose READY second the brief
  states; the 3 SL-PLAN rows contribute commit/hub seconds only);
  (5) findings, >=5 dated sources, ranked conclusion with the winner's
  first executable step; (6) brief CHECK + freshness + full suite via the
  checker sub-agent.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave249-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and LANDED sha `b983563` (M); READY->LANDED stated as
  the measured 1832 s with both terms and the batch split; cohort
  distribution with n, positions and both clock spans; >=5 dated sources
  inside thresholds (freshness exit 0); ranked conclusion winner first;
  committed diff lists only this studies file; full suite green with its
  count on the READY note.

## Question

The subject row is this seat's own fill20 row, READY at 2026-12-13T01:29:39Z
(brief, combined SEEN+READY) and flipped done at 2026-12-13T02:00:11Z (brief)
as the 3rd flip of twenty allocated seats in the tranche-2 sweep whose git
batch ran 01:55:24Z-01:57:47Z (24 commits) and whose hub clock ran
02:00:00Z-02:01:02Z. What is its true note chain, what is its honest
READY->LANDED, was it first-try, and where did its 4832 s of age actually go?

Answer, up front: the landing is on main and verified five ways (F1); the
chain is complete at the ends and combined in the middle — filed
2026-12-13T00:39:39Z, SEEN+READY 01:29:39Z, commit 01:55:46Z, LANDED
02:00:11Z, with the SEEN's own second and any claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE legs NIC in this clone (F2); **READY->LANDED is a
measured 1832 s (30m32s), 15th-shortest of 17 stated against a median of
1780 s**, split 1567 s READY->commit + 265 s commit->note, and the 1567 s
splits further into 1545 s batch-wait + 22 s in-batch (F3); the row is
**first-try** (F4); **62.1% of its age precedes READY** (F5); and the
sha-free payload form landed a second time with no amendment tail (F6). The
load-bearing gaps: the pre-READY interval is still one combined second
(F2/F5), and the cohort's READYs missed the 01:40:22Z batch for a reason no
record this seat can read states (F3).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `5134f49`),
**B** (brief-relayed: this row's fill20b brief; the hub board is not in this
clone), **D** (derived: row-id decode, or stdlib `datetime` subtraction on
labelled inputs), **P** (quoted by the landed payload itself) or **NIC**
(searched for, not found; never interpolated). Two clocks are kept apart:
`commit_at` (committer UTC, M) and `note_at` (hub note, B). Landing
equivalence is tested five ways: `--all --grep` hit count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the sha vs at HEAD, parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261213003939c31896` (id digits `261213003939`) | 2026-12-13T00:39:39Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE legs | NIC in this clone (board not in clone, `.gitignore` covers `.superleader/`; no note text for this row readable this run) | NIC | Nothing — stated, not interpolated | Seat start; whether a 404-mirror wait occurred (F2) |
| 3 | SEEN note (pytest line, posted by the push path) | not separated from READY in this brief; one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 01:29:39Z; the push path posts `SEEN:` then `READY` itself (`burst/supervisor.py:537-538`, read this run) | The SEEN's own second, hence claim-wait vs work split |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git32-wave241-landing-1212.md:54-105`) | P (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent here |
| 5 | READY note (at/by/sha) | **at 2026-12-13T01:29:39Z** (B); by the git32 seat; payload READY paragraph names branch `burst/t_261213003939c31896` and states the sha is read live at push time, never copied into the file (`studies/git32-wave241-landing-1212.md:406-415`); payload CHECK legs record suite tail `5093 passed, 4 skipped, 312 xfailed` (`:395-398`) | B (at) / P (legs) | The row self-flagged READY naming its branch, 1567 s before its landed commit (D) | The sha from the payload — by design there; pinned by git instead (row 7) |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row (its other-open-rows context names git5's pending READY only); exactly one mainline commit names the row id (M) | B negative / M negative | No hold condition fired for this row at the 02:18:44Z freeze | A first-try PASS by itself — see F4 for the full evidence set |
| 7 | Landed commit naming seat git32 + row id | **`b983563fd84917b06d8d88cc1066af1838df0c1b`**, exactly one `--all --grep` hit, committer 2026-12-13T01:55:46Z, parent `7e2b584` (git27, batch position 4 of 24), one file `studies/git32-wave241-landing-1212.md` +419/-0 | M | This wave's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `31f2e99867dbb7eb741c1f84d3dbc8e0f6935413` identical at `b983563:studies/git32-wave241-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Batch membership of the landed commit | batch 01:55:24Z-01:57:47Z, 24 first-parent commits, contiguous (first `ec7c516` git29, last `2f0206f` git3); subject is batch position 5 of 24 | M | The commit's lander sweep and its in-batch offset (22 s after batch start, D) | Why the sweep started at 01:55:24Z, or which READYs its snapshot cut included (F3) |
| 10 | Hub LANDED flip | 2026-12-13T02:00:11Z — **3rd of 20 allocated** flips (git29 first 02:00:00Z, git3 last 02:01:02Z) | B (brief) | Position on the hub clock; commit->note 265 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `b983563` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0), recorded in the landed file's own CHECK output (`studies/git32-wave241-landing-1212.md:395-398`) | P (in blob) | The row landed green; a pre-land FIX round would have shown as a second commit or a hold — none exist | A count at an arbitrary later commit |
| 13 | Leader OPEN=0 probes | 02:04:48Z and 02:07:27Z, OPEN=0 on each of the twenty seats (both stated as seconds) | B | The seat was zeroed by this sweep, hence this fill20b study exists | Scope beyond the twenty seats |
| 14 | Audit freeze for this study | HEAD `5134f49` committer 02:16:05Z; audit freeze 2026-12-13T02:18:44Z | M | The state every M cell above was read at | Any hub-side state after 02:00:11Z |

Read strictly: rows 7-9 are the strongest facts (M). Row 5's legs are tier
P — the payload quoting itself — with one deliberate omission: no sha in
the body (F6). Row 3 is the weak leg: one combined second for two distinct
notes the push path posts separately (`burst/supervisor.py:537-538`).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 5) | **3000 s (50m00s)** | D -> B | D; the pre-READY interval, internally unsplit (row 3) |
| READY -> batch start (5 -> 9) | **1545 s (25m45s)** | B -> M | D; wait for the 01:55:24Z lander batch — the dominant landing term (F3) |
| batch start -> landed commit (9 -> 7) | **22 s** | M -> M | D; in-batch queue offset (position 5 of 24) |
| READY -> landed commit (5 -> 7) | **1567 s (26m07s)** | B -> M | D; 1545 s batch-wait + 22 s in-batch |
| landed commit -> LANDED note (7 -> 10) | **265 s (4m25s)** | M -> B | D; the sweep leg |
| **READY -> LANDED (total, 5 -> 10)** | **1832 s (30m32s)** | B -> B | **measured** — both seconds stated (5, 10); 15th-shortest of 17 stated, median 1780 s |
| filed -> LANDED note (1 -> 10) | 4832 s (1h20m32s) | D -> B | D; a total, not a work time |

The subject's landing leg is batch-wait-dominated: 1545 s of its 1567 s
READY->commit leg (98.6%) elapsed before the lander batch even started, and
the batch itself crossed 24 commits in 143 s. This re-forms the wave241
identity: there the queue term lived inside a 125 s cluster because the
cluster started ~13 min after the last READY; here the cohort's READYs all
precede the batch by 22+ min, so position inside the batch is worth at most
143 s while batch-wait is worth 1545 s. The queue term is 85.5% of this
row's READY->LANDED only if batch-wait is counted as queue — split out, the
terms are 84.3% batch-wait, 1.2% in-batch, 14.5% sweep (D).

Pre-READY share: 3000 / 4832 = 62.1% of the subject's age precedes READY;
the landing leg is 37.9%. The share fell from the wave241 cut's 86.8% on
both legs moving: filed->READY shrank from 6842 s to a round 3000 s while
READY->LANDED grew from 1044 s to 1832 s on the batch-wait term (F3/F5).

## Cohort — the twenty stated rows of tranche 2 (hub seconds B; git seconds M; filed D)

Seventeen rows carry a stated SEEN+READY second in this brief; the three
SL-PLAN rows (git3/git6/git7) state hub done seconds only, so their READY
legs are NIC and they enter only the commit/hub positions and the
commit->note leg. Over the 17 stated rows: READY->LANDED min 1276 s (git44,
READY last at 01:39:39Z), median 1780 s, mean 1755.5 s, max 1865 s (git29,
READY first at 01:28:55Z). Filed->READY over the 17: min 1316 s (git44),
median 3080 s, mean 3126.2 s, max 4740 s (git43); the subject's 3000 s is
5th-shortest of 17. READY->commit over the 17: median 1545 s, range
1073 s (git44) to 1589 s (git29 and git40) — every row's batch-wait term is
its READY->commit minus its in-batch offset (0 s to 128 s across the
batch), so batch-wait alone spans 945 s (git44) to 1589 s. Commit->note over
all 20 allocated rows: median 241 s (17 stated rows), range 203 s-276 s;
the 3 SL-PLAN rows read 195 s (git3), 202 s (git6), 197 s (git7).

The load-bearing cohort fact, second consecutive cut on this seat:
**READY order, commit order and hub-flip order are the same sequence for
every row that carries all three seconds** (17/17, ties at git31/git36
01:30:57Z and git45/git46 01:31:07Z resolving in the same order on both
later clocks; the 3 SL-PLAN rows keep commit/hub concordance at the tail).
But the spread is no longer position-inside-the-cluster: the git batch
crosses in 143 s while READY->LANDED spans 1276 s-1865 s, so the leg is a
function of READY instant vs the fixed batch start — earliest READY
(git29) pays the longest wait, latest READY (git44) the shortest, and the
subject (3rd READY) lands 52 s above the cohort median. Any per-seat speed
reading of the raw leg, without the READY instant and the batch start beside
it, is the pacing identity mistaken for performance.

| Seat | filed (D) | SEEN+READY (B) | commit (M) | LANDED (B) | filed->READY (D) | READY->LANDED (D) |
|---|---|---|---|---|---|---|
| git29 | 01:03:27Z | 01:28:55Z | 01:55:24Z | 02:00:00Z | 1528 s | 1865 s |
| git40 | 00:39:51Z | 01:28:58Z | 01:55:27Z | 02:00:02Z | 2947 s | 1864 s |
| **git32 (subject)** | **00:39:39Z** | **01:29:39Z** | **01:55:46Z** | **02:00:11Z** | **3000 s** | **1832 s** |
| git47 | 01:03:28Z | 01:29:54Z | 01:55:50Z | 02:00:13Z | 1586 s | 1819 s |
| git41 | 00:39:53Z | 01:30:09Z | 01:55:54Z | 02:00:19Z | 3016 s | 1810 s |
| git43 | 00:11:19Z | 01:30:19Z | 01:55:58Z | 02:00:22Z | 4740 s | 1803 s |
| git50 | 00:23:02Z | 01:30:35Z | 01:56:13Z | 02:00:27Z | 4053 s | 1792 s |
| git39 | 00:39:50Z | 01:30:53Z | 01:56:30Z | 02:00:33Z | 3063 s | 1780 s |
| git31 | 00:39:37Z | 01:30:57Z | 01:56:34Z | 02:00:35Z | 3080 s | 1778 s |
| git36 | 00:39:45Z | 01:30:57Z | 01:56:49Z | 02:00:38Z | 3072 s | 1781 s |
| git45 | 00:22:57Z | 01:31:07Z | 01:57:06Z | 02:00:40Z | 4090 s | 1773 s |
| git46 | 00:22:59Z | 01:31:07Z | 01:57:11Z | 02:00:43Z | 4088 s | 1776 s |
| git34 | 00:39:42Z | 01:31:30Z | 01:57:16Z | 02:00:45Z | 3108 s | 1755 s |
| git37 | 00:39:46Z | 01:31:53Z | 01:57:21Z | 02:00:48Z | 3127 s | 1735 s |
| git48 | 00:23:00Z | 01:32:24Z | 01:57:24Z | 02:00:51Z | 4164 s | 1707 s |
| git38 | 00:39:48Z | 01:32:36Z | 01:57:28Z | 02:00:53Z | 3168 s | 1697 s |
| git44 | 01:17:43Z | 01:39:39Z | 01:57:32Z | 02:00:55Z | 1316 s | 1276 s |
| git6 | 01:45:52Z | — (NIC) | 01:57:36Z | 02:00:58Z | — | — |
| git7 | 01:45:52Z | — (NIC) | 01:57:43Z | 02:01:00Z | — | — |
| git3 | 01:45:51Z | — (NIC) | 01:57:47Z | 02:01:02Z | — | — |

All instants are 2026-12-13 (D decode for filed; B for READY/LANDED; M for
commit). Table order is hub-done order, which equals READY order (17 stated
rows) and commit order (20/20 allocated) — the concordance stated above.
Git column read this run from the batch `git log` (24 commits,
01:55:24Z-01:57:47Z, contiguous first-parent; interleaved non-allocated
git18/git27/git25/git28 omitted from the table, counted in the span).

## Findings

**F1 — The landing is verified five ways, and the subject sits 3rd of 20
allocated on both clocks (5th of 24 in its git batch).** One `--all --grep`
hit (`b983563`), one file +419/-0, parent `7e2b584` (git27, batch position
4), blob `31f2e998` identical at the sha and at HEAD `5134f49`, ancestor of
HEAD (exit 0). Hub flip 02:00:11Z is 3rd of 20 allocated, commit 01:55:46Z
is 3rd of 20 allocated — the pairing rests on the row id in the commit
subject, not on clock proximity.

**F2 — The chain is complete at the ends, combined in the middle, and its
front legs are NIC in this clone.** Filed 2026-12-13T00:39:39Z (D),
SEEN+READY one combined second 01:29:39Z (B), commit 01:55:46Z (M), LANDED
02:00:11Z (B). The push path posts SEEN and READY as two notes
(`burst/supervisor.py:537-538`), so the combined second is a relay loss, not
a single event: the SEEN second is NIC and the 3000 s pre-READY interval
cannot be split into claim wait vs seat work from any record this seat can
read. `notes_of` dropping the event `at` (`burst/supervisor.py:102-106`)
is the in-clone form of the same loss. The claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE legs are likewise NIC (row 2): the board is not in
this clone, and the subject's own brief survives here only as its landed
payload. This is the fourth consecutive cut on this seat (wave216, wave231,
wave241, this one) reporting the identical SEEN gap.

**F3 — READY->LANDED is a measured 1832 s, split 1545 s batch-wait + 22 s
in-batch + 265 s sweep, and the split is the batch start, not speed.** The
cohort proves the re-formed identity three ways: READY/commit/hub orders
are the same sequence for all 17 stated rows; the leg extremes are the
READY-instant extremes (first READY git29 longest at 1865 s, last stated
READY git44 shortest at 1276 s); and the whole READY->commit spread
(1073 s-1589 s) is explained by READY instant vs the single batch start
01:55:24Z, since the batch itself crosses in 143 s. The open sub-question
this cut surfaces and cannot close: first-parent history shows earlier
batches starting 01:25:43Z and 01:40:22Z (M), and 16 of the 17 cohort READYs
(01:28:55Z-01:32:36Z) precede the 01:40:22Z batch by up to 686 s — yet none
of the twenty allocated rows is in that batch. No snapshot/cutoff record is
readable in this clone, so the missed-batch cause stays NIC; what is
measured is only that these READYs were not in the 01:40 batch and were in
the 01:55 batch. Rewarding "shortest READY->LANDED" would reward READYing
just before a batch snapshot — git44's 1276 s is that artefact.

**F4 — First-try, on four independent legs.** (a) Exactly one mainline
commit names the row id; (b) the landed blob's own CHECK output records a
single suite tail (`5093 passed, 4 skipped, 312 xfailed`, P) with no FIX
restated for this row anywhere in the payload; (c) this brief names no FIX
round for git32 — its only other-open-row READY is git5's, a different seat;
(d) the payload carries its READY paragraph in the sha-free standing form
(`:406-415`) and landed as a single 419-line blob with no second commit —
no self-amendment tail was needed (F6). Caveat: a FIX that never reached a
commit would leave no git trace; the claim is "no FIX evidence on any store
this seat can read", which is the same standard the brief uses.

**F5 — 62.1% of the age is pre-READY, and its interior is still NIC.** Filed
->READY 3000 s vs READY->LANDED 1832 s (1.64x). Cohort median filed->READY
is 3080 s against median READY->LANDED 1780 s (1.73x, n=17) — the pre-READY
leg is still the larger leg, but no longer by wave241's 7.2x: this subject
filed->READY in roughly half its wave241-subject interval (3000 s vs
6842 s) while its landing leg grew on batch-wait (F3). But the one
measurement that would split the 3000 s into pickup wait vs seat work — the
SEEN second — remains the combined relay of F2, unchanged for the fourth
cut on this seat. Optimising either leg while its interior is unsplit is
optimising the measured share only.

**F6 — The sha-free payload form worked a second time: legs rode in the
blob, the sha stayed out, and the landing needed no amendment tail.** The
audited row's READY paragraph (`studies/git32-wave241-landing-1212.md:406-415`)
names the branch and states the push path reads the sha live at push time,
so the file cannot carry a stale sha; its CHECK legs (`:389-398`) carried
the auditable numbers instead. Result: the landed blob is exactly the
single 419-line commit `b983563` — no sha-restatement tail of the kind the
wave216 form required. The sha remains pinnable without the payload: the
commit subject carries seat + row id, and the five-way identity of F1 pins
`b983563` (M). Auditability survived the omission; the stale-sha failure
mode did not survive it either. This file's own READY paragraph follows the
same form.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (the seat's standing form): **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence;
**M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 =
re-formed). Ties break on **G**. Scores are judgement on stated criteria,
not measurements; the measurements behind them are F1-F6.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Split READY->commit into batch-wait + in-batch offset in every landing relay line — retire the raw READY->LANDED total as a per-seat number.** F3: the subject's 1567 s is 1545 s wait-for-batch + 22 s in-batch; the cohort's whole 1073 s-1589 s READY->commit spread is READY-instant vs one batch start, while the batch crosses in 143 s. Wave241's lesson 1 (position + sub-legs) survives but is re-formed by this cut: position inside the batch is now the minor term, so the relay must print the batch start (or batch id) beside each READY->commit leg. All three inputs (hub READY seconds, batch start from `git log`, hub flip seconds) exist at relay time — no hub code change is required to *print* them, only to relay them. | 3 | 5 | 5 | 5 | 5 | **23** |
| 2 | **Keep the sha out of the study payload body; carry branch + suite legs in the blob and pin the sha from git.** F6: second consecutive landing in this form (`b983563`, single 419-line blob, no amendment tail), sha pinned five ways from the commit alone. Standing form: READY paragraph names branch, states sha read live at push; CHECK legs carry the numbers. This file's own READY paragraph below follows it. | 3 | 4 | 5 | 5 | 3 | **20** |
| 3 | **Export SEEN and READY as two stamped seconds in the relay — the wave231 lesson 1, still open on the fourth consecutive cut.** F2/F5: a 3000 s interval (62.1% of age) unsplittable into pickup wait vs seat work, fourth cut running on this seat. Scored with the repeat penalty stated: N=1 because the ask is unchanged for the fourth time, not because the value dropped — the value is proven by repetition. It carries the table's highest G (4); the repeat penalty, not the value, places it third. | 4 | 5 | 5 | 4 | 1 | **19** |
| 4 | **Record the sweep snapshot cutoff when a READY cohort misses a batch.** F3: 16 cohort READYs precede the 01:40:22Z batch start by up to 686 s, yet the cohort landed in the 01:55:24Z batch; no record this seat can read states the cutoff, so the miss is unauditable and the 1545 s batch-wait term cannot be attributed to snapshot timing vs queue overflow vs checker-close order. Printing one field — the snapshot instant the batch was built from — beside the batch start makes the next miss decidable from records that exist today. | 3 | 4 | 3 | 4 | 4 | **18** |
| 5 | **Report both leg medians every wave and work the larger leg.** This wave: median filed->READY 3080 s vs median READY->LANDED 1780 s (1.73x, n=17) — against wave241's 7587.5 s vs 1053 s (7.2x). The ratio itself moved because both legs moved (subject filed->READY halved, landing leg grew on batch-wait); a fleet change aimed at row age should be sized against whichever median is larger *this* wave, measured with position and batch start printed (lesson 1), not against a standing assumption that the pre-READY leg dominates. | 3 | 3 | 5 | 3 | 3 | **17** |

**Winner: lesson 1 first — batch-wait + in-batch offset in the relay line.**
First executable step: in the writer that emits the per-seat allocation /
landing lines of a refill brief, append three fields derivable from records
that already exist at write time — the seat's batch start instant, its
in-batch offset seconds, and its batch-wait seconds (`READY->commit` minus
offset) — red first: a synthesised two-batch wave whose raw READY->LANDED
totals crown the seat that READY'd just before a snapshot must fail to read
as a speed result once batch-wait is printed beside each total. Lesson 3's
two-stamped-seconds fix is the remaining hub-side change and stays the
highest-G ask; it ranks third only on the stated repeat penalty (N=1, fourth
consecutive cut). Lesson 2 is builder-side standing form, effective on the
next study this seat writes — including this one, whose READY paragraph
below follows it. This study itself is evidence, not shipped gain (C14):
the gain is the next wave measured with batch start and split seconds, on
weeks no test here saw.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20b brief (t_261213021032a8729c): twenty allocations with SEEN+READY and hub done seconds (git32 done 2026-12-13T02:00:11Z, SEEN+READY 01:29:39Z); probes 2026-12-13T02:04:48Z + 02:07:27Z OPEN=0; git5 READY pending 01:55:35Z; scoped landed >=1098 cycle249 | 2026-12-13 | data (0d) | Rows 3, 5, 10, 13; cohort hub seconds; freezes |
| S2 | Landed squash `b983563fd84917b06d8d88cc1066af1838df0c1b` (git show / ls-tree / merge-base / --grep, this run): parent `7e2b584`, committer 2026-12-13T01:55:46Z, 1 file +419/-0, blob `31f2e998` == blob at HEAD `5134f49`, ancestor exit 0 | 2026-12-13T01:55:46Z | tool/git (0d) | Rows 7-8, 11; F1, F3, F6 |
| S3 | Landed payload `studies/git32-wave241-landing-1212.md` (blob `31f2e998`, 419 lines): STUDY note (`:54-105`), CHECK output + suite tail (`:389-398`), READY paragraph with sha-read-live form (`:406-415`) | 2026-12-13 | tool (0d) | Rows 4, 5, 12; F4, F6 |
| S4 | Tranche-2 batch replay this run: `git log` 2026-12-13T01:55:24Z-01:57:47Z = 24 first-parent commits, one file each, contiguous (first `ec7c516`, last `2f0206f`); earlier batch starts 01:25:43Z / 01:40:22Z on the same history | 2026-12-13 | tool/git (0d) | Freezes; cohort git seconds; F1, F3 |
| S5 | Push-path + listener code read this run: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); SEEN then READY posted by the push path (`:537-538`) | 2026-12-13 (read this run) | tool (0d) | Rows 3, 5; F2; lesson 3 |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method in `tests/test_fill23_claim_to_land_1210.py` (present this run), validated 2026-12-10 | 2026-12-10 | method (2y) | Every filed instant (row 1); cohort filed column |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds), in tree at HEAD `5134f49` | 2026-12-13 (in tree) | tool (0d) | Age classes; CHECK |
| S8 | Sibling wave247 cut `studies/git35-wave247-landing-1212.md` (Study date 2026-12-12): same tiered-table form, sweep-window + probe freezes, ranked-lesson scoring | 2026-12-12 | data (1d) | Form precedent; F3 batch-window comparison |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (freshness run this run,
CHECK output below). Proven math (not counted as a source): all durations,
shares (62.1%, 37.9%, 98.6%, 84.3%, 1.2%, 14.5%), ratios (1.64x, 1.73x), and
the cohort min/median/mean/max over the seventeen stated rows.

## Risks

- Hub instants (SEEN+READY, LANDED, probes, other-open-rows, scoped landed)
  are brief-relayed (tier B), never read from a live board this run; every
  hub leg inherits that tier.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second and the claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE legs
  are NIC (row 2-3): the 3000 s pre-READY leg cannot be split into pickup
  wait vs seat work, and no branch-create marker was read this run.
- The 3 SL-PLAN rows (git3/git6/git7) state no READY second in this brief;
  their filed->READY and READY->LANDED legs are excluded (n=17 stated), not
  interpolated. Their commit->note legs (195 s-202 s) are measured.
- The missed 01:40:22Z batch (F3) has no readable cause: snapshot cutoff,
  queue overflow and checker-close order are all consistent with the
  records this seat can read, so none is asserted. Lesson 4 exists because
  of this gap.
- git31/git36 READYs tie at 01:30:57Z and git45/git46 at 01:31:07Z; their
  relative READY order is therefore unstated, but both later clocks resolve
  the ties in the same order — no finding depends on the tie-break.
- The READY legs are tier P (payload quoting itself) and the payload
  deliberately omits the sha (F6); the landed sha rests on M-tier git
  identity instead. A commit-subject/row pairing error would falsify
  rows 7-11 together — the five-way identity is the mitigation.
- "First-try" (F4) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave249-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave249-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave249-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only
  this file added by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave249-landing-1212.md`
  -> **31**, exit 0 (floor >= 5 satisfied, Done-when 1; RED before the
  write: exit 2, file absent — measured this run, checker sub-agent run).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave249-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git32-wave249-landing-1212.md:
  dated=15 oldest=2026-12-10 reference=2026-12-13` (checker sub-agent run).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 223.96s (0:03:43)**, exit 0 (checker sub-agent run this run, verbatim;
  this study adds no code, so the result is the baseline suite, and no check
  was weakened, skipped or re-run to obtain it).
- `git status --porcelain` read beside those runs shows the pre-existing
  unstaged harness `opencode.json` edit (left unstaged, named in Risks) and
  this studies file as this row's only added file. This file is the only
  file this row adds; the authoritative artifact is the committed blob, to
  be verified equal at the squash and at HEAD after landing (the row-8
  check above).

## READY

READY: branch `burst/t_261213021032a8729c`; the pushed sha is read live at
push time (`git rev-parse HEAD`, supervisor form `READY burst/<rid> <sha12>`,
`burst/supervisor.py:537-538`) and is never copied into this file, so this
note cannot carry a stale sha (lesson 2 standing form). The study file
`studies/git32-wave249-landing-1212.md` is the only file this row adds; the
brief CHECK, freshness and suite outputs above go on the row note with this
READY, per Done-when 3. Stand-down (Done-when 0): the slug did not exist on
any ref at claim time and no sibling row landed it first.

## FILES

studies/git32-wave249-landing-1212.md (new — this file only)
