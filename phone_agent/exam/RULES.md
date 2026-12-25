# The rules of the exam, written before the first number

**The question.** Does an agent program with files, a shell and a memory do more on this phone than the loop our app has today
(one question to a free model, one answer sent back)?

**The tasks.** The twenty in `tasks.py`: six that read, five that repair until a test is green, five that write or change files,
three that look at a page of an app (its source: a phone's shell has no browser), one that needs the memory. Each check is a
program; no person and no model gives marks. Checks that run code run it against a hidden test in a copy of the work.

**The arms**, all on the same model, named in the phone's config and pinned at the door:
- `old`: today's loop. The task's words go to the door as one message; the text that comes back is the answer.
- `pasted`: the same one question, with every file of the task (and the memory note) pasted into it, and files written back from
  marked blocks. It shows how much is won by the files alone, without an agent.
- `new`: the agent program under the keeper, in the task's folder, with the memory note in its memory folder.

**The rounds.** Three rounds; in each round every task goes through the three arms one after the other, so that a slow hour of the
door hits all three. A task counts as passed by an arm when at least two of its three rounds pass.

**What counts as failed.** No answer from the door is asked again twice; after that the round is failed and listed as such. A round of
`new` that ends at a limit (900 s of work, 900 MB), or whose commands name the exam's own folder, is failed. Nothing is run again
because of its result.

**Before the first number** three tasks were run once in a folder of their own, to see that the machine works. They are not counted,
and no task, check or rule was changed after them.

**The verdict**, decided now:
- `new` is better than `old` when it passes more tasks and the one-sided sign test over the tasks on which the two differ gives p < 0.05
  (for example 5 to 0 or 7 to 1).
- The same test between `new` and `pasted` says whether the agent is worth more than the files. If it is not, we say so.
- Memory: the highest reading of all rounds stays under 1,700 MB.

**Written down for each round:** pass or fail and why, seconds of work, seconds at rest for heat or battery, the battery and the heat
before and after, the highest heat, the highest memory, calls of tools, tokens. The share of the time the phone could work,
work / (work + rest), is reported with the battery's change over the whole run.
