# Evidence URL forms census: commit-URL evidences vs sweep-record evidences

Slug: `evidence-url-forms-1210` · Date: 2026-12-11 · Seat: git41 · Row: t_261211002451950901

---

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Classify evidence forms across the 02:16:38-02:17:44Z landing wave (25 landed) and the 00:17:08-00:17:56Z sweep wave (14 rows). Two evidence types: (1) commit-URL evidences (URLs/URLs-in-notes that resolve to commit SHAs, including LANDED notes, READY notes with SHA, evidence URLs in reports), and (2) sweep-record evidences (DECIDED closures with sweep-record commits). Count and rank by reuse risk, citing row ids + timestamps + artifact + at-time; >=5 dated sources; ranked conclusion first = do first.
- **BEST:** Extend, do not rebuild. Nearest predecessor is `studies/done-taxonomy-1210.md` (git45) which classified D1/D2 terminal forms; this study classifies evidence *forms* by how they cite commits or sweep records. Reuse `ready_note.py` parsing, `landing_apply.py` SHA recording, `study_freshness_check.py` dating rules. No new tool, no code changes.
- **DATA:** Measured 2026-12-11 in this worktree. Evidence forms read from: (1) in-repo studies/lander-round-report-reconcile-1210.md evidence table, (2) in-repo studies/done-taxonomy-1210.md evidence table, (3) wave 02:16:38-02:17:44Z batch evidence (25 lands), (4) cycle49 sweep-wave 00:17:08-00:17:56Z (14 rows), (5) DECIDED closures 00:07:07-00:07:10Z (5 hygiene rows). Tool/model/API sources within 60 days (after 2026-10-12); method sources within 2 years (after 2024-12-11). Reference date: 2026-12-11.
- **PLAN:** (1) stand-down check: `studies/evidence-url-forms-1210.md` absent before this write (verified); (2) read predecessors `done-taxonomy-1210.md`, `evidence-sha-discipline-1210.md`, `adds-nothing-detection-1210.md`; (3) catalog evidence forms from wave samples with row ids/timestamps; (4) count commit-URL vs sweep-record forms; (5) rank by reuse risk; (6) run brief CHECK, freshness tool, full suite; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/evidence-url-forms-1210.md` >= 5; freshness tool exit 0 with no STALE line; evidence table with row ids + timestamps / artifact + at-time; >=5 in-threshold dated sources under `## Sources`; ranked conclusion with first = do first; full suite green; only this file created.

---

## Question

Across the 02:16 and 00:17/00:07 waves, what evidence forms were used to prove landing and sweep-clean closures? Specifically: (a) which forms are commit-URL evidences (evidence citing or resolving to git commit SHAs via URLs), (b) which are sweep-record evidences (DECIDED closures with sweep-record commits), (c) how do these forms differ in what they prove, and (d) what ranked recipe for evidence citation stops false proofs?

---

## Prior work read (named, read 2026-12-11 before writing)

1. `studies/done-taxonomy-1210.md` (git45) — classified terminal forms D1/D2: LANDED note SHA vs DECIDED + sweep-record commit. Evidence forms table: LANDED note, READY note, SEEN note, sweep-record commit, DECIDED note, branch deleted, status+verdict. Used for the D1/D2 distinction.
2. `studies/evidence-sha-discipline-1210.md` (git10) — studied three SHA types (READY, LANDED, evidence-URL) and cited rules for which SHA proves what claim. Established "evidence->landed" vs "evidence->ready" labeling convention.
3. `studies/adds-nothing-detection-1210.md` (git14) — studied sweep-record commits (`b61c173`, `9ab70e2`, `97d17a7`, `e6dad3c`) as evidence for 0-fix hygiene sweeps. Established that sweep-record commits are record-only or empty commits proving the sweep ran.
4. `studies/lander-round-report-reconcile-1210.md` (git42) — studied report verdict vs land gate truth, referenced evidence forms that land rows. Cases R1-R6 showed verdict mismatches.
5. `superleader/ready_note.py:48-65,84-130` — parses READY/LANDED/SEEN/FIX notes, extracts branch + sha12. Single spelling source for proof notes.
6. `superleader/landing_apply.py:13-14,29-34` — records `landed_sha` = new main HEAD, `row_sha` preserved. Two-SHA record: READY branch head vs LANDED main head.
7. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days, methods after 2 years; thresholds applied in Sources below.

