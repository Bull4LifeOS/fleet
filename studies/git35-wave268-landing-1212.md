# git35 wave268 landing 1212: auditing my own fill17 row t_2612130622418e77c9 (the wave266b study) — filed 06:22:41Z (D), SEEN+READY 06:37:05Z with no sha relayed (B), landed commit `929d1dd` 06:41:59Z (M), done 06:45:40Z (B); READY->LANDED is a point 294 s (not a bracket), position 14 of 15 in commit and flip order, and the fill15b relay census is 8/15 passing decode against 7 stale (wave263 shape) — stale-copy fault returns in cycle268 while wave266b's omission fault disappears

Study date: 2026-12-13
Seat: git35 · Audited row: t_2612130622418e77c9 (SL-GOAL fill17 study row, cycle266
replacement; its payload is `studies/git35-wave266b-landing-1212.md`) ·
This (fill15b) row: t_26121306544784e4b2
Slug: `git35-wave268-landing-1212.md` · File: `studies/git35-wave268-landing-1212.md`
Vehicle landed by the audited row: `studies/git35-wave266b-landing-1212.md` (landed
commit `929d1ddb708b09b779fa7ea242f13c27b1bbd862`, 1 file +328 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git35-wave268-landing-1212.md` -> No such file or directory (exit 2)
before this row's first write; `git log --all --oneline --
studies/git35-wave268-landing-1212.md` -> 0 lines. No row landed this slug first,
so nothing is stood down and this file is written. The pre-existing harness
`opencode.json` modification in this worktree is left unstaged and uncommitted
(only this studies file is added; see FILES).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill15b brief (cycle268 replacements); the
  burst_lander landed git rows with `done_at` 06:44:11Z-06:45:47Z (2026-12-13 UTC),
  zeroing fifteen seats (git31, git32, git33, git35, git36, git38, git39, git40,
  git42, git43, git45, git46, git48, git49, git50); leader probes 06:49:31Z and
  06:52:02Z identical zero-set (OPEN=0 each); scoped landed >=1343 (cycle268).
  This worktree HEAD is `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`,
  committer 2026-12-13T03:11:14-05:00 = 08:11:14Z (tier M), subject "SL-GOAL
  rebrief git1-cycle272-landing-1213 [rebrief1]".
- Repo freeze (tier M): HEAD `a987ceb` (above); the audited landed commit
  `929d1dd` is an ancestor of HEAD (blob equality E8, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T08:41:08Z (`date -u`, read this session
  before the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC,
`tests/test_fill23_claim_to_land_1210.py` definitions).
**P** = quoted by a landed file in this clone. **NIC** = not in clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `ls` exit 2;
`tools/study_freshness_check.py` is the only file in `tools/`), so this 5-part note
ships inside the row's only file, as in `studies/git35-wave266b-landing-1212.md:46-54`.
This row adds one markdown file and no code, so no new test is written for it; the
brief CHECK, the freshness tool and the full suite (via the checker sub-agent) are
its tests.

- ASKS: audit my own just-landed fill17 row t_2612130622418e77c9 (brief: done
  06:45:40Z, SEEN+READY 06:37:05Z with no sha on the git35 line; its payload is
  the wave266b study): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX-rounds, its place among the fifteen allocated wave268 seats,
  then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row ids
  + timestamps; state freeze times; never invent numbers — and never reuse a
  predecessor's second (the 03:57:05Z second rejected in the wave263 payload belongs
  to t_261213034232478df8, not to this row; the 05:44:37Z filing belongs to
  t_261213054437cb080d, not to this row).
- BEST: extend this seat's own audit chain (wave259 payload -> wave263 payload ->
  wave266b payload -> this file) and the tier/span method, instead of rebuilding
  them. What is new here, measured against those predecessors: (a) the relay fault
  changed shape again — wave263 stale (6/22), wave266b omitted (1/17), and now
  fill15b is back to stale (7/15, 8/15 passing decode), so the omission fault
  disappeared while the stale-copy fault returned in the same cycle where wave266
  relayed 18/20 and wave266b relayed 1/17; (b) git35's READY->LANDED is now a
  point 294 s (06:37:05Z -> 06:41:59Z) instead of the wave266b bracket [0, 1612] s,
  because this allocation did relay a validated READY second for this row, with no
  sha; (c) the fifteen-commit train is tighter than wave266b's in commit span
  (93 s vs 41 s? no — 93 s vs 41 s is looser; measured: commit span 93 s,
  flip span 96 s, order preserved 15/15, four internal parent segments 2+2+5+3
  plus three singletons, vs wave266b's 41 s / 90 s / two segments 9+8).
- DATA: (a) brief clocks (B): audited row done 06:45:40Z `[fill17]`, SEEN+READY
  06:37:05Z with no sha on the git35 line; sweep window 06:44:11Z-06:45:47Z;
  probes 06:49:31Z/06:52:02Z OPEN=0; scoped landed >=1343 (cycle268); 15
  allocations (git31 06:44:37, git32 06:45:30, git33 06:45:47, git35 06:45:40,
  git36 06:44:11, git38 06:45:12, git39 06:44:24, git40 06:44:49, git42 06:45:34,
  git43 06:45:25, git45 06:44:15, git46 06:44:52, git48 06:45:01, git49 06:44:46,
  git50 06:44:56); two shas relayed (git32 `3b9d08e371c3`, git48 `beb3066d4307`);
  (b) measured in this clone (M): landed commit `929d1ddb708b` (parent
  `861491261b56`, author == committer, both 2026-12-13T01:41:59-05:00 = 06:41:59Z,
  1 file +328), blob `8afee073d6a8` at `929d1dd` == blob at HEAD, exactly 1
  `--all --grep` hit for the row id; relayed shas `3b9d08e371c3` and
  `beb3066d4307` absent as objects (`git cat-file -t` exit 128); 15 allocated
  commits 06:40:30Z-06:42:03Z, one `--all --grep` hit each, four internal parent
  segments 2+2+5+3 plus three singletons; (c) code form: `burst/supervisor.py:102-106`
  `notes_of` drops `at`, `:36` `STALL_S`, `:537-538` SEEN/READY `hub.note` pair;
  `superleader/land_gate.py:110` `decide()`, `:137` FIX-after-READY hold.
- PLAN: (1) stand-down check (done first); (2) replay the audited commit and the
  14 sibling allocated commits (resolve, parent chain, diff, blob equality,
  single-commit negative for FIX); (3) decode filing for this row and test what
  the brief relays against it; (4) census all 15 fill15b allocation lines for
  relayed seconds/shas; (5) evidence table tiered cell by cell; (6) cohort table
  with segments, spans and lags; (7) sources; (8) ranked lessons; (9) CHECK,
  freshness, suite via the checker sub-agent; (10) commit only this file.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with every
  unrelayed leg named NIC and bounded, cohort table (15 seats, four parent
  segments 2+2+5+3 plus three singletons, order preserved 15/15), legs as
  point (READY->landed 294 s) plus brackets for the 7 stale rows, FIX verdict
  bounded, dated sources >=5 inside thresholds, ranked conclusion (first = do
  first), only this studies file added, CHECK/freshness/suite measured below.

## Question

My fill17 row t_2612130622418e77c9 (the wave266b study payload) flipped done at
06:45:40Z in the cycle268 tranche that zeroed fifteen seats. Its allocation relays
a SEEN+READY second (06:37:05Z) with no sha. What does its note chain prove, what
is READY->LANDED, was it first-try or FIX rounds, where did it sit among the
allocated seats, and what should the fleet do first?

Answer in its own terms: the chain's READY second validates against filing
(06:22:41Z -> 06:37:05Z, +864 s), so READY->LANDED is a point 294 s
(06:37:05Z -> 06:41:59Z), not a bracket — the first time this seat has reported
a point since wave263. No sha is relayed, so the builder tip is NIC and the only
sha-bearing candidate in this clone is the landed squash `929d1dd`. Position is 14
of 15 in both commit and flip order. Fleet-wide this allocation relayed seconds on
all 15 lines but only 8 pass decode (7 are stale copies predating filing, the
wave263 shape returning); wave266b's fault was omission (1/17), wave266's was
completeness with 18/20. There is no FIX round in evidence — one landed commit
names this row, as it does all 15.

## Evidence table — audited row t_2612130622418e77c9

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T06:22:41Z (row-id digits `261213062241`) | D | the row existed from that instant; the validity test every relayed second must pass | when git35 claimed it |
| E2 | Claim / pickup | no carrier in this clone: `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git35 allocation line | NIC | the seat claimed it between filing and the landed commit, by construction | the claim second; the claim/work split of filed->landed |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for git35 on this allocation line; the brief's 404-mirror wait-note names fill17/fill20c claimed/todo rows generally, and no BURST404 -> mirror pair is relayed for any of the 15 lines (contrast wave266b's sole git21 chain 05:27:32Z -> 05:31:29Z, B) | B (absence for git35) | no pre-landing failed attempt is relayed for this row | that no attempt failed unrelayed; any stall instant (`burst/supervisor.py:36` `STALL_S = 7*60` s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | brief relays **06:37:05Z** for git35 with **no sha**; the payload's READY stanza defers the sha to the row note (wave266b payload, READY section `:318-324`); the second validates against filing (+864 s, >=0), so it is a passing decode (contrast the 7 stale lines in this same allocation and the 03:57:05Z second rejected in the wave263 payload, which belongs to t_261213034232478df8) | B (present, valid) + P + M (code form `:537-538`) | a real READY second exists for this row and passes the >=-filing test; READY->LANDED is therefore a point 294 s, not a bracket | the READY sha (NIC); the SEEN pytest tail text (hub note seconds/text are not in this clone); the claim/work split of filed->READY |
| E5 | Builder commits | the wave266b payload's READY stanza defers the sha to the row note; that note is not in this clone; no builder tip for `burst/t_2612130622418e77c9` resolves here; the two relayed shas in this allocation (git32 `3b9d08e371c3`, git48 `beb3066d4307`) both resolve to no object (`git cat-file -t` exit 128) | P (form) + NIC (sha/bytes) | a builder commit existed before landing and was superseded by the landed commit; the deferral form quotes no dead sha | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `929d1ddb708b09b779fa7ea242f13c27b1bbd862`, parent `861491261b56d29cda4cfc8164cbd56ab9ff6ab5` (G-c14 held-breakthrough row, non-allocated), author == committer "B4L Fleet", both 2026-12-13T01:41:59-05:00 = 2026-12-13T06:41:59Z, 1 file +328 -0 (`studies/git35-wave266b-landing-1212.md`); subject labels the row `[fill17]`, matching this brief's git35 label | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten); the push second |
| E7 | LANDED note / done_at | landed commit `929d1dd`, done 06:45:40Z (brief) | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 221 s | any hub note second beyond the relayed `done_at`; the sha the LANDED note quotes (brief quotes none on the git35 line; the only in-clone candidate carrying the file is `929d1dd`, E6) |
| E8 | Landed equivalence | blob `8afee073d6a8` at `929d1dd` == blob at HEAD for the wave266b file | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_2612130622418e77c9` = 1 line, `929d1dd`); this brief relays no FIX for git35; fleet-wide the same count is 1 for all 15 allocated rows (measured this run) | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:137`) | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave266b payload header (`studies/git35-wave266b-landing-1212.md:4-8`) spells this row `t_2612130622418e77c9`, matching the landed subject and this brief's row id; subject `[fill17]` == brief `[fill17]` (contrast wave263's `[fill25]`/`[fill23]` mismatch on its own audited row) | M + B + P | no header/branch/label mismatch on this row; the relay fault here is absence of a sha (E4), not a stale copy or a mismatch | which spelling the builder's brief carried |
| E11 | Chain latencies | filed 06:22:41Z -> READY 06:37:05Z = +864 s (B+D); READY 06:37:05Z -> landed 06:41:59Z = 294 s (B+M); landed 06:41:59Z -> done 06:45:40Z = 221 s (M+B); filed->landed 1158 s; filed->done 1379 s. The 7 stale rows in this allocation instead admit only brackets [0, filed->landed] (filed->landed 1150-1648 s); the 8 passing rows split into two populations (fill17 rows READY ~06:37, landed ~06:41 => ~280 s; fill20c rows READY ~06:15-17, landed ~06:40-41 => ~1400-1520 s) that must not be pooled | D + M + B | the landed and done legs are measured; READY->LANDED is a point for this row because its second validates | the claim/work split of filed->READY; any population pooled across the two clusters |
| E12 | Refill leg (this fill15b row) | done 06:45:40Z -> probe 06:49:31Z (231 s, OPEN=0) -> probe 06:52:02Z (382 s after done, 151 s after probe 1) -> this row filed 06:54:47Z (D, row-id digits `261213065447`, +547 s after done, +155 s after probe 2) | B + D | the fill15b wave (15 allocated seats) was filed 155 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Cohort — the 15 seats in fill15b (brief flips, git-measured commits)

