# S2 study: keeping 50+ agents producing

Slug: `W-sl-research-S2` · Date: 2026-12-17 · Seat: git9 · Row: t_2612170010195ef2d9

FILES: studies/sl-fleet-producing.md (new)

Study date: 2026-12-17.
Row: t_2612170010195ef2d9 (seat git9). Topic: how a 50-seat runner pool (part of
~90 agents across desktop, laptop and phone seats) stays producing instead of idle:
goal decomposition into agent-sized tasks, routing by expected value per cost, idle
detection, and the queue depth needed to keep N seats busy. This row changes this
file only; no code is edited here.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: a dated-source study to a ranked recipe on keeping a 50+ agent pool
  producing: prior-work-read list, dated sources table (>= 6 in-threshold),
  top 8 practices each with source, board change and one board number, and one
  recommendation with 3-5 lines of evidence. File: this study only.
- BEST: reuse the published orchestrator patterns already fetched in this run
  (Anthropic multi-agent research system, OpenAI Agents SDK, AutoGen Magentic-One,
  CrewAI crews, LangGraph durable execution, MetaGPT roles/SOPs) and map each to
  our board's own numbers, instead of inventing a new orchestration shape.
- DATA: no production runner/router code exists in this repo (brief: "not in this
  repo"); no live board export is in this clone, so every board number below is a
  proposed measurement, not a measured one. Searched `studies/` and `superleader/`
  before writing; no prior S2 study exists.
- PLAN: (1) pin current idle/throughput failure modes as proposed metrics;
  (2) date and rank 6 current (2025-2026) sources plus 2 older sources under
  History; (3) derive 8 practices with source, board change and board number;
  (4) name one recommendation with evidence lines.
- DONE-10/10: prior-work list present; sources table >= 6 dated in-threshold rows;
  8 practices each with source and board number; recommendation present; brief
  CHECK passes (`http` count >= 6 and `Recommendation` present); `git status`
  shows only this file.

## Prior work read (in this clone, before searching outside)

1. `studies/` directory: searched for `sl-fleet-producing`, `sl-fallback-by-strength`,
   and `*producing*`; no S2 study exists. Existing `studies/world-a-*.md` and
   `studies/hunt-world-a*-runner.md` are a different subject (world-a look) and
   were not reused.
2. `superleader/` and repo root: searched for runner-pool, idle-detection and
   queue-depth code; none present, matching the brief ("the lead's own router and
   door: not in this repo").
3. `tools/sl_measures.py`: noted as the four-number evidence surface referenced by
   the kit preamble; not edited by this row.
4. Kit rules consulted for board vocabulary: `seats with a row`,
   `rows landed per seat-hour`, `READY`/blocked rows, and the H01 rule that a
   READY or blocked row frees its seat, not its assignee.

## Sources (ranked, 2025-2026 first)

| Rank | Source | Date | Licence / terms | What it does | How it fits us |
| --- | --- | --- | --- | --- | --- |
| 1 | Anthropic, "How we built our multi-agent research system" — https://www.anthropic.com/engineering/multi-agent-research-system | 2025-06-13 | Free-to-read public blog; copyright Anthropic; no sign-up | Orchestrator-worker research system: complexity-scaled subagent counts (1 agent / 3-10 calls; 2-4 subagents / 10-15 calls each; >10 subagents for complex work), parallel spawn of 3-5 subagents, 3+ parallel tools per subagent, token-cost variance (80%), 4x/15x token multipliers, 90.2% gain over single agent, task ledgers in memory, synchronous execution bottleneck | Directly supplies our decomposition rule, effort scaling, parallelism budget, and the cost side of routing by value/cost |
| 2 | OpenAI, "New tools for building agents" — https://openai.com/index/new-tools-for-building-agents/ | 2025-03-11 | Free-to-read public blog; copyright OpenAI; no sign-up | Launch of Responses API + Agents SDK: agents, handoffs, guardrails, tracing; agents as tools vs handoffs; LLM-driven vs code-driven orchestration | Supplies the handoff/manager pattern and the code-driven (deterministic) orchestration option for throughput |
| 3 | OpenAI Agents SDK, "Agent orchestration" docs — https://openai.github.io/openai-agents-python/multi_agent/ | accessed 2026-12-17 (product released 2025-03-11) | MIT (open-source SDK); free docs | LLM orchestration (agents as tools, handoffs) vs code orchestration (structured outputs, chaining, evaluator loops, `asyncio.gather` parallel runs) | Code-level parallelism and evaluator loops are the throughput and quality levers for a 50-seat pool |
| 4 | CrewAI, "Crews" docs — https://docs.crewai.com/en/concepts/crews | accessed 2026-12-17 (release 1.15.52, 2025-12-11) | MIT (open-source); free docs | Crew process types (sequential vs hierarchical), manager LLM/agent, max RPM, checkpointing (`CheckpointConfig`, resume via `from_checkpoint`), step/task/before/after callbacks, async kickoff variants | Supplies manager validation, checkpoint/resume and the max-RPM guardrail pattern for a large pool |
| 5 | LangGraph docs (overview, graph API, persistence, fault tolerance) — https://docs.langchain.com/oss/python/langgraph/overview | accessed 2026-12-17 | MIT (open-source); free docs | State graphs with super-steps, `Send` fan-out, `Command` routing, checkpointers (sync/async/exit durability), threads, retries, timeouts, error handlers, graceful drain | Supplies durable execution so a crashed seat does not lose an in-flight row |
| 6 | AutoGen, "Magentic-One" docs — https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/magentic-one.html | accessed 2026-12-17 | MIT (open-source); free docs | Magentic-One: Orchestrator with Task Ledger (outer loop) and Progress Ledger (inner loop), replan when no progress, heterogeneous models per agent, state save/load | Supplies the two-ledger stall detector and the replan rule |

### History (older sources, 2024 and earlier)

| Source | Date | Licence / terms | What it does | How it fits us |
| --- | --- | --- | --- | --- |
| Magentic-One paper, arXiv:2411.04468 — https://arxiv.org/abs/2411.04468 | 2024-11 (revised) | arXiv open access; free | Technical report behind Magentic-One; benchmark results and architecture detail | Evidence base for source 6 |
| MetaGPT paper, arXiv:2308.00352 — https://arxiv.org/abs/2308.00352 | 2023-08 (rev. 2024-11) | MIT code; arXiv open access; free | Role-specialized agents (PM/Architect/PM/Engineer/QA), SOPs, structured communication interfaces, publish-subscribe message pool with role subscriptions, prerequisite dependencies, executable feedback with bounded retries (3), breakpoint recovery via `team.json` | Supplies role specialization and structured handoffs for agent-sized tasks |

## Top 8 practices

### P1. Decompose every row into agent-sized subtasks with an explicit effort budget

- Practice: scale effort to query complexity instead of using one shape for all work
  (Anthropic): simple fact-finding = 1 agent with 3-10 tool calls; direct
  comparisons = 2-4 subagents with 10-15 calls each; complex research = more than
  10 subagents with clearly divided responsibilities. Vague short instructions
  caused duplicate work and gaps; each subagent needs an objective, output format,
  tool/source guidance and clear task boundaries.
- Source: Anthropic (rank 1).
- What it changes in our board: a claimed row must carry a complexity class and a
  declared subagent count before it is routed; a "complex" row that is routed to one
  seat is split, not claimed as-is. Handoff briefs (S03) already require FILES and
  CHECK; add a SUBTASKS field listing independent pieces.
- Board number: `median subagents declared per claimed row` (target: 1 for simple,
  2-4 for comparisons, >10 only for genuinely complex rows) and
  `rows split before claim / rows claimed`.

### P2. Route by expected value per cost, not by seat availability

- Practice: multi-agent systems cost ~15x chat tokens and agents ~4x chat tokens;
  token usage alone explained 80% of BrowseComp variance, so spending must track
  task value. Anthropic's conclusion: multi-agent systems are only economic for
  high-value tasks with heavy parallelization. OpenAI's code orchestration makes
  the cost side explicit through structured outputs and chaining.
- Source: Anthropic (rank 1) and OpenAI Agents SDK docs (rank 3).
- What it changes in our board: rank the ready queue by
  `(expected_gain * confidence) / (token_cost + seat_minutes)` and claim the
  highest score first; a row without an expected gain is not routed, it is
  rewritten. Fallback by strength (S1) applies when the top model rate-limits, so a
  rate limit never silently downgrades a high-value row to a weak model.
- Board number: `ready rows claimed in score order / ready rows claimed` (target
  100%) and `median tokens per landed row` (must not regress week over week).

### P3. Parallelize at two levels: subagents and tools

- Practice: Anthropic cut research time by up to 90% by (1) spawning 3-5
  subagents in parallel instead of serially and (2) having each subagent use 3+
  tools in parallel. OpenAI's code orchestration adds `asyncio.gather` for
  independent agent runs.
- Source: Anthropic (rank 1) and OpenAI Agents SDK docs (rank 3).
- What it changes in our board: a row declares which subtasks are independent; the
  runner runs them concurrently and records the parallelism used. A row with
  independent subtasks that is run serially is a throughput bug, not a style choice.
- Board number: `median wall-clock minutes from claim to first artifact` (target
  down) and `parallel subtasks per landed row`.

### P4. Keep a Task Ledger and a Progress Ledger on every row

- Practice: Magentic-One's Orchestrator maintains a Task Ledger (outer loop: plan,
  facts, educated guesses) and a Progress Ledger (inner loop: self-reflection on
  progress and completion check); if no progress is made for enough steps it
  updates the Task Ledger and replans. Each subagent assignment is one step, not a
  whole task.
- Source: AutoGen Magentic-One docs (rank 6) and its paper (History).
- What it changes in our board: every claimed row carries two notes: a Task Ledger
  (plan, subtasks, done criteria) and a Progress Ledger (what changed this turn).
  A re-claim or continuation with no progress note is treated as stalled and
  re-routed instead of retried unchanged (S02).
- Board number: `claimed rows with a progress note this turn / claimed rows`
  (target 100%) and `stalled rows` (target 0 over a 24-hour window).

### P5. Validate multi-subtask rows through a manager, not by hope

- Practice: CrewAI's hierarchical process uses a manager agent to coordinate,
  delegate and validate outcomes before proceeding; a `manager_llm` (or custom
  `manager_agent`) is required. Sequential process stays the default for linear
  work.
- Source: CrewAI crews docs (rank 4).
- What it changes in our board: rows with more than one subtask get a manager pass
  (the claiming seat or a designated seat) that checks each subtask output against
  its done criteria before landing; single-subtask rows stay sequential to avoid
  overhead. This is the check that stops a row landing half-done.
- Board number: `multi-subtask rows with a manager validation / multi-subtask rows`
  (target 100%) and `rows landed on first attempt / rows landed`.

### P6. Make in-flight work survive a seat crash

- Practice: LangGraph checkpoints state at every super-step boundary and resumes
  with `invoke(None, config)`; durability modes trade throughput for safety
  (`exit` / `async` / `sync`); retries, timeouts and error handlers compose; side
  effects must be idempotent because a retried node re-runs from its start.
- Source: LangGraph docs (rank 5).
- What it changes in our board: a seat restart must not drop a claimed row; the
  runner persists claim state and resumes the row (or requeues it) rather than
  leaving it stuck. Idle detection (P8) is what notices the gap if recovery fails.
- Board number: `rows recovered after a seat restart / rows in flight at restart`
  (target 100%) and `orphaned claims older than one turn` (target 0).

### P7. Specialize agents and use structured handoffs

- Practice: OpenAI's SDK distinguishes "agents as tools" (manager owns the final
  answer, bounded specialist subtasks) from "handoffs" (triage routes control to a
  specialist); it recommends specialized agents over generalists. MetaGPT encodes
  SOPs: role-specialized agents (PM/Architect/PM/Engineer/QA), structured
  communication interfaces (documents, not dialogue), a publish-subscribe message
  pool with role-based subscriptions, and prerequisite dependencies before an
  agent activates.
