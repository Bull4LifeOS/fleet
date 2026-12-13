# git37 wave259b landing 2026-12-13: seat git37's fill22b row t_261213035721e7ad6a closes with READY->LANDED only bounded [179, 1102] s (READY second NIC in this brief; SEEN 04:29:14Z stated separately, 805 s after the last pooled READY), last (10th) of 10 on both the commit and done clocks in the 04:46:41Z-04:47:36Z sweep (tier B), its landed artefact (`aa0879d`, the wave256 study) reproducing its named CHECK numbers verbatim at this HEAD and recomputing 6 of 6 printed weighted scores exactly — while the pooled n=9 cohort shows queue median 1701 s against sweep median 360 s, a total median of 2053 s (5.7x the sweep median), and identical READY/commit/done orders (36 of 36 pairs)

Study date: 2026-12-13 · Seat: git37 · Subject row: `t_261213035721e7ad6a`
(SL-GOAL fill22b, cycle256 replacements — this seat's own just-landed row, hub
done 2026-12-13T04:47:36Z, landed as commit `aa0879d`) · This row:
`t_261213045506e43f37` (SL-GOAL fill10b, cycle259 replacements, filed
2026-12-13T04:55:06Z decoded).

FILES: studies/git37-wave259b-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git37-wave259b-landing-1212.md` was absent in this worktree (`ls`
  exit 2) and `git log --all --oneline -- studies/git37-wave259b-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. This seat does
  not stand down.
