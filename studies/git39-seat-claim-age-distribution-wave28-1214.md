# SL-GOAL study: git39 seat claim-age distribution wave28 - an all-carried afternoon cohort: claims resolved at a 258-minute median inside one 52-second burst, and the live pool's ages are bracketed, never read

Slug: `git39-seat-claim-age-distribution-wave28-1214` · Seat: git39 · This row: `t_2612141843406e6f24` (SL-GOAL fill8 cycle434, allocation git39 seat-claim-age-distribution-wave28; filed 2026-12-14T18:43:40Z by row-id decode) · Cohort: the wave-28 probe ~2026-12-14T18:43:34-40Z (this row's brief, tier B) reading claimed20 / todo26 / blocked13, zero-open git25,31,35,37,39,40,48,50.

Study date: 2026-12-14.

FILES: studies/git39-seat-claim-age-distribution-wave28-1214.md (new; this row's only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured 2026-12-14 in this clone: `ls tools/` lists only `study_freshness_check.py`, the same absence recorded by `studies/git18-backlog-age-tail-1214.md:11`, `studies/git21-blocked-seat-recovery-wave6-1214.md:10`, `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:11` and this cycle's landed sibling `studies/git31-verdict-cluster-timing-wave28-1214.md` (commit `3dad3f1`, 2026-12-14). The note ships in-file ahead of the body, the family's established pattern; no door pass is claimed.

- **ASKS:** One new file `studies/git39-seat-claim-age-distribution-wave28-1214.md` answering one question: at the wave-28 probe (~18:43Z, claimed20/todo26/blocked13, tier B), what claim-age distribution do the seats hold - for the cohort that just left the claimed pool (the 16 landings that emptied git25,31,35,37,39,40,48,50 at 2026-12-14T18:28:38-29:30Z) and for the claimed20 still live - what shape does it have (bands, medians, fresh/carried split), and what should a lead do per age band, when per-row claim instants are not readable in this clone? Done-when: question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The bound-not-point discipline (claim age is never a point; row age is an upper bound), the three-clock split, the bands-keyed-to-board-constants method and the NIC proof are owned by `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14), `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14), `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) and `burst/supervisor.py:102-106` (re-read this run); the wave-28 pass card (16 landings, 52 s span, cadence 917 s start-to-start, hub window NIC) is owned by this cycle's landed sibling `studies/git31-verdict-cluster-timing-wave28-1214.md` (commit `3dad3f1`, 2026-12-14); the refill-lag comparators by `studies/git25-refill-lag-wave-1214.md:110-113` (2026-12-14). Gaps only this file fills: (1) no claim-age file exists for wave-28 or for the adjacent wave-27 pass (git49 measured wave-27's cluster timing, not its ages); (2) the wave-28 emptying cohort is the first all-carried cohort (0 fresh) in this facet's record, which breaks the morning waves' shape and needs the banding re-priced, not the law reworded; (3) the resolvable-age record moves again (359.50 min wave-27, 375.50 min wave-28, both measured this run) against the morning waves' 169-222 min tails.
- **DATA:** Tier B (this row's brief, fill8 cycle434, 2026-12-14): the eight seats emptied with "no git landing since BASE" and "verified limit100 at probe"; probe claimed20/todo26/blocked13; doubles git1,2,9,10,13,14,16,19,21,24,27,41,42; zero-open git25,31,35,37,39,40,48,50; scoped landed >=1786; the eight-seat allocation. Tier C (measured this run at HEAD `606b1c1`): the 16 wave-28 landing commits 18:28:38-29:30Z with their shas and seats, the 8 wave-27 commits 18:13:21-34Z, the day's pass structure (335 board-row commits, gap >120 s clustering), the Feed commit 18:39:35Z, and the post-pass seat scan. Tier D: row-id decode (first 12 digits, YYMMDDHHMMSS UTC) for the 16 cohort rows, the 8 comparator rows and this row. Tier M (this run, stdlib `datetime`/`statistics`): ages, bands, medians, skipped-pass counts. Claim instants are NIC: `burst/supervisor.py:102-106` `notes_of` returns `by`/`note` and drops the event `at` (re-read this run), so every age below is probe-minus-filed or filed-minus-commit - an upper bound on claim age, never a claim point. The brief relays no wave-28 hub window, so hub resolution instants are NIC for 16/16.
- **PLAN:** (1) stand-down, confirm the slug is free; (2) freeze the wave-28 cohort by first-parent commits and match it to the brief's eight seats; (3) decode filed stamps and compute resolution ages (filed->commit), probe ages (probe->filed) and skipped-pass counts per row; (4) band on the board's own constants and compute medians/rates; (5) measure the wave-27 comparator the same way (adjacent sweep, no sibling owns it); (6) bound the live claimed20 at the probe and name the left edge from the Feed commit; (7) derive the ranked recipe with deciding numbers and a falsifier; (8) state limits/unscanned scope; (9) hand the brief CHECK, the freshness tool and the full suite to the checker; commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-seat-claim-age-distribution-wave28-1214.md) -ge 5` passes with 12 dated sources; results tables carry n + medians/rates with row ids and timestamps; ranked recipe names a winner with deciding numbers; limits/unscanned scope stated; claim instants labelled NIC with no invented claim age; `git status --porcelain` shows only this studies file added (the pre-existing harness `opencode.json` edit is never staged); full suite green with the pass count on the RESULT line.

Stand-down: `studies/git39-seat-claim-age-distribution-wave28-1214.md` did not exist before this round (checked 2026-12-14); a repo-wide slug search returns no `git39-seat-claim-age-distribution-wave28` file and no prior commit names it. This cycle's other seven allocations are siblings, cited gap-only: git25 seat-wave28-pace (`t_261214162600f57636`), git31 verdict-cluster-timing-wave28 (`t_2612141843346b5b47`, landed commit `3dad3f1`), git35 verdict-wave28-ordering (`t_26121414223901a1cf`), git37 claimed-to-land-cycle-time-wave28 (`t_2612141311176c78d6`), git40 blocked-seat-recovery-wave28 (`t_261214141100335d2d`), git48 fix-landed-recovery-wave28 (`t_261214142244e54f2e`), git50 fix-to-landed-wave28 (`t_261214121402f077e5`).

## Question

At the wave-28 probe (~2026-12-14T18:43Z, this row's brief, tier B) the board reads claimed20 / todo26 / blocked13, and the eight seats git25,31,35,37,39,40,48,50 read zero-open - emptied by the 16 board-row landings at 2026-12-14T18:28:38Z-18:29:30Z (tier C). **How old are the claims this fleet's seats hold - what claim-age distribution did the cohort that just left the claimed pool resolve at, what shape does the distribution have (bands, medians, fresh vs carried), and what should a lead do per age band - when per-row claim instants are not readable in this clone and no hub window was relayed for wave-28?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at` and no board export exists (claim instants NIC)?
- (b) For the cohort that left the claimed pool at the wave-28 pass (the 16 landings), at what ages did claims resolve - bands, medians, fresh vs carried split, and how many sweeps did each skip first?
- (c) Does the morning waves' shape (bimodal, empty 60-120 min middle, ~40-53% fresh) hold in the afternoon - wave-28 beside the adjacent wave-27 pass measured the same way?
- (d) What sets the age a lead should chase: the claim's own age, the filing cohort, the sweep cadence, or the day's growing backlog?
- (e) What is explicitly not measurable here and must not be invented (the claimed20's per-row ages above all)?

## Prior work read (named, read 2026-12-14 before writing)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git31-verdict-cluster-timing-wave28-1214.md` (commit `3dad3f1`, 2026-12-14) | The wave-28 pass card: 16 landings 18:28:38-29:30Z (52 s span), one cluster at every break 6-900 s, idle in 904 s, cadence 917 s, filed spread 4:44:23, hub window NIC, the eight seats' positions (4,6,7,11,12,13,15,16), refill leg 844 s | Cohort membership, burst/lag facts, hub-NIC discipline; its facet (cluster timing) is not re-measured |
| `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) | Wave-12 n=10 cohort, bands, sweep-locked resolution, oldest resolvable bound 222.18 min, [138,205] s commit->hub bracket | Method template, wave-12 comparator, bracket citation |
| `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14) | Pooled wave-6/7/8 distributions (fresh shares 37.5-53%, empty middle 0/13, 0/15, 0/8), the three-pool rule, the rejected fixed-cap rule | Cross-wave comparison, recipe weights and rejections |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) | Wave-8 n=8, probe 12:16:44Z, [136,212] s bracket | Wave-8 comparator |
| `studies/git46-wave5-seat-latency-1214.md` (2026-12-14) | Commit->LANDED bracket 139-181 s | Bracket citation |
| `studies/git25-refill-lag-wave-1214.md:110-113` (2026-12-14) | Leader-batch refill bands 146-384 s, feed-soon median 588 s, commit->hub 465-698 s | Left-edge comparator for the live pool |
| `burst/supervisor.py:32-38,102-106` (read 2026-12-14) | `IDLE_S = 20*60`, `NAP_S = 60`, `AGENT_S = 60*60`, `CLAIM_STATUS = ('todo','open')`; `notes_of` drops the event `at` | Band edges, claimable vocabulary, the NIC proof |
| `superleader/status.py:22-23` (read 2026-12-14) | `_TIME_KEYS` includes `claimed_at` - the vocabulary exists but no clone row carries it | Claim-age field defined, absent |

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Claim instants (per-row `claimed_at`, SEEN/READY note seconds) are hub-side, not exported to this clone; `notes_of` drops the event `at` | `burst/supervisor.py:102-106` (re-read this run); `superleader/status.py:22-23`; repo grep: 0 per-row claim stamps for the 16 cohort row ids in this worktree |
| E2 | Wave-28 probe mix and emptying seats: claimed20/todo26/blocked13, doubles git1,2,9,10,13,14,16,19,21,24,27,41,42, zero-open git25,31,35,37,39,40,48,50, "verified limit100 at probe", scoped landed >=1786 | this row's brief (row `t_2612141843406e6f24`, fill8 cycle434), tier B, 2026-12-14 |
| E3 | The wave-28 pass: 16 first-parent-contiguous row landings 18:28:38-29:30Z (52 s), one per seat, seats git2,4,21,37,12,40,35,17,15,8,25,48,50,16,39,31; commits `51fb1f8 74b0814 9d63638 7786e4f fcf0b93 ecca11e beb2b85 8785635 edd74de d0e3856 4f5bc34 6c2254c 7835cc3 2c82f97 3e755ce c84ab13` | `git log --first-parent` at HEAD `606b1c1` (committer 2026-12-14T16:29:23-05:00 = 21:29:23Z), measured this run, tier C |
| E4 | The adjacent wave-27 pass: 8 landings 18:13:21-34Z (13 s span), seats git46,24,26,11,49,32,43,20; commits `ef1298b 39d7250 b751c51 425f620 981e4d9 2b3f437 97e3067 e572c23` | same `git log --first-parent`, measured this run, tier C |
| E5 | Filed decodes (tier D) for all 16 wave-28 rows reproduce the landed sibling's published proxy ages (15/16 printed stamps identical; git31's own row `t_261214132047922b22` prints 12:20:47Z there while its own 18523 s proxy age and this run's decode both give 13:20:47Z - a typo in the sibling's Filed column, flagged, not propagated) | decode vs `studies/git31-verdict-cluster-timing-wave28-1214.md` table, cross-checked 2026-12-14 |
| E6 | All 16 filed stamps precede the wave-27 pass's last commit (18:13:34Z); the wave-27 pass emptied 8 different seats, so every wave-28 row skipped the wave-27 sweep | E3 x E4, derived this run |
| E7 | No commit from any of the eight seats between the wave-28 pass end (18:29:30Z) and HEAD (`606b1c1`, 21:29:23Z), while 49 further row commits and 3 non-row commits landed in that window - the eight seats were empty at the probe and stayed empty to this freeze | `git log HEAD --first-parent` seat scan, measured this run, tier C |
| E8 | The engine's refill heartbeat ran between the passes: `Feed: 2 planned briefs filed as board rows, 0 dropped` at 18:39:35Z (tier C), 4.08 min before this row's filing | `git log --all --grep=Feed`, measured this run |

