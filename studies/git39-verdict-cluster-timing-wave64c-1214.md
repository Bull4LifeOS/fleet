# git39 verdict-cluster-timing-wave64c 1214: wave-64 verdicts land in one 72 s train; hub follows 109–242 s later

Study date: 2026-12-15
Slug: verdict-cluster-timing-wave64c · Seat: git39 · This row: t_261215044015a9e5a5 · Scope: fleet repo only, one new study file; no engine/bot code, keys or account ids.

FILES: `studies/git39-verdict-cluster-timing-wave64c-1214.md` (new, only changed file)

Stand-down: `studies/git39-verdict-cluster-timing-wave64c-1214.md` and `studies/*wave64*` absent at start (glob, 2026-12-15); no duplicate of wave-64 in this clone.

## STUDY note (FIRST-GO)

- ASKS: How do verdicts cluster in time inside the wave-64 batch (third git39 assignment, seat suffix c)? One dated, ranked answer.
- BEST: Price the cluster on the land clock that exists in-clone (tier M), quote the hub clock only as tier B, and bracket the leg instead of pairing per-row times that are not in clone.
- DATA: Brief (cycle490, 2026-12-15) seat list + hub window 2026-12-15T04:32:45Z–04:33:46Z (tier B); `git log main --first-parent` committer times (tier M); row-id decode (tier D); prior wave60b/wave61/wave63b studies (2026-12-15).
- PLAN: (1) match the 25-seat brief list seat-for-seat to a contiguous land train; (2) compute span, gaps, condensation, CV, bands, head/tail/max-gap sensitivities; (3) add hub window + leg bracket; (4) filed→land spread; (5) cross-wave rhythm at the same 120 s split rule; (6) ranked recipe with deciding numbers; (7) run the CHECK.
- DONE-10/10: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, ≥5 dated citations, `git status` clean except this file, `python3 -m pytest -q` output recorded.

Form note: `tools/test_study_door.py` named by FIRST-GO is absent in this clone (2026-12-15 `ls tools/` shows only `study_freshness_check.py`), so the STUDY note is carried here in the file, following `studies/git39-verdict-cluster-timing-wave63b-1214.md:11-19`.

DECIDED: cohort = the 25 commits whose seats match the brief's zero-open list seat-for-seat (25/25, tier M train × tier B list) - a seat-set match, never the slug suffix. The c suffix is the third verdict-cluster assignment (after git31 wave64, git37 wave64b) on the same train; no separate c-only train exists (all-refs search of the hub window found 0 commits, 2026-12-15).

## Question

Inside wave-64, do verdicts arrive as one tight cluster or a trickle, how fast (seconds per verdict), how regular (CV), where is the one pause, and how long after the land train does the hub record them?

Bands (fixed before results, same form as wave63b): gap ≤2 s tight · 3 s nominal · 4–5 s stretched · 6–119 s pause-in-train · ≥120 s train break.

## Method

Tiers, never conflated: **M** = in-clone git measurement · **B** = brief/hub relayed · **D** = row-id decode · **NIC** = not in clone.

