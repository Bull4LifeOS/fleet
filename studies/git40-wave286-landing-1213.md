# git40 wave286 landing 1213: subject row `t_261213093134263f79` (SL-G g-c14-held-breakthroughs) landed first-try as squash `00af2b9` committed 10:41:46Z, READY 10:35:50Z -> LANDED 10:45:38Z = 588 s

Study date: 2026-12-13
Slug: `git40-wave286-landing-1213` - Seat: git40 - This row (fill19g audit): `t_2612131048174ce412`, filed 2026-12-13T10:48:17Z - Subject row: `t_261213093134263f79` (SL-G g-c14-held-breakthroughs, agent git40), created 2026-12-13T09:31:34Z, hub `done_at` 2026-12-13T10:45:38Z
Landed commit: `00af2b9dc3d4c80cb186ab3a5d714c73873a59d3`, author `B4L Fleet`, committer `2026-12-13T05:41:46-05:00` = 10:41:46Z
FILES: studies/git40-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0)

`studies/git40-wave286-landing-1213.md` absent from HEAD and all refs (`git log --all` -> 0 lines). Fill19g brief allocates this slug to seat git40 alone. Nothing stood down; file written.

## 1. Subject row note chain (hub + clone; tiers M/B/D/NIC)

| # | Chain step | Timestamp / value | Tier | Proves | Cannot prove |
|---|---|---|---|---|---|
| E1 | Filed (row-id decode) | 2026-12-13T09:31:34Z | D | filed->commit 4212 s | claim instant |
| E2 | Claim / BURST-404 | not quoted | B/NIC | named by common audit | any 404 leg |
| E3 | BRIEF-MIRROR / AGENT-PULSE | not quoted | B/NIC | brief readable (builder note cites green tests) | mirror/pulse instants |
| E4 | SEEN (pytest line) | not quoted; content class from builder note: `tests/test_exam_c14_held_breakthroughs.py` 4 passed; suite `5093 passed, 4 skipped, 312 xfailed` | B/NIC + M | SEEN precedes READY (`burst/supervisor.py:537`) | SEEN second (dropped in-tree, `:102-106`) |
| E5 | READY at/by/sha | 2026-12-13T10:35:50Z (relay, no sha) | B | READY->LANDED = 588 s | READY sha (NIC) |
| E6 | READY sha predicates | no sha quoted | NIC | shared freeze head `c1d3673a` belongs to pass base, not this row | branch tip (pruned) |
| E7 | Landed commit | `00af2b9dc3d4c80cb186ab3a5d714c73873a59d3`, 10:41:46Z, parent `6d6787ca`, +2/-2, ancestor of HEAD and origin/main | M | bytes at land time `45c46d75`; one commit names the row | push second; pre-rebase bytes |
| E8 | Hub LANDED flip | 2026-12-13T10:45:38Z | B | filed->flip 4444 s; commit->flip 232 s | sha quoted in hub note (none relayed) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213093134263f79` = 1 commit; no FIX note quoted | M + B | bounded negative: one landed commit names the row | hub-side FIX with no new commit |
| E10 | Sweep neighbours | `6d6787c` (git37, 10:41:44Z) -> `00af2b9` (git40, 10:41:46Z) -> `9408640` (git32, 10:41:58Z); pass first `1cb9067` 10:40:47Z, last `7191fc5` 10:42:37Z | M | 25 rows, one parent chain, 110 s; this row 15th of 25 / 15th of 20 | flip order of 5 non-allocated rows |
| E11 | Hub flip owner | no in-repo writer posts LANDED (`burst/supervisor.py:537-540` BURST/SEEN/READY only; `landing_apply.py:664-665` local queue; LANDED is parse token only) | M (absence) | 200-257 s leg unowned in-repo | hub slowness itself |
| E12 | Zero-open probe + refill | probe OPEN=0 each, open total 32 (B); this row filed 2026-12-13T10:48:17Z (D) | B + D | flip->refill 159 s (10:45:38Z -> 10:48:17Z), lower bound | probe second; leader intent |
| E13 | Payload shape | 1 file, +2/-2, `skills/superleader/references/fleet-health-doctor.md`, rule 16 + checklist mirror; no code, no test | M | evidence-and-rules pass, not capability | value of a wording edit |
| E14 | Rule-1 adoption | flip seconds + landed sha in allocation; claim/mirror/SEEN/READY legs absent | B + A | partial adoption: 20/20 second-precision flips; sha recoverable in-clone | recoverability of missing legs (none survive) |

## 2. The train (20 allocated rows; git40 is 15th in merge and flip order)

All 25 commits sit in 10:40:47Z-10:42:37Z (110 s), authored `B4L Fleet`, one commit per row, consecutive parent chain. git40 row: commit 10:41:46Z, READY 10:35:50Z, LANDED 10:45:38Z, commit->flip 232 s, READY->LANDED 588 s.

Three measurements: (a) train ordered by READY (identical order commit/READY); (b) 25 flip notes span 53 s (10:45:04-10:45:57, 2.1 s/row) after one CI result, so commit->flip is CI-green minus commit, not per-row latency; real per-row cost READY->LANDED 515-947 s, mean 713.5 s, median 763 s; (c) 25 = lander cap (`tools/burst_lander.py:45 MAX_LANDS = 25`, `:50 TICK_S = 1500`).

Payloads: three rows changed 1/2/6 lines of `skills/superleader/references/*.md` (git8 1-line id swap, git40 2-line C14 reword, git13 6-line retro edit); other 17 added 142-429 lines of studies.

## 3. This row's own chain (fill19g), measured where possible

Fill19g filed 20 study rows within 74 s (10:47:51Z-10:48:07Z for the four audited in `studies/git8-wave286-landing-1213.md` s3); this row filed 10:48:17Z (10 s later) = fifth sibling. Four audited in detail (git8, git23, git26, git29); 16 stayed todo at 22:40Z. This row was one of those 16, later claimed by a paid seat and landed as this study.

- BURST-404 / BRIEF-MIRROR / AGENT-PULSE: not quoted for this row. Four audited siblings all hit the same HTTP 404 note 10:48:28Z-10:48:45Z, mirrored 752-793 s later (11:01:37Z-11:01:41Z), pulsed 3753-3768 s after mirror (12:04:11Z-12:04:28Z). Expected same shape, left NIC.
- SEEN: no second quoted. Builder note in `fleet-health-doctor.md` (row `t_261213104640b65536`) records pin test 4 passed + suite 5093/4/312 before that later edit. Those are the numbers this SEEN note would have carried.
- READY: 10:35:50Z (relay), sha NIC. READY->LANDED = 588 s.
- LANDED: 10:45:38Z, sha `00af2b9`.

Batch state at 2026-12-13T22:40Z: 20 filed, 3 done (12:29:08Z-12:58:31Z), 1 claimed (git8, 22:39:55Z), 16 todo (11h52m after filing).

## 4. What the subject row changed

Diff `00af2b9`: two lines of prose in `skills/superleader/references/fleet-health-doctor.md` under `<!-- exam-case: C14 -->`:

- before: rule 16 `16. When reporting breakthroughs -> put the held count on the card: counting only results that held on weeks no test saw, that is, a result that held on data no test saw, such as a forward hold or a fresh account, out of the shipped changes old enough to read; never the count shipped, never changes too new to read, never an effort total, and a send, an effort total or a green meter is effort and never a result.` (guarantee restated twice; "effort" four times)
- after: `16. When reporting breakthroughs -> put the held count on the card: out of the shipped changes old enough to read, count only the ones that held on weeks no test saw; never the count shipped, never an effort total, never changes too new to read.` plus `Why:` line.

Vehicle is a wording edit, not behaviour change: pin test `tests/test_exam_c14_held_breakthroughs.py` green before (4 passed) and after (5 passed, measured 2026-12-13 in clone). Stated gap: prior rewordings added a guarantee in a second wording, so this row states each guarantee once and adds a check that fails while one is stated twice. Whether that check landed is evidenced by follow-up commit `42e1c98` (row `t_261213104640b65536`, git7) which reworded rule 16 once more into `...count only the ones that held on data no test saw, that is, results that held on weeks no test saw, out of the shipped changes old enough to read; never the count shipped, the effort, or the upkeep before them; never changes too new to read; never an effort total; a send, an effort total or a green meter is effort and never a result, and a result is what held.` - the "that is" restatement this row removed came back. So the C14 rewording chain did not converge on the one-guarantee form.

## 5. Ranked conclusion (first = do first)

1. A wording rule that needs a pin test should ship the pin test in the same commit, not the next row. This row's 2-line edit is untestable in isolation: pin test green before and after, so nothing distinguishes "guarantee stated once" from "stated twice". Follow-up git7 (`42e1c98`) reverted the one-guarantee form by re-adding the "that is" restatement and nothing failed. Fix: make the test assert the guarantee phrase count (<=1) so a regression turns red; until then the rule drifts by sentence unnoticed.
2. Treat a row landing a 2-line prose edit as a study row, not a feature. Three of 20 allocated rows (git8, git40, git13) changed 1/2/6 lines of reference docs; other 17 added 142-429 lines of studies. Under C6/C14 endpoint is passing + gain on unseen weeks; a 2-line wording edit does not move it alone. Honest accounting: land the pin test the wording implies, same commit, so the row ships a check not a sentence.
3. READY->LANDED is a bracket [588, ...] s here; honest decomposition is two clocks, not one wait. filed->commit 4212 s (94.8% of row life) vs commit->flip 232 s. No burst branch survives, so no branch-tip candidate narrows the upper end. Matches two-clock rule scored first at `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11 drain: commit->LANDED [202, 473] s, median 263 s, n=11).
4. commit->flip is a measured distribution, n=20 at second precision: [200, 257] s, median 232.5 s, mean 234.4 s. Flip order exactly merge order (20/20 pairs); merge pass 110 s (10:40:47-10:42:37, 25 commits one parent chain); flip pass 53 s (10:45:04-10:45:57); flip queue drains faster than merge queue fills; lag trends down 257->200 (one +1 s step row 12->13, ties).
5. No code in this repo writes the hub done flip, so the 200-257 s leg is unowned in-repo. Seat side posts only BURST/SEEN/READY (`burst/supervisor.py:537-540`); lander records "landed" in local queue file (`superleader/landing_apply.py:664-665`) and event log (`landing_events.py:128-130`); LANDED is parse token only (`dm_rules.py:13`, `ready_note.py:98-99,122-128`). Leg real and repeatable; no test can assert it while nothing writes it.
6. Zero->refill is 159 s on this seat, vs ~380 s probe->filing leg on prior wave (B/D, minute-precision). Flip 10:45:38Z -> this fill19g row filed 10:48:17Z. Prior wave's probe->filing ~380 s from minute-precision probe (`studies/git23-wave281-landing-1213.md:131-133`); not like-for-like: here no probe second relayed, so 159 s is a lower bound.

## 6. Dated sources (>=5)

1. Fleet commit `00af2b9dc3d4c80cb186ab3a5d714c73873a59d3`, committer 2026-12-13T05:41:46-05:00 (10:41:46Z), payload `skills/superleader/references/fleet-health-doctor.md` +2/-2, clone HEAD `8504377`.
2. Parent `6d6787ca713539ba59444f40ec19bd838dcd58ef` (git37, 10:41:44Z) and child `9408640` (git32, 10:41:58Z), same 25-commit pass 10:40:47Z-10:42:37Z.
3. Follow-up commit `42e1c98` (row `t_261213104640b65536`, git7, 2026-12-13) rewording rule 16 again; only commit after `00af2b9` touching that file.
4. Subject row `t_261213093134263f79` created 2026-12-13T09:31:34Z (decode), READY 2026-12-13T10:35:50Z (relay), LANDED 2026-12-13T10:45:38Z (relay, `done_at`).
5. Builder STUDY note in `fleet-health-doctor.md` (row `t_261213104640b65536`, 2026-12-13) recording pin test 4 passed + suite 5093/4/312 before that later edit.
6. Pin test `tests/test_exam_c14_held_breakthroughs.py` measured 5 passed on 2026-12-13 in clone.
7. Fill19g brief allocation line `git40 -> studies/git40-wave286-landing-1213.md - t_261213093134263f79 done 10:45:38Z (SL-G g-c14)` (filed with this row, 2026-12-13T10:48:17Z).
8. Sibling studies `studies/git8-wave286-landing-1213.md`, `studies/git23-wave286-landing-1213.md`, `studies/git29-wave286-landing-1213.md` (2026-12-13).
9. `tools/burst_lander.py`: `MAX_LANDS = 25` (line 45), `TICK_S = 1500` (line 50).

## 7. Method (re-runnable)

```
git clone --depth 1 --branch main https://github.com/Bull4LifeOS/fleet.git && cd fleet
git fetch --deepen 400 origin main
git log --format='%h|%cI|%s' --since='2026-12-13T10:38:00Z' --until='2026-12-13T10:46:00Z' origin/main
git show --numstat --format='' 00af2b9
git log --all --oneline --grep='t_261213093134263f79'   # -> 1
git log --oneline 00af2b9..HEAD -- skills/superleader/references/fleet-health-doctor.md  # -> 42e1c98
python3 -m pytest -q tests/test_exam_c14_held_breakthroughs.py  # -> 5 passed
```

Hub side: `get_task(t_261213093134263f79)` (READY 10:35:50Z, LANDED 10:45:38Z); `list_tasks` on `SL-GOAL study ... wave286`. This row `t_2612131048174ce412` filed 2026-12-13T10:48:17Z.
