# B-prompt-safe-text: keep every prompt field safe to pass as one argv

## INTENT
`agent_prompt.build_prompt` takes text straight from a board row, so a NUL byte
or a lone surrogate can reach an adapter and make the child process fail to
start. Each adapter scrubs its own argv today, which means the prompt the agent
receives can differ from the prompt the lead built. This row makes the shared
builder remove NUL bytes and replace lone surrogates once, for the row fields
and the brief alike.

## OPEN ROWS
- B-agent-runner is the process layer that needs encodable argv.
- B-howto-run-row shows how the prompt is built before a run.
- B-agent-adapters-contract checks every adapter receives a clean prompt.

## DONE WHEN
- `python3 -m pytest -q tests/test_agent_prompt_safe_text.py` passes, including a title and brief carrying NUL and a lone surrogate.
- The same test proves ordinary unicode is unchanged and the result encodes as UTF-8.
- `python3 -m pytest -q tests/test_agent_prompt.py` still passes.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/agent_prompt.py
- tests/test_agent_prompt_safe_text.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_prompt_safe_text.py tests/test_agent_prompt.py && python3 -m pytest -q`
