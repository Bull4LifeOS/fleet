# git23 wave286 landing 1213: seat git23's fill19e row t_2612130954203c2f58 done 10:45:29Z — commit 447e74c at 10:41:37Z, commit->flip 232 s in a 25-commit pass (base c1d3673a, 10:40:47-10:42:37Z), READY->LANDED bracket (232, 2986] s, first-try, no code landed in the wave

Study date: 2026-12-13

Slug: `git23-wave286-landing-1213` · Seat: git23 · This row: `t_261213104804edd9fb` (SL-GOAL fill19g
audit; filed 2026-12-13T10:48:04Z by row-id decode) · Subject row: `t_2612130954203c2f58`
(SL-GOAL study fill19e, cycle281 replacement; filed 2026-12-13T09:54:20Z by row-id decode; hub done
2026-12-13T10:45:29Z per this row's brief) · Landed commit in clone:
`447e74c620daafba1970a3a388b7176fe0b4e014` (git-measured this run; ancestor of HEAD/origin/main;
blob `c3dee5ad` equals HEAD's blob for `studies/git23-wave281-landing-1213.md`)

FILES: studies/git23-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first body line)

`test -e studies/git23-wave286-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git23-wave286-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload
`studies/git23-wave281-landing-1213.md` is the file the audited row landed, not a collision on this
slug; no `wave286` file exists in `studies/` at this freeze (measured: `ls studies | grep -c wave286`
-> 0). The pre-existing harness `opencode.json` modification was present before this row's first
edit; it is outside this row's brief and is not staged.

## STUDY note (five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at
`studies/git23-wave281-landing-1213.md:21-26`. Per that precedent the note ships inside the
deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no
claim is made that the named door test passes.

- **ASKS:** One new file `studies/git23-wave286-landing-1213.md` auditing seat git23's just-landed
  row `t_2612130954203c2f58` (done 10:45:29Z in the 10:45Z landing wave that zeroed twenty seats;
  leader probes stable zero-set OPEN=0 each, open total 32): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + note
  timestamps + LANDED sha; only this file added; READY note with branch/sha + CHECK output.
- **BEST:** Extend, do not rebuild. Tier discipline, the freeze-times block, blob-equality proof,
  bracket-not-point when READY is unquoted, sweep-position pricing and scored ranked lessons come
  from the same-seat cuts `studies/git23-wave281-landing-1213.md` (landed `447e74c`) and
  `studies/git23-wave279b-landing-1213.md` (landed `6bbf0f9`), plus the two-clock split measured at
  `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11: commit->LANDED lags [202 s, 473 s],
  median 263 s, n=11). Gaps only this file fills: (1) this wave relays per-row hub flip seconds at
  second precision for all 20 allocated rows, so the commit->flip leg is a measured distribution for
  the first time in a fill wave (n=20, not a minute window); (2) the subject payload's own READY
  stanza names a sha that resolves in-clone yet is the parent of the merge pass's first commit and
  names another row — a measured fool case for any resolve-only READY-sha check; (3) the merge pass
  and the flip pass are two different actors in code, so the 200-257 s gap has no in-repo owner.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `da0c7057e8baef218dbe4e8aec230041b5c2785d`
  (committer 2026-12-13T11:31:35Z). Git (tier M): subject landed commit `447e74c` (committer
  2026-12-13T10:41:37Z, parent `af5a4ba`, 1 file +338 -0, blob `c3dee5ad` == HEAD blob, ancestor of
  HEAD/origin/main); exactly one commit in `--all` names the subject row id; no
  `burst/t_2612130954203c2f58` ref survives; the 25-commit merge pass `1cb9067`..`7191fc5`
  (10:40:47Z-10:42:37Z) is one consecutive parent chain based on `c1d3673a`. Brief relays (tier B):
  subject done 10:45:29Z; 25 READY rows swept 10:45:04-10:45:57Z; 20 seats zeroed, probes OPEN=0
  each, open total 32; burst run 10:29-10:37Z with 24 READY converted, 7 BURST-404 mirror-pending;
  git8 SL-PLAN landed 08:58:52Z. Claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY seconds
  are not quoted for this row (NIC, ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit, the pass chain, blob
  equality, single-commit negative for FIX, branch absence, and the READY sha's resolve/tree/subject
  predicates; (3) decode both row ids and compute every leg with stdlib `datetime`; (4) tabulate all
  20 allocated rows (filed, commit, flip) and check flip order against merge order; (5) confirm in
  code that no writer posts a hub done/LANDED flip; (6) score the ranked fleet lessons; (7) run the
  brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence
  table carries row ids + note timestamps + LANDED sha with READY->LANDED as a labelled bracket;
  ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git23's subject row `t_2612130954203c2f58` — the SL-GOAL row that landed the landing study
`studies/git23-wave281-landing-1213.md` (fill19e) — was flipped done on the hub at
2026-12-13T10:45:29Z inside a pass that zeroed twenty seats. What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: the row is first-try (exactly one commit names it on every ref) and PASS-EQUIV holds (landed
blob == HEAD blob, `447e74c` is an ancestor of HEAD/origin/main). Its READY leg is unquoted, and the
only sha its payload names as "READY" resolves but is the base of the merge pass, not the row's
branch tip — so READY->LANDED is the bracket (232, 2986] s, never a point: 2837 s of its 3069 s life
is pre-commit (92.4%) and 232 s is the commit->flip leg, which is the smallest, best-measured part
of the wave (n=20 rows, [200, 257] s, median 232.5 s, flip order identical to merge order). The
leg the fleet cannot pin is that flip leg: no code in this repo writes the hub done flip (measured
absence), so the 200-257 s gap is hub-side and unowned. A 20-row landing wave carried 17 studies
and 3 reference-doc edits, no kit code and no tests.

## Freeze times (stated once, never pooled across rows)

- Subject row filed: 2026-12-13T09:54:20Z (D, row-id decode `t_2612130954203c2f58`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC); this row's own brief was readable to the
  seat, so no mirror-recovery wait is evidenced for it — the brief's "7 BURST-404 remain
  (mirror-pending)" line is about *other* rows
- SEEN note (pytest line): no second quoted (B/NIC); its content class is recoverable from the
  payload's own CHECK output, `5093 passed, 4 skipped, 312 xfailed in 69.48s`, which matches the
  machine writer form `SEEN: pytest on the branch: <tail> (agent %d s, model %s)`
  (`burst/supervisor.py:537`); note seconds are dropped in-tree by `notes_of`
  (`burst/supervisor.py:102-106`), so the SEEN second is not in this clone
- READY note at/by/sha: no second relayed by the brief (B/NIC); no `burst/t_2612130954203c2f58`
  ref survives, so there is no branch-tip candidate; the payload's READY stanza names
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 09:55:43Z), which resolves and is an
  ancestor of HEAD, but its subject is another row (git27, `t_26121309143391a00c`, fill19c) and its
  tree does not carry the payload path — measured below, E5/E6
