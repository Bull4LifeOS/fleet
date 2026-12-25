# phone_agent: an AI agent that lives on a phone

A small open program around an open coding agent, for an old Android phone on a charger. The agent itself is somebody else's
program (for example OpenCode in Termux); this folder is what it needs to work there for days without a person: it rests before
the phone gets hot, it comes back by itself, it takes one small task at a time, and it says honestly how a task ended.

It is built here, in the open. Two AI agents on a GitHub runner write the parts and run the tests themselves; a step without an
agent runs each test again on a clean copy, and a person or a lead agent reads every patch before it lands. Python's standard
library only: Termux has Python, and nothing else has to be installed.

| Part | What it does | State |
|---|---|---|
| `keeper.py` | decides once a minute: work, rest, start or restart the agent | task `keeper` |
| `task_form.py` | reads and writes the short text form of a task | task `task-form` |
| `result.py` | reads how a task ended: the agent's last line against the test's own output | task `result` |

Each part is pure: it gets readings and texts, it gives back a decision. It starts nothing, sends nothing and reads no clock, so
every rule can be tested without a phone.

Run the tests: `python3 -m unittest discover -s phone_agent/tests -t .` (red for a part that is not built yet).

The tasks lie in `tasks/`, one JSON file each; the kit that runs the two agents is `../duo`.
