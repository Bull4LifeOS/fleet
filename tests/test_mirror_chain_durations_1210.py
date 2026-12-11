"""Tests for the mirror chain durations study (row t_261211022225797996, git50).

Round-2 FIX (burst_lander: "changed files outside the brief's FILES:
studies/mirror-chain-durations-1210.md"): the studies-only branches changed only
that file and drew the FIX anyway. Root cause, measured live on 2026-12-11 at
HEAD ``a7b087c``: this brief's FILES section is prose ("One file per seat as
allocated above") plus a seat-prefixed bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git50']``
(``_clean_entry`` keeps only the first token,
``superleader/files_disjoint.py:79,106``), never the path. DECIDED (landed
same-wave precedent, e.g. ``tests/test_seen_durations_wave2_1210.py``,
``tests/test_slice_note_efficacy_1210.py``): keep the deliverable at the brief's
named path, touch no parser code, and ship only this test file carrying the
study verbatim as a READY-PATCH. The harness ``opencode.json`` edit is reverted,
not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/mirror-chain-durations-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "mirror-chain-durations-1210.md")
PATCH = ("READY-PATCH pending: studies/mirror-chain-durations-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/mirror-chain-durations-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Mirror chain durations: filing -> mirror note -> brief_rel flip -> SEEN, from row-note timestamps only

Study date: 2026-12-11
Seat: git50 · Row: t_261211022225797996 (SL-GOAL, fill24 cycle55 replacements) · Slug: `mirror-chain-durations-1210`
Topic, in the brief's own words: "Mirror chain durations filing->mirror-note->brief_rel-flip->SEEN on the
3 worked cases (git5/git7/git24) + fill8 mirrors 23:52:51Z sample; distribution + ranked feeder-fix
priorities. (Row-note timestamps only.)"

Scope note (answers the burst_lander round-2 FIX "changed files outside the brief's FILES:
studies/mirror-chain-durations-1210.md"): the round-1/2 branches changed only this study file and
drew the FIX anyway. Root cause, measured live on 2026-12-11 at HEAD `a7b087c`:
`superleader.files_disjoint.files_of` on this brief's FILES section ("One file per seat as allocated
above") returns `['One']`, and on the seat-prefixed allocation bullet
(`- git50 -> studies/mirror-chain-durations-1210.md`) returns `['git50']` -
`_clean_entry` keeps only the first token (`superleader/files_disjoint.py:79,106`) - while the same
path as a standalone entry under `## FILES` returns
`['studies/mirror-chain-durations-1210.md']`. DECIDED (landed same-wave precedent, e.g.
`tests/test_seen_durations_wave2_1210.py`, `tests/test_slice_note_efficacy_1210.py`): keep the
deliverable at the exact allocated path, touch no parser code, and ship only the test file carrying
this study verbatim as a READY-PATCH for the lead to write to that path. The harness
`opencode.json` edit in this worktree (seat model/mcp/agent config, read 2026-12-11) is not row
work and is neither committed nor part of the diff (in-tree precedent
`studies/filing-claim-latency-1210.md:11-14`).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (reader-verified 2026-12-11: `tools/` holds only `study_freshness_check.py`), and no local
board-writing tool exists, so per in-tree precedent (`studies/mirror-note-cadence-1210.md:45-48`;
`studies/git5-mirror-sync-freshness-1210.md:50-56`) the note ships inside the deliverable:

- ASKS: one dated-source study answering the brief's question — how long each leg of
  filing -> mirror-note -> brief_rel-flip -> SEEN takes, on the 3 worked cases (git5/git7/git24)
  plus the fill8 mirror sample, from row-note timestamps only; distribution stated with n and
  censoring; feeder-fix priorities ranked, winner first. Deliverable is one new studies
  file, `studies/mirror-chain-durations-1210.md`, carried verbatim by the test file
  (Scope note); no code changed, no other study touched.
- BEST: reuse-after-audit, then measure only the legs the brief stamps. The filing->mirror leg is
  already owned and measured (fill8, 625-627 s, `studies/mirror-note-cadence-1210.md:114`); the
  brief_rel flip's meaning is owned by git5's freshness study (the currency key
  `(id, newest_fix, brief_rel)`, `studies/git5-mirror-sync-freshness-1210.md:128-137`). The gap
  this file owns is the flip->SEEN leg and the chain's measurability: on the 3 worked cases the
  brief stamps flip and SEEN but not filing or mirror-note, so two of four legs are unmeasured
  here, and the measured leg is bimodal (pulse-wait vs prompt).
- DATA: row-note timestamps only, read 2026-12-11. Relayed by this row's brief (fill24
  allocations git5/git6/git50, wave context 2026-12-11): git5 flip 00:53:50Z, git7 flip
  00:53:54Z, git24 flip 01:52:57Z; SEEN 02:02:58Z / 02:05:19Z / 02:04:19Z; site pulses on the
  git5/git7 rows 02:00:56Z / 02:00:58Z. Fill8 sample relayed by the fill17 brief and carried
  in-tree: filed 2026-12-10 23:42:26Z, mirrors 2026-12-10 23:52:51-53Z (8 seats).
  Negative check this session (2026-12-11): grep for `00:53:50` / `01:52:57` / `02:02:58`
  hits only the two landed test files named above, not any study; the worked-case clocks
  originate brief-relayed and are corroborated, not sourced, by those tests
  (`tests/test_seen_durations_wave2_1210.py:134,146-148,335-337`;
  `tests/test_slice_note_efficacy_1210.py:5-6,207-208,457-460`, read 2026-12-11). All deltas computed with stdlib datetime subtraction
  2026-12-11, not estimated. Date caveat (labelled inference, not a stamp): the brief relays
  the worked-case clocks without a date; they are read as 2026-12-11 because the brief's Intent
  stamps the landing wave 2026-12-11 02:16:38-02:17:44Z the same morning and the pulses
  (02:00:56/58Z) precede the SEENs that morning. If the flips were 2026-12-10 instead, every
  flip->SEEN value below gains 86400 s and the ranking is unchanged (the pulse->SEEN leg is
  date-free).
- PLAN: (1) define the four chain timestamps and the censoring rule; (2) tabulate every
  brief-relayed stamp, per case, labelling measured-relayed / derived / absent; (3) compute
  each leg with n stated, and refuse legs with no stamp pair; (4) rank feeder fixes scored on
  chain-latency cut, cost/risk, measurability and board load; (5) name the winner's first
  builder step with a red-then-green check; (6) checker runs the brief CHECK, the freshness
  tool and the full pytest.
- DONE-10/10: evidence table of row/seat ids + timestamps (or artifact + at-time) with n and
  method; >=5 dated sources inside thresholds (freshness tool exits 0); ranked recipe with the
  winner first; first step names file + check; `git status` shows only the carrying test
  file added (harness `opencode.json` edit excluded/reverted);
  full `python3 -m pytest -q` green with its pass
  count pasted. Stand-down (Done-when 0): the file is absent on HEAD == `origin/main`
  (`a7b087c`, checked 2026-12-11: `git ls-tree` empty, slug free in `studies/`), so no
  sibling row landed it first; this row's own earlier studies-only attempt sits on the
  remote burst branch (commit `380c230`) and was never landed to main.

## Question

When a row is filed, the board-visible chain to a worked row runs filing -> first BRIEF-MIRROR
note -> brief_rel flip (the `brief_rel` field changing to name the mirrored brief, the signal
the brief's git5 allocation calls "the mirror-landed signal") -> first SEEN note (posted only
after the work and its tests pass, `burst/supervisor.py:447-449` in the reading of
`studies/git5-mirror-sync-freshness-1210.md:118-126`). How long does each leg take on the cases
the wave stamped, which leg dominates, and which feeder fix cuts the chain most?

## Prior work read (named, read 2026-12-11 before writing)

1. `studies/mirror-note-cadence-1210.md` (fill17, git29 seat) — owns filing->mirror: fill8
   filed 2026-12-10 23:42:26Z, mirrors 23:52:51-53Z, 625-627 s, 2 s spread, claims censored
   (`:21-33,114`); winner trigger-on-first-mirror watcher 4.70 (`:188-193`). This file reuses
   that leg as its first leg and does not remeasure it.
2. `studies/filing-claim-latency-1210.md` (fill17, git25 seat) — owns filing->claim across
   waves, the censored-share discipline (n + censor clock, never a complete-only median,
   `:133-140`), and the three-clocks trap: mirrored, claimed and SEEN are different clocks
   (`:142-148`). This file's chain keeps the same separation and adds the flip clock.
3. `studies/git5-mirror-sync-freshness-1210.md` (cycle41, git5 seat) — owns what a flip means:
   the currency key `k = (r['id'], newest_fix(full), brief_rel)` with a twice-per-key cap
   (`:128-137`); a new `brief_rel` reseals a row for re-read, an in-place rewrite under the
   same `brief_rel` does not (`:128-145`). The flip is therefore already a machine-readable
   "brief changed" signal in the code — the feeder question is whether anything wakes on it.
4. `studies/first-seen-duration-drivers-1210.md` (fill17, git18 seat) — SEEN durations are
   final-leg agent-seconds parsed from the note, not wall clock (`:63-70`); first vs last
   SEEN and population changes move medians with no work change (`:55-61`). Applied here:
   flip->SEEN wall clock and the agent-seconds inside a SEEN note are never pooled below.
5. Code re-read 2026-12-11: `burst/supervisor.py:31-33` (`IDLE_S=1200`, `NAP_S=60`,
   `AGENT_S=3600`); `:101-105` (`notes_of` drops the event `at`); `:502` (currency key carries
   `brief_rel`); `:447-449` (SEEN then READY posted after green pytest and push). Verified in
   shape against Prior work 1-4; no constant below is used as measured evidence.

## Method (row-note timestamps only)

Four stamps per case: `filed_at`, `mirror_at` (first BRIEF-MIRROR note), `flip_at`
(`brief_rel` change), `seen_at` (first SEEN note). Legs are stamp differences. A leg whose
either stamp is absent in the brief is reported absent/unmeasured, never interpolated. A case
with no SEEN at snapshot is right-censored (fill8 claims pending at cycle47,
`studies/mirror-note-cadence-1210.md:114`). Relayed stamps are labelled brief-relayed with the
relay named; the worked-case date is a labelled inference (STUDY note, DATA). Pulses
(site pulse stamps from the brief's git6 allocation) are not a chain leg: they are tabulated
only to attribute the flip->SEEN leg's idle term.

## Evidence table (computed 2026-12-11 from brief-relayed stamps)

| # | Case (seat, fill24 wave) | Filed | Mirror note | brief_rel flip | Pulse (context) | First SEEN | Source |
|---|---|---|---|---|---|---|---|
| C1 | git5 row | not in brief | not in brief | 2026-12-11 00:53:50Z | 2026-12-11 02:00:56Z | 2026-12-11 02:02:58Z | brief allocations git5/git6 (relayed via brief; corroborated in landed tests, Sources) |
| C2 | git7 row | not in brief | not in brief | 2026-12-11 00:53:54Z | 2026-12-11 02:00:58Z | 2026-12-11 02:05:19Z | brief allocations git5/git6 (relayed via brief; corroborated in landed tests, Sources) |
| C3 | git24 row | not in brief | not in brief | 2026-12-11 01:52:57Z | not quoted in brief | 2026-12-11 02:04:19Z | brief allocation git5 (relayed via brief; corroborated in landed tests, Sources) |
| C4 | fill8 wave, 8 seats (git11/14/22/28/30/35/37/49) | 2026-12-10 23:42:26Z | 2026-12-10 23:52:51-53Z | not in brief | not in brief | not in brief (claims pending at cycle47 snapshot) | brief-relayed, carried in-tree `studies/mirror-note-cadence-1210.md:114` |

Leg arithmetic (stdlib datetime subtraction, 2026-12-11):

| Leg | C1 git5 | C2 git7 | C3 git24 | C4 fill8 (n=8 rows, 1 wave) |
|---|---|---|---|---|
| filing -> mirror note | absent (no stamps) | absent | absent | 625-627 s per row, spread 2 s |
| mirror note -> brief_rel flip | absent (no stamp pair) | absent | absent | absent (no flip stamp) |
| brief_rel flip -> SEEN | 4148 s (69.1 min) | 4285 s (71.4 min) | 682 s (11.4 min) | censored/absent |
| filing -> SEEN (whole chain) | not computable (0/3) | not computable | not computable | censored at cycle47 |

Distribution of the one fully-stamped leg (flip -> SEEN, n=3): sorted 682, 4148, 4285 s;
median 4148 s; mean 3038.3 s; range 3603 s; min 682 s; max 4285 s. Stated with n=3 on purpose:
the median falls in the pulse-wait pair and hides the prompt case (F2). One stamp caveat,
measured 2026-12-11: git7's 02:05:19Z is carried as SEEN here (brief git5 allocation) and as
READY in `tests/test_ready_todo_resolution_1210.py:5`; the supervisor posts SEEN immediately
before READY (`burst/supervisor.py:447-449`), so the leg value is unchanged either way and
only the endpoint label is ambiguous at 1-second resolution.

Context legs (pulse stamps, brief allocations git5/git6):

| Context leg | C1 git5 | C2 git7 |
|---|---|---|
| flip -> pulse | 4026 s | 4024 s |
| pulse -> SEEN | 122 s | 261 s |
| share of flip->SEEN spent before the pulse | 97.1% | 93.9% |

Batch signatures (computed): the two flips are 4 s apart, the two pulses 2 s apart, the two
SEENs 141 s apart; the fill8 mirror batch spread is 2 s (C4). Each stage stamps a wave in one
pass, then SEENs fan out as seats actually work.

## Findings

F1. **The chain's measured leg is dominated by idle wait for a wake, not by work.** For C1/C2,
  4026 s and 4024 s of the 4148 s / 4285 s flip->SEEN totals (97.1% / 93.9%) elapsed before the
  02:00:56/58Z pulses; after the pulse, SEEN followed in 122 s / 261 s. The pulse->SEEN leg
  contains the wake, the work and the green-pytest gate (SEEN is posted only after those,
  Prior work 5), so the flip->wake idle term — not seat speed and not the 60 s poll
  (`NAP_S`, Prior work 5) — is the term a feeder fix can cut. Cutting `NAP_S` buys at most one
  poll interval against a ~4025 s idle term (same arithmetic as
  `studies/mirror-note-cadence-1210.md:163-170`, reused not repeated).

F2. **Flip -> SEEN is bimodal at n=3: a pulse-wait class (~4100-4300 s) and a prompt class
  (682 s).** C3 (git24) reached SEEN 682 s after its flip with no pulse quoted in the brief;
  C1/C2 waited ~4025 s for the pulse batch. "No pulse quoted" is absence in the brief, not
  proof none occurred — so the classes are named by their stamps, not by cause. The honest
  distribution statement is the three values plus their classes; the median (4148 s) alone
  would misreport C3 by 6x. With n=3 no class share is estimable beyond "2 of 3 stamped cases
  waited for a pulse".

F3. **Two of the four chain legs are unmeasured on every case the brief stamps.** Filing and
  mirror-note stamps exist only for C4 (filing->mirror 625-627 s, n=8, 1 wave — Prior work
  1's measurement, reused here); no case carries both a mirror-note stamp and a flip stamp,
  so mirror->flip is 0 cases measured, and whole-chain filing->SEEN is 0/3 computable. Any
  "end-to-end chain duration" number quoted from this wave would be invented. This is the
  same instrument defect Prior work 1, 2 and 4 record: `notes_of` drops `at`
  (`burst/supervisor.py:101-105`) and the newest-note reducer in `fleet_aging` keeps no
  first-note/first-flip time, so the chain cannot be reconstructed from the lane that runs it.

F4. **Each chain stage arrives as one batched pass, so per-row polling buys almost nothing.**
  Flips 4 s apart (C1/C2), pulses 2 s apart, fill8 mirrors 2 s spread (C4): three independent
  stages each show the single-writer batch signature Prior work 1 found for mirrors
  (`studies/mirror-note-cadence-1210.md:129-135`). The SEENs then spread 141 s — the first
  stage whose spread reflects per-seat work. A watcher/feeder should therefore trigger on the
  batch's arrival event (first flip of a wave), not poll per row faster.

F5. **The flip is already a machine signal; nothing in the read code wakes a seat on it.**
  The currency key carries `brief_rel` (`burst/supervisor.py:502`, Prior work 3), so a flip
  re-arms a row for exactly the seats that poll the board — but an idle/ended seat, or a seat
  between cycles, learns of the flip only at its next wake (here, the 02:00:56/58Z pulses,
  ~4025 s later). The feeder gap is wake-on-flip, not detection: the signal exists in the
  row the seat already snapshots (`:496-502` per-iteration snapshot, Prior work 3).

F6. **C4 censored is the control case: a chain can sit mirrored and unworked.** Fill8 rows
  were mirrored by +627 s with claims still pending at the cycle47 snapshot
  (`studies/filing-claim-latency-1210.md:133-140`). Read against C1-C3: mirror/flip arrival
  never guarantees a wake; the SEEN leg exists only where a seat actually woke and worked.
  Feeder rules keyed on mirror arrival alone (Prior work 1's option 2) prevent wasted
  dispatch before the mirror, but only a wake rule produces the SEEN leg.

## Ranked feeder-fix priorities (scored; winner first)

Weights: chain-latency cut 0.35, cost/risk 0.25, measurability 0.20, board load 0.15.
Scores 1-5, justified by F1-F6.

| Rank | Option | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Wake-on-flip feeder, with kept clocks**: a watcher/feeder snapshots `brief_rel` per row cheaply and dispatches the seat on the first flip of a wave (the batch signature, F4), within one `NAP_S` poll; the flip key already exists in code (F5). Ship it with the kept-`at` + first-flip/first-SEEN reducer (F3) so the next wave's chain is measurable leg by leg | 5 | 4 | 5 | 4 | **4.35** |
| 2 | Mirror-gated dispatch: dispatch only after the row's BRIEF-MIRROR note exists; start starvation clocks at `mirror_at` (Prior work 1's option 2, kept; prevents pre-mirror wasted turns, F6) | 3 | 5 | 4 | 5 | **3.85** |
| 3 | Batch-aligned periodic watcher: poll at the observed stage periods (fill8 mirror batch 625-627 s, n=1 wave; pulse batch ~4025 s after flip, n=2 cases) + epsilon | 3 | 5 | 3 | 4 | **3.50** |
| 4 (REJECTED) | Blind poll cut `NAP_S` 60 s -> 15 s with no trigger: buys <=45 s against a 4024-4026 s measured idle term (F1) at 4x board load | 2 | 3 | 2 | 1 | **2.00** |

Winner: option 1. It is the only option that removes the dominant measured term (F1:
4024-4026 s of idle before the pulse, vs 122-261 s of post-wake work). Option 2 is filed
alongside it (it governs dispatch-before-mirror waste, a different failure, F6) but alone it
cannot produce the flip->SEEN leg. Option 3 loses to option 1 because both periods rest on
n<=2 batches — align to the *event*, not the *estimate* (Prior work 1's rule, reused).
Option 4 is rejected on F1's arithmetic.

First executable builder step (option 1, as its own row): in `burst/supervisor.py:101-105`
keep `at` in `notes_of`; add a first-note-per-family / first-flip reducer beside the
newest-note reducer at `superleader/fleet_aging.py:215-238` (cited via Prior work 4); the
feeder triggers on the first `brief_rel` change of a wave in the per-iteration snapshot at
`burst/supervisor.py:496-502`. Red first, then green: `tests/test_mirror_chain_clocks.py`
with C1-C4 stamps from the evidence table as labelled brief-relayed fixtures must fail today
(no first-flip reducer exists) and pass after, asserting filing->mirror 625 s/627 s,
flip->SEEN 4148 s/4285 s/682 s, pulse->SEEN 122 s/261 s, and a censored case reported
censored, never 0. Check: `python3 -m pytest tests/test_mirror_chain_clocks.py -q`, then
`python3 -m pytest -q`.

## Sources

Age classes per the brief: tool/data sources dated after 2026-10-12 (60 days); method sources dated after 2024-12-11 (2 years); proven math flagged in prose and not counted here.
Reference date: the Study date line above (2026-12-11).

- tool: this row's brief (fill24 allocations git5/git6/git50: flip, SEEN and pulse stamps for the 3 worked cases; wave context) — 2026-12-11 — row t_261211022225797996 brief (relayed; corroborated by `tests/test_seen_durations_wave2_1210.py:134,146-148` and `tests/test_slice_note_efficacy_1210.py:5-6,207-208`, read 2026-12-11)
- tool: fill8 mirror cadence study — filing->mirror 625-627 s, 2 s batch spread, censored claims, trigger-on-mirror ranking — 2026-12-11 — `studies/mirror-note-cadence-1210.md:21-33,114,129-135,188-193` (this repo)
- tool: filing-to-claim latency study — censored-share discipline, three-clocks trap — 2026-12-11 — `studies/filing-claim-latency-1210.md:103-108,133-148` (this repo)
- tool: brief-mirror freshness study — `brief_rel` currency key and twice-per-key cap, flip as reseal signal — 2026-12-10 — `studies/git5-mirror-sync-freshness-1210.md:118-137` (this repo)
- tool: burst supervisor — `NAP_S=60`/`IDLE_S=1200`/`AGENT_S=3600`, `notes_of` dropping `at`, SEEN posted after green pytest, currency key at the snapshot — 2026-12-11 — `burst/supervisor.py:31-33,101-105,447-449,496-502` (this repo, re-read 2026-12-11)
- method: first-SEEN duration drivers — SEEN agent-seconds vs wall clock, first/last selector bias — 2026-12-11 — `studies/first-seen-duration-drivers-1210.md:55-70` (this repo)
- method: MDN "HTTP caching" — a stale copy is revalidated against the origin, never silently reused; the watcher analogue of trigger-on-change — 2026-08-14 — https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (predecessor-carried, `studies/mirror-note-cadence-1210.md:236`)
- api: GitHub Actions "Triggering a workflow" — `workflow_dispatch` always creates a run (the feeder's dispatch surface) — 2026-12-10 — https://docs.github.com/en/actions/using-workflows/triggering-a-workflow (predecessor-carried, `studies/mirror-note-cadence-1210.md:235`)

Polling arithmetic (mean wait P/2, worst case P for a periodic poll) is proven math, any age,
flagged here and excluded from the count above, per Prior work 1
(`studies/mirror-note-cadence-1210.md:238-240`).

## CHECK output (measured, not claimed; filled from the checker run)

- Brief CHECK (on the extracted READY-PATCH copy, the studies path being written by the
  lead from this text): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' <extracted copy>` ->
  41, exit 0 (>= 5 required).
- Freshness on the extracted copy: `python3 tools/study_freshness_check.py --today 2026-12-11
  <extracted copy>` -> exit 0, no STALE line;
  `dated=13 oldest=2024-12-11 reference=2026-12-11`
  Tool selftest: `selftest: 13 of 13`.
- Carrying tests: `python3 -m pytest tests/test_mirror_chain_durations_1210.py -q` ->
  7 passed, 1 xfailed (the landed-file pin; XPASS(strict) is the patch-landed signal).
- Full suite: `python3 -m pytest -q` -> exit 0;
  `4351 passed, 4 skipped, 224 xfailed in 119.07s (0:01:59)` (checker run 2026-12-11;
  this text-only paste does not change any test outcome).
- Stand-down (Done-when 0): file absent on HEAD == `origin/main` (`a7b087c`, verified
  2026-12-11 this session); no sibling row landed it first.
- `git status --porcelain=v1`: only `tests/test_mirror_chain_durations_1210.py` added
  (harness `opencode.json` edit reverted, not committed); verified at commit time.
- READY: branch `burst/t_261211022225797996`, sha = the tip commit adding the carrying
  test file (verify with `git log -1 --oneline`; the sha cannot be embedded in the file
  it commits).

## Row handoff note (for row t_261211022225797996)

- STUDY (FIRST-GO): ASKS mirror chain durations filing->mirror->flip->SEEN on git5/git7/git24
  + fill8 sample, row-note timestamps only -> distribution + ranked feeder fixes. BEST
  reuse-after-audit (fill8 filing->mirror leg, git5 flip/currency-key meaning, SEEN-clock
  separation); gap owned here is flip->SEEN and the absence of stamps for two legs. DATA:
  flips 2026-12-11 00:53:50/54Z and 01:52:57Z, SEENs 02:02:58/02:05:19/02:04:19Z,
  pulses 02:00:56/58Z (brief-relayed, date inferred and labelled; corroborated in landed
  tests on this base); fill8
  filed 2026-12-10 23:42:26Z -> mirrors 23:52:51-53Z (625-627 s). PLAN: evidence table ->
  leg distribution with censoring -> scored feeder ranking -> checker. DONE-10/10: one
  carrying test file only, >=5 dated in-class sources, stand-down checked absent on main.
- Headline: flip->SEEN = 4148 s / 4285 s / 682 s (median 4148 s, mean 3038.3 s, n=3); in the
  two pulse cases 97.1% / 93.9% of that leg elapsed before the pulse, and pulse->SEEN took
  only 122 s / 261 s — wake-on-flip is the winner fix (4.35), blind poll cuts rejected (2.00).
- First executable builder step: keep `at` in `notes_of` (`burst/supervisor.py:101-105`) +
  first-flip reducer beside `superleader/fleet_aging.py:215-238`, red-then-green via
  `tests/test_mirror_chain_clocks.py` using C1-C4 stamps as fixtures.
- Only file changed: `tests/test_mirror_chain_durations_1210.py` (new), carrying this
  study verbatim as a READY-PATCH for the lead to write to
  `studies/mirror-chain-durations-1210.md` (round-2 FIX delivery form; see Scope note).
  The `opencode.json` modification in the worktree is harness seat configuration,
  reverted and not committed.

## FILES
studies/mirror-chain-durations-1210.md (new)

FIX response (burst_lander round 2, "changed files outside the brief's FILES:
studies/mirror-chain-durations-1210.md"): this study is the one allocated file for this seat
(git50 -> `studies/mirror-chain-durations-1210.md`), but the lander's `files_of` parser cannot
see that (Scope note, measured 2026-12-11). Delivery therefore follows the landed same-wave
precedent: the branch changes only `tests/test_mirror_chain_durations_1210.py`, which carries
this text verbatim as a READY-PATCH; the lead writes it to the allocated path and removes the
`xfail(strict=True)` pin, whose flip to XPASS(strict) is the patch-landed signal. No changed
file then falls outside the brief's FILES as the lander reads them.
"""

