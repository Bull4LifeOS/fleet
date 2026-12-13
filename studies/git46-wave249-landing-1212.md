# git46 wave249 landing: audited row `t_26121300225914d7c5` filed 2026-12-13T00:22:59Z -> SEEN+READY 01:31:07Z (no sha relayed) -> squash `def99f1` 01:57:11Z -> LANDED 02:00:43Z — READY->LANDED is 1776 s, decomposed as wait-to-pass 1457 s (this READY missed the 01:40:22Z pass) + in-pass 107 s + flip 212 s against a clean pass period of 899.3 s; its 212 s flip lag sits in a 276 s -> 195 s fall that is the -81 s span difference by construction; squash order equals flip order 20/20 on the allocated seats; no FIX round is in evidence; and 0/20 tranche-2 branches survive with the audited payload's own builder sha absent from the object store

Study date: 2026-12-13
Seat: git46 · Audited row: `t_26121300225914d7c5` (SL-GOAL study git46-wave240-landing-1212 [fill7d], cycle240 replacements; its payload is `studies/git46-wave240-landing-1212.md`) · This (fill20b, cycle249 replacements) row: `t_2612130210505b5571`
Slug: `git46-wave249-landing-1212` · File: `studies/git46-wave249-landing-1212.md`
Vehicle landed by the audited row: `studies/git46-wave240-landing-1212.md` (squash `def99f1c4b72393c074c917d318db91bd5f8fabd`, 1 file +226 -0, blob `d1b19d98a3d76baf2798c402c1b658edb5695b6b`)

FILES: studies/git46-wave249-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this clone (measured this run: `ls tools/` lists `study_freshness_check.py` only), so this note lives in this file per the seat's wave38/39/204/216/230/240 precedent.