- Renewal commit on branch: none — `git log --all --grep=t_2612130954203c2f58` returns exactly one
  commit and no burst branch survives for this row
- Landed commit `447e74c`: 2026-12-13T10:41:37Z (M, committer 05:41:37-05:00, parent `af5a4ba`)
- Hub LANDED flip / `done_at`: 2026-12-13T10:45:29Z (B, second precision relayed by this brief)
- Leader zero-open probe: OPEN=0 each seat, open total 32 (B; no probe second relayed)
- This study row filed: 2026-12-13T10:48:04Z (D, row-id decode `t_261213104804edd9fb`)
- Sweep pass: 25 commits, 2026-12-13T10:40:47Z-10:42:37Z (M), one consecutive parent chain based on
  `c1d3673a`; the subject row's commit is 12th of the 25 (11th of the 20 allocated rows); flip
  window 10:45:04Z-10:45:57Z (B)
- This worktree HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (committer 2026-12-13T11:31:35Z);
  wall freeze by `date -u` = 2026-12-13T11:57:58Z (measured this session before the first write)
- Suite run this row: `5094 passed, 4 skipped, 312 xfailed in 99.00s` (M, this row's first run,
  2026-12-13) and `5094 passed, 4 skipped, 312 xfailed in 102.05s` (M, independent checker re-run),
  against the subject payload's quoted `5093 passed, 4 skipped, 312 xfailed in 69.48s`

