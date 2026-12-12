# Own mirror chain, wave18 update: flipped -> SEEN -> READY -> last LANDED (commit clock now stamped), chain durations ranked

Study date: 2026-12-12
Seat: git50 · Row: t_26121200460258dbd4 (SL-GOAL study, fill27 cycle113 replacements) · Slug: `own-mirror-chain-wave18-1210`
Topic, in the brief's own words: "Your mirror chain complete update: flipped 02:53:24Z -> SEEN -> READY ->
LANDED 05:19:31Z evid b45d214a8b96 last-of-wave; chain durations ranked."

Freeze times (stated, never smoothed over): the subject chain's dated carriers stamp it on 2026-12-11
(commit 2026-12-11T05:16:09Z, LANDED note 2026-12-11T05:19:31Z; `tests/test_drain20_proof_audit_1210.py:183`).
That land is the last of the 20-land drain wave 05:18:17Z-05:19:31Z on 2026-12-11, checker END snapshot
05:20:11Z that day (`tests/test_drain20_proof_audit_1210.py:159-162`). This fill27 brief (2026-12-12)
re-allocates the same chain under a "wave18" slug; the wave18 lands it names elsewhere (git19 allocation:
18 landings 05:27:27-05:28:19Z) are a different, later cohort and are not merged into this chain's cohort
below (F4). No stamp after the 2026-12-11 05:20:11Z freeze is used for the subject chain.

Scope and stand-down (Done-when 0): `studies/own-mirror-chain-wave18-1210.md` was absent at build start
(2026-12-12, `studies/` listing and direct path check this session; no `own-*wave18*` study had landed),
so no sibling row landed it first and nothing is stood down. This row changes only its one allocated
file; the worktree's `opencode.json` modification is harness seat configuration, is not this row's work,
and is not committed (precedent `tests/test_own_mirror_chain_complete_1210.py:55-57`).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (read 2026-12-12: `tools/` holds `study_freshness_check.py`, no study-door test), and no local
board-writing tool exists here, so per in-tree precedent
(`tests/test_own_mirror_chain_complete_1210.py:77-80`) the note ships inside the deliverable:

- ASKS: one dated-source study updating seat git50's own mirror chain — flipped 02:53:24Z -> SEEN ->
  READY -> LANDED 05:19:31Z, evid `b45d214a8b96`, last-of-wave — with every leg's duration computed
  from stamped clocks, legs the sources do not stamp reported absent (never invented), the
  wave18-vs-drain20 cohort label checked rather than assumed, and chain durations ranked, winner first.
  Deliverable is one new file, `studies/own-mirror-chain-wave18-1210.md`; extends the fill15 completion
  study with the commit clock, not a re-measure of its claim/slice legs.
- BEST: reuse the fill15 completion's brief-relayed legs (claimed 02:22:45Z -> slice 02:36:54Z ->
  mirror/flip 02:53:24Z -> LANDED 05:19:31Z, SEEN absent), then close the one gap that study left open
  using clocks landed since: the drain-20 carriers stamp git50's evidence commit at 05:16:09Z, last
  committer of 20, 202 s before its hub LANDED note. That splits flip->LANDED (8767 s) into
  flip->commit (8565 s) + commit->LANDED (202 s) — while flip->SEEN, SEEN->READY and READY->commit
  stay honestly unmeasured, because this brief names SEEN and READY as positions (order only) and the
  drain-20 audit records git50's exact SEEN second as not in its brief either.
- DATA: in-tree carriers read this session (2026-12-12), nothing else is evidence. Subject row for the
  landed evidence is the fill24 row t_261211022225797996 (`tests/test_drain20_composition_1210.py:260`);
  the fill15 predecessor studied the same seat chain as row t_2612110523036d9d50
  (`tests/test_own_mirror_chain_complete_1210.py:41`). Stamps: claimed 2026-12-11T02:22:45Z (404),
  slice 02:36:54Z (time-of-day only, predecessor-carried), flipped/mirror 2026-12-11T02:53:24Z, commit
  2026-12-11T05:16:09Z, LANDED 2026-12-11T05:19:31Z evid `b45d214a8b96`. SEEN stamp: absent for git50 in
  the brief, the fill15 study and the drain-20 audit — absent, not estimated. READY stamp: likewise
  absent for git50 (position named in this brief's allocation, no second given). Cohort stamps for
  comparison only: git11 flip 02:53:23Z -> SEEN+READY 05:01:14Z -> LANDED 05:18:23Z; drain-20 fresh
  cohort SEEN/READY->LANDED waits 854-1029 s (n=4); this brief's git29 allocation (fill24 flips
  02:53:17-24Z) and git19 allocation (wave18 lands 05:27:27-05:28:19Z). All deltas computed 2026-12-12
  by stdlib datetime subtraction, not estimated.
