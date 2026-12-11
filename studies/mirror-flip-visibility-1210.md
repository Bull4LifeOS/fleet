# brief_rel flip as the mirror-landed signal: filing->mirror->flip->SEEN chain durations and a ranked watcher rule

Slug: `mirror-flip-visibility-1210` · Study date: 2026-12-11 · Seat: git5 ·
Row: t_261211022144710a13 (SL-GOAL study, fill24 cycle55 replacements).

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: does a `brief_rel` flip work as the mirror-landed signal a watcher can
  trust? From the three worked cases in this row's brief (git5/git7 flipped
  00:53:50/54Z, git24 flipped 01:52:57Z; SEEN followed 02:02:58/02:05:19/
  02:04:19Z), measure the filing->mirror->flip->SEEN chain and rank watcher
  rules. Deliverable is this one new file; no code, no other study touched.
- BEST: reuse-after-audit, then measure the one leg nobody has timed. The
  filing->mirror leg is already measured (fill8, 625-627 s,
  `studies/mirror-note-cadence-1210.md:110-117`); what `brief_rel` *does* in
  the seat loop is already pinned in code (`burst/supervisor.py:486-487,502,
  537-538`, below). The gap this file owns is the flip->SEEN leg and its
  visibility meaning: a flip makes a row readable again, but the three cases
  show readability and seat-visibility are different events, separated by a
  wake the flip does not provide.
