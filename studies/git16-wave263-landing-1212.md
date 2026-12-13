# git16 wave263 landing 1212: audited row t_261213041018441ccf (fill7e) — BURST404 2026-12-13T04:10:47Z, SEEN+READY 2026-12-13T05:10:58Z sha `10e01287ecf8`, landed squash `1adf4f979ce4a7d602d4dedf203f9f16eff9eddd` 2026-12-13T05:26:21Z, done 2026-12-13T05:35:02Z; READY->done 1444 s bracket-valid, first-try in evidence

Study date: 2026-12-13

Slug: `git16-wave263-landing-1212` · Seat: git16 · This row: `t_261213054409ced5d7`
(SL-GOAL fill22c, cycle263 replacement; filed 2026-12-13T05:44:09Z by row-id decode) ·
Subject row: `t_261213041018441ccf` (SL-GOAL fill7e, cycle257 replacement; the row that
wrote `studies/git16-wave257-landing-1212.md`; hub `done_at` 2026-12-13T05:35:02Z per
this row's brief) · Landed sha:
`1adf4f979ce4a7d602d4dedf203f9f16eff9eddd` (git-measured squash; ancestor of HEAD at
this freeze; blob-equal)

FILES: studies/git16-wave263-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git16-wave263-landing-1212.md` -> ABSENT before this write (`ls` no such file,
no `*wave263*` entry under `studies/`);
`git log --all --oneline -- studies/git16-wave263-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. This row's brief is readable in
full (allocation for git16, done second, FILES, Done-when, CHECK present), so the KEEP
rule's "wait for BRIEF-MIRROR" is not triggered for this row.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(`git status --short` at this session's first measurement, before any edit by this row,
already showed ` M opencode.json`). It is not this row's work, stays unstaged, and is
never committed by this row; the commit below adds this study file by explicit path only.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (only
`tools/study_freshness_check.py` exists in `tools/`). Per house precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git16-wave263-landing-1212.md` answering one question:
  seat git16's just-landed fill7e row `t_261213041018441ccf` — the row that wrote
  `studies/git16-wave257-landing-1212.md` — flipped done at 2026-12-13T05:35:02Z in the
  twenty-two-seat sweep 05:34:45Z-05:37:33Z (leader probes 05:38:20Z + 05:41:04Z,
  OPEN=0 each, brief-relayed). What is its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked
  fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row
  ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file
  committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block,
  blob-equality proof and scored ranked lessons come from this seat's own
  `studies/git16-wave257-landing-1212.md` (2026-12-13, the subject row's payload). The gaps
  only this file fills: (1) unlike the subject's *own* audited wave (wave257, where this
  brief quoted no SEEN+READY for git16 and four sibling relays failed the filed bracket),
  this wave's relay for git16 is a full point and passes every bracket
  (filed <= BURST404 <= payload checker freeze <= SEEN+READY <= squash <= done), so
  READY->LANDED publishes as legs [923 s, 521 s] = 1444 s, still tiered B+M/B+B because
  `notes_of` still drops the hub note `at` and the relayed READY sha `10e01287ecf8` does
  not resolve in this clone; (2) the BRIEF-MIRROR second between BURST404 (04:10:47Z) and
  the payload checker freeze (05:04:26Z) is quoted nowhere, so the dominant
  BURST404->READY leg (3611 s) cannot be split into mirror wait vs build work; (3) the
  payload's own READY line names its freeze HEAD `aa0879d1`, not the brief's relayed
  `10e01287ecf8` and not the squash `1adf4f9` — three different shas, three different jobs.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`
  (committer 2026-12-12T23:46:54-05:00 = 2026-12-13T04:46:54Z; wall freeze `date -u`
  2026-12-13T05:49:46Z). Git: landing squash `1adf4f979ce4a7d602d4dedf203f9f16eff9eddd`
  (author == committer, 2026-12-13T00:26:21-05:00 = 2026-12-13T05:26:21Z; parent
  `5a0a422eb239925ad8a217f3ab18eb77f44a0907`; 1 file
  `studies/git16-wave257-landing-1212.md` +380 -0; blob
  `d1eb523661228acc0862f7aa9bf1bc2b5b5d8171` equals HEAD's blob for that path; ancestor of
  HEAD; exactly one commit in `--all` names the subject row id; subject branch
  `burst/t_261213041018441ccf` -> 0 refs; relayed READY sha `10e01287ecf8` -> unknown
  revision in this clone). Payload checker freeze 2026-12-13T05:04:26Z at HEAD
  `aa0879d1` (`studies/git16-wave257-landing-1212.md:348`); its READY line (`:375`)
  names branch `burst/t_261213041018441ccf` @ `aa0879d1fec5106a736b54768d82127ce755d83f`.
  Brief relays (tier B): BURST404 04:10:47Z, SEEN+READY 05:10:58Z sha `10e01287ecf8`,
  done 05:35:02Z; sweep window 05:34:45Z-05:37:33Z over 22 rows; probes 05:38:20Z +
  05:41:04Z OPEN=0; scoped landed >=1264 (cycle263). Legs computed with stdlib
  `datetime` (see Derived intervals). Code read this run (M): `notes_of` still drops the
  event `at` (`burst/supervisor.py:102-106`); the push path posts
  `SEEN: pytest on the branch: ...` and `READY <branch> <sha12>`
  (`burst/supervisor.py:537-538`).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor,
  subject, diff stat, blob equality, single-commit negative for FIX, branch-ref count,
  relayed-sha resolution); (3) bracket every relayed second
  (filed <= BURST404 <= checker freeze <= SEEN+READY <= squash <= done) before computing
  any leg; (4) publish READY->LANDED as its two tiered legs, never a bare point;
  (5) place the subject inside the 22-seat done window (brief order only, B);
  (6) score the ranked fleet lessons on the seat's kept weights (correctly summed here);
  (7) checker sub-agent runs the brief CHECK, the freshness tool and the full suite,
  output recorded below; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha `1adf4f9`, ranked conclusion
  first = do first, READY->LANDED priced as tiered legs 923 s + 521 s = 1444 s, mirror
  leg named NIC instead of invented, first-try stated as a bounded negative, only this
  file added (pre-existing `opencode.json` excluded), full suite green with its pass
  count on the RESULT line.