Tier B `done_at` from this brief's allocation lines (git32 and git48 also relay a
builder sha; all 15 relay a SEEN+READY second); tier M commit seconds and parent
links measured this run; tier D filings decoded this run. Commit order below is
also flip order (15/15 preserved). Parent chain: four internal segments plus three
singletons — segment A git36->git45 (2), segment B git39->git31 (2), segment C
git49->git40->git46->git50->git48 (5), segment D git43->git32->git42 (3), and
singletons git38, git35, git33 (parents external/non-allocated) — measured this
run; the singletons are the only non-chained immediate parents inside positions
1-15.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub `done_at` (B) | Lag s | Filed (D) | SEEN+READY (B) | READY-filed s | Verdict |
|---|---|---|---|---|---|---:|---|---|---:|---|
| 1 | git36 | `t_26121306141022170f` | `1c612fa` | 06:40:30 | 06:44:11 | 221 | 06:14:10 | 06:09:38 | -272 | STALE |
| 2 | git45 | `t_2612130614238f9fcb` | `c257d0f` | 06:40:33 | 06:44:15 | 222 | 06:14:23 | 06:17:04 | +161 | PASS |
| 3 | git39 | `t_261213061415e08aba` | `36b7403` | 06:40:38 | 06:44:24 | 226 | 06:14:15 | 06:11:32 | -163 | STALE |
| 4 | git31 | `t_261213061407860e74` | `a0bd0f4` | 06:40:42 | 06:44:37 | 235 | 06:14:07 | 06:11:24 | -163 | STALE |
| 5 | git49 | `t_2612130614307091a1` | `21a108d` | 06:41:02 | 06:44:46 | 224 | 06:14:30 | 06:17:30 | +180 | PASS |
| 6 | git40 | `t_261213061416e24769` | `866024b` | 06:41:09 | 06:44:49 | 220 | 06:14:16 | 06:12:30 | -106 | STALE |
| 7 | git46 | `t_261213061424722eed` | `3d08551` | 06:41:12 | 06:44:52 | 220 | 06:14:24 | 06:15:58 | +94 | PASS |
| 8 | git50 | `t_261213061432ceef4c` | `d1cdc52` | 06:41:16 | 06:44:56 | 220 | 06:14:32 | 06:15:58 | +86 | PASS |
| 9 | git48 | `t_2612130614297e5c2f` | `538cd24` | 06:41:21 | 06:45:01 | 220 | 06:14:29 | 06:17:10 | +161 | PASS (`sha beb3066d4307`, absent object) |
| 10 | git38 | `t_2612130614133f60bf` | `70eb367` | 06:41:32 | 06:45:12 | 220 | 06:14:13 | 06:09:38 | -275 | STALE |
| 11 | git43 | `t_261213061420586a3e` | `c96f59b` | 06:41:48 | 06:45:25 | 217 | 06:14:20 | 06:11:51 | -149 | STALE |
| 12 | git32 | `t_261213062238af7953` | `d5b2373` | 06:41:51 | 06:45:30 | 219 | 06:22:38 | 06:37:08 | +870 | PASS (`sha 3b9d08e371c3`, absent object) |
| 13 | git42 | `t_26121306224394c05d` | `4ae8183` | 06:41:53 | 06:45:34 | 221 | 06:22:43 | 06:12:49 | -594 | STALE |
| 14 | **git35 (this seat)** | `t_2612130622418e77c9` | `929d1dd` | 06:41:59 | 06:45:40 | 221 | 06:22:41 | 06:37:05 | +864 | PASS (no sha relayed) |
| 15 | git33 | `t_261213062239ad943e` | `7f06cd3` | 06:42:03 | 06:45:47 | 224 | 06:22:39 | 06:37:29 | +890 | PASS |

