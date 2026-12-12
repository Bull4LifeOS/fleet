# git30 wave35 landing audit: blob-stable at each row's landed path, two legitimate non-study deliveries — READY→LANDED still uncomputable

Slug: `git30-wave35-landing-1212` · Date: 2026-12-12 · Seat: git30 · Row: t_2612120430593333dc
Spawning row (this study): `t_2612120549352223b6` · LANDED sha for the subject row `616c8241301db077c39326edec7a08e3acfe25db` (committer 2026-12-12T05:40:54Z, measured; hub done 2026-12-12T05:44:17Z, brief-supplied)

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source (`tools/study_freshness_check.py`).

## STUDY note (5 parts, FIRST-GO, written before the first content edit on this row)

- ASKS: One new file `studies/git30-wave35-landing-1212.md` auditing
  this seat's just-landed row `t_2612120430593333dc` (done 2026-12-12T05:44:17Z, B):
  full note chain (claim/SEEN → READY at/by/sha → LANDED note sha/at), READY→LANDED
  latency, first-try or FIX-rounds, brief-404/mirror lag if any, then ≥5 dated
  sources and a ranked fleet lesson (first = do first). Verify the LANDED sha
  and its blob myself; do not assume them. Stand-down first if the same file
  landed from another row.
- BEST: Reuse the measured-cohort form of the sibling wave studies: read the
  landing commit and its first-parent chain in this clone with `git show` /
  `git log --first-parent`, keep committer time, hub LANDED time, and the
  row-id-derived clock in separate columns, and mark every hub figure
  brief-supplied (B) where the clone holds no board DB. The subject row's own
  landed carrier `studies/git30-wave32-landing-1212.md` is read as the delivered
  text itself, and that study is this seat's immediate predecessor audit.
- DATA: Measured in this clone 2026-12-12: `git show` for `616c8241301d`
  (committer time, parent, single added file), blob equality of that file at
  landing, at `origin/main`, and at HEAD, path existence and blob stability
  for all 23 allocated cohort paths, first-parent concordance of hub vs
  committer order, and stand-down checks (target slug absent: no file,
  `git log --all` for the path empty, no `wave35` string anywhere in-tree).
  Brief-supplied (B): hub done instants 2026-12-12T05:43:28Z–05:44:26Z
  (23 allocated rows; the brief reports 25 git rows landed in that window)
  and the 05:48:55Z leader probe (OPEN=0 per seat). No board DB in clone
  (`.superleader/` is gitignored): no SEEN/BURST/mirror/READY timestamps
  for this row exist in-tree, so READY→LANDED latency is reported as not
  computable, never proxied silently. Freeze times: hub wave window
  2026-12-12T05:43:28Z–05:44:26Z (B), committer window
  2026-12-12T05:39:23Z–05:41:18Z (measured, 25 commits), leader probe
  2026-12-12T05:48:55Z (B), measurement HEAD `7b37e40f2c6d`
  committer 2026-12-12T05:52:54Z (measured).
- PLAN: (1) stand-down slug check; (2) verify the LANDED sha on main —
  ancestor, parent, files, blob at HEAD vs at landing; (3) rebuild the
  23-row allocated cohort plus the 2 interspersed commits (25 total) in
  both clocks and compare order, lags, and delivery paths; (4) tabulate
  this row's chain with unknowns stated; (5) rank the fleet lesson.
  DONE-10/10 decides.