## Question

Seat git16's subject row `t_261213041018441ccf` — the fill7e row that wrote the wave-257
landing audit — was flipped done on the hub at 2026-12-13T05:35:02Z, one of twenty-two
flips inside 168 s that zeroed twenty-two seats (leader probes 05:38:20Z and 05:41:04Z,
OPEN=0 each, brief-relayed). Its allocation quotes the full chain this time:
BURST404 04:10:47Z -> mirror -> SEEN+READY 05:10:58Z sha `10e01287ecf8`. What legs are
repo-provable, was it first-try, and what should the fleet do first so the next wave is
measured honestly?

Answer: The landed content is stable on main (squash
`1adf4f979ce4a7d602d4dedf203f9f16eff9eddd`, ancestor of HEAD, blob-equal). The relayed
chain is bracket-valid end to end — the first git16 wave where the brief quotes a READY
second *and* it sits between filing and squash — so READY->LANDED publishes as legs:
READY->squash 923 s (B relay -> M squash) and squash->done 521 s (M -> B flip), total
1444 s. First-try holds as a bounded negative: exactly one commit names the row and no
FIX is relayed. The remaining hole moved: the BRIEF-MIRROR second is still quoted
nowhere, so the 3611 s BURST404->READY leg (71.0% of the row's 5084 s life) cannot be
split into mirror wait vs build work, and `notes_of` still drops the note `at` that
would make the READY second in-clone evidence instead of brief relay.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:10:18Z (D, row-id decode `t_261213041018441ccf`)
- BURST-404: 2026-12-13T04:10:47Z (B, brief allocation)
- BRIEF-MIRROR / AGENT-PULSE: ordering only between BURST-404 and SEEN+READY, no second quoted (B/NIC)
- Payload session freeze: 2026-12-13T05:04:26Z (P, the landed payload's own checker-freeze
  declaration at `studies/git16-wave257-landing-1212.md:348`, HEAD `aa0879d1`)
- SEEN+READY: 2026-12-13T05:10:58Z, sha `10e01287ecf8` (B, brief allocation)
- Landed squash commit `1adf4f9`: 2026-12-13T05:26:21Z (M; committer stamp
  2026-12-13T00:26:21-05:00 converted)
- Subject hub `done_at`: 2026-12-13T05:35:02Z (B)
- Leader zero-open probes: 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T05:44:09Z (D, row-id decode `t_261213054409ced5d7`)
- This worktree HEAD: `068963b1` (committer 2026-12-13T04:46:54Z), wall freeze
  2026-12-13T05:49:46Z by `date -u`

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock; **D** =
row-id decode; **P** = payload-quoted; **NIC** = not in this clone, named and never filled.
The board is not in this clone (`.gitignore` excludes `.superleader/`), so no board second
is recomputed and no hub-side second is invented.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:10:18Z | D | The row existed by this instant | When git16 actually claimed it |
| E2 | Claim / BURST-404 | 2026-12-13T04:10:47Z (29 s after E1) | B | The 404 surfaced fast after filing; fill7e siblings relay BURST404 at 04:10:26Z-04:10:47Z (git42/git29/git17/git16, B) | The claim instant itself (NIC) |
| E3 | BRIEF-MIRROR / AGENT-PULSE | Ordering only: after E2, before E6; no second quoted in brief or payload | B/NIC | The mirror leg exists in the chain form (`BURST404 -> mirror -> SEEN+READY`, B) | Its second; any split of E2->E6 into mirror wait vs build work |
| E4 | SEEN note | Posted by the push path with the branch's pytest tail line, agent seconds, model (`burst/supervisor.py:537`) | M (code) | The SEEN note exists hub-side in that form | Its second and text for this row (NIC in-clone; brief relays the bundled SEEN+READY second) |
| E5 | READY note: at / by / sha | at: 2026-12-13T05:10:58Z (B); by = push path (code, `:538` posts `READY <branch> <sha12>`); sha: `10e01287ecf8` relayed (B), unknown revision in this clone (M negative); payload READY line instead names freeze HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (`studies/git16-wave257-landing-1212.md:375`) | B + M (code+P) | READY sits bracket-valid between payload freeze and squash (E6<at<E7); the payload sha is its freeze base, explicitly not a tip claim | The pushed tip sha in full (NIC); the READY second as in-clone evidence (`notes_of` drops `at`, `burst/supervisor.py:102-106`) |
| E6 | Payload session freeze | 2026-12-13T05:04:26Z, declared by the landed blob (`studies/git16-wave257-landing-1212.md:348`) | P | Content was final by then; Bracket: E2 (04:10:47Z) <= E6 <= SEEN+READY (05:10:58Z) holds | That the READY push happened then — it happened 392 s later (E5) |
| E7 | Landed squash commit `1adf4f9` | 2026-12-13T05:26:21Z, author == committer, parent `5a0a422e`, +380 -0, 1 file | M | The content main carries; the squash subject names the subject row id | The branch-tip sha or its committer clock (pruned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T05:35:02Z | B | Flip instant; squash->done 521 s (derived M+B) | The LANDED note's own `by` and text (NIC) |
| E9 | READY->LANDED | READY->squash 923 s (B->M) + squash->done 521 s (M->B) = 1444 s (B+B endpoints) | D on B+M | Published as two tiered legs; no leg is invented and no band is needed because the relay brackets (E5/E6/E7) | A pure-M READY->LANDED point (blocked by E3/E5 NIC legs) |
| E10 | First-try / FIX rounds | Exactly 1 commit in `--all` names the row; 1 commit touches the slug; no FIX relayed in brief | M + B | Bounded negative: landed first-try-in-evidence, no FIX round after READY | A hub-side PASS on FIX history |
| E11 | Payload blob identity | Blob `d1eb5236` at `1adf4f9` == at HEAD freeze `068963b1` | M | The text cited in this study is the landed text, unchanged | Any edit on the pruned tip after the push |
| E12 | Age decomposition | Filed 04:10:18Z -> READY 05:10:58Z = 3640 s (71.6%); READY -> done = 1444 s (28.4%); filed -> done total 5084 s | D on D+B | The row's life was mostly pre-READY; the landed tail is just over a quarter | When the seat actually started within the pre-READY leg, or the mirror/work split (E3) |
| E13 | Wave position + zero probes | Brief done-order: 3rd of 22 flips (window 05:34:45Z-05:37:33Z, span 168 s; git16 done 17 s after window start, 151 s before its end); probes 05:38:20Z + 05:41:04Z OPEN=0; this row filed 05:44:09Z | B + D | Seat zeroed early in the sweep; refill row filed 185 s after probe 2, 547 s after the subject's done flip | Squash order for the 22 (not re-measured here; done order is B only) |
| E14 | Row branch survival | 0 refs for `burst/t_261213041018441ccf` in this clone; `--all` grep still returns the squash | M | The branch is gone here; the squash is the surviving object | That the objects never existed — they may live in another clone |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> BURST404 | 04:10:18Z -> 04:10:47Z | **29** |
| BURST404 -> payload checker freeze | 04:10:47Z -> 05:04:26Z | **3219** |
| payload checker freeze -> SEEN+READY | 05:04:26Z -> 05:10:58Z | **392** |
| BURST404 -> SEEN+READY | 04:10:47Z -> 05:10:58Z | **3611** |
| SEEN+READY -> landed squash | 05:10:58Z -> 05:26:21Z | **923** |
| landed squash -> hub done | 05:26:21Z -> 05:35:02Z | **521** |
| READY->LANDED (total) | 05:10:58Z -> 05:35:02Z | **1444** |
| filed -> SEEN+READY | 04:10:18Z -> 05:10:58Z | **3640** |
| filed -> checker freeze | 04:10:18Z -> 05:04:26Z | **3248** |
| filed -> LANDED (total) | 04:10:18Z -> 05:35:02Z | **5084** |
| LANDED -> probe 1 / probe 2 | 05:35:02Z -> 05:38:20Z / 05:41:04Z | **198 / 362** |
| probe 2 -> this row filed | 05:41:04Z -> 05:44:09Z | **185** |
| sweep done span (22 flips, brief min/max) | 05:34:45Z -> 05:37:33Z | **168** |

Pre-READY share of the filed->done total: 3640 / 5084 = 71.6%. The landed tail
(READY->done) is 1444 / 5084 = 28.4% of the row's life, split 923 s (63.9% of the tail,
READY->squash) + 521 s (36.1%, squash->done). Unlike wave257's subject — where no READY
second was quoted and the leg published as a [183 s, 578 s] band — every relayed second
here passes the bracket filed <= BURST404 <= freeze <= READY <= squash <= done, so legs
publish as points with their tiers named (E9).

## Findings

1. **PASS-EQUIV holds for the landed squash: `1adf4f9` blob == HEAD blob for
   `studies/git16-wave257-landing-1212.md`**
   (`d1eb523661228acc0862f7aa9bf1bc2b5b5d8171` both sides, measured this run). The subject
   row wrote the wave-257 study; this cut audits that audit, and the landed content is
   byte-for-byte what main carries (E7, E11).

2. **The readiness half is posted, still unreadable here — but the relay brackets.**
   The push path posts the SEEN pytest line and `READY <branch> <tip sha12>`
   (`burst/supervisor.py:537-538`), yet `notes_of` (`:102-106`) drops the event `at`
   its docstring promises. This wave the brief relay supplies the second anyway
   (05:10:58Z, B) and it lands inside every bracket (E5/E6), so READY->LANDED prices as
   923 s + 521 s legs instead of wave257's band. The `at` cut is now the difference
   between B-tier evidence and M-tier evidence, not between a band and a point (E2-E5).

3. **The mirror leg is the new dominant hole.** BURST404 came 29 s after filing, then
   nothing is quoted until the payload checker freeze 3219 s later; the BRIEF-MIRROR
   second that ordering puts between them is NIC (E3). The 3611 s BURST404->READY leg
   is the longest leg of the row and the only one that cannot be split into wait vs
   work from any in-clone evidence — the payload freeze only bounds it
   (work+mirror <= 3219 s, then 392 s freeze->READY push gap).

4. **Three shas, three jobs — none is the squash.** Brief-relayed READY sha
   `10e01287ecf8` (B) does not resolve in this clone (M negative); the payload's READY
   line names `aa0879d1` and calls it that row's freeze HEAD (P, `:375`); the landed
   squash is `1adf4f9` (M). A reader who treats any one as "the landed sha" misprices
   the READY leg: only the squash->done 521 s leg is anchored on a git clock (E5, E7).

5. **First-try is a bounded negative.** Exactly one commit in `--all` names the subject
   row and exactly one touches the slug; the brief relays no FIX. With the branch pruned
   (0 refs, E14), "no FIX round" is first-try-in-evidence, never a hub-side PASS (E10).

6. **The tail is short against the head.** READY->done 1444 s is 28.4% of the row's
   5084 s life; filed->READY is 3640 s (71.6%), of which filed->checker-freeze is
   3248 s. Whatever slowed this row happened before READY, inside the unattributed
   BURST404->freeze leg (F3) — not in the lander drain (E12, Derived intervals).

## Ranked fleet lessons (scored; winner first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (this seat's kept
weights from wave-239/247/251/255/257, so wave studies stay comparable; sums recomputed
correctly here). Score = weighted sum.

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | **Keep the note `at` in `notes_of`** — the field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | F2/E5: SEEN and READY are already posted (`:537-538`); with `at` retained this row's READY second is M-tier in-clone instead of a B relay that happens to bracket. Ranked first by wave-239, wave-247, wave-251, wave-255 and wave-257 too; code re-read this run shows it still unfixed, so the cut compounds every wave. |
| 2 | **Timestamp the BRIEF-MIRROR leg** (quote mirror second + by in the allocation, or post it as a note) | 5 | 5 | 3 | **4.40** | F3/E3: the 3611 s BURST404->READY leg is 71.0% of this row's life and cannot be split into mirror wait vs build work; a mirror second is one more relayed field in a brief that already relays BURST404 and READY seconds (cost 3, hub-side generator NIC in this clone). |
| 3 | **Bracket-check every relayed READY second and key relays by row, never by seat** (`filed <= SEEN+READY <= squash`, else reject and name it stale) | 5 | 4 | 4 | **4.40** | F2/E5: this wave git16's relay passes every bracket — the check that wave257 needed to reject four carried-over sibling seconds is now cheap insurance against recurrence. Tied score with rank 2; ranked below it because this wave's data shows the bracket passing, while the mirror leg failed to exist at all. |
| 4 | **Log the drain pass cadence and squash sequence** (pass start + per-row squash stamp order; alarm on a start-gap past the measured ceiling) | 4 | 5 | 4 | **4.30** | F6: READY->squash is 923 s and squash->done 521 s, but no pass start exists in-clone, so neither leg can be priced as phase wait vs queue drain from this evidence. The squash stamps already exist in git; the pass-start line is the missing half. |
| 5 | **Stamp the squash sha + committer clock into the LANDED note, or flip in the same pass as the squash** | 4 | 4 | 4 | **4.00** | F4: squash->done (521 s here) stays an M+B pairing while the squash stamp is M; stamping turns the flip column M+M for the whole sweep. It repairs a column, not the trail — hence rank 5. |

