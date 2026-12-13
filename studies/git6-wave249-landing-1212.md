# git6 wave249 landing: audited row `t_261213014552bb1339` filed 2026-12-13T01:45:52Z -> SEEN+READY **not relayed (NIC)** -> squash `e3047f9` 01:57:36Z -> LANDED 02:00:58Z — READY->LANDED is therefore not a point value this cut: it is bracketed at 906 s maximum (the whole filed->flip life) against a 202 s flip leg (position 18/20, inside the -81 s span fall 276 s -> 195 s), because the three SL-PLAN round-39 seats are exactly the three whose allocation lines carry no READY second and no sha; the payload is not a study but two plan briefs (E-c6, F-c13, 2 files +30) deleted by Feed `325df53` at 02:01:05Z, 209 s after the squash; exactly one commit names the row, no FIX is relayed, and 0/20 tranche-2 branches survive across 228 refs

Study date: 2026-12-13
Seat: git6 · Audited row: `t_261213014552bb1339` (SL-PLAN round 39, areas E F: plan the next 20 rows; its payload is `docs/next_rows/E-c6-finish-line-endpoint.md` + `docs/next_rows/F-c13-one-goal-one-source.md`) · This (fill20b, cycle249 replacements) row: `t_261213021025507b66`
Slug: `git6-wave249-landing-1212` · File: `studies/git6-wave249-landing-1212.md`
Vehicle landed by the audited row: `docs/next_rows/E-c6-finish-line-endpoint.md` + `docs/next_rows/F-c13-one-goal-one-source.md` (squash `e3047f909b4bd1ed06bc7f7aa59fe791c9908904`, 2 files +30 -0, blobs `661ab409e377cc590a82b005ed3f7bee796dd456` and `c4b612fdc70727cbe17a093211338bcd0a5859cd`, measured this run)

FILES: studies/git6-wave249-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this clone (measured this run: `tools/` lists `study_freshness_check.py` only), so this note lives in this file per the seat's wave38/39/204/230/240/241 and wave249-sibling precedent.

