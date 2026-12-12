# First flip of the wave39 landing: git19's row `t_261212065326628163` — `8cbc5014c8c5` — 2026-12-12

Slug: `git19-wave39-landing-1212` · Date: 2026-12-12 · Seat: git19 · This row: `t_261212072045118c08` (SL-GOAL fill17b, cycle155 replacements) · Subject row: `t_261212065326628163` (`SL-PLAN round 33 (areas A B): plan the next 20 rows`, burst agent git9, brief-stated done 2026-12-12T07:13:43Z — the FIRST flip of the wave)

FILES: studies/git19-wave39-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git19-wave39-landing-1212.md` is absent in this worktree and `git log --all --oneline -- studies/git19-wave39-landing-1212.md` is empty (0 lines), so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave39-landing-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T07:20:09Z (OPEN=0 for all seventeen allocated seats; brief tier B, 386 s after the subject LANDED second); clone HEAD freeze = `09c6b5746f73` at 2026-12-12T07:54:52Z (`2026-12-12T02:54:52-05:00` converted, tier G). Every count below is true only at its stated freeze; brief context at the probe (~20 READY rows still awaiting verdicts at cycle155; git15 row todo re-offered, FIX closed at main `3adb381`, orchestrator resume pending engine, evidence only; fill16b/fill23b rows claimed-stuck on a BURST brief-404 mirror lag; 7 HELP-blocked rows still blocked) is tier B at 2026-12-12T07:20:09Z and is not re-measured here.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed); **G** = measured in this clone this run (`git show` / `git log` / row-id decode); **D** = stdlib arithmetic on the labelled inputs, recomputed this run; **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Fill17b git19 allocation: audit the just-landed row `t_261212065326628163` (brief-stated LANDED 2026-12-12T07:13:43Z as the FIRST flip of the wave, 25 git rows landed 2026-12-12T07:13:43Z-07:15:04Z): reconstruct its note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), measure READY->LANDED latency and first-try vs FIX-rounds, check brief-404/mirror lag, then >=5 dated sources and a ranked fleet lesson (first = do first). Deliverable: this one file. Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own predecessor studies `studies/git19-wave35-landing-1212.md` and `studies/git19-wave31-landing-1212.md` (2026-12-12) already fixed this seat's tier discipline, two-clock method and PASS-ID grade; `studies/git42-firstflip-1212.md` (2026-12-12) owns the first-flip stage-table method and the allocated-vs-wave disclaimer at n=24; `studies/git25-wave36-firstflip-1212.md` (2026-12-12) owns the near-constant-lag and wave-label-drift readings; `superleader/land_gate.py` (2026-12-09) is the rule a lander mirrors. This study replays only the subject row's git identity and wave position, and re-tests first-flip at n=17 allocated / 25 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (2026-12-12T07:54:52Z). Subject landed commit `8cbc5014c8c5eec651a5fe22c79583e009448bfa`: resolves, ancestor of HEAD, subject names git9 + `t_261212065326628163`, 1 file (`docs/next_rows/A-c12-exact-model-zero-price.md`, 34 insertions), parent `406e28280acdd68a4f510f0145e637b0b03983a1` (the Feed commit, pre-wave HEAD, 2026-12-12T06:53:20Z); git stamp `2026-12-12T02:09:39-05:00` converts to 2026-12-12T07:09:39Z (G); `git log --all --grep=t_261212065326628163` = exactly one commit (G). The file was later removed by the Feed commit `e6005825fbfb` (2026-12-12T07:53:14Z), which folded the planned briefs into board rows, so no blob-at-HEAD equality check applies (the landed blob `386dd2611cc5` is recoverable only at `8cbc501`, not at HEAD). Hub LANDED second 2026-12-12T07:13:43Z, the wave window 2026-12-12T07:13:43Z-07:15:04Z, the sixteen sibling allocated done seconds, the probe and the other-open-rows context are brief-stated (B): no board note ledger lives in this clone, so claim/SEEN/READY/FIX seconds stay NIC/n/p — never upgraded. `tools/test_study_door.py` is absent in this checkout (`tools/` holds only `study_freshness_check.py`), so this note ships inside the deliverable, per the precedent in `studies/git42-firstflip-1212.md:7-37` (2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the subject commit in git (resolve, ancestor, subject, files, parent, committer UTC converted from -05:00, `--all --grep` count, landed blob); (3) replay all 25 wave commits the same way and join the two allocated brief hub seconds that resolve to commits in this clone (G+B) as lags (D), labelling the other twenty-three hub seconds n/p; (4) stage table filed -> commit -> hub, with READY left n/p and READY->LANDED bounded, not invented; (5) wave-order test git vs hub (n=17 allocated where resolvable, plus the eight unallocated git commits); (6) FIX/first-try reading against the brief (no FIX named for this row; mirror-lag note); (7) ranked conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave39-landing-1212.md` carries >=5 dated lines (measured count on the READY note); subject note chain tabulated with a tier per timestamp and LANDED sha `8cbc5014c8c5`; >=5 dated sources; ranked conclusion; `git status` shows only this studies file added by this row (pre-existing harness `opencode.json` edit excluded); full suite green with the count on the READY note.