## Method

Row sets (all times UTC, recomputed this run):

- **Wave-28 emptying cohort (primary, n=16):** the 16 landings in 18:28:38-29:30Z, one per seat - exactly the brief's context pass; positions 4, 6, 7, 11, 12, 13, 15, 16 are the eight seats this fill refills (E3; the sibling's seat table is cited, not re-derived).
- **Wave-27 comparator (n=8):** the 8 landings in 18:13:21-34Z, measured this run (E4). No claim-age sibling owns it, so it is measured here the same way.
- **Comparator waves (cited, not re-measured):** wave-6 (n=13, probe 11:17Z), wave-7 (n=15), wave-8 (n=8), wave-12 (n=10) - distributions and per-row legs quoted from their own studies (`studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14; `studies/git18-seat-claim-age-distribution-wave12-1214.md`, 2026-12-14).
- **Live pool at the probe (tier B):** the claimed20 seats. Their per-row claim instants and row ids are NIC (E1), so their ages are bracketed, never tabulated.

**Time fields.** Filed (tier D): row-id first-12-digits decode, YYMMDDHHMMSS UTC. Resolution instant (tier C): the commit's committer time (offsets -05:00 converted to UTC). Probe instant (tier D): this row's filing, 18:43:40Z; the fill's sibling rows filed 18:43:34-40Z+ (two known), so probe-age values carry a <= 6 s (0.1 min) ambiguity that moves no band. **Resolution age** = commit - filed, in minutes - the measured upper bound on the age at which the seat's claim resolved (it also bounds claim->commit). **Age at probe** = probe - filed - the same bound read at the probe instant. **Skipped passes** = the number of the day's passes (row commits clustered at gap >120 s, 335 board-row commits at this HEAD) whose start is at or after the row's filing and before its resolution commit.

**Bands** (keyed to the board's own constants, no new cap): Band 0: <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-minute READY-wait default, `superleader/fleet_waiting.py:78`); Band 2: 60-120 min; Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed after the previous pass's last commit (never exposed to a sweep); **carried** = filed at or before it (skipped at least one sweep).

**Censor:** the 16 cohort rows all resolved inside the studied window; the live claimed20's ages are right-censored at the probe (per-row NIC, bracket only); blocked13 rows are censored from the age distribution entirely (HELP seats, study only).

## Results

### Wave-28 cohort: ages at which claims resolved (n=16, resolution ages = commit - filed, tier C/D)

| # | Seat | Row id | Filed (D) | Commit (C) | sha | Resolution age (min) | Age at probe (min) | Skipped passes | Cohort |
|---:|---|---|---|---|---|---:|---:|---:|---|
| 1 | git16 | t_2612141658011777b0 | 16:58:01 | 18:29:24 | `2c82f97` | **91.38** | 105.65 | 4 | carried |
| 2 | git15 | t_2612141635468ee333 | 16:35:46 | 18:29:06 | `edd74de` | **113.33** | 127.90 | 5 | carried |
| 3 | git12 | t_261214162555c49ada | 16:25:55 | 18:28:48 | `fcf0b93` | **122.88** | 137.75 | 6 | carried |
| 4 | git25 | t_261214162600f57636 | 16:26:00 | 18:29:11 | `4f5bc34` | **123.18** | 137.67 | 6 | carried |
| 5 | git21 | t_26121415505090ad03 | 15:50:50 | 18:28:43 | `9d63638` | **157.88** | 172.83 | 7 | carried |
| 6 | git35 | t_26121414223901a1cf | 14:22:39 | 18:28:59 | `beb2b85` | **246.33** | 261.02 | 11 | carried |
| 7 | git48 | t_261214142244e54f2e | 14:22:44 | 18:29:13 | `6c2254c` | **246.48** | 260.93 | 11 | carried |
| 8 | git40 | t_261214141100335d2d | 14:11:00 | 18:28:53 | `ecca11e` | **257.88** | 272.67 | 12 | carried |
| 9 | git39 | t_261214141059608313 | 14:10:59 | 18:29:27 | `3e755ce` | **258.47** | 272.68 | 12 | carried |
| 10 | git4 | t_26121413403512e445 | 13:40:35 | 18:28:41 | `74b0814` | **288.10** | 303.08 | 14 | carried |
| 11 | git31 | t_261214132047922b22 | 13:20:47 | 18:29:30 | `c84ab13` | **308.72** | 322.88 | 15 | carried |
| 12 | git37 | t_2612141311176c78d6 | 13:11:17 | 18:28:46 | `7786e4f` | **317.48** | 332.38 | 16 | carried |
| 13 | git2 | t_2612141222537eb7cb | 12:22:53 | 18:28:38 | `51fb1f8` | **365.75** | 380.78 | 18 | carried |
| 14 | git50 | t_261214121402f077e5 | 12:14:02 | 18:29:15 | `7835cc3` | **375.22** | 389.63 | 19 | carried |
| 15 | git17 | t_261214121345d41c53 | 12:13:45 | 18:29:03 | `8785635` | **375.30** | 389.92 | 19 | carried |
| 16 | git8 | t_2612141213382acc93 | 12:13:38 | 18:29:08 | `d0e3856` | **375.50** | 390.03 | 19 | carried |

Cohort statistics (tier M, this run): resolution age median **258.18** min, mean 251.49, range **91.38-375.50** min (**4.11x** max/min); age at probe median **272.68** min, range 105.65-390.03. Skipped passes: min 4, median 12, max 19. Fresh share **0/16 (0%)**; carried **16/16 (100%)**. Filed spread 4:44:23 (12:13:38Z-16:58:01Z, matching the sibling's measurement, E5). All 16 claims - 91-minute-old and 375-minute-old - resolved inside one 52 s commit burst (18:28:38-29:30Z, E3; the burst card itself is the sibling's, cited).

### Wave-27 comparator, measured this run the same way (n=8)

| Seat | Row id | Filed (D) | Commit (C) | Resolution age (min) | Age at probe (min) | Skipped passes |
|---|---|---|---|---:|---:|---:|
| git20 | t_26121416354964cd14 | 16:35:49 | 18:13:34 | **97.75** | 127.85 | 4 |
| git26 | t_2612141540377b13bb | 15:40:37 | 18:13:24 | **152.78** | 183.05 | 7 |
| git43 | t_261214144037d55930 | 14:40:37 | 18:13:32 | **212.92** | 243.05 | 9 |
| git11 | t_2612141422306a73d6 | 14:22:30 | 18:13:26 | **230.93** | 261.17 | 10 |
| git32 | t_26121413403841392c | 13:40:38 | 18:13:30 | **272.87** | 303.03 | 13 |
| git49 | t_261214131120813b49 | 13:11:20 | 18:13:29 | **302.15** | 332.33 | 15 |
| git46 | t_2612141214002419f6 | 12:14:00 | 18:13:21 | **359.35** | 389.67 | 17 |
| git24 | t_2612141213522ba007 | 12:13:52 | 18:13:22 | **359.50** | 389.80 | 18 |

Median **251.90** min, mean 248.53, range 97.75-359.50; fresh **0/8**, carried 8/8; skipped passes 4-18 (median 11.5). The adjacent sweep shows the same all-carried afternoon shape one sweep earlier.

### Claim-age distribution, wave-28 beside the record (bands = resolution age in minutes)

| Wave | Probe / pass (UTC) | n | Median (min) | Range (min) | <=20 | 20-60 | 60-120 | 120-180 | >180 | Fresh share | Source |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|
| Wave-6 | 11:17Z | 13 | 143.68 | 43.37-172.95 | 0/13 | 5/13 | 0/13 | 8/13 | 0/13 | 5/13 (38.5%) | cited, `git15` wave-30 study |
| Wave-7 | ~12:01Z | 15 | 113.23 | 23.27-214.53 | 0/15 | 8/15 | 0/15 | 0/15 | 7/15 | 8/15 (53%) | cited, `git15` wave-30 study |
| Wave-8 | 12:16:44Z | 8 | 129.22 | 23.80-203.53 | 0/8 | 3/8 | 0/8 | 4/8 | 1/8 | 3/8 (37.5%) | cited, `git18` wave-8 study |
| Wave-12 | 13:16:37Z | 10 | 52.34 (measured from its table) | 12.33-221.18 | 0/10 | 4/10 | 2/10 | 0/10 | 1/10 | 4/10 (40%) | cited, `git18` wave-12 study (legs 12.33-12.78 fresh, 52.03-221.18 carried) |
| Wave-27 | pass 18:13:21Z | 8 | **251.90** | 97.75-359.50 | 0/8 | 0/8 | 1/8 | 1/8 | 6/8 (75%) | 0/8 | **measured this run** |
| Wave-28 | pass 18:28:38Z | 16 | **258.18** | 91.38-375.50 | 0/16 | 0/16 | 2/16 (12.5%) | 3/16 | 11/16 (68.8%) | 0/16 | **measured this run** |

Three movements are visible that no prior claim-age file carries: the **fresh band emptied** (0/16 and 0/8 after 37.5-53% in the morning waves), the **median doubled** (258.18 vs 113.23-143.68 published mornings), and the **>180 min share** reached 68.8% (11/16) against 0-47% in the record (0/13, 46.7% wave-7, 12.5% wave-8, 10% wave-12). The resolvable-age record moves 214.53 (wave-7) -> 222.18 (wave-12) -> 359.50 (wave-27) -> **375.50 min** (wave-28, git8, row `t_2612141213382acc93` filed 12:13:38Z).

### The live claimed20 at the probe: a bracket, never a distribution

| Quantity | Value | Tier |
|---|---|---|
| Per-row claim instants for the claimed20 | **NIC** (`notes_of` drops `at`, E1) - unscanned, never imputed | NIC |
| Youngest row measurable at the probe | 4.08 min (the Feed's 2 rows filed 18:39:35Z, E8) | C/D |
| Refill leg, pass end -> this row filed | 14.17 min (18:29:30Z -> 18:43:40Z) | C/D |
| Oldest measured resolvable bound | 375.50 min (wave-28, git8) | C/D |
| Right edge of the live pool | censored: older rows may sit in the claimed20 today than resolved today; unscanned | NIC |
| Probe mix | claimed20 / todo26 / blocked13; doubles 13; zero-open 8; scoped landed >=1786; "verified limit100 at probe" quoted verbatim | B |

So a claim-age distribution at the wave-28 probe reads: [about 4 min, at least 375.5 min], with the per-row spread inside that bracket unscanned. Any claimed20 median would be invented (exam class 4). Comparator for the left edge: leader-batch refills filed 146-384 s after a landing and the feed's own rows median 588 s (`studies/git25-refill-lag-wave-1214.md:110-113`, 2026-12-14) - a fill-filed replacement row (this one, 850 s after the pass end) outranks those bands, stated rather than smoothed over.

## Findings

**F1. Claim age at a probe is bracketed, not readable - and wave-28's bracket is the widest yet.** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read this run), so every age here is filed-based. The wave-28 bracket: youngest measurable rows ~4.1 min (Feed, E8), oldest resolvable bound 375.50 min. The claimed20's per-row ages inside that bracket are unscanned; the emptiest honest statement is the bracket, not a median.

**F2. Wave-28's emptying cohort is all-carried - the first 0-fresh cohort in this facet's record.** 16/16 rows were filed before the previous pass's last commit (18:13:34Z) and skipped it (E6); each skipped a median of 12 observed passes (4-19). Morning waves ran 37.5-53% fresh. A lead who prices "claims resolve fresh in 20-55 min" is pricing a morning law at an afternoon probe.

**F3. The distribution tracks the day's backlog, not the seats.** Resolution median 258.18 min (wave-28) beside 251.90 min (wave-27, measured this run) against 113.23-143.68 min published mornings; >180 min share 68.8% and 75% against 0-47%; filed spread 4:44:23 with the oldest rows waiting 6 h 15 min for the drain pass. Sixteen different seats resolved at 91-375 min inside one 52 s burst - the age is the filing cohort's, the release is the sweep's (the same law as `studies/git18-seat-claim-age-distribution-wave12-1214.md` F3/F4, 2026-12-14), and in the afternoon the backlog makes every leg long.

**F4. The morning's empty-middle shape does not hold in the afternoon - report the breach, do not reword the law.** Bands 60-120 min hold 2/16 (git16 91.38, git15 113.33) at wave-28 and 1/8 (git20 97.75, measured this run) at wave-27, against 0/13, 0/15, 0/8 published for waves 6/7/8 and 2/10 at wave-12's carried legs. Both afternoon breaches are one-claim rows that skipped 4-5 passes; the fresh band (<= 60 min) is empty instead (0/16, 0/8). The broken part is the fresh leg, not the middle alone.

**F5. Resolution stays sweep-locked, so age is not a stall signal.** Every cohort claim - 91.38 to 375.50 min old - resolved inside its pass's burst; the pass cadence into wave-28 was 917 s start-to-start / 904 s idle, inside the day's median band (the sibling's card, cited). No age threshold fired and none is needed: the actionable signal remains a missed sweep, not a number of minutes.

**F6. The hub clock is NIC for wave-28, so age math runs on commits only.** This brief relays no wave-28 hub window (the first in this facet's family without one) and `notes_of` drops `at`, so no hub-landed instant is quoted as a resolution instant. Dated brackets bound any conversion: [138,205] s (wave-12), [136,212] s (wave-8), 139-181 s (wave-5) - at 20-minute bands, immaterial; at audit resolution, the difference between quoting a landing and quoting a commit.

## Ranked recipe: reading the claimed pool at an afternoon probe (first = do first)

Weights, the family's (`studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14): latency saved 0.30, risk 0.25, measurability 0.25, board load 0.20. Scores 1-5.