- **ASKS:** One new file `studies/git6-wave249-landing-1212.md` for seat git6: audit its own just-landed row `t_261213014552bb1339` (brief-stated done 2026-12-13T02:00:58Z, SL-PLAN round 39, one of the twenty seats zeroed by the 02:00-02:01Z tranche-2 sweep and probed OPEN=0 at 02:04:48Z and 02:07:27Z) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's previous cut (`studies/git6-wave241-landing-1212.md`, READY->done a 1016 s point value, read this run), the sibling wave249 cut that replayed the same pass (`studies/git46-wave249-landing-1212.md`, read in full), the landed squash itself (`e3047f9`, areas E F, measured this run), the Feed commit that consumed the payload (`325df53`), the land gate (`superleader/land_gate.py:74-91,110-159`, 2026-12-09), the push path (`burst/supervisor.py:530-540`, 2026-12-12), and the freshness checker (`tools/study_freshness_check.py`, 2026-12-10). No new tool. What is new this cut: (a) git6's vehicle changes kind — plan briefs, not a study — and the blobs survive only at the squash after Feed deletes the files; (b) unlike the seat's previous two cuts, no READY second is relayed at all, so READY->LANDED degrades from a point value (1016 s, 862 s) to a filed-life bracket (<= 906 s); (c) this row filed *after* the 01:40:22Z pass, so the missed-pass term that dominates the sibling cuts cannot be claimed for it in either direction.
- **DATA:** Brief clocks (B): done 02:00:58Z, probes 02:04:48Z/02:07:27Z OPEN=0 identical zero-set, scoped landed >= 1098 (cycle249), READY1 pending git5 (READY 01:55:35Z); the git6 allocation line relays **no** SEEN+READY second and **no** sha (same for git3/git7). Measured this run (M), local freeze 2026-12-13T03:03:32Z, HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z), branch `burst/t_261213021025507b66`: squash `e3047f9` (parent `828c859`, author == committer `B4L Fleet <fleet@b4l.invalid>` 2026-12-12T20:57:36-05:00 = 01:57:36Z, 2 files +30, blobs above), ancestor of HEAD; Feed `325df53` (2026-12-12T21:01:05-05:00 = 02:01:05Z) deletes both payload files; exactly 1 commit `--all` names the row id; 0 refs name it across 228 refs, and 0 for each of the twenty tranche-2 row ids. No board artefact read this run (no `.db`/`.sqlite` in this clone), so claim, SEEN tail, READY at/by/sha and LANDED-note text are NIC, never filled. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py:30`); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) measure the squash (identity, blobs, parent, ancestor) and its Feed deletion; (3) build the chain table with tiers and freeze times; (4) bracket READY->LANDED from filed-life 906 s and name why no point value exists; (5) replay the pass position (18/20) and the -81 s span identity; (6) measure the seat-zero window; (7) rank lessons with the relay fix first; (8) commit only this file, run the brief CHECK, the freshness tool and the full suite, record outputs in a follow-up commit; (9) READY line with branch/sha + CHECK output.
- **DONE-10/10:** stand-down measured (slug absent, RED for the brief CHECK before the write); every hub instant labelled (brief) with its clock; READY->LANDED shipped as a bracket (<= 906 s filed life, 202 s flip leg), never as a point value and never joined across clocks without labels; first-try stated in bounded form with the one-commit census; >= 5 dated sources inside thresholds (brief `grep -cE` and freshness exit 0); ranked recipe with a named winner, first step first, measurable; `git status` after commit shows only `studies/git6-wave249-landing-1212.md` added by this row — the pre-existing harness `opencode.json` edit stays unstaged; READY line carries branch + a real sha; full suite green with its last line quoted.

## Stand-down (Done-when 0)

Measured this run: `studies/git6-wave249-landing-1212.md` is absent (`test -e` fails; `ls studies/*wave249*` lists the 17 sibling files, no git6) and no commit in this clone creates it, so no same-file landing stands this row down. The row proceeds.

## Freeze times

- Local: 2026-12-13T03:03:32Z (`date -u`, this run) at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z).
- Audited row filed: 2026-12-13T01:45:52Z (D, row-id decode `261213014552`; cross-confirmed by the squash subject naming row `t_261213014552bb1339`, M).
- SEEN+READY note: **not relayed for git6** — no second, no sha on the allocation line (B, absence; NIC for the note itself).
- Landed squash applied: 2026-12-13T01:57:36Z (M, committer stamp of `e3047f9`, 2026-12-12T20:57:36-05:00).
- LANDED flip (done_at): 2026-12-13T02:00:58Z (B, this row's fill20b brief).
- Payload consumed: Feed `325df53` at 2026-12-13T02:01:05Z (M, committer stamp 2026-12-12T21:01:05-05:00) deletes both payload files.
- Wave: squashes 01:55:24Z-01:57:47Z (M, this run; allocated seats plus four riders); flips 02:00:00Z-02:01:02Z (B, the twenty relayed done seconds).
- Leader probes: 2026-12-13T02:04:48Z and 02:07:27Z, OPEN=0 each, identical zero-set (B).
- This fill20b row filed: 2026-12-13T02:10:25Z (D, row-id decode `261213021025`).

## Provenance key

**M** = measured in git/code this run (freeze above) · **B** = brief-relayed hub clock, no live board read claimed (no board artefact in this clone, measured) · **D** = derived by subtraction/decode from quoted clocks · **P** = quoted by a landed payload · **NIC** = not in clone, named and never filled.

## Question

git6's SL-PLAN round-39 row `t_261213014552bb1339` is brief-stated done at 2026-12-13T02:00:58Z, in the pass that zeroed twenty seats 02:00:00Z-02:01:02Z, probed OPEN=0 at 02:04:48Z and 02:07:27Z `(brief)`. **What does this seat's own chain — filed, claim, SEEN pytest, READY, LANDED, Feed consumption, zero-at-probe, refill — show on each clock, what latency claim survives when the READY second and sha were never relayed, is there a FIX round, and what should the fleet do first so the next SL-PLAN cut is auditable at all?**

Answer in its own terms: filed->squash is 704 s (01:45:52Z D -> 01:57:36Z M) and squash->flip is 202 s (M + B), so the whole filed life is 906 s and READY->LANDED can only be bracketed inside it (<= 906 s; >= 202 s only on the gate's SEEN->READY->squash order) — no point value is decidable, unlike this seat's previous cuts (1016 s in wave241, P); the 202 s flip lag is position 18/20 arithmetic inside the -81 s span fall, not a speed; there is no FIX round in evidence; and the first fleet action is to relay `SEEN+READY HH:MM:SSZ sha12` or an explicit `NIC` on *every* allocation line, SL-PLAN lines included.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_261213014552bb1339` filed | 2026-12-13T01:45:52Z | D (row-id decode; M cross-confirmed by squash subject) | The row existed from that instant, 330 s after the 01:40:22Z pass start (M pass replay) | When git6 claimed it, or that any hub note was posted then |
| E2 | Claim / pickup note | not in clone (no board artefact this run; row branch pruned, E8) | NIC | Nothing alone — only that a claim shape exists in code (`burst/supervisor.py:93-94`) | The claim instant; any split of the 704 s filing->squash leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for git6: the fill20b brief marks git29 mirror-only-origin and other seats BURST-claimed, but carries no 404/mirror/pulse wait for git6 (B) | M (absence in brief) | No mirror race is on any relayed clock for this row | That no BURST note of any other kind posted (BURST is also the RED-tests path, `burst/supervisor.py:540`) |
| E4 | SEEN pytest line | instant and tail not in clone and not relayed; code form `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)`, written only when pytest exits 0 (`burst/supervisor.py:530-537`) | M (code form) + NIC (own second, tail, agent seconds, model) | A green branch pytest preceding READY is the only form the lander would carry (gate: SEEN strictly before newest READY, `superleader/land_gate.py:74-81,146-147`) | The SEEN second apart from the squash order; the tail — the payload's own DONE WHEN demanded `python3 -m pytest -q` pass (P at squash blob) but no tail survives |
| E5 | READY note (at/by/sha) | at = **NIC** (no second relayed for git6, B absence); sha = **NIC** (none relayed); code form `READY <branch> <sha12>` from `git rev-parse HEAD` (`burst/supervisor.py:532,538`) | B (absence) + M (form) + NIC (at, by, text, sha, object) | A READY existed before the gate could land the row — the squash is explicable only that way | Any READY->LANDED point value; that a particular sha prefix-matched (no sha survives to compare, E8) |
| E6 | Builder-side work history | the payload at the squash is complete in one landing: 2 plan files, 15 lines each, +30 -0 (M, `git show e3047f9`); no builder commit is quoted inside the payload (unlike the sibling study payloads) | M + NIC | Content existed in final form at the squash; the two briefs name exam cases C6 (finish-line endpoint) and C13 (one goal, one source) with target files `skills/superleader/references/verification-landing.md` and `.../memory-playbook.md` (P at blob) | Commit count on the pruned branch; which sha the READY named |
| E7 | Landed commit (LANDED sha) | `e3047f909b4bd1ed06bc7f7aa59fe791c9908904`, committer 01:57:36Z, 2 files +30 -0, parent `828c859ca4a14163f49ae7c5c901b2e17f0aa502`, blobs `661ab409…` / `c4b612fd…` | M | The row's payload identity, its two files, and squash time; exactly one landing squash names this row id (E9) | The branch head commit (the squash is lander-rewritten, subject-only) |
| E8 | Branch-prune state | 0 refs name this row id across 228 refs (M, this run); 0 for each of the twenty tranche-2 row ids (M, this run) | M + B | The READY leg's carrier is gone wave-wide and no relayed sha for this seat exists to re-verify even in principle | Whether any hub note's sha matched the head the gate read |
| E9 | FIX after READY (K05 hold); first-try | exactly 1 commit across `--all` names the row id (M, this run); the fill20b brief relays no FIX for git6 (B); the payload completes its own DONE WHEN in a single squash (M) | M + B, bounded negative | No K05 hold fired in any surviving record; one landing, no second landing, no FIX-shaped commit | "First-try PASS" at builder level: pre-squash amendments are invisible (E6/E8); decidable form is "first-try at the git-visible level" |
| E10 | Hub LANDED flip (done_at) | 2026-12-13T02:00:58Z | B `(brief)` | When the seat was freed on the hub clock | Any hub note second beyond the relayed `done_at`; the LANDED note's text is hub-side only |
| E11 | Payload consumption (Feed) | `325df5331888150e7be391e2b932b7100c932c67` at 02:01:05Z deletes all 4 round-39 plan files (142 lines) after filing them as board rows, "4 planned briefs filed as board rows, 0 dropped" (M, subject + diff) | M (git clock) | The payload's purpose completed 209 s after its squash (01:57:36Z -> 02:01:05Z) and 7 s after the hub flip (B->M pair, labelled) — the files' brief headroom was consumed, not lost | The hub seconds at which the four board rows appeared (no board read) |
| E12 | Batch position | #18/20 of the allocated seats' squash order (M) and #18/20 of the relayed flip order (B + D); squash order == flip order 20/20 (M + D, sibling replay cross-checked this run); git6 is the first of the three trailing SL-PLAN rows (git6, git7, git3) | M + B | Position inside the twenty paired seats on both clocks | Position among all landings at the freeze (the 01:40:22Z pass and the 02:10:23Z pass are excluded from every series here) |
| E13 | Seat-zero and refill | seat freed 02:00:58Z (B) -> probes 02:04:48Z / 02:07:27Z OPEN=0 (B) -> this fill20b row filed 02:10:25Z (D) = 567 s after the flip, 178 s after the second probe | B + D | The seat-zero window and its decomposition; both probes are valid done-evidence (freed 230 s and 389 s before them) | Any hub mechanism between flip and filing |
| E14 | Chain of studies | this study audits an SL-PLAN row, not a study row: the seat's audit chain ran wave230 (fill1e, READY point leg 862 s) -> wave241 (fill13, READY->done 1016 s = 782 + 234, position 14/20, P) -> this cut (SL-PLAN r39, READY NIC) -> this fill20b row (P + D) | M + P | The audit continues across a vehicle change; the READY leg was a point value in both previous cuts and is NIC in this one — the regression is in the relay, not in the seat | Gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Read strictly: E2, E4's second/tail, E5 entirely (at/by/text/sha), and E10's LANDED-note text are NIC in this clone. Any sentence of the form "git6's READY->LANDED was N seconds" or "the READY named sha X" for this row would invent a fact; this study writes neither.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> 01:40:22Z pass start | 01:40:22Z -> 2026-12-13T01:45:52Z | -330 (filed 330 s *after* that pass started) | D from D+M — this row could not have ridden the 01:40:22Z pass at all |
| Filed (E1) -> landing pass start 01:55:24Z | 01:45:52Z -> 01:55:24Z | 572 | D from D+M — the first pass after filing |
| Pass start -> squash (E7) | 01:55:24Z -> 01:57:36Z | 132 | M — the in-pass leg (position 18/20 offset) |
| Filed (E1) -> squash (E7) | 01:45:52Z -> 01:57:36Z | 704 (11m44s) | D from D+M |
| Squash (E7) -> Feed consumption (E11) | 01:57:36Z -> 02:01:05Z | 209 | M — both git stamps |
| Squash (E7) -> LANDED flip (E10) | 01:57:36Z -> 02:00:58Z | 202 (3m22s) | D from M+B — the flip leg |
| **Filed -> LANDED flip** | 01:45:52Z -> 02:00:58Z | **906 (15m06s)** | **D from D+B — the ceiling on READY->LANDED** |
| READY -> LANDED | READY at NIC (E5) -> 02:00:58Z (B) | **NIC as a point value; <= 906 s** (READY cannot precede filing); >= 202 s only on the gate order SEEN->READY->squash (`land_gate.py:146-147` decides before the squash exists) | bracket, tier-labelled |
| Seat freed (E10) -> probe 1 (B) | 02:00:58Z -> 02:04:48Z | 230 | B + D |
| Seat freed (E10) -> probe 2 (B) | 02:00:58Z -> 02:07:27Z | 389 | B + D |
| Probe 2 (B) -> this row filed (E13) | 02:07:27Z -> 02:10:25Z | 178 | B + D |
| Seat freed (E10) -> this row filed (E13) | 02:00:58Z -> 02:10:25Z | 567 (9m27s) | B + D |

Share of row life: filed->squash 704/906 = **77.7%**; flip leg 202/906 = **22.3%** (computed this run). Unlike the study-row seats (96%+ pre-squash for git46, P), a plan row filed mid-interval has a short life by construction — filed 572 s before its pass — so the life-share split is a filing-phase fact, not a lander-speed fact. The missed-pass story that dominates the sibling cuts **does not apply here in either direction**: this row was filed after the 01:40:22Z pass started, so it missed nothing; whether its READY made any snapshot inside the 01:55:24Z pass is NIC (E5).

## The 01:55:24Z pass — the twenty zeroed seats, both clocks (squashes M this run; flips B from this brief)

Replayed this run (`git log --first-parent` over the pass, committer stamps `-05:00` converted once to Z; cross-checked against the sibling git46 replay): the full pass holds 24 commits (01:55:24Z-01:57:47Z), the twenty allocated seats plus four riders — git18 `[fill1i]` 01:55:31Z, git27 `[fill10]` 01:55:38Z, git25 `[fill11]` 01:56:01Z, git28 `[fill2d]` 01:56:22Z (all M) — whose flips this brief does not relay. Seventeen of the twenty READY seconds are relayed exactly; the three SL-PLAN round-39 rows (git3/git6/git7) carry no READY second or sha.

| Pos | Seat | Class / fill | Row id | Squash (M, Z) | done_at (B, Z) | Flip lag (s) | SEEN+READY (B) | READY->LANDED (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | git29 | fill2f | t_261213010327def102 | 01:55:24 | 02:00:00 | 276 | 01:28:55 | 1865 |
| 2 | git40 | fill20 | t_261213003951c46623 | 01:55:27 | 02:00:02 | 275 | 01:28:58 | 1864 |
| 3 | git32 | fill20 | t_261213003939c31896 | 01:55:46 | 02:00:11 | 265 | 01:29:39 | 1832 |
| 4 | git47 | fill2f | t_261213010328a72b52 | 01:55:50 | 02:00:13 | 263 | 01:29:54 | 1819 |
| 5 | git41 | fill20 | t_261213003953920e23 | 01:55:54 | 02:00:19 | 265 | 01:30:09 | 1810 |
| 6 | git43 | fill5e | t_261213001119361d65 | 01:55:58 | 02:00:22 | 264 | 01:30:19 | 1803 |
| 7 | git50 | fill7d | t_261213002302bc0f83 | 01:56:13 | 02:00:27 | 254 | 01:30:35 | 1792 |
| 8 | git39 | fill20 | t_261213003950b6a40e | 01:56:30 | 02:00:33 | 243 | 01:30:53 | 1780 |
| 9 | git31 | fill20 | t_261213003937206462 | 01:56:34 | 02:00:35 | 241 | 01:30:57 | 1778 |
| 10 | git36 | fill20 | t_26121300394565db77 | 01:56:49 | 02:00:38 | 229 | 01:30:57 | 1781 |
| 11 | git45 | fill7d | t_26121300225748658e | 01:57:06 | 02:00:40 | 214 | 01:31:07 | 1773 |
| 12 | git46 | fill7d | t_26121300225914d7c5 | 01:57:11 | 02:00:43 | 212 | 01:31:07 | 1776 |
| 13 | git34 | fill20 | t_2612130039424a1964 | 01:57:16 | 02:00:45 | 209 | 01:31:30 | 1755 |
| 14 | git37 | fill20 | t_2612130039468170bd | 01:57:21 | 02:00:48 | 207 | 01:31:53 | 1735 |
| 15 | git48 | fill7d | t_26121300230012e9bc | 01:57:24 | 02:00:51 | 207 | 01:32:24 | 1707 |
| 16 | git38 | fill20 | t_2612130039480e005b | 01:57:28 | 02:00:53 | 205 | 01:32:36 | 1697 |
| 17 | git44 | fill1k | t_261213011743380874 | 01:57:32 | 02:00:55 | 203 | 01:39:39 | 1276 |
| 18 | **git6 (this seat)** | **SL-PLAN r39** | **t_261213014552bb1339** | **01:57:36** | **02:00:58** | **202** | **NIC** | **NIC (<= 906 bracket)** |
| 19 | git7 | SL-PLAN r39 | t_261213014552fe6dc2 | 01:57:43 | 02:01:00 | 197 | NIC | NIC |
| 20 | git3 | SL-PLAN r39 | t_261213014551b04713 | 01:57:47 | 02:01:02 | 195 | NIC | NIC |

Batch numbers: allocated squash span **143 s** (01:55:24Z-01:57:47Z); flip span **62 s** (02:00:00Z-02:01:02Z); span difference **-81 s**, so the twenty lags fall 276 s -> 195 s by construction (mean 231.3 s, median 221.5 s, P replay cross-checked this run). This seat's 202 s is the 18th value in that fall — positional arithmetic, not a git6 speed reading. Squash order equals flip order **20/20**. The only three NIC READY legs are the three trailing SL-PLAN rows — this seat included — and they are excluded from every READY series in this study.

Pass period, re-measured this run from pass starts (`git log --first-parent`, boundaries at >300 s gaps): starts at 01:10:19Z, 01:25:16Z, 01:40:22Z, 01:55:24Z give gaps 897, 906, **902** s into this row's pass (mean of the nine clean gaps ending here 899.3 s, P cross-checked). The next start after this pass is 02:10:23Z (gap 899 s, M) — the pass that carried the C/D plan rows was already in flight when this fill20b row was filed (02:10:25Z, D).

## Findings

1. **READY->LANDED has no point value for this seat, and the 906 s ceiling is the decidable replacement.** The allocation line relays no READY second and no sha (B, E5), the branch is pruned (0 refs, M, E8), and no payload quotes a builder sha (M, E6) — three independent censorings, worse than the sibling study seats where at least the second was relayed. What survives: filed->flip = 906 s (D+B), so READY->LANDED <= 906 s, with the 202 s flip leg as the labelled floor only under the gate's SEEN->READY->squash order. This seat's previous two cuts both shipped point values (862 s, P wave230; 1016 s, P wave241) — the loss is in this wave's relay habit for SL-PLAN lines, not in the seat. Any fleet table that prints a READY->LANDED mean over "20 seats" this wave is silently averaging 17 point values; the honest denominator is 17, with 3 NIC named.

2. **The missed-pass term does not apply to this row — in either direction.** git46's 1776 s grew on a missed 01:40:22Z pass (P). git6 filed at 01:45:52Z, 330 s *after* that pass started (D+M), so it could never have ridden it; its first train was the 01:55:24Z pass, 572 s after filing. Whether its (NIC) READY made that pass's snapshot is unknowable; what is decidable is that no extra 902 s period can be charged or credited to this row. Filing phase, not lander speed, sets this row's short 906 s life — the mirror image of the sibling cuts' finding.

3. **The 202 s flip lag is the -81 s span fall at position 18/20, nothing more.** Flip span 62 s minus squash span 143 s = -81 s; lags fall 276 s -> 195 s by construction, riders interleaved (git18/git27/git25/git28, M) widen allocated squash gaps without widening the flip span. Quoting "git6 flipped in 202 s, faster than git29's 276 s" would be quoting pass position as seat speed — the pooling trap in miniature, already named by this seat's wave241 cut and re-measured here.

4. **The vehicle changed kind, and Feed consumption is part of the chain.** The audited row landed two 15-line plan briefs (exam cases C6 and C13, targets `verification-landing.md` / `memory-playbook.md`, P at the squash blobs), not a study. 209 s later (M) Feed `325df53` filed all four round-39 briefs as board rows and deleted the files ("0 dropped"). Consequence for auditing: the payload survives *only* as blobs `661ab409…` / `c4b612fd…` at `e3047f9` — quoting "the file at HEAD" for this row is impossible, and every future audit of an SL-PLAN row must read at the squash, not at HEAD (the opposite of the study-row seats, whose blob-at-HEAD check worked).

5. **First-try is a bounded negative; no FIX leg is visible on any clock.** Exactly one commit `--all` names the row (M); no second landing, no FIX-shaped commit, brief relays no FIX (B) — so no K05 hold fired in any surviving record. Builder-side intermediate commits are NIC (branch pruned, E8; no payload-quoted sha, E6), so the decidable sentence is "first-try at the git-visible level", never "no amendment occurred". The plan payloads also carry no READY stanza of their own (M, read at blobs) — plan rows never claimed their own landing proof in-file, which is exactly why the missing relay (Finding 1) leaves nothing to audit.

6. **The prune fault repeats at 0/20 with a worse twist for plan rows.** Zero refs name any tranche-2 row id across 228 refs (M, this run; wave249 siblings measured 0/20 at 246 refs, P). For study seats the payload at least quotes a dead builder sha to probe; for git6 no sha is relayed *and* none is quoted — the gate's prefix leg (`superleader/land_gate.py:84-91,140-143`) cannot be replayed even as a failure. The censoring is total for the three SL-PLAN seats.

7. **The seat-zero window is observed at both ends again, and this refill (567 s) is shorter than the sibling git46 cut's 607 s (P).** Freed 02:00:58Z (B) -> probes 230 s/389 s later (B) -> this row filed 02:10:25Z (D) = **567 s**, decomposed 389 s of wave tail to probe 2 + 178 s refile. Both probes are valid done-evidence for this seat. The refile leg (178 s vs git46's 203 s, P) is the mechanism restoring open >= 50 and every-seat >= 1; nothing in it is anomalous.

8. **What this seat's last three cuts jointly prove.** wave230: a relayed READY second with a dead sha (862 s leg decidable, gate leg not). wave241: both legs relayed, 1016 s decomposes cleanly, first-try bounded. wave249: neither leg relayed — the audit loses its latency leg entirely while filed-life, flip position, Feed consumption and refill all stay decidable. The variable across cuts is the brief's relay completeness (17/20 seconds, 3/20 shas this wave, B), and it is the one term the fleet controls at zero cost. That is the winner below.

## Prior work read (fleet first, cited not duplicated)

1. This seat's previous cut — `studies/git6-wave241-landing-1212.md` (2026-12-13, landed `6429788`): READY->done 1016 s = 782 s + 234 s, position 14/20, no FIX relayed, dead READY sha `164cc27` (P). The point-value baseline this cut regresses from.
2. Same seat, wave230 cut — `studies/git6-wave230-landing-1212.md` (2026-12-12): relayed READY instant 21:44:12Z with an 862 s point leg alongside a dead-pointer READY sha `a2e7070` (P, title line).
3. Same wave, sibling replay — `studies/git46-wave249-landing-1212.md` (2026-12-13, landed `fe98e10`): the full 20-seat table, the 899.3 s clean period, the -81 s span identity, 0/20 prune census, and the three-leg quoting rule (P; re-measured and cross-checked this run where cited as M).
4. Land gate — `superleader/land_gate.py:74-91,110-159` (2026-12-09, `2bc5454`): newest READY decides, SEEN window, FIX-after-READY hold, sha prefix >= 7, head-mismatch hold only when `head_sha is not None`. Rule forms grade E4/E5/E9; never claimed as observed stamps.
5. Push path and note reader — `burst/supervisor.py:90-94,102-106,530-540` (2026-12-12, `d5cdeba`): claim, SEEN-then-READY writers, BURST-on-RED; `notes_of` drops the event `at` — why hub seconds live or die in the brief relay.
6. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147-148` (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC; behind every D-tier filing instant here.
7. Freshness checker — `tools/study_freshness_check.py:30` (2026-12-10): 60-day tool / 2-year method thresholds, Sources-only dating, reference date from the Study date line.

## Risks and open questions

- Hub instants (the twenty done seconds, both probes, scoped landed >= 1098, the no-FIX negatives) are brief-relayed with no board artefact in this clone (measured absence); a study with board access should re-verify them before quoting any without its B label. The 906 s ceiling is D+B: a transcription error in either the filed decode or the done second would move it and no clone artefact can catch it.
- The READY bracket's lower edge (>= 202 s) rests on the gate order SEEN->READY->squash as coded (`land_gate.py:146` decides on the note list before any squash is made); if a lander ever squashed before the READY note posted, even the bracket floor falls. The <= 906 s ceiling needs only READY >= filed.
- Why the three SL-PLAN allocation lines carry no READY second/sha is NIC — the brief itself is the only witness, and it does not say. No cause is claimed; Finding 1 names only the consequence.
- The four riders (git18/git27/git25/git28) have no relayed flips; the span identity is stated on the allocated subset with rider count named, never silently pooled.
- This row changes no code (FILES = this study only); R1/R2 are brief-writer/audit quoting practice and R6 is a follow-up builder row. A study row is evidence, not gain on unseen weeks (C14).

## Other open rows (cited at this freeze, evidence only, none touched)

- READY1 pending lander per this brief: git5 (READY 01:55:35Z, sole tranche-2 remainder at checker close) `(brief)` — cited, not touched. (git5's own SL-PLAN C/D squash `6667148` at 02:10:23Z in git is a different, already-landed row and opens the next pass.)
- BURST rows claimed on 404-mirror (fill3g seats git1/git4/git21 plus fill20 mirrors arriving, per the brief): this row's brief was readable in full, so no BRIEF-MIRROR wait applies on any relayed clock (B).
- The landing pass's four riders (git18/git27/git25/git28, M) belong to earlier waves and are excluded from every series here.
- Scoped landed >= 1098 (cycle249) `(brief)`.

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days; method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 9 (rows 1-9), all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill20b brief: done 02:00:58Z for git6, the twenty allocation lines (17 exact READY seconds, 3 relayed shas, git29 mirror-only origin, three SL-PLAN lines with no READY second/sha), probes 02:04:48Z/02:07:27Z OPEN=0, READY1 git5 01:55:35Z, scoped landed >= 1098 | 2026-12-13 | row `t_261213021025507b66` `(brief)` | tool/hub (60d) | E3, E5, E10, E12, E13 relayed columns; every B-tier instant |
| 2 | Landed squash, measured this run: committer 2026-12-13T01:57:36Z, author == committer `B4L Fleet`, 2 files +30 -0, parent `828c859`, blobs `661ab409…`/`c4b612fd…`, ancestor exit 0 | 2026-12-13 (01:57:36Z stamp) | `e3047f909b4bd1ed06bc7f7aa59fe791c9908904` | git/tool (60d) | E6, E7, E9, E12; Findings 4-6 |
| 3 | Feed consumption, measured this run: committer 2026-12-13T02:01:05Z, deletes the 4 round-39 plan files (142 lines), subject "4 planned briefs filed as board rows, 0 dropped" | 2026-12-13 (02:01:05Z stamp) | `325df5331888150e7be391e2b932b7100c932c67` | git/tool (60d) | E11; Finding 4 |
| 4 | The 01:55:24Z pass and pass period replayed this run: 24 first-parent commits 01:55:24Z-01:57:47Z (20 allocated + riders git18/git27/git25/git28); gaps into this pass 897/906/902 s, clean-period mean 899.3 s (P cross-check); next pass start 02:10:23Z | 2026-12-13 | `git log --first-parent --format='%h\|%cI\|%s'` | git/tool (60d) | E12 table; Findings 2, 3 |
| 5 | This seat's previous cut, read this run: READY->done 1016 s = 782 + 234, position 14/20, first-try bounded, dead sha `164cc27` | 2026-12-13 | `studies/git6-wave241-landing-1212.md` at `6429788` | git/tool (60d) | E14; Findings 1, 8 |
| 6 | Same-wave sibling replay, read in full this run: 20-seat table, -81 s span identity, 899.3 s period, 0/20 census, 17/20s + 3/20 shas relayed | 2026-12-13 | `studies/git46-wave249-landing-1212.md` at `fe98e10` | git/tool (60d) | E12 cross-check; Findings 3, 6, 7 |
| 7 | Push path and note reader, re-read this run: claim :93-94, SEEN/READY writers :537-538, BURST-on-RED :540; `notes_of` drops `at` :102-106 | 2026-12-12 (18:03:39Z stamp) | `burst/supervisor.py` (`d5cdeba`) | code/tool (60d) | E2, E4, E5; Risk 2 |
| 8 | Land gate rules, re-read this run: newest READY decides, SEEN window :74-81,146-147, FIX-after-READY hold :134-137, sha prefix >= 7 :84-91, head hold :140-143 | 2026-12-09 | `superleader/land_gate.py:74-91,110-159` (`2bc5454`) | code/tool (60d) | E4/E5/E9 rule forms; READY bracket floor |
| 9 | Row-id decode method and freshness thresholds: filing = first 12 digits YYMMDDHHMMSS UTC; 60-day tool / 2-year method, Sources-only dating | 2026-12-11 / 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-148` (`ba08c52`); `tools/study_freshness_check.py` (`1a4a4c6`) | method (2y) / tool (60d) | Every D-tier filing instant; Source classing; CHECK |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; a mean pass wait of a uniformly-random READY instant is period/2; a rank inside a subset orders only that subset and its denominator travels with it; the lag fall from first to last equals squash span minus flip span (143 - 62 = 81 s) identically on a subset whose order agrees on both clocks; a bracket [floor, ceiling] from two ordering facts (filed <= READY, READY <= squash) contains every value consistent with them and no point value is claimed inside it; a median of an even-count series is the mean of its two middle values.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **C1** latency truth (does the rule make a leg decidable or stop a misreading), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a quoting habit the fleet already has), **C4** no invented data (brackets/NIC where clocks or relays miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay `SEEN+READY HH:MM:SSZ sha12` — or an explicit `NIC` naming the missing field — on every allocation line, SL-PLAN lines included: this wave relayed 17/20 seconds and 3/20 shas (B), and git6/git7/git3 lost their READY legs entirely; the seat's previous cuts shipped 862 s and 1016 s point values from the same relay.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **When a READY instant is NIC, print the bracket, never a point value and never a silent mean over fewer rows than the denominator: git6's READY->LANDED is <= 906 s (filed life) with the 202 s flip leg labelled, and wave means over this pass divide by 17 with 3 NIC named.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Quote the span difference (flip span minus squash span) before any lag, with rider count: wave249 is -81 s (62 - 143, 4 riders), so lags fall 276 s -> 195 s by construction and git6's 202 s at 18/20 is a position, not a speed.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Audit SL-PLAN (plan-file) rows at the squash blobs, not at HEAD: Feed `325df53` deleted git6's payload 209 s after its squash (M); blobs `661ab409…`/`c4b612fd…` at `e3047f9` are the only surviving carrier, and the Feed subject ("0 dropped") is the consumption proof.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Publish the branch-survival census at each wave close (kept refs / landed rows, `git cat-file -t` probes): 0/20 here at 228 refs — the number that tracks whether R6 has been built; for plan rows it is also the only sha evidence there will ever be.** | 4 | 5 | 5 | 5 | **19** |
| 6 | **Keep the carrier: hold `burst/<rid>` ref + tip past the flip and make `notes_of` keep `at` — routed as a builder row (red guard on the prune path first), not re-audited a fifth cut in a row (S02 form).** | 5 | 4 | 2 | 5 | **16** |
| — | R0. Print a 20-seat READY->LANDED mean for wave249, or a point value for git6 interpolated from neighbours (rejected) | 1 | 1 | 5 | 1 | **8** |

**Winner: rules 1 and 2 tied at 20/20 — DO THIS FIRST: relay the second and sha (or explicit NIC) on every line, and bracket what is still missing.** Rule 1 is the cause-side fix: it costs one field per allocation line and it is the difference between this cut's bracket and the previous cut's 1016 s point value, through no change in the seat. Rule 2 is the audit-side guard for the rows already landed without it: git6's ceiling is 906 s because the whole row lived 906 s (filed 01:45:52Z, 330 s after the prior pass started — Finding 2 — so no missed-pass term can be invented for it either), and a mean over 17 printed as "20 seats" would be the exact invented-number failure this study series exists to stop. Rule 3 explains the lag column. Rule 4 is the new vehicle-specific habit this cut adds: plan payloads are consumed by Feed within minutes, so squash blobs are the audit surface. Rule 5 makes the prune fault a printed fraction. Rule 6 stays routed, not retried: it has been named in wave230, wave241 and both wave249 sibling cuts with zero code motion. R0 is rejected: interpolating git6's READY from git44's 01:39:39Z would fabricate the one leg this row cannot evidence.

| Step | Action | Check that proves it |
|---|---|---|
| W1 Exact relay | every allocation line carries `SEEN+READY HH:MM:SSZ sha12` or explicit `NIC` per missing field; SL-PLAN lines included | at next wave close, relayed seconds / landed rows and relayed shas / landed rows are printed (wave249: 17/20, 3/20); no leg silently missing |
| W2 Bracket, don't point | audits with NIC READY print [flip leg, filed life] labelled by tier pair, and wave means print their true denominator | every printed READY->LANDED mean's denominator equals its point-value count (17 here, 3 NIC named); no interpolated READY anywhere in the table |
| W3 Span first | every wave close-out quotes `flip span - squash span` before any lag, with rider count | printed lag fall (first - last) equals quoted span difference in magnitude (276 - 195 = 81 = -(62 - 143) here), recomputed from the table |
| W4 Squash-blob audit | SL-PLAN rows are audited at `git show <squash>:<file>`; Feed commit named with its stamp | payload blobs quoted resolve at the squash and the Feed deletion commit is named (209 s here); no "file at HEAD" claim for a consumed plan file |
| W5 Survival census | each close-out prints kept `burst/<rid>` refs / landed rows and probes relayed shas | census is a printed fraction with denominator (0/20 here); a kept carrier makes it 1.0 at flip+5 min |
| W6 Keep the carrier | red guard on the prune path for an unmerged `burst/<rid>` ref; `notes_of` round-trips `at`, red test first | at flip+5 min every landed row's ref exists; the guard's test is red before the guard and green after |

### Measurable check (recipe-level)

At the first wave close after W1-W6: (1) relayed READY seconds / landed rows and relayed shas / landed rows are both printed and every unrelayed field is named `NIC` — wave249 baselines 17/20 and 3/20; (2) every READY->LANDED figure is either a point value whose two instants share a clock and are printed, or a labelled bracket whose denominator excludes it from means; (3) the span difference is printed and equals -(first lag - last lag), riders named; (4) every SL-PLAN payload is quoted at its squash blob with its Feed commit named; (5) branch survival = kept refs / landed rows = 1.0 at flip+5 min against the measured 0/20 here.

## CHECK output

Measured on the committed state of this file, this run (first commit `ad7f0ee41f1426398f406e3118c19bfed9e86b67` = the file alone at +223, then this follow-up commit):

- CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave249-landing-1212.md` = **33** on the first commit (the file alone), exit 0 (>= 5 satisfied, Done-when 1; the file's Sources section holds 9 dated source rows).
- CHECK (dating): `python3 tools/study_freshness_check.py studies/git6-wave249-landing-1212.md` = exit 0, no STALE line, verbatim summary: `studies/git6-wave249-landing-1212.md: dated=14 oldest=2026-12-09 reference=2026-12-13` (the freshness tool counts dated lines inside the Sources section only).
- CHECK (suite): `python3 -m pytest -q` last line: **5093 passed, 4 skipped, 312 xfailed in 184.57s (0:03:04)**, exit 0, checker sub-agent run on the first commit — identical counts to the wave baseline, as expected for a row that adds one markdown file and no code.
- Done-when 2: `git status --porcelain` after the first commit shows only ` M opencode.json` (the pre-existing harness edit, unstaged and uncommitted, not this row's change); the committed diff of the first commit is this one studies file.
- Final-state re-run: the brief CHECK count on the follow-up state is quoted in the READY line below and re-verified by the checker sub-agent on the final commit; the Sources rows are unchanged at 9.

## READY

READY: branch `burst/t_261213021025507b66`, sha `ad7f0ee41f1426398f406e3118c19bfed9e86b67` = the first commit that carried this file alone (1 file +223); this paragraph and the CHECK numbers above land in the follow-up commit, so the line and the sha it names are never the same object (seat precedent). CHECK output for the row note: brief CHECK = **33** on the first commit (final-state count re-verified on the follow-up state); freshness exit 0 with the summary line above, no STALE; full suite `5093 passed, 4 skipped, 312 xfailed` (184.57s on this row's run). `git status --porcelain` shows only ` M opencode.json` (pre-existing harness edit, unstaged); this row added only this file.

## FILES

studies/git6-wave249-landing-1212.md (new; this row's only changed file. The pre-existing harness-owned `opencode.json` modification is not this row's change and is not staged.)