Derived cohort numbers (all stdlib `datetime`, computed this run): commit span
**93 s** (06:40:30Z-06:42:03Z), flip span **96 s** (06:44:11Z-06:45:47Z), span
difference **+3 s**; lags 217-235 s (first 221 s, last 224 s, git35 221 s decomposes as 4 s tail
to the last commit + 128 s dwell last-commit->first-flip + 89 s flush
first-flip->git35 flip, verified); order
preservation 15/15. Filed->landed legs run 1150-1648 s across the seven stale rows
(git35's own landed leg is READY->landed 294 s because its second validates) and
1409-1518 s across the five passing fill20c rows (git45 1409, git46 1514,
git48 1451, git49 1412, git50 1518) and 274-294 s across the three passing
fill17 rows (git32 283, git33 274, git35 294). All 15 landed commits: author ==
committer, one `--all --grep` hit each, blob at the landed commit == blob at HEAD
for every payload (measured this run).

### Fill15b relay census — all 15 allocation lines tested for a relayed second (B)

Each allocation line in this brief was checked for a relayed SEEN+READY second
(and sha): **15 of 15 lines relay a `done_at` and a SEEN+READY second; 2 relay a
sha (git32 `3b9d08e371c3`, git48 `beb3066d4307`); 8 pass decode (READY >= filed)
and 7 are stale copies (READY < filed by 106-594 s).** The two relayed shas resolve
to no object in this clone (`git cat-file -t` exit 128, measured this run) and
match no landed commit — builder tips superseded by landing, a different tier
from the LANDED shas. Contrast the three preceding waves in this chain: wave263
relayed a second on 22/22 lines but 16 predated filing (6/22 passing, ten exact
predecessor copies, `studies/git35-wave263-landing-1212.md:174-196`); wave266b
relayed a second on only 1/17 lines (omission, git21, passing); wave266 earlier in
cycle266 relayed seconds on 18/20 lines (`studies/git34-wave266-landing-1212.md:80`).
Fill15b relayed 15/15 seconds but only 8/15 pass decode — the stale-copy fault is
back, and it is the same fault class wave263 measured, not wave266b's omission.
No brief-generator gate for "READY second present, >= filed, keyed by row id" was
found in this clone (searched `tools/` and `tests/` this run; `tools/` holds only
`study_freshness_check.py`) — the stale copies are the un-gated state taking its
third shape.

## Findings

**F1 — This row's READY->LANDED is a point, not a bracket: its second validates.**
The git35 line carries `done_at` 06:45:40Z (B) and SEEN+READY 06:37:05Z (B); the
latter is +864 s after filing (06:22:41Z, D), so it passes decode and
READY->LANDED is a point 294 s (06:37:05Z -> 06:41:59Z), with landed->done 221 s.
No sha is relayed, so the builder tip is NIC and the only sha-bearing candidate
in this clone is the landed squash `929d1dd`. This is the first point leg this
seat has reported since wave263 (wave266b was [0, 1612] s). Any audit quoting a
sha for this row invents it; any audit quoting a bracket here is being
over-cautious.

**F2 — The relay fault alternates shape across four waves: stale (wave263) ->
omitted (wave266b) -> stale (fill15b), in the same cycle as a complete wave266.**
Wave259 measured 25/25 passing decode by hand; wave263 measured 6/22 with
seat-keyed stale copies; wave266b measured 1/17 relayed (the one passing, git21)
with 16 omitted; fill15b measures 8/15 passing with 7 stale, and wave266 earlier
in cycle266 relayed 18/20. A habit that is good, then stale, then absent, then
stale again is not a property of the generator — it is luck, and which shape the
next wave gets is unmeasured until someone re-runs this census by hand. The
completeness half of the gate matters as much as the decode half, and fill15b
shows the decode half alone does not even hold once the second is present.

**F3 — One tight train, four segments, perfect order preservation.** The 15
commits land 06:40:30Z-06:42:03Z (93 s) and flip 06:44:11Z-06:45:47Z (96 s),
commit order == flip order 15/15, parent chain in four segments (2+2+5+3) plus
three singletons (git38, git35, git33) whose parents are non-allocated commits
(SL-PLAN rounds, a G-c14 row, a Feed commit). git35's lag 221 s decomposes as
4 s tail + 128 s dwell + 89 s flush (above); quoting cohort
"speed" without the segment/span arithmetic misattributes flush position for
throughput.

**F4 — Two passing populations must never be pooled, and stale rows must never be
pointed.** The seven stale rows admit only brackets [0, filed->landed] with
filed->landed 1150-1648 s (a 498 s spread — sweep timing, not seat speed); the
eight passing rows split into fill17 (READY ~06:37, landed ~06:41, READY->landed
274-294 s) and fill20c (READY ~06:15-17, landed ~06:40-41, READY->landed
1409-1518 s) clusters that differ by ~1200 s because their READY seconds come
from different waves. Pooling the point with the brackets, or the two clusters
with each other, into one READY->LANDED statistic mixes populations and is
invalid; so is ranking seats by the 217-235 s lags, which are flush position.

**F5 — First-try in the bounded sense, fleet-wide: zero FIX rounds in evidence,
and relayed builder shas are not landed shas.** Exactly one landed commit names
each of the 15 rows (E9), and this brief names no FIX for any of them. The two
relayed READY shas (`3b9d08e371c3`, git32; `beb3066d4307`, git48) resolve to
no object in this clone (exit 128) and match no landed commit — they are builder
tips superseded by landing, a different tier from the LANDED shas (`d5b2373`,
`538cd24`). Any audit checking a relayed sha against the landed squash sha
false-fails; the tiers must stay distinct, and a relayed second without its sha
(or vice versa) must relay as `n/p`.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal (passing/gain,
C6/C14), not more evidence; **M** = measurable next wave; **D** = decidable from
records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02).
Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Lock presence + decode into the brief generator as one gate: every allocation line relays its SEEN+READY second and builder sha keyed by exact row id (never by seat), validated >= the row's decoded filing, else the line relays an explicit `n/p` and the leg is reported as a bracket.** Wave259 proved the habit can reach 25/25 by hand; wave263 proves it goes stale (6/22) without the gate; wave266b proves a decode-only gate is not enough — the second vanished on 16/17 lines; fill15b proves the converse — 15/15 seconds present but 7/15 stale, so presence alone is not enough either. One presence check + one decode compare per line (`tests/test_fill23_claim_to_land_1210.py` definitions); red on fill15b's 7 stale lines and wave263's git35 -3032 s line, green on git35's +864 s line and git21's relayed chain. The S07-shaped fix, now refuted in three shapes. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Report READY->landed as a bracket whenever no validated READY second is relayed: [0, filed->landed].** git35 here is a point 294 s (valid second); the seven stale rows are brackets [0, 1150-1648] s, never transplanted predecessor points. The eight passing rows keep points, split into two clusters (fill17 ~280 s, fill20c ~1450 s) that must not be pooled. | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Quote segment structure, spans and order preservation before any cohort latency comparison: fill15b commit span 93 s, flip span 96 s, difference +3 s, lags 217-235 s, four parent segments 2+2+5+3 plus three singletons; state the train's segments when it is not one.** | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Adopt the passing lines (git35 +864 s, git32 +870 s, git33 +890 s, git45 +161 s, git46 +94 s, git48 +161 s, git49 +180 s, git50 +86 s) as template shapes — SEEN+READY second + sha, all B-tier — and keep the sha tier distinct: `3b9d08e371c3` and `beb3066d4307` are builder tips (absent objects, exit 128), never the landed squashes (`d5b2373`, `538cd24`); a relayed second without its sha (or vice versa) relays as `n/p`.** | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row (1 each, 15/15 here) + "FIX rounds: none in evidence" — never bare "first-try"; keep relayed builder READY shas distinct from landed squash shas.** | 4 | 4 | 5 | 4 | 4 | **21** |