**DO THIS FIRST (rule 1):** keep `at` in `notes_of` — the comprehension at
`burst/supervisor.py:104-105` drops the field the docstring at `:103` promises. Red test
first on a synthetic row: events with `{'by','at','data'}`, assert `notes_of` returns the
`at` unchanged (red today — dropped, re-read this run); then keep it (green). It ranks
above the bracket-check and the mirror timestamp because both consume hub-side seconds
that only `at` makes readable in-clone for every future audit, whatever the brief
generator remembers to relay.

### First executable step (follow-up builder row)

1. **Red first:** a test with a fake-board fixture (events with `by`, `at`, `data.note`)
   asserting `notes_of` returns each note's `at` unchanged. Watch it fail today (F2).
2. **Wire rule 1:** keep `at` in the comprehension; land it green.
3. **Then the mirror + bracket (ranks 2-3):** quote the BRIEF-MIRROR second in each
   allocation line, and assert per line
   `filed_decode <= BURST404 <= mirror <= SEEN_READY <= squash_stamp_or_now`, failing the
   brief loudly (name the seat + both seconds) instead of relaying a carried-over or
   missing value.
4. **Verify:** the new test, then `python3 -m pytest -q` full; proven at the next wave
   freeze when a sibling study can quote READY->LANDED as an in-clone point (M+M), the
   mirror leg as a measured split of BURST404->READY, and no allocation line carries a
   pre-filing READY second.

