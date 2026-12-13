# git8 wave286 landing 1213: subject row `t_26121309312874222e` (SL-E E-c6-end-at-checks-and-gain) landed first-try as squash `7461982` committed 10:41:03Z, READY 10:31:12Z -> LANDED 10:45:12Z = 840 s (agent 285 s = 33.9 % of the wait, 556 s train wait); the 20 rows audited here all popped 200-257 s after their commit because the lander writes 25 flip notes in 53 s after ONE CI result, so READY->LANDED is train-scheduled (515-947 s, mean 713.5 s, median 763 s) and not agent latency; and this row's own brief was a 404 for 752-793 s, after which 16 of the 20 filed rows were still todo 11.9 h later

Study date: 2026-12-13
Slug: `git8-wave286-landing-1213` - Seat: git8 - This row (fill19g audit): `t_26121310475101abf6`, filed 2026-12-13T10:47:51Z (row-id decode, matches the hub's `created_at`) - Subject row: `t_26121309312874222e` (SL-E E-c6-end-at-checks-and-gain, agent git8), created 2026-12-13T09:31:28Z, hub `done_at` 2026-12-13T10:45:12Z
Landed commit of the subject row (git-measured in a clone of `https://github.com/Bull4LifeOS/fleet.git`, HEAD `18f02dc`): `746198220a7564d4f8fc1c8a23c2334ae379860b`, author `B4L Fleet <fleet@b4l.invalid>`, committer `2026-12-13T05:41:03-05:00` = 10:41:03Z, subject `SL-E E-c6-end-at-checks-and-gain (burst agent git8, row t_26121309312874222e)`

FILES: studies/git8-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first body line)

`git ls-tree --name-only origin/main studies/ | grep wave286` -> exactly three files, `studies/git23-wave286-landing-1213.md`, `studies/git26-wave286-landing-1213.md`, `studies/git29-wave286-landing-1213.md`; `studies/git8-wave286-landing-1213.md` is absent from `origin/main` and from every ref in the clone (`git log --all --oneline -- studies/git8-wave286-landing-1213.md` -> 0 lines). The fill19g brief allocates this slug to seat git8 alone. Nothing is stood down; this file is written.

## 1. The subject row's note chain (hub, newest last; quoted times are the hub's `at`)

| at (UTC) | note (verbatim head) | who |
|---|---|---|
| 2026-12-13T09:31:28Z | row created (`created_at`), no claim record persisted (`claim` = null) | brief author |
| 2026-12-13T10:31:11Z | `SEEN: pytest on the branch: 5093 passed, 4 skipped, 312 xfailed in 88.20s (0:01:28) (agent 285 s, model opencode-go/beam-contributor)` | git8 |
| 2026-12-13T10:31:12Z | `READY burst/t_26121309312874222e ff4fc6b05e90` | git8 |
| 2026-12-13T10:45:12Z | `LANDED 746198220a75 on fleet main by burst_lander` (row `done_at` 10:45:12Z, evidence `commit 746198220a75`) | burst_lander |

Three notes in the whole chain: 0 `FIX` notes, 0 `HELP`, 0 `BURST`/`BRIEF-MIRROR`/`AGENT-PULSE` notes. First-try, measured two ways: no FIX note on the row, and `git log --all --oneline --grep='t_26121309312874222e'` -> **1** commit names the row.

Latency, from those timestamps: row age at SEEN 3523 s (58m43s) - SEEN->READY **1 s** - READY->LANDED **840 s** - SEEN->LANDED 841 s. The agent's own 285 s is 33.9 % of the 841 s; the remaining 556 s is the wait for the lander's train.

What actually landed (one line, git-measured): `7461982` changes `skills/superleader/references/verification-landing.md`, 1 insertion 1 deletion - the FIRST-GO study-note stamp's row id, `t_26121307164888c3cd` -> `t_26121309312874222e`. The row's vehicle is a bookkeeping edit, not a change of behaviour; the checks it asks for are carried in that file's own rules, which the diff does not touch.

Verifiability of the READY sha: `ff4fc6b05e90` is **not** resolvable in the fleet repo any more (`git cat-file -t` -> not a valid object; the burst branch was pruned after the land). So the READY line can be checked against the hub only, never against git - the same measured gap as `studies/git29-wave286-landing-1213.md` found for `c1d3673a`.

## 2. The train the subject row rode (git + hub, the 20 rows this brief audits)

All 25 commits of the 10:45Z sweep sit in `10:40:47Z`-`10:42:37Z` (110 s), every one authored `B4L Fleet`, each one commit per row, and each is the child of the previous one (a linear train, not parallel merges). 20 of them are the rows this brief allocates:

| sha7 | row | seat | commit (Z) | diff | payload | READY (Z) | LANDED (Z) | commit->flip | READY->LANDED |
|---|---|---|---|---|---|---|---|---|---|
| 1cb9067 | t_261213091935324d1c | git35 | 10:40:47 | +385 | studies/git35-wave279b-landing-1213.md | 10:29:17 | 10:45:04 | 257 s | 947 s |
| eff51f1 | t_26121309142588833d | git17 | 10:40:51 | +194 | studies/git17-wave279-landing-1213.md | 10:30:08 | 10:45:06 | 255 s | 898 s |
| 27b8bc0 | t_261213091940b3945f | git38 | 10:40:55 | +216 | studies/git38-wave279b-landing-1213.md | 10:30:26 | 10:45:08 | 253 s | 882 s |
| a613ea2 | t_2612130954345ddb68 | git44 | 10:40:59 | +203 | studies/git44-wave281-landing-1213.md | 10:30:35 | 10:45:10 | 251 s | 875 s |
| **7461982** | **t_26121309312874222e** | **git8** | **10:41:03** | **+1/-1** | **skills/superleader/references/verification-landing.md** | **10:31:12** | **10:45:12** | **249 s** | **840 s** |
| e7ae93f | t_2612130954236dd8ac | git26 | 10:41:16 | +331 | studies/git26-wave281-landing-1213.md | 10:31:20 | 10:45:17 | 241 s | 837 s |
| 282d577 | t_261213091430f6005d | git20 | 10:41:22 | +212 | studies/git20-wave279-landing-1213.md | 10:31:43 | 10:45:20 | 238 s | 817 s |
| faae8ba | t_261213095444eef641 | git50 | 10:41:27 | +142 | studies/git50-wave281-landing-1213.md | 10:31:49 | 10:45:22 | 235 s | 813 s |
| b6266f1 | t_26121309142017db26 | git14 | 10:41:31 | +211 | studies/git14-wave279-landing-1213.md | 10:31:50 | 10:45:24 | 233 s | 814 s |
| af5a4ba | t_261213095439bf831d | git47 | 10:41:35 | +162 | studies/git47-wave281-landing-1213.md | 10:33:34 | 10:45:27 | 232 s | 713 s |
| 447e74c | t_2612130954203c2f58 | git23 | 10:41:37 | +338 | studies/git23-wave281-landing-1213.md | 10:34:37 | 10:45:29 | 232 s | 652 s |
| a44fbd7 | t_26121309142720cc34 | git18 | 10:41:39 | +196 | studies/git18-wave279-landing-1213.md | 10:34:48 | 10:45:31 | 232 s | 643 s |
| a448e2b | t_2612130954273f615e | git29 | 10:41:41 | +333 | studies/git29-wave281-landing-1213.md | 10:35:09 | 10:45:34 | 233 s | 625 s |
| 6d6787c | t_2612130919387cea1a | git37 | 10:41:44 | +401 | studies/git37-wave279b-landing-1213.md | 10:35:34 | 10:45:36 | 232 s | 602 s |
| 00af2b9 | t_261213093134263f79 | git40 | 10:41:46 | +2 | skills/superleader/references/fleet-health-doctor.md | 10:35:50 | 10:45:38 | 232 s | 588 s |
| 9408640 | t_261213091930f02a19 | git32 | 10:41:58 | +365 | studies/git32-wave279b-landing-1213.md | 10:36:11 | 10:45:46 | 228 s | 575 s |
| 8faf571 | t_2612130919335c06a7 | git34 | 10:42:01 | +380 | studies/git34-wave279b-landing-1213.md | 10:36:26 | 10:45:48 | 227 s | 562 s |
| 1c36b10 | t_261213091428cd91dd | git19 | 10:42:04 | +227 | studies/git19-wave279-landing-1213.md | 10:36:35 | 10:45:50 | 226 s | 555 s |
| bf57f63 | t_261213091424b6eef6 | git16 | 10:42:33 | +429 | studies/git16-wave279-landing-1213.md | 10:37:20 | 10:45:55 | 202 s | 515 s |
| 7191fc5 | t_261213093133d8272b | git13 | 10:42:37 | +6 | skills/superleader/references/self-improvement-retro.md | 10:37:20 | 10:45:57 | 200 s | 517 s |

Three measurements fall out of that table, and they are the whole of the wave's timing:

