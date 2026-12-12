# git46 wave216 landing: row t_261212170100a9f786 filed 17:01:00Z -> squash `29fded9` 19:10:18Z -> LANDED 19:13:28Z — #5/10 on both clocks in wave 1, flip lag 190 s (the wave-1 maximum), READY->LANDED only a band [190 s, 7948 s] because the row branch is pruned (READY sha NIC for the second consecutive cut), first-try at the git-visible level, and the brief's "20 rows" resolved to 26 landings with git42's 19:40:17Z straggler named

Study date: 2026-12-12
Seat: git46 · Audited row: `t_261212170100a9f786` (SL-GOAL study git46-wave204-landing-1212 [fill10]) · This (fill19, cycle216) row: `t_261212193037fa6be0`
Slug: `git46-wave216-landing-1212` · File: `studies/git46-wave216-landing-1212.md`
Vehicle landed by the audited row: `studies/git46-wave204-landing-1212.md` (commit `29fded9d85326e4d302dd5e26429e02b640c2891`, 1 file +148 -0, lander-rewritten squash)

FILES: studies/git46-wave216-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, 5 parts, written before the first edit; `tools/test_study_door.py` is absent in this clone — measured this run: `ls tools/ | grep -i study` lists `study_freshness_check.py` only — so the note lives in this file per the seat's wave38/39/204 precedents)

- **ASKS:** One new file `studies/git46-wave216-landing-1212.md` for seat git46: audit its own just-landed row `t_261212170100a9f786` (brief-stated done 2026-12-12T19:13:28Z, first of the two 19:13Z/19:28Z waves) — its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency or an honest bound, first-try vs FIX-rounds, its place in the cycle-216 drain, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.

- **BEST:** Reuse-after-audit, study only. Anchors in this clone: this seat's immediately preceding landing audits (`studies/git46-wave204-landing-1212.md` and `studies/git46-wave39-landing-1212.md`, 2026-12-12), the two fill19 siblings already landed (`studies/git23-wave216-landing-1212.md`, `studies/git31-wave216-landing-1212.md`, 2026-12-12), the land gate a lander mirrors (`superleader/land_gate.py:110-159`, 2026-12-09), the note reader that drops the event `at` (`burst/supervisor.py:102-106`, 2026-12-12), and the freshness checker (`tools/study_freshness_check.py`, 2026-12-10). No new tool. What is new this cut: (a) the LANDED sha is git-measurable (wave39's was NIC entirely); (b) the READY leg is unmeasurable for a different reason than wave204's — the row branch is pruned (0 refs name the row), so the seat's READY-sha NIC is now a repeat fault, not a one-off; (c) git23's unresolved F7 "20th row" is resolved here from the post-drain commits; (d) the refill (this row) and the seat-zero window are measured at both ends.