- Brief CHECK red first (2026-12-13, before this write):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave259b-landing-1212.md`
  exits 2 (no such file). The measured count on the READY note below is the
  green run.
- The subject row's landing is clean: exactly one `--all --grep` commit names
  the row id (the landed commit on main), one file in it, and this brief
  names no FIX round for git37. No brief-not-readable / BRIEF-MIRROR wait
  applies to this seat; the BURST 404-mirror claimed rows are other rows,
  cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit (`git status` at
  run start), never staged by this row.

## Freezes (stated, never smoothed)

- Subject row filed 2026-12-13T03:57:21Z (row-id decode, tier D).
- SEEN note 2026-12-13T04:29:14Z (tier B, this brief). READY second: not
  stated in this brief ("READY per notes"); tier NIC. Landed commit
  committer 2026-12-13T04:44:37Z (tier M, `aa0879d`:
  `2026-12-12T23:44:37-05:00`); hub LANDED/done flip 2026-12-13T04:47:36Z
  (tier B) — 179 s after the landed commit.
- Sweep (tier B, this brief): the ten allocated seats' done flips run
  04:46:41Z-04:47:36Z (55 s span, from the allocation lines). Their landed
  commits run 04:40:41Z-04:44:37Z (236 s span, tier M, this run); the nine
  rows with stated SEEN+READY seconds pass READY>=filed and READY'd
  04:11:51Z-04:15:49Z (238 s span, tier B). git37 is last on both the
  commit and done clocks.
- Leader probes (tier B, this brief): 04:50:16Z and 04:52:22Z, OPEN=0 on the
  identical zero-set on each probe. Both probes follow this subject's flip
  (by 160 s and 286 s, F7).
- Clone HEAD freeze: `aa0879d1fec5106a736b54768d82127ce755d83f`, committer
  2026-12-13T04:44:37Z (git, tier M) — the subject's own landed commit, 179 s
  *before* its hub done flip; audit run 2026-12-13 starting 05:04:54Z
  (`date -u`, this run, 1217 s after the HEAD committer); baseline full
  suite at this HEAD before the first edit returned the counts carried in S9.
- This row filed 2026-12-13T04:55:06Z (decode, tier D) — 450 s after the
  subject's LANDED flip, which is why this study exists.
- Brief context at cycle259 (tier B, quoted not re-measured): BURST rows
  claimed/todo on 404-mirror (fill25/fill7e briefs); scoped landed >=1239
  (cycle259); restore target open >=50 and every-seat >=1.

## STUDY note (5 parts, FIRST-GO, before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, FIRST-GO line, this checkout)
names `tools/test_study_door.py` as this note's check; that path does not
exist here (`ls` exit 2 this run; `tools/` holds only
`study_freshness_check.py`), so per this seat's standing precedent
(`studies/git37-wave256-landing-1212.md:66-71`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill10b git37 allocation: audit this seat's own just-landed row
  `t_261213035721e7ad6a` (hub done 2026-12-13T04:47:36Z; SEEN 04:29:14Z
  separate, READY per notes) from hub row/note evidence to dated sources
  plus one ranked conclusion: its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >=5
  dated sources and a ranked fleet lesson (first = do first). One new
  file, this slug; nothing else changes.
- **BEST:** extend this seat's own wave256 method rather than importing a
  sibling's form: verify the landing from git (this cycle one landed commit
  per row, ten rows parent-chained contiguously onto main, branch refs
  pruned so branch-vs-landed blob equality collapses to landed-vs-HEAD),
  keep the two clocks apart, recompute every derived leg and the subject
  artefact's own printed scores from labelled inputs, then re-run the
  subject artefact's named CHECK commands at the current HEAD and grade
  its numbers separately from its prose. New this cut: where the brief
  states a separate SEEN second but no READY second (this seat again),
  READY->LANDED is reported as conditional bounds [landed->done,
  SEEN->done], never pointed by substituting SEEN or a commit for READY;
  and every brief-relayed READY second is validated READY >= filed before
  pooling (all 9 pass this cycle; closest git43 by 865 s). No new tool.
- **DATA:** measured this run at HEAD `aa0879d` (committer 04:44:37Z on
  2026-12-13, the subject's own landed commit). Subject landed commit
  `aa0879d1fec5106a736b54768d82127ce755d83f` (committer 04:44:37Z), parent
  `85455dd` (git26-wave256 landed, measured), one file
  `studies/git37-wave256-landing-1212.md` +544/-0, blob
  `6d66131d45d6ef22925c75f2fcb31ef387c12ca4` identical at the landed commit,
  at HEAD and at `origin/main`, empty diff to HEAD (0 bytes), ancestor of
  HEAD and of `origin/main` (exit 0), exactly one `--all --grep` hit for the
  subject row, and no surviving seat branch ref (`git branch -a` for the row
  id: none). The ten brief-carried rows form one contiguous parent chain
  (git43 `ead2a1a` on `d113644`, then git30, git23, git28, git48, git34,
  git25, git24, git26, git37): committer span 04:40:41Z-04:44:37Z, done span
  04:46:41Z-04:47:36Z, subject at position 10 of 10 on both the commit and
  done clocks. Subject artefact CHECK re-run at HEAD:
  `studies/git37-wave256-landing-1212.md` greps 39 date lines and freshens
  exit 0 with `dated=11 oldest=2026-12-13 reference=2026-12-13` — both
  verbatim against its in-blob READY line; its six printed weighted scores
  recompute 6/6 exact at weights 0.40/0.30/0.30 (this run); baseline suite
  at this HEAD before any edit: `5093 passed, 4 skipped, 312 xfailed`.
  Hub seconds come from this brief only — `notes_of` drops note `at`
  (`burst/supervisor.py:102`) — so every hub second is tier B. Row-id decode
  method: `tests/test_fill23_claim_to_land_1210.py:147` (Filing definition,
  read this run).
- **PLAN:** (1) stand-down + brief CHECK red; (2) identity of `aa0879d` and
  the ten-row parent chain (ancestors, blobs, refs) plus the cohort replay
  with READY>=filed validation and bounds (not points) where READY is NIC;
  (3) evidence table grading each chain leg, with NIC stated where the brief
  is silent (claim/pulse, READY second and sha for this seat); (4) legs on
  labelled inputs (stdlib datetime, this run) and the cohort table at n=9
  pooled + git37 flagged; (5) re-run the subject artefact's CHECK numbers
  and recompute its printed weighted scores at this HEAD; (6) findings,
  scored ranked conclusion with a named winner, dated sources, Risks,
  CHECK + freshness + full suite; (7) reader + checker sub-agents for
  read-back and the run.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave259b-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and NIC cells named, LANDED second 04:47:36Z (B) with
  landing sha `aa0879d…` identified from the object graph (M);
  READY->LANDED stated as the conditional bound [179, 1102] s, never a
  substituted point; first-try graded on counted evidence (1 commit,
  landed=HEAD blob); subject artefact CHECK numbers re-run and graded
  numbers-vs-prose including its printed weighted scores; relayed READY
  seconds validated READY>=filed before pooling (all 9 pass, closest
  stated); >=5 dated sources inside thresholds (freshness exit 0); ranked
  conclusion winner first; n=9 pooled limit stated, never pooled to ten;
  every commit this row makes touches this one studies file only and
  `git status --porcelain` then shows nothing but the pre-existing harness
  `opencode.json` edit, never staged; full suite green with its count on
  the RESULT line.

## Question

The subject row is this seat's own fill22b row, filed 2026-12-13T03:57:21Z
(D), SEEN 04:29:14Z (B), landed commit 04:44:37Z (M) at position 10 of 10 in
the sweep batch, flipped done 04:47:36Z (B) at the end of the
04:46:41Z-04:47:36Z sweep. What is its honest note chain, what can be said
of its READY->LANDED when this brief states no READY second, was it
first-try, does the artefact it landed survive the re-run test its own text
prescribes — and what does a ~1701 s median queue against a ~360 s median
sweep, with orders identical across the batch, say about reading this
drain?

Answer, up front: the landing is on main, verified from the object graph
(F1); the chain is complete through a *separate* SEEN second again this
cycle but its READY second and sha are NIC for this seat, so
READY->LANDED is a conditional bound [179, 1102] s, not a measured point
(F2, F3); **first-try** on counted evidence (F4); across the nine pooled
rows the READY, commit and done orders are identical (36 of 36 pairs), so
totals track batch position, not seats (F5); the subject artefact's CHECK
numbers reproduce verbatim at this HEAD (grep, freshness and suite counts
identical) and all six of its printed weighted scores recompute exactly
(F6); both leader probes follow this flip (+160 s, +286 s) (F7); and the
late SEEN stamp (805 s after the last pooled READY, F8) stays visible as
unexplained.

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `aa0879d`,
committer 04:44:37Z on 2026-12-13), **B** (brief-relayed: this row's
fill10b brief; the hub board is not in this clone), **D** (derived: row-id
first-12-digits YYMMDDHHMMSS UTC decode per
`tests/test_fill23_claim_to_land_1210.py:147`, or stdlib `datetime`
subtraction on labelled inputs, computed this run), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never
interpolated). Two clocks are kept apart: `commit_at` (committer UTC, M)
and `note_at` (hub note, B). Landing identity is tested from the object
graph: `--all --grep` hits, `git show` stat, parent/child chain,
`merge-base --is-ancestor`, and blob equality landed commit vs HEAD vs
`origin/main`. Every brief-relayed READY second is validated READY >=
filed (D) before pooling; a relay that fails is flagged, never pooled (F5).
Where a READY second is NIC, only conditional bounds are stated (F3).

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261213035721e7ad6a` (digits `261213035721`) | 2026-12-13T03:57:21Z | D (decode) | Filing clock; also the wave256 study's own row (B-text, subject artefact header) | Claim time or claimant |
| 2 | Claim / BURST-404 / BRIEF-MIRROR / pulse flip to todo | **not stated for this seat in this brief** (allocation line states only SEEN and done; BURST 404-mirror rows named are other seats') | NIC | Only that the row was todo by row 3 | Any split of the 1913 s filed->SEEN leg into queue vs work |
| 3 | SEEN note (`SEEN: pytest on the branch: …`, produced at `burst/supervisor.py:537`) | **2026-12-13T04:29:14Z, stated separately** | B | A SEEN with its own second exists this cycle (wave256's separated-SEEN form repeated for this seat) | The READY second — see row 5 |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present, 5-part (`studies/git37-wave256-landing-1212.md:64-143`) | B-text (in blob) | The landed attempt carried the FIRST-GO note | That the kit's named door test ran — `tools/test_study_door.py` absent (this run) |
| 5 | READY note (at/by/sha) | existence only: brief states "READY per notes"; **second NIC, sha NIC in this brief** (supervisor note form `burst/supervisor.py:538` carries branch + sha12, but no relay of either reaches this clone for git37; the nine pooled seats relay a combined SEEN+READY second instead) | B (existence) / NIC (second, sha) | The row self-flagged READY at some second between SEEN and landing (conditional, F3) | A READY->LANDED point value |
| 6 | FIX round(s) after READY | none named in this brief for git37; exactly one `--all --grep` commit names the row (the landed commit) (M) | B negative / M negative | No FIX left a second branch commit in this clone or a delta between landed commit and HEAD | A hub-side FIX stream — unpublished in this clone; see F4 |
| 7 | Landed commit naming seat git37 + row id | **`aa0879d1fec5106a736b54768d82127ce755d83f`**, committer 2026-12-13T04:44:37Z, parent `85455dd…` (git26-wave256 landed), cohort position 10 of 10, one file +544/-0 | M | This batch's landing commit for this row exists in the clone; position pinned by the contiguous parent chain of all ten allocated rows, not by clock proximity | Any note-leg second |
| 8 | Squash equivalence | blob `6d66131d45d6ef22925c75f2fcb31ef387c12ca4` identical at `aa0879d:`, at `HEAD:` and at `origin/main:`; diff to HEAD 0 bytes; ancestor of HEAD and of `origin/main` (exit 0) | M | The study at HEAD is byte-for-byte the study that landed | Branch-tip equivalence — the seat branch ref is pruned (row 9), unlike wave256's subject |
| 9 | Pre-land seat branch | ref **absent**: `git branch -a` for `t_261213035721e7ad6a` returns none; `--all --grep` returns the landed commit only | M negative | The pre-squash tip is not recoverable in this clone this cycle | The branch-tip committer second (no F8a-style inversion test possible, F8) |
| 10 | Hub LANDED flip | 2026-12-13T04:47:36Z | B (brief) | Position on the hub clock; landed->done 179 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha/at | hub-side note not in clone; the commit it recorded is `aa0879d…` | NIC (note) / M (commit) | The sha a LANDED note for this row must have recorded is pinned from the object graph | The note's own text |
| 12 | Landing-time suite for the subject | in-blob `5093 passed, 4 skipped, 312 xfailed` (subject artefact READY section, its HEAD `1d13db1`); baseline re-run at HEAD `aa0879d` this run: `5093 passed, 4 skipped, 312 xfailed` (S9) | B-text / M (re-run) | The counts reproduce at this HEAD (F6) | A count at any other commit |
| 13 | Leader OPEN=0 probes | 04:50:16Z (160 s **after** this flip) and 04:52:22Z (286 s after) | B | The seat was zeroed by the sweep; both probes can observe this row's flip (F7) | The probes' scope beyond the ten listed seats |
| 14 | Audit freeze for this study | HEAD `aa0879d` committer 2026-12-13T04:44:37Z (179 s **before** the flip); audit run from 05:04:54Z | M | The state every M cell above was read at | Hub timing of the flip itself |

Read strictly: rows 7-8 are the strongest facts (M). Row 5 is the weakest
cell in this seat's chain this cycle — the brief separates SEEN (row 3,
closed) but relays READY only as existence, so the 1102 s SEEN->LANDED leg
cannot be tightened to a READY leg (F2, F3).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN (1 -> 3) | 1913 s (31m53s) | D -> hub note (B) | D; claim + pulse + work inseparable (row 2 NIC) — 63.4% of filed->LANDED |
| filed -> landed commit (1 -> 7) | 2836 s (47m16s) | D -> committer (M) | D; total on mixed clocks |
| SEEN -> landed commit (3 -> 7) | 923 s (15m23s) | hub note (B) -> committer (M) | D; includes READY and lander queue until the batched landing |
| landed commit -> LANDED note (7 -> 10) | **179 s (2m59s)** | committer (M) -> hub note (B) | D; the sweep leg at cohort position 10 of 10 — the batch's smallest |
| SEEN -> LANDED (3 -> 10) | 1102 s (18m22s) | hub note (B) -> hub note (B) | D; an upper bound on READY->LANDED, not the leg itself |
| **READY -> LANDED (5 -> 10)** | **[179, 1102] s conditional bounds** | hub note (B, second NIC) -> hub note (B) | **bound only** — lower bound assumes READY <= landed commit, upper assumes SEEN <= READY (supervisor order, `burst/supervisor.py:537-538`); width 923 s = the SEEN->landed leg |
| filed -> LANDED note (1 -> 10) | 3015 s (50m15s) | D -> hub note (B) | D; a total, not a work time |
| LANDED note -> probe 04:50:16Z (10 -> 13) | 160 s | hub note (B) -> hub probe (B) | D; exact, probe second stated |
| LANDED note -> probe 04:52:22Z | 286 s | hub note (B) -> hub probe (B) | D; exact |
| LANDED note -> this row filed (10 -> refill) | 450 s | hub note (B) -> D | D; seat-zero -> refill reaction for the wave259b cycle |
| landed commit -> clone HEAD committer (04:44:37Z) | 0 s | committer (M) -> committer (M) | M-derived; this freeze *is* the subject commit, 179 s before its flip (contrast wave256 F8c) |

## The sweep cohort at n=9 pooled + git37 flagged — one batch, orders identical (M commits; hub seconds B)

This brief carries combined SEEN+READY and done seconds for nine of the
ten allocated seats; git37 carries a separate SEEN second only (READY
NIC). All nine stated READY seconds pass the READY>=filed validation
(closest: git43, READY 865 s after its filing decode). Computed this run
on the brief seconds and the measured landed commits:

1. **All three orders identical, 9/9 sequences.** READY order = commit
   order = done order for the nine pooled rows (36 of 36 pairs concordant
   on every clock pair, this run; no ties). git37 sits 10th of 10 on both
   the commit and done clocks, continuing the same sequence its SEEN
   second (04:29:14Z, after every pooled READY) already implies.
2. **The queue is tight this wave; the sweep absorbs the compression.**
   Queue (READY->commit) at n=9 runs 1681-1734 s (53 s spread, median
   1701 s); sweep (commit->note) runs 200-378 s (178 s spread, median
   360 s); totals run 1903-2090 s (median 2053 s). Commits spread over
   211 s pooled (04:40:41Z-04:44:12Z) into flips compressed into 51 s
   pooled (04:46:41Z-04:47:32Z), so early commits absorb the spread as
   sweep (360-378 s for the first five) while the last two commits sit at
   228/200 s. Totals track READY spacing read through that compression,
   never seats.
3. **Contrast with the predecessor wave, stated not pooled.** Wave256's
   twenty-row batch showed queue median 1868 s (spread 498 s), sweep
   median 193.5 s (spread 233 s), total median 2129.5 s. This wave's queue
   median is similar (1701 s, ratio of medians 0.91) but its sweep median
   is 1.9x longer (360/193.5) with a 9.4x tighter queue band (53 s vs
   498 s spread). A sweep-only reading understates the median pooled wait
   5.7x here (2053/360, ratio of medians) against 11.0x for wave256 and
   ~4.7x for wave252 (subject artefact) — the multiplier is batch
   arithmetic, not a fleet constant. git37's own sweep is the batch
   minimum (179 s) purely as last position, where wave256's git37 sweep
   (357 s, 4th of 22) was early-position compression: the same seat reads
   fastest-sweep and slowest-sweep on consecutive waves for position
   reasons only.

Per-row queue/sweep/total (s, computed this run; READY and done tier B,
commit tier M), ordered by READY, pooled n=9:

| Seat | READY | Commit | Done | Queue | Sweep | Total |
|---|---|---|---|---|---|---|
| git43 | 04:11:51Z | 04:40:41Z | 04:46:41Z | 1730 | 360 | 2090 |
| git30 | 04:12:25Z | 04:40:45Z | 04:46:59Z | 1700 | 374 | 2074 |
| git23 | 04:12:47Z | 04:40:50Z | 04:47:08Z | 1683 | 378 | 2061 |
| git28 | 04:12:50Z | 04:40:54Z | 04:47:12Z | 1684 | 378 | 2062 |
| git48 | 04:13:04Z | 04:41:05Z | 04:47:15Z | 1681 | 370 | 2051 |
| git34 | 04:13:05Z | 04:41:26Z | 04:47:18Z | 1701 | 352 | 2053 |
| git25 | 04:13:28Z | 04:42:22Z | 04:47:21Z | 1734 | 299 | 2033 |
| git24 | 04:14:44Z | 04:43:37Z | 04:47:25Z | 1733 | 228 | 1961 |
| git26 | 04:15:49Z | 04:44:12Z | 04:47:32Z | 1703 | 200 | 1903 |

Flagged, not pooled: git37 — SEEN 04:29:14Z stated separately (B), READY
second NIC, landed 04:44:37Z (M, `aa0879d`), done 04:47:36Z (B);
SEEN->done 1102 s, landed->done 179 s, READY->LANDED bounded only (F3).
Its SEEN->commit leg (923 s) is *not* a queue leg and is excluded from
every band above; pooling it would fake a queue 758 s below the pooled
minimum on an unverified READY=SEEN substitution.

## Findings

F1. **The subject landing is on main: identity from the object graph.**
`git log --all --grep=t_261213035721e7ad6a` returns exactly one commit
this run (HEAD `aa0879d`): landed `aa0879d` (committer 04:44:37Z, parent
`85455dd` — git26's wave256 landed commit); the ten allocated rows form a
single contiguous parent chain on main (each row's parent is the previous
row's landed commit, from git43 `ead2a1a` on git39 `d113644`), pinning
cohort position 10 of 10 from the object graph; `merge-base --is-ancestor
aa0879d HEAD` and `--is-ancestor aa0879d origin/main` both exit 0; blob
`6d66131…` is identical at the landed sha, at HEAD and at `origin/main`
with an empty diff. The subject's one file landed +544/-0. PASS-ID, not
PARTIAL-NOTE. Deviation from wave256's subject: the seat branch ref does
*not* survive this cycle and no branch tip exists in this clone (row 9),
so identity rests on the landed commit alone.

F2. **The chain is complete through SEEN; READY is still the open cell —
the fourth consecutive seat audit to find it alive.** (a) The claim/pulse
second: this brief states no claim or pulse second for git37, so the
1913 s filed->SEEN leg is an undifferentiated queue-plus-work total. (b)
The separate SEEN second: stated again this cycle (04:29:14Z) — the
separated-SEEN form wave256 established for this seat holds. (c) The READY
second and sha: the brief relays READY as existence only ("READY per
notes"), so neither the READY second nor the READY-named sha12 the
supervisor posts (`burst/supervisor.py:538`) reaches this clone for git37,
while the other nine seats relay a combined SEEN+READY second. The gap
sat in the same cell as wave256's audit; it did not move, and it did not
close.

F3. **READY->LANDED for this seat is a bound, [179, 1102] s — and the
cohort shows why the bound's upper end is the honest headline.** No
interior NIC leg is needed for the bounds: landed->done 179 s (M,B) is the
floor conditional on READY <= landed commit, and SEEN->done 1102 s (B,B)
is the ceiling conditional on SEEN <= READY, both orderings from the
supervisor's own post order (`burst/supervisor.py:537-538`). Width 923 s
is exactly the SEEN->landed leg, i.e. the price of one missing second.
Cohort-wide at n=9 (this run): queue [1681 s, 1734 s] median 1701 s,
sweep [200 s, 378 s] median 360 s, total [1903 s, 2090 s] median 2053 s.
This seat's ceiling 1102 s sits well below the cohort total median —
consistent with its late SEEN stamp compressing the visible leg, but
"consistent" is not a measurement and no point value is claimed.

F4. **First-try, evidenced on counted negatives.** One commit names the row
id in this clone (M): the landed squash only — no branch commit survives to
differ from it; the brief names no FIX round for git37 (B negative); the
artefact carries one STUDY note and no FIX round of its own (B-text); its
in-blob suite line records the baseline counts (row 12). Cohort context
(M, `--all --grep` hit counts this run): all 10 of 10 allocated rows sit at
the same clean n=1 (landed commit only, branch refs pruned fleet-wide this
wave). Stated limit, stronger than wave256's: with no branch tip in the
clone, "no FIX left a second branch commit" is untestable here — what is
counted is that no FIX round is named in the brief, no second commit names
the row, and the landed blob equals HEAD. The hub FIX-note stream remains
unpublished in this clone.

F5. **In a batched landing, totals track batch position, not seats — and
again no relayed second needed excluding.** The table above: READY order =
commit order = done order sequenced identically for the nine pooled rows,
36 of 36 pairs concordant on every clock pair (no ties). All nine READY
seconds pass READY>=filed (closest git43 by 865 s; computed this run) —
the two unpoolable signals this cycle are git37's NIC READY, not a stale
relay. git37 — 10th to commit, 10th to done — has a 179 s sweep leg purely
because its commit landed last (04:44:37Z) into flips compressed at
04:46:41Z+; its wave256 predecessor leg (357 s, 4th of 22) was the mirror
image. The honest unit of comparison is the batch position, never the
seat, on a single wave.

F6. **The subject artefact's CHECK numbers reproduce verbatim, and its
printed scores are clean again.** Re-run at HEAD `aa0879d` this run:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git37-wave256-landing-1212.md` = 39 date lines — exactly the value
its READY section recorded. The freshness tool on it exits 0 and prints
the identical summary it quoted (`dated=11 oldest=2026-12-13
reference=2026-12-13`). Recomputing its six printed weighted scores from
its printed inputs at weights 0.40/0.30/0.30 (subject artefact ranked
table), this run: 4.70 / 4.60 / 4.40 / 4.30 / 4.00 / 3.60 all recompute
exactly. The baseline suite at this HEAD returns `5093 passed, 4 skipped,
312 xfailed`, identical counts to its in-blob line at its own HEAD (row
12). Grade: CHECK output 2 of 2 reproduced verbatim, printed scores 6 of
6 exact.

F7. **Both probes follow this flip.** 04:50:16Z is 160 s after the
04:47:36Z flip and 04:52:22Z is 286 s after it, so either probe can be
this sweep's observation probe, and the two probes' identical OPEN=0
result on the same ten-seat zero-set is a consistent double observation,
not a race against the sweep. Scope limit: the brief states the zero-set
as the ten allocated seats; open counts beyond them are not re-measured
here.

F8. **Clock and relay anomalies this cut states plainly.** (a) No
branch-commit/SEEN inversion test is possible this cycle: the branch ref
is pruned fleet-wide (10/10 rows, F4), so wave256's -117 s inversion for
this seat can neither recur nor be excluded here — commit_at ordering
against SEEN is unmeasured, one more reason F3 reports bounds. (b) git37's
SEEN stamp is anomalously late inside its own batch: 04:29:14Z sits 805 s
after the last pooled READY (git26, 04:15:49Z) and its filed->SEEN leg
(1913 s) is 2.0x the pooled median (941 s) and above every pooled leg
(max 1118 s). Whether the seat's work ran late or the supervisor posted
SEEN late is not captured by any carrier in this clone (NIC); what is
measured is the stamp. (c) This clone's HEAD committer (04:44:37Z)
*precedes* the hub flip by 179 s for this seat, and pooled landed commits
precede their flips by 200-378 s: git landed before the hub flipped, so
the 179 s sweep leg is hub-bookkeeping latency on top of an already-landed
commit, and no M cell here bounds hub-clock lag tighter than that leg.

F9. **Other open rows at freeze, cited honestly.** BURST rows claimed/todo
on 404-mirror (fill25/fill7e briefs), scoped landed >=1239 (cycle259), and
the restore target open >=50 / every-seat >=1 are brief tier B and are not
re-measured here. This row's own brief is readable, so no BRIEF-MIRROR
wait applies to this seat.

## Ranked conclusion (first = do first)

Weights inherited unchanged from this seat's wave249/wave252/wave256
audits so scores stay comparable across the seat's line
(`studies/git37-wave256-landing-1212.md` ranked table): comparability
0.40, cost/risk 0.30 (5 = cheapest to adopt today), measurability 0.30.
Scores 1-5, justified by F1-F9 — with every weighted cell recomputed from
its printed inputs this run (the F6 lesson applied to this table itself).

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Export per-row clock seconds at landing — claim/pulse, SEEN and READY as separate fields, validated at emission (filed <= claim <= SEEN <= READY <= landed)** — in the landing pass (`superleader/landing_process.py:347` `RowResult` definition carries no timestamp field, re-read this run) with a test asserting the fields emit per row and a stale, inverted or late second fails red naming the field. This cut is the fourth consecutive seat audit (wave249, wave252, wave256, wave259b) to find the missing-second gap alive: SEEN arrives separated (F2b) yet READY is still existence-only for this seat (F2c), forcing bounds where the nine pooled seats state points (F3); and git37's late SEEN stamp (F8b) shows an unvalidated second actively distorting a leg | 5 | 4 | 5 | **4.70** |
| 2 | **Re-run a landed artefact's named CHECK commands at the audit HEAD and recompute its printed scores, grading numbers separately from prose** — re-applied here: grep 39 and the identical freshness summary reproduce verbatim at HEAD `aa0879d` (F6), and recomputing the subject's six weighted cells confirms 6/6 exact. Cheap, no code change, and the only test that separates a measured artefact from a placeholder one | 4 | 5 | 5 | **4.60** |
| 3 | **Budget READY->LANDED as queue + sweep, publish batch position beside any per-seat figure, and never quote a sweep-only latency** — measured here at cohort medians 1701 s queue + 360 s sweep, total median 2053 s (F3); orders identical 36/36 (F5). A commit->note-only SLA understates the median pooled wait 5.7x (ratio of medians), and this seat's batch-minimum 179 s sweep is last-position compression mirrored against its wave256 357 s early-position leg (F5). Depends on rule 1's export for per-row queue terms beyond brief-carried seconds, hence ranked below it | 5 | 4 | 4 | **4.40** |
| 4 | **Validate every brief-relayed READY second against the row-id filing decode (READY >= filed) before pooling it into any cohort band** — executable today with no code change: all 9 pass this cycle (closest git43 by 865 s, F5), and the one exclusion is an NIC row, not a stale relay; wave252's git43 relay (fails by 2426 s, subject artefact F5) remains the standing proof of what unvalidated pooling admits. One decode per row, stated exclusions, never a silent pool | 4 | 5 | 4 | **4.30** |
| 5 | **Verify the landed sha from the object graph before writing any chain cell** — grep hits, stat, parent/child chain, ancestor, blob equality landed vs HEAD vs `origin/main` (F1). This cycle the check must expect what it found: one landed commit per row, ten rows parent-chained contiguously, branch refs pruned (F1, F4) — identity rests on the graph either way, and the pruned tips are precisely why rule 1's emission-time export, not post-hoc git archaeology, has to carry the READY second | 4 | 5 | 3 | **4.00** |
| 6 | **Where a READY second is missing, quote conditional bounds, never a substituted point** — for this seat READY->LANDED is [179, 1102] s (F3), and substituting SEEN (1102 s) or the landed commit (179 s) as "READY" would fabricate a precision the brief does not carry; each bound names the ordering assumption it rests on. Cheapest rule on the table, lowest comparability because bounds do not pool — hence last, but binding on every audit that hits an NIC READY | 3 | 5 | 3 | **3.60** |

**Winner: rule 1, executed first.** Rules 2-6 are all executable today on
brief-carried seconds and are ordered behind it only because rule 1 is
what makes them readouts instead of replays on the next drain — this cut
is the fourth consecutive seat audit (wave249, wave252, wave256,
wave259b) to find the missing-second gap alive, at the READY cell each of
the last two cuts (F2), which only emission-time export plus validation
stops at the source. First executable step (no code in this study row,
which may touch only its one studies file): extend `RowResult` emission
in the landing pass with `claim_at`, `seen_at`, `ready_at`, `landed_sha`,
`landed_at` per row and assert `filed_at <= claim_at <= seen_at <=
ready_at <= landed_at`; its test feeds a two-row queue with a combined
SEEN+READY note, an existence-only READY, and a SEEN stamp posted 805 s
after the batch's last pooled READY, and asserts emission fails red naming
the offending field. Check: `python3 -m pytest -q` (full suite) plus the
new test file's own run.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill10b brief (git37 allocation: subject row done at 04:47:36Z; SEEN 04:29:14Z separate, READY per notes; ten allocations with SEEN+READY/done seconds for nine seats; sweep intent span 04:46:41Z-04:47:36Z; probes 04:50:16Z and 04:52:22Z OPEN=0; BURST 404-mirror rows; scoped landed >=1239 cycle259) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `aa0879d` (committer freeze 04:44:37Z): object-graph identity of `aa0879d`, parent `85455dd`, ten-row contiguous parent chain from `d113644`, three-way blob equality landed vs HEAD vs `origin/main`, empty diff, ancestor checks, one-hit grep counts, absent seat branch refs, stand-down probes, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed artefact `studies/git37-wave256-landing-1212.md` (commit `aa0879d`, committer 04:44:37Z that day, +544/-0): STUDY note, evidence table, legs, ranked table and READY section carrying no self-sha by design; its CHECK numbers and printed scores re-graded in F6 | 2026-12-13 | tool (within 60d) |
| S4 | Subject's predecessor artefact `studies/git37-wave252-landing-1212.md` read at HEAD this run via the subject's citations: the seat-line method (object-graph identity, two clocks, re-run-the-CHECK grading) this cut extends | 2026-12-13 | tool (within 60d) |
| S5 | Sweep cohort replay this run: the ten allocated rows' landed commits located by row-id grep at HEAD `aa0879d`, contiguous parent chain, committer span 04:40:41Z-04:44:37Z, subject at position 10 of 10; per-row queue/sweep/total computed from S1 seconds against these commits; READY seconds validated against filing decodes (all 9 pass, closest git43 865 s); git37 READY excluded as NIC (F2, F5) | 2026-12-13 | measured (within 60d) |
| S6 | `burst/supervisor.py` lines 102, 537-538 (read at HEAD this run): `notes_of` drops note `at`; the SEEN note text posted immediately before the READY note form carrying branch + sha12, only when the branch test count is zero | 2026-12-13 | tool (within 60d) |
| S7 | `superleader/landing_process.py` line 347 (read at HEAD this run): `RowResult` definition carries no timestamp field, the gap rule 1 extends | 2026-12-13 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` Filing definition at line 147 (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method used for every D filing clock in this file | 2026-12-13 | method (within 2y) |
| S9 | Baseline full-suite run at HEAD `aa0879d` before any edit this row made: `5093 passed, 4 skipped, 312 xfailed` (exit 0, 121.72 s) — graded against the subject artefact's in-blob landing-time line in F6 | 2026-12-13 | measured (within 60d) |
| S10 | `tools/study_freshness_check.py` header lines 1-8 (read at HEAD this run): the dated-source definition and 60-day / 2-year freshness thresholds used for the age classes above, plus `burst/KIT_PREAMBLE.txt:17` FIRST-GO line recording the absent study-door test | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S3, S4, S6, S7 and S10 are within 60 days
of the 2026-12-13 reference, measured sources S2, S5 and S9 are this run,
brief-stated S1 is this cycle, method source S8 within 2 years. No Sources
line above carries a date different from its column date: measurement
strings from re-runs live in F6 and CHECK, per the subject artefact's own
rank-2 rule. Hub seconds are brief tier B (S1); nothing hub-side was
re-measured in this clone and no number above rests on an invented
timestamp.

## Risks

- Every hub second is brief tier B; the bounds [179, 1102] s are arithmetic
  on stated seconds (SEEN 04:29:14Z, done 04:47:36Z) with the measured
  landed commit between them, not a hub replay. If a hub export disagrees
  with either endpoint, F3 and rules 1/3/6 must be re-issued, not patched.
- Row 2 (claim/pulse) is NIC for this seat: the 1913 s filed->SEEN leg
  mixes queue wait, claim reaction and build with no carrier to split it,
  and the 63.4% share in the legs table inherits that limit.
- The READY leg is bounded, not pointed (row 5): the [179, 1102] s bounds
  assume supervisor order SEEN <= READY <= landed commit; the pruned
  branch refs this cycle (F8a) mean that ordering is untested at git level,
  so the bounds are conditional, and a hub READY second outside them would
  falsify the ordering assumption itself, not merely widen the interval.
- First-try (F4) rests on counted negatives in-clone plus a brief
  negative, with branch tips pruned fleet-wide (10/10): a FIX that left
  only a branch commit would be invisible to this audit — stated, not
  smoothed.
- The cohort reading (F5) is n=9 pooled inside one sweep plus one NIC
  exclusion; no ten-row order or band claim is made beyond the commit/done
  sequences — generalising "commits spread ~210 s into compressed flips"
  beyond this batch needs rule 1's export.
- The probe legs (F7) assume the brief's probe seconds are exact as
  stated; if either probe second is itself minute-rounded on the hub, the
  +160 s / +286 s legs degrade to bounds — the ordering (both probes after
  this flip) survives any rounding under 160 s, and does not survive a
  larger one.
- The landed commits precede their flips (F8c), so git mirror lag for the
  *hub note* is bounded only by the per-row sweep legs (179-378 s); no
  tighter hub-lag claim is made.
- Other-open-row states (BURST 404-mirror claims/todos, scoped landed
  >=1239, open >=50 target) are brief tier B at cycle259.

## FILES

studies/git37-wave259b-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave259b-landing-1212.md`
  — red first (exit 2, no file, this run); green count carried on the READY
  note below (floor >= 5); re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave259b-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Subject-artefact re-runs (detail in F6): brief CHECK and freshness on
  `studies/git37-wave256-landing-1212.md` at HEAD `aa0879d`, values in F6 —
  the numbers-vs-prose grade, including its printed weighted scores.
- Full suite: `python3 -m pytest -q` — last line carried on the RESULT line.
  The count is invariant to this file: the baseline run at this HEAD before
  this row's first edit returned `5093 passed, 4 skipped, 312 xfailed`, and every run
  after it must return identical counts or the difference is named.
- `git status --porcelain` — shows only this studies file added by this row
  plus the pre-existing unstaged harness `opencode.json` edit, never staged;
  every commit this row makes touches this one studies file only
  (`git show --stat`, per commit).

## READY

READY: branch `burst/t_261213045506e43f37`; evidence commit: the first commit
that adds this file — its sha is recorded on the row note at READY time, never
inside this file (this seat's standing form, subject artefact READY section). One
new file: `studies/git37-wave259b-landing-1212.md`.

CHECK output (measured 2026-12-13, re-run after this restatement): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave259b-landing-1212.md`
= 37 (exit 0, floor >= 5, re-measured after this restatement);
freshness
`python3 tools/study_freshness_check.py studies/git37-wave259b-landing-1212.md`
= exit 0, `dated=11 oldest=2026-12-13 reference=2026-12-13`; full suite `python3 -m pytest -q` counts:
`5093 passed, 4 skipped, 312 xfailed` (baseline at HEAD `aa0879d` before any
edit; final run carried on the RESULT line). `git status --porcelain` then shows
only this studies file added by this row plus the pre-existing unstaged
harness `opencode.json` edit, never staged; every commit this row made touches
this one studies file only.
