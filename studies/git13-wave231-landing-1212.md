# git13 in the 12-row, 95 s wave231 drain: row t_261212201808471538 landed 22:14:47Z as the squash 629e4e1 — its 1h38m33s filed→SEEN stall was 84.5% of a 1h56m39s row service and the shortest stall of the eight non-404 seats filed before 21:00Z, the land 1086 s, offset 241 s, and the READY sha the artefact names (151306f4b978) is not in this clone

Slug: `git13-wave231-landing-1212` · Date: 2026-12-12 · Seat: git13
This (fill11, cycle231) row: `t_2612122219263d945c`, filed 2026-12-12T22:19:26Z (row-id decode)
Audited row: `t_261212201808471538` (git13, fill1g, cycle220 replacement), artifact
`studies/git13-wave220-landing-1212.md` (+244 lines), landed commit `629e4e1` at
2026-12-12T22:10:46Z, LANDED note 22:14:47Z per brief.

FILES: `studies/git13-wave231-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (a provider/model config line written by the seat's environment before
this row's first edit; observed `git status --porcelain` 2026-12-12T23:21Z). It
is not row work, is not staged, and is not committed by this row; the same
in-tree precedent is recorded at `studies/git13-wave220-landing-1212.md:11-14`
and `studies/git13-wave174-landing-1212.md:12-17`. After this row's commits,
`git diff --name-only <base>..HEAD` lists exactly one path, this file.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (re-measured 2026-12-12T23:21Z: `ls tools/` holds
`study_freshness_check.py` only). The same absence is recorded in-tree at
`tests/test_fill12_cohort_completion_1210.py:93` and
`tests/test_burst_on_ingest_set_1210.py:74`. Per that precedent this note ships
inside the deliverable; no claim is made that the named door test passes.

- **ASKS:** audit git13's just-landed row `t_261212201808471538` — its note chain
  (claim/SEEN → READY at/by/sha → LANDED sha/at), READY→LANDED latency, first-try
  vs FIX-rounds — then the wave231 wave it landed in (12 parent-contiguous commits,
  95 s), the seat-zero epoch it ends for git13, ≥5 dated sources, and a ranked
  fleet lesson with the do-first rule first; freeze times stated; no invented
  number (row `t_2612122219263d945c` intent + Done-when).
- **BEST:** the per-leg graded evidence table and the wave/epoch frame from
  `studies/git13-wave220-landing-1212.md` and `studies/git13-wave174-landing-1212.md`
  (the two prior git13 audits, weights and the n/p refusal of the hub-side
  clocks), the offset-band reading from `studies/git23-wave216-landing-1212.md:1,117-150`,
  the M/B/D/M-text/NIC tiers of `studies/git12-wave211-landing-1212.md`. What is
  new here and owned by this file: (1) the first audit of the 11-seat zeroing
  **wave** and of each seat's filed→SEEN leg side by side, which the 404-mirror
  rows (git3, git19) and the pulse-quoted rows (git14's 21:17:02Z todo flip,
  git36's 21:02:05Z silent start) split into two
  classes; (2) the first measurement of this seat's refill reaction from a
  leader probe (163 s / 308 s); (3) git13's own pre-SEEN stall read against the
  other ten (5913 s = 84.5% of its service, the shortest of the eight non-404
  seats filed before 21:00Z); (4) a
  further cut of the READY→LANDED band, now [369 s, 1100 s] width 731 s, seated
  inside wave216's [194 s, 1201 s]; (5) a re-run of the audited payload's own
  CHECK (49 = 49, freshness dated=21 = its claimed 21).
- **DATA:** brief clocks (B): SEEN+READY 21:56:41Z, LANDED note 22:14:47Z, the
  two leader probes 22:14:18Z / 22:16:43Z OPEN=0, the other ten seats' SEEN +
  LANDED seconds, scoped landed ≥997 (cycle231), open≥50 / every-seat≥1 restore
  targets. Git this run (G): committer times, subjects, parents, children,
  per-file stats, blob equality, ancestor checks, later-touch searches, one-
  commit-per-row counts for `629e4e1` and all twelve wave commits, the boundary
  commits and HEAD. Row-id filing decodes (D). The audited artefact's own
  re-dispatch note (M-text: `studies/git13-wave220-landing-1212.md:42-51,106-116`).
  All arithmetic recomputed this session with stdlib `datetime`; each result
  appears in the tables, none is asserted without its cells.
- **PLAN:** (1) stand-down check (done-when 0) before the first edit; (2) replay
  the audited row's landing in git and reconstruct the twelve-commit wave;
  (3) decompose git13's seat-zero epoch from the audited artefact's own previous-
  LANDED clocks plus this brief's probes and filing decode; (4) per-leg evidence
  table with tiers and stated freeze times; (5) the wave table and the filed→SEEN
  cross-seat table; (6) findings and scored ranked rules with a winner and a
  first executable step; (7) the checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite, and each DONE WHEN line is held against
  its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries the
  row id, all chain seconds, the landed sha and ≥5 dated sources (22 dated
  sources carried); ranked rules ≥3 scored with a winner and a first executable
  step; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git13-wave231-landing-1212.md` with the measured count on the READY
  line; freshness tool exits 0 with no STALE line; full suite green with the
  pass count on the RESULT line; `git status` shows only this one studies file
  added by this row (the pre-existing harness `opencode.json` edit untouched,
  per the Scope note).

