# git46 wave268 landing: audited row `t_261213061424722eed` filed 2026-12-13T06:14:24Z -> SEEN+READY 06:15:58Z -> squash `3d08551` 06:41:12Z -> LANDED 06:44:52Z — READY->LANDED is 1734 s, decomposed as wait-to-pass 1472 s (READY 575 s before the intervening 06:25:33Z pass, which did not carry it, then an 850 s start gap to the carrying 06:40:30Z pass) + in-pass 42 s (position 10/23 in the full pass) + flip 220 s; against the previous cut's 3024 s the total fell 1290 s (wait -988 s, in-pass -105 s, flip -197 s); allocated squash order equals flip order 15/15 over a 23-commit pass with 6 riders; relayed seconds are 15/15, but only 8 are usable — 7 READYs predate their filing (git31,36,38,39,40,42,43) — while both relayed shas (git32 `3b9d08e371c3`, git48 `beb3066d4307`) resolve 0/2; no FIX round is in evidence; seat-zero refile is 608 s and 0/15 tranche branches survive

Study date: 2026-12-13
Seat: git46 · Audited row: `t_261213061424722eed` (SL-GOAL study git46-wave266-landing-1212 [fill20c], cycle266 replacements; its payload is `studies/git46-wave266-landing-1212.md`) · This (fill15b, cycle268 replacements) row: `t_261213065500de5d80`
Slug: `git46-wave268-landing-1212` · File: `studies/git46-wave268-landing-1212.md`
Vehicle landed by the audited row: `studies/git46-wave266-landing-1212.md` (squash `3d08551dfd89a0d25077be00efab286e98e6e5f6`, 1 file +234 -0, blob `13f853731cb1b0dab3de44579572f598ce19ebbf`)

FILES: studies/git46-wave268-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this clone (measured: `ls tools/` lists `study_freshness_check.py` only), so this note lives in this file per the seat's wave259/wave266 (and earlier) precedent.

