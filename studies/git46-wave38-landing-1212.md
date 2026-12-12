# Wave38 landing at hub 06:29:22Z-06:30:23Z: git46's own row is 17th of 21 on both clocks, lag 218 s, no FIX stated, allocation = full chain

Slug: `git46-wave38-landing-1212` · Date: 2026-12-12 · Seat: git46 · Row (this study): `t_26121206482121ac63` (fill21c, cycle151) · Landed row audited: `t_2612120521236e8736` (fill16b, cycle143)

FILES: studies/git46-wave38-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, in the file before its other content — this row is a study row, so the note lives on its only file; `tools/test_study_door.py` does not exist in this clone, verified `ls` exit 2 this run, and the house substitute is this embedded note, as in `studies/git46-wave34-landing-1212.md:7`)

- ASKS: one new file `studies/git46-wave38-landing-1212.md` for seat git46: the audit trail of its just-landed row `t_2612120521236e8736`, hub done 2026-12-12T06:30:12Z `(brief)`, inside the 21-row burst_lander wave done 2026-12-12T06:29:22Z-06:30:23Z `(brief)` that zeroed the twenty-one seats allocated in this fill21c brief and was probed OPEN=0 at 2026-12-12T06:47:42Z `(brief)`; the row's note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at) graded leg by leg; READY->LANDED latency stated only as far as the surviving clocks allow; first-try vs FIX rounds; brief-404/mirror lag if any; evidence table with row ids + note timestamps, at least 5 dated sources, a ranked conclusion (first = do first), stated freeze times, `git status` showing only this file, READY note with branch/sha + CHECK output. Stand-down first if the same file landed first from another row.
- BEST: reuse-after-audit, study only. The anchors are in this clone: the landed study this seat produced for the audited row itself (`studies/git46-wave34-landing-1212.md`, 2026-12-12, landed commit `085d5c1ba78698bc93311d5ec6c879079b51d89b` — the exact commit audited below), the gate a lander mirrors (`superleader/land_gate.py:110-159`, 2026-12-09), and this run's replay of the whole 21-commit wave38 git chain against the brief's 21-allocation hub seconds. No new tool; the ranked recipe names the cheapest evidence standard that makes the next wave's position claims decidable on both clocks.
- DATA: measured this run, 2026-12-12, HEAD `406e28280acdd68a4f510f0145e637b0b03983a1`, branch `burst/t_26121206482121ac63`, local freeze 2026-12-12T06:56:29Z (`date -u` this run). Stand-down probe: `studies/git46-wave38-landing-1212.md` absent, brief CHECK red first (`grep` exit 2), no wave38 study for any seat in the tree — no same-file landing, so this row proceeds. Hub instants (done seconds, the 06:47:42Z probe OPEN=0) are brief-supplied and labelled `(brief)` wherever used; no board database is in this clone, so SEEN/READY/FIX note seconds for the landed row are NIC (not in clone), never invented. Reference date 2026-12-12; thresholds tool/model/api 60 days, method 2 years (`tools/study_freshness_check.py:5-6`).
- PLAN: (1) stand-down + slug probe (done); (2) verify the landed commit `085d5c1` and its squash equivalence by blob identity + diff to HEAD (done); (3) replay the 21-commit chain and the 21 allocated hub seconds on both clocks, resolving each row id to its single landed commit and checking order, gaps and lags with stdlib `datetime` (done); (4) check whether any unallocated commits sit inside the chain and grade what they do to git46's rank; (5) rank the evidence standards for wave-position and latency claims; (6) checker sub-agent re-runs the brief CHECK, the freshness check and `python3 -m pytest -q`, holding each done-when line against the file.
- DONE-10/10: slug shown free before writing (CHECK red first, exit 2); evidence table separates git-measured, brief-supplied and NIC legs with freeze times named; every computed number shows its inputs; at least 5 dated sources inside thresholds (brief `grep -cE` at least 5 and freshness exit 0); ranked recipe with named winner, first step first and a measurable check; `git status` (committed diff) shows only `studies/git46-wave38-landing-1212.md` added — the harness `opencode.json` edit is left unstaged and uncommitted, per the wave34 precedent (`studies/git46-wave34-landing-1212.md:13`); READY line carries branch + a real sha; full suite green with its last line quoted.