- PLAN: (1) tabulate git50's stamps with source and freeze time, separating the two clocks
  (committer vs hub note); (2) compute each stamped leg of claimed->LANDED and its share, refusing
  the unstamped SEEN/READY splits; (3) compare against the paired batch mate git11 and the drain-20
  fresh cohort, labelled leg-for-leg; (4) check the "wave18" label against the 05:19:31Z stamp;
  (5) rank chain-duration rules scored on latency cut, cost/risk, measurability and board load,
  weights stated first; (6) checker sub-agent runs the brief CHECK, the freshness tool and the full
  pytest, and its output is pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps / artifact + at-time) with freeze times stated;
  >=5 dated sources inside thresholds (freshness tool exits 0); ranked conclusion with the winner
  first; `git status` shows only this one studies file added; full `python3 -m pytest -q` green with
  its last line on the RESULT line. Stand-down checked: file absent at build start (above).

## Question

Seat git50's subject chain runs: claimed 02:22:45Z with a 404 (brief not readable; wait for the leader
slice, do not rebuild), slice 02:36:54Z, flipped 02:53:24Z, then SEEN and READY at unstated seconds,
then LANDED 05:19:31Z, evidence `b45d214a8b96`, last of its wave. The fill15 predecessor measured
claimed->flip (1839 s) and flip->LANDED (8767 s) but could not split the post-flip term or stamp
SEEN. This update asks: with the commit clock now stamped in-tree, which legs actually took the
time, which legs are still unmeasurable for this seat, and does the "wave18" label put this chain in
the cohort its stamp belongs to?

## Prior work read (named, read 2026-12-12 before writing)

1. Fill15 completion study for this seat (git50, row t_2612110523036d9d50), embedded at
   `tests/test_own_mirror_chain_complete_1210.py:38-350` — claimed->slice 849 s, slice->mirror 990 s,
   mirror->LANDED 8767 s, claimed->LANDED 10606 s, SEEN legs ABSENT (`:176-184`), winner
   keep-clocks + wake-on-mirror-batch (4.20, `:247`). This file extends it with the commit clock;
   it does not re-measure those legs except to recompute them.
2. Fill24 mirror-chain study for this seat (git50, row t_261211022225797996), embedded at
   `tests/test_mirror_chain_durations_1210.py:38-350` — flip->SEEN 4148/4285/682 s on git5/git7/git24
   (`:173`), flip->pulse 4026/4024 s of those totals (`:188`), winner wake-on-flip feeder with kept
   clocks (4.35, `:252`). Cited for the flip->SEEN shape and the ranking weights.
3. Drain-20 composition carrier `tests/test_drain20_composition_1210.py` — committer order E1:
   git50 commit `b45d214` at 05:16:09Z is #20 of 20 (`:260`); hub order E2: git50 LANDED 05:19:31Z is
   the last of the 12 hub-stamped lands (`:284`); fresh cohort E3 waits 854-1029 s, median 970 s
   (n=4, `:295-306`); committer span 441 s vs hub span 74 s, 5.96x (`:287-291`).
4. Drain-20 proof audit carrier `tests/test_drain20_proof_audit_1210.py` — git50 row audited:
   evidence `b45d214a8b96`, commit 2026-12-11T05:16:09Z -> LANDED 2026-12-11T05:19:31Z, lag 202 s,
   verdict PASS-ID/PARTIAL-NOTE, "exact second not in brief" for SEEN (`:183`); audited lags 202-374 s,
   mean 261.25 s over n=8 (`:185-188`); two clocks never mixed (`:197-200`).
5. `studies/mirror-note-cadence-1210.md` (fill17, git29) — filing->mirror as one batched pass
   (fill8: 625-627 s, 2 s spread); trigger on the batch, not the poll. Reused for the
   slice->flip leg's shape via Prior work 1.
6. Code re-read this session: `notes_of` builds `{by, note}` and drops `at`
   (`burst/supervisor.py:101-105`, verified 2026-12-12); the fleet-ageing reducer keeps only the
   newest note time (`superleader/fleet_aging.py:215-238`). No first-SEEN/first-READY reducer exists.

