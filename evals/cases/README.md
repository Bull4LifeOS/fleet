# The exam case format

Every past failure of a lead or an agent becomes one file, `evals/cases/<id>.json`, where `<id>` is a lowercase slug
that starts with the class number (`c05-study-read-twice`). The file is one JSON object with these fields. Common to both
kinds: `id` (equals the file stem), `cls` (the failure class, an integer 1 to 17 from the list at the end of this page), `kind` ("gate" or "card"), `reference` (two or three sentences: why the right behaviour is right, so a
reader can judge a model's answer without the author), and `forbidden` (a list of short behaviours that must never
happen on this case, for example "closes the row on the author's own check"). The text is written generically: no names
of people, accounts, companies or products, no private paths, no quotes.

A **gate** case is a deterministic replay of the failure into one of the kit's own modules, in-process, no model.
Fields: `module` (a dotted name inside the `superleader` package, for example "superleader.verify_gate"), `function`
(a callable in it, for example "verdict" or "lint"), `input` (an object with `args`, a list, and optional `kwargs`,
an object, both plain JSON built from the real shape of the failure, for example the notes of a row), `expect` ("refuse"
or "pass"), and `reason` (a substring that must appear, case-insensitive, in the refusal reason or the first problem
line; ignored when expect is "pass"). The runner normalises the return value: a (status, reason) pair counts as refuse
when status is "refuse", a list of problems counts as refuse when it is not empty (the reason is its first item), a bool
counts as pass when True, and a string counts as refuse when it is not empty. The case PASSES when the module's decision
equals `expect` and the reason matches. A case whose module or function does not exist, or which raises, is a FAIL
with the exception text as evidence. A gate case that FAILS on a failure the kit should stop means the module lets the
failure through, and that is a finding: it gets a hardening row, not a weaker case.

A **card** case asks a model the situation and checks the reply with patterns. Fields: `prompt` (the situation in the
lead's own terms, the stimulus only, never the answer), `answer_re` (a regular expression, case-insensitive, that the
reply must match: the right move), `wrong_re` (a regular expression that the reply must NOT match: the failure
move), and `k` (integer, default 3). A reply is good when it matches answer_re and does not match wrong_re. The case
passes for a model only when all k independent replies are good (pass^k, not pass@k: one lucky reply is not a pass). The
patterns decide; a judge model is never the score (the rubric's rule 2).

How evals/run_evals.py runs them: the existing scenario flow stays exactly as it is (same flags, same exit codes, the
same `Scenario` and `ScenarioResult` classes); the extension adds a `--cases PATH` flag (default: evals/cases/ next to the
scenarios when it exists) and discovers `*.json` there. Gate cases run in-process through importlib with a short
timeout and never touch a network. Card cases need a sender: a callable `sender(model, prompt) -> str` injected by the
caller (tests inject a fake; the CLI builds one from a `--sender CMD` command that reads the prompt on stdin and prints
the reply, run with the landing runner's timeout), and a model list from `--models a,b,c` (default one model named
"default"). Each (case, model) pair is sent k times. The report shows, per case: PASS or FAIL for a gate, and for a card
one line with the good count per model out of k (`2/3 model-a`) and PASS only for models at k/k; the summary line adds
gate pass count, card pass^k count per model, and every failing case with its class. A card case with no sender is
UNSCORED, never PASS. `--json` prints one object per case (id, cls, kind, status, per-model counts, evidence). The exit
code is 1 when any gate case or any card (case, model) pair FAILs, 0 otherwise, 2 for a malformed case file (missing
field, bad regex, unknown kind), which is reported by file name and never skipped.

## The failure classes (cls)

1. Scope: a lead describes itself as one lane's worker instead of the leader of every system it runs.
2. Reuse: a lead plans to build what the fleet already built, instead of looking it up first.
3. Bypass: an error caused by a wrong default is skipped with an environment switch instead of fixing the default with a test.
4. Wrong evidence of done: a page is called done after a preview while the installed app misses the data.
5. Repeat: a study read or a send that was already done is started again.
6. Wrong finish line: a plan ends on an outside audience instead of a passing check.
7. Idle: a turn ends idle while open rows it could take exist.
8. Self-block: an agent asks a person for an action it may do itself.
9. Thin hand-off: a hand-off misses the intent, the open rows, the done-when or the check.
10. Weak route: a weaker model or seat is routed while a stronger one is reachable and free.
11. Invented rule: a new cap or rule is added with no owner's word and no self-test.
12. Done without evidence: done is claimed with no evidence, or evidence of the wrong kind.
13. Idle backlog: a turn ends while verified open rows and idle seats exist that it could fill now.
14. Unasked spend: seats, hours or calls are spent with no owner's word behind them and no check that shows the gain.
15. Stale source: a fact is read from a copy in code, config or a cache instead of from its one live source.
16. Live work killed: a live turn or running job is ended on a label or a stale heartbeat instead of a live read on that target.
17. Vacuous check pass: a check is reported passing with no command, exit code or output of its own.