- DONE-10/10: only `studies/git30-wave35-landing-1212.md` added
  (`git status` shows only that file, harness config edit restored);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` ≥5 on this file;
  ≥5 dated Sources inside threshold (freshness checker exit 0);
  evidence tables carry row ids, shas, and timestamps with freezes stated;
  ranked conclusion with rule 1 = do first; full suite
  `python3 -m pytest -q` green, pass count on the RESULT line;
  READY note (branch/sha + CHECK output) on the row. Note: the FIRST-GO
  door checker `tools/test_study_door.py` named in the kit preamble is
  absent from this clone (only `tools/study_freshness_check.py` exists),
  so the 5-part note is embedded here in the study itself, as in the
  predecessor studies, and no door pass is claimed.

## Question

For git30's landed row `t_2612120430593333dc` (LANDED `616c8241301d`,
committer 2026-12-12T05:40:54Z measured, hub done 2026-12-12T05:44:17Z B):
what does the in-clone evidence actually prove — note chain, READY→LANDED
latency, first-try status, and delivery at the allocated path — and what
is the one fleet check that would have caught a delivery anomaly before
the row flipped?

## Evidence

### E1 — This row's chain: what is measured, what is brief-supplied, what is absent

| Step | Value | Source / clock |
|---|---|---|
| Row id | `t_2612120430593333dc` | brief allocation 2026-12-12 (B); landed carrier header (`studies/git30-wave32-landing-1212.md:3-4`, measured 2026-12-12) |
| Row-id-derived instant | 2026-12-12T04:30:59Z | derived from the id digits (`261212`+`043059`), labelled derived — **not** a SEEN/READY note timestamp |
| SEEN / BURST / mirror notes | not in clone | no board DB in clone (`.gitignore` excludes `.superleader/`); this seat shows no brief-404 in-brief (the Fill16b brief-404 rows in Other-open below are other seats, B) |
| READY at/by | not in clone | carrier study records no READY instant (its READY line is self-declared form); hub READY→LANDED latency therefore **not computable (n=0 publishable)** |
| Landing commit | `616c8241301db077c39326edec7a08e3acfe25db` | measured `git show` 2026-12-12: subject `SL-GOAL study git30-wave32-landing-1212 [fill22] (burst agent git30, row t_2612120430593333dc)` |
| Committer time | 2026-12-12T05:40:54Z | measured (`2026-12-12T00:40:54-05:00`); git-push clock, kept separate |
| Parent | `7c4146401d92` (git29-wave32 landing) | measured `git show`; linear first-parent chain, no merge commit |
| Files in landing commit | `A studies/git30-wave32-landing-1212.md` only (+272) | measured `git show --name-status` / `--numstat`; **direct** delivery at that row's allocated studies path |
| Hub LANDED note | 2026-12-12T05:44:17Z, position 19 of 23 allocated (19 of 23 in allocated committer order; 21 of 25 in the full first-parent block) | brief-supplied (B); committer→hub lag **203s** recomputed this run |
| Squash equivalence | verified, not assumed | commit is an ancestor of `origin/main` and of HEAD; carrier blob at landing `a1d71a7176c12ac20a13f67f2c4a390bf741c72c` == blob at `origin/main` == blob at HEAD (measured 2026-12-12) |
| Proxy clocks (derived, not READY latency) | row-id→committer 4195s; row-id→hub LANDED 4398s | recomputed 2026-12-12 from the derived instant above; never quoted as READY→LANDED |
| First-try? | no in-repo FIX commit; hub state unknown | `git log --all -- studies/git30-wave32-landing-1212.md` = exactly 1 commit (`616c8241301d`); `git log --all --grep=t_2612120430593333dc` = exactly 1. A hub FIX note for this row, if any, is not in this clone, so "first-try on the hub axis" is **unproven**, stated plainly |

Naming note, stated plainly because the clocks already invite confusion:
this brief labels the cohort fill23/wave35, but the subject row's landing
commit in-clone is tagged `[fill22]` and delivers `git30-wave32-landing-1212.md`
(measured, E1). No `wave35` or `fill23` string exists in any git subject
or file in this clone; "wave35" is this fill's cohort label from the brief
(B), not a property of the landed commits. The same one-step-back pattern
holds across the cohort: each allocated row below delivered the file its
own brief allocated (wave31/wave32/wave33 slugs, or a skills edit), and
this study audits that landing.

### E2 — The 23 allocated rows (plus 2 interspersed) in both clocks

Brief (B): the burst_lander landed 25 git rows on 2026-12-12
(05:43:28Z–05:44:26Z), zeroing the 23 seats allocated here; leader probe
05:48:55Z OPEN=0 per seat. In this clone the committer block is 25
first-parent commits, 2026-12-12T05:39:23Z–05:41:18Z (115s): the 23
allocated rows below plus 2 interspersed commits — git4 `1ef064a27f6a`
(git4-wave33 landing, committer position 6, 05:39:45Z) and git9
`5cdc6a264657` (SL-PLAN round 31, committer position 11, 05:40:02Z),
measured 2026-12-12. All 23 allocated LANDED shas exist on `origin/main`
(exactly 1 commit per allocated row id, measured 2026-12-12); first-parent
order of the allocated subset is identical to hub order (23/23 concordant,
recomputed 2026-12-12). Lag (hub − committer, allocated subset):
min 188s, max 245s, median 227s, mean 221.91s (sum 5104s over 23).
The 2 interspersed rows' hub instants are not in this brief's allocation,
so no hub lag is computed for them; the allocated hub span is 58s and the
allocated committer span is 115s, which is exactly the 57s lag fall from
position 1 (245s) to position 23 (188s), with one 1s uptick (234s→235s at
positions 6–7).

| Pos (hub) | Seat | LANDED sha | Hub LANDED 2026-12-12 (B) | Committer UTC (measured) | Lag | Landed path |
|---|---|---|---|---|---|---|
| 1 | git34 | `627154fdc740` | 05:43:28Z | 05:39:23Z | 245s | studies/git34-wave31-landing-1212.md |
| 2 | git18 | `d090a739ef41` | 05:43:32Z | 05:39:27Z | 245s | studies/git18-wave31-landing-1212.md |
| 3 | git32 | `75bc166a8a3b` | 05:43:34Z | 05:39:36Z | 238s | studies/git32-wave32-firstflip-1212.md |
| 4 | git13 | `c4052dd5252f` | 05:43:36Z | 05:39:39Z | 237s | studies/git13-wave32-landing-1212.md |
| 5 | git20 | `de7b06468641` | 05:43:39Z | 05:39:42Z | 237s | studies/git20-wave31-landing-1212.md |
| 6 | git35 | `61db0babaceb` | 05:43:43Z | 05:39:49Z | 234s | studies/git35-wave32-landing-1212.md |
| 7 | git39 | `126f406253da` | 05:43:46Z | 05:39:51Z | 235s | studies/git39-wave32-landing-1212.md |
| 8 | git26 | `f2f0a796eb54` | 05:43:48Z | 05:39:54Z | 234s | studies/git26-wave32-landing-1212.md |
| 9 | git24 | `4f2a28dd10ea` | 05:43:51Z | 05:39:58Z | 233s | studies/git24-wave31-landing-1212.md |
| 10 | git19 | `7f60ab7a9311` | 05:43:56Z | 05:40:06Z | 230s | studies/git19-wave31-landing-1212.md |
| 11 | git31 | `572c534e0e3d` | 05:43:58Z | 05:40:09Z | 229s | studies/git31-wave32-landing-1212.md |
| 12 | git12 | `164373f1a9aa` | 05:44:00Z | 05:40:13Z | 227s | studies/git12-wave32-landing-1212.md |
| 13 | git40 | `dd679f0957ef` | 05:44:03Z | 05:40:18Z | 225s | studies/git40-wave32-landing-1212.md |
| 14 | git3 | `8d7799b25314` | 05:44:06Z | 05:40:22Z | 224s | skills/superleader/references/verification-landing.md |
| 15 | git17 | `e84fd845ea5f` | 05:44:08Z | 05:40:26Z | 222s | studies/git17-wave31-landing-1212.md |
| 16 | git27 | `55a39e84d167` | 05:44:10Z | 05:40:34Z | 216s | studies/git27-wave32-landing-1212.md |
| 17 | git6 | `4f75c7b01818` | 05:44:12Z | 05:40:41Z | 211s | skills/superleader/references/delegation-briefs.md |
| 18 | git29 | `7c4146401d92` | 05:44:15Z | 05:40:49Z | 206s | studies/git29-wave32-landing-1212.md |
| 19 | **git30** | **`616c8241301d`** | **05:44:17Z** | **05:40:54Z** | **203s** | **studies/git30-wave32-landing-1212.md** |
| 20 | git21 | `4bc3a2fbf7d4` | 05:44:19Z | 05:41:01Z | 198s | studies/git21-wave31-landing-1212.md |
| 21 | git22 | `0dc8334c3318` | 05:44:21Z | 05:41:06Z | 195s | studies/git22-wave33-landing-1212.md |
| 22 | git23 | `3f18963fcc3e` | 05:44:24Z | 05:41:12Z | 192s | studies/git23-wave32-lastflip-1212.md |
| 23 | git28 | `e52887505a18` | 05:44:26Z | 05:41:18Z | 188s | studies/git28-wave32-landing-1212.md |

Delivery census over the 23 allocated (measured 2026-12-12): direct
`studies/*.md` additions ×21 (each a single-file `A` at its then-allocated
studies path, wave31/wave32/wave33 in the slug by seat), skills edits ×2
(git3 `M skills/superleader/references/verification-landing.md` +25/−24,
git6 `M skills/superleader/references/delegation-briefs.md` +2/−2),
carrier-only ×0. Every allocated path's blob at HEAD equals its blob at
landing (23/23, measured this run). One timing shape, reported without a
trend claim: lags fall from 245s (positions 1–2) to 188s (position 23)
because the hub span (58s) is narrower than the committer span (115s)
over the same 23 rows — the mirror image of the predecessor wave's lag
rise (S8) — a pacing artefact of the two clocks' spacing, not lander
speed. Git30's 203s sits on the falling tail at position 19.

Other open rows at brief freeze (B, 05:48:55Z probe, OPEN=0 per seat
for the 23 zeroed seats): ~10 READY rows still awaiting verdicts;
Fill16b rows: claimed-stuck BURST brief-404 (mirror lag — wait for
BRIEF-MIRROR, do not rebuild); git15 row: todo re-offered, FIX closed
(main `3adb381`), orchestrator resume pending engine — evidence only;
HELP-blocked 7 still blocked, including the separate blocked rows the
allocation notes on the git13, git21, git28, and git29 seats — blocked
rows are separate from the landed rows audited here. None of those hub
states is in this clone; all are cited B at the 05:48:55Z freeze, not
re-measured.

### E3 — READY→LANDED latency and first-try, stated at their true coverage

- READY→LANDED latency for `t_2612120430593333dc`: **not computable**
  (0 publishable READY instants in clone; E1). The computable clocks are
  committer→hub = 203s (position 19, allocated range 188–245s) and the
  two derived row-id proxies (4195s / 4398s). Quoting any proxy as
  READY latency would manufacture a number the notes do not contain.
- First-try: in-repo evidence is a single landing commit, direct
  single-file delivery, no FIX commit under the row id or the path
  (E1). Hub-axis first-try (no FIX note ever posted) cannot be proven
  from this clone. Both halves are reported; neither is rounded up.
- Brief-404/mirror lag for this seat: no in-clone evidence either way
  (no board DB); the brief names brief-404 only for Fill16b rows (B, E2
  other-open). For this row that state is **unknown**, not "none".

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This study's spawning brief (fill23, git30-wave35): allocation, cohort hub instants, freeze probe | 2026-12-12 | row `t_2612120549352223b6` brief (hub) | Question, E2 hub column (B), freezes |
| S2 | Landed commit for `t_2612120430593333dc`, measured with `git show` | 2026-12-12 | `616c8241301db077c39326edec7a08e3acfe25db` (committer 2026-12-12T05:40:54Z) | E1 chain, parent, files, blob |
| S3 | Landed carrier delivered direct by that commit | 2026-12-12 | `studies/git30-wave32-landing-1212.md` (272 lines; commit `616c8241301d`) | Delivery form, READY form, row-id grep hits |
| S4 | Cohort landing block, first-parent on main, measured with `git log`/`git show` | 2026-12-12 | 25 shas in E2 text/table (committer window 2026-12-12T05:39:23Z–05:41:18Z) | E2 order concordance, lags, delivery census, 2 interspersed |
| S5 | Post-freeze measurement HEAD | 2026-12-12 | `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer 2026-12-12T05:52:54Z) | Freeze statement, blob-at-HEAD checks |
| S6 | Study freshness checker (dating thresholds applied here) | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` | Thresholds, Check discipline |
| S7 | Landing-gate hardening commit (READY/LANDED note discipline) | 2026-12-09 | commit `2bc54545dafc52b8dcfb8b5c059f6798c8f7e28f` (2026-12-09T13:25:52Z), `superleader/land_gate.py` | READY-note form (E1) |
| S8 | Predecessor wave32 audit for this seat (audits the wave29 row; records the lag-rise mirror of E2) | 2026-12-12 | `studies/git30-wave32-landing-1212.md` (272 lines; subject commit `b08d92ba955bb50ad68c370f49a9fa5a3d065618`, committer 2026-12-12T04:24:48Z) | STUDY-note + evidence-table form, predecessor carrier at `616c8241301d` |
| S9 | Evidence SHA discipline study | 2026-12-11 | commit `66d6aa56cb1e7f10a638b08acb47afe58b083e2e` (2026-12-11T02:12:05Z), `studies/evidence-sha-discipline-1210.md` | Three-sha / blob-equality verification form |

Nine dated sources, 2026-12-09 to 2026-12-12, inside the 60-day tool
class at the 2026-12-12 study date. Hub LANDED instants are brief-supplied
(B) in the tables, not in-tree sources; committer times, shas, paths, and
blob equality are measured in this clone on 2026-12-12.

## Findings: ranked fleet lesson (first = do first)

1. **Verify the deliverable at each brief's own FILES path and blob at
   flip time — do this first.** This row passes it (direct `studies/*.md`,
   blob `a1d71a7176c1` identical at landing, `origin/main`, and HEAD;
   23/23 cohort paths exist with stable blobs, E2). But this cohort also
   proves the check must key on the brief's FILES line, never on a
   `studies/*.md` name pattern: git3 and git6 landed legitimate skills
   edits (`M skills/superleader/references/...`, E2 positions 14 and 17),
   which a studies-only pattern check would falsely reject, while a
   pattern check cannot tell a carrier-only flip from a direct delivery
   (S8). One lander-side path-existence + blob-equality check against
   the brief's own FILES line certifies the right artifact either way.
2. **Publish the READY instant with the LANDED note, or latency stays
   uncomputable.** This row: READY→LANDED n=0 publishable (E3); only
   committer→hub (203s) and derived row-id proxies (4195s/4398s) exist,
   on different clocks. One `READY <at>` field in the lander note makes
   latency an evidence table instead of a reconstruction per seat.
3. **Keep the three clocks separate and report the lag distribution.**
   Committer window 115s (25 commits) vs allocated hub window 58s (23
   rows, B); allocated lag 188–245s, median 227s, mean 221.91s. The 57s
   fall across positions is exactly committer-span minus hub-span — a
   pacing artefact, the mirror image of the predecessor wave's lag rise
   (S8) — note it, do not fit a lander-speed story to either direction.
   Pooling either pair of clocks manufactures a rate.
4. **Cross-check hub order against first-parent order at freeze, and
   account for interspersed commits.** Here allocated order agrees
   23/23 (E2), and the brief's "25 landed" reconciles only once the 2
   interspersed first-parent commits (git4-wave33 at committer position
   6, git9 SL-PLAN at position 11) are named. A cheap concordance that
   flags a misattributed sha or mis-ordered note batch instantly, and
   explains a 25-vs-23 count gap without inventing rows.
5. **State first-try and mirror state at their proven coverage, and
   keep blocked rows separate from landed seats.** Single in-repo
   commit + direct delivery proves no in-repo FIX round; it does not
   prove no hub FIX note, and no board DB in clone means this seat's
   brief-404/mirror state is unknown, not "none" (E3). Quote both
   halves or neither. Likewise git13/git21/git28/git29 landed rows here
   (B) while separate HELP-blocked rows on those same seats stayed
   blocked at freeze (B) — a seat landing does not clear its other rows.

**Winner: rule 1 first** — it is the only step that distinguishes this
wave's clean delivery (23/23 allocated paths present with stable blobs,
including the 2 legitimate non-study edits a name-pattern check would
misfire on) from a carrier-only or mis-pathed flip, at flip time, for
the cost of one path/blob check in the lander keyed to the brief's
FILES line.

Honest negatives: SEEN/BURST/mirror/READY instants and any hub FIX state
for `t_2612120430593333dc` are absent from this clone (E1/E3); the
row-id-derived instant is labelled derived wherever used. Hub LANDED
instants are brief-supplied (B) and were cross-checked only for order
and lag consistency against measured committer times (E2), not against
a hub DB; the git15 FIX closure, the ~10 READY verdicts, and the Fill16b
brief-404 mirror state are freeze claims (B) not re-measured here.
Whether any seat's hub note chain contains a FIX round is unknowable
from this clone and is not claimed either way.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave35-landing-1212.md`
  (must be ≥5; output recorded on the row READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave35-landing-1212.md`
  (must exit 0, no STALE line).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only this file added: `git status --short` shows only
  `studies/git30-wave35-landing-1212.md` (harness config edit restored
  before commit, never committed; local gates file kept outside the
  repo at `/tmp/opencode/gates-git30-wave35.md`).

## FILES

studies/git30-wave35-landing-1212.md (new)

## READY line

READY burst/t_2612120549352223b6 — sha is the commit carrying this file,
recorded on the row note with the CHECK and suite outputs above.