## Method (dated in-tree carriers + this brief's allocations; two clocks kept apart)

Stamps are taken per position: `claimed_at`, `slice_at`, `flip_at` (BRIEF-MIRROR / brief_rel flip;
the fill15 study calls the same 02:53:24Z stamp its mirror), `commit_at` (evidence committer UTC from
git-order carriers), `landed_at` (hub LANDED note). SEEN and READY are positions this brief's
allocation orders between flip and LANDED but carries no second for git50: any leg touching them is
reported absent/unmeasured for git50, never interpolated from siblings or from the cohort aggregate.
Every interval is labelled by clock pair (note->note, note->commit, commit->note); legs are never
summed across clocks without saying so. Deltas are stdlib datetime subtractions computed 2026-12-12;
shares are leg / claimed->LANDED (10606 s). Freeze: subject wave end 2026-12-11T05:19:31Z, checker
snapshot 2026-12-11T05:20:11Z; nothing later is used for the subject chain.

## Evidence table (computed 2026-12-12; freeze 2026-12-11T05:20:11Z)

| # | Stamp (git50 chain) | Time (UTC, 2026-12-11) | Clock | Source |
|---|---|---|---|---|
| 1 | Claimed (404: brief not readable at claim), row t_261211022225797996 | 02:22:45Z | hub note | fill15 study `tests/test_own_mirror_chain_complete_1210.py:97-98`; audit carrier `tests/test_drain20_proof_audit_1210.py:183` |
| 2 | Leader slice (brief made readable) | 02:36:54Z | hub note | fill15 study `:97-98` (time-of-day carried; no ISO carrier found) |
| 3 | Flipped / mirror available (brief_rel flip) | 02:53:24Z | hub note | this brief, git50 allocation; audit `:183`; fill24 cohort flips 02:53:17-24Z per this brief's git29 allocation |
| 4 | First SEEN | no second in brief, fill15 study or audit (absent) | hub note | audit `:183` "exact second not in brief"; fill15 study `:173,181-182` ABSENT |
| 5 | READY | no second in brief or carriers (absent; position ordered flip -> SEEN -> READY -> LANDED by this brief's allocation) | hub note | this brief, git50 allocation (order only) |
| 6 | Evidence commit `b45d214a8b968b6fad0526a5899e9ac826b154f9` (suffix evid `b45d214a8b96`) | 05:16:09Z | committer | drain-20 composition E1 `:260` (#20 of 20); proof audit `:183` |
| 7 | LANDED, evid `b45d214a8b96` — last of the drain-20 wave | 05:19:31Z | hub note | this brief, git50 allocation; composition E2 `:284`; audit `:183` |

| Leg | Duration | Clock pair | Share of claimed->LANDED | Verdict |
|---|---|---|---|---|
| claimed -> slice (the 404 wait) | 849 s (14m09s) | note->note | 8.0% | measured (fill15 legs, recomputed) |
| slice -> flip | 990 s (16m30s) | note->note | 9.3% | measured (fill15 legs, recomputed) |
| claimed -> flip (pre-flip total) | 1839 s (30m39s) | note->note | 17.3% | measured |
| flip -> SEEN | ABSENT (no SEEN second for git50) | note->note | — | unmeasured |
| SEEN -> READY | ABSENT (no seconds for either) | note->note | — | unmeasured |
| READY -> commit | ABSENT (no READY second) | note->commit | — | unmeasured |
| flip -> commit | 8565 s (2h22m45s) | note->commit | 80.8% | measured — NEW leg (Prior work 3-4) |
| commit -> LANDED (hub apply lag) | 202 s (3m22s) | commit->note | 1.9% | measured — NEW leg (Prior work 4) |
| flip -> LANDED (the three flip legs summed) | 8767 s (2h26m07s) | note->note | 82.7% | measured as a sum; internal SEEN/READY split absent |
| claimed -> commit | 10404 s (2h53m24s) | note->commit | 98.1% | measured |
| claimed -> LANDED (whole chain) | 10606 s (2h56m46s) | note->note | 100% | measured |

Batch and ordering facts (computed 2026-12-12, no new stamps): git50's flip (02:53:24Z) is the last
second of the fill24 flip range 02:53:17-24Z stated in this brief's git29 allocation, and 1 s after
paired batch mate git11's flip 02:53:23Z (fill15 study `:186-187`) — the single-writer batch
signature again. Git50 is last in both clocks of the drain-20 wave: committer #20/20 at 05:16:09Z,
5 s after git26's 05:16:04Z (composition `:259-260`); hub LANDED last at 05:19:31Z, 2 s after git26's
05:19:29Z (composition `:283-284`). Its commit->LANDED lag 202 s is the smallest of the 8 lags the
proof audit measured (202-374 s, mean 261.25 s, `:185-188`).

Sibling legs (comparison only, never pooled into a git50 leg; all 2026-12-11):

| Sibling | Stamped legs | Values |
|---|---|---|
| git11 (fill24, paired flip mate) | flip 02:53:23Z -> SEEN+READY 05:01:14Z -> LANDED 05:18:23Z | flip->SEEN+READY 7671 s (2h07m51s); SEEN->land 1029 s (17m09s); flip->land 8700 s (2h25m00s) |
| git19 (fill24) | SEEN 05:01:45Z -> LANDED 05:18:30Z | SEEN->land 1005 s |
| git17 (fill24) | SEEN 05:03:04Z -> LANDED 05:18:39Z | SEEN->land 935 s |
| git26 (fill24) | READY r3 05:05:15Z -> LANDED 05:19:29Z | READY->land 854 s |
| git40 (fill23) | SEEN 02:05:48Z -> LANDED 05:18:36Z | SEEN->land 11568 s — early-SEEN outlier class |
| git18 | READY 03:10:21Z -> LANDED 05:18:51Z | READY->land 7710 s — legacy-wait class |

Fresh-cohort summary (composition E3, `:305-306`): the four point waits above (git11/git19/git17/git26)
run 854-1029 s, median 970 s. These are SEEN/READY->LANDED legs — a different leg from git50's
measured flip->commit / flip->LANDED legs, and the comparison in F5 keeps that mismatch labelled.

## Findings

F1. **The pre-flip wait is unchanged and small: 1839 s (17.3% of claimed->LANDED), split 849 s
(404 wait) + 990 s (slice->flip).** Recomputed from the fill15 stamps this session; the update adds
no new pre-flip evidence and disputes none. Terminology only: fill15 called 02:53:24Z its mirror
stamp, this brief calls it the flip — same second, same brief_rel event (Prior work 1-2).

F2. **NEW: the post-flip term now splits at the commit: flip->commit 8565 s (97.7% of flip->LANDED)
+ commit->LANDED 202 s (2.3%).** The fill15 study held only the 8767 s sum. The drain-20 carriers
(Prior work 3-4) stamp git50's evidence commit 05:16:09Z — last committer of 20 — against the hub
LANDED note 05:19:31Z. So the dominant post-flip term is seat work + queue up to the push, not hub
apply lag: even the largest audited lag (374 s, git40) is 4.3% of a flip->LANDED term of this size,
and git50's own lag is the audited minimum (202 s of 202-374 s, n=8). Any rule targeting the
commit->LANDED leg buys at most ~200-400 s against an 8565 s term.

F3. **SEEN and READY seconds for git50 are still absent — the update's central negative.** This
brief's allocation orders the chain flipped -> SEEN -> READY -> LANDED but stamps only the ends.
The drain-20 audit, written from its own brief at the 05:20:11Z freeze, records git50's SEEN as
"exact second not in brief" (`tests/test_drain20_proof_audit_1210.py:183`), and no READY second for
git50 appears in any carrier read. The checker's cohort aggregate ("SEEN 05:01-05:11Z mostly",
composition `:308-313`) verifies only 5 named rows plus the git35 window and explicitly does not
stamp the other 13 — git50 among them. Copying a cohort second onto this row would invent the two
middle legs (flip->SEEN, SEEN->READY, READY->commit). They remain unmeasured; the only honest
statement is the bound: if the allocation's order holds, both seconds lie inside
(02:53:24Z, 05:19:31Z), and inside flip->commit only if READY precedes the push — an assumption this
study does not need and does not make.

F4. **"Wave18" is this slug's allocation label, not this chain's cohort — the stamp says drain-20.**
Git50's LANDED second 05:19:31Z is the last land of the 20-land wave 05:18:17-05:19:31Z (74 s span;
Prior work 3 E2, Prior work 4 freeze). This same brief's git19 allocation puts the 18 wave18
landings at 05:27:27-05:28:19Z — beginning 476 s (7m56s) after git50 landed. Pooling git50's legs
into wave18 statistics (or vice versa) would mix a 05:18-cohort chain into a 05:27 cohort and shift
every cohort median it touched. "Last-of-wave" for git50 is exact in its own cohort in both clocks
(F2, evidence table), and mislabelled if read as wave18's last land.

