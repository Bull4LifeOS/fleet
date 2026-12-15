# SL-GOAL study: git41 seat wave-42 pace — routing-out emptiness priced as censored, not as a stall (fill2 cycle457)

Study date: 2026-12-15 (freeze HEAD committer 2026-12-15T00:29:08Z; this row filed 2026-12-14, slug suffix 1214)
Seat: git41 · Row: t_2612142241469b245b · Slug: `git41-seat-wave42-pace-1214` · Cycle457 fill2; allocation git41 seat-wave42-pace (sibling allocation git46 fix-to-landed-wave42, not this file) · Filed (tier D row-id decode): 2026-12-14T22:41:46Z

Scope: git41's seat pace around wave-42 at this row's probe (tier B brief: git claimed43 todo5 blocked15; zero-open git41,46; scoped landed >=1848; seats emptied by routing-out/lease-expiry with no git landing since BASE — attribution and BASE stamp are tier B/NIC in-clone, see Results §4), git41's updated era census at this freeze (40 landings), the 2026-12-14T22:28:35-38Z two-seat landing bracket (git41 + git46, 3 s) immediately before this row's filing, and the censored seat clock that runs from git41's last landing to freeze. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git41-seat-wave42-pace-1214.md (new; this file only)

Stand-down (measured before this write): `studies/git41-seat-wave42-pace-1214.md` absent in this worktree; `wave42` / `wave-42` / `seat-wave42` = 0 hits in `git log --all` subjects; no study for git41 wave-42 exists (closest same-seat templates: `studies/git41-seat-wave39-pace-1214.md`, 2026-12-14, and the censored-bracket form of `studies/git44-seat-wave46-pace-1214.md`, 2026-12-14). The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One dated-source study answering, for git41's seat: (a) what was the seat's pace around wave-42 — era pace re-measured at this freeze, the bracket around this row's filing, and how long the seat had actually been empty; (b) what the brief's routing-out/lease-expiry emptiness shows when read against git (is there a wave-42 landing, a landing under another seat, or a BASE stamp in-clone?); and (c) which single ranked rule decides when a routing-out-emptied seat needs intervention. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. No engine/bot code, keys, or account ids.
- **BEST:** Extend, do not rebuild. The three-clock separation (row clock / seat clock / wave clock, never pooled) and the decomposition seat-return = row clock + refill lag are owned by `studies/git41-seat-wave39-pace-1214.md` (2026-12-14), `studies/git44-seat-wave46-pace-1214.md` (2026-12-14), and the git44 wave-16/29 pace family (2026-12-14). Reading a brief's routing-out/lease-expiry attribution against git (ownership check, attribution stays tier B when unsupported) is owned by `studies/git25-seat-wave28-pace-1214.md` (2026-12-14); routed-vs-queued deciding numbers by `studies/git19-wave286-routing-tail-1214.md` (2026-12-14). Gap this file fills: git41's era pace re-measured at 40 landings (the 39-landing freeze is superseded), its 22:28:35Z landing priced against this row's 22:41:46Z filing, and wave-42's/routing-out's outcome — which turns out to be censored (0 wave-42 commits in the full object store), priced here as brackets, never as points or zeros.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `9f8ddf0369199a67673fb735de923aef3b78d9b2` (committer 2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z; 2551 first-parent lines, 0 merges), stdlib `datetime`/`statistics` over `git log --first-parent` committer times (tier M) plus an exhaustive `git cat-file --batch-all-objects` scan (3068 commit objects, tier M absence), with `-05:00` git clocks converted to UTC before any subtraction, plus row-id prefix decode (tier D). git41 landed 40 seat-attributed commits 2026-12-06T23:16:41Z -> 2026-12-14T22:28:35Z; the last is the wave-39 study row itself. Hub per-row claim/SEEN/READY/FIX/LANDED times are NOT in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so hub windows/counts are tier B from the brief, bounded against git commits, never pooled. Tier B probe facts (this row's brief): claimed43 todo5 blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git41,46, scoped landed >=1848, blocked15 rows on 14 seats cited not edited. No probe timestamp is stated in the brief (NIC); the filing decode 2026-12-14T22:41:46Z and the git brackets below bound it.
- **PLAN:** (1) stand-down/collision check above; (2) re-measure git41 cohort P at this HEAD (per-day counts, era/Dec-10+/Dec-14 gaps, stall trigger); (3) price the last landing's legs (row clock, refill lag, return gap, decomposition); (4) exhaustive-scan for any git41/wave-42 commit after that landing and for the sibling git46 bracket; (5) read the routing-out attribution against git per the wave-28 method; (6) derive the ranked recipe with deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness tool, and the full suite; (9) commit only this file by explicit path (harness `opencode.json` restored, never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green; freshness exit 0.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds only `study_freshness_check.py`, measured 2026-12-15). The house substitute, per `studies/git41-seat-wave39-pace-1214.md:20` (2026-12-14), is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

