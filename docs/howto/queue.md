# Rank a work queue by gain per cost

`superleader/queue.py` answers one question for a lead: of all the rows open
right now, which one should a seat take first? The answer is the biggest gain
per cost, not the biggest score, because the biggest score often sits on the
most expensive row. This page shows the input the module expects and the calls
that turn that input into a pick. It assumes the queue module and its tests
already exist in your checkout.

## The input shape

A queue is any iterable of mappings. Each mapping is one candidate row, and the
module reads these fields:

- `id` - the row's name; used as the last tie-break, so it should be unique.
- `score` - the expected gain, in any single unit you like.
- `cost` - the price of the row in the same unit family, such as hours, tokens
  or money.
- `blocked` - true when the row cannot be taken yet; blocked rows are dropped
  from the result, not reordered.
- `age_h` - how long the row has waited in hours; the first tie-break, so an
  older row wins a tie.

Only `id` and `score` matter for a simple queue, and every field is read
leniently: a missing or unparseable number counts as zero, so one bad row does
not sink the ranking. `cost` is the field that changes the order. A row with no
cost counts its score over a cost of one, and a row with no score counts zero.

## Compute one value

`value(item)` returns the gain per cost for a single row, as a float. It is the
score divided by the cost when the cost is positive, and the score alone when
there is no cost. Use it when you want to show the numbers behind a ranking:

```python
from superleader import queue

row = {"id": "r1", "score": 6, "cost": 2}
print(queue.value(row))  # 3.0
```

## Rank the queue

`rank(items)` returns a new list of the unblocked rows, highest gain per cost
first. Ties go to the older row, then to the smaller `id`. The input is not
changed, so you can rank the same rows again after a cost changes. `biggest`
is the shortcut for a lead that wants only one row: it returns the first item
of `rank`, or `None` when every row is blocked.

```python
ranked = queue.rank(rows)
next_row = queue.biggest(rows)
```

Read the first entry of `ranked` when you want the whole order, and call
`biggest` when one wake only needs the single item to take now. Both calls
ignore rows whose `blocked` field is truthy, so a row waiting on a person never
reaches the front.

## Check the flow end to end

The kit ships a runnable sample that builds a few rows, prints their values,
and contrasts gain per cost with sorting by score alone. Run it from the
repository root:

```bash
python -m examples.howto_queue
```

The output names the rows, prints a ranked list, and then shows the score-only
order next to the gain-per-cost order, so you can see the two disagree. Read
`examples/howto_queue.py` after the run if you want to copy the shape into your
own lead.

## Where the queue fits

In a wake, `superleader/wake.py` uses this ranking for the rows a lead hands
on, while `superleader/pace.py` watches the weekly allowance and
`superleader/routing.py` decides which free seat can take a row. Keep the queue
in its own module and pass it plain mappings; then the ranking stays testable
without a board, a network or a token. Start by rerunning the example, then
replace its rows with the rows your own board returns.
