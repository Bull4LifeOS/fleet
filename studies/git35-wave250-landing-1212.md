# git35 wave250 landing 1212: auditing my own fill21 row t_26121301521339042d (the wave247 study) — filed 01:52:13Z (D), landed commit `caa9d06` 02:10:31Z (M), done 02:12:38Z (B); the brief's SEEN+READY second 01:27:22Z predates filing by 1491 s and is the predecessor row's second, so READY->LANDED is a bracket [0, 1098] s not a point, filed->landed 1098 s (89.6%) + landed->done 127 s, position 1 of 4 allocated seats in both commit and flip order on a -3 s span difference

Study date: 2026-12-13
Seat: git35 · Audited row: t_26121301521339042d (SL-GOAL fill21 study row, cycle247
replacement; its payload is `studies/git35-wave247-landing-1212.md`) · This (fill4e)
row: t_261213022413839ccb
Slug: `git35-wave250-landing-1212.md` · File: `studies/git35-wave250-landing-1212.md`
Vehicle landed by the audited row: `studies/git35-wave247-landing-1212.md` (landed
commit `caa9d065dd78f84b8e23e11a65837ca05246be3e`, 1 file +258 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git35-wave250-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red: `ls` exit 2, "No such file or directory"); `ls studies/*wave250*` ->
no such file (no sibling wave250 slug in-tree yet); `git log --all --oneline --
studies/git35-wave250-landing-1212.md` -> 0 lines. No row landed this slug first, so
nothing is stood down and this file is written. The pre-existing harness
`opencode.json` modification in this worktree is left unstaged and uncommitted.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill4e brief (cycle250 replacements); burst_lander
  landed 4 git rows with `done_at` 02:12:38Z-02:12:47Z (2026-12-13 UTC), leader probes
  2026-12-13T02:19:39Z and 2026-12-13T02:21:51Z each OPEN=0, scoped landed >=1103
  (cycle250). This worktree branch is `burst/t_261213022413839ccb` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer 2026-12-13T02:41:29Z (tier M).
- Allocation-line clock under audit (tier B, rejected below): the brief relays
  "SEEN+READY 01:27:22Z" on the git35 line for row t_26121301521339042d. That second
  is 1491 s before the row's decoded filing (01:52:13Z, tier D) and matches exactly
  the predecessor fill20 row t_261213003943df16f5's fused SEEN+READY second
  (`studies/git35-wave247-landing-1212.md:1`, `:62-63`, `:108`).
- Repo freeze (tier M): HEAD `fead2d0` (above); the audited landed commit `caa9d06` is
  an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:04:12Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`ls-tree`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:8`, and `notes_of` drops
`at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147-149`).
**P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git35-wave247-landing-1212.md:41-45`.

- ASKS: audit my own just-landed fill21 row t_26121301521339042d (brief: done
  02:12:38Z, parenthetical SEEN+READY 01:27:22Z): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX-rounds, its place among the four
  allocated wave250 seats, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers — in particular, never quote a READY second that predates filing.
- BEST: extend this seat's own audit chain (wave241 payload -> wave247 payload -> this
  file; landed commit `caa9d06` cited as the wave247 segment's git35 commit by
  `studies/git34-wave249-landing-1212.md` and `studies/git38-wave249-landing-1212.md`)
  and the span-difference/tier method, instead of rebuilding them. What is new here:
  (a) the allocation line's READY second is provably the predecessor row's, not this
  row's — so the headline latency this wave is a bracket, and the relay itself is the
  finding; (b) a 4-seat allocated cohort that is a consecutive parent chain bounded by
  a non-allocated git5 commit before and a Feed commit after, with commit span 12 s
  and flip span 9 s (span difference -3 s); (c) two filing batches (01:52 vs 02:01)
  inside one landing minute, splitting filed->done by ~526 s with no seat-speed
  content.