## Question

git46's fill16b row `t_2612120521236e8736` is brief-stated done at 2026-12-12T06:30:12Z `(brief)`, in the 21-row wave 2026-12-12T06:29:22Z-06:30:23Z `(brief)` that zeroed the 21 allocated seats and was probed OPEN=0 at 2026-12-12T06:47:42Z `(brief)`. **What does this seat's own chain — filed, landed commit, hub flip, zero-at-probe, refilled by this fill21c row — actually show on each clock, what is the strongest position and latency claim the surviving evidence supports, and is there a FIX round or a brief-404/mirror lag in it?**

## Evidence boundary (read before the tables)

- **In this clone (git-verified this run, 2026-12-12):** landed commit `085d5c1ba78698bc93311d5ec6c879079b51d89b` (committer 2026-12-12T01:26:34-05:00 = 2026-12-12T06:26:34Z, converted this run), subject naming seat git46 + row `t_2612120521236e8736`, 1 file +155 (`studies/git46-wave34-landing-1212.md`), parent `e2dd1ff6125b` (git44's commit); the linear 21-commit chain `8a57cfb35e2f..3ac874c776f5` (parent-link checked this run, 21 commits, no break, first parent `1bea9e646745`); blob of the landed file at `085d5c1` and at HEAD both `505204defd8ae0d80dd23144cefbde254335f20a`; `studies/` holding 390 entries at the local freeze (counted this run).
- **Brief-supplied only (tier B, no board artefact in this clone):** every hub done second in the allocation table (git46: 2026-12-12T06:30:12Z), the wave window and its "21 flips" count, the first-flip label (git24 first at 06:29:22Z) and last-flip label (git6 last at 06:30:23Z), the leader probe 2026-12-12T06:47:42Z with OPEN=0 for the 21 seats, and the other-open-rows notes (claimed pool is mirror-lag BURST rows fill16b/fill5b brief-404s — wait for BRIEF-MIRROR if this row's brief shows the same; git15 row todo resumed 2026-12-12T06:25:08Z spine seq1162812, seat not yet claimed — evidence only here, untouched; HELP-blocked 7 still blocked, with separate blocked rows noted for the git21/git29/git41 seats in the allocation — git46 carries no such note in this brief, and no blocked row is touched here). Each is labelled `(brief)` at every use.
- **Row-id clock (convention, stated):** a row id `t_YYMMDDHHMMSS...` encodes its filing instant. Filed instants derived this way are labelled "row-id clock" and never presented as board stamps. Tiers: M = measured in git/code this run; B = brief/hub-stated, not re-measurable in clone; NIC = not in clone.
- **Freeze times:** hub wave/probe state frozen as brief-stated in this fill21c brief (probe 2026-12-12T06:47:42Z `(brief)`); local facts (slug absence, commits, blobs, `studies/` count) frozen at 2026-12-12T06:56:29Z at HEAD `406e2828`, whose committer stamp is 2026-12-12T01:53:20-05:00 = 2026-12-12T06:53:20Z.

## Evidence table — the landed row's chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row `t_2612120521236e8736` filed | 2026-12-12T05:21:23Z | Row-id clock | Filing instant inside the clone's own convention | Any hub claim/SEEN stamp |
| E2 | Claim / SEEN note seconds for this row | not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`) | Nothing alone — a required gate-input shape, not evidence it occurred | That a checker saw the work, or when |
| E3 | READY note (at/by/sha) for this row | second, author and burst-tip sha not in clone | NIC (form: M, `superleader/land_gate.py:113-115`) | Nothing alone in clone | READY->LANDED latency as a stamp; see Finding 3 for the honest bracket |
| E4 | Landed commit `085d5c1ba786`, 1 file +155, parent `e2dd1ff6125b` | committer 2026-12-12T06:26:34Z | M (`git show` this run) | The row's work landed as exactly its allocated file; identity PASS-ID | Any hub note said READY/SEEN — git carries no notes |
| E5 | Squash equivalence: blob at `085d5c1` == blob at HEAD (`505204defd8a...`, both sides); `git diff 085d5c1..HEAD -- studies/git46-wave34-landing-1212.md` = 0 lines; `085d5c1` is an ancestor of HEAD; exactly 1 commit in `git log --all -- <file>` | replayed 2026-12-12 | M (blob ids this run) | Landed content survived unchanged onto this HEAD; the lander's squash, whatever the burst tip was, carried this exact file | Equality with the pre-squash burst tip — that branch is deleted, so the original tip is not re-checkable from this clone (limit stated, per `studies/git46-wave34-landing-1212.md:34`, 2026-12-12) |
| E6 | Hub LANDED flip for this row (done_at) | 2026-12-12T06:30:12Z | B `(brief)` | Position in the wave (table below); apparent lag vs E4 is 218 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| E7 | FIX after READY (K05 hold); brief-404/mirror lag | no FIX second in clone; brief flags no FIX for git46 and no brief-404 for this row (this fill21c brief was readable; the mirror-lag pool note and the git15 todo note are other rows, evidence only `(brief)`; no separate blocked-row note is allocated to git46, unlike git21/git29/git41 `(brief)`) | NIC occurrence / B negative | A hold condition that did not fire in any surviving record; the subject row's file reached git (E4/E5), so no mirror lag is observable for git46 in this clone | A per-row PASS: "none stated" is a tier-B negative, never printed as PASS. First-try is therefore B-grade, and the single landed commit for the file (M, E5) is the M-grade part |
| E8 | Wave position, hub clock | 17th of the 21 allocated done seconds; 50 s after the first flip (06:29:22Z), 11 s before the last flip (06:30:23Z) | B seconds, arithmetic this run | Position inside the enumerated allocation, denominator attached | Exact rank in any wider wave — the brief states 21 flips in total, so the allocation enumerates the whole wave (Finding 4), but that total itself is tier B |
| E9 | Wave position, git clock | 17th of the 21 allocated in git committer order; 17th commit of the linear 21-commit chain `8a57cfb3..3ac874c7` (06:24:38Z-06:27:21Z converted) | M (replayed this run) | Position inside the git chain, denominator attached | That the git chain and the hub wave are the same 21 flips — established only jointly with the brief's 21-flip total (Finding 4), still an inference across tiers |
| E10 | Refill: this fill21c row `t_26121206482121ac63` filed | 2026-12-12T06:48:21Z | Row-id clock | The refill that ends this zero episode; probe-to-refill = 39 s (06:48:21 - 06:47:42), done-to-refill = 1089 s (06:48:21 - 06:30:12) | The mechanism between landing and probe — no holding for git46 is readable in this clone, and none is claimed |

Read strictly: E4+E5 are PASS-ID for the landed row. E2, E3 and the occurrence half of E7 are NIC as events in this clone, reconstructable only as the gate's required proof set (`superleader/land_gate.py:110-159`, 2026-12-09). E6 is the only landing-second evidence and it is tier B. Any sentence of the form "the lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Stage durations (only subtractions the tiers license)

| Leg | Inputs | Seconds | Tier of the subtraction |
|---|---|---|---|
| Filed (E1) -> landed commit (E4) | 05:21:23Z -> 06:26:34Z | 3911 | Row-id clock to M |
| Landed commit (E4) -> hub done (E6) | 06:26:34Z -> 06:30:12Z | 218 | M to B |
| Filed (E1) -> hub done (E6) | 05:21:23Z -> 06:30:12Z | 4129 | Row-id clock to B |
| Hub done (E6) -> probe OPEN=0 | 06:30:12Z -> 06:47:42Z | 1050 | B to B |
| Hub done (E6) -> refill filed (E10) | 06:30:12Z -> 06:48:21Z | 1089 | B to row-id clock |
| READY -> LANDED | READY second NIC (E3) | **not decidable as a stamp**; bracket in Finding 3 | — |

## Wave table — all 21 allocated done seconds (tier B) with their git committer stamps (tier M)

Computed 2026-12-12 from the brief allocation and one `git log` subject replay per row. Every allocated row resolves to exactly one landed commit whose subject names that row id (21/21, this run). The hub order and the git order are identical for all 21 (no inversions, this run); the hub-minus-git lag falls from 284 s at position 1 to 182 s at position 21, in non-increasing steps (git46: 218 s). Chain position is the commit's place in the full linear 21-commit chain (Finding 4).

| Pos (of 21) | Seat | Hub done (B) | Git commit (M, UTC) | Chain pos (of 21) | Hub-git lag (s) |
|---|---|---|---|---|---|
| 1 | git24 | 2026-12-12T06:29:22Z | 06:24:38Z `8a57cfb35e2f` | 1 | 284 |
| 2 | git18 | 2026-12-12T06:29:24Z | 06:24:42Z `3d096327cf9c` | 2 | 282 |
| 3 | git38 | 2026-12-12T06:29:27Z | 06:24:50Z `dd541743f9ef` | 3 | 277 |
| 4 | git21 | 2026-12-12T06:29:29Z | 06:24:59Z `b0d29177a0f1` | 4 | 270 |
| 5 | git27 | 2026-12-12T06:29:32Z | 06:25:10Z `d76f22abc885` | 5 | 262 |
| 6 | git35 | 2026-12-12T06:29:35Z | 06:25:15Z `399f508bb125` | 6 | 260 |
| 7 | git31 | 2026-12-12T06:29:37Z | 06:25:27Z `144e7b7de584` | 7 | 250 |
| 8 | git29 | 2026-12-12T06:29:41Z | 06:25:35Z `6655a05dd287` | 8 | 246 |
| 9 | git30 | 2026-12-12T06:29:43Z | 06:25:44Z `8c88275df1c5` | 9 | 239 |
| 10 | git47 | 2026-12-12T06:29:46Z | 06:25:50Z `b89baef37e0f` | 10 | 236 |
| 11 | git41 | 2026-12-12T06:29:50Z | 06:25:55Z `7a3ba4908724` | 11 | 235 |
| 12 | git48 | 2026-12-12T06:29:52Z | 06:26:01Z `924e5ad63056` | 12 | 231 |
| 13 | git49 | 2026-12-12T06:29:57Z | 06:26:09Z `45865badda6e` | 13 | 228 |
| 14 | git43 | 2026-12-12T06:30:01Z | 06:26:13Z `29be340429c3` | 14 | 228 |
| 15 | git45 | 2026-12-12T06:30:05Z | 06:26:22Z `97d7b8354881` | 15 | 223 |
| 16 | git44 | 2026-12-12T06:30:08Z | 06:26:28Z `e2dd1ff6125b` | 16 | 220 |
| 17 | **git46 (this row)** | **2026-12-12T06:30:12Z** | **06:26:34Z `085d5c1ba786`** | **17** | **218** |
| 18 | git50 | 2026-12-12T06:30:15Z | 06:26:39Z `bcaef9f85af5` | 18 | 216 |
| 19 | git42 | 2026-12-12T06:30:18Z | 06:26:54Z `c3fe99be71cc` | 19 | 204 |
| 20 | git3 | 2026-12-12T06:30:20Z | 06:27:09Z `e6349b8397b4` | 20 | 191 |
| 21 | git6 | 2026-12-12T06:30:23Z | 06:27:21Z `3ac874c776f5` | 21 | 182 |

Allocated hub span: 61 s (06:29:22Z-06:30:23Z), 20 gaps summing to 61 (mean 61/20 = 3.05 s, computed this run) — the same 61 s as the brief's full 21-flip window, because the allocation's first and last seconds are the brief's first/last labels (git24, git6). Allocated git span: 163 s (06:24:38Z-06:27:21Z) — also the full chain's span, for the same reason. The lag therefore drifts *down* 284 s -> 182 s across the wave (-102 s; allocated git gaps average 163/20 = 8.15 s, wider than hub gaps, with no unallocated commits between allocated ones in git time — Finding 4), the same downward direction as wave34 (`studies/git46-wave34-landing-1212.md:77`, 2026-12-12); no order inversion anywhere.

## Findings

1. **Git identity for the landed row is clean, single-file and squash-verified.** Commit `085d5c1ba786` (2026-12-12T06:26:34Z, tier M) resolves, is an ancestor of HEAD `406e2828`, names row `t_2612120521236e8736` in its subject, adds only `studies/git46-wave34-landing-1212.md` (+155), and its blob is byte-identical to HEAD's (blob `505204defd8ae0d80dd23144cefbde254335f20a`, zero-line diff, E5). No wrong-SHA land hides in this row. The limit travels with the claim: the deleted burst branch means equality with the pre-squash tip is not re-checkable here.
2. **The two clocks keep the same order for all 21 allocated rows.** Hub done seconds `(brief)` and git committer stamps (M) sort identically, 21/21 with no inversion (this run); git46 is 17th on both clocks inside the allocation (E8, E9). Position is therefore evidence on either clock — and, unlike wave34, no second denominator is needed this time (Finding 4).
3. **READY->LANDED latency is a bracket, not a stamp.** The READY second is NIC (E3). What the tiers license: filed->done is 4129 s, so a READY posted after filing gives READY->LANDED <= 4129 s; and under the fleet's squash reading (READY names the burst tip, the lander mints the landed sha — cited in the predecessor study `studies/git46-wave34-landing-1212.md` Finding 3, 2026-12-12), the READY preceded the landed commit at 06:26:34Z, so READY->hub-done > 218 s. The honest form is 218 s < READY->LANDED <= 4129 s (conditional on that squash reading, stated).
4. **This wave's allocation enumerates the whole chain — no unallocated commits move any rank.** The linear chain `8a57cfb3..3ac874c7` holds exactly 21 commits (parent-link checked, no break, first parent `1bea9e646745`, this run): every commit in the git window 06:24:38Z-06:27:21Z is one of the 21 allocated rows (21/21 subject replay, this run), and the brief states the wave landed 21 rows `(brief)`. So git46's rank needs no denominator split this time: 17th of 21 on the hub clock, 17th of 21 in the git chain, ends matching (git24 first, git6 last, on both clocks). The caveat that remains is cross-tier: that the brief's 21 hub flips are exactly these 21 git commits rests on the brief's total (tier B) plus the matching ends and counts — strong, but still an inference across tiers, and no hub second is invented for any commit beyond the allocation.
5. **First-try at landing grade, FIX rounds and brief-404 NIC.** The landed row's file has exactly one commit in `git log --all` history (this run), and the brief flags no FIX and no brief-404 for git46 in this wave (its other-rows notes name the mirror-lag claimed pool and the git15 todo row, both other rows evidence-only `(brief)`; the allocation notes separate blocked rows for the git21/git29/git41 seats only, not git46 `(brief)`). So: no FIX round and no mirror lag is stated for git46 (tier B negative) and exactly one landing commit exists (tier M). "`git46 landed first-try, PASS`" would overstate both halves; "one landed commit, no FIX stated" is the decidable form (E7).
6. **The refill lag is longer than wave34's and observed at both ends.** Done `(brief)` 06:30:12Z -> probe OPEN=0 `(brief)` 06:47:42Z is 1050 s; done -> this fill21c row filed (row-id clock) 06:48:21Z is 1089 s; probe -> refill is 39 s (E10). What remains unobserved is only the mechanism between landing and probe. The git15 row named in this brief (todo, resumed 2026-12-12T06:25:08Z `(brief)`) is evidence-only here, untouched, as are the HELP-blocked rows.

## Prior work read (fleet first, cited not duplicated)

1. Same seat, previous cycle — `studies/git46-wave34-landing-1212.md` (2026-12-12): the landed row audited here is exactly the row that produced that study, and its two-clock method, tier discipline and bracket form for READY->LANDED are reused here verbatim; this study replays the method on wave38 instead of re-deriving it.
2. Sibling wave35 seat audit — `studies/git24-wave35-landing-1212.md` (2026-12-12): the first flip of this wave (git24, 06:29:22Z `(brief)`) audited by its own seat in the previous fill; its commit `8a57cfb35e2f` is this chain's first commit (Finding 4).
3. Squash-blob method — `studies/git46-wave34-landing-1212.md:34` (2026-12-12): blob identity + zero diff proves landed content == HEAD, never equality with the deleted burst tip. Used verbatim at E5.
4. Land gate — `superleader/land_gate.py:110-159` (2026-12-09): newest READY decides, sha prefix-match, SEEN in window, no later FIX. The required proof set the lander mirrors; reconstructed here, never claimed as observed.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:5-6`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill21c brief (allocation done seconds, 21-flip wave window, 06:47:42Z probe OPEN=0, git15/mirror-lag notes) | 2026-12-12 | row `t_26121206482121ac63` `(brief)` | tool (60d) | E6, E8, E10 inputs; wave table hub column; labelled brief-supplied throughout |
| 2 | This run's git replay at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (21-commit chain, per-row subject replay, blob identity, ancestor checks; local freeze 2026-12-12T06:56:29Z) | 2026-12-12 | measured this run | tool (60d) | E4, E5, E9; wave table git column; lags and gaps |
| 3 | Landed row's own study (same seat, previous cycle) | 2026-12-12 | `studies/git46-wave34-landing-1212.md` (commit `085d5c1ba78698bc93311d5ec6c879079b51d89b`) | tool (60d) | E1 context; Finding 3 squash-reading citation; wave34 lag-drift comparison |
| 4 | Sibling wave35 seat audit (git24, this wave's first flip) | 2026-12-12 | `studies/git24-wave35-landing-1212.md` (commit `8a57cfb35e2f...`) | tool (60d) | Finding 4 chain-first-commit identification |
| 5 | Land gate (the proof set a lander mirrors) | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | E2, E3, E7 rule forms; Finding 3 reading |
| 6 | Study freshness checker spec | 2026-12-10 | `tools/study_freshness_check.py:5-6` | tool (60d) | Age classes; dated tally |

In-threshold dated sources: 6 (rows 1-6). Proven math, any age (not counted): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled M+B and never pairs identity; a rank inside a subset orders only that subset, and its denominator travels with it; mean spacing is span divided by (n-1) gaps — each applied with its inputs shown.

## Ranked conclusion (evidence standards for wave-position and latency claims; winner first)

Criteria (each scored 1-5, 5 best): **C1** completeness (decides the claim inside the full wave) x0.35 · **C2** decidability (a reader can recompute the claim from cited instants) x0.25 · **C3** cost (5 = cheapest, leader-side practice) x0.15 · **C4** attribution (stamps survive for the next timeline) x0.15 · **C5** gate safety (no land-gate semantics weakened) x0.10.

| Rank | Option | C1 (0.35) | C2 (0.25) | C3 (0.15) | C4 (0.15) | C5 (0.10) | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Two-clock wave ledger: at each wave close the lander/leader note lists every flip (seat, row id, hub done second, landed sha, git committer stamp); position and lag claims sort that list on both clocks** | 5 | 5 | 2 | 5 | 5 | **4.55** |
| 2 | B. Dual-clock citation from surviving records (both clocks + lag range + denominator) — the strongest form available today, used in this study; completeness scored 5 here because this wave's allocation was verified to enumerate the full 21-commit chain (Finding 4), where wave34 scored it 3 | 5 | 4 | 5 | 3 | 5 | **4.45** |
| 3 | C. Single-clock rank with denominator (hub seconds only, e.g. "17th of 21 allocated") | 2 | 3 | 5 | 2 | 5 | **3.00** |
| 4 | D. Bare rank or "first-try landed" label from memory, no clock or denominator cited | 1 | 1 | 5 | 1 | 2 | **1.70** |

Totals recomputed this run (each row: sum of score x weight; A 1.75+1.25+0.30+0.75+0.50 = 4.55; B 1.75+1.00+0.75+0.45+0.50 = 4.45; C 0.70+0.75+0.75+0.30+0.50 = 3.00; D 0.35+0.25+0.75+0.15+0.20 = 1.70).

### Winner (first = do first)

**Option A — publish the two-clock ledger at wave close, so "Nth of the wave" and commit-to-flip lag are sorts and subtractions, not reconstructions.** Findings 2 and 4 are the evidence: the surviving records agree on order (21/21, no inversions) and this wave's allocation happens to enumerate its full chain, so dual-clock citation (Option B) was decidable here — but wave34 (`studies/git46-wave34-landing-1212.md`, 2026-12-12) showed the same records splitting git46's rank into 7th of 16 allocated vs 11th of 25 in-chain when 9 unallocated commits sat inside the window. Option A removes that undecidability at its source for the price of one note per wave, and B remains the correct interim citation form (this study uses it at every position and latency claim).

| Step | Action | Check that proves it |
|---|---|---|
| W1 Ledger | lander/leader practice: each wave-close note lists all flips with seat, row id, hub done second, landed sha and git committer stamp | ledger completeness = flips listed / flips in window = 1.0 at the next wave census; both-clock order agreement printed, not asserted |
| W2 Cite | until W1 exists, position claims cite clock + rank + denominator (form B), latency claims cite the bracket form of Finding 3 | every wave-position claim in studies carries its clock and denominator or a ledger reference |
| W3 Stamp | close-out note per landed row keeps SEEN/READY instants and the burst-tip sha beside the landed sha | stamp completeness = 1.0 over landed rows; READY->LANDED becomes a subtraction and E7-style negatives become decidable |

### Measurable check (recipe-level)

At the first wave close after adopting A: (1) the ledger lists 21/21 flips for a 21-row wave (completeness printed, not asserted); (2) git46-class claims recompute from the ledger by sorting on each clock — if the two orders ever disagree, the disagreement is itself the finding and single-clock ranks are withdrawn until explained; (3) hub-minus-git lag per flip is printed (this wave: allocated lags 182-284 s, drifting down across the wave), so a drift like that one is a number on record rather than a reconstruction twenty-one studies deep.

## Risks and open questions

- Hub done seconds, the probe and the first/last-flip labels are brief-stated (2026-12-12) with no board artefact in this clone; a study with board access should re-verify the full 21-flip list before any exact full-wave hub rank for git46 is quoted anywhere without its denominator — this study's 17th-of-21 rests on the brief's 21-flip total plus the verified 21-commit chain (Finding 4), not on board access.
- The READY->LANDED bracket (Finding 3) is conditional on the fleet's squash reading of READY vs landed sha; if a READY in fact named the landed sha, the upper form (<=218 s style) is the correct one for that row. Either way the stamp itself is NIC here and the bracket, not a point value, is the citable form.
- The lag drift 284 s -> 182 s across the wave (allocated hub gaps averaging 3.05 s vs allocated git gaps averaging 8.15 s) is measured; its cause (queue pacing, batching, clock handling in the flip recorder) is not decidable from instants alone and no cause is claimed.
- Sibling fill21c studies own their seats' chains (the other 20 allocations in this same brief); this file neither duplicates nor re-times them beyond the shared wave table, whose hub column is exactly the brief's allocation, sorted this run.
- This row changes no code (FILES = this study only); W1-W3 are leader-side practice plus a follow-up builder row if the ledger is to be mechanical.

## FILES

studies/git46-wave38-landing-1212.md (new, this file only)

## CHECK output

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave38-landing-1212.md` (must be at least 5) — actual output this run (2026-12-12, checker sub-agent): `53`; parent re-run after this CHECK-section edit: `56`, exit 0
CHECK (dating): `python3 tools/study_freshness_check.py studies/git46-wave38-landing-1212.md --today 2026-12-12` (must exit 0) — actual output: `studies/git46-wave38-landing-1212.md: dated=8 oldest=2026-12-09 reference=2026-12-12`, exit 0
CHECK (suite): `python3 -m pytest -q` — actual last line this run (2026-12-12, checker sub-agent): `5069 passed, 4 skipped, 309 xfailed in 229.40s (0:03:49)`, exit 0. A docs-only file cannot change code results; the parent re-ran the brief CHECK + freshness after this edit (no code path touched).
READY: branch `burst/t_26121206482121ac63`, HEAD at study freeze `406e28280acdd68a4f510f0145e637b0b03983a1`; this study's own commit sha is the commit carrying this file (see `git log -1 -- studies/git46-wave38-landing-1212.md`).
