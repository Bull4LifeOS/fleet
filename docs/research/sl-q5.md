# SL-RESEARCH r1 Q5 SCOPE: consolidating agent memory without hiding drift or contradiction

Research cutoff: 2026-12-17. Every source below was published or revised from 2026-10-18 through 2026-12-17, inclusive. Products were not run.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q5: how an agent should consolidate memory, re-confirm it, keep contradictions visible, maintain per-agent pages, and measure the result. Deliver one document with at least five primary sources in the stated 60-day window, a visible date, two-line mechanism, source-quoted numbers when available, and one design-v2 implication for each, ending with a three-line “Take first” recommendation.
- **BEST:** Prefer recent primary papers and engineering reports with explicit write-path, verification, or stored-memory measurements over older surveys. Separate evidence preservation from consolidation, ambiguous hypotheses from confirmed facts, and contradicted claims from silently overwritten ones; judge both downstream performance and errors in the stored pages themselves.
- **DATA:** The brief fixes the inclusive source window at 2026-10-18 through 2026-12-17 and forbids paid product runs. The named `engine/current/plan/superleader-design.md` is absent in this checkout, so the mappings below address Q5's named design areas without claiming to describe existing interfaces. The only pre-existing working-tree change is `opencode.json`; it is not part of this row.
- **PLAN:** Open each primary source and verify its visible date, mechanism, and exact measurements; retain sources spanning offline consolidation, belief updates, action-conditioned verification, contradiction evidence, page ownership, false merges, and temporal flattening; derive one bounded design implication per source; independently re-check the sources and diff, run the full test suite, and commit only this document.
- **DONE-10/10:** At least five eligible primary sources each have a working URL, page-supported date, two-line mechanism, exact quoted measurement or an explicit absence, and one-line design-v2 implication; all five Q5 areas are covered; “Take first” names one mechanism and why in three lines; independent checks re-read the diff and a random source sample; `python3 -m pytest -q` passes; only `docs/research/sl-q5.md` is committed by this row.

## Sources

### 1. Anthropic — offline dreaming, source-checked wikis, and single-owner pages

- **URL:** https://www.anthropic.com/research/components-of-agent-memory
- **Date:** 2026-11-06 (the article displays “Published: Nov 6, 2026”).
- **Mechanism:** Offline “dreaming” checks notes against original transcripts, then incrementally creates, corrects, links, merges, and prunes wiki representations while retaining search access to the underlying documents.  
  For contract memory, separate agents stopped overwriting a shared table: each contract received its own page, written by one agent, with terms quoted word for word instead of lossy summaries.
- **Measured:** “As we scaled dreaming from two sessions to 128, performance on the 25 questions grew from 13% to 48% of graded criteria.” With search plus the growing wiki, the aggregate score rose from “54% to 61%,” versus “53%” for search alone. In the contract case, “100% of the criteria could be met, up from 72%”; these are task-specific engineering evaluations, not a general wiki guarantee.
- **Design v2 — per-agent pages and consolidation:** Run consolidation offline as a source-checked candidate edit, give each agent/topic page one writer, preserve verbatim evidence links, and keep transcript search available rather than treating the consolidated page as ground truth.

### 2. AMV-Guard — re-confirm the premises that matter for the pending action

- **URL:** https://arxiv.org/abs/2610.31446
- **Date:** 2026-10-22 (v1; shown at the top of the abstract page and in its submission history).
- **Mechanism:** AMV-Guard extracts the memory premises supporting a candidate action, calibrates the probability that each is wrong, and selects checks by bounded value of information within a sequential stopping policy.  
  The same memory can therefore proceed unchecked for a low-consequence action, require verification for a consequential one, or lead directly to abstention when checking cannot justify the risk.
- **Measured:** “On ToolSandbox, relative to a static policy given the same inputs, it lowers mean verification cost by 33.9% while keeping 100% safe-proceed recall and 0% Gate harmful, and raises Proceed coverage from 38.83% to 44.17%” (abstract). The paper also reports a weaker gate-core transfer to AppWorld, so the full-pipeline figures should not be generalized across domains.
- **Design v2 — re-confirmation:** Before an irreversible action, verify only the action's load-bearing memory premises using consequence-aware proceed/verify/abstain logic, and record verification cost and safe-proceed recall instead of re-confirming every page on a fixed schedule.

### 3. PreCoMem — hypotheses wait for support; contradicted facts decay without losing provenance

- **URL:** https://arxiv.org/html/2610.29467v2#S3.SS3
- **Date:** 2026-11-22 (v2, last revised; the paper header and submission history show this date; v1 was 2026-10-21).
- **Mechanism:** Confidence-weighted FACT/HYPOTHESIS beliefs link to an immutable episodic cache; reliability-adjusted “Effective Surprisal” routes evidence to MAINTAIN, PROFILE, or CORRECT through a two-threshold gate.  
  PROFILE holds ambiguous cues as low-confidence hypotheses until repeated support promotes them, while CORRECT adds the new belief and softly decays the contradicted old belief rather than destructively overwriting either the claim or its source trace.
- **Measured:** On DiMoBench after a preference change, “PreCoMem experiences a transient drop but recovers fastest and stabilizes at 84%, while EverMemOS, TiMem, and O-Mem plateau at 78–80% and Mem0 fails to recover (54%)” (§3.3). Removing PROFILE capped the asymptote at “72% (vs. 84%)”; these results come from the authors' controlled drift benchmark.
- **Design v2 — belief states and contradiction visibility:** Store confirmed and hypothesis claims separately with confidence and immutable source pointers, and surface CORRECT events with old/new evidence side by side instead of silently replacing a page on the first contradictory signal.