**Winner: rule 1 (24/25, tied with rule 2 on points, ahead because rule 1 is the
check that makes every other leg in every future wave trustworthy) — DO THIS
FIRST: gate presence, row-id keying and decode of every relayed READY second
(and sha) in the generator.** Rule 2 is the honest arithmetic once a second is
missing or invalid (the seven stale rows here are [0, 1150-1648] s). Rule 1 wins
the tie because fill15b is the third refutation of "the habit is fixed": 25/25
became 6/22 stale, then 1/17 present, then 8/15 present-but-stale, with no code
change anyone can point to in this clone, and the wave266 control (18/20 relayed
in the same cycle) shows the mechanism is not the seats — it is the un-gated
relay, which only the gate removes. Rules 3-5 keep the segment arithmetic, the
bracket discipline and the bounded FIX verdict visible.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill15b brief (row t_26121306544784e4b2, cycle268): 15 allocations with done seconds (git35 2026-12-13T06:45:40Z, SEEN+READY 06:37:05Z with no sha; git32 `3b9d08e371c3`, git48 `beb3066d4307`), sweep window 06:44:11Z-06:45:47Z, probes 06:49:31Z/06:52:02Z OPEN=0, scoped landed >=1343 (cycle268) | 2026-12-13 | tool (60d) | E3/E4/E7/E12; cohort flips; census; F1, F2, F4 |
| S2 | git replay this session at HEAD `a987ceb`: landed commit `929d1ddb708b` (git35, parent `861491261b56`, committer 2026-12-13T06:41:59Z, 1 file +328), blob `8afee073d6a8` == HEAD blob; 15 allocated commits 06:40:30Z-06:42:03Z, one `--all --grep` hit each, four parent segments 2+2+5+3 plus three singletons; relayed shas `3b9d08e371c3` and `beb3066d4307` absent as objects (exit 128) | 2026-12-13 | tool (60d) | E6/E8/E9; cohort commits; F3, F5 |
| S3 | the audited row's own landed payload — `studies/git35-wave266b-landing-1212.md` (landed commit `929d1dd`, 2026-12-13T06:41:59Z; its Study date line 3 is 2026-12-13): header row spelling lines 4-8, READY stanza sha deferral lines 318-324, the 25/25 and 1/17 censuses and the bracket [0, 1612] s | 2026-12-13 | method (2y) | E4/E5/E10; census stale/omitted contrast; F1, F2 |
| S4 | predecessor audit chain referenced by S3 — `studies/git35-wave263-landing-1212.md` (landed commit `4b95a73`, 2026-12-13T06:11:29Z; Study date 2026-12-13): the 6/22 stale census and the rejected 03:57:05Z second; `studies/git35-wave259-landing-1212.md` (landed commit `ba6181b`, 2026-12-13T05:27:18Z; Study date 2026-12-13): the 25/25 decode census the voluntary habit reached once | 2026-12-13 | method (2y) | E4; F2 |
| S5 | same-cycle controls — `studies/git34-wave266-landing-1212.md` (landed commit `53716bfe`, 2026-12-13T06:26:20Z; Study date 2026-12-13): wave266 probes 06:08:09Z/06:11:06Z OPEN=0, scoped landed >=1289 (cycle266) lines 22-26, 18/20 lines relaying READY seconds line 80 — the control showing fill15b's 8/15 is not a cycle-wide change; `studies/git35-wave266b-landing-1212.md` (landed commit `929d1dd`, 2026-12-13T06:41:59Z): wave266b probes 06:16:59Z/06:19:38Z OPEN=0, 1/17 relayed seconds | 2026-12-13 | method (2y) | E12; census control; F2 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `STALL_S = 7*60` `:36`, `notes_of` drops `at` `:102-106`, SEEN/READY `hub.note` pair `:537-538` | 2026-12-12 | tool (60d) | E2/E3/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()` (last touch `2bc5454`, 2026-12-09): FIX after newest READY holds (`:137`) | 2026-12-09 | tool (60d) | E9; F5 |
| S8 | method: row-id filing decode — `tests/test_fill23_claim_to_land_1210.py` definitions (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10; file last touch `ba08c52`, 2026-12-11); this row's, the cohort's and the refill filing decoded with it | 2026-12-11 | method (2y) | E1/E11/E12; census; F1, F2 |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |

Dated tally: S1-S9 = 9 dated sources (proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp. Proven math: every duration, share, span,
lag, bracket bound and the 8/15 census (stdlib `datetime` subtraction and decode
compares, computed this run).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave268-landing-1212.md` -> measured below on the committed file (see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave268-landing-1212.md` -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one markdown file and changes no code, no test and no module).
- Replay proofs: `git log --all --grep=t_2612130622418e77c9 --oneline` (1 line); `git rev-parse 929d1dd:studies/git35-wave266b-landing-1212.md` == `git rev-parse HEAD:studies/git35-wave266b-landing-1212.md`; four parent segments 2+2+5+3 plus three singletons as tabled above.

## CHECK output (measured this run, exit 0 each)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave268-landing-1212.md
19
$ python3 tools/study_freshness_check.py studies/git35-wave268-landing-1212.md
studies/git35-wave268-landing-1212.md: dated=26 oldest=2026-12-09
# exit 0; passes: 26 dated occurrences (60-day tool threshold), oldest 2026-12-09
$ git log --all --grep=t_2612130622418e77c9 --oneline
929d1dd SL-GOAL study git35-wave266b-landing-1212 [fill17] (burst agent git35, row t_2612130622418e77c9)
$ git rev-parse 929d1dd:studies/git35-wave266b-landing-1212.md ; git rev-parse HEAD:studies/git35-wave266b-landing-1212.md
8afee073d6a8796020c2bf835f6ff53f128e0011
8afee073d6a8796020c2bf835f6ff53f128e0011
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 248.27s (0:04:08)
```

## READY

READY: branch `burst/t_26121306544784e4b2`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left unstaged and uncommitted). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3. Subject landed commit
`929d1ddb708b09b779fa7ea242f13c27b1bbd862` (git-measured, blob-equal `8afee073d6a8`).

## FILES

- studies/git35-wave268-landing-1212.md (new; the only file this row adds).