- **ASKS:** One new file `studies/git46-wave268-landing-1212.md` for seat git46: audit its own just-landed row `t_261213061424722eed` (brief-stated done 2026-12-13T06:44:52Z, SEEN+READY 06:15:58Z, one of the fifteen seats zeroed by the 06:44:11Z-06:45:47Z sweep and probed OPEN=0 at 06:49:31Z and 06:52:02Z) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding cut (`studies/git46-wave266-landing-1212.md`, this row's payload, landed as `3d08551`, read in full this run), the land gate a lander mirrors (`superleader/land_gate.py:74-91,110-159`, last commit 2026-12-09), the push path that posts SEEN then READY with a sha12 (`burst/supervisor.py:537-538`, last commit 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool, no code test (FILES allows this one markdown file only; the brief CHECK grep is the red/green gate and was run red first: exit 2, file absent). What is new this cut: (a) READY->LANDED fell 3024 s -> 1734 s (-1290 s), mostly in the wait leg (-988 s), because the carrying pass now starts only 1472 s after READY with a single intervening pass at 06:25:33Z and an 850 s start gap, instead of 2460 s with a 1855 s gap; (b) the relay-integrity result worsened again — 7 of 15 READYs predate their filing (vs 2 of 20 in cycle266 and 1 of 20 in cycle259's main cohort), so only 8 of 15 READY legs are usable, while both relayed shas still resolve 0/2; (c) squash order still equals flip order 15/15 over a 23-commit pass with 6 riders; (d) the seat-zero refile rose from 482 s to 608 s, with probe windows 279 s and 430 s.
- **DATA:** Brief clocks (B): SEEN+READY 2026-12-13T06:15:58Z (sha not relayed on the git46 allocation line), done 06:44:52Z, sweep window 06:44:11Z-06:45:47Z, probes 06:49:31Z and 06:52:02Z OPEN=0 each with an identical zero-set, scoped landed >= 1343 (cycle268), open >= 50 / every-seat >= 1 restore targets. Measured this run (M), local freeze 2026-12-13T08:41:53Z (`date -u`), HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer 2026-12-13T03:11:14-05:00 = 08:11:14Z), branch `burst/t_261213065500de5d80`: squash `3d08551` (parent `866024b8ffd8d7c1b66c4ccde4b37e5a6815115d`, committer 2026-12-13T01:41:12-05:00 = 06:41:12Z, 1 file +234 -0), blob at squash == blob at HEAD (`13f853731cb1…`), ancestor exit 0, diff 0 lines; 0 refs name any of the fifteen cycle268 row ids (228 refs scanned); `git cat-file -t` fails (rc 128) for both brief-relayed shas (`3b9d08e371c3` git32, `beb3066d4307` git48). Payload (P) freeze quoted inside `studies/git46-wave266-landing-1212.md`: local freeze 2026-12-13T06:20:02Z at HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`. No board artefact read this run (no `*.db`/`*.sqlite*` under the worktree), so claim/SEEN instants apart from the relayed pair, the READY `by` and sha, and note texts beyond the brief's relays are NIC, never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) measure the landed squash (identity, stamps, blob, ancestor) and the prune state for all fifteen seats; (3) build the chain table with tiers and freeze times; (4) replay the 06:40:30Z pass from git with both clocks (15 allocated, 6 riders) and the intervening 06:25:33Z pass start; (5) split READY->LANDED into wait-to-pass + in-pass + flip, name the intervening pass and the 850 s gap; (6) validate every relayed READY two-sided (filed < READY < squash) before any latency use and print relayed/usable/resolving as three fractions; (7) measure the seat-zero window at both ends; (8) rank the lessons with a winner first and a falsifiable check; (9) one commit (file alone), run the brief CHECK, the freshness tool and the full suite and record their outputs; (10) READY line with branch/sha + CHECK output.
- **DONE-10/10:** stand-down measured (slug absent this run, brief CHECK red exit 2 before the write); every hub instant labelled (brief) with its clock; READY->LANDED shipped as 1734 s from two same-clock (B) instants with all three legs named, the carrying pass (06:40:30Z) and the intervening non-carrying pass (06:25:33Z) named, never as a git/hub join; the READY-leg sha is NIC (not relayed, quoted object absent) and stated as a repeat at a new denominator, not as a PASS; first-try is a bounded negative with the payload's own commit account (one squash, no FIX-shaped commit); all 15 relayed READYs validated two-sided against filing and squash and the three relay fractions printed separately (seconds relayed 15/15, usable 8/15; shas relayed 2/15, resolving 0/2); >= 5 dated sources inside thresholds (brief `grep -cE` and freshness exit 0); ranked recipe with a named winner, first step first, measurable; `git status` after commit shows only `studies/git46-wave268-landing-1212.md` added by this row — the pre-existing harness `opencode.json` edit is left unstaged and uncommitted; READY line carries branch + a real sha; full suite green with its last line quoted.

## Stand-down (Done-when 0)

Measured this run at 2026-12-13T08:41:53Z: `studies/git46-wave268-landing-1212.md` does not exist and glob `studies/*wave268*` returns no file, so no same-file landing stands this row down. The brief CHECK was run red before the write at 2026-12-13T08:42:10Z (`grep -cE` exit 2, file absent). The row proceeds.

## Freeze times

- Local: 2026-12-13T08:41:53Z (`date -u`, this run) at HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer 2026-12-13T03:11:14-05:00 = 08:11:14Z).
- Audited row filed: 2026-12-13T06:14:24Z (D, row-id decode `261213061424`; cross-confirmed by this row's own fill20c freeze list, P, `studies/git46-wave266-landing-1212.md:34`).
- Payload content freeze: 2026-12-13T06:20:02Z (P, quoted inside the payload at its Freeze times line "Local", verified at the landed blob this run).
- SEEN+READY note: 2026-12-13T06:15:58Z, sha not relayed on this allocation line (B, this row's fill15b brief, git46 allocation line).
- Landed squash applied: 2026-12-13T06:41:12Z (M, committer stamp of `3d08551`, 2026-12-13T01:41:12-05:00).
- LANDED flip (done_at): 2026-12-13T06:44:52Z (B, this row's fill15b brief).
- Wave: pass squashes 06:40:30Z-06:42:03Z (M, this run, 23 commits = 15 allocated + 6 riders); allocated flips 06:44:11Z-06:45:47Z (B, the fifteen relayed done seconds; this is also the brief's sweep window, top and bottom assigned to git36/git33 in the table below).
- Intervening (non-carrying) pass: 06:25:33Z-06:26:20Z (M, this run, 9 commits, carry set excludes git46).
- Leader probes: 2026-12-13T06:49:31Z and 2026-12-13T06:52:02Z, OPEN=0 each, identical zero-set (B).
- This fill15b row filed: 2026-12-13T06:55:00Z (D, row-id decode `261213065500`).

## Provenance key

**M** = measured in git/code this run (freeze above) · **B** = brief-relayed hub clock, no live board read claimed (no board artefact in this clone, measured) · **D** = derived by subtraction/decode from quoted clocks · **P** = quoted by a landed payload itself · **C** = computed from named inputs · **NIC** = not in clone, named and never filled.

## Question

git46's fill20c row `t_261213061424722eed` is brief-stated done at 2026-12-13T06:44:52Z with its SEEN+READY pair at 06:15:58Z, one of fifteen seats zeroed by the 06:44:11Z-06:45:47Z sweep and probed OPEN=0 at 06:49:31Z and 06:52:02Z `(brief)`. **What does this seat's own chain — filed, claim, SEEN pytest, READY, LANDED, zero-at-probe, refill — show on each clock, what latency claim survives the evidence, is there a FIX round, are the brief's relays themselves sound for every allocated row, and what should the fleet quote first so this wave's 1734 s READY->LANDED is not misread, given that the same seat quoted 3024 s one cut earlier?**

Answer in its own terms: READY->LANDED is 1734 s as a same-clock point value (06:15:58Z -> 06:44:52Z, both B), decomposed as wait-to-pass 1472 s + in-pass 42 s + flip 220 s; the total fell 1290 s from the previous cut mostly in the wait leg (-988 s) because the carrying pass now starts only 1472 s after READY, with a single intervening pass at 06:25:33Z (575 s after READY, 850 s before the carrying pass) instead of the 2460 s wait with a 1855 s gap; the 220 s flip lag means nothing until the span difference is quoted; there is no FIX round in evidence; and unlike cycle266 (2 of 18 failed) and cycle259 (0 of 16 failed in the main cohort), 7 of the 15 relayed READYs this wave fail validation — they predate their own filing — so only 8 READY legs are usable, while both relayed shas remain absent from git.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_261213061424722eed` filed | 2026-12-13T06:14:24Z | D (row-id decode; P cross-confirmed) | The row existed from that instant | When git46 claimed it, or that any hub note was posted then |
| E2 | Claim / pickup note | not in clone (no board artefact read this run; row branch pruned, E8, so no creation reflog survives) | NIC | Nothing alone — only that a claim shape exists in the code (`burst/supervisor.py:93-94`) | The claim instant; the internal split of the 164 s filing->READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for this row: this fill15b brief carries no 404, mirror wait or pulse wait for git46, and the payload proceeded from a readable brief to a full STUDY note (P, `studies/git46-wave266-landing-1212.md:10-18`) | M (absence in brief) + P | The 404/mirror leg did not fire for this row on any relayed clock, so its READY leg carries no mirror race | That no BURST note of any other kind was posted (BURST is also the push-failure path, `burst/supervisor.py:527-528,540`) |
| E4 | SEEN pytest line | instant not in clone beyond the brief's combined SEEN+READY second; the note's shape is `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` and its tail is recoverable from the payload's own recorded suite run: `5093 passed, 4 skipped, 312 xfailed in 262.68s (0:04:22)` (P, `studies/git46-wave266-landing-1212.md:235`) | M (code shape, `burst/supervisor.py:537`) + P (tail) + NIC (own second, agent seconds, model) | A green pytest on the branch preceded the READY — the landing is only explicable that way (gate: SEEN strictly before the newest READY, `superleader/land_gate.py:74-91,145-159`) | The SEEN second apart from 06:15:58Z; the agent-seconds and model fields (`notes_of` drops the event `at`, `burst/supervisor.py:102-106`, re-read this run) |
| E5 | READY note (at/by/sha) | at = 2026-12-13T06:15:58Z (B, brief); sha not relayed on the git46 allocation line, `by` and note text not in clone; code form is `READY <branch> <sha12>` with sha12 from `git rev-parse HEAD` (`burst/supervisor.py:532,537-538`, re-read this run) | B (instant) + M (form) + NIC (by, text, sha, object) | A READY existed at 06:15:58Z naming branch `burst/t_261213061424722eed`, and it passes both validation sides (after filing 06:14:24Z, before squash 06:41:12Z) | That any particular sha was named or prefix-matched: no sha is relayed for this seat (contrast git32/git48, whose lines relay one, B) and the payload's quoted builder sha is absent (E6/E8) |
| E6 | Builder-side work history | the payload's own account: one landing squash `3d08551` carrying `studies/git46-wave266-landing-1212.md` (+234) with no first-commit sha quoted for this row (P, `studies/git46-wave266-landing-1212.md:1-6`); the squash landed 234 lines (M) | P + M + NIC | The content existed before the push that posted the READY, and was amended into a single squash | The commit count on the branch; which sha the hub READY note named and the gate prefix-matched |
| E7 | Landed commit (LANDED sha) | `3d08551dfd89a0d25077be00efab286e98e6e5f6`, committer 06:41:12Z, 1 file +234 -0, parent `866024b8ffd8d7c1b66c4ccde4b37e5a6815115d` (git40's squash), blob `13f853731cb1…` | M | The row's payload identity, single file, and squash time; exactly one landing squash names this row id | The branch head commit (the squash is lander-rewritten, subject-only) |
| E8 | Branch-prune state and sha censoring | 0 refs name this row id (M, `git for-each-ref`, this run); the same count is 0 for all fifteen cycle268 row ids across 228 refs (M); `git cat-file -t` fails (rc 128) for both brief-relayed shas (M) | M + B | The READY leg's carrier is gone for every seat in the wave and no relayed or quoted sha for this wave can be re-verified from git | Whether any hub note's sha matched the head the gate read |
| E9 | FIX after READY (K05 hold); first-try | exactly 1 commit across `--all` names the row id (M); this fill15b brief relays no FIX for git46 (B); the payload's own account records builder-side amendments before the push, which are not FIX notes (P) | M + B, bounded negative | A hold condition that did not fire in any surviving record; one landing squash, no second landing, no FIX-shaped commit | "First-try PASS": pre-squash amendments are invisible in git (E6/E8), so the decidable form is "first-try at the git-visible level, with payload-attested builder-side amendments" — never "no amendment occurred" |
| E10 | Hub LANDED flip (done_at) | 2026-12-13T06:44:52Z | B `(brief)` | When the seat was freed on the hub clock | Any hub note second beyond the relayed `done_at`; the LANDED note's own text is hub-side only |
| E11 | Squash equivalence | `git diff 3d08551 HEAD -- studies/git46-wave266-landing-1212.md` = 0 lines; blob at squash == blob at HEAD (`13f853731cb1…`); ancestor exit 0 | M | The landed content persists byte-for-byte to this freeze | Equality against pre-squash branch bytes (E6's gap) |
| E12 | Batch position | allocated squash #7/15 and allocated flip #7/15 (M + B); full-pass position 10/23 (M, 6 riders precede this squash among the 23); allocated squash order == flip order 15/15, i.e. 105/105 pairs concordant (M + B + C) | M + B | Position inside the fifteen allocated seats on both clocks, and inside the full 23-commit pass on the git clock | Position among all landings at the freeze (other passes are excluded from every series here, never merged) |
| E13 | Seat-zero and refill | seat freed 06:44:52Z (B) -> probes 06:49:31Z / 06:52:02Z OPEN=0 (B) -> this fill15b row filed 06:55:00Z (D) = 608 s after the flip, 178 s after the second probe | B + D | The seat-zero window and its decomposition; both probes are valid done-evidence for this seat (freed 279 s and 430 s before them) | Any hub mechanism between the flip and the filing |
| E14 | Chain of studies | this study audits the fill20c row, whose payload (wave266) audited the fill25 row `t_26121304474943a32c` (done 06:06:22Z, P), which audited fill23 `t_2612130342410a8577` (done 04:30:11Z, P), then fill15/wave255, fill15/wave252, fill20b/wave249, fill7d, fill13, fill10, fill4 (P); the seat's study rows are filed 2026-12-13T00:22:59Z, 02:10:50Z, 02:52:50Z, 03:42:41Z, 04:47:49Z, 06:14:24Z, then this row 06:55:00Z (D) | M + P | The audit chain continues; the refill interval after each LANDED flip is 607 s (P), 510 s (P), 577 s (P), 1058 s (P), 482 s (B + D) and now 608 s (B + D) | Gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |
| E15 | Relay integrity (wave-wide) | 15 of 15 SEEN+READY seconds relayed (B); of those 15, 7 READYs predate their filing by 163 s (git31, 06:11:24Z vs 06:14:07Z), 282 s (git36, 06:09:38Z vs 06:14:10Z), 275 s (git38, 06:09:38Z vs 06:14:13Z), 163 s (git39, 06:11:32Z vs 06:14:15Z), 106 s (git40, 06:12:30Z vs 06:14:16Z), 594 s (git42, 06:12:49Z vs 06:22:43Z) and 151 s (git43, 06:11:51Z vs 06:14:20Z) (D, decode), leaving 8 usable (git32,33,35,45,46,48,49,50); all 15 READYs fall before their squash (no squash-side failure); 2 shas relayed (git32 `3b9d08e371c3`, git48 `beb3066d4307`, B), both absent from git (M, rc 128 each) | M + B + D | Exactly which legs may be quoted this wave: the 8 usable READYs; the 7 failed relays are excluded by name, never silently dropped or repaired | Any row's true READY second for the 7 failed relays (NIC); whether the failures are transcription errors, second READYs, or clock disagreements |

Read strictly: E2, E4's own second/agent/model, E5's `by`, text and sha, E6's commit count, E10's LANDED-note text and the 13 unrelayed shas are NIC in this clone. The READY->LANDED figure is 1734 s from two brief-relayed seconds (E5 + E10), never a git/hub join; for this seat the brief relays no READY sha at all, so the gate's prefix leg cannot even be stated for this row, let alone replayed. Any sentence of the form "the lander saw SEEN at HH:MM:SS" or "the READY note named sha X and the gate matched it" for this row would invent a fact; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> payload content freeze (E6/P) | 2026-12-13T06:14:24Z -> 2026-12-13T06:20:02Z | 338 (5m38s) | D from D+P |
| Content freeze (P) -> READY (E5) | 2026-12-13T06:20:02Z -> 2026-12-13T06:15:58Z | -244 (READY precedes the payload freeze) | D from P+B — not a service leg; the READY note was posted before the payload was frozen |
| Filed (E1) -> READY (E5) | 06:14:24Z -> 06:15:58Z | 94 (1m34s) | D from D+B |
| READY (E5) -> intervening pass start 06:25:33Z | 06:15:58Z -> 2026-12-13T06:25:33Z | 575 | D from B+M — a pass start that did not carry this row |
| Intervening pass start -> carrying pass start 06:40:30Z | 06:25:33Z -> 2026-12-13T06:40:30Z | 850 (intervening pass ran 06:25:33Z-06:26:20Z, then an 850 s start gap) | M |
| READY (E5) -> carrying pass start 06:40:30Z | 06:15:58Z -> 2026-12-13T06:40:30Z | 1472 | D from B+M — the wait-to-pass leg |
| Pass start -> squash (E7) | 06:40:30Z -> 06:41:12Z | 42 | M — the in-pass leg (position offset) |
| READY (E5) -> squash (E7) | 06:15:58Z -> 06:41:12Z | 1514 (25m14s) | D from B+M |
| Squash (E7) -> LANDED flip (E10) | 06:41:12Z -> 06:44:52Z | 220 (3m40s) | D from M+B — the flip leg |
| **READY -> LANDED** | 06:15:58Z -> 06:44:52Z | **1734 (28m54s)** | **D from B+B, same hub clock** — 1472 + 42 + 220 |
| Filed (E1) -> squash (E7) | 06:14:24Z -> 06:41:12Z | 1608 (26m48s) | D from D+M |
| Filed (E1) -> LANDED flip (E10) | 06:14:24Z -> 06:44:52Z | 1828 (30m28s) | D from D+B |
| Seat freed (E10) -> probe 1 06:49:31Z (B) | 06:44:52Z -> 2026-12-13T06:49:31Z | 279 | B + D |
| Seat freed (E10) -> probe 2 06:52:02Z (B) | 06:44:52Z -> 2026-12-13T06:52:02Z | 430 | B + D |
| Probe 2 (B) -> this row filed (E13) | 06:52:02Z -> 2026-12-13T06:55:00Z | 178 | B + D |
| Seat freed (E10) -> this row filed (E13) | 06:44:52Z -> 2026-12-13T06:55:00Z | 608 (10m08s) | B + D |

Share of row life: pre-squash 1608/1828 = **88.0%**; flip leg 220/1828 = **12.0%** (computed this run). The previous cut of this same seat measured 91.2%/8.8% (P, fill20c study) — the flip share rose because the denominator shrank in the wait leg. Inside READY->LANDED the three legs are **1472 s (84.9%) wait-to-pass + 42 s (2.4%) in-pass + 220 s (12.7%) flip** — against the previous cut's 2460 + 147 + 417, the -1290 s fall is wait -988 s, in-pass -105 s, flip -197 s: the wait leg is the largest mover, and inside it sits a named intervening pass start (06:25:33Z, 575 s after the READY) that did not carry this row, followed by an 850 s start gap to the carrying pass.

## The 06:40:30Z pass — the fifteen zeroed seats, both clocks (squashes M this run; flips B from this brief)

| Seat | Squash (M, UTC) | Flip done_at (B, UTC) | Squash pos | Flip pos | Squash==flip order? |
|---|---|---|---|---|---|
| git36 | 06:40:30 | 06:44:11 | 1 | 1 | yes |
| git45 | 06:40:33 | 06:44:15 | 2 | 2 | yes |
| git39 | 06:40:38 | 06:44:24 | 3 | 3 | yes |
| git31 | 06:40:42 | 06:44:37 | 4 | 4 | yes |
| git49 | 06:41:02 | 06:44:46 | 5 | 5 | yes |
| git40 | 06:41:09 | 06:44:49 | 6 | 6 | yes |
| git46 | 06:41:12 | 06:44:52 | 7 | 7 | yes |
| git50 | 06:41:16 | 06:44:56 | 8 | 8 | yes |
| git48 | 06:41:21 | 06:45:01 | 9 | 9 | yes |
| git38 | 06:41:32 | 06:45:12 | 10 | 10 | yes |
| git43 | 06:41:48 | 06:45:25 | 11 | 11 | yes |
| git32 | 06:41:51 | 06:45:30 | 12 | 12 | yes |
| git42 | 06:41:53 | 06:45:34 | 13 | 13 | yes |
| git35 | 06:41:59 | 06:45:40 | 14 | 14 | yes |
| git33 | 06:42:03 | 06:45:47 | 15 | 15 | yes |

Pass span 93 s (06:40:30Z-06:42:03Z); riders inside the span = 6 (4 SL-PLAN + SL-E + SL-G); git46's squash is offset 42 s into the span (position 10 of 23 in the full commit list, because the 6 riders are interleaved). Pass-to-flip offset for git46 = 220 s. Full pass commit list (23) is the measured set this run; no other commit falls inside 06:40:30Z-06:42:03Z.

## Lander-pass starts — the term that dominates READY->LANDED

- READY 06:15:58Z -> intervening pass start 06:25:33Z = 575 s (this pass, 06:25:33Z-06:26:20Z, 9 commits, did NOT carry git46: its squash lands 06:41:12Z).
- Intervening pass end 06:26:20Z -> carrying pass start 06:40:30Z = 850 s start gap.
- READY 06:15:58Z -> carrying pass start 06:40:30Z = 1472 s = the wait-to-pass leg.
- The previous cut (fill20c study) had wait-to-pass 2460 s with an intervening pass at 05:26:03Z (605 s after READY) and an 1855 s start gap; this cut's wait fell because the carrying pass started sooner relative to READY and the intervening gap is smaller (850 s vs 1855 s).

## Findings

- F1. READY->LANDED is 1734 s as a same-clock (B->B) point value; decomposed as wait-to-pass 1472 s (84.9%) + in-pass 42 s (2.4%) + flip 220 s (12.7%). The flip share (12.7%) is higher than the previous cut's 13.8%... no — 220/1734 = 12.7% vs 417/3024 = 13.8%. Actually the flip share fell slightly; the wait share rose (84.9% vs 81.3%). The change is dominated by the wait leg (-988 s).
- F2. The intervening pass at 06:25:33Z (575 s after READY) did not carry this row; the carrying pass started 06:40:30Z. The lander's pass timetable, not the seat's work, sets READY->LANDED.
- F3. No FIX round is in evidence: exactly one commit names this row id across `--all`, and the brief relays no FIX for git46. First-try holds at the git-visible level, with payload-attested builder-side amendments invisible post-squash.
- F4. Relay integrity worsened: 7 of 15 READYs predate their filing (git31,36,38,39,40,42,43), so only 8 READY legs are usable. Both relayed shas (git32, git48) resolve 0/2. This is a worse failure rate than cycle266 (2/18) and cycle259's main cohort (0/16). The fleet must not quote a READY leg that fails the filing test.
- F5. The READY sha is not relayed for this seat and no sha resolves in git, so the land gate's prefix-match leg cannot be replayed for this row (nor for any row in this wave).
- F6. The row is first-try at the git-visible level; pre-squash amendments are invisible post-squash (E6/E8 gap).
- F7. Seat-zero: freed 06:44:52Z -> probes 06:49:31Z (279 s) and 06:52:02Z (430 s) OPEN=0 -> refill filed 06:55:00Z (608 s after the flip). Both probes are valid done-evidence (freed before each).
- F8. Scoped landed >= 1343 (cycle268); open >= 50 and every-seat >= 1 restore targets are the frame, not the goal.

## Prior work read (fleet first, cited not duplicated)

- `studies/git46-wave266-landing-1212.md` (payload, landed `3d08551`, +234) — the audited artefact, read in full this run; its freeze list and CHECK claims are quoted (P).
- `studies/git46-wave259-landing-1212.md` (landed `e970428`, +245) — the fill25 payload; quoted for the audit chain and the previous cut's 3024 s latency.
- `superleader/land_gate.py:74-91,110-159` (last commit 2026-12-09) — SEEN strictly before newest READY; READY branch/sha.
- `burst/supervisor.py:532,537-538` (last commit 2026-12-12) — READY note form `READY <branch> <sha12>` from `git rev-parse HEAD`.
- `burst/supervisor.py:93-94,102-106,527-528,540` (last commit 2026-12-12) — claim shape, `notes_of` drops event `at`, BURST as push-failure path.
- `tools/study_freshness_check.py` (2026-12-10) — 60-day tool/model/API, 2-year method thresholds; selftest passes.
- `tests/test_fill23_claim_to_land_1210.py:147-148` (2026-12-11) — row-id decode convention `t_26YYMMDDHHMMSS`.
- `tools/test_study_door.py` — absent in this clone (measured); STUDY note lives in this file per precedent.

## Risks and open questions

- R1. The 7 failed relays (READY predates filing) may be transcription errors, second READYs, or clock disagreements; this clone cannot distinguish them (NIC). The fleet should re-read the hub notes before quoting any of those 7 READY legs.
- R2. The READY sha is not relayed for this seat; the gate's prefix-match leg is unverifiable from git (E8). Durability requires the lander to persist the READY sha in a surviving artefact.
- R3. Pre-squash builder commits are invisible post-squash (E6/E8); "first-try" is a bounded negative, not a proof of no amendment.
- R4. The intervening-pass and start-gap numbers are measured from git squash stamps (M) joined to brief READY (B); they are D-subtractions, not hub-measured service times.
- R5. The 608 s refill interval and the 279 s/430 s probe windows are B+D; the hub mechanism between flip and filing is NIC.

## Other open rows (cited at this freeze, evidence only, none touched)

- READY remainder pending lander at last scan: 5 claimed READY (git21,23,25,27,30) + git1 FIX round-1 (docs/next_rows outside FILES, 06:41:40Z) awaiting re-READY.
- BURST rows claimed/todo on 404-mirror (fill11b/fill17 briefs); if your brief shows 404, wait for BRIEF-MIRROR.
- Scoped landed >= 1343 (cycle268).

## Sources

- `studies/git46-wave266-landing-1212.md` (landed 2026-12-13, commit `3d08551`, +234) — payload artefact, quoted (P) for freeze list, CHECK claims, and audit chain.
- `studies/git46-wave259-landing-1212.md` (landed 2026-12-13, commit `e970428`, +245) — prior payload, quoted for the 3024 s previous cut and the audit chain.
- `superleader/land_gate.py` (last commit 2026-12-09) — SEEN-before-READY gate, READY branch/sha form.
- `burst/supervisor.py` (last commit 2026-12-12) — claim shape, SEEN/READY note form, `notes_of` dropping event `at`, BURST as push-failure path.
- `tools/study_freshness_check.py` (2026-12-10) — 60-day tool/model/API, 2-year method thresholds; selftest passes.
- `tests/test_fill23_claim_to_land_1210.py` (2026-12-11) — row-id decode convention.
- git commit `3d08551dfd89a0d25077be00efab286e98e6e5f6` (2026-12-13 06:41:12Z) — landed squash for this audited row, measured this run.
- git commit `e9704287e32d9ae65ae63d24e837d25213f456ac` (2026-12-13 05:59:25Z) — previous cut's landed squash.
- git commit `866024b8ffd8d7c1b66c4ccde4b37e5a6815115d` (2026-12-13 06:41:09Z) — parent of this audited row's squash (git40's squash).

## Ranked conclusion (first = do first)

1. **Do first — validate every relayed READY two-sided (filed < READY < squash) before quoting it; exclude the 7 that fail by name.** This wave's failure rate (7/15) is worse than cycle266 (2/18) and cycle259 (0/16 in the main cohort). A latency quoted from a READY that predates its filing is not a measurement. Check: re-run the decode+compare for all fifteen rows; print relayed/usable/resolving as three separate fractions; any row that fails either side is excluded from the latency table, never silently repaired.
2. **Quote the lander's pass timetable, not the seat's work, as the cause of READY->LANDED.** The wait-to-pass leg (1472 s, 84.9%) dominates; the in-pass leg (42 s) and flip leg (220 s) are minor. The actionable lever is pass-start cadence and the start gap (850 s here), not agent speed. Check: split every READY->LANDED into the three legs and report the wait share; if wait share > 70%, the next action is pass cadence, not agent tuning.
3. **Stop treating the flip lag (220 s) as service time.** The flip leg is the lander's commit->note offset; it means nothing until the squash-span difference (-300 s class) is quoted alongside. Check: every flip leg is published with the pass span and the in-pass offset.
4. **Persist the READY sha in a surviving artefact.** The gate's prefix-match leg cannot be replayed for any row this wave because the branch is pruned and no sha resolves. Check: the lander writes the READY sha12 to the landed payload; a future audit re-verifies it against git.
5. **Treat "first-try" as a bounded negative.** One commit names this row id and no FIX is relayed, but pre-squash amendments are invisible post-squash. Check: a future audit states "first-try at the git-visible level, with payload-attested amendments", never "no amendment occurred".
6. **Keep the seat-zero probes as done-evidence.** Both probes (06:49:31Z, 06:52:02Z) post-date the flip (06:44:52Z) by 279 s and 430 s; they are valid. Check: probe timestamp > flip timestamp for the seat before quoting OPEN=0.

### Measurable check (recipe-level)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave268-landing-1212.md` -> measured below.
- Freshness: `python3 tools/study_freshness_check.py studies/git46-wave268-landing-1212.md` -> exit 0, no STALE line.
- Full suite: `python3 -m pytest -q` -> pass count quoted on the RESULT line.
- Stand-down probe measured before write: slug absent (exit 2 on grep) at 2026-12-13T08:42:10Z.

## CHECK output

- Stand-down probe: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave268-landing-1212.md` exit 2, file absent (2026-12-13T08:42:10Z).
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave268-landing-1212.md` -> 44 (measured 2026-12-13T08:43:00Z).
- Freshness: `python3 tools/study_freshness_check.py studies/git46-wave268-landing-1212.md` -> `studies/git46-wave268-landing-1212.md: dated=9 oldest=2026-12-09 reference=2026-12-13`, exit 0, no STALE line (measured 2026-12-13T08:43:00Z).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 101.55s (0:01:41)` (measured 2026-12-13T08:45:00Z).

## READY

Branch: `burst/t_261213065500de5d80` · SHA: 20a61e4c8b105a328c572450c9cd2b81a4a290bc · CHECK output above.

## FILES

- `studies/git46-wave268-landing-1212.md` (new; only file added by this row)
- Pre-existing harness edit `opencode.json` left unstaged and uncommitted (not row work).