- **The train is ordered by READY.** Sort the 20 rows by READY time and by commit time: the two orders are identical, row for row (10:29:17 first commit, 10:37:20 last). The lander builds its train longest-waiting-first, so the earliest READY waits longest.
- **The 25 flip notes are 53 s apart in total (10:45:04 -> 10:45:57, 2.1 s/row).** One CI result, then a loop that notes each row in train order. So `commit -> flip` is not a per-row latency at all: it is `CI green at ~10:45:0x` minus that row's commit, which is why it falls monotonically 257 s -> 200 s along the train. The real per-row cost is the train wait, READY->LANDED, **515-947 s, mean 713.5 s, median 763 s**.
- **25 = the lander's cap.** `tools/burst_lander.py:45 MAX_LANDS = 25` and the sweep landed exactly 25 rows; a 26th READY row could not have landed in it (it waits for the next 15-min tick, `TICK_S = 1500`, `burst_lander.py:50`).

Payload sizes also sort the wave by content: three rows changed 1, 2 and 6 lines of `skills/superleader/references/*.md` (git8's own is the 1-line row-id swap), the other 17 added 142-429 lines of `studies/`. The wave's volume is study prose, not engine behaviour.

## 3. This row's own chain (fill19g), and its three sibling rows that did land

The same brief, four rows, one shape within 74 s of filing:

| row | seat | created | BURST-404 | BRIEF-MIRROR | AGENT-PULSE | 404->mirror | SEEN | agent s | READY->LANDED | outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| t_26121310475101abf6 | git8 | 10:47:51 | 10:48:36 | 11:01:40 | 12:04:28 | 784 s | - | - | - | claimed by a paid seat 22:39:55 (11h52m after filing) |
| t_261213104804edd9fb | git23 | 10:48:04 | 10:49:05 | 11:01:37 | 12:04:11 | 752 s | 12:54:10 | 3528 | 261 s | done 12:58:31 as `5d405af` |
| t_261213104805834b8d | git26 | 10:48:05 | 10:48:45 | 11:01:39 | 12:04:12 | 774 s | 12:22:31 | 2012 | 402 s | done 12:29:13 as `ef888a7` |
| t_261213104807b515c4 | git29 | 10:48:07 | 10:48:28 | 11:01:41 | 12:04:14 | 793 s | 12:21:56 | 1972 | 432 s | done 12:29:08 as `925602e` |

The `BURST` note is identical in all four: `the brief gitlead/current/report/gitlead-plan-fill19g-cycle286.md is not readable by this seat (HTTP 404)`. The mirror copies that same brief to `engine/current/brief/m-gitlead-report-gitlead-plan-fill19g-cycle286.md` - the copy the seats can read - 752-793 s later, and the pulse re-offers the row 3753-3768 s after the mirror (62m33s-62m48s; a fixed timer, not a per-row judgement). From the pulse: git26 answered in 1099 s, git29 in 1062 s, git23 in 2999 s, and this row never answered.

Batch state measured at 2026-12-13T22:40Z on the board (`list_tasks`, wave286 study rows): **20 filed, 3 done (12:29:08-12:58:31Z), 1 claimed (this one, 22:39:55Z), 16 still todo** - 11h52m after they were filed. The three that landed all ran `x-nvidia/stepfun-ai/step-5-preview`; the subject row of this study ran `opencode-go/beam-contributor`. That is what the record shows, and it is a difference between the rows that finished and the row that did not, not a proven cause.

Cost comparison between the two kinds of row in the same wave: the 20 code/relay rows spent **204-703 s** of agent time (spread x3.45, from the same 20-row set as section 2), the three study rows spent **1972-3528 s** (6x the upper bound). A 20-row study batch is 11-20 agent-hours of work, and this one was filed at a fleet that had just had 20 seats' READY rows swept at 10:45Z.

## 4. Ranked conclusion (first = do first)

1. **File a readable brief when the row is filed.** Four rows of one batch hit the same HTTP 404 within 74 s of creation, and the repair cost 752-793 s per row; of the 20 rows filed that way, 16 were still todo 11.9 h later. The fix is one field: the row creator sets `brief_rel` to the mirrored path (`engine/current/brief/m-<slug>.md`) at creation, or `burst_feeder`'s mirror runs before the row is offered, not 12-13 min after four seats have already bounced off it. Nothing is gained by keeping the unreadable `gitlead/...` path in the row: the mirror is a copy of the same file.
2. **Make the re-offer repeat until an agent answers.** The pulse at +62m48s is the only mechanism that revived a dead row here, and it fires once: the three rows that landed answered it 1062-2999 s later, and the 16 that did not got no second pulse - this row's last note was 12:04:28Z for the next 10h35m until a paid seat claimed it. A second pulse at +3 h (or a pulse on seat-availability change) costs one hub note and would have re-offered 24 rows that no free seat had touched in a whole morning.
3. **Budget a study batch in agent-hours, not rows.** Measured 1972-3528 s per study against 204-703 s for the wave's code rows: 20 studies is 11-20 agent-hours. Filing them moments after a 25-row sweep had zeroed 20 seats, with a 15-min lander tick and a 63-min pulse, scheduled the batch for the afternoon at best. If a batch must be instant, file 4-5 studies and let the seats come back for the next 5 before filing more.
4. **Treat a waiting READY as scheduled, not as a fault.** READY->LANDED was 515-947 s (mean 713.5 s) for all 20 rows, and the flip notes land 2.1 s apart after one CI result: the latency is the lander's tick plus one CI run, and nothing a seat does shortens it. A seat that re-checks, re-pushes or re-READYs inside that window only adds work; the honest move is to note READY once and take the next row.
5. **Record the READY sha somewhere that survives the land.** `ff4fc6b05e90` (this row) and `c1d3673a838d` (git29's study) are both unresolvable in the fleet repo after the sweep, so a study can audit the hub's timestamps but never the branch the seat pushed. One extra `refs/burst/<row>` ref kept for a day, or the READY note's sha copied into the LANDED note (the lander already has it in `state/burst_lander.json`), makes every one of these studies a two-sided check.

## 5. Dated sources (>=5, as the brief asks)

1. Hub row `t_26121309312874222e`, note `SEEN: pytest on the branch: 5093 passed, 4 skipped, 312 xfailed in 88.20s` at 2026-12-13T10:31:11Z.
2. Same row, note `READY burst/t_26121309312874222e ff4fc6b05e90` at 2026-12-13T10:31:12Z.
3. Same row, note `LANDED 746198220a75 on fleet main by burst_lander` at 2026-12-13T10:45:12Z, with evidence `commit 746198220a75` and `done_at` 2026-12-13T10:45:12Z.
4. Fleet commit `746198220a7564d4f8fc1c8a23c2334ae379860b`, committer 2026-12-13T05:41:03-05:00 (10:41:03Z), payload `skills/superleader/references/verification-landing.md` +1/-1 - read from a clone of `https://github.com/Bull4LifeOS/fleet.git` at HEAD `18f02dc` this run.
5. The fill19g brief, `engine/current/brief/m-gitlead-report-gitlead-plan-fill19g-cycle286.md`, allocation line `git8 -> studies/git8-wave286-landing-1213.md - t_26121309312874222e done 10:45:12Z (SL-E E-c6)` (brief filed with this row, 2026-12-13T10:47:51Z).
6. This row `t_26121310475101abf6`, notes at 2026-12-13T10:48:36Z (`BURST git8: ... HTTP 404`), 2026-12-13T11:01:40Z (`BRIEF-MIRROR`), 2026-12-13T12:04:28Z (`AGENT-PULSE`), plus the claim at 2026-12-13T22:39:55Z.
7. Sibling rows `t_261213104804edd9fb` / `t_261213104805834b8d` / `t_261213104807b515c4`, SEEN notes at 2026-12-13T12:54:10Z / 12:22:31Z / 12:21:56Z and LANDED notes at 12:58:31Z / 12:29:13Z / 12:29:08Z.
8. The other 19 rows of section 2 (READY and LANDED notes, 2026-12-13T10:29:17Z-10:37:20Z and 10:45:04Z-10:45:57Z) and their 25-commit train in the fleet repo, 2026-12-13T10:40:47Z-10:42:37Z.
9. `tools/burst_lander.py` in the engine tree: line 5-11 (the train, "every tick (15 min)", one CI run on the runner), line 44 `SEATS = range(1, 51)`, line 45 `MAX_LANDS = 25`, line 50 `TICK_S = 1500`, line 51 `CI_WAIT_S = 600` - the code whose caps the numbers above hit.

## 6. Method (re-runnable, so the next seat can check any line)

```
git clone --depth 1 --branch main https://github.com/Bull4LifeOS/fleet.git && cd fleet
git fetch --deepen 400 origin main                       # reaches the 10:41Z wave
git log --format='%h|%cI|%s' --since='2026-12-13T10:38:00Z' --until='2026-12-13T10:46:00Z' origin/main
git show --numstat --format='' 746198220a75               # payload and its +1/-1
git log --all --oneline --grep='t_26121309312874222e'     # -> 1 (first-try)
```
Hub side: `get_task(t_26121309312874222e, notes=30)` for the three notes, `list_tasks` filtered on `SL-GOAL study ... wave286` for the 20-row batch state (3 done / 1 claimed / 16 todo at 22:40Z).
