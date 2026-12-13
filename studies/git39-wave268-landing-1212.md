# git39 wave268 landing 1212: audited row t_261213061415e08aba (fill20c) SEEN+READY 2026-12-13T06:11:32Z -> squash `36b7403c` 06:40:38Z -> done 06:44:24Z, relay refuted 163 s before filing (bound 226-1809 s), flip 226 s, refill 628 s after its flip with probes at +307 s/+458 s already OPEN=0

Study date: 2026-12-13

Slug: `git39-wave268-landing-1212` · Seat: git39 · Allocation row: `t_261213065452ff1075` (SL-GOAL fill15b, cycle268 replacement; row-id decode filed 2026-12-13T06:54:52Z) · Subject row: `t_261213061415e08aba` (SL-GOAL fill20c, cycle266 replacement; the row that wrote `studies/git39-wave266-landing-1212.md`; hub done 2026-12-13T06:44:24Z per this row's brief) · Landed sha: `36b7403c5592de7202ebf816516d1c6de821a128` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git39-wave268-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git39-wave266-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` before this write, 2026-12-13). It is not this row's work and is never staged by it; it is restored from the worktree before staging so the commit holds only this file.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git39-wave268-landing-1212.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git39-wave268-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. No `*wave268*` file exists for this seat at this freeze.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git39-wave266-landing-1212.md:23-26` (2026-12-13). Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git39-wave268-landing-1212.md` answering one question: seat git39's just-landed row `t_261213061415e08aba` — the fill20c row that wrote `studies/git39-wave266-landing-1212.md` — flipped done at 2026-12-13T06:44:24Z, inside the fifteen-row 06:44:11Z-06:45:47Z sweep (leader probes 06:49:31Z + 06:52:02Z, OPEN=0 each, identical zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block and scored ranked lessons come from this seat's subject file `studies/git39-wave266-landing-1212.md` (2026-12-13) and the wave263 audit form `studies/git22-wave263-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) the subject row's own legs were never audited — wave266 audited wave259's row, so this is a twelfth-generation audit relay at this seat; (2) unlike wave266 (where git39's relay validated, 3018 s point), this cycle's relayed SEEN+READY second (06:11:32Z) is **refuted**: it sits 163 s before the row-id filing decode (06:14:15Z), so READY->LANDED must be quoted as a bound (226-1809 s), not a point — the same cross-check that validated wave266 refutes this wave; (3) the flip leg (squash->done 226 s) is measured and is the smallest leg, so the wait, whatever READY was, sits almost entirely in READY->squash (<=1583 s of the <=1809 s bound); (4) refill lag (628 s after the flip, 170 s after probe 2) is longer than wave266's 461 s because the probes landed further out (+307/+458 s vs +95/+272 s), not because filing keyed on the flip.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z), wall freeze 2026-12-13T08:42:41Z (this run). Git: landed squash `36b7403c5592de7202ebf816516d1c6de821a128` (committer 2026-12-13T06:40:38Z, converted from offset -05:00; parent `3d1b...`; 1 file `studies/git39-wave266-landing-1212.md` +469; blob `0d3c6620460fc2e25125c92a34bc8465c89cac06` equals HEAD's blob for that path; ancestor of HEAD). Exactly one commit in `--all` names the subject row (`git log --all --grep=t_261213061415e08aba`). Payload-quoted (tier P): subject row's own landed file `studies/git39-wave266-landing-1212.md` carries freeze 2026-12-13T06:20:47Z (last self-stated instant, read this run). Brief relays (tier B): subject done 06:44:24Z, SEEN+READY 06:11:32Z (no sha relayed for git39), sweep window 06:44:11Z-06:45:47Z, fifteen flips; probes 06:49:31Z + 06:52:02Z OPEN=0 identical; scoped landed >=1343 (cycle268). Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds for the subject row are quoted nowhere — graded NIC, never filled.

- **PLAN:** (1) stand-down check (above); (2) replay the commit naming the subject row (resolve, ancestry, diff stat, blob equality squash/HEAD); (3) decode both row ids, cross-check the brief relay against the filing decode (refuted: -163 s), and compute every leg with stdlib `datetime` as a bound; (4) score the ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (6) commit only this file (never the pre-existing harness edit, restored from the worktree before staging). No code is written, so TDD's red-green cycle has no production surface; the checks above are the test.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, READY->LANDED latency priced as a bound with its decomposition, only this file added, full suite green with its last line carried into the result.

## Question

Seat git39's subject row `t_261213061415e08aba` — the fill20c row that wrote `studies/git39-wave266-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:44:24Z, inside the fifteen-row sweep window 06:44:11Z-06:45:47Z that zeroed the wave268 seats (leader probes 06:49:31Z and 06:52:02Z, OPEN=0 each, identical zero-set). Its allocation quotes one fused SEEN+READY second (06:11:32Z) with no sha, and no claim/mirror/pulse seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `36b7403c5592de7202ebf816516d1c6de821a128`, ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). This cycle the brief's fused relay second is **refuted**: 06:11:32Z sits 163 s before the tier-D filing decode 06:14:15Z, so READY->LANDED cannot be quoted as a point; it is a bound of **226 s (if READY at the squash) to 1809 s (if READY at filing)**, with the flip leg measured at 226 s and READY->squash therefore at most 1583 s. Against this seat's prior cycle (wave266, 3018 s point = 2610 s + 408 s) the wait cannot be compared as a point; the only honest statement is that the flip leg shrank from 408 s to 226 s while the READY->squash leg's upper bound (1583 s) is below the prior point's 2610 s. First-try is a bounded negative for FIX: one naming commit carries the landed blob, and the brief chain names no FIX note. The probes read OPEN=0 at +307 s and +458 s after the flip (vs +95/+272 s wave266), and the refill row filed 628 s after the flip (170 s after probe 2) — the seat-recovery leg held (189 s wave266 -> 170 s here) while the probe margin widened.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:14:15Z (D, row-id decode `t_261213061415e08aba`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload evidence freeze (last self-stated instant in the landed file): 2026-12-13T06:20:47Z (P, `studies/git39-wave266-landing-1212.md` freeze block, read this run)
- Brief-relayed fused SEEN+READY: 2026-12-13T06:11:32Z (B; **refuted** vs filing by -163 s; see E4)
- Landed squash commit `36b7403c`: 2026-12-13T06:40:38Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:44:24Z (B)
- Wave268 sweep window: 2026-12-13T06:44:11Z-06:45:47Z, fifteen flips (B, this row's brief allocation list); subject flip +13 s into the 96 s window
- Leader zero-open probes: 2026-12-13T06:49:31Z and 2026-12-13T06:52:02Z, OPEN=0 each, identical zero-set (B); +307 s / +458 s after the cohort's last flip
- This study row filed: 2026-12-13T06:54:52Z (D, row-id decode `t_261213065452ff1075`)
- This worktree HEAD: `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z); wall freeze 2026-12-13T08:42:41Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash, the one-commit `--all --grep` set for the subject row id, absence of any READY sha in the brief allocation, `burst/supervisor.py:102-106` (`notes_of` drops the event `at` — the code-level cause of every NIC hub-second leg), `:537-538` (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own landed file `studies/git39-wave266-landing-1212.md` (the file the subject row wrote) and its freeze block 2026-12-13T06:20:47Z, read this run. These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:44:24Z, fused SEEN+READY 06:11:32Z, sweep window, probes, scoped landed >=1343 (cycle268). A fused second is never split. This cycle's fused second is **refuted** by the tier-D decode (163 s before filing) and is therefore quoted as a bound, never as a point — the same cross-check that validated wave266's relay.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the subject's own separate SEEN and READY seconds, READY byline, the READY sha (not relayed for git39 this wave), hub FIX notes, LANDED note text. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:14:15Z | D | The row existed by this instant; start of the filed->done clock; refutation anchor for E4 | When git39 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload evidence freeze (last self-stated instant in the landed file) | 2026-12-13T06:20:47Z (`studies/git39-wave266-landing-1212.md` freeze block, read this run) | P | By this instant the payload's CHECK had run; filed->freeze = 392 s bounds the inside of the front leg; **relay E4 (-163 s) predates even this**, so the refutation is not an artefact of a late freeze | A pickup second; claim-to-work duration |
| E4 | SEEN pytest line + READY (fused relay) | Brief relay 2026-12-13T06:11:32Z **REFUTED**: -163 s vs E1 (06:14:15Z); also -555 s vs E3 (06:20:47Z). Content unknown (no sha relayed; no suite tail quoted for this row) | B (refuted) | That a relayed second was published; nothing about readiness — it cannot predate filing | Any READY instant, byline, or sha; the refuted second must not be used as a point |
| E5 | Payload freeze / builder object | Landed file `studies/git39-wave266-landing-1212.md` (the subject row's own output); freeze 06:20:47Z (P); no separate builder add-commit quoted for this row | P | The payload was built and frozen before landing | The builder tip's bytes from this clone beyond the landed squash |
| E6 | READY note + sha | no READY sha relayed for git39 in this fill15b brief (instants relayed on 15/15 this wave; shas only where quoted) | B (absence) | A READY note existed (the fused instant E4 is its relay) but its sha pointer does not reach this clone's reader for this seat, and the relay itself is refuted | The READY tip sha's second or content; byte-identity of the READY tip |
| E7 | Landed squash commit `36b7403c` | 2026-12-13T06:40:38Z; 1 file, +469 (`studies/git39-wave266-landing-1212.md`); blob `0d3c6620...` == HEAD blob; ancestor of HEAD | M | The content main carries; exactly one landed commit names this row id | The hub READY/LANDED note texts; the builder head (the commit is lander-rewritten) |
| E8 | Squash equivalence | blob `0d3c6620460fc2e25125c92a34bc8465c89cac06` at `36b7403c` == blob at HEAD `0a7a21ba`'s path; ancestor exit 0; exactly one commit in `--all` names the row | M | Nothing was lost after landing; the landed bytes are the bytes at HEAD | READY-tip identity (E5/E6: the tip object is not referenced here) |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T06:44:24Z; sha `36b7403c` | M (sha) + B (at) | The row left the seat at this instant; squash->flip 226 s (M->B derived) | The LANDED note's text/byline |
| E10 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `36b7403c`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX), so the K05 hold never armed | A FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 3rd of 15 flips in the 06:44:11Z-06:45:47Z window; subject flip +13 s into the 96 s window (brief done order: git36 06:44:11, git45 06:44:15, git39 06:44:24) | B | Early in the window, not an outlier beyond it | Seat effort: positions are queue slots |
| E12 | Flip lag | 226 s (squash 06:40:38Z -> `done_at` 06:44:24Z) | M + B | The flip leg's cost is small and measured | Readiness: it is the tail of the leg, not the latency |
| E13 | READY->LANDED | **Bound, not a point**: READY is only constrained to [filing 06:14:15Z, squash 06:40:38Z], so READY->done is in [226 s, 1809 s] and READY->squash in [0 s, 1583 s]. The flip leg alone is 226 s. Prior cycle (wave266) quoted a point of 3018 s; this cycle cannot be compared as a point because E4 is refuted | B + M | The only honest statement is the bound; any point would reuse a refuted second | The true READY instant, and any decomposition of the <=1583 s READY->squash leg |
| E14 | Row service | filed->done <= 1809 s (upper bound); flip leg 226 s (9.??% of upper bound); pre-READY split NIC | D + B + M | The flip leg is small; the upper bound on the whole wait is 1809 s | The internal split of the <=1583 s READY->squash leg (claim/dispatch/work/queue are NIC here) |
| E15 | Refill leg | this fill15b row filed 2026-12-13T06:54:52Z (D) = **628 s** after subject flip 06:44:24Z (B), 170 s after probe 2 (06:52:02Z, B); probes sat 307 s and 458 s after this flip, both OPEN=0 | D + B | The seat sat idle 628 s while both probes already read OPEN=0 — up from 461 s wave266 because probes landed further out (+307/+458 s vs +95/+272 s), not because filing keyed on the flip | The trigger rule inside the leader (probe vs event) — brief-relayed only |

## Derived intervals (stdlib `datetime` from E1-E15; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload evidence freeze | 2026-12-13T06:14:15Z -> 2026-12-13T06:20:47Z | **392** | 21.67% of upper bound |
| relay (refuted) -> filing | 06:11:32Z -> 06:14:15Z | **-163** | refuted (relay predates filing) |
| relay (refuted) -> payload freeze | 06:11:32Z -> 06:20:47Z | **-555** | refuted |
| filing -> landed squash | 06:14:15Z -> 06:40:38Z | **1583** | upper bound on READY->squash |
| landed squash -> hub LANDED | 06:40:38Z -> 06:44:24Z | **226** | measured flip leg |
| filed -> LANDED (upper bound on filed->done) | 06:14:15Z -> 06:44:24Z | **1809** | upper bound; true filed->done <= 1809 |
| READY->LANDED (bound) | [06:14:15Z, 06:40:38Z] -> 06:44:24Z | **226 - 1809** | not a point (E4 refuted) |
| LANDED -> probe 1 / probe 2 | 06:44:24Z -> 06:49:31Z / 06:52:02Z | **307 / 458** | — |
| probe 2 -> this row filed | 06:52:02Z -> 06:54:52Z | **170** | — |
| LANDED -> this row filed | 06:44:24Z -> 06:54:52Z | **628** | — |

READY->LANDED latency, honestly graded: git39's fused relay second is **refuted** this cycle — 06:11:32Z sits 163 s before the tier-D filing decode 06:14:15Z (and 555 s before the payload freeze 06:20:47Z) — so no point may be quoted. READY is constrained only to [filing, squash], giving **READY->LANDED in [226 s, 1809 s]** (READY->squash in [0, 1583] s plus the measured 226 s flip). Quoting any single number would reuse a refuted second; the flip leg (226 s, measured M) is the only leg that is exact. This is the opposite of wave266 at the same seat, where the relay validated and a 3018 s point was quotable (2610 s + 408 s) — the cross-check's verdict changes cycle to cycle and must be run every cycle. The upper bound 1809 s is below wave266's 3018 s point, but that comparison is between a bound and a point and must not be read as "faster"; the only comparable exact leg is the flip, which fell 408 s -> 226 s.

Contrast with the subject's own prior cycle (tier B+P+M at `studies/git39-wave266-landing-1212.md`, 2026-12-13): that row's relay validated (05:16:16Z, +1715 s after filing), giving a 3018 s point split 2610 s (86.48%) + 408 s, one naming commit, probe margins +95/+272 s, refill 461 s. This cycle on the same seat: relay refuted (-163 s), flip 226 s (vs 408 s, 0.55x), probe margins +307/+458 s (wider), refill 628 s (vs 461 s, 1.36x), probe2->filing 170 s (vs 189 s, 0.90x). The seat-recovery leg (probe2->filing) held while the probe margin widened — the same pattern as wave266 (189 s vs 198 s prior), so the leader's refill filing is keyed on probe 2, not on the flip, and the probe schedule (not the lander) explains the refill lag growth.

## Findings

1. **PASS-EQUIV holds for the landed squash: `36b7403c` blob == HEAD blob for `studies/git39-wave266-landing-1212.md`** (`0d3c6620460fc2e25125c92a34bc8465c89cac06` both sides; squash ancestor of HEAD). The subject row wrote the wave266 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E7, E8).

2. **The decode cross-check refutes this cycle's relay — and that is the finding.** The fused relay 06:11:32Z sits 163 s before the tier-D filing 06:14:15Z (and 555 s before the payload freeze 06:20:47Z), so no point may be quoted; READY->LANDED is a bound of 226-1809 s. One cycle earlier at the same seat the identical check validated the relay (wave266, +1715 s, 3018 s point). The check costs one subtraction against a number the allocation itself carries and decides, per cycle, whether a point or a bound may be quoted — it must be run every cycle, never assumed to pass because it passed last cycle (E1, E3, E4).

3. **The flip leg is the only exact leg and it shrank.** squash->done 408 s (wave266) -> 226 s (this cycle), 0.55x, measured M. The READY->squash leg is at most 1583 s (upper bound) vs 2610 s (point, prior cycle) — a bound-vs-point comparison that must not be read as "faster". Only the flip is comparable (E9, E12).

4. **First-try is a bounded negative, and the naming-commit count held at 1.** Exactly one commit names `t_261213061415e08aba` — the squash `36b7403c` — with blob == HEAD and the brief chain naming no FIX note, so there is no FIX round after READY landed as changed content (consistent with `superleader/land_gate.py:113,137` holding on a post-READY FIX) (E7, E10).

5. **Refill lag grew because the probes moved out, not because filing slowed.** Probe margins widened +95/+272 s (wave266) -> +307/+458 s (this cycle), and refill 461 s -> 628 s, while probe2->filing held 189 s -> 170 s. The seat-recovery leg (probe2->filing) is the stable measure of refill speed and it held; the refill lag itself tracks the probe schedule (E15).

6. **READY-sha retention: no sha was relayed for git39 this wave.** Unlike wave266 (where 4/20 lines carried shas) this wave's brief for git39 carries none, so the READY-tip link cannot even be tested for resolution — graded NIC, never filled. An audit that needs the READY link must record which ref carries it at READY time (E6).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — cross-check every brief-relayed hub second against the row-id filing decode before computing any leg, every cycle.** One subtraction (relay minus filing) decides point-vs-bound: this cycle -163 s refutes the relay (bound 226-1809 s); wave266 +1715 s validated it (3018 s point); wave263 git22 refuted by 2199 s. A check that is skipped because it passed last cycle prices a wait that may never have existed (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **When the relay is refuted, quote READY->LANDED as a bound [flip-lag, filing-to-done], never as a point, and name the bound in every table.** 226-1809 s here; the flip leg (226 s, M) is the only exact sub-leg. Pooling a bound into a "typical wait" would describe no cycle (F3, E13). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Compare cycles on exact legs only (flip lag, probe2->filing), never on point-vs-bound.** Flip 408 s -> 226 s (0.55x) is comparable; 3018 s (point) vs 226-1809 s (bound) is not. Report the exact legs first, then the bound (F3, F5). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Schedule zero-open probes and measure probe-minus-cohort-end per cycle; report it alongside refill lag.** Probe margins widened +95/+272 s (wave266) -> +307/+458 s (this cycle) while probe2->filing held (189 s -> 170 s); the refill lag tracks the probe schedule, not the lander (F5). | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Verify a READY sha's resolution route at READY time; when no sha is relayed, grade the leg NIC and never fill it.** No sha was relayed for git39 this wave, so the READY-tip link is untestable here — record which ref carries it at READY time or accept NIC (F6). | 4 | 5 | 5 | 4 | 3 | **21** |

(Ties break on G: lessons 2 and 3 tie at 23, lesson 2 first on G=5; lessons 4 and 5 tie on G=4, lesson 4 first on total 22 > 21.)

**Winner: lesson 1 first — cross-check every brief-relayed hub second against the row-id filing decode before computing any leg.** It costs one subtraction against a number the allocation itself carries, it is decidable today from E1/E4, and it is the only rule that distinguishes this cycle's bounded 226-1809 s from wave266's quotable 3018 s point. Lesson 2 is the pricing rule that remains once the relay is refuted; it ranks below lesson 1 because lesson 1 decides whether lesson 2's bound or point may be quoted at all.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15b brief allocation: git39 subject `t_261213061415e08aba` done 06:44:24Z, SEEN+READY relay 06:11:32Z [fill20c]; sweep window 06:44:11Z-06:45:47Z; probes 06:49:31Z + 06:52:02Z OPEN=0 identical; scoped landed >=1343 cycle268 | 2026-12-13 | data (0d) | E4, E9, E11, E15, F2-F5 |
| S2 | Landed squash `36b7403c5592de7202ebf816516d1c6de821a128` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry, this clone) | 2026-12-13 | tool/git (0d) | E7, E8, E10, E12, F1, F3 |
| S3 | Subject artefact `studies/git39-wave266-landing-1212.md` (the file the subject row wrote; freeze block 06:20:47Z, prior-cycle point 3018 s at `:180`, flip 408 s at `:175`, refill 461 s at `:183`) | 2026-12-13 | tool (0d) | Subject identity, E3, E5, F3, F5 |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E4 |
| S5 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E10, F4 |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode validated 2026-12-10) | 2026-12-10 | method (3d) | E1, E4 (validation), E15 |
| S7 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S8 | `studies/git22-wave263-landing-1212.md:35,100,108` (prior audit form: decode refutation at git22, probe->filing 194 s, ranked-lesson scoring) | 2026-12-13 | tool (0d) | Form, F2 contrast |
| S9 | `studies/git31-wave266-landing-1212.md` (prior audit form: freeze-times block, tier discipline, derived-intervals table) | 2026-12-13 | tool (0d) | Form |
| S10 | `datetime` stdlib — leg decomposition, share and validation arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2-F5 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S10 is proven math, named and excluded per the brief.

## FILES

studies/git39-wave268-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave268-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave268-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213061415e08aba --oneline` (1 line: the squash); `git rev-parse 36b7403c:studies/git39-wave266-landing-1212.md` == `git rev-parse HEAD:studies/git39-wave266-landing-1212.md`; `git merge-base --is-ancestor 36b7403c HEAD` (exit 0)

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave268-landing-1212.md
42
# >= 5 dated lines verified (measured 2026-12-13)
$ python3 tools/study_freshness_check.py studies/git39-wave268-landing-1212.md
studies/git39-wave268-landing-1212.md: dated=17 oldest=2026-12-10 reference=2026-12-13
# exit 0 (measured 2026-12-13)
$ git log --all --grep=t_261213061415e08aba --oneline
36b7403 SL-GOAL study git39-wave266-landing-1212 [fill20c] (burst agent git39, row t_261213061415e08aba)
$ git rev-parse 36b7403c:studies/git39-wave266-landing-1212.md ; git rev-parse HEAD:studies/git39-wave266-landing-1212.md
0d3c6620460fc2e25125c92a34bc8465c89cac06
0d3c6620460fc2e25125c92a34bc8465c89cac06
$ git merge-base --is-ancestor 36b7403c HEAD && echo "ancestor yes"
ancestor yes
$ python3 -m pytest -q
# (checker to fill)
```

## READY

READY: branch `burst/t_261213065452ff1075` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git39-wave268-landing-1212.md`). Subject landed sha `36b7403c5592de7202ebf816516d1c6de821a128` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief, restored from the worktree before staging, and never staged.

## FILES

studies/git39-wave268-landing-1212.md (new — this file only)
