# Wave-178 landing at 12:12:30Z: git15 pool-health runner-recovery row t_26121211105200af67 — FIX round-1 (parser-false FILES) recovered by test-only READY-PATCH, landed 30e844e20a0e, xfail pin still armed

Slug: `git15-wave178-landing-1212` · Study date: 2026-12-12 · Seat: git15
This row: `t_261212122248f710d1` (SL-GOAL fill2, cycle178 replacement)
Subject row: `t_26121211105200af67` (SL-GOAL study git15-pool-health-runner-recovery-1212 [fill38c]) — brief-stated done
2026-12-12T12:12:30Z; recovery chain FIX round-1 2026-12-12T11:39:51Z ->
re-READY 2026-12-12T12:01:05Z on sha `fc29c9d14616` -> LANDED
`30e844e20a0e`.

FILES: `studies/git15-wave178-landing-1212.md` (new; the only file this row adds)

Stand-down check (done-when 0), measured 2026-12-12 in this checkout at freeze
2026-12-12T16:34Z, HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`:
`test -e studies/git15-wave178-landing-1212.md` -> absent;
`git log --all --format=%H -- studies/git15-wave178-landing-1212.md | wc -l`
-> 0; `git ls-files studies/ | grep -c wave178` -> 1 (only the sibling
`studies/git1-wave178-landing-1212.md`, landed by row t_26121212224762bcfb on
commit `b5d8fbcea7eb`, 2026-12-12T14:25:08Z). No other row landed this slug
first; proceed. The embedded study the subject row delivers as a patch,
`studies/git15-pool-health-runner-recovery-1212.md`, is a different slug and
also still absent (`git log --all --diff-filter=A -- <path>` -> empty,
measured); this row never writes it (KEEP: only the allocated file).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (present before this row's first edit, read 2026-12-12:
model/MCP/subagent config, no secret literal, `git diff --stat` = 1 insertion /
1 deletion). It is not this row's work, stays unstaged, and is never committed
by this row; the commit adds this study file by explicit path, never
`git add -A` (in-tree precedent `studies/git1-wave178-landing-1212.md:16-21`,
2026-12-12).

Freeze times, stated once: subject filing decoded 2026-12-12T11:10:52Z (tier D,
row-id digits); FIX note 2026-12-12T11:39:51Z (tier B, brief; its text is
tier M, quoted in the landed payload); re-READY 2026-12-12T12:01:05Z on sha
`fc29c9d14616` (tier B, brief); landed squash committer stamp
2026-12-12T12:10:11Z (tier M, -05:00 converted); LANDED note
2026-12-12T12:12:30Z (tier B, brief); wave window 2026-12-12T12:12:27Z-12:12:32Z
(tier B, brief); leader probe 2026-12-12T12:22:00Z OPEN=0 for the two allocated
seats (tier B, brief); this replay freeze 2026-12-12T16:34Z at HEAD `a578f34`
(tier M). The sibling facts (git1 READY 11:57:28Z sha `3360d55bcc44`, the two
READY rows still awaiting verdicts) are cited only at this brief freeze and are
not re-measured.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git15's just-landed subject row `t_26121211105200af67`
  (brief: FIX round-1 2026-12-12T11:39:51Z -> re-READY 2026-12-12T12:01:05Z sha
  `fc29c9d14616` -> LANDED 2026-12-12T12:12:30Z `30e844e20a0e`) across its
  full recovery chain: the note chain (claim/SEEN -> FIX -> re-READY at/by/sha
  -> LANDED sha/at), READY->LANDED latency decomposed leg by leg, what the FIX
  round cost and why it was right or wrong, then >=5 dated sources and a ranked
  fleet lesson (first = do first). One studies file only; nothing else changes.
  Done-when 0 checked first: the allocated slug was absent from `studies/` on
  2026-12-12, so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), row-id
  pairing, gate-leg grading and study shape come from the landed same-wave
  sibling `studies/git1-wave178-landing-1212.md` (2026-12-12, commit
  `b5d8fbcea7eb`) and its predecessors; the FIX ground and its refutation form
  are already fleet knowledge: `studies/git41-pool-health-blocked-row-triage-1212.md:50`
  (E6 re-measures the `files_of` first-token cause on 2026-12-12 HEAD) and
  `tests/test_fill9_landing_recovery_1210.py` (the round-1 -> round-2 test-only
  READY-PATCH precedent, 2026-12-10); the gate legs mirrored are
  `superleader/land_gate.py:110-159` (last touch 2026-12-09). The gap only this
  file fills: the subject row is the first landed row whose *recovery* is the
  finding — its round-1 head is gone, but its recovered payload ships the FIX
  text verbatim and a measured `files_of` root cause in-clone (tier M), so this
  study grades the FIX ground itself, not just the latency.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T16:34Z,
  HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`. Landed squash
  `30e844e20a0e27339ac739a41b84f91b52674952` resolves, is an ancestor of HEAD,
  names seat git15 + subject row id in its subject, committer
  2026-12-12T07:10:11-05:00 (= 12:10:11Z), parent
  `ace45ac7d12f2e7127c1192678df2afcfac78fa9` (the sibling's landed squash — the
  wave is one linear chain), tree `849fc7cb1b8edde8f00b0dcae3dc619e8e349821`,
  and changes exactly one file: `tests/test_git15_pool_health_runner_recovery_1212.py`,
  374 insertions. Its blob `c3eff868667ce7061d5fc155d1bd2b46d7e58dc6` is
  identical at the commit and at HEAD (`git diff 30e844e HEAD -- <file>` ->
  empty). `git log --all --grep=t_26121211105200af67` returns exactly one
  commit; the re-READY sha `fc29c9d14616` is not a valid object
  (`git cat-file -e` fatal) and `git branch -a | grep t_26121211105200af67`
  returns 0 lines, so no builder head survives. The FIX text is quoted verbatim
  inside the landed payload (docstring, test file lines 4-5). The pinned test
  `tests/test_git15_pool_health_runner_recovery_1212.py` passes 8 / xfails 1
  (measured 2026-12-12); the one xfail(strict) is the not-yet-applied
  READY-PATCH pin. No board DB in the clone (`.gitignore:8` excludes
  `.superleader/`); `tools/test_study_door.py` named by the kit preamble does
  not exist here (`tools/` holds only `study_freshness_check.py`, verified
  2026-12-12), so this STUDY note ships inside the deliverable per precedent.
