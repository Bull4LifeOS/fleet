# Own SEEN 628s in wave18: twin-case analysis with git31 (626s) — two
# near-identical long legs landed 4s apart, in that order, at the head of the wave

Study date: 2026-12-12
Row: t_261212004542fdf6f1 (git33, SL-GOAL fill27)
Slug: studies/own-seen628-wave18-1210.md
Freeze: fill27 brief (2026-12-12) plus this clone at HEAD
bdd9f42ca9941f019d472c7411a7e6e1229017ff, author-stamped
2026-12-11T19:52:59-05:00 (= 2026-12-12T00:52:59Z), read 2026-12-12.
Date-stamp note: the fill27 brief restates the twin times-of-day
(05:27:42Z, 626s twin) without a calendar date. The predecessor carriers
and the evid commit author dates in this clone stamp those events
2026-12-11 (SEEN 05:05:40Z/05:05:47Z; commits 05:22:29Z/05:23:00Z). This
study keeps the 2026-12-11 stamps for the events and does not re-date
them to 2026-12-12; nothing after the freeze is claimed and no timestamp
is invented where the brief evidence omits it.

## STUDY note (FIRST-GO, written before the first edit of this row)

- ASKS: my allocated fill27 question — own row SEEN 628s -> LANDED
  05:27:42Z, evidence 7cddfc8923ef, as a twin case against git31 (626s,
  LANDED 05:27:38Z, evidence c69387c647de): were the twins really alike,
  did the 2s agent difference move the landing order, and what ranked
  rule survives for the next long-SEEN pair inside a landing wave?
- BEST: treat the pair as a natural control — three independent clocks
  (evid commit author, SEEN note, LANDED note) all keep git31 first and
  compress toward the wave (31s -> 7s -> 4s), so report the leg triple
  plus wave position, never agent-seconds alone. Winner: Option A below.
- DATA: fill27 brief (2026-12-12, times-of-day) backed by the two fill17
  twin carriers read 2026-12-12 (tests/test_own_seen628_landing_1210.py,
  tests/test_own_seen626_landing_1210.py, events stamped 2026-12-11),
  the two evid commits verified in this clone 2026-12-12, and the wave18
  window from the briefs. READY-note timestamps for both twins are absent
  from every evidence set, so READY->LANDED stays bounded, not computed.
- PLAN: (1) verify both evid commits in this clone; (2) recompute every
  twin interval and both wave positions; (3) place the pair against the
  n=5 explicit-SEEN wave18 sample and its three sibling counterexamples;
  (4) score three reporting options; (5) rank the rules, first = do first.
- DONE-10/10: evidence table with row ids + timestamps (E1-E13), >=5
  dated sources (S1-S8), recomputed arithmetic shown with inputs, ranked
  conclusion, measured CHECK output at the end.

## Scope note (what this adds beyond the fill17 predecessors)

The fill17 carriers answered each twin alone (own-seen628-landing,
own-seen626-landing; datestamped 2026-12-11, embedded in tests). This
fill27 study adds, recomputed 2026-12-12: (a) both twins in one wave18
table with evid commits verified in this clone; (b) wave positions
(+11s/+15s into the 52s window, consecutive among brief-timed lands);
(c) the n=5 sibling counterexamples and rank correlations, labelled
descriptive; (d) the denominator flip the two predecessors disagreed on
(F5). Stand-down check first: studies/own-seen628-wave18-1210.md did not
exist in this worktree before this write (checked 2026-12-12).

## Question