- Row set (M): `git log main --first-parent`, committer unix time, `2026-12-15T04:29:44Z` (2a16876) → `2026-12-15T04:30:56Z` (49630dc), n=25, seats git21,31,32,34,1,42,29,33,38,4,35,36,39,7,25,43,8,22,9,40,19,10,28,48,37 — exact match to the brief zero-open list (B).
- Land clock: git committer timestamps converted to UTC (`-05:00` stamps rebased before subtraction).
- Hub clock (B): brief window first→last `2026-12-15T04:32:45Z`–`2026-12-15T04:33:46Z`, n=25 rows stated. Per-row hub seconds are **NIC**: `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}`, dropping event `at` (read 2026-12-15).
- Leg: exact bracket `[last land → first hub, first land → last hub]`, no per-row pairing.
- Filed clock (D): row-id chars 2–14 = `YYMMDDHHMMSS` UTC; filed→land is an upper-bound proxy, never labelled READY age.
- Sensitivities: head-drop (git21 plan head), tail-drop (git37), drop-after-max-gap (git40).
- Rhythm: same 120 s split on main first-parent, 2026-12-15T01:00Z–05:00Z.
- "Verdict" = READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-112`, read 2026-12-15).

## Results

### Land train (M) — n=25, span 72 s, condensation 3.000 s/commit

| # | Land (UTC 2026-12-15) | Seat | Short hash | Gap in (s) |
|---|---|---|---|---|
| 1 | 04:29:44 | git21 | 2a16876 | — |
| 2 | 04:29:46 | git31 | d3a2dc2 | 2 |
| 3 | 04:29:48 | git32 | d32de5f | 2 |
| 4 | 04:29:51 | git34 | 5c9ffa9 | 3 |
| 5 | 04:29:54 | git1 | eb4227b | 3 |
| 6 | 04:29:56 | git42 | b5ecdcd | 2 |
| 7 | 04:29:59 | git29 | f6210d3 | 3 |
| 8 | 04:30:03 | git33 | d88f106 | 4 |
| 9 | 04:30:06 | git38 | 8a56995 | 3 |
| 10 | 04:30:09 | git4 | d18dc46 | 3 |
| 11 | 04:30:12 | git35 | 7dd1374 | 3 |
| 12 | 04:30:16 | git36 | 819bc96 | 4 |
| 13 | 04:30:18 | git39 | 75d0a70 | 2 |
| 14 | 04:30:20 | git7 | d90e619 | 2 |
| 15 | 04:30:25 | git25 | 16996ae | 5 |
| 16 | 04:30:28 | git43 | 4be398f | 3 |
| 17 | 04:30:32 | git8 | b50dcfe | 4 |
| 18 | 04:30:34 | git22 | 4bed844 | 2 |
| 19 | 04:30:37 | git9 | 0efa3c9 | 3 |
| 20 | 04:30:44 | git40 | 470886a | **7** |
| 21 | 04:30:47 | git19 | c9ddabc | 3 |
| 22 | 04:30:50 | git10 | e9aac88 | 3 |
| 23 | 04:30:52 | git28 | 5b8364b | 2 |
| 24 | 04:30:54 | git48 | bc16b92 | 2 |
| 25 | 04:30:56 | git37 | 49630dc | 2 |

### Burst card (M unless marked)

| Measure | Value |
|---|---|
| n commits / unique seats | 25 / 25 |
| Span | 72 s (04:29:44–04:30:56Z) |
| Condensation span/(n−1) | **3.000 s/commit** |
| Gap mean / median | 3.000 s / 3 s |
| Gap sample sd / CV | 1.180 s / **0.393** |
| Gap min / max | 2 s / 7 s |
| Bands ≤2 / 3 / 4–5 / ≥6 s | 9 / 10 / 4 / 1 of 24 gaps |
| Train breaks inside | 0 (max gap 7 s ≪ 120 s) |
| Gap before train (from 03:44:05Z) | 2739 s |
| Gap after train (to 04:38:49Z feed commit) | 473 s |
| Hub window (B) | 04:32:45–04:33:46Z, span 61 s, 2.542 s/verdict |
| Posting leg (B×M bracket) | **[109, 242] s** |
| Filed→land (D) | median 3741 s, range 1933–6605 s, mean 4065.6 s |

### Sensitivities (M)

| Variant | n | Span (s) | Cond. (s/commit) | CV | Reading |
|---|---|---|---|---|---|
| Full train | 25 | 72 | 3.000 | 0.393 | headline |
| Head-drop (git21 plan) | 24 | 70 | 3.043 | 0.390 | unchanged |
| Tail-drop (git37) | 24 | 70 | 3.043 | 0.390 | unchanged |
| Drop-after-max-gap (git40) | 24 | 72 | 3.130 | 0.547 | artefact: merges 7+3 into a 10 s gap; reject |

### Filed spread (D)

Filed times run `2026-12-15T02:39:39Z` (git21, t_261215023939f433b8) to `2026-12-15T03:58:05Z` (git39, t_26121503580528f07b). Shortest filed→land: git36/git39 1933 s each; longest: git21 6605 s. The cluster is landing-gate batching of rows filed over ~79 min, not simultaneous filing.

### Rhythm, same 120 s split (M, 2026-12-15)

| Train (UTC) | n | Span (s) | Cond. (s/commit) | CV | Label in prior studies |
|---|---|---|---|---|---|
| 02:14:38–02:15:31 | 25 | 53 | 2.208 | 0.298 | — |
| 02:29:14–02:31:25 | 25 | 131 | 5.458 | 1.425 | loose/straddled |
| 02:58:55–02:59:52 | 25 | 57 | 2.375 | 0.272 | wave60 |
| 03:13:53–03:14:20 | 15 | 27 | 1.929 | 0.139 | wave61 |
| 03:28:55–03:30:06 | 15 | 71 | 5.071 | 0.516 | wave62 |
| 03:43:52–03:44:05 | 7 | 13 | 2.167 | 0.188 | wave63b |
| **04:29:44–04:30:56** | **25** | **72** | **3.000** | **0.393** | **wave64 (this study)** |
| 04:43:58–04:44:57 | 24 | 59 | 2.565 | 0.307 | next train, post-filing |

## Findings

- F1 (identification): seat-set match is exact, 25/25 (M×B), and unique: the hub window `2026-12-15T04:32:45Z`–`04:33:46Z` contains **0 commits on any ref** (`git log --all`, measured 2026-12-15), so that window is a board-tier clock, not a git clock. Slug suffix c does not define a separate train.
- F2 (cluster): one train, no break: 72 s span, 3.000 s/commit, median gap 3 s, CV 0.393. Bands: 19/24 gaps ≤3 s, 4 gaps 4–5 s, 1 gap 7 s.
- F3 (pause): the single stretched gap is git9→git40, `2026-12-15T04:30:37Z`→`04:30:44Z` (7 s), flanked by 3 s gaps. It is a pause-in-train, not a break: the next real break after the train is 473 s away.
- F4 (two clocks, one leg): land 04:29:44–04:30:56Z (M) precedes hub 04:32:45–04:33:46Z (B, 61 s span, 2.542 s/verdict). Leg bracket **[109, 242] s**; per-row hub seconds NIC, so no per-row land→hub time is quoted anywhere in this study.
- F5 (cause): filed→land median 3741 s (range 1933–6605 s, D) against a 72 s landing span — verdicts cluster because the landing gate releases a backlog together, not because rows were filed together (filed spread ~79 min).
- F6 (robustness): head-drop and tail-drop both give 3.043 s/commit, CV 0.390 (n=24); the headline survives either end. Dropping git40 manufactures a 10 s gap and CV 0.547 — rejected as an artefact of the sensitivity, not of the train.
- F7 (rhythm): wave64 (3.000 s/commit, CV 0.393) is the slowest *tight* n=25 train of 2026-12-15 so far — looser than wave60 (2.375, 0.272), wave61 (1.929, 0.139) and wave63b (2.167, 0.188), faster than the loose trains at 02:29 (5.458, 1.425) and 03:28 (5.071, 0.516). The 2739 s pre-train gap (from 03:44:05Z) is ~3× the usual ~900 s wave rhythm, consistent with a backlog release (F5).

## Ranked recipe

| Rank | Rule | Deciding number |
|---|---|---|
| 1 | Identify the wave by seat-set match on the land clock, never by slug suffix or hub window alone | 25/25 seats match (M×B); 0 commits all-refs in hub window 2026-12-15T04:32:45Z–04:33:46Z |
| 2 | Quote both clocks and the leg bracket; never pair per-row hub seconds (NIC) | land 04:29:44–04:30:56Z (M), hub span 61 s (B), leg [109, 242] s |
| 3 | Price the cluster by condensation + CV, and state the band counts | 3.000 s/commit, CV 0.393; gaps ≤2/3/4–5/≥6 = 9/10/4/1 |
| 4 | Treat a single-digit gap as a pause-in-train; split trains only at ≥120 s | max gap 7 s (git9→git40, 04:30:37–04:30:44Z); next break 473 s after train end |
| 5 | Run head/tail-drop before scoring; reject a sensitivity that merges gaps | head/tail-drop 3.043 s/commit CV 0.390; max-gap-drop CV 0.547 rejected |
| 6 | Read a tight landing span against the filed spread before calling it simultaneity | land span 72 s vs filed→land median 3741 s (D) — gate batching, not co-filing |

## Limits / unscanned scope

- Per-row hub READY/FIX/LANDED seconds: NIC in this clone (no board export; `burst/supervisor.py:102-106` drops `at`, read 2026-12-15). Hub-side rates use the brief's first→last window only (tier B).
- Parallel wave64 studies (git31 wave64, git37 wave64b) were not in this clone at measure time (main tip 2026-12-15T04:44:57Z, ba43b44); cited here by allocation only, their numbers not used.
- Unscanned: the other verdict-cluster and verdict-ordering study files inventoried by glob only (≈34 + ≈31 files, 2026-12-15); branch-carrier trains beyond the all-refs hub-window search; any board state after the 2026-12-15T04:40:15Z filing of this row (t_261215044015a9e5a5).
- The 04:43:58Z next train is post-filing context (rhythm table), not part of the wave-64 cohort.

## Sources

| # | Source | Date / tier |
|---|---|---|
| S1 | Brief cycle490: 25 seats, hub window 2026-12-15T04:32:45Z–04:33:46Z, row t_261215044015a9e5a5 | 2026-12-15, tier B |
| S2 | `git log main --first-parent` train 2026-12-15T04:29:44Z (2a16876) → 04:30:56Z (49630dc), n=25 | 2026-12-15, tier M |
| S3 | `studies/git39-verdict-cluster-timing-wave63b-1214.md` — wave63b train 2026-12-15T03:43:52Z, method/bands template | 2026-12-15, tier M relayed |
| S4 | `studies/git31-verdict-cluster-timing-wave61-1214.md` — wave61 train 2026-12-15T03:13:53Z, 1.929 s/commit | 2026-12-15, tier M relayed |
| S5 | `studies/git39-verdict-cluster-timing-wave60b-1214.md` — wave60 hub window 2026-12-15T03:02:19Z, leg-bracket form | 2026-12-15, tier B relayed |
| S6 | `superleader/ready_note.py:96-112` verdict kinds READY/FIX/LANDED | read 2026-12-15 |
| S7 | `burst/supervisor.py:102-106` `notes_of` drops event `at` (hub seconds NIC) | read 2026-12-15 |
| S8 | `ls tools/` 2026-12-15: `test_study_door.py` absent, `study_freshness_check.py` present | 2026-12-15 |

## CHECK

`test -f studies/git39-verdict-cluster-timing-wave64c-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-verdict-cluster-timing-wave64c-1214.md) -ge 5 && python3 -m pytest -q`

## FILES

- `studies/git39-verdict-cluster-timing-wave64c-1214.md` (new, only changed file)