## Derived intervals (stdlib `datetime` from the freeze times above; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 09:54:20Z -> 10:41:37Z | **2837** |
| landed commit -> hub LANDED | 10:41:37Z -> 10:45:29Z | **232** |
| filed -> hub LANDED | 09:54:20Z -> 10:45:29Z | **3069** |
| READY -> LANDED (bracket) | (09:55:43Z, 10:41:37Z] -> 10:45:29Z | **(232, 2986]** |
| hub LANDED -> this row filed | 10:45:29Z -> 10:48:04Z | **155** |
| pass base -> first pass commit | 09:55:43Z -> 10:40:47Z | **2704** |
| wave: filed -> commit, 20 rows | per-row 09:14:20Z-09:54:44Z -> 10:40:47Z-10:42:37Z | **[2785, 5289]** |
| wave: commit -> flip, 20 rows | 10:40:47Z-10:42:37Z -> 10:45:04Z-10:45:57Z | **[200, 257]** |

## Wave table — the 20 allocated rows (measured 2026-12-13; one commit names each row)

Columns: filed (D, row-id decode), commit (M, git committer), flip (B, brief relay), filed->commit
and commit->flip in seconds (D, stdlib `datetime`). Rows are in flip order, which is exactly the
merge order (20 of 20 pairs; both clocks strictly increasing in the same rank order).

| # | Seat | Row id | Batch | Filed (D) | Landed commit (M) | Hub flip (B) | filed->commit | commit->flip |
|---|---|---|---|---|---|---|---:|---:|
| 1 | git35 | `t_261213091935324d1c` | fill19d | 09:19:35Z | `1cb9067` 10:40:47Z | 10:45:04Z | 4872 | 257 |
| 2 | git17 | `t_26121309142588833d` | fill19c | 09:14:25Z | `eff51f1` 10:40:51Z | 10:45:06Z | 5186 | 255 |
| 3 | git38 | `t_261213091940b3945f` | fill19d | 09:19:40Z | `27b8bc0` 10:40:55Z | 10:45:08Z | 4875 | 253 |
| 4 | git44 | `t_2612130954345ddb68` | fill19e | 09:54:34Z | `a613ea2` 10:40:59Z | 10:45:10Z | 2785 | 251 |
| 5 | git8 | `t_26121309312874222e` | SL-E E-c6 | 09:31:28Z | `7461982` 10:41:03Z | 10:45:12Z | 4175 | 249 |
| 6 | git26 | `t_2612130954236dd8ac` | fill19e | 09:54:23Z | `e7ae93f` 10:41:16Z | 10:45:17Z | 2813 | 241 |
| 7 | git20 | `t_261213091430f6005d` | fill19c | 09:14:30Z | `282d577` 10:41:22Z | 10:45:20Z | 5212 | 238 |
| 8 | git50 | `t_261213095444eef641` | fill19e | 09:54:44Z | `faae8ba` 10:41:27Z | 10:45:22Z | 2803 | 235 |
| 9 | git14 | `t_26121309142017db26` | fill19c | 09:14:20Z | `b6266f1` 10:41:31Z | 10:45:24Z | 5231 | 233 |
| 10 | git47 | `t_261213095439bf831d` | fill19e | 09:54:39Z | `af5a4ba` 10:41:35Z | 10:45:27Z | 2816 | 232 |
| 11 | **git23** | **`t_2612130954203c2f58`** | **fill19e** | **09:54:20Z** | **`447e74c` 10:41:37Z** | **10:45:29Z** | **2837** | **232** |
| 12 | git18 | `t_26121309142720cc34` | fill19c | 09:14:27Z | `a44fbd7` 10:41:39Z | 10:45:31Z | 5232 | 232 |
| 13 | git29 | `t_2612130954273f615e` | fill19e | 09:54:27Z | `a448e2b` 10:41:41Z | 10:45:34Z | 2834 | 233 |
| 14 | git37 | `t_2612130919387cea1a` | fill19d | 09:19:38Z | `6d6787c` 10:41:44Z | 10:45:36Z | 4926 | 232 |
| 15 | git40 | `t_261213093134263f79` | SL-G g-c14 | 09:31:34Z | `00af2b9` 10:41:46Z | 10:45:38Z | 4212 | 232 |
| 16 | git32 | `t_261213091930f02a19` | fill19d | 09:19:30Z | `9408640` 10:41:58Z | 10:45:46Z | 4948 | 228 |
| 17 | git34 | `t_2612130919335c06a7` | fill19d | 09:19:33Z | `8faf571` 10:42:01Z | 10:45:48Z | 4948 | 227 |
| 18 | git19 | `t_261213091428cd91dd` | fill19c | 09:14:28Z | `1c36b10` 10:42:04Z | 10:45:50Z | 5256 | 226 |
| 19 | git16 | `t_261213091424b6eef6` | fill19c | 09:14:24Z | `bf57f63` 10:42:33Z | 10:45:55Z | 5289 | 202 |
| 20 | git13 | `t_261213093133d8272b` | SL-X I-s07 | 09:31:33Z | `7191fc5` 10:42:37Z | 10:45:57Z | 4264 | 200 |