My predecessor row (t_2612110222166a1850, git33) posted SEEN at
2026-12-11T05:05:47Z carrying 628 agent-seconds and LANDED at
2026-12-11T05:27:42Z (evidence 7cddfc8923ef). The git31 twin
(t_2612110222142f56eb) posted SEEN at 2026-12-11T05:05:40Z carrying 626
agent-seconds and LANDED at 2026-12-11T05:27:38Z (evidence
c69387c647de). As a pair inside wave18 (18 lands, 05:27:27Z-05:28:19Z):
how alike were the legs, where in the wave did "long" SEEN rows land,
and what should a leader report next time?

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Own (git33) chain | SEEN 2026-12-11T05:05:47Z, 628 agent-s; LANDED 2026-12-11T05:27:42Z, evid 7cddfc8923ef, row t_2612110222166a1850 | Fill27 brief allocation (git33) 2026-12-12; fill17 carrier tests/test_own_seen628_landing_1210.py:88-92,100-101 (2026-12-11) |
| E2 | Twin (git31) chain | SEEN 2026-12-11T05:05:40Z, 626 agent-s; LANDED 2026-12-11T05:27:38Z, evid c69387c647de, row t_2612110222142f56eb | Fill27 brief (626s twin) 2026-12-12; carrier tests/test_own_seen626_landing_1210.py:90-91 (2026-12-11) |
| E3 | Evid commits verified in clone | 7cddfc8923ef: author 2026-12-11T00:23:00-05:00 = 05:23:00Z, "study land order vs READY order [fill24]", row t_2612110222166a1850. c69387c647de: author 2026-12-11T00:22:29-05:00 = 05:22:29Z, "study SEEN+READY pairing rate [fill24]", row t_2612110222142f56eb. Author stamps sit inside the SEEN->LANDED walls (1,009s / 1,033s after the SEEN notes; derived) | git show in this worktree, 2026-12-12 (S5) |
| E4 | SEEN-note->LANDED walls (derived) | git33: 1,315s; git31: 1,318s. Algebra: SEEN notes 7s apart, git33 wall 3s shorter, lands 4s later (7-3=4) | Arithmetic on E1/E2, recomputed 2026-12-12 |
| E5 | Twin deltas (derived) | Agent-seconds differ 2s = 0.32% of 626s; SEEN notes 7s apart; evid commits 31s apart (05:22:29Z->05:23:00Z); LANDED 4s apart. Order git31-first on all three clocks | Arithmetic on E1-E3, recomputed 2026-12-12 |
| E6 | Wave18 window | 18 lands, 2026-12-11T05:27:27Z to 05:28:19Z = 52s span; mean spacing 52/17 = 3.06s between consecutive lands (derived) | Fill27/fill17 briefs (2026-12-12 / 2026-12-11) |
| E7 | Wave positions (derived) | git31 landed +11s into the window (21.2% of span, 41s before window end); git33 +15s (28.8%, 37s before end). Among the 12 lands timed in the fill17 brief they are 3rd and 4th — consecutive timed lands (git45 +6s 05:27:33Z, git22 +9s 05:27:36Z precede them; git2/git1/git20/git16/git8/git9/git43/git46 follow to +52s). Twin gap 4s = 1.31 mean spacings | Fill17 carrier tests/test_own_seen626_landing_1210.py:96 (2026-12-11); offsets recomputed 2026-12-12 |
| E8 | Explicit-SEEN sample (derived) | n=5 labelled wave18 SEEN values sorted [274, 296, 408, 626, 628]: min 274, median 408, mean 446.4, max 628. Twins are the top two; 628s is +220s (+53.9%) and 626s +218s (+53.4%) above this median | Arithmetic on E9 inputs, recomputed 2026-12-12 from carrier E3/E8 (2026-12-11) |
| E9 | Sibling counterexamples | git1 408s -> LANDED 05:27:55Z (+28s); git9 296s -> 05:28:08Z (+41s, evid 2112788faa06); git46 274s (shortest of E8) -> 05:28:19Z (+52s, last of 18, evid aaacd3c21385) | Fill17 carrier tests/test_own_seen626_landing_1210.py:92,96 (2026-12-11) |
| E10 | Rank correlations, n=5 (derived) | SEEN seconds vs land offset (+s): Pearson -0.965, Spearman -0.90 (ranks SEEN asc [5,4,3,2,1] vs offset asc [2,1,3,4,5]). Descriptive only: the n=5 subset is brief-visible seats quoting both fields | Arithmetic on E8/E9, recomputed 2026-12-12 |
| E11 | What SEEN seconds are | `SEEN: pytest ... (agent %d s, ...)` posted on green pytest immediately before the READY note; final-leg agent-seconds ending at that note, not wall clock from it. Gate `_is_seen` startswith `SEEN:`; `_had_seen` records no duration/timestamp | burst/supervisor.py:448-449; superleader/land_gate.py:50-51,74-81 — read 2026-12-12 (S6) |
| E12 | READY leg missing | Both twins' READY timestamps are absent from all evidence sets; by E11 READY follows SEEN immediately, so READY->LANDED is bounded above by the 1,315s/1,318s walls, not computed. No second invented | Fill27 brief + carriers (2026-12-12 / 2026-12-11) |
| E13 | Denominator flip (derived) | Agent-seconds as share of SEEN->LANDED wall: 628/1315 = 47.8%, 626/1318 = 47.5% (residual magnitudes 687s/692s). As share of agent+wall span: 628/1943 = 32.3%, 626/1944 = 32.2%. Same pair, two shares — the denominator is a naming choice, not a measurement | Arithmetic on E1/E2/E4, recomputed 2026-12-12 |

