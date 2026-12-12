# SL-GOAL study: git7 mirror-lag recovery, brief-404 02:24:24Z -> LANDED 7741dbfbd63f (fill5)

Slug: `git7-mirror-recovery-landed-1212` · Study date: 2026-12-12 · Seat: git7 · Row: t_261212035151d9a59c · Subject row: t_2612120224157b21d3

FILES: studies/git7-mirror-recovery-landed-1212.md (new, this study only)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git7-mirror-recovery-landed-1212.md` auditing this
  seat's just-landed row `t_2612120224157b21d3` (brief-stated done 2026-12-12T03:41:26Z,
  LANDED `7741dbfbd63f`): its note chain (claim/SEEN -> BURST brief-404 -> BRIEF-MIRROR
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Done-when: evidence table with timestamps + LANDED sha, >=5 dated sources, ranked
  conclusion, brief CHECK passes, `git status` shows only this one studies file added,
  READY note carries branch/sha + CHECK output.
- BEST: reuse-after-audit. This seat's landed subject file
  `studies/git7-wave25-landing-1212.md` (commit `7741dbfbd63f`, 2026-12-12) already
  fixes the tier discipline (commit clock Tier A, brief LANDED clock Tier B, id decode
  Tier D) this audit reuses. What no prior file holds: git7's own brief-404 recovery
  chain priced leg by leg — no in-tree writer of BRIEF-MIRROR notes exists, so the
  mirror leg can only be measured from the brief-supplied stamps, never from code.
  Gap = this seat's mirror-recovery audit, stated with tiers separated.
- DATA: measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (committer 2026-12-11T22:53:11-05:00 =
  2026-12-12T03:53:11Z). Stand-down first: allocated file absent and
  `git log --all -- studies/git7-mirror-recovery-landed-1212.md` empty — slug free.
  Intervals are stdlib `datetime` subtractions on the brief stamps, run this session.
  No board DB in clone: SEEN/BURST/mirror/READY note instants are not in evidence
  beyond the brief stamps and stay Tier B, never re-derived as Tier A.
  Freeze: leader probe 2026-12-12T03:51:38Z with OPEN=0 per seat for
  git2/git5/git7/git8/git29 (Tier B, fill5 brief).
- PLAN: (1) verify stand-down + slug free; (2) verify landed commit in git (Tier A);
  (3) verify the nobrief mechanism in `burst/supervisor.py`; (4) join brief stamps,
  compute leg intervals with tiers labelled; (5) state first-try honestly (none
  stated in brief or clone; board FIX text not in clone); (6) ranked conclusion;
  (7) checker re-runs brief CHECK + full suite.
- DONE-10/10: file exists; evidence table carries row id + timestamps + LANDED sha
  with clock quality per row; >=5 dated sources; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
  >= 5; ranked conclusion first item = do first; commit touches only this studies
  file; READY line carries branch + sha resolving to a commit listing this file;
  full suite green.

## Question

How long did each leg of git7's brief-404 recovery take for row
`t_2612120224157b21d3` (BURST 2026-12-12T02:24:24Z -> BRIEF-MIRROR
2026-12-12T02:53:55Z -> READY 2026-12-12T03:10:32Z -> LANDED
2026-12-12T03:41:26Z, commit `7741dbfbd63f`), was it first-try after the mirror,
and which mirror-lag lesson should the fleet act on first?

Definitions (clocks never pooled):

- **Commit clock** = committer time of the landing commit on main, UTC from git.
  Tier A: re-runnable here.
- **Brief clock** = note instants quoted in the fill5 brief allocation (BURST,
  BRIEF-MIRROR, READY, LANDED-done). Tier B: brief-supplied; no board DB in clone.
- **Id clock** = filing instant decoded from the row id prefix (`t_` + YYMMDDHHMMSS).
  Tier D: derived, labelled wherever used; not a note.

Freeze times: subject chain 2026-12-12T02:24:24Z-2026-12-12T03:41:26Z (Tier B,
commit leg Tier A); leader probe 2026-12-12T03:51:38Z, OPEN=0 for this seat
(Tier B); this replay at HEAD `a6574fd07902` on 2026-12-12, committer
2026-12-12T03:53:11Z (Tier A).

## Evidence table — git7 mirror-recovery chain audit

| Link | Evidence | Instant / value | Tier · quality |
|---|---|---|---|
| Row filed | id `t_2612120224157b21d3` decodes to 2026-12-12T02:24:15Z; landing commit subject names seat git7 + this row id | 2026-12-12T02:24:15Z | Tier D (id decode), corroborated by Tier A subject |
| BURST brief-404 | fill5 brief allocation: `BURST brief-404 02:24:24Z`; mechanism `burst/supervisor.py:424-431` (2026-12-10 BRIEF-FIRST): HTTP 401/403/404 on `hub.brief` posts `BURST ... the brief ... is not readable by this seat (HTTP ...); the row waits`, returns `nobrief` — no worktree, no agent turn (`burst/supervisor.py:711`) | 2026-12-12T02:24:24Z (9 s after filing) | Tier B stamp; Tier A mechanism |
| BRIEF-MIRROR | fill5 brief allocation stamp; no BRIEF-MIRROR writer exists in-tree (brief fetched by `brief_rel`, `burst/supervisor.py:96-99`), so this leg is measured, not explained, from the clone | 2026-12-12T02:53:55Z, **1771 s (29m31s) after BURST** | Tier B |
| READY | fill5 brief allocation: READY 2026-12-12T03:10:32Z, **997 s (16m37s) after BRIEF-MIRROR**; landed file carries `READY burst/t_2612120224157b21d3 <sha-of-this-commit>` (`studies/git7-wave25-landing-1212.md:285`, 2026-12-12) — instant not quoted there | 2026-12-12T03:10:32Z | Tier B stamp; Tier A text with placeholder sha |
| FIX rounds | no FIX note for this row stated in the fill5 allocation or anywhere in clone (repo grep for the row id hits only `studies/git7-wave25-landing-1212.md:3,230,285`, 2026-12-12) — contrast the same brief naming git5's two FIX rounds explicitly (01:40:06Z, 02:39:38Z, 2026-12-12) | none stated | Tier B negative; board first-try stays brief-consistent, not board-proven |
| Commit (squash landing) | `7741dbfbd63f99f19b72abc44907ddfac38a9492`, subject `SL-GOAL study git7-wave25-landing-1212 [fill24] (burst agent git7, row t_2612120224157b21d3)`, 1 file, 285 insertions, file absent before it | committer 2026-12-12T03:39:24Z (`2026-12-11T22:39:24-05:00`) | Tier A |
| LANDED note | fill5 brief: git7 `t_2612120224157b21d3` done 2026-12-12T03:41:26Z, LANDED `7741dbfbd63f`; commit->LANDED = **122 s** | 2026-12-12T03:41:26Z | Tier B (brief) |
| READY->LANDED | stdlib subtraction this run: 03:41:26Z - 03:10:32Z; of which READY->commit = 1732 s (28m52s, cross-tier) | **1854 s (30m54s)** | cross-tier labelled |

Leg intervals (stdlib, this run, all 2026-12-12): filed->BURST 9 s;
BURST->BRIEF-MIRROR **1771 s**; BRIEF-MIRROR->READY **997 s**; READY->commit
1732 s; commit->LANDED 122 s; READY->LANDED **1854 s**; BURST->LANDED 4622 s
(77m02s). The mirror leg is 1771/2768 = 64% of BURST->READY — the wait before
any seat work was possible dominates the pre-READY chain.

## Findings

1. **The mirror leg, not seat work, dominates.** 1771 s (29m31s) BURST->mirror
   vs 997 s (16m37s) mirror->READY. Scale: ~2.8x fill8's measured filing->mirror
   625-627 s (`studies/mirror-note-cadence-1210.md`, 2026-12-11), and the same
   scale as the fill24 cohort's 31.6 min filing->flip batch
   (`studies/mirror-absence-cohort-1210.md`, 2026-12-12; filings 2026-12-11
   02:21-02:25Z — a different cohort, not this row). A batched feeder pass, not
   per-row latency, fits both numbers.
2. **Recovery mechanism is coded, and it worked as coded.** On 404 the seat
   notes BURST and waits with no worktree and no agent turn
   (`burst/supervisor.py:424-431,711`, BRIEF-FIRST dated 2026-12-10); the row
   comes back only when `brief_rel` changes or a FIX comes
   (`burst/supervisor.py:579-580`). This row's readable brief arrived via the
   mirror at 02:53:55Z and the seat then finished in 997 s.
3. **READY->LANDED (1854 s) is lander-batch wait, not lag.** Commit->LANDED is
   only 122 s (same ~2 min cross-tier lag class as prior waves); READY->commit
   is 1732 s. This row landed in the 03:41:14Z-03:41:29Z five-row flip that
   zeroed git2/git5/git7/git8/git29 (fill5 brief, 2026-12-12) — READY rows wait
   for the wave, then land in ~2 min.
4. **First-try after mirror: consistent, unproven.** No FIX is stated for this
   row in brief or clone, while the same brief names git5's FIX rounds
   explicitly — so first-try is the brief-consistent reading, but board FIX
   text is not in this clone and cannot be checked here.
5. **The READY sha is a placeholder.** `studies/git7-wave25-landing-1212.md:285`
   (2026-12-12) carries `<sha-of-this-commit>`, which resolves to nothing; the
   landed branch was deleted after landing. Branch==squash equivalence for
   this row is therefore unverifiable from the clone — only the squash commit
   itself (Tier A) proves what landed.
6. **Mirror stamps are Tier B only.** No BRIEF-MIRROR writer exists in-tree and
   no board DB is in clone, so the 1771 s leg cannot be decomposed into
   placement vs cadence from here (the split `studies/git25-mirror-lag-lessons-1210b.md`,
   2026-12-10, needed hub-side data).

## Ranked conclusion (first = do first)

1. **Route `nobrief` BURST rows to the mirror queue, never to seat-failure
   accounting.** The coded wait (`burst/supervisor.py:424-431`) already does
   this; keep BURST->BRIEF-MIRROR age (here 1771 s) as the mirror queue's own
   metric, alarmed at the fill24 cohort scale (~31.6 min), so a zeroed seat
   reads as mirror backlog, not agent failure.
2. **Stamp the mirror batch on the BRIEF-MIRROR note** (batch id + mirror
   instant). Without it the leg cannot be split into placement vs cadence
   (finding 6); with it, batched-pass cohorts like this row's price themselves.
3. **Reseal on brief content, not only `brief_rel`.** A mirror rewrite under
   the same `brief_rel` is invisible to the currency key at
   `burst/supervisor.py:579-580` (`studies/git5-mirror-sync-freshness-1210.md`,
   2026-12-10); hash the readable brief so an in-place mirror fixes the row.
4. **Record the real READY sha.** A placeholder `<sha-of-this-commit>`
   (finding 5) makes branch==squash unverifiable; the READY note should carry
   the actual branch head sha it claims.
5. **Report READY->commit queue age separately from commit->LANDED lag.**
   Here 1732 s vs 122 s: pooling them hides lander batching behind a healthy
   2 min lag. Land small READY rows on a short cycle or publish the wave wait.

## Sources

Reference date 2026-12-12. Tool freshness 60 days, method 2 years, per
`tools/study_freshness_check.py` (cited 2026-12-12 in predecessor studies).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | fill5 brief allocation (git7 chain stamps, LANDED sha, leader probe) | 2026-12-12 | row t_261212035151d9a59c brief | tool, fresh | Tier B stamps: BURST 02:24:24Z, mirror 02:53:55Z, READY 03:10:32Z, LANDED 03:41:26Z |
| 2 | Landed subject commit | 2026-12-12 | `7741dbfbd63f99f19b72abc44907ddfac38a9492` | tool, fresh | Tier A commit clock 03:39:24Z, 1 file, row id in subject |
| 3 | `studies/git7-wave25-landing-1212.md` | 2026-12-12 | subject file, READY line :285 | tool, fresh | placeholder READY sha; tier discipline reused |
| 4 | `studies/mirror-absence-cohort-1210.md` | 2026-12-12 | fill24 cohort, filings 2026-12-11 | tool, fresh | 31.6 min cohort scale comparator |
| 5 | `studies/mirror-note-cadence-1210.md` | 2026-12-11 | fill8 mirror leg | tool, fresh | 625-627 s fast-leg comparator |
| 6 | `studies/help-release-outcomes-1210.md` | 2026-12-11 | git5 brief-404 case | tool, fresh | mirror releases pre-READY rows only |
| 7 | `studies/git5-mirror-sync-freshness-1210.md` | 2026-12-10 | brief_rel currency key | tool, fresh | same-path rewrite invisibility |
| 8 | `studies/git25-mirror-lag-lessons-1210b.md` | 2026-12-10 | 654/224/22 min incidents | tool, fresh | placement-vs-cadence split; worst case was placement |
| 9 | `burst/supervisor.py:424-431,579-580,711` BRIEF-FIRST | 2026-12-10 | engine 12-10 incident note in code | tool, fresh | nobrief wait mechanism, no worktree/turn |

## Risks and limits

- All note instants are Tier B (brief-supplied, 2026-12-12); only the commit
  clock (03:39:24Z) and file contents are Tier A in this clone. If a brief
  stamp is wrong, every leg interval moves with it — labelled, never pooled.
- First-try is a Tier B negative (finding 4): a board FIX note not quoted in
  the brief would not be visible here.
- The 02:53 minute coincidence with the fill24 cohort's 2026-12-11 flips is a
  different date/cohort; the two are never merged.
- No claim is made about seat turns spent waiting: `nobrief` proves no
  worktree/agent turn for the wait itself (`burst/supervisor.py:711`), not
  about anything the seat did in parallel on other rows.

## FILES

- studies/git7-mirror-recovery-landed-1212.md (new, this study only)

## CHECK

- Brief: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-mirror-recovery-landed-1212.md` — output recorded in the READY note / row reply (must be >= 5).
- Replay: `git show -s --format='%H %cI %s' 7741dbfbd63f`
- Suite: `python3 -m pytest -q`

## READY line

READY burst/t_261212035151d9a59c <sha-of-this-commit — see row note for the resolving sha after commit>
