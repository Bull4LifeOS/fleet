# Pool-health round trip: filed-to-landed cycle for git2's own rows and the fill38 freeze — 2026-12-12

Slug: `git2-pool-health-round-trip-1212` · Date: 2026-12-12 · Seat: git2 · This row: `t_26121210371575954c`
Subject rows audited (git-measured): `t_261212055254c35898` (LANDED commit `efb463ecee18`, 2026-12-12T06:09:55Z git) and `t_2612120753021e55b4` (LANDED commit `9590ec7096e6`, 2026-12-12T10:24:40Z git); pool context from the fill38 brief freeze 2026-12-12T10:24:31Z-10:28:04Z.

FILES: studies/git2-pool-health-round-trip-1212.md (new, this study only)

## Stand-down check (Done-when 0)

- `studies/git2-pool-health-round-trip-1212.md` is absent in this worktree at the start of this run (checked before the first edit).
- `git log --all --oneline -- studies/git2-pool-health-round-trip-1212.md` returns 0 lines, so no other row landed this file first. This seat does not stand down.
- Brief CHECK red before write: `grep -cE '[0-9]{4}-[0-9]{2}-[0-2}'` on a non-existent file exits 2 (no such file) before the write below; the real CHECK is run after.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit the round trip of a study row through the pool — filed -> claimed -> SEEN -> READY -> LANDED -> scoped-landed count — for git2's own rows, using the fill38 freeze (2026-12-12T10:24:31Z-10:28:04Z) as the pool context. Measure READY->LANDED latency where a note second exists, first-try vs FIX-rounds where evidenced, and state every unmeasurable leg as NIC/n/p with bounds instead of a point. Deliverable: this one file — evidence table with timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The predecessor `studies/git2-wave37-firstflip-1212.md` (landed 2026-12-12T02:24:56-05:00) already fixed the PASS-ID/PARTIAL-NOTE tiering, the row-id join, the conditional-READY-bound discipline, and the "no point estimate for READY->LANDED" rule. This study replays only the round-trip leg (claim/SEEN included) for git2's own rows and re-tests the discipline against the fill38 freeze numbers. No new tool, no new cap.
- **DATA:** Git replay this run at HEAD `9590ec7096e623f020c9250a44b9ecb6ff0a0b02` (2026-12-12T05:24:40-05:00 = 2026-12-12T10:24:40Z) for the two subject commits; fill38 brief freeze 2026-12-12T10:24:31Z-10:28:04Z and its stated counts (tier B, hub-stated, not re-measured in clone); `superleader/land_gate.py` gate shape (rule form, tier G); `tools/study_freshness_check.py` (60-day threshold, measured this run). No board note ledger lives in this clone, so claim/SEEN/READY seconds stay NIC/n/p — never upgraded.
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the two subject commits in git (resolve, ancestor, subject, files, parent, UTC conversion, `--all --grep` count); (3) tabulate the round-trip legs with a tier per timestamp, labelling NIC/n/p where no note second exists and giving bounds only; (4) join the fill38 freeze numbers (tier B) as pool context without re-measuring them; (5) ranked conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-pool-health-round-trip-1212.md` carries >=5 dated lines (measured count recorded with the READY note); evidence table with tiers; >=5 dated sources; ranked conclusion; `git status` shows only this studies file added by this row; full suite green as reported by the checker.

## Freezes (every count below is true only at its stated freeze)

- Clone HEAD freeze: `9590ec7096e623f020c9250a44b9ecb6ff0a0b02` at 2026-12-12T05:24:40-05:00 = 2026-12-12T10:24:40Z (tier G, git, measured this run). This is the same second as the fill38 zeroing-probe end-ish (probe window closed 10:28:04Z) — the clone was captured inside the freeze window.
- Fill38 brief freeze: 2026-12-12T10:24:31Z-10:28:04Z (tier B, brief-stated, hub clock; not re-measured in clone). All pool counts below are tier B at that window.
- Row filed: this row `t_26121210371575954c` decodes to 2026-12-12T10:37:15Z (tier G-derived, row-id decode per `studies/git34-wave35-firstflip-1212.md`, 2026-12-12) — 9 min 11 s after the freeze window closed; i.e. this refill row was filed after the zeroing probe, it does not precede it.
- Provenance key: **G** = measured in this clone this run; **B** = brief/hub-stated, not re-measurable in clone; **D** = stdlib arithmetic on labelled inputs; **NIC** = not in clone (no board DB/export). Missing clocks are written n/p, never borrowed from a sibling row.

## Question

What is the honest round-trip of a study row through the pool — filed -> claimed -> SEEN -> READY -> LANDED -> scoped-landed — for git2's own rows, and what does the fill38 freeze (2026-12-12T10:24:31Z-10:28:04Z) say about the pool's state at the moment this row was filed? Three sub-questions: (a) which legs of git2's own rows are measurable in git, and which are NIC forever from clone evidence? (b) what bounds (not point estimates) can be stated for READY->LANDED and filed->landed? (c) did the fill38 freeze show a pool that needed refill (38 zeroed seats, open=11) and does this row's filing (10:37:15Z) follow that probe?

## Subject rows (git-measured identity)

| Row | Subject commit (git) | Committer UTC (G) | Files | Parent | `--all --grep` hits | Blob == HEAD? |
|---|---|---|---|---|---|---|
| `t_261212055254c35898` | `efb463ecee18ee5e472a4003fa556b00556663dd` | 2026-12-12T06:09:55Z | `skills/superleader/references/delegation-briefs.md`, 2 ins / 2 del | `2a2d6991d561` (2026-12-12T05:54:36Z) | 1 | yes (`ba8e83809a3c`) |
| `t_2612120753021e55b4` | `9590ec7096e623f020c9250a44b9ecb6ff0a0b02` | 2026-12-12T10:24:40Z | 1 file (RESTART-MIDTURN study) | HEAD of this worktree | 1 | n/a (HEAD itself) |

Both resolve as ancestors of the clone HEAD at the freeze (tier G, measured this run). Each row id appears in exactly one commit subject (tier G).

## Evidence table — round-trip legs, graded per leg

Tiers: G = measured in git/code this run; B = brief/hub-stated; NIC = not in clone; D = derived.

| # | Leg | Subject `t_261212055254c35898` | Subject `t_2612120753021e55b4` | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|---|
| 1 | Row filed (row-id decode) | 2026-12-12T05:52:54Z | 2026-12-12T07:53:02Z | G (decode) | Filing clock of each row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | second n/p | NIC | Nothing alone — a required input shape (`land_gate.py:50-51,145-147`) | That a checker/leader saw the work, or when |
| 3 | READY note (branch/sha) | second, branch, sha n/p | second, branch, sha n/p | NIC | Nothing alone in clone | Its own occurrence/second; only the landed commit corroborates that a landable sha existed |
| 4 | Landed commit (git) | `efb463ecee18` at 2026-12-12T06:09:55Z | `9590ec7096e6` at 2026-12-12T10:24:40Z | G | Identity PASS-ID: one `--all --grep` hit per row, ancestor of HEAD, single subject file | Any hub note text — git carries no notes |
| 5 | Hub LANDED flip | 2026-12-12T06:18:08Z | n/p in this brief (not named) | B (first) / NIC (second) | Position in the wave (first of 23 allocated, tier B) | Git identity — pairing rests on the row id in the commit subject |
| 6 | FIX round (first-try vs retry) | no FIX second in clone; brief names no FIX leg for this row | n/p | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T10:24:40Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 7 | Brief-404 / mirror lag | no such leg in clone; this fill38 brief was readable at claim this run | n/p | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag |
| 8 | Scoped-landed count bump | included in the cycle168 "scoped landed >=751" (tier B) | included in the same cumulative count | B | Cumulative accounting only | Per-row attribution of the +18 this cycle |

Read strictly: rows 4 is PASS-ID for both subjects. Rows 2, 3, 6 are the lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable as a required proof set but NIC as occurrences in this clone. Row 5 is the only landing-second evidence and it is tier B for the first subject. Any sentence of the form "READY was posted at HH:MM:SS" for either row would invent a timestamp; this study does not write one.

## Round-trip bounds (D, no point estimates)

| Stage | Subject `t_261212055254c35898` | Subject `t_2612120753021e55b4` | Note |
|---|---|---|---|
| Filed -> lander commit | 1021 s (05:52:54Z -> 06:09:55Z) | n/p (no earlier filing clock joinable to a commit in clone beyond the decode) | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 493 s (06:09:55Z -> 06:18:08Z) | n/p (hub second not named in this brief) | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 1514 s | n/p | G-B derived where both clocks exist |
| READY -> hub LANDED | (493 s, 1514 s] (bounds only) | n/p (no hub second) | READY must precede the lander commit and follow filing (`land_gate.py:110-159`); no point estimate claimable |
| Hub LANDED -> leader probe (fill38) | 06:18:08Z -> 10:24:31Z = 14783 s | 10:24:40Z sits inside the probe window | B/G derived; the first subject's landing was ~4.1 h before the freeze |

The 493 s figure is commit->hub sweep lag — quoting it as READY->LANDED would manufacture a latency this clone cannot support. The tighter <=1294 s bound from the recorded burst prefix `2491a3c7` at 2026-12-12T05:56:34Z is conditional on a record in another study whose object is absent here: it narrows the bound if true, it never becomes a point either way.

## Fill38 freeze as pool context (tier B, brief-stated, not re-measured)

| Fact | Value | Tier | Source |
|---|---|---|---|
| Freeze window | 2026-12-12T10:24:31Z-10:28:04Z | B | fill38 brief |
| Zero-open seats | 38 (git5, git13, git14, git16-git50) | B | fill38 brief |
| Open after zeroing | 11 (11 todo, 0 claimed) | B | fill38 brief |
| Trigger | git2's FIX-class row landed 2026-12-12T10:26:29Z (3 FIX rounds then LANDED) | B | fill38 brief |
| Other open rows | 11 todo across git1/3/4/6-12/15; 8 blocked (7 HELP + 1 READY-flipped git4) | B | fill38 brief |
| git15 row | todo/unclaimed since 2026-12-12T06:25:08Z (resume confirmed, no pickup) | B | fill38 brief |
| fill24b | all 24 done (0 todo/claimed/running/blocked) | B | fill38 brief |
| Scoped landed | >=751 cumulative, +18 this cycle | B | fill38 brief |
| Landing wave | +25 rows, 2026-12-12T09:47:19Z-09:47:58Z (18 rows) | B | fill38 brief |

Reading: the freeze shows a pool that had zeroed 38 seats (every seat except git1-4, 6-12, 15) and dropped open to 11, i.e. a refill was required to restore open>=50 and every-seat>=1. git2 itself landed a FIX-class row at 10:26:29Z (tier B) inside that window — the very act that contributed to zeroing. This row (filed 10:37:15Z) is the refill: one study per zeroed seat, including git2's own `git2-pool-health-round-trip-1212.md`. The probe closed 10:28:04Z and this row was filed 9 min 11 s later, so it follows the probe, it does not precede it. No number above is re-measured in clone; if a hub export contradicts a brief instant, the table must be re-issued, not patched silently.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit kind, lander-commit sha/time, hub LANDED second — captured at flip time, row-id keyed. This study proves the cost again: for both git2 rows audited here, every note leg (claim/SEEN/READY/FIX) is NIC forever from clone evidence, READY->LANDED is only bounded ((493 s, 1514 s] for the first subject), and first-try cannot be separated from a retry. With the export, rules 2-6 below become one-line readouts instead of replays.
2. **Join waves by row id, never by wave label.** Brief wave37, subject commit `SL-X CHECK` (no wave) and block-mate wave34/wave35/PLAN names disagree inside one landing block (measured 2026-12-12); the commit-subject row id is the only stable key. Print both labels beside any wave claim, or the census silently mixes cohorts.
3. **Verify squash equivalence by blob at HEAD, not by subject text.** `git rev-parse <landed>:<path>` == `git rev-parse HEAD:<path>` (here `ba8e83809a3c` for the first subject, 2026-12-12) plus one `--grep` hit + ancestor + single-file stat is the strongest identity a clone can state. Make it the standard landed-sha check.
4. **State READY latency only when a READY second exists; otherwise print filed->git and filed->hub bounds and label the leg NIC.** Never relabel git->hub lag (here 493 s) as READY->LANDED time, and never promote a conditional tightening (here <=1294 s on a B-recorded prefix whose object is absent) into a measurement.
5. **Report wave lags as range + direction, not one median.** Here 493->274 s monotonic (n=23, 2026-12-12) while the predecessor wave ran 245->188 s with one 1 s uptick. A single median across either drift describes no actual end row; segment the block before quoting speed.
6. **Keep hub ranks honest about unallocated commits and later sub-blocks.** Two of the 25 first-sub-block git commits have no hub second in the allocation, and a second 21-commit sub-block follows 535 s later with hub seconds n/p here: write "1st of 23 allocated (hub)" and "1st of 25 commits in the sub-block (git)", never a bare "1st of 25", and never merge the second sub-block into this census.
7. **Treat a fill freeze as a measurement, not a feeling.** The fill38 freeze (10:24:31Z-10:28:04Z) states 38 zeroed seats and open=11 with probe times; this row cites those times instead of re-counting. A claim about a machine, seat or account is read live (uptime, boot time, logs, usage), never felt or relayed (H10).

**Winner: rule 1, executed first** — every other rule in this study is a workaround for the missing note-leg export; with it, rules 3-6 become one-line readouts instead of replays.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill38 brief (git2 allocation implied by row title `git2-pool-health-round-trip-1212`; freeze 2026-12-12T10:24:31Z-10:28:04Z; 38 zeroed seats; open=11; git2 FIX-class row landed 10:26:29Z; 11 todo / 8 blocked; git15 since 06:25:08Z; fill24b 24/24; scoped landed >=751 +18; landing wave +25 09:47:19Z-09:47:58Z) | 2026-12-12 | brief, hub-stated (within 60d) |
| S2 | Git replay this run at HEAD `9590ec7096e623f020c9250a44b9ecb6ff0a0b02` (two subject commits resolve/ancestor/subject/file; UTC conversions; order/lag arithmetic) | 2026-12-12 | measured (within 60d) |
| S3 | Landed commit `efb463ecee18ee5e472a4003fa556b00556663dd` (`delegation-briefs.md`, 2 ins/2 del, parent `2a2d6991d561`, committer 2026-12-12T06:09:55Z) | 2026-12-12 | measured (within 60d) |
| S4 | Landed commit `9590ec7096e623f020c9250a44b9ecb6ff0a0b02` (RESTART-MIDTURN study, committer 2026-12-12T10:24:40Z) | 2026-12-12 | measured (within 60d) |
| S5 | `studies/git2-wave37-firstflip-1212.md` (predecessor: PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer, conditional READY bound, lag-taper reading) | 2026-12-12 | study (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 43-51; last commit 2026-12-09) | 2026-12-09 | tool (within 60d) |
| S7 | `tools/study_freshness_check.py` (60-day tool threshold; selftest 13/13 this run) | 2026-12-10 | tool (within 60d) |

7 dated sources; all within 60 days of 2026-12-12. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC/n/p) wherever graded above; nothing hub-side was re-measured in this clone, and no number above rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, blocked-row notes, scoped-landed count) are brief-supplied; only filing/commit/parent clocks were re-measured in this clone. If a hub export contradicts a brief instant, the wave table and every D lag using it must be re-issued, not patched silently.
- The filed->commit leg (1021 s for the first subject) mixes claim, work, possible retries and drain wait; no work-time or first-try claim is made from it. READY->LANDED stays a bound until a note export supplies the READY second (lesson 1), and the conditional <=1294 s tightening rests on a burst prefix (`2491a3c7`) whose object is absent in this clone — if that record is wrong, the tightening is withdrawn and the (493 s, 1514 s] bound stands alone.
- Single pool context, n=2 subject rows: the round-trip grading rests on n=2; re-check on the next drain window before treating either as settled.
- The second subject (`t_2612120753021e55b4`) has no hub LANDED second named in this brief, so its filed->hub and READY->hub legs are entirely n/p; only its git commit and filing decode are claimable.

## FILES

studies/git2-pool-health-round-trip-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-pool-health-round-trip-1212.md` (floor >= 5; measured count recorded with the READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git2-pool-health-round-trip-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_26121210371575954c`; tip sha on the row note (supervisor pushes).
One new file: `studies/git2-pool-health-round-trip-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
