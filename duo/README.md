# duo: AI agents side by side on one machine, each behind its own walls

`duo/run.py` puts two agents (up to ten) on one Linux machine that lives for the run, gives each a small task of this repository, and
hands out patches whose tests passed. The runs are the workflow `Two Agents`; they start by hand.

**How a task goes.** An agent takes a task (`phone_agent/tasks/*.json`), builds, runs the task's own test, reads what failed, repairs.
It ends when the same change passed the test twice, or at the task's minutes or tries. Then a step without any agent takes only the text
of the patch, refuses it when it touches another file than the task names, puts it on a clean copy and runs the test there. That run
decides. A person or a lead agent reads the patch before it lands; nothing is pushed from a run.

**The walls.** Every agent is a user of its own in a systemd service of its own:

| What | How |
|---|---|
| no way to become root | no sudo rule, `NoNewPrivileges`, no capabilities, the system read-only |
| nothing of the job | the service inherits no variable; the job's home is hidden |
| nothing of the other agent | own user, own folder, others' processes invisible |
| its share of the machine | `MemoryMax` (6 GB of 16), `CPUQuota` (190 % of 400); at its cap the service ends and the other goes on |
| one address | only 127.0.0.1, where the local door answers; no name server, no internet |

`duo/probe.py` tries every one of these walls from the inside before an agent starts, and lets one service eat memory until it dies while
the other goes on. A wall that does not hold ends the run. The readings are `walls.json` in the run's files.

**The local door** (`duo/door.py`) runs under a third user. It passes on an agent's question to a model and the answer back, and hands out
the next task. It alone holds the pass of the run, and only it reaches the internet. An answer has seven minutes, then it is asked for once
more; when the service says that its good models rest for up to ten minutes, the door waits for them.

**Where the tasks come from.** Every text a model reads is a file of this repository. With `--from-list` the service's list of work decides the
order: the door tells it the ids of the tasks that are here, the list names one, and at the end it hears accepted, refused or untried and a few
numbers. No text comes from the list and none goes to it.

**No key.** This repository holds no provider's key. The run shows the service the token GitHub signs for it; the service checks that it is
this repository, this workflow on the main branch, started by hand, and gives a pass that ends with the run. A fork gets none.

Try it on a machine you can throw away (Ubuntu 24.04, 8 GB or more):
`sudo python3 duo/run.py --agents 2 --hours 1 --program <opencode> --pass-file pass.json --probe --out out`