## Sources (>=5 dated; tool 60 d / method 2 y age classes per `tools/study_freshness_check.py:1-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22c brief — allocation, subject done second, BURST404 + SEEN+READY relays, sweep window, two recount probes, context rows, CHECK (2026-12-13) | 2026-12-13 | row `t_261213054409ced5d7` brief | tool (60 d) | E2/E3/E5/E8/E13; always labelled B |
| S2 | Landing commit replay in-clone (committer clock, parent, subject, numstat, blob, ancestry) | 2026-12-13 | `1adf4f979ce4a7d602d4dedf203f9f16eff9eddd` (`git show`/`rev-parse` this run) | tool (60 d) | E7/E11; F1 |
| S3 | The landed payload itself, cited as text (checker-freeze line 348; READY line 375) | 2026-12-13 | `studies/git16-wave257-landing-1212.md`, blob `d1eb5236` == HEAD | tool (60 d) | E5/E6; F4 |
| S4 | Push-path + note-reader code, re-read this run (pushes SEEN/READY; drops `at`) | 2026-12-13 | `burst/supervisor.py:102-106, 537-538` (HEAD `068963b1`, 2026-12-13) | method (2 y) | E2/E4/E5; F2; rank 1 |
| S5 | Sibling fill7e wave257 payloads/squashes: git17 `73d5dae` 2026-12-13T05:26:54Z, git29 `5a0a422` 2026-12-13T05:26:14Z, git42 `2ebede2` 2026-12-13T05:27:23Z — the BURST404 cohort around E2 | 2026-12-13 | `studies/git17-wave257-landing-1212.md`, `studies/git29-wave257-landing-1212.md`, `studies/git42-wave257-landing-1212.md` | tool (60 d) | E2 cohort context only; no sibling leg pooled |
| S6 | READY->LANDED latency method (leg decomposition, pooling trap) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2 y) | Leg definitions; E9 form |
| S7 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` (last commit 2026-12-11) | method (2 y) | E1/E13 filed seconds |
| S8 | Study freshness age classes (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | tool (60 d) | §CHECK; source classing |

Dated tally: S1-S8 = 8 dated sources inside their classes at 2026-12-13 (oldest 2026-12-10).
Proven math (flagged, any age, not counted):
interval subtraction on labelled clocks; leg shares over disjoint legs of one row; sweep
span over one labelled 22-flip window; bracket acceptance "filed <= BURST404 <= freeze
<= READY <= squash <= done => relay is internally consistent" (consistency, not truth —
the READY second stays B).

## Risks and open questions

- **The done and READY seconds stay B.** A hub read could move either; the squash stamp,
  blob identity, parent, single-commit negative, bracket order, payload freeze and code
  reads are M/P and do not move with them. Legs E9 name their tiers so no reader depends
  on a point pretending to be M+M.
- **The mirror leg may widen the head further.** If the true BRIEF-MIRROR second sits
  late in the 3219 s BURST404->freeze window, most of this row's life was mirror wait,
  not build work; E3/F3 publish the leg unattributed so no reader depends on that split.
- **The pruned objects may exist elsewhere.** Another clone could hold the branch tip
  (`10e01287ecf8` full sha); here 0 refs exist and the short sha does not resolve. If the
  tip surfaces, E5 upgrades and the READY leg becomes M+B+M.
- **`aa0879d1` must not be misread as a tip.** The payload itself labels it freeze HEAD
  (`studies/git16-wave257-landing-1212.md:375`); any future auditor must check the
  resolved object's subject/date, not resolvability alone (F4).
- **Whether the SEEN note's pytest tail matches the payload's in-file record is NIC.**
  The push posts the branch's own tail line (`:537`); its text for this row is not in-clone.
- **`opencode.json` is pre-existing harness state.** Modified before this row, stays
  unstaged, never part of the commit below; commit-scope checks exclude it explicitly.

## FILES

studies/git16-wave263-landing-1212.md (new, this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave263-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave263-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213041018441ccf --oneline` (1 line);
  `git rev-parse 1adf4f979ce4a7d602d4dedf203f9f16eff9eddd:studies/git16-wave257-landing-1212.md` ==
  `git rev-parse HEAD:studies/git16-wave257-landing-1212.md`;
  `git merge-base --is-ancestor 1adf4f979ce4a7d602d4dedf203f9f16eff9eddd HEAD` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:49:46Z at HEAD `068963b1`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave263-landing-1212.md