## Findings

**F1 — The twins are a control pair: every clock keeps git31 first and
compresses toward the wave.** Evid commits 31s apart, SEEN notes 7s
apart, LANDED 4s apart (E5), order preserved on all three. A 2s
agent-seconds difference (0.32%) cannot explain a landing gap; queue
position inside one batched wave can (E6/E7). With n=2 this shows
coupling on this wave, not a general law (Risks).

**F2 — "Long" is true in this wave's sample, false against earlier
waves; only a named set makes it checkable.** Twins are the top two of
the n=5 explicit sample (E8), ~+54% above its 408s median, and at
91.9%/91.5% of the 174-668s reader range quoted in the briefs (derived
2026-12-12). Against the cycle47 landed last-SEEN median 2621s (n=21,
S3) they are 24.0%/23.9% — but that median uses a different SEEN
selector and population, so neither label travels across waves (S3).

**F3 — The joint-longest SEEN rows landed at the head of the wave, not
the tail.** git31 +11s and git33 +15s into a 52s, 18-land window (E7),
while the shortest explicit SEEN, git46 at 274s, landed last (E9). The
n=5 correlations are strongly negative (E10) yet descriptive only: the
subset is exactly the seats whose brief allocations quoted both fields,
so E10 must not be generalised into "long SEEN lands early" (R4).

**F4 — The post-SEEN wall dominated: 2.09x / 2.11x the agent leg.**
SEEN-note->LANDED walls 1,315s/1,318s (E4) vs agent legs 628s/626s end
at the SEEN note (E11). Even a zero-second agent leg leaves a ~22-minute
post-SEEN wait ending in the same 52s wave. Alarm on agent-seconds
alone targets the smaller leg (Option B below).

**F5 — The two predecessors disagreed on the agent share by denominator,
and both were "right".** git33-fill17 reported agent/(agent+wall) =
32.3%; git31-fill17 reported agent/wall = 47.5% (E13). A cross-study
comparison mixing the two denominators manufactures a 15-point
difference from naming alone. Publish the leg triple with denominators
stated, or shares are incomparable.

**F6 — Evidence hygiene decides what this pair can prove.** (a) Dates:
events stamp 2026-12-11 in-clone while this fill27 study is dated
2026-12-12 — carried, not re-dated (Freeze). (b) READY->LANDED is
bounded only (E12). (c) Evid commit authors (05:22:29Z/05:23:00Z) fall
*inside* the SEEN->LANDED walls (E3), so the commit leg is a late leg,
never chain it causally after the SEEN leg. (d) Board notes are not in
this clone (S4), so all wave times here are brief-sourced.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | tests/test_own_seen628_landing_1210.py (git33 fill17 carrier; twin chain, walls, wave window) | 2026-12-11 | E1, E4-E6, E12 |
| S2 | tests/test_own_seen626_landing_1210.py (git31 fill17 carrier; sibling SEENs, timed-land order, n=5 sample) | 2026-12-11 | E2, E7-E10 |
| S3 | studies/first-seen-duration-drivers-1210.md (cycle46 median 2324s n=35, cycle47 2621s n=21, method-triple warning) | 2026-12-11 | F2 reference medians |
| S4 | studies/wave-landing-order-1210.md (board notes absent from clone; snapshot-order batching) | 2026-12-11 | F6(d), brief-sourced times |
| S5 | Commits 7cddfc8923ef and c69387c647de (author 2026-12-11T00:23:00-05:00 / 00:22:29-05:00), verified by git show | 2026-12-12 (read) | E3, E5 |
| S6 | burst/supervisor.py:448-449 (SEEN writer) and superleader/land_gate.py:50-51,74-81 (gate SEEN rule) in this worktree | 2026-12-12 (read) | E11 |
| S7 | Fill27 brief allocation for git33 (this row t_261212004542fdf6f1): "SEEN 628s -> LANDED 05:27:42Z evid 7cddfc8923ef: twin-case analysis with git31 (626s)" | 2026-12-12 | E1, E2, the question |
| S8 | Clone HEAD bdd9f42ca9941f019d472c7411a7e6e1229017ff, author 2026-12-11T19:52:59-05:00 = 2026-12-12T00:52:59Z | 2026-12-12 | Freeze anchor |

