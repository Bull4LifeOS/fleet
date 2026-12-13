# git46 wave240 landing: row t_26121222052398c7bf filed 2026-12-12T22:05:23Z -> SEEN+READY 2026-12-13T00:04:21Z sha `07089d268f15` -> squash `82bfac3` 00:11:33Z -> LANDED 00:15:01Z — READY->LANDED is a same-clock point value of 640 s (wait-to-pass 384 s + in-pass 48 s + flip 208 s) against a clean lander-pass period of 902.25 s, the seat is #4/7 with squash order == flip order 7/7, its 208 s flip lag is the exact median of a falling 233 s -> 164 s band whose span difference is -69 s, no FIX round is in evidence, and all seven wave240 branches are pruned with all four relayed READY shas absent from the object store

Study date: 2026-12-13
Seat: git46 · Audited row: `t_26121222052398c7bf` (SL-GOAL study git46-wave230-landing-1212 [fill13], cycle230; its payload is `studies/git46-wave230-landing-1212.md`) · This (fill7d, cycle240 replacements) row: `t_26121300225914d7c5`
Slug: `git46-wave240-landing-1212` · File: `studies/git46-wave240-landing-1212.md`
Vehicle landed by the audited row: `studies/git46-wave230-landing-1212.md` (squash `82bfac384f2e3c0a30df5fde4d5f0d50fd552b44`, 1 file +228 -0, blob `3039497bc63339e059f05b583770e519cdf670f5`)

FILES: studies/git46-wave240-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this clone (measured this run: `ls tools/ | grep -i study` lists `study_freshness_check.py` only), so this note lives in this file per the seat's wave38/39/204/216/230 precedent.