42
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git16-wave263-landing-1212.md
studies/git16-wave263-landing-1212.md: dated=19 oldest=2026-12-10 reference=2026-12-13
# exit 0; no STALE line

$ git log --all --grep=t_261213041018441ccf --oneline
1adf4f9 SL-GOAL study git16-wave257-landing-1212 [fill7e] (burst agent git16, row t_261213041018441ccf)
# exactly one commit names the subject row -> no FIX round (E10)

$ git rev-parse 1adf4f979ce4a7d602d4dedf203f9f16eff9eddd:studies/git16-wave257-landing-1212.md ; git rev-parse HEAD:studies/git16-wave257-landing-1212.md
d1eb523661228acc0862f7aa9bf1bc2b5b5d8171
d1eb523661228acc0862f7aa9bf1bc2b5b5d8171
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 86.21s (0:01:26)
# exit 0 (checker sub-agent run this session); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213054409ced5d7` @ `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`
(HEAD at this row's freeze; this worktree's only staged file will be
`studies/git16-wave263-landing-1212.md`). Subject landed sha
`1adf4f979ce4a7d602d4dedf203f9f16eff9eddd` (git-measured, ancestor of HEAD,
blob-equal). The pre-existing `opencode.json` modification is harness-written environment
config present before this row's first edit; it is outside this row's brief and is not staged.