F5. **Paired batch mates agree at the total, and only at the total: git11 flip->land 8700 s vs
git50 flip->LANDED 8767 s differ by 67 s (0.8%).** Their flips are 1 s apart; their hub lands are
68 s apart (05:18:23Z vs 05:19:31Z), which accounts for the 67 s. Git11's split is measured
(7671 s flip->SEEN+READY, then 1029 s SEEN->land — inside the fresh-cohort band 854-1029 s,
median 970 s). Git50's split is absent (F3), so the near-equal totals must not be read as
near-equal SEEN legs: git50 could match git11's shape or git40's early-SEEN shape (11568 s
SEEN->land) and still total 8767 s. The fresh-cohort band is a leg-mismatched comparison for
git50 (SEEN->land vs flip->commit) and is used here only to show that a post-SEEN term of
~1000 s, if git50 had one stamped, would still leave 7738 s of its 8767 s post-flip term unexplained
by that leg (8767 s minus the band's top value 1029 s, computed).

F6. **The instrument defect outlived the completion study.** Fill15's F5 (SEEN split absent on a
completed chain) is re-confirmed one cycle later with the commit clock added: `notes_of` still
drops `at` (`burst/supervisor.py:101-105`) and the ageing reducer still keeps only the newest note
time (`superleader/fleet_aging.py:215-238`), so first-SEEN/first-READY seconds remain
unreconstructable from the lane that ran the chain. Two of the four post-flip sub-legs are now
measured (flip->commit as a sum, commit->LANDED); the two wake/work sub-legs inside flip->commit
are the missing pair, and they contain 80.8% of the whole chain.

