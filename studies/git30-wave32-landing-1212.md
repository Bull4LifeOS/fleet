# git30 wave32 landing audit: direct and blob-stable at the allocated path — READY→LANDED still uncomputable

Slug: `git30-wave32-landing-1212` · Date: 2026-12-12 · Seat: git30 · Row: t_26121203405700a6ce
Spawning row (this study): `t_2612120430593333dc` · LANDED sha for the subject row `b08d92ba955bb50ad68c370f49a9fa5a3d065618` (committer 2026-12-12T04:24:48Z, measured; hub done 2026-12-12T04:27:27Z, brief-supplied)

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source (`tools/study_freshness_check.py`).

## STUDY note (5 parts, FIRST-GO, written before the first content edit on this row)

- ASKS: One new file `studies/git30-wave32-landing-1212.md` auditing
  this seat's just-landed row `t_26121203405700a6ce` (done 2026-12-12T04:27:27Z, B):
  full note chain (claim/SEEN → READY at/by/sha → LANDED note sha/at), READY→LANDED
  latency, first-try or FIX-rounds, brief-404/mirror lag if any, then ≥5 dated
  sources and a ranked fleet lesson (first = do first). Verify the LANDED sha
  and its blob myself; do not assume them. Stand-down first if the same file
  landed from another row.
- BEST: Reuse the measured-cohort form of the sibling wave studies: read the
  landing commit and its first-parent chain in this clone with `git show` /
  `git log --first-parent`, keep committer time, hub LANDED time, and the
  row-id-derived clock in separate columns, and mark every hub figure
  brief-supplied (B) where the clone holds no board DB. The landed carrier
  `studies/git30-wave29-landing-1212.md` is read as the delivered text itself.
- DATA: Measured in this clone 2026-12-12: `git show` for `b08d92ba955b`
  (committer time, parent, single added file), blob equality of that file at
  landing, at `origin/main`, and at HEAD, path existence and blob stability
  for all 22 allocated cohort paths, first-parent concordance of hub vs
  committer order, and stand-down checks (target slug absent: no file,
  `git log --all` for the path empty). Brief-supplied (B): hub done instants
  2026-12-12T04:26:47Z–04:27:41Z (22 allocated rows) and the 04:30:34Z leader
  probe (OPEN=0 per seat). No board DB in clone (`.superleader/` is gitignored):
  no SEEN/BURST/mirror/READY timestamps for this row exist in-tree, so
  READY→LANDED latency is reported as not computable, never proxied silently.
  Freeze times: hub wave window 2026-12-12T04:26:47Z–04:27:41Z (B),
  committer window 2026-12-12T04:24:18Z–04:25:00Z (measured, 25 commits),
  leader probe 2026-12-12T04:30:34Z (B), measurement HEAD `f4ea304727ec`
  committer 2026-12-12T04:53:05Z (measured).
- PLAN: (1) stand-down slug check; (2) verify the LANDED sha on main —
  ancestor, parent, files, blob at HEAD vs at landing; (3) rebuild the
  22-row allocated cohort plus the 3 interspersed commits (25 total) in
  both clocks and compare order, lags, and delivery paths; (4) tabulate
  this row's chain with unknowns stated; (5) rank the fleet lesson.
  DONE-10/10 decides.
- DONE-10/10: only `studies/git30-wave32-landing-1212.md` added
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

For git30's landed row `t_26121203405700a6ce` (LANDED `b08d92ba955b`,
committer 2026-12-12T04:24:48Z measured, hub done 2026-12-12T04:27:27Z B):
what does the in-clone evidence actually prove — note chain, READY→LANDED
latency, first-try status, and delivery at the allocated path — and what
is the one fleet check that would have caught a delivery anomaly before
the row flipped?

## Evidence

### E1 — This row's chain: what is measured, what is brief-supplied, what is absent