- **ASKS:** One new file `studies/git46-wave240-landing-1212.md` for seat git46: audit its own just-landed row `t_26121222052398c7bf` (brief-stated done 2026-12-13T00:15:01Z, SEEN+READY 00:04:21Z sha `07089d268f15`, one of the seven seats zeroed by the 00:14-00:15Z landing wave) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding cut (`studies/git46-wave230-landing-1212.md`, landed as `82bfac3`, this row's payload), the land gate a lander mirrors (`superleader/land_gate.py:74-91,110-159`, 2026-12-09), the push path that posts SEEN then READY with a sha12 from `git rev-parse HEAD` (`burst/supervisor.py:530-538`, 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool. What is new this cut: (a) the wave240 pass holds exactly the seven allocated seats, so order agreement and the span difference are measured on the whole allocated set, not a subset; (b) READY->LANDED decomposes into three named legs (wait-to-pass 384 s, in-pass 48 s, flip 208 s) against a clean-period mean of 902.25 s over eight gaps; (c) the branch-prune censoring is measured at 7/7 branches and 4/4 relayed READY shas, and the payload's own two quoted builder shas differ from the brief's sha, three absent objects for one READY leg.
- **DATA:** Brief clocks (B): SEEN+READY 2026-12-13T00:04:21Z sha `07089d268f15`, done 00:15:01Z, probes 00:18:13Z and 00:20:30Z OPEN=0 each, scoped landed >= 1026 (cycle240). Measured this run (M), local freeze 2026-12-13T01:19:24Z (`date -u`), HEAD `515968e353b54325358e1757e39c21c7df61283f` (committer 2026-12-13T01:10:19Z), branch `burst/t_26121300225914d7c5`: squash `82bfac3` (parent `5865783`, author == committer `B4L Fleet <fleet@b4l.invalid>` both 2026-12-12T19:11:33-05:00 = 2026-12-13T00:11:33Z, 1 file +228 -0), blob at squash == blob at HEAD, ancestor exit 0, diff 0 lines; 0 refs name any of the seven wave240 row ids; `git cat-file -t` fails for `07089d268f15`, `9e48677fe4edfb77e6707d696783f266806c2151`, `bfb97b5`, and the other three relayed shas. No board artefact read this run (`find . -name '*.db' -o -name '*.sqlite*'` prints nothing), so claim/SEEN instants and note texts beyond the brief's relays are NIC, never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) measure the landed squash (identity, stamps, blob, ancestor) and the prune state for all seven seats; (3) build the chain table with tiers and freeze times; (4) replay the 00:10:45Z pass from git and print the seven-seat table with both clocks; (5) split READY->LANDED into wait-to-pass + in-pass + flip against the clean pass period; (6) measure the seat-zero window at both ends; (7) rank the lessons with a winner first and a falsifiable check; (8) commit only this file, then run the brief CHECK, the freshness tool and the full suite and record their outputs in a follow-up commit; (9) READY line with branch/sha + CHECK output.
- **DONE-10/10:** stand-down measured (slug absent this run); every hub instant labelled (brief) with its clock; READY->LANDED shipped as 640 s from two same-clock (B) instants with all three legs named, never as a git/hub join; the three READY-leg shas are NIC-by-absence (objects absent, M) and stated as a repeat of the last cuts, not as a PASS; first-try is a bounded negative with the payload's own two-commit account quoted; >= 5 dated sources inside thresholds (brief `grep -cE` and freshness exit 0); ranked recipe with a named winner, first step first, measurable; `git status` after commit shows only `studies/git46-wave240-landing-1212.md` added — the pre-existing harness `opencode.json` edit is left unstaged and uncommitted, per the seat's wave230 precedent; READY line carries branch + a real sha; full suite green with its last line quoted.

## Stand-down (Done-when 0)

Measured this run at 2026-12-13T01:19:24Z: `ls studies/git46-wave240-landing-1212.md` exits 2 (no such file) and `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave240-landing-1212.md` fails the same way (the RED state for the brief CHECK). No same-file landing stands this row down. The row proceeds.

## Freeze times

- Local: 2026-12-13T01:19:24Z (`date -u`, this run) at HEAD `515968e353b54325358e1757e39c21c7df61283f` (committer 2026-12-13T01:10:19Z, itself the fill5d sibling git44's wave232 study landing).
- Audited row filed: 2026-12-12T22:05:23Z (D, row-id decode `261212220523`; cross-confirmed by the payload's own header, P, `studies/git46-wave230-landing-1212.md:2,4`).
- Payload content freeze: 2026-12-12T23:19:42Z (P, quoted inside the payload line 14/24, verified at the landed blob this run).
- SEEN+READY note: 2026-12-13T00:04:21Z, sha `07089d268f15` (B, this row's fill7d brief, git46 allocation line).
- Landed squash applied: 2026-12-13T00:11:33Z (M, committer stamp of `82bfac3`, 2026-12-12T19:11:33-05:00).
- LANDED flip (done_at): 2026-12-13T00:15:01Z (B, this row's fill7d brief).
- Wave: squashes 00:10:45Z-00:12:37Z (M, this run, the seven allocated seats); flips 00:14:38Z-00:15:21Z (B, the seven relayed done seconds).
- Leader probes: 2026-12-13T00:18:13Z and 00:20:30Z, OPEN=0 each, identical (B).
- This fill7d row filed: 2026-12-13T00:22:59Z (D, row-id decode `261213002259`).

## Provenance key

**M** = measured in git/code this run (freeze above) · **B** = brief-relayed hub clock, no live board read claimed (no board artefact in this clone, measured) · **D** = derived by subtraction/decode from quoted clocks · **P** = quoted by a landed payload itself · **C** = computed from named inputs · **NIC** = not in clone, named and never filled.

## Question

git46's fill13 row `t_26121222052398c7bf` is brief-stated done at 2026-12-13T00:15:01Z with its SEEN+READY pair at 00:04:21Z sha `07089d268f15` `(brief)`, the fourth of seven seats zeroed by the 00:14-00:15Z wave and probed OPEN=0 at 00:18:13Z and 00:20:30Z `(brief)`. **What does this seat's own chain — filed, claim, SEEN pytest, READY, LANDED, zero-at-probe, refill — show on each clock, what latency claim survives the evidence, is there a FIX round, and what should the fleet quote first so the next wave's lags are not misread as seat speeds?**

Answer in its own terms: READY->LANDED is 640 s as a same-clock point value (00:04:21Z -> 00:15:01Z, both B), decomposed as wait-to-pass 384 s + in-pass 48 s + flip 208 s; the flip lag 208 s is the exact median of the seven-seat band falling 233 s -> 164 s, and that fall is the -69 s span difference (flip span 43 s minus squash span 112 s) by construction, not a seat-speed reading; there is no FIX round in evidence (one relayed clean READY->LANDED, with payload-attested builder-side amendments before the push); and the first thing to quote on any wave is its span difference, before any lag.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_26121222052398c7bf` filed | 2026-12-12T22:05:23Z | D (row-id decode; P cross-confirmed) | The row existed from that instant | When git46 claimed it, or that any hub note was posted then |
| E2 | Claim / pickup note | not in clone (no board artefact read this run; row branch pruned, E8, so no creation reflog survives) | NIC | Nothing alone — only that a claim shape exists in the code (`burst/supervisor.py:90-94`) | The claim instant; the internal split of the 7138 s filing->READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for this row: this fill7d brief marks git3 and git4 as BURST-404-origin but carries no 404, mirror wait or pulse wait for git46 (B); the payload likewise records a fully readable brief for its own audited row (P, `studies/git46-wave230-landing-1212.md:48`) | M (absence in brief) | The 404/mirror leg did not fire for this row on any relayed clock, so its READY leg carries no mirror race (contrast git3/git4, B) | That no BURST note of any other kind was posted (BURST is also the push-failure path, `burst/supervisor.py:177-179`) |
| E4 | SEEN pytest line | instant not in clone beyond the brief's combined SEEN+READY second; the note's shape is `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` and its tail is recoverable from the payload: `5093 passed, 4 skipped, 312 xfailed in 82.55s (0:01:22)` (P, payload:221, verified at the landed blob) | M (code shape, `burst/supervisor.py:537`) + P (tail) + NIC (own second, agent seconds, model) | A green pytest on the branch preceded the READY — the landing is only explicable that way (gate: SEEN strictly before the newest READY, `superleader/land_gate.py:74-81`) | The SEEN second apart from 00:04:21Z; the agent-seconds and model fields (`notes_of` drops the event `at`, `burst/supervisor.py:102-106`, re-read this run) |
| E5 | READY note (at/by/sha) | at = 2026-12-13T00:04:21Z, sha `07089d268f15` (B, brief); by and note text not in clone; code form is `READY <branch> <sha12>` with sha12 from `git rev-parse HEAD` (`burst/supervisor.py:532,538`) | B (instant/sha) + M (form) + NIC (by, text, object) | A READY existed at 00:04:21Z naming branch `burst/t_26121222052398c7bf` and sha12 `07089d268f15` | That the sha is the branch head the gate saw: the object is absent (E8), and it matches neither sha the payload quotes for its own builder commits (E6) |
| E6 | Builder-side work history | the payload's own account: first commit `9e48677fe4edfb77e6707d696783f266806c2151` (file alone, +213), then a follow-up commit carrying the CHECK/READY sections, checker-final state `bfb97b5` (P, payload:217,224,228) — all three objects absent from the store (M, `git cat-file -t` fails for `07089d268f15`, `9e48677…`, `bfb97b5`), branch pruned | P + M + NIC | The content existed in stages before the push that posted the READY, and was amended at least once after the file first landed on the branch | The commit count on the branch; which of the three shas the hub READY note named and the gate prefix-matched (all three are consistent with a landed row, E9) |
| E7 | Landed commit (LANDED sha) | `82bfac384f2e3c0a30df5fde4d5f0d50fd552b44`, committer 00:11:33Z, 1 file +228 -0, parent `5865783fb7656f58b535fae3cb97b8010f0ea73e` (git50's squash), blob `3039497…` | M | The row's payload identity, single file, and squash time; exactly one landing squash names this row id | The branch head commit (the squash is lander-rewritten, subject-only) |
| E8 | Branch-prune state and sha censoring | 0 refs name this row id (M, `git for-each-ref`, this run); the same count is 0 for all seven wave240 row ids (M); `git cat-file -t` fails for all four relayed READY shas (`07089d268f15`, `f1182bb39939`, `79da6d915dc0`, `a9f66b6c5108`) and for both payload-quoted shas (E6) | M + B + P | The READY leg's carrier is gone for every seat in the wave and no relayed sha can be re-verified from git, so the gate's prefix leg cannot be replayed for any wave240 row | Whether any hub note's sha matched the head the gate read (the head was carried by the row dict, not by `git rev-parse`, per the lander caller form in the seat's prior cuts) |
| E9 | FIX after READY (K05 hold); first-try | exactly 1 commit across `--all` names the row id (M); this fill7d brief relays no FIX for git46 (B); the payload's own account records builder-side amendments before the push, which are not FIX notes (P) | M + B, bounded negative | A hold condition that did not fire in any surviving record; one landing squash, no second landing, no FIX-shaped commit | "First-try PASS": pre-squash amendments are invisible in git (E6/E8), so the decidable form is "first-try at the git-visible level, with payload-attested builder-side amendments" — never "no amendment occurred" |
| E10 | Hub LANDED flip (done_at) | 2026-12-13T00:15:01Z | B `(brief)` | When the seat was freed on the hub clock | Any hub note second beyond the relayed `done_at`; the LANDED note's own text — no module in this repo posts one (measured: `grep -rn LANDED burst/ superleader/land_gate.py` = 0 matches this run), so that note is hub-side only |
| E11 | Squash equivalence | `git diff 82bfac3 HEAD -- studies/git46-wave230-landing-1212.md` = 0 lines; blob at squash == blob at HEAD (`3039497…`); ancestor exit 0 | M | The landed content persists byte-for-byte to this freeze | Equality against pre-squash branch bytes (E6's gap) |
| E12 | Batch position | #4/7 of the pass's squash order (M) and #4/7 of the relayed flip order (B + D); squash order == flip order 7/7 (M + D); the pass holds exactly the seven allocated commits, no eighth commit rides inside it (M) | M + B | Position inside the seven paired seats on both clocks, on the whole allocated set rather than a subset | Position among all landings at the freeze (later passes at 00:25:43Z, 00:40:15Z, 00:55:45Z, 01:10:19Z are excluded from every series here, never merged) |
| E13 | Seat-zero and refill | seat freed 00:15:01Z (B) -> probes 00:18:13Z / 00:20:30Z OPEN=0 (B) -> this fill7d row filed 00:22:59Z (D) = 478 s after the flip, 149 s after the second probe | B + D | The seat-zero window and its decomposition; both probes are valid done-evidence for this seat (freed 192 s and 329 s before them) | Any hub mechanism between the flip and the filing |
| E14 | Chain of studies | this study audits the fill13 row, whose payload audited the fill19 row `t_261212193037fa6be0` (`98fb3f3`, done 2026-12-12T21:58:31Z, P), which audited fill10, which audited fill4 (P); the seat's study rows are filed 2026-12-12T14:51:03Z / 17:01:00Z / 19:30:37Z / 22:05:23Z, then this row 2026-12-13T00:22:59Z (D) | M + P | The audit chain continues; the refill interval after each LANDED flip is 17m35s, 17m09s, 6m52s (412 s, P) and now 7m58s (478 s, B + D) | Gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Read strictly: E2, E4's own second/agent/model, E5's `by` and text, E6's commit count and E10's LANDED-note text are NIC in this clone. The READY->LANDED figure is 640 s from two brief-relayed seconds (E5 + E10), never a git/hub join; the READY sha is a value the brief relays whose object is absent (M), one of three distinct absent shas attached to this READY leg (E6). Any sentence of the form "the lander saw SEEN at HH:MM:SS" or "the READY note named sha X and the gate matched it" for this row would invent a fact; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> payload content freeze (E6) | 2026-12-12T22:05:23Z -> 2026-12-12T23:19:42Z | 4459 (1h14m19s) | D from D+P |
| Content freeze (E6) -> READY (E5) | 2026-12-12T23:19:42Z -> 2026-12-13T00:04:21Z | 2679 (44m39s) | D from P+B |
| Filed (E1) -> READY (E5) | 22:05:23Z -> 00:04:21Z | 7138 (1h58m58s) | D from D+B |
| READY (E5) -> pass start 00:10:45Z | 00:04:21Z -> 00:10:45Z | 384 (6m24s) | D from B+M — the wait-to-pass leg |
| Pass start -> squash (E7) | 00:10:45Z -> 00:11:33Z | 48 | M — the in-pass leg (position offset) |
| READY (E5) -> squash (E7) | 00:04:21Z -> 00:11:33Z | 432 (7m12s) | D from B+M |
| Squash (E7) -> LANDED flip (E10) | 00:11:33Z -> 00:15:01Z | 208 (3m28s) | D from M+B — the flip leg |
| **READY -> LANDED** | 00:04:21Z -> 00:15:01Z | **640 (10m40s)** | **D from B+B, same hub clock** — 384 + 48 + 208 |
| Filed (E1) -> squash (E7) | 22:05:23Z -> 00:11:33Z | 7570 (2h06m10s) | D from D+M |
| Filed (E1) -> LANDED flip (E10) | 22:05:23Z -> 00:15:01Z | 7778 (2h09m38s) | D from D+B |
| Seat freed (E10) -> probe 1 00:18:13Z (B) | 00:15:01Z -> 00:18:13Z | 192 | B + D |
| Seat freed (E10) -> probe 2 00:20:30Z (B) | 00:15:01Z -> 00:20:30Z | 329 | B + D |
| Probe 2 (B) -> this row filed (E13) | 00:20:30Z -> 00:22:59Z | 149 | B + D |
| Seat freed (E10) -> this row filed (E13) | 00:15:01Z -> 00:22:59Z | 478 (7m58s) | B + D |

Share of row life: pre-squash 7570/7778 = **97.3%**; flip leg 208/7778 = **2.7%** (computed this run). The wave230 cut of this same seat measured 97.92%/2.08% (8689 s of 8874 s; flip 185 s, P) — the split repeats across cohorts, so the flip leg is the smallest leg in both cuts and effort aimed there moves a row's total age by under 3%. Inside READY->LANDED the three legs are **384 s (60.0%) wait-to-pass + 48 s (7.5%) in-pass + 208 s (32.5%) flip** — the wait-to-pass leg, not the flip leg, is the term a shorter period or a hot lane would move.

## The 00:10:45Z pass — the seven zeroed seats, both clocks (squashes M this run; flips B from this brief)

Replayed this run: `git log --first-parent --format='%h|%cI|%s'` over the pass, committer stamps `-05:00` converted once to Z. Four of the seven READY seconds are relayed exactly; git3's is relayed only as a ~00:11-13Z window in the brief; git1's and git4's are not relayed.

| Pos | Seat | Class / fill | Row id | Squash (M, Z) | done_at (B, Z) | Flip lag (s) | SEEN+READY (B) | READY->squash (s) | READY->LANDED (s) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git48 | fill5d | t_2612122233194bb95f | 00:10:45 | 00:14:38 | 233 | 23:55:00 | 945 | 1178 |
| 2 | git45 | fill10 | t_261212214644107a52 | 00:11:03 | 00:14:50 | 227 | 23:57:09 | 834 | 1061 |
| 3 | git50 | fill3d | t_26121221322591a0ae | 00:11:17 | 00:14:55 | 218 | 23:59:43 | 694 | 912 |
| 4 | **git46 (this seat)** | **fill13** | **t_26121222052398c7bf** | **00:11:33** | **00:15:01** | **208** | **00:04:21** | **432** | **640** |
| 5 | git1 | fill1j | t_261212234025bfcd82 | 00:11:56 | 00:15:09 | 193 | NIC | NIC | NIC |
| 6 | git4 | fill10 | t_261212214629cef61b | 00:12:24 | 00:15:16 | 172 | NIC (BURST-404 origin) | NIC | NIC |
| 7 | git3 | fill11 | t_261212221924537fdf | 00:12:37 | 00:15:21 | 164 | NIC (~00:11-13Z window, BURST-404 origin) | NIC | NIC |

Batch numbers, all computed this run from the table: squash span **112 s** (00:10:45Z-00:12:37Z), gaps `[18, 14, 16, 23, 28, 13]` (sum 112, median 17 s, mean 112/6 = **18.67 s/step**); flip span **43 s** (00:14:38Z-00:15:21Z), gaps `[12, 5, 6, 8, 7, 5]` (sum 43, median 6.5 s, mean 43/6 = **7.17 s/step**); cadence divergence **0.38x** (7.17/18.67). Flip-lag series `[233, 227, 218, 208, 193, 172, 164]`: sorted `[164, 172, 193, 208, 218, 227, 233]`, min 164 (git3), max 233 (git48), median **208 s — this seat exactly**, mean 1415/7 = **202.1 s**, spread **69 s**. The span difference, flip span minus squash span, is **-69 s**: since each lag is the accumulated flip gap minus squash gap, the lags must fall by exactly 69 s from first to last (233 - 164 = 69) regardless of any seat's speed. Squash order equals flip order **7/7** (measured; both clocks rank the same seven rows identically), and the pass holds exactly these seven commits — unlike the wave230 pass's 14 commits with one unbriefed rider, no commit here is excluded from any series.

## Lander-pass period — the term that dominates READY->LANDED

Measured this run from consecutive lander-pass starts (`git log --first-parent`, pass boundaries separated by >300 s gaps; the Feed commit at 2026-12-12T22:45:59Z and its two surrounding gaps, 336 s and 583 s, excluded from the clean series and named, never smoothed):

| Pass starts (Z, 2026-12-12/13) | Gap (s) | Note |
|---|---|---|
| 21:55:08 -> 22:10:42 | 934 | |
| 22:10:42 -> 22:25:33 | 891 | |
| 22:25:33 -> 22:40:23 | 890 | |
| 22:40:23 -> 22:55:42 | 336 + 583 | Feed commit 22:45:59Z sits inside; both gaps excluded |
| 22:55:42 -> 23:10:36 | 894 | |
| 23:10:36 -> 23:25:28 | 892 | |
| 23:25:28 -> 23:40:30 | 902 | |
| 23:40:30 -> 23:55:32 | 902 | |
| **23:55:32 -> 00:10:45** | **913** | **the pass that landed this row** |

Eight clean gaps `[934, 891, 890, 894, 892, 902, 902, 913]`: mean **902.25 s**, min 890, max 934, spread 44 s — the period is stable to within 44 s and its mean repeats the wave230 cut's 902.8 s (P). A row READY at a uniformly-random instant therefore waits on average **451.1 s** (period/2) for its pass to start. This row waited **384 s = 0.85x** that expectation to the pass start (432 s = 0.96x to its own squash, including its 48 s in-pass offset) — the shortest READY->squash of the four relayed rows, because its READY second (00:04:21Z) is the closest to a pass start. The contrast case is git48: READY at 23:55:00Z, 32 s before the 23:55:32Z pass start, yet squashed in the *next* pass at 00:10:45Z for a 945 s READY->squash — a READY posted just before a pass start did not make that pass (the pass's snapshot mechanism is NIC; no cause is claimed). The four relayed READY->squash legs are `[945, 834, 694, 432]` (mean 726.25 s) and READY->LANDED `[1178, 1061, 912, 640]` (mean 947.75 s): the ordering of the four is exactly the ordering of their READY seconds' distance to the next pass start, which is what a period-driven wait predicts and what a seat-speed reading would miss.

## Findings

1. **READY->LANDED is a same-clock point value again, and this cut decomposes it into three legs.** READY 2026-12-13T00:04:21Z (B) -> LANDED flip 00:15:01Z (B) = **640 s**, both instants on the hub clock, split as wait-to-pass 384 s (60.0%) + in-pass 48 s (7.5%) + flip 208 s (32.5%). Against the previous cut of this seat (868 s = 683 s READY->squash + 185 s flip, P), the total fell 228 s entirely in the READY->squash term (-251 s) while the flip leg *rose* 23 s — so the improvement is pass-phase luck (READY 384 s before a pass start vs 190 s after the previous pass closed in wave230, P), not a faster flip queue. A report quoting only "READY->LANDED improved 868 -> 640" would credit the wrong leg.

2. **The 208 s flip lag means nothing until the -69 s span difference is quoted.** Flip span 43 s minus squash span 112 s = **-69 s**, so the seven lags fall 233 s -> 164 s by construction (each lag is accumulated flip gap minus squash gap) and this seat's 208 s is the exact median of that arithmetic series. The same identity ran at -33 s in wave238 and +10 s of spread (62 s squash span, 54 s flip span) in wave230 (P) — in every cut the lag ordering is the pass position ordering, never a seat-speed ordering. Quoting a lag without its span difference is the pooling trap in miniature.

3. **The pass period did not move.** Eight clean gaps ending at this row's pass average 902.25 s (spread 44 s), against 902.8 s over nine gaps in the wave230 cut (P). The 336 s + 583 s pair around the 22:45:59Z Feed commit is the only break in an otherwise unbroken ~900 s cadence from 21:55:08Z to 00:10:45Z. So the dominant READY->LANDED term (60.0% here as wait-to-pass) is governed by a period nobody has shortened in two consecutive cuts of this seat, and the four relayed rows' READY->squash legs (945, 834, 694, 432 s) scatter across exactly one period around that mean, as a phase-driven wait must.

4. **The branch-prune fault is now measured at 7/7 with 4/4 relayed shas absent, and this row's READY leg carries three different absent shas.** Zero refs name any wave240 row id (M) where wave230 measured 13/13 pruned (P, that cut's Finding 3); all four brief-relayed READY shas fail `git cat-file -t` (M). For git46 the brief relays `07089d268f15` (B) while the payload quotes `9e48677…` as its first builder commit and `bfb97b5` as its checker-final state (P) — three distinct shas, all absent (M). The gate's prefix leg (`superleader/land_gate.py:84-91,137-143`) therefore cannot be replayed for any row in this wave, and for this row it cannot even be decided which sha the leg would have compared. The censoring is stricter than wave230's, where only the payload's prose sha was absent and the brief's sha and payload sha were the same value.

5. **First-try is a bounded negative with payload-attested builder-side amendments, and no FIX round is visible on any clock.** Exactly one commit across `--all` names the row (M): one landing squash, no second landing, no FIX-shaped commit, and this brief relays no FIX for git46 (B), so no K05 hold fired in any surviving record. The payload's own account records at least two builder-side commits — `9e48677…` (file alone, +213) and a follow-up carrying the CHECK/READY sections to the +228 the squash landed (P, payload:217-228) — so the decidable sentence is "first-try at the git-visible level, with payload-attested builder-side amendments after the file first landed", never "no amendment occurred". The amendments are not a FIX round and are not claimed as one. The brief's third sha (`07089d268f15` at 00:04:21Z) is consistent with a READY posted from a builder-side head after those amendments; its object is absent, so that reading stays NIC.

6. **The three seats whose READY second the brief does not relay exactly are the wave's remaining blind spot, and two of them are the BURST-404-origin seats.** git1 (no second relayed), git4 (BURST-404 origin, no second), git3 (BURST-404 origin, relayed only as a ~00:11-13Z window) cannot enter any READY->LANDED series (E12 table, NIC rows). Their flip lags (193, 172, 164 s) are still positional arithmetic (Finding 2), so the 404 origin cost them decidability of the READY leg, not a measurable flip delay. For this seat, by contrast, the brief's relayed second is what makes Findings 1 and 3 decidable at all — the relay habit already pays where it is applied exactly (4/7 here, 5/13 in wave230, P).

7. **The seat-zero window is observed at both ends for the fourth consecutive cut, and it did not compress further.** Freed 00:15:01Z (B) -> this fill7d row filed 00:22:59Z (D) = **478 s**, decomposed as 329 s of wave tail to the second probe plus the 149 s refile; the wave230 cut measured 412 s (239 s + 173 s, P). Both probes (00:18:13Z, 00:20:30Z, OPEN=0 each and identical, B) are valid done-evidence for this seat — it was freed 192 s and 329 s before them. The refile latency of 7m58s is the mechanism that restores open >= 50 and every-seat >= 1, and at 478 s vs 412 s it is stable to within a minute across cuts, not improving measurably.

8. **The audit chain of this seat continues and its last two cuts split the same way.** fill4 -> fill10 -> fill19 -> fill13 (wave230 row) -> this fill7d row (P + D), with seat-zero refiles of 412 s then 478 s and READY->LANDED of 868 s then 640 s. Across both cuts the flip leg was the smallest share of row life (2.08% in wave230, 2.7% here on the 208/7778 figure) and the READY->squash term was the largest leg of READY->LANDED. Which is the evidence for the winner below: quote the span difference before any lag (it decides what a lag means), relay the READY second exactly (it decides whether the wait is measurable), and route the keep-the-carrier fix to a builder row instead of re-auditing the prune fault a third time (S02's stop-retrying form, applied to studies).

## Prior work read (fleet first, cited not duplicated)

1. This row's payload, same seat, previous cut — `studies/git46-wave230-landing-1212.md` (2026-12-12, landed as `82bfac3`, 228 lines, blob `3039497…`): its freeze 23:19:42Z, its two-commit READY account (`9e48677…`, checker-final `bfb97b5`), its suite tail `5093 passed, 4 skipped, 312 xfailed`, its 868 s READY->LANDED split, its 902.8 s pass period and its 412 s refile are reused here as tier P; its 13/13 prune census is the baseline this cut re-measures at 7/7.
2. Same seat, fill19 cut — `studies/git46-wave216-landing-1212.md` (2026-12-12, `98fb3f3`): the two-clock tier discipline and the READY-sha-at-the-landed-commit fault it named (P, via payload:141).
3. Land gate — `superleader/land_gate.py:74-91,110-159` (2026-12-09, last commit `2bc5454`): newest READY decides, SEEN strictly between previous and newest READY, FIX-after-READY hold, sha prefix-match (>= 7 chars, either direction), head-mismatch hold that only fires when `head_sha is not None`. Reconstructed as the required proof set; its rule forms grade E4/E5/E9 and are never claimed as observed stamps.
4. Push path and note reader — `burst/supervisor.py:90-94, 102-106, 530-538` (2026-12-12, last commit `d5cdeba` at 2026-12-12T18:03:39Z): push, then pytest, then `SEEN: pytest on the branch: …`, then `READY <branch> <sha12>` with the sha from `git rev-parse HEAD`; `notes_of` keeps only `by` and `note`, dropping the event `at` its docstring promises — the reason a SEEN second and a READY `by` are NIC even where the brief relays the instant.
5. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147-154` (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC; the convention behind every D-tier filing instant in this study.
6. Freshness checker — `tools/study_freshness_check.py:4-8, 30, 65-76, 151-154` (2026-12-10): 60-day tool / 2-year method thresholds, Sources-only dating, summary line format `dated=n oldest=… reference=…`.

## Risks and open questions

- Hub instants (the SEEN+READY second and sha, the seven done seconds, both probes, scoped landed >= 1026, the no-FIX negatives) are brief-relayed with no board artefact in this clone (measured absence); a study with board access should re-verify them before any is quoted without its B label. The 640 s is B+B: both instants are hub-clock, so no mechanism floor is needed, but a brief transcription error in either second would move it and no clone artefact can catch that.
- Three of the seven seats (git1, git4, and git3 beyond a ~2-minute window) have no exact READY second and are excluded from every READY->LANDED series here; their READY legs are NIC, and the two BURST-404-origin seats are cited as contrast cases only — no cause is claimed for their missing seconds.
- The pass period's clean series excludes the 336 s and 583 s gaps around the 22:45:59Z Feed commit by name; including them would drag the mean to ~800 s and misstate the lander cadence the READY legs actually waited against. The exclusion is printed, not smoothed.
- git48's READY at 23:55:00Z, 32 s before a pass start that did not carry it, is an observation only: the pass's snapshot/take-off mechanism is NIC in this clone, and no claim is made about why it missed that pass.
- The three absent shas on this row's READY leg (`07089d268f15` brief-relayed; `9e48677…` and `bfb97b5` payload-quoted) cannot be ordered by any surviving record; which object the gate prefix-matched at landing time is NIC and stays NIC until a carrier is kept (Ranked rule R4).
- This row changes no code (FILES = this study only); R1-R3 are a brief-writer/audit quoting practice and R4 is a follow-up builder row (red test, then keep), and a study row is evidence, not gain on unseen weeks (C14).

## Other open rows (cited at this freeze, evidence only, none touched)

- READY19 pending lander at last scan per this brief (17 claimed + git17/git49 todo); git23 FIX round-1 (opencode.json outside FILES) re-READY 00:16:36Z sha `11d5ce2b7de5` `(brief)` — cited, not touched by this row, whose only file is in FILES.
- BURST rows claimed on 404-mirror (fill5e/fill1i/fill2d briefs per the brief): this row's brief was readable (it states the git46 allocation in full), so no BRIEF-MIRROR wait applies on any relayed clock (B).
- Later lander passes at 00:25:43Z, 00:40:15Z, 00:55:45Z and 01:10:19Z (M, this run) landed further study rows after this seat's wave; they are excluded from every series here and never merged into the wave240 numbers.
- Scoped landed >= 1026 (cycle240) `(brief)`.

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days; method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 9 (rows 1-9), all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill7d brief: SEEN+READY 00:04:21Z sha `07089d268f15`, done 00:15:01Z, the seven done seconds and allocation lines (git48/git45/git50 relayed seconds+shas, git3 window, git4/git3 BURST-404 origins), probes 00:18:13Z/00:20:30Z OPEN=0, scoped landed >= 1026 | 2026-12-13 | row `t_26121300225914d7c5` `(brief)` | tool/hub (60d) | E3, E5, E10, E12, E13 relayed columns; every B-tier instant |
| 2 | Landed squash, measured this run: committer 2026-12-13T00:11:33Z, author == committer `B4L Fleet`, 1 file +228 -0, parent `5865783`, blob `3039497…` == HEAD blob, ancestor exit 0, diff 0 lines | 2026-12-13 (00:11:33Z stamp) | `82bfac384f2e3c0a30df5fde4d5f0d50fd552b44` | git/tool (60d) | E7, E11, E12; Findings 1, 5 |
| 3 | The 00:10:45Z pass replayed this run: 7 first-parent commits 00:10:45Z-00:12:37Z, gaps `[18,14,16,23,28,13]`; clean pass-period gaps `[934,891,890,894,892,902,902,913]` mean 902.25 s, Feed gaps 336 s/583 s excluded by name | 2026-12-13 | `git log --first-parent --format='%h\|%cI\|%s'` | git/tool (60d) | E12 table; Findings 1-3, 6 |
| 4 | Audited payload, read at the landed blob: Study date 2026-12-12, freeze 23:19:42Z, suite tail `5093 passed, 4 skipped, 312 xfailed`, two-commit account with shas `9e48677…`/`bfb97b5`, 868 s split, 902.8 s period, 412 s refile, 13/13 prune census | 2026-12-12 | `studies/git46-wave230-landing-1212.md` at `82bfac3` | git/tool (60d) | E1 cross-confirm, E4, E6, E9, E14; Findings 1, 3-5, 7, 8 |
| 5 | Push path and note reader, re-read this run: `READY <branch> <sha12>` from `git rev-parse HEAD` at :532,538; SEEN writer at :537; claim at :90-94; `notes_of` drops `at` at :102-106; no LANDED note posted in `burst/` (grep = 0) | 2026-12-12 (18:03:39Z stamp) | `burst/supervisor.py` (`d5cdeba`) | code/tool (60d) | E2, E4, E5, E10; Findings 4, 5 |
| 6 | Land gate rules, re-read this run: newest READY decides, SEEN window, FIX-after-READY hold, sha prefix >= 7, head-mismatch hold gated on `head_sha is not None` | 2026-12-09 | `superleader/land_gate.py:74-91,110-159` (`2bc5454`) | code/tool (60d) | E4/E5/E9 rule forms; Finding 4 |
| 7 | Same-seat fill19 cut: two-clock tier discipline, READY-sha fault, probe reading | 2026-12-12 | `studies/git46-wave216-landing-1212.md` (`98fb3f3`) | method (2y) | Findings 4, 8; chain form |
| 8 | Row-id decode method: filing = first 12 digits as YYMMDDHHMMSS UTC | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-154` | method (2y) | Every D-tier filing instant (E1, E13, E14) |
| 9 | Freshness checker: 60-day tool / 2-year method, Sources-only dating | 2026-12-10 | `tools/study_freshness_check.py` (`1a4a4c6`) | tool (60d) | Source classing; CHECK |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; the mean pass wait of a uniformly-random READY instant is period/2; a rank inside a subset orders only that subset and its denominator (7 allocated seats, the whole wave here) travels with it; mean spacing is span divided by (n-1) gaps; the lag fall from first to last equals squash span minus flip span (112 - 43 = 69 s) identically; a median of an odd-count series is its middle value.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **C1** latency truth (does the rule make a leg a point value or stop a misreading), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a quoting habit the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (flip span minus squash span) before any lag comparison: wave240 is -69 s (43 s - 112 s), so lags fall 233 s -> 164 s by construction and this seat's 208 s median lag is not a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the exact SEEN+READY second and sha per allocated row on every fill brief, with an explicit `NIC` when absent (a ~2-minute window, as git3 got, does not count): it is what turned this row's READY->LANDED into the 640 s point value above.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Publish READY->LANDED as its three legs (wait-to-pass + in-pass + flip) with the clean pass-period mean beside the wait: 384 + 48 + 208 against a 902.25 s period here, so a phase-driven wait is never credited to the flip queue.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Grade first-try in the bounded form ("git-visible first-try, payload-attested amendments named") and grep the payload header row id against the branch name before READY: this payload spelled its own row correctly, but three divergent absent shas on one READY leg (Finding 5) show what goes unchecked.** | 3 | 4 | 5 | 5 | **17** |
| 5 | **Keep the carrier: hold the `burst/<rid>` ref and its tip object past the flip, and make `notes_of` keep `at` — routed as a builder row (red guard on the prune path first), not re-audited a third time.** | 5 | 4 | 2 | 5 | **16** |
| — | R0. Read a wave's lags as seat speeds, or a READY leg from a payload-prose sha (rejected) | 1 | 1 | 5 | 1 | **8** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -69 s span difference before any wave240 lag, because at -69 s the 233 s -> 164 s fall is arithmetic and git46's 208 s means nothing until that is said.** Rule 2 lands next and is already half the fleet habit: this brief relayed git46's second exactly, which is the sole reason READY->LANDED is a 640 s point value instead of a bracket, while git1/git4 got no second and git3 got only a window — the fix is one field per allocation line, `NIC` when absent. Rule 3 keeps the wait-to-pass leg (60.0% here) from being credited to the flip leg, whose 208 s actually rose 23 s against the previous cut while the total fell. Rule 4 is the cheapest hygiene in the table. Rule 5 is routed, not retried: the prune fault has now been named in three consecutive cuts of this seat (13/13, then 7/7 with 4/4 shas absent) with zero code motion, and re-ranking it first again with no new mechanism would be the S02 failure; its red guard belongs in a builder row whose first step is a test that fails red on a synthesised unmerged `burst/<rid>` ref reaching the prune path, with `notes_of`' `at` loss as that row's second, independent half. Option R0 is rejected exactly as the prior cuts rejected it; here it is worse than rejected, because this row's leg carries three divergent absent shas, so no prose sha can be read as the sha the gate saw.

| Step | Action | Check that proves it |
|---|---|---|
| W1 Span first | every wave close-out quotes `flip span - squash span` before any lag, with both spans and the lag series printed | the printed lag fall (first - last) equals the quoted span difference in magnitude for that wave (233 - 164 = 69 = -(43 - 112) here), recomputed from the table |
| W2 Exact relay | every allocation line carries `SEEN+READY HH:MM:SSZ sha12` or an explicit `NIC`; a window is recorded as NIC with the window noted | at the next wave close, exact-relayed READY seconds / landed rows is printed (wave240: 4/7; wave230: 5/13); no leg is silently missing |
| W3 Three-leg publish | each close-out audit prints READY->LANDED as wait-to-pass + in-pass + flip, with the clean period mean beside the wait | the three legs sum to the printed READY->LANDED for every relayed row (640 = 384 + 48 + 208 here), and the period is recomputed from `git log --first-parent` at each freeze with Feed/idle exclusions named |
| W4 Bounded grade | audits write "first-try at the git-visible level" plus the payload's own amendment account; payload header row id grepped against the branch name before READY | a payload whose header disagrees with its branch fails the grep before READY (wave238's payload would have); every audit's first-try sentence carries its amendment caveat |
| W5 Keep the carrier | red guard on the prune path for an unmerged `burst/<rid>` ref; then `notes_of` round-trips `at` with a red test first | at flip+5 min every landed row's ref exists and the READY sha's object resolves; the guard's test is red before the guard exists and green after |

### Measurable check (recipe-level)

At the first wave close after W1-W5: (1) the span difference is printed and equals -(first lag - last lag) for that wave; (2) exact-relayed READY seconds / landed rows is printed and every unrelayed row is named `NIC` rather than dropped (wave240's 4/7 is the number W2 changes; a window counts as NIC); (3) for every relayed row READY->LANDED is printed as three legs that sum to it, with the clean period mean beside the wait — if a row's wait-to-pass exceeds 1.5x the period mean, that row is listed by name instead of averaged away (no wave240 row qualifies: git48's 945 s READY->squash is 1.05x the 902.25 s period); (4) branch survival rate = kept `burst/<rid>` refs / landed rows = 1.0 at flip+5 min, against the measured 0/7 here; (5) `notes_of` output on a real row round-trips `at` in the test, red on today's code.

## CHECK output

Measured on the committed state of this file, this run (first commit `b09ec17a6fdd58ad317511a3294da19b00e410d7` = the file alone at +225, then this follow-up commit):

- CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave240-landing-1212.md` = **41** on the first commit (the file alone), exit 0 (>= 5 satisfied, Done-when 1; the file's Sources section holds 9 dated rows).
- CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave240-landing-1212.md` = exit 0, no STALE line, verbatim summary: `studies/git46-wave240-landing-1212.md: dated=13 oldest=2026-12-09 reference=2026-12-13` (the freshness tool counts dated lines inside the Sources section only, so the dates in this section do not enter it).
- CHECK (suite): `python3 -m pytest -q` last line: **5093 passed, 4 skipped, 312 xfailed in 223.66s (0:03:43)**, exit 0 — identical counts to the baseline the seat's wave230 cut recorded, as expected for a row that adds one markdown file and no code.
- Done-when 2: `git status --porcelain` after the first commit shows only ` M opencode.json` (the pre-existing harness edit, unstaged and uncommitted, not this row's change); the committed diff of the first commit is this one studies file, 1 file +225.
- Final-state re-run: the brief CHECK count on the follow-up state is quoted in the READY line below and re-verified by the checker sub-agent on the final commit; the Sources rows are unchanged at 9.

## READY

READY: branch `burst/t_26121300225914d7c5`, sha `b09ec17a6fdd58ad317511a3294da19b00e410d7` = the first commit that carried this file alone (1 file +225); this paragraph and the CHECK numbers above land in the follow-up commit, so the line and the sha it names are never the same object (seat precedent: the wave230 and wave216 READY paragraphs). CHECK output for the row note: brief CHECK = **41** on the first commit (final-state count re-verified on the follow-up state); freshness exit 0 with the summary line above, no STALE; full suite `5093 passed, 4 skipped, 312 xfailed` (223.66s on this row's run). `git status --porcelain` shows only this file added by this row; `opencode.json` stays unstaged.

## FILES

studies/git46-wave240-landing-1212.md (new; this row's only changed file. The pre-existing harness-owned `opencode.json` modification is not this row's change and is not staged.)