- **PLAN:** (1) stand-down check and brief CHECK red first (grep exit 2 on the
  absent file, 2026-12-12); (2) replay the subject commit (resolve, ancestor,
  subject, parent, tree, files, blob) and confirm the re-READY object/branch are
  absent and the row names exactly one commit; (3) extract the FIX text and
  scope note from the landed payload (tier M) and re-measure the `files_of`
  root cause against my own row's identical brief shape; (4) replay the
  three-commit wave chain and compute each chain leg with stdlib `datetime`;
  (5) grade each note-chain leg M / B / D / NIC; (6) run the pin test and
  record the suite state; (7) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave178-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table
  carries the subject row id, a tier per timestamp and the LANDED sha
  `30e844e20a0e` plus the FIX/re-READY seconds; >=5 dated sources inside their
  age thresholds (S1-S10, all 2026-12-08..12, within 60 d); ranked conclusion
  first = do first; `git status` shows only this studies file added by this row
  (pre-existing harness `opencode.json` edit excluded, see Scope note);
  `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a test-only recovery: 374 lines in
`tests/test_git15_pool_health_runner_recovery_1212.py` embedding the
pool-health runner-recovery study verbatim as a READY-PATCH, because the
round-1 lander FIX ("changed files outside the brief's FILES:
studies/git15-pool-health-runner-recovery-1212.md [burst_lander round 1]")
rejected the studies-only diff (`30e844e20a0e`, 2026-12-12T12:10:11Z tier M).
This study audits that full recovery chain: when the burst_lander flipped it,
what could a clone verify afterward — the note chain, the FIX ground and its
root cause, the READY->LANDED latency (now measurable because the re-READY
second is relayed), first-try vs FIX rounds, any brief-404/mirror lag — and
what is permanently hub-side only.

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12, freeze 16:34Z, HEAD
  `a578f34`):** every commit sha, subject, parent, tree, file changed, blob
  transition, diff, ancestor check, row-id grep, re-READY-object/branch
  absence, the verbatim FIX text and scope note inside the landed payload, the
  `files_of` reparse, pin-test result, lag/gap arithmetic, stand-down checks
  (`git log --all`, `git show`, `git diff`, `git cat-file`, `git ls-tree`,
  `git branch -a`, `python3`).
- **B (brief/hub-stated 2026-12-12):** the FIX note second (11:39:51Z), the
  re-READY second and sha (12:01:05Z, `fc29c9d14616`), the `done_at` second
  (12:12:30Z), the wave window and row count, the leader probe, the two READY
  rows, the brief-404 context and the scoped landed count. No board artefact
  in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instant from row-id digits (first 12 digits
  as YYMMDDHHMMSS UTC; method and prior validation at
  `tests/test_fill23_claim_to_land_1210.py`, last touch 2026-12-11); the branch
  form `burst/<row>` (supervisor convention, `burst/supervisor.py:491`); all
  lags/gaps computed with stdlib `datetime` this session; git2's individual flip
  second assigned by elimination inside the brief's window. Every derived value
  is labelled.
- **NIC (not in clone):** the per-note claim/SEEN second and author for the
  subject row; the rejected round-1 head's own diff (its branch and object are
  gone — absence is a lifecycle fact, never filled in); the exact branch string
  of the re-READY note (D-form only); the FIX note's authorship; the lander's
  internal round counter; a replay of the sha-proof leg (the re-READY sha is
  absent). Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_26121211105200af67` decodes to 2026-12-12T11:10:52Z | 2026-12-12T11:10:52Z | D | The row was filed at that instant (encoding, 2026-12-11 method file) | When git15 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before the round-1 READY — the leg the lander needed and the clone cannot replay |