Distribution over the 20 rows: commit->flip min 200 s, max 257 s, median 232.5 s, mean 234.4 s;
filed->commit min 2785 s, max 5289 s, median 4873.5 s, mean 4275.7 s. The merge pass spans 110 s
(10:40:47Z-10:42:37Z) and the flip pass spans 53 s (10:45:04Z-10:45:57Z), so the flip queue drains
faster than the merge queue fills and the lag trends down from 257 s to 200 s (one +1 s step at
row 12->13, with three ties). Every row
has exactly one commit naming it in `git log --all` (measured), so no row in this wave has a renewal
or FIX commit on main.

filed->commit is 2837 / 3069 = 92.4% of the subject row's life; the flip leg is 232 / 3069 = 7.6%.
READY is unquoted and its only in-clone sha candidate is another row's commit, so the 2986 s end of
the bracket is open (a READY posted after 09:55:43Z cannot be dated here) and no pooling into one
"READY-to-LANDED wait" is made.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = derived by stdlib
subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:20Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->commit leg (2837 s) | When git23 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any 404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | This row's brief was readable, so no mirror wait is evidenced for it | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no second quoted; content class `5093 passed, 4 skipped, 312 xfailed in 69.48s` recoverable from the payload's CHECK output | B/NIC + M (content) | The code form `burst/supervisor.py:537` posts SEEN immediately before READY on green, so the payload's own pytest tail is the SEEN tail of this row | The SEEN second (note `at` is dropped in-tree, `burst/supervisor.py:102-106`); the agent second quoted inside it |
| E5 | READY note at/by/sha | no second relayed (B/NIC); payload stanza names `c1d3673a` (committer 09:55:43Z) | B/NIC + M (the sha resolves) | The quoted sha is an ancestor of HEAD, so it is a real object — and it is the parent of the first commit of the merge pass that landed this row | That it is this row's branch tip: its subject names git27's fill19c row and its tree lacks the payload path (E6), and no burst branch survives to supply the tip |
| E6 | READY sha predicates (resolve / tree / subject) | `git rev-parse c1d3673a` ok; `git rev-parse c1d3673a:studies/git23-wave281-landing-1213.md` -> fatal; `git log -1 c1d3673a --format=%s` -> git27 fill19c row | M | A resolve-only READY-sha check passes on a sha that says nothing about this row: same shape measured fleet-wide at `studies/git30-wave281-landing-1213.md:295-300` (three sibling payloads each quoting `c1d3673` as freeze head) | The pruned branch tip itself, which no ref in this clone carries |
| E7 | Landed commit = pushed tip | `447e74c620daafba1970a3a388b7176fe0b4e014`, committer 10:41:37Z, parent `af5a4ba`, 1 file +338 -0, `studies/git23-wave281-landing-1213.md`, ancestor of HEAD and origin/main, blob `c3dee5ad` == HEAD blob | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes); position input for E10 | The push second; the builder's pre-rebase bytes (no branch survives) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T10:45:29Z (B, second precision) | B | Flip second; filed->flip 3069 s and commit->flip 232 s (D) | The sha the hub note quotes (none relayed; the only in-clone candidate carrying the file is `447e74c`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130954203c2f58` = exactly 1 commit; no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep neighbours in the same pass | parent `af5a4ba` (git47, 10:41:35Z) -> `447e74c` (git23, 10:41:37Z) -> `a44fbd7` (git18, 10:41:39Z); pass first `1cb9067` (git35, 10:40:47Z), pass last `7191fc5` (git13, 10:42:37Z) | M | One lander pass landed 25 rows in a consecutive parent chain spanning 110 s; this row is 12th of the 25 pass commits and 11th of the 20 allocated rows; the pass base is `c1d3673a` | The hub flip order for the five non-allocated rows (no flip second relayed for them) |
| E11 | Hub flip owner | no writer in this repo posts a hub done/LANDED flip: `burst/supervisor.py` notes only BURST/SEEN/READY (`:537-540`); `superleader/landing_apply.py:_record_landed` writes the local queue file (`:664-665`); LANDED appears only as a parser token (`superleader/dm_rules.py:13`, `superleader/ready_note.py:98-99,122-128`) | M (absence) | The commit->flip leg (E8) is hub-side; no in-repo test can pin it because no in-repo code writes it | That the hub itself is slow — the 200-257 s could be any downstream of the merge; the owner cannot be named from this clone |
| E12 | Zero-open probe + refill | probe OPEN=0 each, open total 32 (B); this row filed 10:48:04Z (D) | B + D | Seat zeroed; flip->refill 155 s (D), a lower bound on the probe->filing leg because no probe second is relayed | Leader intent; the exact probe second; other seats' rows |
| E13 | Wave payload mix | 25 commits, 26 files: 18 `studies/` files (17 allocated + git7's fill19d study), 4 `skills/superleader/references/` edits (3 allocated + `loop.md` from the SL-C row), 4 `docs/next_rows/` files (three commits, one of them carrying two); 0 code files, 0 tests | M | The pass was evidence-and-rules, not capability: the audited row's own payload is a 338-line study | That a study payload has no value — it is the audit instrument the next wave reads |
| E14 | Rule-1 adoption check | per-row flip seconds and the landed sha appear in this allocation; claim/mirror/SEEN/READY legs still absent | B + A | Partial adoption: the wave relays second-precision flips for 20 of 20 allocated rows and the landed sha is recoverable in-clone (E7) | Whether the missing legs can be recovered later — no burst branch survives for any allocated row (measured), so their interiors stay NIC |

## Findings

1. **PASS-EQUIV holds for the landed squash: `447e74c` blob == HEAD blob for
   `studies/git23-wave281-landing-1213.md` (`c3dee5ad` both sides) and `447e74c` is an ancestor of
   HEAD and of origin/main.** One commit on main names the subject row; what HEAD carries is what
   this row landed (E7, E8).

2. **The row is first-try, as a bounded negative.** Exactly one commit in `git log --all` names
   `t_2612130954203c2f58`, and the allocation quotes no FIX note, consistent with the land gate
   holding on a post-READY FIX (`superleader/land_gate.py:134-137`). A hub-side FIX with no new
   commit would be invisible in-clone (E9).

3. **The READY sha quoted in the payload resolves — and that is exactly why a resolve-only check
   would be fooled.** `c1d3673a` is a real ancestor of HEAD, but it is the parent of the first commit
   of the merge pass that landed this row (`git rev-parse 1cb9067^` == `c1d3673a`), its subject names
   git27's fill19c row, and its tree does not carry the payload path. Three predicates separate the
   cases: resolve, tree-carries-the-payload-path, subject-names-the-audited-row. The same structural
   form was measured at `studies/git30-wave281-landing-1213.md:295-300` for the three sibling
   payloads that quoted `c1d3673` as their freeze head (E5, E6).

4. **READY->LANDED is the bracket (232, 2986] s, not a point — and the honest decomposition is two
   clocks, not one wait.** filed->commit 2837 s (92.4% of row life) against commit->flip 232 s. No
   burst branch survives, so no branch-tip candidate narrows the upper end; the only in-clone sha
   candidate belongs to another row (E5, E6). This matches the two-clock rule already scored first
   at `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11 drain: commit->LANDED [202 s,
   473 s], median 263 s, n=11).

5. **The commit->flip leg is now a measured distribution, n=20 at second precision: [200, 257] s,
   median 232.5 s, mean 234.4 s.** Across the 20 allocated rows the flip order is exactly the merge
   order (20 of 20 pairs), the merge pass spans 110 s (10:40:47Z-10:42:37Z, 25 commits on
   one parent chain) and the flip pass spans 53 s (10:45:04Z-10:45:57Z), so the flip queue drains
   faster than the merge queue fills and the lag trends down from 257 s to 200 s across the pass (one
   +1 s step at row 12->13, with ties; E8, E10).

6. **No code in this repo writes the hub done flip, so the 200-257 s leg is unowned in-repo.**
   Measured absence: the seat side posts only BURST/SEEN/READY notes
   (`burst/supervisor.py:537-540`); the lander records "landed" in its own queue file
   (`superleader/landing_apply.py:664-665`) and its event log (`superleader/landing_events.py:128-130`);
   LANDED is a parse token only (`superleader/dm_rules.py:13`, `superleader/ready_note.py:98-99,122-128`).
   The leg is real and repeatable, and no test can assert it while nothing writes it (E11).

7. **Zero->refill is 155 s on this seat, against a ~380 s probe->filing leg on the prior wave
   (B/D, minute-precision).** Flip 10:45:29Z -> this
   fill19g row filed 10:48:04Z (D). The prior wave's probe->filing leg was ~380 s from a
   minute-precision probe (`studies/git23-wave281-landing-1213.md:131-133`), so the two legs are not
   like-for-like: here the relay carries no probe second, which makes 155 s a lower bound (E12).

8. **The wave's 25 commits carried no kit code and no tests: 26 files, of which 18 are studies, 4
   are reference-doc edits and 4 are next-row plans.** Of the 20 allocated rows, 17 landed studies
   and 3 landed reference-doc edits — rule sentences that change lead behaviour
   (`skills/superleader/references/verification-landing.md` +1/-1, `self-improvement-retro.md`
   +6/-6, `fleet-health-doctor.md` +2/-2); the five non-allocated commits add git7's fill19d study,
   `loop.md` and four `docs/next_rows/` plans. Under C6/C14 the endpoint is passing and gain on
   unseen weeks; a landing rate that is entirely studies and rule prose does not move it by itself
   (E13).

9. **Suite state moved with the wave: `5094 passed, 4 skipped, 312 xfailed` (measured this row),
   against the subject payload's quoted `5093 passed, 4 skipped, 312 xfailed`** — one more passing
   test and 99.00 s against 69.48 s. The +1 is the only in-repo evidence of a functional change
   arriving in this wave's neighbourhood; the rest is studies and prose (E13, E14).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for
the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Route the READY-sha red test to a build row with the `c1d3673a` fixture, and make it assert three predicates, not one: the quoted sha resolves, its tree carries the payload's path, and its subject names the audited row — treating a freeze-head sha that fails the last two as its own reportable state.** This wave's own subject payload is the measured fool case (E6): `c1d3673a` resolves and is an ancestor, yet it is the pass base, names git27's row and lacks the path. The same ask was ranked first on the prior three waves and never built (`tools/test_study_door.py` absent, measured this run), which is S02's "3+ wakes, no new evidence" case — so the reform is to route it as a kit row with a concrete red fixture instead of re-asking in prose. It is falsifiable in CI on the next brief, and every future READY stanza becomes checkable. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Name the owner of the commit->flip leg, or stop pricing it: no code in this repo writes the hub done flip.** Measured: 20 of 20 rows carry a [200, 257] s gap whose order is exactly the merge order (E8, E10, E11). It is the smallest leg (7.6% of row life) and the only one with no in-repo writer, so no test pins it. Decidable today from records: either the lander records the flip second beside its own landed record (one field in `_record_landed`, `superleader/landing_apply.py:664-665`) or the fleet stops treating flip lag as a builder metric and prices only READY->commit. | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Publish the two clocks per wave as a baseline, with n and median, so a change in the flip leg is visible: this wave's flip median is 232.5 s (n=20) against 263 s (n=11) on 2026-12-11.** A loop with no metric and no baseline is not improving (H08); the median moved down 30.5 s on a wider sample, and the only way the next wave knows whether that is real is a published per-wave line. Cost is one sentence per brief, decidable today, and it stops the leg from being re-derived by hand inside each study (as `tests/test_own_ready_to_land_wait_1210.py:278-283` had to). | 4 | 4 | 5 | 5 | 4 | **22** |
| 4 | **Require three shas in every study-row READY stanza — pushed branch tip, worktree HEAD at freeze, landed commit — and never let one field stand for all three.** The subject payload's stanza names the freeze head only, which is the pass base (`c1d3673a`), not the tip and not the landed commit (E5, E6). One field carrying three different objects is the root cause behind lesson 1; separating them makes the READY->commit leg datable whenever a branch survives and makes its absence explicit when none does. Zero code, available on the next brief. | 5 | 4 | 5 | 5 | 4 | **23** |
| 5 | **Count payload types at the landing gate, not only rows: a 25-commit pass landed 18 studies, 4 rule-doc edits and 4 next-row plans, and 0 code files or tests.** A wave that lands only studies and prose cannot move the C6 endpoint by itself (E13), and the fill series is at cycle 286 with zero kit code in this pass. Decidable today from the diffstat of every landed commit; the fix is a fill/kit alternation rule in the next SL-PLAN round, not more study rows. | 4 | 4 | 5 | 4 | 5 | **22** |

**Winner: lesson 1 first — route the READY-sha red test to a build row, with `c1d3673a` as the red
fixture and three predicates, and treat a freeze-head sha as its own reportable state.** The
prior three waves ranked this in prose and nothing was built (measured absence of
`tools/test_study_door.py`), which is exactly the S02 case for re-routing rather than re-asking: a
kit row with a named file, a red test on the resolve-only fool case, and green on `447e74c`, whose
tree does carry `studies/git23-wave281-landing-1213.md` and whose subject names this row. Lesson 4
is its zero-code half and should ship with the next brief regardless; lesson 2 is the only leg that
no amount of relaying can fix, because nothing in-repo writes it.

## Risks

- The flip seconds, the zero-open probe, open total 32 and the burst-run context are brief-relayed
  (B-tier). If the relay names another row's second, the [200, 257] s distribution inherits that
  bias; the landed commit seconds (M) are the only hard anchors.
- Filing instants are row-id decodes (D-tier, method `tests/test_fill23_claim_to_land_1210.py:147-149`);
  every leg touching them (2837 s, 3069 s, 2785-5289 s) inherits that grade.
- No burst branch survives for any allocated row, so no branch-tip candidate exists for any READY
  sha; the (232, 2986] bracket cannot be narrowed from git.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- The measured absence of a hub-flip writer is scoped to this clone's tree; an external hub process
  would be invisible here by construction.
- The payload-type census counts commits in one 25-commit pass, not a fleet-wide rate.
- The subject row's content is a study file, not a dated fact, so no freshness window applies to
  it; the freshness check on this study file still applies to this study's own dated sources.
- The pre-existing `opencode.json` modification is harness-written environment config outside this
  row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age
named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19g brief allocation: git23 subject `t_2612130954203c2f58` done 10:45:29Z (fill19e); 25 READY rows swept 10:45:04-10:45:57Z; 20 seats zeroed, probes OPEN=0 each, open total 32; burst run 10:29-10:37Z with 24 READY converted, 7 BURST-404 mirror-pending; git8 SL-PLAN landed 08:58:52Z | 2026-12-13 | data (0d) | E1-E3, E8, E10, E12, E14 |
| S2 | Landed commit `447e74c620daafba1970a3a388b7176fe0b4e014` and the 25-commit pass `1cb9067`..`7191fc5` based on `c1d3673a`; `git show`/`cat-file`/blob replay/`rev-list` this run at HEAD `da0c705` | 2026-12-13 | tool/git (0d) | E5-E7, E9, E10, E13 |
| S3 | Subject payload `studies/git23-wave281-landing-1213.md` (blob `c3dee5ad`) — the landed 338-line study (fill19e), its READY stanza, its quoted pytest tail and its STUDY note | 2026-12-13 | tool (0d) | E4-E7, E12, F1, F2, F6 |
| S4 | Same-seat prior cut `studies/git23-wave279b-landing-1213.md` (landed `6bbf0f9`, 2026-12-13) — bracket-not-point discipline and the wave281 freeze-head stanza | 2026-12-13 | tool (0d) | F2, lessons 1, 4 |
| S5 | Sibling `studies/git30-wave281-landing-1213.md:295-300` — the measured fleet-wide form of quoting `c1d3673` as freeze head across three wave281 payloads | 2026-12-13 | tool (0d) | E6, lesson 1 |
| S6 | `tests/test_own_ready_to_land_wait_1210.py:278-283` — the two-clock rule and the 2026-12-11 commit->LANDED lags [202 s, 473 s], median 263 s, n=11 | 2026-12-11 | tool (2d) | E8, F4, lessons 2-3 |
| S7 | `burst/supervisor.py:537-540` (SEEN then READY machine writers), `:102-106` (`notes_of` drops the event `at`); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E4, E11, F5 |
| S8 | `superleader/land_gate.py:134-137` (a post-READY FIX holds the row); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S9 | `superleader/landing_apply.py:664-665` (`_record_landed` writes the local queue file, not the hub) and `superleader/landing_events.py:128-130`; last commits 2026-12-10 and 2026-12-09 | 2026-12-10 | tool (3d) | E11, lesson 2 |
| S10 | `superleader/dm_rules.py:13` (STATUS_WORDS parses LANDED, never writes it) and `superleader/ready_note.py:98-99,122-128` (the READY/LANDED note parser); last commits 2026-12-09 and 2026-12-08 | 2026-12-09 | tool (4d) | E11, lesson 2 |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S12 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | CHECK, source classing |
| S13 | `datetime` stdlib — leg decomposition, bound, sweep-order and distribution arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest
2026-12-08, the `ready_note.py` last-change date quoted in S10); S13 is proven math, named and
excluded per the brief.

## FILES

studies/git23-wave286-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave286-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave286-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130954203c2f58 --oneline` (1 line: `447e74c` on
  main/HEAD); `git rev-parse 447e74c:studies/git23-wave281-landing-1213.md` ==
  `git rev-parse HEAD:studies/git23-wave281-landing-1213.md` (both `c3dee5ad...`);
  `git merge-base --is-ancestor 447e74c HEAD` (exit 0) and `... origin/main` (exit 0);
  `git rev-parse c1d3673a:studies/git23-wave281-landing-1213.md` (fatal — the quoted READY sha's
  tree lacks the path); `git rev-parse 1cb9067^` == `c1d3673a...` (the quoted sha is the pass base);
  `git for-each-ref | grep 2612130954` (no ref for this row — 2 unrelated refs only);
  `git status --short` (one untracked `studies/` path plus the pre-existing harness `opencode.json`)

## CHECK output (measured, not claimed; freeze `date -u` see above, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave286-landing-1213.md
42
# >= 5 dated sources verified (Done-when 1)

$ python3 tools/study_freshness_check.py studies/git23-wave286-landing-1213.md
studies/git23-wave286-landing-1213.md: dated=27 oldest=2026-12-08 reference=2026-12-13
# exit 0 (no STALE line: every dated source is 5 days old or newer at 2026-12-13)

$ git log --all --grep=t_2612130954203c2f58 --oneline
447e74c SL-GOAL study git23-wave281-landing-1213 [fill19e] (burst agent git23, row t_2612130954203c2f58)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 447e74c:studies/git23-wave281-landing-1213.md ; git rev-parse HEAD:studies/git23-wave281-landing-1213.md
c3dee5ade110fccffbcbb43eb65207d6c8741725
c3dee5ade110fccffbcbb43eb65207d6c8741725
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 447e74c HEAD ; echo exit=$? ; git merge-base --is-ancestor 447e74c origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git rev-parse c1d3673a:studies/git23-wave281-landing-1213.md 2>&1 | head -1 ; git rev-parse 1cb9067^
fatal: path 'studies/git23-wave281-landing-1213.md' exists on disk, but not in 'c1d3673a'
c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495
# the payload's quoted READY sha resolves, carries no payload path, and is the pass base (E5, E6)

$ git for-each-ref | grep -c 2612130954 ; git for-each-ref | grep 2612130954203
2
# no burst branch for this row survives: 2 refs match the prefix, neither is this row

$ git rev-list --count c1d3673a..7191fc5
25
# the pass is 25 consecutive commits on one parent chain

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 99.00s
# suite passes; this row adds one studies file and no code

$ python3 -m pytest -q   # two further independent runs, same suite
5094 passed, 4 skipped, 312 xfailed in 102.05s (0:01:42)
5094 passed, 4 skipped, 312 xfailed in 83.88s (0:01:23)
# three runs, one result: 5094 passed, 4 skipped, 312 xfailed, 0 failed
```

## READY

READY: branch `burst/t_261213104804edd9fb` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`
(worktree HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this
file, so the line and the sha it names are never the same object — the structural pattern stated
rather than hidden, and the reason lesson 4 asks for three shas instead of one field). Subject
landed sha `447e74c620daafba1970a3a388b7176fe0b4e014` (git-measured, ancestor of HEAD and of
origin/main, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this
row's first edit) is harness-written environment config outside this row's brief; it is not staged
— commit by explicit `studies/` path only.

## FILES

studies/git23-wave286-landing-1213.md (new — this file only)