# phone_agent: an AI agent that lives on a phone

A small open program around an open coding agent, for an old Android phone on a charger. The agent itself is somebody else's
program (for example OpenCode in Termux); this folder is what it needs to work there for days without a person: it rests before
the phone gets hot, it comes back by itself, it takes one small task at a time, and it says honestly how a task ended.

It is built here, in the open. Two AI agents on a GitHub runner write the parts and run the tests themselves; a step without an
agent runs each test again on a clean copy, and a person or a lead agent reads every patch before it lands. Python's standard
library only: Termux has Python, and nothing else has to be installed.

| Part | What it is for |
|---|---|
| `backoff.py` | How long to wait before asking a model again |
| `battery.py` | What the phone says about its battery |
| `call_budget.py` | How long to wait before the next call is allowed |
| `checklist.py` | The plan an agent ticks off |
| `command_check.py` | Which commands an agent may run by itself |
| `day_report.py` | What the agent did today, told in a few lines |
| `diff_read.py` | What a patch changes, read from its text |
| `duration.py` | Times a person can type and read: 1h 20m |
| `edit_apply.py` | An agent's change of a text, all of it or nothing |
| `ignore_rules.py` | Which files an agent does not have to read |
| `journal.py` | A diary of the agent that survives a sudden end |
| `json_find.py` | The answer hidden in a model's talk |
| `keeper.py` | The keeper: work, rest, start or restart, decided once a minute |
| `lease.py` | Two agents never work on the same task |
| `log_cut.py` | A long output, cut so that its end stays |
| `mask.py` | No key ever stands in a log |
| `memory.py` | Is there memory left for one more agent |
| `notices.py` | Which events are worth a sound on the phone |
| `processes.py` | The family tree of the phone's processes |
| `prompt_fit.py` | A long talk, shortened until the model can take it |
| `quiet_hours.py` | The hours in which the phone makes no sound |
| `result.py` | The reader of a result: the agent's last word against the test's own output |
| `run_compare.py` | Did the change break a test that was fine |
| `safe_path.py` | A path an agent names stays inside its folder |
| `settings_file.py` | The agent's settings, read from a file of NAME=value lines |
| `settings_merge.py` | A person's settings over the program's own |
| `table.py` | A table that fits a phone's narrow screen |
| `task_form.py` | The form of a task: read it, write it, name every mistake |
| `task_order.py` | Which task comes first when some need others |
| `usage.py` | What the agent's calls to its models added up to |
| `versions.py` | Which version is newer |
| `wrap.py` | Lines broken so that a small screen can show them |

A part stands here only once its patch has passed its tests on a clean copy and somebody has read it. Until then its test is its description, and red.

Each part is pure: it gets readings and texts, it gives back a decision. It starts nothing, sends nothing and reads no clock, so
every rule can be tested without a phone.

Run the tests: `python3 -m unittest discover -s phone_agent/tests -t .` (red for a part that is not built yet).

The tasks lie in `tasks/`, one JSON file each; the kit that runs the two agents is `../duo`.