At wave-42's probe (tier B brief: claimed43 todo5 blocked15, zero-open git41,46, scoped landed >=1848), git41's seat stands empty under a brief attribution of routing-out/lease-expiry "with no git landing since BASE". What was git41's measured pace around wave-42 (seat clock, row clock, wave/filing clock), what does that attribution show when read against git, and which single ranked rule decides when a routing-out-emptied seat needs intervention?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git this run, tier B = brief/hub-relayed, tier D = row-id decode, tier NIC = not in clone):

- **Pace cohort P (tier M, primary):** all seat-git41 landed commits, n = 40, from 2026-12-06T23:16:41Z (first, `0b3b73a`, row `t_261206230553087992`) to 2026-12-14T22:28:35Z (last, `732d107`, row `t_261214215148e7122e`, the wave-39 pace study). Supersedes the 39-landing freeze of `studies/git41-seat-wave39-pace-1214.md` (2026-12-14; last then 2026-12-14T21:43:55Z).
- **Bracket batch B (tier M):** the only two commits in 2026-12-14T22:28Z: git41 `732d107` 22:28:35Z and sibling git46 `16813e3` 22:28:38Z (row `t_261214182122b87a7e`) — a 3 s, 2-seat landing pair 791 s before this row's filing decode. The two zero-open seats of the brief are exactly these two seats (tier B list, tier M pair).
- **Wave-42 cohort W42 (tier B + tier M absence):** the brief names 2 emptied seats (git41, git46) and this row + the git46 sibling as their replacement studies. Exhaustive scan: 0 commit objects match `wave42`/`wave-42`/`seat-wave42`/`t_2612142241469b245b`; git41's 40 commit objects (of 3068 in the store) end at 22:28:35Z. So W42 has no resolving commit at freeze HEAD `9f8ddf0` (2026-12-15T00:29:08Z): its legs are censored brackets.
- **This row (tier D + M):** `t_2612142241469b245b` filed 2026-12-14T22:41:46Z (decode); unlanded at freeze, so filed->freeze is censored > 6442 s.
- **Time fields:** `filed_at` = row-id prefix decode (tier D); `commit_at` = git committer date in UTC (tier M); hub probe counts = tier B. Seat leg = landing->landing; row leg = filed->commit; refill leg = filed(new row) - previous landing of the same seat. Clocks are bounded against each other, never pooled. A leg with no resolving commit is reported as "> X s (censored)", never as a point and never as 0.
- **Bands:** per-day (UTC); era vs Dec-10+ active window vs Dec-14; stall trigger = 2x Dec-10+ median gap (recomputed each freeze); refill judged against the same-seat decomposition. Every rate states its denominator; n < 5 is a point, never a headline.

## Results