| Step | Value | Source / clock |
|---|---|---|
| Row id | `t_26121203405700a6ce` | brief allocation 2026-12-12 (B); landed carrier header (`studies/git30-wave29-landing-1212.md:3-4`, measured 2026-12-12) |
| Row-id-derived instant | 2026-12-12T03:40:57Z | derived from the id digits (`261212`+`034057`), labelled derived — **not** a SEEN/READY note timestamp |
| SEEN / BURST / mirror notes | not in clone | no board DB in clone (`.gitignore` excludes `.superleader/`); this seat shows no brief-404 in-brief (the Fill16 brief-404 rows in Other-open below are other seats, B) |
| READY at/by | not in clone | carrier study records no READY instant (its READY line is self-declared form, line 258); hub READY→LANDED latency therefore **not computable (n=0 publishable)** |
| Landing commit | `b08d92ba955bb50ad68c370f49a9fa5a3d065618` | measured `git show` 2026-12-12: subject `SL-GOAL study git30-wave29-landing-1212 [fill24b] (burst agent git30, row t_26121203405700a6ce)` |
| Committer time | 2026-12-12T04:24:48Z | measured (`2026-12-11T23:24:48-05:00`); git-push clock, kept separate |
| Parent | `90e104939f7c` (git40-wave29 landing) | measured `git show`; linear first-parent chain, no merge commit |
| Files in landing commit | `A studies/git30-wave29-landing-1212.md` only (+259) | measured `git show --name-status` / `--numstat`; **direct** delivery at the allocated studies path |
| Hub LANDED note | 2026-12-12T04:27:27Z, position 15 of 22 allocated (15 of 22 in committer order too) | brief-supplied (B); committer→hub lag **159s** recomputed this run |
| Squash equivalence | verified, not assumed | commit is an ancestor of `origin/main` and of HEAD; carrier blob at landing `b0a52c4614c7715aaf8c61c1d11ef3f1f75e9411` == blob at `origin/main` == blob at HEAD (measured 2026-12-12) |
| Proxy clocks (derived, not READY latency) | row-id→committer 2631s; row-id→hub LANDED 2790s | recomputed 2026-12-12 from the derived instant above; never quoted as READY→LANDED |
| First-try? | no in-repo FIX commit; hub state unknown | `git log --all -- studies/git30-wave29-landing-1212.md` = exactly 1 commit (`b08d92ba955b`); `git log --all --grep=t_26121203405700a6ce` = exactly 1. A hub FIX note for this row, if any, is not in this clone, so "first-try on the hub axis" is **unproven**, stated plainly |

Direct delivery at the allocated path again (E2 census: 22/22): the
predecessor wave29 audit of this seat's previous row recorded its own
earlier carrier-only anomaly followed by direct delivery of the wave27
file (`59dfaf829be3`, S3 predecessor study lines 86-91, 189-194); this
row's carrier, `studies/git30-wave29-landing-1212.md` (259 lines, commit
`b08d92ba955b`), is delivered direct at its allocated path — no
carrier-only gap in this row.

### E2 — The 22 allocated rows (plus 3 interspersed) in both clocks

Brief (B): the burst_lander landed 25 rows on 2026-12-12, zeroing the
22 seats allocated here; hub window for the allocated subset
2026-12-12T04:26:47Z–04:27:41Z (54s). In this clone the committer block
is 25 first-parent commits, 2026-12-12T04:24:18Z–04:25:00Z (42s): the
22 allocated rows below plus 3 interspersed commits inside committer
positions 10–12 — git8 `f3920975ff9d` (SL-PLAN round 30 areas I,
04:24:37Z), git2 `cf2d564018d6` (git2-wave30 landing, 04:24:40Z), and
git9 `ab61862c2769` (SL-PLAN round 30 areas A B, 04:24:41Z), measured
2026-12-12. All 22 allocated LANDED shas exist on `origin/main` (exactly
1 commit per allocated row id, measured 2026-12-12); first-parent order
of the allocated subset is identical to hub order (22/22 concordant,
recomputed 2026-12-12). Lag (hub − committer, allocated subset):
min 149s, max 161s, median 156.5s, mean 155.3s (sum 3417s over 22).
The 3 interspersed rows' hub instants are not in this brief's allocation,
so no hub lag is computed for them; the allocated hub span is 54s and
the allocated committer span is 42s, which is exactly the 12s lag rise
from position 1 (149s) to position 22 (161s).

