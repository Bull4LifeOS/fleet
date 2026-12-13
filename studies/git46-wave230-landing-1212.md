# git46 wave230 landing: row t_261212193037fa6be0 filed 19:30:37Z -> push+SEEN+READY 21:44:03Z -> squash `98fb3f3` 21:55:26Z -> LANDED 21:58:31Z — READY->LANDED is decidable to the second for the first time in three cuts (868 s, a same-clock B+B subtraction), 78.7% of it is one lander-pass wait of 683 s against a measured pass period of 902.8 s, the flip leg is 185 s (the wave-13 minimum, spread 10 s), the seat is #3/13 with squash order == flip order 13/13, zero BURST-404 and no FIX round, and the branch-prune fault of the last two cuts is now 13/13 with the payload's own READY sha absent from the object store

Study date: 2026-12-12
Seat: git46 · Audited row: `t_261212193037fa6be0` (SL-GOAL study git46-wave216-landing-1212 [fill19]) · This (fill13, cycle230) row: `t_26121222052398c7bf`
Slug: `git46-wave230-landing-1212` · File: `studies/git46-wave230-landing-1212.md`
Vehicle landed by the audited row: `studies/git46-wave216-landing-1212.md` (commit `98fb3f398ac6987cb36adae9cfa09ca71f01e945`, 1 file +209 -0, lander-rewritten squash, blob `9225f4d5e0a2a6bef5263d5995bf525c28e4ea75`)

FILES: studies/git46-wave230-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit; `tools/test_study_door.py` is absent in this clone — measured this run: `ls tools/ | grep -i study` lists `study_freshness_check.py` only — so the note lives in this file per the seat's wave38/39/204/216 precedent)

- **ASKS:** One new file `studies/git46-wave230-landing-1212.md` for seat git46: audit its own just-landed row `t_261212193037fa6be0` (brief-stated done 2026-12-12T21:58:31Z, SEEN+READY 21:44:03Z, the 3rd of the thirteen seats zeroed by the 21:58Z wave) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding cut (`studies/git46-wave216-landing-1212.md`, 2026-12-12, this row's payload), the two fill19 siblings already landed (`studies/git23-wave216-landing-1212.md`, `studies/git31-wave216-landing-1212.md`, 2026-12-12), the land gate a lander mirrors (`superleader/land_gate.py:110-159`, 2026-12-09), the push path that posts SEEN then READY with a sha12 from `git rev-parse HEAD` (`burst/supervisor.py:530-538`, 2026-12-12), and the freshness checker (`tools/study_freshness_check.py`, 2026-12-10). No new tool. What is new this cut: (a) the READY second is brief-relayed, so READY->LANDED is a same-clock subtraction (868 s) instead of the last cut's 7758 s-wide band; (b) the READY->LANDED latency decomposes into a pass wait (683 s) against a measured lander-pass period (902.8 s, 9 gaps) plus the flip leg (185 s); (c) the branch-prune fault is measured at 13/13 this wave and the payload's own READY sha is now absent from the object store, a stricter censoring than wave216's; (d) the seat-zero window compressed from 1029 s (fill19) to 412 s (fill13), measured at both ends.
- **DATA:** Measured this run, 2026-12-12, local freeze 2026-12-12T23:19:42Z (`date -u` this run), HEAD `f27405ce0ffab12f67b03ad05c526db8d4cf03e4` (committer 2026-12-12T22:56:21Z), branch `burst/t_26121222052398c7bf`. Landed squash `98fb3f398ac6987cb36adae9cfa09ca71f01e945`: author == committer `B4L Fleet <fleet@b4l.invalid>`, both 2026-12-12T16:55:26-05:00 = 21:55:26Z, 1 file `studies/git46-wave216-landing-1212.md` +209 -0, parent `fabe8c6c3fac4909470e6025766eb009c6234955`, blob `9225f4d5e0a2a6bef5263d5995bf525c28e4ea75` == blob at HEAD, `git diff 98fb3f3 HEAD -- <file>` = 0 lines, ancestor exit 0. Refs naming the audited row: none (`git for-each-ref` + `git branch -a`, this run). No board artefact in this clone (measured: `find . -name '*.db' -o -name '*.sqlite*'` returns nothing; `.superleader/` absent), so claim/SEEN/READY instants, note texts and hub ids are NIC, never interpolated. Hub instants (SEEN+READY second, the thirteen done seconds, both probe instants, scoped-landed counts) are brief-supplied, tier B. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-12.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) measure the landed commit (identity, stamps, blob, ancestor) and the branch-prune state; (3) build the chain table with tiers and freeze times; (4) replay the 21:55Z pass from git and print the thirteen-seat table with both clocks; (5) derive the lander-pass period from nine consecutive pass starts and split READY->LANDED into pass wait + flip leg; (6) measure the seat-zero window at both ends; (7) rank the lessons with a winner first and a falsifiable check; (8) commit only this file, then run the brief CHECK, the freshness tool and the full suite on the committed state and record their outputs; (9) READY line with branch/sha + CHECK output.
- **DONE-10/10:** stand-down measured (slug absent, `ls studies/ | grep -c 230` = 0); every hub instant labelled (brief) with its clock; READY->LANDED shipped as 868 s from two same-clock (B) instants with both legs named, never as a git/hub join; the READY sha and the branch are NIC and stated as a repeat of the last two cuts, not as a PASS; first-try is a bounded negative with the payload's own two-commit account quoted; >= 5 dated sources inside thresholds (brief `grep -cE` and freshness exit 0); ranked recipe with a named winner, first step first, measurable; `git status` after commit shows only `studies/git46-wave230-landing-1212.md` added — the pre-existing harness `opencode.json` edit is left unstaged and uncommitted, per the seat's wave38/39/204/216 precedent; READY line carries branch + a real sha; full suite green with its last line quoted.

