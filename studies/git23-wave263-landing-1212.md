# git23 wave263 landing 1212: auditing my own fill10b row t_26121304545490f3ed — filed 2026-12-13T04:54:54Z (row-id decode), SEEN+READY 05:11:51Z sha `a90de686449d` (brief), LANDED squash `34b338c72a3b` 2026-12-13T05:26:48Z, done 05:35:24Z — first-try as relayed (no FIX relayed on any of the 22 allocation lines; both builder shas absent in this clone), READY->done 1413 s (2nd-shortest of 22, but a late-READY cohort artefact), READY->squash 897 s (63.5% of READY->done), filed->READY 1017 s = 41.9% of filed->done 2430 s, 7th by done_at of 22

Study date: 2026-12-13
Seat: git23 · Audited row: t_26121304545490f3ed (fill10b SL-GOAL study; its landed payload is
`studies/git23-wave259b-landing-1212.md`, 1 file) · This (fill22c) row: t_261213054419e90d5d
Slug: `git23-wave263-landing-1212.md` · File: `studies/git23-wave263-landing-1212.md`

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git23-wave263-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git23-wave263-landing-1212.md` -> 0 lines. No other row
landed this slug first, so nothing is stood down and this file is written. This row's brief
is readable in full (git23 allocation line, FILES, Done-when, CHECK present), so the KEEP
"wait for BRIEF-MIRROR" rule is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22c brief (cycle263 replacements); the burst_lander
  landed git rows (done_at 05:34:45Z-05:37:33Z on 2026-12-13, per the 22 allocation lines),
  zeroing the twenty-two allocated seats, leader probes 05:38:20Z and 05:41:04Z each with an
  identical OPEN=0 zero-set, scoped landed >=1264 (cycle263). This worktree branch is
  `burst/t_261213054419e90d5d` at HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (tier M).
- Repo freeze (tier M): HEAD `068963b1` (above); the audited squash `34b338c72a3b` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:50:01Z (`date -u`, read this session before the
  first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC).
**P** = payload-quoted (stated inside the landed file). **NIC** = not in clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run; `tools/` holds
only `study_freshness_check.py`), so this 5-part note ships inside the row's only file, as in
`studies/git23-wave259b-landing-1212.md:38-42`.

- ASKS: audit my own just-landed fill10b row t_26121304545490f3ed (brief chain: SEEN+READY
  2026-12-13T05:11:51Z sha `a90de686449d` -> LANDED squash `34b338c72a3b`, done 05:35:24Z):
  its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, then
  >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids + timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (git23 wave259b, same tiered-table form) instead
  of rebuilding the method. What is new here over wave259b: READY->done goes bimodal — a
  late-READY cohort of 6 (1410-1454 s, band 44 s) splits from 16 early-READY seats
  (4854-6121 s) across a 3282 s READY gap while done seconds compress into 168 s, so the
  headline latency is a cohort label, not seat speed; the lander share drops to 63.5%
  (897 s of 1413 s) from the 81.7-82.4% band of the prior three audits, with squash->done
  a non-negligible 516 s; and the longest leg flips back to filed->READY (1017 s, 41.9%).
  The builder chain stays unresolvable (a second consecutive wave): the brief-relayed hub
  sha `a90de686449d` and the payload's first-add `3181b103b3f4` are both fatal here.
- DATA: (a) brief clocks (B): SEEN+READY 05:11:51Z, done 05:35:24Z, probes
  05:38:20Z/05:41:04Z OPEN=0 (identical zero-set), scoped landed >=1264 cycle263, 21 sibling
  allocation lines (git16/git17/git29/git42 BURST-404 04:10:26Z-04:10:47Z -> mirror ->
  SEEN+READY 05:10:47Z-05:12:49Z); (b) measured in this clone (M): squash `34b338c72a3b`
  (parent `6176dfeb5720` git20-wave259, author == committer, both
  2026-12-12T23:26:48-05:00 = 2026-12-13T05:26:48Z, 1 file +253 -0; chain child
  `73d5dae19127` git17-wave257 squash 2026-12-13T05:26:54Z), blob `5f3bb8f1bb1a` at the
  squash == blob at HEAD for the payload, ancestor exit 0, exactly 1 commit in `--all`
  names the audited row id (the squash itself), brief sha `a90de686449d` and payload sha
  `3181b103b3f4` both fatal (`git cat-file`); payload freeze (P) 2026-12-13T05:04:35Z at
  HEAD `aa0879d1fec5` (`studies/git23-wave259b-landing-1212.md:27`); (c) the 21 sibling
  allocations' SEEN+READY/done seconds (22 timed) from the same brief for the wave263 band.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) leg decomposition (filed / freeze / READY / squash / done);
  (4) wave263 position of the 22 allocated seats by done_at, READY->done and READY cohort;
  (5) first-try graded as a bounded negative, builder-chain absence distinguished from a
  FIX; (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, every leg
  point-valued from relayed or measured clocks with tiers named, first-try graded in
  bounded form with the builder-chain absence measured, 8 counted dated sources, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill10b row t_26121304545490f3ed went SEEN+READY -> LANDED in the wave263 sweep. What
does its note chain prove, where did its 2430 s of life actually go, was it first-try, and
what should the fleet do first?

Answer in its own terms: first-try as relayed — no allocation line in this brief relays a
FIX for any seat, and exactly one commit in `--all` names this row id (the squash, tier M);
READY->done is 1413 s, 2nd-shortest of the 22, yet 7th by done_at — and the shortness is a
cohort artefact: git23 READY'd at 05:11:51Z inside the late cohort (READY 05:10:31Z-05:12:49Z,
READY->done 1410-1454 s) while 16 seats READY'd 3282 s earlier and waited 4854-6121 s for
the same 168 s done window. 897 s of READY->done (63.5%) is READY->squash lander wait and
516 s (36.5%) is squash->done — the lander share is down from the 81.7-82.4% band of the
prior three git23 audits. The longest leg is filed->READY again (1017 s = 41.9% of the
life), flipping back from wave259b. Unlike the brief's need, the builder chain still does
NOT resolve here: neither the hub sha `a90de686449d` nor the payload first-add
`3181b103b3f4` resolves in this clone (E5).

## Evidence table — audited row t_26121304545490f3ed

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:54:54Z (row-id digits `261213045454`; same instant stated in-tree at `studies/git23-wave259b-landing-1212.md:109`) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | not relayed by the fill22c brief for this row (siblings git16/git17/git29/git42 relay BURST-404 04:10:26Z-04:10:47Z -> mirror) | B-negative | the brief gives this seat no claim-side clocks, so none are quoted; no 404 is relayed for git23 | any claim/pulse second for this row (NIC: brief silent, hub notes absent here) |
| E3 | SEEN + READY at / by / sha | 2026-12-13T05:11:51Z, both notes that second, sha `a90de686449d` (brief relay) | B (at+sha) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, READY sha = branch HEAD sha12 at push); same-second posting is the code's normal shape | that the hub sha resolves here (E5: it does not) |
| E4 | Payload freeze | 2026-12-13T05:04:35Z at HEAD `aa0879d1fec5` (`studies/git23-wave259b-landing-1212.md:27`) | P | content was final by then; READY cannot precede it | that the push happened then (bounded only by E5/E3) |
| E5 | Builder chain | brief relays hub READY sha `a90de686449d`; payload READY line names `3181b103b3f432f1af1e764cd7898266221ad212` as "the commit that first added this file alone" (`studies/git23-wave259b-landing-1212.md:247`); BOTH shas are fatal here (`git cat-file` -> "could not get object info", measured this run); exactly 1 commit in `--all` names this row id (the squash) | B+P (sha texts) + M-negative | the builder commits are NOT resolvable in this clone this wave either (second consecutive git23 wave); the first-add is bounded freeze 05:04:35Z <= push <= READY 05:11:51Z | the builder tip sha, the restate sha, or either commit second (NIC) |
| E6 | READY line inside the payload | names `3181b103b3f4` (first-add) as the row's sha (`studies/git23-wave259b-landing-1212.md:247`), where the hub note relayed `a90de686449d` (E3) | P+B + M-negative | payload sha != hub sha text: by code form (`burst/supervisor.py:538`) the hub sha is the pushed tip, the payload sha the first-add; neither resolves here | the hub READY note's full sha12 beyond the brief relay, or the tip==squash relation (tip NIC) |
| E7 | FIX rounds | none relayed for git23 or any of the 22 allocation lines; exactly 1 commit in `--all` names this row id (the squash, E5), no FIX subject | B-negative + M | as relayed, the row landed on its first READY (first-try, bounded) | that a FIX with no brief trace never existed (hub notes are not in this clone), or the builder-side round count (branch commits NIC, E5) |
| E8 | Landed squash | `34b338c72a3bc7a3c7eeb615abaf4783838067f9`, parent `6176dfeb5720` (git20-wave259 squash, row t_261213044725155f66, 2026-12-12T23:26:45-05:00), author == committer, both 2026-12-12T23:26:48-05:00 = 2026-12-13T05:26:48Z, 1 file +253 -0 (`studies/git23-wave259b-landing-1212.md`); chain child `73d5dae19127` (git17-wave257) squashed 2026-12-13T05:26:54Z | M | the payload, its single file and its landing instant, 3 s after its parent squash and 6 s before its chain child | the pre-squash builder bytes (tip NIC, E5); E9 covers only squash == HEAD |
| E9 | Squash equivalence | blob `5f3bb8f1bb1a` at `34b338c72a3b` == blob at HEAD for the payload; ancestor exit 0 | M | the landed payload is unchanged at this clone's HEAD | builder-tip == squash equality (tip absent here) |
| E10 | LANDED note / done_at | sha `34b338c72a3b`, done 2026-12-13T05:35:24Z, 516 s after the squash commit | B (+M for sha) | the row left the seat at this instant; squash->done = 516 s | any hub note second beyond the relayed `done_at` |
| E11 | Leg latencies | filed->freeze 581 s; freeze->READY 436 s; filed->READY 1017 s; READY->squash 897 s; squash->done 516 s; READY->done 1413 s; filed->done 2430 s (40m30s) | B + D + M + P | every leg a point value (tier-mixed, named per leg); READY->squash = 63.5% of READY->done and 36.9% of the life; filed->READY = 41.9% of the life; squash->done = 36.5% of READY->done | the split of filed->freeze into claim/wait/work (NIC, E2) and of freeze->READY into commit/push/posting (builder NIC, E5) |
| E12 | Refill leg (this fill22c row) | done 05:35:24Z -> probe 05:38:20Z (176 s, OPEN=0) -> probe 05:41:04Z (340 s after done, 164 s after probe 1, OPEN=0, identical zero-set) -> this row filed 2026-12-13T05:44:19Z (D) = 535 s after done, 195 s after probe 2 | B + D | this wave was filed 195 s after the second OPEN=0 probe (wave259b: 152 s, `studies/git23-wave259b-landing-1212.md:109`; wave256: 184 s there) | the trigger instant inside the probe->file interval |

## Wave position — wave263 allocated seats (22, by done_at)

Tier B SEEN+READY/done seconds from this brief, tier M squash stamp for git23 only, tier D
filing. READY->done recomputed this run (stdlib `datetime`). These twenty-two are the
allocated zeroed seats, not a claimed complete wave census. All 22 relay a READY second.

| Pos | Seat | SEEN+READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git11 | 05:10:31Z | 05:34:45Z | 1454 |
| 2 | git29 | 05:10:47Z | 05:34:56Z | 1449 |
| 3 | git16 | 05:10:58Z | 05:35:02Z | 1444 |
| 4 | git15 | 03:59:46Z | 05:35:09Z | 5723 |
| 5 | git12 | 03:56:04Z | 05:35:14Z | 5950 |
| 6 | git20 | 03:56:19Z | 05:35:19Z | 5940 |
| 7 | git23 | 05:11:51Z | 05:35:24Z | 1413 |
| 8 | git17 | 05:11:56Z | 05:35:32Z | 1416 |
| 9 | git22 | 04:10:49Z | 05:35:38Z | 5089 |
| 10 | git32 | 03:55:51Z | 05:35:44Z | 5993 |
| 11 | git35 | 03:57:05Z | 05:36:14Z | 5949 |
| 12 | git42 | 05:12:49Z | 05:36:19Z | 1410 |
| 13 | git14 | 04:01:54Z | 05:36:24Z | 5670 |
| 14 | git13 | 04:01:01Z | 05:36:36Z | 5735 |
| 15 | git26 | 04:15:49Z | 05:36:43Z | 4854 |
| 16 | git28 | 04:12:50Z | 05:36:52Z | 5042 |
| 17 | git25 | 04:13:28Z | 05:37:00Z | 5012 |
| 18 | git19 | 03:55:34Z | 05:37:11Z | 6097 |
| 19 | git27 | 03:55:16Z | 05:37:17Z | 6121 |
| 20 | git30 | 04:12:25Z | 05:37:22Z | 5097 |
| 21 | git33 | 03:56:32Z | 05:37:29Z | 6057 |
| 22 | git24 | 04:14:44Z | 05:37:33Z | 4969 |

Derived wave numbers (all recomputed this run): done span **168 s**
(05:34:45Z-05:37:33Z); READY seconds spread **4653 s** (03:55:16Z-05:12:49Z);
READY->done range **1410-6121 s** (4711 s band), median 5093 s over the 22 seats. The
distribution is bimodal, not a band: a late-READY cohort of 6 seats (git11, git16, git17,
git23, git29, git42; READY 05:10:31Z-05:12:49Z, spread 138 s) carries READY->done
1410-1454 s (44 s band), and 16 early-READY seats (READY 03:55:16Z-04:15:49Z, spread
1233 s) carry 4854-6121 s (1267 s band); the READY gap between cohorts is 3282 s
(04:15:49Z -> 05:10:31Z) while their done seconds interleave inside the same 168 s window.
Git23's 1413 s is 2nd-shortest of the 22 (only git42 at 1410 s is shorter, by 3 s) yet its
done_at is 7th of 22 and its READY second is 5th-latest of the 22. Inside the late cohort
git23 is 2nd-shortest of 6 and 4th by done_at of the 6. Four of the late six relay the
BURST-404 -> mirror path (git16 04:10:47Z, git17 04:10:34Z, git29 04:10:27Z, git42
04:10:26Z -> SEEN+READY 05:10:47Z-05:12:49Z); git11 and git23 join the same READY seconds
with no 404 relayed, and their latencies are indistinguishable from the four (e.g. git11
1454 s longest-in-cohort, git23 1413 s). Git23's squash sits 3 s behind its parent squash
(git20, `6176dfeb5720`, 2026-12-13T05:26:45Z, tier M) and 6 s ahead of its chain child
(git17, `73d5dae19127`, 2026-12-13T05:26:54Z, tier M): squashes were committed in rapid
sequence (~05:26:45Z-05:26:54Z around git23), then done flips posted in the 168 s window
above. No allocated brief line relays a FIX; git23 is first-try as relayed, joining all 21
siblings (tier B bounded negative: a FIX with no brief trace would not show). Every seat
this wave relays a READY second — the SEEN-only seat of wave259b/wave256 (git37) does not
recur in this allocation.

## Findings

**F1 — First-try as relayed, the payload is FILES-clean, but the builder chain does not
resolve for the second consecutive git23 wave.** No FIX relayed (E7, B-negative); the only
commit in `--all` naming this row id is the squash (E5, M); the squash diff is the single
study file (E8, M). Wave256 closed this gap by resolving both builder commits in-clone
(`studies/git23-wave256-landing-1212.md:159-167`); wave259b and now wave263 reopen it —
neither the brief-relayed hub sha `a90de686449d` (E3/E6) nor the payload first-add
`3181b103b3f4` (E5) resolves here, so neither builder second nor the pushed tip can be
priced. Grading must keep the tiers separate: "no FIX" is B, "one file at the squash" is
M, "builder round count" is NIC.

**F2 — READY->done is bimodal this wave: the 1413 s headline is a cohort label, not seat
speed.** Late cohort (6 seats, READY 05:10:31Z-05:12:49Z): 1410-1454 s, a 44 s band.
Early cohort (16 seats, READY 03:55:16Z-04:15:49Z): 4854-6121 s, a 1267 s band. The
cohorts are separated by a 3282 s READY gap and land in the same 168 s done window
(READY spread 4653 s vs done spread 168 s, a 27.7x ratio — wave259b was 238 s vs 55 s,
4.3x). Git23 is simultaneously 2nd-shortest by READY->done, 7th by done_at and
5th-latest by READY second: all three numbers say "late READY, same sweep", none says
anything about git23's work. Inside a cohort the band is tight enough (44 s late, early
band driven by its own 1233 s READY spread) that READY->done still carries no seat-speed
signal worth ranking by; quote the cohort with the number or not at all.

**F3 — The lander share falls to 63.5%: squash->done (516 s, 36.5%) is no longer a tail
correction.** READY->squash (897 s) + squash->done (516 s) = READY->done (1413 s). The
prior three git23 audits measured READY->squash at 81.7-82.4% of READY->done
(`studies/git23-wave259b-landing-1212.md:160-167`); this wave measures 63.5%, because the
squash landed at 05:26:48Z but done flips posted 516 s later in the sweep window
(05:34:45Z-05:37:33Z). The seat's work still ended at READY by construction
(`burst/supervisor.py:538` posts READY at the branch head), and the squash chain itself is
tight (parent 3 s before, child 6 s after, E8), so both legs are queue/sweep time, not
landing work — but neither leg may be dropped from the headline on the strength of the
old 82% habit: at 36.5% the post-squash leg is priced here, not residual.

**F4 — The longest leg flips back: filed->READY (1017 s, 41.9%) is longest again, after
wave259b's lander-wait flip.** Wave259b: READY->squash 1683 s = 56.1% of its 3002 s life,
filed->READY 941 s = 31.3% — the first flip in this seat's chain. This wave: filed->READY
1017 s = 41.9% of 2430 s (filed->freeze 581 s still NIC-split per E2, freeze->READY 436 s
B-bounded with the builder commits NIC per E5), READY->squash 897 s = 36.9%. Two
consecutive waves with opposite dominant legs prove the fleet lesson of wave259b F4 is a
standing rule, not a one-wave observation: quote every leg's share beside the headline,
because which leg dominates is a wave property, not a seat property.

**F5 — The refill cadence holds near ~190 s, and the BURST-404 late cohort lands
indistinguishably from the non-404 late seats.** Done->probe1 176 s, probe1->probe2 164 s,
probe2->this-row-filed 195 s (E12) — against 152 s (wave259b) / 184 s (wave256): the cadence
is "~3 minutes to refill", quoted measured each wave. The four BURST-404 seats
(git16/git17/git29/git42, 404s 04:10:26Z-04:10:47Z within 21 s of each other) READY'd at
05:10:47Z-05:12:49Z and carry READY->done 1410-1444 s; git11 (1454 s, no 404 relayed) and
git23 (1413 s, no 404 relayed) sit inside the same band. By READY->done there is no
measurable 404 penalty left after the mirror — but the 404->READY interval itself
(~3600 s: e.g. git42 04:10:26Z -> 05:12:49Z = 3743 s) is relayed only as endpoints, so the
mirror leg cannot be priced separately (NIC-split, same caveat as E2/E11).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the
rule remove a measured leg or a measured misattribution), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the READY cohort beside every READY->done and done_at number before ranking anything (wave263: late cohort 1410-1454 s vs early cohort 4854-6121 s across a 3282 s READY gap, same 168 s done window; git23 is 2nd-shortest by READY->done, 7th by done_at, 5th-latest by READY): a cross-cohort rank is a READY-clock artefact, and the bimodality is now measured, not inferred.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split every landed row's READY->done at the squash second — READY->squash (897 s here, 63.5%) and squash->done (516 s, 36.5%) quoted separately — because the seat's work ends at READY (`burst/supervisor.py:538`) and neither leg is droppable: the lander share fell out of its 81.7-82.4% three-wave band this wave, so the old share must never be assumed.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file at the squash (M)" — and relay builder shas that resolve in the landing clone: this wave both the hub sha `a90de686449d` and the payload first-add `3181b103b3f4` are fatal here (second consecutive git23 wave), so the builder leg stays un-auditable (E5/E6).** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote every leg's share beside the headline latency (filed->READY 41.9% of the 2430 s life here; READY->squash 36.9%): the dominant leg flipped in wave259b and flipped back here, so last wave's "lander wait is longest" habit would misattribute this row.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Relay the BURST-404 -> BRIEF-MIRROR interval endpoints as clocks, not just endpoints-in-prose (git16/git17/git29/git42 404s 04:10:26Z-04:10:47Z -> READY 05:10:47Z-05:12:49Z): the mirror leg is currently NIC-split inside a ~3600 s interval, so its cost cannot be priced or defended.** | 4 | 4 | 3 | 5 | **16** |

**Winner: rule 1 (20/20, tied with rule 2 and winning the tie on this wave's new evidence) —
DO THIS FIRST: never rank or praise a seat by READY->done/done_at across a sweep without
naming its READY cohort, because wave263 proves the headline is bimodal (44 s band late,
1267 s band early, 3282 s READY gap, one 168 s done window) and git23's "2nd-shortest"
1413 s is pure cohort membership.** Rule 2 is co-equal in score and lands with it: the
63.5/36.5 split (down from 81.7-82.4%) is the reason neither leg may be folded into the
other. Rule 3 keeps the first-try verdict honest in both directions (B negative, M
payload) and closes the builder-sha NIC gap F1 measures for the second consecutive wave.
Rule 4 keeps leg shares beside every headline because the dominant leg flipped back (F4).
Rule 5 names the instrumentation gap F5 measures: the 404->mirror interval is relayed as
endpoints only.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22c brief (row t_261213054419e90d5d): git23 allocation line (SEEN+READY 05:11:51Z sha `a90de686449d`, done 05:35:24Z), 21 sibling allocations with READY/done seconds (git16/git17/git29/git42 BURST-404 -> mirror lines), probes 05:38:20Z/05:41:04Z OPEN=0 identical zero-set, scoped landed >=1264 (cycle263) | 2026-12-13 | tool (60d) | E2-E4, E7, E10-E12; wave table; F1-F5 |
| S2 | git replay this session at HEAD `068963b1`: squash `34b338c72a3b` (parent `6176dfeb5720`, author == committer 2026-12-12T23:26:48-05:00, 1 file +253 -0), chain child `73d5dae19127`, blob `5f3bb8f1bb1a` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the row id, builder shas `a90de686449d` + `3181b103b3f4` both fatal | 2026-12-13 | tool (60d) | E5-E9; F1, F3 |
| S3 | tool: landed payload — `studies/git23-wave259b-landing-1212.md` at squash `34b338c72a3b` and at HEAD (253 lines, blob `5f3bb8f1bb1a`), freeze line `:27`, READY line `:247`, prior refill instant `:109` | 2026-12-13 | tool (60d) | E1, E4-E6, E12; F4, F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E3, E6; F3 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E7; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: seat precedent — `studies/git23-wave259b-landing-1212.md` (landed 2026-12-13 at squash `34b338c72a3b`; study date 2026-12-13): 81.7% lander share, sweep-inversion ranking warning, 152 s probe->file refill, unresolved builder chain, tiered evidence form reused here | 2026-12-13 | method (2y) | F1-F5; form |
| S8 | method: READY->LANDED latency leg definitions — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | E11 leg form; F2, F3 |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share, cohort band and rank above | 2026-12-13 | proven math | E11, E12; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool
source inside the 60-day threshold at the 2026-12-13 reference date; no number above rests
on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave263-landing-1212.md` -> **28** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave263-landing-1212.md` -> exit 0, `dated=17` no STALE line (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, in 105.01 s; ran by the checker sub-agent. This study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213054419e90d5d`; sha `9a18c8388eb25075edf354df05c21a1f4384a1a3` — the commit that first added this file alone
(one file). The brief CHECK, freshness and full-suite outputs above go on the row note with
the READY, per Done-when 3. CHECK output: brief CHECK **28** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave263-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