- **ASKS:** One new file `studies/git46-wave249-landing-1212.md` for seat git46: audit its own just-landed row `t_26121300225914d7c5` (brief-stated done 2026-12-13T02:00:43Z, SEEN+READY 01:31:07Z with no sha relayed, one of the twenty seats zeroed by the 02:00-02:01Z tranche-2 sweep and probed OPEN=0 at 02:04:48Z and 02:07:27Z) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding cut (`studies/git46-wave240-landing-1212.md`, this row's payload, landed as `def99f1`, read in full this run), the land gate a lander mirrors (`superleader/land_gate.py:74-91,110-159`, last commit 2026-12-09), the push path that posts SEEN then READY with a sha12 (`burst/supervisor.py:530-538`, last commit 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool. What is new this cut: (a) the wave249 pass is the first cut where the allocated set is twenty seats and the pass also carries four named riders, so allocated-only and full-pass spans are measured separately; (b) READY->LANDED is 1776 s against the previous cut's 640 s with a near-identical flip leg (212 s vs 208 s), and the difference is a missed pass (the 01:40:22Z pass), which names the dominant term; (c) the prune census reaches 0/20 surviving branches and the payload's own quoted builder sha `b09ec17a…` is absent (M), repeating the censoring with a larger denominator.
- **DATA:** Brief clocks (B): SEEN+READY 2026-12-13T01:31:07Z (no sha on the git46 allocation line), done 02:00:43Z, probes 02:04:48Z and 02:07:27Z OPEN=0 each with an identical zero-set, scoped landed >= 1098 (cycle249), READY1 pending git5 (READY 01:55:35Z). Measured this run (M), local freeze 2026-12-13T02:19:43Z (`date -u`), HEAD `5134f49200b3c7dba49794e5ae25cb9c43a658cf` (committer 2026-12-13T02:16:05Z), branch `burst/t_2612130210505b5571`: squash `def99f1` (parent `e5cc6b3`, author == committer `B4L Fleet <fleet@b4l.invalid>` both 2026-12-12T20:57:11-05:00 = 2026-12-13T01:57:11Z, 1 file +226 -0), blob at squash == blob at HEAD, ancestor exit 0, diff 0 lines; 0 refs name any of the twenty tranche-2 row ids (246 refs scanned); `git cat-file -t` fails for the payload-quoted `b09ec17a…`. No board artefact read this run (`find . -name '*.db' -o -name '*.sqlite*'` prints nothing), so claim/SEEN instants, the READY `by` and sha, and note texts beyond the brief's relays are NIC, never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) measure the landed squash (identity, stamps, blob, ancestor) and the prune state for all twenty seats; (3) build the chain table with tiers and freeze times; (4) replay the 01:55:24Z pass from git with both clocks (squashes M, flips B) and name the four riders; (5) split READY->LANDED into wait-to-pass + in-pass + flip and name the missed 01:40:22Z pass; (6) measure the seat-zero window at both ends; (7) rank the lessons with a winner first and a falsifiable check; (8) commit only this file, then run the brief CHECK, the freshness tool and the full suite and record their outputs in a follow-up commit; (9) READY line with branch/sha + CHECK output.
- **DONE-10/10:** stand-down measured (slug absent this run, RED for the brief CHECK); every hub instant labelled (brief) with its clock; READY->LANDED shipped as 1776 s from two same-clock (B) instants with all three legs named and the missed pass named, never as a git/hub join; the READY-leg sha is NIC (not relayed, object absent) and stated as a repeat of the last cuts at a larger denominator, not as a PASS; first-try is a bounded negative with the payload's own two-commit account quoted; >= 5 dated sources inside thresholds (brief `grep -cE` and freshness exit 0); ranked recipe with a named winner, first step first, measurable; `git status` after commit shows only `studies/git46-wave249-landing-1212.md` added by this row — the pre-existing harness `opencode.json` edit is left unstaged and uncommitted; READY line carries branch + a real sha; full suite green with its last line quoted.

## Stand-down (Done-when 0)

Measured this run at 2026-12-13T02:19:43Z: `ls studies/git46-wave249-landing-1212.md` exits 2 (no such file) and repo-wide `grep wave249` in `studies/` returns no file, so no same-file landing stands this row down. The row proceeds.

## Freeze times

- Local: 2026-12-13T02:19:43Z (`date -u`, this run) at HEAD `5134f49200b3c7dba49794e5ae25cb9c43a658cf` (committer 2026-12-13T02:16:05Z).
- Audited row filed: 2026-12-13T00:22:59Z (D, row-id decode `261213002259`; cross-confirmed by the payload's own header, P, `studies/git46-wave240-landing-1212.md:4,34`).
- Payload content freeze: 2026-12-13T01:19:24Z (P, quoted inside the payload at its line 16/26, verified at the landed blob this run).
- SEEN+READY note: 2026-12-13T01:31:07Z, sha not relayed on this allocation line (B, this row's fill20b brief, git46 allocation line).
- Landed squash applied: 2026-12-13T01:57:11Z (M, committer stamp of `def99f1`, 2026-12-12T20:57:11-05:00).
- LANDED flip (done_at): 2026-12-13T02:00:43Z (B, this row's fill20b brief).
- Wave: squashes 01:55:24Z-01:57:47Z (M, this run, the twenty allocated seats plus four riders); flips 02:00:00Z-02:01:02Z (B, the twenty relayed done seconds).
- Leader probes: 2026-12-13T02:04:48Z and 02:07:27Z, OPEN=0 each, identical zero-set (B).
- This fill20b row filed: 2026-12-13T02:10:50Z (D, row-id decode `261213021050`).

## Provenance key

**M** = measured in git/code this run (freeze above) · **B** = brief-relayed hub clock, no live board read claimed (no board artefact in this clone, measured) · **D** = derived by subtraction/decode from quoted clocks · **P** = quoted by a landed payload itself · **C** = computed from named inputs · **NIC** = not in clone, named and never filled.

## Question

git46's fill7d row `t_26121300225914d7c5` is brief-stated done at 2026-12-13T02:00:43Z with its SEEN+READY pair at 01:31:07Z and no sha relayed `(brief)`, one of twenty seats zeroed by the 02:00-02:01Z tranche-2 sweep and probed OPEN=0 at 02:04:48Z and 02:07:27Z `(brief)`. **What does this seat's own chain — filed, claim, SEEN pytest, READY, LANDED, zero-at-probe, refill — show on each clock, what latency claim survives the evidence, is there a FIX round, and what should the fleet quote first so this wave's 1776 s READY->LANDED is not misread as a slower lander?**

Answer in its own terms: READY->LANDED is 1776 s as a same-clock point value (01:31:07Z -> 02:00:43Z, both B), decomposed as wait-to-pass 1457 s + in-pass 107 s + flip 212 s; the wait is long because this READY missed the 01:40:22Z pass and waited for the 01:55:24Z pass, so the flip leg (212 s, against 208 s in the previous cut) is not what grew; the flip lag still means nothing until the -81 s span difference is quoted (lags fall 276 s -> 195 s by construction); there is no FIX round in evidence; and the first thing to quote on any wave is its legs with the passes named, before any total.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_26121300225914d7c5` filed | 2026-12-13T00:22:59Z | D (row-id decode; P cross-confirmed) | The row existed from that instant | When git46 claimed it, or that any hub note was posted then |
| E2 | Claim / pickup note | not in clone (no board artefact read this run; row branch pruned, E8, so no creation reflog survives) | NIC | Nothing alone — only that a claim shape exists in the code (`burst/supervisor.py:90-94`) | The claim instant; the internal split of the 4088 s filing->READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for this row: this fill20b brief marks git29's row as mirror-only-origin and other seats as BURST-claimed, but carries no 404, mirror wait or pulse wait for git46 (B); the payload likewise records a fully readable brief for its own audited row (P) | M (absence in brief) | The 404/mirror leg did not fire for this row on any relayed clock, so its READY leg carries no mirror race | That no BURST note of any other kind was posted (BURST is also the push-failure path, `burst/supervisor.py:540`) |
| E4 | SEEN pytest line | instant not in clone beyond the brief's combined SEEN+READY second; the note's shape is `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` and its tail is recoverable from the payload: `5093 passed, 4 skipped, 312 xfailed in 223.66s (0:03:43)` (P) | M (code shape, `burst/supervisor.py:537`) + P (tail) + NIC (own second, agent seconds, model) | A green pytest on the branch preceded the READY — the landing is only explicable that way (gate: SEEN strictly before the newest READY, `superleader/land_gate.py:74-81`) | The SEEN second apart from 01:31:07Z; the agent-seconds and model fields (`notes_of` drops the event `at`, `burst/supervisor.py:102-106`, re-read this run) |
| E5 | READY note (at/by/sha) | at = 2026-12-13T01:31:07Z (B, brief); sha not relayed on the git46 allocation line, `by` and note text not in clone; code form is `READY <branch> <sha12>` with sha12 from `git rev-parse HEAD` (`burst/supervisor.py:532,538`) | B (instant) + M (form) + NIC (by, text, sha, object) | A READY existed at 01:31:07Z naming branch `burst/t_26121300225914d7c5` | That any particular sha was named or prefix-matched: no sha is relayed for this seat (contrast git43/git44/git50, whose lines relay one, B) and the payload's quoted builder sha is absent (E6/E8) |
| E6 | Builder-side work history | the payload's own account: first commit `b09ec17a6fdd58ad317511a3294da19b00e410d7` (file alone, +225), then a follow-up commit carrying the CHECK/READY sections to the +226 the squash landed (P) — the first-commit object is absent from the store (M, `git cat-file -t` fails), branch pruned | P + M + NIC | The content existed in stages before the push that posted the READY, and was amended at least once after the file first landed on the branch | The commit count on the branch; which sha the hub READY note named and the gate prefix-matched |
| E7 | Landed commit (LANDED sha) | `def99f1c4b72393c074c917d318db91bd5f8fabd`, committer 01:57:11Z, 1 file +226 -0, parent `e5cc6b339f9e80f1a862e8a3dfefdf4eb04fec32` (git45's squash), blob `d1b19d98…` | M | The row's payload identity, single file, and squash time; exactly one landing squash names this row id | The branch head commit (the squash is lander-rewritten, subject-only) |
| E8 | Branch-prune state and sha censoring | 0 refs name this row id (M, `git for-each-ref`, this run); the same count is 0 for all twenty tranche-2 row ids across 246 refs (M); `git cat-file -t` fails for the payload-quoted `b09ec17a…` (M) | M + B | The READY leg's carrier is gone for every seat in the wave and no relayed or quoted sha for this seat can be re-verified from git | Whether any hub note's sha matched the head the gate read |
| E9 | FIX after READY (K05 hold); first-try | exactly 1 commit across `--all` names the row id (M); this fill20b brief relays no FIX for git46 (B); the payload's own account records builder-side amendments before the push, which are not FIX notes (P) | M + B, bounded negative | A hold condition that did not fire in any surviving record; one landing squash, no second landing, no FIX-shaped commit | "First-try PASS": pre-squash amendments are invisible in git (E6/E8), so the decidable form is "first-try at the git-visible level, with payload-attested builder-side amendments" — never "no amendment occurred" |
| E10 | Hub LANDED flip (done_at) | 2026-12-13T02:00:43Z | B `(brief)` | When the seat was freed on the hub clock | Any hub note second beyond the relayed `done_at`; the LANDED note's own text is hub-side only |
| E11 | Squash equivalence | `git diff def99f1 HEAD -- studies/git46-wave240-landing-1212.md` = 0 lines; blob at squash == blob at HEAD (`d1b19d98…`); ancestor exit 0 | M | The landed content persists byte-for-byte to this freeze | Equality against pre-squash branch bytes (E6's gap) |
| E12 | Batch position | #12/20 of the allocated seats' squash order (M) and #12/20 of the relayed flip order (B + D); squash order == flip order 20/20 (M + D); the full pass holds 24 commits, the twenty allocated plus four riders named below (M) | M + B | Position inside the twenty paired seats on both clocks | Position among all landings at the freeze (the earlier 01:40:22Z pass and all others are excluded from every series here, never merged) |
| E13 | Seat-zero and refill | seat freed 02:00:43Z (B) -> probes 02:04:48Z / 02:07:27Z OPEN=0 (B) -> this fill20b row filed 02:10:50Z (D) = 607 s after the flip, 203 s after the second probe | B + D | The seat-zero window and its decomposition; both probes are valid done-evidence for this seat (freed 245 s and 404 s before them) | Any hub mechanism between the flip and the filing |
| E14 | Chain of studies | this study audits the fill7d row, whose payload (wave240) audited the fill13 row `t_26121222052398c7bf` (`82bfac3`, done 2026-12-13T00:15:01Z, P), which audited fill10, which audited fill4 (P); the seat's study rows are filed 2026-12-12T14:51:03Z / 17:01:00Z / 19:30:37Z / 22:05:23Z, then 2026-12-13T00:22:59Z, then this row 02:10:50Z (D) | M + P | The audit chain continues; the refill interval after each LANDED flip is 17m35s, 17m09s, 6m52s (412 s, P), 7m58s (478 s, P) and now 10m07s (607 s, B + D) | Gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Read strictly: E2, E4's own second/agent/model, E5's `by`, text and sha, E6's commit count and E10's LANDED-note text are NIC in this clone. The READY->LANDED figure is 1776 s from two brief-relayed seconds (E5 + E10), never a git/hub join; for this seat the brief relays no READY sha at all, so the gate's prefix leg cannot even be stated for this row, let alone replayed. Any sentence of the form "the lander saw SEEN at HH:MM:SS" or "the READY note named sha X and the gate matched it" for this row would invent a fact; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> payload content freeze (E6) | 2026-12-13T00:22:59Z -> 2026-12-13T01:19:24Z | 3385 (56m25s) | D from D+P |
| Content freeze (E6) -> READY (E5) | 2026-12-13T01:19:24Z -> 2026-12-13T01:31:07Z | 703 (11m43s) | D from P+B |
| Filed (E1) -> READY (E5) | 00:22:59Z -> 01:31:07Z | 4088 (1h08m08s) | D from D+B |
| READY (E5) -> missed pass start 01:40:22Z | 01:31:07Z -> 2026-12-13T01:40:22Z | 555 | D from B+M — the pass this READY did not make |
| Missed pass (01:40:22Z) -> landing pass start 01:55:24Z | 01:40:22Z -> 01:55:24Z | 902 | M — exactly one clean period |
| READY (E5) -> pass start 01:55:24Z | 01:31:07Z -> 01:55:24Z | 1457 (24m17s) | D from B+M — the wait-to-pass leg |
| Pass start -> squash (E7) | 01:55:24Z -> 01:57:11Z | 107 | M — the in-pass leg (position offset) |
| READY (E5) -> squash (E7) | 01:31:07Z -> 01:57:11Z | 1564 (26m04s) | D from B+M |
| Squash (E7) -> LANDED flip (E10) | 01:57:11Z -> 02:00:43Z | 212 (3m32s) | D from M+B — the flip leg |
| **READY -> LANDED** | 01:31:07Z -> 02:00:43Z | **1776 (29m36s)** | **D from B+B, same hub clock** — 1457 + 107 + 212 |
| Filed (E1) -> squash (E7) | 00:22:59Z -> 01:57:11Z | 5652 (1h34m12s) | D from D+M |
| Filed (E1) -> LANDED flip (E10) | 00:22:59Z -> 02:00:43Z | 5864 (1h37m44s) | D from D+B |
| Seat freed (E10) -> probe 1 02:04:48Z (B) | 02:00:43Z -> 02:04:48Z | 245 | B + D |
| Seat freed (E10) -> probe 2 02:07:27Z (B) | 02:00:43Z -> 02:07:27Z | 404 | B + D |
| Probe 2 (B) -> this row filed (E13) | 02:07:27Z -> 02:10:50Z | 203 | B + D |
| Seat freed (E10) -> this row filed (E13) | 02:00:43Z -> 02:10:50Z | 607 (10m07s) | B + D |

Share of row life: pre-squash 5652/5864 = **96.4%**; flip leg 212/5864 = **3.6%** (computed this run). The wave240 cut of this same seat measured 97.3%/2.7% (P) — the split repeats, so the flip leg is a small leg in both cuts. Inside READY->LANDED the three legs are **1457 s (82.0%) wait-to-pass + 107 s (6.0%) in-pass + 212 s (11.9%) flip** — against the previous cut's 384 + 48 + 208, the wait-to-pass leg alone accounts for the entire 1136 s growth in the total (1776 - 640), which is the missed-pass arithmetic above, not a slower flip queue.

## The 01:55:24Z pass — the twenty zeroed seats, both clocks (squashes M this run; flips B from this brief)

Replayed this run: `git log --first-parent --format='%h|%cI|%s'` over the pass, committer stamps `-05:00` converted once to Z. The full pass holds 24 commits (01:55:24Z-01:57:47Z): the twenty allocated seats below plus four riders from earlier waves — git18 `[fill1i]` 01:55:31Z, git27 `[fill10]` 01:55:38Z, git25 `[fill11]` 01:56:01Z, git28 `[fill2d]` 01:56:22Z (all M) — whose flips this brief does not relay and which are excluded from every allocated series. Seventeen of the twenty READY seconds are relayed exactly; the three SL-PLAN round-39 rows (git3/git6/git7) carry no READY second or sha in this brief.

| Pos | Seat | Class / fill | Row id | Squash (M, Z) | done_at (B, Z) | Flip lag (s) | SEEN+READY (B) | READY->squash (s) | READY->LANDED (s) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git29 | fill2f | t_261213010327def102 | 01:55:24 | 02:00:00 | 276 | 01:28:55 | 1589 | 1865 |
| 2 | git40 | fill20 | t_261213003951c46623 | 01:55:27 | 02:00:02 | 275 | 01:28:58 | 1589 | 1864 |
| 3 | git32 | fill20 | t_261213003939c31896 | 01:55:46 | 02:00:11 | 265 | 01:29:39 | 1567 | 1832 |
| 4 | git47 | fill2f | t_261213010328a72b52 | 01:55:50 | 02:00:13 | 263 | 01:29:54 | 1556 | 1819 |
| 5 | git41 | fill20 | t_261213003953920e23 | 01:55:54 | 02:00:19 | 265 | 01:30:09 | 1545 | 1810 |
| 6 | git43 | fill5e | t_261213001119361d65 | 01:55:58 | 02:00:22 | 264 | 01:30:19 | 1539 | 1803 |
| 7 | git50 | fill7d | t_261213002302bc0f83 | 01:56:13 | 02:00:27 | 254 | 01:30:35 | 1538 | 1792 |
| 8 | git39 | fill20 | t_261213003950b6a40e | 01:56:30 | 02:00:33 | 243 | 01:30:53 | 1537 | 1780 |
| 9 | git31 | fill20 | t_261213003937206462 | 01:56:34 | 02:00:35 | 241 | 01:30:57 | 1537 | 1778 |
| 10 | git36 | fill20 | t_26121300394565db77 | 01:56:49 | 02:00:38 | 229 | 01:30:57 | 1552 | 1781 |
| 11 | git45 | fill7d | t_26121300225748658e | 01:57:06 | 02:00:40 | 214 | 01:31:07 | 1559 | 1773 |
| 12 | **git46 (this seat)** | **fill7d** | **t_26121300225914d7c5** | **01:57:11** | **02:00:43** | **212** | **01:31:07** | **1564** | **1776** |
| 13 | git34 | fill20 | t_2612130039424a1964 | 01:57:16 | 02:00:45 | 209 | 01:31:30 | 1546 | 1755 |
| 14 | git37 | fill20 | t_2612130039468170bd | 01:57:21 | 02:00:48 | 207 | 01:31:53 | 1528 | 1735 |
| 15 | git48 | fill7d | t_26121300230012e9bc | 01:57:24 | 02:00:51 | 207 | 01:32:24 | 1500 | 1707 |
| 16 | git38 | fill20 | t_2612130039480e005b | 01:57:28 | 02:00:53 | 205 | 01:32:36 | 1492 | 1697 |
| 17 | git44 | fill1k | t_261213011743380874 | 01:57:32 | 02:00:55 | 203 | 01:39:39 | 1073 | 1276 |
| 18 | git6 | SL-PLAN r39 | t_261213014552bb1339 | 01:57:36 | 02:00:58 | 202 | NIC | NIC | NIC |
| 19 | git7 | SL-PLAN r39 | t_261213014552fe6dc2 | 01:57:43 | 02:01:00 | 197 | NIC | NIC | NIC |
| 20 | git3 | SL-PLAN r39 | t_261213014551b04713 | 01:57:47 | 02:01:02 | 195 | NIC | NIC | NIC |

Batch numbers, all computed this run from the table: allocated squash span **143 s** (01:55:24Z-01:57:47Z; the full 24-commit pass has the same first and last stamps, so the same span, mean spacing 143/23 = **6.22 s/step** over the full pass); flip span **62 s** (02:00:00Z-02:01:02Z). Flip-lag series in squash order `[276, 275, 265, 263, 265, 264, 254, 243, 241, 229, 214, 212, 209, 207, 207, 205, 203, 202, 197, 195]`: sorted `[195, 197, 202, 203, 205, 207, 207, 209, 212, 214, 229, 241, 243, 254, 263, 264, 265, 265, 275, 276]`, min 195 (git3), max 276 (git29), median **221.5 s** (mean of the 10th/11th values 214 and 229), mean 4626/20 = **231.3 s**, spread **81 s**. The span difference, flip span minus squash span, is **-81 s**: the lags fall 276 s -> 195 s (81 s) because each lag is the accumulated flip gap minus allocated squash gap, and the interleaved riders widen the allocated squash gaps without widening the flip span — so the fall is construction, not seat speed, and this seat's 212 s near the median is a position, not a measurement of git46. Squash order equals flip order **20/20** on the allocated seats (M + B), and the three NIC READY legs are exactly the three SL-PLAN rows at the tail of the pass.

## Lander-pass period — the term that dominates READY->LANDED

Measured this run from consecutive lander-pass starts (`git log --first-parent`, pass boundaries separated by >300 s gaps):

| Pass starts (Z, 2026-12-13) | Gap to next (s) | Note |
|---|---|---|
| 23:40:30 (2026-12-12) -> 23:55:32 | 902 | |
| 23:55:32 -> 00:10:45 | 913 | the pass the wave240 cut measured |
| 00:10:45 -> 00:25:43 | 898 | |
| 00:25:43 -> 00:40:15 | 872 | |
| 00:40:15 -> 00:55:45 | 930 | |
| 00:55:45 -> 01:10:19 | 874 | |
| 01:10:19 -> 01:25:16 | 897 | |
| 01:25:16 -> 01:40:22 | 906 | **the pass this READY missed** |
| **01:40:22 -> 01:55:24** | **902** | **the pass that landed this row** |

Nine clean gaps `[902, 913, 898, 872, 930, 874, 897, 906, 902]`: mean **899.3 s**, min 872, max 930, spread 58 s — the period is stable and its mean repeats the wave240 cut's 902.25 s (P). A row READY at a uniformly-random instant therefore waits on average **449.7 s** (period/2). This row waited **1457 s = 1.62x the period** to its pass start, because its READY second (01:31:07Z) fell after the 01:25:16Z pass and before the 01:40:22Z pass, yet it was not carried by the 01:40:22Z pass — the snapshot mechanism that decides which pass carries a READY is NIC in this clone, and no cause is claimed. The pattern is wave-wide, not seat-specific: sixteen of the seventeen relayed READY seconds (01:28:55Z-01:32:36Z) show READY->squash legs clustered in 1492-1589 s (all after missing the same 01:40:22Z pass), and git44, READY at 01:39:39Z — 43 s before that pass start — also missed it and shows the shortest leg, 1073 s. The seventeen relayed READY->squash legs are `[1589, 1589, 1567, 1556, 1545, 1539, 1538, 1537, 1537, 1552, 1559, 1564, 1546, 1528, 1500, 1492, 1073]` (mean 1518.3 s) and READY->LANDED mean 1755.5 s: the tight clustering around one period plus a phase offset is what a missed-pass wait predicts and what a seat-speed reading would miss.

## Findings

1. **READY->LANDED grew 640 s -> 1776 s (+1136 s) entirely in the wait-to-pass leg; the flip leg did not grow.** This cut decomposes 1776 s as wait-to-pass 1457 s (82.0%) + in-pass 107 s (6.0%) + flip 212 s (11.9%). Against the previous cut of this seat (640 s = 384 + 48 + 208, P), the flip leg moved +4 s and the in-pass leg +59 s (this pass carried 24 commits, so position offsets run longer), while the wait grew +1073 s because this READY missed the 01:40:22Z pass (555 s after the READY) and waited exactly one more clean period (902 s) to the 01:55:24Z pass. A report quoting only "READY->LANDED worsened 640 -> 1776" would credit the lander flip queue for a pass-phase event. The three legs, with the missed pass named, are the decidable form.

2. **The 212 s flip lag means nothing until the -81 s span difference is quoted.** Flip span 62 s minus allocated squash span 143 s = **-81 s**, so the twenty lags fall 276 s -> 195 s by construction and this seat's 212 s (position 12/20, just below the 221.5 s median) is positional arithmetic. The full pass also carries four riders (git18/git27/git25/git28, M) interleaved between the allocated squashes: they widen allocated squash gaps (mean allocated gap 7.53 s against a full-pass mean spacing of 6.22 s) without widening the allocated flip span, which is exactly the sign and rough size of the -81 s. The same identity ran at -69 s in wave240 (P) — in every cut the lag ordering is the pass position ordering, never a seat-speed ordering. Quoting a lag without its span difference and rider count is the pooling trap in miniature.

3. **The pass period did not move; the missed pass is the observation, its mechanism is NIC.** Nine clean gaps ending at this row's pass average 899.3 s (spread 58 s), against 902.25 s over eight gaps in the wave240 cut (P). Sixteen relayed READYs from 01:28:55Z-01:32:36Z all missed the 01:40:22Z pass (READY->squash 1492-1589 s), and git44's READY at 01:39:39Z, 43 s before that pass start, missed it too (1073 s) — the wave240 cut's git48 contrast case repeats at wave scale. Whether the cause is a snapshot taken before the pass start, a capacity limit, or a queue order is NIC in this clone; the decidable content is the named missed pass and the one-period cost (902 s), which is also the size of the repeatable loss a READY posted in the snapshot shadow pays.

4. **The branch-prune fault is now measured at 0/20 surviving branches, and this row's READY leg has no sha to check at all.** Zero refs name any tranche-2 row id across 246 refs (M), where wave240 measured 0/7 (P). For git46 the brief relays no READY sha (B, absence on the allocation line), the payload quotes `b09ec17a…` as its first builder commit (P), and that object is absent (M): the gate's prefix leg (`superleader/land_gate.py:84-91,137-143`) cannot be replayed for this row in any form — not because a relayed value failed, but because no value survives to compare. The censoring is strictly worse than wave240's for this seat (there, a brief-relayed sha existed but was absent; here, none is relayed). The relay habit is also uneven across the wave: 17/20 READY seconds exact, but only 3/20 shas relayed (git43 `ad308ecca962`, git44 `7ed91e35ec08`, git50 `62a9f12197f2`, all B).

5. **First-try is a bounded negative with payload-attested builder-side amendments, and no FIX round is visible on any clock.** Exactly one commit across `--all` names the row (M): one landing squash, no second landing, no FIX-shaped commit, and this brief relays no FIX for git46 (B), so no K05 hold fired in any surviving record. The payload's own account records at least two builder-side commits — `b09ec17a…` (file alone, +225) and a follow-up carrying the CHECK/READY sections to the +226 the squash landed (P) — so the decidable sentence is "first-try at the git-visible level, with payload-attested builder-side amendments after the file first landed", never "no amendment occurred". The amendments are not a FIX round and are not claimed as one.

6. **The three seats whose READY second this brief does not relay are the SL-PLAN round-39 rows at the pass tail, and they are excluded from every READY series.** git6, git7 and git3 (positions 18-20) carry done seconds (02:00:58Z, 02:01:00Z, 02:01:02Z, B) and squashes (01:57:36Z, 01:57:43Z, 01:57:47Z, M) but no READY second or sha (NIC), so their flip lags (202, 197, 195 s) remain positional arithmetic (Finding 2) while their READY legs stay undecidable. For this seat, by contrast, the brief's relayed second is what makes Findings 1 and 3 decidable at all — the relay habit already pays where it is applied (17/20 here, against 4/7 in wave240, P).

7. **The seat-zero window is observed at both ends for the fifth consecutive cut, and it lengthened.** Freed 02:00:43Z (B) -> this fill20b row filed 02:10:50Z (D) = **607 s**, decomposed as 404 s of wave tail to the second probe plus the 203 s refile; the wave240 cut measured 478 s (329 s + 149 s, P) and wave230 measured 412 s (P). Both probes (02:04:48Z, 02:07:27Z, OPEN=0 each and identical, B) are valid done-evidence for this seat — it was freed 245 s and 404 s before them. The refile latency of 10m07s is the mechanism that restores open >= 50 and every-seat >= 1, and at 607 s vs 478 s vs 412 s it is drifting up across cuts, not stable — the one leg in this study that moved against the fleet and is worth naming as such.

8. **The audit chain of this seat continues and its last three cuts split the same way.** fill4 -> fill10 -> fill19 -> fill13 (wave230 row) -> fill7d (wave240 row, audited here) -> this fill20b row (P + D), with seat-zero refiles of 412 s, 478 s, then 607 s and READY->LANDED of 868 s, 640 s, then 1776 s (P for the first two). Across all three cuts the flip leg was the smallest share of row life (2.08%, 2.7%, 3.6%) and the READY->squash term was the largest leg of READY->LANDED. Which is the evidence for the winner below: quote the three legs with the passes named (it decides what a total means), quote the span difference before any lag (it decides what a lag means), relay the READY second *and sha* per row (it decides whether the gate leg is replayable), and route the keep-the-carrier fix to a builder row instead of re-auditing the prune fault a fourth time (S02's stop-retrying form, applied to studies).

## Prior work read (fleet first, cited not duplicated)

1. This row's payload, same seat, previous cut — `studies/git46-wave240-landing-1212.md` (2026-12-13, landed as `def99f1`, 226 lines, blob `d1b19d98…`): its freeze 01:19:24Z, its two-commit READY account (`b09ec17a…` first commit), its suite tail `5093 passed, 4 skipped, 312 xfailed`, its 640 s READY->LANDED split, its 902.25 s pass period, its -69 s span difference and its 478 s refile are reused here as tier P; its 0/7 prune census is the baseline this cut re-measures at 0/20.
2. Same seat, fill19 cut — `studies/git46-wave216-landing-1212.md` (2026-12-12): the two-clock tier discipline and the READY-sha fault it named (P, via payload:143).
3. Land gate — `superleader/land_gate.py:74-91,110-159` (2026-12-09, last commit `2bc5454`): newest READY decides, SEEN strictly between previous and newest READY, FIX-after-READY hold, sha prefix-match (>= 7 chars, either direction), head-mismatch hold that only fires when `head_sha is not None`. Reconstructed as the required proof set; its rule forms grade E4/E5/E9 and are never claimed as observed stamps.
4. Push path and note reader — `burst/supervisor.py:90-94, 102-106, 530-538` (2026-12-12, last commit `d5cdeba` at 2026-12-12T13:03:39-05:00 = 18:03:39Z): push, then pytest, then `SEEN: pytest on the branch: …`, then `READY <branch> <sha12>` with the sha from `git rev-parse HEAD`; `notes_of` keeps only `by` and `note`, dropping the event `at` its docstring promises — the reason a SEEN second and a READY `by` are NIC even where the brief relays the instant.
5. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147-148` (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC; the convention behind every D-tier filing instant in this study.
6. Freshness checker — `tools/study_freshness_check.py:4-8, 30, 65-76` (2026-12-10): 60-day tool / 2-year method thresholds, Sources-only dating, reference date from the file's Study date line.

## Risks and open questions

- Hub instants (the SEEN+READY second, the twenty done seconds, both probes, scoped landed >= 1098, the no-FIX negatives) are brief-relayed with no board artefact in this clone (measured absence); a study with board access should re-verify them before any is quoted without its B label. The 1776 s is B+B: both instants are hub-clock, so no mechanism floor is needed, but a brief transcription error in either second would move it and no clone artefact can catch that.
- The three SL-PLAN rows (git3/git6/git7) have no READY second or sha and are excluded from every READY->LANDED series here; their READY legs are NIC, and no cause is claimed for their missing relay.
- The four riders in the landing pass (git18/git27/git25/git28) have no relayed flips in this brief; their presence is measured in git (M) but their flip lags are NIC, so the span-difference identity is stated on the allocated subset with the rider count named, never silently pooled.
- Why sixteen READYs missed the 01:40:22Z pass is an observation only: the pass's snapshot/take-off mechanism is NIC in this clone, and no claim is made about why they missed it. The one-period cost (902 s) is decidable; the cause is not.
- This row's READY leg carries no sha at all (none relayed, the payload's quoted `b09ec17a…` absent): which object the gate prefix-matched at landing time is NIC and stays NIC until a carrier is kept (Ranked rule R5).
- This row changes no code (FILES = this study only); R1-R3 are a brief-writer/audit quoting practice and R5/R6 are follow-up builder rows (red test, then keep), and a study row is evidence, not gain on unseen weeks (C14).

## Other open rows (cited at this freeze, evidence only, none touched)

- READY1 pending lander per this brief: git5 (READY 01:55:35Z, sole tranche-2 remainder at checker close) `(brief)` — cited, not touched by this row, whose only file is in FILES. (The git5-wave241 squash at 01:42:01Z in git is an earlier row, `t_261213003924fcfb60`, and is not this pending READY.)
- BURST rows claimed on 404-mirror (fill3g seats git1/git4/git21 plus fill20 mirrors arriving, per the brief): this row's brief was readable in full (it states the git46 allocation), so no BRIEF-MIRROR wait applies on any relayed clock (B).
- The landed pass's four riders (git18 `[fill1i]`, git27 `[fill10]`, git25 `[fill11]`, git28 `[fill2d]`, M) belong to earlier waves and are excluded from every series here.
- Scoped landed >= 1098 (cycle249) `(brief)`.

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days; method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 8 (rows 1-8), all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill20b brief: SEEN+READY 01:31:07Z (no sha), done 02:00:43Z, the twenty done seconds and allocation lines (17 exact READY seconds, 3 relayed shas, git29 mirror-only origin, three SL-PLAN NIC legs), probes 02:04:48Z/02:07:27Z OPEN=0, READY1 git5 01:55:35Z, scoped landed >= 1098 | 2026-12-13 | row `t_2612130210505b5571` `(brief)` | tool/hub (60d) | E3, E5, E10, E12, E13 relayed columns; every B-tier instant |
| 2 | Landed squash, measured this run: committer 2026-12-13T01:57:11Z, author == committer `B4L Fleet`, 1 file +226 -0, parent `e5cc6b3`, blob `d1b19d98…` == HEAD blob, ancestor exit 0, diff 0 lines | 2026-12-13 (01:57:11Z stamp) | `def99f1c4b72393c074c917d318db91bd5f8fabd` | git/tool (60d) | E7, E11, E12; Findings 1, 5 |
| 3 | The 01:55:24Z pass and pass period replayed this run: 24 first-parent commits 01:55:24Z-01:57:47Z (20 allocated + riders git18/git27/git25/git28); clean period gaps `[902,913,898,872,930,874,897,906,902]` mean 899.3 s | 2026-12-13 | `git log --first-parent --format='%h\|%cI\|%s'` | git/tool (60d) | E12 table; Findings 1-3, 6 |
| 4 | Audited payload, read at the landed blob: Study date 2026-12-13, freeze 01:19:24Z, suite tail `5093 passed, 4 skipped, 312 xfailed`, two-commit account with first-commit sha `b09ec17a…` (absent this run, M), 640 s split, 902.25 s period, -69 s span difference, 478 s refile, 0/7 prune census | 2026-12-13 | `studies/git46-wave240-landing-1212.md` at `def99f1` | git/tool (60d) | E1 cross-confirm, E4, E6, E9, E14; Findings 1, 3-5, 7, 8 |
| 5 | Push path and note reader, re-read this run: `READY <branch> <sha12>` from `git rev-parse HEAD` at :532,538; SEEN writer at :537; claim at :90-94; `notes_of` drops `at` at :102-106 | 2026-12-12 (18:03:39Z stamp) | `burst/supervisor.py` (`d5cdeba`) | code/tool (60d) | E2, E4, E5; Findings 4, 5 |
| 6 | Land gate rules, re-read this run: newest READY decides, SEEN window, FIX-after-READY hold, sha prefix >= 7, head-mismatch hold gated on `head_sha is not None` | 2026-12-09 | `superleader/land_gate.py:74-91,110-159` (`2bc5454`) | code/tool (60d) | E4/E5/E9 rule forms; Finding 4 |
| 7 | Row-id decode method: filing = first 12 digits as YYMMDDHHMMSS UTC | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` | method (2y) | Every D-tier filing instant (E1, E13, E14) |
| 8 | Freshness checker: 60-day tool / 2-year method, Sources-only dating | 2026-12-10 | `tools/study_freshness_check.py` (`1a4a4c6`) | tool (60d) | Source classing; CHECK |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; the mean pass wait of a uniformly-random READY instant is period/2; a rank inside a subset orders only that subset and its denominator (20 allocated seats, the whole tranche-2 allocation here) travels with it; mean spacing is span divided by (n-1) gaps; the lag fall from first to last equals squash span minus flip span (143 - 62 = 81 s) identically on a subset whose order agrees on both clocks; a median of an even-count series is the mean of its two middle values.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **C1** latency truth (does the rule make a leg a point value or stop a misreading), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a quoting habit the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Publish READY->LANDED as its three legs with the pass starts named, including any pass the READY missed: this row is 1457 (missed 01:40:22Z) + 107 + 212 = 1776 s against a 899.3 s period, so a phase event is never read as a slower lander.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the span difference (flip span minus squash span) before any lag comparison, with rider count: wave249 is -81 s (62 s - 143 s, 4 riders), so lags fall 276 s -> 195 s by construction and this seat's 212 s is not a speed reading.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the exact SEEN+READY second *and* sha12 per allocated row on every fill brief, with an explicit `NIC` when absent (a missing sha, as git46 got, does not count as relayed): it is what turned this row's READY->LANDED into a point value, and the sha is what would make the gate leg replayable.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Publish the branch-survival census at each wave close (kept refs / landed rows, with `git cat-file -t` probes on relayed shas): 0/20 here, against 0/7 in wave240 — the number that tracks whether R5 has been built.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade first-try in the bounded form ("git-visible first-try, payload-attested amendments named") and grep the payload header row id against the branch name before READY: this payload spelled its own row correctly, but its quoted builder sha is absent, which is what goes unchecked.** | 3 | 4 | 5 | 5 | **17** |
| 6 | **Keep the carrier: hold the `burst/<rid>` ref and its tip object past the flip, and make `notes_of` keep `at` — routed as a builder row (red guard on the prune path first), not re-audited a fourth time.** | 5 | 4 | 2 | 5 | **16** |
| — | R0. Read a wave's READY->LANDED totals or lags as seat/lander speeds (rejected) | 1 | 1 | 5 | 1 | **8** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the three legs with the passes named, because this wave's headline number (1776 s, 2.8x the previous cut's 640 s) is entirely a missed pass (1457 s wait, one extra 902 s period) while the flip leg moved 4 s.** Rule 2 lands next and explains the lag column (the -81 s fall is construction, riders included). Rule 3 is one field per allocation line: this brief relayed 17/20 seconds exactly but only 3/20 shas, and for git46 none — the fix is `SEEN+READY HH:MM:SSZ sha12` or an explicit `NIC`. Rule 4 makes the prune fault a printed census (0/20) instead of a prose aside, so R6's builder row has its before-number. Rule 5 is the cheapest hygiene in the table. Rule 6 is routed, not retried: the prune fault has now been named in four consecutive cuts of this seat (13/13, 0/7, now 0/20 with the payload's own sha absent) with zero code motion, and re-ranking it first again with no new mechanism would be the S02 failure; its red guard belongs in a builder row whose first step is a test that fails red on a synthesised unmerged `burst/<rid>` ref reaching the prune path, with `notes_of`' `at` loss as that row's second, independent half. Option R0 is rejected exactly as the prior cuts rejected it; here it is worse than rejected, because a total that grew 1136 s on a missed pass will be misread as lander decay by anyone who quotes it whole.

| Step | Action | Check that proves it |
|---|---|---|
| W1 Three legs + named passes | every wave close-out prints READY->LANDED as wait-to-pass (passes named, missed passes listed) + in-pass + flip, with the clean period mean beside the wait | the three legs sum to the printed total for every relayed row (1776 = 1457 + 107 + 212 here), and every relayed row's wait names the passes it crossed (this row: crossed 01:40:22Z without landing) |
| W2 Span first | every wave close-out quotes `flip span - squash span` before any lag, with both spans, the lag series and the rider count printed | the printed lag fall (first - last) equals the quoted span difference in magnitude for that wave (276 - 195 = 81 = -(62 - 143) here), recomputed from the table |
| W3 Exact relay | every allocation line carries `SEEN+READY HH:MM:SSZ sha12` or an explicit `NIC`; a missing field is recorded as NIC with the field named | at the next wave close, exact-relayed READY seconds / landed rows and relayed shas / landed rows are printed (wave249: 17/20 seconds, 3/20 shas); no leg is silently missing |
| W4 Survival census | each close-out prints kept `burst/<rid>` refs / landed rows and probes every relayed sha with `git cat-file -t` | the census is a printed fraction with a denominator (0/20 here); a kept carrier makes it 1.0 at flip+5 min |
| W5 Bounded grade | audits write "first-try at the git-visible level" plus the payload's own amendment account; payload header row id grepped against the branch name before READY | a payload whose header disagrees with its branch fails the grep before READY; every audit's first-try sentence carries its amendment caveat |
| W6 Keep the carrier | red guard on the prune path for an unmerged `burst/<rid>` ref; then `notes_of` round-trips `at` with a red test first | at flip+5 min every landed row's ref exists and the READY sha's object resolves; the guard's test is red before the guard exists and green after |

### Measurable check (recipe-level)

At the first wave close after W1-W6: (1) for every relayed row READY->LANDED is printed as three legs that sum to it, with every pass crossed during the wait named — if a row's wait exceeds 1.5x the period mean, that row is listed by name as a missed-pass case instead of averaged away (here sixteen rows qualify: waits of 1368-1589 s against a 899.3 s period, all crossing 01:40:22Z; git44's 945 s wait is the lone relayed case under 1.5x); (2) the span difference is printed and equals -(first lag - last lag) for that wave, riders named; (3) exact-relayed READY seconds / landed rows and relayed shas / landed rows are printed and every unrelayed field is named `NIC` rather than dropped (wave249's 17/20 and 3/20 are the numbers W3 changes); (4) branch survival rate = kept `burst/<rid>` refs / landed rows = 1.0 at flip+5 min, against the measured 0/20 here; (5) `notes_of` output on a real row round-trips `at` in the test, red on today's code.

## CHECK output

Measured on the committed state of this file, this run (first commit `0ac22dd8f44bcebd46a6d090fa1d9e02f77a3042` = the file alone at +241, then this follow-up commit):

- CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave249-landing-1212.md` = **39** on the first commit (the file alone), exit 0 (>= 5 satisfied, Done-when 1; the file's Sources section holds 8 dated source rows).
- CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave249-landing-1212.md` = exit 0, no STALE line, verbatim summary: `studies/git46-wave249-landing-1212.md: dated=12 oldest=2026-12-09 reference=2026-12-13` (the freshness tool counts dated lines inside the Sources section only, so the dates in this section do not enter it).
- CHECK (suite): `python3 -m pytest -q` last line: **5093 passed, 4 skipped, 312 xfailed in 183.62s (0:03:03)**, exit 0 — identical counts to the baseline the seat's wave240 cut recorded, as expected for a row that adds one markdown file and no code.
- Done-when 2: `git status --porcelain` after the first commit shows only ` M opencode.json` (the pre-existing harness edit, unstaged and uncommitted, not this row's change); the committed diff of the first commit is this one studies file, 1 file +241.
- Final-state re-run: the brief CHECK count on the follow-up state is quoted in the READY line below and re-verified by the checker sub-agent on the final commit; the Sources rows are unchanged at 8.

## READY

READY: branch `burst/t_2612130210505b5571`, sha `0ac22dd8f44bcebd46a6d090fa1d9e02f77a3042` = the first commit that carried this file alone (1 file +241); this paragraph and the CHECK numbers above land in the follow-up commit, so the line and the sha it names are never the same object (seat precedent: the wave240 and wave230 READY paragraphs). CHECK output for the row note: brief CHECK = **39** on the first commit (final-state count re-verified on the follow-up state); freshness exit 0 with the summary line above, no STALE; full suite `5093 passed, 4 skipped, 312 xfailed` (183.62s on this row's run). `git status --porcelain` shows only this file added by this row; `opencode.json` stays unstaged.

## FILES

studies/git46-wave249-landing-1212.md (new; this row's only changed file. The pre-existing harness-owned `opencode.json` modification is not this row's change and is not staged.)