## Question

Was git19's row the first flip of the wave39 landing on both clocks, and what did the lander have to see before the brief-stated hub flip at 2026-12-12T07:13:43Z? Three sub-questions decide it: (a) does a git commit naming git9 + `t_261212065326628163` exist, land exactly one file, and sit first in the wave's commit order? (b) does its committer time, converted to UTC, sit coherently before the hub LANDED second, and does git order track hub order for the rows that are resolvable? (c) can claim/SEEN/READY seconds, READY->LANDED latency, or a FIX/first-try verdict be read from this clone at all — and if not, what bounds are honest?

## Evidence boundary

- **G (measured in git/code this run, 2026-12-12):** every commit sha, subject, parent, tree, committer time, file stat and blob below (`git log --all`, `git show`, `git rev-parse`, `git merge-base`, row-id decode).
- **B (brief/hub-stated 2026-12-12):** the seventeen allocated `done_at` seconds, the wave window 2026-12-12T07:13:43Z-07:15:04Z, the first-flip/last-flip labels, the probe 2026-12-12T07:20:09Z, the ~20 READY-awaiting census, the git15 evidence note, the fill16b/fill23b brief-404 note and the 7 HELP-blocked note. No board artefact in the clone carries them (`.gitignore` excludes `.superleader/`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the subject row, and any brief-404/mirror-lag artefact for it. Also NIC: the git commits for fifteen of the seventeen allocated subject rows (their row ids return zero hits in `git log --all`), so their git seconds and their pairing with the wave's commit order are unverifiable here. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git this run (2026-12-12); B = brief/hub-stated 2026-12-12; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212065326628163` (row-id decode `261212065326`) | 2026-12-12T06:53:26Z | G (decode; house decode validated in `studies/git9-first-flip-1212.md:64`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present in the landed doc (`docs/next_rows/A-c12-exact-model-zero-price.md`, 34 insertions) | G (content) / NIC (posting second) | The landed attempt carried a planned brief for areas A B (C12 exact-model zero price) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch and sha n/p | NIC (form: G, `superleader/land_gate.py:45-47,62-67,139-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Pre-land seat branch sha | no branch named for `t_261212065326628163` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 6 for the one-copy proof instead) |
| 6 | Landed commit `8cbc5014c8c5eec651a5fe22c79583e009448bfa`, subject names git9 + row, 1 file (`docs/next_rows/A-c12-exact-model-zero-price.md`, 34 insertions), parent `406e28280acdd68a4f510f0145e637b0b03983a1` | committer 2026-12-12T07:09:39Z (`2026-12-12T02:09:39-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `09c6b5746f73`, single allocated file, parent is the pre-wave HEAD `406e28280acd` (Feed commit, 2026-12-12T06:53:20Z) | Any hub note text — git carries no notes; the landed file was later removed by `e6005825fbfb` (2026-12-12T07:53:14Z), so no blob-at-HEAD equality check applies |
| 7 | Landed blob at the subject commit | `386dd2611cc5c7be8b1d1fadc049292526577ce9` | G | The landed content is recoverable at `8cbc501` alone | Equality with HEAD (the file is absent at HEAD) or with any seat branch (none survives) |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T07:13:43Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 244 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on the 244 s clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T07:54:52Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief-404 / mirror lag for this row | no such leg in clone; the brief's fill16b/fill23b brief-404 rows are other rows | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag on 2026-12-12 (the brief's brief-404 rows are the fill16b/fill23b cohort, other rows) |
| 11 | Leader OPEN=0 probe for the seventeen seats | 2026-12-12T07:20:09Z, 386 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill17b study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject. Rows 2, 4, 9 are the lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable as a required proof set but NIC as occurrences in this clone. Row 8 is the only landing-second evidence and it is tier B. Any sentence of the form "READY was posted at HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T06:53:26Z -> 07:09:39Z | 973 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 07:09:39Z -> 07:13:43Z | 244 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 06:53:26Z -> 07:13:43Z | 1217 s | 244 s is ~20% of the total |
| READY -> hub LANDED | READY at n/p -> 07:13:43Z | >244 s and <=1217 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 07:13:43Z -> 07:20:09Z | 386 s | B clocks |

## Wave-order test — does first flip track commit order? (D, n=17 allocated / 25 commits)

Replayed 2026-12-12 at HEAD `09c6b5746f73`: the block after pre-wave parent `406e28280acd` is 25 commits (2026-12-12T07:09:39Z-07:11:36Z, span 117 s, tier G, converted from -05:00 stamps); every commit below resolves to one `--all --grep` hit, is an ancestor of HEAD, names its seat + row and lands exactly one file (G). Hub LANDED seconds are brief tier B where a row is among the seventeen allocated subject rows whose commit is in this clone, else n/p; lags are derived (D). Commit shas shown truncated to 12; full subject sha in row 6 above.

| Pos (git) | Seat | Row (commit subject) | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|---|
| 1 | **git9** | t_261212065326628163 (subject) | **8cbc5014c8c5** | **2026-12-12T07:09:39Z** | **2026-12-12T07:13:43Z** | **244** |
| 2 | git10 | t_2612120653277ceff7 | 2a1e942e01e7 | 2026-12-12T07:09:45Z | n/p (not in allocated set) | — |
| 3 | git8 | t_2612120653264c31f6 | 98a6d6558ead | 2026-12-12T07:10:04Z | n/p | — |
| 4 | git22 | t_261212062334473e46 | b1bc8a5903e0 | 2026-12-12T07:10:07Z | n/p (allocated git22 is t_261212065334473e46, a different row id) | — |
| 5 | git37 | t_261212062348709dd5 | 18cff393049f | 2026-12-12T07:10:11Z | n/p | — |
| 6 | git12 | t_261212065327aed483 | 1bbe25e6e52c | 2026-12-12T07:10:16Z | n/p | — |
| 7 | git11 | t_261212065327cbe52f (allocated git13 subject) | e3684fe91366 | 2026-12-12T07:10:24Z | 2026-12-12T07:13:58Z (brief, tier B) | 214 |
| 8 | git34 | t_2612120623449c78d6 | 17caddea3630 | 2026-12-12T07:10:28Z | n/p | — |
| 9 | git7 | t_2612120623205ff4ab | 884c73ae5961 | 2026-12-12T07:10:31Z | n/p | — |
| 10 | git27 | t_261212064800a17dd3 | 311a5be86e06 | 2026-12-12T07:10:34Z | n/p | — |
| 11 | git1 | t_261212062314129a8c | 8009f079515b | 2026-12-12T07:10:38Z | n/p | — |
| 12 | git3 | t_2612120647522795f7 | 6eacb498d4c5 | 2026-12-12T07:10:45Z | n/p | — |
| 13 | git33 | t_2612120623429c9895 | f3ba113e0ba0 | 2026-12-12T07:10:49Z | n/p | — |
| 14 | git30 | t_26121206480418ba81 | f09ee32a7369 | 2026-12-12T07:10:55Z | n/p | — |
| 15 | git24 | t_2612120647598649b5 | 485c8a7ec63c | 2026-12-12T07:11:01Z | n/p (allocated git24 is t_261212065335e3fa1c, a different row id) | — |
| 16 | git36 | t_261212062346ba4c5a | 02a970687f94 | 2026-12-12T07:11:06Z | n/p (allocated git36 is t_261212065348a79821) | — |
| 17 | git25 | t_261212060208ce531a | a1e7b370bb76 | 2026-12-12T07:11:09Z | n/p | — |
| 18 | git31 | t_261212064805432902 | 7d0948258686 | 2026-12-12T07:11:14Z | n/p (allocated git31 is t_261212065342060078) | — |
| 19 | git46 | t_26121206482121ac63 | 58b26446bfa1 | 2026-12-12T07:11:18Z | n/p (allocated git46 is t_2612120653568481a4) | — |
| 20 | git13 | t_26121206232449c15f | e0be2ed87391 | 2026-12-12T07:11:21Z | n/p (allocated git13 is t_261212065327cbe52f, paired at pos 7) | — |
| 21 | git16 | t_261212062327dc852a | 69b80e21abbb | 2026-12-12T07:11:24Z | n/p (allocated git16 is t_261212065326348346) | — |
| 22 | git19 | t_26121206233083b38c | e7864b76cfb7 | 2026-12-12T07:11:27Z | n/p | — |
| 23 | git49 | t_261212064826b4629a | a8a88e70690a | 2026-12-12T07:11:31Z | n/p | — |
| 24 | git40 | t_261212062352db08e1 | 4679b533e383 | 2026-12-12T07:11:33Z | n/p (allocated git40 is t_26121206535439503a) | — |
| 25 | git28 | t_2612120623391403c7 | ec910be8d3e6 | 2026-12-12T07:11:36Z | n/p (allocated git28 is t_2612120653391813c6) | — |

Readings (D, G order vs B order):

1. **First on both clocks (for the resolvable rows).** Git topological order over `406e28280acd..ec910be8d3e6` is 25 commits (2026-12-12T07:09:39Z-07:11:36Z, span 117 s); the subject `8cbc5014c8c5` is the first commit, its parent is the pre-wave HEAD `406e28280acd`, and its hub second 07:13:43Z is the first of the allocated. The only allocated subject row that resolves to a commit in this clone besides the subject is git13's `t_261212065327cbe52f` at pos 7 (git 07:10:24Z, hub 07:13:58Z, lag 214 s); both agree that git order leads hub order. The other fifteen allocated subject rows' commits are absent from this clone, so their git positions cannot be stated (mirror lag, NIC) — only their tier-B hub seconds are citable, never a git second.
2. **The 25 commits are one linear chain; the 8 unallocated commits inside it are named.** Positions 2, 3, 5, 6, 8-14, 17-19, 22-25 carry rows whose seat label (git8, git10, git12, git25, git30, git31, git33, git34, git40, git46, git49, and the study rows git1/git3/git7/git19/git27/git49) is in the commit subject and whose row id is in the clone, but the fill17b allocation gives no hub second for any of them. So the honest claim is "1st of 2 resolvable allocated rows (hub, B) and 1st of 25 commits (git, G)" — never a bare "1st of 17" or "1st of 25" on the hub clock. The first-flip claim itself is safe because the subject is pos 1 on the git clock and pos 1 among the resolvable allocated rows.
3. **The two resolvable lags are 244 s and 214 s, a 30 s spread across six positions.** That is a cadence description, not a speed ranking: pos 1 (244 s) is the *slower* of the two resolvable rows, so crediting the head seat with speed would invert the evidence (predecessor rule, 2026-12-12). The other twenty-three block commits have no hub second to lag against.
4. **Hub span vs git span (endpoints only).** Allocated hub span for the two resolvable rows is 15 s (07:13:43Z-07:13:58Z, D) vs git span 45 s (07:09:39Z-07:10:24Z, G); the full wave hub span is 81 s (07:13:43Z-07:15:04Z, B) vs the full git span 117 s (G). Both clocks are dense here; position is evidence, spacing is not identity.
5. **Boundaries are clean.** Pre-wave quiet: parent `406e28280acd` at 2026-12-12T06:53:20Z, 979 s before the block's first commit (tier G, the Feed commit). Next commit after the block is `0597d24` at 2026-12-12T07:24:33Z, 777 s after this block's last commit (tier G) — a separate cohort, not part of this wave. The ~20 READY rows cited at the probe (tier B, 2026-12-12T07:20:09Z) had not landed by HEAD in this block; merging their future block into this census would corrupt both.
6. **Mirror lag is the dominant gap.** Fifteen of the seventeen allocated subject rows (git16, git22, git24, git26, git27, git28, git30, git31, git33, git34, git36, git37, git39, git40, git46) return zero hits in `git log --all` (verified 2026-12-12), so their git commits are not in this clone even though their tier-B hub seconds (07:13:51Z-07:14:31Z) are stated. The block's commit with the closest row id (e.g. `t_261212062334473e46` vs allocated `t_261212065334473e46`) is a different row filed an hour earlier — never pair by suffix or by clock proximity. This is the same mirror-lag condition the brief flags for the fill16b/fill23b rows.

## Findings

1. **The subject landing is identity-proven and first: PASS-ID, PARTIAL-NOTE.** Commit `8cbc5014c8c5` is the only commit in all refs naming `t_261212065326628163`, is an ancestor of HEAD `09c6b5746f73`, lands exactly one file (34 insertions), and is the first commit after pre-wave parent `406e28280acd` (all measured 2026-12-12). Its brief hub flip 2026-12-12T07:13:43Z is tier B and is paired by row id, never by the 244 s clock proximity. The landed file was later consumed by the Feed commit `e6005825fbfb` (2026-12-12T07:53:14Z), so equivalence stops at PASS-ID (no blob-at-HEAD check).
2. **Squash equivalence: one-copy proof, no seat-branch diff, no HEAD blob.** No branch named for this row survives in refs, and the landed file is absent at HEAD, so the brief's "verify squash equivalence yourself" resolves to the in-clone recipe: `--all --grep` exactly one hit + ancestor + subject seat/row + single-file stat (34 insertions) + parent = pre-wave HEAD. A hidden second copy or a non-ancestor squash would have shown as a second hit or a failed ancestor check; neither occurs. The landed blob `386dd2611cc5` survives only at `8cbc501`.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim seconds are NIC (no board ledger in clone); the defensible statement is READY->hub in (244 s, 1217 s] by the gate shape (READY precedes the lander commit, follows filing). The 244 s figure is commit->hub sweep lag — quoting it as READY->LANDED would manufacture a latency this clone cannot support, exactly the error the predecessor studies refused (2026-12-12).
4. **First-try is not proven; no-FIX is a tier-B negative.** The brief names no FIX leg for this row, and no FIX leg for this row exists in-clone — but FIX/BURST exits also live only on the hub (`burst/supervisor.py` door exits, see Sources). The honest verdict is "no FIX round evidenced at the 2026-12-12T07:54:52Z freeze", with filed->commit (973 s, D) as context, not proof. First position and first-try stay separate columns. The brief's fill16b/fill23b brief-404 note covers other rows and proves nothing here.
5. **The -05:00 offset trap repeats.** The subject stamp reads 2026-12-12T02:09:39-05:00 local but converts to 2026-12-12T07:09:39Z UTC — before conversion it appears to predate its own filing (06:53:26Z) by hours and land in the wrong position against its parent (2026-12-12T06:53:20Z). Convert before any date join, or the head commit inverts against the pre-wave HEAD.
6. **Mirror lag, not a missing wave.** Fifteen of the seventeen allocated subject rows are absent from this clone (zero `--all --grep` hits, verified 2026-12-12), even though their tier-B hub seconds (07:13:51Z-07:14:31Z) are stated and their commits would have to sit inside the 25-block (07:09:39Z-07:11:36Z) if the wave order holds. The block commits with the closest row ids (`t_261212062334473e46` vs allocated `t_261212065334473e46`) are different rows filed an hour earlier. This is the BRIEF-MIRROR condition the brief flags, not a wave that failed to land. Only two allocated rows (git19's subject and git13's `t_261212065327cbe52f`) are resolvable in this clone.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed (row id), claim/SEEN second, READY second + branch/sha, any FIX/BURST exit kind, lander-commit sha/time, hub LANDED second — captured at flip time, row-id keyed. This wave proves the cost again: for the head row on 2026-12-12 every note leg is NIC forever from clone evidence, READY->LANDED is only bounded (244 s, 1217 s], and first-try cannot be separated from a retry. Fifteen of the seventeen allocated rows' commits are not even in the clone.
2. **Resolve mirror lag before treating a wave as audited.** Fifteen of seventeen allocated subject rows have no commit in this clone (verified 2026-12-12), so their git seconds and their wave positions are unverifiable here; the clone is at HEAD `09c6b5746f73` (2026-12-12T07:54:52Z), after the wave, yet the commits are missing. Re-fetch / BRIEF-MIRROR before any per-row git claim on those rows; until then write "resolvable: 2 of 17" and never interpolate positions from the 117 s git span.
3. **Verify landed shas in-clone before citing them.** Recipe: `git log --all --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes), `git show --stat` (1 file), parent check. It disposed of the squash question for the head row (1 hit, ancestor, 34 insertions, parent = pre-wave HEAD) with no hub access — but note the landed file was consumed by the Feed commit, so blob-at-HEAD equality is unavailable and must not be asserted.
4. **State READY latency only when a READY second exists; otherwise print filed->git and filed->hub bounds and label the leg NIC.** Never relabel git->hub lag (here 244 s) as READY->LANDED time. The 244 s is the slower of the two resolvable rows' lags (vs 214 s at pos 7) — speed is not rank.
5. **Join waves by row id, never by wave label or row-id suffix.** The block commits carry row ids filed 06:23-06:53Z while the brief's allocated subject rows are filed ~06:53Z; suffixes collide (`...473e46`) but the timestamps differ by an hour. The commit-subject row id is the only stable key; print both labels beside any wave claim, or the census silently mixes cohorts (and merges a commit with a different row).
6. **Keep hub ranks honest about unresolvable commits.** Fifteen of the seventeen allocated rows have no commit in this clone, and eight of the twenty-five block commits are unallocated with no hub second. Write "1st of 2 resolvable allocated (hub)" and "1st of 25 commits (git)", never a bare "1st of 17" or "1st of 25" on the hub clock. The first-flip claim itself stands on the git clock (pos 1 of 25, G) regardless.

**Winner: rule 1, executed first** — every other rule in this study is a workaround for the missing note-leg export; with it, rules 3-6 become one-line readouts instead of replays. Rule 2 is the wave-specific addition this block forced: without a fetched clone, even a perfect export would be graded against a partial git picture.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill17b brief `t_261212072045118c08` (git19 allocation: done 2026-12-12T07:13:43Z first flip; wave window 07:13:43Z-07:15:04Z; seventeen allocated done seconds; probe 2026-12-12T07:20:09Z OPEN=0; ~20 READY rows awaiting verdicts; git15 evidence note; fill16b/fill23b brief-404 note; 7 HELP-blocked note) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (25-commit wave `406e28280acd..ec910be8d3e6`; subject commit resolve/ancestor/subject/file/parent/blob; `--all --grep` count; UTC conversions; order/lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Landed commit `8cbc5014c8c5eec651a5fe22c79583e009448bfa` (`docs/next_rows/A-c12-exact-model-zero-price.md`, 34 insertions, planned brief areas A B; landed blob `386dd2611cc5`; consumed by Feed commit `e6005825fbfb` at 2026-12-12T07:53:14Z) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git19-wave35-landing-1212.md` (this seat's predecessor: tier discipline, two-clock method, PASS-ID grade, harness-edit precedent) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git19-wave31-landing-1212.md` (this seat's earlier predecessor: tier discipline, writing-time freeze bound) | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git42-firstflip-1212.md` (git42 first-flip method, PASS-ID/PARTIAL-NOTE tiers, allocated-vs-wave disclaimer, READY bounds discipline, n=24) | 2026-12-12 | tool (within 60d) |
| S7 | `studies/git25-wave36-firstflip-1212.md` (git25 first-flip method, near-constant lag, wave-label drift, allocated-vs-wave disclaimer, n=5/10) | 2026-12-12 | tool (within 60d) |
| S8 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S9 | `burst/supervisor.py` (door chain: SEEN+READY only after green pytest, BURST exits otherwise; last commit to file `491f63a8281d`) | 2026-12-10 | tool (within 60d) |
| S10 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30) | 2026-12-10 | tool (within 60d) |

11 dated sources; tool sources S1-S11 are within 60 days of 2026-12-12, so the 2-year method class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC/n/p) wherever graded above; fifteen of the seventeen allocated subject rows are absent from the clone (mirror lag); nothing hub-side was re-measured in this clone, and no number above rests on an invented timestamp.

## Risks / what would refute this study

- Hub clocks (the seventeen LANDED seconds, the probe freeze, the READY-awaiting census, the fill16b/fill23b brief-404 note) are brief-supplied; only filing/commit/parent clocks were re-measured in this clone. If a hub export contradicts a brief instant, the wave table and every D lag using it must be re-issued, not patched silently.
- The filed->commit leg (973 s) mixes claim, work, possible retries and drain wait; no work-time or first-try claim is made from it. READY->LANDED stays a bound until a note export supplies the READY second (lesson 1).
- Single wave, n=2 resolvable allocated order tests out of n=17 but n=25 commits: the order/lag readings rest on n=2 resolvable (D), the chain grading on this row alone (n=1); re-check on the next drain window before treating either as settled. The 30 s spread between the two resolvable lags (244 s vs 214 s) is not a trend.
- Fifteen of the seventeen allocated rows' commits are absent from this clone (verified 2026-12-12). If a later fetch supplies them and any sits before `8cbc5014c8c5` on the hub clock, reading 2's disclaimer is the only protection — the git-clock first position (G) would still stand. If a fetch supplies them and one is flipped before git9 on the hub clock, the first-flip claim on the hub clock would need re-issuing, though the git-clock first position would still stand.
- The landed file (`docs/next_rows/A-c12-exact-model-zero-price.md`) was consumed by the Feed commit `e6005825fbfb` (2026-12-12T07:53:14Z), so PASS-ID is the strongest identity this clone can state; a recorded builder head sha would have made it a direct tree-diff, and the file's disappearance means no HEAD blob survives to compare against.
- Second-row flips between 07:15:04Z and the 07:20:09Z probe are not allocated to this seat in this brief; nothing here asserts their seconds, and no second-row done_at is assumed.

## FILES

studies/git19-wave39-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave39-landing-1212.md` (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git19-wave39-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this row (the harness `opencode.json` edit present at start is not committed).

## READY

READY: branch `burst/t_261212072045118c08`; tip sha on the row note (supervisor pushes).
One new file: `studies/git19-wave39-landing-1212.md`. CHECK output and the full-suite last line are recorded on the row note with the READY, per Done-when 3.