- DATA: row-note timestamps relayed by this row's brief, read 2026-12-11.
  Flip and SEEN instants for the git5/git7/git24 seats plus pulse instants
  (02:00:56/58Z, in the git6 allocation of the same brief) and the burst
  turn-on window (~02:03Z, brief header). Filings and mirror notes for these
  three rows are NOT in the brief, so those two legs are reported censored,
  never invented; the flip/SEEN instants themselves are now corroborated
  in-tree (`tests/test_seen_durations_wave2_1210.py:134,146-148`,
  `tests/test_slice_note_efficacy_1210.py:207-208`, read 2026-12-11) with the
  same pairings and deltas. Code semantics read in-tree: `burst/supervisor.py`.
  Scan time for cross-checks: 2026-12-11 (waves had moved counts by then;
  every board number below is at the brief's stated instant).
- PLAN: (1) pin what a `brief_rel` flip changes in the seat loop from code;
  (2) tabulate the three cases with every leg labelled measured, relayed or
  censored; (3) compute flip->SEEN durations, spreads and the flip/SEEN
  inversion; (4) rank watcher rules scored on false-visible avoidance,
  detection lag, cost and measurability; (5) name the first builder step with
  a red-then-green check; (6) checker runs the brief CHECK, the freshness
  tool and the full pytest.
- DONE-10/10: evidence table (row ids/seats + timestamps, >=5 dated sources,
  freshness tool exits 0); ranked watcher rule with the winner first; first
  step names file + check; `git status` shows only this file added (the
  harness-dirty `opencode.json` is restored, never committed, as in
  `studies/mirror-note-cadence-1210.md:257-259`); full `python3 -m pytest -q`
  green with its pass count in the READY note. No code edit follows this note,
  so it ships inside the deliverable (the in-tree precedent); the kit's
  `tools/test_study_door.py` does not exist in this checkout (glob verified
  2026-12-11). Round-4 refresh (2026-12-11): the round-3 commit `deff2d4`
  (this file only, on stale base `b45d214`) was sent back by the lead:
  "FIX: changed files outside the brief's FILES: studies/mirror-flip-visibility-1210.md
  [burst_lander round 3]". The same content is restored onto current HEAD
  `aaacd3c` as this single file, so the diff against current main carries
  only the allocated file; the harness-dirty `opencode.json` is restored
  with `git checkout` and excluded from the commit.

## Question

When a seat's brief becomes readable because its row's `brief_rel` flips to a
readable mirror, what may a watcher conclude, and when? Specifically: how long
after the flip does the seat actually show itself (its SEEN note), what does
the flip alone prove, and what extra signal must a watcher wait for before it
reports the row visible to its seat?

## Prior work read (named, read 2026-12-11 before writing)

1. `burst/supervisor.py` (2026-12-10) — the seat loop's currency semantics:
   a row is tried at most twice per FIX and per `brief_rel` (`:486-487`); the
   currency key is `k = (r['id'], newest_fix(full), brief_rel)` (`:502`); a
   `nobrief` verdict self-seals the key with `tries[k] = 2` so "the row comes
   back when its brief_rel changes" (`:537-538`); the loop returns `'off'`
   when burst is off (`:495-497`) and naps 60 s on an empty queue (`:32`,
   `:514-518`).
2. `studies/git5-mirror-sync-freshness-1210.md` (2026-12-10) — mirror content
   freshness: the brief is fetched per attempt from `brief_rel`, and a new
   `brief_rel` (or a FIX) is the only in-tree signal that a brief changed
   (`:128-137`). This file owns the flip's *visibility* consequence, not its
   content validity.
3. `studies/mirror-note-cadence-1210.md` (2026-12-11) — the filing->mirror leg
   measured on fill8: filed 2026-12-10 23:42:26Z, BRIEF-MIRROR notes
   23:52:51-53Z, gap 625-627 s over 8 rows (`:114,138-139`). Cited for that leg
   only; its watcher recipe triggers on the mirror note, this file asks what
   a later `brief_rel` flip adds.
4. `studies/first-seen-duration-drivers-1210.md` (2026-12-11) — SEEN-duration
   drivers and normalisation from earlier cycles; the wave-2 recompute
   (`tests/test_seen_durations_wave2_1210.py:134`, git9 sibling of this wave,
   landed after this study's first draft on 2026-12-11) carries the same
   flip->SEEN deltas. This file times flip->SEEN, not claim->SEEN.
5. git50 chain study, embedded in `tests/test_mirror_chain_durations_1210.py`
   (2026-12-11, landed in `b45d214`) — same three cases and
   legs, ranked as feeder-fix priorities; its winner (wake-on-flip dispatch,
   `:252`) answers "should the flip dispatch a seat?", where this file asks
   the reporting question: "may a watcher call the row visible at the flip?"
   (No — F4.) Same numbers, different decision; neither restates the other.

## Method (row-note timestamps only; censored legs stay censored)

Four instants per seat row: `filed_at`, `mirror_at` (first BRIEF-MIRROR
note), `flip_at` (the `brief_rel` change), `seen_at` (the seat's SEEN note).
Legs: filing->mirror, mirror->flip, flip->SEEN. This brief relays only
`flip_at` and `seen_at` for git5/git7/git24 (seat order in the brief:
git5, git7, git24; SEEN order aligned the same way, corroborated for
git5/git7 by the pulse->SEEN pairing in the git6 allocation of the same
brief). Filing and mirror instants for these rows are absent, so the first
two legs are censored for n = 3 and are filled only by the fill8 precedent
(n = 8, 1 wave, a different wave — labelled as such). Durations computed
2026-12-11 from the brief-relayed instants, not estimated.

## Evidence table (seats + timestamps, computed 2026-12-11)

| # | Seat (row id not relayed) | flip_at (UTC) | seen_at (UTC) | flip->SEEN | Filing->mirror / mirror->flip |
|---|---|---|---|---|---|
| 1 | git5 | 2026-12-11 00:53:50Z | 2026-12-11 02:02:58Z | 4148 s (69 m 08 s) | censored (not relayed) |
| 2 | git7 | 2026-12-11 00:53:54Z | 2026-12-11 02:05:19Z | 4285 s (71 m 25 s) | censored (not relayed) |
| 3 | git24 | 2026-12-11 01:52:57Z | 2026-12-11 02:04:19Z | 682 s (11 m 22 s) | censored (not relayed) |
| 4 | fill8 wave, 8 seats (context, measured earlier) | — | — | — | filed 2026-12-10 23:42:26Z -> mirrors 23:52:51-53Z = 625-627 s |

Context instants from the same brief: site pulses on the git5/git7 rows at
2026-12-11 02:00:56Z / 02:00:58Z (git6 allocation); burst turned ON ~02:03Z
(brief header: "burst turned ON ~02:03Z, 51 rows turned READY"); landing wave
02:16:38-02:17:44Z. Pulse->SEEN for the two pulsed seats: git5 122 s,
git7 261 s.

Computed ordering facts (arithmetic on the table, no new timestamps):

- The three flips span 3547 s (00:53:50Z -> 01:52:57Z); the three SEEN notes
  span 141 s (02:02:58Z -> 02:05:19Z). SEEN clusters; flips do not.
- Inversion: git7's flip precedes git24's by 3543 s, yet git24's SEEN
  (02:04:19Z) precedes git7's (02:05:19Z) by 60 s. Flip order does not
  predict SEEN order here.
- flip->SEEN: n = 3, median 4148 s, mean 3038 s, range 682-4285 s
  (max/min = 6.28). The median is a pre-burst wait, not a seat property.
- git5/git7 flipped 4 s apart and were SEEN 141 s apart; both SEENs follow
  their pulses by 122 s / 261 s (~2.0 / ~4.4 of the loop's 60 s naps,
  `burst/supervisor.py:32`).

## Findings

F1. **A flip unseals the row; it does not wake the seat.** In code the flip's
whole effect is key currency: `k` changes (`:502`), the `nobrief` self-seal
`tries[k] = 2` (`:537-538`) stops applying, and the row becomes claimable on
the seat loop's next board pass. But the loop exits outright while burst is
off (`:495-497`) and exits after `IDLE_S` on an empty queue (`:514-518`).
A flip arriving while no loop is running therefore produces readability, not
visibility — which is exactly the git5/git7 shape: flipped 00:53:50/54Z,
SEEN only in the 02:02-02:05Z pulse/burst-ON cluster.

F2. **flip->SEEN measures the wait for a wake, not the flip's processing.**
All three SEENs land in a 141 s cluster after pulses at 02:00:56/58Z and the
~02:03Z burst turn-on, while the flips are spread over 59 min. The 4148 s /
4285 s legs are mostly "no seat loop was running", and git24's 682 s is
mostly the same wait shortened (flipped 01:52:57Z, ~10 min before the wake
window). Ranking any watcher on raw flip->SEEN therefore ranks wake timing,
not flip handling (n = 3, stated).

F3. **The proximate visible signal is pulse/ON -> SEEN, at 122-261 s.**
For the two seats with relayed pulses, SEEN follows the pulse within
122-261 s (~2.0-4.4 board naps of 60 s each, `:32`). That is the tightest leg in the chain and
the one a watcher can actually trigger or await; the flip leg varies 6.28x.
A watcher that wants "seat can read its brief" should confirm on SEEN after
a wake, and treat the flip as the precondition that makes that SEEN mean
"brief readable" rather than merely "seat awake".

F4. **Flip-only reporting is false-visible for most of the wait.** A watcher
declaring "visible" at the flip would have been wrong (seat not yet SEEN)
for 4148 s and 4285 s on git5/git7 and 682 s on git24 — mean false-visible
window 3038 s, 2 of 3 cases over an hour. The flip proves the mirror landed
and the row unsealed; it proves nothing about the seat, because between flip
and wake the seat loop may not exist (F1).

F5. **The filing->mirror leg cannot be chained for these three rows.** No
filing or mirror-note instant is relayed for git5/git7/git24 (only the
flip/SEEN instants are corroborated in-tree, DATA above), so a full
filing->SEEN duration does not exist for them. The only measured precedent
is fill8's filing->mirror 625-627 s (mirror-note-cadence, n = 8, 1 wave),
which must not be spliced onto these flips as if it were their leg. Any
chain total quoted for the three cases would be invented; the honest chain
is: filing ->[censored]-> mirror ->[censored]-> flip ->[682-4285 s]->
SEEN, with the last leg confounded by the wake (F2).

## Ranked watcher rule (scored; winner named)

Weights: false-visible avoidance 0.35, detection lag after wake 0.25,
cost/board load 0.20, measurability 0.20. Scores 1-5, justified by F1-F5.

| Rank | Option | False-vis. | Lag | Cost | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Flip + wake + SEEN**: record the `brief_rel` flip as "readable, seat not yet shown"; start the watch clock at `max(flip_at, last wake)` where wake = pulse or burst-ON transition; report visible only on the SEEN note; check at wake+300 s and escalate at wake+900 s if still unseen (F3's observed pulse->SEEN max is 261 s, n = 2) | 5 | 4 | 4 | 5 | **4.55** |
| 2 | Flip + SEEN confirm, fixed flip-age escalation (alarm at flip+900 s regardless of burst state) | 4 | 4 | 4 | 4 | **4.00** |
| 3 | SEEN-only watcher (ignore flips entirely; poll notes for SEEN) | 4 | 3 | 5 | 3 | **3.75** |
| 4 (REJECTED) | Flip-only: declare visible when `brief_rel` changes | 1 | 5 | 5 | 4 | **3.40** |

Winner: option 1. Option 2 loses because its fixed flip-age clock false-alarms
on exactly the observed pre-burst cases (git5/git7 would alarm ~55 min before
any seat could answer, F1/F2). Option 3 is sound but blind: with no flip
record it cannot distinguish "seat awake, brief still unreadable" from
"brief readable, seat not yet woken", which is the whole diagnostic value of
the chain. Option 4 is rejected on F4's arithmetic despite perfect lag and
cost: it reports the seat-visible state 682-4285 s before the seat shows
itself. Thresholds 300 s / 900 s are provisional on n = 3 flips and n = 2
pulses — the 300 s check sits just above the largest observed pulse->SEEN
(261 s); re-derive both once a wave relays filing, mirror, flip and SEEN
instants together (F5).

## First executable builder step (option 1, as its own row)

- File: `superleader/fleet_aging.py` (the lead-side row-age machinery,
  `studies/git5-mirror-sync-freshness-1210.md:92-95`) — add a pure
  `brief_visibility(row_notes, brief_rel_history, wake_at, now, burst_on)`
  reducer returning `sealed / readable-unseen / visible / escalate` per the
  winner rule, beside the existing newest-note age reducer. No new poller,
  no interval change; the watcher feeds it timestamps it already reads.
- Red first, then green: add `tests/test_brief_flip_visibility.py` with the
  three evidence-table cases as fixtures (labelled brief-relayed in the
  docstring): git5 (flip 2026-12-11T00:53:50Z, wake 02:00:56Z, SEEN
  02:02:58Z) must read `readable-unseen` before the wake and `visible` after
  SEEN, never visible at the flip; git24 (flip 01:52:57Z, SEEN 02:04:19Z)
  must not escalate before wake+900 s; a flipped row with burst off must
  never escalate on flip age alone. On current code the reducer does not
  exist: the test fails red. Land the reducer: it passes green. Paste both
  outputs on the row.
- Check: `python3 -m pytest tests/test_brief_flip_visibility.py -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-11 (the Study date line; that line is not itself
counted). Age classes: tool/api sources within 60 days, method sources
within 2 years; proven math flagged in prose and excluded from the count.

- tool: this row's brief (fill24 cycle55 replacements) — flip instants 2026-12-11 00:53:50/54Z and 01:52:57Z, SEEN instants 02:02:58/02:05:19/02:04:19Z, pulse instants 02:00:56/58Z, burst-ON window ~02:03Z — 2026-12-11 - row t_261211022144710a13 brief (flip/SEEN instants corroborated in-tree 2026-12-11: `tests/test_seen_durations_wave2_1210.py:134,146-148`)
- tool: seat loop brief_rel currency semantics — currency key, nobrief self-seal, burst-off exit, 60 s nap — 2026-12-10 - `burst/supervisor.py:32,486-487,495-497,502,514-518,537-538` (this repo)
- tool: brief-mirror freshness study — per-attempt fetch from brief_rel, new brief_rel as the only change signal — 2026-12-10 - `studies/git5-mirror-sync-freshness-1210.md:60-71,128-137` (this repo)
- tool: BRIEF-MIRROR note cadence study — fill8 filing->mirror 625-627 s precedent leg, censored claim leg — 2026-12-11 - `studies/mirror-note-cadence-1210.md:114,138-139` (this repo)
- tool: git50 mirror chain durations study (embedded) — same 3 cases, wake-on-flip feeder winner (dispatch question; this file's reporting question is distinct) — 2026-12-11 - `tests/test_mirror_chain_durations_1210.py:38-44,169-174,252` (this repo)
- tool: first-SEEN duration drivers study — SEEN normalisation context, wave-2 recompute carried by sibling git9 test — 2026-12-11 - `studies/first-seen-duration-drivers-1210.md:3-7`, `tests/test_seen_durations_wave2_1210.py:134,146-148` (this repo)
- tool: study freshness checker — dated-source thresholds (tool 60 d, method 2 y) this file obeys — 2026-12-10 - `tools/study_freshness_check.py:4-6,30,65-77` (this repo)
- method: MDN "HTTP caching" — a stale copy is revalidated against the origin, never silently reused; the watcher analogue of confirm-on-SEEN — 2026-08-14 - https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (predecessor-carried via `studies/mirror-note-cadence-1210.md:236`)

Duration arithmetic (differences of instants; median/mean/range over n = 3) is
proven math, any age, flagged here and excluded from the count above.

## CHECK output (measured, not claimed)

Measured 2026-12-11 by the checker sub-agent, pasted here verbatim:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/mirror-flip-visibility-1210.md` -> `36`, exit 0 (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11
  studies/mirror-flip-visibility-1210.md` -> exit 0, no STALE line;
  `dated=11 oldest=2026-08-14 reference=2026-12-11`.
- Full suite: `python3 -m pytest -q` -> exit 0; last line:
  `4576 passed, 4 skipped, 251 xfailed in 95.57s (0:01:35)` (checker run on
  base `aaacd3c`, 2026-12-11; numbers-only paste, so this count stands).
- Arithmetic re-checked independently 2026-12-11: flip->SEEN 4148 / 4285 /
  682 s, median 4148, mean 3038.33, flip spread 3547 s, SEEN spread 141 s,
  pulses 122 s / 261 s; ranked-table weights recompute to 4.55 / 4.00 /
  3.75 / 3.40. No mismatch.
- Stand-down (Done-when 0): file absent on current HEAD `aaacd3c`
  (`git ls-tree HEAD studies/mirror-flip-visibility-1210.md` empty,
  2026-12-11); the only carriers are this row's own round-2/3 burst
  commits (`9792f23`, `deff2d4`) on stale bases, sent back FIX by the lead
  and never landed, so nothing is stood down and this round-4 commit
  supersedes them.
- `git status --porcelain=v1` before commit: only
  `studies/mirror-flip-visibility-1210.md` is added; the harness-dirty
  `opencode.json` is restored with `git checkout`, never committed.
- READY: branch `burst/t_261211022144710a13`, sha = the tip commit adding
  this file (verify with `git log -1 --oneline`; the sha cannot be embedded
  in the file it commits without changing itself).

## Row handoff note (for row t_261211022144710a13)

- STUDY (FIRST-GO): ASKS whether a `brief_rel` flip is a trustworthy
  mirror-landed/visible signal -> ranked watcher rule. BEST reuse-after-audit
  (supervisor currency semantics, git5 freshness, mirror-note cadence
  precedent); the gap measured here is the flip->SEEN leg itself.
- ANSWER: the flip proves readability (it unseals the nobrief key,
  `burst/supervisor.py:502,537-538`), not visibility. flip->SEEN = 4148 s
  (git5), 4285 s (git7), 682 s (git24); SEENs cluster in 141 s after the
  02:00:56/58Z pulses and ~02:03Z turn-on while flips span 3547 s. Winner:
  flip + wake + SEEN confirmation, clock from `max(flip, wake)`, check
  wake+300 s, escalate wake+900 s. Filing->mirror and mirror->flip legs are
  censored for these rows (fill8 precedent 625-627 s, different wave).
- FILES: only `studies/mirror-flip-visibility-1210.md` added.
