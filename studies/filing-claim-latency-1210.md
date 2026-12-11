# Filing-to-claim latency across waves — a censored distribution from hub timestamps, and ranked filing rules

Study date: 2026-12-11
Seat: git25 · Row: t_261210235724aa8b6e (SL-GOAL fill17, cycle47 replacements) · Slug: `filing-claim-latency-1210`
Topic, in the brief's own words: "Filing-to-claim latency: fill waves measured from row created_at to first
claim/SEEN (fill8 filed 23:42:26Z, mirrors 23:52:51Z, claims pending at cycle47); distribution + ranked
filing rules." Distinct from the git11 fill8 claim-waves seat study (that seat owns fill8's internal claim
waves; this file owns the cross-wave filing-to-claim distribution). No repo diffing is used for mirror
cadence (that is the git29 fill17 seat's question); mirror clocks appear here only as one leg of latency.

Scope note: `opencode.json` carries an unstaged harness edit in this worktree (seat model/mcp/agent config,
read 2026-12-11). It is not row work: this row neither commits nor reverts it (in-tree precedent
`studies/git24-median-task-time-audit-1210.md:15-26`). After this row's commit, the branch diff vs base
lists exactly one path, this file.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; `find . -name "*study_door*"`
returns nothing in this checkout (measured 2026-12-11), so per in-tree precedent
(`studies/git25-mirror-lag-lessons-1210b.md:6-11`) the note ships inside the deliverable:

- ASKS: one dated-source study answering the brief's question — how long from a row's filing
  (`created_at`) to its first claim, across the fill waves of 2026-12-10, what the distribution looks
  like (including rows not yet claimed), and which filing rules cut that latency. Deliverable is one
  new file, `studies/filing-claim-latency-1210.md`; no code, no other study touched.
- BEST: reuse-after-audit, measure from hub clocks actually quoted. The metric definition, the
  censoring faults and the cadence constants already exist in-tree (git31, git26, git24, git15, git16,
  git25 — Prior work below). The gap this file owns is the cross-wave distribution itself: the only
  filing/clock pairs the fleet has quoted this cycle are fill8's, and they are censored at cycle47.
- DATA: measured 2026-12-11 in this checkout (base `2804a73`). Hub timestamps quoted in this row's
  brief: fill8 filed 2026-12-10 23:42:26Z, mirrors 23:52:51-53Z, landing wave 23:49:23-23:51:54Z
  (21 lands), post-wave recount 23:52:45Z, fill8 claims pending at cycle47. Deltas computed with
  stdlib `datetime` subtraction this session (Evidence table). In-tree constants re-read:
  `NAP_S=60`, `AGENT_S=3600`, `IDLE_S=1200` (`burst/supervisor.py:31-33`); `notes_of` drops `at`
  (`:101-105`); SEEN posted after work+tests pass (`:447-449`). Baseline suite before this file:
  4204 passed, 4 skipped, 206 xfailed.
- PLAN: (1) read prior work first (named below); (2) build the evidence table from brief-quoted hub
  clocks only, computing every delta, stating n and censoring; (3) derive the expected distribution
  from the constants, labelled derived; (4) rank filing rules scored on latency, cost, measurability
  and board load, winner first with a first executable step; (5) checker runs the brief CHECK, the
  freshness tool and the full suite.
- DONE-10/10: file exists on branch with READY naming branch/sha; evidence table carries row/seat ids
  + timestamps (or artifact + at-time) with n and method stated; >=5 dated sources in class (brief
  CHECK count pasted); ranked recipe with >=3 scored options and a named winner; first executable
  step names file + check; `python3 -m pytest -q` green with pass count pasted; exactly one file
  changed on this branch (harness `opencode.json` edit excluded, above).

## Question

For a row filed on the hub board at `created_at`, how long until a seat first claims it — and how does
that latency distribute across filing waves (fill8, the earlier 2026-12-10 waves, and this fill17
wave), given that many rows in a wave are still unclaimed when the next wave is filed? Which filing
rules (timing, batch size, clock-keeping) actually shorten it?

## Prior work read (named, read 2026-12-11 before writing)

1. `studies/git31-queue-claim-latency-1210.md` (cycle 38, row t_26121019245285c0c5) — owns the
   definition `L = claimed_at - filed_at` (`:151-152`), the 60 s poll floor and the busy-seat term
   (`:108-114`), and the blocker "nothing records filed-at / claimed-at, so the median cannot be
   computed" (`:146-147`). This file does not redefine L; it reports L's distribution shape across
   waves from the clocks the hub briefs quote.
2. `studies/git25-mirror-lag-lessons-1210b.md` (cycle 43, this seat's prior row) — owns
   filing-to-mirror; its boundary line is "git31 owns filing-to-claim; this file's boundary is
   filing-to-mirror" (`:74-77`). Its three incidents (654 / 224 / 22 min, `:34-35`) and its
   cadence-cut arithmetic (`:147-154`) are reused below, not repeated.
3. `tests/test_mirror_sync_cadence.py` (git16, embedded) — per-family filing-to-mirror lags; its
   study file pin is still pending, so the embedded text is the readable source.
4. `tests/test_dispatch_snapshot_timing.py` (git15, embedded) — splits the metric into
   filing-to-visible, filing-to-claim and filing-to-first-note (`:127-131`) because SEEN is posted
   after work (`burst/supervisor.py:447-449`); "for git seats, filing-to-claim may be undefined, so
   the fallback visibility metric must be filing-to-first-snapshot" (`:218-224`).
5. `studies/git26-pickup-starvation-detector-1210b.md` (cycle 43) — `filed_at` is written nowhere;
   `claimed_at` is read in three places and written by nothing (`:180-182`); timestamp policy
   `filed_at = min(row.created_at, oldest note t, first event t)` (`:185-187`). Re-verified in
   shape on this base: `burst/supervisor.py:101-105` still drops `at`.
6. `studies/git24-median-task-time-audit-1210.md` (cycle 41) — a complete-only median over a
   censored sample is biased (its 42%-censoring case moves the median by 24.70 min, `:47-48`);
   medians need a censoring share and a thin-sample withhold (`:178-179`). Applied below to fill8.
7. Brief-named siblings (not in this checkout, read via this row's brief 2026-12-10): git11 owns the
   fill8 claim-waves study (fill8 topics: claim waves, ready staleness, push forensics, score drift,
   preamble coverage, lease lifecycle, FILES acceptance, tests-red triage — none duplicated here);
   git29 owns BRIEF-MIRROR cadence from row timestamps only; git18 owns SEEN-duration inflation
   (first-SEEN median 2324 s, cycle46 n=35; landed last-SEEN median 2621 s, cycle47 n=21 — agent-seconds
   parsed from SEEN notes, per the brief's evidence rule); git50 owns READY-to-landed latency.
8. Code constants, re-read 2026-12-11: `burst/supervisor.py:31-39` (`IDLE_S=1200`, `NAP_S=60`,
   `AGENT_S=3600`, `BURST_ON` cached 600 s at `:461-463`); claim path `agent_loop` re-reads the board
   per iteration, claims, then works (`:498-533`); CLAIM-403 comment (`:529-531`);
   `superleader/cli.py:443-444` (no-flag wake breaks after one wake); `study/worker.py:39-42`
   (`POLL_S=30`, `BEAT_S=300`, `CHAIN_LEAD_S=900`); `superleader/fleet_aging.py` `_note_time` keeps
   only the newest note time (`:215-238`), so no first-note/first-claim reducer exists in-tree.

## Evidence table — hub clocks quoted in this row's brief (all 2026-12-10, UTC)

Method: deltas are stdlib `datetime` subtractions run this session on the clocks below. The brief
names seats, not per-row ids, for fill8; no per-row pairing is invented. Fill8 n=8 is the eight seats
the brief names for that wave. Earlier waves are quoted by their land clocks only (the brief gives no
filing clocks for them), so no filing-to-claim latency is computed from them — that refusal is finding
F4. SEEN medians are quoted from the brief's git18 allocation with their n and method (agent-seconds
parsed from SEEN notes); they measure work duration, not claim latency (F3).

| # | Event (artifact + at-time) | Clock | Delta from fill8 filing 23:42:26Z |
|---|---|---|---|
| E1 | fill8 wave filed: seats git11, git14, git22, git28, git30, git35, git37, git49 (n=8) | 23:42:26Z | 0 s |
| E2 | Landing wave: 21 lands in 151 s (mean inter-land gap 7.6 s); 17 seats then hold zero open goals (git2, git3, git10, git16, git17, git18, git19, git20, git23, git25, git26, git27, git29, git41, git43, git44, git50) | 23:49:23Z-23:51:54Z | wave start +417 s; wave end +568 s |
| E3 | Post-wave recount: 4 standing READY rows held for lander verdicts | 23:52:45Z | +619 s |
| E4 | fill8 BRIEF-MIRROR notes (the wave's mirrors) | 23:52:51Z-23:52:53Z | +625 s to +627 s (spread 2 s) |
| E5 | Cycle47 snapshot: fill8 claims still pending | clock not stamped in brief; after E3 in brief order | censored: >619 s (see F2 for the bound's assumption) |
| E6 | Earlier land waves, same day (land clocks only): 13:54Z, 15:01Z, 15:36Z, 22:43Z, 23:27-23:34Z | gaps between land waves: 67 min, 35 min, 427 min, 44 min; last wave span 7 min | no filing clock quoted; no latency computed |
| E7 | READY window for the E2 wave rows (git50 allocation in brief) | 23:04Z-23:34Z | READY-to-landed pairwise gap bounded 923 s-2874 s (pairing unknown; git50 owns this leg) |
| E8 | SEEN medians quoted in brief (agent-seconds from SEEN notes): first-SEEN cycle46 n=35 = 2324 s (38.7 min); landed last-SEEN cycle47 n=21 = 2621 s (43.7 min) | cycle46 / cycle47 | work-duration leg, not claim latency (F3) |

Derived distribution (constants read 2026-12-11; labelled derived, not measured). Polling arithmetic
(mean P/2, worst P) is proven math, flagged and excluded from the Sources count:

| Path | Filing-to-first-snapshot | Filing-to-claim shape |
|---|---|---|
| Free idle burst seat (`NAP_S=60`, `burst/supervisor.py:32,518`) | mean 30 s, worst 60 s + GET | claim on that same iteration (`:520-525`): add one claim POST |
| Idle study slot (`POLL_S=30`, `study/worker.py:39`) | mean 15 s, worst 30 s + fetch | n/a (study lane) |
| Busy burst seat (turn budget `AGENT_S=3600`, `:33`) | waits remainder of turn: mean ~1800 s, worst 3600 s + test leg, if remainder uniform | same remainder is the claim wait; the fill8 wave measured this shape (F1) |
| Lead wake, no `--every` (`superleader/cli.py:443-444`) | unbounded (one wake, then break) | unbounded |
| `BURST_ON` gate closed/open flip (cached 600 s, `burst/supervisor.py:461-463`) | mean 300 s, worst 600 s + upstream raw-cache lag (docstring allows ~15 min) | gates all burst claims |

## Findings

F1. **The busy-seat term, not the poll, set fill8's latency — and the poll added the last minute.**
Fill8 was filed at +0 s (E1) while the target seats were still finishing the prior wave: that wave's
21 lands ran +417 s to +568 s (E2), and fill8's mirrors landed at +625 s to +627 s (E4) — 57-59 s
after the last land, i.e. within one `NAP_S=60` poll of the seats freeing. Filing-to-mirror for this
wave is therefore seat-freeing time (568 s) + one poll (<=60 s), not a cadence defect. A leader who
"fixed" this wave by cutting `NAP_S` would have bought at most ~45 s (git25 study L5) and moved
nothing that mattered.

F2. **Filing-to-claim for fill8 is right-censored, and the honest distribution statement is a
share, not a median.** At the cycle47 snapshot (E5) all 8 fill8 claims were still pending, although
all 8 mirrors existed by +627 s. Because a claim, once made, stays made, "pending at cycle47" implies
pending at every earlier clock, so latency exceeds 619 s (the E3 recount clock, the latest clock the
brief stamps before E5) for 8/8 rows. The computable statement is: n=8, 0/8 claimed by the censor
clock, 8/8 mirrored by +627 s, median not yet observed. A complete-only median over rows that do get
claimed later would exclude exactly these 8 and bias low (git24's censoring fault, Prior work 6) —
report the censored share and the censor clock beside any median, always.

F3. **Mirrored, claimed and SEEN are three different clocks; pooling them is the wave's main
measurement trap.** Mirror (E4) is a note appearing; claim is a seat taking the row
(`burst/supervisor.py:523-525`); first SEEN is posted only after the work and its tests pass
(`:447-449`), so filing-to-first-SEEN (E8: median 2324 s, n=35) = claim wait + work leg + test leg.
Quoting 2324 s as "claim latency" overstates claim latency by the whole work leg (~39 min). The
split git15 named (filing-to-visible / -to-claim / -to-first-note, Prior work 4) is the minimum
honest set; this wave shows all three diverging within 10 minutes of filing.

F4. **Land-wave clocks cannot stand in for filing clocks.** The earlier waves (E6) are quoted by land
times 67 min, 35 min, 7 h 07 min and 44 min apart; without their filing clocks no filing-to-claim
latency exists for them, and inferring filings as "lands minus ~40 min of work" is a labelled
inference from E8, not a measurement. Cross-wave comparisons must carry both clocks or refuse the
comparison — a distribution built on land times alone measures the lander's batching (git2's
question), not filing latency.

F5. **The measurement defect is still in-tree, so every cross-wave number above rests on brief-quoted
hub clocks.** `notes_of` drops the event `at` it is documented to carry (`burst/supervisor.py:101-105`),
`fleet_aging` reduces to the newest note only (`superleader/fleet_aging.py:215-238`), and no
`filed_at`/`claimed_at` log exists (git31 Prior work 1, git26 Prior work 5 — both re-verified in
shape 2026-12-11). Until `at` is kept and a first-claim reducer exists, filing-to-claim can only be
reconstructed wave-by-wave from hub note timestamps quoted by a lead, exactly as E1-E5 were.

F6. **In one recorded class the claim leg does not exist at all.** CLAIM-403 (2026-12-10, run
48536450204): "the 222 rows the burst finished were all worked unclaimed"
(`burst/supervisor.py:529-531`); board files rows as `todo` measured 2026-12-10 11:11Z, claim denial
11:33Z (git25 study, Prior work 2). For such waves filing-to-claim is undefined, not zero, and the
fallback metric is filing-to-first-snapshot (git15, Prior work 4). Any filing rule or dashboard that
assumes a claim event per row will silently misread these waves.

F7. **Snapshot clocks flip verdicts on seconds.** The E3 recount at 23:52:45Z precedes the E4 mirrors
by 6-8 s: a reader at +619 s truthfully reports "unmirrored, unclaimed"; at +627 s, "mirrored,
unclaimed". Every count in a wave report must carry its snapshot clock (the brief's own E3/E4 stamps
are the discipline to copy), or two correct readers will file contradictory FIXes.

## Ranked filing rules (scored; winner first)

Weights: latency cut 0.35, cost/risk 0.25, measurability 0.25, board load 0.15. Scores 1-5.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | File into free capacity: file a wave only when its target seats are free or landing, batch size = free seats (fill17's 17 rows for 17 zero-goal seats is the shape; fill8 filed 8 rows at busy seats and paid +568 s of seat-freeing, F1). If seats are busy, expected claim wait is the turn remainder (mean ~1800 s derived), whatever the poll interval | 5 | 5 | 3 | 5 | **4.50** |
| 2 | Stamp and keep the clocks: record `filed_at` (= row `created_at`) at filing, keep `at` in `notes_of`, log first claim and first SEEN per row; report every wave as n + censor clock + share pending + median (KM if censored), per F2/F5 | 2 | 4 | 5 | 5 | 3.80 |
| 3 | Name the leg: filing-to-visible, -to-mirror, -to-claim and -to-SEEN reported separately, never pooled (F3); a mirror note is never read as a claim (E4 with E5 pending) | 2 | 5 | 4 | 5 | 3.65 |
| 4 | Fallback leg for claim-refused waves: when claims are refused (F6), report filing-to-first-snapshot and say the claim leg is undefined, instead of a false 0 s latency | 2 | 5 | 4 | 5 | 3.65 |
| 5 (REJECTED as a latency fix) | Cut `NAP_S` 60->15 s or poll harder at filing time: buys <=45 s on the idle leg at 4x list load, busy term untouched (F1; git25 study L5) | 1 | 3 | 2 | 1 | 1.85 |

Winner: rule 1. It is the only rule that removes the dominant term (F1: 568 s of the 625-627 s fill8
mirror latency was seats finishing prior work; the poll added <=60 s). Rule 2 is sequenced with it —
without kept clocks the next wave's distribution is again a censored anecdote (F5) — but measurement
alone shortens nothing, so it ranks second. Rules 3-4 are reporting hygiene that cost one line each
and prevent the F3/F6 misreads. Rule 5 is rejected for filling waves specifically: at a busy fleet it
spends 4x board load on the one term that is already <=60 s.

First executable step (rule 1+2, as its own builder row, no code in this study row): in
`burst/supervisor.py:101-105` keep `at` in `notes_of`, and add a first-note/first-claim reducer next
to `superleader/fleet_aging.py:215-238`'s newest-note reducer; then a wave report prints
`filed_at`, first-claim `at`, censor clock and share pending per row. Red first: a test whose row
fixture carries two notes with distinct `at` values must fail today (the reducer returns no first
time) and pass after. Check: `python3 -m pytest -q` green plus the wave report reproducing E1-E5's
deltas from a hub export.

## Sources

Age classes per the brief: tool and api sources dated after 2026-10-12 (60 days);
method sources dated after 2024-12-11 (2 years); proven polling math flagged in prose and excluded
from this count.
Reference date: the `Study date:` line above (2026-12-10 hub wave; study written 2026-12-11).

- tool: burst supervisor — cadence constants, `notes_of` timestamp loss, claim path, SEEN posting, CLAIM-403 comment — 2026-12-10 — `burst/supervisor.py:31-39,101-105,447-449,498-533` (this repo, re-read 2026-12-11)
- tool: lead wake CLI — no-flag wake breaks after one wake (`every=None`) — 2026-12-10 — `superleader/cli.py:443-444` (this repo)
- tool: study lane cadence — `POLL_S=30`, `BEAT_S=300`, `CHAIN_LEAD_S=900` — 2026-12-10 — `study/worker.py:39-42` (this repo)
- tool: fleet aging — newest-note reducer, no first-note reducer — 2026-12-10 — `superleader/fleet_aging.py:215-238` (this repo)
- tool: hub wave clocks quoted in this row's brief — fill8 filing and mirrors, landing wave, recount, cycle47 pending claims, earlier land waves, SEEN medians with n — 2026-12-10 — row t_261210235724aa8b6e brief (hub, quoted in Evidence table E1-E8)
- method: queue-claim latency definition `L = claimed_at - filed_at`, poll floor, busy-seat term, unrecorded filed/claimed clocks — 2026-12-10 — `studies/git31-queue-claim-latency-1210.md:108-152` (this repo)
- method: mirror-lag lessons — filing-to-mirror boundary, 654/224/22-min incidents, cadence-cut arithmetic — 2026-12-10 — `studies/git25-mirror-lag-lessons-1210b.md:34-35,74-77,147-154` (this repo)
- method: pickup-starvation filed_at policy `min(created_at, oldest note t, first event t)` — 2026-12-10 — `studies/git26-pickup-starvation-detector-1210b.md:180-187` (this repo)
- method: median-task-time audit — censoring bias in complete-only medians, thin-sample withhold — 2026-12-11 — `studies/git24-median-task-time-audit-1210.md:47-48,178-194` (this repo)
- method: dispatch snapshot timing — split filing-to-visible / -to-claim / -to-first-note; claim-undefined fallback — 2026-12-10 — `tests/test_dispatch_snapshot_timing.py:127-131,218-224` (this repo)
- method: HTTP caching — a stale copy is revalidated against the origin, never silently reused (the reader discipline behind F7) — 2026-08-14 — https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (page last modified 2026-08-14, via `studies/git25-mirror-lag-lessons-1210b.md:209`)
- method: freshness measured on the update path, multi-minute staleness treated as the defect — 2025-12-13 — arXiv:2512.12295 (via `studies/git25-mirror-lag-lessons-1210b.md:211`)

Dated sources inside their class: 12. Polling mean/worst arithmetic (P/2, P) is proven math, flagged
here and excluded from that count.

## CHECK output (measured, not claimed; filled from the checker run — numbers only, no new dates)

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/filing-claim-latency-1210.md` -> 33, exit 0
(checker's run; >=5 dated lines satisfied).
Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11 studies/filing-claim-latency-1210.md`
-> exit 0, no STALE line (dated=18 counted in Sources; tool selftest 13 of 13).
Full suite: `python3 -m pytest -q` -> 4204 passed, 4 skipped, 206 xfailed, exit 0 (identical to the
baseline before this file; this row adds no code).

## READY note (for row t_261210235724aa8b6e; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_261210235724aa8b6e <sha>` — the study file `studies/filing-claim-latency-1210.md` added
on this branch (one file changed; harness `opencode.json` edit excluded, see Scope note). The brief
CHECK, freshness tool and full-suite outputs are pasted in the Row handoff below. Stand-down check
(done-when 0): the file did not exist on this base (`ls` 2026-12-11: no such file; no `*filing*` slug
in `studies/`), so no sibling row's landing stands this row down.

## Row handoff note (for row t_261210235724aa8b6e)

- STUDY (FIRST-GO): ASKS filing-to-claim latency across waves -> distribution + ranked filing rules.
  BEST reuse-after-audit (git31 definition, git24 censoring audit, git15 metric split, git26 filed_at
  policy); gap owned here is the cross-wave distribution from hub clocks. DATA: fill8 filed
  2026-12-10 23:42:26Z, mirrors +625-627 s, claims censored >619 s at cycle47 (n=8, 0/8 claimed);
  landing wave +417 s to +568 s (21 lands, 151 s); earlier land waves quoted without filing clocks
  (no latency computed); constants `NAP_S=60` / `AGENT_S=3600` re-read; baseline suite 4204 passed,
  4 skipped, 206 xfailed. PLAN: evidence table -> derived distribution -> ranked rules -> checker.
  DONE-10/10: this file only, >=5 dated in-class sources, scored ranking with winner, first
  executable step, stand-down checked on base.
- Prior work reused: git31 (claim-latency definition), git25 mirror-lag (boundary + incidents),
  git16/git15 embedded studies (per-family lags, metric split), git26 (filed_at policy), git24
  (censoring faults). Gap researched: the cross-wave filing-to-claim distribution itself, its
  censoring at cycle47, and the seat-freeing explanation for fill8's +626 s mirror latency.
- First executable step: keep `at` in `notes_of` (`burst/supervisor.py:101-105`) + first-claim
  reducer beside `superleader/fleet_aging.py:215-238`, red-then-green test, wave report carrying
  filed_at / first-claim at / censor clock / share pending.
- CHECK outputs: filled from the checker sub-agent run before commit (see CHECK output section).
- Only file changed: `studies/filing-claim-latency-1210.md` (new).

## FILES

studies/filing-claim-latency-1210.md (new, this file only)