| Rank | Rule | Deciding numbers | La | Ri | Me | Lo | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and chase the carried band first (>= 120 min), but reap a claim only after its cohort misses a sweep - never on an age threshold.** Deciding numbers: 11/16 wave-28 claims resolved above 180 min and 16/16 above 60; the oldest resolvable bound was 375.50 min inside one 52 s burst; a fixed cap would have reaped 16/16 mid-flight. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the three pools on separate rules: claimed20 -> age-band chase (rule 1); todo26 -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`) with no claim to age; blocked13 -> HELP escape, study only, censored from the age distribution.** | Probe claimed20/todo26/blocked13 (tier B); claimed20 bracket [4.08, >= 375.50] min, per-row NIC. | 4 | 5 | 5 | 5 | **4.70** |
| 3 | **Read the age distribution as the backlog's clock: an afternoon probe is all-carried with a 250-375 min tail, so budget from the day's backlog, not from the morning bands.** Deciding numbers: wave-28 median 258.18 / wave-27 251.90 min vs published mornings 113.23-143.68; fresh 0/16 and 0/8 vs 37.5-53%; >180 share 68.8% / 75% vs 0-47%. | 5 | 5 | 5 | 3 | **4.60** |
| 4 | **Convert hub readings to commit instants before any age math and mark hub NIC when no window is relayed; never quote a hub landing as a resolution instant or borrow another wave's window.** | No wave-28 window in this brief; dated brackets [138,205] s wave-12, [136,212] s wave-8, 139-181 s wave-5. | 3 | 4 | 5 | 4 | **3.95** |
| 5 | **On doubled seats, read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** | 13 doubled seats at the probe (tier B); a doubled seat's second-row status is unscanned. | 3 | 5 | 4 | 4 | **3.95** |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S, or a carried constant from a morning wave).** | Every wave-28 claim resolved at >= 91.38 min inside its sweep; IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; a cap is a new rule the brief did not ask for (exam class 11). | 1 | 3 | 5 | 4 | **3.10** |
| 7 (REJECTED) | **Quote a claimed20 age distribution or per-row claim ages.** | Claim instants NIC (E1); a point claim age would be invented (exam class 4). | 1 | 1 | 1 | 1 | **1.00** |

Winner: rule 1, with rules 2-3 as its mandatory companions - the banding is printable from filed stamps and commit times alone, rule 2 keeps the three pools on separate rules, and rule 3 keeps the morning bands out of an afternoon probe. Rules 6-7 are rejected on this cohort's own numbers.

**Measurable check for the winner (DONE WHEN for its follow-up row):** at the next afternoon probe, (a) still 0 claims resolve in the fresh band (<= 60 min) while the backlog stands, (b) every carried claim (bound >= 120 min) resolves inside its cohort's next sweep, and (c) no claim is reaped on an age threshold. **Falsifier:** the winner is refuted if a carried claim sits unresolved after its cohort's next sweep plus one sweep interval, or if the fresh band returns while the claimed20 still holds carried rows. Rescore before the next wave; do not re-word the prediction to fit.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14); no board export, no JSONL (`.superleader/` gitignored); `superleader/status.py:22-23` defines `claimed_at` but no clone row carries it. Every age in this file is filed-based: resolution age = commit - filed and probe age = probe - filed, both upper bounds on claim age. The claimed20's per-row ages, claim->commit legs, and SEEN/READY instants are unscanned. A 375-minute-old row may have been claimed for 20 minutes; this file never says otherwise.
- **L2. The probe instant is this row's filing (18:43:40Z, tier D);** the fill's sibling rows filed 18:43:34-40Z+ (two decodes known). Probe-age values carry a <= 6 s (0.1 min) ambiguity; no band moves.
- **L3. No wave-28 hub window is relayed** (this brief, tier B) and `notes_of` drops `at`, so per-row hub seconds, the window width and per-row hub order are NIC for 16/16. All hub figures here are dated comparator citations from other waves.
- **L4. The left edge of the live pool is bounded, not measured.** The Feed's two rows (18:39:35Z) are the youngest measurable rows at 4.08 min; their claim status at the probe is unscanned, and the youngest claim may be younger than any measurable row. The refill leg (14.17 min) is this row's own filing, one observation.
- **L5. Cross-wave comparison mixes clocks and is labelled.** Prior waves' published medians (143.68 / 113.23 / 129.22) are age-at-probe medians at their own probes; wave-27's and wave-28's medians here are resolution-age medians measured this run on commits; wave-12's resolution median (52.34) is measured from `studies/git18-seat-claim-age-distribution-wave12-1214.md`'s per-row legs. The wave-12 -> wave-28 jump therefore includes a clock component, not only backlog growth; the wave-27 -> wave-28 pair is apples-to-apples.
- **L6. The sibling's Filed column carries a typo for its own row** (`t_261214132047922b22` prints 12:20:47Z; the decode and its own 18523 s proxy age both give 13:20:47Z). This file uses the decode (E5) and flags the discrepancy rather than propagating it.
- **L7. n=16 and n=8, one clone, one day (2026-12-14), one pass each.** Medians, shares and brackets describe these cohorts; they are not fleet rates. Seat attribution is subject-based (`burst agent gitNN` in the squash subject, 16/16 matched); a seat commit naming neither pattern would be missed.
- **L8. Not duplicated.** The wave-28 pass card, cadence and hub-NIC reading are the landed sibling's (`studies/git31-verdict-cluster-timing-wave28-1214.md`, commit `3dad3f1`, 2026-12-14); verdict ordering is git35's row, claimed->land cycle time git37's and this seat's own wave-15 row, blocked-seat recovery git40's, FIX->LANDED git48's, FIX->READY->LANDED git50's, seat pace git25's - all cited gap-only. The wave-27 comparator (n=8) is measured here because no sibling owns it.
- **L9. The probe mix does not close arithmetically.** claimed20 + todo26 + blocked13 = 59 rows against 50 seats with 8 zero-open and 13 doubles (55 row slots), so some seats hold 3+ rows; the roster is unscanned. "Doubles" is the brief's word and is undefined in-clone; "verified limit100 at probe" is quoted verbatim and not re-derived. blocked13 rows are HELP originals, study only, censored from the age distribution.
- **L10. No code, no keys, no account ids were touched.** One new markdown file only.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class; read 2026-12-14): tool rows within 60 days of 2026-12-14 (after 2026-10-15); method rows within 2 years; proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill8 cycle434, row `t_2612141843406e6f24`): eight seats emptied with "no git landing since BASE", "verified limit100 at probe"; probe claimed20/todo26/blocked13; doubles git1,2,9,10,13,14,16,19,21,24,27,41,42; zero-open git25,31,35,37,39,40,48,50; scoped landed >=1786 | 2026-12-14 | tool (row brief) | Cohort context, probe mix, no-window fact |
| S2 | `git log --first-parent` at HEAD `606b1c1` (committer 2026-12-14T16:29:23-05:00 = 21:29:23Z), measured this run: 335 board-row commits 04:41:41Z-21:29:23Z; the 16 wave-28 landings 18:28:38-29:30Z (E3); the 8 wave-27 landings 18:13:21-34Z (E4); pass clustering at gap >120 s for skipped-pass counts; post-pass seat scan 0/8 (E7) | 2026-12-14 | tool (git measurement) | Every tier-C second, cohort tables, skipped counts |
| S3 | Row-id decode (first 12 digits, YYMMDDHHMMSS UTC) for the 16 wave-28 rows, the 8 wave-27 rows and this row (filed 18:43:40Z) | 2026-12-14 | tool (decode) | All filed instants, probe instant, E5 cross-check |
| S4 | `studies/git31-verdict-cluster-timing-wave28-1214.md` (commits `985c78b` / `3dad3f1`, 2026-12-14): wave-28 pass card (16 landings, 52 s, median gap 3.0 s, idle in 904 s, cadence 917 s, filed spread 4:44:23, hub window NIC), refill leg 844 s, proxy ages cross-checked in E5 | 2026-12-14 | tool (landed sibling study) | Pass card, cadence, hub-NIC, refill comparator |
| S5 | `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14): wave-12 n=10 per-row legs (fresh 12.33-12.78, carried 52.03-221.18), oldest resolvable 222.18 min, [138,205] s bracket | 2026-12-14 | tool (in-tree study) | Wave-12 comparator, bracket, method template |
| S6 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14): pooled wave-6/7/8 distributions (fresh 37.5-53%, empty middle 0/13, 0/15, 0/8, medians 143.68/113.23/129.22), three-pool rule, rejected fixed-cap rule, recipe weights | 2026-12-14 | tool (in-tree study) | Cross-wave comparison, weights, rejections |
| S7 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14): wave-8 n=8, probe 12:16:44Z, [136,212] s bracket | 2026-12-14 | tool (in-tree study) | Wave-8 comparator, bracket |
| S8 | `studies/git46-wave5-seat-latency-1214.md` (2026-12-14): commit->LANDED bracket 139-181 s | 2026-12-14 | tool (in-tree study) | Bracket citation |
| S9 | `studies/git25-refill-lag-wave-1214.md:110-113` (2026-12-14): leader recent-batch refill lag 259 s (146-384 s), feed-soon median 588 s, commit->hub 465-698 s | 2026-12-14 | tool (in-tree study) | Left-edge comparator for the live pool |
| S10 | `burst/supervisor.py:32-38` and `:102-106` (read 2026-12-14): IDLE_S = 20 min, NAP_S = 60 s, AGENT_S = 3600 s, CLAIM_STATUS = ('todo','open'); `notes_of` returns by/note and drops the event `at` | 2026-12-14 | tool (in-tree code) | Band edges, claimable vocabulary, the NIC proof |
| S11 | `superleader/status.py:22-23` (read 2026-12-14): `_TIME_KEYS` includes `claimed_at` - defined, absent in every clone row | 2026-12-14 | tool (in-tree code) | Claim-age field vocabulary |
| S12 | `tools/study_freshness_check.py` (read 2026-12-14): 60-day / 2-year age classes; `tools/test_study_door.py` absent (`ls tools/` this run) | 2026-12-14 | tool | Dated-source discipline, form note |

In-threshold tally: S1-S12 = 12 dated sources, all 2026-12-14 (tool rows within the 60-day class; method rows within the 2-year class at reference date 2026-12-14). Proven math flagged and excluded from the count: elapsed-time subtraction between the stated bounds; ordinary median/mean of the stated per-row table; min-max ratio; band counts over the stated edges; skipped-pass count of pass starts between two stated instants; row-id first-12-digit decode.

## CHECK

Brief CHECK: `test -f studies/git39-seat-claim-age-distribution-wave28-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-seat-claim-age-distribution-wave28-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git39-seat-claim-age-distribution-wave28-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` - pass count recorded by the checker run and carried on this row's RESULT line.

Scope: `git status --porcelain` shows only `studies/git39-seat-claim-age-distribution-wave28-1214.md` added; the pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is never staged, and is never committed.

## FILES

studies/git39-seat-claim-age-distribution-wave28-1214.md (new, this file only)