- **DATA:** Measured this run, 2026-12-12, HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`, branch `burst/t_261212193037fa6be0`, local freeze 2026-12-12T21:23:52Z (`date -u` this run). Landed squash `29fded9d85326e4d302dd5e26429e02b640c2891`: author == committer `B4L Fleet <fleet@b4l.invalid>`, both 2026-12-12T14:10:18-05:00 = 19:10:18Z, 1 file `studies/git46-wave204-landing-1212.md` +148 -0, parent `22f5a1d`, ancestor exit 0, blob `4f35c51426fd4d5a808430562f5999d1700da88d` == blob at HEAD, `git diff 29fded9 HEAD -- <file>` = 0 lines. Refs naming the audited row: none (`git for-each-ref` + `git branch -a`, this run) — the row branch is pruned. Commits naming the row id across `--all`: exactly 1. Pass-1 cluster: `git rev-list --first-parent 1e04f00..029d793` = 10 commits, stamps 19:10:08Z-19:10:38Z; pass-2 cluster: 15 commits, 19:25:07Z-19:25:39Z; `1e04f00..HEAD` first-parent = 36 at freeze (10 + 15 + 11 later landings). No board artefact in this clone (measured: `find . -name '*.db' -o -name '*.sqlite*'` returns nothing), so claim/SEEN/READY instants are NIC, never interpolated. Hub instants (done seconds, wave windows, probe, scoped-landed count) are brief-supplied, tier B. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-12.

- **PLAN:** (1) stand-down probe — measured, file absent, proceed; (2) measure the landed commit (identity, stamps, blob, ancestor) and the branch-prune state; (3) build the chain table with tiers and freeze times; (4) replay pass 1 from git and print the wave-1 table with both clocks; (5) bound READY->LANDED with named floors instead of inventing a point; (6) resolve the brief's "20 rows" against the measured drain; (7) rank the lessons with a winner first and a falsifiable check; (8) commit only this file, then run the brief CHECK, the freshness tool and the full suite on the committed state and record their outputs; (9) READY line with branch/sha + CHECK output.

- **DONE-10/10:** stand-down measured (slug absent, `grep -c 216` in studies/ = 2 — git23 and git31 only, both other seats); every hub instant labelled (brief) with its clock; READY->LANDED shipped as a band with both floors named, never a point; the READY-sha NIC is stated as a repeat of the wave204 cut's own F4, not as a PASS; >= 5 dated sources inside thresholds (brief `grep -cE` and freshness exit 0); ranked recipe with a named winner, first step first, measurable; `git status` after commit shows only `studies/git46-wave216-landing-1212.md` added — the pre-existing harness `opencode.json` edit is left unstaged and uncommitted, per the seat's wave38/39/204 precedent; READY line carries branch + a real sha; full suite green with its last line quoted.

## Stand-down (Done-when 0)

Measured this run at 2026-12-12T21:23:52Z: `ls studies/git46-wave216-landing-1212.md` exits 2 (no such file); `ls studies/ | grep -c 216` = 2, and those two are `git23-wave216-landing-1212.md` and `git31-wave216-landing-1212.md` (other seats, already landed at 20:25:28Z and 20:40:25Z). No same-file landing from another row, so this row proceeds.

## Freeze times

- Local: 2026-12-12T21:23:52Z (`date -u`, this run) at HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1` (committer 2026-12-12T20:40:25Z, itself the git31 fill19 study landing).
- Audited row filed: 2026-12-12T17:01:00Z (D, row-id decode `261212170100`; cross-confirmed by the payload's own quoted decode, P).
- Payload content freeze: 2026-12-12T18:42:51Z (P, quoted inside `studies/git46-wave204-landing-1212.md` line 8, verified at the landed blob this run).
- Landed squash applied: 2026-12-12T19:10:18Z (M, committer stamp of `29fded9`).
- LANDED note: 2026-12-12T19:13:28Z (B, this row's fill19 brief, git46 allocation line).
- Wave 1: squashes 19:10:08Z-19:10:38Z (M, this run, 10 commits); flips 19:12:57Z-19:13:43Z (B, the 10 relayed done seconds; span M-arithmetic).
- Wave 2: squashes 19:25:07Z-19:25:39Z (M, this run, 15 commits); flips 19:28:05Z-19:29:20Z (B, the 9 relayed done seconds of this brief; span M-arithmetic).
- Leader probe: 2026-12-12T19:27:43Z OPEN=0 each zeroed seat (B).
- This fill19 row filed: 2026-12-12T19:30:37Z (D, row-id decode `261212193037`).

## Provenance key

**M** = measured in git/code this run (freeze above) · **B** = brief-relayed hub clock, no live board read claimed (no board artefact in this clone, measured) · **D** = derived by subtraction/decode from quoted clocks · **P** = quoted by a landed payload itself · **C** = computed from named inputs · **NIC** = not in clone, named and never filled.

## Question

git46's fill10 row `t_261212170100a9f786` is brief-stated done at 2026-12-12T19:13:28Z `(brief)`, inside the two landing waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z `(brief)` that zeroed nineteen seats and were probed OPEN=0 at 19:27:43Z `(brief)`. **What does this seat's own chain — filed, claim/SEEN, READY, LANDED, zero-at-probe, refill — actually show on each clock, what latency claim survives the evidence, is there a FIX round, and what rule keeps the next wave's READY leg decidable when the row branch is pruned before any audit reaches it?**

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_261212170100a9f786` filed | 2026-12-12T17:01:00Z | D (row-id decode; P cross-confirmed) | The row existed from that instant | When git46 claimed it, or that any hub note was posted then |
| E2 | Claim / pickup note | not in clone (no board db, measured; row branch pruned, so no creation reflog survives) | NIC | Nothing alone — only that a claim shape exists in the code (`burst/supervisor.py`, push path) | The claim instant; the 2h09m18s filing->squash gap's internal structure |
| E3 | SEEN note | occurrence required by the gate given the landing; instant and text not in clone | NIC instant; M rule form (`superleader/land_gate.py:74-81,159`) + B landing | A SEEN sat between the previous READY and the newest one — the landing is only explicable that way | The SEEN second; its pytest tail or agent seconds |
| E4 | READY note (at/by/sha) | at/by not in clone; sha not resolvable (0 refs name the row, measured); the payload's READY paragraph names only the branch `burst/t_261212170100a9f786`, with the sha in the branch commit message (P, verified at the landed blob, lines 144-148) | M (code shape, `burst/supervisor.py:530-537`) + P (branch named) + NIC (at/by/sha) | The push path posts `READY <branch> <sha12>` after a green pytest, so a sha existed on the hub | The sha's value, its instant — `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, verified this run) and the branch that would carry the sha is pruned |
| E5 | Builder-side work history | not in clone — the row branch and its reflog are pruned (no ref, no reflog entry, measured); only the payload's own quoted content freeze 2026-12-12T18:42:51Z survives | NIC + P | The content existed final by 18:42:51Z (P) and was squashed at 19:10:18Z (M) | The number of pre-squash commits or amendments (the wave204 payload's READY line names only the branch; any self-amend tail is invisible, unlike git23's three kept commits) |
| E6 | Landed commit (LANDED sha) | `29fded9d85326e4d302dd5e26429e02b640c2891`, committer 2026-12-12T19:10:18Z, 1 file +148 -0, parent `22f5a1d`, blob `4f35c51426fd4d5a808430562f5999d1700da88d` | M | The row's payload identity, single file, and squash time | The builder head commit (the squash is lander-rewritten, subject-only) |
| E7 | Hub LANDED flip (done_at) | 2026-12-12T19:13:28Z | B `(brief)` | When the seat was freed on the hub clock | Any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | `git diff 29fded9 HEAD -- studies/git46-wave204-landing-1212.md` = 0 lines; blob at squash == blob at HEAD; ancestor exit 0 | M | The landed content persists byte-for-byte to this freeze | Equality against pre-squash branch bytes (E5's gap) |
| E9 | FIX after READY (K05 hold); first-try | exactly 1 commit across `--all` names the row (M); this fill19 brief relays no FIX for git46 (B); pre-squash amendments invisible because the branch is pruned (E5) | M + B, bounded negative | A hold condition that did not fire in any surviving record; one landing squash, no second landing, no FIX-shaped commit | "First-try PASS": a pre-squash amendment or a no-commit FIX would be invisible here — the decidable form is "first-try at the git-visible level" only |
| E10 | Batch position | #5/10 of pass-1 squashes (M); #5/10 of the relayed wave-1 flips (B + D); order agreement 10/10 between the two clocks in wave 1 (M+D, table below) | M + B | Position inside the ten paired seats on both clocks | Position among all 36 landings at freeze; the 26 row-landings outside the brief's 19 are tabulated separately, never merged into this rank |
| E11 | Queue leg (squash->flip) | 19:10:18Z -> 19:13:28Z = 190 s | M + B | The row's own lander wait, the wave-1 maximum of the ten paired seats | How much is lander cadence vs wave selection (hub-side) |
| E12 | READY -> LANDED | band **[190 s, 7948 s]** (mechanism floor = squash->flip 190 s, because the READY must precede the squash the gate landed; clock-safe ceiling = filed->flip 7948 s); P-tightened **[190 s, 1837 s]** if no post-freeze amendment occurred (READY >= the payload-quoted content freeze 18:42:51Z) | D from M+B+P | Both floors named; width 7758 s clock-safe / 1647 s P-tightened | A point value: the READY sha and instant are NIC (E4), so no READY->LANDED point is written anywhere in this study |
| E13 | Seat-zero and refill | seat freed 19:13:28Z (B) -> this fill19 row filed 19:30:37Z (D) = 1029 s = 952 s (flip -> wave-2 last flip 19:29:20Z, B) + 77 s (last flip -> filing, D); probe 19:27:43Z (B) -> filing = 174 s | B + D | The seat-zero window and its decomposition; the probe is valid done-evidence for this wave-1 seat (freed 13m15s before it), unlike the wave-2 seats | Any hub mechanism between the flip and the filing |
| E14 | Chain of studies | this study audits the fill10 row, whose payload audited the fill4 row `t_261212145103d4f533` (`d33d7e1`, done 2026-12-12T16:43:25Z, last flip of that wave 1); the seat's last two cuts both split ~97.6% pre-squash / ~2.4% flip | M + P | The audit chain continues; the split repeats across cohorts | Gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |
| E15 | The brief's "20 rows" vs measured | drain = 25 commits (10 + 15, M); + 1 post-wave straggler `5ac3093` (row `t_2612121722237a94a0`, git42, fill17) at 19:40:17Z (M) = 26 row-landings 19:10:08Z-19:40:17Z; 19 relayed by this brief, 7 unrelayed (6 in-drain other cohorts + this straggler) | M + B | git23's F7 candidate resolved: the 20th row's identity is `t_2612121722237a94a0` and it landed 17m57s after wave-2's last flip | Any cause for the straggler's late landing (hub-side) |

Read strictly: E2, E4's `at`/`by`/sha and E5 are NIC in this clone. The READY->LANDED line is a band (E12), never a point, and the first-try verdict is a bounded negative (E9). Any sentence of the form "the lander saw SEEN at HH:MM:SS" or "READY named sha X" for this row would invent a fact; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> squash (E6) | 17:01:00Z -> 19:10:18Z | 7758 (2h09m18s) | D from M+D |
| Squash (E6) -> LANDED note (E7) | 19:10:18Z -> 19:13:28Z | 190 (3m10s) | M + B |
| Filed (E1) -> LANDED note (E7) | 17:01:00Z -> 19:13:28Z | 7948 (2h12m28s) | B from D+B |
| Payload freeze (E5, P) -> squash (E6) | 18:42:51Z -> 19:10:18Z | 1647 (27m27s) | D from P+M |
| Seat freed (E7) -> this row filed (E13) | 19:13:28Z -> 19:30:37Z | 1029 (17m09s) | B + D |
| Wave-2 last flip (B) -> this row filed (E13) | 19:29:20Z -> 19:30:37Z | 77 | B + D |
| Probe (B) -> this row filed (E13) | 19:27:43Z -> 19:30:37Z | 174 | B + D |
| READY -> LANDED | floor 190 s (mechanism); ceiling 7948 s (clock-safe) / 1837 s (P-tightened, conditional) | **[190, 7948]** width 7758; **[190, 1837]** width 1647 | D — no point exists (E4/E12) |

Share of row life: pre-squash 7758/7948 = **97.61%**; flip leg 190/7948 = **2.39%** (computed this run). The wave204 cut of this same seat measured 97.6%/2.40% (6580 s of 6742 s; 162 s) — the split repeats across cohorts, so the flip leg is the smallest leg in both cuts and effort aimed there moves the total by under 3%.

## Wave-1 table — the ten paired seats, both clocks (squashes M this run; flips B from this brief)

Replayed this run: `git log --first-parent --format=... 1e04f00..029d793`, sorted by committer stamp (all stamps `-05:00`, converted once to Z).

| Pos | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | Flip lag (s) |
|---|---|---|---|---|---|---|---|
| 1 | git35 | wave206 fill17 | t_261212172216075499 | 0cb2b2e | 19:10:08 | 19:12:57 | 169 |
| 2 | git25 | wave204 fill10 | t_2612121700482cb4f1 | 22f5a1d | 19:10:12 | 19:13:06 | 174 |
| 3 | git50 | wave207 fill5b | t_261212173419380b6a | 474470d | 19:10:14 | 19:13:10 | 176 |
| 4 | git47 | SL-X I-s07 | t_26121218155952a8a5 | cca7aaf | 19:10:16 | 19:13:24 | 188 |
| 5 | **git46 (this seat)** | **wave204 fill10** | **t_261212170100a9f786** | **29fded9** | **19:10:18** | **19:13:28** | **190** |
| 6 | git33 | wave206 fill17 | t_2612121722153b1941 | 06e42b8 | 19:10:25 | 19:13:30 | 185 |
| 7 | git22 | wave204b fill5 | t_2612121703512fd3b9 | 463ffa0 | 19:10:27 | 19:13:33 | 186 |
| 8 | git32 | wave204 fill10 | t_261212170052410218 | 2509cec | 19:10:29 | 19:13:36 | 187 |
| 9 | git41 | fill24 | t_26121102222091a7de | e5aae85 | 19:10:32 | 19:13:39 | 187 |
| 10 | git34 | SL-C restart-midturn | t_261212181557a0dbc6 | 029d793 | 19:10:38 | 19:13:43 | 185 |

Batch numbers, all computed this run from the table: squash span **30 s** (19:10:08Z-19:10:38Z), gaps `[4, 2, 2, 2, 7, 2, 2, 3, 6]` (sum 30, median 2 s, mean 30/9 = **3.33 s/step**); flip span **46 s** (19:12:57Z-19:13:43Z), gaps `[9, 4, 14, 4, 2, 3, 3, 3, 4]` (sum 46, median 4 s, mean 46/9 = **5.11 s/step**); cadence divergence **1.53x** (5.11/3.33). Flip-lag series `[169, 174, 176, 188, 190, 185, 186, 187, 187, 185]`: sorted `[169, 174, 176, 185, 185, 186, 187, 187, 188, 190]`, min 169, max **190** (this seat's row), median (185+186)/2 = **185.5 s**, mean 1827/10 = **182.7 s**. Note order equals squash order 10/10 in wave 1 (measured; the git23 study's remark of a wave-1 order quirk is not reproduced in these ten relayed rows — its scope is not decidable from the relayed set, and no cause is claimed). Cross-checks against the landed siblings: git31's published wave-1 gaps `[4, 2, 2, 2, 7, 2, 2, 3, 6]`, spans 30 s / 46 s, ratio 1.53x and min 169 / max 190 all agree; its mean 181.8 s and median 185 s differ from this run's 182.7 / 186.5 by under 2 s (per-row inputs printed above; no cause claimed).

Inter-pass gaps (M, this run): last pass-1 squash 19:10:38Z -> first pass-2 squash 19:25:07Z = **869 s**; last wave-1 flip 19:13:43Z (B) -> first wave-2 flip 19:28:05Z (B) = **862 s** — both match git23's independently published values. Pass-2 squashes measured this run: 15 commits, 19:25:07Z-19:25:39Z (span 32 s, gaps `[2, 2, 4, 2, 3, 2, 2, 2, 2, 2, 3, 2, 2, 2]`, mean 32/14 = 2.29 s/step), of which this brief relays 9 done seconds (19:28:05Z-19:29:20Z); the 6 unrelayed cluster seats (git16, git15, git20, git17, git18, git19 — other cohorts) are excluded from every series here, never interpolated.

## Findings

1. **Git identity is fully available this wave, and the LANDED sha is measured, not relayed.** Squash `29fded9d85326e4d302dd5e26429e02b640c2891` (M): committer 19:10:18Z, 1 file +148 -0, parent `22f5a1d`, ancestor of HEAD, blob identical at HEAD. The contrast with this seat's wave39 cut is total — there HEAD was 41 min newer than the wave and no landed commit was reachable, so every identity leg was NIC. Here the pairing rests on the row id printed in the brief allocation and confirmed by the squash's own subject text `(burst agent git46, row t_261212170100a9f786)`, never on clock proximity.

2. **The READY leg is NIC for the second consecutive cut, and the cause is now measured: the row branch is pruned.** `git for-each-ref` and `git branch -a` return zero refs naming `t_261212170100a9f786` (this run); git31's census for this wave measured 11 of 19 row branches already gone. The wave204 cut of this seat named the same fault in its own F4 ("the READY sha in the commit message claim is false at the landed commit — the squash is subject-only, so the READY sha is NIC again") and this cut repeats it with the branch itself absent, so even the branch-side fallback git23 used (kept tip `c28d825`) is unavailable. READY->LANDED therefore ships as the band [190 s, 7948 s] with both floors named (E12). A second censoring is verified in code and is independent of pruning: `notes_of` drops the event `at` while its docstring promises the board keeps it (`burst/supervisor.py:102-106`, re-read this run; the file's last change 2026-12-12T18:03:39Z postdates every prior study naming the loss).

3. **First-try is a bounded negative, not a PASS.** Exactly one commit across `--all` names the row id: one landing squash, no second landing, no FIX-shaped commit; the fill19 brief relays no FIX for git46 (B). But the pre-squash history that would show self-amendments is pruned (E5), so the decidable sentence is "first-try at the git-visible level" — the same form git23 shipped for its row, where three self-amendments survived only because its branch did not.

4. **The row's life is 97.61% pre-squash; its flip lag 190 s is the wave-1 maximum.** Filed->squash 7758 s, squash->flip 190 s (E6/E7), and the seat's previous cut split 97.6%/2.40% the same way. Within wave 1 the flip cadence (5.11 s/step) runs 1.53x the squash cadence (3.33 s/step); this seat's row is the slowest of the ten paired flips (190 s vs series min 169, mean 182.7). One slow flip among ten is queue cadence, not seat effort — and it is 2.39% of the row's age, so no latency lesson aimed at the flip leg can move the total materially.

5. **The seat-zero window is fully observed at both ends, and the probe is valid for this seat.** Freed 19:13:28Z (B) -> fill19 filing 19:30:37Z (D) = 1029 s, decomposed as 952 s of wave-2 drain plus the 77 s refill; probe 19:27:43Z (B) -> filing 174 s. Because this is a wave-1 seat, its zero predates the probe by 13m15s, so OPEN=0 at 19:27:43Z is sound done-evidence for git46 — the structure the wave204 cut measured for the same wave-1 position. For the nine wave-2 seats the probe is mid-flush (git31's F6) and is not completion evidence; that distinction is not transferable to this row and is not claimed for it.

6. **The brief's "20 rows in two waves" is 26 measured landings, and the 20th row's identity is now resolved.** Drain = 25 first-parent commits (10 + 15, M); plus git42's `t_2612121722237a94a0` (fill17) squashed `5ac3093` at 19:40:17Z (M), 17m57s after wave-2's last flip — outside both briefed windows. This answers git23's F7 ("the 20th row's identity is not resolvable from the clone … named as a candidate, never asserted") with exactly one commit across `--all` naming that row id, and no commit at the 19:26:52Z instant git23 relayed exists this run. A fill brief's wave list is a seat-scoped relay, not the cluster.

7. **The audit chain of this seat continues, and its two most recent cuts share one unresolved leg.** This study audits the fill10 row, which audited the fill4 row `t_261212145103d4f533` (P, its payload's header). Across both cuts the READY leg was NIC — wave204 because the squash is subject-only, wave216 because the branch is pruned — and across both the flip leg was the smallest share of row life. The repeat pattern is the evidence for the winner below: the fix is to keep the carrier (the branch) and publish the band, not to re-audit the fault a third time (S02's stop-retrying form, applied to studies).

## Prior work read (fleet first, cited not duplicated)

1. Same seat, previous cut — `studies/git46-wave204-landing-1212.md` (2026-12-12, landed as `29fded9`, this study's payload): its F4 named the READY-sha NIC at the landed commit; its freeze/READY-line quotes are reused here as tier P; its 97.6%/2.4% split is the comparison for Finding 4.
2. Wave39 cut, same seat — `studies/git46-wave39-landing-1212.md` (2026-12-12): the two-clock tier discipline and the NIC-instead-of-invention rule; the contrast case where no landed commit was reachable at all.
3. Fill19 sibling — `studies/git23-wave216-landing-1212.md` (2026-12-12, `f3f9d4b`): the two-pass drain census, the relayed flip-lag series, the kept-branch method this row could not use (branch pruned), and the F7 question Finding 6 resolves.
4. Fill19 sibling — `studies/git31-wave216-landing-1212.md` (2026-12-12, `6f0e39b`): the wave-1 cadence arithmetic (gaps, 1.53x, min 169 / max 190) this run reproduces, the 11/19 branch-prune census, and the probe-mid-flush reading.
5. Land gate — `superleader/land_gate.py:110-159` (2026-12-09): newest READY decides, SEEN strictly between the previous and newest READY, `FIX after READY` hold, sha prefix-match (>= 7 chars) against the branch head. Reconstructed as the required proof set; its rule forms grade E3/E4/E9 and are never claimed as observed stamps.
6. Push path and note reader — `burst/supervisor.py:102-106` and `:530-537` (2026-12-12): `notes_of` drops the event `at`; the push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha12>` with the sha from `git rev-parse HEAD` — the reason a READY sha existed at all and why its value is unrecoverable here.
7. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-11): the decode convention behind every D-tier filing instant in this study.

## Sources

Reference date: 2026-12-12. Thresholds: tool/code/data 60 days; method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 11 (rows 1-11), all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill19 brief: 19 done seconds (both waves), wave windows, 19:27:43Z probe OPEN=0, scoped landed >= 948, other-open-rows notes | 2026-12-12 | row `t_261212193037fa6be0` `(brief)` | tool/hub (60d) | E7, E10, E13, E15 relayed columns; every B-tier instant |
| 2 | Landed squash, measured this run: committer 19:10:18Z, 1 file +148 -0, parent `22f5a1d`, blob `4f35c514` == HEAD blob, ancestor exit 0, diff 0 lines | 2026-12-12 (19:10:18Z stamp) | `29fded9d85326e4d302dd5e26429e02b640c2891` | git/tool (60d) | E6, E8; Findings 1, 4 |
| 3 | Pass-1 squash cluster measured this run: 10 first-parent commits, 19:10:08Z-19:10:38Z, gaps `[4,2,2,2,7,2,2,3,6]` | 2026-12-12 | `git rev-list --first-parent 1e04f00..029d793` | git/tool (60d) | Wave-1 table; E10, E11; batch numbers |
| 4 | Pass-2 squash cluster measured this run: 15 commits, 19:25:07Z-19:25:39Z | 2026-12-12 | `029d793..3a45066` first-parent | git/tool (60d) | Inter-pass gaps; the 9-of-15 relayed scope |
| 5 | Audited payload, read at the landed blob: header, freeze line (18:42:51Z), READY paragraph (branch only) | 2026-12-12 | `studies/git46-wave204-landing-1212.md` at `29fded9` | git/tool (60d) | E1 cross-confirm, E5, E12 P-tightening, E14, Finding 7 |
| 6 | Fill19 sibling audit: two-pass drain, relayed lag series, F7 open question | 2026-12-12 (20:25:28Z) | `studies/git23-wave216-landing-1212.md` (`f3f9d4b`) | git/tool (60d) | Finding 6 resolution; cross-checks; the kept-branch method |
| 7 | Fill19 sibling audit: wave-1 cadences, lag min/max, 11/19 branch-prune census, probe-mid-flush | 2026-12-12 (20:40:25Z) | `studies/git31-wave216-landing-1212.md` (`6f0e39b`) | git/tool (60d) | Findings 2, 5; cross-check arithmetic |
| 8 | Note reader and push path, re-read this run: `notes_of` drops `at` (:102-106); SEEN then `READY <branch> <sha12>` (:530-537) | 2026-12-12 (18:03:39Z stamp) | `burst/supervisor.py` | code/tool (60d) | E3, E4; Finding 2 |
| 9 | Land gate rules: newest READY decides, SEEN window, FIX-after-READY hold, sha prefix >= 7 | 2026-12-09 | `superleader/land_gate.py:110-159` | code/method (60d tool rule) | E3/E9 rule forms; Finding 3 |
| 10 | Row-id decode method | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2y) | Every D-tier filing instant (E1, E13) |
| 11 | Study freshness checker: 60-day tool / 2-year method thresholds, Sources-only dating | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) | Age classes; dated tally; the CHECK below |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled M+B with its pair printed; the mechanism floor of a READY->LANDED band is the squash stamp because the gate lands only the sha the READY names; a rank inside a subset orders only that subset and its denominator (10 paired seats, not 36 landings) travels with it; mean spacing is span divided by (n-1) gaps.

## Ranked conclusion (rule for keeping the READY leg decidable when the branch is pruned; winner first)

Criteria (each scored 1-5, 5 best): **C1** completeness — closes the most NIC legs of the chain x0.35 · **C2** decidability — a reader recomputes from cited instants x0.25 · **C3** cost — 5 = cheapest leader-side practice x0.15 · **C4** attribution — stamps survive for later timelines x0.15 · **C5** gate safety — no land-gate semantics weakened x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.15) | C4 (0.15) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **L2. Keep the row branch until after the flip (red guard on prune) and publish the READY->LANDED band per landed row** | 5 | 5 | 2 | 5 | 4 | **4.45** |
| 2 | L1. Lander stamps its LANDED note with the squash's committer time (or posts flips in the squash's own pass) | 3 | 5 | 5 | 4 | 5 | **4.15** |
| 3 | L3. `notes_of` keeps the event `at` (red test first) | 4 | 4 | 3 | 5 | 5 | **4.10** |
| 4 | L4. The brief writer replays `git log` before allocating a wave (no code) | 2 | 4 | 5 | 3 | 5 | **3.40** |
| 5 | R. Report READY->LANDED as a point read from the payload's READY text (rejected) | 1 | 2 | 5 | 1 | 2 | **1.95** |

Totals recomputed this run: L2 1.75+1.25+0.30+0.75+0.40 = 4.45; L1 1.05+1.25+0.75+0.60+0.50 = 4.15; L3 1.40+1.00+0.45+0.75+0.50 = 4.10; L4 0.70+1.00+0.75+0.45+0.50 = 3.40; R 0.35+0.50+0.75+0.15+0.20 = 1.95.

### Winner (first = do first)

**L2 — keep the row branch and its reflog until after the flip, and publish the READY->LANDED band; first executable step is a red guard that refuses to prune an unmerged `burst/<rid>` ref.** Findings 2 and 3 are the evidence: this row's branch is gone (0 refs, measured) and 11 of 19 are gone in this wave (git31's census), so the READY leg cannot be a point for the majority of the drain — it degrades to a 7758 s-wide band, and the seat's two most recent cuts both landed on exactly that NIC. L2 attacks the censoring at its carrier: with the kept tip measured (sha12 + committer stamp), the band collapses to [squash->flip, kept-tip->flip] as git23's row demonstrated ([194 s, 1201 s] there). L1 is the same follow-up row's zero-code first half — it makes every flip lag a same-system subtraction and removes the probe-mid-flush ambiguity — but it cannot recover a READY leg that pruning already deleted, so it ranks second. L3 fixes the second, independent censoring (`at`, verified in code at a stamp postdating every study that named it) and belongs in the same row's test half. L4 needs no code and is adopted now by practice: this study's wave tables replay `git log` before quoting any wave list. Option R stays rejected exactly as git31 rejected it; here it is not even available, because the payload's READY paragraph names only the branch (verified at the landed blob).

| Step | Action | Check that proves it |
|---|---|---|
| W1 Red guard | a check that fails red on a synthesised `burst/<rid>` ref that is not merged into main being passed to the prune path, then keeps it; land unchanged before green | the synthesised unmerged ref survives the guarded call; the guard's test is red before the guard exists and green after |
| W2 Keep + band | row branches are kept until flip + one audit pass; each close-out note prints the band `[squash stamp, kept-tip stamp, flip stamp]` with the floor convention named | at the next wave close: for every landed row, the branch ref exists at flip+5 min and the band's two floors are printed from git commands (no new tool) |
| W3 Keep `at` | `notes_of` carries the event `at` through, red test on a note list with events `[{'by','at','data':{'note'}}]` first | the reader's output round-trips `by`, `at`, `note`; the test is red on today's code (measured: the comprehension at `burst/supervisor.py:104-106` emits `by` and `note` only) |
| W4 Land stamp | the LANDED note carries the squash's committer stamp (or the lander posts flips in the squash pass) | every flip lag at the next wave close is a subtraction of two same-system stamps; the wave-2 probe-mid-flush case stops existing for board readers |

### Measurable check (recipe-level)

At the first wave close after W1-W4: (1) branch survival rate = kept `burst/<rid>` refs / landed rows = 1.0 at flip+5 min (this wave: the audited row's ref count is 0, which is the number W1 changes); (2) for every landed row the READY->LANDED band is printed with both floors from git stamps — if any row still needs a clock-safe ceiling (filed->flip), that row is listed by name instead of averaged away; (3) `notes_of` output on a real row round-trips `at` in the test; (4) the LANDED note's stamp equals the squash's committer stamp to the second, so a rising-lag series like wave 2's 178->221 s becomes a same-system series rather than an M+B join.

## Risks and open questions

- Hub instants (the ten wave-1 done seconds, both wave windows, the 19:27:43Z probe, scoped landed >= 948, the no-FIX negative for git46) are brief-relayed with no board artefact in this clone (measured absence); a study with board access should re-verify them before any of them is quoted without its B label.
- The P-tightened READY ceiling (1837 s) is conditional on no post-freeze amendment of the payload: the branch that would prove the amendment count is pruned, so the unconditional ceiling stays 7948 s and both are printed rather than the tighter one alone.
- This run's wave-1 lag mean/median (182.7 s / 185.5 s) differ from git31's published 181.8 s / 185 s by under 2 s while min and max agree; the median here is the even-count midpoint (185+186)/2 — a first draft of this file printed 186.5 s and the checker's independent recompute caught it, so the corrected value and its inputs are what stand; the per-row values are printed above so a reader can recompute, and no cause is claimed for the sibling difference.
- The six unrelayed pass-2 seats and the 19:40Z straggler wave are excluded from every wave-1 series here; if a later brief relays their done seconds, they belong in the wave-2 series, not retrofitted into this table.
- This row changes no code (FILES = this study only); W1-W4 are a follow-up builder row (red test, then keep) plus leader-side practice, and a study row is evidence, not gain on unseen weeks (C14).

## Other open rows (cited at this freeze, evidence only, none touched)

- BURST rows with brief-not-readable (mirror-404, claimed-stuck): this row's brief was readable in full, so no BRIEF-MIRROR wait applies `(brief)`.
- HELP7-released: git13 still todo/claimed-silent; its queue-drain study landed at 20:10:13Z (`68470f1`, M) — evidence only `(brief)`.
- Post-drain landings continuing at this freeze (git42 19:40:17Z, git37 19:40:27Z, git40 19:40:41Z, git36 19:40:50Z, git14 19:55:03Z, git13 20:10:13Z, git43 20:25:20Z, plus the two fill19 siblings f3f9d4b/6f0e39b) — 17 of the 19 fill19 rows, this one included, were still open at the freeze `(brief)` + M.

## FILES

studies/git46-wave216-landing-1212.md (new; this row's only changed file. The pre-existing harness-owned `opencode.json` modification is not this row's change and is not staged.)

## CHECK output

Measured on the committed state of this file (first commit `869e201c84eff6939e3a85c447de7fcfd1a2358f`), this run, 2026-12-12:

- CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave216-landing-1212.md` = **38**, exit 0 (>= 5 satisfied, Done-when 1; the file's Sources section holds 11 dated rows, 13 dated occurrences).
- CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave216-landing-1212.md` = exit 0, no STALE line, verbatim: `studies/git46-wave216-landing-1212.md: dated=13 oldest=2026-12-09 reference=2026-12-12`.
- CHECK (suite): `python3 -m pytest -q` last line: **`5093 passed, 4 skipped, 312 xfailed in 69.03s (0:01:09)`**, exit 0 — identical to the fleet baseline the two fill19 siblings recorded, as expected for a row that adds one markdown file and no code.
- Done-when 2: `git status --porcelain` after commit `869e201` shows only ` M opencode.json` (the pre-existing harness edit, unstaged and uncommitted) plus this file before the commit; the committed diff is this one studies file, 1 file +206.
- Final-state re-run (this row's second commit `2b047e7`, same session, after this CHECK section was recorded): brief CHECK = **42** — `grep -cE` counts date-bearing lines, and this section's own quoted ISO dates raise the count from 38 (first commit `869e201`) through 41 (second commit `2b047e7`) to 42 with this re-run line, which names two more; the Sources rows are unchanged at 11 rows / 13 dated occurrences. Freshness exit 0 with the identical summary line `dated=13 oldest=2026-12-09 reference=2026-12-12` (the freshness tool counts Sources-section lines only, so dates in this section do not enter it), and `git status --porcelain` = ` M opencode.json` only. The suite line above is unchanged by a markdown-only edit and was not re-run for this bullet alone; the checker's independent full-suite run on the final state is recorded on the row.

## READY

READY: branch `burst/t_261212193037fa6be0`, sha `869e201c84eff6939e3a85c447de7fcfd1a2358f` = the first commit that carried this file alone (1 file +206); this paragraph and the CHECK numbers above land in the follow-up commit, so the line and the sha it names are never the same object (seat precedent: the wave204 READY paragraph). CHECK output for the row note: brief CHECK = 38; freshness = `dated=13 oldest=2026-12-09 reference=2026-12-12`, exit 0, no STALE; full suite `5093 passed, 4 skipped, 312 xfailed`. `git status --porcelain` shows only this file added by this row; `opencode.json` stays unstaged.