### 4. ARISE — consolidate scoped corrections only through a held-out improvement gate

- **URL:** https://arxiv.org/html/2611.23588v1
- **Date:** 2026-11-17 (v1; shown in the paper header and abstract-page submission history).
- **Mechanism:** An offline loop attributes failed tasks to scoped `[WHEN: condition]` corrections, retains them as retrievable micro memory, and consolidates them into a bounded set of macro rules.  
  Append and rewrite candidates compete on a fixed validation set, and a macro update replaces the current rules only when held-out accuracy improves by a margin; inference injects accepted macro rules plus relevant micro corrections.
- **Measured:** Across 14 domains and five models, ARISE-Teacher “gains 10.9 pp over the baseline on SOP-Bench and 5.8 pp on τ²-bench” (abstract). It also “uses 4.0% fewer model calls and 5.2% fewer output tokens at comparable per-task cost (-1.0%)”; the validation gate tests accuracy only, not safety or policy compliance.
- **Design v2 — promotion and measurement:** Keep source corrections beneath each consolidated page rule, but promote a rewrite only after held-out task improvement; report accuracy together with calls, output tokens, and cost so consolidation cannot trade silent regressions for compactness.

### 5. BoRSI — reusable anchors retain applicability boundaries and positive/negative receipts

- **URL:** https://arxiv.org/html/2612.24958v1#S3.SS1
- **Date:** 2026-12-15 (v1; shown in the paper header and abstract-page submission history).
- **Mechanism:** Abstraction consolidates diagnosed episodes into role-based experience anchors with relations, action patterns, applicability boundaries, provenance sets, and promotion status, while episodic evidence remains separately available.  
  An independent verifier resolves application receipts into supporting or contradicting evidence; counterevidence can narrow an anchor's scope, and grounding retrieves bounded positive and negative examples before reusing it.
- **Measured:** The abstract reports “resolving 83.93% of held-out DeepSWE tasks and completing 94.64% of AppWorld computer-use tasks.” Replacing consolidated anchors with chronological episodes reduced AppWorld completion from “94.00%” to “68.00%” in the 50-task ablation, although the authors caution that module ablations do not isolate every internal operation.
- **Design v2 — contradiction visibility:** Give each consolidated rule explicit applicability, supporting and contradicting receipt links, and evidence status; let counterexamples restrict reuse and remain visible on the page rather than deleting the rule or presenting it as universally confirmed.

### 6. False-merge benchmark — inspect stored writes for cross-speaker identity collapse

- **URL:** https://arxiv.org/abs/2612.25673
- **Date:** 2026-12-16 (v1; shown at the top of the abstract page and in its submission history).
- **Mechanism:** A preregistered benchmark builds 120 paired two-speaker histories, expressing the same relations once with speaker-relative wording (“my brother”) and once with an explicit named twin.  
  Under one shared-transcript protocol and fixed reader, it inspects what each memory system actually stored for merges and misfilings, then separately scores answers, exposing write errors that answer-only evaluation can miss.
- **Measured:** “Graphiti does so in 39 of 120 relative histories against 3 of 120 explicit (+30.0 points, 95% interval +21.7 to +39.2)” for merged or misfiled facts; “Cognee's write-error difference is +13.3 points and Mem0's +6.7” (abstract). The explicit twin changes names as well as possessive wording, which the paper identifies as a limitation on attributing the effect to possessives alone.
- **Design v2 — per-agent isolation and measurement:** Namespace ownership on every page claim and add paired two-agent relative-reference tests that audit stored pages for false merges and misfilings, not merely final-answer accuracy.

### 7. LAPSE — consolidation can erase temporal qualifiers and change later action

- **URL:** https://arxiv.org/abs/2609.36457
- **Date:** 2026-11-11 (v2, last revised; the abstract page and submission history show this date; v1 was 2026-09-29, outside the window).
- **Mechanism:** LAPSE pairs user statements that differ only in temporal aspect, then tests whether memory writers flatten progressive statements such as “I am working at Corvida” into simple-present notes that omit a cue of possible staleness.  
  Separate reader tests ask whether stored wording changes judgments and unasked actions, and an exploratory condition compares free-text summaries with notes that retain the user's exact words.
- **Measured:** “Three writer models flattened the progressive statement but kept its simple-present match in 210 of 381 pairs, never the reverse” (abstract). In one planned reader test, GLM-5.2 acted without asking on “64%” of simple-present notes versus “40%” of progressive notes; other readers showed a smaller, reversed, or no gap, so the action effect is model-dependent.
- **Design v2 — evidence preservation and re-confirmation:** Attach the verbatim, timestamped source statement to every consolidated claim, prohibit temporal normalization in the evidence field, and trigger re-confirmation when a time-sensitive summary loses or outlives its qualifier.

## Take first

Build a **verification-gated, per-agent page consolidator**: one owner per page, candidate edits linked to immutable transcript spans, and verbatim temporal evidence preserved beside each summary.  
Keep claims explicitly `confirmed`, `hypothesis`, or `contradicted`, retain supporting and contradicting receipts, and promote consolidated changes only after source checks and held-out evaluation pass.  
This addresses silent drift, false merges, and temporal flattening before adding costlier action-time verification; measure stored-write errors, contradiction resolution, held-out accuracy, and token cost.