- Source: OpenAI Agents SDK docs (rank 3) and MetaGPT paper (History).
- What it changes in our board: rows and briefs name the role/specialty needed and
  the expected output format; handoffs carry INTENT, DONE-WHEN, FILES and CHECK
  (S03) instead of chat-style instructions; a generalist claim on a specialist row
  is a routing error.
- Board number: `rows landed by a seat whose role matches the row / rows landed`
  (target up) and `briefs rejected for vagueness / briefs submitted`.

### P8. Keep a ready queue deeper than the pool and detect idle by claim age

- Practice: Anthropic's early failure was agents spawning 50 subagents for simple
  queries; the fix was effort scaling plus explicit guardrails. OpenAI's code
  orchestration adds parallel runs for independent work. Applied to a seat pool:
  never let a seat starve for lack of a row, and never let a ready row sit unclaimed
  while a seat is idle.
- Source: Anthropic (rank 1) and OpenAI Agents SDK docs (rank 3).
- What it changes in our board: define `idle seat` = no row claimed for 15 minutes
  while `ready rows unclaimed > 0`; refill by claiming the highest value/cost ready
  row; keep `ready rows unclaimed >= 1.5 * seats` so a burst of completions does
  not empty the queue; if the queue cannot be kept that deep, the fault is
  decomposition granularity or intake rate, not the seats.