- DATA: (a) brief clocks (B): audited row done 02:12:38Z; rejected SEEN+READY
  01:27:22Z (1491 s before decoded filing, equals predecessor's); the other three
  allocations' done seconds (git25 02:12:41Z, git27 02:12:44Z, git33 02:12:47Z) and
  git33's equally predecessor-shaped parenthetical (01:27:46Z); probes
  02:19:39Z/02:21:51Z OPEN=0; scoped landed >=1103 cycle250; (b) measured in this
  clone (M): landed commit `caa9d065dd78` (parent `6667148d6dcc`, author == committer,
  both 2026-12-12T21:10:31-05:00 = 2026-12-13T02:10:31Z, 1 file +258), blob
  `894d7da8a716` at `caa9d06` == blob at HEAD for the wave247 file (ancestor exit 0),
  the four allocated commits consecutive (`caa9d06` -> `cf4b68b` -> `8bd6226` ->
  `f529df7`, parent-checked), exactly 1 `--all --grep` hit for the row; (c) code
  form: `burst/supervisor.py:537-538` SEEN-then-READY `hub.note` writers on green,
  `superleader/land_gate.py:110-145` `decide()`.
- PLAN: (1) stand-down check (done first); (2) replay the subject commit and the
  three sibling allocated commits (resolve, ancestor, parent chain, diff, blob
  equality, single-commit negative for FIX); (3) decode filing for all four rows and
  test the brief's READY second against it; (4) evidence table with a tier per cell,
  READY legs graded as brackets where the relay fails; (5) cohort table with
  tail+dwell+flush and span difference; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite via the checker sub-agent; (9) commit only this file.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with the relay
  discrepancy proved (1491 s), cohort table (4 seats, consecutive chain, span
  difference -3 s), legs graded honestly (filed->landed 1098 s point; READY->LANDED
  bracket [0, 1098] s; landed->done 127 s point), FIX verdict bounded, dated sources
  >=5 inside thresholds, ranked conclusion (first = do first), only this studies file
  added, CHECK/freshness/suite measured below.

## Question

My fill21 row t_26121301521339042d (the wave247 study payload) flipped done at
02:12:38Z in the cycle250 landings that zeroed four seats. The brief also relays a
SEEN+READY second of 01:27:22Z for it. What does its note chain prove, what is
READY->LANDED, was it first-try or FIX rounds, where did it sit among the four
allocated seats, and what should the fleet do first?

Answer in its own terms: the relayed READY second cannot be this row's — it precedes
the row's decoded filing by 1491 s and is exactly its predecessor's fused second — so
READY->LANDED is a bracket [0, 1098] s and any 2589 s READY->landed or 2716 s
READY->done "point" from that relay is false. The provable legs are filed->landed
1098 s (89.6% of the 1225 s filed->done) and landed->done 127 s. Position is 1 of 4 in
both commit and flip order; the 124-128 s lag band is the -3 s span difference
(flip span 9 s minus commit span 12 s) plus a 115 s dwell, not seat speed; and there
is no FIX round in evidence — one landed commit names the row.

## Evidence table — audited row t_26121301521339042d

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:52:13Z (row-id digits `261213015213`) | D | the row existed from that instant; any READY second before it is impossible for this row | when git35 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone (`.gitignore:8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git35 allocation line | NIC | the seat claimed it between filing and the landed commit, by construction | the claim second; the claim/work split of filed->landed |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for git35 on this allocation line; the brief's BURST/404 wait-note names the fill20b/fill4e claiming rows generally, not a git35 second | B (absence) | no pre-landing failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code (`burst/supervisor.py:36` `STALL_S` = 7*60 s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | brief relays 01:27:22Z — **rejected**: 1491 s before E1 (D) and identical to the predecessor row t_261213003943df16f5's fused SEEN+READY (`studies/git35-wave247-landing-1212.md:1`, `:108`); the payload's READY stanza names the branch and defers the sha to the row note (`studies/git35-wave247-landing-1212.md:251-254`), which is not in this clone | B (rejected) + D + P (form) + M (code form) | SEEN then READY are machine-written in that order on green (the `hub.note` pair in `burst/supervisor.py`); a fused second is that code's normal shape for the predecessor, and its reappearance here is a copy, not this row's clock; this row's own READY second is NIC | this row's READY second or sha; READY->LANDED as a point (bracket only, E11) |
| E5 | Builder commits | the wave247 payload's READY stanza (`:251-254`) defers the sha to the row note; that note is not in this clone; no builder tip for `burst/t_26121301521339042d` resolves here | P (form) + NIC (sha/bytes) | a builder commit existed before landing and was superseded by the landed commit; the deferral form quotes no dead sha | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `caa9d065dd78f84b8e23e11a65837ca05246be3e`, parent `6667148d6dcc` (git5 SL-PLAN, non-allocated), author == committer, both 2026-12-12T21:10:31-05:00 = 2026-12-13T02:10:31Z, 1 file +258 -0 (`studies/git35-wave247-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten); the push second |
| E7 | LANDED note / done_at | landed commit `caa9d06`, at 02:12:38Z (brief) | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 127 s | any hub note second beyond the relayed `done_at`; the sha the LANDED note quotes (brief quotes none; the only in-clone candidate carrying the file is `caa9d06`, E6) |
| E8 | Landed equivalence | blob `894d7da8a716` at `caa9d06` == blob at HEAD for the wave247 file; ancestor exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_26121301521339042d` = 1 line); this brief relays no FIX for git35 (its FIX-adjacent line, "READY19 pending lander", names git20, another seat); predecessor-wave contrast git23 took FIX round-1 then re-READY (`studies/git35-wave241-landing-1212.md:186-191`) | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave247 payload line 6 (header) and READY stanza (line 251) both spell this row `t_26121301521339042d`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->landed 1098 s (18m18s, 89.6% of filed->done); landed->done 127 s; filed->done 1225 s (20m25s); READY->landed bracket [0, 1098] s, READY->done bracket [127, 1225] s (own READY second NIC, E4); the rejected relay would falsely give READY->landed 2589 s and READY->done 2716 s | D + M + B | every provable leg is a point; the READY legs are tight brackets set by filing and landing, never smoothed into points | the split of filed->landed into claim/work/READY-wait |
| E12 | Refill leg (this fill4e row) | done 02:12:38Z -> probe 02:19:39Z (421 s, OPEN=0) -> probe 02:21:51Z (553 s after done, 132 s after probe 1) -> this row filed 2026-12-13T02:24:13Z (D) = 695 s after done, 142 s after probe 2 | B + D | the fill4e wave (4 allocated seats) was filed 142 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Cohort — the four allocated wave250 seats (brief flips, git-measured commits)

Tier B `done_at` seconds from this brief's allocation lines; tier M commit seconds,
parent chain and filing decodes measured this run. The four landed commits are a
**consecutive parent chain** `caa9d06` (git35) -> `cf4b68b` (git25) -> `8bd6226`
(git27) -> `f529df7` (git33), bounded before by the non-allocated git5 commit
`6667148` (parent `325df53`) and after by Feed `5134f49` — a 6-commit segment of
which this brief allocates the middle four. These four are the allocated zeroed
seats, not a claimed complete drain census (the brief names READY19/git20 still
pending the lander at checker scan).

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub `done_at` (B) | Lag s | tail + dwell + flush | Filed (D) | Filed->done s |
|---|---|---|---|---|---|---:|---|---|---:|
| 1 | **git35 (this seat)** | `t_26121301521339042d` | `caa9d06` | 02:10:31 | 02:12:38 | 127 | 12 + 115 + 0 | 01:52:13 | 1225 |
| 2 | git25 | `t_26121302010230ddd5` | `cf4b68b` | 02:10:33 | 02:12:41 | 128 | 10 + 115 + 3 | 02:01:02 | 699 |
| 3 | git27 | `t_2612130201046558f1` | `8bd6226` | 02:10:36 | 02:12:44 | 128 | 7 + 115 + 6 | 02:01:04 | 700 |
| 4 | git33 | `t_26121301521131bed1` | `f529df7` | 02:10:43 | 02:12:47 | 124 | 0 + 115 + 9 | 01:52:11 | 1236 |

Derived cohort numbers (all stdlib, this run): allocated
commit span **12 s** (02:10:31Z-02:10:43Z), flip span **9 s** (02:12:38Z-02:12:47Z),
span difference **-3 s**, dwell (last allocated commit -> first allocated flip)
**115 s**; lags 124-128 s, band 4 s; order preservation 4/4 in both orders;
tail+dwell+flush sums verified 4/4. Filed->done splits by **filing batch**, not by
seat: the 01:52 batch (git35 1225 s, git33 1236 s) vs the 02:01 batch (git25 699 s,
git27 700 s) — a ~526 s gap that is filing time, identical in kind to the span
arithmetic of wave247/wave249 at larger scale. All four landed commits: author ==
committer, ancestors of HEAD (measured this run).

Note on git33's allocation parenthetical: the brief relays "SEEN+READY 01:27:46Z"
for git33's just-landed row `t_26121301521131bed1` (filed 01:52:11Z, D) — also
before filing, and exactly the predecessor git33 row's READY second in the wave247
table (`studies/git35-wave247-landing-1212.md:139`). The copy pattern is therefore
not git35 alone: at least 2 of the 4 allocation lines carry the predecessor's READY
second. git25/git27 lines relay no READY second at all. Own-row READY seconds are
relayed for **0 of 4** seats this wave, against 17 of 20 in wave249
(`studies/git48-wave249-landing-1212.md:134`) — the relay habit regressed, and
regressed into a false point rather than an honest `n/p`.

## Findings

**F1 — The brief's READY second is the predecessor's, and quoting it fabricates 2589 s.**
01:27:22Z precedes this row's decoded filing (01:52:13Z) by 1491 s, so it cannot be
this row's SEEN or READY. It is, second for second, the predecessor fill20 row's
fused SEEN+READY (`studies/git35-wave247-landing-1212.md:1`). Taken literally it
would report READY->landed 2589 s and READY->done 2716 s; the provable
filed->landed leg is 1098 s, so the copy overstates the row's pre-landing life by
at least 1491 s. The wave241/wave247/wave249 form relayed the audited row's own
second (wave247: 1039 s point; wave249: 17 of 20 seconds); wave250's generator
copied the *audited predecessor's* second onto the *replacement row's* line. A
relay that cannot pass a filing-decode check is worse than no relay: it converts a
bracket into a confident false point.

**F2 — READY->LANDED is a bracket here, and its provable mass sits in filed->landed.**
With the own-row READY second NIC (E4), READY->landed lies in [0, 1098] s and
READY->done in [127, 1225] s. The point legs are filed->landed 1098 s (89.6% of
filed->done) and landed->done 127 s (10.4%). Any headline quoting a single
READY->LANDED number for this row is inventing the missing clock; the bracket plus
the two point legs is the whole honest statement (E11).

**F3 — The cohort is a consecutive 4-commit chain; its lag band is span arithmetic.**
Commit span 12 s collapses to a 9 s flip span (span difference -3 s); with the
115 s dwell, lags run 124-128 s (tail+dwell+flush verified 4/4) and order is
preserved 4/4. git35's position 1 (lag 127 s = 12 + 115 + 0) is a position in that
arithmetic. Separately, filed->done splits ~526 s by filing batch (01:52 vs 02:01)
inside the same landing minute — filing time, not seat speed (cohort table).

**F4 — The READY-second relay regressed from 17/20 (wave249) to 0/4 own-row (wave250),
with 2 of 4 lines carrying a predecessor's second.** git35 and git33 lines carry
predecessor seconds; git25/git27 lines carry none. Wave249 measured the relay habit
"near-complete" and ranked completing it second; wave250 is the counterexample that
shows the habit was prose, not a check — nothing validated the relayed second
against the row it was attached to.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed commit names this row (E9/E6), the gate's newest-READY rule means
the landed READY is the (NIC-second) one with no FIX after it in any relayed
evidence, and this brief names no FIX for git35 (its pending line names git20). The
contrast form comes from the predecessor wave, where git23 needed a FIX round-1 and
a 308 s FIX->re-READY leg (`studies/git35-wave241-landing-1212.md:186-191`). "First-
try" for git35 is honest only in the bounded form: "1 landed commit, FIX rounds:
none in evidence."

**F6 — The payload's own row spelling and READY form are clean; the gate still cannot
see spelling or relay truth.** The wave247 payload spells `t_26121301521339042d`
correctly at its header (line 6) and READY stanza (line 251), and defers its sha to
the row note rather than quoting a dead builder tip (E5/E10). The gate reads hub
notes (`superleader/land_gate.py:110-145`) and the brief generator reads neither
payload nor gate output when it copies a READY second — the 1491 s impossibility
survived three systems because no step decoded the filing.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal (passing/gain,
C6/C14), not more evidence; **M** = measurable next wave; **D** = decidable from
records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02).
Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Validate every allocation-line READY second against the row's decoded filing before the brief ships: a READY second earlier than filing (1491 s early here) fails the brief, and the line relays the row's own second+sha or an honest `n/p`.** One decode (first 12 digits, `tests/test_fill23_claim_to_land_1210.py:147-149`) per line; red on 01:27:22Z for `t_26121301521339042d`, green on a bracket. This is the only rule that stops a confident false point (2589 s) at the source. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **When the own-row READY second is missing or rejected, quote the bracket, never a point: READY->landed [0, 1098] s and READY->done [127, 1225] s here, with filed->landed 1098 s as the provable pre-landing leg.** | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Quote the span difference and the filing batches before any cohort latency comparison: wave250 span difference -3 s (9 s flip span - 12 s commit span), dwell 115 s, lags 124-128 s; filed->done splits ~526 s by the 01:52 vs 02:01 filing batches.** | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Separate the legs with separate owners: filed->landed 1098 s (89.6%) vs landed->done 127 s (10.4%) here; never pool into one "READY-to-LANDED wait".** | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" — never bare "first-try".** | 4 | 4 | 5 | 4 | 4 | **21** |

**Winner: rule 1 (24/25, tied with rule 2 on points, ahead on the tie-break that
rule 1 is the check and rule 2 is the fallback) — DO THIS FIRST: decode-validate
the relayed READY second against filing.** Rule 2 is its honest output when the
check fails (bracket, as here). Rule 1 wins the tie because a bracket quoted
voluntarily trains nobody; a red check on "READY before filed" is the S07-shaped
fix for a fault now measured in two consecutive waves' briefs (wave249's
17-of-20 partial relay, wave250's 0-of-4 own-row relay with predecessor copies).
Rules 3-4 keep the arithmetic visible; rule 5 stops "first-try" overstating a
bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill4e brief (row t_261213022413839ccb, cycle250): 4 allocations with done seconds (git35 02:12:38Z, git25 02:12:41Z, git27 02:12:44Z, git33 02:12:47Z), predecessor-shaped READY parentheticals (git35 01:27:22Z, git33 01:27:46Z), probes 02:19:39Z/02:21:51Z OPEN=0, scoped landed >=1103 (cycle250) | 2026-12-13 | tool (60d) | E3/E4/E7/E9/E12; cohort flips; F1, F4 |
| S2 | git replay this session at HEAD `fead2d0`: landed commits `caa9d065dd78` (git35, parent `6667148d6dcc`, committer 2026-12-13T02:10:31Z, 1 file +258), `cf4b68b`, `8bd6226`, `f529df7` consecutive, blob `894d7da8a716` == HEAD blob for the wave247 file, ancestor exit 0, exactly 1 `--all --grep` hit for the row | 2026-12-13 | tool (60d) | E6/E8/E9; cohort commits; F3, F5 |
| S3 | the audited row's own landed payload — `studies/git35-wave247-landing-1212.md` (landed commit `caa9d06`, 2026-12-13T02:10:31Z; its Study date line 2026-12-12): predecessor SEEN+READY 01:27:22Z at lines 1/62-63/108, git33 predecessor READY 01:27:46Z at line 139, header line 6 and READY stanza lines 251-254 row spelling and sha deferral | 2026-12-12 | method (2y) | E4/E5/E10; F1, F4, F6 |
| S4 | predecessor payload — `studies/git35-wave241-landing-1212.md` (landed commit `7dc4fb2`, Study date 2026-12-12): FIX-round contrast form (git23 round-1, lines 186-191) reused here | 2026-12-12 | method (2y) | E9; F5 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` `:102-106`, `STALL_S = 7*60` `:36`, SEEN/READY `hub.note` pair on green | 2026-12-12 | tool (60d) | E2/E3/E4; F2 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-145` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds (`:134-137`), READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E9; F5, F6 |
| S7 | tool: READY note writer form — `superleader/ready_note.py` (last touch `8d95d45`, 2026-12-08): `READY <branch> <sha12>`, sha >= 7 hex required | 2026-12-08 | tool (60d) | E4/E5 form; F6 |
| S8 | method: row-id filing decode — `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10); all four cohort filings and this row's filing decoded with it | 2026-12-10 | method (2y) | E1/E11/E12; F1, F3 |
| S9 | method: nearest-wave form and relay census — `studies/git48-wave249-landing-1212.md` (Study date 2026-12-13): 17-of-20 READY-second relay measurement (`:134`), tail+dwell+flush and ranked-lesson form reused here | 2026-12-13 | method (2y) | F3, F4; ranking |
| S10 | tool: evidence-sha discipline — `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11): a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-11 | tool (60d) | E4/E5; F6 |
| S11 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py:30` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |

Dated tally: S1-S11 = 11 dated sources (proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp. Proven math: every duration, span, lag,
tail+dwell+flush sum, share and bracket (stdlib `datetime` subtraction, computed
this run).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave250-landing-1212.md` -> measured below on the committed file (see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave250-landing-1212.md` -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one markdown file and changes no code, no test and no module).
- Replay proofs: `git log --all --grep=t_26121301521339042d --oneline` (1 line); `git rev-parse caa9d06:studies/git35-wave247-landing-1212.md` == `git rev-parse HEAD:studies/git35-wave247-landing-1212.md`; `git log --reverse 6667148^..f529df7 --oneline` segment parent chain.

## CHECK output (measured this run by the checker sub-agent, exit 0 each)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave250-landing-1212.md
26
# >=5 dated sources verified (11 sources S1-S11 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git35-wave250-landing-1212.md
studies/git35-wave250-landing-1212.md: dated=25 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 25 dated lines (60-day tool threshold), oldest 2026-12-08
$ git log --all --grep=t_26121301521339042d --oneline
caa9d06 SL-GOAL study git35-wave247-landing-1212 [fill21] (burst agent git35, row t_26121301521339042d)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse caa9d06:studies/git35-wave247-landing-1212.md ; git rev-parse HEAD:studies/git35-wave247-landing-1212.md
894d7da8a716bbd88f8a29a775e272fa286877cc
894d7da8a716bbd88f8a29a775e272fa286877cc
# PASS-EQUIV: landed blob == HEAD blob (E8)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 181.61s (0:03:01)
# suite green (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213022413839ccb`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left uncommitted and unstaged). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3. Subject landed commit
`caa9d065dd78f84b8e23e11a65837ca05246be3e` (git-measured, ancestor of HEAD,
blob-equal `894d7da8a716`).

## FILES

- studies/git35-wave250-landing-1212.md (new; the only file this row adds).