### Cohort P — git41 seat pace at HEAD `9f8ddf0` (tier M)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Total git41 landings | 40 | 40 | seat-git41 commits, 2026-12-06T23:16:41Z -> 2026-12-14T22:28:35Z |
| Per-day counts (Dec 6,8,9,10,11,12,13,14 UTC) | 1, 1, 1, 3, 4, 11, 10, 9 | 8 days | UTC date of each commit; peak day Dec 12 (11) |
| Era inter-landing gaps | median 5542 s (~92.4 min) | 39 | all consecutive landings Dec 6-14 |
| Era min / max gap | 872 s (~14.5 min) / 157064 s (~43.6 h) | 1 / 1 | Dec 14 21:29:23->21:43:55 / Dec 9-10 overnight |
| Dec-10+ inter-landing gaps | median 5364 s (~89.4 min) | 36 gaps / 37 landings | active-window median used for the trigger |
| 2x median gap (stall trigger) | 10728 s (~2h58m48s) | — | 2 x 5364 s; was 10802 s at the 39-landing freeze (2026-12-14) |
| Dec 14 landings | 9 | 9 | 04:44:16, 08:44:14, 10:13:01, 11:58:04, 19:58:29, 20:13:30, 21:29:23, 21:43:55, 22:28:35Z |
| Dec 14 gaps | median 4940 s (~82.3 min) | 8 | 14398, 5327, 6303, 28825, 901, 4553, 872, 2680 s |

### The last landing and this row's filing (tier M + D; the bracket the study turns on)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Last git41 landing (#40) | 2026-12-14T22:28:35Z | 1 | `732d107`, wave-39 pace study, row `t_261214215148e7122e` filed 21:51:48Z |
| Its row clock (filed->commit) | 2207 s (~36m47s) | 1 | 21:51:48Z -> 22:28:35Z (tier D -> tier M) |
| Its refill lag (filed - previous landing) | 473 s (~7m53s) | 1 | previous landing 21:43:55Z (`e8233c3`) -> filed 21:51:48Z |
| Its return gap (previous landing->commit) | 2680 s (~44m40s) | 1 | decomposition: 2207 + 473 = 2680 s, 0 s deviation |
| Sibling landing (git46) | 2026-12-14T22:28:38Z | 1 | `16813e3`, row `t_261214182122b87a7e`; batch B span = 3 s, n = 2 seats |
| This row filed | 2026-12-14T22:41:46Z | 1 | tier D, row `t_2612142241469b245b` |
| Refill to this row (last landing->filed) | 791 s (~13m11s) | 1 | 22:28:35Z -> 22:41:46Z; the seat was refilled in ~13 min |
| Seat clock at freeze (last landing->HEAD) | > 7233 s (censored, 2h00m33s+) | 1 | -> 2026-12-15T00:29:08Z; no git41 commit object exists after 22:28:35Z (exhaustive scan) |
| Seat clock vs stall trigger | 7233 / 10728 = 0.674x — trigger NOT crossed | — | censored lower bound already exceeds 2h but sits at ~2/3 of the trigger |
| This row filed->freeze | > 6442 s (censored, 1h47m22s+) | 1 | unlanded at freeze by construction (this file is its deliverable) |