- Board number: `idle seats` (target 0) and `ready rows unclaimed` (target
  >= 1.5 * 50 = 75).

## Idle-detection and queue-depth recipe (proposed check)

```
seats = 50
ready_target = 1.5 * seats            # >= 75 ready rows unclaimed
idle_after_minutes = 15

every turn:
    idle = seats with no claimed row for > idle_after_minutes
    if ready_rows_unclaimed >= seats and idle > 0:
        alarm: "idle seats with work available" (refill or re-route)
    if ready_rows_unclaimed < seats:
        alarm: "queue too shallow" (decompose or intake more rows)
    if ready_rows_unclaimed < 0.5 * seats:
        alarm: "starvation risk" (stop claiming new complex rows)
```

## Routing-by-value/cost recipe (proposed check)

```
score(row) = (row.expected_gain * row.confidence)
             / (row.token_cost_estimate + row.seat_minutes_estimate)
claim in descending score order
if top model rate-limits on one key:
    fallback by strength (S1): same model on another key/provider first,
    then next-strongest model anywhere; bind cooldown to exact key+model only;
    unlimited floor model last
```

## Recommendation

Adopt an Anthropic-style complexity budget plus a Magentic-style Task/Progress
Ledger on every row, route the ready queue by expected value per cost, keep a ready
queue at least 1.5x the 50 runner seats, and measure `seats with a row` and
`rows landed per seat-hour`. Evidence: Anthropic found token usage alone explains
80% of BrowseComp variance and multi-agent systems cost ~15x chat tokens, so effort
must be scaled to query complexity rather than seat count; AutoGen's Task/Progress
Ledgers provide the stall signal that a 50-seat pool currently lacks; OpenAI's
code-level parallelism (`asyncio.gather`) is the throughput lever; LangGraph-style
checkpointing is what keeps an in-flight row from being lost when a seat restarts.
The expected gain is fewer idle seats and more rows landed per seat-hour without
weakening the models the seats run.