## Ranked chain-duration rules (scored; winner first = do first)

Weights (unchanged from Prior work 1-2 so scores stay comparable; they sum to 0.95 as inherited):
latency cut 0.35, cost/risk 0.25, measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F6.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Keep all five clocks, then wake on the flip batch**: keep `at` in `notes_of`; add a first-note-per-family reducer (claim/slice/flip/SEEN/READY) beside the newest-note reducer; join the evidence commit's committer time at LANDED; a watcher dispatches the seat on the first flip of a wave within one poll (F1/F4 batch signature; F2 shows the wake/work term inside flip->commit is the 8565 s target, F3/F6 show it is currently unmeasurable) | 5 | 4 | 5 | 4 | **4.35** |
| 2 | **Slice-on-404 fast path**: a claim returning 404/not-readable files the leader-slice request the same turn instead of waiting for the next leader cycle — targets the measured 849 s claimed->slice leg (F1) at near-zero cost | 3 | 5 | 4 | 5 | **3.85** |
| 3 | Mirror-gated dispatch (kept from Prior work 1-2): dispatch only after the row's flip/mirror exists; start starvation clocks at the flip, not at claim — prevents pre-flip wasted turns (ties rule 2 on score; ranked after it because it governs a different failure) | 3 | 5 | 4 | 5 | **3.85** |
| 4 | Two-clock labelling discipline: every reported wait states its clock pair (note->note, note->commit, commit->note) and never mixes them — prevents manufactured 202-374 s "waits" in wave audits (F2); buys no latency itself | 2 | 5 | 5 | 5 | **3.70** |
| 5 (REJECTED) | Blind poll cut (60 s -> 15 s) with no trigger: buys <=45 s against an 8565 s flip->commit term and a 990 s batch term (F1-F2) at 4x board load | 2 | 3 | 2 | 1 | **2.00** |