### Wave-42 and the routing-out attribution, read against git (tier M absence + tier B)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Wave-42 commits in object store | 0 identifiable | 3068 commit objects scanned | `wave42`/`wave-42`/`seat-wave42`/this row id: 0 subject hits in `git log --all`; exhaustive scan agrees |
| git41 commits after 22:28:35Z | 0 | 40 git41 objects total | exhaustive `git cat-file --batch-all-objects` scan; max git41 committer stamp = 22:28:35Z |
| Rows landing under another seat (git41-owned) | NIC — not 0 identifiable | — | commit subjects name landing seat + row together; no owner-vs-landing-seat field exists in-clone (wave-28 method, 2026-12-14) |
| Brief attribution | routing-out/lease-expiry emptied git41,46; "no git landing since BASE" | 2 seats | tier B brief only; BASE stamp NIC in-clone |
| Own-landing tension | both seats landed their own commit 3 s apart, 791 s before this filing | 2 | `732d107` 22:28:35Z + `16813e3` 22:28:38Z (tier M) — "no landing since BASE" can hold only if BASE > 22:28:38Z, which is unscanned |
| Scoped landed watermark | >=1848 (brief) | — | tier B; sits between wave-40 >=1843 (2026-12-14, `studies/git33-fix-landed-recovery-wave40-1214.md:15`) and wave-43 >=1863, "15 new since 22:41:48Z" (2026-12-14, `studies/git4-fix-to-landed-wave43-1214.md:5`) — ordering consistent, never recomputed here |
| Routed outcome precedent (cited, not re-derived) | routed 4/6 = 66.7% landed, clean 3/6 = 50% | 6 routed / 71 git-assigned | `studies/git19-wave286-routing-tail-1214.md` (2026-12-14): git-assigned 0/71 = 0% in window; 1 of 4 landed routed rows (rigel) failed CODEX-VERIFY |

## Findings

F1. **git41's pace did not stall into wave-42; it landed, then was refilled in 13 minutes.** Cohort P is 40 landings (Dec 14: 9, median gap 4940 s); the seat's last landing `732d107` at 22:28:35Z closes a clean decomposition point (2207 + 473 = 2680 s, 0 s deviation), and this replacement row was filed 791 s later. The seat clock at freeze is censored > 7233 s — only 0.674x the recomputed 10728 s stall trigger. Empty-on-paper at probe is not idle-by-measurement.

F2. **Wave-42 has no resolving commit in this clone, so its pace legs are censored, not zero.** 0 of 3068 commit objects name wave-42 or this row; git41's objects end at 22:28:35Z. Row/seat/wave clocks for W42 cannot be quoted as points (the git44 wave-46 form, 2026-12-14). Quoting "0 landings / 0% routing-out success" would convert absence of evidence into a fake rate.

F3. **The routing-out/lease-expiry attribution is tier B and is in tension with git.** Both brief-named zero-open seats landed their own commits 3 s apart at 22:28:35-38Z, 791 s before this filing. If BASE precedes that pair, "no git landing since BASE" is false in-clone; if BASE follows it, the claim is vacuous for pace (the wave-28 trap, `studies/git25-seat-wave28-pace-1214.md`, 2026-12-14: 0/16 rows landed under another seat, attribution unsupported, stays tier B). BASE's stamp is NIC here, so the attribution is neither confirmed nor refuted — it is unscanned, and no rate is hung on it.

F4. **The trigger floor moved again: 10802 s (39 landings, 2026-12-14) -> 10728 s (40 landings, this freeze).** Era median is now 5542 s (n=39 gaps); Dec-10+ median 5364 s (n=36 gaps). A trigger carried as a constant would misjudge this seat by construction; it must be recomputed per freeze before any intervention call.

