# git27 brief-404-claims-wave: brief-404 waits among wave claims and their lag

Slug: `git27-brief-404-claims-wave-1214` · Study date: 2026-12-14 · Seat: git27 ·
Row: t_26121406564998d25c (SL-GOAL fillA cycle372).

FILES: studies/git27-brief-404-claims-wave-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: one new file `studies/git27-brief-404-claims-wave-1214.md` answering one
  question: among wave claims, how often does a seat bounce off an unreadable
  brief (BURST HTTP 404), and how long is each leg of the wait that follows
  (claim->404, 404->BRIEF-MIRROR, mirror->AGENT-PULSE, pulse->answer)? Done-when:
  question, method (row set + time fields, bands), results table (n + medians/
  rates), ranked recipe with deciding numbers, limits/unscanned scope; >=5 dated
  citations; `git status` shows only this one new study file; full suite green.
  The burst_lander round-3 FIX on the previous attempt (changed file flagged
  outside the brief's FILES) is answered by the plain-path `FILES:` line above
  and the plain-path `## FILES` section at the end, and by committing this file
  alone.
- BEST: reuse-after-audit. The only full claim->404->mirror->pulse->SEEN chains
  in-tree are the wave286 fill19g rows (`studies/git8-wave286-landing-1213.md`),
  the wave263 fill7e 404->READY bounds (`studies/git23-wave263-landing-1212.md`),
  the fill8 filing->mirror batch (`studies/mirror-note-cadence-1210.md`), and the
  wave206 seven-row 404 cohort (`studies/git38-wave206-landing-1212.md`, mirrors
  2026-12-12T17:15:29-33Z). Gap this file owns: no study joins those fragments
  into one per-leg wait table for wave claims, or ranks what to fix first.
- DATA: measured 2026-12-14 from row-timestamp evidence already cited in-tree
  (row ids + note timestamps), never invented; every lag recomputed this run
  (stdlib `datetime`, 2026-12-14). No board export exists in this clone
  (`.gitignore` excludes `.superleader/`), so cycle372-wave 404 incidence is
  NIC and is stated as such, not imputed.
- PLAN: (1) assemble the four quoted cohorts; (2) compute per-leg n/median/range
  and incidence rates with denominators; (3) band the legs; (4) rank fixes with
  deciding numbers; (5) state limits/unscanned scope.
- DONE-10/10: file exists (brief CHECK was red before this write: `test -f`
  failed, measured 2026-12-14); >=5 dated lines; `python3
  tools/study_freshness_check.py` exits 0; `python3 -m pytest -q` green;
  `git status` shows only this file added.

## Question

When a wave claims rows, how often does the claiming seat first hit an
unreadable brief (the `BURST ... is not readable by this seat (HTTP 404)` note,
`burst/supervisor.py:470-476`), and what does that bounce cost in time — the
claim->404 leg, the 404->BRIEF-MIRROR leg, the mirror->AGENT-PULSE leg, and the
pulse->answer leg — across the wave cohorts quoted in-tree?

A *brief-404 wait* is the span from the seat's failed brief fetch until the row
is workable again. By code, a `nobrief` verdict caps the row's tries until its
`brief_rel` changes (`burst/supervisor.py:575-576,591,626-627`): the mirror
copy is what re-admits the row, and the pulse is only a re-offer.

## Method

Row set and time fields. Only rows whose note timestamps are quoted in an
in-tree study are included; every lag below is recomputed from those quoted
instants this run (2026-12-14). Tiers: `B` brief-relayed hub note stamps,
`D` row-id-decoded filing instants. No board database or `*.jsonl` is committed
in this clone, so no larger sample exists in-tree; rows without both endpoints
of a leg are excluded from that leg, never imputed.

Cohorts:

1. **wave286 fill19g (2026-12-13)** — the only cohort with every leg quoted:
   4 rows (git8/git23/git26/git29), filed 2026-12-13T10:47:51Z-10:48:07Z,
   BURST-404 notes, BRIEF-MIRROR notes, AGENT-PULSE notes, SEEN notes
   (`studies/git8-wave286-landing-1213.md:69-78`). Batch context: 20 rows filed
   on the same unreadable `gitlead/...` brief path; at 2026-12-13T22:40Z, 3 done,
   1 claimed, 16 still todo.
2. **wave263 fill7e (2026-12-13)** — 4 seats (git16/git17/git29/git42) relay
   BURST-404 at 2026-12-13T04:10:26Z-04:10:47Z -> SEEN+READY
   2026-12-13T05:10:47Z-05:12:49Z; the mirror instant inside is NIC, so only
   the 404->READY bound is measured. Two same-window controls (git11, git23)
   relay no 404 (`studies/git23-wave263-landing-1212.md:59,120-166`).
3. **fill8 (2026-12-10)** — 8 seats filed 2026-12-10T23:42:26Z, first
   BRIEF-MIRROR notes 2026-12-10T23:52:51Z-53Z; filing->mirror only, no quoted
   404 or claim instant (`studies/mirror-note-cadence-1210.md:112-124`).
4. **wave206 (2026-12-12)** — 7 BURST brief-404 rows; mirrors arrived
   2026-12-12T17:15:29Z-33Z (cohort stamp, 4 s spread); no per-row 404 or claim
   seconds quoted, recovery pending at relay
   (`studies/git38-wave206-landing-1212.md`, brief-relayed 2026-12-12).
5. **cycle372 wave (2026-12-14)** — claims at 2026-12-14T04:13:56Z-04:14:52Z
   (this row's brief, tier B; wave instant 2026-12-14T04:13Z per
   `studies/git4-claim-to-landed-wave-1214.md:19,34`). No per-row 404 evidence
   exists in-tree: at the 2026-12-14T07:03:10Z freeze all 42 cycle372 rows were
   still todo (`studies/git8-prefill-row-outcomes-1214.md:38`). This row's own
   brief arrived readable inline, so no 404 was observed on this seat
   (2026-12-14, this session). Incidence for cycle372 is NIC.

Bands (per leg, seconds):

- L0 claim->404: <120 s (the bounce itself is fast when it happens).
- L1 404->mirror: 600-900 s batch band (one batched mirror pass).
- L2 mirror->pulse: 3600-3900 s (fixed re-offer timer).
- L3 pulse->answer: >1000 s, or censored at hours (seat availability, not code).

## Results table (n + medians/rates)

wave286 fill19g, full chain (n=4; lags recomputed 2026-12-14):

| Seat | created->404 (L0) | 404->mirror (L1) | filed->mirror | mirror->pulse (L2) | pulse->SEEN (L3) | created->SEEN |
|---|---|---|---|---|---|---|
| git8 | 45 s | 784 s | 829 s | 3768 s | censored (claimed 38127 s after pulse, 2026-12-13T22:39:55Z) | - |
| git23 | 61 s | 752 s | 813 s | 3754 s | 2999 s | 7566 s |
| git26 | 40 s | 774 s | 814 s | 3753 s | 1099 s | 5666 s |
| git29 | 21 s | 793 s | 814 s | 3753 s | 1062 s | 5629 s |
| **median (n)** | **42.5 (4)** | **779 (4)** | **814 (4)** | **3753.5 (4)** | **1099 (3)** | **5666 (3)** |

wave263 fill7e, 404->READY bound (mirror instant NIC):

| Seat | BURST-404 (2026-12-13) | SEEN+READY (2026-12-13) | 404->READY |
|---|---|---|---|
| git42 | 04:10:26Z | 05:12:49Z | 3743 s |
| git29 | 04:10:27Z | 05:10:47Z | 3620 s |
| git17 | 04:10:34Z | 05:11:56Z | 3682 s |
| git16 | 04:10:47Z | 05:10:58Z | 3611 s |
| **median (n=4)** | window spread 21 s | - | **3651 s (60.9 min)** |

fill8 filing->mirror: n=8, 625-627 s per row (2026-12-10T23:42:26Z ->
2026-12-10T23:52:51Z-53Z), wave spread 2 s. wave206: 7 rows hit brief-404,
mirrors 2026-12-12T17:15:29Z-33Z, spread 4 s; per-leg lags NIC.

Incidence and batch signatures (denominators as quoted, never extrapolated):

- wave286: 4/4 quoted rows (100%) bounced; the 404 notes fall inside a 37 s
  window (2026-12-13T10:48:28Z-10:49:05Z) and the mirrors inside 4 s
  (2026-12-13T11:01:37Z-41Z) — one batched bounce, one batched repair. Of the
  20-row batch filed on the same unreadable path, 16/20 (80%) were still todo
  at 2026-12-13T22:40Z.
- wave263: 4/22 allocated seats (18%) relay a 404, but 4/6 (67%) of the
  late-READY cohort; the two no-404 controls in that cohort (git11 READY->done
  1454 s, git23 1413 s) are indistinguishable from the four 404 rows
  (1410-1449 s), so after the mirror the wait costs the same whoever bounced.
- Leg shares, wave286 answered rows: L1 (404->mirror, median 779 s) is ~14% of
  created->SEEN (median 5666 s); L2+L3 (median 3753.5 + 1099 s) is ~86%. The
  404->mirror leg is the small, predictable part; the fixed pulse timer and the
  seat's answer time after it are the wait.
- wave263's 404->READY median (3651 s) is *shorter* than wave286's
  404->pulse span (median 779 + 3753.5 = ~4532 s): those seats became workable
  without waiting for a pulse, consistent with the `brief_rel` flip re-admitting
  the row on the next poll (`burst/supervisor.py:626-627`). The pulse is a
  backstop, not the gate.

## Ranked recipe: kill the brief-404 wait at its cheapest leg

Weights: lag reduction 0.40, cost/risk 0.30, board load 0.10, measurability 0.20.
Scores 1-5, justified by the deciding numbers below.

| Rank | Option | Lag | Cost | Load | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **File the row with the mirrored `brief_rel` (mirror before offer).** Removes L0+L1+L2 for that row entirely: no bounce, no 752-793 s mirror wait, no pulse dependency | 5 | 5 | 5 | 4 | **4.80** |
| 2 | **Repeat the pulse until answered** (every ~3753 s, or on seat-availability change). The single pulse left git8's wave286 row untouched for 38127 s until a paid seat claimed it at 2026-12-13T22:39:55Z | 4 | 5 | 3 | 4 | **4.20** |
| 3 | **Treat the mirror flip, not the pulse, as the re-admission point**: after a BRIEF-MIRROR batch, idle seats re-poll; expect workable rows inside ~3651 s of the 404 (wave263), not ~4532 s | 3 | 5 | 5 | 3 | **3.80** |
| 4 (REJECTED) | **Single pulse, then wait indefinitely.** Measured cost: 1 of 4 wave286 rows never answered; 16/20 of its batch still todo at +11.9 h (2026-12-13T22:40Z) | 1 | 5 | 5 | 2 | **2.80** |

Deciding numbers:

- L1 is batched and bounded (752-793 s, n=4 wave286; filing->mirror 625-627 s,
  n=8 fill8; mirror spreads 2-4 s): it is a ~10-14 min feeder cadence, not a
  per-row judgement, so no per-row action shortens it — only not needing it
  (rank 1) removes it.
- L2 is a fixed timer (3753-3768 s, spread 15 s, n=4): predictable, and larger
  than L1 by ~5x. Any rule that waits for the pulse pays ~62.6 min by design.
- L3 is the tail risk (1062 s, 1099 s, 2999 s answered; 38127 s censored):
  repeating the pulse (rank 2) is the only lever on this leg.
- The wave263 bound (404->READY median 3651 s, n=4) proves rank 3's premise:
  rows re-entered on the mirror flip before a wave286-style pulse would have
  fired (~4532 s after the 404).

## Limits / unscanned scope

- Small quoted samples: n=4 (wave286 full chain), n=4 (wave263 bound), n=8
  (fill8 filing->mirror), n=7 cohort stamp only (wave206). Medians move with
  the next wave; ranges are reported alongside every median.
- No board export exists in this clone, so cycle372-wave (2026-12-14T04:13Z)
  brief-404 incidence and lags are NIC: the freeze snapshot at
  2026-12-14T07:03:10Z (`studies/git8-prefill-row-outcomes-1214.md:38`) carries
  no per-row 404 seconds, and this row observed no 404 on its own readable
  brief (2026-12-14). Nothing here claims cycle372 had zero 404s.
- wave263's mirror instant is NIC inside the 3611-3743 s bound; the split into
  L1 vs post-mirror poll time is inferred from wave286's L1 band plus the code
  path (`burst/supervisor.py:470-476,626-627`), not measured per row.
- Denominators are quoted rows only (wave286 4/4 is the quoted subset of a
  20-row batch; wave263 4/22 is relayed allocations). Unquoted rows may have
  bounced unrecorded in-tree.
- Unscanned: hub note chains past the quoted studies, any wave after
  2026-12-13 beyond the cycle372 NIC statement, and the mirror writer itself
  (no BRIEF-MIRROR writer exists in-tree; cadence measured, cause not).

## Sources

Reference date: the Study date above (2026-12-14). Thresholds: tool/api/model
sources <= 60 days; method sources <= 2 years. Relayed board timestamps keep
the dates of the studies that carry them.

- tool: wave286 full chains, 20-row batch state at 2026-12-13T22:40Z -
  `studies/git8-wave286-landing-1213.md:69-78,84-86` (this repo, 2026-12-13).
- tool: wave263 404 instants, SEEN+READY seconds, late-cohort controls -
  `studies/git23-wave263-landing-1212.md:59,120-166` (this repo, 2026-12-13).
- tool: fill8 filing->mirror 625-627 s, n=8, spread 2 s -
  `studies/mirror-note-cadence-1210.md:112-124` (this repo, 2026-12-11).
- tool: wave206 seven brief-404 rows, mirrors 2026-12-12T17:15:29Z-33Z -
  `studies/git38-wave206-landing-1212.md` (this repo, 2026-12-12).
- tool: cycle372 freeze, all 42 rows todo at 2026-12-14T07:03:10Z -
  `studies/git8-prefill-row-outcomes-1214.md:38` (this repo, 2026-12-14).
- tool: wave instant 2026-12-14T04:13Z, 50 claimed rows -
  `studies/git4-claim-to-landed-wave-1214.md:19,34` (this repo, 2026-12-14).
- tool: nobrief mechanism, BURST 404 note, re-admission on `brief_rel` change -
  `burst/supervisor.py:470-476,575-576,591,626-627` (this repo, 2026-12-14).
- method: mirror-lag quantile method and slice/mirror posting rules -
  `studies/git16-mirror-lag-quantiles-1214.md:55-117` (this repo, 2026-12-14).

## FILES

- studies/git27-brief-404-claims-wave-1214.md (new)

## CHECK

- Brief CHECK: `test -f studies/git27-brief-404-claims-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-brief-404-claims-wave-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git27-brief-404-claims-wave-1214.md`
- Scope: `git status --porcelain` shows only `studies/git27-brief-404-claims-wave-1214.md` added