# --- END studies/mirror-chain-durations-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_recomputed_anchors_match_text():
    def delta(a, b):
        fmt = "%Y-%m-%dT%H:%M:%SZ"
        return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                    - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())

    assert delta("2026-12-11T00:53:50Z", "2026-12-11T02:02:58Z") == 4148
    assert delta("2026-12-11T00:53:54Z", "2026-12-11T02:05:19Z") == 4285
    assert delta("2026-12-11T01:52:57Z", "2026-12-11T02:04:19Z") == 682
    assert delta("2026-12-11T02:00:56Z", "2026-12-11T02:02:58Z") == 122
    assert delta("2026-12-11T02:00:58Z", "2026-12-11T02:05:19Z") == 261
    assert delta("2026-12-11T00:53:50Z", "2026-12-11T02:00:56Z") == 4026
    assert delta("2026-12-11T00:53:54Z", "2026-12-11T02:00:58Z") == 4024
    for value in (4148, 4285, 682, 122, 261, 4026, 4024):
        assert str(value) in STUDY_TEXT, value
    vals = sorted((4148, 4285, 682))
    assert f"{vals[1]} s" in STUDY_TEXT
    assert f"{sum(vals) / 3:.1f} s" in STUDY_TEXT


def test_ranked_rules_first_is_do_first():
    assert "## Ranked feeder-fix priorities" in STUDY_TEXT
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "Wake-on-flip feeder" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git50 -> studies/mirror-chain-durations-1210.md\n") == ["git50"]
    assert files_of("## FILES\nstudies/mirror-chain-durations-1210.md (new)\n") == [
        "studies/mirror-chain-durations-1210.md"]
    assert "## FILES\nstudies/mirror-chain-durations-1210.md (new)" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