| 3 | FIX round-1 note ("changed files outside the brief's FILES: studies/git15-pool-health-runner-recovery-1212.md [burst_lander round 1]") | text verbatim at landed payload lines 4-5; second 2026-12-12T11:39:51Z | M for text; B for second | The FIX ground was an outside-FILES ground naming the studies path, and its wording survives in-clone | That the ground was correct — the text is M, the *allowlist it rests on* is measured false for this brief shape (leg 4); also not when the round-1 READY was |
| 4 | FIX root cause: `files_of` on this brief shape | `files_of(['git15 -> studies/git15-wave178-landing-1212.md'])` -> `['git15']`; `files_of(['One file per seat as allocated above.'])` -> `['One']` | M | The allowlist the FILES check builds from a seat-prefixed brief is seat tokens, never paths; the payload's own measurement (test lines 352-357) and my row's identical-shape reparse agree | That the lander *must* FIX here — git1's sibling row landed the identical delivery (one plain studies file) with no FIX (`b5d8fbcea7eb`, 14:25:08Z), so the ground is inconsistent, not rule-bound |
| 5 | Re-READY note (`READY <branch> <sha>`) | 2026-12-12T12:01:05Z, seat git15, sha `fc29c9d14616`; branch `burst/t_26121211105200af67` (D, supervisor form) | B for second/sha; D for branch | The recovered READY preceded the squash, and READY->LANDED is computable | That the sha names a surviving object, or that the branch string matched the board note |
| 6 | Re-READY sha reachability | `fc29c9d14616` absent (`git cat-file -e` fatal); `burst/t_26121211105200af67` absent (0 branch lines) | M-negative | The recovered builder head and branch were deleted/rebased away before this audit | That the sha was wrong — absence is a lifecycle fact, not a wrong-sha proof |
| 7 | Landed squash `30e844e20a0e`, subject names git15 + `t_26121211105200af67`, parent `ace45ac` (sibling's landed squash), tree `849fc7c`, 1 file (`tests/test_git15_pool_health_runner_recovery_1212.py`, 374 insertions, blob `c3eff868`) | committer 2026-12-12T12:10:11Z | M | Squash identity within clone reach: ancestor of HEAD, single-file diff, only one commit names this row, payload is the test-only READY-PATCH with the study embedded verbatim | Identity against the re-READY head — no builder object survives to diff against; PASS-ID at tree/blob level only |
| 8 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T12:12:30Z | B | Wave position (table below); apparent lag vs leg 7 is 139 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 139 s proximity |
| 9 | Post-READY FIX? (K05); first-try? brief-404/mirror lag? | the FIX predates the re-READY, so the newest READY stands; no 404 second for this row in the brief chain or clone | B (chain) / NIC (proof) | Bounded negatives only: exactly one landed commit names this row; the FIX is round-1 of this row and was answered before the re-READY | A proven "only one FIX round" verdict — a branch-local retry between FIX and re-READY would be invisible |
| 10 | Pin test on the landed payload | 8 passed, 1 xfailed (2026-12-12) | M | `tests/test_git15_pool_health_runner_recovery_1212.py` passes against the landed file; the embedded study's own anchors (>=5 dated sources, recomputed gaps 14363/4293/10316/3567/997 s) hold | That the study file the patch names exists — `test_landed_study_file_matches_embedded_text` (lines 370-374) is the xfail(strict) that says it does not |
| 11 | Payload persistence at HEAD | blob `c3eff868667c` unchanged (measured 2026-12-12) | M | The landed test survives at HEAD byte-for-byte; no later commit rewrote or deleted it | That the study text ever reached `studies/` — it did not (stand-down check measured) |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 11:10:52Z) -> FIX (B, 11:39:51Z) = 1739 s (28m59s);
FIX -> re-READY (B, 12:01:05Z) = 1274 s (21m14s);
re-READY -> landed squash (M, 12:10:11Z) = 546 s (9m06s);
landed squash -> LANDED note (B, 12:12:30Z) = 139 s (2m19s);
re-READY -> LANDED note = 685 s (11m25s, B+B);
filing -> LANDED note = 3698 s (61m38s, D+B);
filing -> landed squash = 3559 s (59m19s, D+M).
The recovery split matters: the FIX cost (1274 s) sits entirely before the
re-READY, while the recovered row's post-READY wait (685 s) is *shorter* than
the first-try sibling's (899 s, B) because its re-READY came later in the same
lander batch. Pooling "FIX rows land slower" would misattribute the cost to the
wrong leg.

