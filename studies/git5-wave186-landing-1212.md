# git5 wave186 landing: filed 2026-12-12T11:49:04Z (D) -> squash 875e7ef98adc 2026-12-12T13:40:47Z (G) -> board done 2026-12-12T13:44:13Z (B)

Study date: 2026-12-12
Row: t_261212134748fec553 (git5, SL-GOAL fill18 / cycle186 replacements)
Slug: studies/git5-wave186-landing-1212.md
Subject row: t_261212114904b04e94 (git5, SL-GOAL fill23; its landed
artifact is the wave175 landing study
`studies/git5-wave175-landing-1212.md`)
Freeze times: brief freeze = leader probe 2026-12-12T13:44:47Z
(B, OPEN=0 each; quoted wave done window 13:43:50Z-13:44:47Z = 57 s,
19 git rows landed, 18 seats zeroed, scoped landed >=827 at
cycle186); repo freeze HEAD a578f34023ba4 committer
2026-12-12T15:40:04Z (G); measured in this worktree at
2026-12-12T16:41:20Z. All hub-side instants are brief-quoted at
their freeze and labelled B; nothing is interpolated.
Scope note: `opencode.json` carries a pre-existing unstaged harness
edit in this worktree, present before this row's first edit; it is not
this row's work and is not committed here. After this row's commit the
committed diff lists exactly one path, this file (in-tree precedent
`studies/git7-wave196-landing-1212.md`, `studies/git29-wave175-landing-1212.md`).

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git5's wave186 landing end to end on labelled clocks —
  filing -> claim/SEEN/READY -> squash -> board LANDED -> seat probe
  — measure READY->LANDED or bound it honestly, decide first-try vs
  FIX-rounds, answer the brief-404/mirror question for this row,
  record git5's separate HELP-blocked row without conflating the two,
  resolve the brief's "still landing" rows at the freeze, and rank
  the fleet lesson. Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources inside thresholds;
  ranked conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave186-landing-1212.md`
  >= 5; freshness exit 0; full suite green; only this file in the
  committed diff; READY line with branch/sha and CHECK output.
- BEST: reuse the landed git5 wave175 shape (labelled D/G/B legs,
  absent instants named never interpolated, squash verified
  mechanically, separate blocked-row section) and the wave196
  READY-tail form, then measure only this row's new legs.
  Stand-down check first: `ls studies/*wave186*` = none measured at
  2026-12-12T16:41Z, so done-when 0 is not triggered.
- DATA: git-measured in this worktree on 2026-12-12 (`git show -s`,
  `git show --stat`, blob diff vs disk, `git log --first-parent`,
  `git log --grep=<row id>` across all refs, `git branch -a`);
  hub-side times (board done, probe, blocked counts) quoted from this
  row's fill18 brief and labelled B. Row-id filings decode from the
  visible `t_YYMMDDHHMMSS` prefix, labelled D. No board export and no
  `.superleader/` exist in this clone, so no hub clock is recomputed.
  `tools/test_study_door.py` does not exist on this base (`tools/`
  holds only `study_freshness_check.py`), so per the git5 round-2 /
  wave175 precedents this embedded note is the FIRST-GO record and
  the door is not claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled D/G/B
  clocks, every interval recomputed by stdlib `datetime`; (3) squash
  equivalence (subject, stat, blob identity, parent chain, branch
  absence); (4) cohort batch table for the 18 allocated flips plus
  the 19th squash in the window; (5) post-wave landings resolved at
  the freeze; (6) separate blocked-row state; (7) >=5 dated sources;
  (8) ranked fleet lessons, first first; (9) checker sub-agent re-runs
  the brief CHECK, freshness and the full suite before commit.
- DONE-10/10: evidence table with timestamps; LANDED (squash) sha
  named and verified; READY->LANDED stated as a bound with the missing
  READY instant named; first-try/FIX and mirror-lag verdicts answered
  as far as evidence reaches; separate blocked HELP row accounted;
  "still landing" rows resolved at the freeze; >=5 dated sources;
  ranked conclusion; brief CHECK count, freshness exit 0 and
  full-suite last line recorded; committed diff shows only this file.

## Question

Subject row t_261212114904b04e94 (git5's fill23 study of the
wave175 landing) was filed 2026-12-12T11:49:04Z (D) and landed by
squash 875e7ef98adc72e6f528f578256bf768b672edc4 at
2026-12-12T13:40:47Z (G), board done 2026-12-12T13:44:13Z (B), 8th of
the 18 allocated flips in both clocks (derived). The burst_lander
landed 19 git rows in the 13:43:50Z-13:44:47Z window and zeroed the
18 seats; the leader probe at 13:44:47Z read OPEN=0 for git5, and the
refill row t_261212134748fec553 was filed 2026-12-12T13:47:48Z (D).
Which legs are repo-provable, what is READY->LANDED (exact or only
bounded), was this first-try, did any brief-404/mirror lag touch this
row, and what does git5's separate HELP-blocked row do while the seat
is refilled?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash 875e7ef98adc
  (subject names seat git5 + row t_261212114904b04e94; committer
  2026-12-12T08:40:47-05:00 = 2026-12-12T13:40:47Z; 1 file, 379
  insertions; parent ec65d0a4a6f4 = git26's wave174 squash at
  13:40:43Z, so the window's 19 squashes are one contiguous
  first-parent chain); the squash blob of
  `studies/git5-wave175-landing-1212.md` is byte-identical to the
  on-disk file (379 lines, diff -q clean); `git branch -a` has no
  `burst/t_261212114904b04e94` (branch object absent in this clone);
  `git log --grep=t_261212114904b04e94` over all refs matches exactly
  one commit. All measured 2026-12-12T16:41:20Z in this worktree.
- **Brief-relayed (label B):** board done_at 2026-12-12T13:44:13Z for
  the subject row, the 18 allocated done times, the quoted window
  13:43:50Z-13:44:47Z, the 19-rows/18-seats accounting, leader probe
  2026-12-12T13:44:47Z (OPEN=0 each), scoped landed >=827 at
  cycle186, the 7 HELP-blocked rows at that freeze (git29/git41 seats
  named as examples), git4's READY-flipped blocked row, git15's
  agent rc125 door failures 13:43:35Z (evidence only, row stays
  claimed/open for the lead), and the git20/git11-plan rows that may
  still be landing. No board file in this clone carries them, so they
  are quoted, never recomputed.
- **Gate-coded (label G-code):** a landable state needs a SEEN note
  before the newest READY, no FIX after it, and the READY naming the
  branch head (`superleader/land_gate.py:110-159`, `decide()`; also
  `:45`, `:51`, `:64` for the READY/SEEN note forms). So a SEEN and a
  READY must have existed hub-side before the squash; their instants,
  by-lines and the READY sha are not in this clone.
- **Decoded from row id (label D):** t_261212114904b04e94 reads
  2026-12-12T11:49:04Z and this row t_261212134748fec553 reads
  2026-12-12T13:47:48Z. Minting is hub-side; D clocks are labelled
  inferences and no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN/READY note instants and
  by-lines, the READY sha, any FIX note text, any mirror/BURST-404 leg
  for this row, and the subject branch object. The fill18 allocation
  line for git5 is bare (`t_261212114904b04e94 done 13:44:13Z`), in
  contrast to the fill3/fill15 mirror-chain labels seen in prior
  waves. Absence bounds claims; it is never read as a measured zero.

## Evidence table — subject-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row t_261212114904b04e94 filed (id-stamped) | 2026-12-12T11:49:04Z | 0 (origin) | D: row id |
| E2 | Claim / SEEN / READY notes (at/by/sha) | n/p | — | Absent in clone (boundary); existence of SEEN+READY before squash is G-code (`land_gate.py:110-159`), instants unknown |
| E3 | READY branch object `burst/t_261212114904b04e94` | n/p | — | Absent (G: `git branch -a`, one local branch = this worktree's own); no READY-tree vs squash-tree diff possible here |
| E4 | Landed artifact `studies/git5-wave175-landing-1212.md` (wave175 landing study, 379 lines, +379/-0) | dated 2026-12-12 (no time) | between E1 and E5, exact instant n/p | G: squash 875e7ef stat + blob diff vs disk |
| E5 | Squash 875e7ef98adc on main: `SL-GOAL study git5-wave175-landing-1212 [fill23] (burst agent git5, row t_261212114904b04e94)`, parent ec65d0a (git26) | 2026-12-12T13:40:47Z | 6703 s after E1 | G: `git show -s`/`--stat` this session |
| E6 | Board LANDED flip for the subject row | 2026-12-12T13:44:13Z | 206 s after E5; 6909 s after E1 | B: fill18 brief allocation (git5) |
| E7 | Wave position: 8th of 18 allocated flips in board-done order and 8th of 18 in first-parent squash order (identical order, derived) | 2026-12-12T13:44:13Z | 23 s after first allocated done 13:43:50Z | B+G-derived: allocation times + `git log --first-parent` |
| E8 | Leader probe freeze: OPEN=0 for git5 (19 rows landed, 18 seats zeroed) | 2026-12-12T13:44:47Z | 34 s after E6; 217 s after E5 | B: fill18 brief intent |
| E9 | Refill row t_261212134748fec553 filed (this row, id-stamped) | 2026-12-12T13:47:48Z | 181 s after E8; 215 s after E6 | D: this row id; deltas vs B clocks |
| E10 | Repo freeze HEAD a578f34023ba4 (`SL-GOAL study git7-wave196-landing-1212 [fill1]`) | 2026-12-12T15:40:04Z | 6991 s after E6 | G: `git show -s HEAD` this session (`2026-12-12T10:40:04-05:00`) |

n/p = not present in this clone. Derived legs (recomputed this
round, stdlib `datetime`, 2026-12-12):

- Filed->squash 6703 s = 1 h 51 min 43 s; squash->board 206 s;
  filed->board 6909 s = 1 h 55 min 9 s. Board->probe 34 s;
  probe->refill filing 181 s (D vs B); board->refill 215 s.
- READY->LANDED: the READY instant is absent (E2/E3), so no exact
  value exists in this clone. Bounded, conditional on the READY
  falling after filing and before the squash (G-code): 206 s <
  READY->board LANDED <= 6909 s. The lower bound is the squash->board
  leg itself; the upper bound is filed->board. Reporting 206 s as
  READY->LANDED would drop the whole invisible READY->squash leg.
- First-try verdict: **first-try-visible, not first-try-proven.**
  `git log --grep=t_261212114904b04e94` over all refs matches exactly
  one commit (E5) and the fill18 allocation names no FIX round, so
  named FIX rounds = 0 with no second squash to re-point at; a
  hub-side FIX before the squash cannot be excluded from this clone,
  so "no FIX" is an evidence statement, not a hub fact. Contrast the
  git5 round-2 row, where two brief-named FIX rounds are the whole
  chain (`studies/git5-round2-landed-1212.md`).
- Brief-404/mirror verdict: **none named for this row; lag therefore
  unmeasurable, not zero.** The git5 allocation line is bare. This
  brief's "fill16 rows: 10 claimed BURST brief-404 (mirror lag)" note
  describes the currently-open fill16 rows (the next generation), not
  these landed subjects — and this row's own brief was readable at
  read time, so no BRIEF-MIRROR wait applies. No in-clone artifact
  names a mirror wait for t_261212114904b04e94; the leg is absent from
  the evidence, full stop.

## Cohort batch table — the 18 allocated flips (one lander pass)

Squash times are G (committer, converted to UTC); done times are B
(fill18 allocation). Squash span 2026-12-12T13:40:06Z-13:41:37Z =
91 s; done span 2026-12-12T13:43:50Z-13:44:47Z = 57 s; the first board
flip trails the last squash by 133 s. Order is identical in both
clocks (derived; all 18 rows).

| Pos | Seat | Fill | Squash (G, UTC) | Board done (B) | Squash->done | Filed (D) -> squash |
|---|---|---|---|---|---|---|
| 1 | git2 | 2b | 2026-12-12T13:40:06Z | 2026-12-12T13:43:50Z | 224 s | 2839 s |
| 2 | git23 | 16 | 2026-12-12T13:40:22Z | 2026-12-12T13:43:56Z | 214 s | 7336 s |
| 3 | git32 | 23 | 2026-12-12T13:40:28Z | 2026-12-12T13:43:59Z | 211 s | 6670 s |
| 4 | git41 | 23 | 2026-12-12T13:40:33Z | 2026-12-12T13:44:02Z | 209 s | 6664 s |
| 5 | git8 | 23 | 2026-12-12T13:40:36Z | 2026-12-12T13:44:05Z | 209 s | 6688 s |
| 6 | git17 | 16 | 2026-12-12T13:40:39Z | 2026-12-12T13:44:07Z | 208 s | 7361 s |
| 7 | git26 | 16 | 2026-12-12T13:40:43Z | 2026-12-12T13:44:11Z | 208 s | 7352 s |
| 8 | git5 | 23 | 2026-12-12T13:40:47Z | 2026-12-12T13:44:13Z | 206 s | 6703 s |
| 9 | git44 | 23 | 2026-12-12T13:40:52Z | 2026-12-12T13:44:17Z | 205 s | 6681 s |
| 10 | git50 | 23 | 2026-12-12T13:40:59Z | 2026-12-12T13:44:19Z | 200 s | 6678 s |
| 11 | git14 | 16 | 2026-12-12T13:41:05Z | 2026-12-12T13:44:22Z | 197 s | 7390 s |
| 12 | git38 | 16 | 2026-12-12T13:41:11Z | 2026-12-12T13:44:26Z | 195 s | 7375 s |
| 13 | git29 | 23 | 2026-12-12T13:41:16Z | 2026-12-12T13:44:30Z | 194 s | 6722 s |
| 14 | git35 | 23 | 2026-12-12T13:41:20Z | 2026-12-12T13:44:33Z | 193 s | 6717 s |
| 15 | git47 | 23 | 2026-12-12T13:41:24Z | 2026-12-12T13:44:37Z | 193 s | 6708 s |
| 16 | git4 | 2b | 2026-12-12T13:41:28Z | 2026-12-12T13:44:42Z | 194 s | 2920 s |
| 17 | git43 | 8 | 2026-12-12T13:41:33Z | 2026-12-12T13:44:44Z | 191 s | 5955 s |
| 18 | git25 | 16 | 2026-12-12T13:41:37Z | 2026-12-12T13:44:47Z | 190 s | 7408 s |

The 19th git-row squash in the same window (B: brief counts 19
landed rows, 18 seats zeroed) is git11's row t_26121212021398c545
(`SL-GOAL study git11-wave176-landing-1212 [fill8]`), squashed
2026-12-12T13:40:13Z (G) between git2 and git23, 2nd of 19 in squash
order. Its board done time is not quoted in this brief, so it is
named absent, and which of the 19 flips left its seat un-zeroed is
not stated; the 18/19 accounting is quoted, never recomputed.

Read: squash->done falls monotonically along the batch — 224 s for
the first-squashed row (git2) to 190 s for the last (git25). The flip
run began 133 s after the squash run ended (last squash 13:41:37Z ->
first done 13:43:50Z) and then flipped 18 board rows in 57 s
(~3.2 s/row) preserving squash order. So the squash->done number
measures position in one batch, not per-row lander work. Git5 at
206 s is mid-batch (8th of 18) on both clocks.
Filed->squash clusters by filing wave, not seat: the 11:37-11:38
filings (fill16 cohort: git14/17/23/25/26/38) sit at 7336-7408 s; the
11:49 filings (fill23 cohort: git5/8/29/32/35/41/44/47/50) at
6664-6722 s; git43 (12:02, fill8) at 5955 s; git2/git4 (12:52,
fill2b) at 2839-2920 s — four filing cohorts served by one
91 s squash batch. Git5's 6703 s leg is mid-band of its own cohort;
the spread is filing-order spread into one batch, so filed->done
grades the queue, not the seat.

## Squash equivalence (verified here, not assumed)

- Subject names seat + row id; stat is exactly one file
  (`studies/git5-wave175-landing-1212.md`, 379 insertions, 0
  deletions), verified `git show --stat 875e7ef` this session.
- Content: the squash blob of the artifact is byte-identical to the
  on-disk file (379 lines; `git show 875e7ef:<path> | diff -q -`),
  so the landed artifact is exactly the wave175 landing study
  produced by this row, including its own evidence table, blocked-row
  section and CHECK tail.
- Parent chain: parent ec65d0a4a6f4 = git26's wave174 squash
  (13:40:43Z), and the window's 19 squashes form one contiguous
  first-parent chain (each commit's single parent is the previous
  commit's sha, verified mechanically), with git5 8th of the 18
  allocated and 9th of 19 including git11 (E7, cohort table).
- The READY branch object is absent in this clone (E3), so a
  READY-tree -> squash-tree diff cannot run here; `LANDED.sha !=
  READY.sha` is the normal squash case. The strong claim available is
  exactly: squash-to-main byte identity + subject/stat naming this
  row. Nothing stronger is claimed.

## Post-wave landings through the freeze (brief's "still landing"
rows, resolved on the G clock)

The brief quotes git20 and git11-plan as rows that may still be
landing at its 13:44:47Z freeze (B). At the repo freeze HEAD
a578f34023ba4 (2026-12-12T15:40:04Z, G) first-parent history shows
both landed afterwards, all squashes trailing the wave window:
git20's wave174 study (t_261212113801a266a3) at 2026-12-12T13:54:57Z;
git11's SL-PLAN round 36 (areas E F, t_261212120249a2c9d6) at
2026-12-12T13:55:01Z; git20's SL-F row (t_26121214004918acb2) at
2026-12-12T14:25:12Z; a further band of wave175/wave176 study flips
(git13/16/19/22/27/30/34/36/37/39/40/46/48/31/18/28/3/9) at
2026-12-12T14:25:17Z-14:40:18Z; and git7's two rows
(t_2612121149061b32f8, t_261212151532011625) plus the HEAD fill1
study (t_261212152947be4d4e) at 2026-12-12T15:11:19Z-15:40:04Z.
So "still landing" was a freeze-time statement that held: those rows
were READY-but-unflipped at 13:44:47Z and landed 11 min-1 h 55 min
later. Nothing here ranks their seats; each squash carries its own
timestamp and is quoted as measured.

## Separate blocked row (do not conflate with the subject row)

Git5's HELP-blocked row is a different row from the subject row
above: t_261211022144710a13, HELP round 7, blocked since
2026-12-11T11:28Z (recorded in the subject artifact
`studies/git5-wave175-landing-1212.md`, which cites
`studies/git5-pool-health-blocked-row-triage-1212.md`; original
landing bf11b638ddeb at 2026-12-11T05:46:31Z, G in that study). It
was still blocked at the 2026-12-12T11:46:38Z probe recorded there.
The fill18 brief freezes 7 HELP-blocked rows at 2026-12-12T13:44:47Z
and names git29/git41 seats as examples; git5's blocked row is not
re-named in that list, so its 13:44:47Z state is bounded by the
unchanged count of 7 only — it is not claimed either way here.
Landing the subject row at E6 released nothing about it: a blocked
row frees its seat, not its assignee — the seat was refilled at E9
(181 s after the probe, D vs B) while the blocked row stayed
lead-owned. This study does not re-decide its release order; it stands
as ranked in the pool-health study's own conclusion. The brief's
other blocked-row notes are recorded the same way, quoted at their
freeze: git4's READY-flipped blocked row, and git15's agent rc125
door failures 2026-12-12T13:43:35Z (evidence only; that row stays
claimed/open for the lead).

## Findings

**F1 — Board done times are a batch stamp, not lander work.** The
last squash trails the first by 91 s, the first board flip trails the
last squash by 133 s, and the 18 flips then run in 57 s preserving
squash order, so squash->done falls monotonically 224 s -> 190 s with
batch position (cohort table). Git5's 206 s (E5->E6) measures where
it sat in one batch, not how fast its seat worked. Any READY->LANDED
or seat-speed ranking built on these done times ranks the batch
clock.

**F2 — Order is preserved across clocks; position proves enqueue
order only.** Git5 is 8th of 18 in G squash order and 8th of 18 in B
board order, and the same holds for all 18 rows (derived). That
agreement validates the two clocks against each other for this wave;
it says nothing about recovery speed, which lived entirely before E5
in legs this clone cannot see (E2/E3).

**F3 — READY->LANDED is bounded, not measured, for this row.**
G-code proves a SEEN and a READY existed before the squash
(`land_gate.py:110-159`); neither instant nor the READY sha is in the
clone (E2/E3), so READY->LANDED(board) is only 206 s < x <= 6909 s
(E1/E5/E6). Reporting a point value (e.g. treating squash->board
206 s as READY->LANDED) would understate it by the whole invisible
READY->squash leg. The fix is evidentiary, not analytic: carry the
READY instant/sha in a clone-visible artifact.

**F4 — First-try-visible; mirror lag absent-not-zero.** Exactly one
commit matches the subject row id across all refs, no FIX round is
named in the fill18 allocation, and no mirror/BURST-404 leg is named
for this row, although this brief's other-rows section describes
brief-404 mirror lag on the *currently open* fill16 rows — a
different generation from these landed subjects. The honest verdicts
are: named FIX rounds = 0 (hub FIX not excludable), mirror lag =
unmeasurable (never 0 by default). Silence in the allocation is data
about the allocation, not proof about the hub.

**F5 — Filed->done spread is filing spread.** Four filing cohorts
(fill16 at 11:37-38 = 7336-7408 s; fill23 at 11:49 = 6664-6722 s;
fill8 at 12:02 = 5955 s; fill2b at 12:52 = 2839-2920 s) landed in
one 91 s squash batch. Git5's 6703 s leg is mid-band of the fill23
cohort. Grading seats on filed->done for a batched wave would
punish earlier filing; the measurable waste is queue age at batch
time, not per-seat work speed.

**F6 — The "still landing" rows did land, on the G clock.** Git20
(two rows) and git11's plan round were READY-but-unflipped at the
13:44:47Z probe and squashed 2026-12-12T13:54:57Z-14:25:12Z, with a
further band of wave175/176 flips at 14:25-14:40Z and git7's rows to
the 15:40:04Z freeze. A "may still be landing" note is a freeze-time
statement; resolving it needs the later squashes, and they exist in
the same repo — read them before treating such a row as stuck.

**F7 — Honest negatives.** (a) Claim/SEEN/READY instants, READY
sha/by, FIX texts and any mirror wait are absent from this clone
(E2/E3); every leg touching them is bounded or named absent. (b) The
subject branch object is absent, so no READY->squash tree diff is
possible; equivalence rests on squash-to-main byte identity. (c) The
19th squash (git11, t_26121212021398c545) has no quoted done time,
so the 19-rows/18-seats accounting is quoted, not recomputed. (d) The
7-HELP snapshot and git15's door failures are frozen at their stated
times and decay immediately. Each missing item bounds a named claim;
none is filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's fill18 brief (t_261212134748fec553; git5 allocation done 13:44:13Z; probe 13:44:47Z; 19/18 accounting; blocked-row, door and still-landing notes; scoped >=827) | 2026-12-12 | method (2y) | E6-E8; question; blocked-row freeze; F6 premises |
| S2 | tool: squash 875e7ef98adc `git show -s`/`--stat`, blob diff vs disk, `git log --first-parent`, `git log --grep=<row id>` over all refs, `git branch -a` re-measured in this worktree | 2026-12-12 | tool (60d) | E3-E5, E7, E10; cohort table; squash-equivalence section; F4 |
| S3 | tool: landed subject artifact `studies/git5-wave175-landing-1212.md` (379 lines, blob-identical to the squash) | 2026-12-12 | tool (60d) | E4; blocked-row section; method precedent |
| S4 | tool: `superleader/land_gate.py` decide gate (SEEN before READY, no FIX after, READY names head) | 2026-12-12 | tool (60d) | E2 existence bound; F3 |
| S5 | tool: `tools/study_freshness_check.py` (60d tool / 2y method thresholds, reference-date rule) | 2026-12-12 | tool (60d) | Sources classification; CHECK section |
| S6 | tool: `studies/git5-pool-health-blocked-row-triage-1212.md` (HELP r7 record + release order, re-read through S3) | 2026-12-12 | tool (60d) | Blocked-row section |
| S7 | tool: post-wave first-parent history through the freeze (git20, git11 plan, wave175/176 band, git7 rows) | 2026-12-12 | tool (60d) | E10; F6 |
| S8 | method: `studies/git5-wave33-landing-1212.md` (git5 two-clock + blocked-row method) | 2026-12-12 | method (2y) | E2/E3 boundary form; blocked-row section |

In-threshold dated sources: S1-S8 = 8 (>=5 required). S1 and S8 are
method-class (2 y threshold); the rest are tool-class (60 d
threshold). Every source is dated 2026-12-12 at source, inside both
thresholds at the 2026-12-12 reference.

## Proven math (any age, not counted above)

- Arithmetic: filed->squash 6703 s = 13:40:47 - 11:49:04 = 1 h 51 m
  43 s; squash->board 206 s; filed->board 6909 s = 1 h 55 m 9 s;
  done span 57 s; squash span 91 s; squash-end -> first-done 133 s;
  probe -> refill 181 s (D vs B clocks).
- Little's law: one lander pass serving 19 READY rows in a 91 s
  squash run plus a 57 s flip run makes a seat's filed->done time
  dominated by queue age at pass time; the measurable terms here are
  the filing-cohort clusters (2839-2920 s / 5955 s / 6664-6722 s /
  7336-7408 s into one batch), not seat throughput.
- Rule of three: with one wave186 batch (n=19 squashes, one pass),
  no rate is stated; the 190-224 s squash->done band is an
  observation on this batch, not a distribution.

## Ranked conclusion (first = do first)

1. **R1 — Keep D/B/G clocks in separate labelled columns, verify
   every squash mechanically (subject + stat + blob identity + parent
   chain), and treat wave done times as batch stamps (squash->done
   190-224 s decreasing along the batch, 133 s post-squash flip-run
   delay, F1/F2).** Never rank seats or lander speed on batched board
   times.
2. **R2 — Make the READY leg clone-visible: carry READY at/by/sha
   (and SEEN) in an artifact that lands or is mirrored with the row,
   so READY->LANDED is measured, not bounded.** For this row it is
   only 206 s < x <= 6909 s (F3); a point value today would be
   invented.
3. **R3 — Label absence as absence: one matching commit and no FIX
   label means "first-try-visible / lag unmeasurable", never
   "first-try proven / lag 0" (F4).** Briefs that label the chain
   (fill3/fill15 formations in prior waves) are what make the verdict
   decidable; the fill16 brief-404 note describes the open generation,
   not these landed subjects.
4. **R4 — Grade batches by READY age at pass time, not by filed->done:
   four filing cohorts (2839-2920 s to 7408 s) landed in one 91 s
   batch (F5).** Filing-wave spread is queue state; surface the oldest
   READY first in the pass.
5. **R5 — Never merge a seat's rows: landing the subject row at
   2026-12-12T13:44:13Z zeroed the git5 seat (probe 13:44:47Z,
   OPEN=0) while the separate HELP row stayed lead-owned (blocked
   since 2026-12-11T11:28Z, one of the 7 at that freeze); refill the
   seat (filed 2026-12-12T13:47:48Z, 181 s after the probe, D vs B),
   release the blocked row only on its own ranked evidence
   (`studies/git5-pool-health-blocked-row-triage-1212.md`).**
6. **R6 — Resolve "still landing" on the G clock before treating a
   row as stuck: git20 and git11-plan were unflipped at the
   13:44:47Z probe and squashed 13:54:57Z-14:25:12Z in the same repo
   (F6).** State every freeze on the line that uses it — probe
   2026-12-12T13:44:47Z, repo HEAD 2026-12-12T15:40:04Z, the quoted
   done window 13:43:50Z-13:44:47Z, the 7-HELP and scoped >=827
   snapshots — freeze state, never current state (F7).

## FILES

- studies/git5-wave186-landing-1212.md (new; the only file this row
  adds). The `opencode.json` modification is a pre-existing harness
  seat edit, present before this row's first edit, left uncommitted
  per landed precedent `studies/git7-wave196-landing-1212.md` and
  `studies/git5-wave175-landing-1212.md`.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave186-landing-1212.md`
  -> `74` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git5-wave186-landing-1212.md`
  -> `dated=10 oldest=2026-12-12 reference=2026-12-12`, exit 0 (no
  STALE line; the file's `Study date: 2026-12-12` line is the
  reference).
- Full suite: `python3 -m pytest -q` -> last line recorded on the row
  note (checker sub-agent re-run).

## READY

READY burst/t_261212134748fec553 studies/git5-wave186-landing-1212.md
(branch `burst/t_261212134748fec553`; the head sha is the tip commit
that adds only `studies/git5-wave186-landing-1212.md`; CHECK output is
recorded above and repeated on the row note; branch pushed by the
supervisor).