F5. **Routing-out, where it is evidenced, is a real but verify-risky tool — cited, not priced for wave-42.** Wave-286 precedent (2026-12-14): routed 4/6 = 66.7% landed vs git-assigned 0/71 = 0% in window, clean 3/6 = 50%, with 1 of 4 landed routed rows failing CODEX-VERIFY. That prices other rows/seats; wave-42's own routed outcome is NIC (F2/F3).

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Price a routing-out/lease-expiry-emptied seat as censored on the seat clock, and intervene only when (a) the censored seat clock crosses 2x the recomputed trigger AND (b) the seat holds or is offered an unlanded row. A brief attribution + zero-open label, with the seat clock below trigger and a refill row already filed, is a refill in flight — wait for its commit, never route it.** | Seat clock > 7233 s censored = 0.674x the 10728 s trigger at freeze (10728 - 7233 = 3495 s, ~58m15s of headroom remains before the trigger would cross); replacement filed 791 s after the seat's own last landing; 0 resolving commits, so no outcome exists to credit or blame. |
| 2 | **Read the emptiness attribution against git before acting on it: own-landing bracket first, label second.** | Batch B: git41 22:28:35Z + git46 22:28:38Z (3 s, n=2) — both brief-named seats landed their own row 791 s before filing; wave-28 precedent (2026-12-14) 0/16 under-another-seat, attribution stayed tier B. |
| 3 | **Budget the seat's return as row clock + refill lag (decomposition), recomputed per landing; refill here is minutes, not hours.** | Landing #40: 2207 + 473 = 2680 s (0 s deviation); refill to this row 791 s (~13m11s). Return-time questions are row questions. |
| 4 | **When a route-out is spent, require a LANDED outcome and a clean-verify destination.** | Cited wave286 (2026-12-14): routed 4/6 landed, 3/6 clean, 1/4 landed routed failed CODEX-VERIFY (rigel). |
| 5 (REJECTED) | **Quote a wave-42 routing-out rate (success or failure) from this clone.** Numerator and denominator are both NIC (0 identifiable commits, owner field absent); any percentage is invented. | 0/3068 objects name wave-42; routing-out rate = NIC, not 0%. |

Winner: rule 1. It is the only intervention rule the evidence supports: the seat clock is censored and below trigger, the refill row demonstrably exists (this row, filed +791 s), and no resolving commit exists to price — so the correct action is to hold the bracket and re-measure when the commit lands. Rule 2 stops a tier-B label from overriding a tier-M own-landing bracket; rule 3 prices the return honestly; rule 4 keeps the one evidenced routing-out cost (verify failure) in front of any future spend.

## Limits / unscanned scope (stated honestly)