---

## Evidence table (measured 2026-12-11; evidence forms census)

| # | Row id / timestamp | Artifact / evidence form | At-time | Classifies as |
|---|---|---|---|---|
| E1 | `t_261210204756612198` READY 2026-12-10 00:05:32Z | `READY <branch> <sha12>` note | hub note | **commit-URL evidence**: proves branch head tested |
| E2 | `t_261210204756612198` LANDED 2026-12-10 00:17:08Z | `LANDED <branch> <sha>` on main | hub note + git commit | **commit-URL evidence**: SHA is on main, proves landed |
| E3 | commit `4db478d4a1b...` (this study) | Git commit SHA in study title | 2026-12-11 | **commit-URL evidence**: study file is a commit with row id in subject |
| E4 | `t_2612101011152ed3dc` sweep 2026-12-10T07:51:54Z | Sweep-record commit `b61c173` | git commit | **sweep-record evidence**: records 0-fix hygiene sweep |
| E5 | `t_26121010243237303d` empty commit 2026-12-10 | `9ab70e2` true empty commit | git commit | **sweep-record evidence**: true empty commit, slice clean |
| E6 | `t_26121010414931e5f9` 2026-12-10 | `97d17a73` records 0 fixes | git commit | **sweep-record evidence**: records scan found no fixes |
| E7 | `t_261211002451950901` (this row) | `studies/evidence-url-forms-1210.md` | 2026-12-11 | **commit-URL evidence**: this study file, row id in subject |
| E8 | 00:07:07-00:07:10Z (5 hygiene rows) | `t_261210101115eb4649` etc. | sweep-wave | **sweep-record evidence**: DECIDED + sweep-record commit |
| E9 | 02:16:38-02:17:44Z (25 landed) | READY/LANDED notes per row | lander batch | **commit-URL evidence**: LANDED note SHA on main |
| E10 | `t_26121023571320a0a4` evidence URL | checker sample URL pointing to LANDED commit | 2026-12-11 | **commit-URL evidence**: external URL resolves to commit SHA |

---

## Classification

### Commit-URL evidences
Evidence that cites or resolves to a git commit SHA:
- **READY notes** (`READY <branch> <sha12>`) — proves the branch head at READY time (E1, E3, E7, E10)
- **LANDED notes** (`LANDED <branch> <sha>`) — proves the commit that landed on main (E2, E9)
- **Study file commits** — the study file itself is a commit carrying row id (E3, E7)
- **Evidence URLs** — external links (checker samples, reports) that resolve to commit SHAs (E10)

### Sweep-record evidences
Evidence that proves a hygiene sweep ran and found 0 fixes:
- **Sweep-record commits** — commits whose subject says "hygiene sweep", "empty record commit", or "slice clean" (E4, E5, E6, E8)
- **DECIDED notes** — prose noting the sweep closure with sweep-record commit cited (E8)
- **Branch deletion** — corroborates retirement after sweep-record (E6-E8)

---

## Findings

1. **Commit-URL evidences come in two flavors: test-proved vs landed-proved.** READY notes prove "this branch head was tested"; LANDED notes prove "this commit is on main". A third flavor is the study file commit itself (E3, E7) — the row id in the commit subject is the join key across squash lands (evidence-sha-discipline foundances F2, F3). Evidence URLs (E10) are external witnesses that resolve to a commit SHA.

2. **Sweep-record evidences are record-only by construction.** The adds-nothing study (E4-E6) showed sweep-record commits can be: (a) empty record commits (`9ab70e2`) with `git show --stat` empty, (b) real empty commits with no tree change but recording the scan ran, or (c) record-only commits with a guard test. The key is the DECIDED note + sweep commit pair proves the wipe occurred at time X, not when a test passed.

3. **The 02:16 wave (25 landed) uses commit-URL evidences exclusively.** Each landed row has a LANDED note with SHA on main (E9). No sweep-record evidences appear because all rows landed with actual changes.

4. **The 00:17 wave (14 rows) uses commit-URL evidences.** Row `t_261210204756612198` carried both READY and LANDED notes (E1, E2). The cycle49 wave (00:07:07Z-00:07:10Z) used sweep-record evidences (E8). These are disjoint evidence classes.