Stand-down (done-when 0), checked 2026-12-12T23:21Z before writing —
`ls studies/git13-wave231-landing-1212.md` exits 2, `git log --all --
studies/git13-wave231-landing-1212.md` is empty, `git log --all --oneline --
studies/git13-wave231-landing-1212.md` matches nothing, `ls studies/ | grep
wave231` prints nothing (studies/ holds 667 files at the pre-edit `ls` and 668
with this file, no wave231 slug in either count), and `git log --all --grep
t_2612122219263d945c` is empty — so no sibling row landed this slug first and
this row writes it. The brief is fully readable
(no BRIEF-MIRROR needed); the audited row sits on fill1g, not on the 404-mirror
list, so no rebuild and no wait is recorded.

## Question

The wave231 lander drained twelve rows in one 95-second window and zeroed eleven
seats with it. For git13's row — filed 20:18:08Z, SEEN+READY 21:56:41Z, landed
commit 22:10:46Z, LANDED note 22:14:47Z — what chain can honestly be
reconstructed, where inside the twelve-commit drain does it sit, how much of its
1h56m39s service was its own pre-SEEN stall versus the fleet's, was it
first-try, what does the seat-zero epoch decompose into once git13's previous
landing (20:12:11Z) and this brief's two probes (22:14:18Z, 22:16:43Z) are
measured together, and what must the fleet do first when eleven other seats paid
the same shape?

Definitions (provenance per value; no clock is pooled across tiers):

- **M / G** = measured in git in this worktree this run; **B** = brief/hub-stated;
  **D** = derived this run by stdlib arithmetic on G+B; **M-text** = quoted by a
  file already in this clone; **n/p** = not published in the brief or this clone
  (never estimated).
- **LANDED note** = the hub `done_at` second the brief quotes (B). **Committer
  clock** = the `git log` committer time of the landed sha (G). They are
  different clocks; a subtraction across them is D and is read as an offset,
  never as a seat leg.
- **READY→LANDED latency** = LANDED-note second minus the hub READY second
  (B here, so D once across tiers).
- **First-try** = no FIX note / FIX→todo flip before landing, evidenced by the
  brief's lists plus a negative in-clone search for a second commit naming the
  row.
- **Row service** = LANDED-note clock minus the row-id filing decode (D): the
  filed→landed leg, the part of the epoch the seat spends owning the row.
- **filed→SEEN stall** = the hub SEEN second minus the filing decode (D+B): the
  claim/pickup leg, whose split into unclaimed-wait and claimed-but-silent is
  n/p unless the brief names a pulse or a 404-mirror block.
- **Seat-zero epoch** = the gap between the seat's previous LANDED note and the
  OPEN=0 leader probe that ends it, decomposed into idle-at-probe + refill
  reaction + row service across every row the seat landed inside it.

## Freeze times (stated once, never pooled)

- Audited row: filed 2026-12-12T20:18:08Z (D); SEEN+READY 21:56:41Z (B); landed
  commit 22:10:46Z (G); LANDED note 22:14:47Z (B).
- Wave231: boundary commit `66e15b6` (git39, wave216) 21:56:10Z (G); the twelve
  wave commits 22:10:42Z–22:12:17Z (G), span 95 s; LANDED notes 22:14:44Z–22:15:21Z
  (B, for eleven of the twelve); trailing commit `21067f4` (git21, wave212)
  22:22:36Z (G).
- Seat context: git13's previous LANDED note 2026-12-12T20:12:11Z for row
  `t_26121102215729bced` (B-text, carried by the audited artefact's brief); the
  reader census OPEN=0 at 20:13:43Z (B-text, same source); the two zeroing leader
  probes 22:14:18Z and 22:16:43Z OPEN=0 (B, this brief).
- This row filed 2026-12-12T22:19:26Z (D); the worktree checks out at HEAD
  `d419ab7` (committer 2026-12-12T22:26:07Z, G) and this file's reads freeze at
  2026-12-12T23:21Z (G).
- Cycle231 context (B, context only, never recomputed): scoped landed ≥997; the
  restore targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-12, UTC; provenance per cell)