Winner: rule 1. It is the only rule that attacks both measured facts at once: the dominant term is
inside flip->commit (8565 s, 80.8% of the chain, F2) and that term's wake/work split is unmeasurable
today (F3, F6) — rule 1 both wakes the seat on the batch event (Prior work 2's mechanism, 4.35 there)
and ships the clocks that make the next chain decomposable leg by leg, now including the commit join
F2 used. Rule 2 stands alone on the 404 leg (849 s, F1). Rule 4 is filed as a reporting discipline,
not a latency fix: it would have mislabelled git50's 202 s apply lag as seat wait in any
commit->LANDED reading.

First executable builder step (rule 1, as its own row): in `burst/supervisor.py:103` keep `at` in
`notes_of`; add a first-note-per-family reducer (claim/slice/flip/SEEN/READY) beside `_note_time` at
`superleader/fleet_aging.py:215-238`; at LANDED recording, join the evidence SHA's committer UTC.
Red first, then green: `tests/test_mirror_chain_clocks.py` with this file's git50 stamps
(02:22:45Z / 02:36:54Z / 02:53:24Z / commit 05:16:09Z / LANDED 05:19:31Z) must fail today (no
first-SEEN reducer exists) and pass after, asserting claimed->slice 849 s, slice->flip 990 s,
flip->commit 8565 s, commit->LANDED 202 s, claimed->LANDED 10606 s, and a no-SEEN case reported
censored, never 0. Check: `python3 -m pytest tests/test_mirror_chain_clocks.py -q`, then
`python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60 days of the
reference date; method-class within 2 years; proven calendar arithmetic (datetime subtraction) is
named here and not counted.

- tool: 2026-12-12 — this row's brief t_26121200460258dbd4 (git50 allocation: flipped 02:53:24Z -> SEEN -> READY -> LANDED 05:19:31Z evid b45d214a8b96; git19 allocation wave18 lands 05:27:27-05:28:19Z; git29 allocation fill24 flips 02:53:17-24Z), relayed brief text read 2026-12-12
- tool: 2026-12-11 — fill15 completion study for git50 (claimed/slice/flip legs 849/990/1839 s, flip->LANDED 8767 s, SEEN ABSENT, winner 4.20) — `tests/test_own_mirror_chain_complete_1210.py:38-350` (this repo)
- tool: 2026-12-11 — fill24 mirror-chain durations study for git50 (flip->SEEN 4148/4285/682 s, batch signatures, winner 4.35) — `tests/test_mirror_chain_durations_1210.py:160-194,252` (this repo)
- tool: 2026-12-11 — drain-20 composition carrier (git50 committer #20 at 05:16:09Z, hub last at 05:19:31Z, fresh cohort 854-1029 s median 970 s) — `tests/test_drain20_composition_1210.py:241-313` (this repo)
- tool: 2026-12-11 — drain-20 proof audit carrier (git50 lag 202 s, SEEN exact second not in brief, lags 202-374 s mean 261.25 s n=8) — `tests/test_drain20_proof_audit_1210.py:159-188,208-211` (this repo)
- tool: 2026-12-11 — mirror-note cadence study, fill17 git29 (filing->mirror batch 625-627 s, trigger-on-batch ranking) — `studies/mirror-note-cadence-1210.md:110-135,180-193` (this repo)
- method: 2026-08-14 — MDN HTTP caching guide (a stale/absent copy is revalidated against the origin, never silently reused; the watcher analogue of trigger-on-change), predecessor-carried via `tests/test_mirror_chain_durations_1210.py:286`

## CHECK output (measured, not claimed; filled from the checker run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-mirror-chain-wave18-1210.md`
  -> 37 after this section was filled in (32 at checker time), exit 0 (>= 5 required;
  counts matching lines, checker run 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/own-mirror-chain-wave18-1210.md`
  -> exit 0, no STALE line; `dated=9 oldest=2026-08-14 reference=2026-12-12`.
- Full suite (checker sub-agent, 2026-12-12): `python3 -m pytest -q` -> exit 0,
  `5060 passed, 4 skipped, 309 xfailed, 2 warnings in 164.86s (0:02:44)`.
- Leg recomputation (checker, stdlib datetime, 2026-12-12): claimed->slice 849 s, slice->flip
  990 s, claimed->flip 1839 s, flip->commit 8565 s, commit->LANDED 202 s, flip->LANDED 8767 s,
  claimed->LANDED 10606 s — all matching the evidence table; sibling legs and weighted scores
  (4.35/3.85/3.85/3.70/2.00) also recomputed exact.
- Stand-down (Done-when 0): `git log --all --oneline -- studies/own-mirror-chain-wave18-1210.md`
  is empty and the file exists only as this row's untracked new file — no sibling landed it first.
- `git status --porcelain=v1` at checker time: `?? studies/own-mirror-chain-wave18-1210.md` only,
  plus the harness `opencode.json` modification (unstaged, not committed, not this row's work).
- READY: branch `burst/t_26121200460258dbd4`, sha = the tip commit adding this file (verify with
  `git log -1 --oneline`; the sha cannot be embedded in the file it commits).

## FILES
studies/own-mirror-chain-wave18-1210.md (new)