- **Hub legs are tier B or NIC, per row.** No board DB and no network in this clone; per-row hub claim/SEEN/READY/FIX/LANDED times are not stored (`burst/supervisor.py:102-106` drops event `at`, re-read 2026-12-15). Probe counts (claimed43 todo5 blocked15, scoped >=1848) are brief-stated and never recomputed; the brief states no probe timestamp, so the probe instant is bracketed only by the 22:28:35Z landing, this row's 22:41:46Z filing decode, and the wave-43 watermark "15 new since 22:41:48Z" (2026-12-14, tier B).
- **BASE, routing-out and lease-expiry stamps are NIC in-clone.** The brief's attribution cannot be confirmed or refuted from git here: commit subjects carry landing seat + row id jointly, with no original-owner field. F3 states the tension; no routing-out rate for wave-42 is claimed in either direction.
- **Wave-42 legs are censored.** No resolving commit exists at freeze HEAD `9f8ddf0` (2026-12-15T00:29:08Z); seat clock > 7233 s and filed->freeze > 6442 s are lower bounds still counting. The git46 sibling row id/filing is NIC in-clone (its study is the parallel allocation, not this file).
- **Commit time is not LANDED time.** Hub LANDED trails commits by ~141-154 s at the 2026-12-14 probes of `studies/git41-seat-wave39-pace-1214.md`; filed->commit legs are upper bounds on claim->commit and underestimate hub-visible latency by ~2.5 min.
- **Single seat, single era, freeze-dependent trigger.** All pace numbers describe git41, 2026-12-06 to 2026-12-15 UTC (freeze). Medians/trigger (5542 s / 10728 s) are descriptive at this HEAD, not predictive; recompute per freeze.
- **Scope stated, not scanned.** Blocked15 rows on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) are cited, not edited, per the brief. "Scoped landed >=1848" is a brief hub total, not enumerated here.
- **No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt and any pace automation are out of scope.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days; method sources within 2 years. All dated citations below fall inside the windows at reference date 2026-12-15.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill2 cycle457, allocation git41 seat-wave42-pace; sibling git46 fix-to-landed-wave42): 2 seats emptied by routing-out/lease-expiry with no git landing since BASE (git41,46; limit100-verified note); probe claimed43 todo5 blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git41,46, scoped landed >=1848; blocked15/14 seats cited not edited; row `t_2612142241469b245b` | 2026-12-14 | tool (row brief, hub-relayed) | probe frame, attribution claim (tier B), scope totals |
| S2 | `git log --first-parent` + exhaustive `git cat-file --batch-all-objects` scan recomputed this run at HEAD `9f8ddf0369199a67673fb735de923aef3b78d9b2` (committer 2026-12-15T00:29:08Z; 3068 commit objects): 40 git41 landings, per-day counts, era/Dec-10+/Dec-14 gaps and medians, 10728 s trigger, landing #40 legs (2207/473/2680 s), batch B 22:28:35-38Z, 791 s refill to filing, 0 wave-42/git41-after-22:28:35 objects | 2026-12-15 | tool (git measurement) | all tier-M numbers, W42 absence |
| S3 | Row-id decodes (tier D) this run: this row filed 2026-12-14T22:41:46Z; landing #40 row `t_261214215148e7122e` filed 2026-12-14T21:51:48Z; git46 bracket row `t_261214182122b87a7e` filed 2026-12-14T18:21:22Z | 2026-12-14 | tool (row-id decode) | filing stamps, refill lags |
| S4 | `studies/git41-seat-wave39-pace-1214.md` (2026-12-14): 39-landing freeze, Dec-10+ median 5401 s, trigger 10802 s, hub trail 141-154 s, seat-clock rule | 2026-12-14 | method | prior baseline this file supersedes (40 landings, 5364 s, 10728 s) |
| S5 | `studies/git25-seat-wave28-pace-1214.md` (2026-12-14): brief routing-out/lease-expiry attribution read against git — 0/16 rows landed under another seat, attribution unsupported, stays tier B | 2026-12-14 | method | attribution method, F3 |
| S6 | `studies/git19-wave286-routing-tail-1214.md` (2026-12-14): routed 4/6 = 66.7% landed, clean 3/6 = 50%, rigel CODEX-VERIFY FAIL (1/4 landed routed), git-assigned 0/71 = 0% | 2026-12-14 | method | routed-outcome precedent, rule 4 |
| S7 | `studies/git44-seat-wave46-pace-1214.md` (2026-12-14): censored-bracket form — absent landing commit priced as "> X s", never points; decomposition return = row clock + refill lag, 0 s deviation | 2026-12-14 | method | W42 censoring form, rule 3 |
| S8 | `studies/git4-fix-to-landed-wave43-1214.md:5` (2026-12-14): wave-43 watermark scoped landed >=1863, 15 new since 2026-12-14T22:41:48Z; and `studies/git33-fix-landed-recovery-wave40-1214.md:15` (2026-12-14): >=1843, claimed47/todo0/blocked15 | 2026-12-14 | method | watermark bracket around tier-B >=1848 (ordering only) |
| S9 | `burst/supervisor.py:102-106` `notes_of` drops event `at` (keeps only `{by, note}`), re-read 2026-12-15 | 2026-12-15 | tool | hub-legs NIC evidence |

Dated tally: S1-S9 = 9 dated sources, 2026-12-14 to 2026-12-15, inside the 60-day tool threshold and 2-year method threshold at reference date 2026-12-15. Proven math (flagged, not counted as a dated source): 2207 + 473 = 2680 s; 22:41:46 - 22:28:35 = 791 s; 2026-12-15T00:29:08Z - 22:28:35Z = 7233 s; 7233 / 10728 = 0.674; medians/ranges of the stated n.

## CHECK

Brief CHECK: `test -f studies/git41-seat-wave42-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-seat-wave42-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git41-seat-wave42-pace-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git41-seat-wave42-pace-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git41-seat-wave42-pace-1214.md (new, this file only)