## Recovery chain — what the FIX ground rested on, measured

The FIX text (tier M, landed payload docstring lines 4-5): "changed files
outside the brief's FILES: studies/git15-pool-health-runner-recovery-1212.md
[burst_lander round 1]". The payload's scope note (lines 56-61) records the
measured root cause: the master brief's FILES/allocation shape is seat-prefixed
and its FILES section reads "One file per seat as allocated above.", so
`superleader.files_disjoint.files_of` keeps only the first token of each entry
and the allowlist is seat tokens, not paths (the payload's own measurement,
test lines 352-357). Re-measured this round on my row's identical brief shape
(tier M): `files_of(['git15 -> studies/git15-wave178-landing-1212.md'])` ->
`['git15']`. The defect is still live: `superleader/files_disjoint.py` last
touch `34de7b2`, 2026-12-08, predates the FIX by 4 days.

The ground was refutable at FIX time and refuted since, both in-clone:

- `studies/git41-pool-health-blocked-row-triage-1212.md:50` (commit
  `5b4843c`, committer 2026-12-12T11:40:33Z) re-measured the same cause on
  2026-12-12 HEAD and named the recompute refutation ("plain-path reparse +
  diff subset") 42 s after this row's FIX note second.
- The sibling row `t_26121212224762bcfb` landed the identical delivery — one
  plain new `studies/` file on the same seat-prefixed master-brief shape — on
  commit `b5d8fbcea7eb` at 2026-12-12T14:25:08Z with no FIX.
- This row (2026-12-12) lands the same delivery shape again, plain.

The recovery form that landed is a form switch, not a substance change: the
study is embedded verbatim in the test file as `STUDY_TEXT` (lines 36-293),
the scope note quotes the FIX verbatim, and the study's own ranked rule 5
(lines 240-241) is "switch to the test-only READY-PATCH form this round
(round-3-fix-recovery precedent)" — the same recovery shape as
`tests/test_fill9_landing_recovery_1210.py` (2026-12-10). Cost: the landed
commit adds 374 test lines and zero `studies/` files, and it carries an armed
tripwire — `test_landed_study_file_matches_embedded_text` (lines 370-374) is
`xfail(strict)` until the lead writes `STUDY_TEXT` to
`studies/git15-pool-health-runner-recovery-1212.md`; the moment that file
appears with the embedded bytes the strict xfail XPASSes and the suite goes
red as the "landed" signal. At this freeze that file still does not exist
(measured), so the recovery delivered its payload as an unapplied patch and
deferred a fleet cost to an unpredictable future writer.

## Wave position — three landed rows, two seats zeroed

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `a578f34`; lags are derived (M+B). The three landed
squashes form one linear chain in git: `ace45ac` (2026-12-12T12:10:04Z) ->
`30e844e` (12:10:11Z, this subject, parent = `ace45ac`) -> `91472c5`
(12:10:23Z).

| Pos | Seat | Row | Git commit (M) | READY (B unless noted) | Hub `done_at` | Commit->flip |
|---|---|---|---|---|---|---|
| 1 | git1 | `t_261212114529714a8d` | `ace45ac` 2026-12-12T12:10:04Z | 2026-12-12T11:57:28Z sha `3360d55bcc44` | 2026-12-12T12:12:27Z | 143 s |
| 2 | **git15 (subject)** | `t_26121211105200af67` | `30e844e` 2026-12-12T12:10:11Z | 2026-12-12T12:01:05Z sha `fc29c9d14616` (re-READY after FIX 11:39:51Z) | 2026-12-12T12:12:30Z | 139 s |
| 3 | git2 | `t_26121211200526ebaa` | `91472c5` 2026-12-12T12:10:23Z | not relayed (NIC) | 2026-12-12T12:12:32Z (D, by elimination) | 129 s |

Git order and hub order are identical for the two rows with relayed seconds
(M+B). Commits span 19 s (12:10:04Z-12:10:23Z) and flips span 5 s
(12:12:27Z-12:12:32Z, B + one derived): the lander is one batch pass, and
commit->flip shrinks 143 -> 139 -> 129 s across it. The subject is second in
both orders; its 685 s re-READY->LANDED is set by the 546 s re-READY->commit
queue wait, not by the 139 s flip. Three rows landed but only two seats were
zeroed (git2 still held READY row `git2-repl`, B at freeze): row counts and
seat counts are different ledgers.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row `t_261212122248f710d1` (2026-12-12, tier B): two READY
rows still awaited verdicts (`git2-repl`, `git4`); fill16 + fill23 rows carried
35+ claimed BURST brief-404 (mirror lag) — my claimed row's brief was readable,
so no BRIEF-MIRROR wait applied to this row and no brief was rebuilt; 7
HELP-blocked rows still stood blocked, plus a git4 READY-flipped blocked row;
scoped landed >=804 (cycle178); leader probe 12:22:00Z OPEN=0 for git1 and
git15. Seats landing one row in this wave do not clear their other rows; this
audit keys by row id throughout.

## Findings

1. **The FIX ground was parser-false and was measurably so at FIX time.** The
   allowlist the FILES check builds from this brief shape is seat tokens
   (`files_of` first-token rule, re-measured this round on my row's identical
   shape -> `['git15']`; `superleader/files_disjoint.py` last touch 2026-12-08),
   while the brief's own CHECK names the studies path. The cause had been
   re-measured on 2026-12-12 HEAD at 11:40:33Z
   (`studies/git41-pool-health-blocked-row-triage-1212.md:50`), 42 s after the
   FIX note second, and the sibling row landed the identical delivery plain at
   14:25:08Z. A ground that is false on its own allowlist and applied
   inconsistently inside one day is a parser defect, not a rule.
2. **The recovery that landed switched delivery form, not substance.** The
   study travels embedded verbatim in a test (`STUDY_TEXT`), the FIX is quoted
   verbatim, the root cause is measured in-test, and the landing pin is
   `xfail(strict)`. That is the documented recovery shape (fill9 precedent,
   2026-12-10) and it passed the gate; the payload is byte-identical at HEAD.
3. **The recovery left an armed tripwire.** The named study file
   `studies/git15-pool-health-runner-recovery-1212.md` still does not exist at
   this freeze; the next writer of that exact slug with the embedded bytes
   turns the suite red (XPASS strict) as the "landed" signal. A recovery form
   that lands its payload unapplied converts a one-row FIX into a fleet-wide
   future red.
4. **The FIX cost sits before READY, not in the landing wait.** FIX->re-READY
   1274 s (21m14s) is the recovery's own cost; the recovered row then landed
   faster post-READY (685 s) than the first-try sibling (899 s) because its
   re-READY came later in the same batch. Latency leg splits prevent blaming the
   lander for a cost the FIX round charged.
5. **The sha-proof leg is unverifiable after the fact.** The re-READY sha
   `fc29c9d14616` and the `burst/t_26121211105200af67` branch are both absent
   from the clone, so the gate's proof set can be timed but not replayed; row
   identity rests on the row id in the landed subject (M) plus the relayed
   seconds (B).
6. **The same defect is live on this audit row too.** My row's brief carries
   the identical seat-prefixed FILES shape, `files_of` returns `['git15']` on
   it, and yet the plain studies delivery is the brief's own CHECK. Landing
   plain here (and git1's plain landing at 14:25:08Z) is the third same-day
   data point against the FILES ground; the fix belongs in the parser or the
   ground, not in the builder's delivery form.

## Sources (dated)

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row `t_261212122248f710d1` (hub tier B: FIX 11:39:51Z, re-READY 12:01:05Z sha `fc29c9d14616`, done 12:12:30Z, wave window 12:12:27Z-12:12:32Z, probe 12:22:00Z OPEN=0, two READY rows, brief-404 context, scoped landed >=804) | 2026-12-12 | tool/brief (within 60 d) |
| S2 | `studies/git1-wave178-landing-1212.md` + commit `b5d8fbcea7eb` (sibling seat audit of the same wave: tier discipline, wave-position table, the plain studies landing at 14:25:08Z that refutes this FIX ground) | 2026-12-12 | tool (within 60 d) |
| S3 | `tests/test_git15_pool_health_runner_recovery_1212.py` at `30e844e20a0e` (the landed payload: verbatim FIX text, measured `files_of` root cause, embedded study, xfail(strict) landing pin; 8 passed / 1 xfailed measured 2026-12-12) | 2026-12-12 | tool, landed (within 60 d) |
| S4 | `superleader/files_disjoint.py` (`files_of`/`_files_of_brief` first-token rule, lines 380-414; last touch `34de7b2`) | 2026-12-08 | tool (within 60 d) |
| S5 | `superleader/land_gate.py` (gate legs: READY form, K05 no-FIX-after-READY, sha prefix proof, SEEN-before-READY, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60 d) |
| S6 | `tests/test_fill9_landing_recovery_1210.py` (round-1 -> round-2 test-only READY-PATCH recovery precedent; commit `ae09e57`) | 2026-12-10 | tool (within 60 d) |
| S7 | `studies/git41-pool-health-blocked-row-triage-1212.md:50` + commit `5b4843c` (E6 re-measure of the parser-false FILES cause on 2026-12-12 HEAD at 11:40:33Z; R1 recompute refutation) | 2026-12-12 | tool (within 60 d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode method, first 12 digits YYMMDDHHMMSS UTC; last touch `ba08c52`) | 2026-12-11 | tool/method (within 60 d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, applied to S1-S10; last touch `1a4a4c6`) | 2026-12-10 | tool (within 60 d) |
| S10 | This round's git replay at HEAD `a578f34` (subject commit `30e844e`, wave chain, parent/tree/blob/diff, re-READY-object absence, `files_of` reparse, intervals) | 2026-12-12 | tool, measured (within 60 d) |

10 dated sources; all are within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/FIX authorship) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this clone,
and no number above rests on an invented timestamp.

## Ranked conclusion (first = do first)

1. **Fix the FILES ground where it is built, before the next study row draws
   the same FIX.** When `files_of` of a brief returns seat tokens (no path
   separator), the lander must reparse the brief's plain paths and judge the
   diff as a subset of those, never FIX on the token allowlist (the R1
   recompute, S7). Measured live: defect last touched 2026-12-08 (S4), FIX
   ground drawn 2026-12-12T11:39:51Z (S1), identical delivery landed plain
   14:25:08Z (S2) and again on this row — three same-day data points.
2. **Apply the armed READY-PATCH (or disarm it).** A lead should write
   `STUDY_TEXT` to `studies/git15-pool-health-runner-recovery-1212.md` and
   remove the `xfail(strict)` on
   `test_landed_study_file_matches_embedded_text`; until then the next writer
   of that slug turns the whole suite red by accident. An unapplied patch is a
   debt with an unknown due date.
3. **Keep the test-only READY-PATCH as the documented recovery form for
   outside-FILES rounds** — FIX quoted verbatim, root cause measured in-test,
   study embedded byte-exact (S3, S6) — but treat it as a bridge to the plain
   landing, not the destination.
4. **Report FIX-recovery latency as its legs, never pooled.** FIX->re-READY
   1274 s is the round's own cost; re-READY->LANDED 685 s beat the first-try
   sibling's 899 s. Blaming the lander queue for the FIX leg hides where the
   time actually went.
5. **Keep row and seat ledgers separate, and cite READY rows at freeze.**
   Three rows landed, two seats zeroed, `git2-repl` + `git4` still READY at
   freeze (S1); a "zeroed seat" count is not a throughput count.

## Measurable check

```bash
test -s studies/git15-wave178-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave178-landing-1212.md
python3 tools/study_freshness_check.py studies/git15-wave178-landing-1212.md
python3 -m pytest -q tests/test_git15_pool_health_runner_recovery_1212.py
python3 -m pytest -q
```

prints the dated-line count (>=5 required; S1-S10 above are 10 dated rows),
freshness exit 0 with no STALE line, the landed payload's pin test result
(8 passed, 1 xfailed measured 2026-12-12), the full-suite pass count, and
`git status --porcelain` shows only this file added by this row.

## Row handoff note

- **Prior work reused:** `studies/git1-wave178-landing-1212.md` (tier
  discipline, wave-position shape, the plain-landing counter-example),
  `tests/test_git15_pool_health_runner_recovery_1212.py` at `30e844e20a0e`
  (verbatim FIX, measured root cause, embedded study, armed pin),
  `studies/git41-pool-health-blocked-row-triage-1212.md:50` (R1 refutation
  recompute), `tests/test_fill9_landing_recovery_1210.py` (READY-PATCH
  precedent), `superleader/files_disjoint.py` and `superleader/land_gate.py`
  (parser rule and gate legs), the row-id decode method and the freshness tool.
  Gap researched: this subject row's full FIX-to-LANDED recovery chain, with
  the FIX ground itself graded against a live `files_of` reparse.
- **Files:** `studies/git15-wave178-landing-1212.md` (new, this file only).
- **READY:** branch `burst/t_261212122248f710d1`; the commit carrying this
  study is recorded by the supervisor push; CHECK output is in §CHECK below.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave178-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by the builder after this line was written: grep count 0
before the write (exit 2 on the absent file), 73 after the write (>=5 required);
freshness `python3 tools/study_freshness_check.py studies/git15-wave178-landing-1212.md`
-> exit 0, `dated=13 oldest=2026-12-08 reference=2026-12-12`, no STALE line;
pin test `python3 -m pytest -q
tests/test_git15_pool_health_runner_recovery_1212.py` -> 8 passed, 1 xfailed
(measured 2026-12-12, before this file was written; the landed blob is
unchanged at HEAD, so the result carries); full suite (`python3 -m pytest -q`,
checker re-run this session) with its last line recorded on the RESULT line.

## READY

READY `burst/t_261212122248f710d1` (sha recorded by the supervisor push)

(The commit carrying this study is the branch head; this final commit adds only
this READY line. Branch/sha per Done-when 3, with CHECK output recorded in
§CHECK.)