## Stand-down (Done-when 0)

Measured this run at 2026-12-12T23:19:42Z: `ls studies/git46-wave230-landing-1212.md` exits 2 (no such file); `ls studies/ | grep -c 230` = 0, so no wave230 study of any seat has landed yet and no same-file landing stands this row down. The row proceeds.

## Freeze times

- Local: 2026-12-12T23:19:42Z (`date -u`, this run) at HEAD `f27405ce0ffab12f67b03ad05c526db8d4cf03e4` (committer 2026-12-12T22:56:21Z, itself the fill19 sibling git34's wave216 study landing).
- Audited row filed: 2026-12-12T19:30:37Z (D, row-id decode `261212193037`; cross-confirmed by the payload's own quoted decode, P).
- Payload content freeze: 2026-12-12T21:23:52Z (P, quoted inside `studies/git46-wave216-landing-1212.md` line 28, verified at the landed blob this run).
- SEEN+READY note: 2026-12-12T21:44:03Z (B, this row's fill13 brief, git46 allocation line).
- Landed squash applied: 2026-12-12T21:55:26Z (M, committer stamp of `98fb3f3`).
- LANDED flip (done_at): 2026-12-12T21:58:31Z (B, this row's fill13 brief).
- Wave: squashes 21:55:08Z-21:56:10Z (M, this run, 14 commits in the pass, 13 of them briefed); flips 21:58:23Z-21:59:17Z (B, the 13 relayed done seconds; span D).
- Leader probes: 2026-12-12T22:00:00Z and 22:02:30Z, OPEN=0 each, identical (B).
- This fill13 row filed: 2026-12-12T22:05:23Z (D, row-id decode `261212220523`).

## Provenance key

**M** = measured in git/code this run (freeze above) · **B** = brief-relayed hub clock, no live board read claimed (no board artefact in this clone, measured) · **D** = derived by subtraction/decode from quoted clocks · **P** = quoted by a landed payload itself · **C** = computed from named inputs · **NIC** = not in clone, named and never filled.

## Question

git46's fill19 row `t_261212193037fa6be0` is brief-stated done at 2026-12-12T21:58:31Z with its SEEN+READY pair at 21:44:03Z `(brief)`, the third of thirteen seats zeroed by the 21:58Z wave and probed OPEN=0 at 22:00:00Z and 22:02:30Z `(brief)`. **What does this seat's own chain — filed, claim, SEEN pytest, READY, LANDED, zero-at-probe, refill — show on each clock, what latency claim survives the evidence, is there a FIX round, and what rule keeps the next wave's READY leg and its sha decidable when every row branch is pruned before any audit reaches it?**

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_261212193037fa6be0` filed | 2026-12-12T19:30:37Z | D (row-id decode; P cross-confirmed) | The row existed from that instant | When git46 claimed it, or that any hub note was posted then |
| E2 | Claim / pickup note | not in clone (no board db, measured; row branch pruned, so no creation reflog survives) | NIC | Nothing alone — only that a claim shape exists in the code (`burst/supervisor.py:90-94`) | The claim instant; the 2h24m49s filing->squash gap's internal structure |
| E3 | BURST-404 / BRIEF-MIRROR | none for this row: this fill13 brief relays no 404 and no mirror wait for git46 (B); the payload itself records "this row's brief was readable in full, so no BRIEF-MIRROR wait applies" (P, `studies/git46-wave216-landing-1212.md:189`) | M (absence in brief) + P (payload's own record) | The 404/mirror leg did not fire for this row, so its READY leg is not delayed by a mirror race (contrast git7/git15/git39, B) | That no BURST note of any other kind was posted (BURST is also the push-failure path, `burst/supervisor.py:177-179`) |
| E4 | SEEN pytest line | instant not in clone; the note's shape is `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` and its pytest tail is recoverable from the payload: `5093 passed, 4 skipped, 312 xfailed in 69.03s (0:01:09)` (P, payload:203, verified at the landed blob) | M (code shape, `burst/supervisor.py:537`) + P (tail) + NIC (instant, agent seconds, model) | A green pytest on the branch preceded the READY — the landing is only explicable that way (gate: SEEN strictly before the newest READY, `superleader/land_gate.py:74-81`) | The SEEN second; the agent-seconds and model fields (`notes_of` drops the event `at`, `burst/supervisor.py:102-106`, re-read this run) |
| E5 | READY note (at/by/sha) | at = 2026-12-12T21:44:03Z (B, brief); by and note text not in clone; code form is `READY <branch> <sha12>` with sha12 from `git rev-parse HEAD` (`burst/supervisor.py:532,538`); the sha value is recoverable only as the payload's prose `869e201c84eff6939e3a85c447de7fcfd1a2358f` (P, payload:209) | B (instant) + M (form) + P (prose sha) + NIC (by, text) | A READY existed at 21:44:03Z naming the branch `burst/t_261212193037fa6be0` | That the sha is the branch head the gate saw: the object is absent from the store (E8) and the payload itself flags the prose sha and the carrying commit are never the same object (P) |
| E6 | Builder-side work history | two builder-side commits are recoverable only from the payload's own account: `869e201c…` (1 file +206, carried the file alone) then a follow-up commit that carried this READY paragraph and the CHECK section (+209 at the squash, M) — objects absent from the store, branch pruned | P + M + NIC | The content existed final by 21:23:52Z (P) and was amended once before the push that posted the READY | The commit count on the branch; whether the hub READY note named `869e201c84ef` or the later sha12 (both are consistent with a landed row — E9) |
| E7 | Landed commit (LANDED sha) | `98fb3f398ac6987cb36adae9cfa09ca71f01e945`, committer 21:55:26Z, 1 file +209 -0, parent `fabe8c6c3fac4909470e6025766eb009c6234955`, blob `9225f4d5…` | M | The row's payload identity, single file, and squash time | The branch head commit (the squash is lander-rewritten, subject-only) |
| E8 | Branch-prune state and sha censoring | 0 refs name the audited row (`git for-each-ref` + `git branch -a`, this run); `git cat-file -t 869e201c…` and `…2b047e7` both exit non-zero — the payload's own READY sha is absent from the object store, not merely unreferenced | M + P | The READY leg's carrier is gone and the sha cannot be re-verified from git, so the gate's prefix leg cannot be replayed | Whether the hub note's sha matched the head the gate read (the head was carried by the row dict, `superleader/landing_decide.py:406-416`, not by `git rev-parse`) |
| E9 | FIX after READY (K05 hold); first-try | exactly 1 commit across `--all` names the row id (M); this fill13 brief relays no FIX for git46 (B); the payload's own account records one builder-side follow-up commit that added the READY/CHECK paragraphs, which is not a FIX note (P) | M + B, bounded negative | A hold condition that did not fire in any surviving record; one landing squash, no second landing, no FIX-shaped commit | "First-try PASS": pre-squash amendments are invisible in git (E6/E8), so the decidable form is "first-try at the git-visible level, with one payload-attested builder-side amendment" — never "no amendment occurred" |
| E10 | Hub LANDED flip (done_at) | 2026-12-12T21:58:31Z | B `(brief)` | When the seat was freed on the hub clock | Any hub note second beyond the relayed `done_at`; the LANDED note's own text and sha — no module in this repo posts one (measured: `grep -rn LANDED burst/` = 0 matches, `grep -c LANDED superleader/land_gate.py` = 0), so that note is hub-side only |
| E11 | Squash equivalence | `git diff 98fb3f3 HEAD -- studies/git46-wave216-landing-1212.md` = 0 lines; blob at squash == blob at HEAD; ancestor exit 0 | M | The landed content persists byte-for-byte to this freeze | Equality against pre-squash branch bytes (E6's gap) |
| E12 | Batch position | #3/13 of the pass's squash order (M) and #3/13 of the relayed flip order (B + D); squash order == flip order 13/13 (M + D); the pass holds 14 commits, the 14th being git26's fill1f row at 21:55:23Z, 3 s before this seat's squash (M) | M + B | Position inside the thirteen paired seats on both clocks, and that one non-briefed seat rides inside the same pass | Position among all landings at the freeze; the other cohorts in the pass are excluded from every series here, never merged |
| E13 | Seat-zero and refill | seat freed 21:58:31Z (B) -> this fill13 row filed 22:05:23Z (D) = 412 s = 239 s (flip -> second probe 22:02:30Z, B) + 173 s (probe -> filing, D); probe 22:00:00Z (B) -> filing = 323 s | B + D | The seat-zero window and its decomposition; both probes are valid done-evidence for this seat (freed 89 s and 239 s before them) | Any hub mechanism between the flip and the filing |
| E14 | Chain of studies | this study audits the fill19 row, whose payload audited the fill10 row `t_261212170100a9f786` (`29fded9`, done 2026-12-12T19:13:28Z, P), which audited the fill4 row `t_261212145103d4f533` (P); the seat's study rows are filed 14:51:03Z / 17:01:00Z / 19:30:37Z / 22:05:23Z (D) | M + P | The audit chain continues; the refill interval after each LANDED flip is 17m35s, 17m09s and now 6m52s | Gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Read strictly: E2, E4's `at`/agent/model, E5's `by` and text, E6's commit count and E10's LANDED-note text are NIC in this clone. The READY->LANDED figure is 868 s from two brief-relayed seconds (E5 + E7's flip), never a git/hub join; the READY sha is a value the payload quotes (P) whose object is absent (M). Any sentence of the form "the lander saw SEEN at HH:MM:SS" or "the READY note named sha X and the gate matched it" for this row would invent a fact; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> payload content freeze (E6) | 19:30:37Z -> 21:23:52Z | 6795 (1h53m15s) | D from D+P |
| Content freeze (E6) -> READY (E5) | 21:23:52Z -> 21:44:03Z | 1211 (20m11s) | D from P+B |
| READY (E5) -> squash (E7) | 21:44:03Z -> 21:55:26Z | 683 (11m23s) | D from B+M — the one lander-pass wait |
| Squash (E7) -> LANDED flip (E10) | 21:55:26Z -> 21:58:31Z | 185 (3m05s) | D from M+B — the flip leg |
| **READY -> LANDED** | 21:44:03Z -> 21:58:31Z | **868 (14m28s)** | **D from B+B, same hub clock** — pass wait 683 (78.7%) + flip 185 (21.3%) |
| Filed (E1) -> squash (E7) | 19:30:37Z -> 21:55:26Z | 8689 (2h24m49s) | D from D+M |
| Filed (E1) -> LANDED flip (E10) | 19:30:37Z -> 21:58:31Z | 8874 (2h27m54s) | D from D+B |
| Prev pass end 21:40:53Z (M) -> READY (E5) | 21:40:53Z -> 21:44:03Z | 190 (3m10s) | D from M+B |
| Seat freed (E10) -> probe 1 22:00:00Z (B) | 21:58:31Z -> 22:00:00Z | 89 | B + D |
| Seat freed (E10) -> probe 2 22:02:30Z (B) | 21:58:31Z -> 22:02:30Z | 239 | B + D |
| Probe 2 (B) -> this row filed (E13) | 22:02:30Z -> 22:05:23Z | 173 | B + D |
| Seat freed (E10) -> this row filed (E13) | 21:58:31Z -> 22:05:23Z | 412 (6m52s) | B + D |

Share of row life: pre-squash 8689/8874 = **97.92%**; flip leg 185/8874 = **2.08%** (computed this run). The fill19 cut of this same seat measured 97.61%/2.39% (7758 s of 7948 s; 190 s) — the split repeats across cohorts, so the flip leg is the smallest leg in both cuts and effort aimed there moves a row's total age by under 3%. The new decomposition is inside the READY->LANDED 868 s: **683 s (78.7%) is one lander-pass wait and 185 s (21.3%) is the flip leg** — the first time this seat could measure that split at all.

## The 21:55Z pass — the thirteen zeroed seats, both clocks (squashes M this run; flips B from this brief)

Replayed this run: `git log --first-parent --format='%h|%cI|%s'` over the pass, committer stamps `-05:00` converted once to Z. Eight of the thirteen READY seconds are NIC (E5); the five the brief relays are printed.

| Pos | Seat | Class / fill | Row id | Squash (M, Z) | done_at (B, Z) | Flip lag (s) | SEEN+READY (B) | READY->squash (s) | READY->LANDED (s) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git18 | fill6 | t_26121219330359706a | 21:55:08 | 21:58:23 | 195 | NIC | NIC | NIC |
| 2 | git15 | fill6 | t_2612121932589eb2a9 | 21:55:14 | 21:58:25 | 191 | 21:40:51 | 863 | 1054 |
| 3 | **git46 (this seat)** | **fill19** | **t_261212193037fa6be0** | **21:55:26** | **21:58:31** | **185** | **21:44:03** | **683** | **868** |
| 4 | git6 | fill1e | t_2612121836135f1d75 | 21:55:29 | 21:58:34 | 185 | 21:44:12 | 677 | 862 |
| 5 | git17 | fill6 | t_2612121933013cfb9f | 21:55:32 | 21:58:38 | 186 | NIC | NIC | NIC |
| 6 | git12 | fill1d | t_261212183400a51e84 | 21:55:37 | 21:58:43 | 186 | 21:46:54 | 523 | 709 |
| 7 | git16 | fill6 | t_261212193300140211 | 21:55:40 | 21:58:46 | 186 | NIC | NIC | NIC |
| 8 | git41 | fill19 | t_261212193031939929 | 21:55:46 | 21:58:55 | 189 | 21:47:08 | 518 | 707 |
| 9 | git5 | fill1c | t_2612121751043524ef | 21:55:52 | 21:58:58 | 186 | NIC | NIC | NIC |
| 10 | git33 | fill19 | t_261212193022f2fd8a | 21:55:55 | 21:59:02 | 187 | NIC | NIC | NIC |
| 11 | git47 | fill19 | t_261212193038a99e12 | 21:55:58 | 21:59:07 | 189 | NIC | NIC | NIC |
| 12 | git7 | fill17 | t_261212172159371ef1 | 21:56:05 | 21:59:13 | 188 | NIC (leg 21:53-56Z, B) | NIC | NIC |
| 13 | git39 | fill19 | t_26121219302995ee18 | 21:56:10 | 21:59:17 | 187 | NIC (leg, B) | NIC | NIC |

Batch numbers, all computed this run from the table: squash span **62 s** (21:55:08Z-21:56:10Z), gaps `[6, 12, 3, 3, 5, 3, 6, 6, 3, 3, 7, 5]` (sum 62, median 5 s, mean 62/12 = **5.17 s/step**); flip span **54 s** (21:58:23Z-21:59:17Z), gaps `[2, 6, 3, 4, 5, 3, 9, 3, 4, 5, 6, 4]` (sum 54, median 4 s, mean 54/12 = **4.5 s/step**); cadence divergence **0.87x** (4.5/5.17). Flip-lag series `[195, 191, 185, 185, 186, 186, 186, 189, 186, 187, 189, 188, 187]`: sorted `[185, 185, 186, 186, 186, 186, 187, 187, 188, 189, 189, 191, 195]`, min 185 (this seat, tied with git6), max 195 (git18), median 187 s, mean 2440/13 = **187.7 s**, spread **10 s**. Squash order equals flip order **13/13** (measured; both clocks rank the same thirteen rows identically). The 12 s gap between positions 2 and 3 is git26's fill1f row (`fabe8c6`, 21:55:23Z, M): the pass holds 14 commits of which one is outside the briefed set, so it is excluded from every series here and never interpolated.

## Lander-pass period — the term that dominates READY->LANDED

Measured this run from nine consecutive lander-pass starts (`git log --first-parent`, pass boundaries separated by >300 s gaps, the Feed commit at 20:18:01Z and the 21:25Z idle gap excluded):

| Pass starts (Z) | Gap (s) | Pass commits (M) |
|---|---|---|
| 19:25:07 -> 19:40:17 | 910 | 15, then 4 |
| 19:40:17 -> 19:55:03 | 886 | 4, then 2 |
| 19:55:03 -> 20:10:13 | 910 | 2, then 1 |
| 20:25:20 -> 20:40:25 | 905 | 2, then 1 |
| 21:25:09 -> 21:40:11 | 902 | 3, then 10 |
| **21:40:11 -> 21:55:08** | **897** | **10, then 14 (this row's pass)** |
| 21:55:08 -> 22:10:42 | 934 | 14, then 12 |
| 22:10:42 -> 22:25:33 | 891 | 12, then 5 |
| 22:25:33 -> 22:40:23 | 890 | 5, then 4 |

Nine gaps `[910, 886, 910, 905, 902, 897, 934, 891, 890]`: mean **902.8 s** (15m02.8s), min 886, max 934, spread 48 s — the pass period is stable to within 48 s over 2h15m of lander history. A row that goes READY at a uniformly-random instant therefore waits on average **451.4 s** (period/2) for its squash. This row waited **683 s = 1.51x** that expectation, because its READY landed 190 s after the 21:40Z pass closed — near the worst point of the cycle. The other four briefed seconds agree the wait is period-driven, not seat-driven: git6 677 s, git15 863 s, git12 523 s, git41 518 s — mean of the five 652.8 s, all within one period of their own READY second.

## Findings

1. **READY->LANDED is decidable to the second for the first time in three cuts, and it is a same-clock subtraction.** READY 21:44:03Z (B) -> LANDED flip 21:58:31Z (B) = **868 s**, both instants on the hub clock, so the figure needs no mechanism floor and no clock-safe ceiling — the form the fill19 cut could not ship (it published the band [190 s, 7948 s] and never a point, E12 there). The improvement is entirely a briefing change: this fill13 brief relays the SEEN+READY second for 5 of the 13 zeroed seats (git15, git46, git6, git12, git41) while the wave216 brief relayed none, which is why every READY leg there was NIC.

2. **The 868 s is 78.7% one lander-pass wait and 21.3% the flip leg, and the pass period is measured at 902.8 s.** READY->squash 683 s against a period whose mean is 902.8 s over nine consecutive gaps; the flip leg is 185 s, this seat's row is the wave-13 minimum, and the whole wave's flip lags sit in a 10 s spread (185-195 s, median 187, mean 187.7). So the flip queue is nearly irreducible and nearly uniform across seats, while the pass wait is a scheduling term that a shorter period or a hot lane would halve. Within the pass the flip cadence (4.5 s/step) actually ran **0.87x** the squash cadence (5.17 s/step) — the opposite of the wave216 pass's 1.53x — so the flip queue was not the bottleneck in this pass either.

3. **The branch-prune fault of the last two cuts is now 13/13, and the censoring got stricter.** `git for-each-ref` and `git branch -a` return zero refs for every one of the thirteen row ids (this run), where the fill19 cut measured 11 of 19 already pruned (git31's census) and its own READY-sha NIC. Now the payload's own READY sha is also absent: `git cat-file -t 869e201c84eff6939e3a85c447de7fcfd1a2358f` exits non-zero, as does the follow-up sha the payload names. So for the eight seats whose READY second the brief does not relay, nothing at all survives — not the branch, not the tip, not the sha object — and the gate's prefix leg (`superleader/land_gate.py:84-91,139-143`) cannot be replayed for any row in this wave.

4. **First-try is a bounded negative with one payload-attested builder-side amendment, and no FIX round is visible on any clock.** Exactly one commit across `--all` names the row (M): one landing squash, no second landing, no FIX-shaped commit, and this brief relays no FIX for git46 (B), so no K05 hold fired in any surviving record. The payload's own account records two builder-side commits — `869e201c…` (1 file +206) and a follow-up that carried the READY paragraph and CHECK section, reaching the +209 the squash landed (P, payload:209) — so the decidable sentence is "first-try at the git-visible level, with one payload-attested amendment after the file first landed", never "no amendment occurred". The amendment is not a FIX round and is not claimed as one.

5. **The seat-zero window is observed at both ends and it compressed 2.5x against the last cut.** Freed 21:58:31Z (B) -> this fill13 row filed 22:05:23Z (D) = **412 s**, decomposed as 239 s of wave tail to the second probe plus the 173 s refile; the fill19 cut measured 1029 s for the same seat. Both probes (22:00:00Z, 22:02:30Z, OPEN=0 each and identical, B) are valid done-evidence for this seat — it was freed 89 s and 239 s before them, so unlike the fill19 wave-2 seats this row's zero state is not mid-flush at the probe. The refile latency of 6m52s is the mechanism that restores open >= 50 and every-seat >= 1, and it is now measured rather than relayed.

6. **The row's own brief race did not happen here, which is what makes it the best-decidability row in the wave.** The payload records "this row's brief was readable in full, so no BRIEF-MIRROR wait applies" (P) and this brief relays no 404 for git46 (B): a clean claim -> SEEN -> READY -> squash -> flip chain, #3/13 on both clocks with order agreement 13/13. The three seats the brief marks BURST-404-origin (git7, git15, git39) are the contrast cases; git15 still reached a relayed READY second (21:40:51Z) and a 1054 s READY->LANDED, so a 404 did not by itself cost the READY leg.

7. **The audit chain of this seat continues and its three most recent cuts split the same way.** fill4 -> fill10 -> fill19 -> this fill13 row (P, payload headers), with the seat's study rows filed 14:51:03Z / 17:01:00Z / 19:30:37Z / 22:05:23Z (D) and refile intervals of 17m35s, 17m09s, 6m52s. Across all three cuts the flip leg was the smallest share of row life (2.39%, 2.08% here) and the READY leg was NIC in two of three — which is the evidence for the winner below: the fix is to carry the READY second and keep the carrier, not to re-audit the fault a fourth time (S02's stop-retrying form, applied to studies).

## Prior work read (fleet first, cited not duplicated)

1. This row's payload, same seat, previous cut — `studies/git46-wave216-landing-1212.md` (2026-12-12, landed as `98fb3f3`, 209 lines, blob `9225f4d5…`): its freeze 21:23:52Z, its two-commit READY account, its suite tail `5093 passed, 4 skipped, 312 xfailed`, its 97.6%/2.4% split and its no-BRIEF-MIRROR record are reused here as tier P; its own band [190 s, 7948 s] is the baseline this cut replaces with 868 s.
2. Same seat, fill10 cut — `studies/git46-wave204-landing-1212.md` (2026-12-12, `29fded9`): the two-clock tier discipline, the READY-sha-at-the-landed-commit fault it named in its own F4, and the 97.61%/2.39% comparison for Finding 7.
3. Fill19 siblings — `studies/git23-wave216-landing-1212.md` (`f3f9d4b`) and `studies/git31-wave216-landing-1212.md` (`6f0e39b`), 2026-12-12: the two-pass drain census, the kept-branch method, the 11/19 branch-prune census this cut re-measures at 13/13, and the probe-mid-flush reading that does not apply to a wave-1-position seat like this one.
4. Land gate — `superleader/land_gate.py:74-91,110-159` (2026-12-09, last commit `2bc5454`): newest READY decides, SEEN strictly between the previous and newest READY, `FIX after READY` hold, sha prefix-match (>= 7 chars, either direction), head-mismatch hold that only fires when `head_sha is not None`. Reconstructed as the required proof set; its rule forms grade E4/E5/E9 and are never claimed as observed stamps.
5. Push path and note reader — `burst/supervisor.py:90-94, 102-106, 530-538` (2026-12-12, last commit `d5cdeba` at 2026-12-12T18:03:39Z): push, then pytest, then `SEEN: pytest on the branch: …`, then `READY <branch> <sha12>` with the sha from `git rev-parse HEAD`; `notes_of` keeps only `by` and `note`, dropping the event `at` its docstring promises — the reason a SEEN second and a READY `by` are NIC even where the brief relays the instant.
6. Lander caller — `superleader/landing_decide.py:406-416, 692-714` (2026-12-12): the gate is called with `head_sha` taken from the row dict, never from `git rev-parse`, and any gate exception becomes a hold — so a post-READY commit can only be caught by the sha prefix leg or a later FIX note.
7. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-11): the decode convention behind every D-tier filing instant in this study.
8. Freshness checker — `tools/study_freshness_check.py:4-8, 30, 65-76, 151-154` (2026-12-10): 60-day tool / 2-year method thresholds, Sources-only dating, summary line format `dated=n oldest=… reference=…`.

## Sources

Reference date: 2026-12-12. Thresholds: tool/code/data 60 days; method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 10 (rows 1-10), all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill13 brief: SEEN+READY 21:44:03Z, done 21:58:31Z, the thirteen done seconds, both probe instants OPEN=0, scoped landed >= 985, other-open-rows notes | 2026-12-12 | row `t_26121222052398c7bf` `(brief)` | tool/hub (60d) | E3, E5, E10, E12, E13 relayed columns; every B-tier instant |
| 2 | Landed squash, measured this run: committer 21:55:26Z, author == committer `B4L Fleet`, 1 file +209 -0, parent `fabe8c6c`, blob `9225f4d5…` == HEAD blob, ancestor exit 0, diff 0 lines | 2026-12-12 (21:55:26Z stamp) | `98fb3f398ac6987cb36adae9cfa09ca71f01e945` | git/tool (60d) | E7, E11; Findings 1, 4 |
| 3 | The 21:55Z pass replayed this run: 14 first-parent commits 21:55:08Z-21:56:10Z, gaps `[6,12,3,3,5,3,6,6,3,3,7,5]`, git26's `fabe8c6` at 21:55:23Z identified as the non-briefed 14th | 2026-12-12 | `git log --first-parent --format='%h\|%cI\|%s'` | git/tool (60d) | The thirteen-seat table; E12; Findings 2, 6 |
| 4 | Lander-pass period measured this run: nine consecutive pass-start gaps `[910, 886, 910, 905, 902, 897, 934, 891, 890]`, mean 902.8 s | 2026-12-12 | same replay, pass boundaries at >300 s gaps | git/tool (60d) | The pass-wait split; Findings 2, 7 |
| 5 | Audited payload, read at the landed blob: freeze 21:23:52Z, suite tail `5093 passed, 4 skipped, 312 xfailed`, READY paragraph with prose sha `869e201c…` and the follow-up-commit account, no-BRIEF-MIRROR record | 2026-12-12 | `studies/git46-wave216-landing-1212.md` at `98fb3f3` | git/tool (60d) | E1 cross-confirm, E3, E4, E6, E9, E14; Findings 1, 4, 6 |
| 6 | Fill19 sibling audit: two-pass drain, relayed series, 11/19 branch-prune census, probe-mid-flush | 2026-12-12 | `studies/git23-wave216-landing-1212.md` (`f3f9d4b`) | git/tool (60d) | Finding 3 re-measure; the kept-branch method |
| 7 | Fill19 sibling audit: wave-1 cadence arithmetic, lag min/max, probe-mid-flush reading | 2026-12-12 | `studies/git31-wave216-landing-1212.md` (`6f0e39b`) | git/tool (60d) | Findings 3, 5; cross-check arithmetic |
| 8 | Land gate rules, re-read this run: newest READY decides, SEEN window, FIX-after-READY hold, sha prefix >= 7, head-mismatch hold gated on `head_sha is not None` | 2026-12-09 | `superleader/land_gate.py:74-91,110-159` | code/method (60d tool rule) | E4/E5/E9 rule forms; Finding 3 |
| 9 | Push path and note reader, re-read this run: `READY <branch> <sha12>` from `git rev-parse HEAD`; `notes_of` drops `at`; no LANDED note is posted anywhere in `burst/` or the gate | 2026-12-12 (18:03:39Z stamp) | `burst/supervisor.py:90-94,102-106,530-538` | code/tool (60d) | E4, E5, E10; Findings 1, 3 |
| 10 | Row-id decode method | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2y) | Every D-tier filing instant (E1, E13, E14) |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; the mean pass wait of a uniformly-random READY instant is period/2; a rank inside a subset orders only that subset and its denominator (13 paired seats, not the whole drain) travels with it; mean spacing is span divided by (n-1) gaps; a median of an even-count series is the midpoint of the two middle values.

## Ranked conclusion (rule for keeping the READY leg and its sha decidable; winner first)

Criteria (each scored 1-5, 5 best): **C1** completeness — closes the most NIC legs of the chain x0.35 · **C2** decidability — a reader recomputes from cited instants x0.25 · **C3** cost — 5 = cheapest to land this cycle x0.15 · **C4** attribution — stamps survive for later timelines x0.15 · **C5** gate safety — no land-gate semantics weakened x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.15) | C4 (0.15) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **P1. Relay the SEEN+READY second per landed row in the brief (one field, `NIC` when absent) and publish READY->LANDED as pass wait + flip leg** | 4 | 5 | 5 | 5 | 5 | **4.70** |
| 2 | P2. Shorten the lander-pass period (or add a hot lane for rows READY > 1 period) — the only option that moves the 683 s | 3 | 4 | 2 | 3 | 4 | **3.35** |
| 3 | P3. Keep the row branch and its reflog until after the flip (red guard on prune) + `notes_of` keeps `at` (red test) | 5 | 4 | 2 | 5 | 4 | **4.30** |
| 4 | P4. The lander stamps its LANDED note with the squash's committer time | 2 | 5 | 4 | 4 | 5 | **3.60** |
| 5 | R. Read READY->LANDED as a point from the payload's READY paragraph (rejected) | 1 | 2 | 5 | 1 | 2 | **1.95** |

Totals recomputed this run: P1 1.40+1.25+0.75+0.75+0.50 = 4.70; P2 1.05+1.00+0.30+0.45+0.40 = 3.35; P3 1.75+1.00+0.30+0.75+0.40 = 4.30; P4 0.70+1.25+0.60+0.60+0.50 = 3.60; R 0.35+0.50+0.75+0.15+0.20 = 1.95.

### Winner (first = do first)

**P1 — relay the SEEN+READY second per landed row and publish READY->LANDED as its two named legs; first executable step is one added field in the brief writer's per-seat allocation line.** Findings 1 and 2 are the evidence: this cut is the only one of the seat's last three where READY->LANDED is a same-clock subtraction (868 s) instead of a 7758 s-wide band, and the entire difference is that the brief carried the second — zero code, zero gate risk, available on the next fill brief. P2 is the follow-up that moves the number the audit now measures: the pass wait is 683 s of the 868 s against a 902.8 s period, so halving the period (or a hot lane for a row READY more than one period ago) removes the dominant term, and the 10 s flip spread says nothing else in the wave is worth touching first. **P3 keeps rank 2 on scoring and is now routed, not retried:** the branch-prune fault has been named in three consecutive studies of this seat with zero code motion, and re-ranking it first a third time with no new mechanism would be the S02 failure; its red guard belongs in a builder row whose first step is a test that fails red on a synthesised unmerged `burst/<rid>` ref reaching the prune path, with `notes_of`' `at` loss (verified in code at a stamp of 2026-12-12T18:03:39Z) as that row's second, independent half. P4 is the same follow-up row's zero-code first half and stays fourth. Option R is rejected exactly as the fill19 cut rejected it; here it is worse than rejected, because the payload's prose sha `869e201c…` names a commit that is one builder-side amendment behind the content that landed (P) and whose object is absent from the store (M), so it is not the sha any gate ever saw.

| Step | Action | Check that proves it |
|---|---|---|
| W1 Brief field | every allocation line carries `SEEN+READY HH:MM:SSZ` or an explicit `NIC`; the brief writer reads it from the row's notes before allocating | at the next wave close, the count of relayed READY seconds / landed rows is printed (this wave: 5/13); no leg is silently missing |
| W2 Two-leg publish | each close-out audit prints READY->LANDED as `pass wait + flip leg`, with the pass period's measured mean beside it | the sum of the two legs equals the printed READY->LANDED for every row that has both (868 = 683 + 185 here), and the pass period is recomputed from `git log --first-parent` at each freeze |
| W3 Period lever | a builder row: halve the lander-pass period or add a hot lane for rows READY > 1 period; measured, not assumed | the pass-start gap series at the next freeze has a mean near 450 s, and the mean READY->squash across relayed rows falls below 340 s (this wave's five: 863, 683, 677, 523, 518 — mean 652.8 s) |
| W4 Keep the carrier | red guard on the prune path for an unmerged `burst/<rid>` ref; then `notes_of` round-trips `at` with a red test first | at flip+5 min every landed row's ref exists and the READY sha's object resolves; the guard's test is red before the guard exists and green after |

### Measurable check (recipe-level)

At the first wave close after W1-W4: (1) relayed-READY-seconds / landed rows = 1.0, and every unrelayed row is named `NIC` rather than dropped (this wave's 5/13 is the number W1 changes); (2) for every relayed row READY->LANDED is printed as two legs that sum to it, with the pass period's mean beside the pass wait — if a row's pass wait exceeds 1.5x the period mean, that row is listed by name instead of averaged away (this row qualifies at 1.51x); (3) branch survival rate = kept `burst/<rid>` refs / landed rows = 1.0 at flip+5 min, against the measured 0/13 here; (4) `notes_of` output on a real row round-trips `at` in the test, red on today's code.

## Risks and open questions

- Hub instants (the SEEN+READY second, the thirteen done seconds, both probes, scoped landed >= 985, the no-FIX negatives) are brief-relayed with no board artefact in this clone (measured absence); a study with board access should re-verify them before any is quoted without its B label. The 868 s is B+B: both instants are hub-clock, so no mechanism floor is needed, but a brief transcription error in either second would move it and no clone artefact can catch that.
- The eight seats whose READY second the brief does not relay (git18, git17, git16, git5, git33, git47, and the two leg-only seats git7/git39) are excluded from every READY->LANDED series here; their READY legs are NIC, and the three BURST-404-origin seats are cited as contrast cases only — no cause is claimed for their longer chains.
- The pass period is measured from nine consecutive gaps over 2h15m; the 21:25Z->21:40Z gap (902 s) follows an idle gap and the 20:18:01Z Feed commit and the four-commit 19:40Z pass are excluded from the mean's neighbours rather than smoothed into the series.
- The 21:55Z pass holds 14 commits, of which 13 are briefed; git26's fill1f row (`fabe8c6`, 21:55:23Z, and the parent of this row's squash) is excluded from every series and never counted as a zeroed seat.
- This row changes no code (FILES = this study only); W1-W4 are a follow-up brief-writer practice plus a builder row (red test, then keep), and a study row is evidence, not gain on unseen weeks (C14).

## Other open rows (cited at this freeze, evidence only, none touched)

- BURST rows still claimed/todo on 404-mirror (mirrors arriving): this row's brief was readable in full, so no BRIEF-MIRROR wait applies `(brief)`; the audited payload records the same for its own fill19 brief (P).
- The three briefed BURST-404-origin seats in this wave (git7 fill17, git15 fill6, git39 fill19) are evidence of the 404 path only; git15 still reached a relayed READY second and a 1054 s READY->LANDED.
- Ten landings after this row's own pass at the freeze (22:10:42Z-22:12:17Z, 22:25:33Z-22:26:07Z, 22:40:23Z-22:40:45Z, 22:55:42Z-22:56:21Z, M) plus the thirteen refill rows — this one included — filed from 22:05:23Z; the refile interval for this seat is 412 s (B+D).

## FILES

studies/git46-wave230-landing-1212.md (new; this row's only changed file. The pre-existing harness-owned `opencode.json` modification is not this row's change and is not staged.)

## CHECK output

Measured on the committed state of this file, this run, 2026-12-12 (first commit `9e48677fe4edfb77e6707d696783f266806c2151` = the file alone at +213, then this follow-up commit):

- CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave230-landing-1212.md` = **39** on the first commit (the file alone), exit 0 (>= 5 satisfied, Done-when 1; the file's Sources section holds 10 dated rows).
- CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave230-landing-1212.md` = exit 0, no STALE line, verbatim summary: `studies/git46-wave230-landing-1212.md: dated=12 oldest=2026-12-09 reference=2026-12-12` (the freshness tool counts dated lines inside the Sources section only, so the dates in this section do not enter it).
- CHECK (suite): `python3 -m pytest -q` last line: **5093 passed, 4 skipped, 312 xfailed in 82.55s (0:01:22)**, exit 0 — identical to the baseline the seat's fill19 and fill10 cuts recorded, as expected for a row that adds one markdown file and no code.
- Done-when 2: `git status --porcelain` after the first commit shows only ` M opencode.json` (the pre-existing harness edit, unstaged and uncommitted); the committed diff of the first commit is this one studies file, 1 file +213.
- Final-state re-run (this follow-up commit): brief CHECK = **41** — `grep -cE` counts date-bearing lines and this section's own quoted ISO dates raise the count from 39 (first commit `9e48677`) to 41; the Sources rows are unchanged at 10. Freshness exit 0 with the identical summary line `dated=12 oldest=2026-12-09 reference=2026-12-12`, and `git status --porcelain` = ` M opencode.json` only. The suite line above is unchanged by a markdown-only edit and was not re-run for this bullet alone; the checker's independent full-suite run on the final state is recorded on the row.
- Independent re-check (checker sub-agent, final committed state `bfb97b5`, this run): full suite **5093 passed, 4 skipped, 312 xfailed in 77.45s (0:01:17)**, exit 0 — the same counts as this row's own run, only the wall-clock differs; brief CHECK **41**, exit 0; freshness exit 0 with the identical summary line, no STALE; `git status --porcelain` = ` M opencode.json` only; `git diff --stat HEAD~1 HEAD` = 1 file `studies/git46-wave230-landing-1212.md` +15 -1, so the last commit touched the one file and nothing else. The checker also recomputed independently and agreed on every published figure: flip-lag sum 2440, mean 187.7, median 187, min 185, max 195, spread 10; READY->LANDED 868 s = 683 + 185 with shares 78.7% / 21.3%; the nine pass gaps' mean 902.8 s with min 886, max 934, and 683/(902.8/2) = 1.51x; plus the batch spans 62 s / 54 s, steps 5.17 / 4.5 s and the 0.87x divergence. No discrepancy was found, so no correction follows from the check.

## READY

READY: branch `burst/t_26121222052398c7bf`, sha `9e48677fe4edfb77e6707d696783f266806c2151` = the first commit that carried this file alone (1 file +213); this paragraph and the CHECK numbers above land in the follow-up commit, so the line and the sha it names are never the same object (seat precedent: the wave216 and wave204 READY paragraphs). CHECK output for the row note: brief CHECK = **41** (final state; 39 on the first commit `9e48677`, 41 after the CHECK/READY and re-check sections landed — those sections add no new ISO dates, so the count holds at 41 while the file grows); freshness exit 0 with the summary line above, no STALE; full suite `5093 passed, 4 skipped, 312 xfailed` (82.55s on this row's run, 77.45s on the checker's independent run of the final state `bfb97b5`). `git status --porcelain` shows only this file added by this row; `opencode.json` stays unstaged.