| Pos (hub) | Seat | LANDED sha | Hub LANDED 2026-12-12 (B) | Committer UTC (measured) | Lag | Landed path |
|---|---|---|---|---|---|---|
| 1 | git32 | `eef03fdcb580` | 04:26:47Z | 04:24:18Z | 149s | studies/git32-wave29-landing-1212.md |
| 2 | git28 | `8e9677b4184f` | 04:26:49Z | 04:24:20Z | 149s | studies/git28-wave29-landing-1212.md |
| 3 | git45 | `54610a3ac622` | 04:26:52Z | 04:24:23Z | 149s | studies/git45-wave28-landing-1212.md |
| 4 | git38 | `43a710ae7098` | 04:26:54Z | 04:24:25Z | 149s | studies/git38-wave29-landing-1212.md |
| 5 | git31 | `10432f788464` | 04:26:57Z | 04:24:27Z | 150s | studies/git31-wave28-landing-1212.md |
| 6 | git39 | `95fc788ee170` | 04:26:59Z | 04:24:28Z | 151s | studies/git39-wave29-landing-1212.md |
| 7 | git13 | `dbef623261f5` | 04:27:01Z | 04:24:30Z | 151s | studies/git13-wave29-landing-1212.md |
| 8 | git43 | `cf96fd002011` | 04:27:03Z | 04:24:31Z | 152s | studies/git43-wave29-landing-1212.md |
| 9 | git49 | `ff3039e403dc` | 04:27:07Z | 04:24:33Z | 154s | studies/git49-wave29-landing-1212.md |
| 10 | git50 | `4890b430ebe5` | 04:27:09Z | 04:24:35Z | 154s | studies/git50-wave29-landing-1212.md |
| 11 | git44 | `fad9ff4e5aef` | 04:27:14Z | 04:24:38Z | 156s | studies/git44-wave28-landing-1212.md |
| 12 | git26 | `cad1420e865e` | 04:27:20Z | 04:24:43Z | 157s | studies/git26-wave29-landing-1212.md |
| 13 | git11 | `9b8a6fe7bcc3` | 04:27:22Z | 04:24:45Z | 157s | studies/git11-wave28-firstflip-1212.md |
| 14 | git40 | `90e104939f7c` | 04:27:25Z | 04:24:46Z | 159s | studies/git40-wave29-landing-1212.md |
| 15 | **git30** | **`b08d92ba955b`** | **04:27:27Z** | **04:24:48Z** | **159s** | **studies/git30-wave29-landing-1212.md** |
| 16 | git27 | `b9cc0787b66a` | 04:27:29Z | 04:24:50Z | 159s | studies/git27-wave29-landing-1212.md |
| 17 | git46 | `e762be171e6b` | 04:27:31Z | 04:24:52Z | 159s | studies/git46-wave29-landing-1212.md |
| 18 | git25 | `f1afd6ccb7ca` | 04:27:33Z | 04:24:53Z | 160s | studies/git25-wave29-landing-1212.md |
| 19 | git35 | `3a34c2609f4d` | 04:27:35Z | 04:24:55Z | 160s | studies/git35-wave29-landing-1212.md |
| 20 | git29 | `3035305c6ebf` | 04:27:37Z | 04:24:56Z | 161s | studies/git29-wave30-landing-1212.md |
| 21 | git12 | `e3556857f259` | 04:27:39Z | 04:24:58Z | 161s | studies/git12-wave28-landing-1212.md |
| 22 | git23 | `8cf267b4dfc5` | 04:27:41Z | 04:25:00Z | 161s | studies/git23-wave29-landing-1212.md |