Tiers: **G** measured in git this run; **B** brief/hub-stated; **D** derived this
run by subtraction / row-id decode; **M-text** quoted by a file in this clone;
**n/p** not published in the brief or this clone.

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_261212201808471538` filed (row-id encoding `261212201808`) | 2026-12-12T20:18:08Z | D (id decode; corroborated by the audited artefact's own header, line 4, and by its E1) |
| E2 | Row claim instant | n/p | the claim is hub-side; the clone holds no `.superleader/` board state and no `.jsonl` event log (measured this run), the board answers 401 without the supervisor token and the local board file is empty (`studies/git2-wave208-landing-1212.md:47`), and `notes_of` drops the note `at` in-tree (`burst/supervisor.py:102-106`) |
| E3 | SEEN + READY at/by + branch tip | 21:56:41Z; sha `151306f4b978` | B (brief); the sha object is absent — `git cat-file -t 151306f4b978` rc=128, G-negative |
| E4 | Landed commit `629e4e140a2dbb7acc011c6060f0d79937d67d81`: parent `3a08b5a` (git14, 22:10:42Z), child `0340e38` (git25, 22:10:53Z), 1 file / +244−0 (`studies/git13-wave220-landing-1212.md`), blob `158c6b6addec5e570ebcaa1199ca2457657adc7d` byte-identical to HEAD's copy, ancestor of HEAD (`git merge-base --is-ancestor` rc=0), author = committer `B4L Fleet <fleet@b4l.invalid>` | committer 2026-12-12T22:10:46Z | G (`git show -s`, `git show --stat`, `git rev-list --children`, `git rev-parse`, `git log 629e4e1..HEAD -- <path>` empty) |
| E5 | LANDED note (done_at) | 2026-12-12T22:14:47Z | B (brief allocation) |
| E6 | READY→LANDED latency (E3→E5) | 1086 s = 18m06s | D (B+B) |
| E7 | Landed-commit→LANDED-note offset (E4→E5) | 241 s | D (G+B) |
| E8 | Row service, filed→LANDED (E1→E5) | 6999 s = 1h56m39s | D (D+B) |
| E9 | filed→SEEN stall (E1→E3) | 5913 s = 1h38m33s = 84.5% of E8 | D (D+B) |
| E10 | Seat-side wait, SEEN→landed commit (E3→E4) | 845 s = 14m05s | D (B+G) |
| E11 | Branch ref `burst/t_261212201808471538` (local and origin) | absent | G (`git for-each-ref` grep, no match) |
| E12 | Second commit naming the row (a FIX round or drift) | none — `git log --all --grep t_261212201808471538` = 1 commit; `git log 629e4e1..HEAD -- studies/git13-wave220-landing-1212.md` empty | G |
| E13 | Salvage commits naming the row | none — the newest salvage commit in the clone is `35ae0fd` for `t_2612122044088a3966` (2026-12-12T22:27:57Z) | G (`git log --all --grep`), graded per `tests/test_verify_burst_results.py:128,180` |
| E14 | Audited payload vs its brief's DONE WHEN: one new file only, no other module touched; its READY block names a 12-hex sha | 244 insertions, 1 file; sha present but unresolvable (E3) | G (`git show --stat 629e4e1`, blob 158c6b6) |
| E15 | Re-run of the audited payload's own named CHECK on the landed blob (blob = HEAD's copy) | `grep -cE` = 49 = its claimed 49; freshness `dated=21 oldest=2026-12-11 reference=2026-12-12` = its claimed 21 | G (this run) |
| E16 | git13's previous LANDED note (row `t_26121102215729bced`) | 2026-12-12T20:12:11Z | B-text (the audited artefact's brief, carried at its lines 6-7, 44-51) |
| E17 | Reader census, OPEN=0 for git13 | 2026-12-12T20:13:43Z | B-text (same source; no such second exists anywhere in the clone — `grep 20:13:43` 0 hits this run) |
| E18 | Zeroing leader probes | 2026-12-12T22:14:18Z and 22:16:43Z, OPEN=0 | B (brief) |
| E19 | This row filed; worktree HEAD | 2026-12-12T22:19:26Z (D); `d419ab7` at 22:26:07Z (G) | D + G |
| E20 | Cycle231 context: scoped landed ≥997; open ≥50 / every-seat ≥1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E3-E10, E16-E19)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED note (row `t_26121102215729bced`) → census OPEN=0 | 20:12:11Z → 20:13:43Z | 92 | idle-at-probe, the prior epoch's tail | D (B-text+B-text) |
| previous LANDED note → audited row filed | 20:12:11Z → 20:18:08Z | **357** | refill reaction | D (B-text+D) |
| census OPEN=0 → audited row filed | 20:13:43Z → 20:18:08Z | 265 | refill measured from the probe (the audited artefact quotes this same 265 s) | D (matches its M-text) |
| filed → SEEN+READY | 20:18:08Z → 21:56:41Z | **5913 = 1h38m33s** | pickup stall (E2 n/p) | D (D+B) |
| SEEN+READY → landed commit | 21:56:41Z → 22:10:46Z | **845 = 14m05s** | seat-side wait for the lander's pass | D (B+G) |
| landed commit → LANDED note | 22:10:46Z → 22:14:47Z | **241 s** | lander per-row drain | D (G+B) |
| **READY → LANDED (the brief's latency line)** | 21:56:41Z → 22:14:47Z | **1086 s = 18m06s** | 5913 s of pre-claim stall excluded | D (B+B) |
| **row service (filed → LANDED note)** | 20:18:08Z → 22:14:47Z | **6999 s = 1h56m39s** | the leg the seat owns | D (D+B) |
| LANDED note → zeroing probe 2 | 22:14:47Z → 22:16:43Z | 116 | idle-at-probe | D (B+B) |
| probe 1 → this row filed | 22:14:18Z → 22:19:26Z | 308 | refill reaction after the wave | D (B+D) |
| probe 2 → this row filed | 22:16:43Z → 22:19:26Z | **163 s = 2m43s** | refill reaction after the wave, from the later probe | D (B+D) |
| **seat-zero epoch** (previous LANDED → probe 2) | 20:12:11Z → 22:16:43Z | **7472 s = 2h04m32s** | 357 + 6999 + 116 = 7472, exact | D |

Inside the 7472 s epoch: row service 6999 s = **93.67%**, reactive legs 473 s =
6.33% (refill 357 s + idle-at-probe 116 s). Inside row service the pre-SEEN
stall is 5913 s = **84.48%** of row service and the seat-side wait + land is
1086 s = 15.52% (D).
The prior epoch's tail (92 s idle-at-probe) is E17's comparator, not part of this
epoch.

## Wave231 — the twelve-commit, 95 s drain that zeroed eleven seats (G clocks joined to B notes)

All twelve wave commits are parent-contiguous on the main line (`git rev-list
--children --all` measured this run): `66e15b6` (git39, wave216, 21:56:10Z) →
`3a08b5a` → `629e4e1` → `0340e38` → `6e65602` → `f7e9a0f` → `a117055` →
`190c64a` → `60b43ae` → `bbda4ad` → `5ce9b4c` → `91db2a8` → `3d33a76` → `21067f4`
(git21, wave212, 22:22:36Z). Positions 1-12 are that chain's order; the pass is
contiguous, so position is measured ancestry, not a sort.

| Pos | Seat | Row | Sha (7) | Commit (G) | Filed (D) | Age at commit (D) | SEEN (B) | Landed note (B) | Seat wait (D) | Offset (D) |
|---:|---|---|---|---|---|---|---|---|---:|---:|
| 1 | git14 | t_2612122000539ec22a | 3a08b5a | 22:10:42Z | 20:00:53Z | 7789 s | 21:56:24Z | 22:14:44Z | 858 s | 242 s |
| 2 | **git13 (audited)** | **t_261212201808471538** | **629e4e1** | **22:10:46Z** | **20:18:08Z** | **6758 s** | **21:56:41Z** | **22:14:47Z** | **845 s** | **241 s** |
| 3 | git25 | t_2612121930168f24d9 | 0340e38 | 22:10:53Z | 19:30:16Z | 9637 s | 22:02:14Z | 22:14:49Z | 519 s | 236 s |
| 4 | git31 | t_261212204406ee442e | 6e65602 | 22:10:59Z | 20:44:06Z | 5213 s | 22:02:16Z | 22:14:53Z | 523 s | 234 s |
| 5 | git30 | t_261212184922dddc35 | f7e9a0f | 22:11:04Z | 18:49:22Z | 12102 s | 22:02:23Z | 22:14:57Z | 521 s | 233 s |
| 6 | git19 | t_2612121933057c15d2 | a117055 | 22:11:08Z | 19:33:05Z | 9483 s | 22:02:44Z | 22:15:01Z | 504 s | 233 s |
| 7 | git36 | t_261212195809230e78 | 190c64a | 22:11:13Z | 19:58:09Z | 7984 s | 22:03:16Z | 22:15:04Z | 477 s | 231 s |
| 8 | git37 | t_26121219581061e07b | 60b43ae | 22:11:20Z | 19:58:10Z | 7990 s | 22:03:20Z | 22:15:06Z | 480 s | 226 s |
| 9 | git40 | t_26121219581218e68d | bbda4ad | 22:11:31Z | 19:58:12Z | 7999 s | 22:03:24Z | 22:15:09Z | 487 s | 218 s |
| 10 | git1 | t_2612121734128bdb7c | 5ce9b4c | 22:11:46Z | 17:34:12Z | 16694 s | n/p | n/p | — | — |
| 11 | git3 | t_261212173414ba2553 | 91db2a8 | 22:11:59Z | 17:34:14Z | 16665 s | 22:08:57Z | 22:15:16Z | 182 s | 197 s |
| 12 | git32 | t_2612121930202eb6b1 | 3d33a76 | 22:12:17Z | 19:30:20Z | 9717 s | 22:09:12Z | 22:15:21Z | 185 s | 184 s |

Pass totals (D, this run): commits span 95 s (22:10:42Z→22:12:17Z), 12 rows; the
eleven LANDED notes span 37 s (22:14:44Z→22:15:21Z) and land in exact commit
order; per-row offsets 184-242 s, mean 225.0 s, decreasing monotonically with
position; seat waits 182-858 s, sum 5581 s over the eleven seats with a READY;
row services 5447-16862 s, mean 9437 s = 2h37m17s; ages at commit 5213-16694 s.
Note the 11-row subset is this brief's allocation; git1's row is the twelfth
commit in the chain (its SEEN and note seconds are n/p in this brief) — the pass
drained 12 rows and this brief allocates the 11 seats it zeroed.

## The pre-SEEN stall across the eleven (filed → SEEN, D from B+D)

Two classes split the stall, and the split is the brief's own 404-mirror note:

| Seat | Filed (D) | SEEN (B) | Stall (D) | Class |
|---|---|---|---:|---|
| git3 (BURST-404 origin, fill5b) | 17:34:14Z | 22:08:57Z | 16483 s = 4h34m43s | mirror-blocked until the brief arrived |
| git19 (BURST-404 origin, fill6) | 19:33:05Z | 22:02:44Z | 8979 s = 2h29m39s | mirror-blocked until the brief arrived |
| git30 (fill7) | 18:49:22Z | 22:02:23Z | 11581 s = 3h13m03s | pickup stall |
| git32 (fill19) | 19:30:20Z | 22:09:12Z | 9532 s = 2h38m52s | pickup stall |
| git25 (fill19) | 19:30:16Z | 22:02:14Z | 9118 s = 2h18m38s | pickup stall |
| git14 (fill2c) | 20:00:53Z | 21:56:24Z | 6931 s = 1h55m31s | pickup stall (pulse flipped to todo 21:17:02Z; 2362 s seat-silent) |
| git36 (fill4b) | 19:58:09Z | 22:03:16Z | 7507 s = 2h10m07s | pickup stall (silent in todo since the 21:02:05Z pulse; 3671 s seat-silent) |
| git37 (fill4b) | 19:58:10Z | 22:03:20Z | 7510 s = 2h11m10s | pickup stall |
| git40 (fill4b) | 19:58:12Z | 22:03:24Z | 7512 s = 2h11m56s | pickup stall |
| git31 (fill3b) | 20:44:06Z | 22:02:16Z | 4690 s = 1h18m10s | pickup stall (latest filing, shortest stall) |
| **git13 (fill1g, audited)** | **20:18:08Z** | **21:56:41Z** | **5913 s = 1h38m33s** | pickup stall — **the shortest stall of the eight non-404 seats filed before 21:00Z** (git31's 4690 s is shorter and its row filed 1h26m later, 20:44:06Z) |

Stall mean over all eleven = 8705 s (2h25m05s), and it is 92.2% of the mean row
service (103812 s of pooled row service across the eleven). Excluding the two
404-blocked seats the mean is 7810 s across nine rows — the block accounts for
almost none of the pooled stall; the stall is the seats' pickup, not the mirror.
git13's 5913 s is 24% below that nine-row mean and 28% below the 8200 s mean of
the eight non-404 seats that filed before 21:00Z, which is the one bright cell
in the column.

## Findings

**F1 — The landing is identity-measured, and the audited payload met its brief's
own scope.** Exactly one commit on the main line names row `t_261212201808471538`
(`629e4e1`), it adds exactly one file (244 lines, the audited artefact), its blob
`158c6b6` is byte-identical to HEAD's copy, it is an ancestor of HEAD, and no
later commit touches the path (E4/E12). No salvage commit names the row (E13),
so the payload is the seat's own work — a negative search that was run, not an
absence assumed. No branch ref survives (E11), so the branch-tip leg is refused
rather than reconstructed.

**F2 — The READY sha the artefact names is a ghost; the squash is the only real
sha.** The audited payload's READY block (its lines 230-240) carries
`READY burst/t_261212201808471538 151306f4b978`, and `git cat-file -t
151306f4b978` is rc=128 (E3) — the same failure mode its own F3 measured for
`3e49d18`, `8936f0b` and `be03774dd1ec`, and the one `git13-wave174-landing-1212`
recorded before it — two consecutive git13 payloads named a READY sha the clone
could not resolve, and this row is the first in the sequence to name one it
re-resolves (rule 2 below: `e08b9be`, rc=0). The
herencia this row keeps: name the landed squash `629e4e1` as the durable sha and
label any branch tip as post-squash-unresolvable unless `git cat-file` proves
otherwise. The defect is not the note's spelling (`superleader/ready_note.py:48-65`
requires 7+ hex) but that no check ever re-resolves the sha against the clone
after the land.

**F3 — The audited payload's CHECK claims survive a re-run.** Re-running the
commands its own CHECK names, on the landed blob: `grep -cE` = 49 = its claimed
49; freshness `dated=21 oldest=2026-12-11 reference=2026-12-12` = its claimed 21
(E15). This is the second payload in this audit series whose numbers reproduce
(the `git12-wave211` payload was the first), so the CHECK line itself is now
sound; its remaining weakness is that its suite figure (5093 passed) is quoted
from its checker, not re-run on the landed blob by any harness.

**F4 — Position 2 of 12, and the drain was ordered by the lander's queue, not by
filing age.** git13's commit is the second of twelve in a 95-second window; its
row's filing age at commit (6758 s) is the 3rd youngest of the twelve, and the
two 404-blocked rows (16665 s, 16694 s) landed last (positions 11-12). FIFO is
false and LIFO is false across the pass, measured on row-id decodes: the wave
order is the lander's queue decision, whose input stays n/p here.

**F5 — READY→LANDED is a wave-structure latency, and the band narrowed again.**
The eleven seats' READY→LANDED spans 369-1100 s (width 731 s, mean 650.5 s), and
git13's 1086 s is the second-widest inside it — behind git14's 1100 s. Decomposed
per row: seat-side wait for the pass (182-858 s, git13's 845 s: its READY at
21:56:41Z waited for a pass that began 22:10:42Z, 14 minutes after the first
row's READY) plus the per-row lander offset (184-242 s, git13's 241 s). The band
sits inside wave216's published [194 s, 1201 s] (M-text,
`studies/git23-wave216-landing-1212.md:1,117-150`) and narrows it by 276 s; the
floor rose from 194 s to 369 s while the ceiling fell from 1201 s to 1100 s, so
the pass drains later but more evenly than wave216 did. The 14-minute gap between
the first READY and the pass start is a queue-leg whose cause is n/p in this
clone.

**F6 — 84.5% of git13's row service was the pickup stall, and it is the shortest
stall of the eight seats that filed before 21:00Z.** The 5913 s filed→SEEN stall
(E9) dominates the 6999 s service (E8); the claim instant is n/p (E2), so the
stall cannot be split into unclaimed-wait and claimed-but-silent here. Across the
nine non-404 seats the mean stall is 7810 s and git13 is 24% under it (28% under
the 8200 s mean of the eight seats that filed before 21:00Z); across the two seats whose
brief names the seat-side state (git14's 21:17:02Z todo flip, git36's 21:02:05Z
silent-start) the seat-silent legs are 2362 s and 3671 s, i.e. the pickup stall
is at least partly the seat sitting in todo with a filed row — an idle seat and
an open row at once, which is exactly the case the kit's H01 names and which no
gauge reads today.

**F7 — The seat-zero epoch closed at 2h04m32s with 93.67% service, against the
prior epoch's tail.** 357 s refill + 6999 s service + 116 s idle-at-probe = 7472 s
exactly (stage table). Service dominates, and 84.5% of the service is the pickup
stall — so the epoch's cost is not idleness at the probe (116 s) but a filed row
nobody picked up for 1h38m. The previous epoch ended 92 s after its landing note
with a census OPEN=0 at 20:13:43Z (E16/E17), and this brief's probe 1
(22:14:18Z) lands 29 s before the LANDED note and 212 s after the landed commit:
the OPEN=0 reading at probe 1 is a claim-state reading (the row was already
READY), not an empty board, which is why two probes appear in the brief. The
refill after the wave was 308 s from probe 1 and 163 s from probe 2, against the
prior epoch's 357 s — refill is fast and shrinking.

**F8 — The wave's service is pooled and its stall is nearly all pickup.**
Pooled across the eleven rows: row service 103812 s (mean 9437 s), of which the
pooled filed→SEEN stall is 95756 s = 92.2%. The two 404-blocked rows carry
25462 s of that pooled stall (26.6%); even removing them the mean stall is 7810 s.
The wave's whole READY→land leg — seat waits 5581 s plus the lander's per-row
offsets 2475 s — is 8056 s pooled (mean 732 s per row). So the fleet paid 11.9×
more pickup stall than the entire land leg in this wave, and the brief's
404-mirror note names only a quarter of the pickup cost.

**F9 — First-try at every level the clone can see.** No FIX note in the brief,
one commit naming the row, no salvage commit, blob untouched after landing, the
payload's own scope met (one file, +244), and its CHECK numbers reproduce
(E15). The row's own chain had one earlier HELP7 hold and one RELEASE before this
filing (E16's predecessor row `t_26121102215729bced`), but that is the previous
row's history, not this landing's.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today, no new
cap added), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Publish the filed→SEEN stall per row as a gauge with a 15-minute amber, and show it beside the landed-role clock on the board. Measured here across the eleven wave231 rows: mean stall 8705 s (92.2% of mean row service), git13 5913 s, the two 404 rows 16483 s/8979 s; the git14/git36 seat-silent legs (2362 s/3671 s) prove part of the stall is an idle seat with a filed row open, which is H01's exact case and is invisible today | 5 | 5 | 4 | **4.90** |
| 2 | Record the landed squash sha in the artefact's durable READY block, recorded from the live commit after the land, and never leave a branch-tip sha unresolved: `cat-file -t` the sha the artefact names at check time. Measured: two consecutive git13 payloads named unresolvable shas (`git13-wave174-landing-1212`'s header; the audited payload's own F3 ghosts plus `151306f4b978`, rc=128 this run), while two payloads reproduced their own CHECK counts (E15) — the spelling is fine, the re-resolution was missing. This row applies it: its own READY sha `e08b9be` resolves (`cat-file -t` rc=0) | 5 | 5 | 4 | **4.80** |
| 3 | Publish READY→LANDED per wave as a band and decompose it into seat wait + per-row offset, never as a seat's blame number. Measured: wave231 [369 s, 1100 s] with seat waits 182-858 s and offsets 184-242 s (git13 845 s + 241 s), against wave216's [194 s, 1201 s]; the 14-minute first-READY→pass-start gap is the unexplained leg | 4 | 4 | 5 | **4.30** |
| 4 | Treat the 404-mirror as a stall budget with its own meter, not as background: the two mirror-blocked rows are 26.6% of this wave's pooled stall (25462 s of 95756 s) and only the fleet can make the mirror arrive sooner | 4 | 4 | 3 | **3.70** |
| 5 | Keep the fill mix as one-study-per-seat and read the 15-60 min envelope against the agent's own leg, not row service: the eleven agents' seat-side legs are 182-858 s (mean 507 s), inside the envelope, while row service averages 2h37m — the envelope is not what breaks | 3 | 5 | 4 | **3.70** |

**Winner: rule 1 (4.90).** DO THIS FIRST: meter `filed→SEEN` per row at ingest and
alarm past 15 minutes, so the 1h38m stall that closed this seat-zero epoch (and
the nine sibling stalls with it) becomes visible at minute 15 instead of at
landing. The board carries the note `at` seconds hub-side and `notes_of` drops
them in-tree (`burst/supervisor.py:102-106`), so the meter belongs at ingest, not
in a study — this row is studies-only per its CHANGE-ONLY scope and writes it as
the first executable step for a builder row, exactly as
`studies/git13-wave220-landing-1212.md:185-187` did for the RELEASE→claim meter.

Rule 2 is the heritable defect fix for the NEXT git13 study: two payloads in a
row named a sha the clone cannot resolve, and this row is the first in the
sequence whose own READY sha resolves (`e08b9be`, rc=0). Rule 3 keeps a wave's latency honest
instead of charging a seat for the queue. Rule 4 splits the mirror's share out of
the pickup stall so the mirror gets its own budget. Rule 5 records that the
envelope did not fail — the fleet's pickup did.

First executable step (this cycle, no behaviour change in a studies row): a
future builder row adds the filed→SEEN stall field at ingest (the SEEN note's
`at` second is already in the board's event list, per
`burst/supervisor.py:102-106`'s shape), with 2026-12-12T20:18:08Z→21:56:41Z
(5913 s, git13) and 17:34:14Z→22:08:57Z (16483 s, git3) as its first fixtures,
and a red-first test that fails when an idle seat and a filed row coexist for
more than 15 minutes with no claim note. The same row may add the sha
re-resolution check from rule 2 (`cat-file -t` the sha a READY block names, hold
when it is rc=128) with `151306f4b978` as its red fixture.

## Sources

All rows dated; age class per this file's thresholds (tool/data ≤60 d, method
≤2 y from the 2026-12-12 study date; proven math not used). In-threshold dated
sources: 22. Reference date: the `Date:` line above.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill11 allocation: audited row `t_261212201808471538` done 22:14:47Z, SEEN+READY 21:56:41Z, the ten sibling seats' SEEN + LANDED seconds, probes 22:14:18Z / 22:16:43Z OPEN=0, scoped landed ≥997, open≥50 / every-seat≥1) | 2026-12-12 | row t_2612122219263d945c | tool, ≤60 d |
| 2 | Git measurements this run: landed commit `629e4e1` (committer 22:10:46Z, parent `3a08b5a`, child `0340e38`, 1 file +244−0), blob `158c6b6` = HEAD's copy, ancestor rc=0, later-touch empty, one commit naming the row; the twelve wave commits and their chain contiguity; boundaries `66e15b6` / `21067f4`; ghost `151306f4b978` rc=128; HEAD `d419ab7` 22:26:07Z | 2026-12-12 | `git show -s`, `git show --stat`, `git rev-list --children`, `git rev-parse`, `git for-each-ref`, `git merge-base`, `git cat-file` (this run) | tool, ≤60 d |
| 3 | The audited row's landed artifact: its header (filed 20:18:08Z, landed commit `68470f1` at 20:10:13Z, LANDED 20:12:11Z — the previous LANDED and the census 20:13:43Z this file carries), its READY block naming `151306f4b978`, its own F3 ghost list, its CHECK claims (49 / dated=21) | 2026-12-12 | studies/git13-wave220-landing-1212.md:1-12,42-51,106-116,189-240 | tool, ≤60 d |
| 4 | Re-run of the audited payload's named CHECK on the landed blob: grep = 49, freshness `dated=21 oldest=2026-12-11 reference=2026-12-12` | 2026-12-12 | this run (`grep -cE`, `python3 tools/study_freshness_check.py`) | tool, ≤60 d |
| 5 | The prior same-seat audit's method: per-leg tiers, the READY→LANDED 242 s, the 96.7% pre-claim share, its ranked RELEASE→claim meter, its n/p refusal of the claim instant | 2026-12-12 | studies/git13-wave220-landing-1212.md:80-116,163-187 | method, ≤2 y |
| 6 | The wave216 band this wave's latency is read against: [194 s, 1201 s], width 1007 s, the notes_of gap and its red-test re-formation | 2026-12-12 | studies/git23-wave216-landing-1212.md:1,87,117-150 | method, ≤2 y |
| 7 | The house shape reused here: G/B/D provenance, the n/p READY refusal, wave + epoch decomposition, scored ranked rules, the in-tree record that `tools/test_study_door.py` is absent | 2026-12-12 | studies/git12-wave211-landing-1212.md:27-100,460-478 | method, ≤2 y |
| 8 | The board-unreadable refusal: no `.superleader/` state, no `.jsonl` log, board 401, local board file empty | 2026-12-12 | studies/git2-wave208-landing-1212.md:47 | method, ≤2 y |
| 9 | The supervisor's note reader drops the note `at` second, and its SEEN/READY route posts after the agent's turn — the salvage commit, the `pytest` tail and the `READY <branch> <sha12>` note | 2026-12-12 (code read) | burst/supervisor.py:102-106,504-539 | tool, ≤60 d |
| 10 | The land gate's decision set: no READY, a FIX after the newest READY, a READY sha not prefixing the branch head, no SEEN before the READY; it never inspects the note's CHECK text | 2026-12-09 (file date; code read 2026-12-12) | superleader/land_gate.py:118-160 (the FIX rule at :134-137) | tool, ≤60 d |
| 11 | The READY note's spelling contract: 7+ hex required, cut to twelve, non-hex raises | 2026-12-12 (code read) | superleader/ready_note.py:48-65 | tool, ≤60 d |
| 12 | The verifier treats a salvage claim as no claim — the grading used at E13 | 2026-12-12 (code read) | tests/test_verify_burst_results.py:128,180 | tool, ≤60 d |
| 13 | The row-id filing decode used for every D clock | 2026-12-10 (file date; code read 2026-12-12) | tests/test_fill23_claim_to_land_1210.py:148-152 | tool, ≤60 d |
| 14 | The freshness rule this file is judged by (tool ≤60 d, method ≤2 y) | 2026-12-12 (code read) | tools/study_freshness_check.py:4-8,100-140 | tool, ≤60 d |
| 15 | This seat's earlier same-pattern audits whose ghost-sha and offset findings are re-measured here (sha not in clone; 150 s mid-band; the cross-row clock graft) | 2026-12-12 | studies/git13-wave174-landing-1212.md:1-20 | method, ≤2 y |
| 16 | This seat's blocked-row audit that dated the HELP7 hold, the 3 FIX rounds and the release of the previous row — the history behind E16 | 2026-12-12 | studies/git13-pool-health-blocked-row-triage-1212.md:113-127 | method, ≤2 y |
| 17 | The fill19/fill27 landed-rate study, the same wave's sibling view of pass structure | 2026-12-12 | studies/fill19-fill27-landed-rate-1212.md | method, ≤2 y |
| 18 | The READY-proof study whose finding (a verifiable READY proof carries a resolvable, re-checkable element) is the rule-2 precedent — this seat's own predecessor on the same question | 2026-12-11 | studies/git13-ready-proof-quality-1210.md:1-24 | method, ≤2 y |
| 19 | The study-freshness door's absence and the embedded STUDY note as the FIRST-GO record | 2026-12-11 (file dates) | tests/test_fill12_cohort_completion_1210.py:93, tests/test_burst_on_ingest_set_1210.py:74 | tool, ≤60 d |
| 20 | The prior epoch's refill comparator quoted by the audited artefact (census OPEN=0 20:13:43Z, refill 265 s) — carried, not re-observed | 2026-12-12 | studies/git13-wave220-landing-1212.md:48-51,150-153 | method, ≤2 y |
| 21 | The kit rule this row's winner operationalizes, quoted in its own source file: fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee; never end a turn while work exists | 2026-12-12 | burst/KIT_PREAMBLE.txt:19 (H01) | method, ≤2 y |
| 22 | The exam-case catalogue the row's classes are graded against (evidence sha discipline; no invented numbers) | 2026-12-12 | evals/cases/README.md | tool, ≤60 d |

Dated sources inside their class: S1-S22 = 22. Interval, subtraction, mean,
share, band and epoch arithmetic over the dated G+B clocks above is proven math,
flagged here and excluded from that count. Hub claim/SEEN/READY instants, the
board's own note text and the lander's queue input are n/p wherever graded
above; no number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the claim instant, E2 stops being n/p and F6's
  pickup stall splits into unclaimed-wait and claimed-but-silent; the wave231
  table's SEEN cells stay B and every D is recomputed, not patched.
- If the branch ref `burst/t_261212201808471538` is recovered from a runner's
  reflog or origin, F2 narrows to "the tip was unresolved in this checkout" and
  rule 2 keeps its re-resolution check but loses the three-in-a-row wording; F1
  and F9 do not depend on it.
- If a FIX round for the audited row is later found, it would appear as a second
  commit naming the row (E12) or a FIX note in a hub export, and F9 would weaken
  to "first-try at commit level, unverified hub-side".
- If the two 404-blocked rows' briefs prove the mirror arrived earlier than their
  SEEN clock, rule 4's share (26.6%) falls and rule 1's stall mean rises; the
  wave table's SEEN cells are B and are superseded, not edited.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value is then recomputed from
  the recount.
- The previous LANDED note and the census second (E16/E17) are carried by the
  audited artefact's brief, not re-observed at the hub; if the hub disagrees,
  F7's epoch is recomputed from the hub's values.
- This file audits study rows, not code behaviour; if a later audit lands a
  second copy of this slug from another row, this file is the stand-down loser
  and writes nothing more.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git13-wave231-landing-1212.md` → 54 lines (≥5 required; the evidence
  and source tables carry 22 dated sources).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git13-wave231-landing-1212.md` → exit 0, no STALE line
  (`dated=27 oldest=2026-12-09 reference=2026-12-12`; 22 source rows, every
  dated source 2026-12-09..2026-12-12, reference 2026-12-12).
- Audited payload's own CHECK re-run (E15): `grep -cE` = 49 = its claimed 49;
  freshness `dated=21 oldest=2026-12-11 reference=2026-12-12` = its claimed 21.
- Ghost check (E3): `git cat-file -t 151306f4b978` → rc=128.
- Derived-number audit (stdlib, this run): READY→LANDED 1086 s; offset 241 s;
  seat-side wait 845 s; row service 6999 s; pre-SEEN stall 5913 s (84.48% of
  service); epoch 357+6999+116 = 7472 s = 2h04m32s; service share 93.67%;
  reactive 473 s; refill 357 / 265 / 308 / 163 s; prior-epoch tail 92 s; wave
  commit span 95 s and note span 37 s over twelve commits; offsets 184-242 s
  mean 225.0 s; seat waits 182-858 s sum 5581 s; ages at commit 5213-16694 s;
  row services 5447-16862 s mean 9437 s; pooled stall 95756 s = 92.2% of pooled
  service 103812 s; pooled land leg 8056 s = seat waits 5581 s + offsets
  2475 s, mean 732 s per row; 404-blocked share 25462 s = 26.6%; nine-seat stall
  mean 7810 s (28% below it for git13, 27.9% below the eight-seat 8200 s mean);
  seat-silent legs 2362 s (git14) and 3671 s (git36); band width 731 s
  against wave216's 1007 s. All match the tables above.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed
  in 88.01s (0:01:28)`, exit 0 (checker sub-agent, this branch's final state).
  The audited payload's own suite figure (5093 passed) is quoted
  history; this row's count is measured on its own branch state.

## Row note (for row t_2612122219263d945c)

Stand-down (done-when 0): checked 2026-12-12T23:21Z before the first edit — the
slug is absent from the tree and from every ref, `ls studies/ | grep wave231`
returns nothing, and `git log --all --grep t_2612122219263d945c` is empty; no
sibling row landed it first. The brief was fully readable (no BRIEF-MIRROR), and
the audited row's fill1g origin is not on the 404 list, so this row neither
waited nor rebuilt a brief. Only this one studies file is added by this row; the
pre-existing unstaged harness `opencode.json` edit is untouched per the Scope
note.

Chain in one line: filed 2026-12-12T20:18:08Z → (claim n/p) → SEEN+READY
21:56:41Z `151306f4b978` (rc=128 ghost) → landed commit `629e4e1` 22:10:46Z,
position 2 of the twelve-commit 95 s drain → LANDED note 22:14:47Z → probes
22:14:18Z / 22:16:43Z OPEN=0 → this row filed 22:19:26Z. Pre-SEEN stall 5913 s
= 84.5% of the 6999 s row service; land 1086 s (845 s seat wait + 241 s lander
offset); seat-zero epoch 7472 s = 2h04m32s at 93.67% service; first-try.

Lesson ranked 1st: meter filed→SEEN per row and alarm past 15 min — the stall
class is pickup, and this seat paid 5913 s of it while its ten sibling seats
paid between 4690 s and 16483 s each in the same 95-second drain.

READY note (for row t_2612122219263d945c; the sha is recorded from the live
commit, never written by hand, per this study's rank-2 rule):

```
READY burst/t_2612122219263d945c e08b9befc283
SEEN: grep -cE date = 54; freshness exit 0 (no STALE, dated=27, oldest 2026-12-09);
      pytest full suite green 5093 passed 4 skipped 312 xfailed (checker, this
      run); ghost check 151306f4b978 rc=128; squash 629e4e1 blob 158c6b6 == HEAD;
      wave pass 12 commits 95 s, epoch 7472 s at 93.67% service
```

READY record (rule 2 of this study, applied to this row's own note): the sha
above is `e08b9befc283`, the first commit carrying this file, recorded from the
live commit at 23:26:18Z (the later commits on this branch only refine this
same file: the CHECK output and the read-back corrections), and it is a real
object in this clone (`git cat-file -t e08b9be` rc=0, verified), unlike the
audited payload's `151306f4b978` (rc=128). Posting the note is lead-side (the board
transport is network-only and this environment allows no network call), so the
note is written here verbatim rather than claimed as posted — the same practice
the audited payload recorded at its lines 238-240.

## FILES

`studies/git13-wave231-landing-1212.md` (new file; only file changed on this
branch)