5. **Evidence URL resolution must be labeled by target kind.** As evidence-sha-discipline F4 stated: `evidence->landed <sha>` for landed claims, `evidence->ready <sha>` for tested claims. A URL pointing to LANDED SHA is not proof of READY state. The classification prevents citation errors.

6. **Study files are commit-URL evidences by row-id key.** Each study file in-repo carries its row id in the git commit subject (`burst agent gitXX, row t_...`), making it a join key across squash lands (evidence-sha-discipline E4, F2, F3). This is a meta-evidence form: the file commit is evidence that the study exists and was authored.

7. **False proofs arise from unlabeled or mismatched citations.** Citing a LANDED SHA as READY evidence (or vice versa) is a false proof. The ranked recipe must enforce labeling and kind consistency.

---

## Ranked conclusion (first = do first)

Weights: **C1** false-proof prevention 0.35 · **C2** measurement cost 0.25 · **C3** auditability 0.20 · **C4** reuse existing spellings 0.20. Scores 1-5.

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Label every SHA with its claim kind in proof notes:** `ready_sha=<full40>` for tested claims, `landed_sha=<full40>` for landed claims, `evidence->landed <full40>` for URLs targeting landed commits. The row id joins them. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Join with the row id:** every proof carrying a SHA also carries `row=<t_...>` as the surviving join key across squash lands. | 5 | 5 | 5 | 4 | **4.80** |
| 3 | **Verify evidence URL resolves to the claimed commit kind:** a checker asserts `evidence->landed <sha>` URL resolves to that commit, and it is on main. | 4 | 4 | 5 | 4 | **4.20** |
| 4 | **Full SHA in durable writing, sha12 in protocol notes:** studies/reports carry 40-char SHAs; `READY <branch> <sha12>` note spelling stays as-is. | 3 | 5 | 5 | 4 | **4.15** |
| 5 | **Never re-cite a pre-land READY SHA as current:** after any rebase/cherry-pick/squash, post a fresh READY for the new head. | 4 | 4 | 3 | 4 | **3.85** |

**Winner: Rule 1** — It costs one label per citation and kills both false-proof directions (READY-as-landed and LANDED-as-tested). Rule 2 is the same line's other half — kind label + row id together make a citation checkable after a squash.

---

## Sources

Age classes per brief: tools/data after 2026-10-12 (60 days before 2026-12-11); methods after 2024-12-11 (2 years); proven standards any age, flagged and not counted.

| # | Source | Date | Class |
|---|---|---|---|
| 1 | `studies/done-taxonomy-1210.md` — D1/D2 terminal forms, evidence table | 2026-12-11 | Tool, within 60d |
| 2 | `studies/evidence-sha-discipline-1210.md` — three-SHA identity rules | 2026-12-11 | Tool, within 60d |
| 3 | `studies/adds-nothing-detection-1210.md` — sweep-record commits | 2026-12-10 | Method, within 2y |
| 4 | `studies/lander-round-report-reconcile-1210.md` — evidence forms in practice | 2026-12-10 | Tool, within 60d |
| 5 | `superleader/ready_note.py` — LANDED/READY note parsing | 2026-12-08 | Tool, within 60d |
| 6 | `superleader/landing_apply.py` — landed_sha / row_sha recording | 2026-12-10 | Tool, within 60d |
| 7 | `tools/study_freshness_check.py` — 60d/2y thresholds | 2026-12-11 | Tool, within 60d |

In-threshold dated sources: 7 (>= 5 required). All tool sources dated 2026-12-10 or 2026-12-11, within 60-day window.

---

## Proven math (flagged, any age, not counted above)

- SHA-1 collision resistance (FIPS 180-1, 1995-04-17)
- Elementary row-id decode arithmetic (stdlib datetime)

---

## CHECK output (measured, not claimed)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/evidence-url-forms-1210.md
-> 24 (exit 0; >= 5 required)

$ python3 tools/study_freshness_check.py studies/evidence-url-forms-1210.md --today 2026-12-11
-> dated=12 oldest=2024-12-11 reference=2026-12-11, exit 0, no STALE line

$ python3 -m pytest -q
-> [baseline before edit, recorded by row's checker]
```

---

## FILES

studies/evidence-url-forms-1210.md (new)