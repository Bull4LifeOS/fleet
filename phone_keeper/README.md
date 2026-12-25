# phone_keeper: a coding agent that lives on a small phone

An open agent program ([pi](https://github.com/earendil-works/pi), MIT) runs in [Termux](https://termux.dev) on an Android phone. This folder is
the keeper around it: it starts the agent for one task, watches heat, battery, memory and time, and brings the task to a clean end. Python's
standard library only; nothing here holds a key, an address or a name. This is the program that runs on a phone today; the small parts that two
agents on a GitHub runner build for it in the open lie in [`../phone_agent`](../phone_agent).

| File | What it does |
|---|---|
| `keeper.py` | one task from the asking to the result; the inbox (`serve`); one keeper a phone; helpers |
| `power.py` | heat and battery, and the one line at which work rests (40 C or under 20 %, back below 39 C with 21 %) |
| `procs.py` | every process a task started, found by a mark in its environment |
| `memory.py` | the words the agent begins with, and its notes: one folder, read at every start |
| `exam/` | twenty fixed tasks, the rules they were judged by, and a day of life |

## On the phone
1. Termux with `nodejs` (22.19 or later) and `python` (3.11 or later).
2. pi's one npm file, checked against the sha512 npm names, unpacked. Its own bundle runs alone; the 121 packages of its tree are not needed.
3. `~/phone_agent/config.json`: `door_url` (any OpenAI-compatible address), `model`, `pass_file` (a file with this phone's own pass; its
   value is never copied or logged), `agent_cmd`, `power_file`. Every other setting and its default stands in `settings.py`.
4. In the folder above this one: `python -m phone_keeper run "a task"`, or `serve` and `add "a task"`; `status` prints one line; `stop` ends everything cleanly.
5. An app starts it through Termux's RUN_COMMAND: `serve` once, then `beat '{"level": …}'` every minute, which hands in the battery's reading
   and answers with one line of JSON: `state`, `line`, `at`, `alive`, `fault`.
   `beat -` reads it from the input. A `"word"` in it is written into `pass_file`, when that lies in this folder: so an app can keep the real pass
   to itself, open a small door on 127.0.0.1 (`door_url`), and let the agent in with a word that is good there alone.

`power_file` is `{"level": 80, "temp_c": 31.5, "charging": true, "at": <epoch seconds>}`, written by an app or a shell loop at least every three
minutes: a program in Termux may not ask Android for the battery. Without a fresh reading the keeper rests; it never works blind.

## What to know
- **Rest is a freeze.** A phone that is too hot stops the task's processes and wakes them again later: no work is lost, and rest does not count as work.
- **A killed keeper** loses the task it was in: the file stays in the inbox as `.cut`, and is not tried again by itself.
- **Helpers.** The agent may give a part to one helper at a time (`sub`), a process of its own. A helper cannot start another.
- **The agent runs shell commands that a model wrote.** It can read whatever Termux's user can read. Put nothing on this phone that it must not see.

## What the exam said
On 2026-12-25 the exam ran on the phone itself, a small one with eight cores and 8 GB (180 rounds, three hours and forty minutes), all three ways on the
same free model, GLM-5.3-Flash. `old` is one question and one answer, `pasted` the same question with every file of the task in it, `new` is this program.

| task | old | pasted | new |
|---|---|---|---|
| log-count | 0 of 3, 8 s | 3 of 3, 76 s | 3 of 3, 38 s |
| order-sum | 0 of 3, 29 s | 3 of 3, 57 s | 3 of 3, 33 s |
| find-definition | 0 of 3, 12 s | 3 of 3, 7 s | 3 of 3, 31 s |
| triples | 0 of 3, 13 s | 3 of 3, 99 s | 3 of 3, 40 s |
| follow-the-trail | 0 of 3, 110 s | 3 of 3, 12 s | 3 of 3, 82 s |
| longest-gap | 0 of 3, 40 s | 3 of 3, 219 s | 1 of 3, 51 s |
| fix-median | 0 of 3, 22 s | 3 of 3, 16 s | 3 of 3, 63 s |
| fix-duration | 0 of 3, 12 s | 3 of 3, 39 s | 3 of 3, 52 s |
| fix-slug-js | 0 of 3, 33 s | 2 of 3, 23 s | 2 of 3, 63 s |
| fix-two-files | 0 of 3, 232 s | 3 of 3, 29 s | 3 of 3, 80 s |
| make-it-fast | 0 of 3, 87 s | 3 of 3, 825 s | 3 of 3, 111 s |
| write-roman | 0 of 3, 340 s | 3 of 3, 229 s | 3 of 3, 101 s |
| rename-files | 0 of 3, 56 s | 3 of 3, 11 s | 3 of 3, 42 s |
| rename-function | 0 of 3, 60 s | 2 of 3, 15 s | 3 of 3, 45 s |
| merge-json | 0 of 3, 64 s | 3 of 3, 13 s | 3 of 3, 39 s |
| late-patch | 0 of 3, 44 s | 3 of 3, 35 s | 3 of 3, 43 s |
| page-too-wide | 0 of 3, 70 s | 0 of 3, 98 s | 0 of 3, 119 s |
| page-silent-buttons | 0 of 3, 22 s | 3 of 3, 12 s | 3 of 3, 26 s |
| page-dead-link | 0 of 3, 37 s | 3 of 3, 15 s | 3 of 3, 32 s |
| report-from-memory | 0 of 3, 18 s | 3 of 3, 14 s | 3 of 3, 31 s |
| **passed** | **0 of 20** | **19 of 20** | **18 of 20** |

- New against old: better (18 tasks to 0, p < 0.0001). New against pasted: **not shown better**. When somebody knows which files a task needs, and they are
  small, pasting them is as good. The agent is for the other tasks: it finds and reads what it needs, runs the test and tries again.
- It needed 57 minutes for its sixty rounds, pasting 93; at most 109 MB of memory; the phone never got warmer than 38.5 C, so it never had to rest.
- **A fault of ours:** the check of `page-too-wide` refused the usual right repair (`width: 720px; max-width: 100%`), which both ways had found in all three
  rounds. They stand as failed, as RULES.md demands; the check is repaired since, with a test.

The tests (Linux or Android, no phone needed): `python -m pytest tests/test_phone_keeper.py tests/test_phone_keeper_exam.py`.