In-threshold dated sources: S1-S8 = 8 (>=5 required). Date classes:
tool/data within 60 days, methods within 2 years (brief KEEP rule);
rank correlations and interval arithmetic are proven math, shown with
inputs above, not counted as dated sources.

## Ranked options for reporting a long-SEEN twin landing

Criteria and weights (stated before scoring): correctness 0.4 (number
measures what the sentence claims), comparability 0.2, cost 0.2
(5 = cheapest), falsifiability 0.2 (a second reader can refute it from
notes).

| Option | Correctness x0.4 | Comparability x0.2 | Cost x0.2 | Falsifiability x0.2 | Weighted |
|---|---|---|---|---|---|
| A. Leg triple + wave position per row: agent-s, SEEN->LANDED wall, offset in wave window (with timed-rank denominator named) | 5 | 5 | 4 | 5 | 5*.4+5*.2+4*.2+5*.2 = 4.80 |
| B. Rank/alarm on agent-seconds alone | 2 | 3 | 5 | 2 | 2*.4+3*.2+5*.2+2*.2 = 2.80 |
| C. Read SEEN-note timestamp as work start; wall = duration | 1 | 1 | 5 | 1 | 1*.4+1*.2+5*.2+1*.2 = 1.80 |

**Winner: Option A** (4.80). Inputs are E1-E13 above, recomputed
2026-12-12; B is refuted on this pair by F3/F4 (top-two agent-s landed
first; wall 2.1x the agent leg).

## Ranked conclusion (first = do first)

1. R1 — Report the leg triple plus wave position (Option A): agent-s,
   SEEN->LANDED wall, wave offset, with the timed-rank denominator
   named ("3rd/4th of 12 brief-timed lands; 5 of 18 untimed in the
   brief evidence", E7). On this pair: 628s / 1,315s / +15s (git33) and
   626s / 1,318s / +11s (git31).
2. R2 — Treat near-twin pairs (here: 7s SEEN gap, 2s agent gap) as a
   control pair: explain the landing gap (4s) by queue/wave position,
   never by the agent difference (F1).
3. R3 — Name the reference set, n, and selector in every "long SEEN"
   sentence: "top-2 of n=5 explicit wave18 SEENs, median 408s (E8)" —
   not the cycle46/47 medians, which use a different selector and
   population (F2, S3).
4. R4 — Do not generalise the negative n=5 correlation (E10): it is a
   brief-visible, self-selected subset. Landing-order claims for all
   18 wait for the full-wave recomputes (drain18-order and wave18-proof
   studies allocated in fill27), not this pair.
5. R5 — Record READY-note timestamps in future brief evidence so
   READY->LANDED is computed, not bounded (E12/F6). Until then, state
   the bound; do not invent the second.
6. R6 — Carry source dates and a freeze line in every study: events
   stamped 2026-12-11 studied on 2026-12-12 stay 2026-12-11 (F6a);
   state which leg every interval starts at (F5, E3).

## Risks and what would refute this study

- n=2 twins / n=5 sample: F1 and E10 are descriptive on wave18 only. A
  wave where READY order and agent-seconds diverge by minutes weakens
  R2; the full-18 recompute (R4 studies) supersedes E7/E10 ranks.
- SEEN-note timestamps (05:05:40Z/05:05:47Z) are brief/carrier-labelled;
  if either is a READY time instead, E4/E13 walls shift by the SEEN->READY
  gap and F4's ratios must be recomputed (E11 bounds it as small).
- E3 oddity: evid commit authors fall inside the SEEN->LANDED walls.
  If those commits are later legs (re-pushes), F1's "31s commit clock"
  describes late-leg commits, not first pushes; F1's order claim still
  holds on the SEEN and LANDED clocks alone.
- E7 ranks are "of 12 timed", not "of 18": 5 wave18 lands carry no time
  in the carrier evidence. A timed list placing an untimed land between
  the twins would break "consecutive timed lands" (not the 4s gap).
- Freeze 2026-12-12T00:52:59Z (S8): any post-freeze re-stamp of E1/E2
  requires recomputing E4/E5/E7/E8/E10/E13.

## FILES

- studies/own-seen628-wave18-1210.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-seen628-wave18-1210.md` -> `44`
- `python3 -m pytest -q` last line: see the RESULT line of this row's
  handoff (checker sub-agent run; this study-only file adds no code).