Delivery census over the 22 allocated (measured 2026-12-12): direct
`studies/*.md` ×22 (each a single-file `A` at its allocated studies path,
wave number in the slug varying by seat's prior cycle), non-study ×0,
carrier-only ×0. Every allocated path's blob at HEAD equals its blob at
landing (22/22, measured this run). One timing shape, reported without
a trend claim: lags rise monotonically-ish from 149s (positions 1–4) to
161s (positions 20–22) because the hub span (54s) is wider than the
committer span (42s) over the same 22 rows — the inverse of the
predecessor wave's tail decline, and equally a pacing artefact of the
two clocks' spacing, not lander speed. Git30's 159s sits in the
161s→159s plateau at positions 14–17.

Other open rows at brief freeze (B, 04:30:34Z probe, OPEN=0 per seat
for the 22 zeroed seats): 11 READY rows still awaiting verdicts;
Fill16 rows: 16 claimed-stuck BURST brief-404 (mirror lag — wait for
BRIEF-MIRROR, do not rebuild); git15 row: WORKFLOW-PATCH proof landed,
FIX closed (fleet main `3adb381`), orchestrator resume pending engine
— evidence only; HELP-blocked 7 still blocked (including separate
blocked rows on the git13/git28/git29 seats above — blocked rows are
separate from the landed rows audited here; git21 is not in this
cohort). None of those hub states is in this clone; all are cited B at
the 04:30:34Z freeze, not re-measured.

### E3 — READY→LANDED latency and first-try, stated at their true coverage

- READY→LANDED latency for `t_26121203405700a6ce`: **not computable**
  (0 publishable READY instants in clone; E1). The computable clocks are
  committer→hub = 159s (position 15, allocated range 149–161s) and the
  two derived row-id proxies (2631s / 2790s). Quoting any proxy as
  READY latency would manufacture a number the notes do not contain.
- First-try: in-repo evidence is a single landing commit, direct
  single-file delivery, no FIX commit under the row id or the path
  (E1). Hub-axis first-try (no FIX note ever posted) cannot be proven
  from this clone. Both halves are reported; neither is rounded up.
- Brief-404/mirror lag for this seat: no in-clone evidence either way
  (no board DB); the brief names brief-404 only for Fill16 rows (B, E2
  other-open). For this row that state is **unknown**, not "none".

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This study's spawning brief (fill22, git30-wave32): allocation, cohort hub instants, freeze probe | 2026-12-12 | row `t_2612120430593333dc` brief (hub) | Question, E2 hub column (B), freezes |
| S2 | Landed commit for `t_26121203405700a6ce`, measured with `git show` | 2026-12-12 | `b08d92ba955bb50ad68c370f49a9fa5a3d065618` (committer 2026-12-12T04:24:48Z) | E1 chain, parent, files, blob |
| S3 | Landed carrier delivered direct by that commit | 2026-12-12 | `studies/git30-wave29-landing-1212.md` (259 lines; commit `b08d92ba955b`) | Delivery form, READY form, row-id grep hits |
| S4 | Cohort landing block, first-parent on main, measured with `git log`/`git show` | 2026-12-12 | 25 shas in E2 text/table (committer window 2026-12-12T04:24:18Z–04:25:00Z) | E2 order concordance, lags, delivery census, 3 interspersed |
| S5 | Post-freeze measurement HEAD | 2026-12-12 | `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer 2026-12-12T04:53:05Z) | Freeze statement, blob-at-HEAD checks |
| S6 | Study freshness checker (dating thresholds applied here) | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` | Thresholds, Check discipline |
| S7 | Landing-gate hardening commit (READY/LANDED note discipline) | 2026-12-09 | commit `2bc54545dafc52b8dcfb8b5c059f6798c8f7e28f` (2026-12-09T13:25:52Z), `superleader/land_gate.py` | READY-note form (E1) |
| S8 | Predecessor wave-landing audits for this seat (wave29, and the wave27 delivery it records) | 2026-12-12 | `studies/git30-wave29-landing-1212.md` (259 lines; subject commit `59dfaf829be3f5672e5d1da3d2b4c15dca09218d`, committer 2026-12-12T03:25:54Z) | STUDY-note + evidence-table form, prior direct/carrier-only contrast |
| S9 | Evidence SHA discipline study | 2026-12-11 | commit `66d6aa56cb1e7f10a638b08acb47afe58b083e2e` (2026-12-11T02:12:05Z), `studies/evidence-sha-discipline-1210.md` | Three-sha / blob-equality verification form |

Nine dated sources, 2026-12-09 to 2026-12-12, inside the 60-day tool
class at the 2026-12-12 study date. Hub LANDED instants are brief-supplied
(B) in the tables, not in-tree sources; committer times, shas, paths, and
blob equality are measured in this clone on 2026-12-12.

## Findings: ranked fleet lesson (first = do first)

1. **Verify the deliverable at its allocated path and blob at flip time —
   do this first.** This row passes it (direct `studies/*.md`, blob
   `b0a52c4614c7` identical at landing, `origin/main`, and HEAD; 22/22
   cohort paths exist with stable blobs, E2), and this same seat failed
   it in an earlier wave (carrier-only, allocated path absent from all
   history, recorded in the predecessor audit S8). The check must key
   on each brief's allocated path, not on "a studies file": this
   cohort's slugs carry wave28/wave29/wave30 names by seat (E2 table),
   so a name-pattern check would misfire where a FILES-line check
   certifies the right artifact. One lander-side path-existence +
   blob-equality check against the brief's own FILES line turns a
   per-seat audit into a flip-time fact.
2. **Publish the READY instant with the LANDED note, or latency stays
   uncomputable.** This row: READY→LANDED n=0 publishable (E3); only
   committer→hub (159s) and derived row-id proxies (2631s/2790s) exist,
   on different clocks. One `READY <at>` field in the lander note makes
   latency an evidence table instead of a reconstruction per seat.
3. **Keep the three clocks separate and report the lag distribution.**
   Committer window 42s (25 commits) vs allocated hub window 54s (22
   rows, B); allocated lag 149–161s, median 156.5s, mean 155.3s. The
   12s rise across positions is exactly hub-span minus committer-span —
   a pacing artefact, the mirror image of the predecessor wave's tail
   decline (S8) — note it, do not fit a lander-speed story to either
   direction. Pooling either pair of clocks manufactures a rate.
4. **Cross-check hub order against first-parent order at freeze, and
   account for interspersed commits.** Here allocated order agrees
   22/22 (E2), and the brief's "25 landed" reconciles only once the 3
   interspersed first-parent commits (git8/git2/git9, committer
   positions 10–12) are named. A cheap concordance that flags a
   misattributed sha or mis-ordered note batch instantly, and explains
   a 25-vs-22 count gap without inventing rows.
5. **State first-try and mirror state at their proven coverage, and
   keep blocked rows separate from landed seats.** Single in-repo
   commit + direct delivery proves no in-repo FIX round; it does not
   prove no hub FIX note, and no board DB in clone means this seat's
   brief-404/mirror state is unknown, not "none" (E3). Quote both
   halves or neither. Likewise git13/git28/git29 landed rows here (B)
   while separate HELP-blocked rows on those same seats stayed blocked
   at freeze (B) — a seat landing does not clear its other rows.

**Winner: rule 1 first** — it is the only step that distinguishes this
wave's clean direct delivery (22/22 allocated paths, stable blobs) from
this seat's earlier carrier-only flip, at flip time, for the cost of
one path/blob check in the lander keyed to the brief's FILES line.

Honest negatives: SEEN/BURST/mirror/READY instants and any hub FIX state
for `t_26121203405700a6ce` are absent from this clone (E1/E3); the
row-id-derived instant is labelled derived wherever used. Hub LANDED
instants are brief-supplied (B) and were cross-checked only for order
and lag consistency against measured committer times (E2), not against
a hub DB; the git15 FIX proof, the 11 READY verdicts, and the Fill16
brief-404 mirror state are freeze claims (B) not re-measured here.
Whether any seat's hub note chain contains a FIX round is unknowable
from this clone and is not claimed either way.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave32-landing-1212.md`
  (must be ≥5; output recorded on the row READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave32-landing-1212.md`
  (must exit 0, no STALE line).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only this file added: `git status --short` shows only
  `studies/git30-wave32-landing-1212.md` (harness config edit restored
  before commit, never committed; local gates file kept outside the
  repo at `/tmp/opencode/gates-git30-wave32.md`).

## FILES

studies/git30-wave32-landing-1212.md (new)

## READY line

READY burst/t_2612120430593333dc — sha is the commit carrying this file,
recorded on the row note with the CHECK and suite outputs above.
